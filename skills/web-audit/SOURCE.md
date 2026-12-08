# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 3 December 2026, as one of seven website skills imported together.

## Sources the owner names

The owner describes the skill as synthesized from a private reading library. For this skill the owner's notes name:

- the StoryBrand framework
- "The Perfect Landing Page For a $100k Launch" and "7 Boring Details That Make a Website Look Premium" (videos)
- *Form Design Patterns* by Adam Silver
- *Inclusive Design Patterns* and *Inclusive Components* by Heydon Pickering
- *Touch Design for Mobile Interfaces* by Steven Hoober
- *Image Optimization* and *Success at Scale* by Addy Osmani
- *Click!*, *User Experience Revolution* and *Digital Adaptation* by Paul Boag
- *The Ethical Design Handbook* and *Understanding Privacy* by Heather Burns
- the answer-engine sources named for `web-aeo-and-agent-readiness`
- a private website review written by the owner, and an earlier skill by the owner, `website-credibility-audit`

This attribution is **user-supplied and was not checked**. None of these works was read during the import, so no claim here is verified against them, and the figures and thresholds in the skill are the owner's reading of them. The text was contributed as the owner's own wording and was not compared with these works. It is not presented as a copy or an endorsed summary of any of them, and no source file is bundled.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- `scripts/audit_html.py` paired every text token with every background, so it reported `--ink-on-accent` against page surfaces as failing contrast. That marked the reference palette of `web-design-system-and-brand-tokens` as failing, although that skill's own script passes it. Tokens with an `on` part are now left out of the page-surface pairs. Nothing else in the script changed.
- The rubric's dark-mode patch example uses the token names from `web-design-system-and-brand-tokens`.
- An audit is a report: the skill says not to edit the site during it.
- Fixes are routed to a specialist skill only when that skill is installed, and the report's patches stand without them.
- With `a11y-semantic-audit` installed, points 10 to 12 are also scored against its fixed rules. The rubric's error summary and touch target lines were worded to agree with them.
- One docstring in `scripts/audit_html.py` lost a backticked `--- ... ---`. SkillSpector read it as a shell command and could not finish inspecting the script. The code is unchanged.
- The CSS block inside the report template is fenced with tildes. A backtick fence nested in a backtick fence made SkillSpector 2.13.4 read the rest of `SKILL.md` as shell code and report the scan as incomplete.
- An example request, the expected result and checks were added, with a statement of what the skill requires and which skills are optional companions. Handoffs now apply only to skills that are installed.

## Evidence

`scripts/audit_html.py` was run with Python 3 on a fixture of two HTML pages and the tokens skill's reference `tokens.css`. Before the change it reported 13 failures, six of them the false contrast pairs. After it, it reported 7 failures, all real defects planted in the fixture, and both theme scopes passing AA. `--json` and `--strict` were exercised. The rubric was not applied to a live site.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`, `references/rubric-pillar-5-aeo-readiness.md`, `references/rubric-pillars-1-2-copy-craft.md`, `references/rubric-pillars-3-4-ux-perf-ethics.md`, `scripts/audit_html.py`.

## Changes in 1.1.0 (4 December 2026)

An `## Available Scripts` table with the script's arguments was added, with a line for hosts that provide a `run_script` tool. The workflow heading now starts with `Instructions:` and `## Example` became `## Examples`, so the skill has the sections SkillEvaluator's Tier 1 check recommends. In `scripts/audit_html.py` the contrast grading moved into a `_grade_contrast` helper to cut nesting from seven levels to four. The output was compared before and after on a fixture with failing, warning and passing pairs and was identical.

## Changes in 1.2.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 1.2.1 (4 December 2026)

Two fixes in `scripts/audit_html.py`, both about a translucent background token such as `--bg-overlay: #11182780`. The script has always left those pairs out, because the colour behind a translucent surface is not known from the tokens.

- The pass line counted the pairs it had left out: with one opaque and one translucent background and two text colours it said "All 4 foreground/background token pairs pass" after grading two. It now counts the graded pairs, and a `WARN` finding names each translucent background that was not graded.
- `wcag_contrast_ratio` ignored the alpha of the background it was given. It now takes the colour behind a translucent background as white, as `verify_tokens.py` in the brand-tokens skill does. The audit's own run never reached that case.

`--strict` still exits 1 only on a `FAIL`, so the new `WARN` changes no exit code. No step or rule in `SKILL.md` changed.

## Changes in 2.0.0 (4 December 2026)

Renamed from `website-audit-master` to `web-audit`. The new name drops "master" and takes the `web-` prefix the website skills now share. The title is now "Web Audit". The eval dataset moved to `evals/web-audit/`. The registry keeps `website-audit-master` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 2.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.

## Version 2.2.0

Adds an optional sourced competitor positioning and distribution review after the action plan. The 12- and 20-point scoring rubrics stay the same. This is original library guidance for the workflow identified by the supplied `website-audit.zip`. The package contains no content from that download.

## Version 2.3.0 (7 December 2026)

The report template, severity rules, and required deliverables now live in `references/audit-report.md`. Step 4 links to that file. The report order, scoring modes, and static audit behavior are preserved.
