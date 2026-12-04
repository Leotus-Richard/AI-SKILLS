# Reference Guide: `design-gtm-moats-and-rapid-prototypes`

- **Domain:** `D7` (`07_Product_Design_BrandOS_GTM`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/ai-moats,/rapid-gtm-prototype`

## Refusal Codes Contract
- `premature_automation_before_manual`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_chapter10_context`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Linear Changelog & Craft](https://linear.app/changelog/page/2)
- [Linear Diffs Documentation](https://linear.app/docs/diffs)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
