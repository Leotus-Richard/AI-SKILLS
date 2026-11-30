# Reference Guide: `build-fabric-onelake-analytics`

- **Domain:** `D2` (`02_Data_Search_Applied_ML`)
- **Autonomy Tier:** `L3-RECOMMEND`
- **Recommended Model Tier:** `WORKHORSE`
- **Triggers:** `/fabric-lakehouse,/semantic-link`

## Refusal Codes Contract
- `unverified_direct_lake_fallback`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unlocked_prod_notebook_cell`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Microsoft Semantic Link Labs](https://github.com/microsoft/semantic-link-labs)
- [Microsoft Fabric IQ Ontology Glossary](https://learn.microsoft.com/en-us/fabric/iq/ontology/resources-glossary)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
