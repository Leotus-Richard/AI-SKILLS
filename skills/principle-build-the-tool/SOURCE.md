# Source and adaptation notes

Adapted from pstack's `principle-build-the-lever` skill in [cursor/plugins](https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack), pinned to commit `1e5c90a4b6f249917bd21fe361b3a2a7deb741b8`.

- Upstream file: `SKILL.md` in <https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-build-the-lever>
- Upstream SHA-256: `3434b0ad0c640c6f1d7960be7a8986c3bcdc14e26060360dec29903df60074ff`. The text was checked against it before conversion.

`SKILL.md` is the upstream text with these changes:

- Frontmatter: upstream's `disable-model-invocation: true` is dropped so the principle can trigger on its own description, and `metadata` (`version`, `author`, `tags`) is added. The name and description are upstream's.
- Links to other pstack principles (`../<skill>/SKILL.md`) are replaced with the name of the matching skill in this library (3 of them). The link text is kept.
- A sentence says the skills named in the text are optional.
- A one-line source note is added at the end.
- A Contradictions paragraph is added before the source note (2.1.0). It is this library's text, not upstream's.

History:

- 1.0.0 (24 November 2026): imported from Engineering Toolkit v1.3 (archive SHA-256 `7f405a52796e66437fd04795b4ae14cff4b8a1f633437e17313c3c5f03c5e967`), which wrapped the original in a task-scoped hub and a shared `references/local-execution-contract.md`, with the upstream text at `references/upstream/ORIGINAL-SKILL.md` and copies of the linked skills beside it. The archive does not record who prepared that adaptation.
- 2.0.0 (24 November 2026): the hub, the contract and the bundled copies of skills that are in this library are removed. `SKILL.md` is now the principle itself.
- 2.1.0 (30 November 2026): adds a Contradictions paragraph that says which guidance applies when principle-guard-the-context-window is also installed.
- 2.2.0 (4 December 2026): an `## Instructions` heading and an `## Examples` section with one worked example are added, so the skill has the sections SkillEvaluator's Tier 1 check recommends. Both are this library's additions, not upstream text. The description's 'your subagents' became 'that subagents'.
- 2.3.0 (4 December 2026): `## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). Both are this library's additions, not upstream text. The troubleshooting rows restate the principle's own rules as misapplications and corrections.

The MIT license (Copyright (c) 2026 Lauren Tan) is bundled in `LICENSE.txt`.

## Changes in 3.0.0 (4 December 2026)

Renamed from `principle-build-the-lever` to `principle-build-the-tool`, so the name states the rule the principle gives. The title is now "Build the Tool (Build the Lever)", which keeps the upstream title in brackets; other principles still call this one "Build the Lever" in their text. The registry keeps `principle-build-the-lever` under `aliases`, so the installer still accepts it and prints the current name. The link to the upstream original gives its folder and the file name apart, because SkillSpector reads a path ending in another name and `SKILL.md` as a reference to another installed skill. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 3.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
