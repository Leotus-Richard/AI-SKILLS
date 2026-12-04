# Rubric Reference — Pillars 3 & 4: UX, Accessibility, Performance, Ethics & Privacy (Points 9–16)

Use this reference when scoring **Points 9–16** in Full-Stack Mode (and Points **9, 10, 12** in 12-Point Quick Mode). Cross-reference every finding with the deterministic output from `scripts/audit_html.py` whenever local code is available.

---

## Pillar 3 — Accessibility, Forms & Mobile Ergonomics (Points 9–13)

### Point 9: Typography Scale & WCAG Contrast Floors (Dark & Light Mode)

**What It Evaluates:** Legible sizing floors and objective WCAG 2.1 contrast across *every* text role — especially the subtle dark-mode and light-mode contrast traps that designers and AI builders routinely miss.

- **Pass:**
  - **Size Floors:** Desktop body copy is **≥18px** (`1.125rem`) with `line-height: 1.5–1.7`; UI controls, buttons, nav links, and form inputs are **≥16px** (`1rem`) — preventing iOS Safari auto-zoom on inputs.
  - **WCAG Contrast Floors:**
    - Normal text (`<18pt` / `<24px`, or `<14pt` bold): **≥4.5:1** minimum (WCAG AA), **≥7:1** target for primary body copy (WCAG AAA).
    - Large text (`≥24px` regular or `≥18.66px` bold) & UI component boundaries/icons/focus rings: **≥3.0:1**.
  - **High-Risk Token Traps Verified Clean:** Muted secondary text (`--ink-muted`), form `(required)` / helper text, placeholder text, table metadata, and colored inline links/accents on dark or tinted surfaces all pass **≥4.5:1** in `tokens.css` (confirmed via `scripts/audit_html.py`).
  - Zero tiny tracked-out all-caps micro-labels (`10px–11px`, `letter-spacing: 0.2em`) in low-contrast gray.
- **Needs Work:**
  - Primary body text passes, but secondary captions, timestamps, or accent link colors fall into the `3.2:1–4.4:1` dead zone, or desktop body sits at `15px–16px`.
- **Fail (P0):**
  - Body text or form labels fail WCAG AA (`<4.5:1`), e.g., `#6b7280` muted gray on `#0b0f14` dark surface (`3.9:1`), dimmed cyan/blue/amber accent links failing `4.5:1` on dark cards, or light-gray `#9ca3af` body copy on white (`2.5:1`).
  - Body copy `<15px`, or form inputs `<16px` causing mobile zoom friction.
  - `(required)` markers or error messages relying on low-contrast red (e.g., `#dc2626` on `#0a0a0a` is only `4.0:1` — fails AA!).

**Exact Dark-Mode Contrast Patch Example (`tokens.css`):**
```css
:root[data-theme="dark"] {
  --bg-canvas: #0b0f14;
  --bg-surface: #121821;
  --ink-primary: #f3f6fa;        /* >16:1 on --bg-canvas, >14:1 on --bg-surface (AAA) */
  --ink-muted: #9fb0c4;  /* ~7.8:1 on --bg-canvas, ~6.8:1 on --bg-surface (AA+/AAA) */
  --accent-link: #60a5fa; /* ~7.4:1 on --bg-canvas, ~6.5:1 on --bg-surface (AA+) */
  --status-danger: #f87171; /* ~7.1:1 on --bg-canvas (replaces failing #dc2626) */
}
```

---

### Point 10: Semantic HTML, Heading Outline, Keyboard & Screen-Reader Inclusivity

*(Grounded in Heydon Pickering's **Inclusive Design Patterns** & **Inclusive Components**)*

**What It Evaluates:** Whether keyboard users, screen-reader users, and assistive technologies can navigate and operate every control reliably.

- **Pass:**
  - **Landmarks & Skip Link:** Proper `<header>`, `<nav aria-label="...">`, `<main>`, `<footer>`, and a visible-on-focus `"Skip to main content"` link.
  - **Heading Outline:** Strict hierarchical order (`h1 -> h2 -> h3`) with zero skipped levels (verified by `scripts/audit_html.py`) and zero headings used purely for font styling.
  - **Native Semantics First:** Interactive elements use `<button type="button">` for actions, `<a href="...">` for navigation, `<dialog>` for modals, and `<details>/<summary>` for simple disclosures — never `<div onclick>` or `<span>` pseudo-buttons.
  - **Keyboard & Focus Craft:** Clear `:focus-visible` ring (≥3:1 contrast, never `outline: none` without replacement); full `Tab` / `Enter` / `Space` / `Escape` / arrow-key support on tabs, menus, and modals (with focus trap & return-focus on dialog close).
  - **Color-Independent Indicators:** Active nav items, selected tabs, validation errors, and inline links use non-color cues (underline, border bar, icon, bold weight) in addition to hue.
  - **Inclusive Details:** Meaningful `alt` text on informative images (`alt=""` on purely decorative visuals), `aria-live="polite"` for async toasts/status messages, toggleable custom single-key keyboard shortcuts (so screen readers / speech-control users aren't hijacked), and `@media (prefers-reduced-motion: reduce)` support.
- **Needs Work:**
  - Mostly semantic, but skips a heading level (`h1 -> h3`), omits a skip link, or relies solely on color to highlight the current nav link.
- **Fail (P0 if keyboard traps or unclickable `<div onclick>` block core flow; P1 otherwise):**
  - Clickable `<div onclick>` / `<span onclick>` buttons unreachable via `Tab`, removed focus outlines (`*:focus { outline: none }`), missing `alt` attributes on informative images, or custom modals that do not close on `Escape` / trap focus.
  - Missing `<main>` landmark or broken heading hierarchy across pages.

---

### Point 11: Form & Multi-Step Wizard Completion

*(Grounded in Adam Silver's **Form Design Patterns** + real-world intake/wizard review findings)*

**What It Evaluates:** Whether lead-capture, checkout, and multi-step intake forms minimize abandonment and eliminate structural submission traps.

- **Pass:**
  - **Explicit Visible Labels:** Every `<input>`, `<select>`, and `<textarea>` has a persistent visible `<label for="...">` positioned above the field (never placeholder-only labels that vanish on focus; verified by `scripts/audit_html.py`).
  - **Single-Column Flow & Clean Control Alignment:** Single-column field stack for predictable scanning; checkbox/radio groups use `align-items: start` with explicit vertical gap (`gap: 0.75rem`) so multi-line labels align cleanly with the control; custom `<select>` styling preserves an unmistakable dropdown chevron and native keyboard accessibility.
  - **Inline Primary Submit Placement (Multi-Step Wizard Rule):** The primary submit / continue CTA lives **inline directly beneath the active step's final field** in the natural reading flow. A sticky right rail (if present) serves *only* as a live order/scope summary — never stranding the sole submit button away from the form.
  - **Cross-Page / Step State Persistence:** Pre-selected services or step answers survive page transitions (`sessionStorage`/URL state/form state) with clear progress feedback (`Step 2 of 4`).
  - **Forgiving Validation & Accessible Error Summary:** Validates on submit/blur (not aggressively on every first keystroke), tolerates spaces/dashes in phone/card numbers, displays a top error summary that takes focus, is labelled by its heading and has anchor links to invalid fields (`aria-invalid="true"`, `aria-describedby`), and places concise reassurance microcopy near submit (response SLA, no-spam note).
- **Needs Work:**
  - Labels exist, but multi-column form fields force zigzag scanning, validation fires too early on keystroke, or error messages lack field-level `aria-describedby` links.
- **Fail (P0):**
  - **Stranded Submit CTA:** Primary submit button sits disconnected in a separate right-hand sidebar while the bottom of the form ends in dead space (critical wizard drop-off trap).
  - **Unlabelled Inputs / Placeholder-Only Labels:** Missing `<label for>` associations, making forms unusable for screen readers and confusing once typing begins.
  - **Broken / Punitive Validation:** Generic `"Form error"` with no field indication, clearing all user input on validation failure, or unhooked form submission.

---

### Point 12: Mobile Touch Ergonomics

*(Grounded in Steven Hoober's **Touch Design for Mobile Interfaces**)*

**What It Evaluates:** Whether mobile visitors can read, tap, and convert comfortably one-handed without pinching, hunting, or horizontal scrolling.

- **Pass:**
  - **Viewport & Zero Overflow:** Valid `<meta name="viewport" content="width=device-width, initial-scale=1">` (never `maximum-scale=1` or `user-scalable=no`); zero horizontal overflow at `375px` viewport width.
  - **Touch Target Floors:** All interactive buttons, links, checkboxes, tabs, and close icons have a minimum **`44px × 44px`** hit area (target **`48px × 48px`**) with **≥8px** spacing between adjacent targets to prevent fat-finger mis-taps. Where the project sets a larger minimum, such as 50×50px, score against the larger one.
  - **Thumb-Zone Ergonomics:** Primary mobile navigation, filters, and key CTAs are reachable in the lower-middle / bottom thumb zone (e.g., bottom sheet/drawer for mobile menus and filters rather than tiny top-corner controls).
  - **Intentional Mobile Stacking:** Short scannable blocks, collapsed tables/cards tailored for portrait reading, and readable typography rather than a shrunken desktop layout.
- **Needs Work:**
  - Stacks without overflow, but secondary nav/footer links or icon buttons fall into `28px–38px` hit targets, or tables require awkward horizontal scrolling without a hint.
- **Fail (P0 if core CTA/nav is broken or clipped; P1 otherwise):**
  - Missing `<meta name="viewport">` or `user-scalable=no` blocking pinch-zoom accessibility.
  - Horizontal overflow breaking layout at `375px–390px`, overlapping text, or tiny clustered tap targets (`<32px`) on primary nav/forms.

---

### Point 13: Complex Pattern & Dashboard Usability

*(Grounded in Kole Jain's **The 3 Dashboard UI Flaws** & Vitaly Friedman's **Smart Interface Design Patterns Checklists**)*

**What It Evaluates:** SaaS dashboards, data tables, pricing matrices, and faceted search/filtering surfaces. *(Mark `Not Visible` on simple marketing landing pages with no dashboard, pricing table, or complex data surface.)*

- **Pass:**
  - **Flaw 1 Avoided — Data Drives Form:**
    - Bounded enum categories (status, role, tier) render as scannable **semantic chips/badges**, not plain text walls.
    - Numeric columns use `font-variant-numeric: tabular-nums` and are **right-aligned** (headers too) for instant magnitude scanning.
    - Chronological event logs render as **grouped timelines** rather than raw timestamp-sorted spreadsheet tables.
    - Dense tables/logs are preceded by a concise **summary rollup chart or KPI strip** so users see trends before drilling down.
    - Inactive/archived rows are visually muted; long strings truncate cleanly with full-text access rather than blowing out row heights.
  - **Flaw 2 Avoided — Semantic Color & Identity Anchors:** Color is reserved strictly for *semantic meaning* (healthy/warning/critical, active selection, chart series) rather than decorative rainbow clutter; people/orgs carry crisp avatars or initials for instant visual anchoring.
  - **Flaw 3 Avoided — Progressive Disclosure:** Secondary row actions, dense metadata, and bulk filters tuck cleanly behind hover/focus popovers, kebab menus, or expandable drawers so primary rows remain scannable.
  - **Pricing & Comparison Tables (Smart Interface Patterns):** ≤4 tiers, clear recommended highlight, monthly/annual toggle preserving context, sticky headers on long feature comparisons, and unambiguous plain-text check/value cells.
- **Needs Work:**
  - Functional table/dashboard, but left-aligned numbers without `tabular-nums`, or too many inline action buttons repeated on every single row.
- **Fail (P1):**
  - Classic amateur dashboard: identical wall of unformatted text columns, decorative rainbow colors with no semantic key, raw timestamp tables with no summary rollup, or cluttered row action strips obscuring the data itself.

---

## Pillar 4 — Performance, Ethics & Privacy Trust (Points 14–16)

### Point 14: Image Optimization & Core Web Vitals Readiness

*(Grounded in Addy Osmani's **Image Optimization** & **Success at Scale**)*

**What It Evaluates:** Technical speed foundations affecting LCP (`≤2.5s`), INP (`≤200ms`), and CLS (`≤0.1`).

- **Pass:**
  - **Modern Formats & Responsive Delivery:** Raster photos use **AVIF / WebP** (via `<picture>` + `<source type="image/avif">` / `webp` or CDN auto-negotiation) with `srcset` and accurate `sizes` attributes; hero image ≤150KB.
  - **LCP Hero Protection:** Above-the-fold LCP hero image uses `fetchpriority="high"` (and `<link rel="preload" as="image">` when CSS/JS discovered) and **NEVER** has `loading="lazy"` (verified by `scripts/audit_html.py`).
  - **Zero CLS Media:** Every `<img>`, `<video>`, and embed declares explicit `width` and `height` attributes (or CSS `aspect-ratio`) so space is reserved before decode (verified by `scripts/audit_html.py`). Below-the-fold images use `loading="lazy" decoding="async"`.
  - **Vectors & Fonts:** Diagrams, icons, and logos are optimized SVGs (never rasterized text PNGs). Web fonts are self-hosted subsetted WOFF2 with `font-display: swap` (and size-adjusted fallbacks where needed).
  - **Lean JS Budget:** Marketing sites target static HTML / partial hydration (e.g., Astro islands) with initial JS ≤100KB gzipped; third-party scripts deferred so main-thread INP stays ≤200ms.
- **Needs Work:**
  - Images have `width`/`height` and no lazy hero, but ship legacy unoptimized `.jpg`/`.png` files without AVIF/WebP or load 4+ heavy Google Font weights.
- **Fail (P0 for lazy-loaded hero LCP or severe CLS; P1 for unoptimized formats/bloat):**
  - Hero/first image carries `loading="lazy"` (direct LCP penalty).
  - Images missing `width` and `height` causing visible layout jumps (`CLS > 0.1`).
  - Multi-megabyte unresized PNG/JPEG hero photos, rasterized text diagrams, or massive client-side SPA bundles shipping megabytes of JS for a static brochure site.

---

### Point 15: Ethical Persuasion & Anti-Dark-Pattern Audit

*(Grounded in Paul Boag's **Click! How to Encourage Clicks Without Shady Tricks** & **The Ethical Design Handbook**)*

**What It Evaluates:** Whether conversion tactics build durable trust or rely on manipulative patterns that trigger buyer skepticism and legal/reputational risk.

- **Pass:**
  - **Zero Dark Patterns:** No fake evergreen countdown timers, fabricated *"Only 2 spots left!"* scarcity, confirmshaming opt-out buttons (*"No thanks, I hate saving money"*), hidden fees revealed only at final checkout (drip pricing), deceptive pre-selected add-ons, or roach-motel cancellation flows (easy to subscribe online, phone-call required to cancel).
  - **Ethical Persuasion (*Click!*):** Uses honest urgency (real cohort dates/capacity), transparent pricing and terms up front, and **reassurance microcopy** positioned directly beside high-anxiety moments (next to CTA buttons, pricing cards, and email inputs: e.g., *"No credit card required · Cancel in 1 click · Reply within 1 business day"*).
- **Needs Work:**
  - No deceptive tricks, but omits helpful reassurance microcopy at high-friction steps (e.g., booking/checkout buttons leave buyers wondering about cost, spam, or cancellation).
- **Fail (P0 for deceptive billing/roach-motel/fake timers; P1 for confirmshaming):**
  - Contains fake urgency/scarcity counters, confirmshaming modal dismissals, surprise checkout fees, forced account creation before showing pricing/shipping, or obstructive cancellation paths.

---

### Point 16: Privacy & Consent UX

*(Grounded in Heather Burns's **Understanding Privacy**)*

**What It Evaluates:** Whether cookie/consent flows and data collection treat user privacy as a first-class UX trust signal rather than a legal afterthought.

- **Pass:**
  - **Symmetric Consent Controls:** If analytics/marketing cookies require a consent banner, **"Accept"** and **"Reject"** (or *"Essential Only"*) carry **equal visual weight, size, and single-click accessibility** on the first layer — never hiding Reject three menus deep. *(Sites using zero non-essential cookies and privacy-first cookieless analytics pass automatically with no banner clutter!)*
  - **Data Minimization:** Forms ask only for fields strictly required to fulfill the request (e.g., no mandatory phone number, street address, or company revenue on a simple newsletter or initial contact form).
  - **Zero Pre-Checked Marketing Opt-Ins:** Newsletter/promotional checkboxes are unchecked by default.
  - **Plain-Language Privacy Microcopy:** Short human-readable explanation right beside data inputs (e.g., *"Used only to send your audit report. Never sold or shared."*) plus an accessible, plain-English privacy policy link.
- **Needs Work:**
  - Consent banner is symmetric, but intake forms ask for 2–3 unnecessary fields without explaining why, or lack concise privacy reassurance next to email capture.
- **Fail (P0 for asymmetric dark-pattern consent or pre-checked marketing opt-ins; P1 for bloated data grabs):**
  - **Asymmetric Consent Banner:** Giant high-contrast `"Accept All"` button paired with a hidden grey `"Manage Preferences"` link requiring multiple clicks to decline.
  - Pre-checked marketing/partner-sharing opt-in checkboxes, or full-screen cookie walls blocking visitors from reading basic product information.
  - Excessive mandatory fields on top-of-funnel forms (asking for phone, budget, LinkedIn, and address just to download a checklist).
