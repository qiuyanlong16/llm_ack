# 📘 拆开大语言模型：从 Llama 2 7B 到前沿部署的轻量指南

> **Dissecting Large Language Models: A Practical Desk Guide from Llama 2 7B to Modern Deployment**

一本专为**日常案头学习与持续更新**设计的轻量 LLM 系统入门手册：从在磁盘上拆解真实的 Llama 2 7B 权重文件出发，由浅入深贯通架构原理、训练演进、主流模型分类、科学评测对比、量化与本地/生产部署，以及 RAG / Agent / MCP 前瞻趋势。

---

## 🌐 在线阅读 & 📄 打印版下载

- **在线互动电子书（GitHub Pages）**：👉 **https://qiuyanlong16.github.io/llm_ack/**
  - 支持侧边栏目录导航、全文搜索（快捷键 `/`）、☀️ 纸白 / 📜 护眼 / 🌙 夜间主题、图文点击放大、7 天交互式打卡与内置 **🧮 显存 & 吐字速度速算器**。
- **A4 护眼打印版 PDF（共 26 页 / 13 张双面纸）**：👉 [LLM轻量学习手册_从Llama2到前沿部署.pdf](./LLM轻量学习手册_从Llama2到前沿部署.pdf)

---

## 📖 内容架构

| 部分 | 章节 | 核心主题 |
| :--- | :--- | :--- |
| **第一部分 · 拆开黑盒** | 第 1–3 章 | 程序 vs 权重文件、bit/Byte 与 FP16/BF16/FP8、Transformer 67 亿参数解剖、Dense vs MoE、推理 5 步、QKVO、KV Cache 与 GQA/MLA |
| **第二部分 · 训练与评测** | 第 4–6 章 | Pre-training / SFT / RLHF / RLVR(GRPO)、LoRA/QLoRA、六大主流模型分类、`config.json` 解读、权威榜单与防刷榜、自建黄金自测集 |
| **第三部分 · 部署与前瞻** | 第 7–8 章 | 量化三对象（W/A/KV）与 GPTQ/AWQ/GGUF、Prefill vs Decode & MTP、统一内存与显存核算、vLLM/MLX Serve、FDE 实战、RAG/Agent/MCP 与五大趋势 |
| **案头速查附录** | 附录 A & B | 核心公式与十条铁律一页卡、37 个核心中英双语词汇表（A–Z）、7 天打卡清单 |

---

## 🛠️ 如何随时更新内容并同步发布

本书采用**单一数据源（Single Source of Truth）**构建，修改任意章节即可一键同步更新 PDF 与网页版：

```bash
# 1. 编辑 book/chapters/ 下对应章节（如 ch07.html）或 book/diagrams.py

# 2. 一键重新编译 A4 PDF + GitHub Pages 网页版 (docs/index.html)
python book/build_all.py

# 3. 提交并推送，GitHub Pages 会自动更新线上电子书
git add .
git commit -m "docs: update chapters"
git push
```

> 依赖环境：Python 3.10+（`pymupdf`、`pillow`）以及本机已安装的 Chrome 或 Edge（仅编译 PDF 时需要；单独更新网页版运行 `python book/build_web.py` 无需浏览器）。
