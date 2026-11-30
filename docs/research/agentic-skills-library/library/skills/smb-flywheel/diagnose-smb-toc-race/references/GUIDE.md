# Reference Guide: `diagnose-smb-toc-race`

- **Domain:** `D6` (`06_SMB_Consulting_TOC_Flywheel`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/toc-diagnose,/smb-intake`

## Refusal Codes Contract
- `g1_missing_consent_or_scope`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `g2_filer_id_mismatch`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `capacity_unverified_muri_risk`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `untagged_claim`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- Agentic Flywheel Notebook (private notebook, link removed)
- C4 Autodoors Reference Notebook (private notebook, link removed)
- [Theory of Constraints Overview](https://en.wikipedia.org/wiki/Theory_of_constraints)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
