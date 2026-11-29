# v2 pre-registration

Status: written 2026-10-09 on branch `v2`, before any v2 final run. Every entry here enters the
`frozen-v2` tag. Entries are added before the run they govern and never edited after it; a later
change is a new, dated entry that says what it replaces and why.

## 1. EM language-selection rule (Tasks C and D)

**Declaration.** For v2 final runs, the primary EM solver is the **revised selection rule**
(`knight2006_em`, `rule = "revised"`). The **original rule** (`knight2006_em_original`) is reported
beside it as secondary in every table where EM appears. The v1 paper is unchanged: there the original
rule stays primary.

**What the two rules are** (code unchanged since `frozen-v1`, `src/ibdb/methods/decipher.py`):
- Original: the pooled rare-unit state (OTHER) has learned emissions and unpinned mass, and the
  candidate language is chosen by raw log-likelihood per sign bigram.
- Revised: OTHER emits uniformly and its mass is pinned at 3% for every reference, and the candidate
  is chosen by the gain over a unigram-only model of the same reference, divided by the reference's
  own bigram mutual information.

**Reason.** The original rule's choice is dominated by one reference language, Sumerian, whatever the
hidden language is:
- **v1 main runs, `candidates` tier, all language corpora:** it picks Sumerian for 91% of corpora
  (652/720, sampler A) and 71% (299/420, sampler B). The revised rule picks Sumerian for 0% and 1%.
- **Ugaritic-Hebrew anchor (`reports/v2/ugaritic/results.md`):** in `candidates` (Hebrew plus the
  five v1 languages) the original rule picks Sumerian in all 5 conditions and scores 0% on Task D. The
  revised rule picks Hebrew in all 5 and scores 25-32% of tokens.

**Known weakness of the revised rule, stated now so it cannot be discovered later and explained away.**
It is not unbiased: in v1 sampler A it picks Latin for 58% of corpora (416/720) and Finnish for 33%.
It picks the true sister more often than the original rule (36% vs 28% of corpora, sampler A; 57% vs
47%, sampler B), but far from always. v2 reports which reference each rule picks, by hidden language,
beside every Task C rate.

**Status of the evidence.** The revised rule was written during v1 development after the original
rule was seen to pick Sumerian for almost every corpus (v1 paper, Section 3.7). It is therefore post hoc with
respect to v1. The Ugaritic anchor is the first data it had not been tuned on, and there it picked the
right language in every condition. That is one real case, not a validation.

**What this does not change.** Task D scores stay "before the cognate step". Thresholds (50% of
tokens) and tiers are unchanged. No other method parameter changes.

## 2. Task D scoring with a realistic sister (sister-v4)

Declared 2026-10-09, before sister-v4 is built (plan: `docs/v2_sister_plan.md`).

**Why a new scorer.** v1 scored "before the cognate step" by inverting the sister-to-hidden table,
which was one-to-one. Sister-v4 has mergers (several hidden sounds share one sister sound) and
context-dependent changes (one hidden sound has several sister sounds), so that inversion is no
longer defined.

**Gold values.** The generator records, for each hidden unit, its **regular reflex**: the sister unit
it becomes where no context-dependent rule applies. It also records every **attested reflex**: each
sister unit the hidden unit actually becomes somewhere in the sister text. Units are scored at the
script's unit level (phoneme, syllable or word form).

**Primary: strict score.** A sign token counts as correct when the solver's predicted sister unit is
the regular reflex of that token's hidden value. Several signs mapped to one sister unit all count
(many-to-one accepted). Reflexes produced by context-dependent rules count as wrong.

**Secondary: lenient score.** As strict, but a prediction counts as correct when it is any attested
reflex of the token's hidden value.

**Unchanged from v1.**
- Every token counts. Units with no sister counterpart (word dividers, determinatives) are
  unrecoverable.
- The 50% token threshold.
- Score labels: both scores are "before the cognate step". The solver is never given the
  correspondence table.

**Scope.** This scorer is used for sister-v4 runs only. Runs with the v1 sister keep the v1 scorer, so
v1 numbers stay comparable. The Ugaritic anchor already scores this way (gold = the regular Hebrew
correspondent, many-to-one accepted); it has no attested-reflex list, so it reports the strict score
only.

## 3. Sister-v4 targets corrected for Hebrew spelling (POST HOC amendment)

Declared 2026-10-10, before any new grid run and before the corrected targets below are measured
with this method. **This entry is post hoc.** It was written after the calibration against the
targets of the sister plan failed (`reports/v2/sister/yardsticks.md`: no language matched in either
setting), and after an approximate exploratory check had suggested why
(`reports/v2/ugaritic/orthography_check.md`: about 0.09 bits and 58%). Those approximate values are
not used. The original targets and their failure stay on record and are reported first.

**Reason.** The original targets measured Ugaritic against Hebrew *as written*. Masoretic spelling
writes many vowels with the letters ו, י and ה (matres lectionis); Ugaritic spelling does not. So
part of the Ugaritic-Hebrew distance was a difference in spelling conventions, not in language. Our
synthetic hidden languages and sisters share one spelling convention (all phonemes written), so the
spelling component should not be in their target. The corrected targets aim to measure language
distance only.

**Method for removing vowel letters (fixed now).** It works per word, on the OSHB pointed text as
written (ketiv letters with the pointing OSHB gives them), with accents ignored. A letter is removed
as a vowel letter when:
1. **ו holam male:** ו carries holam U+05B9 and the preceding letter has no vowel point. (Consonantal
   ו with an o-vowel is encoded with U+05BA, holam haser for vav, and is kept.)
2. **ו shureq:** ו carries only a dagesh (U+05BC), is not the first letter of the word, and the
   preceding letter has no vowel point. Word-initial וּ (the conjunction) is kept, because Ugaritic
   writes the conjunction w.
3. **י after i/e vowels:** י carries no point of its own and no dagesh, and the preceding letter has
   hiriq, tsere or segol.
4. **Final ה:** the last letter of the word is ה without mappiq (dagesh), and the preceding letter has
   qamets, segol, tsere or holam.

Kept in all cases: א (quiescent aleph is etymologically consonantal and is written in Ugaritic too),
ו and י with their own vowel or dagesh-plus-vowel, and every other letter. Shin and sin stay
collapsed and final forms stay folded, as in the anchor.

**Measurement.** Every Ugaritic-Hebrew yardstick is recomputed with the shared code against the
vowel-letter-removed Hebrew, for the text, the word types and the word pairs. Uncertainty is reported
two ways:
- **Sampling:** a bootstrap over Ugaritic texts (readable segments, resampled with replacement, 200
  replicates; word and word-pair statistics recomputed from the resampled segments' tablet lines).
  The 95% interval is reported.
- **Method:** three rule variants, each changing one choice: (a) also remove quiescent א; (b) keep
  final ה; (c) treat word-initial וּ as a vowel letter. The range over the variants is reported.

**Corrected targets.**
- `close`: the point estimates of the main method.
- `distant`: twice the JSD above floor, half the chance-corrected shared word forms and word pairs.
  This is still a guess, not a measurement.
- Tolerance half-widths are the original ones (JSD 0.04 for `close`, 0.06 for `distant`; word forms
  0.10; word pairs 0.10), or half the width of the bootstrap 95% interval if that is larger.
- Verbatim (6+ letters) stays a constraint: at most 2%, or the upper bootstrap bound if that is higher.

**Sister source text: contiguous blocks (tested before the grid).**
- The hidden half and the sister half are cut from the source text in contiguous blocks of
  consecutive clauses, assigned to the two halves by a hash of the block index. This stands in for
  "different works": a real relative's texts are different texts, so they share fewer formulaic
  phrases.
- Block sizes tested: 250, 1,000 and 4,000 clauses, plus a plain two-way split (first half, second
  half).
- Test: the v1-like sister and one fixed mid-grid setting (n_cond 4, affix 0.5, lexical 0.35, word
  order 0.5, final-vowel loss 0.3), on seeds 90-91. Verbatim overlap and the other yardsticks are
  reported for every block size.
- Rule: use the largest block size for which each half keeps at least 40% of the source's clauses
  and at least 40% of its word types. If blocks still share formulaic phrases (verbatim
  above the constraint for the v1-like sister), that is recorded as a limitation.
- Hidden corpora for sister-v4 runs are then generated from the hidden blocks (a new split version,
  "v4"). The v1 splits are unchanged for v1 runs.

**Grid and selection.** These are unchanged from the sister plan: the same knobs, the same selection
rule with the corrected targets, dev seeds 90-91 only, then held-out seeds 0-2 with nothing changed.

**Three tiers in v2 `related` and `candidates` results, always reported side by side:**
1. **`harsh`** (lower bound): the settings chosen against the original targets (option A,
   `reports/v2/sister/calibration.json`), which keep 2-8% of shared word forms. For Sumerian, which
   had no grid point at or below 2% verbatim, `harsh` is the grid point with the lowest verbatim (ties
   by loss), measured on the clause split it was calibrated with.
2. **`close`** (corrected, primary): the corrected targets above.
3. **`distant`** (corrected, sensitivity): as above.

**What stays first.** The sister report opens with the original calibration failure.

## 4. v2 `related` tier: a bracket instead of a calibrated sister

Declared 2026-10-11, before any v2 Task C/D run. Synthetic-sister calibration was killed after both
the original and the corrected calibration failed (`docs/v2_negative_results.md`, item 2). This
entry replaces the three tiers of entry 3.

**v2 `related` and `candidates` results report, side by side:**
1. **Upper bound: the v1 sister** (sister-v2 content split; as in the v1 paper). It is closer than any
   real relative (shared word forms 48-76%, verbatim 10-38% by the shared yardsticks). It is scored
   with the v1 scorer.
2. **Lower bound: `harsh`** (sister-v4 with the settings chosen against the original targets, content
   split; `reports/v2/sister/harsh.json`). It keeps 4-8% of shared word forms, harsher than
   Ugaritic-Hebrew, and is scored with the entry 2 scorer (strict primary, lenient secondary).
3. **Beside both: the Ugaritic-Hebrew yardsticks**, as written and with vowel letters removed, and the
   Ugaritic Task D result (33.9%), so readers can place a real relative between the bounds.

The corrected `close` and `distant` settings of entry 3 are not used. Real relatives from different
texts (roadmap rank 6b) will be added as a separate tier by their own pre-registration entry, if
that plan is approved.

## 5. Real related languages (roadmap rank 6b)

Declared 2026-10-15, on approval of `docs/v2_real_relatives_plan.md` and before any download, parse or
measurement for it.

**Pairs, each labelled by relationship in every table:**

| Hidden | Relative | Relationship | Status |
|---|---|---|---|
| Finnish | Estonian | sister | first |
| Latin | Italian | descendant | first |
| Old Tamil | Malayalam | descendant (western Old Tamil dialect) | only after the Wikisource provenance check |
| Old Tamil | Kannada | sister | only after the Wikisource provenance check |
| Sanskrit | Pali | descendant | only if a source with clear terms is found: SuttaCentral permission, or a public-domain edition as the fallback |
| Sumerian | none (isolate) | - | `none` tier only |

**Fixed by this entry:**
- Sources, unit levels, normalisation rules and gold sources as in the plan at the commit adding
  this entry.
- **Measurements:** the Ugaritic-Hebrew yardsticks, as written and normalised (primary). No tuning,
  no targets. Sister pairs and descendant pairs are reported separately.
- **Gold tables:** written only from the named sources, with section or page per row. Rows the
  source does not cover are marked "no source" and are unrecoverable under strict scoring.
  Wikipedia is not used for any gold value.
- **Normalisation rules** are coded and tested before any yardstick is computed.

**Tasks C and D:**
- tiers `related_real` and `candidates_real`, beside the entry-4 bracket;
- the frozen methods (revised EM rule primary, original secondary, frequency-rank baseline beside
  them) and the entry-2 scorer;
- run only after the yardstick table has been reported.

**Pali fallback:** a public-domain edition (e.g. 19th-century Pali Text Society or Fausbøll
editions) whose transcription carries clear terms. A public-domain scan with an OCR or transcription
under non-commercial or unclear terms does not qualify.

## 6. Task C/D harness for entries 4 and 5 (implementation details)

Proposed 2026-10-17; declared 2026-10-18 on the project owner's instruction to proceed ("do what you
think is best"), before any v2 Task C/D final run, and tagged with `frozen-v2`. Written after a
pipeline check on development seed 90 only (sampler A, one EM restart; its numbers are not results
and are not reported). That check found one scorer error (Sumerian numerals and written determinatives
counted as unrecoverable), fixed before this declaration. It fixes what
entries 4 and 5 left to the implementation (`src/ibdb/relative_cd.py`, `scripts/v2/cd_v2.py`,
`scripts/v2/cd_v2_summary.py`). It replaces nothing.

**Corpora.** The v1 Indus-point corpora with the sister-v2 content split, i.e. those of profiles
`sister_v2_main` (sampler A) and `sister_v2_gen2` (sampler B): 2,906 texts, mean length 4.6, seeds
0-2, the four script types, regenerated from the same seeds (checked: identical corpus statistics).
The `harsh` tiers cover all five languages; the real tiers cover Latin (Italian) and Tamil (Malayalam,
Kannada), and Finnish (Estonian) once its gold table is committed.

**Upper bound.** The v1 sister rows are read from the existing `sister_v2_main` and `sister_v2_gen2`
records (frozen-v1 methods, same corpora), scored before the cognate step; they are not rerun.

**Reference units** (no reference carries a correspondence table):
- alphabetic: the relative's phonemes;
- syllabic: the v1 CV syllabifier (`phonology.syllabify`) with the hidden language's vowels. Sumerian's
  syllable units are sign readings, so for Sumerian (`harsh` only) the relative's syllables are found by
  greedy longest match against the hidden readings mapped through the regular reflexes, single
  phonemes otherwise;
- logographic: the relative's word forms;
- logo-syllabic: word forms for the relative's 250 most frequent word types (as v1 references),
  syllables otherwise;
- the relative text is used whole, up to 40,000 clauses (as v1 references).

**Scoring details (entry 2).**
- The regular reflex of a syllable is the reflexes of its phonemes joined, phonemes with no reflex
  dropped. A logogram's regular reflex is the relative word so formed, and only if that word occurs
  in the relative text. A token with no regular reflex is unrecoverable.
- Lenient: the prediction can be written as attested reflexes (regular included; empty where the
  regular reflex is none) of the hidden phonemes, in order. A logogram must also occur in the relative.
- Units the generator adds (word dividers, determinatives `<DET:n>`) are unrecoverable, as in v1.
  Source units no sound law touches (Sumerian numerals such as `#1(disz)` and written determinatives
  such as `{kuš}`) keep their value, as in the v1 sister.
- Every token counts. Task D is scored whatever reference the solver chose, as in v1. The ceiling
  (share of tokens with a strict reflex) is reported beside every score.

**Methods and settings.** Revised EM (primary), original EM, frequency-rank baseline; 3 EM restarts,
60 iterations (as v1). Task C: the family of the chosen reference; the chosen reference is reported.

**Freeze and later data.** The final run refuses to start unless every file outside `src/ibdb/data`
(and outside `reports/`, `docs/`) is identical to the `frozen-v2` tag. Finnish-Estonian joins later as
data only: the Pajusalu gold table and the Kalevipoeg text function in `src/ibdb/data/relatives.py`,
written and committed before its yardsticks and before its Task C/D tiers, which run on the same
frozen code into their own records file (`--relative estonian`).

**Reporting.** Means over the 6 corpora per hidden language and script type, the number of corpora at
or above 50% of tokens, `related` and `candidates` tables, sister and descendant pairs labelled, the
bracket rows and the Ugaritic result beside them.

## 7. Fresh-seed replication of the Task C/D run (seeds 3-5)

Declared 2026-10-21, after the seeds 0-2 results of entry 6 were reported and before any corpus of
this replication is generated. It changes no method, no score and no entry-6 result; the seeds 0-2
tables stay primary.

**Why.** The entry-6 cells rest on 6 corpora each and single corpora vary widely
(`reports/v2/cd/per_corpus.md`). v1 replicated its headline experiments on fresh seeds 3-5; this
does the same for v2.

**Run.** The frozen `run_corpus` of `scripts/v2/cd_v2.py`, unchanged, on the Indus-point corpora of
profiles `sister_v2_repl` (sampler A) and `sister_v2_gen2_repl` (sampler B): seeds 3-5, five
languages, four script types, 120 corpora, the same tiers (`harsh`; Italian, Malayalam, Kannada), 3 EM
restarts, 60 iterations. The corpora are checked against the statistics in the v1 records before
any score is read. The upper bound is read from the same two profiles' records.

**Where the code lives.** Post-hoc analysis, figure and replication-driver code lives under
`reports/v2/cd/analysis/`, outside the code tree that the frozen-code check guards (everything
outside `src/ibdb/data`, `reports/` and `docs/` must equal `frozen-v2`). The driver only calls the
frozen functions; it does not score anything itself.

**Replication checks, fixed now.** Each is evaluated on seeds 3-5 alone (revised EM, strict,
`related` tier unless stated) and reported as replicated or not replicated:
- R1. Every real-relative mean (each relative, each script type) is below 50%.
- R2. The Old Tamil alphabetic means with Malayalam and with Kannada both lie within 10 points of
  the Ugaritic result (32.0%), i.e. in 22.0-42.0%.
- R3. Italian's mean is below `harsh`'s for alphabetic and for syllabic scripts.
- R4. In `candidates_real`, the revised rule picks the real relative in fewer than half of the 24
  corpora, for each of the three relatives.

**Reporting.** The same tables for seeds 3-5 alone; R1-R4 with their values; then means over all 12
corpora per cell (seeds 0-5) beside the primary seeds 0-2 tables, labelled as pooled. Descriptive
95% intervals from a bootstrap over corpora (2,000 resamples) accompany the pooled means; no
hypothesis test is made.

## 8. Controls for reading the Task D results (unrelated reference, constant floor, solver budget, determinism)

Declared 2026-10-21, before any of these controls is run. **Post hoc in motivation, pre-registered in
procedure.** The motivation comes from results already seen: in `candidates_real`, when the revised rule
chose an unrelated reference, Old Tamil alphabetic still scored about 12% against Malayalam's gold;
and single-corpus scores are bimodal (`reports/v2/cd/per_corpus.md`). Methods are unchanged
(`frozen-v2`); only the reference given and the number of EM restarts vary. Code:
`reports/v2/cd/analysis/controls.py`, which calls only frozen functions.

**Corpora.** As entries 6 and 7: Latin and Old Tamil, four script types, seeds 0-5, samplers A and B
(48 corpora per hidden language), except C3 (seeds 0-2 only).

**C1. Unrelated-reference control.** The `related` tier with one unrelated v1 language as the only
reference (the same v1 reference object the `candidates` tiers use): for Old Tamil, Latin and Finnish;
for Latin, Old Tamil and Finnish (Sanskrit is left out for Latin as a distant relative, and Sumerian
because its syllable units are sign readings). Revised EM (3 restarts, 60 iterations) and the
frequency-rank baseline. Each prediction is scored, strict and lenient, against each real relative's
gold for that hidden language, exactly as the real relative's own run is scored.
- *Reading, fixed now:* in a cell (relative, script type), the relative's added value is its mean
  (seeds 0-5) minus the higher of the two unrelated-reference means on the same corpora and gold. The
  relative **measurably helps** in that cell only if the added value is at least 5 points **and** the
  relative beats the better unrelated reference in at least 9 of the 12 paired corpora. Otherwise the
  cell is reported as "no measurable help over an unrelated reference".

**C2. Constant-prediction floor.** For each corpus and gold, the strict score of the best single-unit
answer (every sign mapped to one unit): the largest token share of one regular reflex. Computed exactly,
no solver. A real-relative mean within 2 points of its floor is reported as "at the floor".

**C3. Solver budget.** Revised EM with 10 restarts instead of 3 (the first three restarts are identical:
same seed, same draws, best likelihood kept), `related` tier, the real relatives and `harsh`, Latin and
Old Tamil, four script types, seeds 0-2, both samplers. Reading, fixed now: budget is **first-order**
in a cell if the 10-restart mean differs from the 3-restart mean by more than 10 points; otherwise
second-order. The primary results stay at 3 restarts.

**C4. Determinism.** C3 also reruns revised EM at 3 restarts on the same corpora and tiers. Every value
must equal the frozen-run record exactly; any mismatch is reported as a reproducibility failure.

**Diagnostics** (recorded, no threshold): number of distinct units predicted, and the share of sign
tokens assigned to the single most common predicted unit (a degeneracy index).

**Reporting.** C1-C4 in `reports/v2/cd/controls.md`, with per-cell values and paired counts, beside
the primary tables. Nothing in entries 1-7 changes.

## 9. Finnish-Estonian: gold table, normalisation and runs (completes entry 5)

Declared 2026-10-24, on the project owner's instruction to do the Finnish-Estonian work directly ("do
these yourself"), after the gold sources were read and before any Finnish-Estonian yardstick, verbatim
check, Task C/D corpus or control is computed. Kalevipoeg had been parsed for size only (2026-10-15).
Methods are unchanged (`frozen-v2`); everything new is data (`src/ibdb/data/relatives.py`) or a driver
under `reports/`.

**Sources, as named in entry 5.** Pajusalu (2012), read in full. The society's URL named in the plan now
redirects to its home page; the PDF was taken from the Internet Archive copy of that URL (SHA-256 in
`GOLD_SOURCES_FE`). Kallio (2016), read for the cross-check, from the journal site. No other source is
used. The PDFs are not committed.

**Finding before any measurement.** Pajusalu (2012) describes the innovations that separate Southern
Finnic from Northern Finnic; it has no Finnish-Estonian correspondence table. Kallio (2016) gives
Proto-Finnic and Livonian forms, not Finnish-Estonian pairs. A row-by-row table in the style of
Grandgent (1907) cannot be copied from either.

**Gold table rule, fixed now.** The table is built only from the Finnish-North Estonian word pairs
Pajusalu prints (ten, from nine words: lukea/lugeda, luen/loen, kolmas/kolmas, sisar/sõsar, nenä/nina, kaikki/kõik,
heimo/hõim, sana/sõna, lanka/lõng, kato/kadu; pp. 208-218), aligned letter by letter in the code
(`FE_PAIRS`). A letter that is kept in a pair (after normalisation) gives the regular reflex. A change
the paper describes as an innovation (õ for a, e, i, o; o > u in non-initial syllables; e for North
Estonian i), and the non-initial ä > a of nenä/nina, are attested only (lenient). A letter with no kept
example is "no source" and unrecoverable under strict scoring (entry 5): p, v, j, y, ö, d, g and the loan
letters; ä has no kept example and so no regular reflex. Two Kihnu pairs (lapset/lapsõd, olimme/olimõ)
are left out because they show velar vowel harmony, which Pajusalu's Table 1 marks as absent from North
Estonian. The code checks that every value comes from an aligned pair (the one exception, o > õ, is a
statement on p. 217 without a Finnish form). Wikipedia and general knowledge are not used: Finnish y and
Estonian ü stay "no source", although they spell the same sound, because no pair in the source shows them.

**Normalisation, fixed now.** Letters, one character per unit. Normalised spelling (primary) writes
Estonian b, d, g as p, t, k (in native words they spell short lenis stops, Pajusalu 2012: 213). The plan's
clause on Estonian double letters is not turned into a rewrite: both orthographies write long vowels and
long consonants double. Estonian writes a long stop after a long vowel or diphthong single (our example:
saatma, Finnish saattaa); this is left unchanged, which can only make Estonian look less like Finnish.
Hand-checked examples run before any measurement (`check_estonian`).

**Known limitation of the frozen scorer, fixed now as a diagnostic.** The scorer cannot tell "no source"
from "no reflex": a no-source letter inside a syllable or a word is dropped from the reflex instead of
making the token unrecoverable (the same holds for the Tamil tables' rare no-source letters). The share of
sign tokens for which this happens is reported per script type beside the results, as an upper bound on
its effect. No code changes.

**Runs.**
- Yardsticks and verbatim overlap with the entry-5 code (`measure_pair`, `inspect`) unchanged. The
  unrelated-language level for the verbatim check uses the Latin hidden half, in letters.
- Tasks C and D, primary: `python scripts/v2/cd_v2.py --relative estonian` (seeds 0-2, both samplers,
  four script types, 24 corpora, tiers `related_real:estonian` and `candidates_real:estonian`).
- Replication (as entry 7): seeds 3-5 with the frozen `run_corpus`, 24 corpora.
- Controls (as entry 8): C1 with Latin and Old Tamil as the unrelated references, and C2, on seeds 0-5
  (48 corpora); C3 and C4 are not run. The entry-8 readings apply unchanged.

**Readings, fixed now.** Revised EM, strict, `related_real:estonian` unless stated.
- E1. Whether each script type's seeds 0-5 mean is "at the floor" (C2, within 2 points).
- E2. Whether Estonian "measurably helps" over an unrelated reference in each script type (C1 rule).
- E3. The difference from the Finnish `harsh` mean of entry 6 on the same corpora (seeds 0-2), reported
  without a test.
- E4. In `candidates_real:estonian`, the number of the 24 seeds 0-2 corpora in which the revised rule
  picks Estonian.

**Reporting.** Finnish-Estonian is reported in its own rows, labelled "gold from example pairs (14 of 27
rows sourced)", and is not pooled with the other pairs. The seeds 0-2 tables stay primary. The yardsticks
are reported before Task C/D results are read.

*Correction to entry 9, 2026-10-24 (after the yardsticks, before any Task C/D result was read): the label
"14 of 27 rows sourced" counts ä, which has a source for an attested reflex only. 13 of 27 rows have a
regular reflex. Tables use "13 of 27 rows with a regular reflex". No rule changes.*

## 10. "No source" means unknown, not lost; new framing of the synthetic references; weak-gold label

Declared 2026-10-27 on the project owner's instruction, before any rerun. **Post hoc in motivation**
(the entry-9 diagnostic showed that the v2 harness treats a "no source" gold row as a lost sound),
**pre-registered in procedure**. No v1 method code changes (`src/ibdb/methods`, the generator and the
v1 knowledge code stay equal to `frozen-v1` and `frozen-v2`). The solver's input does not depend on
the gold table for Finnish or Old Tamil (their references are cut from the relative's text alone), so
only scoring and yardsticks change.

**A. The rule.** Gold rows get one of two markers.
- *Lost* (`None`): the cited source states that the sound has no reflex. Only Latin *h* (Grandgent
  1907: §249) is of this kind among the real relatives. Synthetic sisters keep `None` for the sounds
  they delete by construction.
- *No source* (`NO_SOURCE`, new): the source says nothing. Finnish *p, v, j, y, ö, d, g* and the loan
  letters, and the regular reflex of *ä* (entry 9); Old Tamil *h, s, ṣ* and *ḵ* for both Malayalam and
  Kannada. (The Malayalam *ḵ* row's note "no Malayalam letter" describes the script, not a sound law,
  and could not be re-verified in the OCR text, so it is treated as no source.)

**B. What changes in the v2 harness** (and nothing else):
- *Scorer* (`src/ibdb/relative_cd.py`): a token whose hidden value contains a no-source phoneme is
  unrecoverable under strict scoring, whatever the script type; before, the phoneme was dropped from a
  syllable or word reflex. Lenient scoring may still use the attested reflexes of that phoneme.
  Ceilings change accordingly.
- *Yardsticks* (`src/ibdb/yardsticks.py`, `sister_yardsticks`): a no-source unit breaks the forward-
  mapped text, so no bigram or verbatim window spans it; hidden words and word pairs containing one
  are left out of the shared-form samples; chance maps permute the values of the known rows only.
  Before, the unit was deleted.
- *Verbatim inspection* (`scripts/v2/real_relatives_verbatim.py`): the same break and chance rule.
- *Merger counts* (`scripts/v2/real_relatives_yardsticks.py`): no-source rows are counted apart from
  mergers.
- *Results tables* (`scripts/v2/cd_v2_summary.py`): the new labels (E), the weak-gold label (F), the
  missing relationship entry for Estonian, and an overlay that shows the entry-10 scores of the rerun
  corpora in place of the old ones.
- When a gold map has no no-source row, every function follows its old code path exactly; Latin-Italian
  and the synthetic sisters are therefore unchanged by construction, and this is checked.

**C. Reruns** (driver `reports/v2/cd/analysis/entry10.py`, which refuses to run unless every file
other than the ones named in B, the data, tests, `reports/` and `docs/` equals `frozen-v2`):
1. Yardsticks with bootstrap and verbatim inspection for Finnish-Estonian, Old Tamil-Malayalam and
   Old Tamil-Kannada (entry-5 settings); Latin-Italian recomputed as the equivalence check.
2. Tasks C and D and the controls, Finnish-Estonian first, then the Dravidian pairs: seeds 0-5, both
   samplers, four script types (96 corpora); tiers `related_real` and `candidates_real`; the entry-6
   methods and budget; C1 (unrelated references as entries 8 and 9); C2 floors; C3 (10 restarts) for
   Old Tamil on seeds 0-2 except alphabetic, where no score can change (an alphabetic no-source token
   was already unrecoverable).
3. Every prediction is scored twice, with the old map (no-source rows as `None`) and the new one. The
   old scores must equal the archived records exactly; any mismatch is reported as a reproducibility
   failure. The predictions themselves are stored, so later scoring changes need no rerun.

**D. Readings, fixed now.** Old and new values side by side for every affected cell
(`reports/v2/cd/entry10.md`). Re-evaluated with the new values and listed where they flip: R1-R4
(entry 7), C1 "helps", C2 "at the floor" and C3 "first-order" (entry 8), E1-E4 (entry 9). The new
values become the primary ones for the affected pairs in every report and in the draft; the old ones
stay in the old-vs-new table.

**E. Framing (a reporting decision, post hoc).** The bracket of entry 4 is dropped: `harsh` is not a
lower bound, since real relatives fall below it on alphabetic scripts in two pairs (Latin-Italian,
Finnish-Estonian), and Kannada falls below it on syllabic and logo-syllabic scripts. Real
relatives are the realistic `related` tier and the primary evidence. The synthetic sisters (the v1
sister and `harsh`) are reported as *optimistic upper references*: built from the hidden language's own
source text, they keep its vocabulary and genre. Labels change in every report and in the draft;
entry 4's text is left as it was declared.

**F. Weak gold.** Every table with a Finnish-Estonian row labels its gold "weak: 10 word pairs, 13 of 27
letters".

## 11. Pre-freeze harness changes: the relative's own vowels in the syllable cutter; the reachable ceiling

Declared 2026-10-27, on the project owner's approval of the freeze plan (decisions 1 and 2 of
`docs/v2_freeze_and_final_run_PROPOSAL.md`), **before any code for it is written and before any
rerun**. **Post hoc in motivation** (both problems were found after results were seen: limitation 13
and the frozen-code note in `reports/v2/cd/estonian.md`), **pre-registered in procedure**. No v1
method code changes; `harsh`, the v1 sister and the gold tables are untouched.

**A. Syllable cutter (decision 2).** `relative_cd.reference` cuts a real relative's words into CV
syllables with the hidden language's vowel set only, so a vowel letter of the relative that the hidden
language lacks is cut as a consonant. From now on a real relative is cut with the **union of the hidden
language's vowels and the relative's own vowel letters**, given as data:
- Estonian: a, e, i, o, u, õ, ä, ö, ü (the vowel letters of the Estonian alphabet; an orthographic
  fact, not a gold value). Adds **õ** and **ü** to Finnish's set.
- Malayalam and Kannada: the values of each script's vowel tables already in
  `src/ibdb/data/dravidian.py` (independent vowels and vowel signs). Adds **ṛ** (vocalic r, ഋ/ಋ) to Old
  Tamil's set. *Found while checking before this entry, as the proposal required: ṛ is 0.24% of the
  units of each Dravidian text, in Sanskrit loans (nṛpa, kṛṣṇa, mṛtyu).* The approved rule covers it, so
  it is included; the owner's wording named only õ and ü.
- Italian: a, e, i, o, u. All are Latin vowels: **no change** (checked by test).
The Sumerian branch (greedy match, `harsh` only) is unchanged. Alphabetic and logographic references
cannot change (they do not cut syllables); a logo-syllabic reference changes only in its syllable part.

**B. Reachable ceiling (decision 1).** The harness records, per corpus and real relative, the share of
sign tokens whose strict regular reflex is among the reference's 250 most frequent units
(`KnightEM.max_units`, ranked by token count as in `KnightEM._fit`): the part of the ceiling this solver
can reach at all (`reach_check.md`). From now on the **reachable ceiling is the primary ceiling column
for every script type and the raw ceiling (entry 2) the secondary one.** The owner's decision named the
logographic ceiling; one rule for all script types is applied so that a column means the same thing in
every row (the two differ by at most 5 points outside logographic and logo-syllabic scripts in
`reach_check.md`). No score changes.

**C. Confirmation rerun, development seeds only.** Only the cells whose solver input changes under A:
Finnish (Estonian) and Old Tamil (Malayalam, Kannada), syllabic and logo-syllabic scripts, **seeds 0-2**,
samplers A and B: 24 corpora. Tiers `related_real` and `candidates_real`; the entry-6 methods and budget;
the entry-10 scorer; predictions stored. C1 and C2 do not use the relative's reference and are not rerun;
C3 is not rerun. Driver: `reports/v2/cd/analysis/entry11.py`, which refuses to run unless every code file
other than `src/ibdb/relative_cd.py` and the entry-10 harness equals `frozen-v2`, and the change is
committed.

**D. The fix "works" if, fixed now:**
1. Tests: õ and ü (Estonian) and ṛ (Malayalam, Kannada) start or end no syllable as a consonant; every
   Italian reference, every alphabetic and logographic reference and every `harsh` reference is
   identical to the reference before the change.
2. In every changed reference, the units of each word still join to the word, and every word whose
   units changed contains an added vowel letter.
3. The 24-corpus rerun completes with 0 errors.
Scores are not a criterion. Old and new values (entry-10 records against the rerun) are reported side by
side for each of the 24 corpora and each cell: Task D strict and lenient, raw and reachable ceilings,
Task C picks. The development readings (E1-E4, C1, C2) are not re-evaluated on a mix of new seeds 0-2
and old seeds 3-5; the entry-10 values stay primary in the development reports, and the cutter's effect
is read in the final run (seeds 6-11), which runs on the fixed code.

## 12. Freeze `frozen-v2.1` and the confirmatory final run on seeds 6-11

Declared 2026-10-27, on the project owner's approval of `docs/v2_freeze_and_final_run_PROPOSAL.md` with
five decisions, **before any seed 6-11 corpus is generated** (checked: no record or archive has a seed in
6-11). The tag `frozen-v2.1` is placed by the owner on Friday 2026-10-30 on the commit that holds this
entry; `frozen-v2` stays where it is.

**Decisions, as approved.**
1. Logographic ceiling: the reachable ceiling is the primary ceiling column, the raw ceiling the
   secondary one (entry 11, B; applied to every script type).
2. Syllable cutter: fixed by entry 11 (A), confirmed on development seeds 0-2 (entry 11, C-D;
   `reports/v2/cd/entry11.md`).
3. Pali joins the final run only if SuttaCentral grants permission before the freeze. On 2026-10-27 it
   has not; unless a dated entry records the permission and adds the data before the tag, the final run
   has no Pali, and Pali can only be added later as a labelled addition.
4. Every hypothesis, metric, threshold and table layout for seeds 6-11 is fixed in
   `docs/v2_final_run_readings.md`, committed with this entry.
5. The Dravidian pairs are reported in the Estonian format before the freeze
   (`reports/v2/cd/dravidian.md`).

**Run.** `python scripts/v2/final_v2.py` (240 corpora), then `python scripts/v2/final_v2.py --c4` (24
corpora), then `python reports/v2/final/analysis/final_summary.py`. Over the weekend of 2026-10-31 to
2026-11-01; results reported to the owner on Monday 2026-11-02, against the readings, failures first,
before anything enters the paper. The driver refuses to start unless the tag exists and every file
outside `reports/` and `docs/` (and `reports/v2/cd/analysis/controls.py`, whose entry-8 floor it calls)
equals the tag, with no untracked code files.

**Guard, one change from the proposal.** The proposal said `cd_v2.check_frozen` would point at the new
tag. It is left at `frozen-v2`, because it guards the seeds 0-2 runs of entries 6 and 9; the final
run has its own guard (`final_v2.check_final`) pointed at `frozen-v2.1`.

**Pipeline check.** Before the tag, the driver and the report code are run once on development seed 90
(sampler A, 1 restart; `--dev`), as entry 6 did. Its numbers are not results and are not reported.

## 13. POST HOC: the old syllable cutter on the final-run corpora (why H3 was not met)

Declared 2026-10-31, on the project owner's instruction, after the final-run results (entry 12) were
read and before this check is run. **Post hoc in motivation and in design**; it changes no entry-12
reading, and H3 stays "not met". Code is `frozen-v2.1`; the driver lives in `reports/` and only builds
each relative with `vowels=frozenset()`, i.e. the frozen-v2 cutter that entry 11 replaced.

**Question.** Does the entry-11 cutter fix account for the two Estonian cells that crossed the C1
"measurably helps" rule in the final run?

**Run.** The six cells the fix changed (Estonian, Malayalam, Kannada; syllabic and logo-syllabic), seeds
6-11, samplers A and B: 24 corpora (12 Finnish, 12 Old Tamil). Revised EM, 3 restarts, 60 iterations,
`related_real` tier only, with the old-cutter reference; entry-10 scorer. The unrelated-reference
scores and floors are taken from the final-run records (they do not depend on the cutter).

**Readings, fixed now.** For each of the six cells: the old-cutter mean, the final (new-cutter) mean,
their difference, and the C1 rule (>= 5 points and >= 9 of 12 paired wins) with the old cutter. The H3
count is recomputed with old-cutter values for these six cells and final values for Italian.
- If both Estonian cells fail the C1 rule with the old cutter, the H3 result is attributed to the fix.
- If both pass, it is attributed to the new seeds, not the fix.
- If one passes, the result is reported as mixed.
Descriptive only; no test.

## 14. A prospective test of the H3 explanation on fresh seeds 12-17

Declared 2026-11-18, on the project owner's approval of option A of `docs/v2_extension_PROPOSAL.md`,
**before any seed 12-17 corpus is generated** (checked: no record, archive, report or config in the
repository has a seed in 12-17). Committed and pushed before the run starts.

**Why.** Entry 13 explained the failed H3 reading (3 of 8 syllabic and logo-syllabic cells helped) by
the entry-11 cutter fix, but entry 13 was designed after the result, on the same corpora. This entry
predicts, before seeing them, what fresh corpora should show if that explanation holds.

**Code.** `frozen-v2.1`, unchanged. The driver `reports/v2/extension/entry14_run.py` only chooses seeds
and cells, refuses to start unless `final_v2.check_final()` passes, and calls the same frozen functions
as the final run with the same settings. Checked before declaration on two published final-run corpora
(Finnish syllabic, seed 6, A; Finnish logo-syllabic, seed 7, B): related, floor, ceilings, token count
and the Latin unrelated reference are identical to the archive; the Old Tamil unrelated reference
differs, because its text changed (below).

**Corpora.** Old Tamil and Finnish; syllabic and logo-syllabic; seeds 12-17; samplers A and B: 48 corpora,
Indus point (2,906 texts, mean length 4.6).

**Old Tamil text.** The 2026-10-03 Project Madurai text is lost (limitation 19 of the draft;
`reports/v2/repro/README.md`). This entry uses the 2026-11-17 text, pinned in
`reports/v2/repro/v1_sources_manifest.json`; `check_sources.py` must report no Old Tamil difference before
the run. On that text the Malayalam syllabic cell of seeds 6-11 sat exactly at the help threshold (+5.1
points, 9 of 12; `reports/v2/repro/rerun_comparison.md`), so X1 for that cell is close to a coin flip
and is declared as such now.

**Per corpus.** For each real relative (Malayalam and Kannada for Old Tamil; Estonian for Finnish), with
the entry-11 cutter: `related_real` with the revised EM (3 restarts, 60 iterations), entry-10 scorer,
strict primary; raw and reachable ceilings; the C2 floor. C1: the revised EM with each unrelated reference
(Old Tamil: Latin, Finnish; Finnish: Latin, Old Tamil), scored against each real relative's gold. No
synthetic, `candidates_*` or v1-sister tiers; no C3 or C4.

**Helps (as entry 12, H2-H3).** A cell helps if its mean strict recovery is at least 5 points above that
of the better unrelated reference (higher mean) and ahead of it in at least 9 of the 12 paired corpora.

**Readings, fixed now (each met or not met).**
- **X1.** Of the three cells that helped in the final run (Malayalam syllabic, Estonian syllabic,
  Estonian logo-syllabic), at least 2 help again.
- **X2.** Neither Kannada syllabic nor Kannada logo-syllabic helps.
- **X3.** Every one of the six cells stays below 15% mean strict recovery.

**Interpretation, fixed now.** X1 met: the H3 explanation (small real help on syllabic scripts, once
syllables are cut correctly) is supported prospectively. X1 not met: the final-run result is read as
noise on top of the fix, and the paper says so. X2 and X3 are checks on the size of the effect; neither
changes the entry-12 readings, and H3 stays "not met" whatever this entry shows.

**Run and report.** `python reports/v2/extension/entry14_run.py --workers 4` writes
`runs/results/v2_e14/records.jsonl` and `reports/v2/extension/entry14.{md,json}`. Reported to the owner
failures first, before anything enters the paper. A pipeline check on development seed 90 (sampler A,
1 restart; `--dev`) was run before this entry; its numbers are not results and are not reported.

## 15. POST HOC: analyses answering the referee-style review of the paper draft

Declared 2026-11-28, on the project owner's instruction ("do everything"), after an internal
referee-style review (`docs/paper_review_response_2026-11-28.md`) and before any of these analyses
is run. **Post hoc in motivation and design**; every result is labelled post hoc and reported to the
owner before anything enters the paper. Code is `frozen-v2.1`, unchanged (the guard must pass);
drivers live in `reports/v2/entry15/` and only choose corpora and settings.

**Exactness and Old Tamil.** The original v1 run records are not in this environment, but the
per-corpus values archived in `reports/rao_kn/records.jsonl` are. Before any new number is read,
every regenerated non-Tamil language corpus and every built control must reproduce its archived
plug-in ratio (frozen `rao2009_entropy` score) and Rao relative entropy exactly. Old Tamil corpora
come from the 2026-11-17 text (the 2026-10-03 text is lost) and are new draws; every table marks or
separates them. The controls' calibrations are recreated first (`calibrate_all`, regime `full`,
sampler A) and checked against `reports/calibration_report.md`; the adversarial control's target
depends on all language corpora, Old Tamil included, so it may not reproduce and is flagged if not.

**P1 (item 12). Rao et al.'s estimator at their corpus size and by script type.** Corpora: the main
run's Indus-point corpora (sampler A, original split, regime `full`, seeds 0-2: 60 language corpora,
9 synthetic structured systems, 6 statistical baselines) and Sproat's systems. (a) Deduplicate each
corpus (drop repeated texts), then draw 1,548 texts (Rao et al.'s corpus size) three times (sample
seeds 0-2) and compute the relative conditional entropy (`ibdb.rao_kn`, all signs). Systems with
fewer than 1,548 distinct texts are scored whole. (b) At the Indus point, the language range (minimum
to maximum, and 10th-90th percentile) separately for each script type. Reading, for each structured
or attested system: inside or outside the language minimum-maximum range and the 10th-90th band, (i)
over all language corpora and (ii) within each script type; counts only.

**P2 (item 31). The entropy rule and the rigid control.** From the regenerated main-run records (P3a,
seeds 0-2): the plug-in ratio of every corpus, including the rigid and i.i.d. controls; the entropy
rule's band (`ml.fit_band` on all Indus-point corpora, as fitted for Sproat's corpora), with its
interval and orientation; which corpora fall inside it.

**P3 (items 6, 8, 15, 33, 34). Task D rerun at the Indus point, with per-corpus records.**
(a) Main runs, original split: sampler A seeds 0-2 (with the controls, for P2) and 3-5, sampler B
seeds 0-2; tiers `related`, `candidates`, `none`; `ibdb.evaluate.run_job` unchanged. (b) Corrected
split: samplers A and B, seeds 0-2 and 3-5; tiers `related`, `candidates`. Reported, all descriptive:
- per-language means for every tier, rule and score in Tables 15 and 17 of the draft (item 15);
- the constant-answer floor of each corpus (token share of its most frequent unit value: the best a
  single constant answer can score under exact matching) and sign-type accuracy, by tier and script
  type (items 8, 34);
- the `none` tier for hidden Latin and Sanskrit, with the reference chosen (item 33);
- for `candidates` (corrected split): the share of corpora in which each rule chooses the sister,
  and mean primary recovery when it does and when it does not, for each sampler (item 6).
Check: pooled means are compared with the draft's reported values; differences are expected only
through Old Tamil and are reported.

**P4 (item 11). Positive control at benchmark conditions: a zero-distance sister.** Sampler A,
original split, seeds 0-2, five languages by four script types, Indus point, `related` tier, sister
distance (sound change 0, lexical replacement 0): (i) with the calibrated writing-system settings;
(ii) with homophony, polyvalence and allographs set to zero (the driver replaces these settings only).
Reading: mean primary recovery by script type. If a script type stays below 50% in (ii), the solver
cannot reach the success threshold at Indus size for that script type even with a perfect relative.

**P5 (item 17). Sensitivity sweep for sampler B.** The `sensitivity_sister_v2` grid and box (duplicate
rate 0-0.5 by inventory 400-800; five languages by four script types; seeds 0-2; tiers `candidates`
and `none`; corrected split), with sampler B. `ibdb.sensitivity` has no sampler argument, so the driver
binds sampler B's settings (`load_knobs(..., "v2")` and `make_corpus(..., generator_version="v2")`)
in the sensitivity module's namespace; nothing else changes. Reading: the spread of cell means inside
the plausible box (maximum minus minimum, primary, `candidates`) for sampler B, beside sampler A's;
if B's spread exceeds the A-B contrast at the Indus point (about 10 points), duplicate rate and
inventory matter at least as much as the sampler for B, and the draft's statement must change.

**Order.** Control calibration and its check; P3a and P2 (with the exactness check); P1; P3b; P4; P5.
Each part is committed with its records before the next is reported.

**Entry 15, amendment 1 (2026-11-28, before P5 started and before any P5 corpus existed).** Timing on
the first P3a corpora (Sanskrit about 4 minutes per corpus with four workers) puts the full P5 grid
at about 8-9 hours. The order of P5 is changed so that the plausible-box cells (duplicate rate
0.2-0.4, inventory 400-700; 720 corpora) run first and the rest of the grid after them. The grid,
the reading and every other part are unchanged; the box reading is reported as soon as the box is
complete.

**Entry 15, amendment 2 (2026-11-28, before P5 started and before any P5 corpus existed).** Measured
throughput on P3a (101 corpora in about 2 hours with four workers) puts the full P5 grid at about 20
hours. P5 is reduced to the plausible box (duplicate rate 0.2-0.4 by inventory 400-700: 720 corpora,
about 8 hours), which is all its declared reading uses. The cells outside the box are not run; that
is a reduction in scope, recorded here, not a result.

**Entry 15, amendment 3 (2026-11-29, owner-approved; declared before it runs). P4-S: why Sumerian fails
with a zero-distance sister.** Post hoc: motivated by P4, where Sumerian stays below 10% in every script
type. No solver is run. For P4's corpora (sampler A, original split, Indus point, seeds 0-2, five
languages by four script types; the variants differ only in signs, not in unit values, so one is
built) and their zero-distance sisters (sound change 0, word replacement 0), rebuilt with the frozen
code, the driver reports per language and script type: (a) identity, the share of the sister's unit
tokens that equal the same tokens of the same clauses written without the sister step (with zero
distance every share should be 1); (b) coverage, the share of hidden-corpus tokens whose true unit
occurs among the sister's units, and the same against the clauses without the sister step; (c) the
Jensen-Shannon divergence (bits) between the hidden corpus's unit distribution and the sister's; and
(d), from the P4 records, the score after the cognate step beside the primary one. Reading: if (a) or
(b) is below 0.9 for Sumerian while at least 0.99 for every other language, the sister step changes
Sumerian's transcription even at zero distance, and that explains the failure; if (a) and (b) are near 1
for Sumerian too and (c) is largest for Sumerian in every script type, its two halves differ in content;
otherwise this check does not establish the cause. Driver: `reports/v2/entry15/p4s_sumerian.py`.
