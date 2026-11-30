# Reference Guide: `audit-repo-agent-readiness`

- **Domain:** `D0` (`00_Meta_Skills_Lifecycle`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/repo-readiness,/understand-repo`

## Refusal Codes Contract
- `untrusted_repo_root`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_build_or_test_entrypoint`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `prose_only_security_rule`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Understand-Anything Repo](https://github.com/Egonex-AI/Understand-Anything)
- [NeverSight Repository Readiness Skill](https://raw.githubusercontent.com/NeverSight/skills_feed/refs/heads/main/data/skills-md/viktor-silakov/readiness/readiness/SKILL.md)
- [OpenClaw Repo Analysis Skill](https://openclawai.io/skills/skill/repo-analysis)
- [IBERANT: Is My Code Repo AI Ready?](https://www.iberant.es/eu/blog/is-my-code-repo-ai-ready)
- [Agent READMEs Empirical Study (arXiv:2511.12884)](https://arxiv.org/abs/2511.12884)
- Thinking in Platforms Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
