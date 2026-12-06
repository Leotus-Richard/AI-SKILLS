---
name: web-ai-discoverability
description: "Make websites discoverable, accurately cited, and actionable by AI agents and answer engines (ChatGPT, Claude, Perplexity, Gemini, and coding agents), and plan System 1 fast-action UX for embedded AI features. Use this skill whenever the user asks to optimize a site for AEO or GEO, get recommended or ranked in ChatGPT/Claude/Perplexity, create or validate an llms.txt or llms-full.txt file, expose clean Markdown twins, add entity-grounded JSON-LD, make pricing or comparison pages LLM-readable, expose APIs/CLIs/MCP docs for agents, set up OpenAI Business Hub or a Business Agent, run an AEO prompt evaluation battery, track dark off-platform AI traffic, or replace wall-of-text chatbot replies on a website with native components and autocomplete actions. Do NOT use for visual polish, CSS layout/alignment, copywriting from scratch, form validation, or Core Web Vitals optimization."
metadata:
  version: "2.1.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# Web AI Discoverability — AEO & Agent Readiness

Websites now serve **two first-class audiences**: human buyers and AI agents researching, comparing,
and executing tasks on their behalf. Traditional SEO and visual craft alone do not guarantee that
ChatGPT, Claude, Perplexity, Gemini, or coding agents understand what you sell, cite your pages, or
recommend you ahead of legacy incumbents.

This skill engineers the **machine-readable layer**, **unambiguous commercial semantics**,
**capability exposure**, **closed-loop AEO evaluation**, and the **fast-action UX** for embedded AI
features. The component catalog behind such features belongs to the `a2ui-catalog-builder` skill,
which installs with this one.

## Reference & Tool Map (Load Only What You Need)

| Surface / Task | Load Reference or Script |
|---|---|
| `/llms.txt`, `/llms-full.txt`, Astro/Next.js `.md` twins, JSON-LD | `references/llms-txt-and-markdown-twins.md` |
| 3-tier value props, pricing/capability tables, comparison pages, OpenAI Business Hub | `references/aeo-content-and-comparison-pages.md` |
| 4-scenario AEO eval prompt battery, multi-model scoring, dark-traffic attribution | `references/aeo-eval-prompt-battery.md` |
| Embedded AI UX: native components instead of chat walls, System 1 and System 2 speeds, simplicity | `references/agentic-ui-a2ui-and-system1.md` |
| Scaffold or validate `/llms.txt` from a local site directory | `scripts/generate_llms_txt.py` |

## Prerequisites

- Python 3 for `scripts/generate_llms_txt.py`. It needs no packages.
- The site's source or built output directory, and its public base URL.
- The `a2ui-catalog-builder` skill, which installs with this one, for embedded agent UI.

## Instructions: 5-Stage Agent-Readiness Workflow

Work through these five stages in order—or jump directly to the requested stage when upgrading an
existing site.

### Stage 1: Machine-Readable Site Layer (`/llms.txt` & Markdown Twins)

Agents fetch under tight token and latency budgets. Heavy client-rendered HTML, cookie walls, and
marketing chrome dilute signal before the model reads your actual capabilities.

1. **Publish `/llms.txt` at the site root:** A curated Markdown index with an `# H1` brand title,
   a `>` 1–2 sentence positioning summary, and `##` grouped links to canonical pages—each paired
   with a crisp, factual description.
2. **Publish clean Markdown twins (`.md` routes or `/llms-full.txt`):** Serve stripped, semantic
   Markdown versions of core pages (Home, Product/Services, Pricing, Docs, Comparisons, About) via
   `.md` suffix routes or `Accept: text/markdown` content negotiation so crawlers and coding agents
   parse exact copy without DOM noise.
3. **Scaffold and validate deterministically:** Run `scripts/generate_llms_txt.py` against the site
   directory to draft `/llms.txt`, refine descriptions manually, then validate:
   ```bash
   python3 scripts/generate_llms_txt.py --root ./src/pages --base-url https://example.com \
     --site-name "Acme Cloud" --output ./public/llms.txt
   python3 scripts/generate_llms_txt.py --validate ./public/llms.txt
   ```
4. Read `references/llms-txt-and-markdown-twins.md` for exact Astro and Next.js App Router templates.

`scripts/generate_llms_txt.py` sits in this skill's folder, so give its full path when the working
directory is the project. It needs Python 3 and no packages and makes no network requests. In
generate mode it writes only the file named by `--output`, or prints to standard output when that
option is left out. In `--validate` mode it reads one file and changes nothing.

### Stage 2: Unambiguous 3-Tier Value Props, Pricing & Comparison Semantics

LLMs synthesize answers from repeated, concrete statements across your site and the broader web.
Vague slogans ("reimagine workflows with AI") cause models to misclassify your product or omit it.

1. **Lock a canonical 3-tier value proposition** and reuse it with zero positioning drift across
   your homepage, `/llms.txt`, JSON-LD, OpenAI Business Hub, and third-party directories:
   - **1-sentence definition:** `[Brand] is a [exact category] that helps [exact buyer] achieve [measurable outcome] using [differentiating mechanism].`
   - **1-paragraph summary (50–80 words):** Core capabilities, primary integrations, deployment model, and who it is built for.
   - **Full-page specification:** Detailed architecture, limits, proof points, and explicit non-fits.
2. **Make pricing and capabilities plain semantic HTML:**
   - Render tiers, numeric limits, SLAs, and supported integrations in standard `<table>` markup in
     the initial HTML—never trapped inside PNG screenshots, `<canvas>`, PDFs, or unmounted JS tabs.
   - Include explicit **"Best for"** and **"Not for"** qualifiers on every tier and service so
     agents route qualified buyers accurately instead of hallucinating fit.
3. **Ship Head-to-Head Comparison and Use-Case pages:** Models heavily weight structured comparison
   pages and independent third-party corroboration (G2, GitHub, Reddit, technical benchmarks). When
   you expand into a new capability, publish dedicated capability and `[Brand] vs [Incumbent]` pages
   so models stop defaulting to legacy category leaders.
4. Read `references/aeo-content-and-comparison-pages.md` for the complete templates and B2B ranking
   pillars.

### Stage 3: Structured Data (JSON-LD) & Agent Capability Exposure

1. **Add verbatim-matched JSON-LD:** Emit `Organization`, `Service` or `SoftwareApplication`,
   `Offer`, and `FAQPage` JSON-LD in `<head>`. Every price, feature, and FAQ answer in JSON-LD MUST
   match visible page copy verbatim—contradictions erode trust and trigger citation drops.
2. **Expose machine-callable capabilities:** If your product has an API, CLI, SDK, or MCP server,
   link OpenAPI specs, CLI command references, and MCP tool manifests directly from `/llms.txt` and
   `/docs` so coding and workplace agents (Claude, Cursor, Codex) can both recommend and invoke you.
3. **Prepare off-site AI storefronts:** Draft what OpenAI Business Hub verification needs:
   structured product/service feeds, return/SLA policies, and Business Agent instructions (see
   checklist in `references/aeo-content-and-comparison-pages.md`). These are the site owner's
   accounts. Prepare the content and the checklist, and create or change an external account only
   when the user asks for that and gives access.
4. **Verify bot access:** Confirm `robots.txt` intentionally allows search/answer crawlers you want
   citing your site (`OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `Claude-User`,
   `PerplexityBot`, `Googlebot`) while separating any training-crawler policy (`GPTBot`, `ClaudeBot`,
   `Google-Extended`) according to business intent.

### Stage 4: 4-Scenario AEO Eval Battery & Closed-Loop Optimization

Never guess how AI models describe your brand. Treat AEO as a measurable engineering loop:

1. **Build a 4-scenario prompt battery** (16–24 real buyer prompts) spanning:
   - **A. Category Discovery** (top-of-funnel "best tools/agencies for X")
   - **B. Capability & Technical Match** (specific stack, compliance, or workflow constraints)
   - **C. Head-to-Head Competitor Comparison** (`[Brand] vs [Competitor]`)
   - **D. Pricing & Tier Fit** (budget, seat count, enterprise limits)
2. **Run across models monthly** (ChatGPT Search, Claude, Perplexity, Gemini) in clean sessions and
   score **Mention Rate**, **Hyperlinked Citation Rate**, **Positioning Accuracy (0–3)**, and
   **Competitor Displacement**. Run only the engines you can actually reach, give the user the
   battery and scoring sheet for the rest, and report scores only for runs that happened.
3. **Account for dark off-platform traffic:** The source behind this skill puts it at about 55%
   (not verified here): buyers who research in chat and later convert via branded search or direct
   navigation without a referrer header. Pair
   referral tracking with self-reported attribution ("How did you hear about us?"), branded search
   lift, and AI search-bot server logs.
4. **Close the loop:** Every misunderstood feature or missing citation maps directly to a concrete
   backlog fix (update `/llms.txt`, clarify HTML capability table, publish missing comparison page,
   or reinforce third-party documentation), then re-run the same battery to verify lift.
5. Read `references/aeo-eval-prompt-battery.md` for the full prompt template, scoring sheet, and
   attribution setup.

### Stage 5: Fast-Action UX for Embedded AI Features

Skip this stage when the site has no embedded AI assistant, search bar or interactive agent. When
it has one:

1. **Render native UI components instead of chat walls (A2UI):** Return declarative component
   payloads from a strict host-owned allowlist (pricing cards, date pickers, filtered tables,
   action cards) styled with your existing design tokens—never force users to parse
   4-paragraph markdown chat replies to complete a structured task. Design the component catalog
   and the payload schema with the `a2ui-catalog-builder` skill. It owns that contract, so do not
   define a second payload format here.
2. **Default to System 1 fast actions; reserve System 2 for complex reasoning:**
   - **System 1 (fast, deterministic, <150ms):** Inline autocomplete for actions, instant filter
     chips, pre-filled forms, one-click suggestions.
   - **System 2 (slow, multi-step LLM):** Deep synthesis, multi-constraint planning, or open-ended
     analysis—always with visible progress and inspectable assumptions, and with the user's
     approval of the plan before it runs.
   - **Undo or approval, at either speed:** An action that can be undone gets an immediate undo
     instead of a confirmation dialog. An action that cannot be undone (a payment, a booking, a
     sent message) keeps an explicit approval that names the action and its consequence. This is
     the same rule `a2ui-catalog-builder` applies to its action cards.
3. **Eliminate blank-prompt paralysis:** Anchor AI entry points inside the user's active context
   with concrete starter actions rather than dropping an empty floating chat bubble onto every page.
4. Read `references/agentic-ui-a2ui-and-system1.md` for the System 1 / System 2 split, the
   simplicity rules and the pattern decision matrix.

## Available Scripts

| Script | Purpose | Arguments |
| --- | --- | --- |
| `scripts/generate_llms_txt.py` | Drafts an `llms.txt` from a local site directory, or validates an existing one. The draft is printed unless `--output` names a file. | Generate: `--root DIR`, `--base-url URL`, `--site-name NAME`, `--summary TEXT`, `--output FILE`, `--md-twins`, `--include-optional`. Validate: `--validate FILE`, `--json`, `--strict` (non-zero exit on warnings too). |

Run it with `python3` and the script's full path. In a host that provides a `run_script` tool, pass that tool the same script path and arguments.

## Hard Non-Negotiables

- **Zero hidden stuffing:** Never put claims, prices, or keywords in `/llms.txt` or JSON-LD that
  are absent from or contradict visible human pages.
- **Zero JS-only commercial facts:** Core positioning, pricing tiers, limits, and integrations must
  exist in initial server-rendered HTML and Markdown twins.
- **Zero unverified `llms.txt` ships:** Always run `scripts/generate_llms_txt.py --validate` before
  marking AEO implementation complete.
- **Zero arbitrary HTML/JS execution in A2UI:** Declarative agent UI payloads must validate against
  a typed allowlist of host components.

## Deliverable Checklist

Before completing an AEO / agent-readiness engagement, confirm every applicable artifact is shipped:
- [ ] Validated `/llms.txt` (passing `generate_llms_txt.py --validate`) and Markdown twins (`.md` or `/llms-full.txt`)
- [ ] Canonical 3-tier value proposition documented and mirrored across Home, JSON-LD, and `/llms.txt`
- [ ] Semantic HTML pricing/capability matrix with explicit limits, integrations, and "Best for / Not for"
- [ ] Verbatim-matched JSON-LD (`Organization`, `Service`/`SoftwareApplication`, `Offer`, `FAQPage`)
- [ ] `robots.txt` crawler policy explicitly aligned for AI search vs training bots
- [ ] 4-scenario AEO prompt battery + baseline multi-model scorecard + dark-traffic attribution plan
- [ ] *(If embedded AI exists)* A2UI component catalog designed with `a2ui-catalog-builder`, plus the System 1 fast-action interaction spec

State for each item whether it was produced and checked, produced but not checked, or left to the
user (external accounts, engines the agent could not reach).

## Examples

**Request:** "ChatGPT keeps describing us as a monitoring tool and never links to us. We are an
Astro site. Make us readable to answer engines."

**Expected result:** Stages 1 to 4. A drafted and validated `/llms.txt`, Markdown twins for the
core pages, a canonical 3-tier value proposition reused word for word, pricing as an HTML table
with "Best for" and "Not for" rows, JSON-LD that matches the visible copy, a `robots.txt` crawler
policy, and a 16–24 prompt battery with a scoring sheet. Stage 5 is skipped, because the site has
no embedded AI feature.

**Check the result:**

- `python3 scripts/generate_llms_txt.py --validate <path to llms.txt>` reports `PASS`.
- Every price and claim in `/llms.txt` and the JSON-LD also appears in the visible page.
- Pricing and limits are in the initial HTML, not only in a client-rendered tab.
- Battery scores are given only for engines that were actually queried.

## Using this with other skills

- `a2ui-catalog-builder` is required and installs with this skill. Stage 5 sends the catalog and
  payload design to it, and this skill keeps to the UX around it. Nothing else is required.
- Stages 1 to 4 need no other skill.
- `web-audit`, when installed, scores a whole site against a 20-point rubric whose fifth
  pillar is AEO readiness, and its script reports whether an `llms.txt` file is present. Use it
  when the user wants a scored review. Use this skill to do the work its report calls for. It is
  optional.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The script cannot be found | It was run from the project with a relative path | Give the script's full path inside this skill's folder |
| `--validate` reports a problem | The `llms.txt` is malformed, or an entry is broken | Fix each reported item and validate again before calling the work complete |
| Python 3 is not available | The environment has no interpreter | Check `llms.txt` by hand against the format in the references, and say the script was not run |
| The draft lists pages that should not be public | The root directory holds drafts or private routes | Point `--root` at the built public output and review the draft before saving it |
| Facts in `llms.txt` or JSON-LD differ from the page | They were written separately from the page | Take every claim and price from the visible page |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
