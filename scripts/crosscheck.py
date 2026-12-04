"""Mechanical cross-checks of the translation against the KJV and the BSB, verse by verse (66 books, KJV numbering).

  python3 -I scripts/crosscheck.py numbers   verses whose numbers differ from both the KJV's and the BSB's
  python3 -I scripts/crosscheck.py names     proper names the others share and the translation lacks, or the reverse
  python3 -I scripts/crosscheck.py length    verses much shorter or longer than both

Each list is a set of candidates to read, not a list of faults. Reads bible.sqlite and the BSB (cache/sources/engbsb).
"""
import collections, difflib, re, sqlite3, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BSB = ROOT / "cache/sources/engbsb/engbsb_vpl.txt"

UNITS = dict(zip("one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(), range(1, 20)))
TENS = dict(zip("twenty thirty forty fifty sixty seventy eighty ninety".split(), range(20, 100, 10)))
ORD = dict(zip("first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth".split(), range(1, 20)))
ORD.update(dict(zip("twentieth thirtieth fortieth fiftieth sixtieth seventieth eightieth ninetieth".split(), range(20, 100, 10))))
SCORE = {"threescore": 60, "fourscore": 80, "twoscore": 40, "sixscore": 120}
SMALL = {**UNITS, **TENS, **ORD, **SCORE}
MULT = {"hundred": 100, "hundredth": 100, "thousand": 1000, "thousandth": 1000, "thousands": 1000}


def load():
    db = sqlite3.connect(ROOT / "bible.sqlite")
    code = {i: c for i, c in db.execute("select id, code from books")}
    ctv = {(b, c, v): t for b, c, v, t in db.execute("select book_id, chapter, verse, text from verses")}
    ct = collections.defaultdict(list); here = {}
    for b, c, v, kc, kv in db.execute("select * from verse_map order by book_id, chapter, verse"):
        if ctv[(b, c, v)] not in ct[(code[b], kc, kv)]:
            ct[(code[b], kc, kv)].append(ctv[(b, c, v)])
        here.setdefault((code[b], kc, kv), f"{code[b]} {c}:{v}")
    ct = {k: " ".join(v) for k, v in ct.items()}
    kjv = {(code[b], c, v): t for b, c, v, t in db.execute("select book_id, chapter, verse, text from kjv_verses")}
    bsb = {}
    for line in BSB.read_text(encoding="utf-8-sig").splitlines():
        m = re.match(r"(\S+) (\d+):(\d+) (.*)", line)
        if m: bsb[(m[1], int(m[2]), int(m[3]))] = m[4]
    order = {c: i for i, c in code.items()}
    keys = sorted(set(ct) & set(kjv) & set(bsb), key=lambda k: (order[k[0]], k[1], k[2]))
    return keys, ct, kjv, bsb, here


def numbers(text):
    """The numbers in a verse as a sorted list of integers (cardinals and ordinals alike)."""
    t = re.sub(r"(?<=\d),(?=\d{3})", "", text.lower()).replace("-", " ").replace("—", " ")
    toks = re.findall(r"[a-z]+|\d+", t)
    out, i, n = [], 0, len(toks)
    isnum = lambda w: w in SMALL or w in MULT
    while i < n:
        w = toks[i]
        if w.isdigit():
            out.append(int(w)); i += 1; continue
        if not isnum(w) and not (w in ("a", "an") and i + 1 < n and toks[i + 1] in MULT):
            i += 1; continue
        total = cur = 0; last = None; started = False
        while i < n:
            w = toks[i]
            if w in ("a", "an") and i + 1 < n and toks[i + 1] in MULT and not started:
                i += 1; continue
            if w == "and" and started and i + 1 < n and isnum(toks[i + 1]):
                nx = toks[i + 1]
                ok = last in MULT or (last in UNITS and UNITS[last] < 10 and (nx in TENS or nx in ORD and ORD[nx] >= 20)) \
                    or (last in TENS and (nx in UNITS and UNITS[nx] < 10 or nx in ORD and ORD[nx] < 10 or nx in MULT)) \
                    or (last in SCORE)
                if not ok: break
                i += 1; continue
            if w in SMALL:
                v = SMALL[w]
                if last in SMALL and not (SMALL[last] >= 20 and v < 10) and not (SMALL[last] < 10 and v >= 20 and last in UNITS and False):
                    break  # two small numbers in a row with no joiner: separate numbers
                cur += v
            elif w in MULT:
                if MULT[w] == 100: cur = (cur or 1) * 100
                else: total += (cur or 1) * 1000; cur = 0
            else: break
            last = w; started = True; i += 1
        if started: out.append(total + cur)
        else: i += 1
    return sorted(out)


def cmd_numbers(keys, ct, kjv, bsb, here):
    n = 0
    for k in keys:
        a, b, c = ([x for x in numbers(t[k]) if x >= 3] for t in (ct, kjv, bsb))
        if a != b and a != c:
            n += 1
            print(f"{here[k]} | CT {a} | KJV {b} | BSB {c}\n   CT: {ct[k][:300]}\n   BSB: {bsb[k][:300]}")
    print(n, "verses")


STOP = set("He Him His Himself You Your Yours Yourself Yourselves Me My Mine Myself I Who Whom Whose God Lord LORD Yahweh Jehovah O Oh The A An And But For So Then Now When If In On At To Of By With From As It This That These Those They Their There Here What Why How Where Which Who She Her We Our Us Not No Let Do Be Is Are Was Were Will Shall May All Every Each Behold Lo Yea Yes Thus Therefore Because After Before While Until Since Also Even Yet Or Nor Go Come See Hear Give Take Thou Thy Thee Ye Selah Amen Spirit Holy Most High Almighty Father Son Christ Jesus Messiah Sabbath Passover King Lady Sovereign One Judge Savior Saviour Redeemer Creator Rock Shepherd Name Sea Law Scripture Scriptures Gentiles Hades Sheol Hell Feast Tent Ark Presence Urim Thummim Asherah Baal Baals".split())


def nkey(w):
    w = re.sub(r"[^a-z]", "", w.lower())
    w = re.sub(r"(ites|ite|s|ians|ian|ish)$", "", w)
    w = w.replace("ph", "f").replace("j", "i").replace("y", "i").replace("k", "c").replace("q", "c").replace("z", "s").replace("h", "")
    w = re.sub(r"(.)\1", r"\1", w)
    return w


def same(a, b):
    ka, kb = nkey(a), nkey(b)
    return ka == kb or (len(ka) >= 3 and ka[:3] == kb[:3]) or difflib.SequenceMatcher(None, ka, kb).ratio() >= 0.72


def cmd_names(keys, ct, kjv, bsb, here):
    lower = collections.Counter()
    for t in (ct, kjv, bsb):
        for k in keys:
            lower.update(re.findall(r"\b[a-z]{2,}\b", t[k]))
    def names(s):
        s = re.sub(r"\[|\]", "", s)
        out = []
        for m in re.finditer(r"\b[A-Z][a-z]+(?:-[A-Za-z]+)*\b", s):
            w = m.group(0)
            if w in STOP or lower[w.lower()] >= 3: continue
            out.append(w)
        return out
    n = 0
    for k in keys:
        a, b, c = names(ct[k]), names(kjv[k]), names(bsb[k])
        miss = [x for x in b if any(same(x, y) for y in c) and not any(same(x, y) for y in a)]
        extra = [x for x in a if not any(same(x, y) for y in b) and not any(same(x, y) for y in c)]
        if miss or extra:
            n += 1
            print(f"{here[k]} | lacks {sorted(set(miss))} | only here {sorted(set(extra))}")
    print(n, "verses")


def cmd_length(keys, ct, kjv, bsb, here):
    wc = lambda s: len(re.findall(r"[A-Za-z']+", re.sub(r"\[|\]", "", s)))
    n = 0
    for k in keys:
        a, b, c = wc(ct[k]), wc(kjv[k]), wc(bsb[k])
        lo, hi = min(b, c), max(b, c)
        if (lo >= 10 and a < 0.62 * lo) or (a >= 12 and a > 1.6 * hi):
            n += 1
            print(f"{here[k]} | CT {a} words, KJV {b}, BSB {c}\n   CT: {ct[k][:260]}\n   BSB: {bsb[k][:260]}")
    print(n, "verses")


if __name__ == "__main__":
    data = load()
    {"numbers": cmd_numbers, "names": cmd_names, "length": cmd_length}[sys.argv[1]](*data)
