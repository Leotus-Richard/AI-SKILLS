# Reference Guide: `audit-ux-accessibility-and-conversion`

- **Domain:** `D7` (`07_Product_Design_BrandOS_GTM`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `WORKHORSE`
- **Triggers:** `/ux-audit,/wcag-conversion`

## Refusal Codes Contract
- `wcag_aa_contrast_failure`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `conflicting_cta_goal_leak`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- Agentic SDLC Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
