---
name: build-fabric-onelake-analytics
description: "Use when building Microsoft Fabric Medallion Lakehouses on OneLake, governed Spark or T-SQL notebooks, Semantic Link Labs Direct Lake workflows, Fabric IQ, or Azure Document Intelligence."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D2-data-search-ml"
  drive_folder: "02_Data_Search_Applied_ML"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "WORKHORSE"
  triggers: "/fabric-lakehouse,/semantic-link"
  refusal_codes: "unverified_direct_lake_fallback,unlocked_prod_notebook_cell"
---

# Build Fabric ONELAKE Analytics

## Activation & Scope
Use when building Microsoft Fabric Medallion Lakehouses on OneLake, governed Spark or T-SQL notebooks, Semantic Link Labs Direct Lake workflows, Fabric IQ, or Azure Document Intelligence.

## Leading Words & Cognitive Stance
> Structure Bronze-Silver-Gold Delta Lakehouses on OneLake; automate Direct Lake governance, BPA, and TOM edits via Semantic Link Labs.

## Standardised Operating Procedure
1. Organize OneLake lakehouses along Bronze (raw landing Files) -> Silver (shortcuts, cleansed Delta tables, Kimball SCD2/conformed dimensions or Data Vault 2.0) -> Gold (curated analytical marts & certified semantic models).
2. Govern Spark and T-SQL notebooks with Markdown TOC structure, Locked production cells, and Frozen reference cells.
3. Automate Direct Lake migration, Best Practice Analyzer (Model/Report BPA), Vertipaq/Delta Analyzer, fallback guardrail checks, and Tabular Object Model (TOM) updates using microsoft/semantic-link-labs (sempy_labs).
4. Expose certified Power BI DAX measures to AI agents via Fabric IQ Ontology items so the semantic model remains the single owner of DAX expressions.
5. Use Azure Document Intelligence for layout-aware OCR and structured extraction from complex PDFs prior to RAG indexing.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Verify XMLA Read/Write permissions and run Direct Lake fallback guardrails before promoting high-cardinality Delta tables.
- Never duplicate DAX business logic inside agent prompts when Fabric IQ / semantic models already own the measure.

## Verification & Evaluation Checks
- Model BPA reports zero critical/error violations and Delta Analyzer confirms healthy row-group sizing.

## Reference Links
- [Microsoft Semantic Link Labs](https://github.com/microsoft/semantic-link-labs)
- [Microsoft Fabric IQ Ontology Glossary](https://learn.microsoft.com/en-us/fabric/iq/ontology/resources-glossary)
