"""Build reports/drafts/paper_DRAFT.html and .pdf with the settings of scripts/build_paper_pdf.py, which stays
unchanged (it sits in the frozen tree). This wrapper (1) finds this machine's Chromium, (2) adds print rules so
that captions, figures, table rows and headings are not split from their content, and (3) uses the paper's own
title (its first heading) as the document title instead of the script's fixed "IBDB draft". Otherwise it does
exactly what the script's main() does. Needs python-markdown (3.7).
Usage (repository root): python reports/drafts/build_paper.py
"""
import glob
import html
import re
import subprocess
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


def main():
    text = b.SRC.read_text(encoding="utf-8")
    text = re.sub(r"(?ms)^\[(Reviewer|Stop)[^\]]*\]\s*$\n?", "", text)
    title = re.search(r"^# (.+)$", text, flags=re.M).group(1).strip()
    body = b.markdown.markdown(text, extensions=["tables", "sane_lists"])
    b.HTML.write_text(f"<!doctype html><html><head><meta charset='utf-8'><title>{html.escape(title)}</title>"
                      f"<style>{b.CSS}</style></head><body>{body}</body></html>", encoding="utf-8")
    subprocess.run([b.CHROME, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={b.PDF.resolve()}", b.HTML.resolve().as_uri()], check=True,
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print(b.PDF)


main()
