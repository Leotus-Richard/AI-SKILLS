---
name: operate-tps-agent-factory
description: "Use when running unattended AFK software factories with zero-key sandboxes, 12 TPS and Honda controls, WorkSource marker labels, 30-min takt caps, and Foreman-Implementer-Checker topologies."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D3-sdlc-platform"
  drive_folder: "03_Agentic_SDLC_Software_Factories"
  version: "1.0.0"
  autonomy_tier: "L4-CHANGE"
  model_tier: "HEAVY"
  triggers: "/afk-factory,/tps-worker"
  refusal_codes: "missing_sandbox_isolation,double_claim_collision,repair_budget_exhausted"
---

# Operate TPS Agent Factory

## Activation & Scope
Use when running unattended AFK software factories with zero-key sandboxes, 12 TPS and Honda controls, WorkSource marker labels, 30-min takt caps, and Foreman-Implementer-Checker topologies.

## Leading Words & Cognitive Stance
> Treat your AI agent operation as a Toyota assembly line, not a smarter programmer; separate Control Harness from zero-key Genba Sandbox.

## Standardised Operating Procedure
1. Enforce 5S workspace hygiene (.gitignore for worktrees/packs/vector caches) and zero-key isolated Linux microVM / Git worktree sandboxes (strip *KEY*, *TOKEN*, *SECRET* from sandbox env).
2. Operate provider-agnostic WorkSource marker labels (ready-for-agent -> atomic agent-working claim -> blocked-on-human Andon / stop) with JIT Pull exiting cleanly when queues are empty.
3. Enforce Heijunka levelling: MaxItemsPerTick=1, 30-minute --agent-timeout takt, bounded DAG concurrency, and 20/50/20/10 Light/Workhorse/Heavy/Thinking model routing.
4. Run the 4-stage AFK topology: Outer-Loop Interrupt (GitHub/Linear/Slack/PagerDuty) -> Foreman/Dispatcher -> Implementer -> Independent Adversarial Reviewer/Checker -> Pre-Prosecuted Human Merge Gate.
5. Route Checker/CI failures back to the same Builder agent (avoiding cold-start thrash) for at most 2 repair cycles before lighting blocked-on-human; release claims and reset worktrees via SMED cached packs.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never allow unattended commit agents to merge directly to protected main branches without human approval.
- Prevent Pathology M2 (The Review Bottleneck) by tightening upstream MaxItemsPerTick rather than rubber-stamping PRs.

## Verification & Evaluation Checks
- Concurrent ticks never double-claim the same ticket (atomic Poka-Yoke claim verified).
- Every completed or blocked slice leaves an Andon audit comment with OTel trace ID and cost.

## Reference Links
- [Warp Factories: Linear to PR](https://docs.warp.dev/factories/guides/linear-to-pull-request/)
- [Agentic Maturity Model (AMM / ADLC)](https://www.agenticmaturity.ai/)
- [Developer Agentic Maturity Model (GitHub)](https://github.com/agentic-tooling/maturity-model)
- [Mukenshi Agentic Maturity & 20/50/20/10 Split](https://mukenshi.com/blog/the-agentic-maturity-model)
- [Claude Code Subagents Docs](https://docs.anthropic.com/en/docs/claude-code/sub-agents)
- [OpenCode Open-Source Coding Agent](https://github.com/anomalyco/opencode)
