# Source and contribution notes

Written for Engineering Toolkit v1.3 (archive SHA-256 `7f405a52796e66437fd04795b4ae14cff4b8a1f633437e17313c3c5f03c5e967`), where it was labelled version 1.3.0, as a portable adaptation of a `orchestrate` skill bundled with the GitHub Copilot app. The archive does not record who wrote the adaptation.

The repository owner contributed it here under Apache-2.0 (`LICENSE.txt`). The Copilot original, which the toolkit kept at `references/upstream/ORIGINAL-SKILL.md` without a license, is **not redistributed**. Ownership of that original is not established, and its license is unknown.

Changes at import:

- The hub no longer points at the omitted original.
- Companion skills (`work-tracking`, `graph-engineering`, `commit-workflow`, `show-me-your-work`) are used only when installed; the toolkit's `graph-engineering-skill` maps to this library's `graph-engineering`.
- Toolkit metadata is replaced with `version`, `author`, and `tags`; this repository starts the skill at 1.0.0.

Bundled files: `LICENSE.txt`, `SKILL.md`, `assets/handoff.md`, `references/coordination.md`.

## Changes in 2.0.0 (24 November 2026)

The toolkit's shared `references/local-execution-contract.md` is removed. It was the same 4.7 KB file in every toolkit skill, and it named skills and a manifest that are not in this library. The limits that govern this skill are now a short list under Scope in `SKILL.md`. Left out as general practice rather than limits: its alias table, its dependency-reading and failure-handling vocabulary, and its reminders to keep output formats and build the smallest correct solution. Its commit rules are not copied here. They belong to the separate `commit-workflow` skill, which this skill uses when it is installed.

## Changes in 2.1.0 (30 November 2026)

The two mentions of a `work-tracking` skill, which is not in this library, now name `agile-work-hierarchy`.

## Changes in 2.2.0 (4 December 2026)

The `## Workflow` heading became `## Instructions` and an `## Examples` section with one worked request and result was added, so the skill has the sections SkillEvaluator's Tier 1 check recommends. This is the library's own text.

## Changes in 2.3.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.3.1 (4 December 2026)

Skills this one names were renamed: `graph-engineering` is now `agent-workflow-graphs`, `show-me-your-work` is now `decision-trail`. The text uses the new names. Earlier notes in this file keep the names in use when they were written. Nothing else changed.

## Changes in 2.4.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
