# Source and contribution notes

Original skill for this repository, contributed by the repository owner under Apache-2.0 (`LICENSE.txt`). No third-party source is involved.

The bug report template in `assets/bug-report-template.md` follows the six sections the owner listed on 24 November 2026: a summary of the bug, steps to reproduce, expected behavior, environment (operating system, package versions and so on), screenshots, and additional notes.

The workflow, example, gotchas and troubleshooting in `SKILL.md` were drafted on the same day at the owner's request, around that template. The rule to write "unknown" instead of inventing a step or a version comes from how this repository reports results: only what was observed.

`evals/bug-report/` holds the Tier 3 cases for this skill. No live evaluation has run yet.

## Changes in 1.0.1 (4 December 2026)

The `## Workflow` heading became `## Instructions`, so the skill has the sections SkillEvaluator's Tier 1 check recommends. The steps are unchanged.

## Changes in 1.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
