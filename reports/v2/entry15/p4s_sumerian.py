"""Entry 15, amendment 3 (P4-S, post hoc, owner-approved): why Sumerian fails with a zero-distance sister.

No solver is run. For P4's corpora (sampler A, original split, Indus point, seeds 0-2, five languages by four
script types) and their zero-distance sisters, rebuilt with the frozen code:
(a) identity: share of the sister's unit tokens equal to the same clauses' tokens without the sister step;
(b) coverage: share of hidden-corpus tokens whose true unit occurs among the sister's units (and among the
    units of the same clauses without the sister step);
(c) Jensen-Shannon divergence (bits) between the hidden corpus's unit distribution and the sister's;
(d) from the P4 records: primary score beside the score after the cognate step (original rule).
The P4 variants differ only in signs, not in unit values, so one corpus per cell is built (calibrated settings).
"""

from __future__ import annotations

import json
import math
import os
import sys
from collections import Counter
from pathlib import Path

os.environ["IBDB_SISTER_VERSION"] = "v1"          # P4 used the original split
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import entry15  # noqa: E402

LANGS, SCRIPTS, ROOT = entry15.LANGS, entry15.SCRIPTS, entry15.ROOT
ORIG = "knight2006_em_original"


def js_bits(p: Counter, q: Counter) -> float:
    sp, sq = sum(p.values()), sum(q.values())
    out = 0.0
    for k in set(p) | set(q):
        a, b = p.get(k, 0) / sp, q.get(k, 0) / sq
        m = (a + b) / 2
        if a:
            out += 0.5 * a * math.log2(a / m)
        if b:
            out += 0.5 * b * math.log2(b / m)
    return out


def cell(src: str, st: str, seed: int) -> dict:
    from ibdb.generator.build import make_corpus
    from ibdb.generator.calibrate import load_knobs
    from ibdb.knowledge import build_reference
    knobs, spec = load_knobs("full", src, st, "v1")
    _, key, _ = make_corpus(src, spec, 2906, 4.6, seed, knobs, generator_version="v1")
    hidden = [v for t in key.token_values for v in t]
    assert all(isinstance(v, str) for v in hidden), "unit values are expected to be strings"
    sis = build_reference(src, st, True, seed, spec.logogram_vocab, 0.0, 0.0)
    raw = build_reference(src, st, False, seed, spec.logogram_vocab, 0.0, 0.0)
    s_tok = [u for t in sis.texts for u in t]
    r_tok = [u for t in raw.texts for u in t]
    assert len(s_tok) == len(r_tok), "zero-distance sister and raw clauses must align token by token"
    ident = sum(a == b for a, b in zip(s_tok, r_tok)) / len(s_tok)
    changed = Counter((b, a) for a, b in zip(s_tok, r_tok) if a != b)
    s_set, r_set = set(s_tok), set(r_tok)
    return {"source": src, "script_type": st, "seed": seed, "identity": ident,
            "coverage_sister": sum(v in s_set for v in hidden) / len(hidden),
            "coverage_raw": sum(v in r_set for v in hidden) / len(hidden),
            "js_bits": js_bits(Counter(hidden), Counter(s_tok)),
            "hidden_tokens": len(hidden), "sister_tokens": len(s_tok),
            "top_changes": [[f"{b} -> {a}", n] for (b, a), n in changed.most_common(5)]}


def main() -> None:
    head = entry15.guard()
    rows = [cell(s, st, sd) for s in LANGS for st in SCRIPTS for sd in range(3)]
    p4 = [json.loads(x) for x in (entry15.OUT / "p4.jsonl").read_text().splitlines()]
    mean = lambda v: sum(v) / len(v)  # noqa: E731

    def agg(src, st, k):
        return mean([r[k] for r in rows if r["source"] == src and r["script_type"] == st])

    def p4score(src, st, after):
        rs = [r for r in p4 if r["source"] == src and r["script_type"] == st and r["variant"] == "plain"]
        x = [r["CD"][ORIG]["token_acc"] if after else (r["CD"][ORIG]["token_acc_before_cognate"]
             if r["CD"][ORIG].get("token_acc_before_cognate") is not None else r["CD"][ORIG]["token_acc"]) for r in rs]
        return mean(x)

    L = ["# Entry 15, P4-S (post hoc, amendment 3): Sumerian and the zero-distance sister", "",
         f"Frozen code at {head[:7]}; sampler A, original split, Indus point, seeds 0-2 (means of 3 corpora per cell). "
         "No solver run. Old Tamil from today's text.", "",
         "| Script type | Language | (a) Identity | (b) Coverage, sister | (b) Coverage, without sister step | "
         "(c) JS divergence (bits) | (d) P4 plain, primary | (d) P4 plain, after cognate step |",
         "|---|---|---|---|---|---|---|---|"]
    for st in SCRIPTS:
        for s in LANGS:
            L.append(f"| {st} | {'Old Tamil' if s == 'tamil' else s.capitalize()} | {agg(s, st, 'identity'):.3f} | "
                     f"{agg(s, st, 'coverage_sister'):.3f} | {agg(s, st, 'coverage_raw'):.3f} | {agg(s, st, 'js_bits'):.3f} | "
                     f"{100 * p4score(s, st, False):.1f}% | {100 * p4score(s, st, True):.1f}% |")
    L += ["", "Most frequent unit changes made by the sister step at zero distance (seed 0):", ""]
    for r in rows:
        if r["seed"] == 0 and r["top_changes"]:
            L.append(f"- {r['source']}, {r['script_type']}: " + "; ".join(f"`{c}` x{n}" for c, n in r["top_changes"]))
    # declared reading
    # Declared: "(a) or (b) is below 0.9 for Sumerian while at least 0.99 for every other language", read per quantity.
    others = [s for s in LANGS if s != "sumerian"]
    qs = ("identity", "coverage_sister")
    a_b = [st for st in SCRIPTS if any(agg("sumerian", st, q) < 0.9 and all(agg(s, st, q) >= 0.99 for s in others)
                                       for q in qs)]
    near1 = all(agg("sumerian", st, q) >= 0.99 for st in SCRIPTS for q in qs)
    c_max = all(agg("sumerian", st, "js_bits") == max(agg(s, st, "js_bits") for s in LANGS) for st in SCRIPTS)
    if len(a_b) == len(SCRIPTS):
        reading = ("(a) or (b) is below 0.9 for Sumerian and at least 0.99 for every other language in every script "
                   "type: the sister step changes Sumerian's transcription even at zero distance, which explains the failure.")
    elif a_b:
        reading = (f"(a) or (b) is below 0.9 for Sumerian and at least 0.99 for every other language in {', '.join(a_b)} "
                   "only; in those script types the sister step changes Sumerian's transcription even at zero distance.")
    elif near1 and c_max:
        reading = "(a) and (b) are near 1 for Sumerian and (c) is largest for Sumerian in every script type: its halves differ in content."
    else:
        reading = "Neither declared pattern holds: this check does not establish the cause."
    L += ["", f"**Declared reading.** {reading}"]
    # Observations outside the declared reading (computed, labelled so).
    chg = [f"{'Old Tamil' if s == 'tamil' else s.capitalize()} {st} ({agg(s, st, 'identity'):.3f})"
           for st in SCRIPTS for s in LANGS if agg(s, st, "identity") < 0.99]
    rank = {st: 1 + sorted([agg(s, st, "js_bits") for s in LANGS], reverse=True).index(agg("sumerian", st, "js_bits"))
            for st in SCRIPTS}
    L += ["", "**Outside the declared reading.** Cells where the sister step changes units at zero distance (identity "
          "below 0.99): " + (", ".join(chg) if chg else "none") + ". The same step runs for every sister, with or "
          "without sound change. Rank of Sumerian's divergence among the five languages (1 = largest): "
          + ", ".join(f"{st} {k}" for st, k in rank.items()) + "."]
    (HERE / "p4s_sumerian.md").write_text("\n".join(L) + "\n")
    (HERE / "p4s_sumerian.json").write_text(json.dumps(rows, indent=1))
    print("\n".join(L))


if __name__ == "__main__":
    main()
