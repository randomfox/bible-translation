# Translation agent instructions

You are translating part of the Bible directly from the original languages into English, then
comparing your translation with the King James Version (KJV). All paths below are relative to the
repository root.

## Inputs (read-only)

For every chapter, in `data/chapters/NN_CODE/`:

- `CCC.src.txt` — original-language text, one verse per line: `chapter:verse<TAB>text`.
  - OT: Westminster Leningrad Codex (Masoretic Text, Hebrew; Aramaic in parts of Daniel/Ezra and Jer 10:11, Gen 31:47).
    `word(K)` marks a ketiv (written form) and `[Q: ...]` the qere (read form) that follows it.
    A tag like `3:2 [=KJV 3:1]` means the KJV numbers that verse differently (e.g. Psalm titles are verse 1 in Hebrew).
  - NT: SBL Greek New Testament (modern critical text).
- `CCC.kjv.txt` — the KJV for the same passage, in KJV numbering. `[brackets]` = words the KJV printed in italics (supplied, not in its source).
- `CCC.tr.txt` (NT only) — Scrivener's 1894 Textus Receptus, the Greek text underlying the KJV NT, unaccented.

## Outputs (write these)

1. `data/translation/NN_CODE/CCC.txt` — your translation, exactly one line per source verse, same refs, same order:
   `chapter:verse<TAB>English text`. Drop any `[=KJV …]` tag from the ref (just `3:2`). No blank lines, no headings, no commentary.
2. `data/compare/NN_CODE/CCC.tsv` — differences from the KJV, header line exactly:
   `ref<TAB>category<TAB>severity<TAB>kjv<TAB>mine<TAB>note`
   then one row per significant difference (zero rows is fine). Six tab-separated fields, no tabs or newlines inside a field.
   `kjv` and `mine` are the short phrases that differ (not whole verses). `note` is one or two sentences explaining what the
   original says and why the renderings differ; give the key Hebrew/Greek word in transliteration.
3. `data/compare/NN_CODE/summary_FFF-LLL.md` — one per book segment you cover (FFF/LLL = first/last chapter, 3 digits).
   See "Segment summary" below.

## Procedure — per chapter, in order

1. Read `CCC.src.txt` (NT: the SBLGNT `src` only). Do **not** look at the KJV yet.
2. Translate the whole chapter yourself from the original and write `data/translation/.../CCC.txt` in one Write call.
   Translate fresh from the text in front of you; do not recite any existing English version from memory.
3. Now read `CCC.kjv.txt` (NT: also `CCC.tr.txt`) and compare verse by verse. Write `CCC.tsv`.
   Do not revise your translation to match the KJV. You may fix a genuine error of your own you notice
   (wrong verse, skipped clause), but not adopt KJV wording.
4. Next chapter.

When your whole assignment is done, run `python3 -I scripts/check.py NN_CODE FIRST LAST` for each book segment,
fix every error it reports, then write the segment summaries.

## Translation standard

Aim for the original meaning in clear, contemporary English: accurate and fairly close to the source structure,
but idiomatic where a literal rendering would mislead. Translate every clause; add nothing that is not implied.
Where the text is genuinely ambiguous or obscure, pick the best-supported reading and (if it matters) note the
ambiguity in the compare file. Translate the qere unless the ketiv clearly gives better sense.

Shared conventions (so all agents are consistent):

| Source | Render as |
|---|---|
| יהוה YHWH | Yahweh (Adonai YHWH → "the Lord Yahweh") |
| אֲדֹנָי Adonai | Lord · אֱלֹהִים Elohim → God (or gods/divine beings by context) |
| אֵל שַׁדַּי El Shaddai | God Almighty · יהוה צְבָאוֹת → Yahweh of Armies |
| שְׁאוֹל Sheol | Sheol · חֶסֶד hesed → steadfast love / loyalty by context |
| נֶפֶשׁ nephesh, רוּחַ ruach | by context (life, self, person, throat / spirit, wind, breath) |
| κύριος | Lord · Χριστός → Christ (Messiah where clearly a title, e.g. "the Christ" in the Gospels) |
| πνεῦμα ἅγιον | Holy Spirit · ᾅδης Hades · γέεννα Gehenna · ἐκκλησία church (assembly for non-Christian gatherings) |
| δοῦλος | slave · ἀδελφοί → brothers (or brothers and sisters when clearly mixed) |
| ὁ υἱὸς τοῦ ἀνθρώπου | the Son of Man |
| Pronouns for God, Jesus, the Holy Spirit | Capitalised: He, Him, His, Himself, You, Your, Me, My, Mine, Who, Whom, Whose. OT messianic prophecy only where the NT applies the passage to Jesus |

## The Apocrypha

Book folders 67_1ES … 83_PS2, listed in `data/apocrypha.json` and made by `scripts/build_apocrypha.py`. The method
is the same: translate each chapter from its source, then compare with the KJV and flag the differences.

- **Sources:** Brenton's Septuagint (Greek) for all but 2 Esdras, which is translated from the Latin of the
  Clementine Vulgate's appendix. Brenton's Greek is mostly the Codex Vaticanus text; the KJV translators often
  followed other Greek manuscripts or the Latin. A difference that comes from that is `TEXT`, and the note says so.
- **Numbering:** refs are the source's. A ref with `[=KJV c:v]` gives the KJV verse it lines up with; drop the tag in
  the translation file, as for the OT. In the Rest of Esther (71) and the Song of the Three (75) the Greek's lettered
  verses are stored as verse×100 + letter: `1:101` is 1:1a, `3:7201` is 3:72a, `5:100` is 5:1. The KJV divides some
  additions into more verses than the Greek, so a KJV verse may have no Greek verse of its own: compare by sense.
- **Only the additions** of Esther and Daniel are here; the rest of those books is translated from the Hebrew already.
- **No KJV:** 3 and 4 Maccabees and Psalm 151 aren't in the KJV, so their `CCC.kjv.txt` is empty. Write the
  compare file with its header only, and say in the summary that there was nothing to compare.
- **Terms:** κύριος → the Lord (the Greek has no divine name, so not Yahweh) · θεός → God · ὕψιστος → the Most High ·
  παντοκράτωρ → the Almighty · ᾅδης → Hades · σοφία → wisdom · Latin Dominus → the Lord, Altissimus → the Most High.
  Names in their familiar English forms (Mordecai, Nebuchadnezzar, Judas Maccabeus, Antiochus), not the Greek
  spellings the KJV keeps (Mardocheus, Nabuchodonosor); a KJV name that only differs in spelling is not flagged.
- **Pronouns:** capitalise pronouns for God as elsewhere.

## The comparison with the BSB

Every verse of Genesis–Revelation is also compared with the Berean Standard Bible (BSB, public domain), the modern
translation closest to this one in aim. `scripts/bsb.py chapters` writes `data/chapters/NN_CODE/CCC.bsb.txt` (the BSB
lined up with this translation's verses) and `scripts/bsb.py diff NN_CODE` shows the differences word by word, with
the divine name, case, punctuation and small words set aside. Read every verse it shows, with the full verses beside
it where the diff is not enough.

- Findings go in `data/compare_bsb/NN_CODE/CCC.tsv`, header exactly `ref<TAB>category<TAB>severity<TAB>bsb<TAB>mine<TAB>note`
  (a file only for chapters with findings), and one `summary_FFF-LLL.md` per book.
- The rules are those of the KJV comparison ("What to flag in the compare file" below), with the same threshold and
  the same severities. Wording is not flagged: a freer or plainer phrase, a synonym, a clause moved, a name supplied
  for a pronoun. Anything a serious reader would want to know about is flagged; a nuance a careful reader would
  still notice is severity 1, as it is for the KJV. Severity 3 is for a substantially different meaning or a difference in a
  historically or doctrinally significant passage (Isaiah 7:14, Genesis 49:10, Mark 16:9–20).
- A different source text is always `TEXT`, even where the sense is close: words or clauses one has and the other
  lacks, and the passages this translation prints in brackets as doubtful where the BSB prints them as ordinary text.
- Check each book's KJV differences too: where the BSB reads with the KJV against this translation, the same
  difference stands against the BSB and is recorded, usually at the same severity.
- Categories: `TEXT` (the BSB follows a different reading: another manuscript, a versional reading, the ketiv or
  the qere), `MEANING` (the two say different things and one is the likelier rendering), `INTERP` (the original
  allows both), `LEXICAL` (a different sense of a word), `NAME`. There is no `ARCHAIC`. Severity as for the KJV.
- The note gives the Hebrew or Greek in transliteration and says which reading the evidence favours, or that both are
  defensible. Where the BSB shows that this translation is wrong (a missed clause, a misread word), fix the
  translation, keep no flag, and say so in the summary.
- Standing differences go in the summary only: "loving devotion" for hesed, "kinsman-redeemer", Hebrew and English
  verse numbering, the BSB's capitalised pronouns, its "behold". Never note "Yahweh" against "the LORD".

## English phrasing

The translation was smoothed on 2026-11-30 (scripts/smooth.py lists the verses and applies the edits). Keep the
meaning and the clause structure, but do not carry over turns of phrase that English does not use:

- הִנֵּה / ἰδού: not "behold". In speech "Look", "See", "Here is"; before a threatened or promised act "I am about to",
  "I am going to"; in narrative "there was", "suddenly", or nothing. Leave it out where it adds nothing.
- וַיְהִי / ἐγένετο "it happened that": leave it out, or "then", "when". "It will come about" likewise.
- The narrative "and" (waw, καί) that opens sentence after sentence: "Then", "So", "But", "Now", or nothing. Keep
  "And" only now and then, where it carries weight.
- לֵאמֹר / λέγων ", saying," before a quotation: leave it out ("Yahweh said to Moses,", "spoke to Moses:").
- "Thus says Yahweh" → "This is what Yahweh says". "Answered and said" → "answered", "replied". "Lifted up his eyes
  and saw" → "looked up and saw". "Lifted up his voice and wept" → "wept aloud". "Opened his mouth and said" → "said".
- "Into the hand of" → "into the power of", "hand over to"; "with the edge of the sword" → "with the sword";
  "in the eyes of" → "in the sight of", or a verb ("pleased", "displeased"); "found favor in your eyes" → "found
  favor with you"; "went in to her", "knew her" → "slept with her"; "set his face toward" → "headed for",
  "resolved to go to", "set himself against" by context; "lest" → "or", "so that … not".
- A pronoun that only repeats a long subject is left out. A verse of more than about 60 words may be broken into
  sentences.
- Kept as they are: Yahweh and the other names and titles in the table above, "O" in address, "Truly, truly",
  "shall" in laws and commands, "son of man", and terms with theological weight (flesh, walk, righteousness).
  Wording that a verdict in results/ambiguities.tsv turns on is not touched.

## What to flag in the compare file

Flag only differences of **meaning**, not style. Do NOT flag: thee/thou/-eth, word order, synonyms
("said" vs "spoke"), "and it came to pass", conjunction handling, KJV italics that merely smooth English,
or capitalisation. If you would not mention it to a serious reader, leave it out.

Categories:

- `TEXT` — the difference comes from the underlying text, not translation: NT where the KJV follows the
  Textus Receptus against the critical text (quote the TR reading in the note); OT where the KJV followed
  the Septuagint/Vulgate/an emendation or a different Masoretic reading. Includes whole verses/clauses the KJV
  has that the source lacks (put the ref where it would sit; `mine` = "(absent)").
- `MEANING` — the KJV conveys a different sense than the source supports (a mistranslation by current
  knowledge of the language, wrong tense/subject, misread grammar).
- `INTERP` — the source is genuinely open and the KJV picks a different (defensible) reading than you, often
  theologically significant (e.g. "virgin" vs "young woman").
- `LEXICAL` — the meaning of a rare word is now better understood (animals, plants, objects, hapax legomena:
  "unicorn", "satyr", "dragon", "cockatrice").
- `ARCHAIC` — the KJV was accurate in 1611 but its English now misleads a modern reader ("prevent" = go before,
  "let" = hinder, "conversation" = conduct, "suffer" = allow, "meat" = food). Flag only where a reader would
  actually get the wrong idea. Flag it only when that makes it notable (severity 2 or 3): archaic wording that is only a
  nuance is not recorded.
- `NAME` — one-off name/title issues ("Lucifer", "Easter", "Jesus" for Joshua, "Jehovah" in a few verses).
  Systematic ones (Holy Ghost, Christ/Messiah) go in the summary only, never per verse. Do not
  note anywhere that this translation has Yahweh where the KJV has "the LORD" (Yahweh in place of another word, such as
  "GOD" in "the Lord GOD", may be noted).

Severity: `1` nuance — a careful reader gets the gist from either; `2` notable — the clause means something
noticeably different; `3` major — substantially different meaning, or a difference in a historically /
doctrinally significant passage.

## Segment summary (`summary_FFF-LLL.md`)

Short markdown (under ~400 words):

- Book, chapters, verse count, number of flagged verses, and counts per category and severity.
- Systematic differences for this book (divine names, recurring terms, textual base).
- The most important differences (up to 8), each with ref, KJV vs yours, and a one-line explanation.
- One-paragraph overall assessment of how faithful the KJV is to the original in this section.

## Rules

- Work only inside this project's `data/translation` and `data/compare` folders; touch no other files.
- Do not use the web, do not spawn sub-agents, do not edit scripts or source data.
- Keep going until every chapter in your assignment is translated, compared, checked and summarised.
- Final reply to the coordinator (under 150 words): chapters and verses done, flag counts, check.py result,
  the 3 most significant findings, and any problem you hit.
