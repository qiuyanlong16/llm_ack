"""
Build standalone print-ready A4 PDF for 《图解 Transformer：应用开发者直觉与实战手册》.
Reuses book/styles/print.css (with book-specific @page running headers) + inline SVGs -> Chrome headless PDF.
Output: c:/Users/qiuyanlong/Desktop/llm/Transformer开发者直觉与实战手册_从数学补习到HF微调.pdf
"""
import os
import re
import sys
import subprocess
from pathlib import Path

TF_DIR = Path(__file__).resolve().parent
ROOT_DIR = TF_DIR.parent
DIST_DIR = TF_DIR / "dist"
DIST_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(TF_DIR))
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
/* Transformer Visual Guide running header overrides */
@page {
  @top-left { content: "图解 Transformer · 从数学地基到全流程原理"; }
  @top-right { content: "零代码直觉与全流程认知手册"; }
  @bottom-left { content: "图解 Transformer · Visualizing the Transformer"; }
}
@page front {
  @bottom-left { content: "图解 Transformer · 导读与全书目录"; }
}
@page ch01 { @top-right { content: "第 1 章 · 极简数学补习课（6 块最小拼图）"; } }
@page ch02 { @top-right { content: "第 2 章 · 原论文 Figure 1 双塔全景图"; } }
@page ch03 { @top-right { content: "第 3 章 · 注意力与多头注意力（论文 Figure 2）"; } }
@page ch04 { @top-right { content: "第 4 章 · 四大护航零件：位置、Add&Norm 与 FFN"; } }
@page ch05 { @top-right { content: "第 5 章 · 10 站传送全流程与 30 秒闭眼复盘"; } }
@page tfapp { @top-right { content: "附录 · 概念一页速查表与权威引用链接"; } }
#appendix { page: tfapp; }
#ch02 .figure svg { width: 84%; margin: 0 auto; }
#ch02 p, #ch02 ul { margin-bottom: 1.5mm; }
#ch04 .chapter-header { margin-bottom: 2.2mm; padding-bottom: 1.5mm; }
#ch04 .figure svg { width: 68%; margin: 0 auto; }
#ch04 .figure { margin: 1.2mm 0 1.6mm 0; padding: 1.2mm 2mm; }
#ch04 h2 { margin: 2.0mm 0 1.0mm 0; }
#ch04 p, #ch04 ul, #ch04 ol { margin-bottom: 1.0mm; line-height: 1.52; }
#ch04 li { margin-bottom: 0.35mm; }
#ch04 .two-col { margin: 1.2mm 0; }
#ch04 .mini-card { padding: 1.8mm 2.4mm; font-size: 8.0pt; line-height: 1.4; }
#ch04 .chapter-summary { margin-top: 1.8mm; padding: 1.8mm 2.8mm; }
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
        raw = (TF_DIR / "chapters" / fname).read_text(encoding="utf-8")
        parts.append(render_svgs(raw))

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <title>图解 Transformer：应用开发者直觉与实战手册</title>
  <style>
{css_text}
  </style>
</head>
<body>
{"".join(parts)}
</body>
</html>
"""
    out_html = DIST_DIR / "transformer_print.html"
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
    pdf_out = ROOT_DIR / "图解Transformer_从数学地基到全流程原理.pdf"
    compile_pdf(html_file, pdf_out)
