"""
Build standalone, GitHub-Pages-ready interactive HTML e-book for
《拆开大语言模型：从 Llama 2 7B 到前沿部署的轻量指南》.

Output:
  c:/Users/qiuyanlong/Desktop/llm/docs/index.html   (works via file:// double-click AND GitHub Pages!)
  c:/Users/qiuyanlong/Desktop/llm/docs/assets/...   (cropped reference screenshots)
"""
import re
import shutil
import sys
from pathlib import Path

BOOK_DIR = Path(__file__).resolve().parent
ROOT_DIR = BOOK_DIR.parent
DOCS_DIR = ROOT_DIR / "docs"
DOCS_ASSETS = DOCS_DIR / "assets" / "cropped"

sys.path.insert(0, str(BOOK_DIR))
import diagrams  # noqa: E402

CHAPTER_ORDER = [
    "frontmatter.html",
    "ch01.html",
    "ch02.html",
    "ch03.html",
    "ch04.html",
    "ch05.html",
    "ch06.html",
    "ch07.html",
    "ch08.html",
    "appendix.html",
]

SVG_PATTERN = re.compile(r"\{\{SVG:([a-zA-Z0-9_]+)\}\}")

WEB_JS = r"""
(function() {
  // 1. Theme switcher (light -> sepia -> dark)
  const themes = ['light', 'sepia', 'dark'];
  const themeLabels = { light: '☀️ 纸白', sepia: '📜 护眼', dark: '🌙 夜间' };
  const themeBtn = document.getElementById('themeBtn');
  let curTheme = localStorage.getItem('llm_book_theme') || 'light';
  function applyTheme(t) {
    curTheme = t;
    document.documentElement.setAttribute('data-theme', t === 'light' ? '' : t);
    themeBtn.textContent = themeLabels[t];
    localStorage.setItem('llm_book_theme', t);
  }
  applyTheme(curTheme);
  themeBtn.addEventListener('click', () => {
    const next = themes[(themes.indexOf(curTheme) + 1) % themes.length];
    applyTheme(next);
  });

  // 2. Font size controls
  let fontSize = parseInt(localStorage.getItem('llm_book_fs') || '16', 10);
  function applyFont(sz) {
    fontSize = Math.min(20, Math.max(13, sz));
    document.documentElement.style.setProperty('--base-font', fontSize + 'px');
    localStorage.setItem('llm_book_fs', String(fontSize));
  }
  applyFont(fontSize);
  document.getElementById('fontDec').addEventListener('click', () => applyFont(fontSize - 1));
  document.getElementById('fontInc').addEventListener('click', () => applyFont(fontSize + 1));

  // 3. Mobile sidebar toggle
  const sidebar = document.getElementById('sidebar');
  const menuBtn = document.getElementById('menuBtn');
  menuBtn.addEventListener('click', () => sidebar.classList.toggle('open'));
  document.querySelectorAll('.nav-link').forEach(a => {
    a.addEventListener('click', () => sidebar.classList.remove('open'));
  });

  // 4. Make front-matter TOC rows clickable
  const tocIds = ['ch01','ch02','ch03','ch04','ch05','ch06','ch07','ch08','appendix-a','appendix-b'];
  document.querySelectorAll('.front-section .toc-item').forEach((item, idx) => {
    if (tocIds[idx]) {
      item.addEventListener('click', () => {
        const el = document.getElementById(tocIds[idx]);
        if (el) el.scrollIntoView({ behavior: 'smooth' });
      });
    }
  });

  // 5. Scrollspy & reading progress bar
  const progressBar = document.getElementById('progressBar');
  const sections = Array.from(document.querySelectorAll('section[id]'));
  const navLinks = Array.from(document.querySelectorAll('.nav-link'));
  function onScroll() {
    const scrollTop = window.scrollY;
    const docHeight = document.documentElement.scrollHeight - window.innerHeight;
    progressBar.style.width = (docHeight > 0 ? Math.min(100, (scrollTop / docHeight) * 100) : 0) + '%';

    let currentId = sections[0] ? sections[0].id : '';
    for (const sec of sections) {
      if (sec.getBoundingClientRect().top <= 130) currentId = sec.id;
    }
    navLinks.forEach(a => {
      a.classList.toggle('active', a.getAttribute('href') === '#' + currentId);
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  // 6. Instant full-text search across sections
  const searchInput = document.getElementById('searchInput');
  const searchClear = document.getElementById('searchClear');
  const searchResults = document.getElementById('searchResults');
  const searchableBlocks = Array.from(document.querySelectorAll('section[id] h1, section[id] h2, section[id] p, section[id] li, section[id] td'));

  function doSearch() {
    const q = searchInput.value.trim();
    searchClear.style.display = q ? 'block' : 'none';
    if (!q) {
      searchResults.style.display = 'none';
      searchResults.innerHTML = '';
      return;
    }
    const lower = q.toLowerCase();
    const hits = [];
    for (const el of searchableBlocks) {
      const txt = el.textContent.trim();
      const idx = txt.toLowerCase().indexOf(lower);
      if (idx !== -1) {
        const sec = el.closest('section[id]');
        const secTitle = sec.querySelector('h1') ? sec.querySelector('h1').textContent.slice(0, 18) : sec.id;
        const start = Math.max(0, idx - 18);
        const snippet = txt.slice(start, start + 60).replace(/</g, '&lt;');
        hits.push({ el, secTitle, snippet, q });
        if (hits.length >= 12) break;
      }
    }
    searchResults.style.display = 'block';
    if (!hits.length) {
      searchResults.innerHTML = '<div>未找到包含 “' + q.replace(/</g, '&lt;') + '” 的内容</div>';
      return;
    }
    searchResults.innerHTML = '<div>找到 ' + hits.length + ' 处匹配（点击跳转）：</div>';
    hits.forEach(h => {
      const a = document.createElement('a');
      a.className = 'search-hit';
      a.href = '#';
      const re = new RegExp('(' + h.q.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + ')', 'ig');
      a.innerHTML = '<strong>' + h.secTitle + '</strong><br>' + h.snippet.replace(re, '<mark>$1</mark>') + '…';
      a.addEventListener('click', (e) => {
        e.preventDefault();
        h.el.scrollIntoView({ behavior: 'smooth', block: 'center' });
        sidebar.classList.remove('open');
      });
      searchResults.appendChild(a);
    });
  }
  searchInput.addEventListener('input', doSearch);
  searchClear.addEventListener('click', () => { searchInput.value = ''; doSearch(); });
  document.addEventListener('keydown', (e) => {
    if (e.key === '/' && document.activeElement !== searchInput && document.activeElement.tagName !== 'TEXTAREA' && document.activeElement.tagName !== 'INPUT') {
      e.preventDefault();
      searchInput.focus();
    }
  });

  // 7. Click-to-zoom lightbox for figures & screenshots
  const lightbox = document.getElementById('lightbox');
  const lightboxBody = document.getElementById('lightboxBody');
  document.querySelectorAll('.figure, .shot-card img').forEach(el => {
    el.addEventListener('click', () => {
      lightboxBody.innerHTML = '';
      if (el.tagName === 'IMG') {
        const img = document.createElement('img');
        img.src = el.src;
        img.alt = el.alt;
        lightboxBody.appendChild(img);
      } else {
        const svg = el.querySelector('svg');
        if (svg) lightboxBody.appendChild(svg.cloneNode(true));
      }
      lightbox.classList.add('open');
    });
  });
  lightbox.addEventListener('click', (e) => {
    if (e.target === lightbox) lightbox.classList.remove('open');
  });

  // 8. Interactive 7-Day Checklist + Desk Notes persistence
  const savedChecks = JSON.parse(localStorage.getItem('llm_book_checks') || '{}');
  document.querySelectorAll('.checklist li').forEach((li, i) => {
    const cb = document.createElement('input');
    cb.type = 'checkbox';
    cb.checked = !!savedChecks[i];
    if (cb.checked) li.classList.add('done-item');
    const span = document.createElement('span');
    span.innerHTML = li.innerHTML;
    li.innerHTML = '';
    li.appendChild(cb);
    li.appendChild(span);
    cb.addEventListener('change', () => {
      savedChecks[i] = cb.checked;
      li.classList.toggle('done-item', cb.checked);
      localStorage.setItem('llm_book_checks', JSON.stringify(savedChecks));
    });
  });

  const notesBox = document.querySelector('.notes-box');
  if (notesBox) {
    const ta = document.createElement('textarea');
    ta.className = 'desk-textarea';
    ta.placeholder = '在这里记录你的每日学习笔记、本地实测速度或黄金自测题（自动保存在当前浏览器）...';
    ta.value = localStorage.getItem('llm_book_notes') || '';
    ta.addEventListener('input', () => localStorage.setItem('llm_book_notes', ta.value));
    notesBox.appendChild(ta);
  }

  // 9. Quick LLM VRAM & Decode Speed Calculator Modal
  const calcModal = document.getElementById('calcModal');
  document.getElementById('calcBtn').addEventListener('click', () => calcModal.classList.add('open'));
  document.getElementById('calcClose').addEventListener('click', () => calcModal.classList.remove('open'));
  calcModal.addEventListener('click', (e) => { if (e.target === calcModal) calcModal.classList.remove('open'); });

  function updateCalc() {
    const paramsB = parseFloat(document.getElementById('cParams').value) || 7;
    const activeB = parseFloat(document.getElementById('cActive').value) || paramsB;
    const bytesPerParam = parseFloat(document.getElementById('cQuant').value) || 0.5;
    const bw = parseFloat(document.getElementById('cBw').value) || 153;
    const ctxK = parseFloat(document.getElementById('cCtx').value) || 16;
    const gqaRatio = parseFloat(document.getElementById('cGqa').value) || 0.25;

    const weightGB = paramsB * bytesPerParam;
    const activeGB = Math.min(activeB, paramsB) * bytesPerParam;
    // Heuristic: layers ~ 32 for 7B scaled smoothly, hidden ~ 4096 scaled; approx 0.5MB/tok at 7B MHA FP16
    const kvPerTokMB = 0.5 * Math.pow(paramsB / 7, 0.55) * gqaRatio;
    const kvGB = (kvPerTokMB * ctxK * 1024) / 1024;
    const totalGB = weightGB + kvGB + 1.5;
    const maxTps = bw / Math.max(0.5, activeGB + kvGB * 0.25);

    document.getElementById('calcOut').innerHTML =
      '<div>📦 权重静态体积：<strong>' + weightGB.toFixed(1) + ' GB</strong>（激活搬运约 ' + activeGB.toFixed(1) + ' GB）</div>' +
      '<div>🧠 单并发 KV Cache（' + ctxK + 'K）：<strong>' + kvGB.toFixed(2) + ' GB</strong></div>' +
      '<div>🛡️ 建议可用显存/统一内存：<strong>≥ ' + totalGB.toFixed(1) + ' GB</strong></div>' +
      '<div>⚡ 理论最高吐字速度：<strong>~' + maxTps.toFixed(1) + ' tokens/s</strong>（实测约 65%–85%）</div>';
  }
  ['cParams','cActive','cQuant','cBw','cCtx','cGqa'].forEach(id => {
    document.getElementById(id).addEventListener('input', updateCalc);
  });
  updateCalc();
})();
"""


def render_svgs(html: str) -> str:
    def _replace(match: re.Match) -> str:
        fn_name = match.group(1)
        fn = getattr(diagrams, fn_name, None)
        if fn is None:
            raise ValueError(f"Unknown SVG diagram placeholder: {fn_name}")
        return fn()
    return SVG_PATTERN.sub(_replace, html)


def build_web() -> Path:
    DOCS_ASSETS.mkdir(parents=True, exist_ok=True)
    # Copy cropped images into docs/assets/cropped/ so docs/ is 100% self-contained for GitHub Pages
    src_assets = BOOK_DIR / "assets" / "cropped"
    for png in src_assets.glob("*.png"):
        shutil.copy2(png, DOCS_ASSETS / png.name)

    css_text = (BOOK_DIR / "styles" / "web.css").read_text(encoding="utf-8")

    parts = []
    for fname in CHAPTER_ORDER:
        raw = (BOOK_DIR / "chapters" / fname).read_text(encoding="utf-8")
        # Add id to frontmatter sections for scrollspy
        if fname == "frontmatter.html":
            raw = raw.replace('<section class="cover-page">', '<section class="cover-page" id="cover">', 1)
            raw = raw.replace('<section class="front-section">', '<section class="front-section" id="preface">', 1)
        # Update relative asset path from ../assets/cropped/ -> assets/cropped/
        raw = raw.replace("../assets/cropped/", "assets/cropped/")
        parts.append(render_svgs(raw))

    body_html = "\n".join(parts)

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>拆开大语言模型：从 Llama 2 7B 到前沿部署的轻量指南</title>
  <meta name="description" content="一本轻量的、由浅入深的 LLM 学习书籍：从 Llama 2 7B 权重拆解到架构、训练、评测、量化部署与 Agent/MCP 前瞻趋势。">
  <style>
{css_text}
.companion-pill {{
  display: inline-flex;
  align-items: center;
  gap: 5px;
  text-decoration: none;
  font-size: 12.5px;
  font-weight: 700;
  color: var(--teal);
  background: var(--teal-tint);
  border: 1px solid var(--teal);
  border-radius: 6px;
  padding: 5px 10px;
  transition: opacity 0.15s ease;
}}
.companion-pill:hover {{ opacity: 0.85; }}
.nav-companion {{
  display: flex;
  align-items: center;
  gap: 8px;
  margin: 12px 10px 6px 10px;
  padding: 9px 11px;
  border-radius: 8px;
  text-decoration: none;
  font-family: var(--font-sans);
  font-size: 12.5px;
  font-weight: 700;
  color: var(--teal);
  background: var(--teal-tint);
  border: 1px solid var(--border);
}}
.nav-companion:hover {{ border-color: var(--teal); }}
  </style>
</head>
<body>
  <div class="progress-bar" id="progressBar"></div>

  <header class="topbar">
    <div class="topbar-left">
      <button class="menu-btn" id="menuBtn" aria-label="目录">☰</button>
      <a class="brand" href="#cover">
        <span>📘 拆开大语言模型</span>
        <span class="brand-badge">互动电子书 · GitHub Pages</span>
      </a>
    </div>
    <div class="topbar-controls">
      <a class="companion-pill" href="transformer.html" title="打开《图解 Transformer：从数学地基到全流程原理》">⚡ 图解 Transformer</a>
      <a class="companion-pill" href="hardware.html" title="打开硬件识卡与避坑指南姊妹篇">🖥️ 硬件识卡指南</a>
      <button class="ctrl-btn" id="calcBtn" title="显存与吐字速度速算器">🧮 显存速算</button>
      <button class="ctrl-btn" id="fontDec" title="缩小字号">A-</button>
      <button class="ctrl-btn" id="fontInc" title="放大字号">A+</button>
      <button class="ctrl-btn" id="themeBtn" title="切换主题">☀️ 纸白</button>
      <button class="ctrl-btn primary" onclick="window.print()" title="打印或另存 PDF">🖨️ 打印</button>
    </div>
  </header>

  <aside class="sidebar" id="sidebar">
    <div class="search-wrap">
      <input type="text" class="search-input" id="searchInput" placeholder="搜索术语或内容（按 / 聚焦）...">
      <button class="search-clear" id="searchClear" aria-label="清空">×</button>
    </div>
    <div class="search-results" id="searchResults"></div>

    <a class="nav-companion" href="transformer.html">⚡ 姊妹篇：图解 Transformer 原理 →</a>
    <a class="nav-companion" href="hardware.html">🖥️ 姊妹篇：AI 硬件识卡与避坑指南 →</a>

    <a class="nav-link active" href="#cover"><span class="nav-num">封面</span><span>全书总览</span></a>
    <a class="nav-link" href="#preface"><span class="nav-num">导读</span><span>阅读指南与目录</span></a>

    <div class="nav-part">Part I · 拆开黑盒</div>
    <a class="nav-link" href="#ch01"><span class="nav-num">01</span><span>程序还是文件？7B 拆解</span></a>
    <a class="nav-link" href="#ch02"><span class="nav-num">02</span><span>67 亿参数与 Dense/MoE</span></a>
    <a class="nav-link" href="#ch03"><span class="nav-num">03</span><span>推理五步、QKVO 与 KV Cache</span></a>

    <div class="nav-part">Part II · 训练与评测</div>
    <a class="nav-link" href="#ch04"><span class="nav-num">04</span><span>预训练、后训练与 LoRA</span></a>
    <a class="nav-link" href="#ch05"><span class="nav-num">05</span><span>主流模型全景与 config.json</span></a>
    <a class="nav-link" href="#ch06"><span class="nav-num">06</span><span>科学评测、榜单防坑与自测</span></a>

    <div class="nav-part">Part III · 部署与前瞻</div>
    <a class="nav-link" href="#ch07"><span class="nav-num">07</span><span>量化、带宽、引擎与 FDE</span></a>
    <a class="nav-link" href="#ch08"><span class="nav-num">08</span><span>RAG、Agent、MCP 与趋势</span></a>

    <div class="nav-part">案头附录</div>
    <a class="nav-link" href="#appendix-a"><span class="nav-num">附A</span><span>核心公式与十条铁律</span></a>
    <a class="nav-link" href="#appendix-b"><span class="nav-num">附B</span><span>37 个双语术语 &amp; 7天打卡</span></a>
  </aside>

  <main class="main-wrap">
    <article class="book-container">
{body_html}
    </article>
  </main>

  <!-- Image & SVG Zoom Lightbox -->
  <div class="modal-backdrop" id="lightbox">
    <div class="lightbox-content" id="lightboxBody"></div>
  </div>

  <!-- Interactive VRAM & Decode Speed Calculator -->
  <div class="modal-backdrop" id="calcModal">
    <div class="calc-modal">
      <div class="calc-header">
        <h3>🧮 LLM 显存占用 &amp; 吐字速度速算器</h3>
        <button class="calc-close" id="calcClose" aria-label="关闭">×</button>
      </div>
      <div class="calc-grid">
        <div class="calc-field">
          <label>总参数量 Total Params (B)</label>
          <input type="number" id="cParams" value="8" min="1" max="1000" step="1">
        </div>
        <div class="calc-field">
          <label>激活参数 Active Params (MoE 填小值)</label>
          <input type="number" id="cActive" value="8" min="1" max="1000" step="1">
        </div>
        <div class="calc-field">
          <label>权重精度 / 量化格式</label>
          <select id="cQuant">
            <option value="2">BF16 / FP16 (2 B/param)</option>
            <option value="1">FP8 / INT8 / Q8 (1 B/param)</option>
            <option value="0.55" selected>INT4 / Q4_K_M (~0.55 B/param)</option>
            <option value="0.4">Q3 极限量化 (~0.4 B/param)</option>
          </select>
        </div>
        <div class="calc-field">
          <label>硬件内存/显存带宽 (GB/s)</label>
          <input type="number" id="cBw" value="153" min="20" max="8000" step="10">
        </div>
        <div class="calc-field">
          <label>上下文长度 Context (K tokens)</label>
          <input type="number" id="cCtx" value="16" min="2" max="512" step="2">
        </div>
        <div class="calc-field">
          <label>注意力 KV 压缩比例</label>
          <select id="cGqa">
            <option value="1">MHA (1×，如 Llama 2)</option>
            <option value="0.25" selected>GQA 32:8 (1/4×，现代主流)</option>
            <option value="0.125">GQA 1/8× 或 GQA + KV FP8</option>
            <option value="0.06">DeepSeek MLA (~1/16×)</option>
          </select>
        </div>
      </div>
      <div class="calc-output" id="calcOut"></div>
    </div>
  </div>

  <script>
{WEB_JS}
  </script>
</body>
</html>
"""

    out_html = DOCS_DIR / "index.html"
    out_html.write_text(full_html, encoding="utf-8")
    # Also create .nojekyll so GitHub Pages serves docs/ cleanly without Jekyll processing
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    print(f"[OK] Built GitHub Pages E-Book: {out_html} ({len(full_html):,} chars)")
    print(f"     Copied {len(list(DOCS_ASSETS.glob('*.png')))} cropped assets to {DOCS_ASSETS}")
    return out_html


if __name__ == "__main__":
    build_web()
