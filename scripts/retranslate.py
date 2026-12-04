"""Retranslating from the source, with the wording chosen on purpose and measured as it goes.

The first drafts reproduced the ESV (and in five Apocrypha books the NRSV) from the model's memory; see
results/borrowed-wording.md. This tool is for translating each chapter again from the Hebrew, Greek or Latin.

  retranslate.py show DIR CH [CH2]   the source, and the decisions already made for the chapter (readings chosen,
                                     comparison notes, review notes, parallel verses already retranslated)
  retranslate.py put DIR CH          stdin "c:v text" lines -> data/translation/DIR/CCC.txt, then the gate
  retranslate.py gate DIR CH         the gate alone
  retranslate.py fix DIR CH          stdin "c:v text" lines replace those verses; the gate reports on them only
  retranslate.py flag                stdin "K|B || CODE c:v || part of the old phrase || new phrase": updates the
                                     "mine" column of a comparison note (K = KJV, B = BSB)
  retranslate.py status              chapters done, and the figures so far

The gate measures each new verse against the wording it replaces (data/retranslate-base, the text as it stood before
the retranslation, which was 0.99 like the ESV), against the BSB, the KJV and the WEB, and against the ESV where a
sample chapter is in cache/. Likeness is the word-sequence ratio used in results/borrowed-wording.md. For scale it
prints how close the BSB and the WEB, two independent translations, stand to the old wording in the same chapter:
the new text should be no closer than they are. It also checks
the new chapter against the old one for slips: numbers, proper names, length, capital pronouns for God, words the
house style avoids, glossary words, and comparison notes whose quoted phrase is no longer in the verse.
"""
import difflib, json, re, sqlite3, statistics, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import crosscheck as X  # noqa: E402
import put as P  # noqa: E402

D = ROOT / "data"
OLD = ROOT / "cache/retranslate/old"
DONE = D / "retranslated.txt"
HIGH, MINW = 0.85, 7
STYLE = re.compile(r"\b(behold|lest|thus says|came to pass|answered and said|lifted up (?:his|her|their|my) (?:eyes|voice)|"
                   r"edge of the sword|verily|unto|thee|thou)\b", re.I)
PRON = re.compile(r"(?<=[a-z,;] )(He|Him|His|Himself|You|Your|Yours|Yourself|Me|My|Mine|Myself|Who|Whom|Whose)\b")


def W(s):
    s = re.sub(r"\[|\]", "", s.lower().replace("’", "'"))
    s = re.sub(r"\b(yahweh|jehovah) of (armies|hosts)\b", "lord of hosts", s)
    s = re.sub(r"\b(yahweh|jehovah)\b", "lord", s)
    return re.findall(r"[a-z']+", s)


def sim(a, b):
    return difflib.SequenceMatcher(None, W(a), W(b), autojunk=False).ratio()


def read(p):
    return dict(l.split("\t", 1) for l in p.read_text(encoding="utf-8").splitlines() if "\t" in l) if p.exists() else {}


def vpl(p):
    out = {}
    if Path(p).exists():
        for line in Path(p).read_text(encoding="utf-8-sig").splitlines():
            m = re.match(r"(\S+) (\d+):(\d+) (.*)", line)
            if m: out[(m[1], int(m[2]), int(m[3]))] = m[4]
    return out


def others(code):
    db = sqlite3.connect(ROOT / "bible.sqlite")
    bid = db.execute("select id from books where code=?", (code,)).fetchone()
    vm, kjv = {}, {}
    if bid:
        vm = {f"{c}:{v}": (code, kc, kv) for c, v, kc, kv in db.execute(
            "select chapter, verse, kjv_chapter, kjv_verse from verse_map where book_id=?", bid)}
        kjv = {(code, c, v): t for c, v, t in db.execute("select chapter, verse, text from kjv_verses where book_id=?", bid)}
    return vm, {"BSB": vpl(X.BSB), "KJV": kjv, "WEB": vpl(ROOT / "cache/sources/web/eng-web_vpl.txt")}


def esv(code, ch):
    for d in ("esv-sample", "nrsv-sample"):
        f = ROOT / "cache/sources" / d / f"{code}_{ch:03d}.json"
        if f.exists():
            return d[:-7].upper(), json.loads(f.read_text(encoding="utf-8"))
    return None, {}


def rows(kind, bdir, ch):
    f = D / ("compare" if kind == "K" else "compare_bsb") / bdir / f"{ch:03d}.tsv"
    if not f.exists(): return f, []
    return f, [l.split("\t") for l in f.read_text(encoding="utf-8").splitlines()[1:] if l.strip()]


def norm(s):
    return " ".join(re.sub(r"[^a-z0-9 ]", "", s.lower().replace("’", "'").replace("-", " ").replace("—", " ")).split())


def stale(mine, text):
    m = re.sub(r"\([^)]*\)", " ", mine)
    parts = [norm(x).strip() for x in re.split(r"\.\.\.|…|/| \| ", m)]
    t = norm(text)
    return any(p and p not in t for p in parts)


def glossary():
    f = D / "glossary.tsv"
    out = []
    for l in f.read_text(encoding="utf-8").splitlines()[1:]:
        p = l.split("\t")
        if len(p) >= 2:
            try: out.append((p[0], re.compile(r"(?<![\w-])(?:" + p[1] + r")(?![\w-])")))
            except re.error: pass
    return out


LOWER = None


def lower():
    """Words the old text has in lower case at least three times: not names when they open a sentence."""
    f = ROOT / "cache/retranslate/lower.json"
    if not f.exists():
        import collections
        c = collections.Counter()
        for p in OLD.glob("*/*.txt"): c.update(re.findall(r"\b[a-z]{2,}\b", p.read_text(encoding="utf-8")))
        f.write_text(json.dumps(sorted(w for w, n in c.items() if n >= 3)))
    return set(json.loads(f.read_text()))


def done():
    return set(DONE.read_text().split("\n")) - {""} if DONE.exists() else set()


def show(bdir, a, b):
    code = bdir.split("_", 1)[1]
    corr = [l.split("\t") for l in (ROOT / "results/review-corrections.tsv").read_text(encoding="utf-8").splitlines()[1:]]
    notes = [l.split("\t") for l in (ROOT / "results/review-notes.tsv").read_text(encoding="utf-8").splitlines()[1:]]
    pf = ROOT / "cache/retranslate/pairs.json"
    pairs = json.loads(pf.read_text()) if pf.exists() else {}
    dn = done()
    for ch in range(a, b + 1):
        print(f"## {bdir} {ch}")
        src = (D / "chapters" / bdir / f"{ch:03d}.src.txt").read_text(encoding="utf-8")
        print(P.strip(src), end="")
        out = []
        for kind in "KB":
            for r in rows(kind, bdir, ch)[1]:
                if len(r) >= 6: out.append(f"{kind} {r[0]} {r[1]}{r[2]} | {r[4]} | {r[5][:150]}")
        pre = f"{code} {ch}:"
        for r in corr:
            if r[0].startswith(pre) and re.search(r"Reading chosen|Restored|Hebrew|Greek|SBL|Latin|source|manuscript|Septuagint", r[3]):
                out.append(f"C {r[0][len(code)+1:]} | {r[2]} | {r[3][:150]}")
        for r in notes:
            if len(r) >= 3 and r[1].split(" [")[0].startswith(pre):
                out.append(f"N {r[0]} {r[1][len(code)+1:]} | {r[2][:200]}")
        old = read(OLD / bdir / f"{ch:03d}.txt")
        for ref, t in old.items():
            if "[" in t: out.append(f"BRACKETS {ref} | {t[:120]}")
        for ref in old:
            for q, s in pairs.get(f"{code} {ref}", []):
                qc, qr = q.split(" "); qd = next((d.name for d in (D / "translation").iterdir() if d.name.endswith("_" + qc)), None)
                qch = int(qr.split(":")[0])
                if qd and f"{qd} {qch:03d}" in dn:
                    out.append(f"P {ref} ~ {q} ({s:.2f}) | {read(D / 'translation' / qd / f'{qch:03d}.txt').get(qr, '')}")
        if out: print("-- kept decisions:\n" + "\n".join(out))


def gate(bdir, ch, quiet=False, only=None):
    global LOWER
    if LOWER is None: LOWER = lower()
    code = bdir.split("_", 1)[1]
    new, old = read(D / "translation" / bdir / f"{ch:03d}.txt"), read(OLD / bdir / f"{ch:03d}.txt")
    vm, oth = others(code)
    en, es = esv(code, ch)
    so, msgs = [], []
    per = {k: [] for k in oth}; pe = []
    gl = glossary()
    for ref, t in new.items():
        o = old.get(ref, "")
        s = sim(t, o); so.append(s); n = len(W(t))
        like = {"old": s} if s >= HIGH and n >= MINW else {}
        k = vm.get(ref)
        for name, d in oth.items():
            if k and k in d:
                x = sim(t, d[k]); per[name].append(x)
                if x >= 0.9 and n >= 8: like[name] = x
        if k and f"{k[1]}:{k[2]}" in es:
            x = sim(t, es[f"{k[1]}:{k[2]}"]); pe.append(x)
            if x >= HIGH and n >= MINW: like[en] = x
        if only is None:   # in a whole-chapter run list only the closest, the summary line counts the rest
            like = {a_: b_ for a_, b_ in like.items() if b_ >= (0.93 if a_ in ("old", "ESV", "NRSV") else 0.99) and n >= 9}
        if like and (only is None or ref in only): msgs.append(f"HIGH {ref} " + " ".join(f"{a_} {b_:.2f}" for a_, b_ in like.items()) + f" | {t}")
        na, nb = [x for x in X.numbers(t) if x >= 3], [x for x in X.numbers(o) if x >= 3]
        if na != nb: msgs.append(f"NUM {ref} new {na} old {nb}")
        nm = lambda s_: {w for w in re.findall(r"\b[A-Z][a-z]+(?:-[A-Za-z]+)*\b", re.sub(r"\[|\]", "", s_)) if w not in X.STOP}
        A, B = nm(t), nm(o)
        first = lambda s_: {w for w in re.findall(r'(?:^|[.!?:;,—] ?["\'(]*|^["\'(]+)([A-Z][a-z]+)', s_) if w.lower() in LOWER}
        miss = [w for w in B - first(o) if not any(X.same(w, y) for y in A) and w.lower() not in t.lower()]
        extra = [w for w in A - first(t) if not any(X.same(w, y) for y in B) and w.lower() not in o.lower()]
        if miss or extra: msgs.append(f"NAME {ref} lacks {sorted(miss)} only-new {sorted(extra)}")
        lo = len(W(o))
        if lo >= 8 and (n < 0.68 * lo or n > 1.5 * lo): msgs.append(f"LEN {ref} new {n} old {lo}")
        ca, cb = len(PRON.findall(t)), len(PRON.findall(o))
        if (ca == 0) != (cb == 0): msgs.append(f"CAP {ref} new {ca} old {cb} | {t}")
        m = STYLE.search(t)
        if m: msgs.append(f"STYLE {ref} '{m.group(0)}'")
        g = [term for term, rx in gl if rx.search(o) and not rx.search(t)]
        if g: msgs.append(f"GLOSS {ref} {g}")
        if t.count("[") != o.count("["): msgs.append(f"BRACKETS {ref}")
    for ref in old:
        if ref not in new: msgs.append(f"MISSING {ref}")
    for kind in "KB":
        for r in rows(kind, bdir, ch)[1]:
            if len(r) >= 6 and r[0] in new and stale(r[4], new[r[0]]): msgs.append(f"FLAG {kind} {code} {r[0]} | {r[4]}")
    scale = {}
    for name in ("BSB", "WEB"):
        xs = [sim(o, oth[name][vm[r]]) for r, o in old.items() if vm.get(r) in oth[name]]
        if xs: scale[name] = xs
    q = sum(t.count('"') for t in new.values())
    md = lambda xs: f"{statistics.median(xs):.2f}" if xs else "-"
    head = (f"{code} {ch}: {len(new)} verses | old median {md(so)}, >=.95 {sum(x >= .95 for x in so)}, >=.85 {sum(x >= .85 for x in so)}"
            + "".join(f" | {n} {md(v)}" for n, v in per.items()) + (f" | {en} {md(pe)}, >=.95 {sum(x >= .95 for x in pe)}" if pe else "")
            + (" | quotes odd" if q % 2 else "")
            + "".join(f"\n   for scale, {n} against the old wording: median {md(v)}, >=.95 {sum(x >= .95 for x in v)}, >=.85 {sum(x >= .85 for x in v)}" for n, v in scale.items()))
    if not quiet:
        print(head)
        if only is not None: msgs = [m_ for m_ in msgs if m_.split(" ")[1] in only or m_.split(" ")[0] == "FLAG" and m_.split(" ")[3] in only]
        if msgs: print("\n".join(msgs))
    return so, per, pe


def main():
    m, *a = sys.argv[1:]
    if m == "show":
        show(a[0], int(a[1]), int(a[-1]))
    elif m in ("put", "gate"):
        bdir, ch = a[0], int(a[1])
        if m == "put":
            sys.argv = ["put.py", "tr", bdir, str(ch)]
            P.main()
            d = done(); d.add(f"{bdir} {ch:03d}")
            DONE.write_text("\n".join(sorted(d)) + "\n")
        gate(bdir, ch)
    elif m == "fix":
        bdir, ch = a[0], int(a[1])
        f = D / "translation" / bdir / f"{ch:03d}.txt"
        cur = read(f); only = set()
        for line in sys.stdin.read().splitlines():
            if line.strip():
                ref, txt = line.strip().split(" ", 1)
                if ref not in cur: print("NO SUCH VERSE", ref); continue
                cur[ref] = txt.strip(); only.add(ref)
        f.write_text("".join(f"{r}\t{t}\n" for r, t in cur.items()), encoding="utf-8")
        gate(bdir, ch, only=only)
    elif m == "flag":
        for line in sys.stdin.read().splitlines():
            if not line.strip(): continue
            kind, ref, part, new = [x.strip() for x in line.split("||")]
            code, cv = ref.split(" "); ch = int(cv.split(":")[0])
            bdir = next(d.name for d in (D / "translation").iterdir() if d.name.endswith("_" + code))
            f, rs = rows(kind, bdir, ch)
            hit = [r for r in rs if r[0] == cv and norm(part) in norm(r[4])]
            if len(hit) != 1:
                print("NO SINGLE MATCH", line); continue
            hit[0][4] = new
            f.write_text(f.read_text(encoding="utf-8").splitlines()[0] + "\n" + "\n".join("\t".join(r) for r in rs) + "\n", encoding="utf-8")
        print("flags updated")
    elif m == "status":
        dn = sorted(done()); allso = []; alle = []
        for x in dn:
            bdir, ch = x.split(" ")
            so, per, pe = gate(bdir, int(ch), quiet=True); allso += so; alle += pe
        print(f"{len(dn)} chapters, {len(allso)} verses retranslated")
        if allso:
            print(f"against the old wording: median {statistics.median(allso):.2f}; >=0.95 in {100*sum(x>=.95 for x in allso)/len(allso):.0f}%; "
                  f"identical in {100*sum(x==1 for x in allso)/len(allso):.0f}%")
        if alle:
            print(f"against the ESV/NRSV sample ({len(alle)} verses): median {statistics.median(alle):.2f}; >=0.95 in "
                  f"{100*sum(x>=.95 for x in alle)/len(alle):.0f}%; identical in {100*sum(x==1 for x in alle)/len(alle):.0f}%")


if __name__ == "__main__":
    main()
