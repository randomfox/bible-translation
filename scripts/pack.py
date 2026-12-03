"""Build the Claude Translation pack for Bible Reader (https://github.com/randomfox/bible-reader) from bible.sqlite.

Usage: python3 -I scripts/pack.py [DIR]     DIR: where to write, in place of dist/ (to try a pack without touching dist/)

Writes dist/CT.db.gz, the gzipped pack, and dist/ct.json: its version (a hash of everything in it), size, SHA-256,
pack format and download URL. scripts/release.sh publishes both as a GitHub release tagged ct-<version>. Bible Reader
bundles the latest release when it is built, and installed apps offer it as an update on their Translations screen.

Pack tables (the app's library database has the same ones, plus an FTS4 table per searchable translation)
  meta          key/value: pack_format, translation id, version
  translations  one row: id, code, name, language, description, license, attribution, markup, searchable,
                sort, version.  markup: 'italic' = [words] are supplied words; 'keep' = brackets are text
  books         id 1..66, code, abbrev, name, testament, chapters (KJV count)
  verses        id, translation_id, book_id, chapter, verse, text.  id = translation_id * 10,000,000 + n
  verse_keys    verse_id, book_id, kjv_chapter, kjv_verse.  How the same verse is matched across translations
  notes         differences from the KJV, keyed by KJV reference
  book_notes    notes on a book
  note_spans    notes that cover a passage of several verses: the note sits at the first KJV verse and applies
                to every verse up to end_chapter:end_verse. A separate table, so apps older than 0.5.0, which
                copy only the tables above, still install the pack and simply ignore it.
  red_letters   verse_id, start, end: the words of Jesus, as UTF-16 offsets into verses.text, for red-letter
                display. Also a separate table, which apps older than 0.6.0 ignore.
  bsb_notes     differences from the Berean Standard Bible, keyed by KJV (English) reference like notes;
  bsb_book_notes  notes on a book from the BSB comparison. Apps older than 0.9.0 ignore both.
  changelog     translation_id, id, date, title, body (Markdown): what changed in each release, from CHANGELOG.md.
                Bible Reader 0.10.0 and later show the entries a reader hasn't seen; older apps ignore it.
  glossary      translation_id, id, term, note: words a reader may not know, explained (data/glossary.tsv);
  glossary_spans  verse_id, start, end, glossary_id, shown: where those words stand, as UTF-16 offsets into
                verses.text. shown = 1 marks the place to underline: the first in each chapter, or in each book for
                a common word (see scripts/glossary.py). Bible Reader 0.11.0 and later show them; older apps ignore both.
  verse_labels  verse_id, label: how a verse is shown where its stored number is an encoding: the Greek additions to
                Esther and Daniel, whose letters (1:1a, 3:72a) are stored as verse*100 + letter (1:101, 3:7201).
                Apps older than 0.8.0 ignore it, and don't show the Apocrypha (book ids 67-83) at all.

The translation keeps its own (Hebrew Bible and SBL Greek New Testament) verse numbering; verse_keys tie every
verse to one or more KJV references.
"""
import gzip
import hashlib
import json
import pathlib
import re
import shutil
import sqlite3
import sys
from dataclasses import dataclass, field

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import glossary

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "bible.sqlite"
REPO = "randomfox/bible-translation"
PACK_FORMAT = 1
VERSE_ID_BASE = 10_000_000

SCHEMA = """
CREATE TABLE meta (key TEXT PRIMARY KEY, value TEXT NOT NULL);
CREATE TABLE translations (
  id INTEGER PRIMARY KEY, code TEXT NOT NULL UNIQUE, name TEXT NOT NULL, language TEXT NOT NULL,
  description TEXT NOT NULL, license TEXT NOT NULL, attribution TEXT NOT NULL,
  markup TEXT NOT NULL, searchable INTEGER NOT NULL, sort INTEGER NOT NULL, version TEXT NOT NULL);
CREATE TABLE books (
  id INTEGER PRIMARY KEY, code TEXT NOT NULL, abbrev TEXT NOT NULL, name TEXT NOT NULL,
  testament TEXT NOT NULL, chapters INTEGER NOT NULL);
CREATE TABLE verses (
  id INTEGER PRIMARY KEY, translation_id INTEGER NOT NULL, book_id INTEGER NOT NULL,
  chapter INTEGER NOT NULL, verse INTEGER NOT NULL, text TEXT NOT NULL);
CREATE TABLE verse_keys (verse_id INTEGER NOT NULL, book_id INTEGER NOT NULL,
  kjv_chapter INTEGER NOT NULL, kjv_verse INTEGER NOT NULL);
CREATE TABLE notes (
  translation_id INTEGER NOT NULL, book_id INTEGER NOT NULL,
  kjv_chapter INTEGER NOT NULL, kjv_verse INTEGER NOT NULL, chapter INTEGER NOT NULL, verse INTEGER NOT NULL,
  severity INTEGER NOT NULL, category TEXT NOT NULL, kjv_reading TEXT NOT NULL,
  translation_reading TEXT NOT NULL, preferred TEXT NOT NULL, preferred_reading TEXT NOT NULL,
  confidence TEXT, context TEXT, note TEXT NOT NULL);
CREATE TABLE book_notes (translation_id INTEGER NOT NULL, book_id INTEGER NOT NULL,
  first_chapter INTEGER NOT NULL, last_chapter INTEGER NOT NULL, text TEXT NOT NULL);
CREATE TABLE note_spans (translation_id INTEGER NOT NULL, book_id INTEGER NOT NULL,
  kjv_chapter INTEGER NOT NULL, kjv_verse INTEGER NOT NULL, end_chapter INTEGER NOT NULL, end_verse INTEGER NOT NULL);
CREATE TABLE red_letters (verse_id INTEGER NOT NULL, start INTEGER NOT NULL, "end" INTEGER NOT NULL);
CREATE TABLE verse_labels (verse_id INTEGER PRIMARY KEY, label TEXT NOT NULL);
CREATE TABLE bsb_notes (translation_id INTEGER NOT NULL, book_id INTEGER NOT NULL,
  kjv_chapter INTEGER NOT NULL, kjv_verse INTEGER NOT NULL, chapter INTEGER NOT NULL, verse INTEGER NOT NULL,
  severity INTEGER NOT NULL, category TEXT NOT NULL, bsb_reading TEXT NOT NULL, translation_reading TEXT NOT NULL,
  note TEXT NOT NULL);
CREATE TABLE bsb_book_notes (translation_id INTEGER NOT NULL, book_id INTEGER NOT NULL,
  first_chapter INTEGER NOT NULL, last_chapter INTEGER NOT NULL, text TEXT NOT NULL);
CREATE TABLE glossary (translation_id INTEGER NOT NULL, id INTEGER NOT NULL, term TEXT NOT NULL, note TEXT NOT NULL);
CREATE TABLE glossary_spans (verse_id INTEGER NOT NULL, start INTEGER NOT NULL, "end" INTEGER NOT NULL,
  glossary_id INTEGER NOT NULL, shown INTEGER NOT NULL);
CREATE TABLE changelog (translation_id INTEGER NOT NULL, id INTEGER NOT NULL, date TEXT NOT NULL,
  title TEXT NOT NULL, body TEXT NOT NULL);
"""


def load_changelog(path):
    """The entries of CHANGELOG.md as (id, date, title, body), newest first."""
    out = []
    for part in re.split(r"^## ", path.read_text(), flags=re.M)[1:]:
        head, _, body = part.partition("\n")
        m = re.fullmatch(r"(\d+) · (\d{4}-\d{2}-\d{2}) · (.+)", head.strip())
        assert m, f"CHANGELOG.md: bad heading {head!r}"
        # The app's Markdown is read line by line, so join the lines the file wraps for reading.
        lines = []
        for line in body.strip().splitlines():
            s = line.strip()
            if lines and s and lines[-1] and not re.match(r"([-*+]|\d+[.)])\s|[#>|]", s):
                lines[-1] += " " + s
            else:
                lines.append(s)
        out.append((int(m[1]), m[2], m[3], "\n".join(lines)))
    ids = [e[0] for e in out]
    assert ids == sorted(ids, reverse=True) and len(set(ids)) == len(ids), "CHANGELOG.md: numbers must count down"
    return out


@dataclass
class Translation:
    id: int            # stable: saved in the app's settings, so never change or reuse one
    code: str
    name: str
    language: str
    description: str
    license: str
    attribution: str
    markup: str
    searchable: bool
    # (book_id, chapter, verse, text, [(kjv_chapter, kjv_verse), ...])
    verses: list = field(default_factory=list)
    notes: list = field(default_factory=list)       # dict rows, keyed by KJV reference
    book_notes: list = field(default_factory=list)  # (book_id, first, last, markdown)
    spans: list = field(default_factory=list)       # (book_id, kjv_chapter, kjv_verse, end_chapter, end_verse)
    red: dict = field(default_factory=dict)         # (book_id, chapter, verse) -> [(start, end)], code-point offsets
    bsb_notes: list = field(default_factory=list)   # (book_id, kjv_chapter, kjv_verse, chapter, verse, severity,
                                                    #  category, bsb_reading, translation_reading, note)
    bsb_book_notes: list = field(default_factory=list)
    changelog: list = field(default_factory=list)   # (id, date, title, body)
    glossary: list = field(default_factory=list)    # glossary.load(): (id, term, pattern, book ids, note, at)


def _keys(src, table_filter=""):
    keys = {}
    for b, c, v, kc, kv in src.execute("SELECT book_id, chapter, verse, kjv_chapter, kjv_verse FROM verse_map "
                                       "ORDER BY book_id, chapter, verse, kjv_chapter, kjv_verse"):
        keys.setdefault((b, c, v), []).append((kc, kv))
    return keys


def load_ft(src, meta):
    keys = _keys(src)
    t = Translation(
        id=1, code="CT", name="Claude Translation", language="en",
        description="Made by Claude, Anthropic's AI model, and not reviewed by human scholars, so check important "
                    "passages against other translations. A new translation from the Hebrew, Aramaic and Greek, made "
                    "with attention to the original "
                    "meaning and compared verse by verse with the KJV. [[ ]] marks passages judged to be later "
                    "additions; [ ] marks doubtful words.",
        license="CC0 1.0 (public domain dedication)",
        attribution=meta["attribution_nt"] + "\n\n" + meta["attribution_ot"],
        markup="keep", searchable=True)
    for b, c, v, kc, kv, text in src.execute("SELECT book_id, chapter, verse, kjv_chapter, kjv_verse, text FROM verses "
                                             "ORDER BY book_id, chapter, verse"):
        t.verses.append((b, c, v, text, keys.get((b, c, v)) or ([(kc, kv)] if kc else [])))
    cols = ["book_id", "kjv_chapter", "kjv_verse", "chapter", "verse", "severity", "category", "kjv_reading",
            "translation_reading", "preferred", "preferred_reading", "confidence", "context", "note"]
    for row in src.execute(f"SELECT {','.join(cols)} FROM differences ORDER BY book_id, chapter, verse, severity DESC"):
        d = dict(zip(cols, row))
        if d["kjv_chapter"] is None:
            d["kjv_chapter"], d["kjv_verse"] = d["chapter"], d["verse"]
        t.notes.append(d)
    t.book_notes = list(src.execute("SELECT book_id, first_chapter, last_chapter, markdown FROM book_notes "
                                    "ORDER BY book_id, first_chapter"))
    t.spans = list(src.execute("SELECT book_id, kjv_chapter, kjv_verse, end_kjv_chapter, end_kjv_verse FROM spans "
                               "ORDER BY book_id, kjv_chapter, kjv_verse"))
    t.bsb_notes = [(b, kc or c, kv or v, c, v, *rest) for b, kc, kv, c, v, *rest in src.execute(
        "SELECT book_id, kjv_chapter, kjv_verse, chapter, verse, severity, category, bsb_reading, translation_reading, "
        "note FROM bsb_differences ORDER BY book_id, chapter, verse, severity DESC")]
    t.bsb_book_notes = list(src.execute("SELECT book_id, first_chapter, last_chapter, markdown FROM bsb_book_notes "
                                        "ORDER BY book_id, first_chapter"))
    for b, c, v, a, z in src.execute('SELECT book_id, chapter, verse, start, "end" FROM words_of_jesus '
                                     'ORDER BY book_id, chapter, verse, start'):
        t.red.setdefault((b, c, v), []).append((a, z))
    return t


def write_pack(t, sort, books, out):
    """Writes one translation as a pack and returns its content version (a hash of everything in it)."""
    out.unlink(missing_ok=True)
    db = sqlite3.connect(out)
    db.executescript(SCHEMA)
    db.executemany("INSERT INTO books VALUES (?,?,?,?,?,?)", books)
    h = hashlib.sha256(repr((t.code, t.name, t.description, t.license, t.attribution, t.markup)).encode())
    for n, (b, c, v, text, keys) in enumerate(t.verses, 1):
        vid = t.id * VERSE_ID_BASE + n
        db.execute("INSERT INTO verses VALUES (?,?,?,?,?,?)", (vid, t.id, b, c, v, text))
        db.executemany("INSERT INTO verse_keys VALUES (?,?,?,?)", [(vid, b, kc, kv) for kc, kv in keys])
        h.update(repr((b, c, v, text, keys)).encode())
        if b >= 67 and v >= 100:  # the Apocrypha's encoded verses (see build_apocrypha.py)
            label = f"Prologue {v - 100}" if (b, c) == (73, 1) and v < 200 else \
                f"{c}:{v // 100}" + (chr(96 + v % 100) if v % 100 else "")
            db.execute("INSERT INTO verse_labels VALUES (?,?)", (vid, label))
            h.update(label.encode())
        for a, z in t.red.get((b, c, v), []):
            u16 = lambda i: len(text[:i].encode("utf-16-le")) // 2  # the app's strings count UTF-16 units
            db.execute("INSERT INTO red_letters VALUES (?,?,?)", (vid, u16(a), u16(z)))
    cols = ["book_id", "kjv_chapter", "kjv_verse", "chapter", "verse", "severity", "category", "kjv_reading",
            "translation_reading", "preferred", "preferred_reading", "confidence", "context", "note"]
    for d in t.notes:
        db.execute(f"INSERT INTO notes (translation_id, {','.join(cols)}) VALUES (?{',?' * len(cols)})",
                   (t.id, *[d[k] for k in cols]))
        h.update(repr(sorted(d.items())).encode())
    db.executemany("INSERT INTO book_notes VALUES (?,?,?,?,?)", [(t.id, *bn) for bn in t.book_notes])
    h.update(repr(t.book_notes).encode())
    db.executemany("INSERT INTO note_spans VALUES (?,?,?,?,?,?)", [(t.id, *s) for s in t.spans])
    if t.spans:  # hashed only when present, so packs without spans keep their version
        h.update(repr(t.spans).encode())
    if t.red:  # hashed only when present, like the spans
        h.update(repr(sorted(t.red.items())).encode())
    db.executemany(f"INSERT INTO bsb_notes VALUES ({','.join('?' * 11)})", [(t.id, *n) for n in t.bsb_notes])
    db.executemany("INSERT INTO bsb_book_notes VALUES (?,?,?,?,?)", [(t.id, *bn) for bn in t.bsb_book_notes])
    if t.bsb_notes or t.bsb_book_notes:
        h.update(repr((t.bsb_notes, t.bsb_book_notes)).encode())
    db.executemany("INSERT INTO changelog VALUES (?,?,?,?,?)", [(t.id, *e) for e in t.changelog])
    if t.changelog:
        h.update(repr(t.changelog).encode())
    if t.glossary:
        ids = {(b, c, v): (t.id * VERSE_ID_BASE + n, text) for n, (b, c, v, text, _) in enumerate(t.verses, 1)}
        places = glossary.place(t.glossary, [(b, c, v, text) for b, c, v, text, _ in t.verses])
        db.executemany("INSERT INTO glossary VALUES (?,?,?,?)", [(t.id, gid, term, note) for gid, term, _, _, note, _ in t.glossary])
        for b, c, v, a, z, gid, shown in places:
            vid, text = ids[(b, c, v)]
            u16 = lambda i: len(text[:i].encode("utf-16-le")) // 2
            db.execute("INSERT INTO glossary_spans VALUES (?,?,?,?,?)", (vid, u16(a), u16(z), gid, shown))
        h.update(repr(([(gid, term, note) for gid, term, _, _, note, _ in t.glossary], places)).encode())
    version = h.hexdigest()[:12]
    db.execute("INSERT INTO translations VALUES (?,?,?,?,?,?,?,?,?,?,?)",
               (t.id, t.code, t.name, t.language, t.description, t.license, t.attribution, t.markup,
                int(t.searchable), sort, version))
    db.executemany("INSERT INTO meta VALUES (?,?)", [("pack_format", str(PACK_FORMAT)), ("translation", str(t.id)),
                                                     ("version", version)])
    db.commit()
    db.execute("VACUUM")
    db.close()
    return version


def main():
    dist = pathlib.Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else ROOT / "dist"
    dist.mkdir(parents=True, exist_ok=True)
    src = sqlite3.connect(SRC)
    meta = dict(src.execute("SELECT key, value FROM meta"))
    books = []
    for bid, code, osis, name, test, ch in src.execute("SELECT id, code, osis, name, testament, chapters FROM books"):
        kjv_ch = src.execute("SELECT max(chapter) FROM kjv_verses WHERE book_id=?", (bid,)).fetchone()[0]
        books.append((bid, code, osis, name, test, kjv_ch or ch))  # 3 and 4 Maccabees and Psalm 151 have no KJV
    t = load_ft(src, meta)
    t.changelog = load_changelog(ROOT / "CHANGELOG.md")
    t.glossary = glossary.load()
    raw = dist / "CT.db"
    version = write_pack(t, 0, books, raw)
    gz = dist / "CT.db.gz"
    with open(raw, "rb") as f, gzip.GzipFile(gz, "wb", mtime=0) as g:
        shutil.copyfileobj(f, g)
    raw.unlink()
    data = gz.read_bytes()
    (dist / "ct.json").write_text(json.dumps({
        "version": version, "size": len(data), "sha256": hashlib.sha256(data).hexdigest(),
        "pack_format": PACK_FORMAT, "verses": len(t.verses),
        "url": f"https://github.com/{REPO}/releases/download/ct-{version}/CT.db.gz",
    }, indent=1) + "\n")
    print(f"CT {len(t.verses)} verses, version {version}, {gz} {len(data) / 1e6:.1f} MB")


if __name__ == "__main__":
    main()
