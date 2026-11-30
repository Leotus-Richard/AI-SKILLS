---
name: extract-decision-skill
description: "Use when interviewing a founder, operator, or engineer with 20 adaptive questions to compile personal decision criteria, vision, taste, and refusal boundaries into a SKILL.md playbook."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D0-meta"
  drive_folder: "00_Meta_Skills_Lifecycle"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/grill-to-skill,/extract-taste"
  refusal_codes: "vague_decision_criterion,unbounded_scope"
---

# Extract Decision Skill

## Activation & Scope
Use when interviewing a founder, operator, or engineer with 20 adaptive questions to compile personal decision criteria, vision, taste, and refusal boundaries into a SKILL.md playbook.

## Leading Words & Cognitive Stance
> Interview me with 20 questions one at a time about how I make decisions; grill me relentlessly until implicit taste becomes explicit rules.

## Standardised Operating Procedure
1. Inspect existing workspace artifacts, repos, or prior outputs first when extracting a project Vision or domain decision skill.
2. Conduct a sequential 20-question adaptive interview (one question per turn) probing trade-offs, non-negotiables, risk appetite, exception triggers, and quality bar.
3. Push back immediately on vague answers ('be high quality', 'use good judgment') until expressed as falsifiable if/then heuristics and explicit refusal codes.
4. Synthesize answers into a compact draft artifact (e.g., <=56-line Vision brief or <=250-line SKILL.md) for human review and redlining.
5. Compile the approved SKILL.md with concrete positive/negative fixture examples and register it in library.yaml.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never output all 20 questions at once; adapt every follow-up question to the previous answer.
- Reject unoperationalized platitudes (emit vague_decision_criterion) and request a concrete counterexample.

## Verification & Evaluation Checks
- Every heuristic in the resulting SKILL.md is testable on a concrete boundary scenario.
- Includes at least 3 explicit refusal conditions and 2 worked edge-case examples.

## Reference Links
- Agentic Flywheel Notebook (private notebook, link removed)
- Agentic SDLC Notebook (private notebook, link removed)
