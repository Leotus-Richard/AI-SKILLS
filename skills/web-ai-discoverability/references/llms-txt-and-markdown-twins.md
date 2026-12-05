# `/llms.txt`, Markdown Twins & Entity JSON-LD

This reference provides exact specifications and drop-in production code for the machine-readable
layer of a website: `/llms.txt`, `/llms-full.txt`, clean `.md` twin routes in Astro and Next.js,
crawler `robots.txt` rules, and verbatim-matched JSON-LD schemas.

---

## 1. Exact `/llms.txt` Specification

`/llms.txt` is a lightweight Markdown index at the root of your domain (`https://example.com/llms.txt`)
designed for LLM context windows, AI search crawlers, and coding agents.

### Required Structure (Strict Order)

1. **`# Brand Name`** — Single H1 on line 1. Exact canonical brand/product name.
2. **`> Concise positioning summary`** — Immediately following H1. 1–2 sentences matching your
   canonical 1-sentence value proposition plus core audience/category. Keep under 260 characters.
3. **Optional Context Block (0–2 short paragraphs or bullet list)** — Key facts an agent needs
   before choosing which links to fetch (pricing model, deployment model, primary stack, support
   regions). Do NOT use headings here.
4. **Curated `##` Sections** — Logical groups (`## Core Pages`, `## Product & Pricing`,
   `## Documentation & APIs`, `## Comparisons`). Each item uses:
   `- [Page Title](https://example.com/path.md): Factual 1-sentence description of what the page contains.`
5. **`## Optional`** — Secondary links (changelog, older blog posts, legal, brand assets) that
   agents with tight token budgets may safely skip.

### Production `/llms.txt` Example

```markdown
# Acme Cloud

> Acme Cloud is a cloud infrastructure and AI systems consultancy that helps mid-market B2B SaaS teams modernize Kubernetes, CI/CD, and production LLM pipelines in 4–8 week fixed-scope engagements.

Acme Cloud works with CTOs and VP Engineering leaders running AWS or GCP workloads (10–250 engineers). All pricing tiers, engagement deliverables, and architecture case studies are available in clean Markdown via `.md` twin URLs below.

## Core Pages

- [Home](https://acmecloud.example/index.md): Canonical overview of Acme Cloud services, target buyer profile, and 4-step engagement plan.
- [Services & Capabilities](https://acmecloud.example/services.md): Fixed-scope cloud modernization, Kubernetes reliability, FinOps cost reduction, and production AI platform engineering.
- [Pricing & Engagement Models](https://acmecloud.example/pricing.md): Transparent fixed-fee sprints, monthly advisory retainers, explicit scope limits, and "Best for / Not for" fit criteria.
- [Architecture Case Studies](https://acmecloud.example/case-studies.md): Measurable client outcomes with before/after latency, AWS spend reductions, and deployment schematics.

## Comparisons & Fit

- [Acme Cloud vs Big-4 Consultancies](https://acmecloud.example/compare/big-4.md): Side-by-side comparison of senior engineer staffing, delivery timelines, IP ownership, and total cost.
- [Acme Cloud vs Hiring an In-House Platform Team](https://acmecloud.example/compare/in-house.md): Cost, ramp time, and break-even analysis for teams under 100 engineers.

## Developer & Agent Interfaces

- [MCP Server & Readiness CLI](https://acmecloud.example/docs/mcp-and-cli.md): Installable MCP server and CLI commands for running cloud readiness diagnostics directly from Claude or Cursor.
- [Full Site Snapshot](https://acmecloud.example/llms-full.txt): Single-file concatenated Markdown of all core public pages for one-shot context ingestion.

## Optional

- [Security & Data Handling](https://acmecloud.example/security.md): SOC 2 practices, zero-credential-retention policy, and NDA defaults.
- [About & Leadership](https://acmecloud.example/about.md): Principal engineer biographies, credentials, and contact channels.
```

### `/llms-full.txt` Rules

- Concatenate ONLY core evergreen pages (Home, Product/Services, Pricing, Key Docs, Comparisons,
  FAQ). Keep total size reasonable (typically 15KB–120KB; avoid dumping 400 blog posts).
- Separate each document with a clear delimiter (`---`), source URL metadata (`Source: https://...`),
  and preserve clean Markdown headings (`#` / `##` / `###`) and Markdown tables.
- Strip navigation bars, cookie banners, footer boilerplate, inline SVGs, and tracking scripts.

---

## 2. Clean Markdown Twin Routes

Serving `.md` twins (e.g., `/pricing.md` alongside `/pricing`) or supporting `Accept: text/markdown`
content negotiation lets agents read exact commercial and technical specs at 5–10× lower token cost
than scraping hydrated HTML.

### Astro Pattern (Static or Hybrid)

Create a shared registry of clean page content or read from Astro Content Collections, then emit
`/llms.txt`, `/llms-full.txt`, and `/[slug].md` endpoints at build time.

```ts
// src/pages/llms.txt.ts
import type { APIRoute } from "astro";
import { getCollection } from "astro:content";

const SITE = "https://example.com";

export const GET: APIRoute = async () => {
  const docs = await getCollection("docs", ({ data }) => !data.draft);

  const docLines = docs
    .sort((a, b) => (a.data.order ?? 99) - (b.data.order ?? 99))
    .map(
      (entry) =>
        `- [${entry.data.title}](${SITE}/docs/${entry.slug}.md): ${entry.data.description}`
    )
    .join("\n");

  const body = `# Acme Platform

> Acme Platform is a B2B workflow telemetry engine that helps SaaS engineering teams trace, audit, and optimize production APIs with zero-sampling latency under 2ms.

## Core Pages

- [Product Overview](${SITE}/index.md): Core capabilities, supported SDKs, and architecture summary.
- [Pricing & Limits](${SITE}/pricing.md): All plan tiers, event quotas, retention windows, and enterprise SLAs.

## Documentation

${docLines}

## Optional

- [Full Documentation Snapshot](${SITE}/llms-full.txt): Concatenated Markdown of core pages and guides.
`;

  return new Response(body, {
    headers: {
      "Content-Type": "text/plain; charset=utf-8",
      "Cache-Control": "public, max-age=3600",
    },
  });
};
```

```ts
// src/pages/docs/[...slug].md.ts
import type { APIRoute, GetStaticPaths } from "astro";
import { getCollection } from "astro:content";

export const getStaticPaths: GetStaticPaths = async () => {
  const docs = await getCollection("docs", ({ data }) => !data.draft);
  return docs.map((entry) => ({
    params: { slug: entry.slug },
    props: { entry },
  }));
};

export const GET: APIRoute = ({ props }) => {
  const { entry } = props as { entry: any };
  const md = [
    `# ${entry.data.title}`,
    "",
    `> ${entry.data.description}`,
    "",
    `Source: https://example.com/docs/${entry.slug}`,
    "",
    entry.body.trim(),
    "",
  ].join("\n");

  return new Response(md, {
    headers: {
      "Content-Type": "text/markdown; charset=utf-8",
      "X-Robots-Tag": "noindex", // Prevent duplicate SEO indexing while staying readable to AI agents
    },
  });
};
```

### Next.js App Router Pattern (`.md` Route + `Accept: text/markdown` Negotiation)

```ts
// app/llms.txt/route.ts
import { NextResponse } from "next/server";
import { getPublicDocsManifest } from "@/lib/docs-manifest";

export const revalidate = 3600;

export async function GET() {
  const docs = await getPublicDocsManifest();
  const baseUrl = "https://example.com";

  const lines = [
    "# Acme Platform",
    "",
    "> Acme Platform is a B2B workflow telemetry engine that helps SaaS engineering teams trace, audit, and optimize production APIs with zero-sampling latency under 2ms.",
    "",
    "## Core Pages",
    `- [Product Overview](${baseUrl}/md/home): Core capabilities, supported languages, and deployment options.`,
    `- [Pricing & Quotas](${baseUrl}/md/pricing): Monthly/annual pricing, rate limits, retention, and fit criteria.`,
    "",
    "## Documentation",
    ...docs.map((d) => `- [${d.title}](${baseUrl}/md/docs/${d.slug}): ${d.description}`),
    "",
  ];

  return new NextResponse(lines.join("\n"), {
    headers: {
      "Content-Type": "text/plain; charset=utf-8",
      "Cache-Control": "public, s-maxage=3600, stale-while-revalidate=86400",
    },
  });
}
```

```ts
// middleware.ts — serve Markdown twin when an agent requests Accept: text/markdown or *.md
import { NextResponse } from "next/server";
import type { NextRequest } from "next/server";

const MARKDOWN_ELIGIBLE = /^\/(pricing|services|about|docs\/.+|compare\/.+)$/;

export function middleware(request: NextRequest) {
  const { pathname } = request.nextUrl;
  const accept = request.headers.get("accept") ?? "";

  if (pathname.endsWith(".md") && pathname !== "/llms.txt") {
    const cleanSlug = pathname.replace(/\.md$/, "");
    return NextResponse.rewrite(new URL(`/api/markdown${cleanSlug}`, request.url));
  }

  if (
    accept.includes("text/markdown") &&
    !accept.includes("text/html") &&
    MARKDOWN_ELIGIBLE.test(pathname)
  ) {
    return NextResponse.rewrite(new URL(`/api/markdown${pathname}`, request.url));
  }

  return NextResponse.next();
}
```

> **Canonical & Duplicate Indexing Rule:** When serving `.md` twins, return
> `Link: <https://example.com/pricing>; rel="canonical"` and `X-Robots-Tag: noindex` on the raw
> `.md` URL if you only want the HTML page ranked in classic Google SERPs while keeping the `.md`
> twin freely fetchable by AI agents via `/llms.txt`.

---

## 3. `robots.txt` Policy for AI Search vs. Training Crawlers

Distinguish **real-time search/retrieval crawlers** (which fetch your site to cite you in buyer
answers) from **offline model-training crawlers** (which you may allow or disallow per company
policy). Accidentally blocking retrieval bots with a blanket rule makes your site invisible to
live AI search.

```text
# robots.txt — Allow AI search & live citation bots; decide explicitly on training bots
User-agent: *
Allow: /

# Live AI Search / Citation Crawlers (KEEP ALLOWED for AEO)
User-agent: OAI-SearchBot
Allow: /

User-agent: ChatGPT-User
Allow: /

User-agent: Claude-SearchBot
Allow: /

User-agent: Claude-User
Allow: /

User-agent: PerplexityBot
Allow: /

User-agent: Perplexity-User
Allow: /

# Model Training Crawlers (Set Allow or Disallow per legal/IP policy)
User-agent: GPTBot
Allow: /

User-agent: ClaudeBot
Allow: /

User-agent: Google-Extended
Allow: /

Sitemap: https://example.com/sitemap-index.xml
```

---

## 4. Verbatim-Matched JSON-LD Templates

Structured data anchors your entity graph so search engines and LLM grounding pipelines resolve
who you are, what you sell, what it costs, and which external profiles belong to you.

**Golden Rule:** Every `description`, `price`, `featureList`, and `FAQPage` Q&A MUST match visible
page text verbatim. Never inject hidden marketing claims or stale prices.

### A. `Organization` + `WebSite` (Global Layout `<head>`)

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@graph": [
    {
      "@type": "Organization",
      "@id": "https://example.com/#organization",
      "name": "Acme Platform",
      "url": "https://example.com",
      "logo": "https://example.com/images/logo.png",
      "description": "Acme Platform is a B2B workflow telemetry engine that helps SaaS engineering teams trace, audit, and optimize production APIs with zero-sampling latency under 2ms.",
      "sameAs": [
        "https://github.com/acme-platform",
        "https://www.linkedin.com/company/acme-platform",
        "https://www.g2.com/products/acme-platform"
      ],
      "contactPoint": {
        "@type": "ContactPoint",
        "contactType": "sales",
        "email": "sales@example.com",
        "url": "https://example.com/contact"
      }
    },
    {
      "@type": "WebSite",
      "@id": "https://example.com/#website",
      "url": "https://example.com",
      "name": "Acme Platform",
      "publisher": { "@id": "https://example.com/#organization" }
    }
  ]
}
</script>
```

### B. `SoftwareApplication` + `Offer` (SaaS Product & Pricing Pages)

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "SoftwareApplication",
  "name": "Acme Platform",
  "applicationCategory": "DeveloperApplication",
  "operatingSystem": "Web, Linux, macOS",
  "url": "https://example.com/pricing",
  "description": "Zero-sampling API telemetry and audit trail platform for TypeScript, Go, and Python microservices.",
  "featureList": [
    "Sub-2ms zero-sampling request tracing",
    "SOC 2 Type II immutable audit logs",
    "Native OpenTelemetry OTLP ingestion",
    "MCP server for IDE and AI agent diagnostics"
  ],
  "offers": [
    {
      "@type": "Offer",
      "name": "Team",
      "price": "199",
      "priceCurrency": "USD",
      "priceSpecification": {
        "@type": "UnitPriceSpecification",
        "price": "199",
        "priceCurrency": "USD",
        "billingDuration": "P1M"
      },
      "description": "Up to 25M events/month, 30-day retention, 10 seats, Slack and PagerDuty alerts."
    },
    {
      "@type": "Offer",
      "name": "Scale",
      "price": "799",
      "priceCurrency": "USD",
      "priceSpecification": {
        "@type": "UnitPriceSpecification",
        "price": "799",
        "priceCurrency": "USD",
        "billingDuration": "P1M"
      },
      "description": "Up to 150M events/month, 1-year retention, SAML SSO, dedicated VPC peering, 99.95% SLA."
    }
  ],
  "publisher": { "@id": "https://example.com/#organization" }
}
</script>
```

### C. `Service` + `Offer` (Consultancies & Agencies)

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Kubernetes & CI/CD Modernization Sprint",
  "serviceType": "Cloud Infrastructure Consulting",
  "provider": { "@id": "https://example.com/#organization" },
  "areaServed": ["US", "CA", "EU", "UK"],
  "audience": {
    "@type": "BusinessAudience",
    "audienceType": "B2B SaaS engineering teams with 10 to 250 engineers on AWS or GCP"
  },
  "description": "6-week fixed-scope modernization sprint covering Terraform IaC, EKS/GKE hardening, zero-downtime deployment pipelines, and FinOps cost reduction.",
  "offers": {
    "@type": "Offer",
    "price": "32000",
    "priceCurrency": "USD",
    "description": "Fixed-fee 6-week engagement including full IaC handoff and team runbooks."
  }
}
</script>
```

### D. `FAQPage` (Pricing, Services & Comparison Objection Blocks)

```html
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Does Acme Platform support self-hosted VPC deployment?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Yes. The Scale and Enterprise plans support bring-your-own-cloud (BYOC) deployment inside your AWS or GCP VPC via Terraform modules, with zero customer payload data leaving your account."
      }
    },
    {
      "@type": "Question",
      "name": "What happens if we exceed our monthly event quota?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "We never drop telemetry or lock your account. Overages are billed at $6 per additional 1M events, and you can set hard Slack alerts at 80% and 100% of quota."
      }
    }
  ]
}
</script>
```

---

## 5. Verification Checklist

1. Run `python3 scripts/generate_llms_txt.py --validate ./public/llms.txt` and confirm zero errors.
2. Fetch `curl -s https://yourdomain.com/llms.txt` and verify `200 OK` + `text/plain` or `text/markdown` content type (no HTML redirect or Cloudflare challenge page).
3. Fetch at least 3 linked `.md` twins and verify zero navigation chrome, clean tables, and exact parity with the visible HTML page.
4. Validate JSON-LD syntax with `python3 -m json.tool` (or Schema Markup Validator) and confirm zero stale prices or unrendered claims.
