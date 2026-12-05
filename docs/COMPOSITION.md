# Using skills together

Every skill installs and works by itself. Some also name other skills. The registry records three kinds of link, and the [catalog](CATALOG.md) lists them all.

| Link | Meaning | Read more |
| --- | --- | --- |
| `requires` | The skill's workflow sends the agent to the other skill, so the two install together | [Skills that require other skills](INSTALLATION.md#skills-that-require-other-skills) |
| `related` | The skill names the other as an optional companion and works without it | [Skills that require other skills](INSTALLATION.md#skills-that-require-other-skills) |
| `contradictions` | The two give different guidance on purpose, and each says which applies when both are installed | [Skills that contradict each other](INSTALLATION.md#skills-that-contradict-each-other) |

Skills with no link between them can still serve one task. What passes between them is ordinary evidence: file paths, symbols, a decision record, a check result. Keep `requires` for a real workflow prerequisite.

## Skills that overlap

Some skills cover the same ground at different depths: a short set of rules and a fuller set of patterns, or a review and the skills that do the work it calls for. Both are kept. Each names the other as a `related` skill and says when to use it, so either installs alone and `--with-related` brings its companion.

| Skill | Companion it names | What the companion adds |
| --- | --- | --- |
| [a11y-semantic-audit](../skills/a11y-semantic-audit/SKILL.md) | `inclusive-forms-and-ui-patterns` | The components the rules judge, with markup, CSS and test passes |
| [a11y-semantic-audit](../skills/a11y-semantic-audit/SKILL.md), [dashboard-data-orchestrator](../skills/dashboard-data-orchestrator/SKILL.md) | `agentic-design-lint` | Some of the rules as ESLint checks in CI |
| [dashboard-data-orchestrator](../skills/dashboard-data-orchestrator/SKILL.md) | `inclusive-forms-and-ui-patterns` | Markup and CSS for tables, timelines, pricing tables and filters |
| [how-it-works](../skills/how-it-works/SKILL.md) | `understand-anything` | A knowledge graph for finding the code to read |
| [interrogate](../skills/interrogate/SKILL.md) | `personas` | Reviewer personas as a separate pass on a design document |
| [grill-with-docs](../skills/grill-with-docs/SKILL.md) | `dealing-with-ambiguity` | Question triage before the first interview round |
| [impeccable](../skills/impeccable/SKILL.md) | `premium-web-craft-polish` | Page-level details for a marketing website |
| [web-performance-and-media-craft](../skills/web-performance-and-media-craft/SKILL.md), [web-aeo-and-agent-readiness](../skills/web-aeo-and-agent-readiness/SKILL.md) | `website-audit-master` | A scored review of the whole site |

Each companion in this table already named the skill in the first column. These links run the other way.

When two skills overlap, do not move text out of one to remove the overlap unless that skill then lists the other under `requires`. A skill has to keep doing its whole job when it is installed alone.

Two website scripts repeat a calculation for the same reason: `audit_html.py` in `website-audit-master` and `verify_tokens.py` in `web-design-system-and-brand-tokens` each work out WCAG contrast. `tests/script-agreement.test.mjs` checks that they agree, and records the one case where they do not yet: a translucent background colour.

## Example: GPUI and Understand Anything

| Skill | Use on its own | What it contributes when paired |
| --- | --- | --- |
| [GPUI](../skills/gpui/SKILL.md) | Build or review native Rust UI against the GPUI source pinned by the project. Start with Cargo metadata and inspect the relevant views, entities and input handlers. | Turn source-verified file and symbol leads into a version-appropriate implementation or review. |
| [Understand Anything](../skills/understand-anything/SKILL.md) | Answer codebase questions, explain modules, assess diff impact or onboard readers from an existing Understand-Anything graph. Check graph freshness and verify claims against source. | Identify candidate owners, callers and affected files before or after a GPUI change. |

For example, when changing keyboard focus in an existing GPUI app, use the graph if present to locate the view and callers, then use GPUI to check action binding and focus APIs against the pinned version. Hand off file paths, symbols, and any stale-graph findings. With no graph, locate the view and callers from source and continue the GPUI workflow. For a general codebase explanation, use Understand Anything on its own or [how-it-works](../skills/how-it-works/SKILL.md) for a source-first explanation.

From a checkout, select either name independently or use both:

```sh
npm run skills:install -- --skill gpui understand-anything --agent codex
```

## Example: the website skills

Seven skills cover a website from brand tokens to audit. Each one installs by itself, and three of them bring one required skill along. Nothing else is installed unless you name it.

| Skill | Installs with it | Use it for |
| --- | --- | --- |
| [web-design-system-and-brand-tokens](../skills/web-design-system-and-brand-tokens/SKILL.md) | nothing | `BRAND.md`, `tokens.css` and a contrast check, before pages are built |
| [website-build-and-polish](../skills/website-build-and-polish/SKILL.md) | `web-design-system-and-brand-tokens` | Homepage and launch page copy and layout |
| [inclusive-forms-and-ui-patterns](../skills/inclusive-forms-and-ui-patterns/SKILL.md) | `web-design-system-and-brand-tokens` | Forms, wizards, components, dashboards and consent flows |
| [web-performance-and-media-craft](../skills/web-performance-and-media-craft/SKILL.md) | nothing | Images, fonts, JavaScript budgets and Core Web Vitals work |
| [web-aeo-and-agent-readiness](../skills/web-aeo-and-agent-readiness/SKILL.md) | `a2ui-catalog-builder` | `llms.txt`, structured data and answer-engine readiness |
| [premium-web-craft-polish](../skills/premium-web-craft-polish/SKILL.md) | nothing | Visual polish of a site that is already built |
| [website-audit-master](../skills/website-audit-master/SKILL.md) | nothing | A scored audit with a prioritized fix plan |

The usual order is tokens, then build or forms, then performance, answer-engine readiness and polish, then the audit. What passes between them is the project's own files: `BRAND.md`, `tokens.css`, the pages and the audit report. All seven use the token names the tokens skill defines, so CSS from one works with the others.

A skill hands work to another only when that other skill is installed. The audit skill, for example, lists a specialist skill for each kind of fix, and its report still carries complete patches when none of them is present.

```sh
# The build skill and the tokens skill it requires, and nothing else
npm run skills:install -- --skill website-build-and-polish --agent codex

# The whole set
npm run skills:install -- --skill website-build-and-polish inclusive-forms-and-ui-patterns web-performance-and-media-craft web-aeo-and-agent-readiness premium-web-craft-polish website-audit-master --agent codex
```

None of the seven is in a recorded contradiction. Where one overlaps an older skill, its text says which rule holds: `inclusive-forms-and-ui-patterns` and `website-audit-master` meet the stricter fixed rules of `a11y-semantic-audit` when it is installed, and `premium-web-craft-polish` follows the `impeccable` playbooks when that skill is installed.

## Example: the Chief of Staff skills

Seven skills cover framing a problem, ramping up, writing design docs and writing to people. Two of them bring one required skill along, and the rest install alone.

| Skill | Installs with it | Use it for |
| --- | --- | --- |
| [dealing-with-ambiguity](../skills/dealing-with-ambiguity/SKILL.md) | nothing | Turning a vague request into a problem statement with measurable success |
| [rapid-onboarding](../skills/rapid-onboarding/SKILL.md) | nothing | Getting up to speed on a role, team, codebase or domain |
| [design-reviews](../skills/design-reviews/SKILL.md) | nothing | Architecture and product design review documents |
| [personas](../skills/personas/SKILL.md) | nothing | Evidence-based user personas and a reviewer panel for a design doc |
| [voice-profile](../skills/voice-profile/SKILL.md) | nothing | Capturing how the user writes and applying it to drafts |
| [email-templates](../skills/email-templates/SKILL.md) | `voice-profile` | High-stakes work emails |
| [status-updates](../skills/status-updates/SKILL.md) | `voice-profile` | Weekly, monthly and quarterly updates |

Some of them pair with older skills. Each pairing is optional and applies only when both are installed:

- `dealing-with-ambiguity` with [wayfinder](../skills/wayfinder/SKILL.md): Wayfinder's breadth survey runs as the question triage, and each kind of question goes to the matching ticket type. With [grill-with-docs](../skills/grill-with-docs/SKILL.md), the questions only the user can answer are asked through its interview.
- `rapid-onboarding` with [understand-anything](../skills/understand-anything/SKILL.md): the knowledge graph's layers, tour and key files are the source material for the facts, pointers and concept map.
- `design-reviews` with `personas`: user personas feed the product template, and reviewer personas pre-review the doc. [interrogate](../skills/interrogate/SKILL.md) reviews the design itself; `design-reviews` checks that the document is complete enough to review.

```sh
# The email skill and the voice skill it requires, and nothing else
npm run skills:install -- --skill email-templates --agent codex

# Problem framing with multi-session planning (Wayfinder brings grill-with-docs)
npm run skills:install -- --skill dealing-with-ambiguity wayfinder --agent codex
```

None of the seven is in a recorded contradiction. `dealing-with-ambiguity` asks the user only for answers that decide expensive or hard-to-reverse work, which [principle-never-block-on-the-human](../skills/principle-never-block-on-the-human/SKILL.md) already leaves with the human.

