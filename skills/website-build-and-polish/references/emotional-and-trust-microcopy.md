# Emotional UX, Reassurance Microcopy & Launch-Readiness Gate

Trust engineering and pre-launch guardrails for `website-build-and-polish`.

---

## 1. The Emotional UX Arc (Visceral → Behavioral → Reflective)

Every high-converting page guides the visitor through Don Norman's three emotional layers without feeling manipulative:

| Layer | Visitor's Question | How the Page Delivers It |
|---|---|---|
| **1. Visceral** (0–3 seconds) | *"Does this look calm, credible, and built for someone like me?"* | Clean two-line hero passing the Caveman Test, audience-matched palette & typography (zero AI template tells), real founder/product imagery, generous breathing room. |
| **2. Behavioral** (10–90 seconds) | *"Is it effortless to understand the offer, see proof, and take the next step?"* | Scannable 5-section or $100k Launch flow, highlighted 2–3 sentence proof, client-side 3–4 step plan, unmistakable primary vs. secondary buttons, zero broken navigation or wall-of-text fatigue. |
| **3. Reflective** (Action & Post-Action) | *"Did I make a smart, low-risk decision I can defend to my boss/partner?"* | Reassurance microcopy at high-anxiety moments, honest "Best for / Not for" qualifiers, clear confirmation screen telling them exactly what happens next and when. |

---

## 2. Reassurance Microcopy at High-Anxiety Touchpoints

Anxiety spikes at exact micro-moments: clicking a booking button, reading a price tag, typing an email address, or submitting an intake form. Place **1 concise line of factual reassurance** (`15px`, `--ink-muted`, WCAG AA ≥ 4.5:1) directly adjacent to the trigger.

### Touchpoint Playbook (Ready-to-Use Copy)

#### A. Primary Booking / Consultation CTA
- **Anxiety:** *"Am I walking into a pushy 45-minute sales pitch with an SDR?"*
- **Microcopy:** `15-minute call directly with the founder · No pitch deck · Straight answer on fit`
- **Bad:** `Submit` / `Let's connect!` (adds zero safety)

#### B. Pricing Tier & Checkout Buttons
- **Anxiety:** *"Are there hidden fees, surprise renewals, or painful cancellation hoops?"*
- **Microcopy:** `Fixed price · 50% to start, 50% on delivery · Cancel anytime with a 7-day notice period`
- **For SaaS:** `No credit card required · Cancel in 2 clicks from Billing · Export your data anytime`

#### C. Email / Assessment / Lead Magnet Input
- **Anxiety:** *"Are you going to spam me daily or sell my email?"*
- **Microcopy:** `We send the PDF immediately plus one practical note per month. Unsubscribe in one click.`

#### D. Multi-Step Intake / Quote Request Form
- **Anxiety:** *"How long will this take, and will anyone actually read it?"*
- **Microcopy:** `Takes ~2 minutes · Reviewed personally by our lead engineer · Written reply within 1 business day`

#### E. Post-Submission Confirmation State (Reflective Moment)
Never settle for `"Thanks! Your message was sent."` Confirm the exact next step:

```html
<section class="confirmation-card" role="status" aria-live="polite">
  <h2>We received your audit request.</h2>
  <p>
    Marcus will review your notes and reply to <strong>daniela@ledgerloop.io</strong>
    within 1 business day (by Thursday at 5:00 PM ET) with two calendar options
    and initial observations.
  </p>
  <p class="reassurance-note">
    Need to add context before then? Reply directly to your confirmation email.
  </p>
</section>
```

#### F. Honest Pre-Case-Study Proof Framing
When a new business or service line does not yet have public named client case studies:
- **Never** invent anonymous quotes or generic placeholders.
- **Instead**, publish 1–2 explicitly framed **Reference Walkthroughs / Sample Audits** with clean on-brand vector schematics showing *how* you think and what deliverables look like:
  - Label clearly: `Reference Architecture Walkthrough` or `Sample Cost Audit (Redacted Production Pattern)`.
  - Include real numbers/mechanics from your methodology so buyers experience your competence firsthand.

---

## 3. Launch-Readiness & Goal-Alignment Pre-Ship Gate

Run this gate before declaring any website build ready to ship. A single failure in **P0** blocks launch.

### P0 — Critical Launch Blockers (Must All Pass)
- [ ] **Goal-Alignment Audit (Header & Global Footer):** Every navigation and footer link serves the business goal. Zero conflicting personal links (e.g., *"Open to full-time roles"*, personal job-search resume PDFs, or unrelated hobby links inside a consulting or SaaS company footer).
- [ ] **Zero Draft / Placeholder Artifacts:** Zero *"Coming soon"*, *"Lorem ipsum"*, *"Draft mode"*, `"TODO"`, or broken `#` links on primary buttons.
- [ ] **Live Conversion Paths:** Every booking CTA, intake form, and softer CTA resolves to a working endpoint, live calendar link, or real downloadable asset.
- [ ] **Single Semantic `<h1>` + Caveman Test:** Every page has exactly one `<h1>` matching the clear outcome headline; zero heading-level skips (`h1` → `h3`).
- [ ] **Contrast & Size Floors Verified:** Desktop body ≥ `18px`, UI/buttons ≥ `16px`, normal text ≥ `4.5:1` WCAG AA contrast (including dark-mode muted text, `(required)` markers, and inline links).
- [ ] **Zero Dark Patterns:** No fake timers, fabricated scarcity, confirmshaming, or hidden pricing surprises.

### P1 — High-Impact Credibility Checks
- [ ] **Dedicated Offer Separation:** Distinct offers have dedicated pages, nav links, and focused CTAs rather than competing in one catch-all section.
- [ ] **Client-Side Plan & In-the-Pool Problem:** Plan steps describe what the buyer experiences (3–4 steps); problem copy uses real buyer language rather than internal jargon.
- [ ] **Named, Highlighted Social Proof (or Framed Walkthroughs):** Real full names + photos + 2–3 trimmed verbatim sentences with 4–6 bolded impact words; results-focused quote sits directly under hero on launch/sales pages.
- [ ] **Visual Cadence & Alignment:** Multi-column cards share exact button/price baselines (`align-items: stretch`, `margin-top: auto`), parallel columns have balanced word counts, and real photos or clean on-brand SVG schematics break up text cards.
- [ ] **Intentional Mobile Pass:** Verified at `375px` width with zero horizontal overflow, full-width thumb-friendly CTAs, and ≥ `44px` tap targets.

### P2 — Architecture & Ecosystem Hooks
- [ ] **Lightweight Delivery:** Static HTML or islands architecture (e.g., Astro) with zero unnecessary client JS bundles on marketing pages.
- [ ] **Handoff Ready:** If the site needs `llms.txt` / Markdown twins / JSON-LD, flag handoff to `web-aeo-and-agent-readiness`. If media needs AVIF/WebP + LCP optimization, flag handoff to `web-performance-and-media-craft`.
