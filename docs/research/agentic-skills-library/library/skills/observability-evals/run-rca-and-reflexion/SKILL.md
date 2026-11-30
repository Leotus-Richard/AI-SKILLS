---
name: run-rca-and-reflexion
description: "Use when performing evidence-first microservice root cause analysis using RCAtlas flexible harness baselines, alert-fingerprinting triage, Google SRE forensics, or Hansei post-run reflection."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D4-observability-evals"
  drive_folder: "04_Observability_Evals_Reliability"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/rca-reflexion,/incident-rca"
  refusal_codes: "symptom_blamed_as_root_cause,missing_evidence_timeline"
---

# Run RCA And Reflexion

## Activation & Scope
Use when performing evidence-first microservice root cause analysis using RCAtlas flexible harness baselines, alert-fingerprinting triage, Google SRE forensics, or Hansei post-run reflection.

## Leading Words & Cognitive Stance
> Follow live telemetry from symptom to root cause with flexible SQL/code tools; negative results are magic; convert failures into durable Hansei rules.

## Standardised Operating Procedure
1. Deduplicate alert storms via alert fingerprinting before dispatching one dedicated diagnostic agent per unique failure signature.
2. Investigate metrics (USE/RED), distributed traces, structured logs, and Kubernetes events using a flexible SQL/code harness (RCAtlas baseline: 65-77% PR@1) instead of brittle fixed runbooks.
3. Verify upstream silent-drop dependencies (e.g., inventory halting silently while cart logs loud errors) so downstream symptoms are never misdiagnosed as root causes.
4. Maintain Google SRE debugging notes capturing ruled-out hypotheses ('negative results are magic'), read-only forensic snapshots/checksums for security events, and exact UTC recovery timelines.
5. Close every incident (both failures and successes) with Hansei / COE / SEV reflection, translating recurring defects into deterministic linters, regression tests, and updated SKILL.md files.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never declare a noisy downstream erroring service the root cause without checking upstream silent-drop callers.
- Always benchmark specialized RCA workflows against a flexible SQL/coding harness baseline.

## Verification & Evaluation Checks
- RCA report links every conclusion to exact trace IDs, metric timestamps, or log lines.
- At least one preventive Poka-Yoke rule or test is filed from every SEV/COE post-mortem.

## Reference Links
- [RCAtlas Microservice RCA Benchmark (arXiv:2610.35767)](https://arxiv.org/html/2610.35767)
- [StackGen Autonomous Operations Factory & Aiden SRE](https://stackgen.com/blog/what-is-the-autonomous-operations-factory)
- [Fixing Stale Runbooks (StackGen / InMobi)](https://stackgen.com/blog/first-class-citizens-inmobis-senior-technical-lead-on-fixing-stale-runbooks)
- Agentic SDLC Notebook (private notebook, link removed)
