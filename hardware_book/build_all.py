"""
One-command rebuild for BOTH the standalone Hardware A4 PDF and docs/hardware.html.
Usage: python hardware_book/build_all.py
"""
import subprocess
import sys
from pathlib import Path

HW_DIR = Path(__file__).resolve().parent

for script in ["build_pdf.py", "build_web.py"]:
    print(f"\n=== Running {script} ===")
    subprocess.run([sys.executable, str(HW_DIR / script)], check=True)

print("\n[ALL DONE] Standalone Hardware PDF and docs/hardware.html are up to date!")
