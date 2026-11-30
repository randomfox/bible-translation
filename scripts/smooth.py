"""Smooth the English of the translation: list the verses that keep a Hebrew or Greek turn of phrase, and apply
hand-written edits to them.

usage:
  python3 -I scripts/smooth.py list BOOKDIR [FIRST_CH LAST_CH]   the candidate verses, with the patterns they hit
  python3 -I scripts/smooth.py apply EDITS.tsv [...]             apply edits; each file is checked whole first
  python3 -I scripts/smooth.py count                             how many hits are left in the whole translation

An edits file is named after its book folder (e.g. 41_MAR.tsv) and has one edit per line,
  chapter:verse<TAB>old<TAB>new
or, in a file for several books, BOOKDIR chapter:verse<TAB>old<TAB>new (e.g. "23_ISA 43:1").
where `old` must occur exactly once in the verse as it stands at that point (edits to one verse apply in order), or
start with ^ to match only at the start of the verse.
`new` may be empty. A compare-file phrase (the `mine` column) that contains `old` is edited the same way, and a
phrase that was in its verse before but no longer is gets reported, so it can be fixed by hand. Verses with a
verdict in results/ambiguities.tsv are reported too: keep their contested wording as it is.
The rules the edits follow are in INSTRUCTIONS.md, "English phrasing".
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"

PATTERNS = [
    ("behold", r"\b[Bb]ehold\b"),
    ("happened", r"\b[Ii]t (happened|came about|came to pass)\b|\bit (shall|will) (come to pass|come about)\b"),
    ("saying", r", saying[,:]"),
    ("answered", r"answered and said"),
    ("eyes", r"lifted up \w+ eyes|\bin (the|his|her|your|my|their|our) eyes\b|\bin the eyes of\b"),
    ("voice", r"lifted up \w+ voices?"),
    ("mouth", r"opened (his|her|their|my) mouth"),
    ("thus", r"\b[Tt]hus says\b"),
    ("hand", r"\binto (the|his|your|their|our|my|her) hands? of\b|\binto (your|their|our|my|his|her) hands?\b"),
    ("sword", r"edge of the sword"),
    ("heart", r"\bto (her|his|their|your) heart\b|\bto the heart of\b"),
    ("face", r"\bset (his|your|my|their|her) face"),
    ("sons", r"\b[Ss]ons of (men|man)\b|\bchildren of men\b"),
    ("knew", r"\bwent in to (her|his)\b|\bcame in to her\b|\bknew (his wife|her)\b"),
    ("flesh", r"\ball flesh\b"),
    ("lest", r"\blest\b"),
    ("archaic", r"\b(lo|Lo|verily|Verily|unto|thee|thou|hath|doth|wherefore|whereby|therein|thereof|whereupon|"
                r"hither|thither|yonder)\b"),
]
RX = [(k, re.compile(p)) for k, p in PATTERNS]
ENDS = (".", "!", "?", '."', '!"', '?"', ".'", "!'", "?'", ".”", "”", ".)", '.\'"', '?\'"', '!\'"')
LONG = 60


def books():
    out = json.loads((DATA / "books.json").read_text(encoding="utf-8"))
    return out + json.loads((DATA / "apocrypha.json").read_text(encoding="utf-8"))


def read(path):
    return [line.split("\t", 1) for line in path.read_text(encoding="utf-8").splitlines()]


def hits(text, prev):
    tags = [k for k, rx in RX if rx.search(text)]
    if text.startswith("And ") and prev.rstrip().endswith(ENDS):
        tags.append("and")
    if len(text.split()) > LONG:
        tags.append("long")
    return tags


def chapters(bdir, first=None, last=None):
    for f in sorted((DATA / "translation" / bdir).glob("*.txt")):
        ch = int(f.stem)
        if (first is None or ch >= first) and (last is None or ch <= last):
            yield f


def cmd_list(bdir, first=None, last=None):
    n = 0
    for f in chapters(bdir, first, last):
        prev = ""
        for ref, text in read(f):
            tags = hits(text, prev)
            prev = text
            if not tags:
                continue
            n += 1
            if tags == ["and"]:
                print(f"{ref}\t[and]\t{text[:90]}{'…' if len(text) > 90 else ''}")
            else:
                print(f"{ref}\t[{','.join(tags)}]\t{text}")
    print(f"# {n} verses", file=sys.stderr)


def cmd_count():
    total = {}
    for b in books():
        for f in chapters(b["dir"]):
            prev = ""
            for ref, text in read(f):
                for t in hits(text, prev):
                    total[t] = total.get(t, 0) + 1
                prev = text
    for k, v in sorted(total.items(), key=lambda x: -x[1]):
        print(f"{k:10} {v}")


def contested():
    names = {b["name"]: b["dir"] for b in books()}
    out = set()
    p = ROOT / "results" / "ambiguities.tsv"
    for row in read(p)[1:]:
        book, rest = row[0], row[1]
        ref = rest.split("\t", 1)[0]
        if book in names:
            out.add((names[book], ref))
    return out


def plain(s):
    return s.replace("…", " ").replace("...", " ")


def found(mine, text):
    parts = [p.strip(" ,;.") for p in plain(mine).split("  ") if p.strip(" ,;.")]
    return all(p in text for p in parts) if parts else True


def apply(path, hot):
    edits = {}
    for i, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip() or line.startswith("#"):
            continue
        parts = line.split("\t")
        if len(parts) != 3:
            sys.exit(f"{path.name}:{i}: want 3 tab-separated fields, got {len(parts)}")
        ref, old, new = parts
        bdir, ref = ref.split(" ") if " " in ref else (path.stem, ref)
        if not old:
            sys.exit(f"{path.name}:{i}: empty old text")
        edits.setdefault((bdir, int(ref.split(":")[0])), []).append((i, ref, old, new))
    errors, writes, notes = [], [], []
    for (bdir, ch), es in sorted(edits.items()):
        tf = DATA / "translation" / bdir / f"{ch:03d}.txt"
        cf = DATA / "compare" / bdir / f"{ch:03d}.tsv"
        rows = read(tf)
        idx = {ref: j for j, (ref, _) in enumerate(rows)}
        crows = [line.split("\t") for line in cf.read_text(encoding="utf-8").splitlines()] if cf.exists() else []
        before = {j: found(r[4], rows[idx[r[0]]][1]) for j, r in enumerate(crows[1:], 1) if r[0] in idx}
        for i, ref, old, new in es:
            if ref not in idx:
                errors.append(f"{path.name}:{i}: no verse {ref}")
                continue
            text = rows[idx[ref]][1]
            if old.startswith("^"):
                old = old[1:]
                if not text.startswith(old):
                    errors.append(f"{path.name}:{i}: {ref}: does not start with {old!r}")
                    continue
                rows[idx[ref]][1] = new + text[len(old):]
            else:
                k = text.count(old)
                if k != 1:
                    errors.append(f"{path.name}:{i}: {ref}: {'not found' if k == 0 else f'{k} matches'}: {old!r}")
                    continue
                rows[idx[ref]][1] = text.replace(old, new)
            if (bdir, ref) in hot:
                notes.append(f"contested verse edited: {bdir} {ref}")
            for r in crows[1:]:
                if r[0] == ref and old in r[4]:
                    r[4] = r[4].replace(old, new)
        for ref, text in rows:
            if "  " in text or text != text.strip() or not text or re.search(r",,|,\.|\.,| ,| \.|;;|:,|,:", text):
                errors.append(f"{path.name}: {ref}: spacing left wrong: {text!r}")
        for j, r in enumerate(crows[1:], 1):
            text = rows[idx[r[0]]][1] if r[0] in idx else ""
            if before.get(j) and not found(r[4], text):
                k = text.lower().find(r[4].lower())
                if k >= 0:
                    r[4] = text[k:k + len(r[4])]
                    continue
                notes.append(f"compare phrase no longer in verse: {bdir} {r[0]}: {r[4]!r}")
        writes.append((tf, "".join(f"{a}\t{b}\n" for a, b in rows)))
        if crows:
            writes.append((cf, "".join("\t".join(r) + "\n" for r in crows)))
    if errors:
        print("\n".join(errors))
        sys.exit(f"{path.name}: nothing written ({len(errors)} errors)")
    for f, s in writes:
        f.write_text(s, encoding="utf-8")
    n = sum(len(es) for es in edits.values())
    print(f"{path.name}: {n} edits applied")
    for s in notes:
        print("  " + s)


def main():
    a = sys.argv[1:]
    if not a:
        sys.exit(__doc__)
    if a[0] == "list":
        cmd_list(a[1], *(int(x) for x in a[2:4]))
    elif a[0] == "count":
        cmd_count()
    elif a[0] == "apply":
        hot = contested()
        for p in a[1:]:
            apply(Path(p), hot)
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
