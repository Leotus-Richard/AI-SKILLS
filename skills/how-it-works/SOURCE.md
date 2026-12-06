# Source and adaptation notes

Adapted from the `how` skill in pstack in cursor/plugins (https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack), pinned to commit `1e5c90a4b6f249917bd21fe361b3a2a7deb741b8`.

- Upstream folder: <https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/how> (its `SKILL.md`)
- Upstream SHA-256: `08a00079bb15b4258874ac3ff62d4ca7e94350ffedb521d0fd296dc9dd21904e`. It is preserved byte for byte at `references/upstream/ORIGINAL-SKILL.md`, with the other upstream resources beside it.

Imported on 24 November 2026 from Engineering Toolkit v1.3 (archive SHA-256 `7f405a52796e66437fd04795b4ae14cff4b8a1f633437e17313c3c5f03c5e967`). The toolkit wraps the original in a task-scoped hub (`SKILL.md`) and a shared `references/local-execution-contract.md`. The archive does not record who prepared that adaptation.

Changes at import:

- The toolkit's metadata (`profile`, `invocation`, `integration-status`) is replaced with `version`, `author`, and `tags`. The description is kept.
- `LICENSE` is renamed `LICENSE.txt`, as this repository requires.
- The toolkit renamed upstream `how` to `how-it-works`. The hub's provenance link now names the upstream folder.

The license, MIT (Copyright (c) 2026 Lauren Tan), is bundled in `LICENSE.txt`.

## Changes in 2.0.0 (24 November 2026)

The toolkit's shared `references/local-execution-contract.md` is removed. It was the same 4.7 KB file in every toolkit skill, and it named skills and a manifest that are not in this library. The limits that govern this skill are now a short list under Scope in `SKILL.md`. Left out as general practice rather than limits: its alias table, its dependency-reading and failure-handling vocabulary, and its reminders to keep output formats and build the smallest correct solution. Its commit rules are not copied here. They belong to the separate `commit-workflow` skill.

## Changes in 2.0.1 (30 November 2026)

The description no longer says "use why for historical motivation". `why` is a pstack skill that is not in this library. The description now says what this skill is not for.

## Changes in 2.1.0 (4 December 2026)

The `## Workflow` heading became `## Instructions` and an `## Examples` section with one worked request and result was added, so the skill has the sections SkillEvaluator's Tier 1 check recommends. This is the library's own text. Step 2 now says to use the templates it names.

## Changes in 2.2.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.3.0 (4 December 2026)

A `## Conditional skill dependencies` section names `understand-anything` as an optional companion: when it is installed and the project has its knowledge graph, the graph is used to find the code to read. That skill already named this one as its fallback when there is no graph. The steps and the rule that claims come from code that was read are unchanged. This is the library's text, not upstream's.

## Changes in 2.3.1 (5 December 2026)

The optional companion is named `deep-learning`, the new name of `understand-anything`. Nothing else changed.

## Changes in 2.4.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
