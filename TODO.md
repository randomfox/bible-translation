# Still to do on the Claude Translation

Open items after the review against the source texts (December 2026). The account of what was done is in
[results/fidelity-review.md](results/fidelity-review.md); the logs are `results/review-corrections.tsv` and
`results/review-notes.tsv`. Tick an item off here when it is finished.

## Decisions for the owner

- [ ] **Retranslation from the source (started 2026-12-04, at the owner's direction).** Each chapter is translated
      again from the Hebrew, Greek or Latin with the wording chosen on purpose, and measured as it goes
      (`scripts/retranslate.py`; the list of chapters done is `data/retranslated.txt`).
      **New Testament: done on 2026-12-04** (260 chapters, 7,942 verses). On the sampled chapters it is 0.72 like
      the ESV, where it was 1.00, and 1% of verses have the ESV's words in the same order, where 74% did; the BSB
      is 0.73 like the ESV on the same verses (`results/borrowed-wording.md`). The summaries, the notes, the
      red-letter table and the database follow the new text. Pushed and released on 2026-12-04 as
      `ct-df96d96bc689` (changelog entry 14).
      **Old Testament: done on 2026-12-08** (929 chapters, 23,213 verses), at the owner's word "now do the old
      testament". On the sampled chapters it is 0.77 like the ESV, where it was 0.96, and 5% of verses have the
      ESV's words in the same order, where 35% did; the BSB is 0.71 like the ESV on the same verses, and the new
      text is 0.77 like the BSB (`results/borrowed-wording.md`). The notes, the database and the reports follow
      the new text; 29 verses where the new wording had lost an earlier correction were put right. Released
      on 2026-12-08 after the second reading (changelog entry 15).
      **Second reading of the Old Testament: done on 2026-12-08**, at the owner's word "do the second
      reading". Every verse was read against the Hebrew or Aramaic and 110 verses were corrected: 54 in wording
      (21 sentence breaks at verse joins; 14 places where the new text had followed another reading without a
      note, put back to the Masoretic wording; 16 words supplied, dropped or softened; 3 house wordings) and 56
      capitals for pronouns that refer to God. None had reversed the sense. Two notes at Genesis 19:11 that no
      longer described a difference were removed, and three source notes were added or corrected (2 Samuel
      18:3, 2 Chronicles 20:1, Isaiah 16:4). The likeness figures did not move. Pushed and released on 2026-12-08 (changelog entry 15).
      **Apocrypha: retranslated between 2026-12-09 and 2026-12-10**, at the owner's word "now do the
      apocrypha". All 17 books (198 chapters, 6,396 verses) were translated again from Brenton's Greek, and
      2 Esdras from the Clementine Latin, with the same tool and checks. On the sampled chapters the likeness
      to the NRSV fell from 0.93 to 0.61, and verses at least 95% alike from 45% to 1%
      (`results/borrowed-wording.md`). Recorded readings were kept; 13 review notes that described the old
      wording were removed, and nine comparison notes had their quoted phrase brought into line with the text. Not yet
      pushed or released.
      **Second reading of the Apocrypha: done on 2026-12-11**, at the owner's word "Second reading". Every verse
      was read against the Greek, and 2 Esdras against the Clementine Latin, and 125 verses were corrected: 17 in
      2 Esdras that had followed a remembered reading instead of the Latin; about 21 sentence breaks at verse
      joins; 21 words supplied or dropped; about 39 wrong senses (as 4 Maccabees 9:2 and 9:6); 27 house wordings
      (δεσπότης as "Master", "fathers", "diadem", "firstfruits", lowercase "spirit"). Eleven source notes were
      added, five comparison notes had their quoted phrase updated, and the recorded reading at Sirach 43:26
      was kept. None reversed the sense. The likeness figures did not move. Not yet pushed or released.
      **Second reading of the New Testament: done on 2026-12-04.** Every verse was read against the Greek, in
      two rounds. First the 264 verses that agree least in content with both the BSB and the KJV, and 60 drawn at
      random: none reversed the sense, 15 were freer than the Greek and were tightened. Then the whole of the
      rest, Matthew to Revelation in order: 67 more verses were corrected (`results/review-corrections.tsv`).
      None reversed the sense. They were small things: a clause the Greek has and the English had dropped
      (Acts 13:27), a reading that followed another edition where no decision recorded it (Acts 28:13;
      Romans 10:5), phrases freer than the Greek (Acts 9:21; Romans 9:3; 1 Peter 1:20), a few that leaned on
      a familiar English wording (Romans 8:19, 12:2; Ephesians 6:12; Hebrews 11:1), and punctuation at verse
      ends. Where the reading met a recorded text decision, the decision was kept (Acts 7:46;
      1 Corinthians 13:3; John 20:31). Still not possible here: a reading by a person or an independent model,
      and measuring likeness to the NIV, NASB and other versions of which there is no copy.

- [ ] **Borrowed wording: decide what to do.** (The New Testament, the Old Testament and the Apocrypha have since been
      retranslated; what follows now applies only to the public statements.) Measured on 2026-12-04 (`results/borrowed-wording.md`): in a
      sample of a tenth of the Bible, 74% of New Testament verses and 35% of Old Testament verses have the same
      words in the same order as the ESV, and 93% and 56% are at least 95% alike; 1 Esdras and 1–4 Maccabees
      stand the same way to the NRSV. The cause was tested the same day: the model recalled the ESV; the source
      text does not force the wording (same file, "Why the wording matches"). Both versions are under
      copyright, and the text is published here as a fresh translation dedicated to the public domain. To decide: whether the repository, the released packs
      and the app's bundled text stay public meanwhile (owner, 2026-12-04: leave it up); whether to retranslate the
      Old Testament and the five Apocrypha books as the New Testament has been; and what the README, the comparison page and the licence should
      say.
- [ ] **Contradictions between passages still in the text** (`SOURCE-DISCREPANCY` in the notes). Those a
      manuscript reading could settle have been settled (Numbers 2:14; 2 Samuel 8:4, 21:8, 21:19, 23:18–19; 1
      Kings 5:6; 2 Chronicles 22:2, 36:9; Jeremiah 27:1). The others have no variant that settles them and stand
      as the sources have them: Numbers 3:39; 8:24; Deuteronomy 10:6; Judges 4:11; 2 Samuel 24:1; 1 Kings 7:15;
      15:14; 16:8; 22:50; 2 Kings 1:17; 8:25; 15:30; 25:8; 1 Chronicles 23:3; 2 Chronicles 13:2; Jeremiah 32:12;
      Acts 22:9; 1 Corinthians 10:8; Isaiah 7:14 with Matthew 1:23; Micah 5:1 with Matthew 2:6. Nothing to do
      unless the owner wants them harmonised.
- [ ] **Tobit.** The translation follows Brenton's shorter form of the book. The longer form (Sinaiticus), which
      modern versions translate, is generally thought the older. Changing would mean retranslating the book.
- [ ] **Number style.** Words everywhere in the Old Testament since the retranslation, except the measures in
      Ezekiel 40–48 (19 verses) and Daniel 8:14, where the comparison notes quote digits. Change those and
      their notes, or leave them.

## Follow-through on changes already made

- [ ] **New differences from the BSB.** On 2026-12-04 the verses kept on the stated source were screened by word
      overlap for places where the BSB sides with the other reading; 61 were read and 23 BSB notes written. The
      screen cannot see a difference that does not show in the words I had changed, so a full `scripts/bsb.py
      diff` of those chapters is still worth doing.
- [ ] **Apocrypha notes against the KJV.** Corrections to Brenton's Greek in 3 and 4 Maccabees, Tobit and
      2 Maccabees were checked only for notes that quote changed wording, not for new differences.
- [ ] **Book summaries.** The "most important differences" items for removed notes were deleted or reworded. The
      rest of each summary's prose was not re-read; some sentences may still describe readings the text no longer has.
- [ ] **`results/kjv-comparison.html`.** Its tables and totals are regenerated from `results/stats.json`. Its
      hand-written sections (Contested readings, the list of twelve major differences, the closing assessment) were
      only spot-checked after 2 Samuel 21:19 and Proverbs 30:1 changed.
- [ ] **`results/capitalisation-review.md` and `results/words-of-jesus.md`.** Not re-read after about 920 capitals
      changed in the Apocrypha. Five verses are marked as words of Jesus by the WEB and not here.
- [ ] **The released pack on the phone.** On the emulator (2026-12-04) Bible Reader 0.11.0 offered pack
      ct-40f755123ce3, installed it, showed What's new, and displayed the changed verses with their note
      markers. Not checked on the phone itself.
- [ ] **1 Esdras 1:39** still says "when he began to reign"; the formula was aligned to "became king" only in Kings
      and Chronicles. Align the Apocrypha too, or leave it.
- [ ] **"The son of" and "son of".** Aligned only inside the verses touched by the near-parallel check, which left
      Isaiah 36–39 with "son of" beside "the son of" in the rest of Isaiah.

## Checks that deserve a second pass

- [ ] **The judgements about the text.** 108 readings (81 put back, 27 newly chosen) rest on the evidence and about 190 kept with the
      stated source (`grep "Reading chosen" results/review-corrections.tsv` lists the first group with its
      evidence; the report lists the chief ones kept). The evidence was cited from knowledge of the editions.
      Check each against a critical apparatus (BHS or BHQ, Nestle-Aland, Rahlfs or Göttingen).
- [ ] **The New Testament edition.** Four verses were re-judged against the SBL edition (Luke 24:47; Acts 7:46;
      1 Timothy 4:10; Hebrews 2:9). The other hundred or so places where the SBL and Nestle-Aland editions
      differ were kept with the SBL text after a scan of the list, not weighed one by one.
- [ ] **The 41 near-parallel pairs still listed** in `results/near-parallels.md` (rerun on 2026-12-08 after the
      Old Testament was retranslated; all 41 were read and each has a real difference in the source).
- [ ] **Old Testament retranslation: places to look at again** (2026-12-08).
      *Readings.* The Masoretic wording was kept at Ezekiel 2:8, 11:15, 42:10 and 43:3 ("when I came to destroy
      the city"); Hosea 2:8 ("your way"), 6:5, 11:2 and 11:5; Zephaniah 3:8 ("to the prey"); Zechariah 5:6
      ("their appearance"), 6:11 ("a crown"), 6:13 and 14:5 ("with You"); Jeremiah 52:25 ("seven men", against
      "five" in 2 Kings 25:19); Deuteronomy 32:36; 2 Chronicles 16:3; Nehemiah 6:2; Job 23:2 and 26:9; Isaiah
      28:16 and 37:27; Jeremiah 51:5; Psalm 83:9. Weigh each as the disputed readings were weighed.
      *Parallels.* 1 Chronicles 11:22 with 2 Samuel 23:20; "Rephaim" in 1 Chronicles 20:4–8 against "giants" in
      2 Samuel 21; Psalm 2:2 with Acts 4:26; "O Yahweh" in Psalm 18 against 2 Samuel 22; 2 Kings 18:24 with
      Isaiah 36:9; the tune names at Psalm 56:1 and 60:1.
      *Names.* Name forms in Chronicles follow the Hebrew spelling there (Tiglath-pileser was put back);
      "Tahpanhes" at Ezekiel 30:18; "the lowland" where the earlier text had "Shephelah"; the Launderer's Field
      and the Washer's Field.
      *Style.* "lest" left at Deuteronomy 32:27 and Joshua 6:18; first-person oracles left without quotation
      marks (Isaiah 3:16–17, 26:1 on, Joel 2:25–4:21 and others); "who/whose" for God capitalised in some
      places and not in others; capital pronouns for the royal figure at Daniel 7:13–14, Micah 5:1–4 and
      Zechariah 9:9–10.
      *Notes.* The wording quoted in comparison notes was updated at 2 Samuel 8 and 10; 1 Kings 4, 5 and 10;
      1 Chronicles 29; 2 Chronicles 3; Ezra 2; Nehemiah 7; Job 33 and 40; Psalms 18 and 59; Proverbs 25;
      Ezekiel 30. Re-read those notes. The `SOURCE` notes for Old Testament verses (38) were not re-read
      against the new wording.
- [ ] **Stale quotations in New Testament book summaries** (found 2026-12-08, left from the New Testament
      retranslation): Mark ("friends"), 2 Corinthians ("all things"), Philemon ("receive him"), James
      ("Fervent"), 2 Peter ("burned up", three times), 1 Corinthians ("worldly"), Hebrews ("universe"),
      Revelation ("servants"; 22:19 "book"), Romans 1:1 ("servant"), 1 John 5:4 ("overcome"). Run
      `python3 -I cache/retranslate/sumstale.py both` and `sumstale2.py`.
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
- [ ] **Quotation marks: the rest.** `scripts/quotes.py` now walks each book, allowing a quotation inside a
      quotation and a running speech reopened at the start of a verse. It found two real faults, both mended
      (Amos 4:2–3; 2 Esdras 4:52), and two false alarms (Isaiah 7:9; Baruch 3:8). The check is lenient. Chapters
      with an odd number of marks still to be read by eye, most of them speeches that run across chapters:
      Exodus 20, 21, 23, 25, 27, 34, 35; Numbers 28; Joshua 24; Job 4, 6, 9, 13, 38, 40, 41; Isaiah 1; Daniel
      11; John 13–15; Revelation 1, 3, 22; 2 Esdras 1, 5, 9; 1 Maccabees 8, 10, 14. Deuteronomy's speech opened
      at 10:10 is still never closed, and nested quotations are not styled alike (Exodus 20:2 and Deuteronomy
      5:6).
- [ ] **Books read last and fastest.** 2 Esdras (from the Latin), Sirach (chapters 30–36 are in a different order in
      Brenton), and 4 Maccabees (Brenton's Greek is rough; at 1:20, 13:3, 13:17, 15:20, 15:24 and 18:19 the fuller
      text was kept) would repay a slower second reading.
- [ ] **Capitals where the referent is debatable.** The angel of Yahweh (lower case in Numbers 22, capital at
      Judges 6:21); Psalm 110:1 "my lord"; the man from the sea in 2 Esdras 13; "Who" for God in the mouth of
      Nicanor and the Rabshakeh.

## Never checked (needs a first pass)

The review read every verse against its source by eye. None of the following has been looked at as a question of
its own.

- [ ] **Disputed readings: the rest.** A first list of about forty well-known places was weighed on 2026-12-04
      and 27 verses changed (the report has the table). The list was made from memory. Work through a handbook
      of textual criticism for the remainder, and settle the ones weighed and left: Exodus 1:5; 1 Samuel
      10:27–11:1 and 13:1; Jeremiah 8:5 (the translation drops "Jerusalem" with the Septuagint and has no note);
      Habakkuk 1:12; Zechariah 12:10; Mark 1:41; 2 Peter 3:10.
- [ ] **The Apocrypha against the critical Greek text as a whole.** Only the verses the review had changed were
      compared; everywhere else the translation still follows Brenton, whatever his text is worth there.
- [ ] **2 Esdras against a critical Latin text.** It follows the Clementine Vulgate's appendix.
- [ ] **Key theological words, by source word.** Only cultic Old Testament terms and *doulos* were counted. Not
      counted in full: *chesed* (since the Old Testament was retranslated: "faithful love" in 183 verses,
      "loyal/loyalty" 17, "kindness" 15, "steadfast love" 3, "mercy" 1), *nephesh*, *torah*,
      *dikaiosyne*, *hilasterion* ("propitiation" 3 times), *sarx*, *hagioi* ("saints" 63, "holy ones" 29), and
      Sheol (65), Hades (38) and Gehenna (12); "hell" no longer occurs (2 Esdras 8:53 now has "Hades").
- [ ] **The same person or place under different spellings** across the Old Testament, New Testament and Apocrypha.
- [ ] **Measures, money and times of day.** Whether each is kept (cubit, talent, third hour) or converted, and
      whether that is done the same way everywhere.
- [ ] **Written and read forms (ketiv and qere).** Which one the translation follows at each of the marked places.
- [ ] **"Shall" and "will".** In the Old Testament now 209 against 7,713 ("will", "must" and "is to" are the
      rule since the retranslation). In the Apocrypha since their retranslation: "shall" 86 times.
- [ ] **Inclusive wording.** "Brothers and sisters" 4 times, "mankind" 54, "human beings" 29; no rule on record.
- [ ] **Spelling.** The British spellings in Genesis are gone since the retranslation. "lest" stands at
      Deuteronomy 32:27 and Joshua 6:18, where a comparison note quotes it. The Apocrypha have no "lest", "behold" or "unto" since their retranslation.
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

- [x] *shofar*: "ram's horn" throughout since the Old Testament was retranslated ("trumpet" is the metal trumpet).
- [ ] *ger*: "foreigner" in 58 verses, "sojourner" 14, "alien" 3, "stranger" 1.
- [ ] *matstsevah*: "standing stone", "pillar", "sacred stone".
- [x] *bene yisrael*: "Israelites" in 396 verses since the retranslation; "sons of Israel" 9, "people of Israel" 2.
- [ ] "fathers" and "ancestors", "brothers" and "kindred": the Old Testament now has "fathers" throughout, and so
      do the Apocrypha since their retranslation, bar "ancestors" 4 times and "kindred" twice.
- [ ] *chesed we'emet* worded in more than one way; *teraphim* "household gods" but "teraphim" at Ezekiel 21:26;
      "Brook of Egypt" and "Wadi of Egypt"; *peninim* "corals" but "pearls" at Job 28:18.
- [ ] *gibborim*: "warriors" in 2 Samuel 23, "mighty men" in 1 Chronicles 11.
- [ ] *pathe* in 4 Maccabees: "passions" in chapter 1, "emotions" after.
- [ ] *mishkan*: "tabernacle" and "dwelling".
- [ ] "went in to" kept at Genesis 6:4, Judges 15:1 and 2 Samuel 12:24; "go to her" at Deuteronomy 21:13 and 25:5.
- [ ] El Shaddai written two ways; name meanings glossed in three verses of Genesis only.
- [ ] Names in 1 Esdras mix Hebrew and Greek forms.
- [ ] Matthew's fulfilment formula worded three ways.
- [ ] "O" in address kept in Isaiah 37, absent from the same prayer in 2 Kings 19.

## Tools

- `python3 -I scripts/parallels.py` rewrites `results/near-parallels.md`.
- `python3 -I scripts/crosscheck.py numbers|names|length` lists verses whose numbers, names or length stand apart
  from both the KJV and the BSB. Run on 2026-12-04; rerun after large changes.
- `python3 -I scripts/review.py apply` takes `fix`, `sub`, `cap` and `note` lines on standard input and logs them.
- After any change to the text: `scripts/export.py`, `scripts/words_of_jesus.py`, `scripts/export.py` again,
  `scripts/check.py`, `scripts/report.py`, `scripts/compare_bsb.py`; then regenerate the tables in
  `results/kjv-comparison.html` from `results/stats.json` and add a `CHANGELOG.md` entry before a release.
