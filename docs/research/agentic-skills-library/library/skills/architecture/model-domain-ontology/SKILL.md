---
name: model-domain-ontology
description: "Use when building W3C RDF/RDFS/OWL/SKOS ontologies, running the Ontology vs Semantic Layer Decision Test, binding cross-system entities, or defining type-checked Action Types."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D1-architecture"
  drive_folder: "01_Enterprise_Agent_Architecture"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/model-ontology,/semantic-ladder"
  refusal_codes: "closed_world_assumption_leak,untyped_agent_action,unnecessary_ontology_overhead"
---

# Model Domain Ontology

## Activation & Scope
Use when building W3C RDF/RDFS/OWL/SKOS ontologies, running the Ontology vs Semantic Layer Decision Test, binding cross-system entities, or defining type-checked Action Types.

## Leading Words & Cognitive Stance
> Keep the ontology outside the model so agent actions are type-checked before execution; assume an Open World across federated systems.

## Standardised Operating Procedure
1. Run the 2-Signal Decision Test: count systems holding core entities (e.g., Customer across Webshop, CRM, Loyalty) and count mutating actions agents may take. If both <= 1, invest in a Semantic Layer; if either is many, build an Ontology.
2. Climb the 4-Rung Ladder cleanly: Glossary (plain definitions) -> Taxonomy (SKOS broader/narrower hierarchy) -> Ontology (RDF 1.1 Turtle triples, RDFS classes/subclasses, OWL 2 cardinality/disjointness rules) -> Knowledge Graph (populated instances).
3. Map cross-system tables onto canonical classes via Data Bindings while enforcing the Open-World Assumption (missing row means unknown, not false).
4. Separate metrics from entities/actions: keep DAX/dbt/Snowflake Semantic Views (<100k tokens) as the owner of metric calculations, and define external Action Types (Palantir, Microsoft Fabric IQ, Databricks Genie, Snowflake Cortex) to type-check agent writes before execution.
5. Adopt industry standard ontologies first (FIBO for finance, Schema.org for retail) before authoring custom OWL.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never permit an agent to execute write actions (refunds, restocks, status mutations) without type-checking parameters against an external Action Type.
- Never leak closed-world database null assumptions when joining across federated enterprise systems.

## Verification & Evaluation Checks
- RDF/Turtle syntax parses cleanly with zero orphan predicates or invalid cardinality rules.
- Inference test confirms subclass reasoning (e.g., PremiumCustomer -> Customer) without duplicating rows.

## Reference Links
- [Microsoft Fabric IQ Ontology Glossary](https://learn.microsoft.com/en-us/fabric/iq/ontology/resources-glossary)
- [Snowflake Semantic Views Overview](https://docs.snowflake.com/en/user-guide/views-semantic/overview)
- [FIBO Financial Industry Business Ontology (EDM Council)](https://github.com/edmcouncil/fibo/blob/master/AboutFIBOProd.rdf)
- Agentic Flywheel Notebook (private notebook, link removed)
