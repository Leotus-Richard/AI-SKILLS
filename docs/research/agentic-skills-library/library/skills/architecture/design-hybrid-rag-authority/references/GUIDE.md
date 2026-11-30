# Reference Guide: `design-hybrid-rag-authority`

- **Domain:** `D1` (`01_Enterprise_Agent_Architecture`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/hybrid-retrieval,/authority-rag`

## Refusal Codes Contract
- `missing_t0_authority`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `chat_overriding_live_state`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `untagged_epistemic_conflict`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [RAG Original Paper (arXiv:2005.11401)](https://arxiv.org/abs/2005.11401)
- [GraphRAG Paper (arXiv:2404.16130)](https://arxiv.org/abs/2404.16130)
- [LongBench v2 (arXiv:2412.15204)](https://arxiv.org/abs/2412.15204)
- [ReSum Context Summarization (arXiv:2509.13313)](https://arxiv.org/abs/2509.13313)
- [Provenance-Aware Storage Systems (USENIX)](https://www.usenix.org/conference/2006-usenix-annual-technical-conference/provenance-aware-storage-systems)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
