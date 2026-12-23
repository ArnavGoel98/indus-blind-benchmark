# DESIGN (not approved, nothing run): option B, separating the relative from its text

Written 2026-11-27 as the planning step of option B in `docs/v2_extension_PROPOSAL.md`. **Nothing here is
fetched, declared or run until the project owner approves it and approves the source.** On approval it
becomes a pre-registration entry, committed before any score is computed.

## Question

Every real relative is one text of one genre and period, so the effect of the relationship cannot be
separated from that of the text (limitation 2 of the v2 section). The question here is narrow: **how much of
Malayalam's score belongs to its text?** Malayalam is chosen because Malayalam syllabic is the one
syllabic or logo-syllabic cell that helped on both seed blocks and both Old Tamil texts (entries 12 and 14),
and because its gold table (Caldwell 1875) is defined on the language, not the text, so it carries over to a
second text unchanged. Estonian is left out: its gold is weak and its two syllabic cells did not recur.

## Two parts

**B0, within-text variation (no new source).** The current Malayalam reference (Ezhuthachan, *Adhyatma
Ramayanam Kilippattu*; 15,901 clauses, 42,648 words after normalisation) split into its first and second
halves by clause order. Each half is a reference of 21,324 words. The difference between the halves is the
change in score that text sampling alone produces, with language, author, genre and period held fixed.

**B1, a second text.** One Malayalam prose text in the public domain, normalised with the frozen
`dravidian.script_phonemes` and the same tokeniser as `dravidian.texts`, split into clauses at sentence and
clause punctuation, and truncated (whole clauses) to the current text's 42,648 words. Compared with the
current text at equal size.
- Candidate, **not yet checked**: O. Chandu Menon, *Indulekha* (1889; the author died in 1899, so the text
  is public domain). Whether Malayalam Wikisource holds a complete, clean transcription could not be
  checked on 2026-11-27: the Wikimedia API refused requests from the session's network. Before approval:
  confirm the transcription exists and is complete, read its licence, record revision ids and SHA-256 in the
  manner of `reports/v2/repro/relatives_manifest.json`, and report coverage of the normaliser (letters it
  cannot map) and the yardstick distances to Old Tamil, as for the original relatives, **before any score**.
- If no clean prose text is found, B0 can run alone.

## Corpora and scores

- Old Tamil hidden corpora as already drawn, from the 2026-11-17 text (pinned): seeds 6-11, four script
  types, samplers A and B (48 corpora; the comparison scores are in the 2026-11-17 rerun records, archived in
  `reports/v2/repro/records/`), and seeds
  12-17, syllabic and logo-syllabic (24 corpora; entry 14 records). 72 corpora; no new seeds.
- Per corpus: revised EM, 3 restarts, 60 iterations, `related_real` with each new reference (B0 first half,
  B0 second half, B1), entry-10 scorer, strict primary; reachable ceiling for each. The current-text and
  unrelated-reference scores are read from the existing records, which use the same code and text.
- Code: `frozen-v2.1`, unchanged. The driver lives in `reports/` and only replaces the `clauses` of the
  frozen `Relative` (`dataclasses.replace`), as entry 13 replaced its vowels. Checked before declaration:
  with the original clauses it must reproduce the archived Malayalam scores exactly.
- Cost: 3 EM runs per corpus, about 1-2 hours on 4 cores.

## Readings to fix in the entry (proposal)

- **B0.** Per cell, the mean absolute paired difference between the two halves: the within-text noise.
- **T1.** With the second text, Malayalam syllabic still helps by the C1 rule (at least +5 points over the
  better unrelated reference, ahead in at least 9 of 12 paired corpora) on each seed block.
- **T2.** Per cell, the second text's mean minus the current text's, with paired wins. A cell counts as
  **text-sensitive** if the difference is at least 5 points and at least twice the B0 within-text
  difference for that cell.
- Interpretation, to fix in advance: T1 met and no syllabic cell text-sensitive: the Malayalam syllabic help
  belongs to the language, not to one text. T1 not met, or the syllabic cell text-sensitive: the help
  cannot be separated from the text, and the paper says so.

## Decisions for the owner

1. Approve B0 alone, B0 and B1, or neither.
2. For B1: approve the source after the checks above (existence, licence, coverage, yardsticks).
3. Whether to add Kannada (gold also from Caldwell; its syllabic cells never helped, so it would test only
   whether a second text changes that).
