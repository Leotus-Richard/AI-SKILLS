---
name: diagnose-smb-toc-race
description: "Use when running Cloud Byte Consulting N0-N4 SMB intake, Gate G1/G2 deterministic filer_id verification, TOC+RACE capacity diagnosis, [V]/[I]/[B]/[U] tagging, and 5 falsifiable hypotheses."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D6-smb-flywheel"
  drive_folder: "06_SMB_Consulting_TOC_Flywheel"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/toc-diagnose,/smb-intake"
  refusal_codes: "g1_missing_consent_or_scope,g2_filer_id_mismatch,capacity_unverified_muri_risk,untagged_claim"
---

# Diagnose SMB TOC Race

## Activation & Scope
Use when running Cloud Byte Consulting N0-N4 SMB intake, Gate G1/G2 deterministic filer_id verification, TOC+RACE capacity diagnosis, [V]/[I]/[B]/[U] tagging, and 5 falsifiable hypotheses.

## Leading Words & Cognitive Stance
> Only one constraint limits a business at a time; unmeasured is never healthy; verify filer_id == client_id deterministically and tag every claim [V]/[I]/[B]/[U].

## Standardised Operating Procedure
1. Execute N0 webhook + N1 Light SLM intake comment (N1 cannot mutate labels) -> H1 human consultant confirms persona (P1-P5), region, and single-client Notion hub (5S isolation) and sets Research Approved.
2. Enforce Gate G1 (Deterministic Code): verify required labels, client consent, and single-client Notion token scope; fail closed to Needs Info with exact gap list.
3. Claim run atomically (N2) and fan out 5 parallel Heijunka research branches (N3a Reputation, N3b Local Peers, N3c Market Benchmarks, N3d Public Records, N3e Prospects).
4. Enforce Gate G2 (Deterministic Code): verify live URLs, retrieval dates, and exact filer_id == client_id equality on state public-works records (e.g., WA L&I affidavits) to eliminate subcontractor misattribution.
5. Run N4 Thinking Model TOC+RACE Diagnosis (Reach, Acquire, Convert, Expand + Capacity risk gate), tag every claim [V] Verified / [I] Inferred / [B] Benchmark / [U] Unknown, and emit the 5 Falsifiable Hypotheses Table (Reach, Capacity, Convert, Expand, Policy) with explicit Confirmed-if and Refuted-if rules.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Treat Capacity as the primary risk gate for 0-4 employee owner-operators ([business name removed] pattern) so lead generation never creates Muri overburden.
- Always phrase licensing, insurance, certifications, staffing, and capacity as confirmation questions—never conclusions.
- Unmeasured funnel stages are marked [U] Unknown and routed to the owner questionnaire—never assumed healthy.

## Verification & Evaluation Checks
- G1 and G2 deterministic validators pass with 0 schema, consent, or filer_id errors.
- 100% of claims in N4 output carry valid [V]/[I]/[B]/[U] tags.

## Reference Links
- Agentic Flywheel Notebook (private notebook, link removed)
- C4 Autodoors Reference Notebook (private notebook, link removed)
- [Theory of Constraints Overview](https://en.wikipedia.org/wiki/Theory_of_constraints)
