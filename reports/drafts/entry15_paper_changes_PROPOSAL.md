# Entry 15: proposed paper changes (P1, P2, P3a, P3b, P4, P4-S), for the owner's approval

**Status: items 1-10 approved by the owner on 29 Nov and applied (commits `cb1daeb`, `5423b15`). Items
11-12 (P4-S) and 13-15 (P5), at the end, are proposals only and are not in the paper.** All results are
post hoc (pre-registration entry 15, declared 28 Nov before any of these analyses ran; P4-S declared as
amendment 3 on 29 Nov before it ran). Every entry-15 part is now complete. Records and reports:
`reports/v2/entry15/`.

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
- **P3b, corrected split** (`p3b_sister_check.md`). 72 of 72 checks pass. Every non-Tamil per-language
  mean (`candidates`, original rule, before and after the cognate step, samplers A and B, seeds 0-2 and
  3-5) equals the archived one at the reported decimal, 32 of 32. 176 records were written at `f0051d3`
  and 64 at `9ecd4c5`, after the container restarted and the driver resumed; the two commits differ
  only under `reports/`.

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

Add to row 35: the results above, with the commits `b88d3ab`, `c2178d2`, `2bfb682`, `850c00d` and the P5
commit when it exists. Appendix B (Table 25): add entry 15 as "post hoc, reported separately", with its
two scope amendments (P5 box first, then box only).

### 7. Section 3: what the original rule's sister choices are (P3b, item 6)

After "... so scores in the `candidates` tier measure the choice of reference as much as recovery." insert:

> In sampler A it picks a Sumerian text for every corpus whose hidden language is not Old Tamil (96 of
> 96; also for all 24 new Old Tamil draws): the sister when the hidden language is Sumerian, Sumerian
> itself otherwise. Its 20% is therefore exactly the hidden-Sumerian corpora. In sampler B it also picks
> the sister for 10 of the 72 other original corpora, all syllabic (Sanskrit 6, Latin 4) (post hoc, entry
> 15; corrected split, seeds 0-5).

Source: `reports/v2/entry15/p3.md`, "References chosen, by hidden language" (a table not declared in entry
15, added after reading the item-6 table and labelled so).

### 8. Section 4.4: where `candidates` recovery comes from (P3b, item 6)

After the paragraph under Table 17 (ending "... is smaller in ratio but larger in points: 15.9% against
30.2%.") insert a new paragraph:

> `candidates` recovery depends on which reference the rule picks (post hoc, entry 15; corrected split,
> original corpora). Under the original rule, sampler-B corpora score 23-26% when the sister is chosen
> and 4.0-5.1% when it is not; in sampler A the chosen corpora are the hidden-Sumerian ones, at 4.6-5.0%,
> against 1.5-2.0% for the rest. All six sampler-B corpora at or above 50% were read through
> their sister: five Sanskrit syllabic corpora and one Sumerian alphabetic corpus. Finnish, the
> best-recovered language in `related` under sampler B (38.9-42.5%), scores 2.1-3.6% in `candidates`,
> because the original rule never picks its sister.

Source: `p3.md` (item 6 table; per-language table). The ranges above exclude Old Tamil; the report's item-6
table includes the new Old Tamil draws (sampler B, not chosen: 3.8-4.6%).

### 9. Sections 4.4 and 4.6: the constant-answer floor with a relative (P3b, items 8 and 34)

In Section 4.4, after the paragraph of item 8, insert:

> Under the original rule no logographic corpus beats its constant-answer floor (Section 4.3) in either
> tier or sampler, even with the relative as the sole reference (0 of 48 original corpora; best 6.5%,
> floors 6-19%). In `related`, 19 of 24 alphabetic corpora beat it in sampler A and 24 of 24 in sampler B
> (post hoc, entry 15; corrected split, seeds 0-5).

In Section 4.6, after "The sampler contrast shows only when the sister is the sole reference." insert:

> Under sampler A no logo-syllabic corpus beats its constant-answer floor even then (0 of 24 original
> corpora in `related`, seeds 0-5; best 9.4%); under sampler B 13 of 24 do (post hoc, entry 15).

Source: `p3.md` floor table (which includes the new Old Tamil draws); the counts above exclude them.
Depends on item 3, which defines the floor in Section 4.3; without item 3, the definition moves here.

### 10. Section 3.10: the solver with an identical relative on benchmark corpora (P4, item 11)

After "... which we have not explained." insert a new paragraph:

> **EM with an identical relative at benchmark conditions (post hoc, entry 15).** To test the solver on
> the benchmark's own corpora, we gave it the best possible relative: the `related` tier with a sister
> built from the other half of the same source text with no sound change and no word replacement
> (sampler A, original split, which also lets identical clauses fall in both halves; Indus point, seeds
> 0-2, 15 corpora per script type; Old Tamil from today's text). Under the original rule mean recovery
> is 50.9% for alphabetic corpora, 32.0% syllabic, 5.1% logo-syllabic and 1.2% logographic. With
> homophony, polyvalence and allographs removed it is 69.4%, 43.2%, 8.2% and 1.8%: on average only
> alphabetic corpora reach the 50% success threshold, 6 of 15 syllabic corpora reach it individually,
> and no logographic or logo-syllabic corpus does in either variant. Logographic and logo-syllabic means
> stay below the constant-answer floor (12.8% and 11.9%; Section 4.3). The revised rule lifts
> logographic corpora to about the floor (12-14%) and changes the other types by at most 2 points.
> Sumerian stays below 10% in every script type, even alphabetic without homophony (6.2%, floor 19.9%);
> we have not established why. Under sampler A, then, this solver does not read logographic or
> logo-syllabic corpora of Indus size even with an identical relative, so its failures on those types
> say nothing about whether such a corpus could be read with a relative. Sampler B was not tested here;
> with the corrected sister it does better on logo-syllabic corpora (Section 4.6).

Source: `reports/v2/entry15/p4.md`. The declared reading is the first table there; the floor, revised-rule,
baseline and language-by-script tables are labelled as not declared. Depends on item 3 for the floor's
definition.

## Follow-up proposals from P4-S (not approved; not in the paper)

P4-S (`reports/v2/entry15/p4s_sumerian.md`, amendment 3) rebuilt P4's corpora and zero-distance sisters
without running the solver. Its declared reading: neither declared pattern holds, so the check does not
establish why Sumerian fails. Outside that reading it shows that the sister step re-spells every unit
through the language's phoneme list and drops other characters, even at zero distance. The same step
runs for every sister in every run. Checked on today's Old Tamil text only.

| Cell | Sister tokens unchanged | Hidden tokens whose unit the sister has (without the sister step) |
|---|---|---|
| Old Tamil, logographic | 0.000 | 0.000 (1.000) |
| Old Tamil, logo-syllabic | 0.948 | 0.528 (0.857) |
| Sumerian, logographic | 0.536 | 0.607 (1.000) |
| Sumerian, logo-syllabic | 0.862 | 0.858 (0.994) |
| Sumerian, syllabic / alphabetic | 0.999 / 1.000 | 1.000 / 0.966 |

### 11. Section 3.10: replace "we have not established why." in the item-10 paragraph with

> Part of the cause is how the sister is written. Even with no sound change, the sister step splits each
> unit into the language's phonemes and drops any other character, so Sumerian logograms lose their
> sign-index digits and hyphens (`sila3` becomes `sila`): 46% of the sister's tokens change in
> logographic corpora and 14% in logo-syllabic ones, and those units cannot be right before the cognate
> step. In syllabic and alphabetic corpora the Sumerian sister is effectively unchanged (at least 99.9% of
> tokens identical), yet recovery stays at 1.5% and 6.2%; there Sumerian's two halves differ more in
> unit frequencies than any other language's, but we have not established that this is the cause (post
> hoc, entry 15, amendment 3).

### 12. Section 3.8: a limitation, after "... except the cognate step with the true correspondences (Section 3.6)."

> The sister step also rewrites some units where no sound changes, because it re-spells each unit through
> the language's phoneme list: Old Tamil logograms move from Tamil script into transliteration, and
> Sumerian logograms lose sign-index digits and hyphens. Those units can never be right before the
> cognate step in the `related` and `candidates` tiers. With a zero-distance sister this caps primary
> recovery at 0% for Old Tamil logographic corpora and at about 53% for Old Tamil logo-syllabic ones (61%
> and 86% for Sumerian). The same rewriting happens in every run, so Old Tamil and Sumerian values in
> those two script types are held down by it, not only by the solver (post hoc, entry 15, amendment 3;
> checked on today's Old Tamil text).

## Proposals from P5 (not approved; not in the paper)

P5 (`reports/v2/entry15/p5.md`, commit `ae97f18`): sampler B over the plausible box, corrected split, seeds
0-2, 720 corpora, 656 valid. **Declared reading:** sampler B's spread of box-panel cell means (`candidates`,
original rule, primary) is 16.3 points (6.0%-22.3%), against sampler A's 1.3 and the A-B contrast of about
10 points, so duplicate rate and inventory matter at least as much as the sampler for B and the draft's
statement must change. The spread is not an artefact of B's larger panel: on A's 10 combinations B
spans 21.1 points. A per-cell table, labelled as not declared, shows where it comes from.

### 13. Section 4.5: replace "Within one sampler, duplicate rate and inventory matter much less (Table 18, Figure 3). Across the plausible box, sampler A stays between 2.9% and 4.2% in the box panel (the 10 combinations valid in every box cell). The box does not bound recovery across samplers, though." with

> Within sampler A, duplicate rate and inventory matter much less (Table 18, Figure 3): across the
> plausible box it stays between 2.9% and 4.2% in the box panel (the 10 combinations valid in every box
> cell). Within sampler B they matter at least as much as the sampler (post hoc, entry 15; corrected
> split, seeds 0-2, plausible box only). Its box-panel cell means (15 combinations valid in every box
> cell) range from 6.0% to 22.3%, a spread of 16.3 points, larger than the A-B contrast at the Indus
> point (Table 17), and fall steadily as either setting rises, from 22.3% at duplicate rate 0.2 and 400
> sign types to 6.0% at 0.4 and 700 (inventory counts unmerged variants, Section 3.9). Both parts of
> `candidates` recovery move: the share of corpora in which the original rule picks the sister falls
> from 0.50 to 0.22, and recovery when it does from 41.9% to 21.7%. Under the revised rule, which picks
> the sister in 53-64% of corpora throughout, cell means range from 18.6% to 25.5%. The box therefore
> bounds recovery neither across samplers nor within sampler B.

The next sentence ("The 37 sampler-B corpora whose measured duplicate rate and inventory fall inside it
...") stays.

### 14. Summary (Section 1): replace "Within sampler A, duplicate rate and inventory change recovery less under the primary rule, but recovery there sits near its floor (Section 4.5)." with

> Within sampler A, duplicate rate and inventory change recovery less under the primary rule, but
> recovery there sits near its floor; within sampler B they change it at least as much as the sampler
> does (post hoc; Section 4.5).

### 15. Finding 4 (optional): after "with the relative as the only reference, 15.9% against 30.2%." insert

> Within sampler B, duplicate rate and inventory inside the plausible box move it from 6.0% to 22.3%
> (post hoc; Section 4.5).

Source for 13-15: `p5.md` (declared table and the not-declared per-cell table). Steady fall: every row and
column of the 3 x 4 box decreases as duplicate rate or inventory rises.

## Not proposed

- The P3a pooled means (Table 15) stay as published. The rerun reproduces them for the original corpora;
  the new Old Tamil draws do not replace the published values.
- P1's per-script-type ranges are not proposed as a new table; the counts are in the report.
