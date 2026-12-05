# Rubric Reference — Pillars 1 & 2: Messaging, Conversion & Visual Craft (Points 1–8)

Use this reference when scoring **Points 1–8** in either Quick Mode (12-Point) or Full-Stack Mode (20-Point). Always diagnose Pillar 1 (Messaging & Conversion) before Pillar 2 (Visual Craft): aesthetic elevation never fixes a confusing headline or self-centered homepage.

---

## Pillar 1 — Messaging, Conversion & Goal Alignment (Points 1–4)

### Point 1: Headline Clarity, Semantic `<h1>`, 2-Second Caveman Test & Next-Step CTA Hierarchy

**What It Evaluates:** Whether a cold first-time visitor immediately understands the outcome, offer, target audience, and next action within 2 seconds — backed by valid semantic markup and disciplined button hierarchy.

- **Pass:**
  - **2-Second Caveman / Grunt Test:** Above the fold clearly answers: (1) What outcome the client gets, (2) What you do / offer, (3) Who it is for, and (4) What to click next.
  - **Two-Line Hero-and-Guide Formula:** Headline states the tangible buyer outcome + differentiation; subheadline states the specific method/credibility and target buyer without buzzwords.
  - **Semantic `<h1>`:** Exactly one `<h1>` per page containing the real hero headline (never a logo, eyebrow tag, or template leftover).
  - **Primary + Softer Next-Step Clarity:** Exactly **1 filled primary button** for the main conversion goal (e.g., `Book a Discovery Call`, `Start Free Trial`) and **at most 1 outlined secondary button** for a softer commitment (e.g., `Take the 2-Min Assessment`, `See Sample Architecture`). Labels are **2–5 words**, verb-first, and explicitly state what happens next.
- **Needs Work:**
  - Headline is understandable on second read (~5 seconds) but leans on soft abstractions (*"Modernize your operations with confidence"*).
  - CTA works but uses generic phrasing (*"Learn More"*, *"Get Started"*, *"Submit"*) or exceeds 5 words without clarifying what happens after clicking.
  - Two primary-styled buttons compete visually in the hero or header.
- **Fail (P0 if headline is unintelligible or `<h1>` is template garbage):**
  - Visitors cannot tell what the business sells within 2 seconds; abstract three-word slogans (*"Innovate. Transform. Elevate."*).
  - `<h1>` is missing, duplicated, or contains leftover template strings (`"Home 2"`, `"Welcome"`, `"Hero Title"`, `"Untitled"`).
  - Row of 3+ competing button colors/styles, or zero clear CTA above the fold.

**Before -> After Rewrite Pattern:**
- *Before:* `<h1>Home 2</h1>` + *"Empowering Businesses to Scale Smarter"* + `[Learn More]` `[Contact Us]` `[Explore Solutions]`
- *After:* `<h1>Cut AWS Spend 30% in 30 Days Without Slowing Deploys</h1>` + *"Fixed-scope FinOps audits and Terraform guardrails for Series A–C SaaS engineering teams."* + `[Book a 20-Min Audit]` (filled) + `[View Sample Report]` (outlined)

---

### Point 2: Resume Homepage, Hero-vs-Guide & In-the-Pool Problem Framing

**What It Evaluates:** Whether the site positions the **buyer as the Hero** and the business as the **Guide**, and whether the problem section meets buyers where they currently feel pain.

- **Pass:**
  - **Resume Test Cleared:** Every line in the top two sections passes *"Would this belong on my resume?"* — no bio walls, certifications, awards, methodology acronyms, or feature lists stacked above the client's problem.
  - **In-the-Pool Problem Framing (*"Market in the Pool, Coach Out of the Pool"*):** The problem section describes the surface frustration in the exact everyday language the client uses right now (e.g., *"Your devs lose Fridays debugging flaky CI pipelines"*), *before* introducing the expert's deeper root-cause diagnosis.
  - Empathy + brief Guide authority appear *after* the customer's struggle is mirrored.
- **Needs Work:**
  - Mentions customer pain but quickly pivots to founder credentials, company founding history, or proprietary jargon (*"Our proprietary 7-pillar framework..."*) before the buyer feels understood.
  - Problem copy uses insider consultant/clinical terminology rather than Voice-of-Customer (VoC) phrases.
- **Fail (P0):**
  - Classic **Resume Homepage**: opens with *"Hi, I'm [Name], certified X with 15 years of experience..."*, *"We are a full-service agency..."*, or a list of program modules/deliverables before naming the buyer's problem.
  - "Coaches in the pool" — lectures visitors on root causes they don't yet recognize instead of hooking the problem they already know they have.

---

### Point 3: 5-Section Homepage Flow, Offer Separation, Buyer-Question Sequence & 3–4 Step Client-Side Plan

**What It Evaluates:** Page information architecture, offer focus, and whether the "how it works" plan reduces perceived friction from the buyer's point of view.

- **Pass:**
  - **5-Section StoryBrand Homepage Sequence (Service / Marketing Homepages):**
    1. *Outcome Headline + Differentiation* (Hero + Primary/Softer CTA)
    2. *Their Problem in Their Words* (In-the-Pool framing)
    3. *Offer + 3–4 Step Visualizable Client-Side Plan*
    4. *Guide Authority + Named Personal Proof*
    5. *Primary + Softer Next-Step Conversion Block*
  - **Dedicated Launch / Sales Page Buyer-Question Order ($100k Launch Flow):**
    1. *"Is this offer for me?"* (Hero — target buyer + outcome above the fold, never buried halfway down)
    2. *"Can I trust you?"* (Results-focused proof directly beneath hero stating what changed)
    3. *"Do you get what I'm dealing with?"* (In-the-pool problem mirror)
    4. *"What's the path & what do I get?"* (3–4 step client-side plan + concrete deliverables)
    5. *"What's holding me back?"* (Objection-handling FAQ placed at the exact point of hesitation)
  - **3–4 Step Client-Side Plan:** Steps describe what the *client experiences and gets* (e.g., `1. Book a 20-min diagnostic`, `2. Get your prioritized roadmap in 5 days`, `3. Launch with zero downtime`), easy to picture in one glance.
  - **Offer Separation:** Distinct offers or audiences have dedicated pages with clear navigation paths and single search-intent focus rather than being crammed onto one vague homepage.
- **Needs Work:**
  - Plan has 5–7 steps or mixes client actions with internal operational steps.
  - Multiple distinct audiences share one homepage with partial cross-linking, diluting the primary CTA.
- **Fail (P1; P0 if visitors have no clear path to buy):**
  - "How it works" lists abstract internal operational steps (*"1. Review project, 2. Project management, 3. Implementation, 4. QA, 5. Deployment"*) that force the buyer to imagine the effort instead of the outcome.
  - Multiple unrelated offers/audiences crammed onto one confused page with no dedicated offer pages or clear nav hierarchy.
  - Dedicated sales page buries who the offer is for halfway down the page or omits objection handling.

---

### Point 4: Personal Results-Focused Proof, Launch Readiness & Goal-Alignment Leaks

**What It Evaluates:** Trust proof quality, Voice-of-Customer (VoC) integration, and whether amateur launch leaks or conflicting personal goals sabotage conversion.

- **Pass:**
  - **Personal, Named, Results-Focused Testimonials:** Curated **2–3 sentence** quotes with **full names**, roles/companies (when B2B), **real photos**, and **bolded key impact phrases** stating concrete before->after change (never vague praise like *"Great coach, super nice to work with!"*).
  - **Proof Hierarchy & VoC Mining:** When many reviews exist, displays clean hierarchy (aggregate rating/stat + one featured hero quote + scannable short snippets) and echoes recurring buyer pain-point language in section headings.
  - **Zero Launch-Readiness Leaks:** No placeholder copy (`Lorem ipsum`, `"Coming soon"`, `"Case study TBD"`), no draft banners, no broken/unhooked forms or dead `href="#"` buttons. If early-stage with zero public client logos, uses explicitly framed **Sample Walkthroughs / Architecture Case Studies** with clear visual schematics.
  - **Strict Goal Alignment:** Global header and footer reinforce the site's business goal exclusively — zero conflicting personal signals.
- **Needs Work:**
  - Testimonials exist with real names but are unedited multi-paragraph walls of text, centered giant blocks, or purely soft character praise lacking concrete outcomes.
  - Minor dead anchor links or thin proof section with only 1 generic quote.
- **Fail (P0 for launch-readiness / goal-alignment leaks; P1 for weak proof formatting):**
  - **Goal-Alignment Leak (P0):** Conflicting personal links in global nav/footer — e.g., *"Open to full-time staff roles"*, personal resume PDF, or unrelated side-project links on a consulting/agency/SaaS company footer.
  - **Launch-Readiness Leak (P0):** Draft notices, `"Placeholder case study"`, unhooked contact/intake form that submits nowhere, or broken pricing/booking links.
  - **Weak/Fake Proof:** Anonymous initials (*"— J.D."*), raw mismatched screenshots of Google/Yelp reviews pasted onto the page, or fabricated-looking stock-headshot testimonials.

---

## Pillar 2 — Visual Craft, Art Direction & Anti-AI-Slop (Points 5–8)

### Point 5: AI-Slop Tropes, Default-Shadcn Tells & Audience Fit

**What It Evaluates:** Whether the site looks intentionally art-directed for its real buyer rather than instantly recognizable as an unedited v0/Lovable/Bolt/Claude template.

- **Pass:**
  - Intentional palette, layout pacing, and editorial voice tailored to **buyer expectations** (not founder personal taste or generic tech clichés).
  - If built on a UI foundation (shadcn/ui, Radix, Base UI), default radius, neutral zinc/slate grays, shadow tokens, and Inter/system fonts have been deliberately customized via `tokens.css` / theme config.
  - Zero boilerplate AI copy clichés.
- **Needs Work:**
  - Clean layout, but borrows 1–2 mild AI habits (e.g., repetitive 3-column icon-in-circle feature cards, decorative pulsing green status dots, or slightly generic SaaS phrasing).
- **Fail (P1):**
  - **AI-Slop Signature:** Generic soft-gray card walls on white or pitch-black backgrounds, neon purple/indigo gradient blobs or gradient text headlines, glowing gradient borders, decorative pill badges stacked above every heading.
  - **Default-Shadcn Tells:** Unmodified shadcn `0.5rem` radius + default zinc/slate borders + Inter font + stock Lucide icon-in-box grids across every section.
  - **AI Copy Clichés:** Interchangeable phrases (*"Whether you're X or Y, we've got you covered"*, *"In today's fast-paced digital landscape"*, *"Unlock your full potential"*, *"Supercharge your workflow"*).
  - **Audience Mismatch:** Cold hyper-minimalist monochrome design for a warm local/personal coaching brand, or playful pastel illustrations for an enterprise security/FinOps buyer.

---

### Point 6: Brand System Cohesion, Font Discipline & Signature Brand DNA

**What It Evaluates:** Visual consistency across pages/components and whether the site possesses a memorable, repeatable visual identity instead of a "statistical average" look.

- **Pass:**
  - **Font Discipline:** **≤2 font families** (e.g., 1 display/serif or geometric sans + 1 readable body sans; an optional 3rd monospace face is acceptable *only* for code blocks, tabular data, or restrained technical chrome — never for long prose).
  - **Consistent Brand System:** Unified semantic color tokens across sections, icons, graphics, and buttons; crisp SVG/vector logos with sharp rendering on HiDPI displays.
  - **Signature Brand DNA:** At least **1 subtle, intentional brand motif** repeated across **2–4 touchpoints** (e.g., custom corner bracket framing, bespoke editorial hairline rules, signature accent underline, or on-brand minimalist vector schematic style) that makes the site unmistakably theirs without visual noise.
- **Needs Work:**
  - Clean 2-font system and consistent colors, but totally devoid of signature brand DNA ("clean template average" that could belong to any competitor if you swapped the logo).
  - Minor inconsistencies in button corner radius, border shade, or icon stroke weights across pages.
- **Fail (P1):**
  - **3+ competing font families** across headings, body, quotes, and graphics.
  - Blurry/pixelated raster logo, mismatched logo background box, or clashing off-brand colors imported from disparate Canva graphics or third-party embeds.

---

### Point 7: Proximity Spacing, Vertical Rhythm & Readable Prose Measure

**What It Evaluates:** Gestalt spacing discipline (related items sit closer together than unrelated items), cross-page vertical rhythm, and comfortable reading line lengths.

- **Pass:**
  - **Proximity Rule Respected:** Heading-to-body gap (~`16px–32px`) is visibly tighter than inter-block gaps (~`40px–48px`) and section padding (~`60px–96px`), visually binding each heading to its paragraph and CTA.
  - **Consistent Vertical Rhythm:** Uniform section padding and consistent heading scale (`h1`, `h2`, `h3`) across all pages.
  - **Readable Prose Measure:** Long-form paragraphs and body copy containers are constrained to **`max-width: 65ch–75ch`** (roughly **`≤800px`** on desktop), preventing eye-tracking fatigue.
- **Needs Work:**
  - Most sections follow rhythm, but 1–2 sections have awkward vertical voids or slightly wide intro paragraphs (`850px–950px`).
- **Fail (P1):**
  - **AI Builder Void Gaps:** Random or excessive vertical gaps (`80px+`) between a heading and its own paragraph or between a card's text and its CTA, breaking Gestalt grouping.
  - **Full-Width Prose Walls:** Paragraphs stretching `1000px–1440px` across desktop screens (>90–120 characters per line), causing readers to lose their place on line return.
  - Cramped zero-breathing-room sections colliding with inconsistent heading sizes between pages.

**Exact CSS Remediation:**
```css
.section { padding-block: clamp(3.75rem, 6vw, 6rem); }      /* ~60px–96px uniform rhythm */
.section-header > h2 + p { margin-top: 1rem; }              /* tight heading-to-body proximity */
.section-header + .section-body { margin-top: 2.5rem; }     /* clear group separation */
.prose { max-width: min(72ch, 800px); }                     /* comfortable reading measure */
```

---

### Point 8: Edge/Baseline Alignment, Copy-Matched Imagery & Visual Anchors

**What It Evaluates:** Geometric precision in multi-column layouts and whether visual assets actively reinforce the copy instead of leaving walls of styled text cards.

- **Pass:**
  - **Precision Edge & Baseline Alignment:** Multi-column card grids use `align-items: stretch` with flex column layout (`display: flex; flex-direction: column`) and `margin-top: auto` on bottom prices/CTAs so every row shares crisp top and bottom baselines.
  - **Balanced Parallel Columns:** Adjacent cards/columns have roughly matched word counts (within ~15–20%) so rows do not terminate in jagged staircases.
  - **Authentic, Cohesive Photography:** For personal/service brands, portraits are current, consistent in lighting/era, and unmistakably the real people buyers will meet on a call.
  - **Copy-Matched Visual Anchors:** Visuals appear at purposeful intervals throughout the scroll (product UI crops, architecture/data-flow vector schematics matching the site palette, real client/team photos) directly illustrating the adjacent copy — never just 1–2 hero images followed by endless text cards.
- **Needs Work:**
  - Cards align cleanly, but one column runs 2x longer than its neighbors, or the lower half of the page relies heavily on repetitive icon+text cards without concrete product/process visuals.
  - Mixes 1 dated photo with otherwise modern imagery.
- **Fail (P1):**
  - **Drifting Baselines:** Uneven card heights, staggered price lines, and floating buttons at different vertical offsets across a 3-column grid.
  - **Text-Card Desert:** Drops 1 stock photo at the top and follows with 5+ consecutive screens of text-only cards or generic stock handshakes/smiling laptops.
  - **Inauthentic/Mismatched Portraits:** Low-res phone snaps mixed with studio headshots, 10-year-old founder photos, or obvious generic stock models pretending to be the team.

**Exact CSS Remediation:**
```css
.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 1.5rem;
  align-items: stretch;
}
.card {
  display: flex;
  flex-direction: column;
}
.card-footer,
.card .btn-primary {
  margin-top: auto;
}
```
