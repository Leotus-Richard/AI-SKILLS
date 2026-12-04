# Reference Guide: `model-domain-ontology`

- **Domain:** `D1` (`01_Enterprise_Agent_Architecture`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/model-ontology,/semantic-ladder`

## Refusal Codes Contract
- `closed_world_assumption_leak`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `untyped_agent_action`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unnecessary_ontology_overhead`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Microsoft Fabric IQ Ontology Glossary](https://learn.microsoft.com/en-us/fabric/iq/ontology/resources-glossary)
- [Snowflake Semantic Views Overview](https://docs.snowflake.com/en/user-guide/views-semantic/overview)
- [FIBO Financial Industry Business Ontology (EDM Council)](https://github.com/edmcouncil/fibo/blob/master/AboutFIBOProd.rdf)
- Agentic Flywheel Notebook (private notebook, link removed)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
