"""Run the offline library checks from any directory."""
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
report = root / "output/check.md"
report.parent.mkdir(exist_ok=True)
report.write_text("fail: incomplete run\n")
for cmd in [["_tools/catalog.py"], ["-I", "_tools/links.py"], ["-m","unittest","discover","-s","tests","-v"]]:
    run = subprocess.run([sys.executable, *cmd], cwd=root)
    if run.returncode:
        report.write_text("fail: " + " ".join(cmd) + "\n")
        raise SystemExit(run.returncode)
report.write_text("pass\n")
