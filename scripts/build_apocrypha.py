"""Build the per-chapter source and KJV files for translating the Apocrypha, as build.py does for the 66 books.

Inputs (cache/sources):
  usfm/grcbrent/*.usfm             Brenton's Septuagint, Greek, with the Apocrypha (eBible.org, public domain)
  vulgate4esdras/4esdras.json      2 Esdras (4 Ezra) in Latin: the Clementine Vulgate's appendix, from Latin Wikisource
                                   ("Vulgata Clementina/Liber Quartus Esdrae", public domain)
  usfm/eng-kjv/*.usfm              the KJV's Apocrypha (eBible.org), [brackets] = KJV italics

Output (data/):
  apocrypha.json                   the 17 books: ids 67-83 (Bible Reader's), codes, names, source, chapter files
  chapters/NN_CODE/CCC.src.txt     source text, one verse per line: ref<TAB>text
  chapters/NN_CODE/CCC.kjv.txt     the KJV verses to compare with (KJV numbering)

Numbering. Each book keeps its source's numbering. Where it differs from the KJV's, the ref carries the KJV verse it
corresponds to, as build.py's do: "1:101 [=KJV 11:2]".
  - Rest of Esther (71): only the Greek additions are translated (the rest of Esther is translated from the Hebrew).
    The Greek letters them after the verse they follow (1:1a ... 10:3l). A ref encodes that as verse*100 + letter
    (a=1 ... z=26), so 1:1a is 1:101 and 3:13g is 3:1307; 5:1 and 5:2, the Greek retelling that addition D wraps
    around, are 5:100 and 5:200. Files are by Esther chapter (1, 3, 4, 5, 8, 10). The KJV prints the additions in the
    Latin order as chapters 10:4-16:24, divided into more verses in places, so each Greek verse is tied to the KJV
    verse at the same point in the addition.
  - Song of the Three (75): Greek Daniel 3:24-90, in chapter 3, encoded as Esther's are (Brenton has 72a and 72b
    and no 67-70), so 3:24 is 3:2400 and 3:72a is 3:7201; the KJV has it as one chapter of 68 verses.
  - Baruch (74): chapter 6 is the Letter of Jeremiah, a book of its own in Brenton, as in the KJV.
  - Psalm 151 (83): Brenton's Psalm 151, as chapter 1.
  - 2 Esdras (68): the Latin, chapters 1-16, which lacks 7:36-105 as the KJV does.
"""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "cache/sources"
OUT = ROOT / "data"
sys.path.insert(0, str(ROOT / "scripts"))
import usfm  # noqa: E402

# id, code, name, OSIS, Brenton code (None: special), KJV code
BOOKS = [
    (67, "1ES", "1 Esdras", "1Esd", "1ES", "1ES"),
    (68, "2ES", "2 Esdras", "2Esd", None, "2ES"),
    (69, "TOB", "Tobit", "Tob", "TOB", "TOB"),
    (70, "JDT", "Judith", "Jdt", "JDT", "JDT"),
    (71, "ESG", "Rest of Esther", "AddEsth", None, "ESG"),
    (72, "WIS", "Wisdom of Solomon", "Wis", "WIS", "WIS"),
    (73, "SIR", "Sirach", "Sir", "SIR", "SIR"),
    (74, "BAR", "Baruch", "Bar", None, "BAR"),
    (75, "S3Y", "Song of the Three", "PrAzar", None, "S3Y"),
    (76, "SUS", "Susanna", "Sus", "SUS", "SUS"),
    (77, "BEL", "Bel and the Dragon", "Bel", "BEL", "BEL"),
    (78, "MAN", "Prayer of Manasseh", "PrMan", "MAN", "MAN"),
    (79, "1MA", "1 Maccabees", "1Macc", "1MA", "1MA"),
    (80, "2MA", "2 Maccabees", "2Macc", "2MA", "2MA"),
    (81, "3MA", "3 Maccabees", "3Macc", "3MA", None),
    (82, "4MA", "4 Maccabees", "4Macc", "4MA", None),
    (83, "PS2", "Psalm 151", "Ps151", None, None),
]
BRENTON = "Brenton's Septuagint (Greek)"
LATIN = "Clementine Vulgate, appendix (Latin)"

# The Rest of Esther: Greek host verse -> the KJV verses of that addition, in order.
ESG_KJV = {
    (1, 1): [(11, v) for v in range(2, 13)] + [(12, v) for v in range(1, 7)],   # A
    (3, 13): [(13, v) for v in range(1, 8)],                                     # B
    (4, 17): [(13, v) for v in range(8, 19)] + [(14, v) for v in range(1, 20)],  # C
    (5, 0): [(15, v) for v in range(1, 17)],                                     # D (5:1, 5:1a-f, 5:2, 5:2a-b)
    (8, 12): [(16, v) for v in range(1, 25)],                                    # E
    (10, 3): [(10, v) for v in range(4, 14)] + [(11, 1)],                        # F
}


# Where the KJV divides an addition differently, the KJV verse each Greek verse begins with, aligned by sense
# (checked against the KJV text while translating). Additions not listed line up verse for verse.
ESG_EXACT = {
    # D (chapter 5): the KJV divides it into 16 verses
    (5, 100): (15, 1), (5, 101): (15, 2), (5, 102): (15, 5), (5, 103): (15, 6), (5, 104): (15, 7), (5, 105): (15, 8),
    (5, 106): (15, 9), (5, 200): (15, 11), (5, 201): (15, 13), (5, 202): (15, 15),
    # E (chapter 8): the KJV has no verse for 1201's heading and splits 1203, 1218 and 1219
    (8, 1201): (16, 1), (8, 1202): (16, 1), (8, 1203): (16, 2), (8, 1204): (16, 4), (8, 1205): (16, 5), (8, 1206): (16, 6), (8, 1207): (16, 7), (8, 1208): (16, 8), (8, 1209): (16, 9), (8, 1211): (16, 10), (8, 1212): (16, 11), (8, 1213): (16, 12), (8, 1214): (16, 13), (8, 1215): (16, 14), (8, 1216): (16, 15), (8, 1217): (16, 16), (8, 1218): (16, 17), (8, 1219): (16, 19), (8, 1220): (16, 21), (8, 1221): (16, 22), (8, 1224): (16, 24),
    # C (chapter 4): the KJV splits 1703, 1704, 1711, 1714 and 1715 in two
    (4, 1701): (13, 8), (4, 1702): (13, 9), (4, 1703): (13, 10), (4, 1704): (13, 12), (4, 1705): (13, 14), (4, 1706): (13, 15), (4, 1707): (13, 16),
    (4, 1708): (13, 17), (4, 1709): (13, 18), (4, 1711): (14, 1), (4, 1712): (14, 3), (4, 1713): (14, 5), (4, 1714): (14, 6), (4, 1715): (14, 8),
    (4, 1716): (14, 10), (4, 1717): (14, 11), (4, 1718): (14, 12), (4, 1719): (14, 13), (4, 1720): (14, 14), (4, 1721): (14, 15), (4, 1723): (14, 16),
    (4, 1724): (14, 17), (4, 1725): (14, 18), (4, 1726): (14, 19),
}


# The Song of the Three: Greek Daniel 3 (Brenton) -> the KJV's verse, aligned by sense. The KJV splits 3:52 into 29-30,
# has two verses Brenton's Greek lacks (45-46), and gives "springs" (3:78) before "seas and rivers" (3:77).
S3Y_KJV = {v * 100: v - 23 for v in range(24, 53)}
S3Y_KJV.update({v * 100: v - 22 for v in range(53, 67)})
S3Y_KJV.update({7100: 47, 7200: 48, 7201: 49, 7202: 50, 7300: 51, 7400: 52, 7500: 53, 7600: 54, 7700: 56, 7800: 55})
S3Y_KJV.update({v * 100: v - 22 for v in range(79, 91)})


def clean(t):
    t = re.sub(r"\\f .*?\\f\*", "", t, flags=re.S)
    t = re.sub(r"\\x .*?\\x\*", "", t, flags=re.S)
    t = re.sub(r"\\w ([^|\\]*)\|[^\\]*\\w\*", r"\1", t)
    t = re.sub(r"\\\+?[a-z]+\d*\*?", " ", t)
    return re.sub(r"\s+", " ", t).strip()


def brenton(code):
    """[(chapter, verse label, text)] for a Brenton book, in order. A \\d title joins the verse after it."""
    f = next((SRC / "usfm/grcbrent").glob(f"*-{code}grcbrent.usfm"))
    s = f.read_text(encoding="utf-8-sig")
    out = []
    for block in re.split(r"\\c ", s)[1:]:
        c = int(block.split()[0])
        body = block.split(None, 1)[1] if len(block.split(None, 1)) > 1 else ""
        body = re.sub(r"^\\(s\d?|ms\d?|mt\d?|is\d?|ip|h|toc\d)\b.*$", "", body, flags=re.M)
        parts = re.split(r"\\v (\S+)\s", body)
        for i in range(1, len(parts), 2):
            text = clean(parts[i + 1])
            if text:
                out.append((c, parts[i], text))
    return out


def latin_2esdras():
    w = json.loads((SRC / "vulgate4esdras/4esdras.json").read_text())["parse"]["wikitext"]
    out = []
    for m in re.finditer(r"==Caput (\d+)==(.*?)(?===Caput|\Z)", w, re.S):
        c = int(m[1])
        for v, t in re.findall(r"<sup>(\d+)</sup>(.*?)(?=<sup>|\Z)", m[2], re.S):
            t = re.sub(r"\{\{.*?\}\}|<[^>]+>|\[\[|\]\]|''+", "", t)
            t = re.sub(r"\s+([:;?!])", r"\1", re.sub(r"\s+", " ", t)).strip()
            if t:
                out.append((c, v, t))
    return out


# Chapters where Brenton divides verses differently from the KJV: (book, chapter) -> {verse: KJV verse}.
KJV_SHIFT = {
    ("TOB", 10): {v: v - 1 for v in range(8, 14)},  # the KJV puts Tobias's request (Brenton 10:8) at the end of 10:7
    # The Latin of 2 Esdras: the KJV ends 10:59 with the Latin 10:60, and joins the Latin 16:18-19 as its 16:18.
    ("SIR", 22): {9: 7, 10: 8},  # Brenton numbers the KJV's 22:7-8 as 22:9-10; the KJV's 22:9-10 are not in his text
    ("2ES", 10): {60: 59},
    ("2ES", 16): {v: v - 1 for v in range(19, 79)},
}

# Sirach 30:25-36:16 stands in a different order in the Greek manuscripts (and Brenton) from the KJV's, which follows
# the Latin: two blocks of leaves were swapped. Brenton chapter -> [(first verse, last verse, KJV chapter, KJV verse of
# the first)]. Brenton 36:16 joins the KJV's 33:16a and 36:11b; it is tied to 33:16.
SIR_ORDER = {
    30: [(25, 25, 33, 16), (26, 40, 33, 17)],
    31: [(1, 26, 34, 1)],
    32: [(1, 20, 35, 1)],
    33: [(1, 11, 36, 1), (12, 12, 30, 25)],
    34: [(1, 31, 31, 1)],
    35: [(1, 24, 32, 1)],
    36: [(1, 16, 33, 1), (17, 31, 36, 12)],
}


def sir_kjv(c, v):
    """The KJV's chapter and verse for a verse of Brenton's Sirach 30-36, or None where they are the same."""
    for a, b, kc, kv in SIR_ORDER.get(c, []):
        if a <= v <= b:
            return kc, kv + v - a
    return None


def number(code, c, labels):
    """Plain verse numbers for a chapter's Brenton labels: [(verse, KJV verse or None)].

    Brenton letters some verses (Tobit 4:7a-l). A lettered run that fills a gap before the next plain number takes
    those numbers, which are the KJV's (4:7a-l -> 4:8-18). One that doesn't is extra to the KJV's numbering
    (Sirach 7:17a-b) and is stored as verse*100 + letter, tied to the verse it follows. Sirach 1:1-1:1g is the
    translator's Prologue, stored as 1:101-108 and tied to the KJV's 1:1; Brenton's 1:1h is 1:1.
    """
    if code == "SIR" and c == 1:
        out = [(101 + i, 1) for i in range(8)]
        return out + [(1, None)] + [(int(l), None) for l in labels[9:]]
    out, i = [], 0
    while i < len(labels):
        l = labels[i]
        if l.isdigit():
            out.append((int(l), None)); i += 1; continue
        j = i
        while j < len(labels) and not labels[j].isdigit():
            j += 1
        base = out[-1][0] if out else 0
        nxt = int(labels[j]) if j < len(labels) else None
        if nxt is not None and nxt - base - 1 == j - i:
            out += [(base + 1 + k, None) for k in range(j - i)]
        else:
            for k in range(i, j):
                m = re.fullmatch(r"(\d+)([a-z])", labels[k])
                out.append((int(m[1]) * 100 + ord(m[2]) - 96, int(m[1])))
        i = j
    return out


def letter_ref(c, label):
    """Brenton's Greek Esther label (1, 1b, 13a, ...) -> (encoded verse, host verse) for an addition verse."""
    m = re.fullmatch(r"(\d+)([a-z]*)", label)
    v, letters = int(m[1]), m[2]
    if c == 1 and label == "1":
        return 101, 1                     # A opens at 1:1a, which Brenton numbers 1
    if c == 5 and not letters and v in (1, 2):
        return v * 100, 0                 # D's retelling of 5:1 and 5:2
    if not letters:
        return None
    return v * 100 + (ord(letters) - 96), v


def main():
    kjv = {}
    codes = {k: n for n, _, _, _, _, k in BOOKS if k}
    for b, c, v, t, sp in usfm.read_dir(SRC / "usfm/eng-kjv", True, codes):
        if b > 66:
            kjv[(b, c, v)] = t
    books = []
    for n, code, name, osis, bcode, kcode in BOOKS:
        d = f"{n}_{code}"
        files = {}  # chapter -> [(ref, text)]
        source = BRENTON
        if code == "2ES":
            source = LATIN
            for c, v, t in latin_2esdras():
                kjv_v = KJV_SHIFT.get((code, c), {}).get(int(v))
                files.setdefault(c, []).append((f"{c}:{v}" + (f" [=KJV {c}:{kjv_v}]" if kjv_v else ""), t))
        elif code == "ESG":
            groups = {}
            for c, label, t in brenton("ESG"):
                r = letter_ref(c, label)
                if r is None or (c == 1 and label == "1s"):
                    continue
                enc, host = r
                key = (5, 0) if c == 5 else (c, host)
                groups.setdefault(key, []).append((c, enc, t))
            for key, verses in groups.items():
                keys = ESG_KJV[key]
                for i, (c, enc, t) in enumerate(verses):
                    kc, kv = ESG_EXACT.get((c, enc)) or keys[i * len(keys) // len(verses)]
                    files.setdefault(c, []).append((f"{c}:{enc} [=KJV {kc}:{kv}]", t))
        elif code == "BAR":
            for c, v, t in brenton("BAR"):
                files.setdefault(c, []).append((f"{c}:{v}", t))
            for c, v, t in brenton("LJE"):
                files.setdefault(6, []).append((f"6:{v}", t))
        elif code == "S3Y":
            song = [(c, v, t) for c, v, t in brenton("DAG")
                    if c == 3 and 24 <= int(re.match(r"\d+", v)[0]) <= 90]
            for i, (c, v, t) in enumerate(song):
                m = re.fullmatch(r"(\d+)([a-z]?)", v)
                enc = int(m[1]) * 100 + (ord(m[2]) - 96 if m[2] else 0)
                files.setdefault(3, []).append((f"3:{enc} [=KJV 1:{S3Y_KJV[enc]}]", t))
        elif code == "PS2":
            for c, v, t in brenton("PSA"):
                if c == 151:
                    files.setdefault(1, []).append((f"1:{v}", t))
        else:
            verses = brenton(bcode)
            for c in sorted({c for c, _, _ in verses}):
                rows = [(l, t) for cc, l, t in verses if cc == c]
                for (v, kjv_v), (_, t) in zip(number(code, c, [l for l, _ in rows]), rows):
                    kjv_v = KJV_SHIFT.get((code, c), {}).get(v, kjv_v)
                    moved = sir_kjv(c, v) if code == "SIR" else None
                    tag = f" [=KJV {moved[0]}:{moved[1]}]" if moved else f" [=KJV {c}:{kjv_v}]" if kjv_v else ""
                    files.setdefault(c, []).append((f"{c}:{v}" + tag, t))
        bdir = OUT / "chapters" / d
        bdir.mkdir(parents=True, exist_ok=True)
        total = 0
        for c, lines in sorted(files.items()):
            (bdir / f"{c:03d}.src.txt").write_text("".join(f"{r}\t{t}\n" for r, t in lines))
            total += len(lines)
            # The KJV verses to compare with: those the refs point to, or the same chapter of the KJV's book.
            tagged = [tuple(map(int, m.groups())) for r, _ in lines if (m := re.search(r"\[=KJV (\d+):(\d+)\]", r))]
            if code == "ESG":
                want = [k for key in ESG_KJV if key[0] == c for k in ESG_KJV[key]]
            elif code == "S3Y":
                want = [(1, v) for v in range(1, 69)]
            elif any(k[0] != c for k in tagged):  # Sirach 30-36: the KJV verses these are tied to
                plain = [(c, int(m[1])) for r, _ in lines if "[=KJV" not in r and (m := re.match(r"\d+:(\d+)", r))]
                want = sorted(set(tagged) | set(plain))
            else:
                want = sorted(k[1:] for k in kjv if k[0] == n and k[1] == c)
            kj = [(k, kjv[(n, *k)]) for k in want if (n, *k) in kjv] if kcode else []
            (bdir / f"{c:03d}.kjv.txt").write_text("".join(f"{a}:{b}\t{t}\n" for (a, b), t in kj))
        books.append(dict(n=n, code=code, name=name, osis=osis, testament="AP", chapters=max(files),
                          files=sorted(files), verses=total, dir=d, source=source, kjv=bool(kcode)))
        print(f"{d}: {len(files)} chapter files, {total} verses, source {source}" + ("" if kcode else ", no KJV"))
    (OUT / "apocrypha.json").write_text(json.dumps(books, indent=1, ensure_ascii=False) + "\n")


if __name__ == "__main__":
    main()
