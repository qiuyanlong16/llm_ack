"""
Publication-grade, ink-friendly vector SVG diagrams for
《AI 部署硬件识卡与避坑指南》.
All SVGs use viewBox width=760 and follow the exact visual palette of the companion LLM guide.
"""

FONT_SANS = "'Noto Sans SC', 'Noto Sans', 'Microsoft YaHei', sans-serif"
FONT_MONO = "'Consolas', 'Courier New', monospace"


def svg_hw_cover_hero() -> str:
    """Cover visual: From a confusing parts list -> 4-pillar hardware mental model -> paper benchmark."""
    return f'''<svg viewBox="0 0 760 220" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-hwc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
  </defs>

  <!-- Card 1: GPU -->
  <rect x="10" y="20" width="164" height="178" rx="8" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.6"/>
  <rect x="10" y="20" width="164" height="30" rx="8" fill="#1E3A5F"/>
  <rect x="10" y="38" width="164" height="12" fill="#1E3A5F"/>
  <text x="92" y="40" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">1. 显卡识卡 GPU</text>
  <rect x="21" y="62" width="142" height="34" rx="4" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="92" y="77" text-anchor="middle" fill="#1E3A5F" font-size="9.5" font-weight="700">N 卡 · CUDA 霸主</text>
  <text x="92" y="90" text-anchor="middle" fill="#475569" font-size="8.0">RTX 消费 / P100·A100 计算卡</text>
  <rect x="21" y="103" width="142" height="34" rx="4" fill="#FEF2F2" stroke="#FCA5A5"/>
  <text x="92" y="118" text-anchor="middle" fill="#991B1B" font-size="9.5" font-weight="700">A 卡 · 大显存性价比</text>
  <text x="92" y="131" text-anchor="middle" fill="#64748B" font-size="8.0">RX / MI300 · ROCm 生态差异</text>
  <rect x="21" y="144" width="142" height="42" rx="4" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="92" y="160" text-anchor="middle" fill="#0F766E" font-size="9.2" font-weight="700">Apple 统一内存 / I 卡</text>
  <text x="92" y="175" text-anchor="middle" fill="#475569" font-size="8.0">容量 · 带宽 · 架构精度铁三角</text>

  <line x1="177" y1="109" x2="199" y2="109" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-hwc)"/>

  <!-- Card 2: CPU & Platform -->
  <rect x="203" y="20" width="164" height="178" rx="8" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.6"/>
  <rect x="203" y="20" width="164" height="30" rx="8" fill="#0F766E"/>
  <rect x="203" y="38" width="164" height="12" fill="#0F766E"/>
  <text x="285" y="40" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">2. CPU 与整机平台</text>
  <rect x="214" y="62" width="142" height="34" rx="4" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="285" y="77" text-anchor="middle" fill="#0F766E" font-size="9.5" font-weight="700">酷睿/锐龙 vs 至强/霄龙</text>
  <text x="285" y="90" text-anchor="middle" fill="#475569" font-size="8.0">PCIe 通道数 &amp; 内存通道带宽</text>
  <rect x="214" y="103" width="142" height="34" rx="4" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="285" y="118" text-anchor="middle" fill="#1E3A5F" font-size="9.5" font-weight="700">主板 / DDR3·4·5 / NVMe</text>
  <text x="285" y="131" text-anchor="middle" fill="#475569" font-size="8.0">X99 魔改 · ECC 条 · 亮机卡</text>
  <rect x="214" y="144" width="142" height="42" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="285" y="160" text-anchor="middle" fill="#92400E" font-size="9.2" font-weight="700">电源 &amp; 散热保命红线</text>
  <text x="285" y="175" text-anchor="middle" fill="#64748B" font-size="8.0">计算卡无风扇改涡轮 · 防炸电源</text>

  <line x1="370" y1="109" x2="392" y2="109" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-hwc)"/>

  <!-- Card 3: Paper Benchmark -->
  <rect x="396" y="20" width="164" height="178" rx="8" fill="#FFFFFF" stroke="#B45309" stroke-width="1.6"/>
  <rect x="396" y="20" width="164" height="30" rx="8" fill="#B45309"/>
  <rect x="396" y="38" width="164" height="12" fill="#B45309"/>
  <text x="478" y="40" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">3. 纸面验机五步法</text>
  <text x="408" y="72" fill="#1E3A5F" font-size="9.0" font-weight="700">① 显存容量：装不装得下？</text>
  <text x="408" y="92" fill="#0F766E" font-size="9.0" font-weight="700">② 显存带宽：吐字快不快？</text>
  <text x="408" y="112" fill="#B45309" font-size="9.0" font-weight="700">③ 架构精度：框架跑不跑？</text>
  <text x="408" y="132" fill="#334155" font-size="9.0" font-weight="700">④ PCIe 互联：加载卡不卡？</text>
  <text x="408" y="152" fill="#991B1B" font-size="9.0" font-weight="700">⑤ 木桶短板：电源散热扛得住？</text>
  <rect x="407" y="162" width="142" height="24" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="478" y="178" text-anchor="middle" fill="#92400E" font-size="8.4" font-weight="700">附：1200元 P100 真单解剖</text>

  <line x1="563" y1="109" x2="585" y2="109" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-hwc)"/>

  <!-- Card 4: OS & Deployment -->
  <rect x="589" y="20" width="161" height="178" rx="8" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.6"/>
  <rect x="589" y="20" width="161" height="30" rx="8" fill="#1E3A5F"/>
  <rect x="589" y="38" width="161" height="12" fill="#1E3A5F"/>
  <text x="669" y="40" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">4. Win vs Linux 实战</text>
  <rect x="600" y="62" width="139" height="36" rx="4" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="669" y="77" text-anchor="middle" fill="#1E3A5F" font-size="9.2" font-weight="700">Windows / WSL2</text>
  <text x="669" y="91" text-anchor="middle" fill="#475569" font-size="8.0">WDDM 共享显存 · 日常方便</text>
  <rect x="600" y="106" width="139" height="36" rx="4" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="669" y="121" text-anchor="middle" fill="#0F766E" font-size="9.2" font-weight="700">Linux (Ubuntu Server)</text>
  <text x="669" y="135" text-anchor="middle" fill="#475569" font-size="8.0">vLLM · ROCm · 无头卡零折腾</text>
  <rect x="600" y="150" width="139" height="36" rx="4" fill="#F1F5F9" stroke="#94A3B8"/>
  <text x="669" y="165" text-anchor="middle" fill="#334155" font-size="8.8" font-weight="700">收货验机 5 条命令</text>
  <text x="669" y="179" text-anchor="middle" fill="#64748B" font-size="7.8" font-family="{FONT_MONO}">nvidia-smi · lspci · 烤机</text>
</svg>'''


def svg_ai_rig_anatomy() -> str:
    """Ch1: How an AI PC actually loads and runs an LLM — dataflow from SSD -> RAM -> PCIe -> GPU VRAM."""
    return f'''<svg viewBox="0 0 760 250" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-rig" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E3A5F"/>
    </marker>
    <marker id="arr-hot" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#B45309"/>
    </marker>
  </defs>

  <!-- Title strip -->
  <text x="380" y="18" text-anchor="middle" fill="#1E3A5F" font-size="11.5" font-weight="700">模型运行时的硬件接力赛：数据从硬盘到吐字经过了哪几道门？</text>

  <!-- Stage 1: SSD -->
  <rect x="12" y="34" width="132" height="126" rx="7" fill="#F8FAFC" stroke="#64748B" stroke-width="1.4"/>
  <rect x="12" y="34" width="132" height="26" rx="7" fill="#475569"/>
  <rect x="12" y="50" width="132" height="10" fill="#475569"/>
  <text x="78" y="52" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">① 固态硬盘 SSD</text>
  <text x="78" y="80" text-anchor="middle" fill="#1E293B" font-size="9.5" font-weight="700">模型仓库</text>
  <text x="78" y="96" text-anchor="middle" fill="#475569" font-size="8.3">存 .gguf / .safetensors</text>
  <rect x="22" y="108" width="112" height="22" rx="4" fill="#E2E8F0"/>
  <text x="78" y="123" text-anchor="middle" fill="#334155" font-size="8.5" font-family="{FONT_MONO}" font-weight="700">3–7 GB/s (NVMe)</text>
  <text x="78" y="148" text-anchor="middle" fill="#64748B" font-size="8.0">决定「启动加载」快慢</text>

  <line x1="146" y1="97" x2="174" y2="97" stroke="#1E3A5F" stroke-width="2" marker-end="url(#arr-rig)"/>

  <!-- Stage 2: CPU + System RAM -->
  <rect x="178" y="34" width="188" height="126" rx="7" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.5"/>
  <rect x="178" y="34" width="188" height="26" rx="7" fill="#1E3A5F"/>
  <rect x="178" y="50" width="188" height="10" fill="#1E3A5F"/>
  <text x="272" y="52" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">② CPU + 系统内存 RAM</text>
  <rect x="189" y="68" width="78" height="52" rx="5" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="228" y="86" text-anchor="middle" fill="#1E3A5F" font-size="9.2" font-weight="700">CPU 大脑</text>
  <text x="228" y="100" text-anchor="middle" fill="#475569" font-size="7.8">调度 / 分词</text>
  <text x="228" y="112" text-anchor="middle" fill="#475569" font-size="7.8">提供 PCIe 通道</text>
  <rect x="276" y="68" width="80" height="52" rx="5" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="316" y="86" text-anchor="middle" fill="#1E3A5F" font-size="9.2" font-weight="700">内存 RAM</text>
  <text x="316" y="100" text-anchor="middle" fill="#475569" font-size="7.8">中转站 / 兜底</text>
  <text x="316" y="113" text-anchor="middle" fill="#0F766E" font-size="7.8" font-family="{FONT_MONO}" font-weight="700">40–90 GB/s</text>
  <text x="272" y="144" text-anchor="middle" fill="#334155" font-size="8.1">建议容量 ≥ 显存 × 1.5~2（防加载卡死）</text>

  <!-- Stage 3: PCIe Bridge -->
  <line x1="368" y1="97" x2="438" y2="97" stroke="#B45309" stroke-width="2.5" marker-end="url(#arr-hot)"/>
  <rect x="372" y="60" width="62" height="30" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="403" y="73" text-anchor="middle" fill="#92400E" font-size="8.2" font-weight="700">PCIe 通道</text>
  <text x="403" y="85" text-anchor="middle" fill="#B45309" font-size="7.4" font-family="{FONT_MONO}">16–64 GB/s</text>
  <text x="403" y="114" text-anchor="middle" fill="#B45309" font-size="7.8" font-weight="700">最窄咽喉!</text>
  <text x="403" y="126" text-anchor="middle" fill="#64748B" font-size="7.2">爆显存走这里</text>
  <text x="403" y="137" text-anchor="middle" fill="#64748B" font-size="7.2">速度瞬间腰斩</text>

  <!-- Stage 4: GPU -->
  <rect x="442" y="34" width="306" height="126" rx="7" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.8"/>
  <rect x="442" y="34" width="306" height="26" rx="7" fill="#0F766E"/>
  <rect x="442" y="50" width="306" height="10" fill="#0F766E"/>
  <text x="595" y="52" text-anchor="middle" fill="#FFFFFF" font-size="10.2" font-weight="700">③ 显卡 GPU（AI 真正的主战场！）</text>

  <rect x="454" y="68" width="136" height="58" rx="5" fill="#FFFFFF" stroke="#14B8A6"/>
  <text x="522" y="85" text-anchor="middle" fill="#0F766E" font-size="9.5" font-weight="700">显存 VRAM</text>
  <text x="522" y="100" text-anchor="middle" fill="#0F172A" font-size="8.4" font-family="{FONT_MONO}" font-weight="700">300–3,350 GB/s</text>
  <text x="522" y="115" text-anchor="middle" fill="#475569" font-size="7.8">容量决定装多大 · 带宽决定吐字快</text>

  <rect x="600" y="68" width="136" height="58" rx="5" fill="#FFFFFF" stroke="#14B8A6"/>
  <text x="668" y="85" text-anchor="middle" fill="#1E3A5F" font-size="9.5" font-weight="700">计算核心 Tensor Core</text>
  <text x="668" y="100" text-anchor="middle" fill="#0F172A" font-size="8.4" font-family="{FONT_MONO}" font-weight="700">FP16 / BF16 / FP8</text>
  <text x="668" y="115" text-anchor="middle" fill="#475569" font-size="7.8">算力决定读题(Prefill)快慢与兼容</text>

  <text x="595" y="146" text-anchor="middle" fill="#0F766E" font-size="8.3" font-weight="700">理想状态：模型权重 + KV Cache 100% 装进 VRAM，全程不跨 PCIe！</text>

  <!-- Bottom foundation bar: Motherboard + PSU + Cooling -->
  <rect x="12" y="176" width="736" height="62" rx="7" fill="#FFFBEB" stroke="#D97706" stroke-width="1.3"/>
  <text x="380" y="195" text-anchor="middle" fill="#92400E" font-size="10" font-weight="700">④ 地基三件套（平时不起眼，一翻车就点不亮或烧机器）</text>
  <rect x="26" y="204" width="224" height="24" rx="4" fill="#FFFFFF" stroke="#FCD34D"/>
  <text x="138" y="220" text-anchor="middle" fill="#334155" font-size="8.4"><tspan font-weight="700" fill="#1E3A5F">主板</tspan>：决定插几张卡、BIOS 4G解码</text>
  <rect x="264" y="204" width="228" height="24" rx="4" fill="#FFFFFF" stroke="#FCD34D"/>
  <text x="378" y="220" text-anchor="middle" fill="#334155" font-size="8.4"><tspan font-weight="700" fill="#991B1B">电源 PSU</tspan>：瞬时峰值供电，绝不省这笔钱</text>
  <rect x="506" y="204" width="228" height="24" rx="4" fill="#FFFFFF" stroke="#FCD34D"/>
  <text x="620" y="220" text-anchor="middle" fill="#334155" font-size="8.4"><tspan font-weight="700" fill="#0F766E">散热</tspan>：计算卡无风扇必须配涡轮导风罩</text>
</svg>'''


def svg_gpu_naming_decoder() -> str:
    """Ch2: Visual decoder for NVIDIA consumer vs datacenter GPU names & AMD RX names."""
    return f'''<svg viewBox="0 0 760 264" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <!-- Section A: NVIDIA Consumer -->
  <rect x="10" y="10" width="740" height="82" rx="7" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.4"/>
  <text x="24" y="30" fill="#1E3A5F" font-size="10.2" font-weight="700">A. NVIDIA 消费级显卡命名解码（例：RTX 4060 Ti 16GB）</text>

  <rect x="24" y="40" width="112" height="40" rx="5" fill="#1E3A5F"/>
  <text x="80" y="57" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700" font-family="{FONT_MONO}">RTX</text>
  <text x="80" y="72" text-anchor="middle" fill="#BFDBFE" font-size="8.0">带 Tensor/光追核</text>

  <rect x="148" y="40" width="112" height="40" rx="5" fill="#0F766E"/>
  <text x="204" y="57" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700" font-family="{FONT_MONO}">40</text>
  <text x="204" y="72" text-anchor="middle" fill="#CCFBF1" font-size="8.0">代际 (20/30/40/50)</text>

  <rect x="272" y="40" width="142" height="40" rx="5" fill="#B45309"/>
  <text x="343" y="57" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700" font-family="{FONT_MONO}">60</text>
  <text x="343" y="72" text-anchor="middle" fill="#FEF3C7" font-size="8.0">定位：60入门 · 70中端 · 90旗舰</text>

  <rect x="426" y="40" width="142" height="40" rx="5" fill="#475569"/>
  <text x="497" y="57" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700" font-family="{FONT_MONO}">Ti / SUPER</text>
  <text x="497" y="72" text-anchor="middle" fill="#E2E8F0" font-size="8.0">加强版（Ti≈半档，SUPER≈小改）</text>

  <rect x="580" y="40" width="156" height="40" rx="5" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.4"/>
  <text x="658" y="57" text-anchor="middle" fill="#0F766E" font-size="12" font-weight="700" font-family="{FONT_MONO}">16GB</text>
  <text x="658" y="72" text-anchor="middle" fill="#475569" font-size="8.0">AI 最关键！同型号必看显存</text>

  <!-- Section B: NVIDIA Datacenter -->
  <rect x="10" y="104" width="740" height="76" rx="7" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="24" y="124" fill="#0F766E" font-size="10.2" font-weight="700">B. NVIDIA 计算卡/数据中心卡（无显示接口！首字母 = 架构代际，数字越大定位越高）</text>

  <rect x="24" y="134" width="128" height="36" rx="5" fill="#FFFFFF" stroke="#94A3B8"/>
  <text x="88" y="149" text-anchor="middle" fill="#475569" font-size="10" font-weight="700" font-family="{FONT_MONO}">P100 / P40</text>
  <text x="88" y="163" text-anchor="middle" fill="#64748B" font-size="7.8">Pascal (2016·捡漏老卡)</text>

  <rect x="164" y="134" width="128" height="36" rx="5" fill="#FFFFFF" stroke="#64748B"/>
  <text x="228" y="149" text-anchor="middle" fill="#334155" font-size="10" font-weight="700" font-family="{FONT_MONO}">V100 / T4</text>
  <text x="228" y="163" text-anchor="middle" fill="#64748B" font-size="7.8">Volta/Turing (2017-18)</text>

  <rect x="304" y="134" width="136" height="36" rx="5" fill="#EFF4FA" stroke="#1E3A5F"/>
  <text x="372" y="149" text-anchor="middle" fill="#1E3A5F" font-size="10" font-weight="700" font-family="{FONT_MONO}">A10 / A100</text>
  <text x="372" y="163" text-anchor="middle" fill="#1E3A5F" font-size="7.8">Ampere (2020·现代基线)</text>

  <rect x="452" y="134" width="144" height="36" rx="5" fill="#CCFBF1" stroke="#0F766E"/>
  <text x="524" y="149" text-anchor="middle" fill="#0F766E" font-size="10" font-weight="700" font-family="{FONT_MONO}">L40S / H100·H200</text>
  <text x="524" y="163" text-anchor="middle" fill="#0F766E" font-size="7.8">Ada/Hopper (原生 FP8)</text>

  <rect x="608" y="134" width="128" height="36" rx="5" fill="#FFFBEB" stroke="#B45309"/>
  <text x="672" y="149" text-anchor="middle" fill="#B45309" font-size="10" font-weight="700" font-family="{FONT_MONO}">B200 / GB200</text>
  <text x="672" y="163" text-anchor="middle" fill="#92400E" font-size="7.8">Blackwell (原生 FP4)</text>

  <!-- Section C: AMD -->
  <rect x="10" y="192" width="740" height="62" rx="7" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.2"/>
  <text x="24" y="212" fill="#991B1B" font-size="10.2" font-weight="700">C. AMD A 卡命名对照（消费级看后三位对标 N 卡；数据中心看 MI 系列）</text>
  <text x="24" y="232" fill="#334155" font-size="9.0"><tspan font-weight="700" fill="#991B1B">消费级 Radeon RX</tspan>：<tspan font-family="{FONT_MONO}" font-weight="700">RX 7900 XTX (24GB)</tspan> — 首数字 7=代际，900=旗舰定位，XTX&gt;XT&gt;无后缀（9000系改名 RX 9070 XT 对标 5070）</text>
  <text x="24" y="246" fill="#475569" font-size="8.6"><tspan font-weight="700" fill="#991B1B">数据中心 Instinct</tspan>：<tspan font-family="{FONT_MONO}" font-weight="700">MI250X / MI300X (192GB HBM3)</tspan> — 云厂商大模型推理利器，依赖 Linux ROCm 栈，个人极少接触</text>
</svg>'''


def svg_nv_arch_timeline() -> str:
    """Ch2: NVIDIA Architecture & Precision Compatibility Matrix (Why P100/P40 hit walls)."""
    return f'''<svg viewBox="0 0 760 226" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <text x="380" y="18" text-anchor="middle" fill="#1E3A5F" font-size="11.5" font-weight="700">NVIDIA 架构演进与 AI 精度/算子生死线（二手捡漏前必查此表！）</text>

  <!-- Header row -->
  <rect x="10" y="28" width="740" height="26" rx="4" fill="#1E3A5F"/>
  <text x="72" y="45" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">架构 / 计算能力</text>
  <text x="200" y="45" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">代表显卡</text>
  <text x="315" y="45" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">Tensor Core</text>
  <text x="405" y="45" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">原生 BF16</text>
  <text x="495" y="45" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">FlashAttn-2</text>
  <text x="580" y="45" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">原生 FP8</text>
  <text x="682" y="45" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">2026 部署定性</text>

  <!-- Row 1: Pascal -->
  <rect x="10" y="56" width="740" height="30" fill="#FEF2F2" stroke="#FECACA"/>
  <text x="72" y="75" text-anchor="middle" fill="#991B1B" font-size="8.8" font-weight="700">Pascal (CC 6.0/6.1)</text>
  <text x="200" y="75" text-anchor="middle" fill="#334155" font-size="8.5">GTX 10系 · P100 · P40</text>
  <text x="315" y="75" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="700">✗ 无</text>
  <text x="405" y="75" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="700">✗ 不支持</text>
  <text x="495" y="75" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="700">✗ 不支持</text>
  <text x="580" y="75" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="700">✗ 无</text>
  <text x="682" y="75" text-anchor="middle" fill="#991B1B" font-size="8.4" font-weight="700">仅限 llama.cpp 捡漏</text>

  <!-- Row 2: Volta / Turing -->
  <rect x="10" y="88" width="740" height="30" fill="#FFFBEB" stroke="#FDE68A"/>
  <text x="72" y="107" text-anchor="middle" fill="#92400E" font-size="8.8" font-weight="700">Volta/Turing (7.0/7.5)</text>
  <text x="200" y="107" text-anchor="middle" fill="#334155" font-size="8.5">V100 · T4 · RTX 20系</text>
  <text x="315" y="107" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ 1–2代</text>
  <text x="405" y="107" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="700">✗ 仅 FP16</text>
  <text x="495" y="107" text-anchor="middle" fill="#B45309" font-size="8.6" font-weight="700">△ 需回退旧核</text>
  <text x="580" y="107" text-anchor="middle" fill="#DC2626" font-size="9" font-weight="700">✗ 无</text>
  <text x="682" y="107" text-anchor="middle" fill="#92400E" font-size="8.4" font-weight="700">过渡老卡，微调受限</text>

  <!-- Row 3: Ampere -->
  <rect x="10" y="120" width="740" height="32" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="72" y="140" text-anchor="middle" fill="#1E3A5F" font-size="8.8" font-weight="700">Ampere (CC 8.0/8.6)</text>
  <text x="200" y="140" text-anchor="middle" fill="#1E3A5F" font-size="8.5" font-weight="700">RTX 3090 · A10 · A100</text>
  <text x="315" y="140" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ 3代</text>
  <text x="405" y="140" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ 支持</text>
  <text x="495" y="140" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ 完整支持</text>
  <text x="580" y="140" text-anchor="middle" fill="#64748B" font-size="8.6">✗ 软件模拟</text>
  <text x="682" y="140" text-anchor="middle" fill="#1E3A5F" font-size="8.4" font-weight="700">★ 二手性价比底线</text>

  <!-- Row 4: Ada / Hopper -->
  <rect x="10" y="154" width="740" height="32" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="72" y="174" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">Ada/Hopper (8.9/9.0)</text>
  <text x="200" y="174" text-anchor="middle" fill="#0F766E" font-size="8.5" font-weight="700">RTX 4090 · L40S · H100</text>
  <text x="315" y="174" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ 4代</text>
  <text x="405" y="174" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ 支持</text>
  <text x="495" y="174" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ FA2 / FA3</text>
  <text x="580" y="174" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ 硬件加速</text>
  <text x="682" y="174" text-anchor="middle" fill="#0F766E" font-size="8.4" font-weight="700">★ 现代生产主力</text>

  <!-- Row 5: Blackwell -->
  <rect x="10" y="188" width="740" height="30" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="72" y="207" text-anchor="middle" fill="#1E3A5F" font-size="8.8" font-weight="700">Blackwell (CC 10/12)</text>
  <text x="200" y="207" text-anchor="middle" fill="#334155" font-size="8.5">RTX 5090 (32G) · B200</text>
  <text x="315" y="207" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ 5代</text>
  <text x="405" y="207" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ 支持</text>
  <text x="495" y="207" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">✓ 完整支持</text>
  <text x="580" y="207" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">✓ FP8 + FP4</text>
  <text x="682" y="207" text-anchor="middle" fill="#1E3A5F" font-size="8.4" font-weight="700">前沿旗舰（需新驱动）</text>
</svg>'''


def svg_gpu_ecosystem_matrix() -> str:
    """Ch2: 4-camp visual comparison: NVIDIA vs AMD vs Apple Silicon vs Intel Arc."""
    return f'''<svg viewBox="0 0 760 198" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <!-- Camp 1: NVIDIA -->
  <rect x="10" y="10" width="176" height="178" rx="7" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.6"/>
  <rect x="10" y="10" width="176" height="28" rx="7" fill="#0F766E"/>
  <rect x="10" y="28" width="176" height="10" fill="#0F766E"/>
  <text x="98" y="29" text-anchor="middle" fill="#FFFFFF" font-size="10.2" font-weight="700">NVIDIA（N 卡）</text>
  <text x="20" y="56" fill="#0F766E" font-size="8.8" font-weight="700">生态：★★★★★ 绝对统治</text>
  <text x="20" y="74" fill="#334155" font-size="8.3">• CUDA 几乎所有项目首发支持</text>
  <text x="20" y="90" fill="#334155" font-size="8.3">• 训练 / 微调 / ComfyUI 无脑选</text>
  <text x="20" y="106" fill="#334155" font-size="8.3">• Prefill 读题算力全宇宙最强</text>
  <rect x="20" y="122" width="156" height="54" rx="4" fill="#FFFFFF" stroke="#99F6E4"/>
  <text x="28" y="138" fill="#B45309" font-size="8.2" font-weight="700">短板与避坑：</text>
  <text x="28" y="153" fill="#475569" font-size="8.0">老黄刀法精准，大显存溢价极高；</text>
  <text x="28" y="167" fill="#475569" font-size="8.0">二手 3090/4090 谨防矿卡/改显存。</text>

  <!-- Camp 2: AMD -->
  <rect x="198" y="10" width="176" height="178" rx="7" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.4"/>
  <rect x="198" y="10" width="176" height="28" rx="7" fill="#B91C1C"/>
  <rect x="198" y="28" width="176" height="10" fill="#B91C1C"/>
  <text x="286" y="29" text-anchor="middle" fill="#FFFFFF" font-size="10.2" font-weight="700">AMD（A 卡）</text>
  <text x="208" y="56" fill="#991B1B" font-size="8.8" font-weight="700">生态：★★★☆☆ 挑框架与系统</text>
  <text x="208" y="74" fill="#334155" font-size="8.3">• 同价位显存更大（7900 XTX 24G）</text>
  <text x="208" y="90" fill="#334155" font-size="8.3">• llama.cpp (Vulkan/ROCm) 可流畅跑</text>
  <text x="208" y="106" fill="#334155" font-size="8.3">• Linux 下 ROCm 体验远好于 Win</text>
  <rect x="208" y="122" width="156" height="54" rx="4" fill="#FFFFFF" stroke="#FECACA"/>
  <text x="216" y="138" fill="#B45309" font-size="8.2" font-weight="700">短板与避坑：</text>
  <text x="216" y="153" fill="#475569" font-size="8.0">新开源项目常默认写死 CUDA；</text>
  <text x="216" y="167" fill="#475569" font-size="8.0">新手若想折腾微调/生图易踩环境坑。</text>

  <!-- Camp 3: Apple Silicon -->
  <rect x="386" y="10" width="176" height="178" rx="7" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.5"/>
  <rect x="386" y="10" width="176" height="28" rx="7" fill="#1E3A5F"/>
  <rect x="386" y="28" width="176" height="10" fill="#1E3A5F"/>
  <text x="474" y="29" text-anchor="middle" fill="#FFFFFF" font-size="10.2" font-weight="700">Apple Silicon (M 系列)</text>
  <text x="396" y="56" fill="#1E3A5F" font-size="8.8" font-weight="700">生态：★★★★☆ 本地推理神机</text>
  <text x="396" y="74" fill="#334155" font-size="8.3">• 统一内存：最高 512 GB 大“显存”</text>
  <text x="396" y="90" fill="#334155" font-size="8.3">• 极低功耗静音，MLX 生态极顺手</text>
  <text x="396" y="106" fill="#334155" font-size="8.3">• 单人跑 70B–200B+ MoE 性价比王</text>
  <rect x="396" y="122" width="156" height="54" rx="4" fill="#FFFFFF" stroke="#BFDBFE"/>
  <text x="404" y="138" fill="#B45309" font-size="8.2" font-weight="700">短板与避坑：</text>
  <text x="404" y="153" fill="#475569" font-size="8.0">长文本 Prefill 算力弱于 N 卡；</text>
  <text x="404" y="167" fill="#475569" font-size="8.0">内存焊死不可升级，不适合高并发。</text>

  <!-- Camp 4: Intel Arc -->
  <rect x="574" y="10" width="176" height="178" rx="7" fill="#F8FAFC" stroke="#64748B" stroke-width="1.3"/>
  <rect x="574" y="10" width="176" height="28" rx="7" fill="#475569"/>
  <rect x="574" y="28" width="176" height="10" fill="#475569"/>
  <text x="662" y="29" text-anchor="middle" fill="#FFFFFF" font-size="10.2" font-weight="700">Intel Arc（I 卡）</text>
  <text x="584" y="56" fill="#475569" font-size="8.8" font-weight="700">生态：★★☆☆☆ 小众探索</text>
  <text x="584" y="74" fill="#334155" font-size="8.3">• A770 16G / B580 12G 价格亲民</text>
  <text x="584" y="90" fill="#334155" font-size="8.3">• 支持 SYCL / IPEX-LLM / Vulkan</text>
  <text x="584" y="106" fill="#334155" font-size="8.3">• 视频编解码极强，兼职轻推理</text>
  <rect x="584" y="122" width="156" height="54" rx="4" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="592" y="138" fill="#B45309" font-size="8.2" font-weight="700">短板与避坑：</text>
  <text x="592" y="153" fill="#475569" font-size="8.0">必须主板开启 Resizable BAR；</text>
  <text x="592" y="167" fill="#475569" font-size="8.0">社区教程最少，仅推荐老手尝鲜。</text>
</svg>'''


def svg_cpu_naming_lanes() -> str:
    """Ch3: Full CPU panorama — 3 tiers (Consumer / HEDT / Server) + token-by-token naming decoder."""
    return f'''<svg viewBox="0 0 760 286" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <!-- Top Part: Token-by-token CPU Naming Decoder -->
  <rect x="10" y="8" width="740" height="86" rx="7" fill="#F8FAFC" stroke="#1E3A5F" stroke-width="1.4"/>
  <text x="22" y="26" fill="#1E3A5F" font-size="10.2" font-weight="700">A. CPU 型号逐位拆解器（掌握这套编码规律，未来出新代际也能一眼认出辈分）</text>

  <!-- Intel Consumer Decoder -->
  <rect x="20" y="34" width="352" height="50" rx="5" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="30" y="49" fill="#1E3A5F" font-size="8.6" font-weight="700">Intel 酷睿例：<tspan font-family="{FONT_MONO}" font-size="9.5">Core i7 - 14 700 K F</tspan> （新命名：<tspan font-family="{FONT_MONO}">Core Ultra 7 265K</tspan>）</text>
  <text x="30" y="64" fill="#334155" font-size="8.0">• <tspan font-weight="700" fill="#1E3A5F">i3/i5/i7/i9</tspan>=档次 · <tspan font-weight="700" fill="#0F766E">14</tspan>=第14代(Ultra 200=第2代) · <tspan font-weight="700" fill="#B45309">700</tspan>=同代定位</text>
  <text x="30" y="77" fill="#475569" font-size="7.8">• 后缀：<tspan font-weight="700">K</tspan>=解锁高频 · <tspan font-weight="700" fill="#DC2626">F</tspan>=无核显(必插独显) · <tspan font-weight="700">T</tspan>=低功耗 · <tspan font-weight="700">HX/H/U</tspan>=笔记本</text>

  <!-- AMD & Server Decoder -->
  <rect x="386" y="34" width="352" height="50" rx="5" fill="#FEF2F2" stroke="#FCA5A5"/>
  <text x="396" y="49" fill="#991B1B" font-size="8.6" font-weight="700">AMD 锐龙例：<tspan font-family="{FONT_MONO}" font-size="9.5">Ryzen 7 9 700 X3D</tspan>  |  至强/霄龙：<tspan font-family="{FONT_MONO}">E5-2673 v3 / EPYC 9654</tspan></text>
  <text x="396" y="64" fill="#334155" font-size="8.0">• 锐龙：<tspan font-weight="700" fill="#991B1B">9</tspan>=代际(7000/9000系为Zen4/5) · <tspan font-weight="700">X</tspan>=高频 · <tspan font-weight="700">X3D</tspan>=游戏大缓存 · <tspan font-weight="700">G</tspan>=强核显</text>
  <text x="396" y="77" fill="#475569" font-size="7.8">• 服务器：<tspan font-weight="700">E5-26xx v3/v4</tspan> (2=双路, v3=DDR3/4) · <tspan font-weight="700">EPYC 9xx4/9xx5</tspan> (末位4/5=Zen4/5代)</text>

  <!-- Bottom Part: 3 Tiers Comparison -->
  <!-- Tier 1: Consumer -->
  <rect x="10" y="104" width="238" height="174" rx="7" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.4"/>
  <rect x="10" y="104" width="238" height="26" rx="7" fill="#1E3A5F"/>
  <rect x="10" y="120" width="238" height="10" fill="#1E3A5F"/>
  <text x="129" y="122" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">① 家用消费级（酷睿 / 锐龙）</text>
  <text x="20" y="146" fill="#1E3A5F" font-size="8.4" font-weight="700">代表：i5-14600K / Ultra 7 / R7 7700</text>
  <text x="20" y="162" fill="#334155" font-size="8.0">• <tspan font-weight="700">优势</tspan>：单核主频极高(5.0GHz+)，日常办公</text>
  <text x="26" y="175" fill="#334155" font-size="8.0">写代码、打游戏、单卡 AI 响应最快</text>
  <text x="20" y="193" fill="#991B1B" font-size="8.0">• <tspan font-weight="700">硬上限</tspan>：仅 <tspan font-weight="700">2 通道内存</tspan> (~80 GB/s)</text>
  <text x="26" y="206" fill="#991B1B" font-size="8.0">+ <tspan font-weight="700">20~28 条 PCIe</tspan>（最多插 1~2 张显卡）</text>
  <rect x="20" y="220" width="218" height="48" rx="4" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="129" y="236" text-anchor="middle" fill="#1E3A5F" font-size="8.2" font-weight="700">AI 定位：单卡/双卡个人主力机首选</text>
  <text x="129" y="250" text-anchor="middle" fill="#64748B" font-size="7.7">买中端 i5/R5 即可，省钱全加到显卡上</text>
  <text x="129" y="262" text-anchor="middle" fill="#64748B" font-size="7.7">配普通台式机 DDR4/DDR5 (UDIMM) 内存</text>

  <!-- Tier 2: HEDT / Workstation -->
  <rect x="261" y="104" width="238" height="174" rx="7" fill="#FFFBEB" stroke="#B45309" stroke-width="1.4"/>
  <rect x="261" y="104" width="238" height="26" rx="7" fill="#B45309"/>
  <rect x="261" y="120" width="238" height="10" fill="#B45309"/>
  <text x="380" y="122" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">② 工作站级（至强 W / 线程撕裂者）</text>
  <text x="271" y="146" fill="#92400E" font-size="8.4" font-weight="700">代表：Xeon W-2400/3400 · Threadripper</text>
  <text x="271" y="162" fill="#334155" font-size="8.0">• <tspan font-weight="700">优势</tspan>：兼顾高主频与多通道，单颗提供</text>
  <text x="277" y="175" fill="#334155" font-size="8.0"><tspan font-weight="700">4~8 通道内存 + 64~128 条 PCIe 5.0</tspan></text>
  <text x="271" y="193" fill="#92400E" font-size="8.0">• <tspan font-weight="700">局限</tspan>：全新CPU与主板(TRX50/WRX90)</text>
  <text x="277" y="206" fill="#92400E" font-size="8.0">价格极昂贵，仅适合不差钱工作室</text>
  <rect x="271" y="220" width="218" height="48" rx="4" fill="#FFFFFF" stroke="#FCD34D"/>
  <text x="380" y="236" text-anchor="middle" fill="#92400E" font-size="8.2" font-weight="700">AI 定位：桌面静音 4 卡 4090/5090 工作站</text>
  <text x="380" y="250" text-anchor="middle" fill="#64748B" font-size="7.7">既要插 2~4 张满速显卡，又要放在办公室</text>
  <text x="380" y="262" text-anchor="middle" fill="#64748B" font-size="7.7">当主力开发机，避免机架式服务器噪音</text>

  <!-- Tier 3: Server -->
  <rect x="512" y="104" width="238" height="174" rx="7" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <rect x="512" y="104" width="238" height="26" rx="7" fill="#0F766E"/>
  <rect x="512" y="120" width="238" height="10" fill="#0F766E"/>
  <text x="631" y="122" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">③ 服务器级（至强 Xeon / 霄龙 EPYC）</text>
  <text x="522" y="146" fill="#0F766E" font-size="8.4" font-weight="700">代表：老 E5 v3/v4 · 至强金/铂金 · EPYC</text>
  <text x="522" y="162" fill="#334155" font-size="8.0">• <tspan font-weight="700">老洋垃圾 E5</tspan>：40元买12核+40条PCIe+4通道</text>
  <text x="522" y="177" fill="#334155" font-size="8.0">• <tspan font-weight="700">现代 EPYC</tspan>：128条PCIe + <tspan font-weight="700">8~12通道 DDR5</tspan></text>
  <text x="528" y="190" fill="#0F766E" font-size="8.0" font-weight="700">内存带宽飙至 460+ GB/s，可纯CPU跑671B</text>
  <text x="522" y="206" fill="#475569" font-size="7.9">• <tspan font-weight="700">注意</tspan>：单核主频偏低，无核显，用 ECC REG 内存</text>
  <rect x="522" y="220" width="218" height="48" rx="4" fill="#FFFFFF" stroke="#5EEAD4"/>
  <text x="631" y="236" text-anchor="middle" fill="#0F766E" font-size="8.2" font-weight="700">AI 定位：千元捡漏神U 或 4~8卡/大MoE主机</text>
  <text x="631" y="250" text-anchor="middle" fill="#64748B" font-size="7.7">预算低用 E5+X99 带计算卡；跑超大 MoE</text>
  <text x="631" y="262" text-anchor="middle" fill="#64748B" font-size="7.7">或多卡并行必选二手 EPYC 7002/7003/9004</text>
</svg>'''


def svg_five_step_audit() -> str:
    """Ch4: 5-step paper benchmark flowchart without buying hardware."""
    return f'''<svg viewBox="0 0 760 156" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-5s" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
  </defs>

  <!-- Step 1 -->
  <rect x="8" y="16" width="134" height="124" rx="7" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.5"/>
  <circle cx="75" cy="36" r="13" fill="#1E3A5F"/>
  <text x="75" y="40" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">1</text>
  <text x="75" y="64" text-anchor="middle" fill="#1E3A5F" font-size="9.6" font-weight="700">查显存容量</text>
  <text x="75" y="81" text-anchor="middle" fill="#475569" font-size="8.1">装不装得下？</text>
  <text x="75" y="98" text-anchor="middle" fill="#0F766E" font-size="7.8" font-family="{FONT_MONO}" font-weight="700">Q4≈参数×0.6GB</text>
  <text x="75" y="114" text-anchor="middle" fill="#64748B" font-size="7.7">再留 20% 给</text>
  <text x="75" y="127" text-anchor="middle" fill="#64748B" font-size="7.7">KV Cache 上下文</text>

  <line x1="144" y1="78" x2="158" y2="78" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-5s)"/>

  <!-- Step 2 -->
  <rect x="162" y="16" width="134" height="124" rx="7" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <circle cx="229" cy="36" r="13" fill="#0F766E"/>
  <text x="229" y="40" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">2</text>
  <text x="229" y="64" text-anchor="middle" fill="#0F766E" font-size="9.6" font-weight="700">算显存带宽</text>
  <text x="229" y="81" text-anchor="middle" fill="#475569" font-size="8.1">吐字快不快？</text>
  <text x="229" y="98" text-anchor="middle" fill="#1E3A5F" font-size="7.8" font-family="{FONT_MONO}" font-weight="700">带宽 ÷ 激活GB</text>
  <text x="229" y="114" text-anchor="middle" fill="#64748B" font-size="7.7">×0.75 ≈ 实测 tok/s</text>
  <text x="229" y="127" text-anchor="middle" fill="#64748B" font-size="7.7">&gt;20流畅 / &lt;8卡顿</text>

  <line x1="298" y1="78" x2="312" y2="78" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-5s)"/>

  <!-- Step 3 -->
  <rect x="316" y="16" width="134" height="124" rx="7" fill="#FFFBEB" stroke="#B45309" stroke-width="1.5"/>
  <circle cx="383" cy="36" r="13" fill="#B45309"/>
  <text x="383" y="40" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">3</text>
  <text x="383" y="64" text-anchor="middle" fill="#92400E" font-size="9.6" font-weight="700">查架构与精度</text>
  <text x="383" y="81" text-anchor="middle" fill="#475569" font-size="8.1">框架兼不兼容？</text>
  <text x="383" y="98" text-anchor="middle" fill="#B45309" font-size="7.8" font-family="{FONT_MONO}" font-weight="700">Compute Cap ≥8.0?</text>
  <text x="383" y="114" text-anchor="middle" fill="#64748B" font-size="7.7">老卡(P100/P40)无</text>
  <text x="383" y="127" text-anchor="middle" fill="#64748B" font-size="7.7">BF16/FA2，避开vLLM</text>

  <line x1="452" y1="78" x2="466" y2="78" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-5s)"/>

  <!-- Step 4 -->
  <rect x="470" y="16" width="134" height="124" rx="7" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.5"/>
  <circle cx="537" cy="36" r="13" fill="#1E3A5F"/>
  <text x="537" y="40" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">4</text>
  <text x="537" y="64" text-anchor="middle" fill="#1E3A5F" font-size="9.6" font-weight="700">看 PCIe 与互联</text>
  <text x="537" y="81" text-anchor="middle" fill="#475569" font-size="8.1">多卡拖不拖后腿？</text>
  <text x="537" y="98" text-anchor="middle" fill="#1E3A5F" font-size="7.8" font-family="{FONT_MONO}" font-weight="700">单卡≥3.0×8即可</text>
  <text x="537" y="114" text-anchor="middle" fill="#64748B" font-size="7.7">多卡张量并行优先</text>
  <text x="537" y="127" text-anchor="middle" fill="#64748B" font-size="7.7">4.0×8+/NVLink</text>

  <line x1="606" y1="78" x2="620" y2="78" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-5s)"/>

  <!-- Step 5 -->
  <rect x="624" y="16" width="128" height="124" rx="7" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.5"/>
  <circle cx="688" cy="36" r="13" fill="#DC2626"/>
  <text x="688" y="40" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">5</text>
  <text x="688" y="64" text-anchor="middle" fill="#991B1B" font-size="9.6" font-weight="700">排木桶短板</text>
  <text x="688" y="81" text-anchor="middle" fill="#475569" font-size="8.1">能稳定点亮吗？</text>
  <text x="688" y="98" text-anchor="middle" fill="#991B1B" font-size="7.8" font-weight="700">电源 · 散热 · 硬盘</text>
  <text x="688" y="114" text-anchor="middle" fill="#64748B" font-size="7.7">杂牌电源=定时炸弹</text>
  <text x="688" y="127" text-anchor="middle" fill="#64748B" font-size="7.7">计算卡必加散热风扇</text>
</svg>'''


def svg_p100_teardown() -> str:
    """Ch4: Visual audit scorecard of the user's ~1200 RMB X99 + E5-2673 v3 + P100 build."""
    return f'''<svg viewBox="0 0 760 212" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <text x="380" y="18" text-anchor="middle" fill="#1E3A5F" font-size="11.2" font-weight="700">实战拆单：约 1,200 元「X99D3 + E5-2673 v3 + P100」垃圾佬 AI 机红绿灯诊断</text>

  <!-- Green: Highlights -->
  <rect x="10" y="30" width="238" height="172" rx="7" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <rect x="10" y="30" width="238" height="26" rx="7" fill="#0F766E"/>
  <rect x="10" y="46" width="238" height="10" fill="#0F766E"/>
  <text x="129" y="48" text-anchor="middle" fill="#FFFFFF" font-size="9.8" font-weight="700">🟢 亮点：性价比炸裂之处</text>
  <text x="20" y="74" fill="#0F766E" font-size="8.8" font-weight="700">• P100 16GB HBM2 (400+元)</text>
  <text x="26" y="89" fill="#334155" font-size="8.1">显存带宽高达 <tspan font-weight="700">732 GB/s</tspan>！跑 14B-Q4</text>
  <text x="26" y="102" fill="#334155" font-size="8.1">理论吐字 ~80 tok/s，实测 45–55 tok/s。</text>
  <text x="20" y="122" fill="#0F766E" font-size="8.8" font-weight="700">• E5-2673 v3 (40元) + 64G 内存</text>
  <text x="26" y="137" fill="#334155" font-size="8.1">12核24线程 + 40条 PCIe 3.0，带单卡</text>
  <text x="26" y="150" fill="#334155" font-size="8.1">绰绰有余，64G 内存加载大模型不卡。</text>
  <text x="20" y="170" fill="#0F766E" font-size="8.8" font-weight="700">• 亮机卡思路正确</text>
  <text x="26" y="185" fill="#334155" font-size="8.1">P100/E5 均无核显，装机调 BIOS 刚需。</text>

  <!-- Yellow: Caveats -->
  <rect x="261" y="30" width="238" height="172" rx="7" fill="#FFFBEB" stroke="#D97706" stroke-width="1.5"/>
  <rect x="261" y="30" width="238" height="26" rx="7" fill="#D97706"/>
  <rect x="261" y="46" width="238" height="10" fill="#D97706"/>
  <text x="380" y="48" text-anchor="middle" fill="#FFFFFF" font-size="9.8" font-weight="700">🟡 局限：买前必须接受的短板</text>
  <text x="271" y="74" fill="#92400E" font-size="8.8" font-weight="700">• Pascal 架构太老 (CC 6.0)</text>
  <text x="277" y="89" fill="#334155" font-size="8.1">无 Tensor Core、不支持 BF16 / FA2，</text>
  <text x="277" y="102" fill="#334155" font-size="8.1">新版 vLLM/PyTorch 易报错；老实用</text>
  <text x="277" y="115" fill="#334155" font-size="8.1"><tspan font-weight="700">llama.cpp / Ollama</tspan> 最省心。</text>
  <text x="271" y="135" fill="#92400E" font-size="8.8" font-weight="700">• M.2 256G 固态捉襟见肘</text>
  <text x="277" y="150" fill="#334155" font-size="8.1">装完系统+CUDA+3个大模型权重就满，</text>
  <text x="277" y="163" fill="#334155" font-size="8.1">建议加 100 元换 512G 或 1TB。</text>
  <text x="271" y="183" fill="#92400E" font-size="8.8" font-weight="700">• X99D3 魔改板品控看脸</text>
  <text x="277" y="196" fill="#334155" font-size="8.1">确认 BIOS 支持 Above 4G Decoding。</text>

  <!-- Red: Must-Fix Risks -->
  <rect x="512" y="30" width="238" height="172" rx="7" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.6"/>
  <rect x="512" y="30" width="238" height="26" rx="7" fill="#DC2626"/>
  <rect x="512" y="46" width="238" height="10" fill="#DC2626"/>
  <text x="631" y="48" text-anchor="middle" fill="#FFFFFF" font-size="9.8" font-weight="700">🔴 致命雷区：必须先改再通电！</text>
  <text x="522" y="74" fill="#991B1B" font-size="8.8" font-weight="700">1. 约 78 元 700W 电源 = 定时炸弹</text>
  <text x="528" y="89" fill="#334155" font-size="8.1">P100 满载 250W + CPU 105W，78元</text>
  <text x="528" y="102" fill="#334155" font-size="8.1">虚标电源波纹极大，极易重启或烧卡！</text>
  <text x="528" y="115" fill="#991B1B" font-size="8.1" font-weight="700">→ 必换 150-200元二手大厂 650W+电源</text>
  <text x="522" y="138" fill="#991B1B" font-size="8.8" font-weight="700">2. P100 无风扇！裸插 2 分钟撞墙</text>
  <text x="528" y="153" fill="#334155" font-size="8.1">原单漏了计算卡散热！机箱无服务器</text>
  <text x="528" y="166" fill="#334155" font-size="8.1">暴力风道，P100 瞬间 95°C 降频黑屏。</text>
  <text x="528" y="179" fill="#991B1B" font-size="8.1" font-weight="700">→ 必加 30元 3D打印导风罩 + 涡轮扇</text>
</svg>'''


def svg_win_vs_linux_stack() -> str:
    """Ch5: Windows Native vs WSL2 vs Linux Native AI deployment stack comparison."""
    return f'''<svg viewBox="0 0 760 218" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <!-- Col 1: Windows Native -->
  <rect x="10" y="10" width="236" height="198" rx="7" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.4"/>
  <rect x="10" y="10" width="236" height="28" rx="7" fill="#1E3A5F"/>
  <rect x="10" y="28" width="236" height="10" fill="#1E3A5F"/>
  <text x="128" y="29" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">方案 A：Windows 原生</text>
  <rect x="22" y="48" width="212" height="28" rx="4" fill="#FFFFFF" stroke="#93C5FD"/>
  <text x="128" y="66" text-anchor="middle" fill="#1E3A5F" font-size="8.8" font-weight="700">Ollama / LM Studio / ComfyUI</text>
  <rect x="22" y="84" width="212" height="28" rx="4" fill="#FEF2F2" stroke="#FCA5A5"/>
  <text x="128" y="102" text-anchor="middle" fill="#991B1B" font-size="8.5">vLLM / SGLang / FlashAttn 编译极痛苦</text>
  <rect x="22" y="120" width="212" height="32" rx="4" fill="#FFFBEB" stroke="#FCD34D"/>
  <text x="128" y="134" text-anchor="middle" fill="#92400E" font-size="8.2" font-weight="700">WDDM 驱动（桌面占 1–2GB 显存）</text>
  <text x="128" y="147" text-anchor="middle" fill="#64748B" font-size="7.7">爆显存自动借内存：不崩溃但速度暴跌</text>
  <text x="128" y="176" text-anchor="middle" fill="#1E3A5F" font-size="8.5" font-weight="700">适合：日常主力机轻度尝鲜 / 生图</text>
  <text x="128" y="193" text-anchor="middle" fill="#64748B" font-size="7.9">不适合：无头计算卡(P100) / 高并发生产</text>

  <!-- Col 2: Windows + WSL2 -->
  <rect x="262" y="10" width="236" height="198" rx="7" fill="#FFFBEB" stroke="#D97706" stroke-width="1.4"/>
  <rect x="262" y="10" width="236" height="28" rx="7" fill="#B45309"/>
  <rect x="262" y="28" width="236" height="10" fill="#B45309"/>
  <text x="380" y="29" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">方案 B：Windows + WSL2</text>
  <rect x="274" y="48" width="212" height="28" rx="4" fill="#FFFFFF" stroke="#FCD34D"/>
  <text x="380" y="66" text-anchor="middle" fill="#92400E" font-size="8.8" font-weight="700">可跑 vLLM / Docker / PyTorch</text>
  <rect x="274" y="84" width="212" height="28" rx="4" fill="#FFFFFF" stroke="#FCD34D"/>
  <text x="380" y="102" text-anchor="middle" fill="#334155" font-size="8.4">GPU 虚拟直通：算力损耗仅约 2%–5%</text>
  <rect x="274" y="120" width="212" height="32" rx="4" fill="#FEF2F2" stroke="#FCA5A5"/>
  <text x="380" y="134" text-anchor="middle" fill="#991B1B" font-size="8.2" font-weight="700">两大暗坑：默认限 50% 内存 + I/O 坑</text>
  <text x="380" y="147" text-anchor="middle" fill="#64748B" font-size="7.7">权重放 /mnt/c 读取极慢，须放 ext4 ~/</text>
  <text x="380" y="176" text-anchor="middle" fill="#92400E" font-size="8.5" font-weight="700">适合：不想重装系统的 Win 开发者</text>
  <text x="380" y="193" text-anchor="middle" fill="#64748B" font-size="7.9">注意：需改 .wslconfig 放开内存上限</text>

  <!-- Col 3: Linux Native -->
  <rect x="514" y="10" width="236" height="198" rx="7" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.8"/>
  <rect x="514" y="10" width="236" height="28" rx="7" fill="#0F766E"/>
  <rect x="514" y="28" width="236" height="10" fill="#0F766E"/>
  <text x="632" y="29" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">方案 C：Linux 原生（首选！）</text>
  <rect x="526" y="48" width="212" height="28" rx="4" fill="#FFFFFF" stroke="#14B8A6"/>
  <text x="632" y="66" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">全生态原生：vLLM · SGLang · ROCm</text>
  <rect x="526" y="84" width="212" height="28" rx="4" fill="#FFFFFF" stroke="#14B8A6"/>
  <text x="632" y="102" text-anchor="middle" fill="#0F766E" font-size="8.4">无桌面省 1–2GB 显存 · 多卡 NCCL 满血</text>
  <rect x="526" y="120" width="212" height="32" rx="4" fill="#CCFBF1" stroke="#14B8A6"/>
  <text x="632" y="134" text-anchor="middle" fill="#0F766E" font-size="8.2" font-weight="700">计算卡零折腾：P100/P40 装驱动即用</text>
  <text x="632" y="147" text-anchor="middle" fill="#334155" font-size="7.7">SSH 远程管理，拔掉亮机卡/显示器稳定跑</text>
  <text x="632" y="176" text-anchor="middle" fill="#0F766E" font-size="8.5" font-weight="700">适合：所有专用 AI 机 / 捡漏机 / 服务器</text>
  <text x="632" y="193" text-anchor="middle" fill="#334155" font-size="7.9">推荐：Ubuntu 22.04 / 24.04 LTS Server</text>
</svg>'''
