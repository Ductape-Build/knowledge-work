# Maintaining the library

## Inputs
- Reference [source map](../_shared/upstream.json), [catalog](../skills/knowledge-work/SKILL.md) and [operating rules](../_shared/OPERATING.md).
- Working input is the proposed edit or upstream comparison. Never import actual customer data or credentials.

## Process
1. Edit the task's SKILL.md or its supporting material. Use a unique lowercase folder and name beginning with kw-, then the domain and task. Keep the description a JSON-quoted string on one line so the stdlib indexer can read it. Update provenance for imported material.
2. Run `python3 _tools/catalog.py --write` from the checkout root. Domain summaries come from task descriptions. For a new domain add a link to the main catalog.
3. Run `python3 _tools/validate.py` and inspect the staged diff. Resolve missing references at their source.
4. Run `python3 _tools/upstream.py` to compare the reviewed commit with Anthropic main. The quarterly GitHub workflow runs on the fifth of January, April, July and October. It writes a summary to Actions. It never checks out or executes upstream code. Review new, removed and modified files manually. Advance the baseline only after recording decisions and validating any adaptations.

## Outputs
Updated skill sources and generated domain indexes. Validation writes the ignored local file `output/check.md`. Upstream reports remain in the terminal or the private Actions run.

## Check
Require a fresh pass and walk one changed task from the root catalog to its supporting references. Check that a client without the named provider has a usable fallback or a clear missing input.
