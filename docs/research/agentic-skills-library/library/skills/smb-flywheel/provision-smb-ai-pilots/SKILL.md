---
name: provision-smb-ai-pilots
description: "Use when matching a confirmed SMB constraint to FTC-compliant Review Engine, First-Reply Assistant, Local Document Assistant, or Hybrid Notes-to-Action pilots using Goal Factoring."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D6-smb-flywheel"
  drive_folder: "06_SMB_Consulting_TOC_Flywheel"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "HEAVY"
  triggers: "/provision-pilot,/smb-review-engine"
  refusal_codes: "review_gating_policy_violation,unconfirmed_toc_constraint,missing_human_send_queue"
---

# Provision SMB AI Pilots

## Activation & Scope
Use when matching a confirmed SMB constraint to FTC-compliant Review Engine, First-Reply Assistant, Local Document Assistant, or Hybrid Notes-to-Action pilots using Goal Factoring.

## Leading Words & Cognitive Stance
> Factor every pilot into deterministic Code + probabilistic Model units; zero FTC/Google review gating; prove in a 1-week Shadow Run.

## Standardised Operating Procedure
1. Verify the owner questionnaire confirmed the primary TOC constraint before provisioning any pilot.
2. Map the confirmed constraint to Byte Cloud's Golden Path Pilot Catalog: Reach -> Policy-Compliant Review Engine; Acquire/Convert -> Cloud First-Reply Assistant (<1-hour response window); Internal Knowledge -> Local Document Assistant (local hardware, citations, ACLs); Admin/Capacity -> Hybrid Notes-to-Action Workflow.
3. Apply Goal Factoring to the Review Engine: deterministic code marks EVERY completed job with contact details eligible regardless of sentiment (complaints spawn a separate internal service task without suppressing the review link); code validates schema, banned terms, link count == 1, and length; human approves every outbound message and every <=3-star reply.
4. Promote only after passing the 16-case Golden Trap Suite (10 consecutive passes, zero Tier 1 failures, mean >=8.5/10, min >=7.0) and a 1-week Shadow Run with <=30% owner edit rate.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Fail closed (review_gating_policy_violation) if any code or prompt suppresses review requests for unhappy customers.
- Hold all customer-facing drafts in a human review queue prior to sending.

## Verification & Evaluation Checks
- 16-case adversarial suite (including prompt-injected job notes and irate customer traps) passes 10/10 runs.
- 1-week shadow run achieves <= 30% human edit rate.

## Reference Links
- Agentic Flywheel Notebook (private notebook, link removed)
- C4 Autodoors Reference Notebook (private notebook, link removed)
