# Knowledge Work

A private library of **174 workflows in 15 domains**, adapted for agents that read Markdown. [Open the task catalog](skills/knowledge-work/SKILL.md) or start at [AGENTS.md](AGENTS.md). No Claude installation or specific MCP provider is required for discovery. Tasks that need live data still require authorized sources or supplied records.

## Try it

> Compare these two vendor quotes. Normalize the monthly cost, flag missing scope and show what would change your recommendation.

Follow [Operations](domains/operations/CONTEXT.md) → [Vendor review](domains/operations/skills/kw-operations-vendor-review/SKILL.md). For payment terms and liability, use [Legal](domains/legal/CONTEXT.md). For a company-specific estimate or bid comparison, use the organization's established workflow.

## Install

Use Python 3.10+ and Git on Linux or macOS. Keep the checkout in place. The catalog works without installation in clients that open files directly.

```sh
git clone https://github.com/Ductape-Build/knowledge-work.git ~/Work/knowledge-work
cd ~/Work/knowledge-work
python3 _tools/install.py --detected --check
python3 _tools/install.py --detected
python3 _tools/install.py --detected --check
```

The first check reports missing links with exit code 2 on a fresh machine. The default install links only the catalog into `~/.agents/skills`. With `--detected`, it also links existing skill folders for Claude Code, Codex, Antigravity, OpenCode, Pi and omp. Hermes can use its configured shared skill directory. Reload open sessions to refresh discovery. The installer refuses conflicts and never changes connectors or authorization.

To give a frequently used workflow its own native trigger, use its folder name. For example, run `python3 _tools/install.py --skill kw-operations-vendor-review --detected`. Keep the repository together because skills use shared references. An agent that cannot follow symlinks should open the catalog in its checkout.

## Maintain

- Use [the library contract](CONTEXT.md) to understand where inputs and outputs belong. Keep working data outside the repository.
- Edit the workflows here. The public fork remains a reference. [Provenance](PROVENANCE.md) identifies the reviewed upstream revision.
- Run `python3 _tools/validate.py` before publishing. The [maintenance instructions](_tools/CONTEXT.md) explain catalog updates and the quarterly read-only comparison. Nothing merges automatically.
