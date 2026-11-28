"""Entry 15, P1 (POST HOC): Rao et al.'s estimator after deduplication at their corpus size, and by script type.

Main-run Indus-point corpora (sampler A, original split, regime `full`, seeds 0-2) and Sproat's systems.
First every regenerated corpus's relative conditional entropy at Indus size (all signs) is compared with
reports/rao_kn/records.jsonl; non-Tamil language corpora and built controls must match exactly (the
adversarial control and Old Tamil are new draws). Then each corpus is deduplicated (repeated texts dropped)
and 1,548 distinct texts are drawn three times (sample seeds 0-2); systems with fewer distinct texts are
scored whole. Writes reports/v2/entry15/p1_rao.{json,md}.
Usage (repository root): python reports/v2/entry15/p1_rao.py
"""
from __future__ import annotations

import json
import os
import statistics as st
from pathlib import Path

os.environ["IBDB_SISTER_VERSION"] = "v1"          # the main run's split
import numpy as np  # noqa: E402

from ibdb.data import sproat  # noqa: E402
from ibdb.generator.build import make_corpus  # noqa: E402
from ibdb.generator.calibrate import load_knobs  # noqa: E402
from ibdb.rao_kn import conditional_entropy_kn  # noqa: E402

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
N_RAO = 1548
LANGS = ["sanskrit", "tamil", "sumerian", "latin", "finnish"]
SCRIPTS = ["logographic", "syllabic", "logosyllabic", "alphabetic"]
STRUCT = ["heraldry", "admin_tags", "emblem_markov"]
BASE = ["rao_type1", "rao_type2", "adversarial"]


def dedup(texts):
    seen, out = set(), []
    for t in texts:
        k = tuple(t)
        if k not in seen:
            seen.add(k)
            out.append(list(t))
    return out


def at_rao_size(texts):
    d = dedup(texts)
    if len(d) <= N_RAO:
        return [conditional_entropy_kn(d)["relative"]], len(d)
    vals = []
    for s in range(3):
        idx = np.random.default_rng(s).choice(len(d), N_RAO, replace=False)
        vals.append(conditional_entropy_kn([d[i] for i in sorted(idx)])["relative"])
    return vals, len(d)


def corpus(src, stype, seed):
    knobs, spec = load_knobs("full", src, stype, "v1")
    c, _, _ = make_corpus(src, spec, 2906, 4.6, seed, knobs, generator_version="v1")
    return [t.tolist() for t in c.logical()]


def main() -> None:
    arch = {(r["source"], r["script_type"], r["seed"]): r["rel_all"]
            for r in map(json.loads, (ROOT / "reports" / "rao_kn" / "records.jsonl").read_text().splitlines())
            if r["profile"] == "full" and r["regime"] == "full"}
    rows = []
    for src, stype in [(s, t) for s in LANGS for t in SCRIPTS] + [(c, "emblem") for c in STRUCT + BASE]:
        for seed in range(3):
            texts = corpus(src, stype, seed)
            full = conditional_entropy_kn(texts)["relative"]
            vals, nd = at_rao_size(texts)
            a = arch.get((src, stype, seed))
            rows.append({"source": src, "script_type": stype, "seed": seed, "kind": "language" if src in LANGS else
                         ("structured" if src in STRUCT else "baseline"), "rel_indus": full, "archived": a,
                         "exact": a == full, "distinct_texts": nd, "rel_rao_size": vals})
    for s in sproat.SYSTEMS:
        texts = sproat.load_texts(s)
        vals, nd = at_rao_size(texts)
        rows.append({"source": s, "script_type": "attested", "seed": None, "kind": "attested",
                     "disputed": s in sproat.DISPUTED, "rel_indus": conditional_entropy_kn(texts)["relative"],
                     "distinct_texts": nd, "rel_rao_size": vals})
    (OUT / "p1_rao.json").write_text(json.dumps(rows, indent=1))
    report(rows)


def rng(v):
    v = sorted(v)
    return {"min": v[0], "max": v[-1], "p10": float(np.percentile(v, 10)), "p90": float(np.percentile(v, 90))}


def report(rows) -> None:
    for scope in ("all", "no_tamil", "archived"):
        report_scope(rows, scope)


def report_scope(rows, scope) -> None:
    """Old Tamil changed upstream: ranges with today's Old Tamil ("all"), without Old Tamil ("no_tamil"), and,
    at Indus size only, with the archived values of the original Old Tamil corpora ("archived")."""
    lang = [r for r in rows if r["kind"] == "language" and (scope != "no_tamil" or r["source"] != "tamil")]
    if scope == "archived":
        rows = [dict(r, rel_indus=r["archived"]) if r["kind"] != "attested" else r for r in rows]
        lang = [r for r in rows if r["kind"] == "language"]
    chk = [r for r in rows if r["kind"] != "attested" and r["source"] not in ("tamil", "adversarial")]
    title = {"all": "language corpora with today's Old Tamil", "no_tamil": "language corpora without Old Tamil",
             "archived": "language corpora with the archived original Old Tamil (Indus size only)"}[scope]
    L = [f"# Entry 15, P1 (post hoc): Rao et al.'s estimator; ranges from {title}", "",
         f"**Exactness.** Regenerated Indus-size values equal to the archive: {sum(r['exact'] for r in chk)} of {len(chk)} "
         "(non-Tamil language corpora and built controls except the adversarial one). Old Tamil and the adversarial control "
         "are new draws.", ""]
    def pos(x, R):
        return "inside" if R["min"] <= x <= R["max"] else ("below" if x < R["min"] else "above")
    def band(x, R):
        return "inside" if R["p10"] <= x <= R["p90"] else "outside"
    sizes = (("Indus size (2,906 texts, duplicates kept)", "rel_indus"), ("Rao et al.'s size (1,548 distinct texts)", "rel_rao_size"))
    for label, key in (sizes[:1] if scope == "archived" else sizes):
        val = (lambda r: st.fmean(r[key])) if key == "rel_rao_size" else (lambda r: r[key])
        R = rng([val(r) for r in lang])
        L += [f"## {label}", "", f"Language corpora ({len(lang)}): min {R['min']:.2f}, 10th pct {R['p10']:.2f}, 90th pct {R['p90']:.2f}, "
              f"max {R['max']:.2f}.", "", "| System | Value | All languages: range / 10-90 band | Script types whose range contains it |",
              "|---|---|---|---|"]
        by = {s: rng([val(r) for r in lang if r["script_type"] == s]) for s in SCRIPTS}
        others = {}
        for r in rows:
            if r["kind"] in ("structured", "baseline", "attested"):
                others.setdefault(r["source"], []).append(val(r))
        for s, vs in others.items():
            x = st.fmean(vs)
            inside = [t for t in SCRIPTS if by[t]["min"] <= x <= by[t]["max"]]
            L.append(f"| {s} | {x:.2f} | {pos(x, R)} / {band(x, R)} | {', '.join(inside) or 'none'} |")
        L += ["", "By script type (languages): " + "; ".join(f"{t} {by[t]['min']:.2f}-{by[t]['max']:.2f}" for t in SCRIPTS) + ".", ""]
    att = [r for r in rows if r["kind"] == "attested"]
    L += ["Distinct texts: " + ", ".join(f"{r['source']} {r['distinct_texts']}" for r in att) +
          f". Systems with fewer than {N_RAO:,} distinct texts are scored whole at Rao et al.'s size.", ""]
    (OUT / f"p1_rao_{scope}.md").write_text("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    import sys
    if "--report-only" in sys.argv:
        report(json.loads((OUT / "p1_rao.json").read_text()))
    else:
        main()
