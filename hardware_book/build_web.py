"""
Build standalone, GitHub-Pages-ready interactive HTML e-book for
《AI 部署硬件识卡与避坑指南》.

Output:
  c:/Users/qiuyanlong/Desktop/llm/docs/hardware.html
  c:/Users/qiuyanlong/Desktop/llm/docs/assets/hardware/...
"""
import re
import shutil
import sys
from pathlib import Path

HW_DIR = Path(__file__).resolve().parent
ROOT_DIR = HW_DIR.parent
DOCS_DIR = ROOT_DIR / "docs"
DOCS_HW_ASSETS = DOCS_DIR / "assets" / "hardware"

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
  margin: 12px 10px 6px 10px;
  padding: 9px 11px;
  border-radius: 8px;
  text-decoration: none;
  font-family: var(--font-sans);
  font-size: 12.5px;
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

  // 8. Interactive Checklist + Notes persistence (separate keys from LLM book)
  const savedChecks = JSON.parse(localStorage.getItem('hw_book_checks') || '{}');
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
      localStorage.setItem('hw_book_checks', JSON.stringify(savedChecks));
    });
  });

  const notesBox = document.querySelector('.notes-box');
  if (notesBox) {
    const ta = document.createElement('textarea');
    ta.className = 'desk-textarea';
    ta.placeholder = '记录你的装机配置单、二手验机结果或实测 llama-bench 速度（自动保存在当前浏览器）...';
    ta.value = localStorage.getItem('hw_book_notes') || '';
    ta.addEventListener('input', () => localStorage.setItem('hw_book_notes', ta.value));
    notesBox.appendChild(ta);
  }

  // 9. Interactive Hardware Paper-Audit Calculator Modal
  const calcModal = document.getElementById('calcModal');
  document.getElementById('calcBtn').addEventListener('click', () => calcModal.classList.add('open'));
  document.getElementById('calcClose').addEventListener('click', () => calcModal.classList.remove('open'));
  calcModal.addEventListener('click', (e) => { if (e.target === calcModal) calcModal.classList.remove('open'); });

  const GPU_PRESETS = {
    p100:   { name: 'Tesla P100 16G (二手计算卡)', vram: 16, bw: 732, arch: 'Pascal (CC 6.0)', warn: '⚠️ 无 Tensor Core/BF16/FA2，建议 Linux + llama.cpp/Ollama，且必须加装涡轮散热与正规电源！' },
    p40:    { name: 'Tesla P40 24G (二手计算卡)',  vram: 24, bw: 346, arch: 'Pascal (CC 6.1)', warn: '⚠️ FP16 极弱（长文本 Prefill 慢），无 FA2，需改主动散热，仅适合低预算大显存练手。' },
    r3060:  { name: 'RTX 3060 12G',               vram: 12, bw: 360, arch: 'Ampere (CC 8.6)', warn: '✅ 完整支持 BF16 / FlashAttention-2 / vLLM，千元级入门稳妥。' },
    r4060t: { name: 'RTX 4060 Ti 16G',            vram: 16, bw: 288, arch: 'Ada (CC 8.9)',    warn: '✅ 支持原生 FP8 / FA2、省电静音；注意带宽仅 288 GB/s，吐字中等。' },
    r3090:  { name: 'RTX 3090 24G (二手主力)',     vram: 24, bw: 936, arch: 'Ampere (CC 8.6)', warn: '✅ 个人 AI 性价比之王，全生态通吃；二手收货必烤机查显存温度，配 ≥750W 正规电源。' },
    r4090:  { name: 'RTX 4090 24G',               vram: 24, bw: 1008, arch: 'Ada (CC 8.9)',   warn: '✅ 消费级全能旗舰，Prefill 与生图无敌；配 ≥850W ATX 3.0 电源。' },
    r5090:  { name: 'RTX 5090 32G',               vram: 32, bw: 1792, arch: 'Blackwell',      warn: '✅ 32G + 1.79 TB/s 顶级体验；满载 575W 需 ≥1000W 优质电源。' },
    rx7900: { name: 'AMD RX 7900 XTX 24G',        vram: 24, bw: 960, arch: 'RDNA3 (A卡)',     warn: '🟡 强烈推荐原生 Linux + ROCm 跑推理；Windows 下生态弱于 N 卡，微调慎选。' },
    m4max:  { name: 'Apple M4 Max 128G 统一内存',  vram: 96, bw: 546, arch: 'Apple Silicon',  warn: '✅ 默认可划 ~96GB 给 GPU，单机跑 70B–120B 极静音；长文本 Prefill 弱于 4090。' },
    a100:   { name: 'NVIDIA A100 80G (云卡/服务器)', vram: 80, bw: 2039, arch: 'Ampere (CC 8.0)', warn: '✅ 企业级高并发主力，按小时租用通常比自购更划算。' }
  };

  function updateHwCalc() {
    const gpu = GPU_PRESETS[document.getElementById('hwGpu').value] || GPU_PRESETS.p100;
    const count = parseInt(document.getElementById('hwCount').value, 10) || 1;
    const paramsB = parseFloat(document.getElementById('hwParams').value) || 14;
    const activeB = parseFloat(document.getElementById('hwActive').value) || paramsB;
    const qBytes = parseFloat(document.getElementById('hwQuant').value) || 0.6;

    const totalVram = gpu.vram * count;
    const effBw = gpu.bw * (count === 1 ? 1 : count * 0.85);
    const weightGB = paramsB * qBytes;
    const activeGB = Math.min(activeB, paramsB) * qBytes;
    const needGB = weightGB + Math.max(2, weightGB * 0.18);
    const fits = totalVram >= needGB;
    const estLow = (effBw / Math.max(1, activeGB)) * 0.65;
    const estHigh = (effBw / Math.max(1, activeGB)) * 0.80;

    let verdict = fits
      ? '<span style="color:#0F766E;font-weight:700;">✅ 装得下！</span>（剩余约 ' + (totalVram - weightGB).toFixed(1) + ' GB 可供长上下文 KV Cache）'
      : '<span style="color:#DC2626;font-weight:700;">❌ 显存爆了（OOM）！</span>需换更小量化/更小参数，否则溢出到内存速度暴跌。';

    let speedLabel = !fits
      ? '溢出到内存后预计 &lt; 5 tok/s（极慢）'
      : '<strong>' + estLow.toFixed(0) + ' – ' + estHigh.toFixed(0) + ' tokens/s</strong>' + (estLow >= 25 ? '（非常流畅）' : estLow >= 12 ? '（跟手可读）' : '（略偏慢）');

    document.getElementById('calcOut').innerHTML =
      '<div>🖥️ 所选硬件：<strong>' + count + ' × ' + gpu.name + '</strong>（总可用显存 ' + totalVram + ' GB · 架构 ' + gpu.arch + '）</div>' +
      '<div>📦 模型体积：<strong>' + weightGB.toFixed(1) + ' GB</strong>（建议显存 ≥ ' + needGB.toFixed(1) + ' GB） → ' + verdict + '</div>' +
      '<div>⚡ 纸面预估吐字速度：' + speedLabel + '</div>' +
      '<div style="margin-top:4px;font-size:12.5px;">' + gpu.warn + '</div>';
  }
  ['hwGpu','hwCount','hwParams','hwActive','hwQuant'].forEach(id => {
    document.getElementById(id).addEventListener('input', updateHwCalc);
    document.getElementById(id).addEventListener('change', updateHwCalc);
  });
  updateHwCalc();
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
    DOCS_HW_ASSETS.mkdir(parents=True, exist_ok=True)
    src_assets = HW_DIR / "assets"
    for png in src_assets.glob("*.png"):
        shutil.copy2(png, DOCS_HW_ASSETS / png.name)

    base_css = (ROOT_DIR / "book" / "styles" / "web.css").read_text(encoding="utf-8")
    css_text = base_css + "\n" + EXTRA_CSS

    parts = []
    for fname in CHAPTER_ORDER:
        raw = (HW_DIR / "chapters" / fname).read_text(encoding="utf-8")
        if fname == "frontmatter.html":
            raw = raw.replace('<section class="cover-page">', '<section class="cover-page" id="cover">', 1)
            raw = raw.replace('<section class="front-section">', '<section class="front-section" id="preface">', 1)
        raw = raw.replace("../assets/", "assets/hardware/")
        parts.append(render_svgs(raw))

    body_html = "\n".join(parts)

    full_html = f"""<!DOCTYPE html>
<html lang="zh-CN">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>AI 部署硬件识卡与避坑指南 · 专治硬件脸盲</title>
  <meta name="description" content="专治硬件脸盲的 AI 模型部署硬件指南：N卡/A卡/I卡/Apple Silicon、CPU与整机避坑、5步纸面验机法、1200元 P100 真单拆解与 Windows/Linux 差异。">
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
        <span>🖥️ AI 硬件识卡与避坑指南</span>
        <span class="brand-badge">姊妹篇 · 互动电子书</span>
      </a>
    </div>
    <div class="topbar-controls">
      <a class="companion-pill" href="index.html" title="切换到大模型原理学习手册">📘 大模型原理手册</a>
      <a class="companion-pill" href="transformer.html" title="切换到《图解 Transformer：从数学地基到全流程原理》">⚡ 图解 Transformer</a>
      <button class="ctrl-btn" id="calcBtn" title="显卡纸面验机速算器">🧮 纸面验机</button>
      <button class="ctrl-btn" id="fontDec" title="缩小字号">A-</button>
      <button class="ctrl-btn" id="fontInc" title="放大字号">A+</button>
      <button class="ctrl-btn" id="themeBtn" title="切换主题">☀️ 纸白</button>
      <button class="ctrl-btn primary" onclick="window.print()" title="打印或另存 PDF">🖨️ 打印</button>
    </div>
  </header>

  <aside class="sidebar" id="sidebar">
    <div class="search-wrap">
      <input type="text" class="search-input" id="searchInput" placeholder="搜索显卡/CPU/避坑（按 / 聚焦）...">
      <button class="search-clear" id="searchClear" aria-label="清空">×</button>
    </div>
    <div class="search-results" id="searchResults"></div>

    <a class="nav-companion" href="index.html">📘 切换：《拆开大语言模型》主书 →</a>
    <a class="nav-companion" href="transformer.html">⚡ 切换：《图解 Transformer》 →</a>

    <a class="nav-link active" href="#cover"><span class="nav-num">封面</span><span>全书总览</span></a>
    <a class="nav-link" href="#preface"><span class="nav-num">导读</span><span>为什么先治硬件脸盲</span></a>

    <div class="nav-part">Part I · 底层分工与显卡识卡</div>
    <a class="nav-link" href="#ch01"><span class="nav-num">01</span><span>AI 主机如何协同干活</span></a>
    <a class="nav-link" href="#ch02"><span class="nav-num">02</span><span>N卡/A卡/I卡/苹果全解</span></a>

    <div class="nav-part">Part II · 整机与纸面验机</div>
    <a class="nav-link" href="#ch03"><span class="nav-num">03</span><span>CPU/主板/电源/散热避坑</span></a>
    <a class="nav-link" href="#ch04"><span class="nav-num">04</span><span>5步纸面验机 &amp; P100真单</span></a>

    <div class="nav-part">Part III · 系统差异与速查</div>
    <a class="nav-link" href="#ch05"><span class="nav-num">05</span><span>Windows vs Linux 差异</span></a>
    <a class="nav-link" href="#appendix"><span class="nav-num">附录</span><span>一页速查卡 &amp; 验机清单</span></a>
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

  <!-- Interactive Hardware Paper-Audit Calculator -->
  <div class="modal-backdrop" id="calcModal">
    <div class="calc-modal">
      <div class="calc-header">
        <h3>🧮 显卡纸面验机速算器（不买卡先算性能）</h3>
        <button class="calc-close" id="calcClose" aria-label="关闭">×</button>
      </div>
      <div class="calc-grid">
        <div class="calc-field">
          <label>选择显卡 / 硬件平台</label>
          <select id="hwGpu">
            <option value="p100" selected>Tesla P100 16G (732 GB/s · 二手约400元)</option>
            <option value="p40">Tesla P40 24G (346 GB/s · 二手便宜大显存)</option>
            <option value="r3060">RTX 3060 12G (360 GB/s)</option>
            <option value="r4060t">RTX 4060 Ti 16G (288 GB/s)</option>
            <option value="r3090">RTX 3090 24G (936 GB/s · 二手神卡)</option>
            <option value="r4090">RTX 4090 24G (1008 GB/s)</option>
            <option value="r5090">RTX 5090 32G (1792 GB/s)</option>
            <option value="rx7900">AMD RX 7900 XTX 24G (960 GB/s)</option>
            <option value="m4max">Apple M4 Max 128G (546 GB/s 统一内存)</option>
            <option value="a100">NVIDIA A100 80G (2039 GB/s 云卡)</option>
          </select>
        </div>
        <div class="calc-field">
          <label>显卡数量</label>
          <select id="hwCount">
            <option value="1" selected>单卡 (1×)</option>
            <option value="2">双卡 (2×)</option>
            <option value="4">四卡 (4×)</option>
          </select>
        </div>
        <div class="calc-field">
          <label>模型总参数量 Total (B)</label>
          <input type="number" id="hwParams" value="14" min="1" max="700" step="1">
        </div>
        <div class="calc-field">
          <label>激活参数 Active (MoE填小值)</label>
          <input type="number" id="hwActive" value="14" min="1" max="700" step="1">
        </div>
        <div class="calc-field">
          <label>权重精度 / 量化格式</label>
          <select id="hwQuant">
            <option value="0.6" selected>Q4_K_M / INT4 (~0.6 GB/B)</option>
            <option value="1.1">Q8_0 / FP8 (~1.1 GB/B)</option>
            <option value="2.1">BF16 / FP16 满血 (~2.1 GB/B)</option>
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

    out_html = DOCS_DIR / "hardware.html"
    out_html.write_text(full_html, encoding="utf-8")
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")
    print(f"[OK] Built Hardware Web E-Book: {out_html} ({len(full_html):,} chars)")
    return out_html


if __name__ == "__main__":
    build_web()
