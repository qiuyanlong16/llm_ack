"""
Build standalone print-ready A4 PDF for 《AI 部署硬件识卡与避坑指南》.
Reuses book/styles/print.css (with book-specific @page running headers) + inline SVGs -> Chrome headless PDF.
Output: c:/Users/qiuyanlong/Desktop/llm/AI部署硬件识卡与避坑指南.pdf
"""
import os
import re
import sys
import subprocess
from pathlib import Path

HW_DIR = Path(__file__).resolve().parent
ROOT_DIR = HW_DIR.parent
DIST_DIR = HW_DIR / "dist"
DIST_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(HW_DIR))
import diagrams  # noqa: E402

CHAPTER_ORDER = [
    "frontmatter.html",
    "ch01.html",
    "ch02.html",
    "ch03.html",
    "ch04.html",
    "ch05.html",
    "appendix.html",
]

SVG_PATTERN = re.compile(r"\{\{SVG:([a-zA-Z0-9_]+)\}\}")

PAGE_HEADER_OVERRIDES = """
/* Hardware Handbook running header overrides */
@page {
  @top-left { content: "AI 部署硬件识卡与避坑指南 · 专治硬件脸盲"; }
  @top-right { content: "模型部署硬件速查手册"; }
  @bottom-left { content: "AI 部署硬件识卡与避坑指南 · AI Hardware Guide"; }
}
@page front {
  @bottom-left { content: "AI 部署硬件识卡与避坑指南 · 导读与目录"; }
}
@page ch01 { @top-right { content: "第 1 章 · AI 主机如何协同干活"; } }
@page ch02 { @top-right { content: "第 2 章 · 显卡识卡大全：N/A/I 与苹果"; } }
@page ch03 { @top-right { content: "第 3 章 · CPU 与整机配件避坑"; } }
@page ch04 { @top-right { content: "第 4 章 · 5 步纸面验机与 P100 真单拆解"; } }
@page ch05 { @top-right { content: "第 5 章 · Windows vs Linux 部署差异"; } }
@page hwapp { @top-right { content: "附录 · 识卡一页速查卡与验机清单"; } }
#appendix { page: hwapp; }
"""


def render_svgs(html: str) -> str:
    def _replace(match: re.Match) -> str:
        fn_name = match.group(1)
        fn = getattr(diagrams, fn_name, None)
        if fn is None:
            raise ValueError(f"Unknown SVG diagram placeholder: {fn_name}")
        return fn()
    return SVG_PATTERN.sub(_replace, html)


def build_html() -> Path:
    base_css = (ROOT_DIR / "book" / "styles" / "print.css").read_text(encoding="utf-8")
    css_text = base_css + "\n" + PAGE_HEADER_OVERRIDES

    parts = []
    for fname in CHAPTER_ORDER:
        raw = (HW_DIR / "chapters" / fname).read_text(encoding="utf-8")
        parts.append(render_svgs(raw))

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>AI 部署硬件识卡与避坑指南</title>
  <style>
{css_text}
  </style>
</head>
<body>
{"".join(parts)}
</body>
</html>
"""
    out_html = DIST_DIR / "hardware_print.html"
    out_html.write_text(full_html, encoding="utf-8")
    print(f"[OK] Assembled HTML: {out_html} ({len(full_html):,} chars)")
    return out_html


def find_browser() -> str:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
    ]
    for path in candidates:
        if os.path.exists(path):
            return path
    raise FileNotFoundError("Neither Chrome nor Edge found.")


def compile_pdf(html_path: Path, pdf_path: Path) -> None:
    browser = find_browser()
    file_url = html_path.resolve().as_uri()
    cmd = [
        browser,
        "--headless=new",
        "--disable-gpu",
        "--no-sandbox",
        "--allow-file-access-from-files",
        "--no-pdf-header-footer",
        f"--print-to-pdf={pdf_path}",
        file_url,
    ]
    print(f"[RUN] Compiling PDF via {os.path.basename(browser)}...")
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    if res.returncode != 0 or not pdf_path.exists():
        print("STDERR:", res.stderr)
        raise RuntimeError(f"PDF compilation failed (rc={res.returncode})")

    import fitz
    doc = fitz.open(str(pdf_path))
    print(f"[OK] Generated PDF: {pdf_path}")
    print(f"     Pages: {len(doc)} | Size: {pdf_path.stat().st_size / 1024:.1f} KB")
    doc.close()


if __name__ == "__main__":
    html_file = build_html()
    pdf_out = ROOT_DIR / "AI部署硬件识卡与避坑指南.pdf"
    compile_pdf(html_file, pdf_out)
