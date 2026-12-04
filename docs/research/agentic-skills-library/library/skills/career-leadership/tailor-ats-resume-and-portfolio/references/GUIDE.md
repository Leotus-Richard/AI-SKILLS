# Reference Guide: `tailor-ats-resume-and-portfolio`

- **Domain:** `D9` (`09_Career_Leadership_Interviews`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `WORKHORSE`
- **Triggers:** `/ats-resume,/skills-matrix`

## Refusal Codes Contract
- `ats_unparseable_layout`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `keyword_stuffing_detected`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `public_pii_upload_risk`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [AIHR Skills Gap Analysis Guide](https://www.aihr.com/blog/skills-gap-analysis/)
- [AIHR Skill-Will Matrix Guide](https://www.aihr.com/blog/skill-will-matrix/)
- [Harvard DCE Resume & Career Blog](https://professional.dce.harvard.edu/blog/)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
