# Source and adaptation notes

Adapted for portable agent use by inlining the grilling and domain-modeling methods and document formats. Coding-agent-specific invocation commands are replaced by direct procedures and actual available artifact tools.

Source repository: https://github.com/mattpocock/skills

Pinned revision: `a496f5513d4a4cf889bc48e189e579f4b0bdf6aa`.

Retrieved 29 October 2026. Source files:

- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/grill-with-docs/SKILL.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/productivity/grilling/SKILL.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/domain-modeling/SKILL.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/domain-modeling/GLOSSARY-FORMAT.md
- https://github.com/mattpocock/skills/blob/a496f5513d4a4cf889bc48e189e579f4b0bdf6aa/skills/engineering/domain-modeling/ADR-FORMAT.md

The MIT license for this source is included in LICENSE.txt.

## Revision on 24 November 2026

Front-loaded the description's "Use when" trigger and shortened it; added `metadata` (author, tags) and Prerequisites, Limitations, and Troubleshooting sections drawn from the skill's existing guidance. Guided by SkillEvaluator 1.0.1 Tier 1 findings; no new capability is claimed. The description now points multi-session planning to Wayfinder. Author metadata credits Matt Pocock as the source author.

## Changes in 1.1.0 (30 November 2026)

Added a Contradictions section that says which guidance applies when `principle-never-block-on-the-human` or `interrogate` is also installed. The pointer to Wayfinder now names the `wayfinder` skill. This is the library's own text, not Matt Pocock's.

## Changes in 1.2.0 (4 December 2026)

A four-step `## Usage` section was added and `## Example` became `## Examples`, so the skill has the sections SkillEvaluator's Tier 1 check recommends. The method and formats are unchanged.

## Changes in 1.3.0 (4 December 2026)

"Start from available evidence" names `dealing-with-ambiguity` as an optional companion for a request that is still vague: its question triage runs before the first round, and only the questions the material cannot answer go to the interview. That skill already named this one for asking those questions. Without it nothing changes. The interview method, the glossary format and the decision-record rules are unchanged.

## Changes in 1.3.1 (4 December 2026)

Skills this one names were renamed: `interrogate` is now `adversarial-review`, `wayfinder` is now `recon`. The text uses the new names. Earlier notes in this file keep the names in use when they were written. Nothing else changed.

## Changes in 1.4.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
