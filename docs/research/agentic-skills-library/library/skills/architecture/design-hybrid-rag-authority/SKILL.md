---
name: design-hybrid-rag-authority
description: "Use when designing T0-T5 source-authority registries, hybrid vector and GraphRAG retrieval pipelines, JIT top-K Knowledge Packs, and epistemic conflict resolution across live and stale sources."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D1-architecture"
  drive_folder: "01_Enterprise_Agent_Architecture"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "HEAVY"
  triggers: "/hybrid-retrieval,/authority-rag"
  refusal_codes: "missing_t0_authority,chat_overriding_live_state,untagged_epistemic_conflict"
---

# Design Hybrid RAG Authority

## Activation & Scope
Use when designing T0-T5 source-authority registries, hybrid vector and GraphRAG retrieval pipelines, JIT top-K Knowledge Packs, and epistemic conflict resolution across live and stale sources.

## Leading Words & Cognitive Stance
> Retrieve -> Establish Facts -> Identify Conflicts -> Deliberate -> Answer; T0 live APIs mechanically override T5 chat threads.

## Standardised Operating Procedure
1. Register every data source in the T0-T5 Authority Hierarchy: T0 Live System/Public APIs > T1 Approved Spec/Law/Policy > T2 Engineering Docs/Benchmarks > T3 Runbooks/Wikis > T4 Work Items/Incidents > T5 Chat/Email.
2. Route queries across the 5-Mechanism Hybrid Retrieval Planner: Semantic (dense vectors), Exact (BM25/error codes), Structured (live APIs/SQL/Prometheus), Relationship (Knowledge Graphs/GraphRAG), and Temporal (Git/deployment/incident timelines).
3. Package domain corpora as versioned JIT Knowledge Packs (static markdown under .claude/knowledge/ + vector cache under ~/.knowledge_cache/packs/<name>/<ver>/) returning top-K passages or RLM sub-LM chunks with provenance instead of summary-of-summary.
4. Enforce epistemic tagging ([V] Verified, [I] Inferred, [B] Benchmark, [U] Unknown) and explicit conflict arbitration citing both conflicting tiers when live telemetry contradicts stale docs.
5. Propagate caller identity and tenant ACL filters into every retrieval store prior to ranking, and verify DOIs/URLs via provenance checks.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never allow a semantically similar T5 chat message or stale T2 design doc to override T0 live API state.
- Fail closed (untagged_epistemic_conflict) rather than silently averaging contradictory sources.
- Abstain explicitly ('Unknown / I don't know') whenever retrieved evidence is insufficient.

## Verification & Evaluation Checks
- Conflict test (e.g., GPU quota query: T0=12 vs T2=8 vs T5=16) selects T0=12 with explicit provenance.
- Evaluation covers Retrieval Quality, Groundedness, Authority Selection, Freshness, and Abstention.

## Reference Links
- [RAG Original Paper (arXiv:2005.11401)](https://arxiv.org/abs/2005.11401)
- [GraphRAG Paper (arXiv:2404.16130)](https://arxiv.org/abs/2404.16130)
- [LongBench v2 (arXiv:2412.15204)](https://arxiv.org/abs/2412.15204)
- [ReSum Context Summarization (arXiv:2509.13313)](https://arxiv.org/abs/2509.13313)
- [Provenance-Aware Storage Systems (USENIX)](https://www.usenix.org/conference/2006-usenix-annual-technical-conference/provenance-aware-storage-systems)
