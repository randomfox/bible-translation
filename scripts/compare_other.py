#!/usr/bin/env python3
"""Compare the Claude translation with the other (Gemini) translation, the KJV and the BSB.

Serves a page on localhost that shows one column per translation, verse by verse,
for the chapters the other translation has done so far. Click a verse to read it
in context in every translation. The files are read on each request, so chapters
the other translation finishes while the server runs appear on reload.

    python3 scripts/compare_other.py            # http://localhost:8765
    python3 scripts/compare_other.py --port 9000
"""
import argparse
import json
import re
import webbrowser
from difflib import SequenceMatcher
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

ROOT = Path(__file__).resolve().parent.parent
BOOKS = json.loads((ROOT / "data/books.json").read_text())
APOCRYPHA = ROOT / "data/apocrypha.json"
if APOCRYPHA.exists():
    extra = json.loads(APOCRYPHA.read_text())
    if isinstance(extra, list):
        BOOKS += [b for b in extra if isinstance(b, dict) and "dir" in b]
BY_DIR = {b["dir"]: b for b in BOOKS}
OTHER = ROOT / "other-translation"
PAGE = Path(__file__).with_suffix(".html")

SOURCES = {
    "claude": lambda d, c: ROOT / "data/translation" / d / f"{c:03d}.txt",
    "other": lambda d, c: OTHER / d / f"{c:03d}.txt",
    "kjv": lambda d, c: ROOT / "data/chapters" / d / f"{c:03d}.kjv.txt",
    "bsb": lambda d, c: ROOT / "data/chapters" / d / f"{c:03d}.bsb.txt",
}


def read_chapter(path):
    """Return {ref: text} in file order, ref as 'ch:v'."""
    out = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            ref, sep, text = line.partition("\t")
            if sep:
                out[ref.strip()] = text.strip()
    return out


def words(text):
    text = text.replace("’", "'").replace("‘", "'")
    return re.findall(r"[a-z0-9']+", text.lower())


def similarity(a, b):
    if not a or not b:
        return None
    return round(SequenceMatcher(None, words(a), words(b), autojunk=False).ratio(), 3)


def ref_key(ref):
    c, _, v = ref.partition(":")
    try:
        return (int(c), int(re.match(r"\d+", v).group()))
    except (ValueError, AttributeError):
        return (9999, 9999)


def done_chapters():
    """[(dir, chapter)] the other translation has, in canonical order."""
    out = []
    for b in BOOKS:
        d = OTHER / b["dir"]
        if d.is_dir():
            for f in sorted(d.glob("[0-9][0-9][0-9].txt")):
                out.append((b["dir"], int(f.stem)))
    return out


NOTE_RE = re.compile(r"^(\d\d_[0-9A-Z]{3}) \([^)]*\) (\d+):(\d+)(?:[-–]\d+)? — (.*)$")


def other_notes():
    """{(dir, 'ch:v'): [note, ...]} from other-translation/NOTES.md."""
    notes = {}
    path = OTHER / "NOTES.md"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            m = NOTE_RE.match(line.strip())
            if m:
                notes.setdefault((m[1], f"{m[2]}:{m[3]}"), []).append(m[4])
    return notes


def chapter(d, c):
    texts = {k: read_chapter(f(d, c)) for k, f in SOURCES.items()}
    refs = sorted(set().union(*texts.values()), key=ref_key)
    notes = other_notes()
    rows = []
    for ref in refs:
        row = {"ref": ref, **{k: texts[k].get(ref) for k in SOURCES}}
        row["sim"] = similarity(row["claude"], row["other"])
        row["notes"] = notes.get((d, ref), [])
        rows.append(row)
    b = BY_DIR[d]
    return {"dir": d, "name": b["name"], "chapter": c, "rows": rows}


def index():
    chapters = done_chapters()
    out, sims = [], []
    for d, c in chapters:
        claude = read_chapter(SOURCES["claude"](d, c))
        other = read_chapter(SOURCES["other"](d, c))
        s = [similarity(claude.get(r), t) for r, t in other.items()]
        s = [x for x in s if x is not None]
        sims += s
        out.append({"dir": d, "name": BY_DIR[d]["name"], "chapter": c,
                    "verses": len(other), "sim": round(sum(s) / len(s), 3) if s else None})
    return {"chapters": out, "verses": sum(x["verses"] for x in out),
            "sim": round(sum(sims) / len(sims), 3) if sims else None}


def most_different(limit):
    rows = []
    for d, c in done_chapters():
        claude = read_chapter(SOURCES["claude"](d, c))
        other = read_chapter(SOURCES["other"](d, c))
        for ref, t in other.items():
            s = similarity(claude.get(ref), t)
            if s is not None:
                rows.append((s, d, c, ref))
    rows.sort()
    out = []
    for s, d, c, ref in rows[:limit]:
        row = {"dir": d, "name": BY_DIR[d]["name"], "chapter": c, "ref": ref, "sim": s}
        for k, f in SOURCES.items():
            row[k] = read_chapter(f(d, c)).get(ref)
        out.append(row)
    return {"rows": out}


class Handler(BaseHTTPRequestHandler):
    def send(self, body, ctype="application/json", code=200):
        data = body.encode() if isinstance(body, str) else body
        self.send_response(code)
        self.send_header("Content-Type", ctype + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        u = urlparse(self.path)
        q = {k: v[0] for k, v in parse_qs(u.query).items()}
        try:
            if u.path == "/":
                self.send(PAGE.read_text(encoding="utf-8"), "text/html")
            elif u.path == "/api/index":
                self.send(json.dumps(index()))
            elif u.path == "/api/chapter":
                d, c = q["book"], int(q["chapter"])
                if d not in BY_DIR:
                    raise KeyError(d)
                self.send(json.dumps(chapter(d, c)))
            elif u.path == "/api/different":
                self.send(json.dumps(most_different(int(q.get("limit", 100)))))
            else:
                self.send('{"error":"not found"}', code=404)
        except (KeyError, ValueError) as e:
            self.send(json.dumps({"error": str(e)}), code=400)

    def log_message(self, *args):
        pass


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://localhost:{args.port}/"
    print(f"Comparison at {url}  (Ctrl+C to stop)")
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
