---
name: design-two-plane-agent
description: "Use when architecting enterprise agents by decoupling Domain Knowledge and Agent Capability planes, mapping agent scopes and maturity tiers, or separating AI execution from human decisions."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D1-architecture"
  drive_folder: "01_Enterprise_Agent_Architecture"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/two-plane-blueprint,/30-design-questions"
  refusal_codes: "missing_capability_contract,unbounded_autonomy,missing_t0_authority"
---

# Design Two Plane Agent

## Activation & Scope
Use when architecting enterprise agents by decoupling Domain Knowledge and Agent Capability planes, mapping agent scopes and maturity tiers, or separating AI execution from human decisions.

## Leading Words & Cognitive Stance
> Decouple Knowledge Plane from Capability Plane before provisioning RAG; agents execute, humans decide; scope blast radius first.

## Standardised Operating Procedure
1. Define the Domain Capability Contract: clear ownership, scope tier (Personal, Team, Project, Functional, Organizational), explicit refusals, and Knowledge vs. Diagnostic vs. Action specialization.
2. Separate the shared Domain Knowledge Plane (ontology, T0-T5 source authority registry, ACL-enforced hybrid retrieval, freshness engine) from the Agent Capability Plane (workflow graphs, skills, MCP gateway, sessions/Memory Bank, approvals).
3. Map every workflow step to Outcome -> AI Does (synthesize, draft, implement, monitor) -> Human Does (context, taste, stakeholder decisions, final irreversible gates).
4. Classify every agent operation on the 5-level Autonomy Operation Governance Ladder (L1 READ -> L2 ANALYZE -> L3 RECOMMEND -> L4 CHANGE -> L5 HIGH-RISK CHANGE with strict HITL sign-off).
5. Complete the 30 Design Questions ADR template (Domain 4, Knowledge 6, Retrieval 4, Deliberation 4, Actions 4, Security 4, Quality 4) before writing runtime code.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never bury enterprise ontologies, freshness rules, or tenant ACLs inside one agent's private prompt or vector store.
- Halt (unbounded_autonomy) if any L4 or L5 write operation lacks pre-flight simulation, kill switch, or human approval gate.

## Verification & Evaluation Checks
- ADR explicitly separates Knowledge Plane components from Capability Plane runtime components.
- Every action maps to an autonomy tier L1-L5 with named human accountability.

## Reference Links
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework)
- [Google Gemini Enterprise Agent Platform](https://docs.cloud.google.com/gemini-enterprise-agent-platform/overview)
- [Google Agent Development Kit (ADK)](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/adk)
- [Agentic Architectural Patterns (Packt)](https://github.com/PacktPublishing/Agentic-Architectural-Patterns-for-Building-Multi-Agent-Systems/blob/main/README.md)
- [30 Agents Every AI Engineer Must Build (Packt)](https://github.com/PacktPublishing/30-Agents-Every-AI-Engineer-Must-Build)
- [Agentic Resource Discovery (ARD) Spec](https://commandline.microsoft.com/agentic-resource-discovery-specification-ard/)
