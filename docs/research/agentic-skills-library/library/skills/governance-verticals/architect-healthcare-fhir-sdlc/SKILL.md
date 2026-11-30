---
name: architect-healthcare-fhir-sdlc
description: "Use when building HIPAA BAA healthcare agent platforms, Azure Health Data Services clinical summarization with PHI-aware telemetry, clinical human-in-the-loop gates, or BioNeMo pipelines."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D5-governance-verticals"
  drive_folder: "05_Security_Governance_Verticals"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/healthcare-fhir-sdlc,/hipaa-agent"
  refusal_codes: "live_phi_in_non_baa_env,autonomous_clinical_judgment,missing_phi_telemetry_redaction"
---

# Architect Healthcare FHIR Sdlc

## Activation & Scope
Use when building HIPAA BAA healthcare agent platforms, Azure Health Data Services clinical summarization with PHI-aware telemetry, clinical human-in-the-loop gates, or BioNeMo pipelines.

## Leading Words & Cognitive Stance
> Zero live PHI outside HIPAA BAA boundaries; synthetic FHIR sandboxes for dev; PHI-aware telemetry and non-delegable clinician sign-off.

## Standardised Operating Procedure
1. Enforce HIPAA Security Rule & BAA hosting boundaries (Azure Health Data Services + Azure OpenAI / AWS Bedrock GovCloud) with RBAC and consent-propagation hooks.
2. Restrict Phase 1-4 development sandboxes strictly to synthetic HL7 FHIR R4.0.1 / USCDI test data with automated FHIR schema and Da Vinci (CRD, DTR, PAS) conformance linters.
3. Lock CMS-0057-F scoping in Phase 2 ADRs (4-API dependency order, QHP timeframe exclusions, drug exclusions, X12 278 fallbacks) and enforce PHI-aware observability stripping protected identifiers from OTel traces and eval logs.
4. Enforce non-delegable clinician human-in-the-loop sign-off on all patient-facing summaries, triage escalations, and care recommendations, paired with sub-90ms Reflex safety escalation.
5. For life sciences R&D, structure multi-agent literature/hypothesis/experiment-tracker closed loops, NVIDIA BioNeMo 3-layer stacks (Foundation / NIM / Blueprint), and Therapeutics Data Commons (TDC) toxicity validation.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never ingest live PHI into developer laptops, non-BAA sandboxes, or public LLM tools (live_phi_in_non_baa_env).
- Halt immediately on any autonomous clinical diagnosis or treatment mutation lacking clinician approval.

## Verification & Evaluation Checks
- Automated PHI scrubber catches 100% of synthetic HIPAA Safe Harbor identifiers before telemetry export.
- FHIR R4 conformance suite and patient opt-in/opt-out consent tests pass before deployment.

## Reference Links
- [HHS HIPAA Security Rule](https://www.hhs.gov/hipaa/for-professionals/security/laws-regulations/index.html)
- [30 Agents Chapter 13: Healthcare & Scientific Discovery](https://github.com/PacktPublishing/30-Agents-Every-AI-Engineer-Must-Build)
- [5 Healthcare Workflows Agentic AI Will Transform](https://nirmitee.io/blog/5-healthcare-workflows-agentic-ai-transform-2027/)
- [Agentic AI in Healthcare Trends (SpinSci)](https://spinsci.ai/resources/agentic-ai-healthcare-trends)
- [Agent Laboratory Research Assistants (arXiv:2501.04227)](https://arxiv.org/abs/2501.04227)
- [ChemAgent Self-Updating Library (arXiv:2501.06590)](https://arxiv.org/abs/2501.06590)
