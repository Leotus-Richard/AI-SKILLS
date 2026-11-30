---
name: render-smb-persona-report
description: "Use when producing standardized N5 internal SWOT playbooks and Muri-free N6 customer deliverables for personas P1-P5 under Gate G3 plain-language and question-only sensitivity rules."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D6-smb-flywheel"
  drive_folder: "06_SMB_Consulting_TOC_Flywheel"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "WORKHORSE"
  triggers: "/render-smb-report,/smb-persona"
  refusal_codes: "g3_p1_cap_exceeded,g3_sensitivity_stated_as_fact,automated_customer_send_blocked"
---

# Render SMB Persona Report

## Activation & Scope
Use when producing standardized N5 internal SWOT playbooks and Muri-free N6 customer deliverables for personas P1-P5 under Gate G3 plain-language and question-only sensitivity rules.

## Leading Words & Cognitive Stance
> Standardize internal SWOT (N5); shape customer deliverables to P1-P5 without Muri (N6); enforce Gate G3 caps and zero automated customer sends.

## Standardised Operating Procedure
1. Generate N5 Internal Deliverable in one fixed consultant schema: internal diagnostic report, SWOT analysis, and automation playbook.
2. Render N6 Customer Deliverable tailored to the human-confirmed persona: P1 Field Owner (default, 0-4 staff: 1-page phone-first summary, <=5 numbers, <=3 low-cost actions, sentences <=15 words), P2 Front Office (5-19 staff: 1-page owner ROI + copy-ready office manager playbook), P3 Numbers Owner (20-49 staff: 10-14 slide deck + data appendix), P4 Practice Lead (governance memo + 'What We Will Not Do' boundary), P5 Main Street (1-page 3-competitor visual scorecard + 3 actions under 30 min).
3. Enforce Gate G3 (Deterministic Code + Reviewer Model): verify plain-language length caps, banned jargon terms, and Question-Only Sensitivity Rules (max 2 repair loops before Escalated flag).
4. Publish to client Notion/Drive (N7) for human consultant approval and send (H2/H3), then strip client-identifying data to publish a sanitized Hansei lesson to the shared library.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never automatically email or text deliverables to customers—zero automated customer sends.
- Frame P2 office-manager playbooks as eliminating busywork, never threatening job security.

## Verification & Evaluation Checks
- Deterministic Gate G3 confirms P1 outputs have <=5 numbers, <=3 actions, and <=15-word sentences.
- Zero sensitivity items (licensing, insurance, staffing, capacity) stated as assertions.

## Reference Links
- Agentic Flywheel Notebook (private notebook, link removed)
- C4 Autodoors Reference Notebook (private notebook, link removed)
