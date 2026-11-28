# Entry 15, P3A (post hoc): original split (sister-v1 columns) against `reports/sister_v2/comparison.md`

**Result: 29 of 30 checks pass; 1 fail.** Every failure is a revised-rule pick, which an Old Tamil reference can change (`p3_consistency.md`); every per-language value and every original-rule check passes.

Oracle = after the cognate step; primary = before it. Per-language rows: non-Tamil values must equal the archive at one decimal (Old Tamil is a new draw, shown for information). Pooled rows include Old Tamil: the implied original Old Tamil mean, allowing for the archive's rounding, must be able to lie in [0, 100]. Sister-choice rows: some count matching the rounded share must leave 0-12 original Old Tamil corpora.

| Run | Check | Score | Archived | Rerun, non-Tamil | Rerun, Old Tamil (new) | Implied original Old Tamil | Pass |
|---|---|---|---|---|---|---|---|
| A, seeds 0-2 | per language: sanskrit, `candidates`, original | oracle | 2.2 | 2.2 | - | - | yes |
| A, seeds 0-2 | per language: Old Tamil, `candidates`, original | oracle | 2.9 | - | 2.4 | - | (new draw) |
| A, seeds 0-2 | per language: sumerian, `candidates`, original | oracle | 3.6 | 3.6 | - | - | yes |
| A, seeds 0-2 | per language: latin, `candidates`, original | oracle | 0.1 | 0.1 | - | - | yes |
| A, seeds 0-2 | per language: finnish, `candidates`, original | oracle | 1.8 | 1.8 | - | - | yes |
| A, seeds 0-2 | pooled `related`, original | oracle | 24.6 | 23.58 | 18.71 | 28.4 to 28.9 | yes |
| A, seeds 0-2 | pooled `related`, revised | oracle | 25.8 | 24.86 | 22.75 | 29.3 to 29.8 | yes |
| A, seeds 0-2 | pooled `candidates`, original | oracle | 2.1 | 1.92 | 2.39 | 2.6 to 3.1 | yes |
| A, seeds 0-2 | pooled `candidates`, revised | oracle | 14.6 | 17.29 | 10.38 | 3.6 to 4.1 | yes |
| A, seeds 0-2 | sister chosen, `candidates`, original | - | 20% of 60 (12) | 12 of 48 | 0 of 12 | 0 | yes |
| A, seeds 0-2 | sister chosen, `candidates`, revised | - | 37% of 60 (22) | 22 of 48 | 3 of 12 | 0 | yes |
| A, seeds 3-5 | per language: sanskrit, `candidates`, original | oracle | 3.5 | 3.5 | - | - | yes |
| A, seeds 3-5 | per language: Old Tamil, `candidates`, original | oracle | 3.1 | - | 1.2 | - | (new draw) |
| A, seeds 3-5 | per language: sumerian, `candidates`, original | oracle | 6.9 | 6.9 | - | - | yes |
| A, seeds 3-5 | per language: latin, `candidates`, original | oracle | 0.0 | 0.0 | - | - | yes |
| A, seeds 3-5 | per language: finnish, `candidates`, original | oracle | 3.1 | 3.1 | - | - | yes |
| A, seeds 3-5 | pooled `related`, original | oracle | 23.9 | 24.20 | 18.73 | 22.4 to 22.9 | yes |
| A, seeds 3-5 | pooled `related`, revised | oracle | 25.9 | 26.66 | 20.36 | 22.6 to 23.1 | yes |
| A, seeds 3-5 | pooled `candidates`, original | oracle | 3.3 | 3.38 | 1.20 | 2.7 to 3.2 | yes |
| A, seeds 3-5 | pooled `candidates`, revised | oracle | 13.6 | 16.88 | 7.50 | 0.2 to 0.7 | yes |
| A, seeds 3-5 | sister chosen, `candidates`, original | - | 20% of 60 (12) | 12 of 48 | 0 of 12 | 0 | yes |
| A, seeds 3-5 | sister chosen, `candidates`, revised | - | 28% of 60 (17) | 18 of 48 | 3 of 12 | -1 | **NO** |
| B, seeds 0-2 | per language: sanskrit, `candidates`, original | oracle | 18.4 | 18.4 | - | - | yes |
| B, seeds 0-2 | per language: Old Tamil, `candidates`, original | oracle | 17.9 | - | 19.1 | - | (new draw) |
| B, seeds 0-2 | per language: sumerian, `candidates`, original | oracle | 15.2 | 15.2 | - | - | yes |
| B, seeds 0-2 | per language: latin, `candidates`, original | oracle | 12.8 | 12.8 | - | - | yes |
| B, seeds 0-2 | per language: finnish, `candidates`, original | oracle | 10.9 | 10.9 | - | - | yes |
| B, seeds 0-2 | pooled `related`, original | oracle | 48.3 | 43.51 | 64.99 | 67.2 to 67.7 | yes |
| B, seeds 0-2 | pooled `related`, revised | oracle | 49.5 | 44.94 | 64.88 | 67.5 to 68.0 | yes |
| B, seeds 0-2 | pooled `candidates`, original | oracle | 15.0 | 14.31 | 19.14 | 17.5 to 18.0 | yes |
| B, seeds 0-2 | pooled `candidates`, revised | oracle | 42.7 | 36.49 | 47.10 | 67.3 to 67.8 | yes |
| B, seeds 0-2 | sister chosen, `candidates`, original | - | 30% of 60 (18) | 16 of 48 | 2 of 12 | 2 | yes |
| B, seeds 0-2 | sister chosen, `candidates`, revised | - | 57% of 60 (34) | 25 of 48 | 6 of 12 | 9 | yes |
