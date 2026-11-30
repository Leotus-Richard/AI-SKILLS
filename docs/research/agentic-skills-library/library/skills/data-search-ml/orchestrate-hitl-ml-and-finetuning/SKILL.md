---
name: orchestrate-hitl-ml-and-finetuning
description: "Use when designing human-in-the-loop active learning pipelines, deciding RAG vs LoRA/DoRA/DPO fine-tuning, auditing ML reproducibility, running Evidently drift checks, or scraping web data."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D2-data-search-ml"
  drive_folder: "02_Data_Search_Applied_ML"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "HEAVY"
  triggers: "/hitl-ml,/rag-vs-finetune"
  refusal_codes: "missing_reproducibility_audit,unverified_interannotator_agreement,premature_finetuning"
---

# Orchestrate HITL ML And Finetuning

## Activation & Scope
Use when designing human-in-the-loop active learning pipelines, deciding RAG vs LoRA/DoRA/DPO fine-tuning, auditing ML reproducibility, running Evidently drift checks, or scraping web data.

## Leading Words & Cognitive Stance
> Exhaust RAG and prompt/harness fixes before fine-tuning; verify interannotator agreement and run a 5-point reproducibility audit.

## Standardised Operating Procedure
1. Decide RAG vs. Fine-Tuning rigorously: use RAG for changing factual knowledge and citations; reserve supervised/instruction/LoRA/DoRA/DPO fine-tuning (Hugging Face TRL) for specialized formatting, domain style, or compact SLM specialists.
2. Implement Human-in-the-Loop Active Learning (uncertainty sampling, diversity sampling, interannotator agreement scoring, and expert escalation queues).
3. Run the 5-Point ML Reproducibility Audit before reporting metrics: data provenance, random seeds, leak-free train/val/test split (never compute metrics on resampled data), exact metric definitions, and applicability-domain checks.
4. Deploy continuous data-quality and distribution-drift monitoring (Evidently) to detect covariate/concept shift early.
5. For data acquisition, pair deterministic requests + BeautifulSoup scraping harnesses with LLM schema normalization and concurrent fetch/extract batching.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Reject fine-tuning proposals when missing or stale retrieval context is the actual failure mode (premature_finetuning).
- Fail any ML benchmark lacking documented split boundaries or applicability-domain caveats.

## Verification & Evaluation Checks
- Re-running audited notebooks reproduces headline metrics within documented seed variance.
- Interannotator agreement meets domain threshold prior to model training.

## Reference Links
- [PyTorch Active Learning (Robert Munro)](https://github.com/rmunro/pytorch_active_learning)
- [Hugging Face TRL (SFT / DPO / LoRA)](https://huggingface.co/docs/trl/main/en/index)
- [AI Evaluations Companion Repo (Leila Nassery)](https://github.com/lnassery/ai-evaluations)
