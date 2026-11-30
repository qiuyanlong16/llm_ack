"""
Build standalone, GitHub-Pages-ready interactive HTML e-book for
《图解 Transformer：应用开发者直觉与实战手册》.

Output:
  c:/Users/qiuyanlong/Desktop/llm/docs/transformer.html
"""
import re
import sys
from pathlib import Path

TF_DIR = Path(__file__).resolve().parent
ROOT_DIR = TF_DIR.parent
DOCS_DIR = ROOT_DIR / "docs"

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

EXTRA_CSS = """
.companion-pill {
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
}
.companion-pill:hover { opacity: 0.85; }
.nav-companion {
  display: flex;
  align-items: center;
  gap: 8px;
  margin: 8px 10px 4px 10px;
  padding: 8px 10px;
  border-radius: 8px;
  text-decoration: none;
  font-family: var(--font-sans);
  font-size: 12px;
  font-weight: 700;
  color: var(--navy);
  background: var(--navy-tint);
  border: 1px solid var(--border);
}
.nav-companion:hover { border-color: var(--navy); }
"""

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
  const tocIds = ['ch01','ch02','ch03','ch04','ch05','appendix'];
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

  // 6. Instant full-text search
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

  // 7. Click-to-zoom lightbox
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

  // 8. Interactive Checklist + Desk Notes persistence
  const savedChecks = JSON.parse(localStorage.getItem('tf_book_checks') || '{}');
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
      localStorage.setItem('tf_book_checks', JSON.stringify(savedChecks));
    });
  });

  const notesBox = document.querySelector('.notes-box');
  if (notesBox) {
    const ta = document.createElement('textarea');
    ta.className = 'desk-textarea';
    ta.placeholder = '在这里记录你的数学直觉笔记、Hugging Face pipeline 实验或 LoRA 调参记录（自动保存在当前浏览器）...';
    ta.value = localStorage.getItem('tf_book_notes') || '';
    ta.addEventListener('input', () => localStorage.setItem('tf_book_notes', ta.value));
    notesBox.appendChild(ta);
  }

  // 9. Interactive Attention & Softmax Scaling Simulator
  const calcModal = document.getElementById('calcModal');
  document.getElementById('calcBtn').addEventListener('click', () => calcModal.classList.add('open'));
  document.getElementById('calcClose').addEventListener('click', () => calcModal.classList.remove('open'));
  calcModal.addEventListener('click', (e) => { if (e.target === calcModal) calcModal.classList.remove('open'); });

  function updateAttnSim() {
    const s1 = parseFloat(document.getElementById('simS1').value) || 68;
    const s2 = parseFloat(document.getElementById('simS2').value) || 41;
    const s3 = parseFloat(document.getElementById('simS3').value) || 3.2;
    const dk = parseFloat(document.getElementById('simDk').value) || 64;
    const scale = Math.sqrt(dk);

    const a1 = s1 / scale, a2 = s2 / scale, a3 = s3 / scale;
    const maxA = Math.max(a1, a2, a3);
    const e1 = Math.exp(a1 - maxA), e2 = Math.exp(a2 - maxA), e3 = Math.exp(a3 - maxA);
    const sumE = e1 + e2 + e3;
    const p1 = (e1 / sumE) * 100, p2 = (e2 / sumE) * 100, p3 = (e3 / sumE) * 100;

    let warn = dk === 1
      ? '<span style="color:#DC2626;font-weight:700;">⚠️ 未除以 √d_k（缩放因子=1）：分数过热！最高分几乎独吞 100% 权重，且大数求 eˣ 极易触发 FP16 上溢爆表（NaN）！</span>'
      : '<span style="color:#0F766E;font-weight:700;">✅ 已除以 √' + dk + ' = ' + scale.toFixed(1) + ' 降温：分数落入安全区，Softmax 概率层次分明且数值极其稳定！</span>';

    document.getElementById('calcOut').innerHTML =
      '<div>① 原始内积得分 (Q·Kᵀ)：狗=<strong>' + s1 + '</strong> · 疲惫=<strong>' + s2 + '</strong> · 马路=<strong>' + s3 + '</strong></div>' +
      '<div>② 除以 √d_k (' + scale.toFixed(1) + ') 降温后：狗=<strong>' + a1.toFixed(2) + '</strong> · 疲惫=<strong>' + a2.toFixed(2) + '</strong> · 马路=<strong>' + a3.toFixed(2) + '</strong></div>' +
      '<div>③ Softmax 注意力百分比：<strong>狗 ' + p1.toFixed(1) + '%</strong> + <strong>疲惫 ' + p2.toFixed(1) + '%</strong> + <strong>马路 ' + p3.toFixed(1) + '%</strong> = <strong>100%</strong></div>' +
      '<div style="margin-top:4px;font-size:12.5px;">' + warn + '</div>';
  }
  ['simS1','simS2','simS3','simDk'].forEach(id => {
    document.getElementById(id).addEventListener('input', updateAttnSim);
    document.getElementById(id).addEventListener('change', updateAttnSim);
  });
  updateAttnSim();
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
    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    base_css = (ROOT_DIR / "book" / "styles" / "web.css").read_text(encoding="utf-8")
    css_text = base_css + "\n" + EXTRA_CSS

    parts = []
    for fname in CHAPTER_ORDER:
        raw = (TF_DIR / "chapters" / fname).read_text(encoding="utf-8")
        if fname == "frontmatter.html":
            raw = raw.replace('<section class="cover-page">', '<section class="cover-page" id="cover">', 1)
            raw = raw.replace('<section class="front-section">', '<section class="front-section" id="preface">', 1)
        parts.append(render_svgs(raw))

    body_html = "\n".join(parts)

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>图解 Transformer：应用开发者直觉与实战手册 · 从数学补习到 HF 微调</title>
  <meta name="description" content="专为开发工程师打造的 Transformer 由浅入深大白话教程：大学数学无痛补习、慢动作拆解 Q/K/V 注意力、三大架构门派选型、5行代码跑通 Hugging Face Pipeline 与单张 4090 QLoRA 微调 7B 实战。">
  <style>
{css_text}
  </style>
</head>
<body>
  <div class="progress-bar" id="progressBar"></div>

  <header class="topbar">
    <div class="topbar-left">
      <button class="menu-btn" id="menuBtn" aria-label="目录">☰</button>
      <a class="brand" href="#cover">
        <span>⚡ 图解 Transformer 实战手册</span>
        <span class="brand-badge">开发者直觉版</span>
      </a>
    </div>
    <div class="topbar-controls">
      <a class="companion-pill" href="index.html" title="切换到《拆开大语言模型》全景手册">📘 大模型主书</a>
      <a class="companion-pill" href="hardware.html" title="切换到《AI部署硬件识卡与避坑指南》">🖥️ 硬件识卡指南</a>
      <button class="ctrl-btn" id="calcBtn" title="注意力内积缩放与 Softmax 动手模拟器">🧮 注意力模拟器</button>
      <button class="ctrl-btn" id="fontDec" title="缩小字号">A-</button>
      <button class="ctrl-btn" id="fontInc" title="放大字号">A+</button>
      <button class="ctrl-btn" id="themeBtn" title="切换主题">☀️ 纸白</button>
      <button class="ctrl-btn primary" onclick="window.print()" title="打印或另存 PDF">🖨️ 打印</button>
    </div>
  </header>

  <aside class="sidebar" id="sidebar">
    <div class="search-wrap">
      <input type="text" class="search-input" id="searchInput" placeholder="搜索转置/内积/多头/流程（按 / 聚焦）...">
      <button class="search-clear" id="searchClear" aria-label="清空">×</button>
    </div>
    <div class="search-results" id="searchResults"></div>

    <a class="nav-companion" href="index.html">📘 姊妹篇：《拆开大语言模型》 →</a>
    <a class="nav-companion" href="hardware.html">🖥️ 姊妹篇：《AI 硬件识卡指南》 →</a>

    <a class="nav-link active" href="#cover"><span class="nav-num">封面</span><span>全书总览</span></a>
    <a class="nav-link" href="#preface"><span class="nav-num">导读</span><span>30分钟记住全流程</span></a>

    <div class="nav-part">Part I · 6块最小数学拼图</div>
    <a class="nav-link" href="#ch01"><span class="nav-num">01</span><span>矩阵/内积/梯度/数值稳定</span></a>

    <div class="nav-part">Part II · 原论文两大神图</div>
    <a class="nav-link" href="#ch02"><span class="nav-num">02</span><span>Figure 1 左编码+右解码双塔</span></a>
    <a class="nav-link" href="#ch03"><span class="nav-num">03</span><span>Figure 2 注意力与多头大图</span></a>

    <div class="nav-part">Part III · 护航零件与全流程</div>
    <a class="nav-link" href="#ch04"><span class="nav-num">04</span><span>位置/Add&amp;Norm/FFN护航</span></a>
    <a class="nav-link" href="#ch05"><span class="nav-num">05</span><span>10站地铁全流程 &amp; 闭眼口诀</span></a>
    <a class="nav-link" href="#appendix"><span class="nav-num">附录</span><span>一页速查表 &amp; 权威链接</span></a>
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

  <!-- Interactive Attention & Softmax Simulator -->
  <div class="modal-backdrop" id="calcModal">
    <div class="calc-modal">
      <div class="calc-header">
        <h3>🧮 注意力打分缩放（÷√d_k）与 Softmax 权重模拟器</h3>
        <button class="calc-close" id="calcClose" aria-label="关闭">×</button>
      </div>
      <div class="calc-grid">
        <div class="calc-field">
          <label>“它” 与 “狗” 的内积得分 (Q·Kᵀ)</label>
          <input type="number" id="simS1" value="68" step="1">
        </div>
        <div class="calc-field">
          <label>“它” 与 “疲惫” 的内积得分</label>
          <input type="number" id="simS2" value="41" step="1">
        </div>
        <div class="calc-field">
          <label>“它” 与 “马路” 的内积得分</label>
          <input type="number" id="simS3" value="3.2" step="0.5">
        </div>
        <div class="calc-field">
          <label>是否除以 √d_k 降温？（数值稳定性开关）</label>
          <select id="simDk">
            <option value="64" selected>除以 √64 = 8（论文标准单头 64 维）★安全稳定</option>
            <option value="128">除以 √128 ≈ 11.3（现代大模型单头 128 维）</option>
            <option value="1">不缩放（除以 1）⚠️ 观察高分独裁与爆表风险</option>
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

    out_html = DOCS_DIR / "transformer.html"
    out_html.write_text(full_html, encoding="utf-8")
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    print(f"[OK] Built Transformer Web E-Book: {out_html} ({len(full_html):,} chars)")
    return out_html


if __name__ == "__main__":
    build_web()
