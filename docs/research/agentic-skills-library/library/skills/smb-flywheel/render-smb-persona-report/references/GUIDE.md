# Reference Guide: `render-smb-persona-report`

- **Domain:** `D6` (`06_SMB_Consulting_TOC_Flywheel`)
- **Autonomy Tier:** `L3-RECOMMEND`
- **Recommended Model Tier:** `WORKHORSE`
- **Triggers:** `/render-smb-report,/smb-persona`

## Refusal Codes Contract
- `g3_p1_cap_exceeded`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `g3_sensitivity_stated_as_fact`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `automated_customer_send_blocked`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- Agentic Flywheel Notebook (private notebook, link removed)
- C4 Autodoors Reference Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
