# Reference Guide: `architect-healthcare-fhir-sdlc`

- **Domain:** `D5` (`05_Security_Governance_Verticals`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/healthcare-fhir-sdlc,/hipaa-agent`

## Refusal Codes Contract
- `live_phi_in_non_baa_env`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `autonomous_clinical_judgment`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_phi_telemetry_redaction`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/laws-regulations/index.html)
- [30 Agents Chapter 13: Healthcare & Scientific Discovery](https://github.com/PacktPublishing/30-Agents-Every-AI-Engineer-Must-Build)
- [5 Healthcare Workflows Agentic AI Will Transform](https://nirmitee.io/blog/5-healthcare-workflows-agentic-ai-transform-2027/)
- [Agentic AI in Healthcare Trends (SpinSci)](https://spinsci.ai/resources/agentic-ai-healthcare-trends)
- [Agent Laboratory Research Assistants (arXiv:2501.04227)](https://arxiv.org/abs/2501.04227)
- [ChemAgent Self-Updating Library (arXiv:2501.06590)](https://arxiv.org/abs/2501.06590)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
