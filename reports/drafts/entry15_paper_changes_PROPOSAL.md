# Entry 15: proposed paper changes (P1, P2, P3a), for the owner's approval

**Status: proposal only. Nothing below is in the paper.** All results are post hoc (pre-registration entry
15, declared 28 Nov before any of these analyses ran). P3b, P4 and P5 are still running; their changes
will be proposed when they are reported. Records and reports: `reports/v2/entry15/`.

## What was checked before any number was read

- **Corpora.** Every regenerated corpus whose source text is unchanged reproduces its archived plug-in
  ratio exactly: 114 of 114 (96 language corpora, 18 control corpora). The 24 Old Tamil corpora are new
  draws (its text changed upstream; limitation 19), and the 3 adversarial-control corpora differ, because
  that control is calibrated to all language corpora, Old Tamil included.
- **Task D, per language** (`p3a_sister_check.md`). The `candidates` tier, original rule, original split:
  every non-Tamil per-language mean equals the archived one at the reported decimal, 12 of 12 (three runs).
- **Task C/D, pooled** (`p3_consistency.md`). Against the archived aggregates, 130 of 132 checks pass.
  The two failures, and the one failure in the per-language file, are in the revised rule or the cognate
  matcher in sampler A, seeds 3-5. In `candidates` and `none` every other language, Old Tamil
  included, is a reference, so a changed Old Tamil text can change another language's pick. The original
  rule never picks the new Old Tamil reference for another language (0 of 288); the revised rule does in 13
  of 288, the cognate matcher in 139 of 288. Every `related`-tier check and every original-rule check passes.
- **P2** reproduces the paper's Task A entropy-rule calls exactly from the archived values (42 of 60
  languages, rigid control 3 of 3, every other control 0 of 3).

## Proposed changes

### 1. Section 4.1: why the entropy rule calls the rigid control language (P2, review item 31)

After "... the rigid control in the entropy classifier's case." insert:

> The rule's interval explains this (post hoc, entry 15). Fitted on all 78 Indus-point corpora, as for
> Sproat's corpora in Section 4.2, it calls a corpus language if its ratio lies in [0.385, 0.677]. That
> interval excludes all 18 control corpora, the rigid control below it (0.20-0.22) and the other five
> above it (0.68-0.72), and includes 44 of the 60 language corpora. In Task A, however, each source is
> judged by an interval fitted without that source. Without the rigid control no non-linguistic training
> corpus has a low ratio, and the best interval reverses: language is anything outside [0.673, 0.729],
> where the other five controls lie. The rigid control is therefore called language, although its ratio
> is below every language corpus (0.31-0.80). The failure belongs to a single interval learnt from the
> controls at hand, not to the statistic.

Source: `reports/v2/entry15/p2.md` (archived values; the regenerated values give [0.462, 0.678] and the
same calls for the rigid control).

### 2. Section 4.1: Rao et al.'s estimator at their corpus size and by script type (P1, item 12)

After "... samples of 2,906 texts give 0.59 for weather icons and 0.60 for emoticons." insert:

> Two post-hoc checks (entry 15) ask whether this depends on corpus size or script type. Rao et al.
> computed their value on 1,548 distinct texts. Dropping repeated texts and drawing 1,548 (three draws
> per corpus) raises every value (language corpora 0.49-0.72, against 0.39-0.69 at Indus size; the four
> languages whose texts are unchanged) and leaves the result as it was: all nine synthetic structured
> corpora stay inside the language range, and the rigid and i.i.d. controls stay far outside it (0.16 and
> 0.99). Within one script type the answer depends on size. At Indus size the nine structured corpora
> (0.59-0.64) lie above the logo-syllabic range (0.47-0.57) and inside the alphabetic range, and above the
> logographic range (0.39-0.54) unless today's Old Tamil corpora, which reach 0.63, are included; at 1,548
> distinct texts all nine lie inside all four ranges. Attested systems at 1,548 distinct texts: barn stars,
> emoticons, Pictish and kudurrus lie inside the language range and Vinča signs above it. Weather icons
> and totem poles (0.75) lie just above it without Old Tamil and inside it with today's Old Tamil
> (maximum 0.76). Systems with fewer than 1,548 distinct texts (all but weather icons and emoticons) are
> scored whole, so they are not size-matched.

Source: `reports/v2/entry15/p1_rao_{no_tamil,all,archived}.md` (system means) and `p1_rao.json` (each
corpus; the ranges above are per corpus, without Old Tamil unless stated).

### 3. Section 4.3: the constant-answer floor (P3a, items 8 and 34)

After "... not what decipherment without a relative could do." insert:

> These scores are also below what a constant answer gets. Giving every sign the corpus's most frequent
> unit value scores 6-20% of tokens (the constant-answer floor; means of 7-16% by script type and
> sampler). Under the primary rule, no logographic, syllabic or logo-syllabic corpus in `none` beats its
> own floor (0 of 108), and 7 of 36 alphabetic corpora do (revised rule: 1 of 108 and 11 of 36; entry
> 15, post hoc, rerun of the three main runs at the Indus point, original corpora only). The best single
> corpora in Table 15 are all alphabetic and exceed their own floor by 1-12 points. Sign-type accuracy in
> `none` averages 1.2% (at most 13.1% in one corpus).

Source: `reports/v2/entry15/p3.md` (floor table, five best `none` corpora); the ranges, counts and
type accuracy here exclude Old Tamil (the report's floor table includes the new Old Tamil draws).

### 4. Section 4.3: Indo-European pairs in `none` (P3a, item 33)

After the paragraph under Table 15 insert:

> For hidden Latin and hidden Sanskrit the `none` references include a distant relative, each other. The
> primary rule never picks it: both always pick Sumerian. The revised rule picks Latin for hidden Sanskrit
> in 14 of 24 corpora (sampler A, seeds 0-5; mean over all 24, 5.1%) and never Sanskrit for hidden Latin.
> The best `none` corpora are read through unrelated references (post hoc, entry 15).

### 5. Section 6: correction to the reproducibility statement

Replace "Old Tamil values regenerate only as new draws." with:

> Old Tamil values regenerate only as new draws, and so do values that use an Old Tamil text without
> hiding it: the adversarial control, calibrated to all language corpora, and a `candidates` or `none`
> result of another language whenever an Old Tamil reference wins the pick. In the entry-15 rerun the
> new Old Tamil reference won picks of the revised rule and the cognate matcher, never of the primary rule.

### 6. Appendix A, row 35, and Appendix B

Add to row 35: the results above, with the commits `b88d3ab`, `c2178d2` and the P3b, P4 and P5 commits
when they exist. Appendix B (Table 25): add entry 15 as "post hoc, reported separately", with its two
scope amendments (P5 box first, then box only).

## Not proposed

- The P3a pooled means (Table 15) stay as published. The rerun reproduces them for the original corpora;
  the new Old Tamil draws do not replace the published values.
- P1's per-script-type ranges are not proposed as a new table; the counts are in the report.
