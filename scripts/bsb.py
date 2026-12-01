"""The verse-by-verse comparison with the Berean Standard Bible (BSB).

usage:
  python3 -I scripts/bsb.py chapters              write data/chapters/DIR/CCC.bsb.txt, the BSB lined up with this
                                                  translation's verses (books 1-66; the BSB has no Apocrypha)
  python3 -I scripts/bsb.py diff DIR [FIRST LAST]  the differences in wording, verse by verse, for review
  python3 -I scripts/bsb.py put WORKFILE           write a book's findings (see cmd_put) to data/compare_bsb/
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
    ("had become the father of", "fathered"), ("became the father of", "fathered"), ("was the father of", "fathered"), ("the father of", "fathered"),
    ("kinsman-redeemer", "redeemer"), ("moabitess", "moabite"), ("ammonitess", "ammonite"),
]
# Wording the BSB uses throughout that never changes the sense; folded only for the reading diff.
STYLE = [
    ("people of israel", "israelites"), ("children of israel", "israelites"), ("sons of israel", "israelites"),
    ("purification offering", "sin offering"), ("food offerings", "offerings made by fire"),
    ("food offering", "offering made by fire"), ("festival", "feast"), ("festivals", "feasts"),
    ("sacred", "holy"), ("ordinances", "rules"), ("judgments", "rules"), ("soothing", "pleasing"),
    ("is to", "shall"), ("are to", "shall"), ("am to", "shall"), ("must", "shall"), ("will", "shall"),
]
BRIEF = True
SMALL = set("a an the and or but so then now for that this these those of to in on at by with from as is was be "
            "were are been it its he she they them him her his their we us our you your i me my who whom which what "
            "when there here also even just yet indeed surely truly look see while because if not no "
            "shall should may might can could has have had do does did".split())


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


UNITS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen "
                                     "fourteen fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * i for i, w in enumerate("_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()) if w != "_"}
NUMWORD = r"(?:a|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|" \
          r"seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand)"


def numbers(s):
    """Spelled-out numbers as digits ("a hundred and fifty" -> "150"), so they compare with the BSB's figures."""
    def value(m):
        words = re.split(r"[\s-]+", m.group(0).replace(" and ", " "))
        total = cur = 0
        for w in words:
            if w in UNITS: cur += UNITS[w]
            elif w in TENS: cur += TENS[w]
            elif w == "a": cur += 0  # "a hundred": the hundred supplies the 1
            elif w == "hundred": cur = (cur or 1) * 100
            elif w == "thousand": total += (cur or 1) * 1000; cur = 0
        return str(total + cur)
    rx = rf"\b(?:a(?=\s+(?:hundred|thousand)\b)|{NUMWORD[3:-1]})(?:(?:[\s-]+|\s+and\s+){NUMWORD})*\b"
    return re.sub(rx, lambda m: value(m) if re.search(r"hundred|thousand|ty\b|teen|\b(?!a\b)\w", m.group(0))
                  and m.group(0) != "a" else m.group(0), s)


def norm_text(s):
    s = re.sub(r"\b(LORD|GOD)\b", "Yahweh", s)
    s = s.lower().replace("’", "'").replace("‘", "'")
    s = re.sub(r"\((?:[^()]{1,40})\)", " ", s)  # this translation's (who is meant) clarifications
    for a, b in SAME:
        s = re.sub(rf"\b{a}\b", b, s)
    s = re.sub(r"(\d),(\d{3})", r"\1\2", s)
    return numbers(s)


def style(s):
    for a, b in STYLE:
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
    ct_n = style(norm_text(ct)); bs_n = style(norm_text(bsb))
    a = re.findall(r"[\w'-]+|\[\[|\]\]|[\[\]]", ct_n)
    b = re.findall(r"[\w'-]+|\[\[|\]\]|[\[\]]", bs_n)
    a = [w for w in a if w != "behold"]; b = [w for w in b if w != "behold"]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out, marked = [], False
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            run = a[i1:i2]
            if BRIEF and len(run) > 6:  # long agreeing stretches shortened to their ends
                run = (run[:2] if i1 else []) + ["…"] + (run[-2:] if i2 < len(a) else [])
            out.append(" ".join(run))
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


def cmd_put(path):
    """Writes the findings in a working file (one per book, named DIR.tsv: ref, category, severity, bsb, mine, note)
    to data/compare_bsb/DIR/CCC.tsv. The bsb and mine phrases may be typed in any case: each is looked up in its verse
    and written as the verse has it, and a phrase not found there is an error ("..." may join two parts)."""
    path = Path(path); bdir = path.stem
    rows, errs = {}, []
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        r = line.split("\t")
        if len(r) != 6:
            errs.append(f"{path.name}:{i}: {len(r)} fields"); continue
        ref = r[0]; ch = int(ref.split(":")[0])
        ct = dict(read(DATA / "translation" / bdir / f"{ch:03d}.txt"))
        bs = dict(read(DATA / "chapters" / bdir / f"{ch:03d}.bsb.txt"))
        if ref not in ct:
            errs.append(f"{path.name}:{i}: no verse {ref}"); continue
        bs_text = bs.get(ref, "")
        if bs_text == "(see above)":
            prev = [k for k in ct if k < ref]  # the BSB verse stands at an earlier ref
            for k in sorted(ct, key=lambda x: int(x.split(':')[1]), reverse=True):
                if int(k.split(":")[1]) < int(ref.split(":")[1]) and bs.get(k) != "(see above)":
                    bs_text = bs[k]; break
        fixed = []
        for col, text in ((3, bs_text), (4, ct[ref])):
            parts = [p.strip() for p in r[col].split("...")]
            out = []
            for p in parts:
                j = text.replace("’", "'").replace("“", '"').replace("”", '"').lower().find(p.lower().replace("’", "'"))
                if j < 0:
                    errs.append(f"{path.name}:{i}: {ref}: not in the {'BSB' if col == 3 else 'translation'}: {p!r}")
                    out.append(p)
                else:
                    out.append(text[j:j + len(p)])
            fixed.append(" … ".join(out))
        r[3], r[4] = fixed
        rows.setdefault(ch, []).append(r)
    if errs:
        sys.exit("\n".join(errs))
    d = OUT / bdir; d.mkdir(parents=True, exist_ok=True)
    for old in d.glob("*.tsv"):
        old.unlink()
    for ch, rs in rows.items():
        rs.sort(key=lambda r: int(r[0].split(":")[1]))
        (d / f"{ch:03d}.tsv").write_text(HEADER + "\n" + "".join("\t".join(r) + "\n" for r in rs), encoding="utf-8")
    print(f"{bdir}: {sum(map(len, rows.values()))} findings in {len(rows)} chapters")


def cmd_counts(bdir):
    """Rewrites the **Flags:**, By category and By severity lines of a book's BSB summaries from its findings."""
    from collections import Counter
    for sf in sorted((OUT / bdir).glob("summary_*.md")):
        a, z = map(int, re.search(r"(\d+)-(\d+)", sf.name).groups())
        rows = [line.split("\t") for f in sorted((OUT / bdir).glob("*.tsv")) if a <= int(f.stem) <= z
                for line in f.read_text(encoding="utf-8").splitlines()[1:] if line]
        c, sv = Counter(r[1] for r in rows), Counter(r[2] for r in rows)
        verses = len({r[0] for r in rows})
        flags = f"**Flags:** {len(rows)} flag{'s' if len(rows) != 1 else ''} on {verses} verse{'s' if verses != 1 else ''}."
        cats = "- By category: " + ", ".join(f"{k} {v}" for k, v in c.most_common()) + "."
        parts = [f"{sv[k]} at sev {k}" for k in "123" if sv[k]]
        sevs = "- By severity: " + (f"all {len(rows)} at sev 1." if set(sv) <= {"1"} and rows else ", ".join(parts) + ".")
        lines = sf.read_text(encoding="utf-8").split("\n")
        out = []
        for line in lines:
            if line.startswith("**Flags:**"):
                out.append(flags if rows else "**Flags:** none.")
            elif line.startswith("- By category:"):
                if rows: out.append(cats)
            elif line.startswith("- By severity:"):
                if rows: out.append(sevs)
            else:
                out.append(line)
        sf.write_text("\n".join(out), encoding="utf-8")
        print(f"{sf.name}: {flags}")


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
     "put": lambda: cmd_put(a[1]), "counts": lambda: cmd_counts(a[1]),
     "diff": lambda: cmd_diff(a[1], *(int(x) for x in a[2:4]))}[a[0]]()
