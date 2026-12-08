#!/usr/bin/env bash
# Complete v2 build pipeline — Week 3 Day 5
#
# Full chain: metrics → figures → templates → PDFs → pytest verification
#
# Usage: bash scripts/build_all.sh [--skip-tests]

set -euo pipefail

cd "$(dirname "$0")/.."

echo "=== Step 1/5: Regenerate metrics (v2.0 + v2.2) ==="
python3 src/export_metrics.py
python3 src/calibration_v3.py

echo ""
echo "=== Step 2/5: Regenerate figures (v2.0 + v2.2) ==="
python3 src/plots_v2.py
python3 src/plots_v3.py

echo ""
echo "=== Step 3/5: Render templates (if any) ==="
python3 src/render_docs.py

echo ""
echo "=== Step 4/5: Compile PDFs ==="
cd paper
for md in exec-brief.md week2-build.md week4-build.md roke-manuscript.md roke-manuscript-v2.2.md mihai-proof-audit-packet.md ssrn-v2-cover.md ssrn-v2.2-cover.md ssrn-upload-guide-en.md; do
    if [[ -f "$md" ]]; then
        pdf="${md%.md}.pdf"
        echo "  Compiling $md → $pdf"
        # No `|| true` masking — Pandoc failures propagate under `set -euo pipefail`
        if [[ "$md" == "manual-studenti-cengage.md" ]]; then
            pandoc "$md" -o "$pdf" --pdf-engine=xelatex -V lang=ro \
                --include-in-header=cengage-preamble.tex
        else
            pandoc "$md" -o "$pdf" --pdf-engine=xelatex
        fi
    fi
done
# Merge SSRN v2.0 package (cover + manuscript) if both PDFs exist
if command -v pdfunite >/dev/null 2>&1 && [[ -f ssrn-v2-cover.pdf && -f roke-manuscript.pdf ]]; then
    rm -f ssrn-v2.pdf
    pdfunite ssrn-v2-cover.pdf roke-manuscript.pdf ssrn-v2.pdf
    echo "  Merged ssrn-v2.pdf (cover + manuscript)"
fi
# Merge SSRN v2.2 package (cover + v2.2 manuscript) if both PDFs exist
if command -v pdfunite >/dev/null 2>&1 && [[ -f ssrn-v2.2-cover.pdf && -f roke-manuscript-v2.2.pdf ]]; then
    rm -f ssrn-v2.2.pdf
    pdfunite ssrn-v2.2-cover.pdf roke-manuscript-v2.2.pdf ssrn-v2.2.pdf
    echo "  Merged ssrn-v2.2.pdf (cover + v2.2 manuscript)"
fi
cd ..

# PyMuPDF QA gate: 0 broken glyphs + page count check
python3 << 'PYEOF'
import fitz
import sys
from pathlib import Path
root = Path(__file__).resolve().parents[0] / "paper" if __name__ == "__main__" else Path("paper")
# Resolve relative to script dir
paper_dir = Path("paper")
failed = []
for pdf_name, max_pages in [("exec-brief.pdf", 8), ("week2-build.pdf", 20),
                             ("week4-build.pdf", 20), ("roke-manuscript.pdf", 30),
                             ("roke-manuscript-v2.2.pdf", 40),
                             ("mihai-proof-audit-packet.pdf", 6),
                             ("ssrn-v2-cover.pdf", 4),
                             ("ssrn-v2.pdf", 28),
                             ("ssrn-v2.2-cover.pdf", 4),
                             ("ssrn-v2.2.pdf", 40),
                             ("ssrn-upload-guide-en.pdf", 6)]:
    pdf_path = paper_dir / pdf_name
    if not pdf_path.exists():
        continue
    doc = fitz.open(str(pdf_path))
    total_uffff = sum(page.get_text().count(chr(0xFFFD)) + page.get_text().count(chr(0xFFFF))
                      for page in doc)
    pages = len(doc)
    doc.close()
    print(f"  {pdf_name}: {pages} pages, {total_uffff} broken glyphs")
    if total_uffff > 0:
        failed.append(f"{pdf_name}: {total_uffff} broken glyphs")
    if pages > max_pages:
        failed.append(f"{pdf_name}: {pages} pages (max {max_pages})")
if failed:
    for f in failed:
        print(f"  FAIL: {f}", file=sys.stderr)
    sys.exit(1)
print("  All PDFs pass QA gate.")
PYEOF

if [[ "${1:-}" != "--skip-tests" ]]; then
    echo ""
    echo "=== Step 5/5: Run pytest suite ==="
    python3 -m pytest tests/ --cache-clear -q
fi

echo ""
echo "=== Build complete ==="
ls -la paper/*.pdf 2>/dev/null | head -5
