# Response to the internal referee-style review of the paper draft (2026-11-28)

After R. Sproat's comments on the draft (28 November), an independent reader with no project context
reviewed the whole draft as a referee would and raised 58 points. Each was checked against the
repository. This file records what was done with each. Item numbers are the reviewer's. Commits:
`8a53792` (part 1), `2978ac4` (part 2). No result changed; several statements were corrected.

## Fixed in the draft

| Items | What was wrong | What changed |
|---|---|---|
| 1, 2 | "At or below 4.8%" was the `none` tier under the post-hoc revised rule, yet the conclusion applied it to `candidates` too, and "every run" ignored the sweep (up to 7.1%) | Primary 3.3% (revised 4.8%) in the three main runs, sweep 4.6% (7.1%); `candidates` given separately (2.4-12.9% with the sister among them) |
| 3, 13 | Finding 1 held only for the full sign set; the merged ratio separates the i.i.d. control; the heading said the smoothed estimator separates "only" the i.i.d. control | Finding 1 and the heading restricted and corrected; the rule's treatment of both baselines stated |
| 5 | "Two samplers that the published statistics cannot tell apart" was unsupported: sampler A meets the targets more often (top-sign share 75% against 43%) | Reworded everywhere; per-target, per-sampler table in `reports/v2/repro/target_pass_check.md` |
| 6 | The sampler contrast was given only as a ratio near the floor; part may come from sister overlap | Points given (about 7-11) and the two sister-related explanations stated |
| 9 | "Failures carry over" asserted for all conditions | Scoped to these methods, and the respects in which the benchmark may be harder are listed |
| 10, 36 | Tasks B and C and four of five Task A methods were never reported; `wrong_prior` defined but unreported | Tables 11 (Tasks A and B by regime) and 14 (Task C and the frequency-rank baseline), from the run reports |
| 11 | EM positive control overclaimed | "Matches Knight et al. (2006) at 417 letters"; what it does not test, and the unexplained 100-letter result, stated |
| 12 | "Four of six" attested systems inside the language range; Rao's estimator not flagged post hoc | Three in every regime, kudurrus in one of four; "post hoc" in the abstract and Finding 1 |
| 14 | "Replicate" for a second seed set from the same sources | "Second seed set"; robustness to the draw, not to the choice of sources |
| 16 | Finding 3 held only with the sister among the candidates | Scoped; the no-relative figure (6.5%) given |
| 19 | Which syllable cutter the main results used | Stated: the cutter concerns only real relatives |
| 20 | "Every number can be regenerated" was false for Old Tamil | Exception stated in Section 6 |
| 21, 22, 24, 26 | Section 4.9 written for insiders; "readings", undefined scores; help not tied to the floor; wrong section range | Rewritten: design, strict score, help rule, floor, stages; "readings" renamed predictions |
| 25 (part) | Relationship labels unsourced in the paper | Grandgent and Caldwell quoted with pages; Gundert's dissent noted |
| 27 | "Seal-like clauses" when most windows are ordinary verse or prose | Segment kinds and shares stated |
| 28 | Log-normal over-constrained; z undefined | Parameterisation, z ≈ 3.39 and σ ≈ 0.43, and the achieved mean, median and maximum given |
| 29 | Complication rates not given; "the solver sees only..." contradicted limitation 3; scoring of polyvalent signs and across languages not explained | Rates given; the solver is told the script type; scoring by identical units explained |
| 30 | Controls under-specified; the adversarial control tuned to the statistic | Each control described; circularity stated; no deduplication stated |
| 32 | Kamon in Methods; "every other control built by us" | Result moved to Section 4.2; wording fixed |
| 35, 40 | "Eight families" against ten listed items; four "tasks" that were not tasks | Table 4 (families by question); contributions sentence fixed |
| 37, 39 | "In the appendix" pointers to nothing; "upper bound" not an upper bound | Pointers name the report files; label renamed "original sister" |
| 41, 42, 43, 51 | Inventory range inconsistent; Rao normaliser described three ways; Task B under Question 1; sampling framed as a corpus property | Each corrected |
| 38, 47, 48 (part) | No run table; inconsistent names; terms used before definition | Table 7 (runs) and Table 8 (terms); definitions at first use |
| 50, 52 | Plain summary overclaims; genre check "same order of magnitude" | Corrected |
| 54, 55, 56 (part) | Missing data sources; incomplete references; Rao et al.'s reply to Sproat not cited | Sources and licences added; entries completed and verified on Crossref; reply cited |
| 45 (part) | Results not organised by question | Part A and Part B; positive controls moved to Section 3.10 |

## Decisions for the project owner

1. **Title (items 4, 18).** "Calibrated" overstates the match on targets other than size and length,
   "Blind" sits badly with the cognate step, and "Decipherment Methods" leaves out Question 1.
   Possible: *Can statistics detect or decipher an Indus-sized script? A benchmark on synthetic
   corpora matched to Indus statistics.*
2. **The primary rule (item 7).** The original rule was made primary on 4 October, after results
   (Appendix A, row 12), and it often picks the wrong reference. Options: say this plainly in Section
   3.7 (minimum), or report both rules symmetrically with selection accuracy.
3. **The cognate step (item 18).** It uses the true correspondences. Primary scores are taken before
   it, but the method itself contains an oracle. Options: name it an oracle step throughout (minimum),
   or remove it from the method in a later version.
4. **Code and data release (item 20).** "Available on request" is weak for a benchmark paper.
5. **Pre-registration text (item 23).** Add the pre-registered predictions as an appendix, with dates
   and commits.
6. **Archaeological predictions (item 44).** Keep in Results as Section 4.11, or move to a Discussion
   and drop from the abstract and findings.
7. **Sources only you can supply (items 53, 58).** The person behind the ICIT "personal
   communication"; whether Mahadevan (1977) can be read directly; the author of the expert comment in
   Appendix A row 27; the Kenoyer and Houston acknowledgements.
8. **Challenge (item 57).** Specify it (URL, commitments) or drop it from the contributions.

## Analyses that would answer remaining points (not run; each needs approval and a dated entry)

| Items | Analysis | Cost |
|---|---|---|
| 8 | Constant-answer floor and sign-type recovery for every tier and script type in the main runs | Regenerate corpora; scoring only, if predictions are rerun: hours |
| 12 | Rao et al.'s estimator at their corpus size (1,548 texts) and within each script type | Minutes (no solver) |
| 15 | Per-language means for every headline, and exact permutation tests over languages | From existing reports where they exist; otherwise reruns |
| 6 | Decompose the sampler contrast into choosing the sister and recovery once chosen | Rerun of the corrected-sister Indus point with records kept: hours |
| 17 | Sensitivity sweep for sampler B | Several hours |
| 11 | Positive control at benchmark conditions: a zero-distance sister at the Indus point | About an hour |
| 31 | The entropy rule's thresholds and the rigid control's plug-in values | Minutes |
| 33, 34 | `none` tier for the Indo-European pairs separately; recovery by sign type | Needs the main-run records, which are not in this environment: rerun |

## Update 2026-11-29: entry 15 run, and what entered the paper

All analyses above except the permutation tests were declared as pre-registration entry 15 (post hoc,
28 Nov) and run; reports and records are in `reports/v2/entry15/`. The owner approved proposed changes
1-10 (`reports/drafts/entry15_paper_changes_PROPOSAL.md`) on 29 Nov and 11-15 on 30 Nov, and all are in the draft.

| Items | Outcome | In the draft |
|---|---|---|
| 31 | P2: the entropy rule's interval fitted on all Indus-point corpora excludes every control; under leave-one-source-out it reverses when the rigid control is held out, so the rigid control is called language | Section 4.1 |
| 12 | P1: at 1,548 distinct texts all nine structured corpora stay inside the language range and the controls far outside; within a script type the answer depends on size | Section 4.1 |
| 8, 34 | P3: constant-answer floor and sign-type accuracy by tier and script type | Sections 4.3, 4.5, 4.6 |
| 33 | P3a: the Indo-European pairs in `none` | Section 4.3 |
| 6 | P3b: the original rule's choice of reference, and recovery when it picks the sister and when not | Sections 3.7, 4.5 |
| 15 | Per-language means for Tables 15 and 17 (`p3.md`); the permutation tests were not run | Report only |
| 11 | P4: a zero-distance sister as a positive control at benchmark conditions | Section 3.10 |
| 17 | P5: within sampler B, duplicate rate and inventory move box-panel recovery by 16.3 points, more than the A-B contrast, so the draft's statement changed (declared reading) | Section 1, Finding 4, Section 4.5 |
| - | Reproducibility statement: Old Tamil reference picks also change other languages' `candidates` and `none` values | Section 6 |
| - | P4-S (amendment 3, 29 Nov): why Sumerian fails with a zero-distance sister; the declared reading does not establish the cause, and the sister step rewrites Old Tamil and Sumerian logograms even at zero distance | Sections 3.8, 3.10 |

## Not changed, with reason

- **Item 46 (process history in the main text).** Reduced where it confused, but some history stays
  because it qualifies claims (for example the post-hoc rule). A fuller move to Appendix A is a style
  decision for the owner.
- **Item 56 (further citations: replies to Farmer et al.; Luo et al. 2021).** Not added: none has been
  read or verified yet.
- **Item 25 (a modern Dravidian comparative source).** Caldwell (1875) stays the cited source; the
  limitation stands.
