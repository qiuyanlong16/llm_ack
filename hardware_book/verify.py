"""
Deterministic QA verification script for 《AI 部署硬件识卡与避坑指南》.
Checks:
1. Standalone PDF page count, per-page density (flags orphan pages < 120 chars), and embedded image count.
2. Bidirectional HTML links between docs/index.html and docs/hardware.html.
3. Zero leftover {{SVG:...}} placeholders and all required image assets present.
"""
import pathlib
import re
import sys
import fitz

ROOT = pathlib.Path(__file__).resolve().parent.parent
PDF = ROOT / "AI部署硬件识卡与避坑指南.pdf"

errors = []

if not PDF.exists():
    errors.append(f"Missing PDF: {PDF}")
else:
    doc = fitz.open(str(PDF))
    print(f"PDF: {PDF.name} | Pages: {len(doc)} | Size: {PDF.stat().st_size / 1024:.1f} KB")
    for i, page in enumerate(doc, 1):
        txt = page.get_text("text").strip()
        imgs = page.get_images()
        first_line = txt.splitlines()[0][:48] if txt else "(empty)"
        flag = " [WARN: sparse]" if len(txt) < 120 and len(imgs) == 0 else ""
        print(f"  P{i:02d}: {len(txt):4d} chars | {len(imgs)} imgs | {first_line}{flag}")
        if len(txt) == 0 and len(imgs) == 0:
            errors.append(f"Blank page P{i:02d}")
    doc.close()

for rel, link in [
    ("docs/hardware.html", 'href="index.html"'),
    ("docs/index.html", 'href="hardware.html"'),
]:
    p = ROOT / rel
    if not p.exists():
        errors.append(f"Missing HTML: {p}")
        continue
    html = p.read_text(encoding="utf-8")
    leftover = re.findall(r"\{\{SVG:[^}]+\}\}", html)
    has_link = link in html
    print(f"{rel}: {len(html):,} chars | link({link})={has_link} | leftover_svg={leftover}")
    if not has_link:
        errors.append(f"{rel} missing link {link}")
    if leftover:
        errors.append(f"{rel} has unrendered SVG placeholders: {leftover}")

img_path = ROOT / "docs" / "assets" / "hardware" / "fig_p100_build.png"
print(f"Web asset fig_p100_build.png: exists={img_path.exists()} ({img_path.stat().st_size if img_path.exists() else 0} bytes)")
if not img_path.exists():
    errors.append("Missing docs/assets/hardware/fig_p100_build.png")

if errors:
    print("\n[FAIL] Verification errors:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print("\n[PASS] All PDF & Web e-book checks passed.")
