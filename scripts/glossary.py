"""Words a reader may not know, explained (data/glossary.tsv), and where they stand in the translation.

usage: python3 -I scripts/glossary.py            check the file and print how often each entry matches
       python3 -I scripts/glossary.py TERM...    show the places an entry matches (to check a pattern)

data/glossary.tsv has five tab-separated columns:
  term   the heading the reader sees
  match  a regular expression for the word as the translation prints it (case matters), matched as whole words
  books  where to look: empty for everywhere, OT, NT or AP, or book codes separated by commas (EXO,LEV)
  at     usually empty. A verse (EXO 16:36) where the text itself explains the word: the underline goes there and
         nowhere else, and the note need only add what the verse leaves out, such as today's units
  note   the explanation: one to three plain sentences

scripts/pack.py puts the entries and their places in the pack (tables glossary and glossary_spans), and Bible
Reader underlines the word and shows the note when it is tapped. To keep the page calm, a word is underlined at
its first place in each chapter, or in each book if it is in COMMON chapters or more, or only at the verse its
"at" column names; the note can still be read from any verse that has the word.
"""
import json, re, sqlite3, sys
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FILE = ROOT / "data/glossary.tsv"
COMMON = 30


def load(path=FILE):
    """[(id, term, compiled pattern, set of book ids or None, note, at)]; ids are the row numbers, from 1, and
    at is (book id, chapter, verse) or None."""
    books = json.loads((ROOT / "data/books.json").read_text()) + json.loads((ROOT / "data/apocrypha.json").read_text())
    by_code = {b["code"]: b["n"] for b in books}
    groups = {t: {b["n"] for b in books if b["testament"] == t} for t in ("OT", "NT", "AP")}
    out, seen = [], set()
    rows = path.read_text(encoding="utf-8").splitlines()
    assert rows[0] == "term\tmatch\tbooks\tat\tnote", "glossary.tsv: bad header"
    for n, line in enumerate(rows[1:], 1):
        parts = line.split("\t")
        assert len(parts) == 5 and all(p == p.strip() for p in parts), f"glossary.tsv row {n + 1}: five fields, no stray spaces"
        term, match, where, at, note = parts
        assert term and match and note and term not in seen, f"glossary.tsv row {n + 1}: empty or repeated term"
        seen.add(term)
        ids = None
        if where:
            ids = set()
            for w in where.split(","):
                ids |= groups[w] if w in groups else {by_code[w]}
        if at:
            m = re.fullmatch(r"(\w+) (\d+):(\d+)", at)
            assert m and m[1] in by_code, f"glossary.tsv row {n + 1}: at must look like EXO 16:36"
            at = (by_code[m[1]], int(m[2]), int(m[3]))
        out.append((n, term, re.compile(rf"(?<![\w-])(?:{match})(?![\w-])"), ids, note, at or None))
    return out


def spans(entries, book, text):
    """[(start, end, id)] for one verse, in code points, longest first where two entries overlap."""
    found = []
    for gid, _, rx, ids, _, _ in entries:
        if ids is None or book in ids:
            found += [(m.start(), m.end(), gid) for m in rx.finditer(text)]
    found.sort(key=lambda s: (s[0], s[0] - s[1]))
    out, last = [], 0
    for s in found:
        if s[0] >= last:
            out.append(s)
            last = s[1]
    return out


def place(entries, verses):
    """All spans as (book, chapter, verse, start, end, id, shown): shown marks the ones to underline."""
    rows, chapters = [], defaultdict(set)
    for b, c, v, text in verses:
        for a, z, gid in spans(entries, b, text):
            rows.append([b, c, v, a, z, gid])
            chapters[gid].add((b, c))
    pinned = {e[0]: e[5] for e in entries if e[5]}
    seen, out = set(), []
    for b, c, v, a, z, gid in rows:
        if gid in pinned:  # underlined only at the verse where the text explains it
            key = gid if (b, c, v) == pinned[gid] else None
        else:
            key = (gid, b) if len(chapters[gid]) >= COMMON else (gid, b, c)
        out.append((b, c, v, a, z, gid, int(key is not None and key not in seen)))
        seen.add(key)
    for gid, at in pinned.items():
        assert gid in seen, f"glossary.tsv: entry {gid} is pinned to {at}, but its word is not in that verse"
    return out


def verses():
    db = sqlite3.connect(ROOT / "bible.sqlite")
    return list(db.execute("SELECT book_id, chapter, verse, text FROM verses ORDER BY book_id, chapter, verse"))


if __name__ == "__main__":
    entries, vs = load(), verses()
    placed = place(entries, vs)
    count, shown = Counter(p[5] for p in placed), Counter(p[5] for p in placed if p[6])
    if sys.argv[1:]:
        text = {(b, c, v): t for b, c, v, t in vs}
        for gid, term, *_ in entries:
            if term in sys.argv[1:]:
                for b, c, v, a, z, g, s in placed:
                    if g == gid:
                        t = text[(b, c, v)]
                        print(f"{b}:{c}:{v}\t{'*' if s else ' '} …{t[max(0, a - 40):a]}[{t[a:z]}]{t[z:z + 30]}…")
    else:
        for gid, term, *_ in entries:
            print(f"{count[gid]:5} {shown[gid]:5}  {term}" + ("   <-- NO MATCH" if not count[gid] else ""))
        print(f"{len(entries)} entries, {len(placed)} places, {sum(shown.values())} underlined")
