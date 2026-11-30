---
name: assess-agentic-maturity-and-dora
description: "Use when benchmarking DORA 2025.1 AI Capabilities and agentic maturity, fixing Review Bottleneck pathologies, scheduling Code Gardening, or planning Azure Marketplace SaaS launches."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D3-sdlc-platform"
  drive_folder: "03_Agentic_SDLC_Software_Factories"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "HEAVY"
  triggers: "/maturity-audit,/dora-ai,/code-garden"
  refusal_codes: "missing_baseline_dora_metrics,unbuffered_refactor_flood"
---

# Assess Agentic Maturity And DORA

## Activation & Scope
Use when benchmarking DORA 2025.1 AI Capabilities and agentic maturity, fixing Review Bottleneck pathologies, scheduling Code Gardening, or planning Azure Marketplace SaaS launches.

## Leading Words & Cognitive Stance
> AI is an amplifier: pair throughput metrics with Deployment Rework Rate, fix Pathology M2 upstream, and buffer Code Gardening weekly.

## Standardised Operating Procedure
1. Assess the 7 DORA 2025.1 AI Capabilities: Clear & Communicated AI Stance, Healthy Data Ecosystems, AI-Accessible Internal Data (GEMINI.md/CLAUDE.md), Strong Version Control (trunk-based), Working in Small Batches, User-Centric Focus, and Quality Internal Platforms.
2. Measure all 5 DORA metrics—specifically watching Deployment Rework Rate and stability (noting AI volume spikes can erode stability without deterministic verification).
3. Reconcile workflow maturity across Salesforce L0-L4, AMM/ADLC (Pathology M1 Shadow Fleet & Pathology M2 Review Bottleneck), Weave 4 Levels, and agentic-tooling L0-L4 by per-workflow blast radius.
4. Configure Phase 6 Background Code Gardening daemons (AST scanners for lint suppressions, dead endpoints, unsupported SDKs) feeding a weekly buffered refactoring queue that promotes recurring errors into linter rules.
5. For SaaS commercialization, map Azure Marketplace launch milestones (Partner Center plans, webhooks, private preview, go-live gates).

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never evaluate engineering teams on vanity PR volume without stability and Deployment Rework Rate.
- Never allow Code Gardening bots to flood human reviewers with unbuffered daily micro-PRs.

## Verification & Evaluation Checks
- Assessment produces a sequenced capability roadmap anchored to DORA baselines rather than tool chasing.

## Reference Links
- [DORA 2025.1 AI Capabilities Model PDF](https://services.google.com/fh/files/misc/2025_dora_ai_capabilities_model.pdf)
- [DORA Capabilities Catalog](https://dora.dev/capabilities/)
- [DORA Four Keys Guide](https://dora.dev/guides/dora-metrics-four-keys)
- [The SPACE of AI (arXiv:2508.00178)](https://arxiv.org/pdf/2508.00178)
- [Measuring AI Code Assistants & Agents (DX)](https://getdx.com/research/measuring-ai-code-assistants-and-agents)
- [Gemini CLI GEMINI.md Docs](https://geminicli.com/docs/cli/gemini-md/)
- [Salesforce Agentic Maturity Model](https://www.salesforce.com/blog/how-to-become-an-agentic-enterprise-in-the-digital-labor-revolution/)
