---
name: operate-gcp-aiml-idp-and-gpu-clusters
description: "Use when architecting 6-plane GCP AI/ML IDPs with Vertex AI, GKE, and Kubeflow IAP, or operating multi-tenant Kubernetes GPU clusters with Volcano gang-scheduling and AI inference routing."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D2-data-search-ml"
  drive_folder: "02_Data_Search_Applied_ML"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "HEAVY"
  triggers: "/aiml-idp,/volcano-gpu"
  refusal_codes: "missing_gang_scheduling,missing_opa_tenant_isolation,missing_inference_failover"
---

# Operate GCP Aiml IDP And GPU Clusters

## Activation & Scope
Use when architecting 6-plane GCP AI/ML IDPs with Vertex AI, GKE, and Kubeflow IAP, or operating multi-tenant Kubernetes GPU clusters with Volcano gang-scheduling and AI inference routing.

## Leading Words & Cognitive Stance
> Design AI/ML platforms as 6 parallel planes, not linear stacks; enforce Volcano PodGroup gang-scheduling to prevent distributed GPU deadlocks.

## Standardised Operating Procedure
1. Architect AI/ML Internal Developer Platforms across 6 parallel planes: Developer Control (Backstage/Humanitec), Data & Model Management (Vertex AI Metadata/Registry, GCS, Cloud SQL), Resource (GKE/AKS GPU pools), Integration & Delivery (Kafka, GitOps/Argo CD sync waves), Security (OPA, Secrets Manager, IAP), and Observability.
2. Operate multi-tenant Kubernetes GPU clusters (e.g., NVIDIA B200 fleets) with CNCF Volcano: set schedulerName: volcano, PodGroup minMember/minAvailable gang-scheduling, fair-share reclaimable queues, preemption, and ttlSecondsAfterFinished.
3. Implement scheduling-aware node lifecycle automation and rate-limit-aware multi-provider AI inference routing (Azure APIM / Storage Queues / on-prem GPUs / Azure OpenAI / external overflow) with Managed Identity zero-secret auth.
4. Standardize tenant self-service behind Terraform/CDKTF + OPA policy modules and a Python Platform Engineering API to eliminate post-deploy drift.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never schedule distributed multi-GPU training on the default Kubernetes scheduler without gang-scheduling (missing_gang_scheduling).
- Never expose Kubeflow or internal ML dashboards without IAP/OIDC authentication and per-tenant RBAC/OPA isolation.

## Verification & Evaluation Checks
- Zero partial-pod GPU deadlocks under concurrent multi-tenant queue saturation.
- Automatic failover routes inference traffic cleanly when primary provider rate limits trigger.

## Reference Links
- [Reference Architecture for AI/ML IDP on GCP](https://platformengineering.org/blog/reference-architecture-for-ai-ml-internal-developer-platform-on-gcp)
- [CNCF Volcano Batch & GPU Scheduler](https://github.com/volcano-sh/volcano)
- [Kubernetes AI Batch Processing with Volcano](https://kubernetes.recipes/recipes/ai/ai-batch-processing-volcano/)
