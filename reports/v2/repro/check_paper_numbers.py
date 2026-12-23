"""Provenance check for the paper draft: every decimal number in reports/drafts/paper_DRAFT.md must appear in a
generated report.

Sources: every .md, .json, .txt and .csv file under reports/ except reports/drafts/. A fraction in a source (0.405)
also matches its percentage (40.5, 40.50). Skipped: headings, the reference list, code spans, dates, page ranges,
DOIs, arXiv ids, URLs, section, table and tag numbers. A match shows the number exists in some report, not that it
is the right one; unmatched numbers are printed for a human to resolve. Exit status 1 if any remain.
Known, accepted: "Rig Veda 1.1-1.100" (a verse range, not a result).
Usage (repository root): python reports/v2/repro/check_paper_numbers.py
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DRAFT = ROOT / "reports" / "drafts" / "paper_DRAFT.md"
NUM = r"(?<![\d.\w])\d+\.\d+(?![\d.])"
ACCEPTED = {"1.100"}
SKIP = (r"`[^`]*`|\d{4}-\d{2}-\d{2}|pp?\. [\d\-–, ]+|doi:\S+|arXiv:\S+|https?://\S+|Sections? \d+\.\d+(-\d+\.\d+)?"
        r"|Table \d+|frozen-v\d\.\d|v\d\.\d")


def main() -> int:
    srcs = [p for p in (ROOT / "reports").rglob("*") if p.suffix in (".md", ".json", ".txt", ".csv")
            and "drafts" not in p.relative_to(ROOT).parts]
    have = set(re.findall(r"(?<![\d.])\d+\.\d+(?![\d.])", "\n".join(p.read_text(errors="ignore") for p in srcs)))
    for x in list(have):
        v = float(x)
        if v <= 1:
            have.update(f"{100 * v:.{d}f}" for d in (1, 2))
    missing = []
    for i, line in enumerate(DRAFT.read_text(encoding="utf-8").splitlines(), 1):
        if line.startswith("## References"):
            break
        if line.startswith("#"):
            continue
        for n in re.findall(NUM, re.sub(SKIP, " ", line)):
            if n not in have and n not in ACCEPTED:
                missing.append((i, n, line.strip()[:100]))
    for i, n, ctx in missing:
        print(f"line {i}: {n} not found in any report | {ctx}")
    print(f"{len(srcs)} source files; {len(missing)} unmatched number(s)")
    return 1 if missing else 0


if __name__ == "__main__":
    sys.exit(main())
