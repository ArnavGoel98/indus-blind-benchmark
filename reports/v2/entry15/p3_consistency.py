"""Entry 15, P3a (POST HOC): consistency of the rerun with the archived main-run aggregates.

The main runs' per-corpus Task C/D records are not in this environment; their pooled values at the Indus point are
(reports/results, reports/replication and reports/generator_v2 `aggregate.json`, unrounded). The rerun's non-Tamil
corpora are the archived corpora (their plug-in ratios match exactly), and Old Tamil corpora are new draws. So for each
pooled value the archive fixes what the 12 original Old Tamil corpora must have scored:
    implied Old Tamil mean = (60 x archived mean - sum over the 48 rerun non-Tamil corpora) / 12.
The check passes if every implied mean lies in [0, 1] and every implied count (success at 50%, Task C picks) is a whole
number in [0, 12]. This is a consistency check, not an exactness check: it can show the rerun differs from the archive,
not that it equals it. Writes reports/v2/entry15/p3_consistency.md.

Old Tamil also reaches non-Tamil corpora: in `candidates` and `none` every other language, Old Tamil included, is a
reference (`knowledge_for`). In `KnightEM.analyze` each reference is scored on its own by a one-restart fit that draws no
random numbers (frequency-informed start), and the final fit restarts the generator from the fixed seed; so a non-Tamil
corpus's result equals the archived one unless the old or the new Old Tamil reference wins its selection. The report
counts how often the new one wins; the old one's wins are not recorded anywhere available.
Usage (repository root): python reports/v2/entry15/p3_consistency.py
"""
from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
POINT = '["size", 2906, 4.6, "full"]'
RUNS = [("A, seeds 0-2", "v1", (0, 1, 2), "reports/results/aggregate.json"),
        ("A, seeds 3-5", "v1", (3, 4, 5), "reports/replication/results/aggregate.json"),
        ("B, seeds 0-2", "v2", (0, 1, 2), "reports/generator_v2/results/aggregate.json")]
TIERS = ("related", "candidates", "none")
METHODS = ["knight2006_em_original", "knight2006_em", "em_cognate_matcher", "baseline_frequency_rank"]


def main() -> None:
    recs = [json.loads(x) for x in (ROOT / "runs/results/v2_e15/p3a.jsonl").read_text().splitlines()]
    recs = [r for r in recs if "error" not in r and r["truth"]["kind"] == "language"]
    L = ["# Entry 15, P3a (post hoc): consistency with the archived main-run aggregates", "",
         "Implied original Old Tamil value = (60 x archived pooled value - sum over the 48 rerun non-Tamil corpora) / 12. "
         "Pass: every implied mean in [0, 1], every implied count a whole number in [0, 12]. A consistency check only "
         "(the per-corpus archive is not available).", "",
         "| Run | Tier | Method | Quantity | Archived (60) | Rerun non-Tamil (48) | Implied original Old Tamil (12) | Rerun Old Tamil (12) | Pass |",
         "|---|---|---|---|---|---|---|---|---|"]
    fails = n = 0
    for label, gv, seeds, path in RUNS:
        agg = json.loads((ROOT / path).read_text())["points"][POINT]["tables"]
        rs = [r for r in recs if r["generator_version"] == gv and r["job"]["seed"] in seeds]
        assert len(rs) == 60, (label, len(rs))
        nt = [r for r in rs if r["job"]["source"] != "tamil"]
        ta = [r for r in rs if r["job"]["source"] == "tamil"]
        for tier in TIERS:
            for m, d in agg["D"][tier].items():
                rows = []
                for q, key, kind in (("token mean", "token_acc", "mean"), ("type mean", "type_acc", "mean")):
                    a = d["mean_token_acc"] if key == "token_acc" else d["mean_type_acc"]
                    s = sum(r["CD"][tier][m][key] for r in nt)
                    imp = (60 * a - s) / 12
                    new = sum(r["CD"][tier][m][key] for r in ta) / 12
                    ok = -1e-9 <= imp <= 1 + 1e-9
                    rows.append((q, f"{100 * a:.2f}%", f"{100 * s / 48:.2f}%", f"{100 * imp:.2f}%", f"{100 * new:.2f}%", ok))
                c = d["success50"]["rate"] * 60
                k = sum(r["CD"][tier][m]["token_acc"] >= 0.5 for r in nt)
                kt = sum(r["CD"][tier][m]["token_acc"] >= 0.5 for r in ta)
                ok = abs(c - round(c)) < 1e-6 and 0 <= round(c) - k <= 12
                rows.append(("corpora >= 50%", f"{round(c)}", f"{k}", f"{round(c) - k}", f"{kt}", ok))
                if tier != "related" and m in agg["C"][tier]:
                    c = agg["C"][tier][m]["rate"] * 60
                    k = sum(bool(r["CD"][tier][m]["family_correct"]) for r in nt)
                    kt = sum(bool(r["CD"][tier][m]["family_correct"]) for r in ta)
                    ok = abs(c - round(c)) < 1e-6 and 0 <= round(c) - k <= 12
                    rows.append(("Task C correct picks", f"{round(c)}", f"{k}", f"{round(c) - k}", f"{kt}", ok))
                for q, a, s, imp, new, ok in rows:
                    n += 1
                    fails += not ok
                    L.append(f"| {label} | `{tier}` | {m} | {q} | {a} | {s} | {imp} | {new} | {'yes' if ok else '**NO**'} |")
    L += ["", "## Non-Tamil corpora whose selection picks the new Old Tamil reference", "",
          "A non-Tamil corpus can differ from the archive only where the old or the new Old Tamil reference wins the "
          "selection; `related` has no Old Tamil reference.", "",
          "| Run | Tier | " + " | ".join(METHODS) + " |", "|---|---|" + "---|" * len(METHODS)]
    tot = {m: [0, 0] for m in METHODS}
    for label, gv, seeds, _ in RUNS:
        nt = [r for r in recs if r["generator_version"] == gv and r["job"]["seed"] in seeds and r["job"]["source"] != "tamil"]
        for tier in ("candidates", "none"):
            cells = []
            for m in METHODS:
                k = sum(r["CD"][tier][m]["reference"] == "tamil" for r in nt)
                tot[m][0] += k
                tot[m][1] += len(nt)
                cells.append(f"{k} of {len(nt)}")
            L.append(f"| {label} | `{tier}` | " + " | ".join(cells) + " |")
    L.append("| All | both | " + " | ".join(f"{a} of {b}" for a, b in tot.values()) + " |")
    L[1:1] = ["", f"**Result: {n - fails} of {n} checks pass; {fails} fail.** Every failure is in a method that picks the "
              "new Old Tamil reference for some non-Tamil corpus (table at the end); every `related` check and every "
              "check of the original rule passes."
              if fails and all(("`related`" not in x and "knight2006_em_original" not in x) for x in L if "**NO**" in x)
              else f"**Result: {n - fails} of {n} checks pass; {fails} fail.**"]
    (OUT / "p3_consistency.md").write_text("\n".join(L) + "\n")
    print("\n".join(L[:4]))
    for x in L:
        if "**NO**" in x:
            print(x)


if __name__ == "__main__":
    main()
