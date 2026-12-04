"""Find unpaired double quotation marks. Speeches often run over several verses, so the check walks each book in
order and allows a quotation inside a quotation and a running speech reopened at the start of a verse, and reports a
closing mark with nothing open, a third level of opening marks, and speeches never closed.  python3 -I scripts/quotes.py [BOOK]"""
import re, sys
from pathlib import Path
T = Path(__file__).resolve().parent.parent / "data" / "translation"
only = sys.argv[1] if len(sys.argv) > 1 else None
total = 0
for b in sorted(d for d in T.iterdir() if d.is_dir()):
    code = b.name.split("_", 1)[1]
    if only and code != only: continue
    depth = 0; opened = []; out = []
    for f in sorted(b.glob("*.txt")):
        for line in f.read_text(encoding="utf-8").splitlines():
            ref, _, t = line.partition("\t")
            for m in re.finditer('"', t):
                i = m.start()
                before, after = t[i - 1] if i else " ", t[i + 1] if i + 1 < len(t) else " "
                opening = (before in " (—[‘'" or i == 0) and after not in " .,;:!?)"
                if opening:
                    if depth >= 1 and i == 0:
                        continue          # a new paragraph of a speech still running: reopened, as in print
                    if depth >= 2: out.append(f"{code} {ref}: a third opening mark; speeches opened at {opened[-2:]} are not closed")
                    depth += 1; opened.append(ref)
                else:
                    if depth == 0: out.append(f"{code} {ref}: closes with nothing open")
                    else: depth -= 1; opened.pop()
    if depth: out.append(f"{code}: {depth} speech(es) never closed, opened at {opened}")
    total += len(out)
    for o in out: print(o)
print(total, "places")
