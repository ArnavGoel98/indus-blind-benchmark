# Share of language corpora meeting every calibration target (recomputed 2026-11-28)

Source for the sentence in Section 3.8 of the paper draft ("all targets are met by 13% of sampler-A and 3-7% of
sampler-B language corpora (corrected-sister runs)"), which had no committed report. Recomputed with the frozen
generator (`target_pass_check.py`): corrected sister split (`IBDB_SISTER_VERSION=v2`), Indus point (2,906 texts, mean
4.6), regime `full`, five languages x four script types, the same `corpus_stats` and `check_targets` calls as
`ibdb.evaluate.run_job`. Old Tamil corpora come from the 2026-11-17 text (the original is lost); none of them meets
every target. The totals equal the published figures; whether the original Old Tamil corpora also met none cannot be
checked, because their text is lost.

| Sampler | Seeds | Corpora meeting every target | Share |
|---|---|---|---|
| A | 0-2 | 8 of 60 | 13.3% |
| A | 3-5 | 8 of 60 | 13.3% |
| B | 0-2 | 4 of 60 | 6.7% |
| B | 3-5 | 2 of 60 | 3.3% |

Targets most often missed (all 240 corpora): `beginners80_signs` 155, `coverage80_signs` 120, `top1_share` 107, `enders80_signs` 106, `sign_inventory` 85, `hapax_fraction` 63.

Longest text per corpus, same 240 corpora: 15-20 signs for both samplers (target 17, tolerance 4).

## Per target and sampler (same 240 corpora; post hoc, 2026-11-28)

| Target | Sampler A (120) | Sampler B (120) |
|---|---|---|
| `sign_inventory` | 74% | 55% |
| `coverage80_signs` | 50% | 50% |
| `top1_share` | 66% | 45% |
| `hapax_fraction` | 82% | 66% |
| `enders80_signs` | 68% | 44% |
| `beginners80_signs` | 33% | 38% |
| every target | 13% | 5% |

Size and length targets (`n_texts`, `mean_length`, `median_length`, `max_length`) are met by every corpus.
The calibration reports of the original runs (original sister split, original Old Tamil text) show the same direction:
`top1_share` 75% (A) against 43% (B); every target 12% against 8%.
