# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 29 November 2026. No upstream source is cited. The catalog schema in section 2 is the author's; it was not checked against any published A2UI specification.

Changes at import:

- The non-standard `trigger` frontmatter key is folded into `description` as a "Use when" clause.
- `metadata` gains `version`, `author` and `tags`; this repository starts the skill at 1.0.0.
- The heading drops its `/a2ui-catalog-builder` slash-command prefix, since not every agent has slash commands.
- The JSON example wrote the amount as `"\$14,820.00"`, which is not valid JSON. It is now `"$14,820.00"`, and the example parses.
- Sections 3 and 4 had fallen outside the Markdown structure in the supplied text. They are restored as headed sections with the same bullets.
- "Slashes LLM token generation overhead by up to 75% while guaranteeing 100% adherence to design system tokens" is reworded to mark the 75% as the author's estimate. Neither figure was measured here.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`.

## Changes in 2.0.0 (30 November 2026)

Added a paragraph saying the directives govern the product's runtime agents, not a coding agent writing the application's source. The undo buffer in section 4 now applies only to actions that can be undone, with an explicit approval step for the rest, and names the `enterprise-agent-architecture` skill.

## Changes in 2.1.0 (4 December 2026)

A short `## Instructions` section and an `## Examples` section with one worked request and result were added, so the skill has the sections SkillEvaluator's Tier 1 check recommends. The numbered directives are unchanged.

## Changes in 2.2.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.3.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
