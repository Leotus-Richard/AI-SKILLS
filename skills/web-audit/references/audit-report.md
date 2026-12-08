# Audit report template and triage rules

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
