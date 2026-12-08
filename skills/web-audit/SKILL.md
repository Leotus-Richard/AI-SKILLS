---
name: web-audit
description: "Audit websites, homepages, landing pages, sales pages, Astro/React/HTML/CSS repos, screenshots, or web copy against a 20-point full-stack rubric or a 12-point Quick Credibility & Copy rubric backed by a static HTML/CSS/tokens/llms.txt script. Use to score or diagnose cheap, generic, or AI-generated designs, conversion, launch readiness, StoryBrand copy, dark-mode WCAG contrast, forms and wizards, mobile ergonomics, Core Web Vitals, ethical/privacy UX, or AEO readiness. Also covers competitor positioning and distribution when requested in a marketing website audit. For greenfield page builds use web-marketing-pages, for post-build visual steering use web-visual-polish, and for brand tokens use web-brand-tokens."
metadata:
  version: "2.2.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# Web Audit

Diagnose why a website quietly loses high-value buyers, fails accessibility or performance gates, or gets ignored by AI answer engines — then deliver a concrete, prioritized P0/P1/P2 fix plan with exact file targets, before/after copy rewrites, and drop-in HTML/CSS patches.

## Choose the Right Audit Mode

Select the mode automatically based on the user's inputs (state the chosen mode in the Executive Verdict):

| Mode | Trigger / Input | Scope |
|---|---|---|
| **Quick Credibility & Copy Audit (12 Points)** | Copy draft, single screenshot, wireframe, or user explicitly asks for a quick messaging/credibility pass | Points **1–10** + **12** + CTA/Next-Step hierarchy (backward-compatible with the 12-point StoryBrand + craft baseline) |
| **Full-Stack Production Audit (20 Points)** | Live URL, local repo (Astro/Next.js/HTML/CSS), SaaS app/dashboard, multi-step intake flow, or pre-launch review *(default for code/live sites)* | All **20 Points** across all **5 Pillars** + `scripts/audit_html.py` static verification |

> If code or screenshots are absent for specific visual/technical dimensions, mark those points `Not Visible` instead of guessing, and audit every verifiable dimension thoroughly.

---

## Prerequisites

- The site: a local repository, built HTML, a copy draft or screenshots.
- Python 3 for `scripts/audit_html.py`, with no packages.

## Instructions: Audit Workflow

### Step 1 — Gather Context & Conversion Goal
Before scoring a single pixel or headline, confirm (from the user's prompt or the site itself):
1. **Target Buyer Persona** — who is buying, what problem they are actively feeling, and what visual register signals trust to *them* (not the founder's taste).
2. **Primary Offer & Primary Conversion Goal** — the single main action (e.g., book a discovery call, start a trial, submit an intake) plus at most one softer next step (e.g., take an assessment, view pricing).
3. **Surface Type & Code Access** — marketing homepage, dedicated launch/sales page, multi-step wizard, SaaS dashboard, or full repository.

### Step 2 — Run Deterministic Static Checks (When Code Is Available)
Whenever HTML, Astro, or CSS files are accessible locally, run the bundled zero-dependency verifier **before** manual inspection so objective failures are captured without drift:

```bash
python3 scripts/audit_html.py <file-or-directory>
# Machine-readable JSON output:
python3 scripts/audit_html.py <file-or-directory> --json
# CI / pre-launch gate (exits 1 if any FAIL is found):
python3 scripts/audit_html.py <file-or-directory> --strict
```

The script deterministically verifies:
- Single `<h1>` presence and non-generic text (catches missing/duplicate `<h1>` and template leftovers like `"Home 2"`)
- Heading outline integrity (`h1 -> h2 -> h3` without skipped levels)
- `<img>` accessibility & CWV attributes (missing `alt`, missing `width`/`height` CLS risks, hero image with `loading="lazy"` LCP anti-pattern, non-modern format hints)
- Unlabelled `<input>`, `<select>`, and `<textarea>` controls
- Missing `<meta name="viewport">` or `<main>` landmarks
- WCAG 2.1 contrast ratios across CSS hex custom properties (`--bg`/`--surface` vs `--text`/`--ink`/`--muted`/`--accent` in `tokens.css` / `.css` / `<style>`)
- Presence of `llms.txt` / `public/llms.txt`

Feed every `FAIL` and `WARN` from `scripts/audit_html.py` directly into the matching rubric points and P0/P1 findings.

`scripts/audit_html.py` sits in this skill's folder, so give its full path when the working directory is the project. It needs Python 3 and no packages, reads the files it is given, makes no network requests and changes nothing. If Python 3 is not available, write "Static script not run" in the verdict and check the same items by hand.

An audit request is a request for a report. Do not edit the site's files during the audit; the patches in the report are proposals until the user asks for the fixes.

### Step 3 — Evaluate Against the 5-Pillar, 20-Point Rubric
Load **only** the reference rubric files required for your audit mode (progressive disclosure):
- **Quick Mode (12 pts):** Read [rubric-pillars-1-2-copy-craft.md](references/rubric-pillars-1-2-copy-craft.md) and Sections 9, 10, 12 of [rubric-pillars-3-4-ux-perf-ethics.md](references/rubric-pillars-3-4-ux-perf-ethics.md).
- **Full-Stack Mode (20 pts):** Read all three reference files:
  - [references/rubric-pillars-1-2-copy-craft.md](references/rubric-pillars-1-2-copy-craft.md) — Points 1–8 (Messaging, Conversion, Visual Craft, Anti-AI-Slop)
  - [references/rubric-pillars-3-4-ux-perf-ethics.md](references/rubric-pillars-3-4-ux-perf-ethics.md) — Points 9–16 (WCAG Contrast, Inclusive HTML, Forms/Wizards, Mobile Touch, Dashboards, CWV/Images, Ethics, Privacy)
  - [references/rubric-pillar-5-aeo-readiness.md](references/rubric-pillar-5-aeo-readiness.md) — Points 17–20 (`llms.txt`, Pricing/Capability Semantics, JSON-LD, Agent/AEO Readiness)

#### Master 20-Point Rubric Overview (`*` = Included in 12-Point Quick Mode)

**Pillar 1 — Messaging, Conversion & Goal Alignment**
1. `*` **Headline Clarity, Semantic `<h1>`, Caveman Test & Next-Step CTA Hierarchy:** 2-second clarity (outcome, what you do, who it's for, what to click), real `<h1>`, 1 filled primary CTA + ≤1 outlined softer next-step CTA with 2–5 word action labels.
2. `*` **Resume Homepage, Hero-vs-Guide & In-the-Pool Problem Framing:** Line-by-line *"Could this go on my resume?"* filter; problem section *"markets in the pool"* using the client's surface frustration before expert diagnosis.
3. `*` **5-Section Homepage Flow, Offer Separation & 3–4 Step Client-Side Plan:** Enforces the 5-section sequence (1. Outcome Hero, 2. In-the-Pool Problem, 3. Offer + 3–4 visualizable client-side steps — never internal ops jargon, 4. Guide Authority + Named Proof, 5. Primary + Softer Next Step) and buyer-question order on dedicated offer/launch pages.
4. `*` **Personal Results-Focused Proof, Launch Readiness & Goal-Alignment Leaks:** Curated 2–3 sentence named testimonials with real photos and bolded impact lines; flags anonymous/soft praise, raw review screenshots, draft placeholders, unhooked forms, and conflicting footer/nav links (e.g., "Open to full-time roles" on a consulting company site).

**Pillar 2 — Visual Craft, Art Direction & Anti-AI-Slop**
5. `*` **AI-Slop Tropes, Default-Shadcn Tells & Audience Fit:** Flags soft-gray card walls, purple/indigo gradients, uncustomized shadcn defaults, boilerplate slogans (*"Whether you're X or Y, we've got you covered"*), and founder-taste vs buyer-expectation mismatches.
6. `*` **Brand System Cohesion, Font Discipline & Signature Brand DNA:** ≤2 font families (+ optional mono for UI readouts), crisp vector logo, consistent semantic palette, and 1 subtle signature brand motif repeated across 2–4 touchpoints.
7. `*` **Proximity Spacing, Vertical Rhythm & Readable Prose Measure:** Uniform section padding (~60px+), tight heading-to-body proximity (~24–32px), and desktop prose constrained to `≤800px` (~60–75ch).
8. `*` **Edge/Baseline Alignment, Copy-Matched Imagery & Visual Anchors:** Equal card heights (`align-items: stretch`, `margin-top: auto` on card CTAs/prices), matched parallel column word counts, cohesive authentic photography, and technical diagrams/photos breaking up text walls.

**Pillar 3 — Accessibility, Forms & Mobile Ergonomics**
9. `*` **Typography Scale & WCAG Contrast Floors:** ≥18px desktop body, ≥16px UI/buttons, WCAG AA ≥4.5:1 (7:1 body target), explicitly auditing dark-mode muted grays, `(required)` markers, and colored links in `tokens.css`.
10. `*` **Semantic HTML, Heading Outline, Keyboard & Screen-Reader Inclusivity:** Landmarks, zero skipped heading levels, `:focus-visible` rings, color-independent active nav indicators, toggleable shortcuts, native/ARIA interactive components.
11. **Form & Multi-Step Wizard Completion:** Visible `<label for>`, single-column flow, primary submit CTA **inline beneath the final step** (never stranded in a separate right rail), top error summary, forgiving validation, aligned checkbox grids.
12. `*` **Mobile Touch Ergonomics:** ≥44–48px touch targets (or the project's larger minimum) with ≥8px spacing, thumb-zone primary actions, intentional short-block mobile stacking, zero horizontal overflow.
13. **Complex Pattern & Dashboard Usability:** Data-driven form (chips, right-aligned `tabular-nums`, timelines over raw timestamp tables, summary rollup charts), semantic-only color, progressive-disclosure popovers, scannable pricing/comparison tables.

**Pillar 4 — Performance, Ethics & Privacy Trust**
14. **Image Optimization & Core Web Vitals Readiness:** AVIF/WebP + `srcset`/`sizes`, explicit `width`/`height`, hero `fetchpriority="high"` with zero above-the-fold `loading="lazy"`, subsetted WOFF2 fonts, lean JS budget (LCP ≤ 2.5s, INP ≤ 200ms, CLS ≤ 0.1).
15. **Ethical Persuasion & Anti-Dark-Pattern Audit:** Zero fake urgency/timers, confirmshaming, drip pricing, or roach-motel cancellations; honest reassurance microcopy at anxiety points.
16. **Privacy & Consent UX:** Symmetric Accept/Reject consent buttons, data-minimized intake forms, zero pre-checked marketing opt-ins, plain-language privacy microcopy.

**Pillar 5 — AI-Era Discoverability (AEO) & Machine Readability**
17. **Machine-Readable Twin Assets:** Valid `/llms.txt`, optional `/llms-full.txt` or `.md` twin routes, clean SSR/HTML content accessible without client-JS execution.
18. **Unambiguous Pricing, Capabilities & Comparison Semantics:** Plain semantic HTML tables for pricing/tiers/specs, standardized 3-tier value proposition, "Best for / Not for" clarity, head-to-head comparison pages.
19. **Structured Data & Entity Clarity:** Valid JSON-LD (`Organization`, `Service`/`Product`/`SoftwareApplication`, `Offer`, `FAQPage`) matching visible copy verbatim, plus clean canonical metadata.
20. **Agent Actionability & Off-Site AI Surfaces:** Discoverable API/CLI/MCP docs where relevant, OpenAI Business Hub readiness, and 4-scenario AEO prompt-eval gap diagnosis.

*(In 12-Point Quick Mode, separate CTA Button Hierarchy & Next-Step Clarity into its own row alongside the 11 starred points above to produce the exact 12-row scorecard.)*

---

### Step 4 — Deliver the Standardized Audit Report

Always structure your report in this exact order so the user (or an implementation agent) can execute fixes immediately:

```markdown
# Website Audit Report — <Site / Project Name>

## 1. Executive Verdict
- **Audit Mode:** Full-Stack Production Audit (20-Point) | Quick Credibility & Copy Audit (12-Point)
- **Ship Readiness:** `BLOCKED (P0s Present)` | `NEEDS WORK` | `SHIP-READY`
- **Score Summary:** X Pass · Y Needs Work · Z Fail · W Not Visible
- **Static Script Result:** `audit_html.py` -> X PASS / Y WARN / Z FAIL *(or "No local code provided")*
- **Core Diagnosis (2–3 sentences):** Lead with the highest-leverage conversion or trust blocker. Never bury messaging failures under visual nitpicks.

## 2. Scorecard Table
| # | Pillar | Check | Status | Concrete Evidence / Finding |
|---|---|---|---|---|
| 1 | Messaging | Headline, `<h1>` & Caveman Test | Fail | `<h1>` reads "Welcome" (`src/pages/index.astro:14`); outcome unclear in 2s. |
| ... | ... | ... | ... | ... |

## 3. Prioritized Action Plan

### P0 — Critical Launch Blockers (Fix Before Driving Traffic)
*(Broken trust, unreadable contrast, unlabelled/broken submit flows, placeholder/conflicting copy, vague hero, LCP/CLS traps)*
- **[P0-1] <Title>** — Target: `<file/page>` (Point #X)
  - **Why it costs buyers:** 1–2 sentences grounded in buyer behavior or WCAG/CWV impact.
  - **Before -> After Copy Rewrite** *(when messaging/CTA/proof)* or **Exact Patch** *(HTML/CSS/tokens)*:
    ~~~css
    /* exact drop-in fix */
    ~~~

### P1 — High-Impact Conversion, Craft & AEO Upgrades (Fix Next)
*(5-section flow, In-the-Pool framing, 3–4 step Client-Side Plan, named results proof, shadcn de-slopping, alignment, llms.txt, JSON-LD)*
- **[P1-1] <Title>** — Target: `<file/page>` (Point #X)
  - Includes concrete Hero-and-Guide two-line rewrite, rewritten 3–4 step Client-Side Plan, or exact CSS/HTML specs (`max-width: 800px`, `font-size: 18px`, `align-items: stretch`, `margin-top: auto`).

### P2 — Medium Polish & Scale Hardening
*(Signature brand DNA motif, dashboard progressive disclosure, comparison pages, AEO prompt-eval battery)*
```

#### Severity Triage Rules (P0 vs P1 vs P2)
- **P0 — Critical Launch Blockers:** Any failure that breaks trust, usability, or accessibility before driving paid or organic traffic:
  - Headline fails the 2-second Caveman Test or `<h1>` holds template text (`"Home 2"`, `"Welcome"`).
  - Classic Resume Homepage stacking founder bio/credentials above the buyer's problem.
  - Launch-readiness or goal-alignment leaks (draft placeholders, broken/unhooked forms, conflicting personal links in a company footer).
  - WCAG AA contrast failures (`<4.5:1` on body, muted labels, `(required)` markers, or links), unlabelled form inputs, or stranded right-rail submit CTAs on multi-step wizards.
  - Missing `<meta name="viewport">`, horizontal overflow blocking mobile CTAs, hero `loading="lazy"` LCP penalty, missing `width`/`height` causing severe CLS, or deceptive dark patterns / asymmetric consent walls.
- **P1 — High-Impact Conversion, Craft & AEO Upgrades:** Fixes that meaningfully raise close rates, visual authority, and AI citations:
  - Re-sequencing into the 5-section homepage flow (or $100k launch buyer-question order), rewriting internal ops steps into a 3–4 step Client-Side Plan, and upgrading testimonials to named 2–3 sentence results-focused quotes.
  - Eliminating AI-slop tropes, default-shadcn tells, uneven card baselines (`align-items: stretch` / `margin-top: auto`), and full-width prose (`max-width: 800px`).
  - Adding `/llms.txt`, semantic HTML pricing/capability tables, and `Organization`/`Service`/`FAQPage` JSON-LD.
- **P2 — Medium Polish & Scale Hardening:** Signature brand DNA motifs, dashboard progressive disclosure, head-to-head comparison pages, OpenAI Business Hub setup, and the 4-scenario AEO prompt-eval battery.

#### Mandatory Concrete Deliverables (Never Ship Abstract Critiques)
Whenever Pillar 1 or Pillar 2 issues exist, include all four concrete deliverables inside the Action Plan:
1. **Two-Line Hero-and-Guide Rewrite:** Tangible buyer outcome + specific differentiation/method + 1 filled primary CTA (2–5 words) and 1 outlined softer next-step CTA.
2. **In-the-Pool Problem Rewrite:** Surface frustration written in Voice-of-Customer language before introducing the expert's deeper diagnosis.
3. **3–4 Step Client-Side Plan Rewrite:** Visualizable steps framed from the client's seat (replacing internal operational steps).
4. **Exact Technical Patches:** Copy-pasteable HTML/CSS/token diffs (`max-width: 800px`, `font-size: 18px`, `align-items: stretch`, `margin-top: auto`, verified dark/light hex tokens, `<picture>` + `fetchpriority="high"`, JSON-LD snippets).

---

## Optional competitor and distribution review

When requested as part of a marketing audit, append the relevant section after the usual action plan. Keep evidence from this review outside the 12- or 20-point score.

- **Competitor positioning.** Select peers serving the same buyer and use case. Compare like pages and offers on audience, stated promise, proof, next step, and price if published. Give a source and observation date for each comparison. For the audited site, propose a testable message or proof change tied to a specific page. Record inaccessible pages or unverified competitor claims as coverage limits.
- **Distribution opportunities.** Start from a specific buyer question and identify where buyers publicly discuss it. Report a source link, the community or channel context, and an appropriate response or content idea. Rank ideas by buyer fit and evidence of demand. Label traffic or conversion impact unmeasured unless supported by analytics or an experiment.

## Available Scripts

| Script | Purpose | Arguments |
| --- | --- | --- |
| `scripts/audit_html.py` | Static checks on an HTML, Astro or CSS file or a site directory, reported as PASS, WARN and FAIL findings. Reads only. | `path`, `--json`, `--strict` (exit code 1 when any FAIL is found). |

Run it with `python3` and the script's full path. In a host that provides a `run_script` tool, pass that tool the same script path and arguments.

## Handoff to Specialist Skills (Implementation Loop)

This skill works by itself and requires no other skill. The patches in its report are complete enough to apply as written.

When the user asks to **fix** the audited issues rather than only review them, a specialist skill does the deeper job when it is installed. Route a fix to it only then; otherwise apply the patch from the report and say which specialist work was left out:
- Messaging, 5-section homepage, or launch-page rewrite → `web-marketing-pages`
- Brand palette, `BRAND.md`, `tokens.css`, or WCAG contrast matrix → `web-brand-tokens`
- Forms, multi-step wizards, ARIA widgets, dashboards, or consent banners → `web-ui-patterns`
- Post-build visual craft, steering verbs, art direction, or micro-interactions → `web-visual-polish`
- Image pipelines, `<picture>`/AVIF, font loading, or CWV budgets → `web-performance`
- `llms.txt`, Markdown twins, JSON-LD, or AEO prompt evals → `web-ai-discoverability`

The `web-accessibility-rules` skill, when installed, sets fixed house rules for components and forms. Score points 10 to 12 against those rules as well: touch targets of 50×50px in new components, labels above inputs with no floating labels, and a grouped error summary. Name the rule behind each finding. A target between 44px and 50px in an existing design is a finding to report, not a failure of point 12.

## Examples

**Request:** "Here is our repo. We launch next week. Why does the homepage feel cheap, and is anything going to embarrass us?"

**Expected result:** Full-Stack mode, stated in the verdict. The static script run on the repo and its counts quoted. A 20-row scorecard with file and line evidence, unverifiable rows marked `Not Visible`, and a P0/P1/P2 plan in which every item has a target file and an exact rewrite or patch. Messaging failures are ranked above visual ones. No file in the repo is changed.

**Check the result:**

- The verdict names the mode, the ship-readiness state and the script result (or says the script was not run).
- Every `FAIL` from the script appears in the scorecard.
- No row claims a measured LCP, INP or CLS unless a measurement was supplied or taken.
- Every P0 and P1 item has a target and a concrete before/after, not general advice.

---

## Non-Negotiable Gotchas

1. **Never fix design before messaging:** No typography, alignment, or micro-interaction upgrade rescues a vague headline or a resume homepage. Always rank Pillar 1 failures above Pillar 2 polish.
2. **Ban vague advice:** Never write *"improve spacing"*, *"tighten copy"*, or *"boost contrast"*. Supply exact pixel/rem/ch targets, exact contrast ratios, concrete before/after copy rewrites, and exact target files.
3. **Respect buyer context over aesthetic dogma:** A stark minimalist layout still fails if it feels cold or alien to the target buyer; a dense engineering dashboard fails if treated like a brochure.
4. **Never fabricate visual or runtime findings:** If you only have copy or partial code, mark unverifiable visual/performance items `Not Visible` and list what is needed to verify them.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The script is not found | A relative path was used | Give its full path in this skill's folder |
| Python 3 is missing | No interpreter | Write "Static script not run" and check by hand |
| Many points are `Not Visible` | Only copy or partial code was supplied | List what each one needs |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
