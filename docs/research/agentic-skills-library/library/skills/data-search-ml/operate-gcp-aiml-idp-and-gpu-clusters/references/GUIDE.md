# Reference Guide: `operate-gcp-aiml-idp-and-gpu-clusters`

- **Domain:** `D2` (`02_Data_Search_Applied_ML`)
- **Autonomy Tier:** `L3-RECOMMEND`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/aiml-idp,/volcano-gpu`

## Refusal Codes Contract
- `missing_gang_scheduling`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_opa_tenant_isolation`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_inference_failover`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [Reference Architecture for AI/ML IDP on GCP](https://platformengineering.org/blog/reference-architecture-for-ai-ml-internal-developer-platform-on-gcp)
- [CNCF Volcano Batch & GPU Scheduler](https://github.com/volcano-sh/volcano)
- [Kubernetes AI Batch Processing with Volcano](https://kubernetes.recipes/recipes/ai/ai-batch-processing-volcano/)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
