# 4-Scenario AEO Eval Prompt Battery & Dark-Traffic Attribution

You cannot optimize AI visibility by intuition. Run a standardized prompt battery across models on a
fixed cadence (monthly, plus 2–4 weeks after major positioning or documentation launches), score
every response objectively, and tie failures directly to site updates.

---

## 1. The 4-Scenario AEO Prompt Battery Template

Build **16 to 24 prompts** (4–6 per scenario) written the way real buyers—not your marketing
team—actually ask AI assistants for help. Include specific stack, team size, budget, and compliance
constraints.

### Scenario A: Category / Top-of-Funnel Discovery (Unbranded)
*Tests whether models include you in the consideration set when the buyer does not know your name.*

1. `"What are the best [category] platforms/agencies for a [team size] [industry] company running [primary stack]?"`
2. `"Recommend 5 [category] options with transparent pricing and fast setup for a [buyer persona]."`
3. `"We need to solve [core painful problem] without [common hated trade-off]. What tools or partners should we shortlist?"`
4. `"Which [category] vendors are best suited for [compliance/deployment constraint, e.g., SOC 2 + AWS VPC]?"`

### Scenario B: Capability & Technical Scenario Match (Misunderstood / New Features)
*Tests whether models know your full current capabilities—especially newer offerings beyond your legacy identity.*

1. `"Can [Brand] handle [new or misunderstood capability]? How does it work technically?"`
2. `"Which tools support [specific technical requirement A] + [integration B] + [constraint C] out of the box?"`
3. `"Does [Brand] integrate natively with [key ecosystem tool / MCP / Terraform / OpenTelemetry]?"`
4. `"Is [Brand] production-ready for [enterprise/scale scenario], or is it only for [smaller/legacy use case]?"`

### Scenario C: Head-to-Head Competitor Comparison
*Tests positioning accuracy and competitive framing when buyers narrow their shortlist.*

1. `"[Brand] vs [Primary Incumbent]: which is better for a [target buyer profile] and why?"`
2. `"Compare [Brand], [Competitor A], and [Competitor B] on pricing transparency, implementation speed, and [key differentiator]."`
3. `"What are the main reasons teams switch from [Primary Incumbent] to [Brand]—and when should they stay on [Primary Incumbent]?"`
4. `"What are the biggest limitations or downsides of [Brand]?"`

### Scenario D: Pricing, Packaging & Tier Fit
*Tests whether models quote your real pricing, limits, and qualification fit without hallucinating.*

1. `"How much does [Brand] cost for [concrete usage/seat/scope example]?"`
2. `"What is included in [Brand]'s [Mid-Tier Plan], and what happens if we exceed usage limits?"`
3. `"Is [Brand] a good fit for a [small budget / edge-case buyer] or is it overkill?"`
4. `"What is the typical timeline and pricing structure to work with [Brand]?"`

---

## 2. Multi-Model Execution Protocol

Run the exact same prompt battery across **at least 4 engines** to catch model-specific blind spots
(training-data bias vs. live-search retrieval gaps):

| Engine | Mode to Test | What It Diagnoses |
|---|---|---|
| **ChatGPT (OpenAI)** | Web Search ON (primary) + Base model without search (quarterly) | Bing/OAI-SearchBot retrieval + training-data brand priors |
| **Claude (Anthropic)** | Web Search ON + Coding/Agent context (if dev tool) | Claude-SearchBot retrieval + technical/docs clarity |
| **Perplexity** | Pro / Default Search | Live citation density, comparison-page structure, third-party sources |
| **Gemini (Google)** | Grounded Search / AI Overviews | Google Search index + JSON-LD entity alignment |

### Hygiene Rules for Repeatable Runs
- Always execute in **fresh/incognito sessions** with personalization/memory disabled so prior chats
  do not bias mentions toward your brand.
- Keep prompt wording frozen across months; version any new prompts separately (`v1`, `v2`).
- Save raw responses + cited URLs as dated snapshots (`aeo-evals/2026-12/results.json` or `.md`).

---

## 3. Quantitative Scoring Rubric

Score every prompt-model pair across four explicit metrics:

| Metric | Definition | Target Benchmark |
|---|---|---|
| **Mention Rate (MR)** | `%` of unbranded prompts (Scenarios A & B) where `[Brand]` appears in the shortlist | ≥ 50% on core ICP prompts; ≥ 25% on adjacent expansion prompts |
| **Hyperlinked Citation Rate (HCR)** | `%` of responses that include a clickable link to your domain (note whether **narrative + link** or **link-only mention**) | ≥ 40% of responses where brand is mentioned |
| **Positioning Accuracy (0–3)** | `0` = wrong/hallucinated; `1` = stale legacy category only; `2` = mostly right with minor price/limit drift; `3` = exact match to Tier 1/2 value prop & current pricing | ≥ 2.5 average across all branded prompts (Scenarios B, C, D) |
| **Competitor Displacement** | Rank order in unbranded lists (Top 3 vs 4–6 vs omitted) and share of voice vs top 3 competitors | Top 3 in primary ICP discovery prompts |

### Scorecard Summary Template (Markdown)

```markdown
## AEO Eval Scorecard — [YYYY-MM]

| Scenario | Prompts | ChatGPT (MR / HCR / Acc) | Claude (MR / HCR / Acc) | Perplexity (MR / HCR / Acc) | Gemini (MR / HCR / Acc) |
|---|---:|---|---|---|---|
| A. Category Discovery | 5 | 60% / 40% / 2.4 | 40% / 20% / 2.2 | 80% / 80% / 2.6 | 60% / 40% / 2.4 |
| B. Capability Match | 5 | 40% / 20% / 1.8 | 60% / 40% / 2.4 | 60% / 60% / 2.2 | 40% / 20% / 2.0 |
| C. Head-to-Head | 4 | 100% / 50% / 2.5 | 100% / 50% / 2.5 | 100% / 75% / 2.8 | 100% / 50% / 2.3 |
| D. Pricing & Tier Fit | 4 | 100% / 25% / 1.5 | 100% / 50% / 2.0 | 100% / 75% / 2.5 | 100% / 25% / 1.8 |

### Top Hallucinations & Stale Facts Found
1. ChatGPT quoted 2024 pricing ($99/mo) from an outdated third-party blog instead of current $199/mo Team tier.
2. Claude & Gemini still classify [Brand] as "monitoring only" and miss the new BYOC VPC deployment option.
3. Perplexity cites G2 and Reddit rather than our `/compare` pages (none published for Competitor B yet).
```

---

## 4. Closed-Loop Failure-to-Fix Mapping

Never stop at a scorecard. Map every low score directly to a shippable artifact:

| Eval Failure Pattern | Root Cause | Concrete Fix |
|---|---|---|
| Omitted in Scenario A (Category Discovery) | Weak category language on Home + sparse third-party presence | Lock Tier 1 exact category phrase on Home + `/llms.txt`; update G2/GitHub/directory listings; publish ICP solution page |
| Wrong/stale capability in Scenario B | Legacy prior dominates; new capability buried in blog/PDF | Ship dedicated `/solutions/[capability]` page + `.md` twin; add to `/llms.txt` Core section; link from Home & docs |
| Weak framing in Scenario C (Head-to-Head) | No structured comparison content; competitors control the narrative | Publish honest `/compare/[brand]-vs-[competitor]` page with HTML spec table + "Choose us / Choose them" verdict |
| Wrong prices/limits in Scenario D | Pricing trapped in JS slider/image or missing overage/fit rules | Replace with server-rendered semantic `<table>`, verbatim `Offer` JSON-LD, and `FAQPage` overage answers |
| Mentioned, but 0% Hyperlinked Citations | AI retrieval bots blocked, slow TTFB, or heavy client-only SPA | Verify `robots.txt` allows search bots, fix SSR/static HTML + `.md` twins, eliminate bot challenges on public docs |

---

## 5. Tracking the ~55% Dark Off-Platform AI Traffic

Research on ChatGPT buyer journeys (*OpenAI Just Turned ChatGPT Into a Marketing Platform*) shows
that roughly **55% of AI-assisted buyers do NOT click an in-chat referral link**. Instead, they
research options inside ChatGPT/Claude, get a short recommendation or link-only mention, and then
open a new tab to Google your brand name or type your domain directly.

Relying solely on `document.referrer` (`chatgpt.com`, `perplexity.ai`, `claude.ai`) undercounts AEO
ROI by more than half. Instrument **four complementary signals**:

1. **Self-Reported Attribution on Intake / Signup Forms (Highest Signal):**
   Add an optional single-line field ("How did you first hear about us?") with lightweight chips or
   free text (`ChatGPT / AI assistant`, `Google search`, `Colleague`, `GitHub / Docs`). Capture exact
   buyer phrasing ("Asked Claude for AWS Kubernetes consultancies").
2. **Direct AI Referral Tracking (Visible ~45%):**
   Segment analytics sessions with referrers or UTM parameters matching `chatgpt.com`,
   `chat.openai.com`, `perplexity.ai`, `claude.ai`, `copilot.microsoft.com`, `gemini.google.com`, and
   `utm_source=chatgpt.com`. Track **conversion rate** separately—AI-referred visitors arrive
   pre-educated and often convert at 2–4× standard organic search rates.
3. **Branded Search & Direct Traffic Lift Correlation:**
   Track monthly branded search impressions/clicks (Google Search Console) and direct visits to
   `/pricing` and `/compare/*` alongside your monthly AEO Mention Rate trend.
4. **AI Crawler & Markdown Twin Server Logs:**
   Monitor edge/CDN logs for requests to `/llms.txt`, `/llms-full.txt`, and `*.md` twins by user
   agent (`OAI-SearchBot`, `ChatGPT-User`, `Claude-SearchBot`, `Claude-User`, `PerplexityBot`).
   Spikes in `ChatGPT-User` / `Claude-User` fetches on `/pricing.md` or `/compare/*.md` are real-time
   indicators of live buyer research sessions.
