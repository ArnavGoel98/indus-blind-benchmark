# Extensions of the v2 final run

## Entry 14: prospective test of the H3 explanation (seeds 12-17)

Option A of `docs/v2_extension_PROPOSAL.md`, approved by the project owner on 2026-11-18 and declared as
pre-registration entry 14 (`docs/v2_preregistration.md`) before any seed 12-17 corpus was generated.

| File | What it is |
|---|---|
| `entry14_run.py` | Driver: `frozen-v2.1` code, seeds 12-17 and six cells only; refuses to run unless the freeze guard passes |
| `entry14.md`, `entry14.json` | Readings X1-X3 and the cell table |
| `records/v2_e14.jsonl.gz` | The 48 corpus records, with `SHA256SUMS.txt` |

Result: 48 corpora, 0 errors. **X1 not met** (1 of 3 cells helped again: Malayalam syllabic); X2 and X3 met.
Recorded as negative result 4 (`docs/v2_negative_results.md`); in the paper draft, Section 4.11 and
Appendix A row 33.

Reproduce (repository root, after the steps of `reports/v2/repro/reproduce.sh` up to the tests):
`python reports/v2/extension/entry14_run.py --workers 4`. Old Tamil must match the 2026-11-17 pin
(`python reports/v2/repro/check_sources.py`), or the Old Tamil values are a new draw.

Options B and C of the proposal are not approved and have not been run.
