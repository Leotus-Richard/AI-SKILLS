# Impeccable Steering Verbs — Execution Playbook

Concrete playbooks, before/after CSS & HTML rules, and pass/fail criteria for all 8 post-build steering modes in `premium-web-craft-polish`.

---

## 1. `ban-ai-slop` — Purge Generic AI & Default-Template Tells

**Target Symptoms:** Soft-gray cards (`#f8fafc`), purple/indigo radial glows, `rounded-xl border shadow-sm` shadcn card spam, floating sparkle pill badges above `<h1>`, Inter-everywhere flatness, and generic filler copy.

### Concrete Replacement Rules

| AI-Slop Tell (Remove) | Bespoke Replacement (Ship) |
|---|---|
| Floating pill badge `✨ Powered by Next-Gen AI` above `<h1>` | Delete it, or replace with plain typographic eyebrow (`14px`, regular/medium weight, normal case, zero pill border). |
| `bg-gradient-to-r from-indigo-500 via-purple-500 to-pink-500` | Single disciplined accent color on tinted neutral canvas (`--bg-canvas`, `--accent-primary`). |
| Every section wrapped in `rounded-xl border bg-slate-50 shadow-sm` | Use open whitespace, hairline `1px` dividers, and surface shifts (`--bg-elevated`) instead of boxing every paragraph. |
| Default shadcn `--radius: 0.5rem` + Inter + Zinc grays | Brand-tuned radius (`2px–4px` editorial or `6px–8px` crisp SaaS), intentional 2-font pairing, tinted warm/cool neutrals. |
| *"Whether you're a startup or enterprise, we've got you covered."* | Specific audience + concrete outcome copy. |

```css
/* BEFORE: Generic AI / default shadcn card soup */
.feature-card {
  background: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 16px;
  box-shadow: 0 10px 25px -5px rgba(99, 102, 241, 0.15);
}

/* AFTER: Restrained, architectural brand surface */
.feature-item {
  padding-top: 1.5rem;
  border-top: 1px solid var(--border-subtle);
  background: transparent;
}
```

**Pass Criteria:** Cover the logo—does the page still look unmistakably tied to its specific industry and brand rather than a starter template?

---

## 2. `polish` — Execute the 7 Boring Details

Run sequentially across every section of the page:

1. **Proximity Spacing:** Heading-to-body gap (`12px–20px`) must always be ≤ 1/3 of section-to-section gap (`64px–96px`). Pull-quotes get an isolated band with `padding-block: 4rem`.
2. **Typography & Contrast Floors:** Body ≥ `18px` (`line-height: 1.5–1.6`), UI/buttons ≥ `16px`, normal text ≥ `4.5:1` WCAG AA contrast. Kill `11px` uppercase `letter-spacing: 0.15em` faint gray tags.
3. **Hero Caveman Check:** Confirm 2-second clarity of offer, benefit, and 2–5 word primary CTA label.
4. **1 Signature Brand Motif (2–4 Touchpoints):** Add one restrained repeatable mark (e.g., `8px` hairline corner brackets on hero photo + pull-quote frame + footer mark).
5. **Copy-Matched Visual Cadence:** Never let > 2 consecutive text-only bands stack without a copy-matched photograph or clean inline SVG schematic.
6. **Skimmable Testimonials:** Trim verbatim to 2–3 sentences, bold 4–6 impact words, show full name + role + real photo.
7. **Baseline & Column Parity:**

```css
.pricing-grid {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 1.5rem;
  align-items: stretch;
}
.pricing-card {
  display: flex;
  flex-direction: column;
}
.pricing-card .cta-wrap {
  margin-top: auto;
  padding-top: 1.5rem;
}
```

And edit parallel column descriptions to ±2 words of each other (e.g., 16, 17, 16 words) so bottoms finish on the exact same line.

---

## 3. `typeset` — Editorial Typography & Reading Ergonomics

**Target Symptoms:** Weak scale jumps between `h1`/`h2`/`h3`, overly wide 120-character lines, monospace abused for body prose, orphan single words on headlines, jagged numbers in tables/metrics.

```css
:root {
  --font-display: "Instrument Serif", Georgia, serif;
  --font-sans: "Satoshi", "Plus Jakarta Sans", sans-serif;
  --font-mono: "JetBrains Mono", ui-monospace, monospace;
}

/* Fluid optical scale with tight display tracking */
h1 {
  font-family: var(--font-display);
  font-size: clamp(2.5rem, 5vw, 4.25rem);
  line-height: 1.06;
  letter-spacing: -0.025em;
  text-wrap: balance;
}

h2 {
  font-family: var(--font-display);
  font-size: clamp(1.85rem, 3.2vw, 2.75rem);
  line-height: 1.12;
  letter-spacing: -0.02em;
  text-wrap: balance;
}

/* Sans body for effortless long-form reading — reserve mono for UI chrome/readouts */
p, li {
  font-family: var(--font-sans);
  font-size: clamp(1.0625rem, 1rem + 0.25vw, 1.1875rem); /* ~18–19px desktop */
  line-height: 1.6;
  max-width: 68ch;                                       /* Never exceed 75ch */
  text-wrap: pretty;
}

/* Tabular numerals for metrics, prices, and step numbers */
.metric, .price, .step-index, td.num {
  font-variant-numeric: tabular-nums;
}

/* Monospace strictly for short technical metadata, never paragraphs */
.kicker-meta {
  font-family: var(--font-mono);
  font-size: 0.875rem;
  letter-spacing: 0.02em;
  color: var(--ink-muted);
}
```

**Pass Criteria:** Every paragraph stays ≤ `75ch`, monospace is restricted to metadata/code/readouts (never body paragraphs), headings have unmistakable scale contrast (≥ 2× body for `h1`), and numbers align vertically.

---

## 4. `bolder` — Dial Up Editorial Presence & Visual Tension

**Use when:** The page is clean and readable, yet forgettable and safe.

- **Switch from symmetric 12-col centering to compound grids** (`2+3` or `3+4` tracks — see `references/art-direction-and-editorial-grids.md`).
- **Amplify typographic scale contrast:** Push `h1` to `clamp(3rem, 6.5vw, 5.25rem)` with tight `1.02` leading and generous negative space around it.
- **Create a single decisive dark/light tonal band inversion** (e.g., warm light page anchored by one deep ink-charcoal proof or CTA band with high-contrast cream typography).
- **Use full-bleed or asymmetrically cropped art-directed visuals** instead of tiny centered thumbnails inside padded cards.

---

## 5. `quieter` — Dial Down Noise to Linear-Style Calm Confidence

**Use when:** The UI feels cluttered, overly colorful, or visually fatiguing (ideal for developer tools, B2B SaaS, and high-trust technical consultancies).

- **Collapse color count:** 90% neutral surfaces + ink, 1 single semantic brand accent reserved strictly for primary CTAs and active states.
- **Replace drop shadows with 1px hairline borders** (`border: 1px solid color-mix(in oklab, var(--ink-primary) 10%, transparent)`).
- **Soften contrast between adjacent chrome surfaces** (subtle 2%–4% lightness steps between canvas, sidebar, and cards) while keeping **text** contrast strictly ≥ 4.5:1.
- **Lower display weight & size slightly** (`font-weight: 500` instead of `800`), letting crisp alignment and whitespace carry authority.

---

## 6. `distill` — Ruthless Subtraction (*Designing Product Simplicity*)

**Use when:** Every element is screaming for attention and the page feels heavy.

**Subtraction Checklist (Cut in This Order):**
1. Delete decorative pill badges, floating stat stickers, and icon circles that repeat the heading text verbatim.
2. Unwrap single-column or 2-column content from unnecessary bordered cards—let typography and a `1px` top rule separate items instead.
3. Collapse 3+ competing CTAs in a section down to **1 primary** + **≤1 secondary**.
4. Remove secondary metadata or rarely used actions from default view into progressive disclosure (`<details>` or hover/click overflow popover).
5. Cut redundant intro paragraphs that repeat the `<h2>` in slightly different words.

---

## 7. `delight` — Purposeful Micro-Interaction Craft

**Use when:** Static polish is solid and interactive elements need tactile responsiveness without gimmicks.

- Implement tooltip hover-delay warm-up (`450ms` initial / `0ms` warm switch).
- Add origin-aware directional motion on menus and sliding tab indicators (`160ms`, `cubic-bezier(0.22, 1, 0.36, 1)`).
- Add submenu safe-triangle hover corridors.
- Add crisp tactile press feedback (`transform: scale(0.985)` on `:active`) and Vaul/Sonner polish.
- Wrap all motion in `prefers-reduced-motion: reduce` overrides.
*(Full implementation recipes in `references/linear-micro-interactions.md`.)*

---

## 8. `harden` — Real-World Edge-Case & Contrast Stress Test

**Use when:** Preparing to merge or launch—test every assumption that breaks outside ideal demo data.

| Stress Dimension | What to Inject & Verify |
|---|---|
| **Copy Extremes** | Test a 2-word headline vs. a 14-word headline; a 32-character unbroken email/URL (`overflow-wrap: anywhere`); 1-line vs. 4-line card bodies. |
| **UI States** | Verify explicit designs for **Empty**, **Loading (skeleton matching exact height to avoid CLS)**, **Error (actionable message)**, and **Success** states. |
| **Dark-Mode Contrast** | Audit `--ink-muted`, disabled vs. active labels, `(required)` markers, input borders, and colored inline links against dark surfaces (`≥ 4.5:1` text, `≥ 3:1` UI graphics). |
| **Mobile & Zoom** | Test at `375px` viewport width and `200%` browser text zoom: zero horizontal overflow (`overflow-x` clean), zero clipped buttons, `≥ 44px` tap targets. |
| **Keyboard & Focus** | Tab through every interactive element: crisp `:focus-visible` ring (`2px solid`, `3px` offset), zero trapped focus, logical tab order. |
