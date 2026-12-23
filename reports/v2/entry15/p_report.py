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


EXPECTED = {"p3a": 201, "p3b": 240, "p4": 120, "p5": 720}   # jobs per part (entry15.jobs_for; P5 after amendment 2)


def load(part):
    """A part's records, only once every job has a record and none is an error (partial runs are not reported)."""
    p = RUNS / f"{part}.jsonl"
    if not p.exists():
        return []
    rows = [json.loads(x) for x in p.read_text().splitlines()]
    bad = [r for r in rows if "error" in r]
    ok = {r["_id"] for r in rows if "error" not in r}
    if bad or len(ok) < EXPECTED[part]:
        print(f"{part}: {len(ok)} of {EXPECTED[part]} jobs done, {len(bad)} error records; not reported")
        return []
    return [r for r in rows if "error" not in r]


def pct(x):
    return f"{100 * x:.1f}%"


def mean(v):
    return st.fmean(v) if v else float("nan")


def primary(cell, tier):
    """Original rule, before the cognate step where recorded (equal to after it when no sister was chosen)."""
    x = cell[ORIG]
    return x.get("token_acc_before_cognate", x["token_acc"]) if tier != "none" else x["token_acc"]


CONTROL_NAME = {"rao_type1": "rigid control (rao_type1)", "rao_type2": "i.i.d. control (rao_type2)"}


def bands(items):
    """items: (source, is_linguistic, plug-in ratio). The band fitted on all corpora (the declared reading), and the band
    and calls of Task A's leave-one-source-out fit (evaluate.loso_predictions / _a_decide, decision 'band')."""
    from ibdb import ml
    x = np.array([v for _, _, v in items], dtype=float)
    y = np.array([l for _, l, _ in items])
    full = ml.fit_band(x, y)
    loso = {}
    for src in dict.fromkeys(s for s, _, _ in items):
        tr = [(l, v) for s, l, v in items if s != src]
        loso[src] = ml.fit_band(np.array([v for _, v in tr], dtype=float), np.array([l for l, _ in tr]))
    calls = [bool(ml.apply_band(np.array([v], dtype=float), *loso[s])[0]) for s, _, v in items]
    in_full = [bool(ml.apply_band(np.array([v], dtype=float), *full)[0]) for _, _, v in items]
    return full, loso, calls, in_full


def p2_scope(items, title, note):
    full, loso, calls, in_full = bands(items)
    fmt = lambda b: f"{'inside' if b[2] else 'outside'} [{b[0]:.3f}, {b[1]:.3f}]"  # noqa: E731
    L = [f"## {title}", "", note, "",
         f"**Band fitted on all {len(items)} corpora (the declared reading):** called language if {fmt(full)}.", "",
         "| Corpora | Plug-in ratio (top-100 merge): mean (min-max) | Inside the all-corpora band | Band when this source is held out (Task A) | Called language in Task A |",
         "|---|---|---|---|---|"]
    groups = defaultdict(list)
    for (s, _, v), c, f in zip(items, calls, in_full):
        groups[s].append((v, c, f))
    rates = {}
    for s, vs in groups.items():
        vv = [v for v, _, _ in vs]
        rates[s] = (sum(c for _, c, _ in vs), len(vs))
        L.append(f"| {CONTROL_NAME.get(s, s)} | {mean(vv):.3f} ({min(vv):.3f}-{max(vv):.3f}) | {sum(f for _, _, f in vs)} of {len(vs)} | "
                 f"{fmt(loso[s])} | {sum(c for _, c, _ in vs)} of {len(vs)} |")
    lang = [c for (s, l, _), c in zip(items, calls) if l]
    L += ["", f"Task A (leave-one-source-out): languages called language {sum(lang)} of {len(lang)}."]
    return L, {"band_all": [full[0], full[1], bool(full[2])], "loso": {k: [a, b, bool(c)] for k, (a, b, c) in loso.items()},
               "task_a_calls": rates}


def p2(recs):
    from ibdb.evaluate import A_ELIGIBLE
    pool = [r for r in recs if r["generator_version"] == "v1" and r["job"]["seed"] in (0, 1, 2)
            and r["truth"]["kind"] in A_ELIGIBLE]
    regen = [(r["job"]["source"], bool(r["truth"]["is_linguistic"]), r["A"]["rao2009_entropy"]["score"]) for r in pool]
    arch = [(r["source"], r["kind"] == "language", r["plugin_ratio_top100"])
            for r in map(json.loads, (ROOT / "reports" / "rao_kn" / "records.jsonl").read_text().splitlines())
            if r["profile"] == "full" and r["regime"] == "full" and r["kind"] in A_ELIGIBLE]
    L = ["# Entry 15, P2 (post hoc): the entropy rule and the rigid control", "",
         "The entropy rule (Task A, family 1) calls a corpus language if its plug-in ratio (top-100 merge) falls inside "
         "(or outside) a band fitted by `ml.fit_band`, which maximises balanced accuracy over the training corpora. In "
         "Task A each source is scored by a band fitted without that source (leave-one-source-out), so the band that "
         "judges the rigid control has never seen it. Pool: the Indus-point corpora of the main run (sampler A, seeds 0-2, "
         "regime `full`): 60 language corpora and the six built controls that Task A uses (kamon is not in Task A).", ""]
    a, sa = p2_scope(regen, "Regenerated corpora (the declared reading)",
                     "Old Tamil and the adversarial control are new draws; every other value equals the archive.")
    b, sb = p2_scope(arch, "Archived values of the original corpora (original Old Tamil and adversarial control)",
                     "From `reports/rao_kn/records.jsonl`; these are the values behind the paper's Task A.")
    agg = json.loads((ROOT / "reports/results/aggregate.json").read_text())["points"]['["size", 2906, 4.6, "full"]']
    kinds = agg["tables"]["A_by_kind"]["rao2009_entropy"]
    exp = {k: round(v["rate"] * v["n"]) for k, v in kinds.items() if k != "kamon"}
    got = {"language": sum(c for (s, l, _), c in zip(arch, bands(arch)[2]) if l)}
    got.update({s: n for s, (n, _) in sb["task_a_calls"].items() if s not in LANGS})
    same = exp == got
    b += ["", f"**Exactness:** these leave-one-source-out calls {'reproduce' if same else 'DO NOT reproduce'} the archived Task A "
          f"entropy-rule calls at the Indus point (`reports/results/aggregate.json`, `A_by_kind`): archived {exp}; "
          f"recomputed {got}."]
    (OUT / "p2.md").write_text("\n".join(L + a + [""] + b) + "\n")
    return {"regenerated": sa, "archived": sb, "archived_reproduced": same}


SEEDS = {"0-2": (0, 1, 2), "3-5": (3, 4, 5)}
RULE = {ORIG: "original", REV: "revised"}


def score(r, tier, rule, kind):
    """kind 'primary': before the cognate step (equal to after it when no sister was chosen, and in `none`);
    'oracle': after the cognate step (true sound correspondences)."""
    x = r["CD"][tier][rule]
    return x["token_acc"] if kind == "oracle" else x.get("token_acc_before_cognate", x["token_acc"])


def cells(recs, gv, seeds, tier):
    return [r for r in recs if r["generator_version"] == gv and r["job"]["seed"] in seeds
            and r["truth"]["kind"] == "language" and tier in r["CD"]]


# Draft values (paper_DRAFT.md, Tables 15 and 17 and the text under them): (part, sampler, seeds, tier, rule, score,
# statistic) -> draft value. Part a = original split (P3a), b = corrected split (P3b).
DRAFT = {
    ("a", "A", "0-2", "none", ORIG, "primary", "mean"): 1.8, ("a", "A", "0-2", "none", REV, "primary", "mean"): 3.3,
    ("a", "A", "3-5", "none", ORIG, "primary", "mean"): 2.4, ("a", "A", "3-5", "none", REV, "primary", "mean"): 3.0,
    ("a", "B", "0-2", "none", ORIG, "primary", "mean"): 3.3, ("a", "B", "0-2", "none", REV, "primary", "mean"): 4.8,
    ("a", "A", "0-2", "none", ORIG, "primary", "max"): 16.4, ("a", "A", "0-2", "none", REV, "primary", "max"): 18.1,
    ("a", "A", "3-5", "none", ORIG, "primary", "max"): 19.7, ("a", "A", "3-5", "none", REV, "primary", "max"): 23.8,
    ("a", "B", "0-2", "none", ORIG, "primary", "max"): 23.2, ("a", "B", "0-2", "none", REV, "primary", "max"): 27.6,
    ("a", "A", "0-2", "candidates", ORIG, "oracle", "mean"): 2.1, ("a", "B", "0-2", "candidates", ORIG, "oracle", "mean"): 15.0,
    ("b", "A", "0-2", "candidates", ORIG, "primary", "mean"): 2.4, ("b", "B", "0-2", "candidates", ORIG, "primary", "mean"): 12.9,
    ("b", "A", "3-5", "candidates", ORIG, "primary", "mean"): 2.7, ("b", "B", "3-5", "candidates", ORIG, "primary", "mean"): 9.4,
    ("b", "A", "0-2", "candidates", REV, "primary", "mean"): 9.1, ("b", "B", "0-2", "candidates", REV, "primary", "mean"): 25.1,
    ("b", "A", "0-2", "candidates", ORIG, "oracle", "mean"): 2.8, ("b", "B", "0-2", "candidates", ORIG, "oracle", "mean"): 18.9,
    ("b", "A", "0-2", "related", ORIG, "primary", "mean"): 15.9, ("b", "B", "0-2", "related", ORIG, "primary", "mean"): 30.2,
}
COUNTS = {  # corpora >= 50%, primary: Table 15 ("0 of 60" each run) and the text under Table 17 ("6 of 120" sampler B)
    ("a", "A", ("0-2",), "none"): 0, ("a", "A", ("3-5",), "none"): 0, ("a", "B", ("0-2",), "none"): 0,
    ("b", "A", ("0-2", "3-5"), "candidates"): 0, ("b", "B", ("0-2", "3-5"), "candidates"): 6}
PART_LABEL = {"a": "original", "b": "corrected"}


def p3(a, b):
    parts = {"a": a, "b": b}
    L = ["# Entry 15, P3 (post hoc): Task D at the Indus point, per corpus", "",
         "Primary = before the cognate step; oracle = after it (true sound correspondences). Split: `original` = the main "
         "runs' split (P3a), `corrected` = sister-v2 (P3b). Old Tamil corpora are new draws (its source text changed). "
         "In `candidates` and `none` every other language, Old Tamil included, is also a reference, so a corpus whose "
         "hidden language is not Old Tamil can still differ from the original run wherever an Old Tamil reference wins the "
         "selection (the original rule never picks the new one for such a corpus; `p3_consistency.md`).", ""]
    out = {}
    L += ["## Pooled values against the draft", "",
          "| Run | Split | Tier | Rule | Score | Statistic | Rerun, all | Rerun, hidden language not Old Tamil | Draft |",
          "|---|---|---|---|---|---|---|---|---|"]
    for (part, smp, sd, tier, rule, kind, stat), d in DRAFT.items():
        cs = cells(parts[part], "v1" if smp == "A" else "v2", SEEDS[sd], tier)
        if not cs:
            continue
        f = (lambda v: max(v)) if stat == "max" else mean
        allv = f([score(r, tier, rule, kind) for r in cs])
        nt = f([score(r, tier, rule, kind) for r in cs if r["job"]["source"] != "tamil"])
        L.append(f"| {smp}, seeds {sd} | {PART_LABEL[part]} | `{tier}` | {RULE[rule]} | {kind} | "
                 f"{'best corpus' if stat == 'max' else 'mean'} | {pct(allv)} | {pct(nt)} | {d}% |")
    for (part, smp, sds, tier), d in COUNTS.items():
        cs = [r for sd in sds for r in cells(parts[part], "v1" if smp == "A" else "v2", SEEDS[sd], tier)]
        if not cs:
            continue
        k = sum(score(r, tier, ORIG, "primary") >= 0.5 for r in cs)
        kn = sum(score(r, tier, ORIG, "primary") >= 0.5 for r in cs if r["job"]["source"] != "tamil")
        L.append(f"| {smp}, seeds {', '.join(sds)} | {PART_LABEL[part]} | `{tier}` | original | primary | corpora >= 50% | "
                 f"{k} of {len(cs)} | {kn} of {sum(r['job']['source'] != 'tamil' for r in cs)} | {d} of {len(cs)} |")
    # per language (item 15)
    rows = [("a", "none", ORIG, "primary"), ("a", "none", REV, "primary"), ("a", "candidates", ORIG, "oracle"),
            ("b", "candidates", ORIG, "primary"), ("b", "candidates", REV, "primary"), ("b", "candidates", ORIG, "oracle"),
            ("b", "related", ORIG, "primary")]
    L += ["", "## Per language (item 15): means over 4 script types x 3 seeds per cell", "",
          "Old Tamil corpora are new draws from today's text; the other columns are the original corpora.", "",
          "| Run | Split | Tier | Rule | Score | " + " | ".join("Old Tamil (new draws)" if l == "tamil" else l.capitalize()
                                                         for l in LANGS) + " | All | Best corpus |",
          "|---|---|---|---|---|" + "---|" * (len(LANGS) + 2)]
    perlang = {}
    for part, tier, rule, kind in rows:
        for gv in ("v1", "v2"):
            for lab, sd in SEEDS.items():
                cs = cells(parts[part], gv, sd, tier)
                if not cs:
                    continue
                vals = {l: mean([score(r, tier, rule, kind) for r in cs if r["job"]["source"] == l]) for l in LANGS}
                best = max(cs, key=lambda r: score(r, tier, rule, kind))
                perlang[f"{SAMPLER[gv]} {lab} {PART_LABEL[part]} {tier} {RULE[rule]} {kind}"] = vals
                L.append(f"| {SAMPLER[gv]}, seeds {lab} | {PART_LABEL[part]} | `{tier}` | {RULE[rule]} | {kind} | "
                         + " | ".join(pct(vals[l]) for l in LANGS)
                         + f" | {pct(mean([score(r, tier, rule, kind) for r in cs]))} | {pct(score(best, tier, rule, kind))} "
                           f"({best['job']['source']}, {best['job']['script_type']}, seed {best['job']['seed']}) |")
    out["per_language"] = perlang
    # floor and type accuracy (items 8, 34)
    L += ["", "## Constant-answer floor and sign-type accuracy by script type (items 8, 34)", "",
          "Floor: token share of the corpus's most frequent unit value, the best a single constant answer can score under "
          "exact matching. Type: share of sign types given a correct value. Original rule, primary score; all seeds of each "
          "run. The split decides which half of a source is hidden, so floors differ between splits.", "",
          "| Split | Sampler | Tier | Script type | Corpora | Primary token | Floor | Corpora above their floor | Type |",
          "|---|---|---|---|---|---|---|---|---|"]
    fl = {}
    for part, tier in (("a", "none"), ("b", "candidates"), ("b", "related")):
        for gv in ("v1", "v2"):
            for s in SCRIPTS:
                cs = [r for r in parts[part] if r["generator_version"] == gv and r["truth"]["kind"] == "language"
                      and tier in r["CD"] and r["job"]["script_type"] == s]
                if not cs:
                    continue
                above = sum(score(r, tier, ORIG, "primary") > r["floor"] for r in cs)
                fl[f"{PART_LABEL[part]} {SAMPLER[gv]} {tier} {s}"] = [mean([score(r, tier, ORIG, 'primary') for r in cs]),
                                                                        mean([r['floor'] for r in cs]), above, len(cs)]
                L.append(f"| {PART_LABEL[part]} | {SAMPLER[gv]} | `{tier}` | {s} | {len(cs)} | "
                         f"{pct(mean([score(r, tier, ORIG, 'primary') for r in cs]))} | {pct(mean([r['floor'] for r in cs]))} | "
                         f"{above} of {len(cs)} | {pct(mean([r['CD'][tier][ORIG]['type_acc'] for r in cs]))} |")
    out["floor"] = fl
    # Indo-European pairs in `none` (item 33)
    if a:
        L += ["", "## `none` tier for hidden Latin and Sanskrit (item 33)", "",
              "Sampler A, original split, seeds 0-5 (4 script types x 6 seeds each). The `none` references are the other four "
              "languages, so hidden Latin has Sanskrit, and hidden Sanskrit has Latin, as a distant relative among them.", "",
              "| Hidden | Rule | Mean | Best corpus | References chosen |", "|---|---|---|---|---|"]
        for l in ("latin", "sanskrit"):
            cs = [r for r in a if r["job"]["source"] == l and "none" in r["CD"] and r["generator_version"] == "v1"]
            for rule in (ORIG, REV):
                refs = defaultdict(int)
                for r in cs:
                    refs[r["CD"]["none"][rule]["reference"]] += 1
                v = [r["CD"]["none"][rule]["token_acc"] for r in cs]
                L.append(f"| {l.capitalize()} | {RULE[rule]} | {pct(mean(v))} | {pct(max(v))} | "
                         + ", ".join(f"{k} {n}" for k, n in sorted(refs.items(), key=lambda kv: -kv[1])) + " |")
        L += ["", "Five best `none` corpora of each run and rule (hidden language not Old Tamil), with the reference chosen "
              "and the corpus's constant-answer floor:", "",
              "| Run | Rule | Hidden | Script type | Seed | Reference | Primary | Floor |", "|---|---|---|---|---|---|---|---|"]
        for gv in ("v1", "v2"):
            for lab, sd in SEEDS.items():
                cs = [r for r in cells(a, gv, sd, "none") if r["job"]["source"] != "tamil"]
                for rule in (ORIG, REV):
                    for r in sorted(cs, key=lambda r: -r["CD"]["none"][rule]["token_acc"])[:5]:
                        j = r["job"]
                        L.append(f"| {SAMPLER[gv]}, seeds {lab} | {RULE[rule]} | {j['source']} | {j['script_type']} | {j['seed']} | "
                                 f"{r['CD']['none'][rule]['reference']} | {pct(r['CD']['none'][rule]['token_acc'])} | {pct(r['floor'])} |")
    # decomposition (item 6)
    if b:
        L += ["", "## Choice of reference in `candidates`, corrected split (item 6)", "",
              "| Sampler | Seeds | Rule | Sister chosen | Primary, sister chosen | Primary, not chosen | Overall |",
              "|---|---|---|---|---|---|---|"]
        dec = {}
        for gv in ("v1", "v2"):
            for lab, sd in SEEDS.items():
                cs = cells(b, gv, sd, "candidates")
                for rule in (ORIG, REV):
                    ch = [r for r in cs if r["CD"]["candidates"][rule]["reference"] == f"{r['job']['source']}-sister"]
                    no = [r for r in cs if r not in ch]
                    f = lambda rr: [score(x, "candidates", rule, "primary") for x in rr]  # noqa: E731
                    L.append(f"| {SAMPLER[gv]} | {lab} | {RULE[rule]} | {len(ch)} of {len(cs)} | "
                             f"{pct(mean(f(ch))) if ch else '-'} | {pct(mean(f(no))) if no else '-'} | {pct(mean(f(cs)))} |")
                    dec[f"{SAMPLER[gv]} {lab} {rule}"] = [len(ch), len(cs), mean(f(ch)), mean(f(no))]
        out["decomposition"] = dec
        # Not declared in entry 15: added after reading the item-6 table, to show which corpora make up "sister chosen".
        L += ["", "### References chosen, by hidden language (not declared in entry 15; added after reading item 6)", "",
              "`candidates`, corrected split, seeds 0-5 (4 script types x 6 seeds = 24 corpora per row). Old Tamil corpora "
              "are new draws.", "",
              "| Sampler | Rule | Hidden | References chosen |", "|---|---|---|---|"]
        refs_by = {}
        for gv in ("v1", "v2"):
            for rule in (ORIG, REV):
                for l in LANGS:
                    cs = [r for r in b if r["generator_version"] == gv and r["job"]["source"] == l and "candidates" in r["CD"]]
                    refs = defaultdict(int)
                    for r in cs:
                        refs[r["CD"]["candidates"][rule]["reference"]] += 1
                    refs_by[f"{SAMPLER[gv]} {rule} {l}"] = dict(refs)
                    L.append(f"| {SAMPLER[gv]} | {RULE[rule]} | {'Old Tamil (new draws)' if l == 'tamil' else l.capitalize()} | "
                             + ", ".join(f"{k} {n}" for k, n in sorted(refs.items(), key=lambda kv: (-kv[1], kv[0])))
                             + f" (of {len(cs)}) |")
        out["references_by_language"] = refs_by
    (OUT / "p3.md").write_text("\n".join(L) + "\n")
    return out


def p4(recs):
    bc = lambda r: r["CD"][ORIG]["token_acc_before_cognate"] if r["CD"][ORIG].get("token_acc_before_cognate") is not None \
        else r["CD"][ORIG]["token_acc"]  # noqa: E731
    gap = max(abs(r["CD"][ORIG]["token_acc"] - bc(r)) for r in recs)
    L = ["# Entry 15, P4 (post hoc): a zero-distance sister as a positive control", "",
         "Sampler A, original split, seeds 0-2, Indus point. The only reference is the sister built from the other half of "
         "the same source with no sound change and no word replacement. Original rule, primary score (before the cognate "
         f"step; the largest difference from the score after it is {100 * gap:.2f} points). The original split lets "
         "identical clauses sit in both halves, so this control is generous. Old Tamil corpora are new draws.", "",
         "| Script type | Calibrated: mean | Calibrated: corpora >= 50% | No homophony, polyvalence or allographs: mean | "
         "Same: corpora >= 50% | Floor (calibrated) |", "|---|---|---|---|---|---|"]
    below = []
    for s in SCRIPTS:
        v = {var: [bc(r) for r in recs if r["script_type"] == s and r["variant"] == var] for var in ("calibrated", "plain")}
        fl = [r["floor"] for r in recs if r["script_type"] == s and r["variant"] == "calibrated"]
        if mean(v["plain"]) < 0.5:
            below.append(s)
        L.append(f"| {s} | {pct(mean(v['calibrated']))} | {sum(x >= 0.5 for x in v['calibrated'])} of {len(v['calibrated'])} | "
                 f"{pct(mean(v['plain']))} | {sum(x >= 0.5 for x in v['plain'])} of {len(v['plain'])} | {pct(mean(fl))} |")
    L += ["", "| Variant | " + " | ".join("Old Tamil (new draws)" if l == "tamil" else l.capitalize() for l in LANGS) + " |",
          "|---|" + "---|" * len(LANGS)]
    for var in ("calibrated", "plain"):
        L.append(f"| {var} | " + " | ".join(pct(mean([bc(r) for r in recs if r["source"] == l and r["variant"] == var]))
                                             for l in LANGS) + " |")
    L += ["", "**Declared reading** (mean primary recovery by script type, variant without homophony, polyvalence or "
          "allographs, below 50%): " + (", ".join(below) if below else "no script type") + "."]
    reach = {s: sum(bc(r) >= 0.5 for r in recs if r["script_type"] == s and r["variant"] == "plain") for s in below}
    if any(reach.values()):
        L += ["", "The reading is about the mean. Corpora of these types that still reach 50% in that variant: "
              + ", ".join(f"{s} {k} of 15" for s, k in reach.items()) + "."]
    # Not declared in entry 15: added after reading the declared table.
    L += ["", "## Not declared in entry 15 (added after reading the declared table)", "",
          "Original rule, primary, by script type: corpora above their own constant-answer floor (token share of the most "
          "frequent unit value), beside the revised rule and the frequency-rank baseline (means; one reference, so the two "
          "rules differ only in the pooled rare-unit state, not in selection).", "",
          "| Variant | Script type | Original rule | Above floor | Floor | Revised rule | Frequency-rank baseline |",
          "|---|---|---|---|---|---|---|"]
    rv = lambda r, m: r["CD"][m]["token_acc_before_cognate"] if r["CD"][m].get("token_acc_before_cognate") is not None \
        else r["CD"][m]["token_acc"]  # noqa: E731
    for var in ("calibrated", "plain"):
        for s in SCRIPTS:
            cs = [r for r in recs if r["script_type"] == s and r["variant"] == var]
            L.append(f"| {var} | {s} | {pct(mean([bc(r) for r in cs]))} | {sum(bc(r) > r['floor'] for r in cs)} of {len(cs)} | "
                     f"{pct(mean([r['floor'] for r in cs]))} | {pct(mean([rv(r, REV) for r in cs]))} | "
                     f"{pct(mean([rv(r, 'baseline_frequency_rank') for r in cs]))} |")
    L += ["", "Original rule, primary, by language and script type (mean of 3 seeds; floor in brackets):", "",
          "| Variant | Script type | " + " | ".join("Old Tamil (new draws)" if l == "tamil" else l.capitalize() for l in LANGS)
          + " |", "|---|---|" + "---|" * len(LANGS)]
    for var in ("calibrated", "plain"):
        for s in SCRIPTS:
            cell = lambda l: [r for r in recs if r["script_type"] == s and r["variant"] == var and r["source"] == l]  # noqa: E731
            L.append(f"| {var} | {s} | " + " | ".join(f"{pct(mean([bc(r) for r in cell(l)]))} [{pct(mean([r['floor'] for r in cell(l)]))}]"
                                                    for l in LANGS) + " |")
    (OUT / "p4.md").write_text("\n".join(L) + "\n")


A_B_CONTRAST = {"seeds 0-2": 12.9 - 2.4, "seeds 3-5": 9.4 - 2.7}   # draft Table 17, primary, points


def p5(recs):
    """Sampler B's box, read by the frozen ibdb.sensitivity.aggregate (the function behind Table 18), beside sampler A's
    archived aggregate of the same profile (reports/sensitivity/aggregate.json)."""
    from ibdb import sensitivity as S
    name = "sensitivity_sister_v2"
    orig = S.load_records
    S.load_records = lambda n="sensitivity": [dict(r) for r in recs]     # aggregate() marks status on its copies
    try:
        B = S.aggregate(name, before_cognate=True)
    finally:
        S.load_records = orig
    A = json.loads((ROOT / "reports/sensitivity/aggregate.json").read_text())
    assert A["profile"] == name and A["before_cognate"] is True
    ok = [r for r in recs if r["status"] == "ok" and S.valid(r)]
    a_combos = {tuple(c) for c in A["box_combos"]}
    b_combos = {tuple(c) for c in B["box_combos"]}
    box_cells = [(c["dup"], c["inventory"]) for c in A["panels"]["box"]]

    def rng_cells(cells, key):
        v = [c[key]["mean"] for c in cells if c.get("n") and key in c]
        return (min(v), max(v)) if v else (float("nan"), float("nan"))

    def on_combos(key, combos):
        t, m = key.split(":")
        v = []
        for d, i in box_cells:
            xs = [S._acc(r["CD"][t][m], True) for r in ok if (r["job"]["source"], r["job"]["script_type"]) in combos
                  and r["job"]["dup"] == d and r["job"]["inventory"] == i]
            v.append(mean(xs) if xs else float("nan"))
        return min(v), max(v)
    missing = sorted(c for c in a_combos if c not in b_combos)
    L = ["# Entry 15, P5 (post hoc): the plausible box with sampler B (corrected split)", "",
         f"{len(recs)} corpora (box only, amendment 2); status {B['status_counts']}; valid for the map (frozen "
         f"`sensitivity.valid`): {len(ok)}. Box panel (combinations valid in all {len(box_cells)} box cells): sampler B "
         f"{len(b_combos)}, sampler A {len(a_combos)}; A's combinations not in B's panel: "
         f"{', '.join('/'.join(c) for c in missing) or 'none'}. Primary score (before the cognate step).", "",
         "| Tier, rule | Quantity | Sampler A (archived) | Sampler B | Sampler B on A's combinations (where valid) |",
         "|---|---|---|---|---|"]
    res = {}
    for key, lab in (("candidates:" + ORIG, "`candidates`, original"), ("candidates:" + REV, "`candidates`, revised"),
                     ("none:" + ORIG, "`none`, original"), ("none:" + REV, "`none`, revised")):
        ra, rb = rng_cells(A["panels"]["box"], key), rng_cells(B["panels"]["box"], key)
        rc = on_combos(key, a_combos)
        sa, sb = A["box_spread"].get(key, {}), B["box_spread"].get(key, {})
        res[key] = {"A": ra, "B": rb, "B_on_A": rc}
        L.append(f"| {lab} | range of box-panel cell means | {pct(ra[0])}-{pct(ra[1])} ({100 * (ra[1] - ra[0]):.1f} points) | "
                 f"{pct(rb[0])}-{pct(rb[1])} ({100 * (rb[1] - rb[0]):.1f} points) | {pct(rc[0])}-{pct(rc[1])} "
                 f"({100 * (rc[1] - rc[0]):.1f} points) |")
        if sa and sb:
            ma, mb = max(r["spread"] for r in sa["rows"]), max(r["spread"] for r in sb["rows"])
            L.append(f"| {lab} | within one combination: median / largest spread; combinations >= 10 points | "
                     f"{100 * sa['median_spread']:.1f} / {100 * ma:.1f}; {round(sa['share_spread_ge_10pts'] * sa['n_combos'])} of {sa['n_combos']} | "
                     f"{100 * sb['median_spread']:.1f} / {100 * mb:.1f}; {round(sb['share_spread_ge_10pts'] * sb['n_combos'])} of {sb['n_combos']} | - |")
    sp = 100 * (res["candidates:" + ORIG]["B"][1] - res["candidates:" + ORIG]["B"][0])
    L += ["", "**Declared reading.** Sampler B's spread of box-panel cell means (`candidates`, original rule, primary): "
          f"{sp:.1f} points, against sampler A's {100 * (res['candidates:' + ORIG]['A'][1] - res['candidates:' + ORIG]['A'][0]):.1f}. "
          "The A-B contrast at the Indus point in the draft (Table 17, primary) is "
          + " and ".join(f"{v:.1f} points ({k})" for k, v in A_B_CONTRAST.items())
          + "; the declared threshold is the contrast, \"about 10 points\". B's spread "
          + ("exceeds 10 points: duplicate rate and inventory matter at least as much as the sampler for B, and the "
             "draft's statement must change." if sp > 10 else
             "does not exceed 10 points: the draft's statement stands for B.")
          + f" (Against the smaller contrast, {min(A_B_CONTRAST.values()):.1f} points, it "
          + ("also exceeds it" if sp > min(A_B_CONTRAST.values()) else "does not exceed it either") + "; information only.)"]
    # Not declared in entry 15: added after reading the declared table, to show where B's spread comes from.
    L += ["", "## Not declared in entry 15 (added after reading the declared table)", "",
          "Sampler B, box panel, `candidates`, primary score, each box cell: the mean, the share of corpora in which "
          "the rule picks the sister, and the mean when it does and when it does not.", "",
          "| Duplicate rate | Inventory | Corpora | Original rule: mean | Sister chosen | Mean, chosen | Mean, not chosen | "
          "Revised rule: mean | Sister chosen |", "|---|---|---|---|---|---|---|---|---|"]
    sis = lambda r, m: r["CD"]["candidates"][m]["reference"] == f"{r['job']['source']}-sister"  # noqa: E731
    acc = lambda r, m: S._acc(r["CD"]["candidates"][m], True)  # noqa: E731
    cm, cs = [], []
    for d, i in box_cells:
        rs = [r for r in ok if (r["job"]["source"], r["job"]["script_type"]) in b_combos
              and r["job"]["dup"] == d and r["job"]["inventory"] == i]
        ch, no = [acc(r, ORIG) for r in rs if sis(r, ORIG)], [acc(r, ORIG) for r in rs if not sis(r, ORIG)]
        cm.append(mean([acc(r, ORIG) for r in rs]))
        cs.append(mean([sis(r, ORIG) for r in rs]))
        L.append(f"| {d} | {i} | {len(rs)} | {pct(cm[-1])} | {cs[-1]:.2f} | {pct(mean(ch)) if ch else '-'} | "
                 f"{pct(mean(no)) if no else '-'} | {pct(mean([acc(r, REV) for r in rs]))} | "
                 f"{mean([sis(r, REV) for r in rs]):.2f} |")
    mx, my = mean(cm), mean(cs)
    cov = sum((a - mx) * (b - my) for a, b in zip(cm, cs))
    corr = cov / (sum((a - mx) ** 2 for a in cm) * sum((b - my) ** 2 for b in cs)) ** 0.5
    L += ["", f"Correlation across the box cells between the original rule's cell mean and its share choosing the sister: "
          f"{corr:.3f}."]
    (OUT / "p5.md").write_text("\n".join(L) + "\n")
    return res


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
