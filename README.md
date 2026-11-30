# 📘 Dissecting Large Language Models: A Practical Desk Guide from Llama 2 7B to Modern Deployment

A lightweight, systematically structured handbook for learning Large Language Models (LLMs) from the ground up—starting by dissecting a real **Llama 2 7B** checkpoint on disk (`< 500` lines of code + `13.5 GB` of weights), and progressing through Transformer internals, training lifecycles, model taxonomy, scientific evaluation, quantization, local/production deployment, and forward-looking engineering trends (**RAG / Agent / MCP**).

---

## 🌐 Online E-Book & 📄 Printable PDF

- **Interactive Web E-Book (GitHub Pages)**: 👉 **https://qiuyanlong16.github.io/llm_ack/**
  - Sidebar table of contents, instant full-text search (`/` shortcut), **Light / Sepia / Dark** reading themes, font-size controls, click-to-zoom diagrams, interactive 7-day study checklist, and a built-in **🧮 VRAM & Decode Speed Calculator**.
- **Print-Ready A4 PDF (26 pages / 13 double-sided sheets)**: 👉 [LLM轻量学习手册_从Llama2到前沿部署.pdf](./LLM轻量学习手册_从Llama2到前沿部署.pdf)
- **Companion Book 1 · Visualizing the Transformer: Minimal Math to End-to-End Flow (Standalone PDF + Web)**:
  - Interactive Web E-Book: 👉 [docs/transformer.html](./docs/transformer.html) (includes built-in **🧮 Attention Scaling & Softmax Simulator**)
  - Standalone Print-Ready A4 PDF (18 pages / 9 double-sided sheets): 👉 [图解Transformer_从数学地基到全流程原理.pdf](./图解Transformer_从数学地基到全流程原理.pdf)
  - Rebuild Transformer guide: `python transformer_book/build_all.py`
- **Companion Book 2 · AI Hardware Guide (Standalone PDF + Web)**:
  - Interactive Web E-Book: 👉 [docs/hardware.html](./docs/hardware.html) (linked directly from the main e-book topbar & sidebar)
  - Standalone Print-Ready A4 PDF: 👉 [AI部署硬件识卡与避坑指南.pdf](./AI部署硬件识卡与避坑指南.pdf)
  - Rebuild hardware guide: `python hardware_book/build_all.py`

---

## 📖 Book Structure

| Part | Chapters | Key Topics |
| :--- | :--- | :--- |
| **Part I · Dissecting the Black Box** | Ch. 1–3 | Code vs. Weights, `bit`/`Byte` & `FP16`/`BF16`/`FP8`/`INT4`, 6.7B-parameter Transformer anatomy, Dense vs. MoE (`35B-A3B`), 5-step autoregressive inference, QKVO attention, KV Cache, and GQA/MQA/MLA |
| **Part II · Training, Taxonomy & Eval** | Ch. 4–6 | Pre-training, SFT, RLHF/DPO, RLVR/GRPO, LoRA/QLoRA, 6 model capability paradigms, reading `config.json`, benchmark pitfalls (contamination & 4-bit degradation), and building a Golden Eval Set |
| **Part III · Deployment & Frontier** | Ch. 7–8 | Quantization (`W`/`A`/`KV`, GPTQ/AWQ/GGUF/FP8), Prefill vs. Decode & MTP speculative decoding, Unified Memory vs. VRAM budgeting, `vLLM`/`MLX Serve`/`Ollama`, FDE field guide, RAG/Agent/MCP & 5 frontier trends |
| **Desk-Side Appendices** | Appendix A & B | One-page Formula & Golden Rules Cheat Sheet, 37-term Bilingual Glossary (A–Z), 7-Day Study Checklist |

---

## 🛠️ Updating Content & Rebuilding

Both the printable A4 PDF and the GitHub Pages web e-book are built from a single modular source under `book/`:

```bash
# 1. Edit chapter HTMLs in book/chapters/ or SVG diagrams in book/diagrams.py

# 2. Rebuild both the A4 PDF and docs/index.html
python book/build_all.py

# 3. Commit and push (GitHub Pages updates automatically)
git add .
git commit -m "docs: update book content"
git push
```

> **Requirements**: Python 3.10+ (`pymupdf`, `pillow`) and Chrome/Edge installed locally for headless PDF rendering (`python book/build_web.py` alone requires no browser).
