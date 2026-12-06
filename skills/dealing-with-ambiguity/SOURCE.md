# Source and contribution notes

Adapted from the `dealing-with-ambiguity` skill of the Chief of Staff plugin:

- https://github.com/BittahCriminal/Chief-of-Staff/blob/a8619fe1f99f2651f3597ed17465f0543b8ba46b/skills/dealing-with-ambiguity/SKILL.md

Retrieved 4 December 2026 at commit `a8619fe1f99f2651f3597ed17465f0543b8ba46b` (dated 9 August 2026), plugin version 0.1.0. The repository is licensed under Apache-2.0, and its license text is bundled as `LICENSE.txt`. The plugin's manifest names L. Richard as its author. The repository owner supplied the link and contributed the skill here, as one of seven imported together.

The source names no book, article or talk for its method. Whether it draws on one is not known and was not checked.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- Links written as double-bracketed names became plain skill names.
- The agent rules say when to wait for the user: get a yes before work that is expensive or hard to reverse, and otherwise state the assumptions, take the interpretation that is cheapest to reverse and proceed. The source said to get a yes before building anything expensive, and to proceed on stated assumptions only when forced to. The change keeps the skill from disagreeing with `principle-never-block-on-the-human`, so no contradiction is recorded.
- A rule was added that every found item names its source and a guess is listed as unknown.
- The skill names `grill-with-docs`, `wayfinder` and `principle-never-block-on-the-human` as optional companions and says how each fits.
- The source's "As an agent" section is headed "Instructions for an agent".
- The description says stakeholders want conflicting "outcomes" where the source said "things".
- An example request, the expected result, checks and limitations were added, with a statement of what the skill requires and which skills are optional companions.

## Not imported

The plugin has four more skills (`chief-of-staff-setup`, `workstream`, `impress-your-boss` and `world-class-engineer-habits`), a harness description and a mail connector note. None is part of this library, and this skill does not depend on any of them.

## Evidence

The method is a procedure for an agent to follow. The text was read and adapted; it was not run against a model, and no evaluation has measured whether it changes an agent's output. `evals/dealing-with-ambiguity/evals.json` holds a dataset for that, not yet run.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`.

## Changes in 1.1.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 1.1.1 (4 December 2026)

A skill this one names was renamed: `wayfinder` is now `recon`. The text uses the new name. Earlier notes in this file keep the names in use when they were written. Nothing else changed.

## Changes in 1.2.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
