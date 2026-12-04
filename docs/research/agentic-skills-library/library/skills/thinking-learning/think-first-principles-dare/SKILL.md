---
name: think-first-principles-dare
description: "Use when breaking complex problems down via first-principles interrogation and the AIM (Actor-Input-Mission) decomposition-only prompt penalized for premature advice or standard playbooks."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D8-thinking-learning"
  drive_folder: "08_Cognitive_Mastery_Thinking_Writing"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/dare,/first-principles"
  refusal_codes: "premature_solution_penalty,sycophancy_detected"
---

# Think First Principles DARE

## Activation & Scope
Use when breaking complex problems down via first-principles interrogation and the AIM (Actor-Input-Mission) decomposition-only prompt penalized for premature advice or standard playbooks.

## Leading Words & Cognitive Stance
> Act as a first-principles analyst; decomposition only—penalized for introducing advice, solutions, assumptions, or standard playbooks; do not suck up to me.

## Standardised Operating Procedure
1. Frame every step using AIM (Actor, Input/Intention, Mission) so the model stays constrained instead of jumping to average pattern-matched playbooks.
2. Step D (Decompose): identify any hidden deeper question in 1 sentence and pause for user selection; break the chosen problem into its smallest useful constituent hierarchy (people, steps, time, resources, costs) with ZERO advice or solutions.
3. Step A (Audit Assumptions): act as a skeptical red-team analyst classifying every building block as verified physical/empirical fact vs. inherited convention.
4. Step R (Recombine): recombine verified irreducible building blocks (the '12 notes') into novel non-conventional solution architectures.
5. Step E (Experiment): act as a skeptical scientist designing the cheapest, fastest falsifiable real-world test—stating explicitly what result kills the idea, what keeps it alive, and which block to revisit if tests fail.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Penalize and halt on premature solutions, boilerplate playbooks, or sycophancy during Step D (premature_solution_penalty, sycophancy_detected).
- Pause between D, A, R, and E so the human remains the decision maker.

## Verification & Evaluation Checks
- Step D output contains zero recommendations.
- Step E defines explicit falsification criteria before spending money, time, or reputation.

## Reference Links
- Agentic Flywheel Notebook (private notebook, link removed)
