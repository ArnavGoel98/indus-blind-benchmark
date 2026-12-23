# Entry 15, P3a (post hoc): consistency with the archived main-run aggregates

**Result: 130 of 132 checks pass; 2 fail.** Every failure is in a method that picks the new Old Tamil reference for some non-Tamil corpus (table at the end); every `related` check and every check of the original rule passes.

Implied original Old Tamil value = (60 x archived pooled value - sum over the 48 rerun non-Tamil corpora) / 12. Pass: every implied mean in [0, 1], every implied count a whole number in [0, 12]. A consistency check only (the per-corpus archive is not available).

| Run | Tier | Method | Quantity | Archived (60) | Rerun non-Tamil (48) | Implied original Old Tamil (12) | Rerun Old Tamil (12) | Pass |
|---|---|---|---|---|---|---|---|---|
| A, seeds 0-2 | `related` | baseline_frequency_rank | token mean | 5.51% | 6.29% | 2.39% | 3.64% | yes |
| A, seeds 0-2 | `related` | baseline_frequency_rank | type mean | 0.46% | 0.50% | 0.28% | 0.45% | yes |
| A, seeds 0-2 | `related` | baseline_frequency_rank | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 0-2 | `related` | knight2006_em | token mean | 25.83% | 24.86% | 29.70% | 22.75% | yes |
| A, seeds 0-2 | `related` | knight2006_em | type mean | 12.96% | 12.22% | 15.92% | 12.84% | yes |
| A, seeds 0-2 | `related` | knight2006_em | corpora >= 50% | 13 | 9 | 4 | 2 | yes |
| A, seeds 0-2 | `related` | knight2006_em_original | token mean | 24.60% | 23.58% | 28.69% | 18.71% | yes |
| A, seeds 0-2 | `related` | knight2006_em_original | type mean | 14.61% | 13.91% | 17.39% | 15.15% | yes |
| A, seeds 0-2 | `related` | knight2006_em_original | corpora >= 50% | 14 | 10 | 4 | 2 | yes |
| A, seeds 0-2 | `related` | em_cognate_matcher | token mean | 6.75% | 7.80% | 2.55% | 5.13% | yes |
| A, seeds 0-2 | `related` | em_cognate_matcher | type mean | 0.58% | 0.63% | 0.41% | 0.98% | yes |
| A, seeds 0-2 | `related` | em_cognate_matcher | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 0-2 | `candidates` | baseline_frequency_rank | token mean | 2.93% | 3.06% | 2.40% | 1.13% | yes |
| A, seeds 0-2 | `candidates` | baseline_frequency_rank | type mean | 0.23% | 0.22% | 0.26% | 0.13% | yes |
| A, seeds 0-2 | `candidates` | baseline_frequency_rank | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 0-2 | `candidates` | baseline_frequency_rank | Task C correct picks | 25 | 22 | 3 | 1 | yes |
| A, seeds 0-2 | `candidates` | knight2006_em | token mean | 14.56% | 17.29% | 3.62% | 10.38% | yes |
| A, seeds 0-2 | `candidates` | knight2006_em | type mean | 7.27% | 8.64% | 1.80% | 3.71% | yes |
| A, seeds 0-2 | `candidates` | knight2006_em | corpora >= 50% | 5 | 5 | 0 | 0 | yes |
| A, seeds 0-2 | `candidates` | knight2006_em | Task C correct picks | 27 | 27 | 0 | 3 | yes |
| A, seeds 0-2 | `candidates` | knight2006_em_original | token mean | 2.12% | 1.92% | 2.91% | 2.39% | yes |
| A, seeds 0-2 | `candidates` | knight2006_em_original | type mean | 1.37% | 1.15% | 2.26% | 2.09% | yes |
| A, seeds 0-2 | `candidates` | knight2006_em_original | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 0-2 | `candidates` | knight2006_em_original | Task C correct picks | 12 | 12 | 0 | 0 | yes |
| A, seeds 0-2 | `candidates` | em_cognate_matcher | token mean | 2.25% | 2.21% | 2.43% | 1.94% | yes |
| A, seeds 0-2 | `candidates` | em_cognate_matcher | type mean | 0.25% | 0.25% | 0.24% | 0.41% | yes |
| A, seeds 0-2 | `candidates` | em_cognate_matcher | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 0-2 | `candidates` | em_cognate_matcher | Task C correct picks | 14 | 9 | 5 | 2 | yes |
| A, seeds 0-2 | `none` | baseline_frequency_rank | token mean | 1.44% | 1.23% | 2.28% | 1.11% | yes |
| A, seeds 0-2 | `none` | baseline_frequency_rank | type mean | 0.14% | 0.13% | 0.20% | 0.11% | yes |
| A, seeds 0-2 | `none` | baseline_frequency_rank | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 0-2 | `none` | baseline_frequency_rank | Task C correct picks | 11 | 11 | 0 | 0 | yes |
| A, seeds 0-2 | `none` | knight2006_em | token mean | 3.31% | 3.23% | 3.62% | 6.92% | yes |
| A, seeds 0-2 | `none` | knight2006_em | type mean | 1.74% | 1.73% | 1.80% | 3.42% | yes |
| A, seeds 0-2 | `none` | knight2006_em | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 0-2 | `none` | knight2006_em | Task C correct picks | 6 | 6 | 0 | 0 | yes |
| A, seeds 0-2 | `none` | knight2006_em_original | token mean | 1.84% | 1.57% | 2.91% | 2.39% | yes |
| A, seeds 0-2 | `none` | knight2006_em_original | type mean | 1.13% | 0.85% | 2.26% | 2.09% | yes |
| A, seeds 0-2 | `none` | knight2006_em_original | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 0-2 | `none` | knight2006_em_original | Task C correct picks | 0 | 0 | 0 | 0 | yes |
| A, seeds 0-2 | `none` | em_cognate_matcher | token mean | 1.22% | 1.21% | 1.23% | 1.14% | yes |
| A, seeds 0-2 | `none` | em_cognate_matcher | type mean | 0.19% | 0.22% | 0.09% | 0.16% | yes |
| A, seeds 0-2 | `none` | em_cognate_matcher | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 0-2 | `none` | em_cognate_matcher | Task C correct picks | 2 | 2 | 0 | 0 | yes |
| A, seeds 3-5 | `related` | baseline_frequency_rank | token mean | 5.06% | 5.60% | 2.90% | 2.70% | yes |
| A, seeds 3-5 | `related` | baseline_frequency_rank | type mean | 0.43% | 0.45% | 0.35% | 0.45% | yes |
| A, seeds 3-5 | `related` | baseline_frequency_rank | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 3-5 | `related` | knight2006_em | token mean | 25.91% | 26.66% | 22.94% | 20.36% | yes |
| A, seeds 3-5 | `related` | knight2006_em | type mean | 12.67% | 13.00% | 11.34% | 12.79% | yes |
| A, seeds 3-5 | `related` | knight2006_em | corpora >= 50% | 15 | 12 | 3 | 2 | yes |
| A, seeds 3-5 | `related` | knight2006_em_original | token mean | 23.90% | 24.20% | 22.69% | 18.73% | yes |
| A, seeds 3-5 | `related` | knight2006_em_original | type mean | 14.20% | 14.27% | 13.93% | 13.88% | yes |
| A, seeds 3-5 | `related` | knight2006_em_original | corpora >= 50% | 15 | 12 | 3 | 2 | yes |
| A, seeds 3-5 | `related` | em_cognate_matcher | token mean | 6.11% | 6.84% | 3.18% | 4.46% | yes |
| A, seeds 3-5 | `related` | em_cognate_matcher | type mean | 0.56% | 0.55% | 0.62% | 0.95% | yes |
| A, seeds 3-5 | `related` | em_cognate_matcher | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 3-5 | `candidates` | baseline_frequency_rank | token mean | 3.69% | 3.98% | 2.49% | 1.73% | yes |
| A, seeds 3-5 | `candidates` | baseline_frequency_rank | type mean | 0.25% | 0.26% | 0.21% | 0.25% | yes |
| A, seeds 3-5 | `candidates` | baseline_frequency_rank | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 3-5 | `candidates` | baseline_frequency_rank | Task C correct picks | 24 | 22 | 2 | 0 | yes |
| A, seeds 3-5 | `candidates` | knight2006_em | token mean | 13.56% | 16.88% | 0.32% | 7.50% | yes |
| A, seeds 3-5 | `candidates` | knight2006_em | type mean | 6.59% | 8.10% | 0.54% | 2.91% | yes |
| A, seeds 3-5 | `candidates` | knight2006_em | corpora >= 50% | 7 | 7 | 0 | 0 | yes |
| A, seeds 3-5 | `candidates` | knight2006_em | Task C correct picks | 23 | 24 | -1 | 3 | **NO** |
| A, seeds 3-5 | `candidates` | knight2006_em_original | token mean | 3.32% | 3.38% | 3.05% | 1.20% | yes |
| A, seeds 3-5 | `candidates` | knight2006_em_original | type mean | 1.56% | 1.52% | 1.76% | 1.44% | yes |
| A, seeds 3-5 | `candidates` | knight2006_em_original | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 3-5 | `candidates` | knight2006_em_original | Task C correct picks | 12 | 12 | 0 | 0 | yes |
| A, seeds 3-5 | `candidates` | em_cognate_matcher | token mean | 1.99% | 2.55% | -0.25% | 3.05% | **NO** |
| A, seeds 3-5 | `candidates` | em_cognate_matcher | type mean | 0.26% | 0.30% | 0.12% | 0.71% | yes |
| A, seeds 3-5 | `candidates` | em_cognate_matcher | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 3-5 | `candidates` | em_cognate_matcher | Task C correct picks | 9 | 7 | 2 | 5 | yes |
| A, seeds 3-5 | `none` | baseline_frequency_rank | token mean | 2.24% | 2.15% | 2.60% | 1.73% | yes |
| A, seeds 3-5 | `none` | baseline_frequency_rank | type mean | 0.21% | 0.20% | 0.25% | 0.25% | yes |
| A, seeds 3-5 | `none` | baseline_frequency_rank | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 3-5 | `none` | baseline_frequency_rank | Task C correct picks | 10 | 10 | 0 | 0 | yes |
| A, seeds 3-5 | `none` | knight2006_em | token mean | 2.97% | 3.25% | 1.87% | 4.87% | yes |
| A, seeds 3-5 | `none` | knight2006_em | type mean | 1.74% | 1.98% | 0.75% | 2.59% | yes |
| A, seeds 3-5 | `none` | knight2006_em | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 3-5 | `none` | knight2006_em | Task C correct picks | 8 | 8 | 0 | 0 | yes |
| A, seeds 3-5 | `none` | knight2006_em_original | token mean | 2.37% | 2.20% | 3.05% | 1.20% | yes |
| A, seeds 3-5 | `none` | knight2006_em_original | type mean | 1.15% | 1.00% | 1.76% | 1.44% | yes |
| A, seeds 3-5 | `none` | knight2006_em_original | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 3-5 | `none` | knight2006_em_original | Task C correct picks | 0 | 0 | 0 | 0 | yes |
| A, seeds 3-5 | `none` | em_cognate_matcher | token mean | 1.53% | 1.55% | 1.47% | 0.99% | yes |
| A, seeds 3-5 | `none` | em_cognate_matcher | type mean | 0.26% | 0.28% | 0.15% | 0.21% | yes |
| A, seeds 3-5 | `none` | em_cognate_matcher | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| A, seeds 3-5 | `none` | em_cognate_matcher | Task C correct picks | 1 | 1 | 0 | 0 | yes |
| B, seeds 0-2 | `related` | baseline_frequency_rank | token mean | 5.37% | 5.26% | 5.83% | 6.89% | yes |
| B, seeds 0-2 | `related` | baseline_frequency_rank | type mean | 0.64% | 0.55% | 1.01% | 1.21% | yes |
| B, seeds 0-2 | `related` | baseline_frequency_rank | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| B, seeds 0-2 | `related` | knight2006_em | token mean | 49.48% | 44.94% | 67.65% | 64.88% | yes |
| B, seeds 0-2 | `related` | knight2006_em | type mean | 27.39% | 23.76% | 41.91% | 38.89% | yes |
| B, seeds 0-2 | `related` | knight2006_em | corpora >= 50% | 31 | 22 | 9 | 9 | yes |
| B, seeds 0-2 | `related` | knight2006_em_original | token mean | 48.27% | 43.51% | 67.33% | 64.99% | yes |
| B, seeds 0-2 | `related` | knight2006_em_original | type mean | 29.22% | 25.34% | 44.75% | 41.09% | yes |
| B, seeds 0-2 | `related` | knight2006_em_original | corpora >= 50% | 31 | 22 | 9 | 9 | yes |
| B, seeds 0-2 | `related` | em_cognate_matcher | token mean | 6.11% | 6.15% | 5.97% | 5.15% | yes |
| B, seeds 0-2 | `related` | em_cognate_matcher | type mean | 0.81% | 0.75% | 1.04% | 0.91% | yes |
| B, seeds 0-2 | `related` | em_cognate_matcher | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| B, seeds 0-2 | `candidates` | baseline_frequency_rank | token mean | 3.06% | 3.14% | 2.76% | 3.23% | yes |
| B, seeds 0-2 | `candidates` | baseline_frequency_rank | type mean | 0.36% | 0.35% | 0.42% | 0.44% | yes |
| B, seeds 0-2 | `candidates` | baseline_frequency_rank | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| B, seeds 0-2 | `candidates` | baseline_frequency_rank | Task C correct picks | 21 | 19 | 2 | 2 | yes |
| B, seeds 0-2 | `candidates` | knight2006_em | token mean | 42.65% | 36.49% | 67.31% | 47.10% | yes |
| B, seeds 0-2 | `candidates` | knight2006_em | type mean | 24.44% | 20.09% | 41.81% | 26.53% | yes |
| B, seeds 0-2 | `candidates` | knight2006_em | corpora >= 50% | 27 | 18 | 9 | 6 | yes |
| B, seeds 0-2 | `candidates` | knight2006_em | Task C correct picks | 40 | 31 | 9 | 6 | yes |
| B, seeds 0-2 | `candidates` | knight2006_em_original | token mean | 15.03% | 14.31% | 17.91% | 19.14% | yes |
| B, seeds 0-2 | `candidates` | knight2006_em_original | type mean | 8.23% | 7.68% | 10.41% | 9.12% | yes |
| B, seeds 0-2 | `candidates` | knight2006_em_original | corpora >= 50% | 7 | 5 | 2 | 2 | yes |
| B, seeds 0-2 | `candidates` | knight2006_em_original | Task C correct picks | 18 | 16 | 2 | 2 | yes |
| B, seeds 0-2 | `candidates` | em_cognate_matcher | token mean | 2.48% | 2.19% | 3.66% | 2.75% | yes |
| B, seeds 0-2 | `candidates` | em_cognate_matcher | type mean | 0.29% | 0.27% | 0.34% | 0.31% | yes |
| B, seeds 0-2 | `candidates` | em_cognate_matcher | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| B, seeds 0-2 | `candidates` | em_cognate_matcher | Task C correct picks | 12 | 6 | 6 | 4 | yes |
| B, seeds 0-2 | `none` | baseline_frequency_rank | token mean | 1.62% | 1.52% | 1.99% | 1.98% | yes |
| B, seeds 0-2 | `none` | baseline_frequency_rank | type mean | 0.16% | 0.15% | 0.19% | 0.15% | yes |
| B, seeds 0-2 | `none` | baseline_frequency_rank | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| B, seeds 0-2 | `none` | baseline_frequency_rank | Task C correct picks | 6 | 6 | 0 | 0 | yes |
| B, seeds 0-2 | `none` | knight2006_em | token mean | 4.79% | 4.42% | 6.30% | 3.09% | yes |
| B, seeds 0-2 | `none` | knight2006_em | type mean | 2.24% | 2.11% | 2.72% | 1.53% | yes |
| B, seeds 0-2 | `none` | knight2006_em | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| B, seeds 0-2 | `none` | knight2006_em | Task C correct picks | 7 | 7 | 0 | 0 | yes |
| B, seeds 0-2 | `none` | knight2006_em_original | token mean | 3.35% | 3.40% | 3.14% | 4.82% | yes |
| B, seeds 0-2 | `none` | knight2006_em_original | type mean | 1.77% | 1.80% | 1.63% | 1.78% | yes |
| B, seeds 0-2 | `none` | knight2006_em_original | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| B, seeds 0-2 | `none` | knight2006_em_original | Task C correct picks | 0 | 0 | 0 | 0 | yes |
| B, seeds 0-2 | `none` | em_cognate_matcher | token mean | 1.62% | 1.50% | 2.08% | 0.51% | yes |
| B, seeds 0-2 | `none` | em_cognate_matcher | type mean | 0.23% | 0.25% | 0.17% | 0.07% | yes |
| B, seeds 0-2 | `none` | em_cognate_matcher | corpora >= 50% | 0 | 0 | 0 | 0 | yes |
| B, seeds 0-2 | `none` | em_cognate_matcher | Task C correct picks | 1 | 0 | 1 | 0 | yes |

## Non-Tamil corpora whose selection picks the new Old Tamil reference

A non-Tamil corpus can differ from the archive only where the old or the new Old Tamil reference wins the selection; `related` has no Old Tamil reference.

| Run | Tier | knight2006_em_original | knight2006_em | em_cognate_matcher | baseline_frequency_rank |
|---|---|---|---|---|---|
| A, seeds 0-2 | `candidates` | 0 of 48 | 2 of 48 | 19 of 48 | 0 of 48 |
| A, seeds 0-2 | `none` | 0 of 48 | 3 of 48 | 25 of 48 | 0 of 48 |
| A, seeds 3-5 | `candidates` | 0 of 48 | 1 of 48 | 26 of 48 | 0 of 48 |
| A, seeds 3-5 | `none` | 0 of 48 | 1 of 48 | 30 of 48 | 0 of 48 |
| B, seeds 0-2 | `candidates` | 0 of 48 | 3 of 48 | 18 of 48 | 1 of 48 |
| B, seeds 0-2 | `none` | 0 of 48 | 3 of 48 | 21 of 48 | 1 of 48 |
| All | both | 0 of 288 | 13 of 288 | 139 of 288 | 2 of 288 |
