# Reference Guide: `select-agent-framework`

- **Domain:** `D1` (`01_Enterprise_Agent_Architecture`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `HEAVY`
- **Triggers:** `/compare-frameworks,/select-sdk`

## Refusal Codes Contract
- `overengineered_multi_agent`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_interoperability_boundary`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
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

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
