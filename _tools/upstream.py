"""Report upstream material changes. Never apply them or execute downloaded files."""
import json
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[1]
REPO = "https://github.com/anthropics/knowledge-work-plugins.git"


def relevant(path, domains):
    parts = path.split("/")
    if len(parts) == 1:
        return path.startswith(("LICENSE", "NOTICE"))
    return parts[0] in domains and parts[1] in {
        "skills", "commands", "shared", "CONNECTORS.md", "LICENSE", "NOTICE"}


def compare(repo, old, new, domains):
    raw = subprocess.check_output(["git", "-C", repo, "diff", "--no-renames",
                                  "--name-only", "-z", old, new, "--"])
    return [p for p in raw.decode().split("\0") if p and relevant(p, domains)]


def main():
    pin = json.loads((ROOT / "_shared/upstream.json").read_text())
    assert pin["repository"] == REPO
    with tempfile.TemporaryDirectory() as repo:
        subprocess.run(["git", "clone", "--quiet", "--bare", "--single-branch",
                        "--branch", "main", REPO, repo], check=True, timeout=120)
        tip = subprocess.check_output(["git","-C",repo,"rev-parse","HEAD"], text=True).strip()
        changed = compare(repo, pin["commit"], tip, pin["domains"])
    print(f"Reviewed base {pin['commit']}   upstream {tip}")
    print(f"{len(changed)} relevant file changes. Nothing was applied.")
    for item in changed:
        print("  " + json.dumps(item))
    if changed:
        print("https://github.com/anthropics/knowledge-work-plugins/compare/" + pin["commit"] + "..." + tip)


if __name__ == "__main__":
    main()
