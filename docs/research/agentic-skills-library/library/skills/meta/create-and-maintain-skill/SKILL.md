---
name: create-and-maintain-skill
description: "Use when packaging reusable prompts, workflows, or leading words into agentskills.io SKILL.md modules, updating library.yaml, or mining transcripts for repeated corrections."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D0-meta"
  drive_folder: "00_Meta_Skills_Lifecycle"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "WORKHORSE"
  triggers: "/create-skill,/update-skill,/skillify"
  refusal_codes: "invalid_kebab_name,reserved_word_in_name,missing_use_when_trigger,unverified_script_side_effect"
---

# Create And Maintain Skill

## Activation & Scope
Use when packaging reusable prompts, workflows, or leading words into agentskills.io SKILL.md modules, updating library.yaml, or mining transcripts for repeated corrections.

## Leading Words & Cognitive Stance
> Package reusable procedures into deep, progressive-disclosure modules; mine transcripts for repeated human corrections; offload deterministic checks to scripts.

## Standardised Operating Procedure
1. Classify the candidate as an Ability (ambient coding/schema standard) or Procedure (explicitly invoked workflow such as /grill-me or /tdd-slice).
2. Mine recent agent transcripts and domain notebooks to extract recurring human corrections, concrete workspace facts, and high-compression leading words (leitworts).
3. Validate lowercase kebab-case name (1-64 chars matching parent folder; no reserved words like anthropic/claude) and open description with 'Use when ...' within the first 60 characters.
4. Enforce three-stage progressive disclosure: target <=250 lines (hard cap 500 lines / 32 KiB) in SKILL.md, put rubrics one level deep in references/, and move exact counting, regex, or schema checks into scripts/.
5. Register the skill in library.yaml, refresh SKILLS-INDEX.md, and run skillevaluator quality-check, harness-check, and validate --tiers 1 before commit.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never emit forbidden frontmatter keys (alwaysApply, globs) or unquoted non-string metadata values.
- Fail closed with invalid_kebab_name, reserved_word_in_name, or missing_use_when_trigger rather than writing non-portable directories.
- Never overwrite a production skill without bumping metadata.version and running static security checks.

## Verification & Evaluation Checks
- Tier 1: validate_skills.py and skillevaluator validate --tiers 1 pass with 0 errors and score >= 80.
- Tier 2: No semantic overlap with existing domain skills in library.yaml.
- Cross-harness: skillevaluator harness-check passes for Claude Code, Codex, Gemini CLI, Cursor, and Copilot.

## Reference Links
- [Agent Skills Open Specification](https://agentskills.io/specification)
- [AGENT.md Convention](https://github.com/agentmd/agent.md)
- [NVIDIA SkillEvaluator](https://github.com/NVIDIA/SkillEvaluator)
- [Microsoft Agent Framework](https://github.com/microsoft/agent-framework)
- Agentic SDLC Notebook (private notebook, link removed)
