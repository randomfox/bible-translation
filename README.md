# The Claude Translation

A new English translation of the 66-book Bible, made directly from the Hebrew, Aramaic and Greek and compared verse by verse with the King James Version. To read it on Android beside the KJV, the BSB, the WEB, the YLT and the original-language texts, use [Bible Reader](https://github.com/randomfox/bible-reader), which has it built in.

> **Made with Claude.** The translation, the comparison notes and the judgements about which reading a passage most likely means were all produced by Claude, Anthropic's AI model, working under the direction of the repository's owner. No human biblical scholars or translation committee have reviewed them. They will contain mistakes, some of them significant. Use the translation for reading and comparison, not as an authority, and check any passage that matters against established translations and the original texts.

## What's here

| | |
|---|---|
| **Bible Reader (Android)** | In its own repository, [randomfox/bible-reader](https://github.com/randomfox/bible-reader), with the APK on its [releases page](https://github.com/randomfox/bible-reader/releases/latest). It reads the translation from this repository's releases; see [Releases](#releases). |
| **The translation** | `data/translation/` holds one tab-separated file per chapter, `ref` then text. The English was smoothed on 2026-11-30: Hebrew and Greek turns of phrase that English does not use ("behold", "and" opening sentence after sentence, ", saying," before a quotation, "Thus says Yahweh", "into the hand of", "lest") were recast without changing the meaning, in about 7,300 verses. The rules are in [INSTRUCTIONS.md](INSTRUCTIONS.md#english-phrasing). |
| **Comparison with the KJV** | 2,097 recorded differences in the 66 books, each with a category, a severity, both readings and the evidence: `data/compare/`, `results/flags.tsv`, and the summary page `results/kjv-comparison.html` (open it in a browser). Capitalised pronouns: the judgement calls and places to review are in `results/capitalisation-review.md`. 83 contested readings (65 in the Old and New Testaments, 18 in the Apocrypha) were decided from their context, from how their earliest readers and translators took them, and from how the same words are used in other writings of the period. Each has a verdict, a confidence level and the other possible meanings: read `results/contested-readings.md`, or use `results/ambiguities.tsv`; both are made by `scripts/verdicts.py`. |
| **Explained words** | Short notes on about 200 words a first-time reader may not know (measures, money, feasts, offerings, peoples, places): `data/glossary.tsv`. `scripts/glossary.py` checks the file and finds the words in the text, and `scripts/pack.py` puts both into the pack, so Bible Reader (0.11.0 and later) can underline a word and show its note. The notes are a reading aid and not part of the translation. |
| **Words of Jesus** | Marked for red-letter display in 2,047 verses, using the translation's own quotation marks for where each speech starts and ends, and the World English Bible's red-letter edition for who is speaking: `data/words_of_jesus.tsv`, made by `scripts/words_of_jesus.py`, with a review of every disagreement with the WEB and the KJV in `results/words-of-jesus.md`. See [EXPORT.md](EXPORT.md#the-words_of_jesus-table). |
| **Comparison with the BSB** | Every verse of the 66 books was also read against the Berean Standard Bible, under the same rules and severities as the KJV comparison. 403 differences are recorded, each with a category, a severity, both readings and a note: `data/compare_bsb/`, with a summary for each book of what recurs and what matters most. Bible Reader shows them as notes, marked by a green ring after the verse. The summary page `results/bsb-comparison.md` adds measured similarity overall and book by book, the verses each leaves out, recurring word choices, and where the BSB stands on the 12 major KJV differences, with per-verse scores in `results/bsb-scores.tsv`; it is made by `scripts/compare_bsb.py`. The review tools are in `scripts/bsb.py`, and the rules in [INSTRUCTIONS.md](INSTRUCTIONS.md#the-comparison-with-the-bsb). |
| **Comparison with Gemini** | `scripts/compare_other.py` serves a local page that sets the Claude translation (by default the third translation in progress in `claude-3rd-translation/`; `--claude-dir data/translation` for the released text) beside a second translation made by Gemini (`other-translation/`, in progress), the KJV and the BSB, one column each; click a verse to read it in context in all four. Notes written there on a verse or run of verses (which translation to follow, and how the Claude text should change) are saved in `data/choices.tsv`, and "Export for Claude" writes them with each passage to `results/choices-for-claude.md` to work from. |
| **Database** | `bible.sqlite` has the translation, the KJV, the source texts and the differences, with the reading each passage most likely means. See [EXPORT.md](EXPORT.md). |
| **How it was made** | [INSTRUCTIONS.md](INSTRUCTIONS.md) gives the per-chapter method: translate from the source first, then compare with the KJV. `scripts/` holds the tools. |

## Capitalised pronouns

The translation capitalises pronouns that refer to God, Jesus or the Holy Spirit (He, Him, His, You, Your, My, Who), as the NKJV and NASB do. In Old Testament prophecy it does so only in passages the New Testament applies to Jesus. The original languages have no capital letters, so this is a reading aid, not part of the text.

## Releases

The translation is released for Bible Reader as GitHub releases tagged `ct-<version>`. Each holds `CT.db.gz`, the translation and its notes as one SQLite pack, and `ct.json`, with its version, size, SHA-256 and download URL. The version is a hash of the pack's contents. Bible Reader bundles the [latest release](https://github.com/randomfox/bible-translation/releases/latest) when it is built, and installed apps offer it as an update on their Translations screen.

To release a change to the translation:

1. Rebuild `bible.sqlite` with `scripts/export.py`.
2. Add an entry at the top of [CHANGELOG.md](CHANGELOG.md) saying what changed, then commit and push. The pack carries the changelog, and Bible Reader (0.10.0 and later) shows the new entries after the update and all of them under About → What's new.
3. Run `scripts/release.sh`. Its release notes are the newest changelog entry, unless you give others as its argument. It builds the pack with `scripts/pack.py`, tags the current commit and publishes the release as the latest. If the translation hasn't changed since the last release, it does nothing.

Keep the latest release a translation release: Bible Reader reads `ct.json` from whichever release GitHub marks as latest.

## Sources

- **Old Testament:** the Westminster Leningrad Codex, through the Open Scriptures Hebrew Bible.
- **New Testament:** the SBL Greek New Testament.
- **Comparison texts:** the KJV, from eBible.org, and Scrivener's Textus Receptus.

## Numbers

| | |
|---|---|
| Verses translated | 31,155, in Hebrew and SBLGNT numbering |
| Recorded differences from the KJV | 2,097, in 6.6% of verses |
| By severity | 1,746 nuances, 339 notable changes, 12 changes in what a passage says |
| Most common causes | interpretation 603, word sense 576, manuscript differences 500 |

## Licence

The translation, the notes and the scripts are dedicated to the public domain under [CC0 1.0](LICENSES/CC0-1.0.txt). The New Testament is translated from the SBLGNT, © 2010 Society of Biblical Literature and Logos Bible Software, CC BY 4.0, so anyone republishing it should keep that credit. See [LICENSE.md](LICENSE.md) for every source's terms.
