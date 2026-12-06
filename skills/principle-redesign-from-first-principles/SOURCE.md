# Source and adaptation notes

Adapted from pstack's `principle-redesign-from-first-principles` skill in [cursor/plugins](https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack), pinned to commit `1e5c90a4b6f249917bd21fe361b3a2a7deb741b8`.

- Upstream file: <https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-redesign-from-first-principles/SKILL.md>
- Upstream SHA-256: `170e0a658783e43fee8ec5a8c2422a4abb8f69cef621dd1819a95910b8207034`. The text was checked against it before conversion.

`SKILL.md` is the upstream text with these changes:

- Frontmatter: upstream's `disable-model-invocation: true` is dropped so the principle can trigger on its own description, and `metadata` (`version`, `author`, `tags`) is added. The name and description are upstream's.
- A one-line source note is added at the end.
- A Contradictions paragraph is added before the source note (2.1.0). It is this library's text, not upstream's.

History:

- 1.0.0 (24 November 2026): imported from Engineering Toolkit v1.3 (archive SHA-256 `7f405a52796e66437fd04795b4ae14cff4b8a1f633437e17313c3c5f03c5e967`), which wrapped the original in a task-scoped hub and a shared `references/local-execution-contract.md`, with the upstream text at `references/upstream/ORIGINAL-SKILL.md`. The archive does not record who prepared that adaptation.
- 2.0.0 (24 November 2026): the hub, the contract and the separate original are removed. `SKILL.md` is now the principle itself.
- 2.1.0 (30 November 2026): adds a Contradictions paragraph that says which guidance applies when principle-laziness-protocol is also installed.
- 2.2.0 (4 December 2026): an `## Instructions` heading and an `## Examples` section with one worked example are added, so the skill has the sections SkillEvaluator's Tier 1 check recommends. Both are this library's additions, not upstream text. A one-line lead-in opens the list.
- 2.3.0 (4 December 2026): `## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). Both are this library's additions, not upstream text. The troubleshooting rows restate the principle's own rules as misapplications and corrections.

The MIT license (Copyright (c) 2026 Lauren Tan) is bundled in `LICENSE.txt`.

## Changes in 2.3.1 (4 December 2026)

A skill this one names was renamed: `principle-laziness-protocol` is now `principle-make-the-smallest-change`. The text uses the new name. Earlier notes in this file keep the names in use when they were written. Nothing else changed.

## Changes in 2.4.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
