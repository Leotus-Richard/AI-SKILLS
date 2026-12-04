---
name: evaluate-skill-ci
description: "Use when validating agent skills with NVIDIA SkillEvaluator Tiers 1-3, running Harness 2 Propose-Probe-Compose loops, or gating skill PRs with SkillSpector and HarnessCheck."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D0-meta"
  drive_folder: "00_Meta_Skills_Lifecycle"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "WORKHORSE"
  triggers: "/eval-skill,/harness-eval"
  refusal_codes: "tier1_scanner_incomplete,tier2_semantic_overlap,missing_behavioral_delta"
---

# Evaluate Skill CI

## Activation & Scope
Use when validating agent skills with NVIDIA SkillEvaluator Tiers 1-3, running Harness 2 Propose-Probe-Compose loops, or gating skill PRs with SkillSpector and HarnessCheck.

## Leading Words & Cognitive Stance
> Prove measurable behavioral lift before merge; separate static Tier 1 hygiene from Tier 2 dedup and Tier 3 live sandbox evaluation.

## Standardised Operating Procedure
1. Run Tier 1 static quality, schema, and security scans: skillevaluator quality-check, harness-check, and validate --tiers 1 (SkillSpector, Gitleaks, Bandit, Semgrep, pip-audit).
2. Run Tier 2 semantic deduplication (skillevaluator tier2) across the full catalog to catch trigger collision or duplicate procedures.
3. Run Harness 2 Propose-Probe-Compose experiments (INV + DOM editors across the 8 editable harness components) on safe-to-replay tasks with side-by-side trajectory contrasts.
4. Require verifiable Tier 3 live behavioral lift (with vs. without skill) before promoting harness edits; strip client identifiers into the Experience Library.
5. Pin GitHub Actions CI templates via skillevaluator ci init and enforce local pre-commit hooks before push.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never promote prompt or skill edits solely because prose looks cleaner without verifiable trajectory delta.
- Fail closed (tier1_scanner_incomplete) if required security scanners cannot execute in CI.
- Change only one harness variable per controlled evaluation cycle.

## Verification & Evaluation Checks
- Pre-commit hooks (skillevaluator-quality --min-score 80, schema, lint-scripts) exit 0.
- Tier 3 paired evaluation shows positive task completion delta with 95% bootstrap confidence.

## Reference Links
- [NVIDIA SkillEvaluator Repo](https://github.com/NVIDIA/SkillEvaluator)
- [SkillEvaluator CI Integration Docs](https://docs.nvidia.com/skills/skillevaluator/repository-integration)
- [SkillEvaluator Documentation](https://docs.nvidia.com/skills/skillevaluator)
- [Ask the Experts: Evaluating Agent Skills](https://www.youtube.com/watch?v=4rI0zATFxYI)
- [Harness 2 Self-Improving Agents](https://octomind.run/blog/self-improving-agents-harness2)
