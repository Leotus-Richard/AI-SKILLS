# Reference Guide: `design-two-plane-agent`

- **Domain:** `D1` (`01_Enterprise_Agent_Architecture`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/two-plane-blueprint,/30-design-questions`

## Refusal Codes Contract
- `missing_capability_contract`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unbounded_autonomy`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_t0_authority`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework)
- [Google Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview)
- [Google Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk)
- [Agentic Architectural Patterns (Packt)](https://github.com/PacktPublishing/Agentic-Architectural-Patterns-for-Building-Multi-Agent-Systems/blob/main/README.md)
- [30 Agents Every AI Engineer Must Build (Packt)](https://github.com/PacktPublishing/30-Agents-Every-AI-Engineer-Must-Build)
- [Agentic Resource Discovery (ARD) Spec](https://commandline.microsoft.com/agentic-resource-discovery-specification-ard/)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
