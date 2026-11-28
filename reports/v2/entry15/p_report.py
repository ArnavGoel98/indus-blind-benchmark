"""Entry 15 (POST HOC): reports for P2, P3, P4 and P5 from runs/results/v2_e15/*.jsonl.

Writes reports/v2/entry15/{p2,p3,p4,p5}.md and summary.json. Old Tamil corpora are new draws (its 2026-10-03
text is lost); every per-language table shows them separately, and pooled means are given with and without
them. Primary = original rule, scored before the cognate step.
Usage (repository root): python reports/v2/entry15/p_report.py
"""
from __future__ import annotations

import json
import statistics as st
from collections import defaultdict
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
RUNS = ROOT / "runs" / "results" / "v2_e15"
OUT = Path(__file__).resolve().parent
LANGS = ["sanskrit", "tamil", "sumerian", "latin", "finnish"]
SCRIPTS = ["logographic", "syllabic", "logosyllabic", "alphabetic"]
ORIG, REV = "knight2006_em_original", "knight2006_em"
SAMPLER = {"v1": "A", "v2": "B"}


def load(part):
    p = RUNS / f"{part}.jsonl"
    if not p.exists():
        return []
    rows = [json.loads(x) for x in p.read_text().splitlines()]
    bad = [r for r in rows if "error" in r]
    if bad:
        print(f"{part}: {len(bad)} errors")
    return [r for r in rows if "error" not in r]


def pct(x):
    return f"{100 * x:.1f}%"


def mean(v):
    return st.fmean(v) if v else float("nan")


def primary(cell, tier):
    """Original rule, before the cognate step where recorded (equal to after it when no sister was chosen)."""
    x = cell[ORIG]
    return x.get("token_acc_before_cognate", x["token_acc"]) if tier != "none" else x["token_acc"]


def p2(recs):
    from ibdb import ml
    from ibdb.evaluate import A_ELIGIBLE
    pool = [r for r in recs if r["generator_version"] == "v1" and r["job"]["seed"] in (0, 1, 2)
            and r["truth"]["kind"] in A_ELIGIBLE]
    x = np.array([r["A"]["rao2009_entropy"]["score"] for r in pool], dtype=float)
    y = np.array([r["truth"]["is_linguistic"] for r in pool])
    lo, hi, inside = ml.fit_band(x, y)
    called = ml.apply_band(x, lo, hi, inside)
    L = ["# Entry 15, P2 (post hoc): the entropy rule and the rigid control", "",
         f"Training pool: {len(pool)} Indus-point corpora of the main run (sampler A, seeds 0-2, `full`; languages, built "
         "controls; Old Tamil and the adversarial control are new draws). The rule is fitted on all of them, as for "
         "Sproat's corpora.", "",
         f"**Band:** corpora with a plug-in ratio {'inside' if inside else 'outside'} [{lo:.3f}, {hi:.3f}] are called language.", "",
         "| Corpora | Plug-in ratio (top-100 merge): mean (min-max) | Called language |", "|---|---|---|"]
    groups = defaultdict(list)
    for r, v, c in zip(pool, x, called):
        k = "languages" if r["truth"]["kind"] == "language" else r["job"]["source"]
        groups[k].append((v, c))
    for k, vs in groups.items():
        L.append(f"| {k} | {mean([v for v, _ in vs]):.3f} ({min(v for v, _ in vs):.3f}-{max(v for v, _ in vs):.3f}) | "
                 f"{sum(c for _, c in vs)} of {len(vs)} |")
    (OUT / "p2.md").write_text("\n".join(L) + "\n")
    return {"band": [lo, hi, bool(inside)]}


def p3(a, b):
    L = ["# Entry 15, P3 (post hoc): Task D at the Indus point, per corpus", "",
         "Primary = original rule before the cognate step. Old Tamil corpora are new draws (its source text changed), "
         "so pooled means are given with and without Old Tamil, and per-language rows show it separately.", ""]
    out = {}
    # pooled check against the draft
    def cells(recs, gv, seeds, tier):
        return [r for r in recs if r["generator_version"] == gv and r["job"]["seed"] in seeds
                and r["truth"]["kind"] == "language" and tier in r["CD"]]
    L += ["## Pooled means against the draft", "", "| Run | Tier | Rule | Rerun, all | Rerun, without Old Tamil | Draft |",
          "|---|---|---|---|---|---|"]
    draft = {("A", "0-2", "none", ORIG): 1.8, ("A", "0-2", "none", REV): 3.3, ("A", "3-5", "none", ORIG): 2.4,
             ("A", "3-5", "none", REV): 3.0, ("B", "0-2", "none", ORIG): 3.3, ("B", "0-2", "none", REV): 4.8,
             ("A", "0-2", "candidates", ORIG): 2.4, ("B", "0-2", "candidates", ORIG): 12.9,
             ("A", "3-5", "candidates", ORIG): 2.7, ("B", "3-5", "candidates", ORIG): 9.4,
             ("A", "0-2", "related", ORIG): 15.9, ("B", "0-2", "related", ORIG): 30.2}
    for (smp, seeds, tier, rule), d in draft.items():
        gv = "v1" if smp == "A" else "v2"
        sd = (0, 1, 2) if seeds == "0-2" else (3, 4, 5)
        recs = a if tier == "none" else b
        cs = cells(recs, gv, sd, tier)
        if not cs:
            continue
        val = lambda r: (r["CD"][tier][rule].get("token_acc_before_cognate", r["CD"][tier][rule]["token_acc"])  # noqa: E731
                         if tier != "none" else r["CD"][tier][rule]["token_acc"])
        allv = mean([val(r) for r in cs])
        nt = mean([val(r) for r in cs if r["job"]["source"] != "tamil"])
        L.append(f"| {smp}, seeds {seeds} | `{tier}` | {'original' if rule == ORIG else 'revised'} | {pct(allv)} | {pct(nt)} | {d}% |")
    # per language (item 15)
    L += ["", "## Per language (item 15)", "", "| Run | Tier | " + " | ".join(l.capitalize() for l in LANGS) + " |",
          "|---|---|" + "---|" * len(LANGS)]
    for tier, recs in (("none", a), ("candidates", b), ("related", b)):
        for gv in ("v1", "v2"):
            for sd, lab in (((0, 1, 2), "0-2"), ((3, 4, 5), "3-5")):
                cs = cells(recs, gv, sd, tier)
                if not cs:
                    continue
                row = [pct(mean([primary(r["CD"][tier], tier) for r in cs if r["job"]["source"] == l])) for l in LANGS]
                L.append(f"| {SAMPLER[gv]}, seeds {lab} | `{tier}` | " + " | ".join(row) + " |")
    # floor and type accuracy (items 8, 34)
    L += ["", "## Constant-answer floor and sign-type accuracy by script type (items 8, 34)", "",
          "Floor: token share of the corpus's most frequent unit value. Type: share of sign types given a correct value "
          "(original rule).", "", "| Tier | Script | Primary token | Floor | Type |", "|---|---|---|---|---|"]
    for tier, recs in (("none", a), ("candidates", b), ("related", b)):
        for s in SCRIPTS:
            cs = [r for r in recs if r["truth"]["kind"] == "language" and tier in r["CD"] and r["job"]["script_type"] == s
                  and r["job"]["seed"] in (0, 1, 2)]
            if cs:
                L.append(f"| `{tier}` | {s} | {pct(mean([primary(r['CD'][tier], tier) for r in cs]))} | "
                         f"{pct(mean([r['floor'] for r in cs]))} | {pct(mean([r['CD'][tier][ORIG]['type_acc'] for r in cs]))} |")
    # Indo-European pairs in `none` (item 33)
    L += ["", "## `none` tier for hidden Latin and Sanskrit (item 33)", "", "| Hidden | Rule | Mean | References chosen |",
          "|---|---|---|---|"]
    for l in ("latin", "sanskrit"):
        cs = [r for r in a if r["job"]["source"] == l and "none" in r["CD"] and r["generator_version"] == "v1"]
        for rule in (ORIG, REV):
            refs = defaultdict(int)
            for r in cs:
                refs[r["CD"]["none"][rule]["reference"]] += 1
            L.append(f"| {l.capitalize()} | {'original' if rule == ORIG else 'revised'} | "
                     f"{pct(mean([r['CD']['none'][rule]['token_acc'] for r in cs]))} | "
                     + ", ".join(f"{k} {v}" for k, v in sorted(refs.items(), key=lambda kv: -kv[1])) + " |")
    # decomposition (item 6)
    L += ["", "## Choice of reference in `candidates`, corrected split (item 6)", "",
          "| Sampler | Seeds | Rule | Sister chosen | Primary, sister chosen | Primary, not chosen | Overall |", "|---|---|---|---|---|---|---|"]
    dec = {}
    for gv in ("v1", "v2"):
        for sd, lab in (((0, 1, 2), "0-2"), ((3, 4, 5), "3-5")):
            cs = cells(b, gv, sd, "candidates")
            for rule in (ORIG, REV):
                ch = [r for r in cs if r["CD"]["candidates"][rule]["reference"] == f"{r['job']['source']}-sister"]
                no = [r for r in cs if r not in ch]
                f = lambda rr: [rr2["CD"]["candidates"][rule].get("token_acc_before_cognate", rr2["CD"]["candidates"][rule]["token_acc"]) for rr2 in rr]  # noqa: E731
                L.append(f"| {SAMPLER[gv]} | {lab} | {'original' if rule == ORIG else 'revised'} | {len(ch)} of {len(cs)} | "
                         f"{pct(mean(f(ch)))} | {pct(mean(f(no)))} | {pct(mean(f(cs)))} |")
                dec[f"{SAMPLER[gv]} {lab} {rule}"] = [len(ch), len(cs), mean(f(ch)), mean(f(no))]
    out["decomposition"] = dec
    (OUT / "p3.md").write_text("\n".join(L) + "\n")
    return out


def p4(recs):
    L = ["# Entry 15, P4 (post hoc): a zero-distance sister as a positive control", "",
         "Sampler A, original split, seeds 0-2, Indus point, the sister built from the other half of the same source "
         "with no sound change and no word replacement, as the only reference. Original rule; scores after the cognate "
         "step equal those before it here.", "", "| Script type | Calibrated writing system | No homophony, polyvalence or allographs | Floor (calibrated) |",
         "|---|---|---|---|"]
    for s in SCRIPTS:
        v = {var: [r["CD"][ORIG]["token_acc"] for r in recs if r["script_type"] == s and r["variant"] == var] for var in ("calibrated", "plain")}
        fl = [r["floor"] for r in recs if r["script_type"] == s and r["variant"] == "calibrated"]
        L.append(f"| {s} | {pct(mean(v['calibrated']))} | {pct(mean(v['plain']))} | {pct(mean(fl))} |")
    L += ["", "Per language, calibrated: " + "; ".join(
        f"{l} {pct(mean([r['CD'][ORIG]['token_acc'] for r in recs if r['source'] == l and r['variant'] == 'calibrated']))}"
        for l in LANGS) + " (Old Tamil a new draw)."]
    (OUT / "p4.md").write_text("\n".join(L) + "\n")


def p5(recs):
    from ibdb import config
    prof = config.experiment()["profiles"]["sensitivity_sister_v2"]
    (d0, d1), (i0, i1) = prof["plausible_box"]["dup"], prof["plausible_box"]["inventory"]
    ok = [r for r in recs if r.get("status") in ("ok", "tolerance_miss") and "candidates" in r.get("CD", {})]
    box = defaultdict(list)
    allc = defaultdict(list)
    for r in ok:
        j = r["job"]
        v = r["CD"]["candidates"][ORIG]
        val = v.get("token_acc_before_cognate", v["token_acc"])
        allc[(j["dup"], j["inventory"])].append(val)
        if d0 <= j["dup"] <= d1 and i0 <= j["inventory"] <= i1:
            box[(j["dup"], j["inventory"])].append(val)
    L = ["# Entry 15, P5 (post hoc): sensitivity sweep, sampler B, corrected split", "",
         f"{len(ok)} valid corpora of {len(recs)} (cells whose inventory target was reachable). `candidates`, primary.", "",
         "| Duplicate rate \\ inventory | " + " | ".join(str(i) for i in prof["inventory_grid"]) + " |",
         "|---|" + "---|" * len(prof["inventory_grid"])]
    for d in prof["dup_grid"]:
        L.append(f"| {d} | " + " | ".join(pct(mean(allc[(float(d), int(i))])) if allc[(float(d), int(i))] else "-"
                                          for i in prof["inventory_grid"]) + " |")
    means = {k: mean(v) for k, v in box.items() if v}
    if means:
        L += ["", f"Inside the plausible box: cell means {pct(min(means.values()))} to {pct(max(means.values()))} "
              f"(spread {100 * (max(means.values()) - min(means.values())):.1f} points; all language-script combinations "
              "that reached each cell, not a fixed panel)."]
    (OUT / "p5.md").write_text("\n".join(L) + "\n")


def main() -> None:
    a, b, c, d = load("p3a"), load("p3b"), load("p4"), load("p5")
    summary = {}
    if a:
        summary["p2"] = p2(a)
    if a or b:
        summary["p3"] = p3(a, b)
    if c:
        p4(c)
    if d:
        p5(d)
    (OUT / "summary.json").write_text(json.dumps(summary, indent=1, default=float))
    for f in ("p2", "p3", "p4", "p5"):
        if (OUT / f"{f}.md").exists():
            print((OUT / f"{f}.md").read_text())


if __name__ == "__main__":
    main()
