# Reference Guide: `govern-bfsi-agent-sdlc`

- **Domain:** `D5` (`05_Security_Governance_Verticals`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/bfsi-sdlc,/mrm-gate`

## Refusal Codes Contract
- `autonomous_regulated_decision`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_inline_citation`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unseparated_mrm_component`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [SR 11-7 for AI Models 2026 Examiner Guide (FluxForce)](https://www.fluxforce.ai/blog/us-occ-sr-11-7-model-risk-management)
- [AI Model Risk Management (SR 11-7 to SR 26-2)](https://nhimg.org/ai-model-risk-management-guide)
- [FINRA Notice 24-09 & AI Agents Compliance Guide](https://trussed.ai/resources/finra-regulatory-notice-24-09-ai-agents)
- [Model Risk Management in the Agentic Era (Alation)](https://www.alation.com/blog/model-risk-management/)
- [MLFinLab Quantitative Backtesting](https://github.com/hudson-and-thames/mlfinlab)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
