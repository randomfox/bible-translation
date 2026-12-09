# Review of the Claude Translation against its source texts

Date: 2026-12-03. Scope: every verse of the 83 books (1,387 chapters, 37,551 verses).

## What was done

1. **Read-through.** Each chapter of the translation was read beside its source text: the Westminster Leningrad Codex
   (Hebrew and Aramaic) for the Old Testament, the SBL Greek New Testament, Brenton's Septuagint for the Apocrypha, and
   the Clementine Vulgate for 2 Esdras. `scripts/review.py` served the chapters in order and recorded every edit.
2. **Consistency pass.** Recurring terms were counted against the source words they render, and every pair of verses
   whose Hebrew or Greek is identical in two places was compared.
3. **Follow-through.** The database, the red-letter marking, the KJV and BSB comparison notes and the statistics were
   rebuilt from the corrected text. `scripts/check.py` reports no errors.

Every change is in [review-corrections.tsv](review-corrections.tsv) (reference, old wording, new wording, reason).
Everything noticed and left alone is in [review-notes.tsv](review-notes.tsv).

## Result in brief

- No doctrine-bearing mistranslation was found. The translation says what its sources say almost everywhere.
- About 1,520 changes were logged: about 920 capital letters for pronouns that mean God, about 240 alignments of
  wording, about 190 places brought to the stated source text and kept there after a second look, and about 190 other corrections of meaning,
  number, person or punctuation.
- 26 inconsistencies and 27 contradictions between passages are recorded below. The contradictions are in the
  source texts themselves.
- Five Apocrypha books follow the NRSV's wording nearly word for word (measured; see "Borrowed wording"). Most
  of the Old Testament and the New Testament followed the ESV's in the same way; the New Testament was
  retranslated from the Greek on 2026-12-04 and the Old Testament from the Hebrew by 2026-12-08.

## Corrections of meaning

A selection; the log has them all.

| Verse | Was | Now | Why |
|---|---|---|---|
| Genesis 45:19 | tell them to say, 'Do this | you are commanded to tell them, 'Do this | The Hebrew says "you are commanded". |
| Numbers 1:24–40 | head by head, every male from twenty | from twenty | The words are not in these verses' Hebrew. |
| Job 11:4 | clean in God's eyes | clean in Your eyes | Zophar quotes Job's words to God. |
| Psalm 90:10 | their span is but toil | their pride is but toil | The Hebrew word means pride. |
| Psalm 106:20 | exchanged the glory of God | exchanged their glory | The Hebrew has "their glory". |
| Song of Songs 3:6 | What is that coming up | Who is this coming up | The Hebrew asks "who". |
| Ezekiel 11:19 | put within them | put within you | The Hebrew has "you". |
| Matthew 19:29 | father or mother or children | father or mother or wife or children | The Greek has "or wife". |
| Mark 7:9 | to establish your tradition | to keep your tradition | The Greek text used reads "keep". |
| John 5:2; 19:13, 17, 20; 20:16 | in Aramaic | in Hebrew | The Greek says "in Hebrew". |
| 1 Corinthians 7:14 | because of her husband | because of the brother | The Greek says "the brother". |
| 1 Timothy 4:10 | we toil and strive | we toil and suffer reproach | The Greek text used reads "are reproached". |
| 1 Peter 2:13, 17 | the emperor | the king | The Greek word is "king". |
| Tobit 10:5 | Woe is me, my child, that I let you go | I care for nothing now, my child, since I let you go | Brenton's Greek says "I care for nothing". |
| 4 Maccabees 10:12 | they dragged in the fourth, who said | they dragged in the fourth, saying | The guards speak the next words, not the brother. |
| 4 Maccabees 5:24 | the only living God | the only God Who truly is | The Greek is "the God who is". |

## The text the translation follows

The translation had sometimes followed a reading from outside its stated source: the Septuagint, a Dead Sea Scroll or
a scholar's correction in the Old Testament; the Nestle-Aland edition instead of the SBL Greek in the New; the
critical Septuagint instead of Brenton's in the Apocrypha. Most of these came in with the English versions its
wording follows. This was settled in three steps.

1. **The read-through** moved about 270 such places to the stated source (165 in the Old Testament, 105 in the New,
   a score in the Apocrypha).
2. **On 2026-12-03 the user ruled** that the Masoretic Hebrew stands except where its wording is an obvious
   impossibility, and on 2026-12-04 applied that to three contradictions the translation had never harmonised.
   Eleven verses are read that way (table below).
3. **On 2026-12-04 the user left the choice of text to the translator's judgement**: "use your discretion as to which
   source text is most correct". Every one of the moves in step 1 was then judged again on its evidence. 81 went
   back to the reading the translation had before; the rest stay with the stated source.

**How each was judged.** A reading from outside the stated source was preferred where the stated text is not a
sentence or contradicts its context and an ancient witness has the sound reading; where a Dead Sea Scroll and the
Septuagint agree against the Masoretic text; where Jewish tradition itself records a scribal change; and, in the
Greek books, where the earliest manuscripts stand against the edition used. The stated source was kept where it makes
sense as it stands, where the other reading looks like a smoothing or a harmonising, and where the alternative is a
modern conjecture with no manuscript behind it. Each verse's evidence is given in the corrections log ("Reading
chosen on the evidence"). The evidence was cited from knowledge of the editions, not checked against an apparatus.

**Old Testament, 58 verses read against the Masoretic text:** Judges 9:29; 1 Samuel 1:24, 2:33, 3:13, 20:19, 20:25, 20:41, 22:14; 2 Samuel 12:14, 13:16, 13:39, 15:20; 1 Kings 6:8; 2 Kings 10:1, 12:22, 25:3; 1 Chronicles 4:3, 4:13, 8:29, 9:41, 15:18, 24:23; 2 Chronicles 6:42, 8:16, 20:2, 20:25, 24:25, 26:5, 32:22; Ezra 10:6, 10:38; Job 9:19; Psalms 24:6, 28:8, 36:2, 49:12, 59:10, 68:29; Proverbs 30:1; Ecclesiastes 2:25; Isaiah 7:11, 19:18, 21:8, 40:6, 45:2, 49:12, 49:17, 51:19, 66:19; Jeremiah 15:14, 23:33, 23:39, 25:38, 41:9, 46:17; Ezekiel 6:14, 8:2, 42:4.

**New Testament, 4 verses read against the SBL edition:** Luke 24:47; Acts 7:46; 1 Timothy 4:10; Hebrews 2:9. At Hebrews 2:9 the translation
has "by the grace of God" with Papyrus 46 and every major manuscript, where the SBL edition prints "apart from God".

**Apocrypha, 19 verses read with the critical Greek text against Brenton's:** 1 Maccabees 2:42, 6:38; 2 Maccabees 5:20, 15:22; 3 Maccabees 1:16, 3:14, 5:8; 4 Maccabees 1:7, 1:26, 5:4, 7:23, 8:1, 9:2, 9:6, 9:8, 10:15, 12:12, 16:3, 17:16. Tobit stays
with Brenton's form of the book throughout, because the other readings belong to a different ancient edition of Tobit.

**Kept with the stated source although often read otherwise**, among them: Deuteronomy 30:16; 1 Chronicles 4:17–18,
11:11, 11:20–21 (with 2 Samuel 23:18–19); 2 Chronicles 3:16, 30:21; Nehemiah 4:17; Job 33:16; Psalm 11:6, 60:6,
73:10, 107:3; Proverbs 13:15, 21:6, 26:23, 31:1; Ecclesiastes 8:10; Song of Songs 7:10; Isaiah 26:19, 51:6, 54:9;
Jeremiah 31:3, 46:15; Lamentations 3:22; Ezekiel 3:12, 28:3; Daniel 11:41; Amos 8:14; and, in the New Testament,
1 Corinthians 15:49, 2 Corinthians 1:12, Hebrews 12:3 and Revelation 15:3.

**The eleven verses the user ruled on:**

| Verse | Hebrew as it stands | Translation reads | Why the Hebrew cannot be right |
|---|---|---|---|
| 2 Chronicles 22:2 | forty-two years old | twenty-two years old | His father died at forty (21:20); 2 Kings 8:26 has twenty-two. |
| 2 Chronicles 22:6 | Azariah son of Jehoram | Ahaziah son of Jehoram | He is Ahaziah in every other verse of the chapter. |
| 2 Chronicles 20:1 | Ammonites, and with them some of the Ammonites | … some of the Meunites | The third people are the men of Mount Seir (20:10, 22–23). |
| 1 Chronicles 1:42 | the sons of Dishon: Uz and Aran | the sons of Dishan | Verse 41 has just given Dishon's sons (Genesis 36:28). |
| 1 Chronicles 6:13 | the firstborn Vashni, and Abijah | Joel his firstborn, the second Abijah | Samuel's firstborn is Joel in verse 18 and 1 Samuel 8:2. |
| 1 Chronicles 18:16 | Abimelech son of Abiathar | Ahimelech son of Abiathar | He is Ahimelech at 24:3, 6, 31 and 2 Samuel 8:17. |
| Jeremiah 27:1 | the reign of Jehoiakim | the reign of Zedekiah | Verses 3 and 12 and 28:1 place the word under Zedekiah. |
| Jeremiah 52:20 | bulls that were under the stands | bulls that were under the Sea, and the stands | The bulls stood under the Sea (1 Kings 7:25, 44). |
| 2 Samuel 21:8 | the five sons of Michal | the five sons of Merab | Michal had no child (6:23); Adriel's wife was Merab (1 Samuel 18:19). |
| 2 Samuel 21:19 | Elhanan struck down Goliath | Elhanan struck down the brother of Goliath | David kills Goliath in 1 Samuel 17; 1 Chronicles 20:5 has "the brother of Goliath". |
| 2 Chronicles 36:9 | Jehoiachin was eight years old | eighteen years old | 2 Kings 24:8 has eighteen; he had wives three months later (2 Kings 24:15). |

Where Brenton's printed Greek or the Clementine Latin is itself plainly miscopied, the translation's sensible reading
was left and the place noted (see "Oddities in the source texts").

## Capitals

The house rule capitalises pronouns for God, Jesus and the Holy Spirit. Much of the Apocrypha had them in lower case
(1 Esdras, 2 Esdras, Judith 15–16, Wisdom, Sirach, Baruch, 1–4 Maccabees); about 920 were corrected, and a search for
leftovers found none. Plural pronouns for God ("Let us make man") are lower case throughout, as before.

## Wording made consistent

- Spelling and capitals: "forever" (43 verses had "for ever"), "Sabbath" (40), "city of David" (7), "jubilee".
- Feast names: "Feast of Unleavened Bread / Weeks / Booths" everywhere (17 verses had "Festival" or "festival").
- Terms: "congregation" for *edah* in Exodus 12; "food offering" for *ishsheh* (13 verses); "pleasing aroma" (21);
  "ordinary work" (6); "cult prostitute" in Genesis 38; "rock hyrax"; "cypress" for *berosh* (8); "daughter of Zion".
- "Servant" for *doulos* in Matthew 8:9, 10:24–25 and 18:23–33, as in the other parables; Matthew 20:27 keeps "slave".
- The same Hebrew in two places now reads the same: Genesis 36 and 1 Chronicles 1; Joshua 15:16 and Judges 1:12;
  2 Samuel 22 and Psalm 18; 1 Kings 10 and 22 with 2 Chronicles 9 and 18; 2 Kings 18–19 and Isaiah 36–37; Ezra 2:36
  and Nehemiah 7:39; Psalm 60:8 and 108:8; the "high places" refrain in 2 Kings 12–15 (27 verses in all).
- Revelation 19–22 and Judith 15–16, each the work of a different hand, were aligned with the rest of their books.

## Near-parallel passages (added 2026-12-04)

The consistency pass above compared only verses whose source text is identical. A second check,
`scripts/parallels.py`, finds every pair of verses that share at least 75% of their Hebrew or Greek words in order
(1,362 pairs) and compares their English. In 128 pairs the English differed noticeably more than the source did.
After alignment 55 remain, and in those the source really differs or the sentence around the verse requires the
difference. The current list, with the differing source words and both translations, is in
[near-parallels.md](near-parallels.md).

About 150 verses were aligned:

- **Isaiah 36–39 with 2 Kings 18–20** (49 verses of Isaiah): one wording for the same Hebrew ("rely", "Judean",
  "Give instructions to your household"), keeping each place where Isaiah's Hebrew differs.
- **Chronicles with Samuel and Kings** (about 45 verses): Solomon's prayer and wealth, Rehoboam, Micaiah, the genealogies.
- **The tabernacle's building with its instructions** (Exodus 36–39 with 25–30, 20 verses): "gold rings", "gold
  molding", the lampstand, the curtains.
- **Recurring formulas**: "when he became king" (22 verses in Kings and Chronicles had "began to reign"; most are among the Chronicles verses counted above), "Yahweh
  said to Moses and Aaron", "the Jordan opposite Jericho", "die for his iniquity".

Two verses were corrected in meaning, both in Isaiah, where the wording had followed the parallel in Kings instead
of Isaiah's own Hebrew: 36:5 ("I say that your counsel and strength for war are only empty words"; it read "Do you
think that mere words are strategy and power for war?") and 37:18 ("all the lands and their own land"; it read
"all the nations and their lands"). At 39:2 "welcomed them gladly" became the plainer "was glad because of them".

Left as found and noted: numbers written as digits in much of 2 Chronicles, "the son of" against "son of" between
books, and Matthew's fulfilment formula, which follows the sentence it stands in.

## First passes run on 2026-12-04

**Three checks by script** (`scripts/crosscheck.py`), each comparing every verse of the 66 books with the KJV and the
BSB and listing only the verses where the translation stands apart from both.

- *Numbers.* 42 verses listed and read. None is a slip of the translation: most are a matter of wording ("on all
  fours", "sevenfold") or of where a verse is divided, and four are disputed readings, taken up below.
- *Proper names.* 274 verses listed; the 70 that involve a real person or place were read. One slip: Jeremiah 52:34
  had lost "of Babylon" ("by the king of Babylon"). The rest are names the other versions supply for clearness, or
  different English forms of one name.
- *Length.* 24 verses listed and read. All are differences in where a verse is divided; nothing was dropped or added.

**Well-known disputed readings where the translation had always followed its stated source.** A first list of some
forty was weighed, by the same tests as above. The translation now reads otherwise at 27 verses:

| Verse | Was | Now | Witnesses |
|---|---|---|---|
| Genesis 4:8 | Cain spoke to Abel | adds "Let us go out to the field." | Samaritan, Septuagint, Syriac, Vulgate |
| Genesis 47:21 | he moved them into the cities | he made them slaves | Samaritan, Septuagint |
| Numbers 2:14 | son of Reuel | son of Deuel | many manuscripts; 1:14 and three other places |
| Deuteronomy 32:8 | the sons of Israel | the sons of God | 4QDeut-j, Septuagint |
| Deuteronomy 32:43 | the short form | the fuller form ("Rejoice, O heavens, with Him") | 4QDeut-q, Septuagint; Hebrews 1:6 |
| Judges 16:13–14 | breaks off in mid-sentence | the sentence and the weaving completed | Septuagint |
| 1 Samuel 6:19 | seventy men, fifty thousand men | seventy men | a few manuscripts, Josephus |
| 1 Samuel 14:41 | "Give a perfect answer." | Saul's whole prayer, with Urim and Thummim | Septuagint |
| 1 Samuel 17:4 | six cubits and a span | four cubits and a span | 4QSam-a, Septuagint, Josephus |
| 2 Samuel 8:4 | 1,700 horsemen | 1,000 chariots, 7,000 horsemen | 4QSam-a, Septuagint; 1 Chronicles 18:4 |
| 2 Samuel 8:13 | Arameans | Edomites | manuscripts, Septuagint, Syriac; 1 Chronicles 18:12 |
| 2 Samuel 15:7 | forty years | four years | Lucianic Septuagint, Syriac, Vulgate, Josephus |
| 2 Samuel 23:18–19; 1 Chronicles 11:20–21 | chief of the three | chief of the thirty | two manuscripts, Syriac |
| 2 Samuel 24:13 | seven years of famine | three years | Septuagint; 1 Chronicles 21:12 |
| 1 Kings 5:6 | 40,000 stalls | 4,000 stalls | 2 Chronicles 9:25; some Septuagint manuscripts |
| Job 7:20 | a burden to myself | a burden to You | Septuagint; a scribal change by tradition |
| Psalm 145:13 | one line | the missing line of the acrostic added | 11QPs-a, Septuagint, Syriac |
| Isaiah 33:8 | cities are despised | witnesses are despised | great Isaiah scroll |
| Isaiah 49:24 | of a righteous man | of a tyrant | great Isaiah scroll, Syriac, Vulgate |
| Isaiah 53:11 | He shall see | He shall see light | three Isaiah scrolls, Septuagint |
| Ezekiel 45:5 | twenty chambers | cities to live in | Septuagint |
| Mark 1:1 | Jesus Christ. | Jesus Christ, the Son of God. | Vaticanus, Bezae and nearly all manuscripts |
| 1 Corinthians 13:3 | my body to be burned | my body so that I may boast | Papyrus 46, Sinaiticus, Alexandrinus, Vaticanus |

Weighed and left as they were: Exodus 1:5 (seventy); 1 Samuel 10:27–11:1 (the paragraph about Nahash found in one
Dead Sea Scroll) and 13:1 ("[number missing]"); Jeremiah 8:5; Habakkuk 1:12; Zechariah 12:10; Mark 1:41 ("moved with
anger", with the SBL edition); John 1:18 and 1:34; Romans 5:1; 2 Peter 3:10; Jude 5. This was a first list from
memory, not a complete one.

## Inconsistencies recorded and left

- **GEN 16:1.** shifchah/amah is "slave woman" for Hagar (16:1-8; 21:10-13) and at 30:3, but "female servant" for Zilpah and Bilhah (29:24, 29; 30:4-18; 30:43); eved is "slaves" at 12:16 and 20:14 and "servants" at 24:35 and 30:43. Same Hebrew words, same social status.
- **GEN 35:14.** matstsevah is "standing stone" at 28:18, 28:22, 31:13, 31:45-52 but "pillar" at 35:14 and 35:20, for the same kind of stone set up by the same man.
- **GEN 35:18.** The meaning of a name is added in quotation marks at 33:20 (El-Elohe-Israel), 35:8 (Allon-bacuth) and 35:18 (Ben-oni, Benjamin), though the Hebrew gives only the name; other names in Genesis (Beer-lahai-roi, Esek, Sitnah, Mahanaim, Peniel) stand without one.
- **GEN 17:1.** El Shaddai is "El Shaddai, God Almighty" (both the name and its translation) at 17:1 and 35:11, but "God Almighty" alone at 28:3; the convention is "God Almighty".
- **EXO 38:9.** The instructions (chapters 25-31) and the account of the work (chapters 35-40) repeat the same Hebrew but were translated separately: chatser is "court" in 27:9-19 and "courtyard" in 38:9-20 and 40:8, 33; qesot is "jars" at 25:29 and "jugs" at 37:16; "the work of an embroiderer" (26:36) and "embroidered work" (36:37); "settings of gold filigree" (28:11) and "gold settings" (39:6). The meaning is the same.
- **DEU 18:11.** ov and yidde'oni: "spirits of the dead ... spiritists" (Leviticus 19:31; 20:6), "a medium or a spiritist" (Leviticus 20:27), "a ghost or a familiar spirit" (Deuteronomy 18:11). The same pair of words each time.
- **1KI 21:21.** The phrase atsur we-azuv is "whether restricted or free" at 14:10 and "both bond and free" here; to be checked across Deuteronomy 32:36, 2 Kings 9:8 and 14:26.
- **2KI 9:8.** atsur we-azuv is "bond or free" here, a third wording beside 1 Kings 14:10 and 21:21.
- **MAT 24:45.** The Greek doulos was "slave" in Matthew 8:9, 10:24–25, 18:23–33 and 20:27 but "servant" in 13:27–28, 21:34–36, 22:3–10, 24:45–50 and 25:14–30, with no difference in the Greek. Resolved in the consistency pass: 8:9, 10:24–25 and 18:23–33 now say "servant"; 20:27 keeps "slave", where it stands against "servant" (diakonos) in 20:26. Across the New Testament doulos is "servant" about 95 times and "slave" about 24 times; the remaining "slave" verses are about slavery itself (1 Corinthians 7, Galatians 3–4, Ephesians 6, Colossians 3, Philemon, "slave and free" in Revelation) or contrast slave with son or servant (Mark 10:44, John 8:34–35, Romans 6).
- **1ES 5:9.** Names in the 1 Esdras lists follow the NRSV's mix of Hebrew-equivalent and Greek forms (Sheshbazzar for Samanassar, Hanani for Ananias) rather than Brenton's Greek spellings; the numbers were checked against Brenton and agree.
- **2ES 4:23.** Rule applied for capitals in 2 Esdras: pronouns are capitalised in God's own speech, in Ezra's prayers to the Most High and for "he/his" of the Most High; "you" said to the angel Uriel stays lower case even where the angel speaks in God's name.
- **2ES 5:38.** Capitals in the dialogues of 2 Esdras: where the speaker claims God's own acts (my judgment, the world created by me, my Son) or Ezra addresses him as "O Lord", pronouns are now capitalised; where Ezra says "my lord" to the angel they stay lower case.
- **2ES 13:3.** Pronouns for the man from the sea are left lower case in the vision (13:3-13) and capitalised in its interpretation, where he is called God's Son (13:26-52).
- **JDT 15:1.** Judith 15-16 reads as the work of a different hand from chapters 1-14 (Ozias, Asshur, "for ever", lower-case pronouns for God); aligned to the earlier chapters.
- **SIR 1:1.** Sirach is translated directly and literally from Brenton's Greek (it does not follow the NRSV), but with lower-case pronouns for God throughout, against the house rule; pronouns corrected verse by verse.
- **2MA 6:1.** The same Greek words (pateres, patrios, patroos) are "fathers" at 1:19, 1:25, 3:24 but "ancestors" from 4:15 on (6:1, 6:6, 7:2, 7:8, 7:24, 7:30, 7:37, 8:15, 8:19). Meaning unaffected.
- **4MA 1:1.** The key word pathe is "passions" in 1:1-20 (and 7:10, 7:18) but "emotions" from 1:21 onward. Same Greek word throughout the book's argument; meaning unaffected.
- **GEN 23:4.** ger (a foreigner living among the people) has four renderings across the Old Testament: "foreigner" about 48 times, "sojourner" 17, "(resident) alien" 7, "stranger" 1. Meaning unaffected; left.
- **GEN 28:18.** matstsevah across the Old Testament: "pillar" 17 times, "standing stone" 14, "sacred stone/pillar" 3. Left: the sense shifts between a memorial stone and a pagan cult object, but the choice does not follow that line consistently.
- **JOS 6:4.** shofar has three renderings by book: "trumpet" 28 times (mostly Joshua 6 and Judges 7), "ram's horn" 15 (Samuel and Kings), and the Hebrew word itself, "shofar", 18 (Jeremiah, Ezekiel, Joel, Amos, Zephaniah, some Psalms and Isaiah). "Trumpet" also renders chatsotsrah, the metal trumpet. Left, because the glossary explains "shofar" and Joshua 6 combines the terms.
- **EXO 1:1.** bene yisrael: "Israelites" about 289 times and "people of Israel" about 268, with "sons of Israel" 18 and "children of Israel" 14; the choice varies by book and sometimes within a book (Exodus 1-23 against 24-40). Meaning unaffected; left.
- **2KI 17:13.** avot is "fathers" about 353 times in the Old Testament and "ancestors" 27. In the Apocrypha the Greek pateres is "fathers" 47 times and "ancestors" 27 (mostly 1 Esdras, Judith, 1 and 2 Maccabees), and adelphoi is "kindred" 23 times against "brothers" 103; the "ancestors/kindred" wording comes with the books that follow the NRSV. Meaning unaffected; left.
- **EXO 25:9.** mishkan is "tabernacle" 96 times and "dwelling (place)" 6. Left: the six are mostly poetry, where "dwelling" is the natural word.
- **NUM 22:23.** Pronouns for the angel of Yahweh are lower case in Numbers 22:22-35 ("his sword", "before me") but capitalised at Judges 6:21 ("His hand"). Left as found: whether the angel is to be identified with Yahweh is a question of interpretation.
- **GEN 16:2.** The Hebrew idiom "go in to" (a woman) is "slept with" in most places (57) but is kept as "went in to / go in to" at Genesis 16:2, 29:21, 30:3, Deuteronomy 21:13, 25:5 and Judges 15:1. Meaning unaffected; left.
- **PSA 110:1.** Psalm 110:1 reads "Yahweh says to my lord" (lower case, for the Hebrew adoni, the address to a human superior), while the New Testament quotations read "The Lord said to my Lord" (Matthew 22:44; Mark 12:36; Luke 20:42; Acts 2:34). Left as the translation has it: its comparison note explains the choice, and the pronouns in the verse ("Your enemies") are already capitalised under the house rule.

## Contradictions between passages

These are in the source texts. The translation gives each passage as its source has it, apart from the eleven verses
above.

- **NUM 3:39.** The Levite clans are 7,500 (3:22), 8,600 (3:28) and 6,200 (3:34), which makes 22,300, but the total in 3:39 is 22,000. The translation gives the Hebrew figures as they stand.
- **NUM 2:14.** The father of Eliasaph is Deuel at 1:14, 7:42, 7:47 and 10:20 but Reuel at 2:14; the Hebrew itself differs (d and r look alike), and the translation follows it.
- **NUM 8:24.** Levites begin service at twenty-five here, at thirty in 4:3, 4:23 and 4:30, and at twenty in 1 Chronicles 23:24-27. The translation gives each figure as the Hebrew has it.
- **DEU 10:6.** Aaron dies and is buried at Moserah here; in Numbers 20:22-28 and 33:38 he dies on Mount Hor, and Numbers 33:31 puts Moseroth before Bene-jaakan, the reverse of this verse. The translation follows the Hebrew in each place.
- **JDG 4:11.** Moses' father-in-law is Reuel at Exodus 2:18, Jethro at Exodus 3:1 and 18:1 (Jether at 4:18), and Hobab here; Numbers 10:29 has "Hobab son of Reuel the Midianite, Moses' father-in-law", which can be read either way. The translation follows the Hebrew in each place.
- **2SA 21:8.** The Hebrew reads "the five sons of Michal ... whom she bore to Adriel", but 1 Samuel 18:19 gives Adriel's wife as Merab and 2 Samuel 6:23 says Michal had no child. The translation reads Merab, with two Hebrew manuscripts, some Septuagint manuscripts and the Syriac, because the Hebrew wording cannot be right by the book's own account.
- **2SA 21:19.** The Hebrew of Samuel has Elhanan strike down Goliath the Gittite; David does in 1 Samuel 17, and 1 Chronicles 20:5 has Elhanan strike down Lahmi the brother of Goliath. The translation reads "the brother of Goliath" here, at the user's direction (2026-12-04); the earlier contested-reading verdict had kept "Goliath".
- **2SA 24:1.** The census: Yahweh incites David here, Satan in 1 Chronicles 21:1; the totals are 800,000 and 500,000 here (24:9) against 1,100,000 and 470,000 (1 Chronicles 21:5); seven years of famine here (24:13) against three (1 Chronicles 21:12); fifty shekels of silver here (24:24) against six hundred shekels of gold (1 Chronicles 21:25).
- **2SA 8:4.** 1,700 horsemen here against 1,000 chariots and 7,000 horsemen in 1 Chronicles 18:4; 700 chariots and 40,000 horsemen at 10:18 against 7,000 chariots and 40,000 foot soldiers in 1 Chronicles 19:18.
- **1KI 5:6.** 40,000 stalls of horses here (KJV 4:26) against 4,000 in 2 Chronicles 9:25; 3,300 chief officers at 5:30 (KJV 5:16) against 3,600 in 2 Chronicles 2:17 (KJV 2:18).
- **1KI 7:15.** Temple figures that differ in Chronicles: pillars 18 cubits high here, 35 in 2 Chronicles 3:15; the Sea holds 2,000 baths (7:26), 3,000 in 2 Chronicles 4:5; Hiram's mother is of Naphtali (7:14), of Dan in 2 Chronicles 2:13 (KJV 2:14); 550 chief officers (9:23), 250 in 2 Chronicles 8:10; 420 talents from Ophir (9:28), 450 in 2 Chronicles 8:18.
- **1KI 22:50.** Jehoshaphat refuses to send ships with Ahaziah here (KJV 22:49); in 2 Chronicles 20:35-37 he joins with him and the ships are wrecked for that reason.
- **1KI 15:14.** Asa did not remove the high places (also 2 Chronicles 15:17), yet 2 Chronicles 14:2-4 (KJV 14:3-5) says he did; likewise Jehoshaphat at 1 Kings 22:44 (KJV 22:43) against 2 Chronicles 17:6.
- **1KI 16:8.** Baasha is dead by Asa's twenty-sixth year here, yet 2 Chronicles 16:1 has him come up against Judah in Asa's thirty-sixth year.
- **2KI 1:17.** Jehoram of Israel becomes king in the second year of Jehoram son of Jehoshaphat here, but in the eighteenth year of Jehoshaphat at 3:1; and 8:16 puts Jehoram of Judah's accession in the fifth year of Joram of Israel.
- **2KI 8:25.** Ahaziah of Judah becomes king in the twelfth year of Joram here and in the eleventh at 9:29. His age is twenty-two at 8:26; the Hebrew of 2 Chronicles 22:2 says forty-two, which is impossible (his father died at forty), so the translation reads twenty-two there as well.
- **2KI 15:30.** Hoshea takes the throne "in the twentieth year of Jotham", but Jotham reigns only sixteen years (15:33), and 17:1 dates Hoshea's accession to the twelfth year of Ahaz.
- **2KI 24:8.** Jehoiachin is eighteen here; the Hebrew of 2 Chronicles 36:9 says eight, though he had wives when he was deported three months later (24:15), so the translation reads eighteen there as well. He is taken in Nebuchadnezzar's eighth year (24:12), the seventh in Jeremiah 52:28.
- **2KI 25:8.** Details that differ in Jeremiah 52: the seventh day here, the tenth there (52:12); capitals three cubits high (25:17), five there (52:22) and in 1 Kings 7:16; five men of the king's council (25:19), seven there (52:25); the twenty-seventh day (25:27), the twenty-fifth there (52:31).
- **1CH 23:3.** The Levites are counted from thirty years old here but from twenty at 23:24 and 23:27 (see also Numbers 8:24).
- **2CH 13:2.** Abijah's mother is Micaiah daughter of Uriel of Gibeah here, but Maacah daughter of Absalom at 11:20 and (as Abishalom) at 1 Kings 15:2; 1 Kings 15:10 then names the same Maacah as Asa's mother.
- **JER 27:1.** The Hebrew dates this word to the beginning of Jehoiakim's reign, but verses 3 and 12 and 28:1 place it under Zedekiah. The translation reads Zedekiah, with a few Hebrew manuscripts and the Syriac, because the Hebrew date contradicts the chapter itself.
- **JER 32:12.** The Hebrew calls Hanamel "my uncle" here but "the son of my uncle" in 32:8–9 (and 32:7 makes Shallum the uncle). Most versions write "cousin" in all three places; the translation now follows the Hebrew.
- **ACT 22:9.** Acts 9:7 says Paul's companions stood "hearing the voice but seeing no one"; here Paul says they "saw the light but did not hear the voice". The Greek verb is the same in both; many versions render it "understand" here to remove the tension.
- **1CO 10:8.** Paul gives 23,000 fallen in one day; Numbers 25:9 gives 24,000 dead in the plague. Both numbers are in the source texts.
- **ISA 7:14.** Isaiah 7:14 reads "the young woman is pregnant ... she shall call His name Immanuel" (Hebrew almah); Matthew 1:23 quotes it as "The virgin shall conceive ... they shall call His name Immanuel" (Greek parthenos, as in the Septuagint). Each verse follows its own source text; the difference is in the sources, not the translation.
- **MIC 5:1.** Micah 5:1 (KJV 5:2) calls Bethlehem "too little to be among the clans of Judah"; Matthew 2:6 quotes it as "by no means least among the rulers of Judah". Each follows its own source text.

## Oddities in the source texts

- **EXO 14:25.** "jammed the wheels" follows the Samaritan Pentateuch and the Septuagint (wayye'sor, "bound"); the Masoretic text has wayyasar, "removed" or "turned aside". Left as it is (the NIV, ESV and NRSV do the same), but it is a departure from the stated source text.
- **EXO 8:19.** "I will put redemption between My people and your people" keeps the Masoretic pedut literally where most translations follow the Septuagint ("a distinction"). Faithful to the source text, though the sense is obscure.
- **DEU 28:22.** "drought" reads the consonants chrv as chorev; the Masoretic pointing is cherev, "the sword". A common emendation (ESV, NRSV), but a departure from the pointed text.
- **1SA 6:18.** "The great stone ... is a witness" reads "stone" (even) and "witness" (ed) where the Hebrew has "and as far as the great Abel" (avel, ad). Nearly every version makes this change; kept.
- **1SA 13:1.** The Hebrew reads "Saul was a year old when he became king, and he reigned two years"; the age has plainly dropped out. The translation prints "[number missing]" and keeps the "two years".
- **2SA 9:11.** The Hebrew has "ate at my table" inside the narration, which reads oddly; the Septuagint has "David's table". The Hebrew is kept.
- **1KI 19:3.** "Then he was afraid" reads the consonants as the Septuagint does; the Masoretic vowels give "and he saw". Kept, as in most versions.
- **2CH 20:1.** The Hebrew names the Ammonites twice ("the Ammonites, and with them some of the Ammonites"); most versions read "Meunites" with the Septuagint. The Hebrew is kept.
- **NEH 4:17.** The last clause of the verse (KJV 4:23) is obscure in Hebrew: "each, his weapon, the water". It is rendered as it stands; many versions emend to "at his right hand".
- **PSA 22:17.** "They pierce My hands and My feet" (KJV 22:16) follows the Septuagint and a Dead Sea scroll; the Masoretic text reads "like a lion, my hands and my feet", which has no verb. Kept, as in most versions.
- **PSA 58:2.** "You gods" reads the consonants as elim; the Masoretic vowels give elem, "in silence" (KJV 58:1). Kept, as in most modern versions.
- **PSA 103:5.** "as long as you live" reads the Hebrew word "your ornament" with different vowels; the word is uncertain and the versions differ ("your desire", "your mouth", "your years"). Kept.
- **PRO 22:20.** "thirty sayings" reads the consonants as "thirty"; the Masoretic margin reads "excellent things" and the written text "formerly". Kept, as most modern versions do.
- **ISA 14:4.** "insolent fury" follows the Dead Sea Scroll and the versions; the Hebrew word (madhebah) occurs only here and its meaning is unknown ("golden city" in the KJV). Kept.
- **JER 11:15.** "Can vows and sacred flesh avert your doom?" follows the Septuagint ("vows" for the Hebrew "the many"); the Hebrew of this verse is very difficult and nearly every version emends it. Kept.
- **JER 39:3.** The officials' names are divided "Nergal-sharezer of Samgar, Nebu-sarsekim the Rab-saris"; the Masoretic word division gives "Nergal-sharezer, Samgar-nebo, Sarsechim the Rab-saris". The consonants are the same; a Babylonian tablet naming Nabu-sharrussu-ukin supports the division used. Kept.
- **JER 49:1.** "Milcom" (also 49:3) reads the Hebrew consonants as the name of the Ammonite god, with the versions; the Masoretic vowels give "their king". Kept.
- **EZE 19:7.** "ravaged their strongholds" emends the verb; the Hebrew has "he knew his widows" (the noun is read as "strongholds", as in Isaiah 13:22). Kept.
- **EZE 19:10.** "like a vine in a vineyard" is the reading of a few manuscripts; the Hebrew has "in your blood", which gives no clear sense. Kept.
- **ZEP 1:5.** "Milcom" reads the consonants as the Ammonite god's name, as in Jeremiah 49:1; the Masoretic vowels give "their king". Kept.
- **HEB 2:9.** SBLGNT's "apart from God" is a minority reading (0243, 1739, known to Origen); nearly all manuscripts and versions have "by the grace of God". The CT now follows its stated source.
- **JAM 2:1.** SBLGNT punctuates the verse as a question ("do you, with acts of partiality, hold the faith...?"); the CT keeps it as a command. Punctuation is the editor's, so left as is.
- **JAM 5:6.** SBLGNT punctuates the last clause as a question ("Does he not resist you?"); the CT has the statement "He does not resist you." Punctuation is the editor's, so left as is.
- **1ES 1:43.** Brenton's Greek names this king Joakim; the CT gives Jehoiachin, identifying him from 2 Kings 24:8. His age is eight in the Greek, as translated (2 Kings has eighteen).
- **2ES 7:37.** The Clementine Latin reads "in the days of Achaz" (Ahaz); the CT has "Achan" with the KJV and NRSV, correcting what is taken as a copyist's slip (Joshua 7). Left as is.
- **2ES 9:32.** The Latin has "my statutes" (legitima mea), although Ezra is speaking to God; the CT writes "Your statutes", as the sense requires. Left as is.
- **2ES 11:23.** The Clementine Latin reads "two heads at rest"; the CT has "three", which the vision itself requires (11:29-31) and other Latin copies read. Left as is.
- **2ES 12:32.** The Clementine Latin reads "this is the wind (ventus)" and, in 12:34, "with misery (miseria)"; the CT has "the anointed one" and "with mercy", the usual corrections (unctus, misericordia). Left as is.
- **JDT 2:5.** Brenton's Greek has "twelve myriads" (120,000) of horses with riders; the CT has twelve thousand, which agrees with 2:15 and 7:2 and with other editions of the Greek. Left as is.
- **WIS 18:22.** Brenton's Greek reads ochlon ("the crowd"); the CT has "the wrath", following the reading cholon of other editions. Left as is.
- **SIR 43:23.** Brenton's Greek reads "Jesus planted it" (iesous, a copyist's slip for nesous, "islands") and, at 43:26, "his end" (telos) where other editions have "his messenger" (angelos); the CT has "planted islands in it" and "his messenger". Left as is.
- **SIR 48:17.** In several places the CT follows the usual Greek text where Brenton's printed Greek has a slip: 48:17 "Gog" (for the water conduit), 50:3 "was diminished" (elattothe, for "was hewn out"), 51:19 "famine" (limou, for nomou, "law"). The CT's wording gives the intended sense. Left as is.
- **BAR 4:17.** The CT divides Baruch 4:17-20 as the KJV does; Brenton's Greek divides them differently (his 4:17 includes "for he who brought these evils upon you will deliver you", and his 4:19 is only "I have taken off the robe of peace"). The wording is unaffected. Left as is, since verses are keyed to the KJV numbering.
- **1MA 12:20.** Brenton's Greek names the Spartan king "Darius" at 12:7 (kept by the CT) and runs the name into "Oniares" at 12:19-20; the CT writes "Arius" at 12:20, the name the usual text gives in both places. Left as is.
- **2MA 7:8.** The verse break between 7:8 and 7:9 falls one clause later in the translation than in Brenton's printed Greek ("Therefore he in turn underwent tortures" is the start of 7:9 there). Left, as the numbering follows the KJV.
- **4MA 1:20.** Brenton's printed Greek says only that pleasure and pain "pertain to the soul"; the translation has "both body and soul" with the critical text. Left, since 1:26-28 go on to speak of soul and body, so Brenton's shorter text looks like a copying slip.
- **4MA 13:3.** Brenton's printed Greek of 4 Maccabees is rough in places, and there the translation follows the fuller critical text: 13:3 ("before God", where Brenton has a bare "para"), 13:17 (Isaac, missing between Abraham and Jacob), 15:20 ("severed hands upon hands") and 15:24 ("the ingenious and various rackings"). Left, as Brenton's wording is evidently defective at these points.
- **4MA 18:19.** Brenton's Greek reads makariotes ("blessedness of our days"); the translation has "length of our days" with the critical text (makrotes). Left, since the line quotes Deuteronomy 30:20 and Brenton's word looks like a copying slip.

## Borrowed wording

The read-through kept meeting wording that follows an existing English version almost word for word. On 2026-12-04
this was measured on a sample of 115 chapters against the ESV and 24 against the NRSV; the figures are in
[borrowed-wording.md](borrowed-wording.md).

- **New Testament:** 74% of sampled verses have the same words in the same order as the ESV, and 93% are at least
  95% alike.
- **Old Testament:** 35% have the same words in the same order as the ESV, 56% are at least 95% alike and 89% at
  least 80% alike. No book is free of it; Numbers, Deuteronomy and Judges are the least alike.
- **Apocrypha:** 1 Esdras and 1–4 Maccabees stand to the NRSV as the New Testament stands to the ESV; Wisdom and
  Baruch are close in part; Tobit, Judith, Sirach and most of 2 Esdras are not.
- **For scale:** two independent modern translations (the ESV and the BSB) are about 0.71 alike on the same verses
  by this measure. The translation is 0.72 like the BSB and 0.99 like the ESV.

**Since then:** the New Testament was retranslated from the Greek on 2026-12-04. On the same sample it is now 0.72
like the ESV (1% of verses the same words in the same order), where the BSB is 0.73 like the ESV. The figures above
are those of the earlier text; for the Apocrypha they still hold.

**And then:** the Old Testament was retranslated from the Hebrew and Aramaic between 2026-12-04 and 2026-12-08 (929
chapters). On the same sample it is now 0.77 like the ESV (5% of verses the same words in the same order, 7% at
least 95% alike), where it was 0.96 (35%, 56%); the BSB is 0.71 like the ESV there, and the new text is 0.77 like
the BSB. The per-book figures are in [borrowed-wording.md](borrowed-wording.md).

So in five Apocrypha books the text is still the NRSV's wording with this project's changes laid over it, not an independent
translation, and the NRSV is under copyright. The wording was checked against the sources like everything
else, so this does not make it inaccurate; it bears on the claim that the books were translated afresh, on the
public-domain dedication, and on whether the text may be distributed.

**Why it matches.** Tested on 2026-12-04 (five tests, in [borrowed-wording.md](borrowed-wording.md)). The source text
does not force the wording: the BSB, the WEB, the KJV and Young's agree with the ESV word for word in 0% to 3% of
the same verses, this translation in 48%. It holds 76% of the four-word phrases that only the ESV has and about 5%
of those only the BSB or the WEB has. The first New Testament draft was the ESV word for word in 94% of sampled
verses. The model that drafted the text was recalling the ESV, not arriving at it.

## Effect on the comparisons

- KJV comparison: 2,098 recorded differences in the 66 books (2,086 before the review). Notes were removed where
  the translation came to agree with the KJV and put back where a reading was restored on the evidence. Twelve
  differences change what a passage says (thirteen before): 2 Samuel 21:19 now reads as the KJV does.
- BSB comparison: 405 recorded differences (422 before), after notes were written for readings that had none.
- Contested readings: one of the 83 verdicts changed, 2 Samuel 21:19 ("the brother of Goliath"; it kept "Goliath").
  Proverbs 30:1 was moved to the Hebrew as pointed during the review and then put back to its verdict, "I am weary,
  O God".
- Red letters: unchanged in extent (2,047 verses).
- The book summaries of both comparisons were brought in line item by item; their running prose was not re-read.

## Limits

- One reader, one pass. A second reading would find more small things.
- The consistency pass compared verses whose source text is identical. Parallel passages that differ by a word or
  two in the source (most of Kings and Chronicles, the Synoptic Gospels) were read, not compared mechanically.
- Brenton's Greek for 4 Maccabees is rough; where it is plainly defective the translation follows the fuller text.
