# Reference Guide: `run-rca-and-reflexion`

- **Domain:** `D4` (`04_Observability_Evals_Reliability`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/rca-reflexion,/incident-rca`

## Refusal Codes Contract
- `symptom_blamed_as_root_cause`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_evidence_timeline`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [RCAtlas Microservice RCA Benchmark (arXiv:2610.35767)](https://arxiv.org/html/2610.35767)
- [StackGen Autonomous Operations Factory & Aiden SRE](https://stackgen.com/blog/what-is-the-autonomous-operations-factory)
- [Fixing Stale Runbooks (StackGen / InMobi)](https://stackgen.com/blog/first-class-citizens-inmobis-senior-technical-lead-on-fixing-stale-runbooks)
- Agentic SDLC Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
