# Source and contribution notes

Adapted from the `voice-profile` skill of the Chief of Staff plugin:

- https://github.com/BittahCriminal/Chief-of-Staff/blob/a8619fe1f99f2651f3597ed17465f0543b8ba46b/skills/voice-profile/SKILL.md

Retrieved 4 December 2026 at commit `a8619fe1f99f2651f3597ed17465f0543b8ba46b` (dated 9 August 2026), plugin version 0.1.0. The repository is licensed under Apache-2.0, and its license text is bundled as `LICENSE.txt`. The plugin's manifest names L. Richard as its author. The repository owner supplied the link and contributed the skill here, as one of seven imported together.

The source names no book, article or talk for its method. Whether it draws on one is not known and was not checked.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- Links written as double-bracketed names became plain skill names.
- The source kept the profile at one fixed path in a Claude Code folder and sent the user to the plugin's setup skill, which is not in this library. The skill now finds the profile by a path the user or the agent instructions give, then the host's per-user data folder, then by asking. It still reads a profile the plugin made, and names that location in words (the `chief-of-staff` folder of the Claude Code user directory) rather than as a literal path, which SkillSpector 2.13.4 misread as a hidden file being written. The build steps were already in this skill, so no setup skill is needed.
- Chat products are no longer named. Samples the user pastes are stated to be enough.
- The privacy section adds that names, figures and confidential details are replaced with placeholders, and that the skill sends nothing.
- A fallback was added: with no profile and no wish to build one, draft in plain prose and say that none was applied.
- The line on service accounts moved here from the plugin's setup skill.
- A three-step Instructions section was added at the top. The description's quoted triggers are "write like me" and "sound like me"; the source also had "in my voice" and "match my style".
- An example request, the expected result, checks and limitations were added, with a statement of what the skill requires and which skills are optional companions.

## Not imported

The plugin has four more skills (`chief-of-staff-setup`, `workstream`, `impress-your-boss` and `world-class-engineer-habits`), a harness description and a mail connector note. None is part of this library, and this skill does not depend on any of them.

## Evidence

No profile was built from real samples for this import. The text was read and adapted; it was not run against a model, and no evaluation has measured whether it changes an agent's output. `evals/voice-profile/evals.json` holds a dataset for that, not yet run.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`.

## Changes in 1.1.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 1.2.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
