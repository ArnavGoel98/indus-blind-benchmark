"""Build reports/drafts/paper_DRAFT.html and .pdf with scripts/build_paper_pdf.py unchanged (it sits in the frozen
tree). This wrapper only (1) finds this machine's Chromium and (2) adds print rules so that captions, figures and
table rows are not split across pages. Needs python-markdown (3.7 reproduces the earlier HTML byte for byte).
Usage (repository root): python reports/drafts/build_paper.py
"""
import glob
import sys

sys.path.insert(0, "scripts")
import build_paper_pdf as b  # noqa: E402

found = sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux*/chrome"))
if found:
    b.CHROME = found[-1]
b.CSS += """
p:has(+ table) { break-after: avoid-page; page-break-after: avoid; }
p:has(> em:only-child) { break-inside: avoid; page-break-inside: avoid; }
p:has(> img) { break-after: avoid-page; page-break-after: avoid; }
tr { break-inside: avoid; page-break-inside: avoid; }
h1, h2, h3 { break-after: avoid-page; page-break-after: avoid; }
"""
b.main()
