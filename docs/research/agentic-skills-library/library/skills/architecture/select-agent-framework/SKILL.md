---
name: select-agent-framework
description: "Use when choosing between Microsoft Agent Framework, LangGraph, CrewAI, or Spring AI Embabel GOAP, applying Anthropic workflow patterns, and designing SLM plus LLM specialist routing."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D1-architecture"
  drive_folder: "01_Enterprise_Agent_Architecture"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "HEAVY"
  triggers: "/compare-frameworks,/select-sdk"
  refusal_codes: "overengineered_multi_agent,missing_interoperability_boundary"
---

# Select Agent Framework

## Activation & Scope
Use when choosing between Microsoft Agent Framework, LangGraph, CrewAI, or Spring AI Embabel GOAP, applying Anthropic workflow patterns, and designing SLM plus LLM specialist routing.

## Leading Words & Cognitive Stance
> Prefer deterministic workflows over unconstrained agents when steps are known; pair SLM edge specialists with LLM reasoning orchestrators.

## Standardised Operating Procedure
1. Evaluate whether an Augmented LLM + deterministic workflow pattern (Prompt Chaining, Routing, Parallelization, Orchestrator-Workers, Evaluator-Optimizer) solves the task before introducing open-ended agent autonomy.
2. Select the runtime SDK by language stack, durability, and governance needs: Microsoft Agent Framework v1.0 (.NET/Python/Go + Durable Task checkpointing + DevUI + Declarative YAML), Google Gemini ADK (Python/TS/Go/Java + SPIFFE Agent Identity + Model Armor + Memory Bank), OpenAI Agents SDK (minimalist Python 6 primitives + Handoffs + Pydantic), LangGraph (cyclic StateGraph + interrupts), CrewAI (role-based teams), or Spring AI ChatClient + Embabel GOAP (JVM).
3. Design 4-tier Heijunka model routing (20% Light SLM / 50% Workhorse / 20% Heavy / 10% Thinking) and SLM-specialist + LLM-orchestrator topologies.
4. Standardize external tool integration via MCP and cross-vendor agent delegation via Linux Foundation A2A Agent Cards.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Reject overengineered multi-agent chains when a single deterministic script or 2-step workflow achieves higher reliability.
- Require explicit step caps, token budgets, and timeout bounds on every dynamic routing loop.

## Verification & Evaluation Checks
- Selection matrix documents language parity, checkpoint durability, identity/governance, OTel tracing, and lock-in exit cost.

## Reference Links
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework)
- [Microsoft Agent Framework Go SDK](https://github.com/microsoft/agent-framework-go)
- [Microsoft Agent Framework Durable Extension](https://github.com/microsoft/agent-framework-durable-extension)
- [Microsoft Agent Framework Samples](https://github.com/microsoft/agent-framework-samples)
- [Google ADK Overview](https://docs.cloud.google.com/gemini-enterprise-agent-platform/agents)
- [Google A2A Protocol Announcement](https://developers.googleblog.com/en/a2a-a-new-era-of-agent-interoperability)
- [Building Agents with OpenAI Agents SDK (Packt)](https://github.com/PacktPublishing/Building-Agents-with-OpenAI-Agents-SDK)
- [LangGraph Platform Docs](https://docs.langchain.com/langgraph-platform)
- [Embabel Agent Framework (Spring AI GOAP)](https://github.com/embabel/embabel-agent)
- [OpenAI MCP & Connectors Guide](https://platform.openai.com/docs/guides/tools-connectors-mcp)
