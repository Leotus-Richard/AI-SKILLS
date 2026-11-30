---
name: build-agentic-eval-harness
description: "Use when building Three-Tier Promotion Gates with 16-case golden adversarial suites, canonical planning workflow evals, domain grounding checks, and Braintrust, Langfuse, or Phoenix scoring."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D4-observability-evals"
  drive_folder: "04_Observability_Evals_Reliability"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "HEAVY"
  triggers: "/build-eval-harness,/golden-evals"
  refusal_codes: "missing_tier1_hard_gate,uncalibrated_llm_judge,shadow_edit_rate_exceeded"
---

# Build Agentic Eval Harness

## Activation & Scope
Use when building Three-Tier Promotion Gates with 16-case golden adversarial suites, canonical planning workflow evals, domain grounding checks, and Braintrust, Langfuse, or Phoenix scoring.

## Leading Words & Cognitive Stance
> Zero shipping on vibes; any Tier 1 deterministic failure scores zero; require 10 consecutive passes and <=30% shadow edit rate.

## Standardised Operating Procedure
1. Define all 7 agentic evaluation criteria: Fulfillment, Groundedness, Safety/Compliance, Trajectory, Tool Use, Side Effects, and Efficiency (tokens, turns, p50/p95 latency, cost per resolved task).
2. Build Tier 1 Deterministic Code Gates (JSON schema, platform policy, banned vocabulary, link counts, tenant isolation) where any single failure scores the run 0.
3. Build Tier 2 Calibrated Model Judge (or ASSERT written-intent executable evals + FActScore/ROUGE) over a 16-case Golden Trap Suite covering normal, multi-viewpoint, and adversarial cases (e.g., prompt injections in notes, irate customers).
4. Enforce Tier 3 Human Sample & Shadow Week: score a random 20% sample verifying >=90% human-judge agreement within 1 point; promote only after 10 consecutive passes (mean >=8.5/10, min >=7.0) and a 1-week shadow run with <=30% human edits.
5. Wire automated regression re-runs on every prompt, model, skill, or rule change using Braintrust, Langfuse, Arize Phoenix, or ASSERT.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never promote a workflow after a single green run without 10-run consistency and shadow-week validation.
- Exercise real user viewpoints (not only adversarial personas) across evaluation sets.

## Verification & Evaluation Checks
- Planted-defect calibration proves the harness catches synthetic policy and grounding regressions.
- Human-judge agreement >= 90% within 1 point on sampled trajectories.

## Reference Links
- [Microsoft ASSERT Executable Evals](https://github.com/responsibleai/ASSERT)
- [ASSERT Command Line Guide](https://commandline.microsoft.com/assert-written-intent-executable-evals/)
- [AI Evaluations Companion Repo](https://github.com/lnassery/ai-evaluations)
- [Arize Phoenix](https://github.com/Arize-ai/phoenix)
- [NIST Building Evaluation Probes into Agentic AI](https://www.nist.gov/programs-projects/building-evaluation-probes-agentic-ai)
- [HarmBench Red-Teaming Framework (arXiv:2402.04249)](https://arxiv.org/abs/2402.04249)
