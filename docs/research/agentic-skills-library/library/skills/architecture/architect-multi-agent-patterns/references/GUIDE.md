# Reference Guide: `architect-multi-agent-patterns`

- **Domain:** `D1` (`01_Enterprise_Agent_Architecture`)
- **Autonomy Tier:** `L3-RECOMMEND`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/clean-agent-architecture,/sense-plan-act`

## Refusal Codes Contract
- `harness_sandbox_conflation`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `probabilistic_deterministic_node`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Clean Code with TypeScript (Packt)](https://github.com/PacktPublishing/Clean-Code-with-Typescript)
- [Multi-Agent AI Engineering (Packt)](https://github.com/PacktPublishing/Multi-Agent-AI-Engineering/blob/main/README.md)
- [Microsoft Spec-to-Agents](https://github.com/microsoft/spec-to-agents)
- [Harnessmith Reference](https://github.com/surenjanath/harnessmith)
- [Executable Code Actions (arXiv:2402.01030)](https://arxiv.org/abs/2402.01030)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
