# Reference Guide: `wayfinder-dag-planner`

- **Domain:** `D3` (`03_Agentic_SDLC_Software_Factories`)
- **Autonomy Tier:** `L3-RECOMMEND`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/wayfinder,/prototype,/dag-plan`

## Refusal Codes Contract
- `cyclic_dependency_detected`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `oversized_slice_exceeds_takt`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Warp Factories: Linear to Pull Request](https://docs.warp.dev/factories/guides/linear-to-pull-request/)
- Agentic SDLC Notebook (private notebook, link removed)
- Thinking in Platforms Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
