# Reference Guide: `automate-supply-chain-and-threat-modeling`

- **Domain:** `D5` (`05_Security_Governance_Verticals`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/threat-model,/sbom-aibom`

## Refusal Codes Contract
- `missing_sbom_or_aibom`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unscanned_container_image`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unmitigated_critical_threat`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [SPARTA Threat Modeling Framework](https://sparta.distrinet-research.be/)
- [OWASP CycloneDX Authoritative Guide to AI/ML-BOM](https://cyclonedx.org/guides/OWASP_CycloneDX-Authoritative-Guide-to-AI-ML-BOM-en.pdf)
- [SLSA Supply Chain Threats Overview](https://slsa.dev/spec/v1.0/threats-overview)
- [NIST AI Agent Standards Initiative](https://www.nist.gov/artificial-intelligence/ai-agent-standards-initiative)
- [Azure Well-Architected Security Case Study (AIM)](https://aimconsulting.com/insights/azure-well-architected-logistics-case-study/)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
