"""Read an eBible.org USFM Bible into verses, keeping where the words of Jesus are marked (\\wj ... \\wj*).

The text comes out as in eBible.org's verse-per-line files: for the KJV it matches eng-kjv_vpl.txt verse for verse,
with words the translators supplied (\\add) in [brackets]. Bible Reader's own reader (Sources.kt) does the same.
"""
import glob, os, re

USFM = ("GEN EXO LEV NUM DEU JOS JDG RUT 1SA 2SA 1KI 2KI 1CH 2CH EZR NEH EST JOB PSA PRO ECC SNG ISA JER LAM EZK DAN "
        "HOS JOL AMO OBA JON MIC NAM HAB ZEP HAG ZEC MAL MAT MRK LUK JHN ACT ROM 1CO 2CO GAL EPH PHP COL 1TH 2TH 1TI "
        "2TI TIT PHM HEB JAS 1PE 2PE 1JN 2JN 3JN JUD REV").split()
# Lines whose text is not part of a verse: titles, headings, introductions.
DROP = {"ide", "h", "toc1", "toc2", "toc3", "mt", "mt1", "mt2", "mt3", "ms", "ms1", "ms2", "s", "s1", "s2", "s3",
        "imt", "imt1", "ip", "is", "is1", "ili", "ili1", "cl", "cp", "rem", "sts", "r", "mr", "sr", "sp", "periph"}
TOKEN = re.compile(r"\\(\+?[a-z]+\d*\*|\+?[a-z]+\d*\s?)|([^\\]+)")


def parse(text, italic, codes=None):
    """Returns [(book, chapter, verse, text, spans)], spans being (start, end) offsets of the words of Jesus."""
    out = []
    book = None; c = 0; v = 0
    buf, spans = [], []
    wj = None      # offset where the open \wj started
    note = 0       # depth inside footnotes and cross references
    attr = False   # inside \w ... \w*, where text after "|" is attributes

    def length():
        return sum(len(x) for x in buf)

    def flush():
        nonlocal buf, spans, wj
        if not (book and v):
            return  # text before verse 1, such as a psalm title, stays for verse 1
        if wj is not None:
            spans.append((wj, length()))
        t, sp = normalise("".join(buf), spans)
        if t:
            out.append((book, c, v, t, sp))
        buf, spans = [], []
        if wj is not None:
            wj = 0

    for line in text.splitlines():
        m = re.match(r"\\([a-z]+\d*)\b\s*(.*)", line)
        if m:
            k = m[1]
            if k == "id":
                flush(); buf, spans, wj = [], [], None; v = 0; c = 0
                code = m[2].split()[0] if m[2] else ""
                book = (codes or {}).get(code) or (USFM.index(code) + 1 if code in USFM else None)
                continue
            if k == "c":
                flush(); buf, spans = [], []; v = 0
                c = int(m[2].split()[0]); continue
            if k in DROP:
                continue
        buf.append(" ")
        for seg in re.split(r"(\\v \d+\S*\s?)", line):
            vm = re.match(r"\\v (\d+)", seg)
            if vm:
                flush(); v = int(vm[1]); continue
            for tm in TOKEN.finditer(seg):
                mk, txt = tm[1], tm[2]
                if txt is not None:
                    if note: continue
                    if attr and "|" in txt: txt = txt.split("|")[0]
                    buf.append(txt); continue
                name = mk.strip().lstrip("+")
                if name in ("f", "x", "fe"): note += 1; continue
                if name in ("f*", "x*", "fe*"): note = max(0, note - 1); continue
                if note: continue
                if name == "w": attr = True; continue
                if name == "w*": attr = False; continue
                if name == "add": buf.append("[" if italic else ""); continue
                if name == "add*": buf.append("]" if italic else ""); continue
                if name == "wj": wj = length(); continue
                if name == "wj*":
                    if wj is not None: spans.append((wj, length()))
                    wj = None; continue
                if name.endswith("*"): continue
                if name in ("nd", "wh", "k", "bk", "qs", "tl", "sc", "em", "it", "bd", "pn", "wg", "wa", "ord", "sig", "d"):
                    continue
                buf.append(" ")
    flush()
    return out


def normalise(s, spans):
    out, mp = [], []
    for ch in s:
        if ch in " \t\r\n":
            mp.append(len(out))
            if out and out[-1] != " ": out.append(" ")
            continue
        mp.append(len(out)); out.append(ch)
    mp.append(len(out))
    t = "".join(out)
    lead = len(t) - len(t.lstrip())
    t = t.strip()
    sp = []
    for a, b in spans:
        a2, b2 = max(mp[a] - lead, 0), min(mp[b] - lead, len(t))
        while a2 < b2 and t[a2] == " ": a2 += 1
        while b2 > a2 and t[b2 - 1] == " ": b2 -= 1
        if b2 > a2:
            if sp and t[sp[-1][1]:a2].strip() == "": sp[-1] = (sp[-1][0], b2)
            else: sp.append((a2, b2))
    return t, sp


def read_dir(path, italic=False, codes=None):
    """All the 66 books in a folder of .usfm files, and any others [codes] gives ids for (code -> id)."""
    out = []
    for f in sorted(glob.glob(os.path.join(path, "*.usfm"))):
        with open(f, encoding="utf-8-sig") as fh:
            out += [x for x in parse(fh.read(), italic, codes) if x[0] <= 66 or codes]
    return out
