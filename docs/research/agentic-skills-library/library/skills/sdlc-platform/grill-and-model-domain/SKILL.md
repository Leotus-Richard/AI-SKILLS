---
name: grill-and-model-domain
description: "Use when running adversarial requirement interviews, drafting EARS specs and ADRs, establishing ubiquitous language in CONTEXT.md and CLAUDE.md, or allocating AI vs human outcomes."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D3-sdlc-platform"
  drive_folder: "03_Agentic_SDLC_Software_Factories"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/grill-me,/grill-with-docs,/model-domain"
  refusal_codes: "untested_requirement_ambiguity,missing_adr_tradeoff"
---

# Grill And Model Domain

## Activation & Scope
Use when running adversarial requirement interviews, drafting EARS specs and ADRs, establishing ubiquitous language in CONTEXT.md and CLAUDE.md, or allocating AI vs human outcomes.

## Leading Words & Cognitive Stance
> Grill me relentlessly one question at a time; write testable EARS requirements; align ubiquitous domain names across CONTEXT.md and code.

## Standardised Operating Procedure
1. Run Phase 2 adversarial requirement interviewing (/grill-me, /grill-with-docs) interrogating RBAC, multi-tenant boundaries, rate limits, failure modes, and SLAs one question at a time.
2. Conduct flat-hierarchy Wai-Gaya debate to expose silent assumptions before writing application code.
3. Express agreed behavior in EARS (Easy Approach to Requirements Syntax: When/While/If/Where <trigger>, the <system> shall <response>) so acceptance tests map 1:1.
4. Codify Domain-Driven Design (DDD) ubiquitous language in CONTEXT.md / CLAUDE.md so code identifiers, tickets, and client vocabulary match identically.
5. Map Outcome -> AI Does -> Human Does and commit irreversible architectural decisions to Git-tracked docs/adr/*.md.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never assume silent behavior on ambiguous requirements—ask clarifying questions first.
- Do not transition to Phase 4 implementation until a human approves the spec and ADR PR.

## Verification & Evaluation Checks
- Every EARS requirement maps directly to an executable acceptance test.
- Zero terminology drift between CONTEXT.md, API schemas, and database models.

## Reference Links
- [Agentic DevOps Platform Playbook](https://agenticdevopsplatform.ai/playbooks/agentic-devops-platform/)
- [Open Horizons Architecture Deck](https://agenticdevopsplatform.ai/decks/Open_Horizons_Architecture_Deck_V1_2026_06_18_multi.html)
- Agentic SDLC Notebook (private notebook, link removed)
