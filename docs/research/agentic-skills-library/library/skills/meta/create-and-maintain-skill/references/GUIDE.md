# Reference Guide: `create-and-maintain-skill`

- **Domain:** `D0` (`00_Meta_Skills_Lifecycle`)
- **Autonomy Tier:** `L3-RECOMMEND`
- **Recommended Model Tier:** `WORKHORSE`
- **Triggers:** `/create-skill,/update-skill,/skillify`

## Refusal Codes Contract
- `invalid_kebab_name`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `reserved_word_in_name`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_use_when_trigger`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unverified_script_side_effect`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Agent Skills Open Specification](https://agentskills.io/specification)
- [AGENT.md Convention](https://github.com/agentmd/agent.md)
- [NVIDIA SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator)
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework)
- Agentic SDLC Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
