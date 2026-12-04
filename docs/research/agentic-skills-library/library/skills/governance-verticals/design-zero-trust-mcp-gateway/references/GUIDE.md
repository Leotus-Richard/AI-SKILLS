# Reference Guide: `design-zero-trust-mcp-gateway`

- **Domain:** `D5` (`05_Security_Governance_Verticals`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `THINKING`
- **Triggers:** `/zero-trust-mcp,/policy-hook`

## Refusal Codes Contract
- `static_secret_in_sandbox`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `cross_tenant_memory_leak`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unauthorized_mcp_verb`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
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

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
