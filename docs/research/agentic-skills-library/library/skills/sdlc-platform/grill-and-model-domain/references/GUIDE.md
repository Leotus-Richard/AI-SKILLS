# Reference Guide: `grill-and-model-domain`

- **Domain:** `D3` (`03_Agentic_SDLC_Software_Factories`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/grill-me,/grill-with-docs,/model-domain`

## Refusal Codes Contract
- `untested_requirement_ambiguity`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_adr_tradeoff`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Agentic DevOps Platform Playbook](https://agenticdevopsplatform.ai/playbooks/agentic-devops-platform/)
- [Open Horizons Architecture Deck](https://agenticdevopsplatform.ai/decks/Open_Horizons_Architecture_Deck_V1_2026_06_18_multi.html)
- Agentic SDLC Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
