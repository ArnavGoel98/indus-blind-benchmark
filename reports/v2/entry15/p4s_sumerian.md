# Entry 15, P4-S (post hoc, amendment 3): Sumerian and the zero-distance sister

Frozen code at 722a220; sampler A, original split, Indus point, seeds 0-2 (means of 3 corpora per cell). No solver run. Old Tamil from today's text.

| Script type | Language | (a) Identity | (b) Coverage, sister | (b) Coverage, without sister step | (c) JS divergence (bits) | (d) P4 plain, primary | (d) P4 plain, after cognate step |
|---|---|---|---|---|---|---|---|
| logographic | Sanskrit | 1.000 | 1.000 | 1.000 | 0.536 | 0.4% | 0.4% |
| logographic | Old Tamil | 0.000 | 0.000 | 1.000 | 1.000 | 0.0% | 0.0% |
| logographic | Sumerian | 0.536 | 0.607 | 1.000 | 0.614 | 4.2% | 3.7% |
| logographic | Latin | 1.000 | 1.000 | 1.000 | 0.566 | 2.4% | 2.4% |
| logographic | Finnish | 1.000 | 0.979 | 0.979 | 0.682 | 2.0% | 2.0% |
| syllabic | Sanskrit | 1.000 | 1.000 | 1.000 | 0.056 | 77.1% | 77.1% |
| syllabic | Old Tamil | 1.000 | 1.000 | 1.000 | 0.101 | 36.6% | 36.6% |
| syllabic | Sumerian | 0.999 | 1.000 | 1.000 | 0.303 | 1.5% | 1.5% |
| syllabic | Latin | 1.000 | 1.000 | 1.000 | 0.091 | 32.9% | 32.9% |
| syllabic | Finnish | 1.000 | 1.000 | 1.000 | 0.131 | 68.2% | 68.2% |
| logosyllabic | Sanskrit | 1.000 | 0.730 | 0.730 | 0.342 | 3.4% | 3.4% |
| logosyllabic | Old Tamil | 0.948 | 0.528 | 0.857 | 0.341 | 6.1% | 6.2% |
| logosyllabic | Sumerian | 0.862 | 0.858 | 0.994 | 0.303 | 1.8% | 1.8% |
| logosyllabic | Latin | 1.000 | 0.931 | 0.931 | 0.130 | 20.4% | 20.4% |
| logosyllabic | Finnish | 1.000 | 0.835 | 0.835 | 0.313 | 9.2% | 9.2% |
| alphabetic | Sanskrit | 1.000 | 1.000 | 1.000 | 0.030 | 93.7% | 93.7% |
| alphabetic | Old Tamil | 1.000 | 1.000 | 1.000 | 0.080 | 67.6% | 67.6% |
| alphabetic | Sumerian | 1.000 | 0.966 | 0.966 | 0.155 | 6.2% | 6.2% |
| alphabetic | Latin | 1.000 | 1.000 | 1.000 | 0.035 | 79.4% | 79.4% |
| alphabetic | Finnish | 1.000 | 1.000 | 1.000 | 0.032 | 100.0% | 100.0% |

Most frequent unit changes made by the sister step at zero distance (seed 0):

- tamil, logographic: `தோழி -> tōḻi` x442; `கூற்று -> kūṟṟu` x308; `என -> eṉa` x279; `நின் -> niṉ` x265; `துறை -> tuṟai` x256
- tamil, logosyllabic: `தோழி -> tōḻi` x442; `கூற்று -> kūṟṟu` x308; `என -> eṉa` x279; `நின் -> niṉ` x265; `துறை -> tuṟai` x256
- sumerian, logographic: `sila3 -> sila` x1508; `u4 -> u` x1436; `gan2 -> gan` x1037; `ba-ḫul -> baḫul` x779; `gu4 -> gu` x740
- sumerian, syllabic: `ga'ar -> gaar` x54; `iq -> i` x29; `wa -> a` x25; `we -> e` x23; `qar -> ar` x9
- sumerian, logosyllabic: `sila3 -> sila` x1508; `u4 -> u` x1436; `gan2 -> gan` x1037; `ba-ḫul -> baḫul` x779; `gu4 -> gu` x740
- finnish, logographic: `httpwwwfinlitfikalevalaindexhtml -> httpfinlitfikalevalaindehtml` x1; `text -> tet` x1

**Declared reading.** Neither declared pattern holds: this check does not establish the cause.

**Outside the declared reading.** Cells where the sister step changes units at zero distance (identity below 0.99): Old Tamil logographic (0.000), Sumerian logographic (0.536), Old Tamil logosyllabic (0.948), Sumerian logosyllabic (0.862). The same step runs for every sister, with or without sound change. Rank of Sumerian's divergence among the five languages (1 = largest): logographic 3, syllabic 1, logosyllabic 4, alphabetic 1.
