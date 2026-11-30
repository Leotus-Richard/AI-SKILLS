---
name: engineer-ai-powered-search
description: "Use when engineering hybrid BM25 and vector search with RRF, Semantic Knowledge Graphs, SDBN click models with beta priors, automated LTR, cross-encoders, or DSPy query optimization."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D2-data-search-ml"
  drive_folder: "02_Data_Search_Applied_ML"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "HEAVY"
  triggers: "/ai-search,/hybrid-ltr"
  refusal_codes: "uncalibrated_click_bias,naive_ctr_ltr_label"
---

# Engineer AI Powered Search

## Activation & Scope
Use when engineering hybrid BM25 and vector search with RRF, Semantic Knowledge Graphs, SDBN click models with beta priors, automated LTR, cross-encoders, or DSPy query optimization.

## Leading Words & Cognitive Stance
> Combine lexical BM25, dense vectors, RRF, and Semantic Knowledge Graphs; use beta_grade SDBN priors instead of naive CTR for LTR.

## Standardised Operating Procedure
1. Implement pluggable search engine abstractions (Apache Solr, OpenSearch, Elasticsearch, or vector DBs) fusing BM25 lexical matching with dense vector retrieval via Reciprocal Rank Fusion (RRF).
2. Build Semantic Knowledge Graphs (SKGs) to expand conceptual synonyms, disambiguate polysemy, and extract query-refinement signals.
3. Generate automated Learning-to-Rank (LTR) judgments via Simplified Dynamic Bayesian Network (SDBN) click models marking results up to the last session click as examined.
4. Smooth low-sample click judgments with beta-distribution confidence priors (e.g., prior_weight=10, prior_grade=0.2) to compute beta_grade so noisy 1/1 clicks never beat 100/100 results.
5. Layer cross-encoder reranking over top-K candidates for precision, and compile/optimize query rewriting and RAG prompts programmatically with DSPy.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never train LTR rankers on raw CTR without position-bias and beta-prior confidence adjustment (naive_ctr_ltr_label).
- Apply categorical guardrails to embedding-based personalization so off-category items never leak into top results.

## Verification & Evaluation Checks
- Offline ranking benchmarks track NDCG@10, MRR, and recall@K on held-out query sets.
- Engine interface swaps cleanly between Solr/OpenSearch/vector backends without altering ranking logic.

## Reference Links
- [AI-Powered Search Code Repo (Trey Grainger)](https://github.com/treygrainger/ai-powered-search)
- [DSPy Framework (Stanford NLP)](https://github.com/stanfordnlp/dspy)
- [Optimization Algorithms Code Listings](https://github.com/Optimization-Algorithms-Book/Code-Listings)
