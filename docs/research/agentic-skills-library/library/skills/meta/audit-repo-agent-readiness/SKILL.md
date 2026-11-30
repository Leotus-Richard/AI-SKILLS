---
name: audit-repo-agent-readiness
description: "Use when auditing a repository across 81 agent-readiness criteria, mapping codebases into interactive knowledge graphs, or promoting AGENTS.md prose rules to ActPlane OS hooks."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D0-meta"
  drive_folder: "00_Meta_Skills_Lifecycle"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "HEAVY"
  triggers: "/repo-readiness,/understand-repo"
  refusal_codes: "untrusted_repo_root,missing_build_or_test_entrypoint,prose_only_security_rule"
---

# Audit Repo Agent Readiness

## Activation & Scope
Use when auditing a repository across 81 agent-readiness criteria, mapping codebases into interactive knowledge graphs, or promoting AGENTS.md prose rules to ActPlane OS hooks.

## Leading Words & Cognitive Stance
> Verify an agent landing cold can navigate, build, test, and ship safely; promote prose security rules to OS-level and CI brakes.

## Standardised Operating Procedure
1. Require explicit repository trust confirmation before scanning project-level .agents/skills/ or .claude/skills/.
2. Audit AGENTS.md / AGENT.md / CLAUDE.md for ~100-line map conciseness, layered directory scoping, and explicit build, test, lint, and PR entrypoints.
3. Map unfamiliar repositories via Understand-Anything 6-agent analysis (tree-sitter file-analyzer, architecture-analyzer, /understand-diff, /understand-onboard).
4. Score repository maturity (Levels 1-5) across 8 readiness pillars / 81 criteria covering context hygiene, build reproducibility, test speed, static invariants, and CI guardrails.
5. Audit behavioral constraints (ActPlane pattern): separate descriptive prose from OS-enforceable rules (e.g., kill git commit unless tests pass after write) and promote security boundaries into runtime hooks.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never silently load untrusted repository skills or execute unverified setup hooks (untrusted_repo_root).
- Flag any safety or test-before-commit invariant enforced only in Markdown prose as prose_only_security_rule.

## Verification & Evaluation Checks
- Cold-landing agent locates build, test, and lint commands in <= 2 file reads.
- Zero high-risk behavioral rules left solely in prose without CI or OS hook enforcement.

## Reference Links
- [Understand-Anything Repo](https://github.com/Egonex-AI/Understand-Anything)
- [NeverSight Repository Readiness Skill](https://raw.githubusercontent.com/NeverSight/skills_feed/refs/heads/main/data/skills-md/viktor-silakov/readiness/readiness/SKILL.md)
- [OpenClaw Repo Analysis Skill](https://openclawai.io/skills/skill/repo-analysis)
- [IBERANT: Is My Code Repo AI Ready?](https://www.iberant.es/eu/blog/is-my-code-repo-ai-ready)
- [Agent READMEs Empirical Study (arXiv:2511.12884)](https://arxiv.org/abs/2511.12884)
- Thinking in Platforms Notebook (private notebook, link removed)
