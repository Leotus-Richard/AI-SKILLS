# Source and contribution notes

Adapted from the `design-reviews` skill of the Chief of Staff plugin:

- `SKILL.md` in https://github.com/BittahCriminal/Chief-of-Staff/tree/a8619fe1f99f2651f3597ed17465f0543b8ba46b/skills/design-reviews

Retrieved 4 December 2026 at commit `a8619fe1f99f2651f3597ed17465f0543b8ba46b` (dated 9 August 2026), plugin version 0.1.0. The repository is licensed under Apache-2.0, and its license text is bundled as `LICENSE.txt`. The plugin's manifest names L. Richard as its author. The repository owner supplied the link and contributed the skill here, as one of seven imported together.

The source names no book, article or talk for its method. Whether it draws on one is not known and was not checked.

## Optional EARS workflow

The requirement forms and product/technical handoff were adapted from the user-supplied archive `agent-skills-library.zip`, specifically the `SKILL.md` entry in its `agent-library/.agents/skills/ears-requirements` directory (SHA-256 `78ad310c7cd24f4a578285fd2bf2b64d315014975a236f1836cd84b437b3a712`). Its header declares Apache-2.0, version 1.0.0. The billing example was written for this adaptation.

The optional checker adapts the archive’s `ears-requirements/scripts/lint_ears.py` to validate the documented two-table format, ID uniqueness and criterion coverage.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- Links written as double-bracketed names became plain skill names.
- Both templates are unchanged.
- The source abbreviated the architecture design review as ADR. In this library ADR means the architecture decision record that `grill-with-docs` writes after a decision. The skill and its description now spell the review out and say it is not that record.
- The "absorb complexity" rule is kept without its link to the plugin's `world-class-engineer-habits` skill, which is not in this library.
- Drafting takes evidence from the user's and the project's material first and asks the user for what cannot be found. The source said to interview the user first. Reviewing is stated to be a report that does not edit the doc.
- The skill names `dealing-with-ambiguity`, `personas`, `grill-with-docs` and `interrogate` as optional companions and says where each one's job ends.
- The source's "As an agent" section is headed "Instructions for an agent".
- An example request, the expected result, checks and limitations were added, with a statement of what the skill requires and which skills are optional companions.

## Not imported

The plugin has four more skills (`chief-of-staff-setup`, `workstream`, `impress-your-boss` and `world-class-engineer-habits`), a harness description and a mail connector note. None is part of this library, and this skill does not depend on any of them.

## Evidence

No design doc was drafted or reviewed with the templates for this import. The text was read and adapted; it was not run against a model, and no evaluation has measured whether it changes an agent's output. `evals/design-reviews/evals.json` holds a dataset for that, not yet run.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`.

## Changes in 1.1.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.0.0 (4 December 2026)

Renamed from `design-reviews` to `design-docs`. The skill holds templates for writing the documents. The title is now "Design Docs". The eval dataset moved to `evals/design-docs/`. The registry keeps `design-reviews` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. The link to the upstream original now gives its folder and the file name apart: after the rename, SkillSpector read a path ending in the old name and `SKILL.md` as a reference to another installed skill. No step, rule or output changed.

## Changes in 2.3.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
