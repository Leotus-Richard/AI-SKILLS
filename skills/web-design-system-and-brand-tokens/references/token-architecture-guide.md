# Token Architecture & WCAG Contrast Guide

Grounded in **Alla Kholmatova's *Design Systems*** (functional vs. perceptual patterns),
**Stephanie Stimac's *Design for Developers*** (color, type scale, spacing rhythm, Gestalt
hierarchy), and real-world dark-mode audit findings (muted grays, `(required)` markers, and
colored links failing contrast on dark canvases).

---

## 1. Functional vs. Perceptual Patterns (Why Tokens Must Be Semantic)

Kholmatova divides every design system into two interlocking halves:

- **Functional Patterns** are tangible UI building blocks that solve user tasks (buttons, form
  inputs, navigation bars, tables, modals). They should rarely change semantics across themes.
- **Perceptual Patterns** are the sensory styles expressing brand personality (color palette,
  typography, border treatment, spacing cadence, motion curves).

**Architectural Rule:** Components must consume **semantic tokens** (`--bg-surface`,
`--ink-primary`, `--accent-link`, `--border-subtle`)—never raw hex codes (`#141920`) and never
primitive palette names (`--gray-400`, `--amber-500`). Swapping light/dark themes or refreshing
brand hues then happens strictly at the semantic layer without touching component markup.

### 3-Tier Token Stack

```text
Tier 1: Primitives   (--raw-obsidian-950: #0d1014)   <- Raw palette values; NEVER used directly in components
Tier 2: Semantics    (--bg-canvas: var(--raw-obsidian-950)) <- Intent & surface/ink contract; verified by verify_tokens.py
Tier 3: Component    (--btn-primary-bg: var(--accent-primary)) <- Optional per-component aliases (e.g., shadcn mapping)
```

---

## 2. Dark-Mode & Light-Mode Contrast Pitfalls (Hard-Won Audit Rules)

Automated audits consistently catch four silent WCAG 2.1 failures in AI-generated stylesheets:

1. **The Muted-Gray Trap in Dark Mode:** Designers copy `#6B7280` (Tailwind `gray-500`, 4.8:1 on
   white) straight into dark mode on `#111827`, where it collapses to **3.7:1 (FAIL)**.
   - *Fix:* On dark canvases (`#0D1014`–`#161B22`), muted text MUST stay at `#9AA5B4` or brighter
     (**≥5.5:1** on surface, **≥6.5:1** on canvas) so metadata, captions, timestamps, and
     `(required)` form hints remain effortlessly legible.
2. **Gold, Amber, Cyan & Brand-Blue Links:** Saturated mid-tone brand accents often pass on one
   theme and fail miserably on the other:
   - Warm gold `#C89B3C` hits 6.8:1 on `#0D1014` (PASS), but drops to **2.5:1** on `#FAF8F4`
     (FAIL). Light mode MUST shift to a deeper shade like `#8A5A00` (**5.7:1** on `#FAF8F4`).
   - Cobalt `#2563EB` hits 5.1:1 on `#FFFFFF` (PASS), but drops to **3.4:1** on `#0D1014` (FAIL).
     Dark mode MUST lighten links to `#7AA7FF` (**7.8:1** on `#0D1014`).
3. **Ghost Borders & Form Inputs (WCAG 1.4.11 Non-Text Contrast):** Subtle card dividers can be
   quiet (`--border-subtle`), but **interactive input borders, checkboxes, radios, and focus
   rings** MUST reach **≥3.0:1** against the adjacent canvas (`--border-control`).
4. **Disabled vs. Muted Confusion:** Never use a low-contrast "disabled" gray for active captions,
   helper text, table headers, or placeholder labels. Real helper text is read by every user and
   requires ≥4.5:1 contrast.

### Contrast Verification Thresholds

| Element Class | WCAG 2.1 AA Floor | Target Craft Floor |
|---|---|---|
| Body prose (`--ink-primary` on `--bg-canvas` / `--bg-surface`) | **4.5:1** | **≥ 7.0:1 (AAA)** |
| Secondary / muted / hint / `(required)` text (`--ink-muted`) | **4.5:1** | **≥ 5.5:1** |
| Inline links & accent text (`--accent-link`) | **4.5:1** | **≥ 5.5:1** (+ underline) |
| Button label on solid accent (`--ink-on-accent` on `--accent-primary`) | **4.5:1** | **≥ 7.0:1** |
| Large display headings (≥24px regular or ≥18.66px bold) | **3.0:1** | **≥ 7.0:1** |
| Form input borders, checkboxes, icons, `:focus-visible` rings | **3.0:1** | **≥ 4.5:1** |

---

## 3. Typography Scale & Floor Rules

- **Desktop Body Floor:** `1.125rem` (**18px**) minimum for marketing/editorial prose (`line-height: 1.6`).
  Data-dense SaaS application tables/controls may use `1rem` (**16px**) body, never dropping
  primary UI inputs/buttons below `16px` (which also prevents iOS Safari auto-zoom on input focus).
- **Compact Metadata Floor:** `0.875rem` (**14px**) strictly for uppercase labels, badges,
  timestamps, and table column headers—never multi-sentence prose.
- **Readable Measure:** Cap long-form prose containers at `max-width: 68ch` (never wider than
  `75ch` / `~800px`) to prevent eye-tracking fatigue across wide monitors.
- **Zoom-Safe Fluid `clamp()`:** Always combine `rem` + `vw` inside the preferred argument
  (`clamp(2.25rem, 1.5rem + 2.5vw, 3.75rem)`). Pure `vw` ignores user browser zoom and violates
  WCAG 1.4.4 Resize Text.
- **Proximity Rule (Gestalt):** Margin *above* a heading (`--space-heading-top: 2.5rem`) MUST be
  at least 2×–3× larger than the margin *below* it (`--space-heading-bottom: 0.75rem`) so every
  heading visually bonds to the paragraph it introduces.

---

## 4. Production Reference `tokens.css` (Dual-Theme, WCAG-Verified)

Every foreground/background pair below is pre-verified to pass `scripts/verify_tokens.py`:

```css
/* ==========================================================================
   tokens.css — Semantic Design System Tokens (Light + Dark)
   Verify after any color edit: python3 scripts/verify_tokens.py tokens.css
   ========================================================================== */

:root,
[data-theme="light"] {
  color-scheme: light;

  /* --- Surfaces --- */
  --bg-canvas: #faf8f4;        /* Primary page canvas (warm paper) */
  --bg-surface: #ffffff;       /* Cards, panels, inputs */
  --bg-elevated: #f1ede5;      /* Recessed strips, subtle table headers */

  /* --- Ink (Text) --- */
  --ink-primary: #171614;      /* Primary headings & body (17.2:1 on canvas) */
  --ink-secondary: #3f3c36;    /* Lead paragraphs, subheadings (10.3:1 on canvas) */
  --ink-muted: #5c574f;        /* Captions, hints, (required) markers (6.8:1 on canvas) */

  /* --- Brand Accent & Links --- */
  --accent-primary: #8a5a00;   /* Primary CTA fill (5.7:1 on canvas) */
  --accent-hover: #6e4700;     /* Hover/active CTA fill */
  --ink-on-accent: #ffffff;    /* Text on --accent-primary (6.0:1) */
  --accent-link: #1d4ed8;      /* Inline hyperlinks (6.3:1 on canvas, 6.7:1 on surface) */

  /* --- Borders & Focus --- */
  --border-subtle: #ded8cc;    /* Decorative hairline dividers */
  --border-control: #787166;   /* Input/checkbox borders (4.5:1 on canvas — WCAG 1.4.11) */
  --border-strong: #4a453e;    /* Secondary button outlines, active frames */
  --focus-ring: #1d4ed8;       /* :focus-visible outline (6.3:1 on canvas) */

  /* --- Semantic Status (Text / Icon Ink) --- */
  --status-success: #166534;   /* 6.8:1 on canvas */
  --status-warning: #92400e;   /* 6.5:1 on canvas */
  --status-danger: #b91c1c;    /* 6.1:1 on canvas */
  --status-info: #1e40af;      /* 8.2:1 on canvas */

  /* --- Typography --- */
  --font-display: "Newsreader", Georgia, "Times New Roman", serif;
  --font-sans: "Plus Jakarta Sans", -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, monospace;

  --text-xs: 0.875rem;                               /* 14px: metadata/labels only */
  --text-ui: 1rem;                                   /* 16px: inputs, buttons, nav floor */
  --text-body: 1.125rem;                             /* 18px: desktop prose floor */
  --text-lead: clamp(1.25rem, 1.15rem + 0.4vw, 1.5rem);
  --text-h3: clamp(1.375rem, 1.2rem + 0.6vw, 1.75rem);
  --text-h2: clamp(1.875rem, 1.5rem + 1.4vw, 2.625rem);
  --text-h1: clamp(2.375rem, 1.75rem + 2.6vw, 4rem);

  --leading-tight: 1.12;
  --leading-snug: 1.3;
  --leading-body: 1.62;
  --measure-prose: 68ch;
  --measure-wide: 78rem;

  /* --- Fixed Spacing Scale (4px base) --- */
  --space-1: 0.25rem;   /* 4px */
  --space-2: 0.5rem;    /* 8px: minimum touch-target gap */
  --space-3: 0.75rem;   /* 12px: heading-to-body proximity */
  --space-4: 1rem;      /* 16px: compact element gap */
  --space-6: 1.5rem;    /* 24px: card padding / grid gap */
  --space-8: 2rem;      /* 32px: group separation */
  --space-12: 3rem;     /* 48px: major block separation */
  --space-section: clamp(4.5rem, 7vw, 7rem);

  /* --- Deliberate Radius Scale (Technical Editorial) --- */
  --radius-sm: 2px;
  --radius-md: 4px;
  --radius-lg: 6px;
  --radius-pill: 9999px;

  /* --- Motion --- */
  --ease-standard: cubic-bezier(0.2, 0, 0, 1);
  --duration-fast: 140ms;
  --duration-base: 200ms;
}

[data-theme="dark"] {
  color-scheme: dark;

  /* --- Surfaces --- */
  --bg-canvas: #0d1014;        /* Warm obsidian canvas */
  --bg-surface: #151a22;       /* Primary card & panel surface */
  --bg-elevated: #1e2530;      /* Popovers, hover rows, elevated strips */

  /* --- Ink (Text) --- */
  --ink-primary: #f2f4f7;      /* 17.3:1 on canvas, 15.6:1 on surface */
  --ink-secondary: #cfd6e0;    /* 12.9:1 on canvas, 11.6:1 on surface */
  --ink-muted: #9aa5b4;        /* 7.5:1 on canvas, 6.7:1 on surface, 5.7:1 on elevated */

  /* --- Brand Accent & Links --- */
  --accent-primary: #e5b85c;   /* Signal brass CTA fill (10.7:1 on canvas) */
  --accent-hover: #f0ca7a;     /* Hover CTA fill */
  --ink-on-accent: #14110a;    /* Dark ink on brass CTA (10.5:1) */
  --accent-link: #7eb0ff;      /* Inline links (8.5:1 on canvas, 7.6:1 on surface) */

  /* --- Borders & Focus --- */
  --border-subtle: #28313e;    /* Decorative hairline dividers */
  --border-control: #6e7b8d;   /* Input/checkbox borders (4.3:1 on surface — WCAG 1.4.11) */
  --border-strong: #8794a8;    /* Secondary button outlines */
  --focus-ring: #7eb0ff;       /* :focus-visible outline (8.5:1 on canvas) */

  /* --- Semantic Status (Text / Icon Ink) --- */
  --status-success: #5eead4;   /* 12.8:1 on canvas */
  --status-warning: #fbbf24;   /* 11.6:1 on canvas */
  --status-danger: #fca5a5;    /* 9.6:1 on canvas */
  --status-info: #93c5fd;      /* 10.6:1 on canvas */
}
```

---

## 5. Tailwind CSS v4 `@theme` Bridge

When using Tailwind CSS v4, import `tokens.css` first and expose semantic utilities via `@theme inline` so `bg-canvas`, `bg-surface`, `text-ink`, `text-muted`, `text-accent-link`, and `font-display` react automatically to `[data-theme="dark"]` without duplicating dark-mode utility classes (`dark:text-gray-400`) across every component:

```css
@import "tailwindcss";
@import "./tokens.css";

@theme inline {
  --color-canvas: var(--bg-canvas);
  --color-surface: var(--bg-surface);
  --color-elevated: var(--bg-elevated);

  --color-ink: var(--ink-primary);
  --color-ink-secondary: var(--ink-secondary);
  --color-ink-muted: var(--ink-muted);

  --color-accent: var(--accent-primary);
  --color-accent-hover: var(--accent-hover);
  --color-on-accent: var(--ink-on-accent);
  --color-link: var(--accent-link);

  --color-border-subtle: var(--border-subtle);
  --color-border-control: var(--border-control);
  --color-border-strong: var(--border-strong);
  --color-focus: var(--focus-ring);

  --color-success: var(--status-success);
  --color-warning: var(--status-warning);
  --color-danger: var(--status-danger);
  --color-info: var(--status-info);

  --font-display: var(--font-display);
  --font-sans: var(--font-sans);
  --font-mono: var(--font-mono);

  --radius-sm: var(--radius-sm);
  --radius-md: var(--radius-md);
  --radius-lg: var(--radius-lg);
}
```
