# Reference Guide: `engineer-ai-powered-search`

- **Domain:** `D2` (`02_Data_Search_Applied_ML`)
- **Autonomy Tier:** `L3-RECOMMEND`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/ai-search,/hybrid-ltr`

## Refusal Codes Contract
- `uncalibrated_click_bias`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `naive_ctr_ltr_label`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [AI-Powered Search Code Repo (Trey Grainger)](https://github.com/treygrainger/ai-powered-search)
- [DSPy Framework (Stanford NLP)](https://github.com/stanfordnlp/dspy)
- [Optimization Algorithms Code Listings](https://github.com/Optimization-Algorithms-Book/Code-Listings)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
