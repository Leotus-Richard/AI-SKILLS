---
name: web-marketing-pages
description: "Plan, write, architect, and build high-credibility business websites, homepages, service pages, and launch/sales pages from scratch or for full redesigns using the 5-section StoryBrand homepage flow, $100k Launch buyer-question sequence, Voice-of-Customer mining, ethical Click! persuasion, Emotional UX reassurance microcopy, and de-slopped 3-tier UI libraries. Use when creating, rebuilding, or writing copy and layout code for a marketing site, homepage, offer page, or AI-generated site rewrite. Do NOT use for post-build visual steering/art direction only (use web-visual-polish), full 20-point site audits (use web-audit), standalone brand token creation (use web-brand-tokens), complex forms/wizards/dashboards (use web-ui-patterns), CWV/image compression (use web-performance), or AEO/llms.txt setup (use web-ai-discoverability)."
metadata:
  version: "2.1.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# Web Marketing Pages

Build high-trust, conversion-focused websites, service pages, and launch pages by locking customer-first messaging, offer architecture, ethical reassurance, and brand-matched UI tokens **before** writing page layout code.

## Usage & Scope Boundaries

- **Use this skill when:**
  - Creating or fully redesigning a business website, homepage, service page, or product launch/sales page.
  - Fixing a "resume homepage," curse-of-the-expert copy, or an unfocused AI-built site (Lovable, v0, Bolt, Cursor) that needs real messaging + structure.
  - Translating client reviews, notes, or rough briefs into conversion copy and production HTML/CSS/Astro/React layouts.
- **Do NOT use this skill for:**
  - Post-build visual styling passes, art direction grids, or micro-interaction tuning on already-written pages → use `web-visual-polish`.
  - Scored 12-pt or 20-pt diagnostic critiques → use `web-audit`.
  - Deep multi-step form/wizard ARIA engineering, consent bars, or SaaS dashboards → use `web-ui-patterns`.

## Prerequisites

- The `web-brand-tokens` skill, which installs with this one.
- The business inputs: the offer, the audience, and real proof such as reviews or case studies.
- For the launch gate: a rendered page. Without one, the checks are reported as read from the code.

## Choose Your Build Mode & Load Only Relevant References

1. **Homepage / Marketing Site Mode** (default) — Uses the **5-Section StoryBrand Homepage Flow**.
2. **Launch / Sales Page Mode** — For flagship offers, courses, or product launches; uses the **$100k Launch Buyer-Question Sequence**.

Progressive disclosure references:
- Full 5-section templates, $100k launch flow, VoC mining workflow, and *Click!* ethical persuasion → `references/storybrand-and-launch-copy.md`
- 3-tier UI library strategy, mandatory default-shadcn de-slopping CSS, typography/contrast/spacing floors, and baseline alignment → `references/ui-libraries-and-tokens.md`
- Emotional UX visceral/behavioral/reflective arc, high-anxiety reassurance microcopy, and pre-ship launch gate → `references/emotional-and-trust-microcopy.md`

---

## Step 1: Lock Copy & Messaging Architecture Before Designing

Clear words dictate layout structure. Never design boxes around placeholder text or generic AI phrasing.

### A. 5-Section StoryBrand Homepage Flow (Default)

Build every homepage in this exact sequence:

1. **Outcome Headline + Differentiation (Two-Line Hero)**
   - **Pass the Resume Test:** Strip credentials, years in business, certifications, tech stacks, and proprietary method names out of the hero.
   - **Line 1 (`<h1>`):** State the tangible or emotional outcome the buyer wants; map it to the page's single semantic `<h1>`.
   - **Line 2 (Subheadline):** Plainly state what you do, who it is for, and their tension so the right buyer thinks *"That is me."*
   - **Pass the 2-Second Caveman Test:** A distracted first-time visitor instantly answers: (1) what you offer, (2) how it improves their life, (3) what to click next.
   - *Quick check:* Replace `"Certified Cloud Architect with 14 Years Experience"` → `"Cut Your AWS Bill by 30% Without Slowing Down Engineering"`.
2. **Their Problem in Their Words ("Market in the Pool")**
   - Follow **"Market in the pool, coach out of the pool"**: meet buyers inside the surface symptom they currently feel, not the deeper root cause you fix behind the scenes.
   - **Voice-of-Customer (VoC) Mining:** Scan client reviews, call notes, or transcripts for recurring "before-state" phrases and lift them verbatim into problem headlines.
   - Delete interchangeable AI tropes (*"Whether you're X or Y, we've got you covered"*, abstract 3-word slogans like *"Clarity. Velocity. Scale."*, *"Elevate/Unlock your potential"*).
3. **Your Offer + Simple 3–4 Step Client-Side Plan**
   - Show what the **client experiences and receives**, never internal operational jargon.
   - *Bad (internal SOP):* `"1. Discovery → 2. Scoping → 3. Sprint Delivery → 4. QA Handover"`
   - *Good (client-side):* `"1. Book a 20-min fit call → 2. Review your tear-down report in 5 days → 3. Watch fixes ship via PRs with zero downtime → 4. Keep automated cost guardrails permanently"`
4. **Who You Are + Named Personal Proof (Guide Authority)**
   - Introduce credentials, client counts, and methodology **only here**, after the visitor believes you understand their problem.
   - Pair authority with curated social proof: verified aggregate rating (if available), 1 hero quote, and a tight grid of short quotes featuring **full names, real photos, 2–3 trimmed verbatim sentences, and 4–6 bolded impact words**. Prioritize comparative proof (why they chose or switched to you).
5. **Your Buttons (Primary + Softer Next Step)**
   - Use **1 main action** (filled primary button: e.g., `Book a 20-Min Fit Call`) and **at most 1 softer action** (outlined secondary button: e.g., `View Sample Audit` or `Take 2-Min Fit Check`).
   - Keep button labels to **2–5 words** describing exactly what happens next, and repeat the exact primary label consistently across header, hero, and closing band.

### B. Dedicated Launch / Sales Page Mode ($100k Launch Buyer-Question Order)

Structure flagship offer and sales pages strictly in the order a skeptical buyer asks questions (full templates in `references/storybrand-and-launch-copy.md`):

1. **"Is this offer for me?"** — Above-the-fold hero names target buyer + primary outcome immediately (never bury fit halfway down).
2. **"Can I trust you?"** — Place a **results-focused testimonial directly beneath the hero** stating what concretely changed (metrics, timeline, before→after). Never use soft praise (*"great coach / lovely to work with"*) in this slot.
3. **"Do you get what I'm dealing with?"** — In-the-pool problem mirror in the buyer's exact words.
4. **"What's the path & what do I get?"** — 3–4 step client-side plan + concrete deliverables, "Best for / Not for" qualifiers, and plain pricing.
5. **"What's holding me back?"** — Objection-handling FAQ placed directly at the point of hesitation (beside pricing and final CTA).

### C. Separate Offers Into Dedicated Architecture

- Never cram multiple services or audiences into a single catch-all pitch.
- Give each distinct offer its own dedicated URL, clear top-nav link, buyer-intent `<h1>`, relevant proof, and single primary CTA. Use the homepage strictly as a clear router.

---

## Step 2: Apply Ethical Persuasion (*Click!*) & Emotional UX

Follow `references/emotional-and-trust-microcopy.md` to build trust without shady tactics:

- **3-Layer Emotional Arc:** *Visceral* (calm, audience-matched hero clarity in 0–3s) → *Behavioral* (scannable flow, effortless next action) → *Reflective* (defensible, low-risk decision + specific confirmation state stating exact reply time and next step).
- **Reassurance Microcopy at High-Anxiety Moments:** Directly beneath booking CTAs, pricing tiers, and email/intake forms, add 1 crisp factual line (`15px`, `--ink-muted`, WCAG AA ≥ 4.5:1):
  - *Booking CTA:* `15-min call directly with the lead architect · No pitch deck · Written estimate in 48h`
  - *Pricing:* `Fixed scope · Cancel in 2 clicks · Zero hidden setup fees`
  - *Email:* `Instant PDF delivery + 1 note/month · Unsubscribe in one click`
- **Strict Dark-Pattern Ban:** Zero fake countdown timers, zero fabricated scarcity, zero confirmshaming opt-outs (*"No thanks, I prefer staying stuck"*), zero hidden fees, zero roach-motel cancellations.

---

## Step 3: Lock Brand Tokens & De-Slop 3-Tier UI Libraries

Pages are built on the token contract from `web-brand-tokens`, which installs with this skill. If the project has no `BRAND.md` and `tokens.css` yet, run that skill's workflow first. If it has them, reuse them and keep their token names. Do not write a second palette here. This skill adds the page-level rules below; the page CSS is in `references/ui-libraries-and-tokens.md`.

| Tier | Role | Libraries | Mandatory Rule |
|---|---|---|---|
| **1. Foundations** | Accessible interactive primitives | `shadcn/ui`, `Base UI`, `Radix UI` | **Mandatory De-Slopping:** Override stock `0.5rem` radius, default neutral/slate grays, generic borders, and Inter/system font via `tokens.css` before shipping. |
| **2. Specialists** | High-craft micro-surfaces | `Sonner` (toasts), `Vaul` (mobile drawers), `cmdk` (command menu), `NumberFlow` (animated metrics) | Reach for specialists instead of clumsy custom modals/dropdowns. |
| **3. Bespoke Brand** | Identity & conversion bands | Hand-authored semantic HTML + CSS Grid/Flexbox | Never wrap every marketing section in default bordered `<Card>` boxes. |

### Non-Negotiable Visual, Typography & Layout Floors

- **Audience-Matched Aesthetic + 1 Signature Motif:** Reject generic soft-gray SaaS cards and purple/indigo gradients. Weave **1 subtle brand motif** across **2–4 touchpoints** (photo frames, pull-quote rules, section dividers).
- **Typography & Contrast:** Max **2 font families** (+ optional mono for UI readouts, never body prose). Desktop body **≥ `18px`** (`line-height: 1.5–1.6`), buttons/nav/UI **≥ `16px`**, **WCAG AA ≥ 4.5:1** contrast (verify dark-mode muted grays, `(required)` markers, and colored links). Ban tiny wide-tracked all-caps labels.
- **Proximity Spacing & Measure:** Use fixed spacing tokens (`64px–96px` section bands, `12px–24px` heading-to-body proximity). Keep heading + paragraph + CTA tightly grouped; give pull-quotes dedicated breathing room. Constrain prose to `max-width: min(800px, 75ch)`.
- **Precision Alignment & Copy Parity:** Lock multi-column card prices and buttons onto identical baselines (`align-items: stretch`, `margin-top: auto`). Copy-edit parallel columns to roughly equal word counts (~15–18 words each) so text blocks end on the same visual line.
- **Authentic, Copy-Matched Visuals:** Pair adjacent copy with cohesive real founder/team photos or clean inline SVG technical schematics bound to site CSS tokens to break up walls of text cards.
- **Intentional Mobile Layout:** Build mobile alongside desktop—short scannable paragraphs, tap targets of at least `44px` (or the project's larger minimum), full-width primary buttons in lower thumb reach, zero horizontal overflow at `375px`.

### Minimal Semantic 5-Section Page Skeleton

```html
<main>
  <!-- 1. Outcome Headline + Differentiation (Two-Line Hero) -->
  <section class="hero" aria-labelledby="hero-title">
    <h1 id="hero-title">[Tangible buyer outcome — passes Resume &amp; Caveman tests]</h1>
    <p class="hero-sub">[What you do, who it is for, and their tension]</p>
    <div class="cta-group">
      <a href="/book" class="btn btn-primary">[2–5 Word Main Action]</a>
      <a href="/sample" class="btn btn-secondary">[2–5 Word Softer Step]</a>
    </div>
    <p class="cta-reassurance">[Concrete risk-reducer: reply time, no pitch deck, fit check]</p>
  </section>

  <!-- 2. Their Problem in Their Words ("Market in the Pool") -->
  <section class="section" aria-labelledby="problem-title">
    <h2 id="problem-title">[VoC before-state headline in buyer language]</h2>
    <!-- 3 short pain vignettes — never internal root-cause jargon -->
  </section>

  <!-- 3. Your Offer + 3–4 Step Visualizable Client-Side Plan -->
  <section class="section" aria-labelledby="plan-title">
    <h2 id="plan-title">[Simple path from today to outcome]</h2>
    <ol class="plan-steps"><!-- 3–4 client-experienced steps --></ol>
  </section>

  <!-- 4. Who You Are + Named Personal Proof (Guide Authority) -->
  <section class="section" aria-labelledby="proof-title">
    <h2 id="proof-title">[Guide credentials + verified results]</h2>
    <!-- Featured hero quote + balanced 2–3 sentence highlighted proof cards -->
  </section>

  <!-- 5. Closing Primary + Softer Next Step -->
  <section class="section closing-cta" aria-labelledby="cta-title">
    <h2 id="cta-title">[Clear outcome reminder]</h2>
    <div class="cta-group"><!-- Identical primary + softer button labels --></div>
    <p class="cta-reassurance">[Reassurance microcopy repeated at decision point]</p>
  </section>
</main>
```

---

## Step 4: Pass the Launch-Readiness & Goal-Alignment Gate

Before shipping or handing off code, clear every P0 blocker (full checklist in `references/emotional-and-trust-microcopy.md`):

- **Zero Goal-Alignment Leaks:** Audit header and global footer links against the business goal. Never leave conflicting personal links (e.g., *"Open to full-time roles"* or personal resumes) in a consulting or SaaS company footer.
- **Zero Draft Artifacts:** Remove all placeholder notices, *"Coming soon"* stubs, lorem ipsum, and unhooked intake forms.
- **Honest Proof Framing:** Use verified client case studies; when pre-case-study, explicitly label walkthroughs as **Reference Architecture / Sample Audit Walkthroughs** with crisp vector schematics—never fabricate testimonials.
- **Clean Delivery Architecture:** Prefer semantic HTML + lightweight static/islands delivery (e.g., Astro) so pages load fast and stay clean for both humans and AI crawlers.

---

## Delivery Output Standard

When delivering a build or redesign, provide:
1. **Locked Copy Blueprint** (5-section homepage or 5-question launch copy, noting any VoC phrases used).
2. **`BRAND.md` and `tokens.css` (or Tailwind `@theme`)** from `web-brand-tokens`, reused or newly made, with the result of its contrast check.
3. **Production Code** (semantic HTML/CSS/Astro/React with locked baselines, reassurance microcopy, and intentional mobile CSS).
4. **Launch-Readiness Sign-Off** confirming zero goal-alignment leaks, zero dark patterns, and zero placeholder artifacts. Say which checks were run (for example a page rendered at `375px`) and which were only read from the code.

## Using this with other skills

`web-brand-tokens` is the one skill this skill requires, and it installs with it. The others below are optional companions. Hand off only to a skill that is installed; when it is not, say what work remains and do the part this skill covers.

- Need a codified `BRAND.md`, WCAG contrast matrix, or full token contract first? → **`web-brand-tokens`** (required)
- Building multi-step intake wizards, accessible modals/tabs, pricing tables, consent banners, or SaaS dashboards? → **`web-ui-patterns`**
- Want post-build visual elevation, steering verbs (`bolder`, `quieter`, `distill`, `delight`), compound grids, or Linear micro-interactions? → **`web-visual-polish`**
- Need AVIF/WebP image pipelines, LCP/CLS/INP optimization, or font/JS budgets? → **`web-performance`**
- Adding `/llms.txt`, Markdown twin routes, JSON-LD, or ChatGPT/Claude recommendation readiness? → **`web-ai-discoverability`**
- Running a scored 12-pt or 20-pt diagnostic audit with P0/P1/P2 remediation? → **`web-audit`**

## Examples

**Request:** "Rebuild our homepage. We are a two-person cloud cost consultancy and the current page opens with our certifications. Here are six client reviews."

**Expected result:** A locked copy blueprint in the 5-section order, with the hero rewritten around the buyer's outcome, problem headlines lifted from the reviews, a 3–4 step client-side plan, named proof and one primary plus one softer CTA; then semantic HTML and CSS that use the project's tokens; then the launch-readiness sign-off.

**Check the result:**

- The page has one `<h1>`, and it states an outcome, not a credential.
- Credentials first appear in section 4.
- Every testimonial is a verbatim trim of a supplied review. None is invented.
- The same primary CTA label appears in the header, hero and closing band.
- Colors and spacing come from `tokens.css`; no raw hex values are added in page CSS.

## Gotchas

- **Never chase flashiness:** Heavy animations and gradients no longer signal premium quality because AI generates them in seconds. Quiet precision in copy, spacing, contrast, and alignment builds trust.
- **Never rewrite or fabricate testimonials:** Only trim verbatim quotes to 2–3 sentences and bold 4–6 real words.
- **Never start "out of the pool":** Leading with methodology names, credentials, or internal process steps triggers immediate bounce. Start inside the buyer's felt symptom and client-side journey.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The copy cannot be locked | The offer or the audience is unclear | Ask for the missing input. Layout waits until the copy blueprint is agreed |
| There are no testimonials | The business has no case studies yet | Label walkthroughs as reference architecture or sample audits. Proof is never fabricated |
| The page looks like a default template | Library defaults were left in place | Apply the de-slopping CSS from the UI libraries reference, and the project's tokens |
| A launch check could not be run | The session has no rendered page | Say which checks were run and which were read from the code |
| The page has no tokens | `BRAND.md` and `tokens.css` do not exist yet | Run the `web-brand-tokens` workflow first |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
