# Perplexity skills integration plan

Start with account profiles and market mapping. Both can work from public sources or supplied documents. An account profile answers questions about one organization, while a market map compares organizations across a defined market. Their different outputs make the first batch a practical test of skill routing and evidence quality.

## Intake

This plan covers 12 of the 19 ZIPs in the supplied `Perplexity-Skills` folder after excluding seven app-specific skills. Each in-scope archive has a root `SKILL.md`, and ten include a Perplexity input form. The in-scope archives have unspecified licensing. The comparison uses the 83 skills registered at `8b9b5cf`.

Use the archives to identify candidate workflows. Start with original guidance grounded in repository practices and primary sources. For any archive material proposed for reuse, record the archive SHA-256, publisher, and source revision or download evidence. Verify and document the terms for the text, forms, references, and examples before packaging them. [Repository provenance rules](PROVENANCE.md#contribution-and-redistribution-rules)

## Decisions by archive

Names in the first column are the ZIP basenames. New names and delivery order are proposals.

| Archive | Destination and boundary |
| --- | --- |
| `account-profiles` | **First batch.** Build a provider-neutral account briefing with dated public sources and an optional internal relationship summary. Keep [workplace-evidence](../skills/workplace-evidence/SKILL.md) as a possible companion. |
| `account-outreach` | **New candidate.** Draft a multichannel sequence based on verified account facts. Reuse the supplied voice profile when available. Evaluate cold-outreach routing against [email-templates](../skills/email-templates/SKILL.md). |
| `customer-demo` | **New candidate.** Turn company and product evidence into a demo agenda, script, and objections. Present impact figures as sourced results or explicit estimates. Accept an account brief as input. |
| `brand-inspiration` | **Extend** [web-visual-polish](../skills/web-visual-polish/SKILL.md) with a competitor reference-board workflow if it adds value. Keep visual observations, source links, and original design directions distinct. |
| `brand-reputation` | **New candidate.** Audit reputation across reviews, news, and social sources. Report the sample and time window, and tie sentiment claims to observed evidence. |
| `competitive-intelligence` | **New candidate.** Produce a dated baseline and a repeatable change report first. Add scheduled monitoring where the user requests it and the host can retain state and deliver the report. |
| `content-creation` | **New candidate.** Cover external marketing drafts across blog, social, and newsletter. Route page-building to [web-marketing-pages](../skills/web-marketing-pages/SKILL.md) and internal writing to the relevant existing skill. Treat house metrics and performance claims as organization-specific evidence. |
| `event-prep` | **New candidate.** Start with an event brief, RSVP page specification, and invitation drafts. Verify event, site, and RSVP capabilities before adding calendar writes or publishing. |
| `keyword-generator` | **New candidate.** Produce paid-search keyword and ad-group ideas. Use available keyword data to report volume and bids. Label estimates and identify unavailable metrics. |
| `market-map` | **First batch.** Produce a sourced company table with a clear inclusion rule, date, and coverage limits. Start with a Markdown or spreadsheet artifact. |
| `store-performance-review` | **New candidate.** Reconcile store orders, refunds, costs, and ad spend. Validate margin and acquisition metrics with known totals, and explain which metrics depend on missing inputs. |
| `website-audit` | **Extend** [web-audit](../skills/web-audit/SKILL.md) only where competitor or distribution analysis adds a distinct result. Reuse existing accessibility, performance, and [AI discoverability](../skills/web-ai-discoverability/SKILL.md) coverage. |

## Implementation order

1. **Account profiles and market maps.** Add two independently installable skills in the existing `workflow` category. Define the minimum inputs and the expected output for each. Verify ambiguous organization names, missing internal context, conflicting evidence, duplicate companies, and unclear segment boundaries. Express inputs in the skill guidance so they work across hosts. Keep a licensed Perplexity form only if preserving that interface is in scope and its behavior can be checked.
2. **Related research and drafts.** Use completed account profiles as an optional input for outreach and demos. Then evaluate brand reputation, competitive intelligence baselines, marketing content, keyword research, event preparation, and store reviews against the distinct outcomes in the table. Prioritize candidates with representative source material and realistic eval cases.
3. **Existing web skills.** Try competitor inspiration and marketing audit prompts against `web-visual-polish` and `web-audit`. Extend each existing skill where the comparison identifies a missing deliverable, and check that its current trigger and outputs still work.
4. **Optional publishing and scheduling.** Consider event publishing and scheduled competitor monitoring after their draft or one-time workflows work. Test retry and partial completion behavior against mocks or a sandbox.

## Files and verification

- Add accepted work under `skills/<name>/` with `SKILL.md`, `SOURCE.md`, applicable licensing files, and references that resolve inside the package. Follow [CONTRIBUTING](../CONTRIBUTING.md#add-or-update-a-skill), including the shared `Left to a person` section. Give new skills a `1.0.0` initial version and bump changed skills under [versioning](VERSIONING.md).
- Update `registry/skills.json` with provenance, license, and expected behavior. Use `requires` when the workflow must load a library skill and `related` when the handoff is optional. Match those declarations in the skill text. Regenerate the catalog and update [provenance](PROVENANCE.md) for adopted upstreams.
- Add outcome-based `evals/<name>/evals.json` cases per [skill evaluation](SKILL-EVALUATION.md). For the pilot, test claim attribution, entity disambiguation, omitted private context, consistency of market categories, and negative routing between single-account and market-wide requests. Run SkillSpector, Tier 1 quality and harness checks, Tier 2 overlap checks, and Tier 3 lift for adoption. Record only observed results and keep test data synthetic or confined to a permitted sandbox.
- Use Node.js 22.20.0 or newer and the locked dependencies. Run `npm ci`, `npm run catalog`, `npm run validate`, `npm run catalog:check`, `npm test`, and `npm run build`. Verify the installer selection with `--print`, the built ZIPs for root `SKILL.md`, expected references and notices, and the documented Perplexity upload limits. [Repository installation guide](INSTALLATION.md#perplexity-computer-upload) · [Perplexity file requirements](https://www.perplexity.ai/help-center/en/articles/13914413-how-to-use-computer-skills)

The first batch is ready for review when source terms are documented, single-account and market-wide requests route correctly in evals, both outputs trace key claims to fixture sources, and each skill builds into its own installable package.
