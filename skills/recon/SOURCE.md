# Source and adaptation notes

Adapted for portable agent use with a decision map and separate decision records. The interview and domain-modeling method comes from the `grill-with-docs` skill, which this skill requires. Research, prototype, and prerequisite-task procedures are stated directly; no external Skill tool, setup command, or mandatory background process is assumed.

Source repository: https://github.com/mattpocock/skills

Pinned revision: `a496f5513d4a4cf889bc48e189e579f4b0bdf6aa`.

Retrieved 29 October 2026. Source files:

- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/wayfinder/SKILL.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/research/SKILL.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/prototype/SKILL.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/setup-matt-pocock-skills/issue-tracker-local.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/productivity/grilling/SKILL.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/domain-modeling/SKILL.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/domain-modeling/GLOSSARY-FORMAT.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/domain-modeling/ADR-FORMAT.md

The MIT license for this source is included in LICENSE.txt.

## Revision on 24 November 2026

Front-loaded the description's "Use when" trigger; added `metadata.author` and `references/operating-notes.md` with prerequisites, limitations, and troubleshooting drawn from the skill's existing guidance, linked from SKILL.md rather than inlined so SKILL.md stays under OpenClaw's 16,000-character read limit for models with under 100K tokens of context (tags were left out for the same reason). Guided by SkillEvaluator 1.0.1 Tier 1 findings; no new capability is claimed. The description now points one-session decisions to grill-with-docs. Author metadata credits Matt Pocock as the source author.

## Revision on 24 November 2026 (2.0.0)

Versions before 2.0.0 carried a copy of the `grill-with-docs` method at `references/grill-with-docs.md`. Every sentence of that copy was also in the `grill-with-docs` skill, so each edit had to be made twice. The copy is removed. `registry/skills.json` now lists `grill-with-docs` under `requires`, the installer adds it with this skill, and the upload ZIP carries it under `required-skills/`. The four links to the copy now name the skill.

## Changes in 2.1.0 (30 November 2026)

Added a Contradictions section that says which guidance applies when `principle-never-block-on-the-human`, `agile-work-hierarchy` or `prototype` is also installed. This is the library's own text, not Matt Pocock's.

## Changes in 2.2.0 (4 December 2026)

Step 2 of charting a map names `dealing-with-ambiguity` as an optional companion: when it is installed, the breadth survey runs as that skill's question triage, and each kind of question goes to the matching ticket type or to Not yet specified. Without it the step is unchanged. A short Usage section now says which mode to use, the Example heading became Examples, and `metadata.tags` was added; the earlier reason for leaving tags out, a 16,000-character read limit, no longer held because `SKILL.md` had already passed it. This is the library's own text, not Matt Pocock's.

## Changes in 2.3.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 3.0.0 (4 December 2026)

Renamed from `wayfinder` to `recon`, at the repository owner's choice. The skill now calls itself Recon: the title, the sentences that named the skill, the example request and the operating notes. The description says "a Recon map (formerly a Wayfinder map)", so a request to resume a map made under the old name still reaches the skill. Three things keep the name Wayfinder: the attribution to Matt Pocock's Wayfinder skill, the upstream URL, and the tracker labels (`wayfinder:map` and the four ticket labels), so maps that already carry those labels are still found. The registry keeps `wayfinder` under `aliases`, so the installer still accepts it and prints the new name. Earlier notes in this file keep the names in use when they were written. No step, ticket type or output changed.

## Changes in 3.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
