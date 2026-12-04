"""Mark the words of Jesus in the translation, for red-letter display.

The translation's own quotation marks decide where each speech starts and ends. Who is speaking is taken from the
World English Bible, whose USFM edition marks the words of Jesus (\\wj): a quotation is His when its words match the
WEB's marked words in the same verses better than the WEB's other words. The KJV's marking is a second opinion for
the review list. A speech within a speech, such as Paul quoting Jesus, is found the same way inside the outer one.

Inputs: bible.sqlite; the eBible.org USFM editions of the WEB and KJV in cache/sources/usfm/eng-web and eng-kjv
(https://ebible.org/Scriptures/eng-web_usfm.zip, eng-kjv_usfm.zip).
Output: data/words_of_jesus.tsv, one row per marked stretch: ref (this translation's numbering), start, end
(character offsets into the verse text) and the words themselves. results/words-of-jesus.md lists where the result
differs from the WEB or the KJV, for review. OVERRIDES below records the decisions made on that review.
"""
import collections, re, sqlite3, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import usfm  # noqa: E402

NT = range(40, 67)
# Decisions from reviewing results/words-of-jesus.md: ref -> True (all of the verse's quotations are His),
# False (none are), or a list of exact substrings that are His.
OVERRIDES: dict[str, object] = {
    # "Stop weeping ... asleep" shares no word with the WEB's "Don't weep. She isn't dead, but sleeping."
    "LUK 8:52": ['"Stop weeping,"', '"she has not died but is asleep."'],
}

WORD = re.compile(r"[a-z]+")
STOP = set("the a an and of to in that is was be it for on with as by he she they them his her their i you we me my our "
           "us him its this which who not are were from at so but or have has had will shall all".split())


def words(s):
    return [w for w in WORD.findall(s.lower().replace("’", "'")) if w not in STOP]


def marks(text):
    """The quotation marks in a verse: (offset, char, opening?). Apostrophes inside words are left out.

    Marks are read in runs, such as ."'" closing three speeches at once or "' opening two. A run opens when it
    follows a space, a dash, a bracket or the start of the verse and comes before a word; otherwise it closes.
    """
    out = []
    i = 0
    while i < len(text):
        if text[i] not in "\"'":
            i += 1
            continue
        j = i
        while j < len(text) and text[j] in "\"'":
            j += 1
        before = text[i - 1] if i else " "
        after = text[j] if j < len(text) else " "
        if j - i == 1 and text[i] == "'" and before.isalpha() and after.isalpha():
            i = j
            continue  # don't, Father's
        opening = (i == 0 or before in " —-([") and (after.isalnum() or after in "[—.…")
        out += [(k, text[k], opening) for k in range(i, j)]
        i = j
    return out


SUSPECT = []


def quotes(run):
    """The quotations in a run of verses, nested: [(segments, inner)] where segments is [(key, start, end)] and inner
    is the same for the quotations inside it.

    Quotations nest double, single, double. A new paragraph of an open speech repeats its open marks ("'I know..."),
    which continue it rather than opening a new quotation. A closing mark that matches nothing open is a possessive (the prophets') and is skipped.
    """
    root = []
    stack = []  # [(char, segments, inner, start_in_current_verse)]
    for key, text in run:
        for frame in stack:
            frame[3] = 0
        skip = 0
        for i, ch, opening in marks(text):
            if skip:
                skip -= 1; continue
            if opening:
                # A new paragraph of an open speech repeats the open marks from the outermost one in: " or "'.
                open_chars = [f[0] for f in stack]
                if ch in open_chars:
                    run_ = "".join(open_chars[open_chars.index(ch):])
                    if text.startswith(run_, i):
                        skip = len(run_) - 1
                        if i > 0 and text[:i].rstrip().endswith((",", ":")):
                            SUSPECT.append((key, i))  # 'said to him, "...' while a speech is open: a missing close?
                        continue
                if stack and stack[-1][0] == ch:
                    continue
                stack.append([ch, [], [], i])
            elif stack and stack[-1][0] == ch:
                ch_, segs, inner, a = stack.pop()
                segs.append((key, a, i + 1))
                (stack[-1][2] if stack else root).append((segs, inner))
        for frame in stack:
            frame[1].append((key, frame[3], len(text)))
    while stack:  # unclosed at the end of the book
        ch_, segs, inner, a = stack.pop()
        SUSPECT.append((segs[0][0], -1))
        (stack[-1][2] if stack else root).append((segs, inner))
    return root


def main():
    db = sqlite3.connect(ROOT / "bible.sqlite")
    codes = {i: c for i, c in db.execute("select id, code from books")}
    verses = collections.OrderedDict()
    for b, c, v, t in db.execute("select book_id, chapter, verse, text from verses where book_id >= 40 order by 1, 2, 3"):
        verses[(b, c, v)] = t
    kjv_of = collections.defaultdict(list)
    for b, c, v, kc, kv in db.execute("select book_id, chapter, verse, kjv_chapter, kjv_verse from verse_map where book_id >= 40"):
        kjv_of[(b, c, v)].append((kc, kv))

    web_raw = {}

    def marked(path, italic):
        out = {}
        for b, c, v, t, sp in usfm.read_dir(ROOT / path, italic):
            if b >= 40:
                if "web" in path:
                    web_raw[(b, c, v)] = (t, sp)
                red = " ".join(t[a:z] for a, z in sp)
                rest = "".join(ch if not any(a <= i < z for a, z in sp) else " " for i, ch in enumerate(t))
                out[(b, c, v)] = (collections.Counter(words(red)), collections.Counter(words(rest)))
        return out

    web = marked("cache/sources/usfm/eng-web", False)
    kjv = marked("cache/sources/usfm/eng-kjv", True)

    def vote(segments):
        """How many of the segments' words the WEB marks as Jesus's, and how many it doesn't."""
        his = other = 0
        for key, a, z in segments:
            red, rest = collections.Counter(), collections.Counter()
            for kc, kv in kjv_of[key]:
                r, o = web.get((key[0], kc, kv), (collections.Counter(), collections.Counter()))
                red += r; rest += o
            for w in words(verses[key][a:z]):
                if red[w] > 0:
                    his += 1; red[w] -= 1
                elif rest[w] > 0:
                    other += 1; rest[w] -= 1
        return his, other

    def web_order(key, k_th):
        """Whether the WEB's k-th opening quotation mark in this verse starts words of Jesus, when the WEB verse has
        as many opening marks as this translation's verse; None when the two can't be lined up."""
        if len(kjv_of[key]) != 1:
            return None
        kc, kv = kjv_of[key][0]
        t, sp = web_raw.get((key[0], kc, kv), ("", []))
        opens = [i for i, ch in enumerate(t) if ch == "“"]
        ours = [i for i, ch, o in marks(verses[key]) if o and ch == '"']
        if len(opens) != len(ours) or k_th >= len(opens):
            return None
        return any(a <= opens[k_th] < z for a, z in sp)

    def decide(segments):
        key, a, _ = segments[0]
        ours = [i for i, ch, o in marks(verses[key]) if o and ch == '"']
        if a in ours:
            by_order = web_order(key, ours.index(a))
            if by_order is not None and len(segments) == 1:
                return by_order
        his, other = vote(segments)
        return his > other

    spans = collections.defaultdict(list)
    for b in NT:
        run = [(k, t) for k, t in verses.items() if k[0] == b]
        for segs, inner in quotes(run):
            if decide(segs):
                for key, a, z in segs:
                    spans[key].append((a, z))
                continue
            # not His as a whole: a quotation of His may be inside it (Paul quoting Jesus)
            for isegs, _ in inner:
                h, o = vote(isegs)
                if h > o:
                    for key, a, z in isegs:
                        spans[key].append((a, z))

    for ref, rule in OVERRIDES.items():
        code, cv = ref.split(" "); c, v = map(int, cv.split(":"))
        key = (next(i for i, x in codes.items() if x == code), c, v)
        t = verses[key]
        if rule is True:
            spans[key] = [(0, len(t))]
        elif rule is False:
            spans.pop(key, None)
        else:
            spans[key] = [(t.index(s), t.index(s) + len(s)) for s in rule]

    rows = []
    for key in verses:
        for a, z in sorted(spans.get(key, [])):
            t = verses[key]
            while a < z and t[a] == " ": a += 1
            while z > a and t[z - 1] == " ": z -= 1
            if z > a:
                rows.append((key, a, z, t[a:z]))
    with open(ROOT / "data/words_of_jesus.tsv", "w") as fh:
        fh.write("ref\tstart\tend\twords\n")
        for (b, c, v), a, z, s in rows:
            fh.write(f"{codes[b]} {c}:{v}\t{a}\t{z}\t{s}\n")

    # Review: verses where this marking and the WEB's or the KJV's disagree about whether Jesus speaks.
    ours = {k for k, *_ in rows}
    def theirs(src):
        return {k for k in verses if any(src.get((k[0], kc, kv), ({},))[0] for kc, kv in kjv_of[k])}
    w, k = theirs(web), theirs(kjv)
    by_book = collections.Counter(codes[x[0]] for x in ours)
    lines = ["# Words of Jesus: review", "",
             "Made by `scripts/words_of_jesus.py`. The translation's quotation marks set where each speech starts and "
             "ends; the World English Bible's red-letter marking says who is speaking. These are the verses where the "
             "result and the WEB or the KJV disagree about whether Jesus speaks in the verse at all.", "",
             f"Verses with words of Jesus: {len(ours):,} (WEB {len(w):,}, KJV {len(k):,}). By book: "
             + ", ".join(f"{b} {n}" for b, n in by_book.items()) + ".", ""]
    for title, keys in (("Marked here, not by the WEB", ours - w), ("Marked by the WEB, not here", w - ours),
                        ("Marked by the KJV only", (k - w) - ours), ("Marked here and by the WEB, not by the KJV", (ours & w) - k)):
        lines += [f"## {title} ({len(keys)})", ""]
        for key in sorted(keys):
            lines.append(f"- **{codes[key[0]]} {key[1]}:{key[2]}** {verses[key]}")
        lines.append("")
    (ROOT / "results/words-of-jesus.md").write_text("\n".join(lines))
    print(lines[4])
    for key, i in SUSPECT:
        print("check quotation marks:", codes[key[0]], f"{key[1]}:{key[2]}", "unclosed at end of book" if i < 0 else verses[key][max(0, i - 40):i + 30])
    for l in lines:
        if l.startswith("## "): print(l)


if __name__ == "__main__":
    main()
