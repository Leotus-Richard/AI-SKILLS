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
