# Entry 15, P3B (post hoc): corrected split (sister-v2 columns) against `reports/sister_v2/comparison.md`

**Result: 72 of 72 checks pass; 0 fail.**

Oracle = after the cognate step; primary = before it. Per-language rows: non-Tamil values must equal the archive at one decimal (Old Tamil is a new draw, shown for information). Pooled rows include Old Tamil: the implied original Old Tamil mean, allowing for the archive's rounding, must be able to lie in [0, 100]. Sister-choice rows: some count matching the rounded share must leave 0-12 original Old Tamil corpora.

| Run | Check | Score | Archived | Rerun, non-Tamil | Rerun, Old Tamil (new) | Implied original Old Tamil | Pass |
|---|---|---|---|---|---|---|---|
| A, seeds 0-2 | per language: sanskrit, `candidates`, original | oracle | 2.8 | 2.8 | - | - | yes |
| A, seeds 0-2 | per language: Old Tamil, `candidates`, original | oracle | 2.7 | - | 2.5 | - | (new draw) |
| A, seeds 0-2 | per language: sumerian, `candidates`, original | oracle | 6.8 | 6.8 | - | - | yes |
| A, seeds 0-2 | per language: latin, `candidates`, original | oracle | 0.3 | 0.3 | - | - | yes |
| A, seeds 0-2 | per language: finnish, `candidates`, original | oracle | 1.4 | 1.4 | - | - | yes |
| A, seeds 0-2 | pooled `related`, original | oracle | 23.2 | 22.63 | 25.85 | 25.2 to 25.7 | yes |
| A, seeds 0-2 | pooled `related`, revised | oracle | 24.4 | 24.18 | 27.93 | 25.0 to 25.5 | yes |
| A, seeds 0-2 | pooled `candidates`, original | oracle | 2.8 | 2.83 | 2.54 | 2.4 to 2.9 | yes |
| A, seeds 0-2 | pooled `candidates`, revised | oracle | 12.5 | 15.16 | 8.38 | 1.6 to 2.1 | yes |
| A, seeds 0-2 | per language: sanskrit, `candidates`, original | primary | 2.8 | 2.8 | - | - | yes |
| A, seeds 0-2 | per language: Old Tamil, `candidates`, original | primary | 2.7 | - | 2.5 | - | (new draw) |
| A, seeds 0-2 | per language: sumerian, `candidates`, original | primary | 5.0 | 5.0 | - | - | yes |
| A, seeds 0-2 | per language: latin, `candidates`, original | primary | 0.3 | 0.3 | - | - | yes |
| A, seeds 0-2 | per language: finnish, `candidates`, original | primary | 1.4 | 1.4 | - | - | yes |
| A, seeds 0-2 | pooled `related`, original | primary | 15.9 | 16.41 | 11.57 | 13.6 to 14.1 | yes |
| A, seeds 0-2 | pooled `related`, revised | primary | 16.7 | 17.58 | 11.38 | 12.9 to 13.4 | yes |
| A, seeds 0-2 | pooled `candidates`, original | primary | 2.4 | 2.37 | 2.54 | 2.3 to 2.8 | yes |
| A, seeds 0-2 | pooled `candidates`, revised | primary | 9.1 | 10.86 | 6.23 | 1.8 to 2.3 | yes |
| A, seeds 0-2 | sister chosen, `candidates`, original | - | 20% of 60 (12) | 12 of 48 | 0 of 12 | 0 | yes |
| A, seeds 0-2 | sister chosen, `candidates`, revised | - | 37% of 60 (22) | 22 of 48 | 2 of 12 | 0 | yes |
| A, seeds 3-5 | per language: sanskrit, `candidates`, original | oracle | 3.7 | 3.7 | - | - | yes |
| A, seeds 3-5 | per language: Old Tamil, `candidates`, original | oracle | 2.6 | - | 1.3 | - | (new draw) |
| A, seeds 3-5 | per language: sumerian, `candidates`, original | oracle | 5.0 | 5.0 | - | - | yes |
| A, seeds 3-5 | per language: latin, `candidates`, original | oracle | 0.0 | 0.0 | - | - | yes |
| A, seeds 3-5 | per language: finnish, `candidates`, original | oracle | 2.3 | 2.3 | - | - | yes |
| A, seeds 3-5 | pooled `related`, original | oracle | 23.2 | 23.56 | 23.57 | 21.5 to 22.0 | yes |
| A, seeds 3-5 | pooled `related`, revised | oracle | 24.3 | 24.70 | 23.67 | 22.5 to 23.0 | yes |
| A, seeds 3-5 | pooled `candidates`, original | oracle | 2.7 | 2.76 | 1.27 | 2.2 to 2.7 | yes |
| A, seeds 3-5 | pooled `candidates`, revised | oracle | 11.7 | 14.08 | 6.36 | 1.9 to 2.4 | yes |
| A, seeds 3-5 | per language: sanskrit, `candidates`, original | primary | 3.7 | 3.7 | - | - | yes |
| A, seeds 3-5 | per language: Old Tamil, `candidates`, original | primary | 2.6 | - | 1.3 | - | (new draw) |
| A, seeds 3-5 | per language: sumerian, `candidates`, original | primary | 4.6 | 4.6 | - | - | yes |
| A, seeds 3-5 | per language: latin, `candidates`, original | primary | 0.0 | 0.0 | - | - | yes |
| A, seeds 3-5 | per language: finnish, `candidates`, original | primary | 2.3 | 2.3 | - | - | yes |
| A, seeds 3-5 | pooled `related`, original | primary | 15.1 | 15.73 | 13.43 | 12.3 to 12.8 | yes |
| A, seeds 3-5 | pooled `related`, revised | primary | 15.0 | 15.63 | 12.53 | 12.2 to 12.7 | yes |
| A, seeds 3-5 | pooled `candidates`, original | primary | 2.7 | 2.66 | 1.27 | 2.6 to 3.1 | yes |
| A, seeds 3-5 | pooled `candidates`, revised | primary | 7.6 | 8.94 | 6.36 | 2.0 to 2.5 | yes |
| A, seeds 3-5 | sister chosen, `candidates`, original | - | 20% of 60 (12) | 12 of 48 | 0 of 12 | 0 | yes |
| A, seeds 3-5 | sister chosen, `candidates`, revised | - | 30% of 60 (18) | 18 of 48 | 1 of 12 | 0 | yes |
| B, seeds 0-2 | per language: sanskrit, `candidates`, original | oracle | 26.9 | 26.9 | - | - | yes |
| B, seeds 0-2 | per language: Old Tamil, `candidates`, original | oracle | 26.4 | - | 3.3 | - | (new draw) |
| B, seeds 0-2 | per language: sumerian, `candidates`, original | oracle | 17.2 | 17.2 | - | - | yes |
| B, seeds 0-2 | per language: latin, `candidates`, original | oracle | 20.6 | 20.6 | - | - | yes |
| B, seeds 0-2 | per language: finnish, `candidates`, original | oracle | 3.6 | 3.6 | - | - | yes |
| B, seeds 0-2 | pooled `related`, original | oracle | 47.6 | 42.80 | 62.54 | 66.6 to 67.1 | yes |
| B, seeds 0-2 | pooled `related`, revised | oracle | 49.9 | 45.39 | 62.31 | 67.7 to 68.2 | yes |
| B, seeds 0-2 | pooled `candidates`, original | oracle | 18.9 | 17.09 | 3.35 | 25.9 to 26.4 | yes |
| B, seeds 0-2 | pooled `candidates`, revised | oracle | 40.3 | 35.42 | 50.96 | 59.6 to 60.1 | yes |
| B, seeds 0-2 | per language: sanskrit, `candidates`, original | primary | 20.2 | 20.2 | - | - | yes |
| B, seeds 0-2 | per language: Old Tamil, `candidates`, original | primary | 14.5 | - | 3.3 | - | (new draw) |
| B, seeds 0-2 | per language: sumerian, `candidates`, original | primary | 13.7 | 13.7 | - | - | yes |
| B, seeds 0-2 | per language: latin, `candidates`, original | primary | 12.5 | 12.5 | - | - | yes |
| B, seeds 0-2 | per language: finnish, `candidates`, original | primary | 3.6 | 3.6 | - | - | yes |
| B, seeds 0-2 | pooled `related`, original | primary | 30.2 | 30.02 | 28.60 | 30.7 to 31.2 | yes |
| B, seeds 0-2 | pooled `related`, revised | primary | 31.7 | 31.86 | 28.49 | 30.8 to 31.3 | yes |
| B, seeds 0-2 | pooled `candidates`, original | primary | 12.9 | 12.51 | 3.35 | 14.2 to 14.7 | yes |
| B, seeds 0-2 | pooled `candidates`, revised | primary | 25.1 | 24.68 | 22.20 | 26.5 to 27.0 | yes |
| B, seeds 0-2 | sister chosen, `candidates`, original | - | 33% of 60 (20) | 17 of 48 | 0 of 12 | 3 | yes |
| B, seeds 0-2 | sister chosen, `candidates`, revised | - | 58% of 60 (35) | 26 of 48 | 7 of 12 | 9 | yes |
| B, seeds 3-5 | per language: sanskrit, `candidates`, original | oracle | 26.9 | 26.9 | - | - | yes |
| B, seeds 3-5 | per language: Old Tamil, `candidates`, original | oracle | 4.3 | - | 17.2 | - | (new draw) |
| B, seeds 3-5 | per language: sumerian, `candidates`, original | oracle | 15.3 | 15.3 | - | - | yes |
| B, seeds 3-5 | per language: latin, `candidates`, original | oracle | 20.2 | 20.2 | - | - | yes |
| B, seeds 3-5 | per language: finnish, `candidates`, original | oracle | 2.1 | 2.1 | - | - | yes |
| B, seeds 3-5 | pooled `related`, original | oracle | 47.9 | 43.28 | 62.68 | 66.1 to 66.6 | yes |
| B, seeds 3-5 | pooled `related`, revised | oracle | 49.4 | 44.81 | 62.91 | 67.5 to 68.0 | yes |
| B, seeds 3-5 | pooled `candidates`, original | oracle | 13.8 | 16.12 | 17.22 | 4.3 to 4.8 | yes |
| B, seeds 3-5 | pooled `candidates`, revised | oracle | 39.5 | 36.05 | 45.75 | 53.0 to 53.5 | yes |
| B, seeds 3-5 | per language: sanskrit, `candidates`, original | primary | 16.2 | 16.2 | - | - | yes |
| B, seeds 3-5 | per language: Old Tamil, `candidates`, original | primary | 4.3 | - | 9.6 | - | (new draw) |
| B, seeds 3-5 | per language: sumerian, `candidates`, original | primary | 13.0 | 13.0 | - | - | yes |
| B, seeds 3-5 | per language: latin, `candidates`, original | primary | 11.7 | 11.7 | - | - | yes |
| B, seeds 3-5 | per language: finnish, `candidates`, original | primary | 2.1 | 2.1 | - | - | yes |
| B, seeds 3-5 | pooled `related`, original | primary | 29.4 | 27.36 | 34.99 | 37.3 to 37.8 | yes |
| B, seeds 3-5 | pooled `related`, revised | primary | 29.9 | 28.01 | 34.99 | 37.2 to 37.7 | yes |
| B, seeds 3-5 | pooled `candidates`, original | primary | 9.4 | 10.73 | 9.65 | 3.8 to 4.3 | yes |
| B, seeds 3-5 | pooled `candidates`, revised | primary | 23.3 | 22.17 | 24.14 | 27.6 to 28.1 | yes |
| B, seeds 3-5 | sister chosen, `candidates`, original | - | 28% of 60 (17) | 17 of 48 | 2 of 12 | 0 | yes |
| B, seeds 3-5 | sister chosen, `candidates`, revised | - | 57% of 60 (34) | 26 of 48 | 6 of 12 | 8 | yes |
