# Reference Guide: `orchestrate-hitl-ml-and-finetuning`

- **Domain:** `D2` (`02_Data_Search_Applied_ML`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/hitl-ml,/rag-vs-finetune`

## Refusal Codes Contract
- `missing_reproducibility_audit`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unverified_interannotator_agreement`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `premature_finetuning`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [PyTorch Active Learning (Robert Munro)](https://github.com/rmunro/pytorch_active_learning)
- [Hugging Face TRL (SFT / DPO / LoRA)](https://huggingface.co/docs/trl/main/en/index)
- [AI Evaluations Companion Repo (Leila Nassery)](https://github.com/lnassery/ai-evaluations)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
