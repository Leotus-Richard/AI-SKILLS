# Source and adaptation notes

Adapted from the `interrogate` skill in pstack in cursor/plugins (https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack), pinned to commit `1e5c90a4b6f249917bd21fe361b3a2a7deb741b8`.

- Upstream file: `SKILL.md` in <https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/interrogate>
- Upstream SHA-256: `a16dfe179005abc22a4651b82f25b0c8ab953284276efe4e6dc341958fb63647`. It is preserved byte for byte at `references/upstream/ORIGINAL-SKILL.md`, with any upstream resources beside it.

Imported on 24 November 2026 from Engineering Toolkit v1.3 (archive SHA-256 `7f405a52796e66437fd04795b4ae14cff4b8a1f633437e17313c3c5f03c5e967`). The toolkit wraps the original in a task-scoped hub (`SKILL.md`) and a shared `references/local-execution-contract.md`. The archive does not record who prepared that adaptation.

Changes at import:

- The toolkit's metadata (`profile`, `invocation`, `integration-status`) is replaced with `version`, `author`, and `tags`; the description is kept.
- `LICENSE` is renamed `LICENSE.txt`, as this repository requires.

The license, MIT (Copyright (c) 2026 Lauren Tan), is bundled in `LICENSE.txt`.

## Changes in 2.0.0 (24 November 2026)

The toolkit's shared `references/local-execution-contract.md` is removed. It was the same 4.7 KB file in every toolkit skill, and it named skills and a manifest that are not in this library. The limits that govern this skill are now a short list under Scope in `SKILL.md`. Left out as general practice rather than limits: its alias table, its dependency-reading and failure-handling vocabulary, and its reminders to keep output formats and build the smallest correct solution. Its commit rules are not copied here. They belong to the separate `commit-workflow` skill.

## Changes in 2.1.0 (30 November 2026)

Added a Contradictions section that says when to use this skill and when to use `grill-with-docs`. This is the library's own text, not upstream's.

## Changes in 2.2.0 (4 December 2026)

The `## Workflow` heading became `## Instructions` and an `## Examples` section with one worked request and result was added, so the skill has the sections SkillEvaluator's Tier 1 check recommends. This is the library's own text.

## Changes in 2.3.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.4.0 (4 December 2026)

A `## Conditional skill dependencies` section names `personas` as an optional companion for design documents: its reviewer personas run as a separate pass whose findings stay apart from this skill's. That skill already named this one with the same rule. The rubric and the passes are unchanged. This is the library's text, not upstream's.

## Changes in 3.0.0 (4 December 2026)

Renamed from `interrogate` to `adversarial-review`. The new name uses the words of the description and no longer reads like the interview skill. The title is now "Adversarial Review". The registry keeps `interrogate` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. The link to the upstream original now gives its folder and the file name apart: after the rename, SkillSpector read a path ending in the old name and `SKILL.md` as a reference to another installed skill. No step, rule or output changed.

## Changes in 3.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
