"""
One-command rebuild for BOTH the A4 Print PDF and the GitHub Pages HTML E-Book.
Usage: python book/build_all.py
"""
import subprocess
import sys
from pathlib import Path

BOOK_DIR = Path(__file__).resolve().parent

for script in ["build_pdf.py", "build_web.py"]:
    print(f"\n=== Running {script} ===")
    subprocess.run([sys.executable, str(BOOK_DIR / script)], check=True)

print("\n[ALL DONE] Both PDF and GitHub Pages HTML (docs/index.html) are up to date!")
