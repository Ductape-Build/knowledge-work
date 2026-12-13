"""Install the catalog, plus any explicitly selected individual skills."""
import argparse
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SHARED = ".agents/skills"
CLIENTS = {
    "codex": ".codex/skills", "claude": ".claude/skills",
    "antigravity": ".gemini/config/skills", "opencode": ".config/opencode/skills",
    "pi": ".pi/agent/skills", "omp": ".omp/agent/skills",
}


def plan(home, agents, selected):
    skills = {f.parent.name: f.parent for f in ROOT.glob("domains/*/skills/*/SKILL.md")}
    sources = [ROOT / "skills/knowledge-work"]
    for name in dict.fromkeys(selected):
        if name not in skills:
            raise SystemExit(f"Unknown skill {name}. Use its full kw- name from the domain catalog.")
        sources.append(skills[name])
    folders = [SHARED] + [CLIENTS[a] for a in dict.fromkeys(agents)]
    return [(home / folder / src.name, src) for folder in folders for src in sources]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument('--agents', nargs='+', choices=sorted(CLIENTS))
    group.add_argument('--detected', action='store_true', help='Also link existing client skill folders')
    parser.add_argument('--skill', action='append', default=[], help='Optional full task name, repeatable')
    parser.add_argument('--check', action='store_true', help='Read-only verification')
    args = parser.parse_args()
    home = Path.home()
    agents = args.agents or []
    if args.detected:
        agents = [a for a, folder in CLIENTS.items() if (home / folder).is_dir()]
    missing = []
    for dest, src in plan(home, agents, args.skill):
        if not (src / "SKILL.md").is_file():
            raise SystemExit(f"Missing source at {src}")
        if dest.is_symlink() and dest.resolve() == src:
            print("OK", dest)
        elif dest.is_symlink() or dest.exists():
            raise SystemExit(f"Conflict at {dest}. Existing files left alone.")
        else:
            missing.append((dest, src))
    for dest, src in missing:
        if args.check:
            print("Missing", dest)
            continue
        dest.parent.mkdir(parents=True, exist_ok=True)
        if not (dest.is_symlink() and dest.resolve() == src):
            dest.symlink_to(src, target_is_directory=True)
        print("Linked", dest)
    return 2 if missing and args.check else 0


if __name__ == "__main__":
    sys.exit(main())
