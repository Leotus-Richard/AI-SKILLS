# Source and contribution notes

Adapted from the `rapid-onboarding` skill of the Chief of Staff plugin:

- https://github.com/BittahCriminal/Chief-of-Staff/blob/a8619fe1f99f2651f3597ed17465f0543b8ba46b/skills/rapid-onboarding/SKILL.md

Retrieved 4 December 2026 at commit `a8619fe1f99f2651f3597ed17465f0543b8ba46b` (dated 9 August 2026), plugin version 0.1.0. The repository is licensed under Apache-2.0, and its license text is bundled as `LICENSE.txt`. The plugin's manifest names L. Richard as its author. The repository owner supplied the link and contributed the skill here, as one of seven imported together.

The source names no book, article or talk for its method. Whether it draws on one is not known and was not checked.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- Links written as double-bracketed names became plain skill names.
- The description says "fast" where the source said "unbelievably fast".
- The agent rules say to run only what is safe to run locally and to ask before a process that deploys, publishes or changes shared systems. The source said to learn processes by running build, test and deploy scripts.
- A paragraph was added for helping a person ramp up, and a rule to mark relationships on the concept map that were not checked.
- The skill names `understand-anything` as an optional companion.
- The source's "As an agent" section is headed "Instructions for an agent".
- An example request, the expected result, checks and limitations were added, with a statement of what the skill requires and which skills are optional companions.

## Not imported

The plugin has four more skills (`chief-of-staff-setup`, `workstream`, `impress-your-boss` and `world-class-engineer-habits`), a harness description and a mail connector note. None is part of this library, and this skill does not depend on any of them.

## Evidence

The framework is a way to organize learning. The text was read and adapted; it was not run against a model, and no evaluation has measured whether it changes an agent's output. `evals/rapid-onboarding/evals.json` holds a dataset for that, not yet run.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`.

## Changes in 1.1.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 1.1.1 (5 December 2026)

The optional companion is named `deep-learning`, the new name of `understand-anything`. Nothing else changed.

## Changes in 1.2.0

AI-SKILLS added the setup and resume procedure for a consumer-selected project, repository or personal memory file.

## Changes in 1.3.0

AI-SKILLS added discovery of project measures, milestone criteria and verified delivery progress from wikis and recorded work. The workplace evidence procedure is an optional companion.

## Changes in 1.4.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
