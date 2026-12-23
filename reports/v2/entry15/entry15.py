"""Pre-registration entry 15 (POST HOC): analyses answering the referee-style review of the paper draft.

Code is frozen-v2.1; this driver only chooses corpora and settings (docs/v2_preregistration.md, entry 15).
Each part writes runs/results/v2_e15/<part>.jsonl and is resumable. The sister split is read from the
environment by the generator and cached per process, so each split runs in its own process pool, with
IBDB_SISTER_VERSION set before the workers start.

Usage (repository root):
  python reports/v2/entry15/entry15.py p3a | p3b | p4 | p5 [--workers 4]
  python reports/v2/entry15/entry15.py check     # exactness against reports/rao_kn/records.jsonl
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import traceback
from collections import Counter
from concurrent.futures import ProcessPoolExecutor, as_completed
from multiprocessing import get_context
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / "runs" / "results" / "v2_e15"
LANGS = ["sanskrit", "tamil", "sumerian", "latin", "finnish"]
SCRIPTS = ["logographic", "syllabic", "logosyllabic", "alphabetic"]
CONTROLS = ["heraldry", "admin_tags", "emblem_markov", "adversarial", "rao_type1", "rao_type2", "kamon"]
SPLIT = {"p3a": "v1", "p3b": "v2", "p4": "v1", "p5": "v2"}


def guard() -> str:
    sys.path.insert(0, str(ROOT / "scripts" / "v2"))
    import final_v2  # noqa: PLC0415
    return final_v2.check_final()


def floor_of(key) -> float:
    c = Counter(v for vals in key.token_values for v in vals)
    n = sum(c.values())
    return c.most_common(1)[0][1] / n if n else 0.0


def job_run(a):
    """One run_job (P3), with the corpus's constant-answer floor added from its answer key."""
    from ibdb.evaluate import Job, run_job
    from ibdb.generator.build import make_corpus
    from ibdb.generator.calibrate import load_knobs
    part, gv, src, st, seed, tiers = a
    rec = run_job(Job("size", src, st, seed, 2906, 4.6, tiers=tuple(tiers)), 3, 60, gv)
    if st != "emblem":
        knobs, spec = load_knobs("full", src, st, gv)
        _, key, _ = make_corpus(src, spec, 2906, 4.6, seed, knobs, generator_version=gv)
        rec["floor"] = floor_of(key)
    rec["part"], rec["generator_version"] = part, gv
    return rec


def p4_run(a):
    """Zero-distance sister, `related` tier; variant 'plain' removes homophony, polyvalence and allographs."""
    from dataclasses import replace
    from ibdb.evaluate import D_METHODS, token_acc_before_cognate
    from ibdb.generator.build import make_corpus
    from ibdb.generator.calibrate import load_knobs
    from ibdb.knowledge import knowledge_for
    from ibdb.methods.decipher import KnightEM
    from ibdb.scoring import score_sign_values
    variant, src, st, seed = a
    knobs, spec = load_knobs("full", src, st, "v1")
    if variant == "plain":
        spec = replace(spec, homophony_rate=0.0, polyvalence_rate=0.0, allograph_rate=0.0)
        knobs = replace(knobs, allograph_rate=0.0, allograph_extra_mean=1.0)
    corpus, key, _ = make_corpus(src, spec, 2906, 4.6, seed, knobs, generator_version="v1")
    logical = [t.tolist() for t in corpus.logical()]
    kn = knowledge_for(src, st, "related", seed, logogram_vocab=spec.logogram_vocab,
                       sound_change_rate=0.0, lexical_replacement=0.0)
    rec = {"part": "p4", "variant": variant, "source": src, "script_type": st, "seed": seed,
           "inventory": len({int(s) for t in logical for s in t}), "floor": floor_of(key), "CD": {}}
    for M in D_METHODS:
        m = M(restarts=3, iterations=60) if issubclass(M, KnightEM) else M()
        p = m.analyze(corpus, kn)
        rec["CD"][m.name] = {"reference": p.extra.get("reference"), **score_sign_values(p.sign_values, key, logical),
                             "token_acc_before_cognate": token_acc_before_cognate(p, kn, key, logical)}
    return rec


def p5_init():
    """Bind sampler B's settings in the sensitivity module (entry 15, P5); nothing else changes."""
    import functools
    from ibdb import sensitivity as S
    from ibdb.generator import build, calibrate
    S.make_corpus = functools.partial(build.make_corpus, generator_version="v2")
    S.load_knobs = lambda regime, src, st: calibrate.load_knobs(regime, src, st, "v2")


def p5_run(a):
    p5_init()
    from ibdb.sensitivity import SensJob, run_sens_job
    rec = run_sens_job(SensJob(*a))
    rec["part"], rec["generator_version"] = "p5", "v2"
    return rec


def jobs_for(part: str) -> list:
    if part == "p3a":
        js = [("p3a", "v1", s, st, sd, ("related", "candidates", "none")) for sd in range(6) for s in LANGS for st in SCRIPTS]
        js += [("p3a", "v1", c, "emblem", sd, ()) for sd in range(3) for c in CONTROLS]
        js += [("p3a", "v2", s, st, sd, ("related", "candidates", "none")) for sd in range(3) for s in LANGS for st in SCRIPTS]
        return js
    if part == "p3b":
        return [("p3b", gv, s, st, sd, ("related", "candidates")) for gv in ("v1", "v2") for sd in range(6)
                for s in LANGS for st in SCRIPTS]
    if part == "p4":
        return [(v, s, st, sd) for v in ("calibrated", "plain") for sd in range(3) for s in LANGS for st in SCRIPTS]
    if part == "p5":
        from ibdb import config
        prof = config.experiment()["profiles"]["sensitivity_sister_v2"]
        js = [(s, st, sd, float(d), int(inv), 2906, 4.6, ("candidates", "none")) for sd in prof["seeds"]
              for s in prof["languages"] for st in prof["script_types"] for d in prof["dup_grid"]
              for inv in prof["inventory_grid"]]
        (d0, d1), (i0, i1) = prof["plausible_box"]["dup"], prof["plausible_box"]["inventory"]
        in_box = lambda j: d0 <= j[3] <= d1 and i0 <= j[4] <= i1  # noqa: E731
        return [j for j in js if in_box(j)]   # amendment 2: the plausible box only (the reading uses only the box)
    raise SystemExit(f"unknown part {part}")


def ident(part: str, a) -> str:
    return json.dumps([part, *[x if not isinstance(x, tuple) else list(x) for x in a]])


def run(part: str, workers: int) -> None:
    head = guard()
    os.environ["IBDB_SISTER_VERSION"] = SPLIT[part]        # inherited by the spawned workers
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"{part}.jsonl"
    done = set()
    if path.exists():
        done = {r["_id"] for r in map(json.loads, path.read_text().splitlines()) if "error" not in r}
    fn = {"p3a": job_run, "p3b": job_run, "p4": p4_run, "p5": p5_run}[part]
    todo = [a for a in jobs_for(part) if ident(part, a) not in done]
    print(f"[entry15] {part}: HEAD {head[:7]}, split {SPLIT[part]}, {len(todo)} to do", flush=True)
    t0 = time.time()
    with ProcessPoolExecutor(workers, mp_context=get_context("spawn")) as ex:
        futs = {ex.submit(fn, a): a for a in todo}
        for i, f in enumerate(as_completed(futs), 1):
            a = futs[f]
            try:
                r = f.result()
            except Exception:  # noqa: BLE001 - recorded, not hidden
                r = {"error": traceback.format_exc()}
            r["_id"], r["commit"] = ident(part, a), head
            with open(path, "a", encoding="utf-8") as fh:
                fh.write(json.dumps(r, default=float) + "\n")
            if i % 20 == 0 or i == len(todo):
                print(f"[entry15] {part} {i}/{len(todo)} {time.time() - t0:.0f}s", flush=True)


def check() -> None:
    """P3a's frozen plug-in ratio against the archived per-corpus values (non-Tamil languages, controls)."""
    arch = {}
    for r in map(json.loads, (ROOT / "reports" / "rao_kn" / "records.jsonl").read_text().splitlines()):
        if r["regime"] == "full" and r["profile"] in ("full", "replication"):
            arch[(r["source"], r["script_type"], r["seed"])] = r["plugin_ratio_top100"]
    new = [r for r in map(json.loads, (OUT / "p3a.jsonl").read_text().splitlines())
           if "error" not in r and r["generator_version"] == "v1"]
    rows = {"same": [], "differ": [], "tamil": [], "missing": []}
    for r in new:
        j = r["job"]
        k = (j["source"], j["script_type"], j["seed"])
        v = r["A"]["rao2009_entropy"]["score"]
        if k not in arch:
            rows["missing"].append(k)
        elif j["source"] == "tamil":
            rows["tamil"].append((k, arch[k] == v))
        else:
            rows["same" if arch[k] == v else "differ"].append((k, arch[k], v))
    print(f"same {len(rows['same'])}; differ {len(rows['differ'])}; Old Tamil (new draws) {len(rows['tamil'])}, "
          f"of which identical {sum(x[1] for x in rows['tamil'])}; not archived {len(rows['missing'])}")
    for d in rows["differ"]:
        print("  differs:", d)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("part", choices=["p3a", "p3b", "p4", "p5", "check"])
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    check() if a.part == "check" else run(a.part, a.workers)


if __name__ == "__main__":
    main()
