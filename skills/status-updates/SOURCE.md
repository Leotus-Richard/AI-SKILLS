# Source and contribution notes

Adapted from the `status-updates` skill of the Chief of Staff plugin:

- https://github.com/BittahCriminal/Chief-of-Staff/blob/a8619fe1f99f2651f3597ed17465f0543b8ba46b/skills/status-updates/SKILL.md

Retrieved 4 December 2026 at commit `a8619fe1f99f2651f3597ed17465f0543b8ba46b` (dated 9 August 2026), plugin version 0.1.0. The repository is licensed under Apache-2.0, and its license text is bundled as `LICENSE.txt`. The plugin's manifest names L. Richard as its author. The repository owner supplied the link and contributed the skill here, as one of seven imported together.

The source names no book, article or talk for its method. Whether it draws on one is not known and was not checked.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- Links written as double-bracketed names became plain skill names.
- The three templates are unchanged.
- The skill requires `voice-profile`, as the source's text did through a link.
- The source pulled items through the plugin's `workstream` skill, which is not in this library. The skill now takes them from the tracker, the repository history or what the user pastes, read-only, with whatever tool the environment has. The description was reworded to match.
- The agent steps add: state the cadence and period chosen, never invent an item, metric, date or grade, and do not post the update.
- The brag document is mentioned as the user's own, since the plugin skill that described it is not in this library.
- The source's "As an agent" section is headed "Instructions for an agent".
- An example request, the expected result, checks and limitations were added, with a statement of what the skill requires and which skills are optional companions.

## Not imported

The plugin has four more skills (`chief-of-staff-setup`, `workstream`, `impress-your-boss` and `world-class-engineer-habits`), a harness description and a mail connector note. None is part of this library, and this skill does not depend on any of them.

## Evidence

No update was generated from a real tracker for this import. The text was read and adapted; it was not run against a model, and no evaluation has measured whether it changes an agent's output. `evals/status-updates/evals.json` holds a dataset for that, not yet run.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`.

## Changes in 1.1.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.0.0 (6 December 2026)

Step 6 no longer sends an update by email or in chat on explicit request. Posting to a wiki page still needs an explicit request and an available tool. Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed.
