---
name: wayfinder-dag-planner
description: "Use when decomposing epics into parallel ticket DAGs synced to Linear or Jira, running 2-hour disposable prototypes, slicing vertical tracer bullets, or triaging backlogs with RICE."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D3-sdlc-platform"
  drive_folder: "03_Agentic_SDLC_Software_Factories"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "THINKING"
  triggers: "/wayfinder,/prototype,/dag-plan"
  refusal_codes: "cyclic_dependency_detected,oversized_slice_exceeds_takt"
---

# Wayfinder DAG Planner

## Activation & Scope
Use when decomposing epics into parallel ticket DAGs synced to Linear or Jira, running 2-hour disposable prototypes, slicing vertical tracer bullets, or triaging backlogs with RICE.

## Leading Words & Cognitive Stance
> Decompose into a rank-parallel DAG of vertical tracer bullets; spike uncertain UX/APIs in disposable <2-hour prototypes before full specs.

## Standardised Operating Procedure
1. Decompose multi-session epics into atomic [RESEARCH], [GRILL], [PROTOTYPE], and [IMPLEMENT] tickets with explicit depends_on edges.
2. Run cycle detection (DFS tri-color) and Kahn's-algorithm topological ranking to compute parallel intra-rank execution waves (Heijunka of compute).
3. Schedule disposable under-2-hour /prototype code spikes (React/Teams UI or API contract sandboxes) to resolve high-uncertainty design questions before writing durable code.
4. Slice work as end-to-end vertical tracer bullets (DB -> Event/API -> MCP Server -> UI) sized to fit a 30-minute implementation takt.
5. Sync structured tickets into Linear/Jira and prioritize competing backlog items with RICE scoring.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Fail closed (cyclic_dependency_detected) if the ticket graph contains dependency cycles.
- Dispose of temporary spike specs once merged code and automated tests become the living specification.

## Verification & Evaluation Checks
- DAG validates as acyclic and every [IMPLEMENT] node includes a clear vertical verification boundary.

## Reference Links
- [Warp Factories: Linear to Pull Request](https://docs.warp.dev/factories/guides/linear-to-pull-request/)
- Agentic SDLC Notebook (private notebook, link removed)
- Thinking in Platforms Notebook (private notebook, link removed)
