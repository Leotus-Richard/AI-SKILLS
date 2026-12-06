# Source and contribution notes

Adapted from the `personas` skill of the Chief of Staff plugin:

- https://github.com/BittahCriminal/Chief-of-Staff/blob/a8619fe1f99f2651f3597ed17465f0543b8ba46b/skills/personas/SKILL.md

Retrieved 4 December 2026 at commit `a8619fe1f99f2651f3597ed17465f0543b8ba46b` (dated 9 August 2026), plugin version 0.1.0. The repository is licensed under Apache-2.0, and its license text is bundled as `LICENSE.txt`. The plugin's manifest names L. Richard as its author. The repository owner supplied the link and contributed the skill here, as one of seven imported together.

The source names no book, article or talk for its method. Whether it draws on one is not known and was not checked.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- Links written as double-bracketed names became plain skill names.
- The persona template and the reviewer table are unchanged.
- The source kept reusable defaults at one fixed path in a Claude Code folder, seeded by the plugin's setup skill. The skill now takes a path the user gives or the host's per-user data folder, and still reads defaults the plugin made, naming that location in words rather than as a literal path, which SkillSpector 2.13.4 misread as a hidden file being written.
- Evidence comes from material the user supplies or points to. The source mined it through the plugin's `workstream` skill, which is not in this library.
- "ADR/PDR" became "architecture or product design doc", for the reason given in `design-reviews`.
- One subagent per persona is used only when the host supports it and the user allows it; otherwise the reply says the passes were not independent. A pre-review is stated to be a report that does not edit the doc.
- The skill names `design-reviews` and `interrogate` as optional companions.
- The source's "As an agent" section is headed "Instructions for an agent".
- An example request, the expected result, checks and limitations were added, with a statement of what the skill requires and which skills are optional companions.

## Not imported

The plugin has four more skills (`chief-of-staff-setup`, `workstream`, `impress-your-boss` and `world-class-engineer-habits`), a harness description and a mail connector note. None is part of this library, and this skill does not depend on any of them.

## Evidence

No persona was built from real evidence and no doc was pre-reviewed for this import. The text was read and adapted; it was not run against a model, and no evaluation has measured whether it changes an agent's output. `evals/personas/evals.json` holds a dataset for that, not yet run.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`.

## Changes in 1.1.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 1.1.1 (4 December 2026)

Skills this one names were renamed: `interrogate` is now `adversarial-review`, `design-reviews` is now `design-docs`. The text uses the new names. Earlier notes in this file keep the names in use when they were written. Nothing else changed.

## Changes in 1.2.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
