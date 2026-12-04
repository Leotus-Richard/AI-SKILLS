# Reference Guide: `audit-agent-ethics-and-xai`

- **Domain:** `D5` (`05_Security_Governance_Verticals`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/ethics-xai-audit,/nist-ai-rmf`

## Refusal Codes Contract
- `unverified_demographic_bias`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_incident_record`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `opaque_high_stakes_decision`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [NIST AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf)
- [NIST AI 600-1 Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
- [SAFE Working Group AI Security Incident Reporting](https://safeguard.sh/resources/blog/safe-working-group-ai-security-open-community-explained)
- [AIM AI Guardrails Assessment (AWS Marketplace)](https://aws.amazon.com/marketplace/pp/prodview-3z3jlsy4jvibm)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
