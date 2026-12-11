# How closely the wording follows the ESV and the NRSV

Measured on 2026-12-04, with the owner's permission to fetch sample chapters of the two versions for comparison.

## Result

*The New Testament and the Old Testament have since been retranslated; see "After the New Testament was retranslated" and "After the Old Testament was retranslated" below. The Apocrypha were retranslated last; see "After the Apocrypha were retranslated". These figures describe the text before all three.*

- **New Testament:** in the sample, 74% of verses have the same words in the same order as the ESV, and 93% are at least 95% alike. The median verse is identical.
- **Old Testament:** 35% of sampled verses have the same words in the same order as the ESV, 56% are at least 95% alike and 89% at least 80% alike.
- **For scale:** the translation's median likeness to the BSB on the same verses is 0.72, and the ESV's own likeness to the BSB is 0.71. Two independent modern translations of the same verse are about that alike. The translation's likeness to the ESV is 0.99.
- **Apocrypha:** 1 Esdras and 1–4 Maccabees stand to the NRSV as the New Testament stands to the ESV. Wisdom and Baruch are close in part. Tobit, Judith, Sirach and 2 Esdras 3 and 10 are not close.
- **Why:** the model that drafted the text reproduced the ESV from memory; the Hebrew and Greek do not force this wording (see "Why the wording matches").
- **What this means:** across most of the Bible the text is the ESV's wording with the changes this project has made to it (Yahweh for "the LORD", capital pronouns, smoother phrasing, the corrections of the review), and in five Apocrypha books the NRSV's. It is not an independent translation in those parts. Both versions are under copyright.

## After the New Testament was retranslated

On 2026-12-04, at the owner's direction, every New Testament chapter (260 chapters, 7,942 verses) was translated
again from the Greek, with the wording chosen on purpose and measured chapter by chapter (`scripts/retranslate.py`).
The figures in the rest of this file describe the text as it stood before that; for the New Testament they are now
history. The Old Testament was retranslated afterwards (next section). The Apocrypha were retranslated last (see "After the Apocrypha were retranslated").

On the same sampled chapters (1,044 verses):

| | Median likeness to the ESV | Same words in the same order | At least 95% alike | At least 80% alike |
|---|---|---|---|---|
| New Testament before | 1.00 | 74% | 93% | 100% |
| **New Testament now** | **0.72** | **1%** | **1%** | **31%** |
| For scale: the BSB against the ESV | 0.73 | 3% | 5% | 33% |

- The New Testament now stands to the ESV as one independent modern translation stands to another.
- Its median likeness to the BSB is 0.72, where it was 0.73 before.
- Across all 7,942 verses, the median likeness of the new wording to the old is 0.75; 3% of verses are at least 95%
  like the old wording and 2% are identical. The identical verses are mostly short ones, lists of names, and
  phrases kept on purpose because the comparison with the KJV or the BSB rests on them.
- Revelation and 1 John stay closest (0.80 and 0.77 to the ESV on the sample): the Greek is plain and repetitive
  and every translation converges there. The BSB is 0.81 and 0.76 like the ESV in the same chapters.
- What was kept: every textual decision, correction and note from the review; the readings the comparisons
  describe; numbers, names, brackets and capital pronouns, each checked by machine against the old text.
- A second reading: every verse was then read against the Greek by the same model (2026-12-04), and 82 verses
  were corrected in all (15 in a first round on the weakest verses, 67 in the full reading); none had reversed
  the sense. The figures above did not move.
- What it has not had: a reading against the Greek by a person or an independent model.
- Not measurable here: likeness to the NIV, NASB, NRSV (outside the sample) and other versions of which there is
  no copy.

| Book | Chapters sampled | Verses | Median likeness before | Median likeness now | Same words in the same order | Nearly so (95% or more) | Close (80% or more) | Median likeness to the BSB | The BSB's likeness to the ESV |
|---|---|---|---|---|---|---|---|---|---|
| Matthew | 7, 14 | 65 | 1.00 | 0.70 | 0% | 0% | 28% | 0.73 | 0.76 |
| Mark | 4, 8 | 79 | 0.98 | 0.71 | 3% | 3% | 28% | 0.70 | 0.70 |
| Luke | 6, 12 | 108 | 1.00 | 0.78 | 0% | 1% | 44% | 0.79 | 0.75 |
| John | 3, 5, 11 | 139 | 1.00 | 0.75 | 1% | 1% | 42% | 0.77 | 0.75 |
| Acts | 7, 14 | 88 | 1.00 | 0.72 | 0% | 1% | 28% | 0.74 | 0.71 |
| Romans | 4, 8 | 64 | 1.00 | 0.72 | 0% | 0% | 36% | 0.72 | 0.79 |
| 1 Corinthians | 4, 8 | 34 | 1.00 | 0.62 | 0% | 0% | 21% | 0.68 | 0.70 |
| 2 Corinthians | 3, 7 | 34 | 1.00 | 0.62 | 0% | 0% | 18% | 0.64 | 0.70 |
| Galatians | 3 | 29 | 1.00 | 0.69 | 0% | 0% | 21% | 0.69 | 0.70 |
| Ephesians | 3 | 21 | 1.00 | 0.75 | 5% | 5% | 29% | 0.72 | 0.79 |
| Philippians | 2 | 30 | 1.00 | 0.66 | 0% | 0% | 23% | 0.70 | 0.73 |
| Colossians | 2 | 23 | 1.00 | 0.61 | 4% | 4% | 17% | 0.67 | 0.67 |
| 1 Thessalonians | 3 | 13 | 1.00 | 0.67 | 0% | 0% | 15% | 0.62 | 0.76 |
| 2 Thessalonians | 2 | 17 | 1.00 | 0.69 | 0% | 0% | 18% | 0.72 | 0.71 |
| 1 Timothy | 3 | 16 | 1.00 | 0.73 | 0% | 0% | 25% | 0.74 | 0.69 |
| 2 Timothy | 2 | 26 | 1.00 | 0.68 | 4% | 4% | 15% | 0.65 | 0.67 |
| Titus | 2 | 15 | 1.00 | 0.68 | 0% | 0% | 20% | 0.65 | 0.74 |
| Philemon | 1 | 25 | 1.00 | 0.69 | 8% | 8% | 20% | 0.73 | 0.76 |
| Hebrews | 3, 7 | 47 | 1.00 | 0.69 | 0% | 2% | 30% | 0.74 | 0.68 |
| James | 3 | 18 | 1.00 | 0.66 | 0% | 6% | 33% | 0.70 | 0.70 |
| 1 Peter | 3 | 22 | 1.00 | 0.67 | 0% | 0% | 23% | 0.70 | 0.62 |
| 2 Peter | 2 | 22 | 1.00 | 0.70 | 0% | 0% | 32% | 0.69 | 0.58 |
| 1 John | 3 | 24 | 1.00 | 0.77 | 0% | 0% | 38% | 0.75 | 0.76 |
| 2 John | 1 | 13 | 1.00 | 0.70 | 0% | 0% | 8% | 0.67 | 0.80 |
| 3 John | 1 | 14 | 1.00 | 0.55 | 0% | 0% | 7% | 0.58 | 0.70 |
| Jude | 1 | 25 | 1.00 | 0.73 | 0% | 4% | 36% | 0.72 | 0.70 |
| Revelation | 5, 11 | 33 | 0.98 | 0.80 | 3% | 6% | 52% | 0.77 | 0.81 |

## After the Old Testament was retranslated

Between 2026-12-04 and 2026-12-08, at the owner's direction, every Old Testament chapter (929 chapters, 23,213
verses) was translated again from the Hebrew and Aramaic in the same way, chapter by chapter, with the same
checks. The Apocrypha were retranslated afterwards (see the section after this one).

On the same sampled chapters (2,044 verses):

| | Median likeness to the ESV | Same words in the same order | At least 95% alike | At least 80% alike |
|---|---|---|---|---|
| Old Testament before | 0.96 | 35% | 56% | 89% |
| **Old Testament now** | **0.77** | **5%** | **7%** | **42%** |
| For scale: the BSB against the ESV | 0.71 | 3% | 4% | 25% |
| The Old Testament now against the BSB | 0.77 | 4% | 7% | 43% |
| The Old Testament before against the BSB | 0.72 | 3% | 5% | 28% |

- The Old Testament no longer follows the ESV. It is still somewhat nearer to it than the BSB is: 0.77 against
  0.71, and 42% of verses at least 80% alike against 25%. The New Testament came out level with the BSB (0.72
  against 0.73); the Old Testament did not come out as far.
- It is exactly as near to the BSB as to the ESV (0.77 each), where the earlier text was 0.96 like the ESV and
  0.72 like the BSB. The new text stands between the two versions, nearer to each than they are to each other.
  That is what a plain, literal rendering of the same Hebrew would do; it is not the pattern of one version
  recalled. The BSB is in the public domain.
- Where it is closest, the Hebrew leaves little room: lists of names and numbers (Joshua 12, 1 Chronicles 7,
  Ezra 2, Nehemiah 7), the short lines of Lamentations 3, and short proverbs.
- Across all 23,213 verses, the median likeness of the new wording to the old is 0.82; 10% of verses are at least
  95% like the old wording and 6% are identical. That share falls with length: 55% of verses of eight words or
  fewer, 15% of those of nine to fifteen words, 8% of those of sixteen to twenty-five, 4% of longer ones. The
  books that stayed nearest are 1 Chronicles (24%), Ezra (20%), Lamentations and Nehemiah (19%), and Proverbs
  and the Song of Songs (18%).
- What was kept: every textual decision, correction and note from the review; the readings the comparisons
  describe; numbers, names, brackets and capital pronouns, each checked by machine against the old text.
- Afterwards the 541 earlier corrections to single Old Testament verses were checked against the new text. The
  95 whose added words were no longer all there were read one by one, and 29 verses that had lost a correction
  were put right (among them Jeremiah 52:20, "under the Sea, and the stands"; "slept with" for the Hebrew
  idioms; Tiglath-pileser; "cypress"; "a band between your eyes"). As it stands, in 381 the corrected wording is
  there word for word, in 83 more every word the correction added is there, and the other 77 are wordings
  aligned between parallel passages, which the new text keeps in step by other words. The near-parallel check
  now lists 41 pairs where it listed 55, each with a real difference in the Hebrew or Greek.
- A second reading: every verse was then read against the Hebrew by the same model (2026-12-08), and 110
  verses were corrected. 54 were corrections of wording: 21 sentence breaks at the joins between verses, 14
  places where the new text had followed another reading without a note (put back to the Masoretic wording, as
  at 2 Samuel 7:23, 1 Kings 6:15–16, Isaiah 65:1, Jeremiah 2:20 and Ezekiel 1:13), 16 words supplied, dropped
  or softened (as at Genesis 17:2 and Ezekiel 20:25–26), and 3 house wordings. The other 56 were capitals for
  pronouns that refer to God. None had reversed the sense. The figures above did not move.
- What it has not had: a reading against the Hebrew by a person or an independent model.

| Book | Chapters sampled | Verses | Median likeness before | Median likeness now | Same words in the same order | Nearly so (95% or more) | Close (80% or more) | Median likeness to the BSB | The BSB's likeness to the ESV |
|---|---|---|---|---|---|---|---|---|---|
| Genesis | 12, 25, 37 | 90 | 0.88 | 0.73 | 4% | 4% | 27% | 0.77 | 0.73 |
| Exodus | 10, 20, 30 | 93 | 0.89 | 0.75 | 5% | 8% | 35% | 0.82 | 0.72 |
| Leviticus | 6, 14 | 87 | 0.93 | 0.70 | 0% | 0% | 21% | 0.81 | 0.66 |
| Numbers | 9, 18, 27 | 78 | 0.83 | 0.67 | 0% | 0% | 18% | 0.74 | 0.61 |
| Deuteronomy | 8, 17, 25 | 59 | 0.86 | 0.72 | 0% | 0% | 15% | 0.75 | 0.64 |
| Joshua | 6, 12 | 51 | 0.89 | 0.83 | 27% | 27% | 57% | 0.86 | 0.73 |
| Judges | 5, 11 | 71 | 0.83 | 0.74 | 0% | 0% | 30% | 0.76 | 0.69 |
| Ruth | 2 | 23 | 0.97 | 0.82 | 0% | 0% | 61% | 0.77 | 0.70 |
| 1 Samuel | 7, 16, 23 | 69 | 0.95 | 0.75 | 0% | 0% | 41% | 0.79 | 0.74 |
| 2 Samuel | 6, 12 | 54 | 0.95 | 0.76 | 0% | 0% | 31% | 0.80 | 0.70 |
| 1 Kings | 5, 11 | 61 | 0.93 | 0.77 | 0% | 2% | 41% | 0.72 | 0.69 |
| 2 Kings | 6, 13 | 58 | 0.91 | 0.75 | 0% | 5% | 38% | 0.77 | 0.70 |
| 1 Chronicles | 7, 15 | 69 | 1.00 | 0.85 | 12% | 20% | 61% | 0.82 | 0.79 |
| 2 Chronicles | 9, 18, 27 | 74 | 0.96 | 0.78 | 1% | 4% | 42% | 0.82 | 0.74 |
| Ezra | 2, 5 | 87 | 1.00 | 0.76 | 16% | 17% | 43% | 0.62 | 0.75 |
| Nehemiah | 3, 7 | 104 | 1.00 | 0.80 | 11% | 15% | 53% | 0.73 | 0.75 |
| Esther | 2, 5 | 37 | 1.00 | 0.83 | 0% | 8% | 62% | 0.74 | 0.69 |
| Job | 10, 21, 31 | 96 | 1.00 | 0.73 | 0% | 0% | 34% | 0.73 | 0.67 |
| Psalms | 37, 75, 112 | 60 | 0.97 | 0.80 | 2% | 5% | 52% | 0.71 | 0.71 |
| Proverbs | 7, 16, 23 | 95 | 1.00 | 0.82 | 11% | 14% | 54% | 0.81 | 0.73 |
| Ecclesiastes | 3, 6 | 34 | 1.00 | 0.83 | 12% | 12% | 59% | 0.79 | 0.74 |
| Song of Songs | 4 | 16 | 1.00 | 0.81 | 6% | 12% | 56% | 0.83 | 0.72 |
| Isaiah | 16, 33, 49 | 64 | 0.96 | 0.78 | 3% | 11% | 41% | 0.73 | 0.69 |
| Jeremiah | 13, 26, 39 | 69 | 0.97 | 0.82 | 1% | 4% | 58% | 0.78 | 0.70 |
| Lamentations | 3 | 66 | 0.94 | 0.80 | 15% | 18% | 52% | 0.80 | 0.72 |
| Ezekiel | 12, 24, 36 | 93 | 0.95 | 0.78 | 2% | 6% | 40% | 0.82 | 0.72 |
| Daniel | 3, 6 | 58 | 1.00 | 0.80 | 7% | 10% | 53% | 0.77 | 0.68 |
| Hosea | 3, 7 | 21 | 1.00 | 0.81 | 10% | 10% | 57% | 0.76 | 0.64 |
| Joel | 2 | 32 | 0.97 | 0.82 | 6% | 9% | 59% | 0.79 | 0.67 |
| Amos | 5 | 27 | 0.97 | 0.76 | 7% | 15% | 44% | 0.82 | 0.67 |
| Obadiah | 1 | 21 | 0.98 | 0.79 | 0% | 0% | 48% | 0.78 | 0.68 |
| Jonah | 2 | 10 | 0.95 | 0.78 | 0% | 10% | 50% | 0.71 | 0.69 |
| Micah | 4 | 13 | 0.94 | 0.76 | 0% | 8% | 38% | 0.83 | 0.68 |
| Nahum | 2 | 13 | 0.98 | 0.77 | 0% | 0% | 31% | 0.64 | 0.48 |
| Habakkuk | 2 | 20 | 0.96 | 0.75 | 0% | 0% | 35% | 0.73 | 0.61 |
| Zephaniah | 2 | 15 | 0.93 | 0.77 | 0% | 0% | 33% | 0.83 | 0.61 |
| Haggai | 1 | 15 | 0.96 | 0.81 | 0% | 0% | 53% | 0.90 | 0.79 |
| Zechariah | 3, 7 | 24 | 0.97 | 0.83 | 0% | 4% | 58% | 0.82 | 0.76 |
| Malachi | 2 | 17 | 0.88 | 0.58 | 0% | 0% | 0% | 0.57 | 0.71 |

## After the Apocrypha were retranslated

Between 2026-12-09 and 2026-12-10, at the owner's direction ("now do the apocrypha"), every chapter of the
Apocrypha (17 books, 198 chapters, 6,396 verses) was translated again in the same way, chapter by chapter, with
the same checks: from Brenton's Greek, and 2 Esdras from the Clementine Latin. Readings already chosen and
recorded in the notes were kept.

- A second reading: every verse was then read against the Greek, and 2 Esdras against the Latin, by the same
  model (2026-12-10 to 2026-12-11), and 125 verses were corrected: 17 in 2 Esdras where the wording had
  followed a remembered reading instead of the Clementine Latin (as at 7:30, 13:37–38); about 21 sentence
  breaks at the joins between verses; 21 words supplied or dropped (as at Sirach 13:2, 4 Maccabees 1:26 and
  7:23); about 39 wrong senses (among them 4 Maccabees 9:2, "knowledge" where the draft had "Moses", and 9:6,
  "died" where it had "lived piously"); and 27 house wordings (δεσπότης as "Master" in 2 and 3 Maccabees,
  "fathers", "diadem", "firstfruits", a lowercase "spirit" in Wisdom and Judith). Eleven source notes were
  added where the CT keeps a fuller or other reading than Brenton's Greek, and one recorded reading (Sirach
  43:26) that the reading had changed was put back. None reversed the sense of a passage. The figures below
  did not move.
- What it has not had: a reading against the Greek and Latin by a person or an independent model.

On the same sampled chapters of the NRSV (673 verses):

| | Median likeness to the NRSV | Same words in the same order | At least 95% alike | At least 80% alike |
|---|---|---|---|---|
| Apocrypha before | 0.93 | 30% | 45% | 70% |
| **Apocrypha now** | **0.61** | **0%** | **1%** | **11%** |
| For scale: the KJV against the NRSV (620 of the verses) | 0.51 | 0% | 0% | 3% |

By book ("KJV median" is the KJV's likeness to the NRSV on the same verses; 3 and 4 Maccabees are not in the KJV):

| Book | Chapters | Verses | Old median | New median | Old ≥95% | New ≥95% | New ≥80% | KJV median |
|---|---|---|---|---|---|---|---|---|
| 1 Esdras | 4 | 63 | 1.00 | 0.71 | 83% | 0% | 19% | 0.57 |
| 2 Esdras | 3, 10 | 95 | 0.76 | 0.61 | 17% | 0% | 6% | 0.50 |
| Tobit | 6 | 17 | 0.13 | 0.13 | 0% | 0% | 0% | 0.11 |
| Judith | 8, 16 | 61 | 0.73 | 0.70 | 10% | 0% | 18% | 0.54 |
| Wisdom | 7, 13 | 49 | 0.86 | 0.54 | 27% | 0% | 8% | 0.53 |
| Sirach | 3, 24 | 61 | 0.70 | 0.58 | 7% | 0% | 15% | 0.47 |
| Baruch | 3 | 37 | 0.80 | 0.55 | 11% | 3% | 5% | 0.51 |
| 1 Maccabees | 4, 10 | 150 | 0.98 | 0.65 | 68% | 1% | 13% | 0.55 |
| 2 Maccabees | 7, 12 | 87 | 0.98 | 0.57 | 75% | 1% | 7% | 0.48 |
| 3 Maccabees | 4 | 21 | 1.00 | 0.59 | 81% | 0% | 10% | - |
| 4 Maccabees | 9 | 32 | 0.99 | 0.53 | 72% | 3% | 3% | - |

- The five books that had the NRSV's wording (1 Esdras and 1–4 Maccabees) no longer have it: 0.98–1.00 before,
  0.53–0.71 now, and the share of verses at least 95% alike fell from 68–83% to 0–3%.
- The new text is still nearer to the NRSV than the KJV is (0.61 against 0.51), as modern English would be. No
  public-domain modern version of these books is at hand to serve as the yardstick the BSB gave for the rest.
- Tobit shows almost no likeness before or after because the NRSV translates a different ancient edition.
- Against its own earlier wording, the Apocrypha as a whole is now 0.68 alike at the median (6,396 verses); 2% of
  verses are at least 95% alike, mostly lists of names, one-line formulas and phrases kept by a recorded decision.
  2 Esdras stays nearest of the larger books (0.67): two plain renderings of the same Latin leave less room.

## Why the wording matches

Checked on 2026-12-04, on the same sample. The question was whether the wording is the ESV's because the Hebrew and
Greek leave little room, or because the model that drafted the text was reproducing an English version it knows.
Five tests, and they agree: the wording comes from the model's memory of the ESV, not from the source text.

1. **How alike do independent translations get?** On the 3,088 sampled verses that all six versions have, every
   pair was measured the same way.

   | Pair | Median likeness | At least 95% alike | Same words in the same order |
   |---|---|---|---|
   | **This translation and the ESV** | **0.99** | **68%** | **48%** |
   | ESV and WEB | 0.76 | 6% | 3% |
   | ESV and BSB | 0.71 | 4% | 3% |
   | ESV and KJV | 0.65 | 2% | 1% |
   | ESV and Young's Literal | 0.54 | 1% | 0% |
   | This translation and the WEB | 0.76 | 7% | 4% |
   | This translation and the BSB | 0.72 | 5% | 3% |
   | KJV and WEB | 0.72 | | |
   | WEB and BSB | 0.65 | | |
   | KJV and Young's Literal | 0.63 | | |
   | KJV and BSB | 0.55 | | |
   | BSB and Young's Literal | 0.46 | | |

   Careful translations of the same verse, formal ones included, agree word for word in about one verse in thirty.
   This translation agrees with the ESV in one verse in two. Even two revisions of the same parent do not get that
   close: against the NRSV, which like the ESV revises the RSV, the control chapters above are 0.87 alike, with a
   fifth of verses at least 95% alike. If the source text forced this wording, the BSB, the WEB and Young's would
   be forced to it as well, and they are not.

2. **Whose turns of phrase are in the text?** For each version, the four-word phrases found in that version alone
   (in none of the other four, in the same verse) were counted, and then how many of them stand in this
   translation.

   | Phrases found only in | How many | Of those, in this translation |
   |---|---|---|
   | ESV | 27,756 | 21,081 (76%) |
   | WEB | 26,233 | 1,205 (5%) |
   | BSB | 37,698 | 1,451 (4%) |
   | Young's Literal | 51,416 | 274 (1%) |
   | KJV | 37,513 | 103 (0%) |

   These are the places where a translator has a choice, since four other versions chose otherwise. Three quarters
   of the ESV's own choices are here; about one in twenty of anyone else's.

3. **Where the wording went against the source.** The review corrected verses whose wording did not match the
   Hebrew or Greek file the chapter was translated from (a different manuscript reading, an added or dropped
   phrase). 27 of those corrections fall in the sampled chapters. In 22 of them (81%) the wording that was there
   before the correction is the ESV's wording of that verse; the corrected wording is the ESV's in 4. A model
   reading the source cannot arrive at a reading the source does not have. It can only bring it from elsewhere.

4. **The first draft.** Each sampled chapter's earliest committed text was measured, before any smoothing, review
   or correction.

   | | Median likeness | Same words in the same order | At least 95% alike |
   |---|---|---|---|
   | New Testament, first draft | 1.00 | 94% | 97% |
   | New Testament, today | 1.00 | 74% | 93% |
   | Old Testament, first draft | 0.98 | 44% | 61% |
   | Old Testament, today | 0.96 | 35% | 56% |

   The likeness was greatest at the start and every later pass has reduced it. The New Testament as first drafted
   was the ESV, with "Yahweh" and capital pronouns, in nineteen verses out of twenty.

5. **Doing it again, live.** Fourteen verses (Acts 14:8–15 and 2 Chronicles 27:1–6) were translated afresh from the
   Greek and Hebrew, without looking at any English version, twice: once writing down the first formal rendering
   that came, as the project's instructions ask, and once choosing the words on purpose.

   | | Median likeness to the ESV | Same words in the same order | To the BSB | To the KJV |
   |---|---|---|---|---|
   | First rendering that came | 1.00 | 11 of 14 | 0.71 | 0.66 |
   | Words chosen on purpose | 0.57 | 0 of 14 | 0.61 | 0.49 |
   | This translation today | 0.98 | 5 of 14 | 0.71 | 0.65 |

   Asked for a formal translation of a Bible verse, the model's most likely next words are the ESV's, which it
   has seen many times. A different rendering is just as available from the same Greek and Hebrew, and is what
   comes out when the wording is chosen and not recalled. Limits of this test: fourteen verses, a model that had
   been reading this text all day, and not necessarily the same model that made the first draft.

**What the source text does account for.** The meaning. The review checked every verse against its source, and the
sense is the source's. Where the Hebrew is a list of names or a plain narrative clause, there is little room and
any formal translation looks alike (the 1 Chronicles sample is 0.80 like the BSB too). That explains a likeness of 0.7 to
0.8. It does not explain 0.99.

**Why the Old Testament is less alike than the New.** Not tested. The likely reasons are the ones visible in the
history: the Old Testament was drafted with more departures from the start (44% identical against 94%), "Yahweh"
changes the word order around the divine name more often, and its chapters have had more smoothing and more
corrections.

## Method

- **Sample.** 115 chapters of the 66 books (one to three per book, at fixed points: the middle chapter, and the quarter and three-quarter points of longer books) and 24 chapters of the NRSV (Anglicised edition): 17 from the Apocrypha and 7 controls from the Old and New Testaments. About a tenth of the Bible.
- **Measure.** Each verse is reduced to its words in order (lower case, punctuation dropped, "Yahweh" counted as "the LORD"), and the two versions' word sequences are compared. Likeness runs from 0 (nothing shared) to 1 (identical). The same measure is used in `results/bsb-comparison.md`.
- **Numbering.** Verses are matched by number (KJV numbering for the 66 books). Where the versions number a chapter differently the likeness is understated, so the figures err on the low side; that is why Tobit, which the NRSV translates from a different ancient edition, shows almost none.
- **What is kept.** The fetched chapters are in `cache/`, which is not part of the repository. This file holds figures only.

## Against the ESV, by book

| Book | Chapters sampled | Verses | Median likeness | Same words in the same order | Nearly so (95% or more) | Close (80% or more) | Median likeness to the BSB |
|---|---|---|---|---|---|---|---|
| Genesis | 12, 25, 37 | 90 | 0.88 | 9% | 17% | 83% | 0.76 |
| Exodus | 10, 20, 30 | 93 | 0.89 | 22% | 31% | 82% | 0.73 |
| Leviticus | 6, 14 | 87 | 0.93 | 14% | 39% | 79% | 0.71 |
| Numbers | 9, 18, 27 | 78 | 0.83 | 3% | 9% | 60% | 0.64 |
| Deuteronomy | 8, 17, 25 | 59 | 0.86 | 3% | 10% | 64% | 0.63 |
| Joshua | 6, 12 | 51 | 0.89 | 29% | 39% | 73% | 0.77 |
| Judges | 5, 11 | 71 | 0.83 | 4% | 8% | 62% | 0.73 |
| Ruth | 2 | 23 | 0.97 | 22% | 61% | 100% | 0.71 |
| 1 Samuel | 7, 16, 23 | 69 | 0.95 | 13% | 52% | 86% | 0.73 |
| 2 Samuel | 6, 12 | 54 | 0.95 | 19% | 54% | 83% | 0.72 |
| 1 Kings | 5, 11 | 61 | 0.93 | 11% | 39% | 74% | 0.72 |
| 2 Kings | 6, 13 | 58 | 0.91 | 17% | 34% | 79% | 0.74 |
| 1 Chronicles | 7, 15 | 69 | 1.00 | 62% | 93% | 99% | 0.80 |
| 2 Chronicles | 9, 18, 27 | 74 | 0.96 | 20% | 61% | 86% | 0.75 |
| Ezra | 2, 5 | 87 | 1.00 | 89% | 97% | 99% | 0.75 |
| Nehemiah | 3, 7 | 105 | 1.00 | 78% | 92% | 98% | 0.75 |
| Esther | 2, 5 | 37 | 1.00 | 59% | 100% | 100% | 0.68 |
| Job | 10, 21, 31 | 96 | 1.00 | 71% | 73% | 98% | 0.68 |
| Psalms | 37, 75, 112 | 60 | 0.97 | 42% | 65% | 98% | 0.73 |
| Proverbs | 7, 16, 23 | 95 | 1.00 | 58% | 74% | 97% | 0.77 |
| Ecclesiastes | 3, 6 | 34 | 1.00 | 74% | 88% | 100% | 0.74 |
| Song of Songs | 4 | 16 | 1.00 | 62% | 62% | 100% | 0.74 |
| Isaiah | 16, 33, 49 | 64 | 0.96 | 28% | 59% | 100% | 0.70 |
| Jeremiah | 13, 26, 39 | 69 | 0.97 | 29% | 64% | 100% | 0.73 |
| Lamentations | 3 | 66 | 0.94 | 44% | 50% | 94% | 0.74 |
| Ezekiel | 12, 24, 36 | 93 | 0.95 | 22% | 52% | 89% | 0.72 |
| Daniel | 3, 6 | 58 | 1.00 | 62% | 95% | 100% | 0.69 |
| Hosea | 3, 7 | 21 | 1.00 | 57% | 81% | 100% | 0.65 |
| Joel | 2 | 32 | 0.97 | 31% | 56% | 97% | 0.71 |
| Amos | 5 | 27 | 0.97 | 44% | 63% | 93% | 0.68 |
| Obadiah | 1 | 21 | 0.98 | 38% | 67% | 100% | 0.67 |
| Jonah | 2 | 10 | 0.95 | 10% | 50% | 90% | 0.66 |
| Micah | 4 | 13 | 0.94 | 15% | 46% | 100% | 0.68 |
| Nahum | 2 | 13 | 0.98 | 46% | 62% | 92% | 0.53 |
| Habakkuk | 2 | 20 | 0.96 | 40% | 60% | 100% | 0.62 |
| Zephaniah | 2 | 15 | 0.93 | 20% | 47% | 100% | 0.68 |
| Haggai | 1 | 15 | 0.96 | 20% | 67% | 87% | 0.80 |
| Zechariah | 3, 7 | 24 | 0.97 | 21% | 62% | 96% | 0.75 |
| Malachi | 2 | 17 | 0.88 | 0% | 24% | 82% | 0.76 |
| Matthew | 7, 14 | 65 | 1.00 | 62% | 89% | 100% | 0.78 |
| Mark | 4, 8 | 79 | 0.98 | 32% | 86% | 99% | 0.71 |
| Luke | 6, 12 | 108 | 1.00 | 63% | 93% | 100% | 0.75 |
| John | 3, 5, 11 | 139 | 1.00 | 82% | 91% | 99% | 0.75 |
| Acts | 7, 14 | 88 | 1.00 | 53% | 91% | 100% | 0.71 |
| Romans | 4, 8 | 64 | 1.00 | 91% | 100% | 100% | 0.79 |
| 1 Corinthians | 4, 8 | 34 | 1.00 | 85% | 94% | 97% | 0.70 |
| 2 Corinthians | 3, 7 | 34 | 1.00 | 88% | 100% | 100% | 0.70 |
| Galatians | 3 | 29 | 1.00 | 93% | 100% | 100% | 0.69 |
| Ephesians | 3 | 21 | 1.00 | 95% | 95% | 100% | 0.80 |
| Philippians | 2 | 30 | 1.00 | 93% | 97% | 100% | 0.75 |
| Colossians | 2 | 23 | 1.00 | 96% | 100% | 100% | 0.67 |
| 1 Thessalonians | 3 | 13 | 1.00 | 100% | 100% | 100% | 0.76 |
| 2 Thessalonians | 2 | 17 | 1.00 | 88% | 100% | 100% | 0.71 |
| 1 Timothy | 3 | 16 | 1.00 | 88% | 94% | 100% | 0.71 |
| 2 Timothy | 2 | 26 | 1.00 | 92% | 96% | 100% | 0.66 |
| Titus | 2 | 15 | 1.00 | 93% | 93% | 100% | 0.74 |
| Philemon | 1 | 25 | 1.00 | 96% | 96% | 100% | 0.78 |
| Hebrews | 3, 7 | 47 | 1.00 | 77% | 89% | 100% | 0.67 |
| James | 3 | 18 | 1.00 | 83% | 100% | 100% | 0.70 |
| 1 Peter | 3 | 22 | 1.00 | 77% | 86% | 100% | 0.61 |
| 2 Peter | 2 | 22 | 1.00 | 73% | 95% | 100% | 0.58 |
| 1 John | 3 | 24 | 1.00 | 83% | 100% | 100% | 0.76 |
| 2 John | 1 | 13 | 1.00 | 77% | 100% | 100% | 0.80 |
| 3 John | 1 | 15 | 1.00 | 87% | 93% | 93% | 0.70 |
| Jude | 1 | 25 | 1.00 | 88% | 92% | 100% | 0.70 |
| Revelation | 5, 11 | 33 | 0.98 | 39% | 82% | 100% | 0.81 |

All 66 books: 3,090 verses sampled; median likeness 0.99; 48% the same words in the same order; 68% at least 95% alike; 92% at least 80% alike.

## Against the NRSV, by book

| Book | Chapters sampled | Verses | Median likeness | Same words in the same order | Nearly so (95% or more) | Close (80% or more) |
|---|---|---|---|---|---|---|
| Genesis | 22 | 24 | 0.88 | 0% | 8% | 83% |
| 1 Kings | 12 | 33 | 0.86 | 12% | 21% | 61% |
| Job | 21 | 34 | 0.86 | 18% | 26% | 62% |
| Psalms | 51 | 19 | 0.89 | 32% | 37% | 74% |
| Isaiah | 40 | 31 | 0.90 | 10% | 26% | 71% |
| John | 3 | 36 | 0.80 | 0% | 3% | 53% |
| Romans | 8 | 39 | 0.91 | 15% | 26% | 87% |
| 1 Esdras | 4 | 63 | 1.00 | 59% | 83% | 98% |
| 2 Esdras | 3, 10 | 95 | 0.77 | 13% | 17% | 42% |
| Tobit | 6 | 17 | 0.13 | 0% | 0% | 0% |
| Judith | 8, 16 | 61 | 0.73 | 5% | 10% | 39% |
| Wisdom of Solomon | 7, 13 | 49 | 0.86 | 20% | 27% | 67% |
| Sirach | 3, 24 | 61 | 0.70 | 5% | 7% | 25% |
| Baruch | 3 | 37 | 0.80 | 8% | 11% | 54% |
| 1 Maccabees | 4, 10 | 150 | 0.98 | 46% | 68% | 94% |
| 2 Maccabees | 7, 12 | 87 | 0.98 | 40% | 75% | 98% |
| 3 Maccabees | 4 | 21 | 1.00 | 62% | 81% | 95% |
| 4 Maccabees | 9 | 32 | 0.99 | 50% | 72% | 100% |

Apocrypha sample: 673 verses; median likeness 0.93; 45% at least 95% alike. Old and New Testament controls: 216 verses; median 0.87; 20% at least 95% alike (these books follow the ESV, which is itself close to the NRSV, both being revisions of the RSV).
