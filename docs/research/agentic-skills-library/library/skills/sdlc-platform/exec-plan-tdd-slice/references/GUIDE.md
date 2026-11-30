# Reference Guide: `exec-plan-tdd-slice`

- **Domain:** `D3` (`03_Agentic_SDLC_Software_Factories`)
- **Autonomy Tier:** `L4-CHANGE`
- **Recommended Model Tier:** `WORKHORSE`
- **Triggers:** `/exec-plan,/tdd-slice`

## Refusal Codes Contract
- `missing_7_field_plan`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `harness_lock_violation`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `tautological_test_proof`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `takt_time_exceeded`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Linear Diffs & Intent-First Code Review](https://linear.app/docs/diffs)
- [Conventional Commits](https://www.conventionalcommits.org/)
- Thinking in Platforms Notebook (private notebook, link removed)
- Agentic Flywheel Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
