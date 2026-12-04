# UI Libraries, De-Slopping & Design Token Floors

Practical 3-tier component library selection, mandatory default-shadcn overrides, and non-negotiable CSS floors for `website-build-and-polish`.

---

## 1. The 3-Tier UI Library Strategy

Stop hand-rolling complex accessible primitives from scratch—and stop shipping stock component defaults that scream "AI-generated template."

| Tier | Purpose | Recommended Libraries | When to Use |
|---|---|---|---|
| **Tier 1: Foundations** | Accessible interactive primitives (focus traps, ARIA roles, keyboard nav, portals) | **shadcn/ui**, **Base UI**, **Radix UI** | Modals/dialogs, dropdowns, popovers, selects, tabs, accordions, switches, tooltips. |
| **Tier 2: Specialists** | Solved high-craft micro-surfaces where generic primitives feel clunky | **Sonner** (toasts), **Vaul** (touch-friendly mobile bottom drawers), **cmdk** (command palette), **NumberFlow** (smooth numeric transitions) | Feedback toasts, mobile nav/filter drawers, `⌘K` search/jump menus, live pricing toggles & counters. |
| **Tier 3: Bespoke Brand Surfaces** | Sections that carry brand identity and conversion storytelling | **Hand-authored semantic HTML + CSS Grid/Flexbox** | Hero sections, problem mirrors, 3–4 step plans, curated testimonial bands, editorial splits, footers. |

**Rule:** Never wrap every marketing section in default shadcn `<Card>` components with `rounded-xl border bg-card shadow-sm`. That single habit produces the unmistakable "v0/Lovable template" look.

---

## 2. Mandatory Default-Shadcn De-Slopping Protocol

Whenever using `shadcn/ui`, Tailwind, Radix, or Base UI, confirm that `tokens.css` (or Tailwind v4 `@theme`) overrides these **5 default tells** before building a single page:

1. **Kill Default Neutral Slate/Zinc Grays:** Replace pure `#ffffff` + `#f8fafc` + `#e2e8f0` + `#64748b` with tinted brand neutrals (warm paper/stone for editorial/consulting, deep slate-charcoal or ink-tinted surfaces for technical/developer brands).
2. **Override Default Border Radius:** Stock `--radius: 0.5rem` / `rounded-xl` everywhere looks generic. Choose an intentional posture:
   - *Editorial / Architectural:* `0px`–`2px` crisp corners (`--radius-sm: 2px; --radius-md: 4px;`).
   - *Warm Human / Modern SaaS:* Subtle `6px`–`8px` buttons paired with `12px` containers—never pill-shaped everything unless deliberately chosen as a brand motif.
3. **Replace Default Inter + System Stack:** Pair **at most 2 deliberate fonts** matched to the audience (e.g., editorial serif display + clean grotesque body; geometric display + humanist sans body; optional monospace strictly for data readouts/tags, never long paragraphs).
4. **Fix Muted Text & Dark-Mode Contrast:** Default `text-muted-foreground` often dips below WCAG AA 4.5:1—especially on dark backgrounds or inside inputs/labels. Hard-verify every ink/surface pair.
5. **Kill Purple/Indigo Gradients & Decorative Pill Badges:** Remove floating `✨ AI-Powered` rounded pills above every `<h1>` and neon purple-to-blue radial glows behind cards.

### One Token Source

The token file comes from `web-design-system-and-brand-tokens`, which installs with this skill. Its token architecture reference holds the verified light and dark `tokens.css`, and its theming reference holds the shadcn/Radix variable bridge. Do not write a second starter palette here.

The CSS below uses that contract's names: `--bg-canvas`, `--bg-surface`, `--bg-elevated`, `--ink-primary`, `--ink-secondary`, `--ink-muted`, `--accent-primary`, `--ink-on-accent`, `--border-subtle`, `--border-strong`, `--focus-ring`, `--font-display`, `--font-sans`, `--text-body`, `--text-ui`, `--leading-*`, `--measure-prose`, `--space-*` and `--radius-*`. If the project's existing token file uses other names, keep the project's names and map these to them.

### Dark-Mode Contrast Safety Rule

If building a dark theme (e.g., `#0d1117` or `#111315` canvas):
- Body ink must be **≥ `#e6e8eb`** (never pure `#ffffff` glare, never dim `#888`).
- Muted ink (`--ink-muted`) must be **≥ `#9aa3af`** on `#111315` (~6.8:1)—check `(required)` markers, timestamps, footer links, and placeholder-adjacent helper text explicitly.
- Inline links on dark surfaces must hit **≥ 4.5:1** contrast AND carry an underline (`text-underline-offset: 0.2em`) so link identity never relies on color alone.

---

## 3. Typography, Spacing & Readable Measure Floors

```css
body {
  font-family: var(--font-sans);
  font-size: var(--text-body);        /* 18px minimum */
  line-height: var(--leading-body);   /* 1.5 to 1.6 */
  color: var(--ink-primary);
  background: var(--bg-canvas);
  -webkit-font-smoothing: antialiased;
}

h1, h2, h3 {
  font-family: var(--font-display);
  line-height: var(--leading-tight);
  text-wrap: balance;
  margin-block: 0;
}

h1 { font-size: clamp(2.25rem, 4.5vw, 3.75rem); letter-spacing: -0.025em; }
h2 { font-size: clamp(1.75rem, 3vw, 2.5rem);    letter-spacing: -0.02em; }
h3 { font-size: clamp(1.25rem, 1.8vw, 1.5rem); }

/* Readable prose container */
.prose {
  max-width: var(--measure-prose);
}

/* Proximity grouping: tight inside unit, generous between sections */
.section {
  padding-block: var(--space-section);
}

.section-header {
  display: grid;
  gap: var(--space-3);            /* Heading + intro stay visually bonded */
  margin-bottom: 2.5rem;
  max-width: var(--measure-prose);
}

/* Primary & Secondary Button Hierarchy (min 16px, min 44px touch height) */
.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 48px;
  padding: 0.75rem 1.5rem;
  font-size: var(--text-ui);          /* 16px minimum */
  font-weight: 600;
  line-height: 1.2;
  border-radius: var(--radius-md);
  text-decoration: none;
  cursor: pointer;
}

.btn-primary {
  background: var(--accent-primary);
  color: var(--ink-on-accent);
  border: 1.5px solid var(--accent-primary);
}

.btn-secondary {
  background: transparent;
  color: var(--ink-primary);
  border: 1.5px solid var(--border-strong);
}

.btn:focus-visible {
  outline: 2px solid var(--focus-ring);
  outline-offset: 3px;
}
```

---

## 4. Precision Baseline Alignment & Intentional Mobile CSS

Uneven card bottoms, drifting prices, and jagged 3-column endings destroy perceived craft. Lock alignment in CSS **and** copy-edit parallel columns to matched word counts (~15–18 words each).

```css
/* Equal-height card grid with locked button/price baselines */
.card-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1.75rem;
  align-items: stretch;
}

.card {
  display: flex;
  flex-direction: column;
  padding: var(--space-8);
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-lg);
}

.card-body {
  margin-top: 0.75rem;
  color: var(--ink-secondary);
}

/* Forces prices, tags, and CTAs onto one exact horizontal baseline across cards */
.card-footer {
  margin-top: auto;
  padding-top: 1.5rem;
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

/* Intentional Mobile Layout (never let desktop grids just squish) */
@media (max-width: 768px) {
  .card-grid {
    grid-template-columns: 1fr;
    gap: 1.25rem;
  }

  .cta-group {
    display: flex;
    flex-direction: column;
    gap: 0.75rem;
  }

  .cta-group .btn {
    width: 100%;                      /* Easy thumb tap on mobile */
  }
}
```

### Signature Brand DNA Checklist (1 Motif, 2–4 Touchpoints)

Pick **one** subtle visual motif tied to the business (never literal clip-art) and apply it consistently:
- Example A (Architectural Consultancy): `1px` crisp structural hairline rules + `8px` corner registration marks on hero photo frame, pull-quote band, and footer divider.
- Example B (Editorial Strategist): A `3px` accent left-border rule on the featured testimonial, step numbers in small-caps tabular serif, and matching callout borders.
- Example C (Cloud/Infra Engineering): Clean inline SVG topology schematics drawn strictly with `var(--border-strong)`, `var(--accent-primary)`, and `var(--ink-primary)`—breaking up text sections while looking native to the page.
