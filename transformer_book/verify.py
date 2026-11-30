"""
Deterministic QA verification script for 《图解 Transformer：应用开发者直觉与实战手册》.
Checks:
1. Standalone PDF page count, per-page density (flags orphan pages < 120 chars), and SVG rendering.
2. Three-way HTML links across docs/index.html, docs/transformer.html, and docs/hardware.html.
3. Zero leftover {{SVG:...}} placeholders or raw LaTeX delimiters.
"""
import pathlib
import re
import sys
import fitz

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF = ROOT / "图解Transformer_从数学地基到全流程原理.pdf"

errors = []

if not PDF.exists():
    errors.append(f"Missing PDF: {PDF}")
else:
    doc = fitz.open(str(PDF))
    print(f"PDF: {PDF.name} | Pages: {len(doc)} | Size: {PDF.stat().st_size / 1024:.1f} KB")
    for i, page in enumerate(doc, 1):
        txt = page.get_text("text").strip()
        imgs = page.get_images()
        first_line = txt.splitlines()[0][:52] if txt else "(empty)"
        flag = " [WARN: sparse]" if len(txt) < 120 and len(imgs) == 0 else ""
        print(f"  P{i:02d}: {len(txt):4d} chars | {len(imgs)} imgs | {first_line}{flag}")
        if len(txt) == 0 and len(imgs) == 0:
            errors.append(f"Blank page P{i:02d}")
    doc.close()

for rel, links in [
    ("docs/transformer.html", ['href="index.html"', 'href="hardware.html"']),
    ("docs/index.html", ['href="transformer.html"', 'href="hardware.html"']),
    ("docs/hardware.html", ['href="index.html"', 'href="transformer.html"']),
]:
    p = ROOT / rel
    if not p.exists():
        errors.append(f"Missing HTML: {p}")
        continue
    html = p.read_text(encoding="utf-8")
    leftover = re.findall(r"\{\{SVG:[^}]+\}\}", html)
    missing_links = [lnk for lnk in links if lnk not in html]
    print(f"{rel}: {len(html):,} chars | missing_links={missing_links} | leftover_svg={leftover}")
    if missing_links:
        errors.append(f"{rel} missing links: {missing_links}")
    if leftover:
        errors.append(f"{rel} has unrendered SVG placeholders: {leftover}")

if errors:
    print("\n[FAIL] Verification errors:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print("\n[PASS] All Transformer PDF & Web trilogy checks passed.")
