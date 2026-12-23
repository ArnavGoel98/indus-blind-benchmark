"""Build the paper PDF with the frozen scripts/build_paper_pdf.py, adding one CSS rule at build time
(keep a table caption on the page of its table). Usage (repository root): CHROME=/path/to/chrome python reports/v2/repro/build_paper.py
"""
import sys
sys.path.insert(0, "scripts")
import build_paper_pdf as b
import os
b.CHROME = os.environ.get("CHROME", b.CHROME)
# keep a table caption on the same page as its table (build-time CSS only; the frozen script is unchanged)
b.CSS += "\np:has(+ table) { break-after: avoid-page; page-break-after: avoid; }\n"
b.main()
