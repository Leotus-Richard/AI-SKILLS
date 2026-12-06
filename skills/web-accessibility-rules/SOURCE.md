# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 29 November 2026. The owner described it as grounded in design sources but did not name them, so no upstream source is cited and none was checked.

Changes at import:

- The non-standard `trigger` frontmatter key is folded into `description` as a "Use when" clause.
- `metadata` gains `version`, `author` and `tags`; this repository starts the skill at 1.0.0.
- The heading drops its `/a11y-semantic-audit` slash-command prefix, since not every agent has slash commands.

The directives themselves are unchanged.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`.

## Evidence limits

The 50×50 px touch target is the author's own rule. It is stricter than WCAG 2.2, which asks for 24×24 CSS px at level AA (2.5.8) and 44×44 CSS px at level AAA (2.5.5).

## Changes in 2.0.0 (30 November 2026)

The undo rule in section 4 now applies only to actions that can be undone, and an action that cannot be undone keeps a confirmation. Added a Contradictions section for `impeccable` and `gpui`. These two changes are the first to the directives since import.

## Changes in 2.1.0 (4 December 2026)

A short `## Instructions` section and an `## Examples` section with one worked request and result were added, so the skill has the sections SkillEvaluator's Tier 1 check recommends. The numbered directives are unchanged. The new instructions say an audit reports findings and leaves the code unchanged unless fixes were asked for.

## Changes in 2.2.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.3.0 (4 December 2026)

A `## Using this with other skills` section names two optional companions that already named this skill: `inclusive-forms-and-ui-patterns`, which builds the components these rules judge, and `agentic-design-lint`, which enforces three of the rules in CI. The first entry says that skill's 44px touch-target floor defers to the 50×50px rule here, as that skill already states, so no contradiction is recorded. The four numbered directives are unchanged.

## Changes in 3.0.0 (4 December 2026)

Renamed from `a11y-semantic-audit` to `web-accessibility-rules`. The skill is a rule set used while writing interface code, not only an audit. The title is now "Web Accessibility Rules — Inclusive Component & Semantic HTML Directives". The registry keeps `a11y-semantic-audit` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 3.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
