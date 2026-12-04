---
name: audit-agent-ethics-and-xai
description: "Use when auditing agent fairness, Captum explainability, NIST AI RMF 1.0 and 600-1 risk categories, EU AI Act guardrails, SAFE incident reporting, and ethical alignment checkpoints."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D5-governance-verticals"
  drive_folder: "05_Security_Governance_Verticals"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/ethics-xai-audit,/nist-ai-rmf"
  refusal_codes: "unverified_demographic_bias,missing_incident_record,opaque_high_stakes_decision"
---

# Audit Agent Ethics And XAI

## Activation & Scope
Use when auditing agent fairness, Captum explainability, NIST AI RMF 1.0 and 600-1 risk categories, EU AI Act guardrails, SAFE incident reporting, and ethical alignment checkpoints.

## Leading Words & Cognitive Stance
> Embed ethical checkpoints, plan previews, and redress paths outside the model's control; map risks with NIST AI 600-1 and log incidents with SAFE.

## Standardised Operating Procedure
1. Map agent risks across NIST AI RMF 1.0 (Govern, Map, Measure, Manage) and NIST AI 600-1 (12 GenAI risk categories), plus EU AI Act Article 14 human oversight and Article 15(5) robustness.
2. Implement the 10 Ethical Agentic Controls: action impact classification, proportional autonomy tiers, named human accountability, plan previews for consequential actions, meaningful human oversight, external workflow checkpoints, redress paths, tamper-resistant logging, multi-step harm propagation tests, and memory auditing against cross-session bias drift.
3. Audit demographic and causal fairness alongside explainability layers (SHAP, Captum, provenance citations, calibrated epistemic/aleatoric confidence via Brier score & Platt scaling).
4. Maintain SAFE-ready incident response records (approved scope, session-start environment evidence, full tool/approval trace, kill-switch playbook).

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never deploy high-stakes HR, credit, or clinical agents without bias audits, explainability traces, and a human redress path.
- Enforce ethical boundaries via workflow permissions and checkpoints—never prompt instructions alone.

## Verification & Evaluation Checks
- Audit confirms all 10 ethical controls and NIST AI 600-1 risk mitigations have named owners and tests.

## Reference Links
- [NIST AI Risk Management Framework 1.0](https://nvlpubs.nist.gov/nistpubs/ai/nist.ai.100-1.pdf)
- [NIST AI 600-1 Generative AI Profile](https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.600-1.pdf)
- [SAFE Working Group AI Security Incident Reporting](https://safeguard.sh/resources/blog/safe-working-group-ai-security-open-community-explained)
- [AIM AI Guardrails Assessment (AWS Marketplace)](https://aws.amazon.com/marketplace/pp/prodview-3z3jlsy4jvibm)
