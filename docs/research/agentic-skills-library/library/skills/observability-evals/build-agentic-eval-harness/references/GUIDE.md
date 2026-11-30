# Reference Guide: `build-agentic-eval-harness`

- **Domain:** `D4` (`04_Observability_Evals_Reliability`)
- **Autonomy Tier:** `L3-RECOMMEND`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/build-eval-harness,/golden-evals`

## Refusal Codes Contract
- `missing_tier1_hard_gate`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `uncalibrated_llm_judge`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `shadow_edit_rate_exceeded`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Microsoft ASSERT Executable Evals](https://github.com/responsibleai/ASSERT)
- [ASSERT Command Line Guide](https://commandline.microsoft.com/assert-written-intent-executable-evals/)
- [AI Evaluations Companion Repo](https://github.com/lnassery/ai-evaluations)
- [Arize Phoenix](https://github.com/Arize-ai/phoenix)
- [NIST Building Evaluation Probes into Agentic AI](https://www.nist.gov/programs-projects/building-evaluation-probes-agentic-ai)
- [HarmBench Red-Teaming Framework (arXiv:2402.04249)](https://arxiv.org/abs/2402.04249)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
