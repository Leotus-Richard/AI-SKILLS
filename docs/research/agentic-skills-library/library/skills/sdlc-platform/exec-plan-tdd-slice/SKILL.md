---
name: exec-plan-tdd-slice
description: "Use when executing one thin engineering slice using the 7-field Exec Plan, anti-tautological Red-Green TDD proofs, Playwright visual QA, Harness Lock CI, and intent-first review guides."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D3-sdlc-platform"
  drive_folder: "03_Agentic_SDLC_Software_Factories"
  version: "1.0.0"
  autonomy_tier: "L4-CHANGE"
  model_tier: "WORKHORSE"
  triggers: "/exec-plan,/tdd-slice"
  refusal_codes: "missing_7_field_plan,harness_lock_violation,tautological_test_proof,takt_time_exceeded"
---

# Exec Plan TDD Slice

## Activation & Scope
Use when executing one thin engineering slice using the 7-field Exec Plan, anti-tautological Red-Green TDD proofs, Playwright visual QA, Harness Lock CI, and intent-first review guides.

## Leading Words & Cognitive Stance
> Ship one thin vertical slice within a 30-minute takt with anti-tautological Red-Green TDD proof; never touch harness or CI configs.

## Standardised Operating Procedure
1. Verify all 7 Exec Plan fields in the issue body before editing: milestone, next_slice, proving_test, lint_command, expected_red, files_in_scope, validation_evidence.
2. Read live repository state and CONTEXT.md directly (Genbutsu); confirm zero planned edits to CI workflows, test runners, or linter configs (Harness Lock).
3. Execute Red Phase: write the proving test first, run proving_test, and capture verbatim stderr/stdout matching expected_red (rejecting tautological tests that pass pre-fix).
4. Execute Green Phase: implement the minimal clean change strictly inside files_in_scope until proving_test passes, then run lint_command, full regression tests, and Playwright / DevTools CLI / curl verification.
5. Open a thematically grouped, intent-first PR (Linear Diffs/Guides with Risk Score 1-4) populated with Red-Green logs and trace links, then update the Exec Plan with a Hansei reflection note.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Fail closed (missing_7_field_plan) and apply blocked-on-human if any of the 7 Exec Plan fields is absent.
- Refuse any modification to CI, lint, or test harness configs in automated runs (harness_lock_violation).
- Cap self-repair at 2 rounds with the same Builder session before escalating to blocked-on-human.

## Verification & Evaluation Checks
- PR body contains verbatim pre-fix Red failure log and post-fix Green pass log.
- Diff touches only paths listed in files_in_scope and passes Harness Lock CI.

## Reference Links
- [Linear Diffs & Intent-First Code Review](https://linear.app/docs/diffs)
- [Conventional Commits](https://www.conventionalcommits.org/)
- Thinking in Platforms Notebook (private notebook, link removed)
- Agentic Flywheel Notebook (private notebook, link removed)
