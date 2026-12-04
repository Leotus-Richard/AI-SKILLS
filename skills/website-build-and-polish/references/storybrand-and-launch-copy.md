# StoryBrand, $100k Launch Copy, VoC Mining & Ethical Persuasion

Actionable templates, before/after rewrites, and persuasion rules for `website-build-and-polish`.

---

## 1. The 5-Section StoryBrand Homepage Blueprint

Write all 5 sections in plain Markdown first and approve the words before writing HTML/CSS.

### Section 1: Outcome Headline + Differentiation (Two-Line Hero)

**Tests to pass:**
- **Resume Test:** Zero certifications, years-in-business, tool stacks, or proprietary framework names in the hero.
- **2-Second Caveman Test:** A distracted visitor immediately knows (1) what you offer, (2) how it improves their life, (3) what to click next.

**Before (AI / Resume Hero):**
> `<h1>` Certified Fractional Cloud Architect with 14 Years of Enterprise AWS & Kubernetes Experience `</h1>`
> `<p>` Empowering modern enterprises with scalable, future-ready cloud transformation frameworks. `</p>`

**After (Outcome + Differentiation Hero):**
> `<h1>` Cut Your AWS Bill by 30% Without Slowing Down Engineering `</h1>`
> `<p>` Fixed-scope cloud architecture audits and migrations for B2B SaaS teams spending $15k–$150k/month on infrastructure that has outgrown its original setup. `</p>`
> Primary CTA: `Book a 20-Min Fit Call` · Secondary CTA: `View Sample Cost Audit`

```html
<header class="hero">
  <div class="hero-content">
    <h1>Cut Your AWS Bill by 30% Without Slowing Down Engineering</h1>
    <p class="hero-sub">
      Fixed-scope cloud architecture audits and migrations for B2B SaaS teams
      spending $15k–$150k/month on infrastructure that has outgrown its original setup.
    </p>
    <div class="cta-group">
      <a href="/book" class="btn btn-primary">Book a 20-Min Fit Call</a>
      <a href="/sample-audit" class="btn btn-secondary">View Sample Cost Audit</a>
    </div>
    <p class="cta-reassurance">
      Speak directly with the lead architect · No sales deck · Written estimate within 48 hours
    </p>
  </div>
</header>
```

### Section 2: Their Problem in Their Words ("Market in the Pool")

**Rule:** *"Market in the pool, coach out of the pool."* Meet the buyer inside the symptom they feel right now (the pool), not the deeper systemic root cause you fix once hired.

| "Out of the Pool" (Expert Root Cause — Loses Buyers) | "In the Pool" (Buyer Symptom — Hooks Buyers) |
|---|---|
| "Your organization lacks FinOps governance and IaC drift controls." | "Your AWS invoice jumped $9,000 last month and nobody on the team can point to why." |
| "You have an unaligned positioning taxonomy across ICP tiers." | "Prospects read your homepage, ask 'so what do you actually do?', and ghost after the first call." |
| "Your nervous system is stuck in sympathetic hyper-arousal." | "You wake up at 3 a.m. replaying client emails and still feel behind by 9 a.m." |

**Banned AI Copy Tropes (Delete on Sight):**
- *"Whether you're a solo founder or a Fortune 500 enterprise, we've got you covered."*
- Abstract 3-word slogans (*"Clarity. Velocity. Scale."* / *"Empowered. Elevated. Epic."*)
- *"In today's fast-paced digital landscape..."*
- *"Unlock / elevate / supercharge / revolutionize your workflow."*

### Section 3: Your Offer + 3–4 Step Visualizable Client-Side Plan

Write steps strictly from the **client's sensory perspective**—what they do, see, and experience—never your internal SOP.

**Before (Internal Process — Abstract):**
1. Discovery & Requirements Gathering
2. Architectural Review & Backlog Grooming
3. Terraform Sprint Implementation
4. Post-Deployment Handover

**After (Client-Side Plan — Visualizable):**
1. **Book a 20-minute fit call** — Share your current AWS bill and top two pain points; get a straight answer on whether we can pay for ourselves in 90 days.
2. **Walk through your tear-down report** — Within 5 business days, review a prioritized list of exact savings and reliability fixes with zero jargon.
3. **Watch changes ship with zero downtime** — We pair with your engineers via pull requests so your team understands every change.
4. **Keep the savings permanently** — Walk away with automated cost alerts and clean infrastructure your team owns outright.

### Section 4: Guide Authority + Named Personal Proof

Place credentials, client count, and background **after** the visitor feels understood.

**Curated Social Proof Hierarchy:**
1. **Aggregate rating bar** (only if backed by real verified reviews: e.g., `4.9/5 across 38 B2B SaaS audits`).
2. **1 Featured Hero Quote** pairing relatable before-state + concrete outcome.
3. **2–3 Scannable Proof Cards** with:
   - Full name, specific role/company, and real headshot (never `"Sarah M."` or faceless initials unless NDA-mandated, in which case state role + company stage explicitly).
   - **2–3 sentences max** trimmed verbatim from real reviews (never rewritten or fabricated).
   - **4–6 highest-impact words bolded** so skimmers absorb the outcome in 1 second.
   - **Comparative proof** prioritized (why they chose or switched to you over alternatives).

```html
<figure class="testimonial-card">
  <blockquote>
    "We tried two general DevOps agencies before calling Marcus and both handed us
    40-page slide decks we never used. Within ten days, his team shipped three PRs
    that <strong>cut our monthly RDS and NAT Gateway spend by $11,400</strong> without
    a single minute of downtime."
  </blockquote>
  <figcaption class="testimonial-author">
    <img src="/img/daniela-cho.webp" alt="Daniela Cho" width="48" height="48" />
    <div>
      <span class="author-name">Daniela Cho</span>
      <span class="author-role">VP of Engineering, Ledgerloop</span>
    </div>
  </figcaption>
</figure>
```

### Section 5: Primary + Softer Next Step Buttons

- **Primary (Filled):** High-intent commitment (`Book a 20-Min Fit Call`, `Start Your Free Audit`, `Request a Fixed Quote`).
- **Secondary (Outlined, max 1):** Low-friction trust builder (`See Sample Audit`, `Read Pricing Breakdown`, `Take 2-Min Fit Check`).
- Repeat the same primary CTA label consistently in the header, hero, and closing band so visitors build recognition instead of decoding new verbs.

---

## 2. Dedicated Offer Architecture (Anti-Catch-All IA)

Never pitch 3–5 unrelated services in one muddled homepage section. Separate offers into dedicated pages matched to search and buyer intent:

```text
/                       → Homepage Router (umbrella positioning + clear cards linking to each offer)
/offers/aws-cost-audit  → Offer 1 (buyer intent: "cut AWS costs SaaS", CTA: Book Cost Audit)
/offers/soc2-infra      → Offer 2 (buyer intent: "SOC 2 AWS architecture", CTA: Scope SOC 2 Readiness)
/offers/fractional-cto  → Offer 3 (buyer intent: "fractional cloud architect", CTA: Check Availability)
/sample-audit           → Softer CTA asset (proof-of-competence walkthrough)
```

Each offer page gets its own top-nav entry (or clear dropdown item), single `<h1>` matching the buyer's search phrase, dedicated proof relevant to *that* offer, and one clear primary CTA.

---

## 3. $100k Launch / Sales Page Sequence (Buyer-Question Order)

For flagship offer pages, product launches, workshops, or high-ticket services, structure sections strictly in the order a skeptical buyer asks questions:

| Order | Buyer's Silent Question | Section Job & Non-Negotiable Rule |
|---|---|---|
| **1** | *"Is this offer for me?"* | **Above-the-Fold Hero:** Name the exact buyer + tangible outcome + primary CTA immediately. Never hide audience qualifiers halfway down the page. |
| **2** | *"Can I trust you?"* | **Results-Focused Proof Directly Under Hero:** Place 1–3 concrete outcome testimonials right below the fold. Must state **what changed** (metrics, time saved, revenue gained)—never soft praise (*"great energy, loved working together"*). |
| **3** | *"Do you get what I'm dealing with?"* | **In-the-Pool Problem Mirror:** 3–4 sharp vignettes lifted from VoC research naming the exact frustrations they lived through this week. |
| **4** | *"What's the path & what do I get?"* | **3–4 Step Client-Side Plan + Concrete Deliverables:** Visualizable journey, exact deliverables list, clear "Best for / Not for" qualifiers, and transparent pricing. |
| **5** | *"What's holding me back?"* | **Objection-Handling FAQ at the Point of Hesitation:** Directly beside/below pricing and the final CTA, answer the top 5 real buying objections (time required, ROI payback, internal team friction, guarantee/exit terms, start date). |

**Soft Praise vs. Results-Focused Proof (Slot #2):**
- **FAIL (Soft Praise):** *"Working with Alex was amazing! He is super responsive, thoughtful, and really cares about his clients."*
- **PASS (Results Proof):** *"Six weeks after launching the new offer page Alex built, our **qualified demo bookings went from 4/month to 17/month** on the exact same ad spend."*

---

## 4. Voice-of-Customer (VoC) Mining Workflow

Before drafting copy, mine real customer language from the highest-signal sources available:

1. **Collect Raw Inputs:** Ask the user for 5–15 recent client reviews, discovery call transcripts, support tickets, Reddit/forum threads from their niche, or onboarding form answers.
2. **Extract 4 Buckets Verbatim:**
   - **Before-State Pain Phrases** → Feed directly into Section 2 headlines (*"feeling like I'm duct-taping five tools together"*).
   - **Trigger Events** → Why they looked *this* week (*"our biggest enterprise prospect asked for a SOC 2 letter"*).
   - **Failed Alternatives (Comparative Proof)** → What they tried before (*"two agencies that sent slide decks"*).
   - **Concrete Outcomes** → Exact phrasing of relief and numbers for hero + proof highlights.
3. **Preserve Natural Cadence:** Keep the buyer's everyday verbs and nouns. If clients say *"our invoicing is a mess"*, do not sanitize it into *"suboptimal accounts receivable workflows."*
4. **Strict Verbatim Quote Rule:** When editing a testimonial for the page, only **cut** (using ellipses only if mid-sentence) and **bold** 4–6 key words. Never paraphrase or invent words inside quotation marks.

---

## 5. Ethical Persuasion (*Click!*) vs. Dark Patterns

Apply Paul Boag's *Click!* framework: increase conversion by **removing friction and answering doubts**, never by manipulating or trapping users.

| Persuasion Lever | Ethical Execution (*Click!* — DO) | Shady Dark Pattern (BAN) |
|---|---|---|
| **Urgency** | Real cohort start dates or genuine calendar capacity (*"Next onboarding slot: May 12 — 2 client engagements/month"*). | Evergreen fake countdown timers that reset on reload. |
| **Choice Framing** | Honest "Best for / Not for" guidance helping buyers self-select the right tier. | Confirmshaming opt-outs (*"No thanks, I hate growing my business"*). |
| **Pricing Clarity** | Total cost, billing cadence, and scope exclusions visible before booking/checkout. | Hidden setup fees revealed on step 4 or forced "Contact Sales" for standard $49 plans. |
| **Objection Handling** | Transparent FAQ + plain cancellation/refund terms directly beside the CTA. | Burying refund/cancellation rules in 9px footer legalese or phone-only cancellations. |
| **Social Proof** | Real named clients, verifiable ratings, or explicitly labeled sample walkthroughs. | Fake "Someone in Austin just bought!" popups or stock-photo testimonials. |
