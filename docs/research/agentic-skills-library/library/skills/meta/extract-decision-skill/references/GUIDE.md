# Reference Guide: `extract-decision-skill`

- **Domain:** `D0` (`00_Meta_Skills_Lifecycle`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/grill-to-skill,/extract-taste`

## Refusal Codes Contract
- `vague_decision_criterion`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unbounded_scope`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- Agentic Flywheel Notebook (private notebook, link removed)
- Agentic SDLC Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
