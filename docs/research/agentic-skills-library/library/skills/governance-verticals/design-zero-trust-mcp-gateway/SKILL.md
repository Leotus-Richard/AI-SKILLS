---
name: design-zero-trust-mcp-gateway
description: "Use when securing MCP servers with Managed Identity, OAuth 2.1 intent-scoped proxies, OPA runtime hooks, zero-key sandboxes, and cross-case persistent memory isolation."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D5-governance-verticals"
  drive_folder: "05_Security_Governance_Verticals"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/zero-trust-mcp,/policy-hook"
  refusal_codes: "static_secret_in_sandbox,cross_tenant_memory_leak,unauthorized_mcp_verb"
---

# Design Zero Trust MCP Gateway

## Activation & Scope
Use when securing MCP servers with Managed Identity, OAuth 2.1 intent-scoped proxies, OPA runtime hooks, zero-key sandboxes, and cross-case persistent memory isolation.

## Leading Words & Cognitive Stance
> Enforce autonomy boundaries in cryptographic identity, gateways, and OPA hooks—never in prose; isolate persistent memory per case and tenant.

## Standardised Operating Procedure
1. Assign every deployed agent a unique cryptographic identity (SPIFFE ID / Entra Agent Identity) with least-privilege IAM bindings instead of shared service accounts.
2. Enforce strict Harness-vs-Sandbox privilege separation: keep OAuth 2.1 + PKCE proxies, Azure Managed Identity, and Key Vault secrets in the Harness; strip *KEY*/*TOKEN*/*SECRET* from sandbox shells (Google Agent Sandbox / Claude Code sandboxing).
3. Route all tool calls through a Capability-on-Demand MCP Gateway + Policy Engine (Microsoft Agent Governance Toolkit / ACS / OPA / Okta Agent Gateway / Google Agent Gateway + Model Armor) returning Allow/Deny/Modify verdicts before network egress.
4. Expose read-only MCP endpoints (/mcp/readonly) for reporting/triage agents and enforce explicit verb allowlists.
5. Prevent ClaimAssist 3.0 privacy leaks by partitioning persistent memory strictly by tenant_id and case_id with TTLs, DSAR purge APIs, and purpose locks.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never expose full write-enabled MCP server catalogs to general agents at startup.
- Halt (cross_tenant_memory_leak) if memory retrieval crosses case or tenant boundaries without explicit authorization.

## Verification & Evaluation Checks
- Denied policy actions never reach the network layer.
- Adversarial cross-tenant memory and unauthorized-verb tests achieve 100% block rate.

## Reference Links
- [Microsoft Agent Governance Toolkit](https://github.com/microsoft/agent-governance-toolkit)
- [Microsoft ACS Runtime Governance](https://commandline.microsoft.com/agent-control-specification-runtime-governance/)
- [Securing MCP Control Plane (Microsoft)](https://developer.microsoft.com/blog/securing-mcp-a-control-plane-for-agent-tool-execution)
- [Model Context Protocol Specification (2025-11-25)](https://modelcontextprotocol.io/specification/2025-11-25)
- [Open Policy Agent (OPA)](https://www.openpolicyagent.org/)
- [Google GKE Agent Sandbox](https://cloud.google.com/kubernetes-engine/docs/how-to/agent-sandbox)
- [Anthropic Claude Code Sandboxing](https://www.anthropic.com/engineering/claude-code-sandboxing)
- [AWS Agentic AI Security Scoping Matrix](https://aws.amazon.com/blogs/security/the-agentic-ai-security-scoping-matrix-a-framework-for-securing-autonomous-ai-systems)
- [Okta Agent Gateway Runtime Governance](https://www.okta.com/blog/product-innovation/agent-gateway-runtime-governance/)
- [Microsoft Entra Agent ID Governance](https://learn.microsoft.com/en-us/entra/id-governance/agent-id-governance-overview)
- [Scalekit Linear MCP Server Security](https://www.scalekit.com/blog/linear-mcp-server)
