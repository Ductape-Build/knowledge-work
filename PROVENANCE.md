# Sources and adaptation notes

Knowledge Work is an independent project maintained by [Ductape-Build](https://github.com/Ductape-Build). It has its own Git history so its folder structure, installer and workflows can evolve independently of the Claude plugin format.

## Source snapshot

The original workflows come from [Anthropic’s Knowledge Work Plugins at commit ac1fedc](https://github.com/anthropics/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25). The same revision is available in the [reference fork](https://github.com/Ductape-Build/knowledge-work-plugins/tree/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25). The [source map](_shared/upstream.json) records the full commit, the selected domains and the paths from the source tree to this edition.

The initial import covers all 173 skills in the 15 selected first-party domains. One product management command became a separate workflow, bringing the total to 174. The [catalog](skills/knowledge-work/SKILL.md) is an entry point and is excluded from that count.

## How to trace a workflow

For example, compare Anthropic’s [original vendor review](https://github.com/anthropics/knowledge-work-plugins/blob/ac1fedc80c3113d3e2dee55b7c5a17ff887d0c25/operations/skills/vendor-review/SKILL.md) with [this edition](domains/operations/skills/kw-operations-vendor-review/SKILL.md). Both cover cost of ownership, risk, performance and vendor fit. This edition gives the skill a unique name, links the shared operating rules before the procedure and identifies its source in a modification notice.

| Source path | Adapted workflow | Reason for the change |
| --- | --- | --- |
| `sales/skills/lead-triage/SKILL.md` | [kw-sales-lead-triage](domains/sales/skills/kw-sales-lead-triage/SKILL.md) | Preserve the sales process alongside the small-business version. |
| `small-business/skills/lead-triage/SKILL.md` | [kw-small-business-lead-triage](domains/small-business/skills/kw-small-business-lead-triage/SKILL.md) | Allow both workflows to appear in one agent’s skills folder. |
| `product-management/commands/brainstorm.md` | [kw-product-management-brainstorm](domains/product-management/skills/kw-product-management-brainstorm/SKILL.md) | Let agents invoke the exercise without a slash-command system. |
| `pdf-viewer/skills/view-pdf/SKILL.md` | [kw-pdf-viewer-view-pdf](domains/pdf-viewer/skills/kw-pdf-viewer-view-pdf/SKILL.md) | Describe PDF review using the reader’s available tools. The interactive server stays upstream. |

## Portability and scope

- **Navigation.** The ICM Architect approach organizes the library around [AGENTS.md](AGENTS.md), a task catalog and a `CONTEXT.md` index for each domain. Each skill owns its supporting references. The [library contract](CONTEXT.md) separates reusable instructions from private inputs and results.
- **Agent conventions.** Each skill starts with a name and description. Relative paths replace plugin root paths. Instructions describe required inputs and alternatives when a tool is unavailable. The [sales rules](domains/sales/WORKING-RULES.md) capture guidance shared across sales tasks. Productivity workflows use a private `MEMORY.md` file to avoid mixing personal notes with agent instructions.
- **Boundaries.** The library includes workflow text, templates and selected supporting assets, including HTML examples and a data skill packaging helper. It omits biological research, Claude plugin management, partner bundles, marketplace listings and connector registrations. Tool names in examples do not imply access or tested compatibility.
- **Updates.** The [quarterly comparison](.github/workflows/upstream.yml) checks for changes to selected source paths against the pinned revision. Maintainers review changes individually. See the [maintenance guide](_tools/CONTEXT.md) for the review procedure.

## Licenses and credits

The original [Apache 2.0 license](LICENSE) and applicable domain license files are preserved. Keep the applicable licenses, attribution and modification notices with redistributed material. The [link checker](_tools/links.py) comes from Jake Van Clief’s ICM Architect skill and carries its own [MIT license](_tools/LICENSE.icm-architect).
