"""The review of the translation against its source texts, verse by verse (results/fidelity-review.md).

usage:
  python3 -I scripts/review.py show DIR [FIRST LAST]   the source and the translation side by side, with alerts
  python3 -I scripts/review.py next [BUDGET] < EDITS   apply the edits for the chunk just read, mark it done, show the next
  python3 -I scripts/review.py apply < EDITS           apply edits only
  python3 -I scripts/review.py alerts                  count the automatic alerts per kind

The source is shown without vowel points and accents (Hebrew) or accents and breathings (Greek): enough to check the
sense, and far shorter. Alerts mark verses where this translation differs from the BSB (books 1-66) in a way worth a
second look: numbers, a negation on one side only, or a length well off the BSB's.

EDITS, one per line, tab-separated:
  fix   CODE c:v   old   new   reason      replace `old` (found once in the verse) with `new`; logged in
                                           results/review-corrections.tsv
  cap   CODE c:vv  classes                 capitalise the pronouns for God in those verses (5-7,9 for several);
                                           classes: 1 me/my, 2 you/your, 3 he/him/his, w who/whom/whose
  note  KIND   CODE c:v   text             a finding left unchanged; logged in results/review-notes.tsv
Progress is kept in cache/review/progress.json.
"""
import json, re, sys, unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import bsb as B

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
STATE = ROOT / "cache/review/progress.json"
FIXES = ROOT / "results/review-corrections.tsv"
NOTES = ROOT / "results/review-notes.tsv"
BOOKS = json.loads((DATA / "books.json").read_text()) + json.loads((DATA / "apocrypha.json").read_text())
BY_CODE = {b["code"]: b for b in BOOKS}
BY_DIR = {b["dir"]: b for b in BOOKS}
NEG = re.compile(r"\b(not|no|never|neither|nor|none|nothing|nobody|cannot|without|unless)\b|n't\b")


def strip(s):
    s = re.sub("׃\\s*[פס]?\\s*$", "", s.strip()).replace("־", " ")
    s = "".join(c for c in unicodedata.normalize("NFD", s)
                if not ("֑" <= c <= "ׇ" or unicodedata.combining(c)))
    if re.search("[Ͱ-Ͽ]", s):
        s = s.lower().replace("ς", "σ")
    return re.sub(r"\s+", " ", s).strip()


def read(path):
    return [line.split("\t", 1) for line in path.read_text(encoding="utf-8").splitlines() if line] if path.exists() else []


def nums(s):
    s = B.norm_text(s)
    return sorted(int(n) for n in re.findall(r"\b\d+\b", s) if int(n) > 1)


def alerts(ct, bsb):
    if not bsb or bsb.startswith("("):
        return []
    out = []
    a, b = nums(ct), nums(bsb)
    if a != b:
        out.append(f"num {a} bsb {b}")
    na, nb = len(NEG.findall(ct.lower())), len(NEG.findall(bsb.lower()))
    if (na == 0) != (nb == 0):
        out.append(f"neg {na}/{nb}")
    wa, wb = len(ct.split()), len(bsb.split())
    if max(wa, wb) >= 10 and (wa < 0.65 * wb or wa > 1.5 * wb):
        out.append(f"len {wa}/{wb}")
    return out


def chapter(bk, f, show_bsb=True):
    """One chapter as text, and its cost in rough tokens."""
    src = read(DATA / "chapters" / bk["dir"] / f"{f.stem}.src.txt")
    bsb = dict(read(DATA / "chapters" / bk["dir"] / f"{f.stem}.bsb.txt"))
    lines = [f"## {bk['code']} {int(f.stem)}"]
    cost = 0
    ct = read(f)
    if len(src) != len(ct):
        lines.append(f"!! {len(src)} source verses, {len(ct)} translated")
    for (sref, stext), (ref, text) in zip(src, ct):
        s = strip(stext)
        tag = re.search(r"\[=KJV ([\d:]+)\]", sref)
        lines.append(f"{ref}{' =K' + tag[1] if tag else ''} {s}")
        lines.append(f"\t{text}")
        cost += len(text) / 4 + len(s) / (1.6 if bk["n"] <= 39 else 2.3) + 6
        al = alerts(text, bsb.get(ref, ""))
        if al:
            lines.append(f"\t! {'; '.join(al)} | BSB: {bsb[ref]}")
            cost += len(bsb[ref]) / 4 + 10
    return "\n".join(lines), cost


def files():
    for bk in BOOKS:
        for f in sorted((DATA / "translation" / bk["dir"]).glob("*.txt")):
            yield bk, f


def cmd_show(d, first=None, last=None):
    bk = BY_DIR.get(d) or BY_CODE[d]
    for f in sorted((DATA / "translation" / bk["dir"]).glob("*.txt")):
        if first and not int(first) <= int(f.stem) <= int(last or first):
            continue
        print(chapter(bk, f)[0])


CAP_CLASSES = {"1": ["me", "my", "mine", "myself"], "2": ["you", "your", "yours", "yourself"],
               "3": ["he", "him", "his", "himself"], "w": ["who", "whom", "whose"]}


def append(path, header, row):
    if not path.exists():
        path.write_text(header + "\n", encoding="utf-8")
    with path.open("a", encoding="utf-8") as fh:
        fh.write("\t".join(row) + "\n")


def cmd_apply(text):
    ok = True
    for line in text.splitlines():
        if not line.strip():
            continue
        p = [x.strip() for x in re.split(r"\t| \|\| ", line)]
        if p[0] == "fix" and len(p) == 5:
            _, ref, old, new, reason = p
            code, cv = ref.split()
            f = DATA / "translation" / BY_CODE[code]["dir"] / f"{int(cv.split(':')[0]):03d}.txt"
            rows = read(f)
            hit = [r for r in rows if r[0] == cv]
            if len(hit) != 1 or hit[0][1].count(old) != 1:
                print(f"NOT APPLIED {ref}: `{old}` found {hit[0][1].count(old) if hit else 'no verse'} times"); ok = False
                continue
            hit[0][1] = hit[0][1].replace(old, new)
            f.write_text("".join(f"{r}\t{t}\n" for r, t in rows), encoding="utf-8")
            append(FIXES, "ref\told\tnew\treason", [ref, old, new, reason])
        elif p[0] == "sub" and len(p) == 5:
            # every occurrence in one chapter: sub || CODE c || old || new || reason
            _, ref, old, new, reason = p
            code, c = ref.split()
            f = DATA / "translation" / BY_CODE[code]["dir"] / f"{int(c):03d}.txt"
            text = f.read_text(encoding="utf-8")
            n = len(re.findall(rf"\b{re.escape(old)}", text))
            if not n:
                print(f"NOT APPLIED {ref}: `{old}` not found"); ok = False
                continue
            f.write_text(re.sub(rf"\b{re.escape(old)}", new, text), encoding="utf-8")
            append(FIXES, "ref\told\tnew\treason", [f"{ref} ({n} places)", old, new, reason])
        elif p[0] == "cap" and len(p) == 3:
            # capitals for pronouns that mean God: cap || CODE c:5-7,9 || 12w
            _, ref, classes = p
            code, cv = ref.split()
            c, vv = cv.split(":")
            verses = set()
            for part in vv.split(","):
                a, _, b = part.partition("-")
                verses.update(str(v) for v in range(int(a), int(b or a) + 1))
            words = [w for k in classes for w in CAP_CLASSES[k]]
            f = DATA / "translation" / BY_CODE[code]["dir"] / f"{int(c):03d}.txt"
            rows = read(f)
            pat = re.compile(r"\b(" + "|".join(words) + r")\b")
            done = set()
            for r in rows:
                rc, _, rv = r[0].partition(":")
                if rc != c or rv not in verses:
                    continue
                found = pat.findall(r[1])
                if not found:
                    continue
                r[1] = pat.sub(lambda m: m.group(1).capitalize(), r[1])
                done.add(rv)
                uniq = list(dict.fromkeys(found))
                append(FIXES, "ref\told\tnew\treason", [f"{code} {r[0]}", ", ".join(uniq),
                       ", ".join(w.capitalize() for w in uniq), "Capital pronouns for God (house rule)."])
            f.write_text("".join(f"{r}\t{t}\n" for r, t in rows), encoding="utf-8")
            if verses - done:
                print(f"NOTE {ref}: nothing to capitalise in verse(s) {sorted(verses - done, key=int)}")
        elif p[0] == "note" and len(p) == 4:
            append(NOTES, "kind\tref\tnote", p[1:])
        else:
            print(f"BAD LINE: {line[:80]}"); ok = False
    return ok


def cmd_next(budget=14000):
    state = json.loads(STATE.read_text()) if STATE.exists() else {"done": 0, "pending": 0}
    edits = "" if sys.stdin.isatty() else sys.stdin.read()
    if not cmd_apply(edits):
        print("(fix the edits above and run again; nothing marked done)")
        return
    state["done"] += state["pending"]
    allf = list(files())
    out, cost, n = [], 0, 0
    for bk, f in allf[state["done"]:]:
        text, c = chapter(bk, f)
        if out and (cost + c > budget or bk["code"] != out_book):
            break
        out.append(text); cost += c; n += 1; out_book = bk["code"]
    state["pending"] = n
    STATE.write_text(json.dumps(state))
    print(f"[{state['done']}/{len(allf)} chapters done; this chunk {n} chapters, ~{int(cost)} tokens]")
    print("\n".join(out) if out else "ALL DONE")


def cmd_alerts():
    from collections import Counter
    c = Counter(); total = 0
    for bk, f in files():
        bsb = dict(read(DATA / "chapters" / bk["dir"] / f"{f.stem}.bsb.txt"))
        for ref, text in read(f):
            for a in alerts(text, bsb.get(ref, "")):
                c[a.split()[0]] += 1
        total += chapter(bk, f)[1]
    print(dict(c), "total rough tokens", int(total))


if __name__ == "__main__":
    cmd, *args = sys.argv[1:] or ["help"]
    if cmd == "show": cmd_show(*args)
    elif cmd == "next": cmd_next(*(int(a) for a in args))
    elif cmd == "apply": cmd_apply(sys.stdin.read())
    elif cmd == "alerts": cmd_alerts()
    else: print(__doc__)
