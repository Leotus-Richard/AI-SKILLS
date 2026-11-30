# Reference Guide: `assess-agentic-maturity-and-dora`

- **Domain:** `D3` (`03_Agentic_SDLC_Software_Factories`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/maturity-audit,/dora-ai,/code-garden`

## Refusal Codes Contract
- `missing_baseline_dora_metrics`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unbuffered_refactor_flood`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [DORA 2025.1 AI Capabilities Model PDF](https://services.google.com/fh/files/misc/2025_dora_ai_capabilities_model.pdf)
- [DORA Capabilities Catalog](https://dora.dev/capabilities/)
- [DORA Four Keys Guide](https://dora.dev/guides/dora-metrics-four-keys)
- [The SPACE of AI (arXiv:2508.00178)](https://arxiv.org/pdf/2508.00178)
- [Measuring AI Code Assistants & Agents (DX)](https://getdx.com/research/measuring-ai-code-assistants-and-agents)
- [Gemini CLI GEMINI.md Docs](https://geminicli.com/docs/cli/gemini-md/)
- [Salesforce Agentic Maturity Model](https://www.salesforce.com/blog/how-to-become-an-agentic-enterprise-in-the-digital-labor-revolution/)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
