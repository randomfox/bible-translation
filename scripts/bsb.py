"""The verse-by-verse comparison with the Berean Standard Bible (BSB).

usage:
  python3 -I scripts/bsb.py chapters              write data/chapters/DIR/CCC.bsb.txt, the BSB lined up with this
                                                  translation's verses (books 1-66; the BSB has no Apocrypha)
  python3 -I scripts/bsb.py diff DIR [FIRST LAST]  the differences in wording, verse by verse, for review
  python3 -I scripts/bsb.py check                 validate data/compare_bsb/ and print totals

The BSB (public domain since 2023) comes from eBible.org's VPL file, in English (KJV) numbering; bible.sqlite's
verse_map ties it to this translation's verses. Where several of this translation's verses make one BSB verse (a psalm
title and its first line), the BSB text stands at the first of them and the others read "(see above)".

The diff compares the two texts word by word after setting aside what cannot change the meaning: case (so the
capitalised pronouns for God), punctuation, the divine name (Yahweh / the LORD), "behold", and the BSB's standing
terms that the summary records once (see SAME). A changed span made only of small words (and, the, so, then...) is
not marked either. In the output, [-words-] are this translation's and {+words+} the BSB's; verses with nothing
marked are left out.

The findings go in data/compare_bsb/DIR/CCC.tsv, header ref, category, severity, bsb, mine, note (as the KJV
comparison, with "bsb" in place of "kjv"), and a summary_FFF-LLL.md per book. The rules are in INSTRUCTIONS.md,
"The comparison with the BSB".
"""
import difflib, json, re, sqlite3, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
BSB = ROOT / "cache/sources/engbsb/engbsb_vpl.txt"
OUT = DATA / "compare_bsb"
CATS = {"TEXT", "MEANING", "INTERP", "LEXICAL", "NAME"}
HEADER = "ref\tcategory\tseverity\tbsb\tmine\tnote"

# Standing equivalents, applied to both texts before comparing (lower case, longest first).
SAME = [
    ("the lord god of hosts", "yahweh god of armies"), ("lord god of hosts", "yahweh god of armies"),
    ("the lord of hosts", "yahweh of armies"), ("lord of hosts", "yahweh of armies"),
    ("god of hosts", "god of armies"), ("the lord god", "the lord yahweh"), ("lord god", "lord yahweh"),
    ("loving devotion", "steadfast love"), ("the lord", "yahweh"),
]
SMALL = set("a an the and or but so then now for that this these those of to in on at by with from as is was be "
            "were are been it its he she they them him her his their we us our you your i me my who whom which what "
            "when there here also even just yet indeed surely truly look see while because if not no".split())


def books():
    return [b for b in json.loads((DATA / "books.json").read_text()) if b["n"] <= 66]


def load_bsb():
    out = {}
    for line in BSB.read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"(\S+) (\d+):(\d+) (.*)", line)
        if m:
            out[(m[1], int(m[2]), int(m[3]))] = m[4]
    return out


def read(path):
    return [line.split("\t", 1) for line in path.read_text(encoding="utf-8").splitlines() if line]


def cmd_chapters():
    db = sqlite3.connect(ROOT / "bible.sqlite")
    bsb = load_bsb()
    vmap = {}
    for b, c, v, kc, kv in db.execute("select * from verse_map order by book_id, chapter, verse, kjv_chapter, kjv_verse"):
        vmap.setdefault((b, c, v), []).append((kc, kv))
    n = 0
    for bk in books():
        seen = set()
        for f in sorted((DATA / "translation" / bk["dir"]).glob("*.txt")):
            lines = []
            for ref, _ in read(f):
                c, v = map(int, ref.split(":"))
                keys = [k for k in vmap.get((bk["n"], c, v), []) if (bk["code"], *k) in bsb]
                new = [k for k in keys if k not in seen]
                seen.update(keys)
                if not keys:
                    text = "(no verse in the BSB)"
                elif not new:
                    text = "(see above)"
                else:
                    text = " ".join(bsb[(bk["code"], *k)] for k in new)
                lines.append(f"{ref}\t{text}")
                n += 1
            (DATA / "chapters" / bk["dir"] / f"{f.stem}.bsb.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"{n} verses written")


def norm_text(s):
    s = s.lower().replace("’", "'").replace("‘", "'")
    s = re.sub(r"\((?:[^()]{1,40})\)", " ", s)  # this translation's (who is meant) clarifications
    for a, b in SAME:
        s = re.sub(rf"\b{a}\b", b, s)
    return s


def tokens(s):
    """(original word, comparison key) pairs."""
    out = []
    for m in re.finditer(r"[\w'’-]+|\[\[|\]\]|[\[\]]", s):
        w = m.group(0)
        out.append(w)
    return out


def keys(words):
    k = norm_text(" ".join(words)).split()
    return k if len(k) == len(words) else None


def diff(ct, bsb):
    ct_n = norm_text(ct); bs_n = norm_text(bsb)
    a = re.findall(r"[\w'-]+|\[\[|\]\]|[\[\]]", ct_n)
    b = re.findall(r"[\w'-]+|\[\[|\]\]|[\[\]]", bs_n)
    a = [w for w in a if w != "behold"]; b = [w for w in b if w != "behold"]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out, marked = [], False
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            out.append(" ".join(a[i1:i2]))
            continue
        mine, theirs = a[i1:i2], b[j1:j2]
        if all(w in SMALL for w in mine + theirs):
            out.append(" ".join(mine))
            continue
        marked = True
        if mine:
            out.append("[-" + " ".join(mine) + "-]")
        if theirs:
            out.append("{+" + " ".join(theirs) + "+}")
    return marked, " ".join(x for x in out if x)


def cmd_diff(bdir, first=None, last=None):
    shown = total = 0
    for f in sorted((DATA / "translation" / bdir).glob("*.txt")):
        ch = int(f.stem)
        if first and not first <= ch <= last:
            continue
        ct = read(f)
        bs = dict(read(DATA / "chapters" / bdir / f"{f.stem}.bsb.txt"))
        group = []  # verses that make one BSB verse are compared together
        for i, (ref, text) in enumerate(ct):
            group.append((ref, text))
            nxt = ct[i + 1][0] if i + 1 < len(ct) else None
            if nxt and bs.get(nxt) == "(see above)":
                continue
            refs = group[0][0] + (f"-{group[-1][0].split(':')[1]}" if len(group) > 1 else "")
            mine = " ".join(t for _, t in group)
            theirs = bs.get(group[0][0], "")
            group = []
            total += 1
            if theirs.startswith("("):
                print(f"{refs}\t[BSB: {theirs}] {mine}")
                shown += 1
                continue
            marked, d = diff(mine, theirs)
            if marked:
                print(f"{refs}\t{d}")
                shown += 1
    print(f"# {shown} of {total} verses differ", file=sys.stderr)


def cmd_check():
    errs, total, sev, cat = [], 0, {}, {}
    for bk in books():
        d = OUT / bk["dir"]
        for f in sorted((DATA / "translation" / bk["dir"]).glob("*.txt")):
            refs = {r for r, _ in read(f)}
            p = d / f"{f.stem}.tsv"
            if not p.exists():
                continue
            lines = p.read_text(encoding="utf-8").splitlines()
            if not lines or lines[0] != HEADER:
                errs.append(f"{p}: bad header")
                continue
            for i, line in enumerate(lines[1:], 2):
                r = line.split("\t")
                if len(r) != 6:
                    errs.append(f"{p}:{i}: {len(r)} fields")
                    continue
                if r[0] not in refs:
                    errs.append(f"{p}:{i}: no verse {r[0]}")
                if r[1] not in CATS:
                    errs.append(f"{p}:{i}: category {r[1]}")
                if r[2] not in ("1", "2", "3"):
                    errs.append(f"{p}:{i}: severity {r[2]}")
                if not all(x.strip() for x in r[3:]):
                    errs.append(f"{p}:{i}: empty field")
                total += 1
                sev[r[2]] = sev.get(r[2], 0) + 1
                cat[r[1]] = cat.get(r[1], 0) + 1
    print("\n".join(errs) or "OK")
    print(f"flags={total} severity={dict(sorted(sev.items()))} category={cat}")
    sys.exit(1 if errs else 0)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    {"chapters": lambda: cmd_chapters(), "check": lambda: cmd_check(),
     "diff": lambda: cmd_diff(a[1], *(int(x) for x in a[2:4]))}[a[0]]()
