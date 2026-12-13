# Knowledge Work

**174 business workflows across 15 domains, written in Markdown for AI agents.** Compare vendor quotes, prepare a sales call, investigate a budget variance or turn customer interviews into a product brief.

[Browse the task catalog](skills/knowledge-work/SKILL.md) · [Try a vendor comparison](#try-a-vendor-comparison) · [Install](#install) · [See what changed](#what-changed-from-anthropics-plugins)

Knowledge Work is an independent adaptation of [Anthropic’s Knowledge Work Plugins](https://github.com/anthropics/knowledge-work-plugins). The goal is to let a team keep one set of working instructions across different agents. Each workflow is a readable `SKILL.md` file with the steps, questions and output format for a task. You can inspect it, change it and track those changes in Git.

## Who it’s for

- **People doing the work.** Start with a specific deliverable, such as a vendor recommendation or a draft customer reply. Supply the relevant facts in chat or in a file.
- **Teams using more than one agent.** Give colleagues using Claude Code, Codex or another file-reading agent the same checklist and review criteria.
- **People building internal tools.** Use the workflows as a starting point for your own procedures. Keep company policies, customer data and private examples in your own workspace.

## Try a vendor comparison

Open [Operations](domains/operations/CONTEXT.md) → [Vendor review](domains/operations/skills/kw-operations-vendor-review/SKILL.md). Give an agent access to the checkout and try this prompt. All the inputs are here, so you can try it without a business account or a connector.

> Read AGENTS.md and use Knowledge Work’s vendor review. Vendor A charges $450 per month plus $900 setup. Vendor B charges $510 per month with setup included. We may use the service for one or two years. Compare both terms, find the break-even point and flag what we should ask before signing. Keep the answer in chat.

Here’s the cost comparison you should be able to verify, assuming flat rates and a one-time setup fee.

| Term | Vendor A | Vendor B | Lower cost |
| --- | ---: | ---: | --- |
| 12 months | $6,300 | $6,120 | B by $180 |
| 15 months | $7,650 | $7,650 | Tie |
| 24 months | $11,700 | $12,240 | A by $540 |

A saves $60 per month, so it takes 15 months to recover the setup fee. Before committing, ask about cancellation fees, support coverage and renewal pricing. Any of those could change the recommendation.

## Browse by domain

| Area | Workflows |
| --- | --- |
| Running a business | [Small business](domains/small-business/CONTEXT.md) · [Operations](domains/operations/CONTEXT.md) · [Finance](domains/finance/CONTEXT.md) · [Human resources](domains/human-resources/CONTEXT.md) · [Legal](domains/legal/CONTEXT.md) |
| Working with customers | [Sales](domains/sales/CONTEXT.md) · [Marketing](domains/marketing/CONTEXT.md) · [Customer support](domains/customer-support/CONTEXT.md) |
| Building products | [Product management](domains/product-management/CONTEXT.md) · [Design](domains/design/CONTEXT.md) · [Engineering](domains/engineering/CONTEXT.md) · [Data](domains/data/CONTEXT.md) |
| Working with information | [Enterprise search](domains/enterprise-search/CONTEXT.md) · [Productivity](domains/productivity/CONTEXT.md) · [PDF review](domains/pdf-viewer/CONTEXT.md) |

## Install

**For an agent that reads local files**, clone or download this repository and point the agent at [AGENTS.md](AGENTS.md). Keep the folder together so it can follow links to the catalog, workflows and reference files. You can skip the installer.

**For automatic skill discovery**, use Git and Python 3.10+ on Linux or macOS. Run these commands from the directory where you want to keep the checkout.

```sh
git clone https://github.com/Ductape-Build/knowledge-work.git
cd knowledge-work
python3 _tools/install.py --detected
python3 _tools/install.py --detected --check
```

The installer links one catalog skill, `knowledge-work`, into `~/.agents/skills/`. The `--detected` option also links it into existing skill directories for Claude Code, Codex, Antigravity, OpenCode, Pi and omp. Omit that option to use only the shared folder. The installer leaves conflicting files untouched.

Keep the checkout in place and reload your agent. If your client can’t follow symbolic links, open the checkout directly. To make a favorite workflow discoverable on its own, use the folder name shown in the workflow’s path.

```sh
python3 _tools/install.py --detected --skill kw-operations-vendor-review
```

## What changed from Anthropic's plugins

Anthropic packaged the original workflows as plugins for Claude. This edition keeps **173 skills** from 15 first-party domains and converts the [product brainstorming command](domains/product-management/skills/kw-product-management-brainstorm/SKILL.md) into the 174th workflow.

| In the original plugins | In Knowledge Work |
| --- | --- |
| A user chooses a plugin to get its skills and commands. | One [catalog](skills/knowledge-work/SKILL.md) points to a domain index, then to the chosen task. The agent can read just the material it needs. |
| Different plugins can use the same skill name. | Domain names distinguish [sales lead triage](domains/sales/skills/kw-sales-lead-triage/SKILL.md) from [small-business lead triage](domains/small-business/skills/kw-small-business-lead-triage/SKILL.md) when both are installed. |
| Some steps rely on Claude-specific settings, command arguments or plugin paths. | Skills use a name, a description, relative links and plain-language instructions. Slash commands in examples are shorthand for tasks. |
| Plugins can register connectors and provide interactive tools. | Use the agent’s authorized tools or supply files directly. [PDF review](domains/pdf-viewer/skills/kw-pdf-viewer-view-pdf/SKILL.md) describes the work without bundling the original viewer server. |
| Instructions are distributed across plugin folders. | Shared [operating rules](_shared/OPERATING.md) cover permissions, source checks, drafts and external actions. Private working files stay outside the library. |

This edition omits partner bundles, biological research workflows, Claude plugin management and connector registrations. If you want the integrated Claude plugin experience, see [Anthropic’s original project](https://github.com/anthropics/knowledge-work-plugins).

## Data and permissions

Installing the catalog connects no accounts and grants no permissions. Live tasks depend on the tools, account access and evidence you provide. The operating rules are instructions for the agent. Your client and connected services enforce access controls. Review proposed changes before authorizing actions such as sending an email or updating a record.

Keep credentials, customer records and work products out of this public repository. Use fictional examples in issues and pull requests.

## Adapt a workflow

Edit the relevant `SKILL.md` or its references, regenerate the domain indexes and run the offline checks.

```sh
python3 _tools/catalog.py --write
python3 _tools/validate.py
```

See the [maintenance guide](_tools/CONTEXT.md) for naming conventions and tests. A quarterly [GitHub Actions check](.github/workflows/upstream.yml) reports changes from Anthropic for manual review. Updates are never merged automatically.

## Credits and license

This is an independent project maintained by [Ductape-Build](https://github.com/Ductape-Build). Credit for the original workflows goes to Anthropic. See [sources and adaptation notes](PROVENANCE.md) for the exact upstream revision, file mapping and ICM Architect credit. The [Apache 2.0 license](LICENSE), domain licenses and [MIT notice for the link checker](_tools/LICENSE.icm-architect) are included.
