"""
Publication-grade, ink-friendly vector SVG diagrams for
《拆开大语言模型：从 Llama 2 7B 到前沿部署的轻量指南》.
All SVGs use viewBox width=760 and have been QA-verified for zero text overlap or clipping.
"""

FONT_SANS = "'Noto Sans SC', 'Noto Sans', 'Microsoft YaHei', sans-serif"
FONT_MONO = "'Consolas', 'Courier New', monospace"


def svg_cover_hero() -> str:
    """Minimalist architectural visual for the book cover (QA-fixed Box 3 margins)."""
    return f'''<svg viewBox="0 0 760 220" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-cov" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
  </defs>
  <!-- Stage 1: Disk -->
  <rect x="10" y="22" width="158" height="174" rx="8" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.6"/>
  <rect x="10" y="22" width="158" height="30" rx="8" fill="#1E3A5F"/>
  <rect x="10" y="40" width="158" height="12" fill="#1E3A5F"/>
  <text x="89" y="42" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">1. 磁盘拆解 Disk</text>
  <rect x="21" y="66" width="136" height="44" rx="5" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="89" y="84" text-anchor="middle" fill="#1E3A5F" font-size="10.2" font-weight="700">程序 Code</text>
  <text x="89" y="100" text-anchor="middle" fill="#475569" font-size="8.6">&lt; 500 行 · 规定怎么算</text>
  <rect x="21" y="122" width="136" height="60" rx="5" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="89" y="141" text-anchor="middle" fill="#0F766E" font-size="10.2" font-weight="700">权重 Weights</text>
  <text x="89" y="157" text-anchor="middle" fill="#0F172A" font-size="9.2" font-family="{FONT_MONO}" font-weight="700">6,738,415,616</text>
  <text x="89" y="172" text-anchor="middle" fill="#475569" font-size="8.4">FP16 · 13.5 GB · 291 张量</text>

  <line x1="171" y1="109" x2="195" y2="109" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-cov)"/>

  <!-- Stage 2: Architecture -->
  <rect x="199" y="22" width="168" height="174" rx="8" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.6"/>
  <rect x="199" y="22" width="168" height="30" rx="8" fill="#0F766E"/>
  <rect x="199" y="40" width="168" height="12" fill="#0F766E"/>
  <text x="283" y="42" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">2. 核心架构 Transformer</text>
  <rect x="210" y="63" width="146" height="22" rx="4" fill="#CCFBF1" stroke="#14B8A6"/>
  <text x="283" y="78" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">Embedding (131M · 1.95%)</text>
  <rect x="210" y="92" width="146" height="64" rx="4" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.2"/>
  <text x="283" y="110" text-anchor="middle" fill="#1E3A5F" font-size="10" font-weight="700">32 × Transformer Block</text>
  <text x="283" y="126" text-anchor="middle" fill="#334155" font-size="8.6">QKVO Attention + SwiGLU FFN</text>
  <text x="283" y="143" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">6.48B 参数 · 占 96.1%</text>
  <rect x="210" y="163" width="146" height="22" rx="4" fill="#EDE9FE" stroke="#8B5CF6"/>
  <text x="283" y="178" text-anchor="middle" fill="#5B21B6" font-size="9" font-weight="700">LM Head → Softmax (131M)</text>

  <line x1="370" y1="109" x2="394" y2="109" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-cov)"/>

  <!-- Stage 3: Eval & Taxonomy (widened to 164px & cleanly padded) -->
  <rect x="398" y="22" width="164" height="174" rx="8" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.6"/>
  <rect x="398" y="22" width="164" height="30" rx="8" fill="#1E3A5F"/>
  <rect x="398" y="40" width="164" height="12" fill="#1E3A5F"/>
  <text x="480" y="42" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">3. 分类与评测 Eval</text>
  <text x="410" y="76" fill="#1E3A5F" font-size="9.2" font-weight="700">● 模型家族谱系</text>
  <text x="416" y="92" fill="#475569" font-size="8.2">Dense / MoE · Base / Chat</text>
  <text x="416" y="106" fill="#475569" font-size="8.2">Reasoning · Omni · Embed</text>
  <text x="410" y="130" fill="#0F766E" font-size="9.2" font-weight="700">● 科学能力评测</text>
  <text x="416" y="146" fill="#475569" font-size="8.0">LMArena · SWE · GPQA</text>
  <text x="416" y="160" fill="#475569" font-size="8.2">黄金自测集 &amp; 防刷榜掉点</text>
  <text x="480" y="182" text-anchor="middle" fill="#B45309" font-size="8.2" font-weight="700">质量 × 速度 × 成本三维评估</text>

  <line x1="565" y1="109" x2="589" y2="109" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-cov)"/>

  <!-- Stage 4: Deployment & Frontier -->
  <rect x="593" y="22" width="157" height="174" rx="8" fill="#FFFFFF" stroke="#B45309" stroke-width="1.6"/>
  <rect x="593" y="22" width="157" height="30" rx="8" fill="#B45309"/>
  <rect x="593" y="40" width="157" height="12" fill="#B45309"/>
  <text x="671" y="42" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">4. 部署与前瞻 Deploy</text>
  <rect x="604" y="64" width="135" height="25" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="671" y="80" text-anchor="middle" fill="#92400E" font-size="8.6" font-weight="700">量化 W/A/KV · GGUF/AWQ</text>
  <rect x="604" y="97" width="135" height="25" rx="4" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="671" y="113" text-anchor="middle" fill="#1E3A5F" font-size="8.6" font-weight="700">Prefill vs Decode · MTP</text>
  <rect x="604" y="130" width="135" height="25" rx="4" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="671" y="146" text-anchor="middle" fill="#0F766E" font-size="8.6" font-weight="700">vLLM · MLX · 统一内存</text>
  <rect x="604" y="163" width="135" height="22" rx="4" fill="#F1F5F9" stroke="#94A3B8"/>
  <text x="671" y="178" text-anchor="middle" fill="#334155" font-size="8.5" font-weight="700">RAG · Agent · MCP · FDE</text>
</svg>'''


def svg_program_vs_weights() -> str:
    """Ch1: Code (<500 lines) + Weight File (13.5 GB safetensors) = Running LLM."""
    return f'''<svg viewBox="0 0 760 206" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <rect x="12" y="14" width="218" height="178" rx="7" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.5"/>
  <rect x="12" y="14" width="218" height="28" rx="7" fill="#1E3A5F"/>
  <rect x="12" y="32" width="218" height="10" fill="#1E3A5F"/>
  <text x="121" y="33" text-anchor="middle" fill="#FFFFFF" font-size="10.8" font-weight="700">程序部分 · Model Code (&lt; 500 行)</text>
  <rect x="24" y="52" width="194" height="94" rx="4" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="32" y="70" font-family="{FONT_MONO}" font-size="9" fill="#0F766E">class Transformer:</text>
  <text x="32" y="86" font-family="{FONT_MONO}" font-size="9" fill="#334155">  x = embed(token_ids)</text>
  <text x="32" y="102" font-family="{FONT_MONO}" font-size="9" fill="#334155">  for layer in layers_32:</text>
  <text x="32" y="118" font-family="{FONT_MONO}" font-size="9" fill="#334155">    x = x + attention(x)</text>
  <text x="32" y="134" font-family="{FONT_MONO}" font-size="9" fill="#334155">    x = x + ffn(x)</text>
  <text x="121" y="164" text-anchor="middle" fill="#1E3A5F" font-size="9.8" font-weight="700">薄如一张纸 · 规定“怎么算”</text>
  <text x="121" y="180" text-anchor="middle" fill="#64748B" font-size="8.4">只定义矩阵乘法与数据流路线</text>

  <circle cx="254" cy="103" r="14" fill="#0F766E"/>
  <text x="254" y="109" text-anchor="middle" fill="#FFFFFF" font-size="17" font-weight="700">+</text>

  <rect x="278" y="14" width="276" height="178" rx="7" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <rect x="278" y="14" width="276" height="28" rx="7" fill="#0F766E"/>
  <rect x="278" y="32" width="276" height="10" fill="#0F766E"/>
  <text x="416" y="33" text-anchor="middle" fill="#FFFFFF" font-size="10.8" font-weight="700">权重文件 · Weights (13.5 GB · safetensors)</text>
  <rect x="290" y="50" width="252" height="36" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="300" y="65" fill="#B45309" font-size="9.3" font-weight="700">文件头 Header（装箱单 / JSON 元数据）</text>
  <text x="300" y="79" font-family="{FONT_MONO}" font-size="8.1" fill="#475569">layers.0.attn.wq: [4096, 4096], FP16</text>
  <rect x="290" y="93" width="252" height="60" rx="4" fill="#FFFFFF" stroke="#99F6E4"/>
  <text x="300" y="109" fill="#0F766E" font-size="9.3" font-weight="700">数据本体：291 块张量矩阵（无规则、纯数字）</text>
  <text x="300" y="126" font-family="{FONT_MONO}" font-size="8.6" fill="#334155">[ 0.023, -0.011, 0.004, -0.087, ... ]</text>
  <text x="300" y="143" fill="#475569" font-size="8.6">共 <tspan font-weight="700" fill="#0F172A">6,738,415,616</tspan> 个小数 × 2 Byte ≈ 13.5 GB</text>
  <text x="416" y="170" text-anchor="middle" fill="#0F766E" font-size="9.8" font-weight="700">重如一块铁板 · 决定“算出什么”</text>
  <text x="416" y="184" text-anchor="middle" fill="#64748B" font-size="8.3">正数放大信号 · 接近0抑制 · 负数反转方向</text>

  <circle cx="578" cy="103" r="14" fill="#1E3A5F"/>
  <text x="578" y="109" text-anchor="middle" fill="#FFFFFF" font-size="16" font-weight="700">=</text>

  <rect x="602" y="14" width="146" height="178" rx="7" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.5" stroke-dasharray="5,3"/>
  <text x="675" y="42" text-anchor="middle" fill="#1E3A5F" font-size="11.2" font-weight="800">可运行的 LLM</text>
  <rect x="614" y="55" width="122" height="36" rx="5" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="675" y="71" text-anchor="middle" fill="#1E3A5F" font-size="9.3" font-weight="700">换上 Chat 权重</text>
  <text x="675" y="85" text-anchor="middle" fill="#475569" font-size="8.2">→ 通用对话助手</text>
  <rect x="614" y="99" width="122" height="36" rx="5" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="675" y="115" text-anchor="middle" fill="#0F766E" font-size="9.3" font-weight="700">换上 Code 权重</text>
  <text x="675" y="129" text-anchor="middle" fill="#475569" font-size="8.2">→ 编程专家模型</text>
  <text x="675" y="157" text-anchor="middle" fill="#B45309" font-size="8.8" font-weight="700">核心结论：</text>
  <text x="675" y="172" text-anchor="middle" fill="#334155" font-size="8.4">同一段程序换份权重</text>
  <text x="675" y="185" text-anchor="middle" fill="#334155" font-size="8.4">就是另一个模型</text>
</svg>'''


def svg_precision_bits() -> str:
    """Ch1: Floating-point & integer precision bit layouts + Llama 2 7B memory bars."""
    return f'''<svg viewBox="0 0 760 238" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <rect x="16" y="6" width="14" height="12" rx="2" fill="#DC2626"/>
  <text x="35" y="16" font-size="8.8" fill="#334155">符号位 Sign (S)</text>
  <rect x="135" y="6" width="14" height="12" rx="2" fill="#1E3A5F"/>
  <text x="154" y="16" font-size="8.8" fill="#334155">指数位 Exponent (决定数值范围)</text>
  <rect x="335" y="6" width="14" height="12" rx="2" fill="#0F766E"/>
  <text x="354" y="16" font-size="8.8" fill="#334155">尾数位 Mantissa (决定小数精度)</text>
  <rect x="530" y="6" width="14" height="12" rx="2" fill="#D97706"/>
  <text x="549" y="16" font-size="8.8" fill="#334155">整数编码 Integer</text>

  <text x="16" y="38" font-size="9.2" font-weight="700" fill="#1E3A5F">格式 Format</text>
  <text x="125" y="38" font-size="9.2" font-weight="700" fill="#1E3A5F">二进制位布局 Bit Layout (按宽度等比)</text>
  <text x="540" y="38" font-size="9.2" font-weight="700" fill="#1E3A5F">Llama 2 7B 体积</text>
  <line x1="12" y1="44" x2="748" y2="44" stroke="#CBD5E1" stroke-width="1"/>

  <!-- FP32 -->
  <text x="16" y="68" font-size="10.2" font-weight="700" fill="#0F172A">FP32</text>
  <text x="16" y="81" font-size="8" fill="#64748B">32 bit · 4 Byte</text>
  <rect x="125" y="54" width="14" height="25" rx="2" fill="#DC2626"/>
  <text x="132" y="70" text-anchor="middle" fill="#FFF" font-size="8.5" font-weight="700">1</text>
  <rect x="141" y="54" width="96" height="25" rx="2" fill="#1E3A5F"/>
  <text x="189" y="70" text-anchor="middle" fill="#FFF" font-size="8.8">指数 8 bit</text>
  <rect x="239" y="54" width="274" height="25" rx="2" fill="#0F766E"/>
  <text x="376" y="70" text-anchor="middle" fill="#FFF" font-size="8.8">尾数 23 bit（高精度训练基准）</text>
  <rect x="540" y="58" width="156" height="17" rx="3" fill="#CBD5E1"/>
  <text x="703" y="70" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" fill="#1E3A5F">~27 GB</text>

  <!-- FP16 -->
  <text x="16" y="105" font-size="10.2" font-weight="700" fill="#0F172A">FP16</text>
  <text x="16" y="118" font-size="8" fill="#64748B">16 bit · 2 Byte</text>
  <rect x="125" y="91" width="14" height="25" rx="2" fill="#DC2626"/>
  <text x="132" y="107" text-anchor="middle" fill="#FFF" font-size="8.5" font-weight="700">1</text>
  <rect x="141" y="91" width="60" height="25" rx="2" fill="#1E3A5F"/>
  <text x="171" y="107" text-anchor="middle" fill="#FFF" font-size="8.6">指数 5</text>
  <rect x="203" y="91" width="120" height="25" rx="2" fill="#0F766E"/>
  <text x="263" y="107" text-anchor="middle" fill="#FFF" font-size="8.6">尾数 10 bit</text>
  <text x="332" y="107" font-size="8.3" fill="#475569">推理标准（范围较小，易溢出）</text>
  <rect x="540" y="95" width="78" height="17" rx="3" fill="#1E3A5F"/>
  <text x="626" y="107" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" fill="#1E3A5F">~13.5 GB</text>

  <!-- BF16 -->
  <text x="16" y="142" font-size="10.2" font-weight="700" fill="#0F766E">BF16 ★</text>
  <text x="16" y="155" font-size="8" fill="#64748B">16 bit · 2 Byte</text>
  <rect x="125" y="128" width="14" height="25" rx="2" fill="#DC2626"/>
  <text x="132" y="144" text-anchor="middle" fill="#FFF" font-size="8.5" font-weight="700">1</text>
  <rect x="141" y="128" width="96" height="25" rx="2" fill="#1E3A5F"/>
  <text x="189" y="144" text-anchor="middle" fill="#FFF" font-size="8.6">指数 8 bit (同FP32)</text>
  <rect x="239" y="128" width="84" height="25" rx="2" fill="#0F766E"/>
  <text x="281" y="144" text-anchor="middle" fill="#FFF" font-size="8.6">尾数 7</text>
  <text x="332" y="144" font-size="8.3" fill="#0F766E" font-weight="600">大模型训练与满血部署主流</text>
  <rect x="540" y="132" width="78" height="17" rx="3" fill="#0F766E"/>
  <text x="626" y="144" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" fill="#0F766E">~13.5 GB</text>

  <!-- FP8 -->
  <text x="16" y="179" font-size="10.2" font-weight="700" fill="#0F172A">FP8</text>
  <text x="16" y="192" font-size="8" fill="#64748B">8 bit · 1 Byte</text>
  <rect x="125" y="165" width="14" height="25" rx="2" fill="#DC2626"/>
  <text x="132" y="181" text-anchor="middle" fill="#FFF" font-size="8">1</text>
  <rect x="141" y="165" width="48" height="25" rx="2" fill="#1E3A5F"/>
  <text x="165" y="181" text-anchor="middle" fill="#FFF" font-size="8.4">E4</text>
  <rect x="191" y="165" width="36" height="25" rx="2" fill="#0F766E"/>
  <text x="209" y="181" text-anchor="middle" fill="#FFF" font-size="8.4">M3</text>
  <text x="236" y="181" font-size="8.3" fill="#475569">H100/H200/Blackwell 原生硬件加速，几乎无损</text>
  <rect x="540" y="169" width="39" height="17" rx="3" fill="#2B4C7E"/>
  <text x="587" y="181" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" fill="#1E3A5F">~6.7 GB</text>

  <!-- INT4 -->
  <text x="16" y="216" font-size="10.2" font-weight="700" fill="#B45309">INT4 / Q4</text>
  <text x="16" y="229" font-size="8" fill="#64748B">4 bit · 0.5 Byte</text>
  <rect x="125" y="202" width="52" height="25" rx="2" fill="#D97706"/>
  <text x="151" y="218" text-anchor="middle" fill="#FFF" font-size="8.6" font-weight="700">4 bit</text>
  <text x="188" y="218" font-size="8.3" fill="#92400E">16 档离散整数 · 端侧甜点（体积 1/4，复杂代码/数学略有掉点）</text>
  <rect x="540" y="206" width="20" height="17" rx="3" fill="#D97706"/>
  <text x="568" y="218" font-family="{FONT_MONO}" font-size="9.2" font-weight="700" fill="#B45309">~3.4 GB</text>
</svg>'''


def svg_llama2_anatomy() -> str:
    """Ch2: Complete Llama 2 7B 3-part architecture & zoomed single Transformer Block breakdown."""
    return f'''<svg viewBox="0 0 760 272" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-anat" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
    </marker>
  </defs>
  <text x="150" y="16" text-anchor="middle" font-size="10.8" font-weight="700" fill="#1E3A5F">宏观架构：三段式结构 (共 67.38 亿参数)</text>

  <rect x="20" y="26" width="260" height="40" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="32" y="43" font-size="9.8" font-weight="700" fill="#0F766E">01 词元嵌入表 Token Embedding</text>
  <text x="32" y="58" font-family="{FONT_MONO}" font-size="8.4" fill="#334155">32,000 × 4,096 = 131,072,000 (1.95%)</text>

  <line x1="150" y1="66" x2="150" y2="81" stroke="#475569" stroke-width="1.5" marker-end="url(#arr-anat)"/>

  <rect x="20" y="84" width="260" height="122" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.6"/>
  <text x="32" y="102" font-size="10" font-weight="700" fill="#1E3A5F">02 中间核心：32 × Transformer Block</text>
  <text x="32" y="117" font-family="{FONT_MONO}" font-size="8.4" fill="#0F766E" font-weight="700">202,383,360 × 32 = 6.48B (占 96.1%)</text>
  <rect x="34" y="126" width="160" height="16" rx="3" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="42" y="138" font-size="8.2" fill="#1E3A5F">Layer 1 ~ 8 · 浅层：词形、短语与语法</text>
  <rect x="34" y="146" width="160" height="16" rx="3" fill="#DBEAFE" stroke="#60A5FA"/>
  <text x="42" y="158" font-size="8.2" fill="#1E3A5F">Layer 9 ~ 24 · 中层：概念关联与推理</text>
  <rect x="34" y="166" width="160" height="16" rx="3" fill="#BFDBFE" stroke="#2563EB"/>
  <text x="42" y="178" font-size="8.2" fill="#1E3A5F">Layer 25 ~ 32 · 深层：抽象语义与输出</text>
  <text x="236" y="152" text-anchor="middle" font-size="8.1" fill="#475569">同构重复</text>
  <text x="236" y="166" text-anchor="middle" font-size="9.4" font-weight="700" fill="#1E3A5F">× 32 层</text>
  <text x="32" y="198" font-size="7.9" fill="#64748B">每经过一层，每个 Token 的 4096 维向量被更新一次</text>

  <line x1="150" y1="206" x2="150" y2="221" stroke="#475569" stroke-width="1.5" marker-end="url(#arr-anat)"/>

  <rect x="20" y="224" width="260" height="40" rx="6" fill="#F5F3FF" stroke="#7C3AED" stroke-width="1.4"/>
  <text x="32" y="241" font-size="9.8" font-weight="700" fill="#5B21B6">03 输出头 LM Head + Final RMSNorm</text>
  <text x="32" y="256" font-family="{FONT_MONO}" font-size="8.4" fill="#334155">4,096 × 32,000 = 131,072,000 (1.95%)</text>

  <path d="M 280 126 L 340 32 L 340 264 L 280 182 Z" fill="#EFF4FA" opacity="0.45"/>
  <line x1="280" y1="126" x2="340" y2="32" stroke="#1E3A5F" stroke-width="1" stroke-dasharray="4,3"/>
  <line x1="280" y1="182" x2="340" y2="264" stroke="#1E3A5F" stroke-width="1" stroke-dasharray="4,3"/>

  <rect x="340" y="22" width="406" height="242" rx="8" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.6"/>
  <text x="543" y="41" text-anchor="middle" font-size="10.6" font-weight="700" fill="#1E3A5F">放大单层 Transformer Block（约 2.02 亿参数）</text>

  <rect x="358" y="53" width="370" height="84" rx="6" fill="#EFF4FA" stroke="#3B82F6" stroke-width="1.2"/>
  <text x="370" y="71" font-size="9.8" font-weight="700" fill="#1E3A5F">① 多头自注意力 Self-Attention（约 6,711 万参数 · 占单层 33%）</text>
  <text x="370" y="86" font-size="8.4" fill="#475569">作用：让每个 Token 回头查看上文其他 Token，动态聚合上下文信息</text>
  <rect x="370" y="95" width="80" height="32" rx="4" fill="#FFFFFF" stroke="#1E3A5F"/>
  <text x="410" y="109" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="#1E3A5F">W_Q</text>
  <text x="410" y="121" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" fill="#64748B">4096×4096</text>

  <rect x="458" y="95" width="80" height="32" rx="4" fill="#FFFFFF" stroke="#1E3A5F"/>
  <text x="498" y="109" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="#1E3A5F">W_K</text>
  <text x="498" y="121" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" fill="#64748B">4096×4096</text>

  <rect x="546" y="95" width="80" height="32" rx="4" fill="#FFFFFF" stroke="#1E3A5F"/>
  <text x="586" y="109" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="#1E3A5F">W_V</text>
  <text x="586" y="121" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" fill="#64748B">4096×4096</text>

  <rect x="634" y="95" width="80" height="32" rx="4" fill="#FFFFFF" stroke="#1E3A5F"/>
  <text x="674" y="109" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="#1E3A5F">W_O</text>
  <text x="674" y="121" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" fill="#64748B">4096×4096</text>

  <text x="543" y="151" text-anchor="middle" font-size="8.3" fill="#64748B">↓ 残差连接 Residual Add + RMSNorm（稳定梯度）</text>

  <rect x="358" y="160" width="370" height="92" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.2"/>
  <text x="370" y="178" font-size="9.8" font-weight="700" fill="#0F766E">② 前馈网络 SwiGLU FFN（约 1.35 亿参数 · 占单层 67% ★参数大头）</text>
  <text x="370" y="193" font-size="8.4" fill="#475569">作用：对每个位置独立做非线性特征加工，研究显示大量事实知识存储于此</text>
  <rect x="370" y="202" width="108" height="36" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <text x="424" y="217" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="#0F766E">W_gate</text>
  <text x="424" y="230" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" fill="#64748B">4096 × 11008</text>

  <rect x="488" y="202" width="108" height="36" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <text x="542" y="217" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="#0F766E">W_up</text>
  <text x="542" y="230" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" fill="#64748B">4096 × 11008</text>

  <rect x="606" y="202" width="108" height="36" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <text x="660" y="217" text-anchor="middle" font-family="{FONT_MONO}" font-size="9" font-weight="700" fill="#0F766E">W_down</text>
  <text x="660" y="230" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.8" fill="#64748B">11008 × 4096</text>
</svg>'''


def svg_dense_vs_moe() -> str:
    """Ch2: Dense vs MoE (Mixture of Experts) visual contrast."""
    return f'''<svg viewBox="0 0 760 198" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <rect x="12" y="10" width="356" height="178" rx="7" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.5"/>
  <rect x="12" y="10" width="356" height="27" rx="7" fill="#1E3A5F"/>
  <rect x="12" y="27" width="356" height="10" fill="#1E3A5F"/>
  <text x="190" y="28" text-anchor="middle" fill="#FFF" font-size="10.5" font-weight="700">稠密模型 Dense（如 Llama 2 7B / Qwen-27B）</text>
  <rect x="120" y="47" width="140" height="23" rx="4" fill="#FFFFFF" stroke="#1E3A5F"/>
  <text x="190" y="62" text-anchor="middle" font-size="9" font-weight="700" fill="#1E3A5F">输入 Token 向量 x</text>
  <line x1="190" y1="70" x2="190" y2="86" stroke="#1E3A5F" stroke-width="1.5"/>
  <rect x="46" y="88" width="288" height="46" rx="6" fill="#1E3A5F"/>
  <text x="190" y="108" text-anchor="middle" fill="#FFFFFF" font-size="10.2" font-weight="700">巨型单一 FFN（100% 参数全部激活）</text>
  <text x="190" y="124" text-anchor="middle" fill="#BFDBFE" font-size="8.4">无论问题简单还是复杂，每吐 1 个字都要搬运全部权重</text>
  <text x="30" y="154" font-size="8.6" fill="#0F766E" font-weight="700">✓ 优势：知识密度高、单位内存智力强、训练稳定</text>
  <text x="30" y="172" font-size="8.6" fill="#B45309" font-weight="700">✗ 短板：内存带宽压力大，模型变大后吐字速度天花板低</text>

  <rect x="392" y="10" width="356" height="178" rx="7" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <rect x="392" y="10" width="356" height="27" rx="7" fill="#0F766E"/>
  <rect x="392" y="27" width="356" height="10" fill="#0F766E"/>
  <text x="570" y="28" text-anchor="middle" fill="#FFF" font-size="10.5" font-weight="700">混合专家 MoE（如 35B-A3B / DeepSeek-V3）</text>
  <rect x="490" y="45" width="160" height="22" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <text x="570" y="60" text-anchor="middle" font-size="8.8" font-weight="700" fill="#0F766E">路由器 Router Gate（选 Top-2）</text>
  <line x1="530" y1="67" x2="435" y2="90" stroke="#CBD5E1" stroke-width="1.2" stroke-dasharray="3,2"/>
  <line x1="550" y1="67" x2="500" y2="90" stroke="#0F766E" stroke-width="2"/>
  <line x1="570" y1="67" x2="565" y2="90" stroke="#CBD5E1" stroke-width="1.2" stroke-dasharray="3,2"/>
  <line x1="590" y1="67" x2="630" y2="90" stroke="#0F766E" stroke-width="2"/>
  <line x1="610" y1="67" x2="695" y2="90" stroke="#CBD5E1" stroke-width="1.2" stroke-dasharray="3,2"/>

  <rect x="406" y="91" width="58" height="43" rx="4" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="435" y="109" text-anchor="middle" font-size="8.2" fill="#94A3B8">Expert 1</text>
  <text x="435" y="123" text-anchor="middle" font-size="7.4" fill="#94A3B8">休眠</text>

  <rect x="471" y="91" width="58" height="43" rx="4" fill="#0F766E" stroke="#0F766E"/>
  <text x="500" y="109" text-anchor="middle" font-size="8.2" fill="#FFF" font-weight="700">Expert 2</text>
  <text x="500" y="123" text-anchor="middle" font-size="7.4" fill="#CCFBF1">★ 激活</text>

  <rect x="536" y="91" width="58" height="43" rx="4" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="565" y="109" text-anchor="middle" font-size="8.2" fill="#94A3B8">Expert 3</text>
  <text x="565" y="123" text-anchor="middle" font-size="7.4" fill="#94A3B8">休眠</text>

  <rect x="601" y="91" width="58" height="43" rx="4" fill="#0F766E" stroke="#0F766E"/>
  <text x="630" y="109" text-anchor="middle" font-size="8.2" fill="#FFF" font-weight="700">Expert 4</text>
  <text x="630" y="123" text-anchor="middle" font-size="7.4" fill="#CCFBF1">★ 激活</text>

  <rect x="666" y="91" width="58" height="43" rx="4" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="695" y="109" text-anchor="middle" font-size="8.2" fill="#94A3B8">Expert N</text>
  <text x="695" y="123" text-anchor="middle" font-size="7.4" fill="#94A3B8">休眠</text>

  <text x="410" y="154" font-size="8.6" fill="#0F766E" font-weight="700">✓ 优势：“用空间换时间”，仅搬运激活参数，吐字极快</text>
  <text x="410" y="172" font-size="8.6" fill="#B45309" font-weight="700">✗ 短板：全部专家仍需常驻内存/显存，总容量门槛高</text>
</svg>'''


def svg_inference_pipeline() -> str:
    """Ch3: 5-Step Inference Pipeline (QA-fixed Step 2 pill padding & Step 5 bottom headroom)."""
    return f'''<svg viewBox="0 0 760 228" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-inf" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E3A5F"/>
    </marker>
    <marker id="arr-loop" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#D97706"/>
    </marker>
  </defs>

  <!-- Step 1 -->
  <rect x="10" y="14" width="132" height="112" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.3"/>
  <text x="76" y="32" text-anchor="middle" font-size="9.4" font-weight="700" fill="#1E3A5F">① 分词 Tokenize</text>
  <text x="76" y="50" text-anchor="middle" font-size="8.4" fill="#334155">“天空为什么是蓝色的?”</text>
  <rect x="18" y="60" width="54" height="18" rx="3" fill="#FFF" stroke="#93C5FD"/>
  <text x="45" y="72" text-anchor="middle" font-size="7.6" fill="#1E3A5F">天空 31495</text>
  <rect x="78" y="60" width="56" height="18" rx="3" fill="#FFF" stroke="#93C5FD"/>
  <text x="106" y="72" text-anchor="middle" font-size="7.6" fill="#1E3A5F">蓝色 31909</text>
  <text x="76" y="99" text-anchor="middle" font-size="7.9" fill="#64748B">切分为词元并映射编号</text>
  <text x="76" y="114" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" fill="#0F766E">BPE / SentencePiece</text>

  <line x1="142" y1="70" x2="158" y2="70" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-inf)"/>

  <!-- Step 2 (QA-fixed green pill padding) -->
  <rect x="162" y="14" width="132" height="112" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.3"/>
  <text x="228" y="32" text-anchor="middle" font-size="9.4" font-weight="700" fill="#0F766E">② 查表 Embed</text>
  <text x="228" y="51" text-anchor="middle" font-size="8.3" fill="#334155">按 ID 查词元嵌入表</text>
  <rect x="170" y="60" width="116" height="22" rx="3" fill="#CCFBF1" stroke="#14B8A6"/>
  <text x="228" y="74" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.3" fill="#0F766E">[0.12, -0.45, …, 4096维]</text>
  <text x="228" y="99" text-anchor="middle" font-size="7.9" fill="#64748B">离散符号 → 连续语义向量</text>
  <text x="228" y="114" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" fill="#0F766E">Shape: [Seq, 4096]</text>

  <line x1="294" y1="70" x2="310" y2="70" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-inf)"/>

  <!-- Step 3 -->
  <rect x="314" y="14" width="132" height="112" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.3"/>
  <text x="380" y="32" text-anchor="middle" font-size="9.4" font-weight="700" fill="#1E3A5F">③ 32层计算 Forward</text>
  <rect x="328" y="45" width="104" height="16" rx="3" fill="#DBEAFE" stroke="#60A5FA"/>
  <text x="380" y="56" text-anchor="middle" font-size="7.7" fill="#1E3A5F">Layer 1: Attn + FFN</text>
  <text x="380" y="72" text-anchor="middle" font-size="8.4" fill="#64748B">⋮ 逐层改写表示 ⋮</text>
  <rect x="328" y="78" width="104" height="16" rx="3" fill="#1E3A5F"/>
  <text x="380" y="89" text-anchor="middle" font-size="7.7" fill="#FFF">Layer 32: 深层语义</text>
  <text x="380" y="113" text-anchor="middle" font-size="7.7" fill="#0F766E" font-weight="700">全 67 亿参数参与一次</text>

  <line x1="446" y1="70" x2="462" y2="70" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-inf)"/>

  <!-- Step 4 -->
  <rect x="466" y="14" width="132" height="112" rx="6" fill="#F5F3FF" stroke="#7C3AED" stroke-width="1.3"/>
  <text x="532" y="32" text-anchor="middle" font-size="9.4" font-weight="700" fill="#5B21B6">④ 输出概率 Softmax</text>
  <text x="476" y="53" font-size="8" fill="#334155">因为</text>
  <rect x="502" y="45" width="64" height="10" rx="2" fill="#D97706"/>
  <text x="571" y="53" font-family="{FONT_MONO}" font-size="7.7" font-weight="700" fill="#B45309">41%</text>
  <text x="476" y="70" font-size="8" fill="#334155">这是</text>
  <rect x="502" y="62" width="32" height="10" rx="2" fill="#7C3AED"/>
  <text x="540" y="70" font-family="{FONT_MONO}" font-size="7.7" fill="#5B21B6">17%</text>
  <text x="476" y="87" font-size="8" fill="#334155">天空</text>
  <rect x="502" y="79" width="18" height="10" rx="2" fill="#A78BFA"/>
  <text x="526" y="87" font-family="{FONT_MONO}" font-size="7.7" fill="#64748B">9%</text>
  <text x="532" y="113" text-anchor="middle" font-size="7.8" fill="#64748B">给 32,000 个候选打分</text>

  <line x1="598" y1="70" x2="614" y2="70" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-inf)"/>

  <!-- Step 5 (QA-fixed bottom headroom) -->
  <rect x="618" y="14" width="132" height="112" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.4"/>
  <text x="684" y="32" text-anchor="middle" font-size="9.4" font-weight="700" fill="#B45309">⑤ 采样选词 Sample</text>
  <rect x="640" y="44" width="88" height="25" rx="5" fill="#D97706"/>
  <text x="684" y="60" text-anchor="middle" font-size="10.2" font-weight="700" fill="#FFF">选中「因为」</text>
  <text x="684" y="86" text-anchor="middle" font-size="7.8" fill="#475569">受 Temperature / Top-p</text>
  <text x="684" y="99" text-anchor="middle" font-size="7.8" fill="#475569">与 Top-k 参数控制</text>
  <text x="684" y="114" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" fill="#B45309">直到命中 &lt;/s&gt; (EOS)</text>

  <!-- Autoregressive feedback loop arrow -->
  <path d="M 684 126 L 684 158 L 76 158 L 76 130" fill="none" stroke="#D97706" stroke-width="1.8" stroke-dasharray="6,3" marker-end="url(#arr-loop)"/>
  <rect x="242" y="145" width="276" height="23" rx="11" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="380" y="160" text-anchor="middle" font-size="8.6" font-weight="700" fill="#B45309">自回归循环 Autoregressive Loop：拼回句尾，重复 ①→⑤</text>

  <!-- Bottom note strip -->
  <rect x="10" y="180" width="740" height="38" rx="5" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="24" y="197" font-size="8.6" font-weight="700" fill="#1E3A5F">解码策略速记：</text>
  <text x="110" y="197" font-size="8.4" fill="#334155"><tspan font-weight="700" fill="#0F766E">Temperature → 0</tspan>（冷静确定，适合代码/数学） ｜ <tspan font-weight="700" fill="#B45309">Temperature = 0.7~1.0</tspan>（均衡多样，适合写作）</text>
  <text x="110" y="211" font-size="8.2" fill="#64748B"><tspan font-weight="700" fill="#1E3A5F">Top-p (核采样)</tspan>：只在累计概率达 p（如 0.9）的高概率候选词中抽取，砍掉离谱长尾词。</text>
</svg>'''


def svg_qkvo_attention() -> str:
    """Ch3: QKVO Self-Attention matrix computation flow."""
    return f'''<svg viewBox="0 0 760 212" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-qkv" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
    </marker>
  </defs>

  <rect x="12" y="68" width="78" height="72" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.5"/>
  <text x="51" y="95" text-anchor="middle" font-size="10.2" font-weight="700" fill="#1E3A5F">输入 X</text>
  <text x="51" y="112" text-anchor="middle" font-family="{FONT_MONO}" font-size="8" fill="#475569">[Seq, 4096]</text>
  <text x="51" y="128" text-anchor="middle" font-size="7.6" fill="#64748B">当前层状态</text>

  <path d="M 90 88 L 128 38" stroke="#475569" stroke-width="1.4" marker-end="url(#arr-qkv)"/>
  <line x1="90" y1="104" x2="128" y2="104" stroke="#475569" stroke-width="1.4" marker-end="url(#arr-qkv)"/>
  <path d="M 90 120 L 128 170" stroke="#475569" stroke-width="1.4" marker-end="url(#arr-qkv)"/>

  <rect x="132" y="12" width="142" height="50" rx="5" fill="#EFF4FA" stroke="#2563EB" stroke-width="1.3"/>
  <text x="203" y="30" text-anchor="middle" font-size="9.5" font-weight="700" fill="#1E3A5F">Q = X · W_Q (Query)</text>
  <text x="203" y="46" text-anchor="middle" font-size="8.2" fill="#475569">“我现在想关注什么信息？”</text>

  <rect x="132" y="79" width="142" height="50" rx="5" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.3"/>
  <text x="203" y="97" text-anchor="middle" font-size="9.5" font-weight="700" fill="#0F766E">K = X · W_K (Key)</text>
  <text x="203" y="113" text-anchor="middle" font-size="8.2" fill="#475569">“我身上有哪些匹配标签？”</text>

  <rect x="132" y="146" width="142" height="50" rx="5" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="203" y="164" text-anchor="middle" font-size="9.5" font-weight="700" fill="#B45309">V = X · W_V (Value)</text>
  <text x="203" y="180" text-anchor="middle" font-size="8.2" fill="#475569">“被选中后贡献什么内容？”</text>

  <path d="M 274 37 L 316 60" stroke="#475569" stroke-width="1.4" marker-end="url(#arr-qkv)"/>
  <path d="M 274 104 L 316 82" stroke="#475569" stroke-width="1.4" marker-end="url(#arr-qkv)"/>

  <rect x="320" y="34" width="144" height="74" rx="6" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.4"/>
  <text x="392" y="53" text-anchor="middle" font-size="9.4" font-weight="700" fill="#1E3A5F">相似度打分 &amp; 归一化</text>
  <text x="392" y="71" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" fill="#0F766E" font-weight="700">Softmax(Q·Kᵀ / √d_k)</text>
  <text x="392" y="88" text-anchor="middle" font-size="7.9" fill="#475569">+ 因果掩码 Causal Mask</text>
  <text x="392" y="100" text-anchor="middle" font-size="7.5" fill="#64748B">(只能看前面，不能偷看未来)</text>

  <path d="M 464 71 L 502 100" stroke="#475569" stroke-width="1.4" marker-end="url(#arr-qkv)"/>
  <path d="M 274 171 L 502 128" stroke="#475569" stroke-width="1.4" marker-end="url(#arr-qkv)"/>

  <rect x="506" y="72" width="110" height="78" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="561" y="94" text-anchor="middle" font-size="9.4" font-weight="700" fill="#0F766E">加权汇总</text>
  <text x="561" y="112" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.4" fill="#0F172A">Weights · V</text>
  <text x="561" y="129" text-anchor="middle" font-size="7.9" fill="#475569">32 个头并行</text>
  <text x="561" y="141" text-anchor="middle" font-size="7.5" fill="#64748B">各自专注不同子空间</text>

  <line x1="616" y1="111" x2="636" y2="111" stroke="#475569" stroke-width="1.5" marker-end="url(#arr-qkv)"/>

  <rect x="640" y="64" width="108" height="94" rx="6" fill="#1E3A5F"/>
  <text x="694" y="88" text-anchor="middle" font-size="10" font-weight="700" fill="#FFF">O 投影 W_O</text>
  <text x="694" y="106" text-anchor="middle" font-family="{FONT_MONO}" font-size="8.2" fill="#BFDBFE">Concat · W_O</text>
  <text x="694" y="126" text-anchor="middle" font-size="8.1" fill="#E2E8F0">融合多头结果</text>
  <text x="694" y="141" text-anchor="middle" font-size="8.1" fill="#E2E8F0">映回 4096 维</text>

  <rect x="320" y="172" width="428" height="30" rx="5" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="534" y="191" text-anchor="middle" font-size="8.4" fill="#92400E"><tspan font-weight="700">KV Cache 关键洞察：</tspan>历史 Token 的 <tspan font-weight="700">K、V 向量</tspan>算完即缓存，生成新词时直接复用，省去重复计算！</text>
</svg>'''


def svg_kv_cache_variants() -> str:
    """Ch3: MHA vs GQA vs MQA vs MLA + KV Cache memory scaling."""
    return f'''<svg viewBox="0 0 760 216" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <rect x="10" y="10" width="175" height="130" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.3"/>
  <text x="97" y="28" text-anchor="middle" font-size="9.8" font-weight="700" fill="#1E3A5F">MHA 多头注意力</text>
  <text x="97" y="41" text-anchor="middle" font-size="7.7" fill="#64748B">Llama 2 7B (32Q : 32KV)</text>
  <rect x="24" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="38" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q1</text>
  <rect x="61" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="75" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q2</text>
  <rect x="98" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="112" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q3</text>
  <rect x="135" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="149" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q4</text>
  <line x1="38" y1="68" x2="38" y2="86" stroke="#475569"/><line x1="75" y1="68" x2="75" y2="86" stroke="#475569"/>
  <line x1="112" y1="68" x2="112" y2="86" stroke="#475569"/><line x1="149" y1="68" x2="149" y2="86" stroke="#475569"/>
  <rect x="24" y="86" width="28" height="18" rx="2" fill="#0F766E"/><text x="38" y="98" text-anchor="middle" fill="#FFF" font-size="7.4">KV1</text>
  <rect x="61" y="86" width="28" height="18" rx="2" fill="#0F766E"/><text x="75" y="98" text-anchor="middle" fill="#FFF" font-size="7.4">KV2</text>
  <rect x="98" y="86" width="28" height="18" rx="2" fill="#0F766E"/><text x="112" y="98" text-anchor="middle" fill="#FFF" font-size="7.4">KV3</text>
  <rect x="135" y="86" width="28" height="18" rx="2" fill="#0F766E"/><text x="149" y="98" text-anchor="middle" fill="#FFF" font-size="7.4">KV4</text>
  <text x="97" y="126" text-anchor="middle" font-size="8.4" font-weight="700" fill="#B45309">KV Cache 体积：1× (基线)</text>

  <rect x="198" y="10" width="175" height="130" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.6"/>
  <text x="285" y="28" text-anchor="middle" font-size="9.8" font-weight="700" fill="#0F766E">GQA 分组查询 ★主流</text>
  <text x="285" y="41" text-anchor="middle" font-size="7.7" fill="#64748B">Llama 3 / Qwen (32Q : 8KV)</text>
  <rect x="212" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="226" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q1</text>
  <rect x="249" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="263" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q2</text>
  <rect x="286" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="300" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q3</text>
  <rect x="323" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="337" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q4</text>
  <line x1="226" y1="68" x2="244" y2="86" stroke="#0F766E"/><line x1="263" y1="68" x2="244" y2="86" stroke="#0F766E"/>
  <line x1="300" y1="68" x2="318" y2="86" stroke="#0F766E"/><line x1="337" y1="68" x2="318" y2="86" stroke="#0F766E"/>
  <rect x="222" y="86" width="44" height="18" rx="2" fill="#0F766E"/><text x="244" y="98" text-anchor="middle" fill="#FFF" font-size="7.6">KV 组1</text>
  <rect x="296" y="86" width="44" height="18" rx="2" fill="#0F766E"/><text x="318" y="98" text-anchor="middle" fill="#FFF" font-size="7.6">KV 组2</text>
  <text x="285" y="126" text-anchor="middle" font-size="8.4" font-weight="700" fill="#0F766E">KV Cache：G/H (省 75%)</text>

  <rect x="386" y="10" width="175" height="130" rx="6" fill="#F8FAFC" stroke="#64748B" stroke-width="1.3"/>
  <text x="473" y="28" text-anchor="middle" font-size="9.8" font-weight="700" fill="#334155">MQA 多查询注意力</text>
  <text x="473" y="41" text-anchor="middle" font-size="7.7" fill="#64748B">早期加速方案 (H个Q : 1KV)</text>
  <rect x="400" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="414" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q1</text>
  <rect x="437" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="451" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q2</text>
  <rect x="474" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="488" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q3</text>
  <rect x="511" y="52" width="28" height="16" rx="2" fill="#2563EB"/><text x="525" y="63" text-anchor="middle" fill="#FFF" font-size="8">Q4</text>
  <line x1="414" y1="68" x2="473" y2="86" stroke="#64748B"/><line x1="451" y1="68" x2="473" y2="86" stroke="#64748B"/>
  <line x1="488" y1="68" x2="473" y2="86" stroke="#64748B"/><line x1="525" y1="68" x2="473" y2="86" stroke="#64748B"/>
  <rect x="443" y="86" width="60" height="18" rx="2" fill="#475569"/><text x="473" y="98" text-anchor="middle" fill="#FFF" font-size="7.6">唯一共享 KV</text>
  <text x="473" y="126" text-anchor="middle" font-size="8.4" font-weight="700" fill="#334155">KV Cache：1/H (精度略降)</text>

  <rect x="574" y="10" width="175" height="130" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.4"/>
  <text x="661" y="28" text-anchor="middle" font-size="9.8" font-weight="700" fill="#B45309">MLA 潜在注意力 ★前沿</text>
  <text x="661" y="41" text-anchor="middle" font-size="7.7" fill="#64748B">DeepSeek-V2 / V3 / R1</text>
  <rect x="596" y="52" width="130" height="20" rx="3" fill="#FEF3C7" stroke="#D97706"/>
  <text x="661" y="66" text-anchor="middle" font-size="7.9" fill="#92400E" font-weight="700">低秩压缩成极小潜在向量 c_KV</text>
  <line x1="661" y1="72" x2="661" y2="86" stroke="#D97706" stroke-width="1.5"/>
  <rect x="614" y="86" width="94" height="18" rx="2" fill="#D97706"/>
  <text x="661" y="98" text-anchor="middle" fill="#FFF" font-size="7.6">仅缓存压缩态 c_KV</text>
  <text x="661" y="126" text-anchor="middle" font-size="8.4" font-weight="700" fill="#B45309">KV Cache 狂省 90%+ 且保精度</text>

  <rect x="10" y="152" width="739" height="54" rx="5" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="24" y="171" font-size="8.8" font-weight="700" fill="#1E3A5F">实算案例（7B~8B 模型 · FP16 KV Cache · 单并发）：</text>
  <text x="24" y="190" font-size="8.2" fill="#334155">• <tspan font-weight="700">Llama 2 7B (MHA)</tspan>：单 Token ≈ 512 KB → 4K 上下文占 <tspan font-weight="700" fill="#B45309">2.0 GB</tspan>，若扩到 32K 需 <tspan font-weight="700" fill="#DC2626">16 GB</tspan>！</text>
  <text x="415" y="190" font-size="8.2" fill="#334155">• <tspan font-weight="700" fill="#0F766E">Llama 3 8B (GQA 1/4)</tspan>：单 Token ≈ 128 KB → 32K 仅占 <tspan font-weight="700" fill="#0F766E">4.0 GB</tspan>！</text>
</svg>'''


def svg_training_lifecycle() -> str:
    """Ch4: 4-Stage Training Pipeline + LoRA inset."""
    return f'''<svg viewBox="0 0 760 242" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-tr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E3A5F"/>
    </marker>
  </defs>

  <rect x="10" y="10" width="170" height="126" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.4"/>
  <rect x="10" y="10" width="170" height="24" rx="6" fill="#1E3A5F"/>
  <rect x="10" y="24" width="170" height="10" fill="#1E3A5F"/>
  <text x="95" y="26" text-anchor="middle" fill="#FFF" font-size="9.3" font-weight="700">阶段 1 · 预训练 Pre-training</text>
  <text x="20" y="50" font-size="8.3" fill="#1E3A5F" font-weight="700">数据：2T ~ 15T 互联网语料</text>
  <text x="20" y="66" font-size="8.1" fill="#334155">目标：预测下一个 Token</text>
  <text x="20" y="81" font-size="8.1" fill="#334155">代价：99% 算力投入</text>
  <rect x="20" y="96" width="150" height="30" rx="4" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="95" y="109" text-anchor="middle" font-size="8.4" font-weight="700" fill="#1E3A5F">产出：基座模型 Base</text>
  <text x="95" y="121" text-anchor="middle" font-size="7.5" fill="#64748B">博学但只会“接着往下续写”</text>

  <line x1="180" y1="73" x2="196" y2="73" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-tr)"/>

  <rect x="200" y="10" width="170" height="126" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <rect x="200" y="10" width="170" height="24" rx="6" fill="#0F766E"/>
  <rect x="200" y="24" width="170" height="10" fill="#0F766E"/>
  <text x="285" y="26" text-anchor="middle" fill="#FFF" font-size="9.3" font-weight="700">阶段 2 · 指令微调 SFT</text>
  <text x="210" y="50" font-size="8.3" fill="#0F766E" font-weight="700">数据：十万~百万精选问答对</text>
  <text x="210" y="66" font-size="8.1" fill="#334155">目标：学会听懂人类指令</text>
  <text x="210" y="81" font-size="8.1" fill="#334155">格式：System / User / Asst</text>
  <rect x="210" y="96" width="150" height="30" rx="4" fill="#FFFFFF" stroke="#5EEAD4"/>
  <text x="285" y="109" text-anchor="middle" font-size="8.4" font-weight="700" fill="#0F766E">产出：指令模型 Instruct</text>
  <text x="285" y="121" text-anchor="middle" font-size="7.5" fill="#64748B">能按格式问答、写代码、总结</text>

  <line x1="370" y1="73" x2="386" y2="73" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-tr)"/>

  <rect x="390" y="10" width="170" height="126" rx="6" fill="#F5F3FF" stroke="#7C3AED" stroke-width="1.4"/>
  <rect x="390" y="10" width="170" height="24" rx="6" fill="#7C3AED"/>
  <rect x="390" y="24" width="170" height="10" fill="#7C3AED"/>
  <text x="475" y="26" text-anchor="middle" fill="#FFF" font-size="9.3" font-weight="700">阶段 3 · 偏好对齐 RLHF/DPO</text>
  <text x="400" y="50" font-size="8.3" fill="#5B21B6" font-weight="700">数据：好回答 vs 差回答对比</text>
  <text x="400" y="66" font-size="8.1" fill="#334155">目标：有用、诚实、无害 (HHH)</text>
  <text x="400" y="81" font-size="8.1" fill="#334155">算法：PPO / DPO 直接优化</text>
  <rect x="400" y="96" width="150" height="30" rx="4" fill="#FFFFFF" stroke="#C4B5FD"/>
  <text x="475" y="109" text-anchor="middle" font-size="8.4" font-weight="700" fill="#5B21B6">产出：成熟对话助手 Chat</text>
  <text x="475" y="121" text-anchor="middle" font-size="7.5" fill="#64748B">懂礼貌、拒答风险、语气自然</text>

  <line x1="560" y1="73" x2="576" y2="73" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-tr)"/>

  <rect x="580" y="10" width="170" height="126" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.6"/>
  <rect x="580" y="10" width="170" height="24" rx="6" fill="#D97706"/>
  <rect x="580" y="24" width="170" height="10" fill="#D97706"/>
  <text x="665" y="26" text-anchor="middle" fill="#FFF" font-size="9.3" font-weight="700">阶段 4 · 推理强化 RLVR ★</text>
  <text x="590" y="50" font-size="8.3" fill="#B45309" font-weight="700">数据：可验证数学/代码/逻辑题</text>
  <text x="590" y="66" font-size="8.1" fill="#334155">算法：GRPO 等可验证奖励强化</text>
  <text x="590" y="81" font-size="8.1" fill="#334155">涌现：自我反思、回溯验算</text>
  <rect x="590" y="96" width="150" height="30" rx="4" fill="#FFFFFF" stroke="#F59E0B"/>
  <text x="665" y="109" text-anchor="middle" font-size="8.4" font-weight="700" fill="#B45309">产出：慢思考推理模型</text>
  <text x="665" y="121" text-anchor="middle" font-size="7.5" fill="#64748B">o3 / DeepSeek-R1 / Qwen3 思考</text>

  <!-- LoRA Inset -->
  <rect x="10" y="150" width="740" height="82" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="24" y="169" font-size="9.3" font-weight="700" fill="#1E3A5F">高效微调插图 · LoRA (Low-Rank Adaptation) 原理：不改原权重，只外挂“轻量补丁”</text>
  <rect x="24" y="180" width="150" height="40" rx="4" fill="#DBEAFE" stroke="#1E3A5F"/>
  <text x="99" y="197" text-anchor="middle" font-size="8.8" font-weight="700" fill="#1E3A5F">冻结原权重 W (Frozen)</text>
  <text x="99" y="212" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.9" fill="#475569">4096 × 4096 = 1,677万参数</text>
  <text x="188" y="205" font-size="14" font-weight="700" fill="#0F766E">+</text>
  <rect x="206" y="183" width="66" height="34" rx="4" fill="#CCFBF1" stroke="#0F766E"/>
  <text x="239" y="198" text-anchor="middle" font-family="{FONT_MONO}" font-size="8" font-weight="700" fill="#0F766E">A (4096×16)</text>
  <text x="239" y="211" text-anchor="middle" font-size="7.4" fill="#475569">可训练</text>
  <text x="281" y="204" font-size="12" font-weight="700" fill="#0F766E">×</text>
  <rect x="294" y="183" width="66" height="34" rx="4" fill="#CCFBF1" stroke="#0F766E"/>
  <text x="327" y="198" text-anchor="middle" font-family="{FONT_MONO}" font-size="8" font-weight="700" fill="#0F766E">B (16×4096)</text>
  <text x="327" y="211" text-anchor="middle" font-size="7.4" fill="#475569">可训练</text>

  <text x="378" y="194" font-size="8.5" fill="#0F766E" font-weight="700">→ 仅训练 13 万参数（不到原来的 1%）！</text>
  <text x="378" y="210" font-size="8.2" fill="#475569">• <tspan font-weight="700">QLoRA</tspan>：先将 W 量化到 4-bit 再挂 LoRA，消费级单卡即可微调 7B~14B 模型。</text>
  <text x="378" y="224" font-size="8.1" fill="#B45309">• 工程铁律：优先 Prompt → 再上 RAG → 仅在风格/格式/垂直领域固定时才微调。</text>
</svg>'''


def svg_model_taxonomy() -> str:
    """Ch5: Modern LLM Taxonomy Landscape."""
    return f'''<svg viewBox="0 0 760 220" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <text x="380" y="16" text-anchor="middle" font-size="10.8" font-weight="700" fill="#1E3A5F">主流大模型能力分类全景图（Taxonomy of Modern Foundation Models）</text>

  <rect x="12" y="26" width="236" height="84" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.3"/>
  <text x="24" y="44" font-size="9.8" font-weight="700" fill="#1E3A5F">1. 基座模型 Base Model</text>
  <text x="24" y="60" font-size="8.2" fill="#334155">纯预训练产物，擅长文本续写，适合作为</text>
  <text x="24" y="73" font-size="8.2" fill="#334155">二次微调（SFT/LoRA）的原材料底座。</text>
  <text x="24" y="98" font-family="{FONT_MONO}" font-size="7.7" fill="#0F766E">代表：Llama-3-Base · Qwen3-Base</text>

  <rect x="262" y="26" width="236" height="84" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="274" y="44" font-size="9.8" font-weight="700" fill="#0F766E">2. 通用对话 Instruct / Chat</text>
  <text x="274" y="60" font-size="8.2" fill="#334155">经指令与偏好对齐，响应快（快思考），</text>
  <text x="274" y="73" font-size="8.2" fill="#334155">覆盖问答、总结、翻译、常规写作与客服。</text>
  <text x="274" y="98" font-family="{FONT_MONO}" font-size="7.7" fill="#1E3A5F">代表：GPT-4o/5 · Claude · Qwen-Instruct</text>

  <rect x="512" y="26" width="236" height="84" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.5"/>
  <text x="524" y="44" font-size="9.8" font-weight="700" fill="#B45309">3. 深度推理 Reasoning ★前沿</text>
  <text x="524" y="60" font-size="8.2" fill="#334155">输出前先生成隐式/显式思维链（CoT），</text>
  <text x="524" y="73" font-size="8.2" fill="#334155">以时间换精度，强于数学、复杂代码、规划。</text>
  <text x="524" y="98" font-family="{FONT_MONO}" font-size="7.7" fill="#B45309">代表：DeepSeek-R1 · Gemini · o3 / QwQ</text>

  <rect x="12" y="122" width="236" height="86" rx="6" fill="#F5F3FF" stroke="#7C3AED" stroke-width="1.3"/>
  <text x="24" y="140" font-size="9.8" font-weight="700" fill="#5B21B6">4. 多模态 / 全模态 VLM &amp; Omni</text>
  <text x="24" y="156" font-size="8.2" fill="#334155">原生打通文本、图像、音频、视频理解与</text>
  <text x="24" y="169" font-size="8.2" fill="#334155">实时语音交互（如看图写代码、读 PDF）。</text>
  <text x="24" y="195" font-family="{FONT_MONO}" font-size="7.7" fill="#5B21B6">代表：Gemini · Qwen-VL/Omni · GPT-Omni</text>

  <rect x="262" y="122" width="236" height="86" rx="6" fill="#F8FAFC" stroke="#475569" stroke-width="1.3"/>
  <text x="274" y="140" font-size="9.8" font-weight="700" fill="#334155">5. 向量与重排 Embed &amp; Reranker</text>
  <text x="274" y="156" font-size="8.2" fill="#334155">不生成文字，而是把句子压缩为语义向量，</text>
  <text x="274" y="169" font-size="8.2" fill="#334155">用于 RAG 知识库检索、去重与相似度精排。</text>
  <text x="274" y="195" font-family="{FONT_MONO}" font-size="7.7" fill="#475569">代表：BGE-M3 · Qwen3-Embedding · Jina</text>

  <rect x="512" y="122" width="236" height="86" rx="6" fill="#FFF1F2" stroke="#BE123C" stroke-width="1.3"/>
  <text x="524" y="140" font-size="9.8" font-weight="700" fill="#9F1239">6. 端侧与垂直专家 SLM / Specialist</text>
  <text x="524" y="156" font-size="8.2" fill="#334155">1B~9B 轻量端侧模型（手机/笔电离线），</text>
  <text x="524" y="169" font-size="8.2" fill="#334155">以及专用代码、生图（Diffusion）、ASR/TTS。</text>
  <text x="524" y="195" font-family="{FONT_MONO}" font-size="7.7" fill="#9F1239">代表：Gemma · Phi · Qwen-Coder · Flux</text>
</svg>'''


def svg_eval_framework() -> str:
    """Ch6: 4-Pillar Model Evaluation Framework (QA-fixed Pareto curve & label clearance)."""
    return f'''<svg viewBox="0 0 760 220" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <text x="200" y="17" text-anchor="middle" font-size="10.6" font-weight="700" fill="#1E3A5F">科学评测四层漏斗（从公榜初筛到业务定型）</text>

  <rect x="14" y="27" width="372" height="38" rx="5" fill="#EFF4FA" stroke="#1E3A5F"/>
  <text x="26" y="43" font-size="9.1" font-weight="700" fill="#1E3A5F">L1 · 人类盲测综合榜（看大方向与真实体感）</text>
  <text x="26" y="57" font-size="8" fill="#475569">LMArena (Chatbot Arena Elo) · 避免纯刷题模型的“高分低能”</text>

  <rect x="14" y="73" width="372" height="38" rx="5" fill="#F0FDFA" stroke="#0F766E"/>
  <text x="26" y="89" font-size="9.1" font-weight="700" fill="#0F766E">L2 · 垂直能力基准（按你的核心任务对号入座）</text>
  <text x="26" y="103" font-size="8" fill="#475569">代码 SWE-bench · 科学 GPQA · 数学 AIME · 工具 BFCL · 长文 RULER</text>

  <rect x="14" y="119" width="372" height="38" rx="5" fill="#FFFBEB" stroke="#D97706"/>
  <text x="26" y="135" font-size="9.1" font-weight="700" fill="#B45309">L3 · 效率与成本象限（Artificial Analysis 帕累托前沿）</text>
  <text x="26" y="149" font-size="8" fill="#475569">对比 智力分数 vs 吐字速度 (tok/s) vs 首字延迟 (TTFT) vs 显存/价格</text>

  <rect x="14" y="165" width="372" height="42" rx="5" fill="#1E3A5F"/>
  <text x="26" y="182" font-size="9.1" font-weight="700" fill="#FFFFFF">L4 · 私有“黄金自测集” Golden Eval Set（最终拍板！）</text>
  <text x="26" y="197" font-size="8" fill="#BFDBFE">20~50 道真实业务题 + 盲测对比 + 量化前后复测（防掉点）</text>

  <!-- Right: Pareto Frontier Chart (QA-fixed clean clearance between curve & text) -->
  <rect x="408" y="12" width="340" height="196" rx="7" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="578" y="31" text-anchor="middle" font-size="10" font-weight="700" fill="#1E3A5F">选型决策象限：质量 vs 推理速度</text>

  <line x1="450" y1="176" x2="728" y2="176" stroke="#334155" stroke-width="1.3"/>
  <line x1="450" y1="176" x2="450" y2="44" stroke="#334155" stroke-width="1.3"/>
  <text x="589" y="195" text-anchor="middle" font-size="8.2" fill="#475569">吞吐速度 / 性价比（tok/s ↑ 或 成本 ↓）→</text>
  <text x="428" y="112" text-anchor="middle" font-size="8.2" fill="#475569" transform="rotate(-90 428 112)">综合智能质量 ↑</text>

  <!-- Smooth Pareto curve routed cleanly through the 3 points without touching labels -->
  <path d="M 484 74 Q 588 86 688 136" fill="none" stroke="#0F766E" stroke-width="1.8" stroke-dasharray="5,3"/>
  <text x="646" y="72" font-size="7.9" font-weight="700" fill="#0F766E">帕累托前沿</text>
  <text x="646" y="84" font-size="7.3" fill="#0F766E">(最优性价比带)</text>

  <!-- Point 1: Flagship (Label placed cleanly ABOVE the curve) -->
  <circle cx="484" cy="74" r="5.5" fill="#1E3A5F"/>
  <text x="495" y="57" font-size="8.1" font-weight="700" fill="#1E3A5F">旗舰推理 / 大 Dense</text>
  <text x="495" y="68" font-size="7.3" fill="#64748B">质量顶尖，速度较慢</text>

  <!-- Point 2: Sweet spot MoE (Label cleanly below-left with wide clearance) -->
  <circle cx="590" cy="97" r="6" fill="#0F766E"/>
  <text x="518" y="119" font-size="8.1" font-weight="700" fill="#0F766E">中型 MoE / 8-bit 甜点 ★</text>

  <!-- Point 3: Edge Q4 -->
  <circle cx="688" cy="136" r="5.5" fill="#D97706"/>
  <text x="620" y="156" font-size="8.1" font-weight="700" fill="#B45309">端侧 7B~9B Q4 / Flash</text>
  <text x="620" y="167" font-size="7.3" fill="#64748B">极速低成本，高并发主力</text>

  <!-- Dominated zone -->
  <circle cx="486" cy="152" r="4.8" fill="#CBD5E1" stroke="#94A3B8"/>
  <text x="496" y="155" font-size="7.5" fill="#94A3B8">低效淘汰区（慢且弱）</text>
</svg>'''


def svg_quantization_pipeline() -> str:
    """Ch7: Affine Quantization math visual (QA-fixed INT4 '0' alignment & Per-Group backdrop pill)."""
    return f'''<svg viewBox="0 0 760 222" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <rect x="10" y="8" width="740" height="84" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="24" y="26" font-size="9.6" font-weight="700" fill="#1E3A5F">量化数学本质：把连续小数“压缩映射”到有限整数刻度</text>
  <text x="435" y="26" font-family="{FONT_MONO}" font-size="8.8" font-weight="700" fill="#0F766E">Q(x) = clamp( round(x / s + z), q_min, q_max )</text>

  <text x="24" y="50" font-size="8.4" font-weight="700" fill="#334155">FP16 原始范围</text>
  <line x1="120" y1="47" x2="380" y2="47" stroke="#1E3A5F" stroke-width="3"/>
  <circle cx="152" cy="47" r="3.5" fill="#DC2626"/>
  <circle cx="215" cy="47" r="3.5" fill="#DC2626"/>
  <circle cx="276" cy="47" r="3.5" fill="#DC2626"/>
  <circle cx="352" cy="47" r="3.5" fill="#DC2626"/>
  <text x="120" y="62" font-family="{FONT_MONO}" font-size="7.4" fill="#64748B">-1.20</text>
  <text x="242" y="62" font-family="{FONT_MONO}" font-size="7.4" fill="#64748B">0.00</text>
  <text x="358" y="62" font-family="{FONT_MONO}" font-size="7.4" fill="#64748B">+1.80</text>

  <text x="416" y="50" text-anchor="middle" font-size="8.8" font-weight="700" fill="#0F766E">÷ s + z →</text>
  <text x="416" y="63" text-anchor="middle" font-size="7.4" fill="#64748B">(scale &amp; zero)</text>

  <!-- INT4 Grid: 8 cells of 24px (540..732); place '0' cleanly INSIDE cell [636..660] at x=648 (no line strike!) -->
  <text x="462" y="50" font-size="8.4" font-weight="700" fill="#B45309">INT4 (16 档)</text>
  <rect x="540" y="36" width="192" height="22" rx="3" fill="#FFFBEB" stroke="#D97706"/>
  <line x1="564" y1="36" x2="564" y2="58" stroke="#F59E0B"/>
  <line x1="588" y1="36" x2="588" y2="58" stroke="#F59E0B"/>
  <line x1="612" y1="36" x2="612" y2="58" stroke="#F59E0B"/>
  <line x1="636" y1="36" x2="636" y2="58" stroke="#F59E0B"/>
  <line x1="660" y1="36" x2="660" y2="58" stroke="#F59E0B"/>
  <line x1="684" y1="36" x2="684" y2="58" stroke="#F59E0B"/>
  <line x1="708" y1="36" x2="708" y2="58" stroke="#F59E0B"/>
  <text x="552" y="50" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" fill="#92400E">-8</text>
  <text x="648" y="50" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" font-weight="700" fill="#92400E">0</text>
  <text x="720" y="50" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.5" fill="#92400E">+7</text>

  <text x="24" y="81" font-size="8.1" fill="#475569">误差来源：小数被四舍五入进最近整数格子。若整张大矩阵共用一个 <tspan font-family="{FONT_MONO}">s</tspan>，极端异常值（Outlier）会拉垮全盘精度 → 需<tspan font-weight="700" fill="#0F766E">分组量化 Per-Group</tspan>。</text>

  <!-- Bottom Left: 3 Objects -->
  <rect x="10" y="104" width="380" height="108" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.3"/>
  <text x="24" y="123" font-size="9.4" font-weight="700" fill="#1E3A5F">三个量化对象（切勿混为一谈）</text>
  <rect x="22" y="132" width="110" height="68" rx="4" fill="#FFFFFF" stroke="#1E3A5F"/>
  <text x="77" y="149" text-anchor="middle" font-size="9.3" font-weight="700" fill="#1E3A5F">W · 权重</text>
  <text x="77" y="165" text-anchor="middle" font-size="7.9" fill="#475569">静态模型参数</text>
  <text x="77" y="179" text-anchor="middle" font-size="7.9" fill="#0F766E" font-weight="700">INT4 / INT8 / FP8</text>
  <text x="77" y="192" text-anchor="middle" font-size="7.3" fill="#64748B">最常见压缩目标</text>

  <rect x="144" y="132" width="110" height="68" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <text x="199" y="149" text-anchor="middle" font-size="9.3" font-weight="700" fill="#0F766E">A · 激活值</text>
  <text x="199" y="165" text-anchor="middle" font-size="7.9" fill="#475569">前向中间张量</text>
  <text x="199" y="179" text-anchor="middle" font-size="7.9" fill="#0F766E" font-weight="700">FP16 / FP8 / W8A8</text>
  <text x="199" y="192" text-anchor="middle" font-size="7.3" fill="#64748B">异常值多，较难量化</text>

  <rect x="266" y="132" width="112" height="68" rx="4" fill="#FFFFFF" stroke="#D97706"/>
  <text x="322" y="149" text-anchor="middle" font-size="9.3" font-weight="700" fill="#B45309">KV Cache</text>
  <text x="322" y="165" text-anchor="middle" font-size="7.9" fill="#475569">随长度并发线性涨</text>
  <text x="322" y="179" text-anchor="middle" font-size="7.9" fill="#B45309" font-weight="700">KV INT8 / KV FP8</text>
  <text x="322" y="192" text-anchor="middle" font-size="7.3" fill="#64748B">长上下文救命稻草</text>

  <!-- Bottom Right: Granularity (QA-fixed opaque backdrop pills so grid lines never slice text) -->
  <rect x="404" y="104" width="346" height="108" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.3"/>
  <text x="418" y="123" font-size="9.4" font-weight="700" fill="#0F766E">三种量化粒度（共享 scale 的范围）</text>

  <rect x="418" y="134" width="96" height="50" rx="4" fill="#DBEAFE" stroke="#1E3A5F"/>
  <text x="466" y="156" text-anchor="middle" font-size="8.4" font-weight="700" fill="#1E3A5F">Per-Tensor</text>
  <text x="466" y="171" text-anchor="middle" font-size="7.5" fill="#475569">整块共用 1 个 s</text>
  <text x="466" y="199" text-anchor="middle" font-size="7.7" fill="#64748B">精度最低</text>

  <rect x="528" y="134" width="96" height="50" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <rect x="529" y="135" width="94" height="12" fill="#CCFBF1"/><rect x="529" y="147" width="94" height="12" fill="#99F6E4"/>
  <rect x="529" y="159" width="94" height="12" fill="#CCFBF1"/><rect x="529" y="171" width="94" height="12" fill="#99F6E4"/>
  <rect x="538" y="150" width="76" height="18" rx="3" fill="#FFFFFF" stroke="#0F766E" stroke-width="0.7"/>
  <text x="576" y="162" text-anchor="middle" font-size="8.2" font-weight="700" fill="#0F172A">Per-Channel</text>
  <text x="576" y="199" text-anchor="middle" font-size="7.7" fill="#0F766E">每行独立 s</text>

  <rect x="638" y="134" width="98" height="50" rx="4" fill="#FFFBEB" stroke="#D97706" stroke-width="1.4"/>
  <line x1="670" y1="134" x2="670" y2="184" stroke="#FCD34D"/><line x1="704" y1="134" x2="704" y2="184" stroke="#FCD34D"/>
  <line x1="638" y1="151" x2="736" y2="151" stroke="#FCD34D"/><line x1="638" y1="167" x2="736" y2="167" stroke="#FCD34D"/>
  <rect x="647" y="150" width="80" height="18" rx="3" fill="#FFFBEB" stroke="#D97706" stroke-width="0.8"/>
  <text x="687" y="162" text-anchor="middle" font-size="8.2" font-weight="700" fill="#92400E">Per-Group ★</text>
  <text x="687" y="199" text-anchor="middle" font-size="7.7" font-weight="700" fill="#B45309">每64/128个一组</text>
</svg>'''


def svg_prefill_decode_mtp() -> str:
    """Ch7: Prefill vs Decode + MTP + Hardware Bandwidth chart (QA-fixed column gap)."""
    return f'''<svg viewBox="0 0 760 228" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-pd" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
  </defs>

  <rect x="10" y="10" width="234" height="120" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.5"/>
  <rect x="10" y="10" width="234" height="25" rx="6" fill="#1E3A5F"/>
  <rect x="10" y="25" width="234" height="10" fill="#1E3A5F"/>
  <text x="127" y="27" text-anchor="middle" fill="#FFF" font-size="9.8" font-weight="700">1. Prefill 预填充（并行读题）</text>
  <text x="22" y="52" font-size="8.3" fill="#1E3A5F" font-weight="700">• 一次并行吞下全部 Prompt (2K~200K)</text>
  <text x="22" y="68" font-size="8.2" fill="#334155">• 算出所有历史 KV Cache + 第 1 个字</text>
  <text x="22" y="84" font-size="8.2" fill="#B45309" font-weight="700">• 瓶颈：计算密集型 (Compute-bound)</text>
  <rect x="22" y="95" width="210" height="25" rx="4" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="127" y="111" text-anchor="middle" font-size="8.1" font-weight="700" fill="#1E3A5F">指标：TTFT 首字延迟 ｜ NVIDIA 独显强项</text>

  <line x1="244" y1="70" x2="262" y2="70" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-pd)"/>

  <rect x="266" y="10" width="234" height="120" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <rect x="266" y="10" width="234" height="25" rx="6" fill="#0F766E"/>
  <rect x="266" y="25" width="234" height="10" fill="#0F766E"/>
  <text x="383" y="27" text-anchor="middle" fill="#FFF" font-size="9.8" font-weight="700">2. Decode 解码（逐字吐字）</text>
  <text x="278" y="52" font-size="8.3" fill="#0F766E" font-weight="700">• 每次只算 1 个新 Token，复用 KV Cache</text>
  <text x="278" y="68" font-size="8.2" fill="#334155">• GPU 算力吃不满，全在等权重从内存搬来</text>
  <text x="278" y="84" font-size="8.2" fill="#B45309" font-weight="700">• 瓶颈：带宽密集型 (Memory-bound)</text>
  <rect x="278" y="95" width="210" height="25" rx="4" fill="#FFFFFF" stroke="#5EEAD4"/>
  <text x="383" y="111" text-anchor="middle" font-size="8.1" font-weight="700" fill="#0F766E">指标：TPS 吐字速度 ｜ 高带宽统一内存占优</text>

  <line x1="500" y1="70" x2="518" y2="70" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-pd)"/>

  <rect x="522" y="10" width="228" height="120" rx="6" fill="#FFFBEB" stroke="#D97706" stroke-width="1.5"/>
  <rect x="522" y="10" width="228" height="25" rx="6" fill="#D97706"/>
  <rect x="522" y="25" width="228" height="10" fill="#D97706"/>
  <text x="636" y="27" text-anchor="middle" fill="#FFF" font-size="9.8" font-weight="700">3. MTP / 投机采样加速 ★</text>
  <text x="534" y="51" font-size="8.2" fill="#92400E" font-weight="700">破局思路：拿过剩算力换内存带宽！</text>
  <text x="534" y="67" font-size="8.1" fill="#334155">① 轻量草稿头快猜后面 2~5 个字</text>
  <text x="534" y="82" font-size="8.1" fill="#334155">② 主模型搬运 1 次权重，并行验算全对</text>
  <rect x="534" y="95" width="204" height="25" rx="4" fill="#FFFFFF" stroke="#F59E0B"/>
  <text x="636" y="111" text-anchor="middle" font-size="8.1" font-weight="700" fill="#B45309">实测：16 → 60~82 tok/s（零精度损失）</text>

  <!-- Bottom Bandwidth Comparison Chart (QA-fixed clean 2-column separation) -->
  <rect x="10" y="142" width="740" height="78" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="24" y="160" font-size="9" font-weight="700" fill="#1E3A5F">常见硬件内存/显存带宽量级对比（直接决定单用户 Decode 吐字上限 ≈ 带宽 ÷ 激活权重）</text>

  <!-- Left Column (x=24..445) -->
  <text x="24" y="180" font-size="8" fill="#334155">普通 PC 双通道 DDR5</text>
  <rect x="150" y="171" width="38" height="11" rx="2" fill="#94A3B8"/>
  <text x="194" y="180" font-family="{FONT_MONO}" font-size="7.8" fill="#475569">60–90 GB/s (纯CPU慢)</text>

  <text x="24" y="197" font-size="8" fill="#334155">Apple M5 基础版</text>
  <rect x="150" y="188" width="68" height="11" rx="2" fill="#0F766E"/>
  <text x="224" y="197" font-family="{FONT_MONO}" font-size="7.8" fill="#0F766E">153 GB/s (7B-Q4 ≈ 25–30 tok/s)</text>

  <text x="24" y="213" font-size="8" fill="#334155">消费独显 (4060Ti–5090)</text>
  <rect x="150" y="204" width="122" height="11" rx="2" fill="#2563EB"/>
  <text x="278" y="213" font-family="{FONT_MONO}" font-size="7.8" fill="#1E3A5F">288–1792 GB/s (强Prefill)</text>

  <!-- Subtle vertical divider between columns -->
  <line x1="464" y1="168" x2="464" y2="215" stroke="#E2E8F0" stroke-width="1"/>

  <!-- Right Column (x=478..740) -->
  <text x="478" y="180" font-size="8" fill="#334155">Apple M5 Max</text>
  <rect x="572" y="171" width="84" height="11" rx="2" fill="#0F766E"/>
  <text x="662" y="180" font-family="{FONT_MONO}" font-size="7.8" fill="#0F766E">460–614 GB/s</text>

  <text x="478" y="197" font-size="8" fill="#334155">M5 Ultra Studio</text>
  <rect x="572" y="188" width="118" height="11" rx="2" fill="#1E3A5F"/>
  <text x="696" y="197" font-family="{FONT_MONO}" font-size="7.8" font-weight="700" fill="#1E3A5F">1.2 TB/s</text>

  <text x="478" y="213" font-size="8" fill="#334155">NVIDIA H100/H200</text>
  <rect x="572" y="204" width="162" height="11" rx="2" fill="#D97706"/>
  <text x="653" y="213" text-anchor="middle" font-family="{FONT_MONO}" font-size="7.6" font-weight="700" fill="#FFF">3.35–4.8 TB/s</text>
</svg>'''


def svg_agent_stack() -> str:
    """Ch8: Modern LLM Engineering Stack."""
    return f'''<svg viewBox="0 0 760 220" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <text x="380" y="16" text-anchor="middle" font-size="10.6" font-weight="700" fill="#1E3A5F">现代大模型应用工程技术栈（从底层硬件到自主智能体）</text>

  <rect x="20" y="26" width="720" height="33" rx="5" fill="#FFFBEB" stroke="#D97706" stroke-width="1.4"/>
  <text x="34" y="46" font-size="9.3" font-weight="700" fill="#B45309">L5 · 智能体与业务编排 Agentic Layer</text>
  <text x="275" y="46" font-size="8.4" fill="#334155">规划 Plan · 工具调用 Tool Use · 多 Agent 协作 · Coding / Computer Use · 人机协同闭环</text>

  <rect x="20" y="66" width="720" height="33" rx="5" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="34" y="86" font-size="9.3" font-weight="700" fill="#0F766E">L4 · 上下文工程 Context &amp; MCP</text>
  <text x="275" y="86" font-size="8.4" fill="#334155">Prompt 模板 · RAG（Embedding + 向量库 + Rerank）· 长期记忆 · <tspan font-weight="700" fill="#0F766E">MCP 统一工具协议</tspan></text>

  <rect x="20" y="106" width="720" height="33" rx="5" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.3"/>
  <text x="34" y="126" font-size="9.3" font-weight="700" fill="#1E3A5F">L3 · 服务网关与接口 Serving &amp; API</text>
  <text x="275" y="126" font-size="8.4" fill="#334155">OpenAI / Anthropic 兼容端点 · 模型路由（端云协同）· 限流监控 · 面向 Agent 的 <tspan font-family="{FONT_MONO}" font-weight="700">API.md</tspan></text>

  <rect x="20" y="146" width="720" height="33" rx="5" fill="#F5F3FF" stroke="#7C3AED" stroke-width="1.3"/>
  <text x="34" y="166" font-size="9.3" font-weight="700" fill="#5B21B6">L2 · 模型权重与推理引擎 Engine</text>
  <text x="275" y="166" font-size="8.4" fill="#334155">本地：<tspan font-family="{FONT_MONO}">llama.cpp / Ollama / MLX Serve</tspan> ｜ 生产：<tspan font-family="{FONT_MONO}">vLLM / SGLang</tspan>（PagedAttention / FP8 / MTP）</text>

  <rect x="20" y="186" width="720" height="27" rx="5" fill="#1E3A5F"/>
  <text x="34" y="203" font-size="9" font-weight="700" fill="#FFFFFF">L1 · 算力与存储底座 Hardware</text>
  <text x="275" y="203" font-size="8.2" fill="#BFDBFE">NVIDIA GPU (CUDA/NVLink) ｜ Apple Silicon 统一内存 (Metal/雷雳5) ｜ 高速散热 NVMe SSD</text>
</svg>'''
