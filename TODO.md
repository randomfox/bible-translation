# Still to do on the Claude Translation

Open items after the review against the source texts (December 2026). The account of what was done is in
[results/fidelity-review.md](results/fidelity-review.md); the logs are `results/review-corrections.tsv` and
`results/review-notes.tsv`. Tick an item off here when it is finished.

## Decisions for the owner

- [ ] **Borrowed wording.** Most of the New Testament and much of the Old Testament (Deuteronomy onward) follow the
      ESV closely; 1 Esdras, 2 Esdras 1–4, Wisdom, Baruch and 1–4 Maccabees follow the NRSV or RSV. This was judged
      from memory. First measure it (the ESV and NRSV are not in the repository, so fetching them needs an OK), then
      decide what to do with the passages that are too close.
- [ ] **Contradictions between passages still in the text** (`SOURCE-DISCREPANCY` in the notes). The choice of
      text is now the translator's, so judge these the same way. A manuscript reading would resolve Numbers 2:14
      (Deuel, as at 1:14 and in many manuscripts), 2 Samuel 8:4 (the figures of 1 Chronicles 18:4, with the
      Septuagint and 4QSam-a), 1 Kings 5:6 (4,000 stalls, as 2 Chronicles 9:25) and 1 Chronicles 11:20–21 with 2
      Samuel 23:18–19 ("thirty", with the Syriac). The others have no variant that settles them: Numbers 3:39;
      8:24; Deuteronomy 10:6; Judges 4:11; 2 Samuel 24:1; 1 Kings 7:15; 15:14; 16:8; 22:50; 2 Kings 1:17; 8:25;
      15:30; 25:8; 1 Chronicles 23:3; 2 Chronicles 13:2; Jeremiah 32:12; Acts 22:9; 1 Corinthians 10:8; Isaiah
      7:14 with Matthew 1:23; Micah 5:1 with Matthew 2:6.
- [ ] **Tobit.** The translation follows Brenton's shorter form of the book. The longer form (Sinaiticus), which
      modern versions translate, is generally thought the older. Changing would mean retranslating the book.
- [ ] **Number style.** Digits in much of 2 Chronicles and in Numbers 31, words elsewhere. Pick one.

## Follow-through on changes already made

- [ ] **New differences from the BSB and KJV.** About 190 verses stay on the stated source after the second
      look. Notes that became moot were removed, but those verses were not compared afresh, so where the BSB
      follows the Septuagint and the translation no longer does there may be a difference with no note. Compare
      them again with `scripts/bsb.py diff`.
- [ ] **Restored readings with no KJV note.** 45 of the 81 readings put back on the evidence have no KJV note; some agree
      with the KJV and need none (Hebrews 2:9; 2 Kings 12:22), the others should have one: Judges 9:29; 1 Samuel 20:25; 2 Samuel 13:16, 15:20; 1 Kings 6:8; 2 Kings
      12:22; 1 Chronicles 4:3, 4:13, 9:41, 15:18, 24:23; 2 Chronicles 8:16, 32:22; Ezra 10:6; Job 9:19; Psalms
      68:29; Isaiah 7:11, 49:17, 51:19; Jeremiah 15:14, 41:9, 46:17; Ezekiel 8:2, 42:4; 1 Timothy 4:10; Hebrews
      2:9; 1 Maccabees 2:42, 6:38; 2 Maccabees 5:20, 15:22; 3 Maccabees 1:16, 3:14, 5:8; 4 Maccabees 1:7, 1:26,
      5:4, 7:23, 8:1, 9:2, 9:6, 9:8, 10:15, 12:12, 16:3, 17:16. Check each and write the notes.
- [ ] **Apocrypha notes against the KJV.** Corrections to Brenton's Greek in 3 and 4 Maccabees, Tobit and
      2 Maccabees were checked only for notes that quote changed wording, not for new differences.
- [ ] **Book summaries.** The "most important differences" items for removed notes were deleted or reworded. The
      rest of each summary's prose was not re-read; some sentences may still describe readings the text no longer has.
- [ ] **`results/kjv-comparison.html`.** Its tables and totals are regenerated from `results/stats.json`. Its
      hand-written sections (Contested readings, the list of twelve major differences, the closing assessment) were
      only spot-checked after 2 Samuel 21:19 and Proverbs 30:1 changed.
- [ ] **`results/capitalisation-review.md` and `results/words-of-jesus.md`.** Not re-read after about 920 capitals
      changed in the Apocrypha. Five verses are marked as words of Jesus by the WEB and not here.
- [ ] **The released pack in the app.** ct-67c025903301 was verified by checksum and by queries, not opened in
      Bible Reader. Open it on the emulator and on the phone, and confirm the phone took the 0.11.0 update.
- [ ] **1 Esdras 1:39** still says "when he began to reign"; the formula was aligned to "became king" only in Kings
      and Chronicles. Align the Apocrypha too, or leave it.
- [ ] **"The son of" and "son of".** Aligned only inside the verses touched by the near-parallel check, which left
      Isaiah 36–39 with "son of" beside "the son of" in the rest of Isaiah.

## Checks that deserve a second pass

- [ ] **The judgements about the text.** 81 readings were put back on the evidence and about 190 kept with the
      stated source (`grep "Reading chosen" results/review-corrections.tsv` lists the first group with its
      evidence; the report lists the chief ones kept). The evidence was cited from knowledge of the editions.
      Check each against a critical apparatus (BHS or BHQ, Nestle-Aland, Rahlfs or Göttingen).
- [ ] **The New Testament edition.** Four verses were re-judged against the SBL edition (Luke 24:47; Acts 7:46;
      1 Timothy 4:10; Hebrews 2:9). The other hundred or so places where the SBL and Nestle-Aland editions
      differ were kept with the SBL text after a scan of the list, not weighed one by one.
- [ ] **The 55 near-parallel pairs still listed** in `results/near-parallels.md`. The Kings, Chronicles and Isaiah
      pairs were examined one by one; the others (Psalms, Jeremiah, Ezekiel, the Gospels, the Epistles) only briefly.
- [ ] **Parallels the check cannot see.** `scripts/parallels.py` needs 75% of the source words in common and skips
      the Apocrypha. Not covered: looser parallels (much of the Synoptic Gospels, Psalm 14 and 53 where they
      diverge, Jude and 2 Peter), 1 Esdras beside Ezra, Nehemiah and 2 Chronicles (Greek beside Hebrew), and
      1 Maccabees beside 2 Maccabees.
- [ ] **Old Testament quotations in the New.** Never compared systematically. Psalm 110:1, Isaiah 7:14 and Micah 5:1
      were looked at; a few hundred others were not.
- [ ] **The comparison notes themselves.** About 2,300 KJV notes and 388 BSB notes were not re-read; only those tied
      to changed verses were corrected.
- [ ] **Evidence behind the 83 contested readings.** The citations were written from knowledge of the sources;
      only a few were checked against them.
- [ ] **The 209 explained words** (`data/glossary.tsv`): the notes, and the sizes and values they give.
- [ ] **English slips left by the smoothing pass.** A few turned up ("asked to Abraham"); search for more.
- [ ] **Quotation marks.** Deuteronomy's are inconsistent (the speech opened at 10:10 never closes). No check of
      balanced quotation marks has been run over the whole text, and the Isaiah 36–39 edits changed some.
- [ ] **Books read last and fastest.** 2 Esdras (from the Latin), Sirach (chapters 30–36 are in a different order in
      Brenton), and 4 Maccabees (Brenton's Greek is rough; at 1:20, 13:3, 13:17, 15:20, 15:24 and 18:19 the fuller
      text was kept) would repay a slower second reading.
- [ ] **Capitals where the referent is debatable.** The angel of Yahweh (lower case in Numbers 22, capital at
      Judges 6:21); Psalm 110:1 "my lord"; the man from the sea in 2 Esdras 13; "Who" for God in the mouth of
      Nicanor and the Rabshakeh.

## Never checked (needs a first pass)

The review read every verse against its source by eye. None of the following has been looked at as a question of
its own.

- [ ] **Well-known disputed readings where the translation has always followed its stated source.** The second look
      at the text covered only the places the review had changed. Never weighed: Genesis 4:8 (no "Let us go out
      to the field"); Deuteronomy 32:8 ("sons of Israel", where a Dead Sea Scroll and the Septuagint have "sons of
      God") and 32:43; 1 Samuel 10:27–11:1, 13:1 ("[number missing]") and 14:41; 2 Samuel 15:7 ("forty years") and
      24:13 ("seven years"); Psalm 145:13 (the missing line of the acrostic); Isaiah 53:11; Mark 1:1 (no "the Son of
      God") and 1:41 ("moved with anger"); John 1:18; Romans 5:1; Jude 5 ("Jesus"); 1 Corinthians 13:3 ("to be
      burned", with the SBL edition, where the Nestle-Aland text has "that I may boast"). A list of such places from a
      handbook of textual criticism would be the way to do this properly.
- [ ] **The Apocrypha against the critical Greek text as a whole.** Only the verses the review had changed were
      compared; everywhere else the translation still follows Brenton, whatever his text is worth there.
- [ ] **2 Esdras against a critical Latin text.** It follows the Clementine Vulgate's appendix.
- [ ] **Numbers, by machine.** Compare every number in each verse with the KJV and WEB (both are in the cache). The
      read-through checked numbers by eye only.
- [ ] **Proper names, by machine.** Compare the names in each verse with the KJV and WEB to catch a name dropped,
      added or swapped.
- [ ] **Dropped or added clauses, by machine.** Flag verses much shorter or longer than their source or the WEB.
- [ ] **Key theological words, by source word.** Only cultic Old Testament terms and *doulos* were counted. Not
      counted: *chesed* ("steadfast love" 197 times, "mercy" 258, "loving kindness" once), *nephesh*, *torah*,
      *dikaiosyne*, *hilasterion* ("propitiation" 3 times), *sarx*, *hagioi* ("saints" 63, "holy ones" 29), and
      Sheol (65), Hades (37), Gehenna (12) and "hell" (James 3:6; 2 Esdras 8:53).
- [ ] **The same person or place under different spellings** across the Old Testament, New Testament and Apocrypha.
- [ ] **Measures, money and times of day.** Whether each is kept (cubit, talent, third hour) or converted, and
      whether that is done the same way everywhere.
- [ ] **Written and read forms (ketiv and qere).** Which one the translation follows at each of the marked places.
- [ ] **"Shall" and "will".** 5,680 against 8,378, with no rule on record; the Kings and Isaiah parallels showed the
      same Hebrew rendered both ways.
- [ ] **Inclusive wording.** "Brothers and sisters" 4 times, "mankind" 54, "human beings" 29; no rule on record.
- [ ] **Quotation marks.** Eleven books have an odd number of double quotation marks (Exodus, Numbers, Joshua, Job,
      Isaiah, Daniel, Amos, John, Revelation, 2 Esdras, 1 Maccabees), so at least one is unpaired in each. Nested
      quotations are not styled alike (Exodus 20:2 opens with a double mark, Deuteronomy 5:6 with a single).
- [ ] **Spelling.** Three British spellings (Genesis 4:4, 4:5 "favour"; 13:5 "travelling") and two "lest"
      (Isaiah 27:3; Romans 11:25). A quick scan found no "behold", "thee", "LORD" or double spaces.
- [ ] **Verse numbering against the KJV.** The table that ties each verse to its KJV number (Hebrew numbering in the
      Psalms, Joel, Malachi; the shifted chapters of the Apocrypha) drives the app's comparison and links. Not audited.
- [ ] **Verses the SBL Greek leaves out** (Matthew 17:21 and the like): how each is shown, and whether alike.
- [ ] **Public statements.** The README, the comparison page ("translated afresh from the original languages") and
      the public-domain dedication have not been re-read in the light of the borrowed wording.
- [ ] **A reader other than the translator.** No person who reads Hebrew or Greek, and no independent second
      model, has read any of it.
- [ ] **Older app versions with the new packs.** Bible Reader 0.5.1 to 0.10.0 are offered packs that now carry extra
      tables; only 0.10.0 updating to 0.11.0 was tried.

## Inconsistent wording recorded and left

These do not change the meaning. Each is an `INCONSISTENT` line in `results/review-notes.tsv` with counts.

- [ ] *shofar*: "trumpet", "ram's horn" and "shofar" by book.
- [ ] *ger*: "foreigner", "sojourner", "alien", "stranger".
- [ ] *matstsevah*: "pillar", "standing stone", "sacred stone".
- [ ] *bene yisrael*: "Israelites" and "people of Israel", about equally.
- [ ] "fathers" and "ancestors", "brothers" and "kindred" (the second of each in the books that follow the NRSV).
- [ ] *gibborim*: "warriors" in 2 Samuel 23, "mighty men" in 1 Chronicles 11.
- [ ] *pathe* in 4 Maccabees: "passions" in chapter 1, "emotions" after.
- [ ] *mishkan*: "tabernacle" and "dwelling".
- [ ] "went in to" kept in six places where the rule says "slept with".
- [ ] El Shaddai written two ways; name meanings glossed in three verses of Genesis only.
- [ ] Names in 1 Esdras mix Hebrew and Greek forms.
- [ ] Matthew's fulfilment formula worded three ways.
- [ ] "O" in address kept in Isaiah 37, absent from the same prayer in 2 Kings 19.

## Tools

- `python3 -I scripts/parallels.py` rewrites `results/near-parallels.md`.
- `python3 -I scripts/review.py apply` takes `fix`, `sub`, `cap` and `note` lines on standard input and logs them.
- After any change to the text: `scripts/export.py`, `scripts/words_of_jesus.py`, `scripts/export.py` again,
  `scripts/check.py`, `scripts/report.py`, `scripts/compare_bsb.py`; then regenerate the tables in
  `results/kjv-comparison.html` from `results/stats.json` and add a `CHANGELOG.md` entry before a release.
