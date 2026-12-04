# Reference Guide: `operate-tps-agent-factory`

- **Domain:** `D3` (`03_Agentic_SDLC_Software_Factories`)
- **Autonomy Tier:** `L4-CHANGE`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/afk-factory,/tps-worker`

## Refusal Codes Contract
- `missing_sandbox_isolation`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `double_claim_collision`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `repair_budget_exhausted`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Warp Factories: Linear to PR](https://docs.warp.dev/factories/guides/linear-to-pull-request/)
- [Agentic Maturity Model (AMM / ADLC)](https://www.agenticmaturity.ai/)
- [Developer Agentic Maturity Model (GitHub)](https://github.com/agentic-tooling/maturity-model)
- [Mukenshi Agentic Maturity & 20/50/20/10 Split](https://mukenshi.com/blog/the-agentic-maturity-model)
- [Claude Code Subagents Docs](https://docs.anthropic.com/en/docs/claude-code/sub-agents)
- [OpenCode Open-Source Coding Agent](https://github.com/anomalyco/opencode)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
