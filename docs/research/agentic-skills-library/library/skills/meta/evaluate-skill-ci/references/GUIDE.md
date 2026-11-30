# Reference Guide: `evaluate-skill-ci`

- **Domain:** `D0` (`00_Meta_Skills_Lifecycle`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `WORKHORSE`
- **Triggers:** `/eval-skill,/harness-eval`

## Refusal Codes Contract
- `tier1_scanner_incomplete`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `tier2_semantic_overlap`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_behavioral_delta`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [NVIDIA SkillEvaluator Repo](https://github.com/NVIDIA/SkillEvaluator)
- [SkillEvaluator CI Integration Docs](https://docs.nvidia.com/skills/skillevaluator/repository-integration)
- [SkillEvaluator Documentation](https://docs.nvidia.com/skills/skillevaluator)
- [Ask the Experts: Evaluating Agent Skills](https://www.youtube.com/watch?v=4rI0zATFxYI)
- [Harness 2 Self-Improving Agents](https://octomind.run/blog/self-improving-agents-harness2)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
