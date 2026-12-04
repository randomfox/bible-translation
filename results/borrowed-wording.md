# How closely the wording follows the ESV and the NRSV

Measured on 2026-12-04, with the owner's permission to fetch sample chapters of the two versions for comparison.

## Result

- **New Testament:** in the sample, 74% of verses have the same words in the same order as the ESV, and 93% are at least 95% alike. The median verse is identical.
- **Old Testament:** 35% of sampled verses have the same words in the same order as the ESV, 56% are at least 95% alike and 89% at least 80% alike.
- **For scale:** the translation's median likeness to the BSB on the same verses is 0.72, and the ESV's own likeness to the BSB is 0.71. Two independent modern translations of the same verse are about that alike. The translation's likeness to the ESV is 0.99.
- **Apocrypha:** 1 Esdras and 1–4 Maccabees stand to the NRSV as the New Testament stands to the ESV. Wisdom and Baruch are close in part. Tobit, Judith, Sirach and 2 Esdras 3 and 10 are not close.
- **What this means:** across most of the Bible the text is the ESV's wording with the changes this project has made to it (Yahweh for "the LORD", capital pronouns, smoother phrasing, the corrections of the review), and in five Apocrypha books the NRSV's. It is not an independent translation in those parts. Both versions are under copyright.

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
