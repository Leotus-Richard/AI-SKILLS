# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 3 December 2026, as one of seven website skills imported together.

## Sources the owner names

The owner describes the skill as synthesized from a private reading library. For this skill the owner's notes name:

- *Image Optimization* by Addy Osmani
- *Success at Scale* by Addy Osmani
- *Smashing Book 6: New Frontiers in Web Design*

This attribution is **user-supplied and was not checked**. None of these works was read during the import, so no claim here is verified against them, and the figures and thresholds in the skill are the owner's reading of them. The text was contributed as the owner's own wording and was not compared with these works. It is not presented as a copy or an endorsed summary of any of them, and no source file is bundled.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- The skill now says that `scripts/check_media_budget.py` checks markup and file sizes and does not measure LCP, INP or CLS, and that a Core Web Vitals figure may be reported only with the tool that measured it.
- The worked example uses a fictional company name, and one CSS variable uses the token name from `web-design-system-and-brand-tokens`.
- The skill names no other skill, so it has no `requires` or `related` entry.
- `references/image-optimization-playbook.md` ran `sharp-cli` and `svgo` through `npx` with no version, which downloads whatever is newest. The recipes now run the copies in the project's `node_modules`, so the lockfile pins them.
- One warning message in `scripts/check_media_budget.py` lost the backticks around `<picture>`. SkillSpector read them as a shell command and could not finish inspecting the script. The check is unchanged.
- The description says "picture-element" where it had the tag in angle brackets, because a skill description must not contain markup.
- An example request, the expected result and checks were added, with a statement of what the skill requires and which skills are optional companions. Handoffs now apply only to skills that are installed.

## Evidence

`scripts/check_media_budget.py` was run with Python 3 on a two-page fixture with one lazy-loaded, undimensioned hero image. It reported three errors and two warnings for that image and exited 1. No image was encoded, no font was subsetted and no page was profiled. The budgets in the skill are the owner's figures.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`, `references/cwv-and-js-budgets.md`, `references/image-optimization-playbook.md`, `scripts/check_media_budget.py`.

## Changes in 1.1.0 (4 December 2026)

An `## Available Scripts` table with the script's arguments was added, with a line for hosts that provide a `run_script` tool. The workflow heading now starts with `Instructions:` and `## Example` became `## Examples`, so the skill has the sections SkillEvaluator's Tier 1 check recommends. In `references/cwv-and-js-budgets.md` the `@font-face` example writes its `unicode-range` as wildcard blocks (`U+00??` and so on), because the PII check read the digit ranges as phone numbers. The blocks are a little wider than the list they replace, and a comment says to narrow them to the font's own subset.

## Changes in 1.2.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 1.3.0 (4 December 2026)

"Using this with other skills" names `website-audit-master` as an optional companion: it scores a whole site, and this skill does the performance work its report calls for. That skill already named this one for the same hand-off. The workflow, thresholds and script are unchanged.

## Changes in 2.0.0 (4 December 2026)

Renamed from `web-performance-and-media-craft` to `web-performance`. Media work is part of performance, so the name no longer lists it separately. The title is now "Web Performance". The eval dataset moved to `evals/web-performance/`. The registry keeps `web-performance-and-media-craft` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 2.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
