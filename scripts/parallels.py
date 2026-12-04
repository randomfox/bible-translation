"""Find near-parallel verses: two verses whose source text is almost the same, and show how each is translated.

  python3 -I scripts/parallels.py            writes results/near-parallels.md and prints a summary
  python3 -I scripts/parallels.py --stats    prints the counts only

A pair is "near-parallel" when the Hebrew or Greek of two verses shares at least 75% of its words in order
(identical verses included). For each pair the script compares the two English verses. Where the English differs
much more than the source does, the same words have probably been translated two ways; those pairs are listed
first, with the source words that differ and both translations (differing English words in bold).
"""
import collections, difflib, re, sys, unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
C, T = ROOT / "data" / "chapters", ROOT / "data" / "translation"
MIN_WORDS, MIN_SRC, MAX_BUCKET = 6, 0.75, 30


def strip(s):
    s = "".join(ch for ch in unicodedata.normalize("NFD", s) if not unicodedata.combining(ch))
    return s.lower().replace("ς", "σ")


def src_words(s):
    s = re.sub(r"\[Q:[^\]]*\]", " ", s).replace("(K)", " ")
    s = strip(s).replace("־", " ")
    s = re.sub(r"[^\w\s]", " ", s)
    return [w for w in s.split() if w not in ("פ", "ס")]


def eng_words(t):
    return re.sub(r"[^\w\s']", " ", t.lower()).split()


def load():
    V = []  # (group, code, ref, source words, english, raw source)
    for b in sorted(d for d in C.iterdir() if d.is_dir()):
        num, code = b.name.split("_", 1)
        n = int(num)
        grp = "OT" if n <= 39 else "NT" if n <= 66 else "AP"
        if grp == "AP":
            continue
        for f in sorted(b.glob("*.src.txt")):
            tf = T / b.name / f.name.replace(".src.txt", ".txt")
            tr = dict(l.split("\t", 1) for l in tf.read_text(encoding="utf-8").splitlines() if "\t" in l) if tf.exists() else {}
            for line in f.read_text(encoding="utf-8").splitlines():
                r, _, s = line.partition("\t")
                r = r.split(" ")[0]
                w = src_words(s)
                if len(w) >= MIN_WORDS and r in tr:
                    V.append((grp, code, r, w, tr[r], s))
    return V


def pairs(V):
    idx = collections.defaultdict(list)
    for i, v in enumerate(V):
        w = v[3]
        for k in {(v[0],) + tuple(w[j:j + 3]) for j in range(len(w) - 2)}:
            idx[k].append(i)
    share = collections.Counter()
    for k, ids in idx.items():
        if 1 < len(ids) <= MAX_BUCKET:
            for a in range(len(ids)):
                for b in range(a + 1, len(ids)):
                    share[(ids[a], ids[b])] += 1
    out = []
    for (a, b), n in share.items():
        wa, wb = V[a][3], V[b][3]
        if n < 0.4 * (min(len(wa), len(wb)) - 2):
            continue
        sm = difflib.SequenceMatcher(None, wa, wb, autojunk=False)
        rs = sm.ratio()
        if rs < MIN_SRC:
            continue
        ea, eb = eng_words(V[a][4]), eng_words(V[b][4])
        re_ = difflib.SequenceMatcher(None, ea, eb, autojunk=False).ratio()
        out.append((a, b, rs, re_, sm))
    return out


def mark(a, b):
    """Both English verses with the words that differ in bold."""
    wa, wb = a.split(), b.split()
    na, nb = [re.sub(r"[^\w']", "", w.lower()) for w in wa], [re.sub(r"[^\w']", "", w.lower()) for w in wb]
    sm = difflib.SequenceMatcher(None, na, nb, autojunk=False)
    oa, ob = [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op == "equal":
            oa += wa[i1:i2]; ob += wb[j1:j2]
        else:
            if i2 > i1: oa.append("**" + " ".join(wa[i1:i2]) + "**")
            if j2 > j1: ob.append("**" + " ".join(wb[j1:j2]) + "**")
    return " ".join(oa), " ".join(ob)


def src_diff(sm, wa, wb):
    da, db = [], []
    for op, i1, i2, j1, j2 in sm.get_opcodes():
        if op != "equal":
            if i2 > i1: da.append(" ".join(wa[i1:i2]))
            if j2 > j1: db.append(" ".join(wb[j1:j2]))
    return "; ".join(da) or "—", "; ".join(db) or "—"


NAMES = None


def name(code):
    global NAMES
    if NAMES is None:
        import json
        NAMES = {x["dir"].split("_", 1)[1]: x["name"] for x in json.loads((ROOT / "data" / "books.json").read_text())}
    return NAMES.get(code, code)


def main():
    V = load()
    P = pairs(V)
    same = [p for p in P if p[2] == 1.0]
    near = [p for p in P if p[2] < 1.0]
    GAP = 0.10
    gap = [p for p in P if p[2] - p[3] >= GAP]
    print(f"{len(V)} verses; {len(P)} parallel pairs (source >= {MIN_SRC:.0%} the same): {len(same)} identical, {len(near)} near.")
    print(f"English differs noticeably more than the source in {len(gap)} pairs.")
    if "--stats" in sys.argv:
        return
    order = {v[1]: i for i, v in reversed(list(enumerate(V)))}
    groups = collections.defaultdict(list)
    for q in P:
        a, b = q[0], q[1]
        groups[(V[a][1], V[b][1])].append(q)
    md = ["# Near-parallel verses", "",
          "Pairs of verses whose Hebrew or Greek is the same or nearly the same, and how each is translated. "
          "Made by `scripts/parallels.py`; rerun it after changing the translation.", "",
          f"- {len(P):,} pairs share at least {MIN_SRC:.0%} of their source words in order: {len(same)} identical in the source, {len(near)} nearly so.",
          f"- In {len(P) - len(gap):,} of them the English matches about as closely as the source does.",
          f"- In {len(gap)} the English differs noticeably more than the source (by {GAP:.0%} or more). Those are listed below.", "",
          "A listed pair is not necessarily a fault. Where the source words differ, the English should differ too, and a "
          "command (\"you shall make\") and its fulfilment (\"he made\") are rightly worded differently. The pairs to "
          "look at are those where the source is the same and the English is not.", "",
          "For each pair: the share of source words in common, the source words that differ (unpointed), and both "
          "translations with the differing English words in bold.", "",
          "## Where the parallels are", "",
          "| Books | Pairs | English differs more than the source |", "|---|---|---|"]
    keys = sorted(groups, key=lambda k: (order[k[0]], order[k[1]]))
    for k in keys:
        g = groups[k]
        n = sum(1 for q in g if q[2] - q[3] >= GAP)
        if len(g) >= 5 or n:
            md.append(f"| {name(k[0])} and {name(k[1])} | {len(g)} | {n} |" if k[0] != k[1] else f"| within {name(k[0])} | {len(g)} | {n} |")
    md += ["", "## Pairs where the English differs more than the source", ""]
    for k in keys:
        g = sorted((q for q in groups[k] if q[2] - q[3] >= GAP), key=lambda q: (q[0], q[1]))
        if not g:
            continue
        md += [f"### {name(k[0])} and {name(k[1])}" if k[0] != k[1] else f"### Within {name(k[0])}", ""]
        seen = {}
        for a, b, rs, re_, sm in g:
            key = (a, V[b][4])
            if key in seen:
                md[seen[key]] += f", {V[b][2]}"
                continue
            da, db = src_diff(sm, V[a][3], V[b][3])
            ma, mb = mark(V[a][4], V[b][4])
            ra, rb = f"{name(V[a][1])} {V[a][2]}", f"{name(V[b][1])} {V[b][2]}"
            md.append(f"**{ra} and {rb}**")
            seen[key] = len(md) - 1
            md += ["", f"Source {rs:.0%} the same" + ("." if rs == 1 else f"; differing words: {da} / {db}."), "",
                   f"- {V[a][1]} {V[a][2]}: {ma}", f"- {V[b][1]} {V[b][2]}: {mb}", ""]
    (ROOT / "results" / "near-parallels.md").write_text("\n".join(md), encoding="utf-8")
    print("wrote results/near-parallels.md", len(md), "lines")


if __name__ == "__main__":
    main()
