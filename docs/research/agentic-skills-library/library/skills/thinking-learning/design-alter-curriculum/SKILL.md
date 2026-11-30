---
name: design-alter-curriculum
description: "Use when designing self-education curricula synced to Google Docs and Calendar, running Bloom 2-Sigma Socratic tutoring, applying RemNote spaced repetition, or doing ACTOR spy-mission reading."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D8-thinking-learning"
  drive_folder: "08_Cognitive_Mastery_Thinking_Writing"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "HEAVY"
  triggers: "/study-plan,/socratic-tutor,/actor-read"
  refusal_codes: "passive_lecture_violation,unanchored_source_list"
---

# Design ALTER Curriculum

## Activation & Scope
Use when designing self-education curricula synced to Google Docs and Calendar, running Bloom 2-Sigma Socratic tutoring, applying RemNote spaced repetition, or doing ACTOR spy-mission reading.

## Leading Words & Cognitive Stance
> Don't lecture me—ask one diagnostic question at a time to find the gap; read as a spy with a 1-sentence mission, not a tourist; fight the fluency illusion with TRAP.

## Standardised Operating Procedure
1. ALTER Role 1 (Advisor): interview the learner on Destination, Baseline, Sequencing, Cut List (what to ignore), and weekly Milestones; build a 6-week plan and optionally sync to Google Docs + Google Calendar via MCP/Zapier.
2. ALTER Role 2 (Librarian): triage algorithmic noise into 3-5 authoritative anchor sources loaded into NotebookLM (using Studio audio deep dives with interactive call-ins).
3. ALTER Role 3 (Tutor — Bloom 2-Sigma): ask one diagnostic question at a time, refuse to lecture, expose exact confusion gaps, and pair with Editor (Role 4) + cross-disciplinary Roommate (Role 5) analogies.
4. Apply ACTOR Active Reading: Aim (1-sentence spy mission before page 1) -> Compress (find the load-bearing trunk before leaves) -> Test (sparring partner against your beliefs) -> Own (cold recall + teach it) -> Run (1 decision, rule, checklist, or experiment).
5. Lock retention via TRAP: Test cold (desirable difficulty) -> Retain via spaced repetition (RemNote) -> Associate via '@' concept links into a web -> Perform by building a real artifact.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never dump long lectures in Tutor mode when the learner asks to be tested (passive_lecture_violation).
- Anchor study curricula in curated primary sources rather than unverified summaries.

## Verification & Evaluation Checks
- Curriculum explicitly defines a Cut List and concrete weekly demonstration milestones.
- Reading/study outputs end with at least one cold-recall prompt and one real-world action.

## Reference Links
- Agentic SDLC Notebook (private notebook, link removed)
