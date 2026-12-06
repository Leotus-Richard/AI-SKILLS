# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 29 November 2026. The owner described it as grounded in design sources but did not name them, so no upstream source is cited and none was checked.

Changes at import:

- The non-standard `trigger` frontmatter key is folded into `description` as a "Use when" clause.
- `metadata` gains `version`, `author` and `tags`; this repository starts the skill at 1.0.0.
- The heading drops its `/dashboard-data-orchestrator` slash-command prefix, since not every agent has slash commands.

The directives themselves are unchanged.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`.

## Changes in 2.0.0 (30 November 2026)

Section 2 no longer lists hover states as a place for secondary actions. Hover may reveal a shortcut, but every action must also be reachable by keyboard and by touch. This is the first change to the directives since import.

## Changes in 2.1.0 (4 December 2026)

A short `## Instructions` section and an `## Examples` section with one worked request and result were added, so the skill has the sections SkillEvaluator's Tier 1 check recommends. The numbered directives are unchanged.

## Changes in 2.2.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.3.0 (4 December 2026)

A `## Using this with other skills` section names two optional companions that already named this skill: `inclusive-forms-and-ui-patterns`, which has the markup and CSS for these directives, and `agentic-design-lint`, which enforces the numeric alignment directive in CI. The four numbered directives are unchanged.

## Changes in 3.0.0 (4 December 2026)

Renamed from `dashboard-data-orchestrator` to `web-dashboard-rules`. The skill orchestrates nothing; it is rules for dashboards and tables. The title is now "Web Dashboard Rules — Professional Dashboard Architecture". The registry keeps `dashboard-data-orchestrator` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 3.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
