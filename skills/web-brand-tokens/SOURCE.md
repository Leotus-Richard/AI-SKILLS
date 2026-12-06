# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 3 December 2026, as one of seven website skills imported together.

## Sources the owner names

The owner describes the skill as synthesized from a private reading library. For this skill the owner's notes name:

- *Design Systems* by Alla Kholmatova (perceptual and functional patterns)
- *Art Direction for the Web* by Andy Clarke
- *Design for Developers* by Stephanie Stimac
- "AIGA x FLORA: MCP Workflows for Codifying Brand Guidelines" (a talk)
- "UI Libraries for Claude Code (Ban the AI Look)" (a video)
- the Impeccable project by Paul Bakaus, for the idea of a persistent design context file
- a private website review written by the owner

This attribution is **user-supplied and was not checked**. None of these works was read during the import, so no claim here is verified against them, and the figures and thresholds in the skill are the owner's reading of them. The text was contributed as the owner's own wording and was not compared with these works. It is not presented as a copy or an endorsed summary of any of them, and no source file is bundled.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- The description no longer names one vendor's coding tools or a host plugin.
- Step 1 was a five-question interview. It now reads the decisions from the request and the project, states what it inferred, and asks only for a decision that cannot be inferred and would force rework. This keeps it from contradicting `principle-never-block-on-the-human`.
- Step 2 links `BRAND.md` from whatever agent instruction file the project has, instead of naming specific tools.
- The deliverables ask for the contrast script's actual output and forbid reporting a pass that was not observed.
- An example request, the expected result and checks were added, with a statement of what the skill requires and which skills are optional companions. Handoffs now apply only to skills that are installed.

## Evidence

`scripts/verify_tokens.py` was run with Python 3 on the `tokens.css` block in `references/token-architecture-guide.md`. It checked 32 pairs across the light and dark scopes and reported all 32 passing AA (4.5:1) and 21 passing AAA. The Tailwind v4 bridge, the shadcn overrides and the specialist library snippets were not built or rendered, and the named fonts were not loaded.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`, `references/brand-md-template.md`, `references/shadcn-radix-theming.md`, `references/token-architecture-guide.md`, `scripts/verify_tokens.py`.

## Changes in 1.1.0 (4 December 2026)

An `## Available Scripts` table with the script's arguments was added, with a line for hosts that provide a `run_script` tool. The workflow heading now starts with `Instructions:` and `## Example` became `## Examples`, so the skill has the sections SkillEvaluator's Tier 1 check recommends.

## Changes in 1.2.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.0.0 (4 December 2026)

Renamed from `web-design-system-and-brand-tokens` to `web-brand-tokens`. The name now covers one job and is half as long. The title is now "Web Brand Tokens". The eval dataset moved to `evals/web-brand-tokens/`. The registry keeps `web-design-system-and-brand-tokens` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 2.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
