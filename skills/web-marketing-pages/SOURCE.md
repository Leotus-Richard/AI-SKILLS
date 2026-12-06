# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 3 December 2026, as one of seven website skills imported together.

## Sources the owner names

The owner describes the skill as synthesized from a private reading library. For this skill the owner's notes name:

- the StoryBrand framework, for the hero-and-guide homepage order
- "The Perfect Landing Page For a $100k Launch" (a video)
- *Click! How to Encourage Clicks Without Shady Tricks* by Paul Boag
- *Emotional UX* (an early-access edition)
- *Design for Developers* by Stephanie Stimac
- "UI Libraries for Claude Code (Ban the AI Look)", "7 Boring Details That Make a Website Look Premium", "The New Era of Web Design Has Just Begun" and "How To Stand Out In A World Of AI Designs" (videos)
- two earlier skills by the owner, `conversion-website-builder` and a prior version of this one

This attribution is **user-supplied and was not checked**. None of these works was read during the import, so no claim here is verified against them, and the figures and thresholds in the skill are the owner's reading of them. The text was contributed as the owner's own wording and was not compared with these works. It is not presented as a copy or an endorsed summary of any of them, and no source file is bundled.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- The heading drops its "(v3)" label. The version is in `metadata.version`.
- The skill now requires `web-design-system-and-brand-tokens`. `references/ui-libraries-and-tokens.md` carried its own starter `tokens.css` and shadcn bridge, with token names that differed from that skill's (`--surface-canvas` against `--bg-canvas`, `--accent-ink` against `--ink-on-accent`). The starter was removed, the reference points to the tokens skill, and the remaining CSS uses its names.
- Step 3 sends a project without tokens to the tokens skill's workflow instead of defining a second palette.
- The handoff line for post-build polish no longer names Impeccable, which this skill does not use.
- Tap targets are a 44px floor that gives way to a larger minimum the project sets.
- One sample microcopy line reads "a 7-day notice period" instead of "7 days' notice". SkillSpector read the lone apostrophe as an open shell quote and could not finish inspecting `references/emotional-and-trust-microcopy.md`.
- The sample confirmation message uses an `example.com` address, so the example names no real domain.
- An example request, the expected result and checks were added, with a statement of what the skill requires and which skills are optional companions. Handoffs now apply only to skills that are installed.

## Evidence

Nothing was built or rendered. The HTML skeleton and the CSS in the references were read, not run. Token names in the CSS were checked against the names defined by `web-design-system-and-brand-tokens`.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`, `references/emotional-and-trust-microcopy.md`, `references/storybrand-and-launch-copy.md`, `references/ui-libraries-and-tokens.md`.

## Changes in 1.0.1 (4 December 2026)

`## When to Use & Scope Boundaries` became `## Usage & Scope Boundaries` and `## Example` became `## Examples`, so the skill has the sections SkillEvaluator's Tier 1 check recommends. The content is unchanged.

## Changes in 1.1.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.0.0 (4 December 2026)

Renamed from `website-build-and-polish` to `web-marketing-pages`. The skill plans, writes and builds marketing pages; "polish" described a different skill. The title is now "Web Marketing Pages". The eval dataset moved to `evals/web-marketing-pages/`. The registry keeps `website-build-and-polish` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 2.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
