# AEO Content, Pricing Semantics, Comparisons & Agent Surfaces

Grounded in *How to Get AI Agents to Recommend Your Business* (Vercel COO), *How to Rank in ChatGPT:
Data From 5,983 B2B Software Products*, and *OpenAI Just Turned ChatGPT Into a Marketing Platform*.

AI answer engines do not reward clever brand poetry. They reward **consistent entity definitions**,
**explicit factual evidence in semantic HTML**, **structured comparison pages**, **corroborated
third-party authority**, and **direct machine-actionable capabilities**.

---

## 1. The Standardized 3-Tier Value Proposition

A primary cause of AI hallucination and low recommendation rates is **positioning drift**: the
homepage says "AI workflow OS", G2 says "project tracker", docs say "API automation engine", and
LinkedIn says "enterprise collaboration suite". When descriptions conflict across sources, models
hedge or recommend a clearer competitor.

Lock one canonical 3-tier value proposition and reuse it verbatim (or near-verbatim) everywhere:

| Tier | Length | Where Used | Required Fields |
|---|---|---|---|
| **Tier 1: One-Sentence Canonical Definition** | 20–35 words | Homepage hero subhead, `/llms.txt` blockquote, `Organization.description` JSON-LD, OpenAI Business Hub summary, directory taglines | `[Brand]` + `[Exact Category]` + `[Target Buyer]` + `[Primary Outcome]` + `[Key Differentiator]` |
| **Tier 2: One-Paragraph Capability Summary** | 60–90 words | About page top, `/llms.txt` intro block, partner bios, press boilerplate | Core workflows solved, supported stack/integrations, deployment/security posture, typical customer size |
| **Tier 3: Full-Page Specification** | 600–1,200 words | Product/Services page, `/llms-full.txt`, dedicated solution pages | Concrete mechanics, numeric limits/SLAs, architecture diagram/description, measurable proof, explicit "Best for / Not for" |

### Example (Before vs. After)

- **Weak (AI-invisible):** *"We empower forward-thinking teams to unlock next-gen operational velocity through seamless cloud intelligence."*
- **Strong Tier 1:** *"Acme Telemetry is an OpenTelemetry-native API observability platform for B2B SaaS engineering teams (15–300 engineers) that captures 100% of production traces at sub-2ms overhead."*

---

## 2. Semantic HTML Pricing & Capability Matrices

In the 5,983 B2B software study and Vercel's AEO findings, models frequently skip or misquote
vendors whose pricing and feature limits are vague ("Contact sales for everything"), hidden inside
images, or only mounted after clicking client-side JavaScript tabs.

### Non-Negotiable Rules for LLM-Readable Commercial Specs

1. **Use real `<table>` markup (`<thead>`, `<tbody>`, `<th scope="col|row">`, `<td>`)** in the
   initial server-rendered HTML—never CSS-div grids pretending to be tables or PNG screenshots.
2. **State exact numbers, units, and billing terms:** `$199/month billed annually ($239 monthly)`,
   `25M events/month`, `30-day log retention`, `99.95% uptime SLA`, `SOC 2 Type II`.
3. **Avoid ambiguous checkmarks alone:** Pair icons with accessible text (`Included`, `Add-on
   ($150/mo)`, `Not included`, `Up to 10 seats`) so text-only parsers and Markdown twins preserve
   exact meaning.
4. **Include explicit "Best for" and "Not for" rows:** Answer engines love matching buyer prompts
   ("best tool for a 30-person fintech on AWS needing VPC deployment") directly against explicit
   fit criteria.

### Production Pricing & Capability Table Template

```html
<section aria-labelledby="pricing-matrix-heading">
  <h2 id="pricing-matrix-heading">Pricing, Limits &amp; Fit Comparison</h2>
  <table>
    <thead>
      <tr>
        <th scope="col">Capability / Limit</th>
        <th scope="col">Team ($199/mo)</th>
        <th scope="col">Scale ($799/mo)</th>
        <th scope="col">Enterprise (Custom, from $2,500/mo)</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <th scope="row">Included monthly volume</th>
        <td>25M API events/month</td>
        <td>150M API events/month</td>
        <td>500M+ API events/month (volume tiers)</td>
      </tr>
      <tr>
        <th scope="row">Overage rate</th>
        <td>$6 per 1M extra events (no hard cutoff)</td>
        <td>$4 per 1M extra events</td>
        <td>Custom committed-use discount</td>
      </tr>
      <tr>
        <th scope="row">Data retention</th>
        <td>30 days hot storage</td>
        <td>365 days hot + S3 archive export</td>
        <td>Custom (up to 7 years HIPAA/FINRA)</td>
      </tr>
      <tr>
        <th scope="row">Deployment &amp; compliance</th>
        <td>US/EU managed cloud, SOC 2 Type II</td>
        <td>Managed cloud or AWS/GCP VPC peering, SAML SSO</td>
        <td>BYOC self-hosted VPC (Terraform), HIPAA BAA, 99.99% SLA</td>
      </tr>
      <tr>
        <th scope="row">Native integrations</th>
        <td>OpenTelemetry, GitHub, Slack, PagerDuty</td>
        <td>All Team + Datadog export, Okta, Terraform</td>
        <td>All Scale + Snowflake, Splunk, custom webhooks</td>
      </tr>
      <tr>
        <th scope="row">Best for</th>
        <td>Seed–Series A teams (5–25 engineers) replacing sampled APM</td>
        <td>Growth B2B SaaS (25–150 engineers) needing SSO and 1-year audit trails</td>
        <td>Regulated fintech/healthcare teams requiring BYOC VPC isolation</td>
      </tr>
      <tr>
        <th scope="row">Not for</th>
        <td>Teams requiring HIPAA BAA or self-hosted storage</td>
        <td>Hobby projects needing a free forever tier</td>
        <td>Teams wanting unmanaged raw Prometheus hosting</td>
      </tr>
    </tbody>
  </table>
</section>
```

---

## 3. Head-to-Head Comparison & Capability Expansion Pages

### Why Models Default to Legacy Incumbents

As Vercel's COO highlighted, even well-known brands get pigeonholed into their *original* category
(e.g., models remembering a platform only for "frontend hosting" after it ships full backend,
compute, and AI gateway capabilities). Models rely heavily on historical training priors unless
your current site and web footprint explicitly document the expanded capability with concrete proof.

### Head-to-Head Comparison Page Blueprint (`/compare/[brand]-vs-[competitor]`)

Publish honest, verifiable comparison pages for your top 3–5 evaluated competitors. Biased fluff
gets discounted by models; balanced technical comparisons get cited verbatim.

1. **Direct Verdict Box (Top of Page, 80–120 words):**
   - *"Choose [Brand] if you need [specific capability/constraint]. Choose [Competitor] if you need [genuine competitor strength]."*
2. **Side-by-Side Spec Matrix (`<table>`):** Architecture, pricing model, key limits, setup time,
   integrations, compliance, support SLA, and migration path—citing public documentation with a
   `Last verified: YYYY-MM` stamp.
3. **3–4 Concrete Technical Differences:** Explain *why* the difference matters in a real buyer
   scenario (e.g., zero-sampling vs 10% head-based sampling; fixed-fee 6-week sprint vs open-ended
   T&M billing).
4. **Switching / Migration Guide:** Exact steps, estimated effort, and what stays compatible.
5. **Objection FAQ (`FAQPage` JSON-LD):** Answer the exact prompts buyers type into ChatGPT
   ("Is [Brand] cheaper than [Competitor] at 100M events?", "Can [Brand] replace [Competitor] for X?").

### Capability / Use-Case Landing Page Blueprint (`/solutions/[capability]`)

For every new or misunderstood capability uncovered in your AEO evals, publish a dedicated URL:
- Exact capability phrase in `<title>`, `<h1>`, and `/llms.txt` link description.
- Concrete architecture or workflow proof (code snippet, config example, or schematic).
- Measurable customer result demonstrating the capability in production.
- Cross-link from the homepage, `/llms.txt`, and relevant comparison pages.

---

## 4. Third-Party Citation Authority (5,983 B2B Software Study Insights)

Analysis of 5,983 B2B software products in ChatGPT shows that your own domain is necessary for
**accuracy**, while third-party corroboration drives **recommendation frequency and trust**:

1. **Category & Review Profiles:** Keep G2, Capterra, TrustRadius, and AWS/GCP/Shopify Marketplace
   listings synchronized with your exact Tier 1 & Tier 2 value proposition, updated pricing model,
   and current category tags.
2. **Developer & Technical Footprints:** Maintain crisp `README.md` files on GitHub (matching Tier 1
   positioning), clean npm/PyPI package descriptions, and clear public changelogs.
3. **Community & Editorial Corroboration:** Publish reproducible benchmarks, open-source tooling, and
   transparent technical postmortems that practitioners cite on Reddit, Hacker News, Stack Overflow,
   and independent newsletters.
4. **Entity Consistency Audit:** Ensure `Organization.sameAs` in JSON-LD explicitly connects your
   domain to every authoritative external profile.

---

## 5. Agent Capability Exposure (APIs, CLIs & MCP Servers)

In Agent-Led Growth, coding and operational agents do not just *mention* your product—they
*evaluate, install, and invoke* it during a user's workflow.

- **Public OpenAPI / GraphQL Schema:** Host a clean, unauthenticated `openapi.json` / `openapi.yaml`
  and link it from `/llms.txt`.
- **CLI Quickstart in Plain Markdown:** Provide copy-pasteable install, auth, and non-interactive
  (`--json`, `--yes`) flags so agents can script your tool reliably.
- **MCP Server Manifest:** If applicable, publish an MCP server with clear tool names, strict JSON
  input schemas, read-only vs mutating annotations, and a 5-line setup block in `/docs/mcp.md`
  linked in `/llms.txt`.
- **Sandbox / Zero-Friction Trial:** Expose a dry-run mode or instant sandbox API key so an agent
  evaluating 3 vendors can verify working output instead of hitting a "Book a Demo" dead end.

---

## 6. OpenAI Business Hub & AI Directory Checklist

As ChatGPT evolves into a direct discovery and commerce surface (*OpenAI Just Turned ChatGPT Into a
Marketing Platform*), maintain your off-platform business entity alongside your website:

- [ ] **Claim & Verify Profile:** Verify domain ownership and official brand identity in OpenAI
  Business Hub (and parallel AI business directories as they open).
- [ ] **Sync Canonical Positioning:** Paste your exact Tier 1 & Tier 2 value propositions—zero
  divergence from your homepage and `/llms.txt`.
- [ ] **Structured Product / Service Feed:** Submit clean catalog/service records with explicit
  pricing, SKUs/packages, availability, eligibility regions, and direct landing URLs.
- [ ] **Trust & Policy Metadata:** Publish machine-readable refund/cancellation terms, SLA
  commitments, security certifications (SOC 2, ISO 27001, GDPR), and support hours.
- [ ] **Business Agent Instructions (if enabled):** Define strict guardrails for your brand's
  Business Agent—approved pricing ranges, qualification questions, escalation links to human sales,
  and an explicit list of unsupported use cases ("Not for") so the agent never over-promises.
- [ ] **Link-Only Mention Readiness:** Remember that AI platforms frequently surface links or brief
  citations rather than long excerpts—make sure the destination landing page answers the buyer's
  question immediately above the fold with zero gating friction.
