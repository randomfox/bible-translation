#!/usr/bin/env python3
"""Compare the Claude translation with the other (Gemini) translation, the KJV and the BSB.

Serves a page on localhost that shows one column per translation, verse by verse,
for the chapters the other translation has done so far: the Claude third
translation, the released Claude text (data/translation), Gemini, the KJV and the
BSB. Click a verse to write a note on it underneath (or on a run of
verses): which translation to follow and how to change the Claude text. Notes are
saved to data/choices.tsv; "Export for Claude" writes them, with the five texts of
each passage, to results/choices-for-claude.md to hand back to Claude. The files
are read on each request, so chapters finished while the server runs appear on
reload.

    python3 scripts/compare_other.py            # http://localhost:8765
    python3 scripts/compare_other.py --port 9000

The Claude 3rd column comes from claude-3rd-translation/ (<book>/<NNN>.txt with
"ch:v<TAB>text" lines) unless --claude-dir says otherwise.
"""
import argparse
import json
import re
import threading
import webbrowser
from datetime import datetime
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
CLAUDE_DIR = ROOT / "claude-3rd-translation"   # --claude-dir changes it (data/translation is the released text)
PAGE = Path(__file__).with_suffix(".html")
CHOICES = ROOT / "data/choices.tsv"
EXPORT = ROOT / "results/choices-for-claude.md"
CHOICE_COLS = ["book", "chapter", "verse", "end_verse", "choice", "note", "updated"]
CHOICE_NAMES = {"claude": "Claude 3rd", "claude2": "Claude 2nd", "other": "Gemini", "kjv": "KJV", "bsb": "BSB", "custom": "Other (see note)", "": "No choice"}
LOCK = threading.Lock()

SOURCES = {
    "claude": lambda d, c: CLAUDE_DIR / d / f"{c:03d}.txt",
    "claude2": lambda d, c: ROOT / "data/translation" / d / f"{c:03d}.txt",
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


def _esc(t):
    return t.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n")


def _unesc(t):
    return re.sub(r"\\(.)", lambda m: {"t": "\t", "n": "\n"}.get(m[1], m[1]), t)


def load_choices():
    """[{book, chapter, verse, end_verse, choice, note, updated}] in canonical order."""
    out = []
    if CHOICES.exists():
        lines = CHOICES.read_text(encoding="utf-8").splitlines()
        for line in lines[1:]:
            f = line.split("\t")
            if len(f) < len(CHOICE_COLS):
                continue
            r = dict(zip(CHOICE_COLS, f))
            r.update(chapter=int(r["chapter"]), verse=int(r["verse"]), end_verse=int(r["end_verse"]),
                     note=_unesc(r["note"]))
            out.append(r)
    order = {b["dir"]: i for i, b in enumerate(BOOKS)}
    out.sort(key=lambda r: (order.get(r["book"], 999), r["chapter"], r["verse"]))
    return out


def save_choices(rows):
    lines = ["\t".join(CHOICE_COLS)]
    for r in rows:
        lines.append("\t".join([r["book"], str(r["chapter"]), str(r["verse"]), str(r["end_verse"]),
                                r["choice"], _esc(r["note"]), r["updated"]]))
    tmp = CHOICES.with_suffix(".tmp")
    tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    tmp.replace(CHOICES)


def put_choice(q):
    """Add, replace or (when choice and note are both empty) remove the note starting at a verse."""
    d, c, v = q["book"], int(q["chapter"]), int(q["verse"])
    if d not in BY_DIR:
        raise KeyError(d)
    end = max(v, int(q.get("end_verse") or v))
    choice = q.get("choice") or ""
    if choice not in CHOICE_NAMES:
        raise ValueError(f"unknown choice {choice}")
    note = (q.get("note") or "").strip()
    with LOCK:
        rows = [r for r in load_choices() if not (r["book"] == d and r["chapter"] == c and r["verse"] == v)]
        if choice or note:
            rows.append({"book": d, "chapter": c, "verse": v, "end_verse": end, "choice": choice,
                         "note": note, "updated": datetime.now().isoformat(timespec="seconds")})
        save_choices(rows)
    return chapter_choices(d, c)


def chapter_choices(d, c):
    return [r for r in load_choices() if r["book"] == d and r["chapter"] == c]


def passage(r):
    texts = {k: read_chapter(f(r["book"], r["chapter"])) for k, f in SOURCES.items()}
    out = {}
    for k, t in texts.items():
        vs = [(ref, x) for ref, x in t.items()
              if ref_key(ref)[0] == r["chapter"] and r["verse"] <= ref_key(ref)[1] <= r["end_verse"]]
        out[k] = vs
    return out


def rel(path):
    try:
        return str(path.relative_to(ROOT))
    except ValueError:
        return str(path)


def label(r):
    v = f"{r['verse']}" if r["end_verse"] == r["verse"] else f"{r['verse']}–{r['end_verse']}"
    return f"{BY_DIR[r['book']]['name']} {r['chapter']}:{v}"


def export_markdown():
    rows = load_choices()
    out = [
        "# Translation choices for Claude",
        "",
        f"Made by `scripts/compare_other.py` on {datetime.now():%Y-%m-%d %H:%M} from `data/choices.tsv` "
        f"({len(rows)} passage{'' if len(rows) == 1 else 's'}).",
        "",
        f"For each passage below, revise the Claude translation in `{rel(CLAUDE_DIR)}/<book>/<chapter>.txt`. "
        "**Choice** names the translation whose rendering to follow (Claude 3rd = keep the third translation's text, Claude 2nd = the released text in `data/translation`); "
        "**Note** says what to change or why, and overrides the choice where they differ. Follow the "
        "rules in INSTRUCTIONS.md: the wording must still be a faithful rendering of the Hebrew or Greek, so "
        "say so if a requested change would not be, rather than making it. Gemini is the other translation "
        "in `other-translation/`.",
        "",
    ]
    for r in rows:
        out += [f"## {label(r)}", "", f"- **Choice:** {CHOICE_NAMES.get(r['choice'], r['choice'])}"]
        if r["note"]:
            note = r["note"].replace("\n", "\n  ")
            out.append(f"- **Note:** {note}")
        out.append(f"- **File:** `{rel(CLAUDE_DIR)}/{r['book']}/{r['chapter']:03d}.txt`")
        out.append("")
        for k, f in SOURCES.items():
            name = {"claude": "Claude 3rd (current)", "claude2": "Claude 2nd (released)", "other": "Gemini", "kjv": "KJV", "bsb": "BSB"}[k]
            text = " ".join(f"[{ref.split(':')[1]}] {t}" for ref, t in passage(r)[k]) or "(not available)"
            out.append(f"> **{name}:** {text}")
            out.append(">")
        out[-1] = ""
    md = "\n".join(out).rstrip() + "\n"
    EXPORT.write_text(md, encoding="utf-8")
    return md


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
    return {"dir": d, "name": b["name"], "chapter": c, "rows": rows, "choices": chapter_choices(d, c)}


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
    claude_done = sum(1 for d, c in chapters if SOURCES["claude"](d, c).exists())
    return {"chapters": out, "choices": len(load_choices()), "claude_dir": rel(CLAUDE_DIR),
            "claude_done": claude_done, "verses": sum(x["verses"] for x in out),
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
            elif u.path == "/api/choices":
                rows = load_choices()
                for r in rows:
                    r["name"] = BY_DIR[r["book"]]["name"]
                    r["label"] = label(r)
                    r["texts"] = {k: " ".join(f"[{ref.split(':')[1]}] {t}" for ref, t in v)
                                  for k, v in passage(r).items()}
                self.send(json.dumps({"rows": rows}))
            elif u.path == "/api/export":
                self.send(export_markdown(), "text/markdown")
            elif u.path == "/api/different":
                self.send(json.dumps(most_different(int(q.get("limit", 100)))))
            else:
                self.send('{"error":"not found"}', code=404)
        except (KeyError, ValueError) as e:
            self.send(json.dumps({"error": str(e)}), code=400)

    def do_POST(self):
        u = urlparse(self.path)
        try:
            body = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
            if u.path == "/api/choice":
                self.send(json.dumps({"choices": put_choice(body)}))
            else:
                self.send('{"error":"not found"}', code=404)
        except (KeyError, ValueError) as e:
            self.send(json.dumps({"error": str(e)}), code=400)

    def log_message(self, *args):
        pass


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--claude-dir", default="claude-3rd-translation",
                    help="folder of the Claude text, <book>/<NNN>.txt, relative to the repository "
                         "(default: claude-3rd-translation; data/translation is the released text)")
    ap.add_argument("--no-browser", action="store_true")
    args = ap.parse_args()
    global CLAUDE_DIR
    CLAUDE_DIR = (ROOT / args.claude_dir).resolve()
    if not CLAUDE_DIR.is_dir():
        ap.error(f"no folder {CLAUDE_DIR}")
    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    url = f"http://localhost:{args.port}/"
    print(f"Claude text from {rel(CLAUDE_DIR)}/")
    print(f"Comparison at {url}  (Ctrl+C to stop)")
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass


if __name__ == "__main__":
    main()
