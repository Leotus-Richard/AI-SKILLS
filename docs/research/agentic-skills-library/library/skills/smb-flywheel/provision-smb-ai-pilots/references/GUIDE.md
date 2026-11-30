# Reference Guide: `provision-smb-ai-pilots`

- **Domain:** `D6` (`06_SMB_Consulting_TOC_Flywheel`)
- **Autonomy Tier:** `L3-RECOMMEND`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/provision-pilot,/smb-review-engine`

## Refusal Codes Contract
- `review_gating_policy_violation`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unconfirmed_toc_constraint`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_human_send_queue`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- Agentic Flywheel Notebook (private notebook, link removed)
- C4 Autodoors Reference Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
