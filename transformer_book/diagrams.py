"""
Publication-grade, ink-friendly vector SVG diagrams for
《图解 Transformer：从数学地基到全流程原理（零代码直觉版）》.
Designed specifically for Windows/Linux client developers and beginners:
- Zero code dumps
- Big, clear diagrams reproducing & annotating the 2017 paper "Attention Is All You Need" (Figure 1 & Figure 2)
- Step-by-step visual data transfer flow easy to recall at a glance.
"""

FONT_SANS = "'Noto Sans SC', 'Noto Sans', 'Microsoft YaHei', sans-serif"
FONT_MONO = "'Consolas', 'Courier New', monospace"


def svg_tf_cover_hero() -> str:
    """Cover visual: 4-step conceptual memory map: Minimal Math -> Paper Fig 1 Dual-Tower -> Attention & Multi-Head -> 10-Step Dataflow."""
    return f'''<svg viewBox="0 0 760 220" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-tfc" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
  </defs>

  <!-- Card 1: 6 Minimal Math Pieces -->
  <rect x="10" y="18" width="164" height="182" rx="8" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.6"/>
  <rect x="10" y="18" width="164" height="30" rx="8" fill="#1E3A5F"/>
  <rect x="10" y="36" width="164" height="12" fill="#1E3A5F"/>
  <text x="92" y="38" text-anchor="middle" fill="#FFFFFF" font-size="10.8" font-weight="700">1. 极简数学六块拼图</text>
  <rect x="21" y="58" width="142" height="35" rx="4" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="92" y="73" text-anchor="middle" fill="#1E3A5F" font-size="9.0" font-weight="700">向量 · 矩阵 · 转置 · 广播</text>
  <text x="92" y="86" text-anchor="middle" fill="#475569" font-size="7.8">横表竖过来 · 形状消消乐</text>
  <rect x="21" y="100" width="142" height="35" rx="4" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="92" y="115" text-anchor="middle" fill="#0F766E" font-size="9.0" font-weight="700">内积 · 范数 · Softmax</text>
  <text x="92" y="128" text-anchor="middle" fill="#475569" font-size="7.8">测方向相似度 · 打分变百分比</text>
  <rect x="21" y="142" width="142" height="46" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="92" y="157" text-anchor="middle" fill="#92400E" font-size="8.8" font-weight="700">梯度 · 交叉熵 · 数值稳定</text>
  <text x="92" y="171" text-anchor="middle" fill="#64748B" font-size="7.7">链式传锅 · 蒙眼下山 · 防爆表</text>
  <text x="92" y="183" text-anchor="middle" fill="#B45309" font-size="7.5" font-weight="700">零复杂推导 · 纯大白话直觉</text>

  <line x1="177" y1="109" x2="199" y2="109" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-tfc)"/>

  <!-- Card 2: Paper Figure 1 Architecture -->
  <rect x="203" y="18" width="164" height="182" rx="8" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.6"/>
  <rect x="203" y="18" width="164" height="30" rx="8" fill="#0F766E"/>
  <rect x="203" y="36" width="164" height="12" fill="#0F766E"/>
  <text x="285" y="38" text-anchor="middle" fill="#FFFFFF" font-size="10.8" font-weight="700">2. 原论文双塔全景图</text>
  <rect x="214" y="58" width="142" height="35" rx="4" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="285" y="73" text-anchor="middle" fill="#0F766E" font-size="9.0" font-weight="700">左塔：编码器 Encoder</text>
  <text x="285" y="86" text-anchor="middle" fill="#475569" font-size="7.8">双向通读原文 · 提炼理解笔记</text>
  <rect x="214" y="100" width="142" height="35" rx="4" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="285" y="115" text-anchor="middle" fill="#1E3A5F" font-size="9.0" font-weight="700">右塔：解码器 Decoder</text>
  <text x="285" y="128" text-anchor="middle" fill="#475569" font-size="7.8">边看已写前半句 · 边查左塔笔记</text>
  <rect x="214" y="142" width="142" height="46" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="285" y="157" text-anchor="middle" fill="#92400E" font-size="8.8" font-weight="700">1:1 还原 2017 论文大图</text>
  <text x="285" y="171" text-anchor="middle" fill="#64748B" font-size="7.7">中英双语对照标注</text>
  <text x="285" y="183" text-anchor="middle" fill="#0F766E" font-size="7.5" font-weight="700">告别死记硬背，一眼立住地图</text>

  <line x1="370" y1="109" x2="392" y2="109" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-tfc)"/>

  <!-- Card 3: Attention & Multi-Head -->
  <rect x="396" y="18" width="164" height="182" rx="8" fill="#FFFFFF" stroke="#B45309" stroke-width="1.6"/>
  <rect x="396" y="18" width="164" height="30" rx="8" fill="#B45309"/>
  <rect x="396" y="36" width="164" height="12" fill="#B45309"/>
  <text x="478" y="38" text-anchor="middle" fill="#FFFFFF" font-size="10.8" font-weight="700">3. 注意力与多头大图</text>
  <rect x="407" y="58" width="142" height="35" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="478" y="73" text-anchor="middle" fill="#92400E" font-size="9.0" font-weight="700">什么是注意力 Attention？</text>
  <text x="478" y="86" text-anchor="middle" fill="#475569" font-size="7.8">Q 寻人 × K 名牌 → 借走 V 干货</text>
  <rect x="407" y="100" width="142" height="35" rx="4" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="478" y="115" text-anchor="middle" fill="#1E3A5F" font-size="9.0" font-weight="700">什么是多头 Multi-Head？</text>
  <text x="478" y="128" text-anchor="middle" fill="#475569" font-size="7.8">8 个分身戴不同眼镜同时读句子</text>
  <rect x="407" y="142" width="142" height="46" rx="4" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="478" y="157" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">护航四件套直白拆解</text>
  <text x="478" y="171" text-anchor="middle" fill="#475569" font-size="7.7">位置印章 · 残差直通 · 稳压 · FFN</text>
  <text x="478" y="183" text-anchor="middle" fill="#1E3A5F" font-size="7.5" font-weight="700">看懂每个框到底在干什么</text>

  <line x1="563" y1="109" x2="585" y2="109" stroke="#0F766E" stroke-width="2" marker-end="url(#arr-tfc)"/>

  <!-- Card 4: End-to-End Transfer Flow -->
  <rect x="589" y="18" width="161" height="182" rx="8" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.6"/>
  <rect x="589" y="18" width="161" height="30" rx="8" fill="#1E3A5F"/>
  <rect x="589" y="36" width="161" height="12" fill="#1E3A5F"/>
  <text x="669" y="38" text-anchor="middle" fill="#FFFFFF" font-size="10.8" font-weight="700">4. 全流程一图记牢</text>
  <rect x="600" y="58" width="139" height="35" rx="4" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="669" y="73" text-anchor="middle" fill="#1E3A5F" font-size="9.0" font-weight="700">10 站地铁式传送图</text>
  <text x="669" y="86" text-anchor="middle" fill="#475569" font-size="7.8">追踪一句话从进门到吐字</text>
  <rect x="600" y="100" width="139" height="35" rx="4" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="669" y="115" text-anchor="middle" fill="#0F766E" font-size="9.0" font-weight="700">30 秒闭眼复盘口诀</text>
  <text x="669" y="128" text-anchor="middle" fill="#475569" font-size="7.8">进门两步 · 单层四件 · 出门两投</text>
  <rect x="600" y="142" width="139" height="46" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="669" y="157" text-anchor="middle" fill="#92400E" font-size="8.8" font-weight="700">零代码 · 纯原理认知</text>
  <text x="669" y="171" text-anchor="middle" fill="#475569" font-size="7.7">附论文/B站动画/微调权威链接</text>
  <text x="669" y="183" text-anchor="middle" fill="#92400E" font-size="7.5" font-weight="700">专为客户端与跨界开发者打造</text>
</svg>'''


def svg_math_part1_linear_algebra() -> str:
    """Ch1 Fig 1-1: Linear Algebra & Softmax — Shape, Transpose, Matrix Multiplication, Broadcast, Inner Product, Norm, Softmax."""
    return f'''<svg viewBox="0 0 760 280" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-m1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E3A5F"/>
    </marker>
    <marker id="arr-m2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
  </defs>

  <!-- Panel 1: Vector, Matrix, Shape & Transpose -->
  <rect x="8" y="8" width="366" height="128" rx="7" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <rect x="8" y="8" width="366" height="24" rx="7" fill="#1E3A5F"/>
  <rect x="8" y="22" width="366" height="10" fill="#1E3A5F"/>
  <text x="191" y="24" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">① 形状（Shape）与转置（Transpose, Aᵀ）：把横表竖过来</text>

  <!-- Original Matrix A (2x3) -->
  <text x="82" y="47" text-anchor="middle" fill="#1E3A5F" font-size="8.6" font-weight="700">原矩阵 A · 形状 [2行 × 3列]</text>
  <rect x="24" y="54" width="116" height="44" rx="4" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.2"/>
  <line x1="24" y1="76" x2="140" y2="76" stroke="#93C5FD"/>
  <line x1="63" y1="54" x2="63" y2="98" stroke="#93C5FD"/>
  <line x1="101" y1="54" x2="101" y2="98" stroke="#93C5FD"/>
  <text x="43" y="70" text-anchor="middle" fill="#1E3A5F" font-size="9" font-weight="700">1</text>
  <text x="82" y="70" text-anchor="middle" fill="#1E3A5F" font-size="9" font-weight="700">2</text>
  <text x="120" y="70" text-anchor="middle" fill="#1E3A5F" font-size="9" font-weight="700">3</text>
  <text x="43" y="91" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">4</text>
  <text x="82" y="91" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">5</text>
  <text x="120" y="91" text-anchor="middle" fill="#0F766E" font-size="9" font-weight="700">6</text>
  <text x="82" y="114" text-anchor="middle" fill="#64748B" font-size="7.8">每一行 = 1 个词的属性向量</text>

  <line x1="150" y1="76" x2="195" y2="76" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-m2)"/>
  <text x="172" y="68" text-anchor="middle" fill="#0F766E" font-size="8.0" font-weight="700">转置 Aᵀ</text>
  <text x="172" y="92" text-anchor="middle" fill="#64748B" font-size="7.3">行变列</text>

  <!-- Transposed Matrix A^T (3x2) -->
  <text x="278" y="47" text-anchor="middle" fill="#0F766E" font-size="8.6" font-weight="700">转置后 Aᵀ · 形状 [3行 × 2列]</text>
  <rect x="236" y="53" width="84" height="60" rx="4" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.2"/>
  <line x1="236" y1="73" x2="320" y2="73" stroke="#5EEAD4"/>
  <line x1="236" y1="93" x2="320" y2="93" stroke="#5EEAD4"/>
  <line x1="278" y1="53" x2="278" y2="113" stroke="#5EEAD4"/>
  <text x="257" y="67" text-anchor="middle" fill="#1E3A5F" font-size="8.8" font-weight="700">1</text>
  <text x="299" y="67" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">4</text>
  <text x="257" y="87" text-anchor="middle" fill="#1E3A5F" font-size="8.8" font-weight="700">2</text>
  <text x="299" y="87" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">5</text>
  <text x="257" y="107" text-anchor="middle" fill="#1E3A5F" font-size="8.8" font-weight="700">3</text>
  <text x="299" y="107" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">6</text>
  <text x="278" y="126" text-anchor="middle" fill="#0F766E" font-size="7.6" font-weight="700">目的：为了让 Q 和 Kᵀ 能对上形状相乘！</text>

  <!-- Panel 2: Matrix Multiplication & Broadcasting -->
  <rect x="386" y="8" width="366" height="128" rx="7" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <rect x="386" y="8" width="366" height="24" rx="7" fill="#0F766E"/>
  <rect x="386" y="22" width="366" height="10" fill="#0F766E"/>
  <text x="569" y="24" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">② 矩阵乘法（形状消消乐）与广播（Broadcasting 自动复印）</text>

  <rect x="398" y="42" width="342" height="42" rx="5" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="569" y="58" text-anchor="middle" fill="#1E3A5F" font-size="9.0" font-weight="700" font-family="{FONT_MONO}">[ 2 × <tspan fill="#DC2626">3</tspan> ]   ×   [ <tspan fill="#DC2626">3</tspan> × 4 ]   =   [ 2 × 4 ]</text>
  <text x="569" y="75" text-anchor="middle" fill="#475569" font-size="8.0">口诀：中间相邻的两个数字必须一样（<tspan fill="#DC2626" font-weight="700">3 和 3 抵消</tspan>），剩下两头就是新形状！</text>

  <rect x="398" y="90" width="342" height="38" rx="5" fill="#FFFBEB" stroke="#FCD34D"/>
  <text x="569" y="105" text-anchor="middle" fill="#92400E" font-size="8.5" font-weight="700">📢 什么是广播（Broadcasting）？—— 小表自动复印对齐大表！</text>
  <text x="569" y="120" text-anchor="middle" fill="#475569" font-size="7.9">当 <tspan font-family="{FONT_MONO}">[2行×3列]</tspan> 的大表 加上 <tspan font-family="{FONT_MONO}">[1行×3列]</tspan> 的单行向量时，系统自动把单行复印成 2 行再相加。</text>

  <!-- Panel 3: Inner Product (Dot Product) & Norm -->
  <rect x="8" y="146" width="366" height="126" rx="7" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <rect x="8" y="146" width="366" height="24" rx="7" fill="#1E3A5F"/>
  <rect x="8" y="160" width="366" height="10" fill="#1E3A5F"/>
  <text x="191" y="162" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">③ 内积（点积测方向相似度）与范数（Norm 测箭头长度）</text>

  <line x1="56" y1="246" x2="140" y2="246" stroke="#94A3B8" stroke-width="1.2"/>
  <line x1="56" y1="246" x2="56" y2="180" stroke="#94A3B8" stroke-width="1.2"/>
  <line x1="56" y1="246" x2="122" y2="192" stroke="#0F766E" stroke-width="2.2" marker-end="url(#arr-m2)"/>
  <text x="125" y="191" fill="#0F766E" font-size="8.2" font-weight="700">a [3, 4]</text>
  <line x1="56" y1="246" x2="128" y2="208" stroke="#1E3A5F" stroke-width="2.2" marker-end="url(#arr-m1)"/>
  <text x="131" y="213" fill="#1E3A5F" font-size="8.2" font-weight="700">b [4, 3]</text>

  <rect x="172" y="178" width="192" height="84" rx="5" fill="#F8FAFC" stroke="#E2E8F0"/>
  <text x="180" y="194" fill="#1E3A5F" font-size="8.3" font-weight="700">• 内积 (a·b)：对应位置相乘再相加</text>
  <text x="180" y="208" fill="#0F766E" font-size="8.0" font-family="{FONT_MONO}">3×4 + 4×3 = 24 (同向为正，垂直为0)</text>
  <text x="180" y="226" fill="#1E3A5F" font-size="8.3" font-weight="700">• 范数 (||a||)：箭头有多长（勾股定理）</text>
  <text x="180" y="240" fill="#475569" font-size="8.0" font-family="{FONT_MONO}">||a|| = √(3² + 4²) = √25 = 5</text>
  <text x="180" y="254" fill="#64748B" font-size="7.5">把向量除以自身范数，长度就变成标准 1！</text>

  <!-- Panel 4: Softmax Funnel -->
  <rect x="386" y="146" width="366" height="126" rx="7" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <rect x="386" y="146" width="366" height="24" rx="7" fill="#B45309"/>
  <rect x="386" y="160" width="366" height="10" fill="#B45309"/>
  <text x="569" y="162" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">④ Softmax 概率转换器：把任意正负打分变成 100% 饼图</text>

  <rect x="398" y="182" width="94" height="78" rx="5" fill="#F8FAFC" stroke="#CBD5E1"/>
  <text x="445" y="197" text-anchor="middle" fill="#334155" font-size="8.3" font-weight="700">原始打分</text>
  <text x="445" y="214" text-anchor="middle" fill="#0F766E" font-size="8.2" font-family="{FONT_MONO}">狗:   +3.0</text>
  <text x="445" y="231" text-anchor="middle" fill="#1E3A5F" font-size="8.2" font-family="{FONT_MONO}">疲惫: +1.0</text>
  <text x="445" y="248" text-anchor="middle" fill="#64748B" font-size="8.2" font-family="{FONT_MONO}">马路: -1.0</text>

  <line x1="495" y1="221" x2="515" y2="221" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-m1)"/>

  <rect x="518" y="182" width="102" height="78" rx="5" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="569" y="197" text-anchor="middle" fill="#92400E" font-size="8.2" font-weight="700">① 算 eˣ (消负数)</text>
  <text x="569" y="214" text-anchor="middle" fill="#0F766E" font-size="8.1" font-family="{FONT_MONO}">e³ ≈ 20.09</text>
  <text x="569" y="231" text-anchor="middle" fill="#1E3A5F" font-size="8.1" font-family="{FONT_MONO}">e¹ ≈  2.72</text>
  <text x="569" y="248" text-anchor="middle" fill="#64748B" font-size="8.1" font-family="{FONT_MONO}">e⁻¹ ≈ 0.37</text>

  <line x1="623" y1="221" x2="643" y2="221" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-m1)"/>

  <rect x="646" y="182" width="94" height="78" rx="5" fill="#F0FDFA" stroke="#14B8A6"/>
  <text x="693" y="197" text-anchor="middle" fill="#0F766E" font-size="8.2" font-weight="700">② 除以总和 23.18</text>
  <text x="693" y="214" text-anchor="middle" fill="#0F766E" font-size="8.4" font-weight="700" font-family="{FONT_MONO}">狗:   86.7%</text>
  <text x="693" y="231" text-anchor="middle" fill="#1E3A5F" font-size="8.2" font-family="{FONT_MONO}">疲惫: 11.7%</text>
  <text x="693" y="248" text-anchor="middle" fill="#64748B" font-size="8.2" font-family="{FONT_MONO}">马路:  1.6%</text>
</svg>'''


def svg_math_part2_calc_prob_float() -> str:
    """Ch1 Fig 1-2: Partial Derivative/Gradient/Chain Rule, Conditional Prob/Cross-Entropy, Gradient Descent, Float Stability."""
    return f'''<svg viewBox="0 0 760 275" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-c1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E3A5F"/>
    </marker>
    <marker id="arr-c2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#DC2626"/>
    </marker>
  </defs>

  <!-- Panel 1: Partial Derivative, Gradient & Chain Rule -->
  <rect x="8" y="8" width="366" height="124" rx="7" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <rect x="8" y="8" width="366" height="24" rx="7" fill="#1E3A5F"/>
  <rect x="8" y="22" width="366" height="10" fill="#1E3A5F"/>
  <text x="191" y="24" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">⑤ 偏导、梯度与链式法则：多层齿轮的“连环传锅”</text>

  <rect x="20" y="44" width="90" height="42" rx="5" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="65" y="62" text-anchor="middle" fill="#1E3A5F" font-size="8.5" font-weight="700">第 1 层齿轮 W₁</text>
  <text x="65" y="76" text-anchor="middle" fill="#475569" font-size="7.5">拧动 1 格 → 变 2 倍</text>

  <line x1="112" y1="65" x2="142" y2="65" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-c1)"/>

  <rect x="145" y="44" width="90" height="42" rx="5" fill="#F0FDFA" stroke="#14B8A6"/>
  <text x="190" y="62" text-anchor="middle" fill="#0F766E" font-size="8.5" font-weight="700">第 2 层齿轮 W₂</text>
  <text x="190" y="76" text-anchor="middle" fill="#475569" font-size="7.5">拧动 1 格 → 变 3 倍</text>

  <line x1="237" y1="65" x2="267" y2="65" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-c1)"/>

  <rect x="270" y="44" width="92" height="42" rx="5" fill="#FEF2F2" stroke="#FCA5A5"/>
  <text x="316" y="62" text-anchor="middle" fill="#991B1B" font-size="8.5" font-weight="700">最终误差 Loss</text>
  <text x="316" y="76" text-anchor="middle" fill="#DC2626" font-size="7.6" font-weight="700">总影响 = 2×3 = 6倍</text>

  <text x="20" y="104" fill="#1E3A5F" font-size="8.0">• <tspan font-weight="700">偏导数</tspan>：只拧其中一个旋钮，看误差变多少；<tspan font-weight="700">梯度</tspan>：所有旋钮偏导拼成的方向箭头。</text>
  <text x="20" y="120" fill="#0F766E" font-size="8.0">• <tspan font-weight="700">链式法则</tspan>：第 1 层对结局的影响 = 各层放大倍数直接相乘（反向传播的唯一原理）！</text>

  <!-- Panel 2: Conditional Prob & Cross-Entropy -->
  <rect x="386" y="8" width="366" height="124" rx="7" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <rect x="386" y="8" width="366" height="24" rx="7" fill="#0F766E"/>
  <rect x="386" y="22" width="366" height="10" fill="#0F766E"/>
  <text x="569" y="24" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">⑥ 条件概率 P(下一词|上文) 与交叉熵（猜错惩罚尺）</text>

  <rect x="398" y="42" width="342" height="38" rx="4" fill="#F0FDFA" stroke="#5EEAD4"/>
  <text x="569" y="57" text-anchor="middle" fill="#0F766E" font-size="8.6" font-weight="700">条件概率：P( “沸腾” | “水烧到100度会” ) = 92%</text>
  <text x="569" y="72" text-anchor="middle" fill="#475569" font-size="7.8">大模型生成的本质：在已知上文条件下，给词表里每个候选词算条件概率！</text>

  <rect x="398" y="86" width="342" height="38" rx="4" fill="#FFFBEB" stroke="#FCD34D"/>
  <text x="569" y="101" text-anchor="middle" fill="#92400E" font-size="8.5" font-weight="700">交叉熵（Cross-Entropy Loss = -ln(猜中正确答案的概率)）：</text>
  <text x="569" y="116" text-anchor="middle" fill="#475569" font-size="7.8">若标准答案被你猜 90% → 仅罚 0.1 分；若只猜 1% → 重罚 4.6 分！（越离谱罚得越狠）</text>

  <!-- Panel 3: Loss & Gradient Descent -->
  <rect x="8" y="142" width="366" height="124" rx="7" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <rect x="8" y="142" width="366" height="24" rx="7" fill="#B45309"/>
  <rect x="8" y="156" width="366" height="10" fill="#B45309"/>
  <text x="191" y="158" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">⑦ 损失函数（Loss 山谷）与梯度下降（蒙眼下山）</text>

  <!-- Valley curve -->
  <path d="M 30 182 Q 115 278 200 182" fill="none" stroke="#1E3A5F" stroke-width="2.2"/>
  <circle cx="52" cy="202" r="5" fill="#DC2626"/>
  <text x="48" y="192" fill="#DC2626" font-size="7.8" font-weight="700">起点(误差大)</text>
  <path d="M 57 206 L 82 224" stroke="#DC2626" stroke-width="1.8" marker-end="url(#arr-c2)"/>
  <circle cx="88" cy="227" r="4.5" fill="#B45309"/>
  <path d="M 94 229 L 110 232" stroke="#DC2626" stroke-width="1.6" marker-end="url(#arr-c2)"/>
  <circle cx="115" cy="231" r="5" fill="#0F766E"/>
  <text x="115" y="252" text-anchor="middle" fill="#0F766E" font-size="8.0" font-weight="700">谷底 (Loss最小!)</text>

  <rect x="208" y="176" width="154" height="80" rx="5" fill="#F8FAFC" stroke="#E2E8F0"/>
  <text x="216" y="193" fill="#1E3A5F" font-size="8.2" font-weight="700">• 梯度指向最陡上坡</text>
  <text x="216" y="210" fill="#0F766E" font-size="8.2" font-weight="700">• 反着梯度走 = 下山！</text>
  <text x="216" y="227" fill="#92400E" font-size="8.0">• 步长（学习率）：</text>
  <text x="216" y="241" fill="#475569" font-size="7.6">太大容易跨过山谷乱跳，</text>
  <text x="216" y="252" fill="#475569" font-size="7.6">太小下山慢如蜗牛。</text>

  <!-- Panel 4: Floating Point & Numerical Stability -->
  <rect x="386" y="142" width="366" height="124" rx="7" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.3"/>
  <rect x="386" y="142" width="366" height="24" rx="7" fill="#991B1B"/>
  <rect x="386" y="156" width="366" height="10" fill="#991B1B"/>
  <text x="569" y="158" text-anchor="middle" fill="#FFFFFF" font-size="9.6" font-weight="700">⑧ 浮点数与数值稳定性：为什么怕“爆表（NaN）”？</text>

  <rect x="398" y="176" width="342" height="80" rx="5" fill="#FEF2F2" stroke="#FCA5A5"/>
  <text x="410" y="194" fill="#991B1B" font-size="8.4" font-weight="700">⚠️ 计算机装小数的盒子容量有限（FP16 最大只能表示 65,504）：</text>
  <text x="410" y="211" fill="#334155" font-size="8.0">1. <tspan font-weight="700" fill="#DC2626">上溢爆表 (Overflow)</tspan>：若内积算出 100，求指数 e¹⁰⁰ = 2.6×10⁴³ → 直接撑爆变 NaN！</text>
  <text x="410" y="227" fill="#0F766E" font-size="8.0" font-weight="700">   → 解药 A：注意力算完内积必须立刻除以 √d_k，把数字压回 [-10, +10] 安全区！</text>
  <text x="410" y="244" fill="#0F766E" font-size="8.0" font-weight="700">   → 解药 B：每层加 LayerNorm（稳压器），防止 32 层矩阵连乘后数字越滚越大！</text>
</svg>'''


def svg_paper_figure1_full() -> str:
    """Ch2 Big Diagram: High-clarity bilingual reproduction of Figure 1 from 'Attention Is All You Need' (2017) with numbered flow 1-10."""
    return f'''<svg viewBox="0 0 760 440" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-p1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E3A5F"/>
    </marker>
    <marker id="arr-p1-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
    <marker id="arr-p1-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#B45309"/>
    </marker>
  </defs>

  <!-- Title Header -->
  <rect x="10" y="6" width="740" height="28" rx="6" fill="#1E3A5F"/>
  <text x="380" y="24" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">2017 原论文《Attention Is All You Need》Figure 1 全景架构大图（中英对照 + 传送编号 ①→⑩）</text>

  <!-- ==================== LEFT TOWER: ENCODER ==================== -->
  <rect x="24" y="102" width="318" height="232" rx="10" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="2"/>
  <rect x="34" y="112" width="94" height="22" rx="4" fill="#1E3A5F"/>
  <text x="81" y="127" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">编码器 Encoder (×N层)</text>
  <text x="235" y="126" text-anchor="middle" fill="#1E3A5F" font-size="8.5" font-weight="700">职责：双向通读源句子，提炼理解笔记</text>

  <!-- Encoder Input at Bottom -->
  <rect x="88" y="404" width="190" height="28" rx="5" fill="#F8FAFC" stroke="#1E3A5F" stroke-width="1.4"/>
  <text x="183" y="422" text-anchor="middle" fill="#1E3A5F" font-size="9.2" font-weight="700">输入原文 Inputs（例：“我 爱 机器 学习”）</text>

  <line x1="183" y1="404" x2="183" y2="386" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#arr-p1)"/>

  <!-- Step 1: Input Embedding -->
  <rect x="78" y="356" width="210" height="28" rx="5" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.4"/>
  <text x="183" y="374" text-anchor="middle" fill="#991B1B" font-size="9.0" font-weight="700">① 词嵌入 Input Embedding (字 → 512维向量)</text>

  <!-- Step 2: Positional Encoding -->
  <circle cx="183" cy="342" r="9" fill="#FFFBEB" stroke="#B45309" stroke-width="1.5"/>
  <text x="183" y="346" text-anchor="middle" fill="#92400E" font-size="10" font-weight="700">+</text>
  <rect x="18" y="331" width="136" height="22" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="86" y="345" text-anchor="middle" fill="#92400E" font-size="8.0" font-weight="700">② 位置编码 Positional Encoding</text>
  <line x1="154" y1="342" x2="173" y2="342" stroke="#B45309" stroke-width="1.4"/>

  <line x1="183" y1="333" x2="183" y2="314" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#arr-p1)"/>
  <!-- Split into Q, K, V arrows -->
  <path d="M 183 322 L 135 322 L 135 314" fill="none" stroke="#1E3A5F" stroke-width="1.4" marker-end="url(#arr-p1)"/>
  <path d="M 183 322 L 231 322 L 231 314" fill="none" stroke="#1E3A5F" stroke-width="1.4" marker-end="url(#arr-p1)"/>
  <text x="275" y="325" fill="#475569" font-size="7.6">一分为三 (V, K, Q)</text>

  <!-- Step 3: Encoder Multi-Head Attention -->
  <rect x="68" y="268" width="230" height="44" rx="6" fill="#FFFBEB" stroke="#B45309" stroke-width="1.6"/>
  <text x="183" y="287" text-anchor="middle" fill="#92400E" font-size="9.5" font-weight="700">③ 多头自注意力 Multi-Head Attention</text>
  <text x="183" y="302" text-anchor="middle" fill="#475569" font-size="8.0">全句所有词互相连线交换上下文（双向无遮挡）</text>

  <!-- Step 4: Add & Norm 1 -->
  <line x1="183" y1="268" x2="183" y2="254" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-p1)"/>
  <rect x="78" y="226" width="210" height="26" rx="4" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="183" y="243" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">④ 残差与归一化 Add &amp; Norm (留原稿+稳压)</text>
  <!-- Residual loop 1 -->
  <path d="M 183 326 L 44 326 L 44 239 L 76 239" fill="none" stroke="#0F766E" stroke-width="1.5" stroke-dasharray="3,2" marker-end="url(#arr-p1-g)"/>

  <!-- Step 5: Feed Forward -->
  <line x1="183" y1="226" x2="183" y2="210" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-p1)"/>
  <rect x="68" y="168" width="230" height="40" rx="6" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.6"/>
  <text x="183" y="186" text-anchor="middle" fill="#1E3A5F" font-size="9.5" font-weight="700">⑤ 前馈网络 Feed Forward (FFN)</text>
  <text x="183" y="200" text-anchor="middle" fill="#475569" font-size="8.0">每个词回工位独立消化特征（升维→激活→降维）</text>

  <!-- Add & Norm 2 -->
  <line x1="183" y1="168" x2="183" y2="156" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-p1)"/>
  <rect x="78" y="138" width="210" height="22" rx="4" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="183" y="153" text-anchor="middle" fill="#0F766E" font-size="8.6" font-weight="700">Add &amp; Norm (再次留原稿 + 稳压)</text>
  <!-- Residual loop 2 -->
  <path d="M 183 220 L 44 220 L 44 149 L 76 149" fill="none" stroke="#0F766E" stroke-width="1.5" stroke-dasharray="3,2" marker-end="url(#arr-p1-g)"/>

  <!-- ==================== CROSS-TOWER MEMORY BRIDGE ==================== -->
  <path d="M 183 138 L 183 92 L 368 92 L 368 232 L 458 232" fill="none" stroke="#B45309" stroke-width="2.6" marker-end="url(#arr-p1-a)"/>
  <rect x="202" y="70" width="154" height="32" rx="5" fill="#FFFBEB" stroke="#B45309" stroke-width="1.5"/>
  <text x="279" y="84" text-anchor="middle" fill="#92400E" font-size="8.4" font-weight="700">★ 跨塔传送带：送出 K 和 V</text>
  <text x="279" y="96" text-anchor="middle" fill="#B45309" font-size="7.5">左塔读懂的“原文记忆”供右塔随时查阅</text>

  <!-- ==================== RIGHT TOWER: DECODER ==================== -->
  <rect x="414" y="88" width="328" height="252" rx="10" fill="#F0FDFA" stroke="#0F766E" stroke-width="2"/>
  <rect x="424" y="96" width="96" height="20" rx="4" fill="#0F766E"/>
  <text x="472" y="110" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">解码器 Decoder (×N层)</text>
  <text x="630" y="110" text-anchor="middle" fill="#0F766E" font-size="8.4" font-weight="700">职责：一个词接一个词往外生成译文/回答</text>

  <!-- Decoder Input at Bottom -->
  <rect x="476" y="404" width="212" height="28" rx="5" fill="#F8FAFC" stroke="#0F766E" stroke-width="1.4"/>
  <text x="582" y="417" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">已生成的上文 Outputs (shifted right)</text>
  <text x="582" y="428" text-anchor="middle" fill="#64748B" font-size="7.5">例：已吐出 “&lt;起始&gt; I love”，正准备猜下一个词</text>

  <line x1="582" y1="404" x2="582" y2="386" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-p1-g)"/>

  <!-- Output Embedding -->
  <rect x="476" y="356" width="212" height="28" rx="5" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.4"/>
  <text x="582" y="374" text-anchor="middle" fill="#991B1B" font-size="9.0" font-weight="700">词嵌入 Output Embedding + 位置编码</text>

  <line x1="582" y1="356" x2="582" y2="334" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-p1-g)"/>

  <!-- Step 6: Masked Multi-Head Attention -->
  <rect x="462" y="294" width="240" height="38" rx="6" fill="#FFFBEB" stroke="#B45309" stroke-width="1.6"/>
  <text x="582" y="310" text-anchor="middle" fill="#92400E" font-size="9.2" font-weight="700">⑥ 掩码多头自注意力 Masked Multi-Head</text>
  <text x="582" y="324" text-anchor="middle" fill="#DC2626" font-size="7.8" font-weight="700">戴上防剧透眼罩：只能看前面已生成的字，禁止偷看未来！</text>

  <!-- Add & Norm -->
  <rect x="476" y="266" width="212" height="20" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <text x="582" y="280" text-anchor="middle" fill="#0F766E" font-size="8.2" font-weight="700">Add &amp; Norm (残差 + 归一化)</text>

  <!-- Step 7: Cross Multi-Head Attention -->
  <rect x="462" y="216" width="240" height="42" rx="6" fill="#FFFBEB" stroke="#B45309" stroke-width="1.8"/>
  <text x="582" y="233" text-anchor="middle" fill="#92400E" font-size="9.2" font-weight="700">⑦ 跨塔交叉注意力 Cross Multi-Head Attention</text>
  <text x="582" y="248" text-anchor="middle" fill="#475569" font-size="7.8">右塔出 Q (该翻哪了？) × 左塔送来的 K 和 V (查中文原文)</text>

  <!-- Add & Norm -->
  <rect x="476" y="190" width="212" height="20" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <text x="582" y="204" text-anchor="middle" fill="#0F766E" font-size="8.2" font-weight="700">Add &amp; Norm (残差 + 归一化)</text>

  <!-- Step 8: Decoder Feed Forward -->
  <rect x="462" y="146" width="240" height="36" rx="6" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.5"/>
  <text x="582" y="162" text-anchor="middle" fill="#1E3A5F" font-size="9.0" font-weight="700">⑧ 前馈网络 Feed Forward (FFN)</text>
  <text x="582" y="175" text-anchor="middle" fill="#475569" font-size="7.7">整合原文与译文线索，提炼下一词特征</text>

  <!-- Add & Norm -->
  <rect x="476" y="120" width="212" height="20" rx="4" fill="#FFFFFF" stroke="#0F766E"/>
  <text x="582" y="134" text-anchor="middle" fill="#0F766E" font-size="8.2" font-weight="700">Add &amp; Norm (残差 + 归一化)</text>

  <!-- Step 9 & 10: Top Exit Linear + Softmax -->
  <line x1="582" y1="120" x2="582" y2="74" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-p1-g)"/>
  <rect x="424" y="42" width="148" height="30" rx="5" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.5"/>
  <text x="498" y="56" text-anchor="middle" fill="#1E3A5F" font-size="8.8" font-weight="700">⑨ 线性层 Linear</text>
  <text x="498" y="68" text-anchor="middle" fill="#475569" font-size="7.4">投射到词表给 3 万候选词打分</text>

  <line x1="572" y1="57" x2="594" y2="57" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-p1-g)"/>

  <rect x="596" y="42" width="146" height="30" rx="5" fill="#0F766E"/>
  <text x="669" y="56" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">⑩ Softmax 选出最高概率词</text>
  <text x="669" y="68" text-anchor="middle" fill="#99F6E4" font-size="7.6" font-weight="700">吐出 “machine” (概率 89%)！</text>
</svg>'''


def svg_paper_figure2_attention_big() -> str:
    """Ch3 Big Diagram: 1:1 reproduction + plain-English explanation of Figure 2 from 'Attention Is All You Need' (Left: Scaled Dot-Product Attention; Right: Multi-Head Attention)."""
    return f'''<svg viewBox="0 0 760 360" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-f2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E3A5F"/>
    </marker>
    <marker id="arr-f2-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
    <marker id="arr-f2-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#B45309"/>
    </marker>
  </defs>

  <!-- ==================== LEFT HALF: SCALED DOT-PRODUCT ATTENTION ==================== -->
  <rect x="8" y="8" width="364" height="344" rx="8" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.6"/>
  <rect x="8" y="8" width="364" height="28" rx="8" fill="#1E3A5F"/>
  <rect x="8" y="24" width="364" height="12" fill="#1E3A5F"/>
  <text x="190" y="26" text-anchor="middle" fill="#FFFFFF" font-size="10.2" font-weight="700">论文 Figure 2 (左)：缩放点积注意力 Scaled Dot-Product Attention</text>

  <!-- Bottom Inputs Q, K, V -->
  <rect x="28" y="308" width="84" height="32" rx="5" fill="#FFFBEB" stroke="#B45309" stroke-width="1.5"/>
  <text x="70" y="323" text-anchor="middle" fill="#92400E" font-size="9.2" font-weight="700">Query (Q)</text>
  <text x="70" y="335" text-anchor="middle" fill="#64748B" font-size="7.5">手里的寻人启事</text>

  <rect x="132" y="308" width="84" height="32" rx="5" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <text x="174" y="323" text-anchor="middle" fill="#0F766E" font-size="9.2" font-weight="700">Key (K)</text>
  <text x="174" y="335" text-anchor="middle" fill="#64748B" font-size="7.5">胸前的身份名牌</text>

  <rect x="266" y="308" width="84" height="32" rx="5" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.5"/>
  <text x="308" y="323" text-anchor="middle" fill="#1E3A5F" font-size="9.2" font-weight="700">Value (V)</text>
  <text x="308" y="335" text-anchor="middle" fill="#64748B" font-size="7.5">兜里的真实干货</text>

  <!-- Arrows from Q and K to MatMul 1 -->
  <line x1="70" y1="308" x2="112" y2="282" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-f2)"/>
  <line x1="174" y1="308" x2="132" y2="282" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-f2)"/>

  <!-- Box 1: MatMul (Q * K^T) -->
  <rect x="38" y="250" width="184" height="30" rx="5" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.4"/>
  <text x="130" y="264" text-anchor="middle" fill="#1E3A5F" font-size="9.0" font-weight="700">① MatMul (矩阵乘法 Q · Kᵀ)</text>
  <text x="130" y="276" text-anchor="middle" fill="#475569" font-size="7.6">拿寻人启事刷所有人的胸牌，算内积相似度得分</text>

  <line x1="130" y1="250" x2="130" y2="234" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-f2)"/>

  <!-- Box 2: Scale (divide by sqrt(d_k)) -->
  <rect x="38" y="202" width="184" height="30" rx="5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.4"/>
  <text x="130" y="216" text-anchor="middle" fill="#92400E" font-size="9.0" font-weight="700">② Scale (除以 √d_k 降温)</text>
  <text x="130" y="228" text-anchor="middle" fill="#475569" font-size="7.6">缩小过热分数，防止后面算 eˣ 爆表或独裁</text>

  <line x1="130" y1="202" x2="130" y2="186" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-f2)"/>

  <!-- Box 3: Mask (opt.) -->
  <rect x="38" y="154" width="184" height="30" rx="5" fill="#FEF2F2" stroke="#EF4444" stroke-width="1.4" stroke-dasharray="4,2"/>
  <text x="130" y="168" text-anchor="middle" fill="#991B1B" font-size="9.0" font-weight="700">③ Mask (opt. 可选防剧透眼罩)</text>
  <text x="130" y="180" text-anchor="middle" fill="#475569" font-size="7.6">解码器专用：把未来词分数涂成 -∞ 禁止偷看</text>

  <line x1="130" y1="154" x2="130" y2="138" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-f2)"/>

  <!-- Box 4: Softmax -->
  <rect x="38" y="106" width="184" height="30" rx="5" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <text x="130" y="120" text-anchor="middle" fill="#0F766E" font-size="9.0" font-weight="700">④ Softmax (变成 100% 概率权重)</text>
  <text x="130" y="132" text-anchor="middle" fill="#475569" font-size="7.6">例：狗分到 78% 权重、疲惫 15%、马路 1%</text>

  <!-- Arrow from Softmax & V to Final MatMul -->
  <line x1="130" y1="106" x2="195" y2="82" stroke="#0F766E" stroke-width="1.6" marker-end="url(#arr-f2-g)"/>
  <line x1="308" y1="308" x2="308" y2="96" stroke="#1E3A5F" stroke-width="1.6"/>
  <line x1="308" y1="96" x2="235" y2="82" stroke="#1E3A5F" stroke-width="1.6" marker-end="url(#arr-f2)"/>

  <!-- Box 5: Final MatMul (Weights * V) -->
  <rect x="86" y="48" width="236" height="32" rx="6" fill="#1E3A5F"/>
  <text x="204" y="63" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">⑤ MatMul (按百分比打包抽取 V 干货)</text>
  <text x="204" y="75" text-anchor="middle" fill="#99F6E4" font-size="7.6">输出：融合了上下文的全新词向量（“它”已变成“疲惫的狗”）</text>

  <!-- ==================== RIGHT HALF: MULTI-HEAD ATTENTION ==================== -->
  <rect x="388" y="8" width="364" height="344" rx="8" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.6"/>
  <rect x="388" y="8" width="364" height="28" rx="8" fill="#0F766E"/>
  <rect x="388" y="24" width="364" height="12" fill="#0F766E"/>
  <text x="570" y="26" text-anchor="middle" fill="#FFFFFF" font-size="10.2" font-weight="700">论文 Figure 2 (右)：多头注意力 Multi-Head Attention (h=8头并行)</text>

  <!-- Bottom V, K, Q inputs -->
  <rect x="424" y="310" width="76" height="28" rx="4" fill="#EFF4FA" stroke="#1E3A5F"/>
  <text x="462" y="328" text-anchor="middle" fill="#1E3A5F" font-size="9.0" font-weight="700">V (512维)</text>
  <rect x="532" y="310" width="76" height="28" rx="4" fill="#F0FDFA" stroke="#0F766E"/>
  <text x="570" y="328" text-anchor="middle" fill="#0F766E" font-size="9.0" font-weight="700">K (512维)</text>
  <rect x="640" y="310" width="76" height="28" rx="4" fill="#FFFBEB" stroke="#B45309"/>
  <text x="678" y="328" text-anchor="middle" fill="#92400E" font-size="9.0" font-weight="700">Q (512维)</text>

  <line x1="462" y1="310" x2="462" y2="288" stroke="#1E3A5F" stroke-width="1.5" marker-end="url(#arr-f2)"/>
  <line x1="570" y1="310" x2="570" y2="288" stroke="#0F766E" stroke-width="1.5" marker-end="url(#arr-f2-g)"/>
  <line x1="678" y1="310" x2="678" y2="288" stroke="#B45309" stroke-width="1.5" marker-end="url(#arr-f2-a)"/>

  <!-- Step 1: Linear Projections (Splitting into 8 heads) -->
  <rect x="408" y="250" width="324" height="36" rx="5" fill="#F8FAFC" stroke="#64748B" stroke-width="1.3"/>
  <text x="570" y="266" text-anchor="middle" fill="#1E3A5F" font-size="9.0" font-weight="700">① 8 组线性投影矩阵 Linear (把 512 维切成 8 份 × 64 维)</text>
  <text x="570" y="280" text-anchor="middle" fill="#475569" font-size="7.7">就像把一句话复印 8 份，发给 8 位戴不同滤镜眼镜的审稿专家</text>

  <!-- Step 2: Parallel Heads 1..8 -->
  <rect x="406" y="158" width="76" height="72" rx="5" fill="#FFFBEB" stroke="#B45309" stroke-width="1.4"/>
  <text x="444" y="176" text-anchor="middle" fill="#92400E" font-size="8.6" font-weight="700">Head 1 (64维)</text>
  <text x="444" y="191" text-anchor="middle" fill="#475569" font-size="7.5">跑一遍左图漏斗</text>
  <text x="444" y="205" text-anchor="middle" fill="#B45309" font-size="7.5" font-weight="700">专盯：代词指代</text>
  <text x="444" y="218" text-anchor="middle" fill="#64748B" font-size="7.2">(“它” → “狗”)</text>

  <rect x="490" y="158" width="76" height="72" rx="5" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="528" y="176" text-anchor="middle" fill="#0F766E" font-size="8.6" font-weight="700">Head 2 (64维)</text>
  <text x="528" y="191" text-anchor="middle" fill="#475569" font-size="7.5">跑一遍左图漏斗</text>
  <text x="528" y="205" text-anchor="middle" fill="#0F766E" font-size="7.5" font-weight="700">专盯：动作主谓</text>
  <text x="528" y="218" text-anchor="middle" fill="#64748B" font-size="7.2">(“狗” → “没过”)</text>

  <rect x="574" y="158" width="76" height="72" rx="5" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.4"/>
  <text x="612" y="176" text-anchor="middle" fill="#1E3A5F" font-size="8.6" font-weight="700">Head 3 (64维)</text>
  <text x="612" y="191" text-anchor="middle" fill="#475569" font-size="7.5">跑一遍左图漏斗</text>
  <text x="612" y="205" text-anchor="middle" fill="#1E3A5F" font-size="7.5" font-weight="700">专盯：因果程度</text>
  <text x="612" y="218" text-anchor="middle" fill="#64748B" font-size="7.2">(“疲惫” ↔ “太累”)</text>

  <rect x="658" y="158" width="76" height="72" rx="5" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.4"/>
  <text x="696" y="176" text-anchor="middle" fill="#334155" font-size="8.6" font-weight="700">Head 4..8</text>
  <text x="696" y="191" text-anchor="middle" fill="#475569" font-size="7.5">其余 5 个小头</text>
  <text x="696" y="205" text-anchor="middle" fill="#334155" font-size="7.5" font-weight="700">时态/修饰/语序</text>
  <text x="696" y="218" text-anchor="middle" fill="#64748B" font-size="7.2">8 头同时并行算!</text>

  <line x1="444" y1="250" x2="444" y2="232" stroke="#1E3A5F" stroke-width="1.4" marker-end="url(#arr-f2)"/>
  <line x1="528" y1="250" x2="528" y2="232" stroke="#1E3A5F" stroke-width="1.4" marker-end="url(#arr-f2)"/>
  <line x1="612" y1="250" x2="612" y2="232" stroke="#1E3A5F" stroke-width="1.4" marker-end="url(#arr-f2)"/>
  <line x1="696" y1="250" x2="696" y2="232" stroke="#1E3A5F" stroke-width="1.4" marker-end="url(#arr-f2)"/>

  <!-- Step 3: Concat -->
  <line x1="444" y1="158" x2="510" y2="138" stroke="#0F766E" stroke-width="1.4"/>
  <line x1="528" y1="158" x2="550" y2="138" stroke="#0F766E" stroke-width="1.4"/>
  <line x1="612" y1="158" x2="590" y2="138" stroke="#0F766E" stroke-width="1.4"/>
  <line x1="696" y1="158" x2="630" y2="138" stroke="#0F766E" stroke-width="1.4"/>

  <rect x="428" y="106" width="284" height="30" rx="5" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.5"/>
  <text x="570" y="120" text-anchor="middle" fill="#0F766E" font-size="9.0" font-weight="700">③ Concat (把 8 份 64 维笔记首尾拼接回 512 维)</text>
  <text x="570" y="132" text-anchor="middle" fill="#475569" font-size="7.6">[64 | 64 | 64 | 64 | 64 | 64 | 64 | 64] → 完整 512 维长向量</text>

  <line x1="570" y1="106" x2="570" y2="82" stroke="#0F766E" stroke-width="1.6" marker-end="url(#arr-f2-g)"/>

  <!-- Step 4: Final Linear W_O -->
  <rect x="428" y="48" width="284" height="32" rx="6" fill="#0F766E"/>
  <text x="570" y="63" text-anchor="middle" fill="#FFFFFF" font-size="9.2" font-weight="700">④ Linear (乘总汇矩阵 W_O 交叉融合 8 位专家意见)</text>
  <text x="570" y="75" text-anchor="middle" fill="#99F6E4" font-size="7.6">输出：既懂指代、又懂语法和因果的终极注意力表示！</text>
</svg>'''


def svg_supporting_blocks_visual() -> str:
    """Ch4 Visual: Positional Encoding wave clock, Add & Norm (Residual bypass + LayerNorm stabilizer), and FFN expand-shrink."""
    return f'''<svg viewBox="0 0 760 225" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-sb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E3A5F"/>
    </marker>
    <marker id="arr-sba" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#B45309"/>
    </marker>
  </defs>

  <!-- Panel 1: Positional Encoding -->
  <rect x="8" y="10" width="238" height="205" rx="7" fill="#FFFFFF" stroke="#1E3A5F" stroke-width="1.4"/>
  <rect x="8" y="10" width="238" height="26" rx="7" fill="#1E3A5F"/>
  <rect x="8" y="24" width="238" height="12" fill="#1E3A5F"/>
  <text x="127" y="28" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">① 位置编码 Positional Encoding</text>

  <rect x="20" y="48" width="214" height="36" rx="4" fill="#EFF4FA" stroke="#93C5FD"/>
  <text x="127" y="64" text-anchor="middle" fill="#1E3A5F" font-size="8.6" font-weight="700">原始词向量 (只有字义，没有顺序)</text>
  <text x="127" y="77" text-anchor="middle" fill="#475569" font-size="7.6">[0.25, -0.40, 0.80, 0.12 ...]</text>

  <text x="127" y="100" text-anchor="middle" fill="#B45309" font-size="13" font-weight="700">⊕ 直接对应相加</text>

  <rect x="20" y="108" width="214" height="40" rx="4" fill="#FFFBEB" stroke="#F59E0B"/>
  <text x="127" y="124" text-anchor="middle" fill="#92400E" font-size="8.6" font-weight="700">座位号波纹印章 (第 1 号位专属波形)</text>
  <text x="127" y="139" text-anchor="middle" fill="#B45309" font-size="7.6">[+0.01, +0.99, +0.05, +0.98 ...]</text>

  <rect x="20" y="158" width="214" height="44" rx="4" fill="#F0FDFA" stroke="#14B8A6"/>
  <text x="127" y="175" text-anchor="middle" fill="#0F766E" font-size="8.6" font-weight="700">带位置印章的词向量</text>
  <text x="127" y="190" text-anchor="middle" fill="#475569" font-size="7.6">从此“狗咬人”和“人咬狗”再也不会搞混！</text>

  <!-- Panel 2: Add & Norm -->
  <rect x="258" y="10" width="244" height="205" rx="7" fill="#FFFFFF" stroke="#0F766E" stroke-width="1.4"/>
  <rect x="258" y="10" width="244" height="26" rx="7" fill="#0F766E"/>
  <rect x="258" y="24" width="244" height="12" fill="#0F766E"/>
  <text x="380" y="28" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">② Add &amp; Norm (原稿直通 + 稳压)</text>

  <rect x="315" y="176" width="130" height="24" rx="4" fill="#EFF4FA" stroke="#1E3A5F"/>
  <text x="380" y="192" text-anchor="middle" fill="#1E3A5F" font-size="8.5" font-weight="700">本层输入原稿 X</text>

  <line x1="380" y1="176" x2="380" y2="156" stroke="#1E3A5F" stroke-width="1.5" marker-end="url(#arr-sb)"/>

  <rect x="305" y="122" width="150" height="32" rx="4" fill="#F8FAFC" stroke="#64748B"/>
  <text x="380" y="136" text-anchor="middle" fill="#334155" font-size="8.5" font-weight="700">注意力 / FFN 加工结果 F(X)</text>
  <text x="380" y="148" text-anchor="middle" fill="#64748B" font-size="7.4">(只负责提供本层的增量新信息)</text>

  <!-- Residual bypass arrow -->
  <path d="M 315 188 L 274 188 L 274 97 L 312 97" fill="none" stroke="#B45309" stroke-width="2" stroke-dasharray="3,2" marker-end="url(#arr-sba)"/>
  <text x="290" y="142" text-anchor="middle" fill="#B45309" font-size="7.6" font-weight="700">直通车</text>

  <line x1="380" y1="122" x2="380" y2="110" stroke="#1E3A5F" stroke-width="1.5"/>
  <rect x="315" y="84" width="130" height="26" rx="4" fill="#FFFBEB" stroke="#B45309" stroke-width="1.4"/>
  <text x="380" y="101" text-anchor="middle" fill="#92400E" font-size="8.6" font-weight="700">Add：X + F(X) 防忘原稿</text>

  <line x1="380" y1="84" x2="380" y2="72" stroke="#1E3A5F" stroke-width="1.5" marker-end="url(#arr-sb)"/>
  <rect x="295" y="44" width="170" height="26" rx="4" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="380" y="61" text-anchor="middle" fill="#0F766E" font-size="8.6" font-weight="700">Norm：拉回 [-1,+1] 防数值爆表</text>

  <!-- Panel 3: Feed-Forward Network (FFN) -->
  <rect x="514" y="10" width="238" height="205" rx="7" fill="#FFFFFF" stroke="#B45309" stroke-width="1.4"/>
  <rect x="514" y="10" width="238" height="26" rx="7" fill="#B45309"/>
  <rect x="514" y="24" width="238" height="12" fill="#B45309"/>
  <text x="633" y="28" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">③ 前馈网络 FFN (回工位独立消化)</text>

  <rect x="573" y="172" width="120" height="26" rx="4" fill="#EFF4FA" stroke="#1E3A5F"/>
  <text x="633" y="189" text-anchor="middle" fill="#1E3A5F" font-size="8.4" font-weight="700">输入向量 (512 维)</text>

  <line x1="633" y1="172" x2="633" y2="146" stroke="#1E3A5F" stroke-width="1.5" marker-end="url(#arr-sb)"/>
  <text x="692" y="162" fill="#0F766E" font-size="7.6" font-weight="700">① 升维拉宽 4 倍</text>

  <rect x="528" y="102" width="210" height="42" rx="5" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
  <text x="633" y="119" text-anchor="middle" fill="#92400E" font-size="8.8" font-weight="700">中间宽层 (2048 维) + ReLU 非线性激活</text>
  <text x="633" y="134" text-anchor="middle" fill="#475569" font-size="7.5">摊开在桌面上过滤无效负数，查阅脑内常识库</text>

  <line x1="633" y1="102" x2="633" y2="76" stroke="#1E3A5F" stroke-width="1.5" marker-end="url(#arr-sb)"/>
  <text x="692" y="92" fill="#1E3A5F" font-size="7.6" font-weight="700">② 降维压回原尺寸</text>

  <rect x="573" y="46" width="120" height="28" rx="4" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="633" y="64" text-anchor="middle" fill="#0F766E" font-size="8.5" font-weight="700">输出向量 (512 维)</text>
</svg>'''


def svg_end_to_end_flow_map() -> str:
    """Ch5 Master Subway Map: 10-station end-to-end trace of '我 爱 AI' -> 'I love AI' so the reader can recall the whole flow in 10 seconds."""
    return f'''<svg viewBox="0 0 760 270" xmlns="http://www.w3.org/2000/svg" font-family="{FONT_SANS}">
  <defs>
    <marker id="arr-sub" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E3A5F"/>
    </marker>
    <marker id="arr-sub-g" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#0F766E"/>
    </marker>
    <marker id="arr-sub-a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#B45309"/>
    </marker>
  </defs>

  <rect x="8" y="6" width="744" height="26" rx="5" fill="#1E3A5F"/>
  <text x="380" y="23" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">一张图印在脑海里：一句话在 Transformer 里的 10 站传送地铁图（以“我 爱 AI → I love AI”为例）</text>

  <!-- ROW 1: ENCODER STATIONS (1 -> 5) -->
  <text x="16" y="48" fill="#1E3A5F" font-size="9.0" font-weight="700">【上半程：左塔编码器 Encoder —— 一次性并行读懂中文原文“我 爱 AI”】</text>

  <!-- Station 1 -->
  <rect x="12" y="56" width="128" height="72" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.4"/>
  <text x="76" y="73" text-anchor="middle" fill="#1E3A5F" font-size="8.8" font-weight="700">① 分词与查嵌入表</text>
  <text x="76" y="88" text-anchor="middle" fill="#0F172A" font-size="7.8">“我 / 爱 / AI”</text>
  <text x="76" y="102" text-anchor="middle" fill="#0F766E" font-size="7.8" font-family="{FONT_MONO}">形状: [3 × 512]</text>
  <text x="76" y="116" text-anchor="middle" fill="#64748B" font-size="7.3">3个词各拿512个属性小数</text>

  <line x1="142" y1="92" x2="158" y2="92" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#arr-sub)"/>

  <!-- Station 2 -->
  <rect x="161" y="56" width="128" height="72" rx="6" fill="#FFFBEB" stroke="#B45309" stroke-width="1.4"/>
  <text x="225" y="73" text-anchor="middle" fill="#92400E" font-size="8.8" font-weight="700">② 盖位置印章 (+PE)</text>
  <text x="225" y="88" text-anchor="middle" fill="#475569" font-size="7.8">加上 1/2/3 号座位波形</text>
  <text x="225" y="102" text-anchor="middle" fill="#0F766E" font-size="7.8" font-family="{FONT_MONO}">形状不变: [3 × 512]</text>
  <text x="225" y="116" text-anchor="middle" fill="#64748B" font-size="7.3">锁死词的先后语序</text>

  <line x1="291" y1="92" x2="307" y2="92" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#arr-sub)"/>

  <!-- Station 3 -->
  <rect x="310" y="56" width="142" height="72" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.4"/>
  <text x="381" y="73" text-anchor="middle" fill="#1E3A5F" font-size="8.8" font-weight="700">③ 多头自注意力 + 稳压</text>
  <text x="381" y="88" text-anchor="middle" fill="#475569" font-size="7.7">变出 Q/K/V，3个词互相刷卡</text>
  <text x="381" y="102" text-anchor="middle" fill="#0F766E" font-size="7.8" font-family="{FONT_MONO}">Add&amp;Norm → [3 × 512]</text>
  <text x="381" y="116" text-anchor="middle" fill="#64748B" font-size="7.3">每个词都装进了全句上下文</text>

  <line x1="454" y1="92" x2="470" y2="92" stroke="#1E3A5F" stroke-width="1.8" marker-end="url(#arr-sub)"/>

  <!-- Station 4 -->
  <rect x="473" y="56" width="128" height="72" rx="6" fill="#EFF4FA" stroke="#1E3A5F" stroke-width="1.4"/>
  <text x="537" y="73" text-anchor="middle" fill="#1E3A5F" font-size="8.8" font-weight="700">④ FFN 消化 (×6层循环)</text>
  <text x="537" y="88" text-anchor="middle" fill="#475569" font-size="7.7">升维 2048 → 激活 → 压回 512</text>
  <text x="537" y="102" text-anchor="middle" fill="#0F766E" font-size="7.8" font-family="{FONT_MONO}">重复 6 层 → [3 × 512]</text>
  <text x="537" y="116" text-anchor="middle" fill="#64748B" font-size="7.3">彻底吃透中文深层含义</text>

  <line x1="603" y1="92" x2="619" y2="92" stroke="#B45309" stroke-width="2" marker-end="url(#arr-sub-a)"/>

  <!-- Station 5 -->
  <rect x="622" y="56" width="126" height="72" rx="6" fill="#FFFBEB" stroke="#B45309" stroke-width="1.8"/>
  <text x="685" y="73" text-anchor="middle" fill="#92400E" font-size="8.8" font-weight="700">⑤ 导出原文记忆 K, V</text>
  <text x="685" y="88" text-anchor="middle" fill="#B45309" font-size="7.8" font-weight="700">左塔使命完成！</text>
  <text x="685" y="102" text-anchor="middle" fill="#475569" font-size="7.5">把 3 个中文词的 K 和 V</text>
  <text x="685" y="116" text-anchor="middle" fill="#475569" font-size="7.5">挂在空中供右塔随时查阅</text>

  <!-- Turn-around arrow from Station 5 to Station 6 -->
  <path d="M 685 128 L 685 144 L 76 144 L 76 164" fill="none" stroke="#B45309" stroke-width="2" stroke-dasharray="4,2" marker-end="url(#arr-sub-a)"/>

  <!-- ROW 2: DECODER STATIONS (6 -> 10) -->
  <text x="16" y="158" fill="#0F766E" font-size="9.0" font-weight="700">【下半程：右塔解码器 Decoder —— 自回归循环，一次猜一个英文词（当前已吐出 “&lt;起始&gt; I”，正准备猜 “love”）】</text>

  <!-- Station 6 -->
  <rect x="12" y="166" width="128" height="88" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="76" y="183" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">⑥ 已生成词进右塔</text>
  <text x="76" y="198" text-anchor="middle" fill="#0F172A" font-size="7.8">输入: “&lt;起始&gt; I”</text>
  <text x="76" y="212" text-anchor="middle" fill="#475569" font-size="7.6">查嵌入表 + 盖位置印章</text>
  <text x="76" y="226" text-anchor="middle" fill="#0F766E" font-size="7.8" font-family="{FONT_MONO}">形状: [2 × 512]</text>
  <text x="76" y="241" text-anchor="middle" fill="#64748B" font-size="7.2">代表当前已写出的2个词</text>

  <line x1="142" y1="210" x2="158" y2="210" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-sub-g)"/>

  <!-- Station 7 -->
  <rect x="161" y="166" width="128" height="88" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="225" y="183" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">⑦ 掩码自注意力</text>
  <text x="225" y="198" text-anchor="middle" fill="#DC2626" font-size="7.7" font-weight="700">戴防剧透眼罩 (-∞)</text>
  <text x="225" y="212" text-anchor="middle" fill="#475569" font-size="7.5">回顾自己刚写了 “I”</text>
  <text x="225" y="226" text-anchor="middle" fill="#475569" font-size="7.5">知道主语已经翻译完了</text>
  <text x="225" y="241" text-anchor="middle" fill="#0F766E" font-size="7.6" font-family="{FONT_MONO}">Add&amp;Norm → [2 × 512]</text>

  <line x1="291" y1="210" x2="307" y2="210" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-sub-g)"/>

  <!-- Station 8 -->
  <rect x="310" y="166" width="142" height="88" rx="6" fill="#FFFBEB" stroke="#B45309" stroke-width="1.6"/>
  <text x="381" y="183" text-anchor="middle" fill="#92400E" font-size="8.8" font-weight="700">⑧ 跨塔交叉注意力 ★</text>
  <text x="381" y="198" text-anchor="middle" fill="#475569" font-size="7.6">右塔拿 “I” 的 Q 去刷第 ⑤ 站</text>
  <text x="381" y="212" text-anchor="middle" fill="#475569" font-size="7.6">左塔的中文 K：“我”已翻完，</text>
  <text x="381" y="226" text-anchor="middle" fill="#B45309" font-size="7.7" font-weight="700">90% 注意力锁定中文“爱”的 V!</text>
  <text x="381" y="241" text-anchor="middle" fill="#0F766E" font-size="7.6" font-family="{FONT_MONO}">Add&amp;Norm → [2 × 512]</text>

  <line x1="454" y1="210" x2="470" y2="210" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-sub-g)"/>

  <!-- Station 9 -->
  <rect x="473" y="166" width="128" height="88" rx="6" fill="#F0FDFA" stroke="#0F766E" stroke-width="1.4"/>
  <text x="537" y="183" text-anchor="middle" fill="#0F766E" font-size="8.8" font-weight="700">⑨ FFN + 线性层打分</text>
  <text x="537" y="198" text-anchor="middle" fill="#475569" font-size="7.5">经 FFN 消化 (×6层) 后，</text>
  <text x="537" y="212" text-anchor="middle" fill="#475569" font-size="7.5">取最后一个向量乘 Linear</text>
  <text x="537" y="226" text-anchor="middle" fill="#1E3A5F" font-size="7.6" font-weight="700">给 3 万个英文候选词打分</text>
  <text x="537" y="241" text-anchor="middle" fill="#0F766E" font-size="7.6" font-family="{FONT_MONO}">[1×512] → [1×30000]</text>

  <line x1="603" y1="210" x2="619" y2="210" stroke="#0F766E" stroke-width="1.8" marker-end="url(#arr-sub-g)"/>

  <!-- Station 10 -->
  <rect x="622" y="166" width="126" height="88" rx="6" fill="#0F766E"/>
  <text x="685" y="184" text-anchor="middle" fill="#FFFFFF" font-size="8.8" font-weight="700">⑩ Softmax 吐字 &amp; 循环</text>
  <text x="685" y="200" text-anchor="middle" fill="#99F6E4" font-size="8.0" font-weight="700">“love” 概率 94% 胜出!</text>
  <text x="685" y="216" text-anchor="middle" fill="#FFFFFF" font-size="7.5">把 “love” 拼回第 ⑥ 站入口</text>
  <text x="685" y="230" text-anchor="middle" fill="#FFFFFF" font-size="7.5">下一轮吐出 “AI” → “&lt;结束&gt;”</text>
  <text x="685" y="244" text-anchor="middle" fill="#FCD34D" font-size="7.5" font-weight="700">整句翻译大功告成！</text>
</svg>'''
