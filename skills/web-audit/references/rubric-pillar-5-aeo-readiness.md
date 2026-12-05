# Rubric Reference — Pillar 5: AI-Era Discoverability (AEO) & Machine Readability (Points 17–20)

Use this reference when scoring **Points 17–20** in Full-Stack Production Audit Mode. Modern websites serve **two first-class audiences**: human buyers and AI agents (ChatGPT, Claude, Perplexity, Gemini, and coding agents). Pillar 5 diagnoses whether AI systems can accurately retrieve, verify, compare, and recommend the business.

---

## Pillar 5 — AI-Era Discoverability / AEO & Machine Readability (Points 17–20)

### Point 17: Machine-Readable Twin Assets (`llms.txt` & Clean Markdown Routes)

*(Grounded in Vercel COO's Agent-Led Growth playbook & Astro `llms.txt` patterns)*

**What It Evaluates:** Whether AI crawlers and agents can ingest the site's core positioning, offers, pricing, and documentation cleanly without wading through marketing DOM noise or failing on client-side JS shells.

- **Pass:**
  - **`/llms.txt` Present & Curated:** Valid Markdown index at `/llms.txt` (or `public/llms.txt` in source repos — checked by `scripts/audit_html.py`) containing:
    - `# <Brand Name>` + crisp 1-sentence positioning blockquote (`> ...`)
    - Curated `##` sections linking to canonical core pages (Services/Product, Pricing, Case Studies, Docs, Comparisons, FAQ, Contact/Intake) with concise 1-line factual descriptions.
  - **Clean Markdown Twins or SSR HTML:** Core pages either expose clean `.md` twin routes / `/llms-full.txt` OR render full semantic server-side HTML (e.g., Astro/SSR/SSG) where all core copy is present in the raw HTTP response without executing client-side JavaScript.
  - **Intentional AI Crawler Policy:** `robots.txt` does not accidentally block AI search/retrieval bots (`OAI-SearchBot`, `Claude-SearchBot`, `PerplexityBot`) while claiming to want AI search visibility.
- **Needs Work:**
  - Pages render clean SSR HTML, but `/llms.txt` is missing, stale/stubbed, or lists raw URLs with zero descriptive context.
- **Fail (P1):**
  - Client-rendered empty SPA `<div id="root"></div>` shell with zero SSR/prerendered content AND no `/llms.txt` or Markdown twins — rendering the site invisible to lightweight fetchers and AI retrieval pipelines.
  - `robots.txt` inadvertently blocks search/retrieval bots across core marketing/docs routes.

**Drop-In `/llms.txt` Starter Structure:**
```markdown
# Brand Name

> One-sentence unambiguous positioning: what you offer, who it is for, and the measurable outcome.

## Core Pages
- [Services & Capabilities](https://example.com/services): Fixed-scope offerings, deliverables, and ideal client fit.
- [Pricing & Engagement Models](https://example.com/pricing): Transparent tiers, timelines, and included deliverables.
- [Case Studies](https://example.com/work): Quantified client outcomes and architecture walkthroughs.
- [Comparisons](https://example.com/compare): Objective fit comparisons against common alternatives.

## Technical & Policies
- [Documentation / API](https://example.com/docs): Integration specs, CLI, and MCP endpoints.
- [Privacy & Security](https://example.com/privacy): Data handling, compliance posture, and retention policy.
```

---

### Point 18: Unambiguous Pricing, Capabilities & Comparison Semantics

*(Grounded in "How to Rank in ChatGPT: Data From 5,983 B2B Software Products" & Vercel COO AEO guidance)*

**What It Evaluates:** Whether an AI model extracting facts from the site can answer *"What does it cost?"*, *"Does it support X?"*, *"Who is it best for?"*, and *"How does it compare to Y?"* without hallucinating or falling back to legacy competitors.

- **Pass:**
  - **Standardized 3-Tier Value Proposition:** Brand positioning is stated consistently across homepage, `/llms.txt`, meta descriptions, and off-site profiles with zero drift (1-sentence pitch, 1-paragraph summary, full capability breakdown).
  - **Semantic HTML Tables for Pricing & Specs:** Pricing tiers, unit limits, SLAs, supported integrations, and feature matrices use plain semantic `<table>` / `<thead>` / `<tbody>` / `<th scope>` markup with explicit numbers and text (`"Included"`, `"Up to 50k rows"`, `"Not supported"`) — never checkmarks rendered solely as unlabelled CSS background icons, never trapped inside PNG screenshots, and never hidden inside unmounted JS tabs.
  - **Explicit "Best For / Not For" Qualifiers:** Pages clearly state buyer fit, category, constraints, and prerequisites so LLMs match the right buyer queries accurately.
  - **Capability & Head-to-Head Comparison Coverage:** Dedicated use-case/capability pages and honest competitor/alternative comparison pages exist for high-intent evaluation queries (preventing models from defaulting to legacy incumbents when the product expands capabilities).
- **Needs Work:**
  - Capabilities are written in prose, but pricing is completely hidden behind `"Contact Sales"` with zero starting range/model, or specs rely on unlabeled SVG icons inside `<div>` grids.
  - No comparison or explicit use-case pages exist despite competing in a crowded category.
- **Fail (P1):**
  - Core pricing, feature matrices, or architecture specs are embedded as raster images/PDFs or obscured behind vague marketing buzzwords (*"Flexible enterprise solutions tailored to your journey"*), leaving AI models unable to cite concrete facts or capabilities.
  - Conflicting claims between homepage, pricing page, and docs (causing AI answers to hedge or cite outdated capabilities).

---

### Point 19: Structured Data & Entity Clarity

**What It Evaluates:** Machine-verifiable entity graphs (JSON-LD) and canonical metadata that anchor the brand's identity across search engines and AI knowledge graphs.

- **Pass:**
  - **Clean, Accurate JSON-LD:** Includes valid `<script type="application/ld+json">` for applicable entities:
    - Sitewide `Organization` (or `Person` for solo practices) with `name`, `url`, `logo`, `description`, and `sameAs` links to authoritative profiles (GitHub, LinkedIn, Crunchbase, G2, X, docs).
    - Page-specific `Service`, `Product`, or `SoftwareApplication` with `offers` (`Offer` / `AggregateOffer` including currency & price range when public).
    - `FAQPage` on key objection/FAQ sections and `HowTo` where appropriate for client-side workflows.
  - **Strict Copy Parity:** Every claim, price, rating, and FAQ answer in JSON-LD matches the visible HTML on the page verbatim (no hidden keyword-stuffed schema spam).
  - **Canonical & Meta Hygiene:** Unique `<title>`, factual `<meta name="description">`, `<link rel="canonical">`, and complete OpenGraph (`og:title`, `og:description`, `og:image`) metadata on every indexable route.
- **Needs Work:**
  - Basic `<title>` and OG tags exist, but JSON-LD is missing or limited to an auto-generated stub without `sameAs`, `Service`/`Product`, or `Offer` entities.
- **Fail (P1):**
  - Malformed/unparseable JSON-LD, conflicting duplicate canonical URLs, identical default `<title>` across multiple pages, or schema asserting ratings/prices absent from visible page content.

**Drop-In JSON-LD `Organization` + `Service` Pattern:**
```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Acme Cloud Advisory",
  "url": "https://example.com",
  "logo": "https://example.com/logo.svg",
  "description": "Fixed-scope AWS FinOps audits and Terraform guardrails for Series A-C SaaS teams.",
  "sameAs": [
    "https://github.com/acme-cloud",
    "https://www.linkedin.com/company/acme-cloud"
  ]
}
</script>
```

---

### Point 20: Agent Actionability & Off-Site AI Surfaces

*(Grounded in "OpenAI Just Turned ChatGPT Into a Marketing Platform", Vercel COO MCP/CLI guidance, and B2B AI Citation studies)*

**What It Evaluates:** Whether AI agents can *act* with the product/service where appropriate, whether off-site brand surfaces feed AI retrieval accurately, and whether the team has a closed-loop AEO prompt evaluation discipline.

- **Pass:**
  - **Agent Actionability (SaaS / DevTools / API Products):** Public APIs, CLIs, OpenAPI specs, or MCP server installation docs are cleanly linked from `/llms.txt` and `/docs` so coding agents (Claude Code, Cursor, Codex) can discover, configure, and invoke capabilities directly. *(For pure service/consulting sites, clear machine-readable booking/intake URLs and scope specs satisfy this requirement.)*
  - **Off-Site & Platform Surface Readiness:** Consistent third-party authority presence (G2/Capterra/GitHub/directory/press citations matching the canonical 3-tier value prop) and readiness for **OpenAI Business Hub** (verified business profile, structured catalog/service feed, policies, Business Agent instructions).
  - **4-Scenario AEO Prompt-Eval Readiness:** Clear diagnostic coverage across the 4 high-intent AI buyer scenarios:
    1. *Top-of-Funnel Discovery* ("Best [category] for [target buyer]...")
    2. *Capability & Technical Scenario Match* ("Which tool/firm handles [specific technical requirement]?")
    3. *Head-to-Head Competitor Comparison* ("[Brand] vs [Incumbent] for [use case]")
    4. *Pricing & Tier Fit* ("How much does [Brand] cost for [team size/tier]?")
  - **Dark Attribution Awareness:** Recognizes that ~55%+ of buyers research in AI chat before arriving via direct/branded search, and includes self-reported attribution (e.g., optional `"How did you hear about us?"` on intake) rather than relying purely on referrer headers.
- **Needs Work:**
  - Solid on-site copy and `/llms.txt`, but no documented MCP/API quickstart (for a dev/SaaS product), thin/inconsistent off-site category profiles, or zero structured AEO prompt-eval tracking.
- **Fail (P2 — P1 for B2B SaaS / DevTools relying on organic/AI discovery):**
  - Product has an API/CLI/MCP or key new capability that AI models consistently miss or misattribute because documentation is gated behind login walls, off-site listings describe an obsolete positioning, and zero comparison/capability pages exist to correct the model's retrieval corpus.

**Quick AEO Audit Checklist to Include in P1/P2 Recommendations:**
1. Publish `/llms.txt` + ensure raw HTML/Markdown renders without client JS.
2. Convert pricing/capabilities into semantic `<table>` markup with explicit limits and `"Best for / Not for"` lines.
3. Add `Organization` + `Service`/`SoftwareApplication` + `FAQPage` JSON-LD matching visible copy verbatim.
4. Run the 4-scenario AEO prompt battery across ChatGPT, Claude, and Perplexity, log **Mention Rate**, **Hyperlinked Citation Rate**, **Positioning Accuracy**, and **Competitor Displacement**, and patch every misunderstood capability directly into the relevant landing page and `/llms.txt`.
