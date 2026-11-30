"""
One-command rebuild for BOTH the standalone Transformer A4 PDF and docs/transformer.html.
Usage: python transformer_book/build_all.py
"""
import subprocess
import sys
from pathlib import Path

TF_DIR = Path(__file__).resolve().parent

for script in ["build_pdf.py", "build_web.py"]:
    print(f"\n=== Running {script} ===")
    subprocess.run([sys.executable, str(TF_DIR / script)], check=True)

print("\n[ALL DONE] Standalone Transformer PDF and docs/transformer.html are up to date!")
