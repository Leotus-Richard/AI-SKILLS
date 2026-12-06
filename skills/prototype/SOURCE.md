# Source and adaptation notes

Adapted from the `prototype` skill in Matt Pocock's skills repository (https://github.com/mattpocock/skills/tree/49dd158d1076134a641b33efb035946536778336), pinned to commit `49dd158d1076134a641b33efb035946536778336`.

- Upstream file: <https://github.com/mattpocock/skills/blob/49dd158d1076134a641b33efb035946536778336/skills/engineering/prototype/SKILL.md>
- Upstream SHA-256: `714de632d116bb73f65cdb5a882db15b9369a6713b9a47c0fad827848f0bfbe3`. It is preserved byte for byte at `references/upstream/ORIGINAL-SKILL.md`, with the other upstream resources beside it.

Imported on 24 November 2026 from Engineering Toolkit v1.3 (archive SHA-256 `7f405a52796e66437fd04795b4ae14cff4b8a1f633437e17313c3c5f03c5e967`). The toolkit wraps the original in a task-scoped hub (`SKILL.md`) and a shared `references/local-execution-contract.md`. The archive does not record who prepared that adaptation.

Changes at import:

- The toolkit's metadata (`profile`, `invocation`, `integration-status`) is replaced with `version`, `author`, and `tags`. The description is kept.
- `LICENSE` is renamed `LICENSE.txt`, as this repository requires.
- In `LOGIC.md`, `UI.md`, links to the upstream `SKILL.md` now name the bundled `ORIGINAL-SKILL.md`. Tier 1 reported them as dead links; only link targets changed. Their current SHA-256: `LOGIC.md` `5d625cfffcf314d806b1846fc74e732ed6552e729526f96a2223296024cfe1e6`, `UI.md` `a707b419fa436abfefe2325b1d05e42f8004dfc95bce350a80f288a2dfff6170`.
- The commit handoff now applies only when a `commit-workflow` skill is installed. That skill was written for the toolkit and has no public source, so it is not bundled.

The license, MIT (Copyright (c) 2026 Matt Pocock), is bundled in `LICENSE.txt`.

## Changes in 2.0.0 (24 November 2026)

The toolkit's shared `references/local-execution-contract.md` is removed. It was the same 4.7 KB file in every toolkit skill, and it named skills and a manifest that are not in this library. The limits that govern this skill are now a short list under Scope in `SKILL.md`. Left out as general practice rather than limits: its alias table, its dependency-reading and failure-handling vocabulary, and its reminders to keep output formats and build the smallest correct solution. Its commit rules are not copied here. They belong to the separate `commit-workflow` skill, which this skill uses when it is installed.

## Changes in 2.1.0 (30 November 2026)

Added a Contradictions section: a question that comes from a `wayfinder` prototype ticket follows that ticket's default form. This is the library's own text, not Matt Pocock's.

## Changes in 2.2.0 (4 December 2026)

The `## Workflow` heading became `## Instructions` and an `## Examples` section with one worked request and result was added, so the skill has the sections SkillEvaluator's Tier 1 check recommends. This is the library's own text.

## Changes in 2.3.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.3.1 (4 December 2026)

A skill this one names was renamed: `wayfinder` is now `recon`. The text uses the new name. Earlier notes in this file keep the names in use when they were written. Nothing else changed.

## Changes in 2.4.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
