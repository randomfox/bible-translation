# Changelog

What changed in each release of the Claude Translation. Each entry is a heading `## <number> · <date> · <title>`
followed by Markdown. `scripts/pack.py` puts the entries into the pack, and Bible Reader (0.10.0 and later) shows the
ones a reader hasn't seen when the Claude Translation is updated. Add a new entry at the top, with the next number,
before running `scripts/release.sh`.

## 16 · 2026-12-11 · Apocrypha translated afresh from the Greek and Latin

- All 17 books of the Apocrypha (198 chapters, 6,396 verses) were translated again, verse by verse, from the Greek,
  and 2 Esdras from the Latin, as the Old and New Testaments were. The earlier wording was often very close to
  existing English versions; the new wording is the translation's own (the measurements are in
  `results/borrowed-wording.md`).
- The meaning is meant to be the same. Every reading chosen earlier, every correction and every note was kept, and
  numbers, names and capital pronouns were checked by machine against the earlier text.
- Every verse was then read a second time against the Greek and Latin, and 125 verses were corrected. Eleven notes
  were added where the translation keeps a fuller or other reading than its Greek text. None had reversed the
  sense.
- The Old and New Testaments are unchanged.

## 15 · 2026-12-08 · Old Testament translated afresh from the Hebrew

- The whole Old Testament (929 chapters, 23,213 verses) was translated again from the Hebrew and Aramaic, verse by
  verse, as the New Testament was. The earlier wording was often very close to existing English versions; the new
  wording is the translation's own (the measurements are in `results/borrowed-wording.md`).
- The meaning is meant to be the same. Every reading chosen earlier, every correction and every note was kept, and
  numbers, names and capital pronouns were checked by machine against the earlier text.
- Every verse was then read a second time against the Hebrew, and 110 verses were corrected: 54 in wording and 56
  capitals for pronouns that refer to God. None had reversed the sense.
- The notes on the KJV and the BSB follow the new wording (2,097 and 403 differences).
- The New Testament and the Apocrypha are unchanged.

## 14 · 2026-12-04 · New Testament translated afresh from the Greek

- The whole New Testament (260 chapters, 7,942 verses) was translated again from the Greek, verse by verse. The
  earlier wording was often very close to existing English versions; the new wording is the translation's own
  (the measurements are in `results/borrowed-wording.md`).
- The meaning is meant to be the same. Every reading chosen earlier, every correction and every note was kept, and
  numbers, names and capital pronouns were checked by machine against the earlier text.
- Every verse was then read a second time against the Greek, and 82 verses were corrected. None had reversed the
  sense.
- The notes on the KJV and the BSB follow the new wording (2,098 and 404 differences).
- The Old Testament and the Apocrypha are unchanged.

## 13 · 2026-12-04 · Notes completed

- Every reading that differs from the KJV's or the BSB's text now has a note: 24 added for the KJV and 23 for the
  BSB (2,098 and 405 differences).
- Two unpaired quotation marks are mended (Amos 4:2–3; 2 Esdras 4:52).

## 12 · 2026-12-04 · More readings weighed; three checks by machine

- The best-known disputed readings were weighed where the translation had simply followed its source. It now reads
  with the older witnesses at 27 verses, among them Genesis 4:8 ("Let us go out to the field"), Deuteronomy 32:8
  ("the sons of God"), 1 Samuel 17:4 (Goliath is four cubits and a span), Psalm 145:13 (the missing line), Isaiah
  53:11 ("He shall see light"), Mark 1:1 ("the Son of God") and 1 Corinthians 13:3 ("that I may boast"). Each has
  a note giving the witnesses.
- Every verse's numbers, proper names and length were compared by machine with the KJV and the BSB. One slip was
  found and mended: Jeremiah 52:34 had lost "of Babylon".

## 11 · 2026-12-04 · Readings chosen on the evidence

- Where the ancient witnesses differ, each reading was judged again on its evidence instead of following one edition
  throughout. 81 verses went back to the better-attested reading: 58 in the Old Testament (for example
  1 Samuel 1:24, "a three-year-old bull", with the Septuagint and the Dead Sea Scrolls), 4 in the New (Hebrews 2:9,
  "by the grace of God") and 19 in the Apocrypha.
- Proverbs 30:1 reads "I am weary, O God" again.
- The notes on the KJV and the BSB explain each of these readings (2,056 and 398 differences).

## 10 · 2026-12-04 · Parallel passages read alike

- Where two passages have the same Hebrew, they now have the same English: Isaiah 36–39 beside 2 Kings 18–20,
  Chronicles beside Samuel and Kings, and the building of the tabernacle beside its instructions. About 150 verses
  were aligned.
- Isaiah 36:5 and 37:18 now follow Isaiah's own Hebrew where they had followed the wording of Kings.

## 9 · 2026-12-03 · Checked against the Hebrew, Greek and Latin

- Every verse was read again beside its source text. About 350 verses were corrected where the wording had drifted
  from the source, and pronouns for God are now capitalised throughout the Apocrypha.
- The Old Testament follows the Masoretic Hebrew. It leaves it only where the Hebrew cannot be right, as at
  2 Chronicles 22:2, where Ahaziah is twenty-two, not forty-two. Eleven verses are read this way; in 2 Samuel 21
  the five sons are Merab's, and Elhanan strikes down the brother of Goliath.
- The same words now read the same from book to book: "forever", "Sabbath", the names of the feasts, and verses that
  are identical in Kings, Chronicles, Isaiah and the Psalms.
- The notes comparing the translation with the KJV and the BSB follow the corrected text (2,027 and 387 differences).
- The full account is in results/fidelity-review.md.

## 8 · 2026-12-02 · Unfamiliar words explained
Short notes on about 200 words a first-time reader may not know: measures and money (omer, cubit, shekel, denarius),
feasts and offerings, peoples and offices (Pharisees, centurion), places (Negev, Sheol) and objects (ephod, ark of the
covenant). In Bible Reader 0.11.0 and later the word has a dotted underline where it first comes up; tap it to read
the note. The notes are a reading aid, kept apart from the text, which is unchanged. Sizes and values are modern
estimates.

## 7 · 2026-12-01 · This changelog

- The Claude Translation now carries this list of changes. Bible Reader shows the new entries after each update, and
  all of them under About → What's new.
- The text is the same as in the previous release.

## 6 · 2026-12-01 · Differences from the Berean Standard Bible

- The translation is now compared with the BSB as well as the KJV, verse by verse in all 66 books and under the same
  rules: 422 recorded differences, 6 of them major and 50 notable, with a note on each and a summary for each book.
- Exodus 39:10–11 now name the breastpiece stones as 28:17–18 do.
- The notes on Yahweh standing where the KJV has "the LORD" are removed, and notes on archaic English are kept only
  where the old wording would mislead (20 notes).

## 5 · 2026-12-01 · Smoother English

- About 7,300 verses recast to drop Hebrew and Greek turns of phrase that English doesn't use: "behold", "and" opening
  sentence after sentence, ", saying," before quotations, "into the hand of", "lest". "Thus says Yahweh" now reads
  "This is what Yahweh says". The meaning is unchanged.
- The words of Jesus are marked again to match.

## 4 · 2026-11-30 · Contested readings reviewed

- The 83 contested readings were checked against the passage's context, how the earliest readers and translators
  took it, and how the same words are used in other writings of the period. Each note now gives that evidence.
- The wording changed in 13 verses: Psalm 10:3; 2 Esdras 6:49, 6:51 and 14:9; Judith 15:9 and 16:11; Prayer of
  Manasseh 1:8–9; Sirach 14:16, 14:20, 21:8, 24:14, 48:11 and 49:12.

## 3 · 2026-11-30 · The Apocrypha

- All 17 books: the 14 of the KJV of 1611, plus 3 and 4 Maccabees and Psalm 151. They are translated from Brenton's
  Greek (2 Esdras from the Latin) and compared with the KJV, with notes on the differences.

## 2 · 2026-11-29 · The words of Jesus in red

- The words of Jesus are marked for red-letter display: 2,064 stretches in 2,047 verses.
- Five speeches that ran on without a closing quotation mark are closed (Exodus 23:33, Nehemiah 9:37, Matthew 25:30,
  John 3:21, Revelation 18:20), and a nested quotation mark in Exodus 22:8 is fixed.

## 1 · 2026-11-28 · First release for Bible Reader

- Pronouns that refer to God, Jesus or the Holy Spirit are capitalised.
- Contested passages are marked, with a confidence level, the reasoning and the other possible meanings.
- Notes on passages that span several verses (Mark 16:9–20, John 7:53–8:11, Luke 22:43–44, 1 John 5:7–8) apply to
  every verse of the passage.
