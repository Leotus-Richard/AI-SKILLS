---
name: architect-multi-agent-patterns
description: "Use when applying Gang of Four patterns, Python DDD layouts, Sense-Model-Plan-Act control loops, deterministic workflow nodes, and harness-vs-sandbox separation to multi-agent runtimes."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D1-architecture"
  drive_folder: "01_Enterprise_Agent_Architecture"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "HEAVY"
  triggers: "/clean-agent-architecture,/sense-plan-act"
  refusal_codes: "harness_sandbox_conflation,probabilistic_deterministic_node"
---

# Architect Multi Agent Patterns

## Activation & Scope
Use when applying Gang of Four patterns, Python DDD layouts, Sense-Model-Plan-Act control loops, deterministic workflow nodes, and harness-vs-sandbox separation to multi-agent runtimes.

## Leading Words & Cognitive Stance
> Separate Control Harness from Compute Sandbox; replace probabilistic LLM calls with deterministic workflow nodes wherever exact rules exist.

## Standardised Operating Procedure
1. Apply clean architecture and GoF design patterns to agent codebases: SRP for modular sub-agents, Strategy for swappable LLM/retrieval providers, Adapter/Facade for legacy API -> MCP wrapping, Decorator for tracing/approval middleware, Command for auditable/time-travel actions, and Observer for token streaming.
2. Structure services in clean DDD directories (app/, domain/, adapters/, infrastructure/, tests/) or Nx monorepos (NestJS/Next.js/Vitest with dependency-injected mocks for zero-token unit tests).
3. Implement the SMPA (Sense -> Model -> Plan -> Act) or ReAct control loop using async I/O concurrency (Python asyncio / Node Promises) with structured error handling and tool fallbacks.
4. Factor deterministic operations (date resolution, ID validation, static rule classification, JSON schema enforcement) into zero-token deterministic code nodes.
5. Enforce hard Harness-vs-Sandbox separation: Control Harness owns loops, credentials, approvals, and OTel tracing; Compute Sandbox runs ephemeral containers/worktrees with zero LLM keys.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never store master LLM API keys or cloud credentials inside the agent-accessible compute sandbox.
- Never spend LLM tokens on deterministic classification or data validation that static code handles faster and without drift.

## Verification & Evaluation Checks
- Unit test suite runs deterministically via DI mocks with zero live LLM API calls.
- Every external tool wrapper defines explicit timeouts, Pydantic/Zod schemas, and fallback behavior.

## Reference Links
- [Clean Code with TypeScript (Packt)](https://github.com/PacktPublishing/Clean-Code-with-Typescript)
- [Multi-Agent AI Engineering (Packt)](https://github.com/PacktPublishing/Multi-Agent-AI-Engineering/blob/main/README.md)
- [Microsoft Spec-to-Agents](https://github.com/microsoft/spec-to-agents)
- [Harnessmith Reference](https://github.com/surenjanath/harnessmith)
- [Executable Code Actions (arXiv:2402.01030)](https://arxiv.org/abs/2402.01030)
