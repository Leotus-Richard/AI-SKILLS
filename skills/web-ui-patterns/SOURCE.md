# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 3 December 2026, as one of seven website skills imported together.

## Sources the owner names

The owner describes the skill as synthesized from a private reading library. For this skill the owner's notes name:

- *Form Design Patterns* by Adam Silver
- *Inclusive Design Patterns* and *Inclusive Components* by Heydon Pickering
- *Smart Interface Design Patterns* checklists by Vitaly Friedman
- *Accessible UX Research* by Michele A. Williams
- *Touch Design for Mobile Interfaces* by Steven Hoober
- *The Ethical Design Handbook* and *Understanding Privacy* by Heather Burns
- *Smashing Book 6*
- "The 3 dashboard UI flaws that give away you've never built one" (a video)
- a private website review written by the owner

This attribution is **user-supplied and was not checked**. None of these works was read during the import, so no claim here is verified against them, and the figures and thresholds in the skill are the owner's reading of them. The text was contributed as the owner's own wording and was not compared with these works. It is not presented as a copy or an endorsed summary of any of them, and no source file is bundled.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- The description no longer points to a host plugin for accessibility reviews.
- The skill now requires `web-design-system-and-brand-tokens`, whose token names its CSS already used.
- The error summary was `role="alert"`. It is now `role="group"`, labelled by its heading, with focus moved to it, in `SKILL.md` and in `references/forms-and-wizards.md`. This is the shape `a11y-semantic-audit` requires, and the two skills cover the same forms.
- Labels are stated as above the input with no floating labels, as `a11y-semantic-audit` requires.
- `references/inclusive-components.md` showed a confirmation dialog for archiving a project that could be restored. The library's rule is undo for an action that can be undone, so the example is now a permanent delete, and the text says when to use undo instead.
- Status chips in the table example are centred in their column, as `dashboard-data-orchestrator` directs.
- Touch targets keep the 44px floor and 48px target, and give way to a larger minimum. The skill says that `a11y-semantic-audit`'s 50×50px applies to new components when that skill is installed.
- A scope line says the element and ARIA rules are for HTML, not native interfaces.
- The sample error message uses an `example.com` address, so the example names no real domain.
- An example request, the expected result and checks were added, with a statement of what the skill requires and which skills are optional companions. Handoffs now apply only to skills that are installed.

## Evidence

Nothing was rendered, and no markup was tested with a keyboard, a screen reader or zoom. The five-pass check is a procedure for the agent to run; the import did not run it. The changed rules were compared by reading with `a11y-semantic-audit` 2.0.0 and `dashboard-data-orchestrator` 2.0.0.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`, `references/dashboards-and-data-ui.md`, `references/ethical-consent-and-privacy-ux.md`, `references/forms-and-wizards.md`, `references/inclusive-components.md`, `references/mobile-touch-and-a11y-testing.md`.

## Changes in 1.1.0 (4 December 2026)

An `## Instructions` section listing Steps 1 to 4 was added and `## Example` became `## Examples`, so the skill has the sections SkillEvaluator's Tier 1 check recommends. In `references/forms-and-wizards.md` the phone-format examples were reworded, because the PII check read one of them as a real number. The rule is the same.

## Changes in 1.2.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.0.0 (4 December 2026)

Renamed from `inclusive-forms-and-ui-patterns` to `web-ui-patterns`. Forms are one of the five pattern tracks, so the name now covers all of them. The title is now "Web UI Patterns — Inclusive Forms & Interactive Components". The eval dataset moved to `evals/web-ui-patterns/`. The registry keeps `inclusive-forms-and-ui-patterns` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 2.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
