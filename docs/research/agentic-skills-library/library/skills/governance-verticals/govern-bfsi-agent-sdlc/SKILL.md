---
name: govern-bfsi-agent-sdlc
description: "Use when governing banking, insurance, or fintech agentic workflows under SR 26-2 component tiering, FINRA Rule 3110 and Notice 24-09 supervision, PCI-DSS baselines, and backtest discipline."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D5-governance-verticals"
  drive_folder: "05_Security_Governance_Verticals"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/bfsi-sdlc,/mrm-gate"
  refusal_codes: "autonomous_regulated_decision,missing_inline_citation,unseparated_mrm_component"
---

# Govern BFSI Agent Sdlc

## Activation & Scope
Use when governing banking, insurance, or fintech agentic workflows under SR 26-2 component tiering, FINRA Rule 3110 and Notice 24-09 supervision, PCI-DSS baselines, and backtest discipline.

## Leading Words & Cognitive Stance
> Governance follows each architectural component, not the shared UI; Investigator, Compliance Officer, and MLRO hold non-delegable sign-off.

## Standardised Operating Procedure
1. Partition BFSI agentic workflows into 4 separately governed components under SR 11-7 / SR 26-2: (1) Statistical Scoring Model (full MRM validation), (2) Deterministic Policy Rules (IT change control), (3) Bounded Evidence-Gathering Agent (read-only/audit-logged), (4) Generative Drafting with mandatory inline citations.
2. Keep Investigator, Compliance Officer, Underwriter, and MLRO sign-off strictly non-delegable with instant kill switches and immutable audit trails.
3. Enforce FINRA Rule 3110 and Notice 24-09 supervisory controls: agents stage drafts and evidence while licensed representatives review and transmit.
4. Apply PCI-DSS and CIS Level 1 security baselines across cloud landing zones and API gateways.
5. Enforce quantitative backtest hygiene (purging, embargoes, deflated Sharpe / anti-overfitting per mlfinlab) on financial modeling agents.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never grant an AI agent autonomous authority to file SARs, move funds, execute trades, or deny insurance claims.
- Fail closed (missing_inline_citation) on any BFSI narrative lacking direct pointers to primary records.

## Verification & Evaluation Checks
- Component MRM inventory separates deterministic rules, statistical models, and generative drafters cleanly.
- 100% of external customer/regulatory actions pause for logged licensed human approval.

## Reference Links
- [SR 11-7 for AI Models 2026 Examiner Guide (FluxForce)](https://www.fluxforce.ai/blog/us-occ-sr-11-7-model-risk-management)
- [AI Model Risk Management (SR 11-7 to SR 26-2)](https://nhimg.org/ai-model-risk-management-guide)
- [FINRA Notice 24-09 & AI Agents Compliance Guide](https://trussed.ai/resources/finra-regulatory-notice-24-09-ai-agents)
- [Model Risk Management in the Agentic Era (Alation)](https://www.alation.com/blog/model-risk-management/)
- [MLFinLab Quantitative Backtesting](https://github.com/hudson-and-thames/mlfinlab)
