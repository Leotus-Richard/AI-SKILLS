# `BRAND.md` Machine-Readable Agent Contract Template

Drop `BRAND.md` into the root of any web repository (and reference it from `CLAUDE.md`,
`AGENTS.md`, or your MCP brand-context server) so every coding agent, design pass, and component
PR adheres to the exact same visual language.

Inspired by **AIGA x FLORA** (machine-readable brand guidelines for agentic/MCP workflows),
**Alla Kholmatova's *Design Systems*** (perceptual vs. functional patterns), and
**`pbakaus/impeccable`** (persistent project design context).

---

## How to Use This Template

1. Copy the Markdown block below into `<repo-root>/BRAND.md`.
2. Replace every concrete example value with the project's actual intake answers—never leave
   bracketed notes or "TBD" fields in a committed `BRAND.md`.
3. Keep the file scannable (120–220 lines) so agents can load it in full without context bloat.
4. Update `BRAND.md` whenever a deliberate visual decision changes; treat it as code.

---

## Drop-In `BRAND.md` Template (Filled Reference Example: B2B Cloud Engineering Studio)

```markdown
# BRAND.md — Northstar Systems Design Contract

> **Machine-Readable Design Constitution.** Every page, component, stylesheet, and copy edit in
> this repository MUST comply with this specification. When visual taste is ambiguous, obey the
> explicit rules below rather than defaulting to generic Tailwind or shadcn/ui presets.

## 1. Brand Essence & Positioning

- **Brand Name:** Northstar Systems
- **Primary Audience:** CTOs, VPs of Engineering, and Staff Infrastructure Engineers at 30–300
  person B2B SaaS companies.
- **2-Second Impression:** Calm engineering authority. Looks like a well-edited technical
  monograph paired with a precision instrument—never a hype-driven startup template.
- **Commercial Posture:** High-trust advisory & architecture firm. No SaaS self-serve gimmickry,
  no "free trial" confetti, no job-seeker portfolio signals.

---

## 2. Perceptual Patterns (How It Feels)

Perceptual patterns establish brand personality across every surface (Alla Kholmatova).

### 2.1 Color Posture & Theme Mode
- **Default Theme:** Dark-first (`[data-theme="dark"]` default, optional `[data-theme="light"]`
  high-contrast editorial paper mode).
- **Canvas Philosophy:** Warm obsidian (`#0D1014`) and layered slate-charcoal surfaces (`#141920`,
  `#1C232D`)—never pure `#000000` voids or cool blue-gray Tailwind defaults.
- **Primary Accent:** Signal Brass (`#E5B85C` on dark, `#8A5A00` on light)—used sparingly for
  primary CTAs, active indicators, and key numeric callouts. Never flood full-width sections with
  accent backgrounds.
- **Surface Separation:** Use `1px` crisp hairline borders (`--border-subtle`) and slight luminance
  shifts rather than heavy drop shadows or frosted-glass blur cards.

### 2.2 Typography Voice
- **Display & Headings:** `Newsreader` (optical serif, weight 500–600, tight tracking `-0.02em`)
  for editorial authority.
- **Body & UI:** `Plus Jakarta Sans` (weight 400–600), desktop body floor **`18px` (`1.125rem`)**,
  UI control floor **`16px` (`1rem`)**, prose max-width **`68ch`**.
- **Technical Readouts & Metadata:** `JetBrains Mono` reserved strictly for metrics, latency
  figures, code blocks, and numbered section indices (`01`, `02`, `03`). Never set paragraphs of
  body prose in monospace.

### 2.3 Signature Visual Motif (Exactly One)
- **Motif:** `1px` architectural corner ticks (`+` / L-brackets in `--border-strong`) paired with
  monospaced section indices (`01 / ARCHITECTURE`) on hero containers, case-study schematics, and
  primary callout panels.
- **Frequency Cap:** Apply on **2–4 focal touchpoints per page**. Never put corner ticks on every
  minor button, badge, or list item.

### 2.4 Imagery & Schematic Art Direction
- **Preferred Visuals:** Custom inline SVG architecture/data-flow schematics drawn strictly in
  `--ink-secondary`, `--border-strong`, and `--accent-primary`; candid editorial portraits with
  natural lighting and muted backgrounds.
- **Forbidden Visuals:** 3D isometric floating server cubes, glowing blue circuit brains, stock
  handshakes, or unstyled dark-mode screenshots without focal framing.

### 2.5 Explicit Anti-References & Banned AI Clichés
The following patterns are **strictly forbidden** in this repository:
- Purple, violet, or indigo hero gradients (`#6366f1`, `#8b5cf6`, mesh blobs).
- Un-customized shadcn/ui defaults (`zinc` palette, `0.5rem` radius everywhere, Inter/Geist font).
- Floating pill badges above every heading (`"✨ AI-Powered Infrastructure"`).
- Generic 3-column icon-in-circle feature grids with identical 2-line captions.
- Soft-gray cards on white (`#f9fafb` on `#ffffff`) with fuzzy `box-shadow` blobs.
- Decorative status dots or animated pulse rings on static marketing content.

---

## 3. Functional Patterns (How It Works)

Functional patterns govern concrete interface mechanics so pages feel coherent and predictable.

### 3.1 Layout & Density
- **Marketing Pages:** Generous vertical breathing room (`--space-section: clamp(4.5rem, 8vw, 7.5rem)`),
  strict vertical alignment across sibling columns, and equalized parallel card copy lengths.
- **Interactive Tools / Intake Wizards:** Single-column centered flow (`max-width: 42rem`) for
  forms; optional sticky read-only summary rail on desktop (`≥1024px`) while keeping the primary
  submit button **inline directly beneath the active step**.

### 3.2 Action & CTA Hierarchy
- **Primary CTA (max 1 per viewport):** Solid `--accent-primary` fill with `--ink-on-accent` text
  (verified ≥7:1 contrast), 2–5 word verb-first label (`Book Architecture Review`).
- **Secondary CTA:** `1px solid --border-strong` transparent button with `--ink-primary` text.
- **Text / Inline Link:** `--accent-link` with persistent `1px` underline (`text-underline-offset: 3px`)
  so links never rely on color alone.

### 3.3 Geometry & Motion
- **Border Radius:** Technical crispness—`--radius-sm: 2px` (inputs, tags), `--radius-md: 4px`
  (buttons, cards), `--radius-lg: 6px` (modals, panels). Never `rounded-2xl` or pill-shaped cards.
- **Motion Posture:** Purposeful and fast (`140ms–200ms cubic-bezier(0.2, 0, 0, 1)`). Respect
  `@media (prefers-reduced-motion: reduce)` by removing all non-essential transforms and
  transitions.

### 3.4 Accessibility Non-Negotiables
- WCAG 2.1 AA minimum on all text (**≥4.5:1** normal, **≥7:1** target on body copy, **≥3:1** on
  borders/controls/large headings).
- Visible `2px solid --focus-ring` with `2px` offset on `:focus-visible` for every interactive
  element.
- All touch targets ≥`44px × 44px` (`48px` preferred on mobile primary actions).

---

## 4. Copy Voice & Microcopy Guardrails

- **Voice:** Direct, peer-to-peer engineer speaking to a smart decision-maker. Concrete nouns and
  measurable outcomes over abstract adjectives.
- **Sentence Rhythm:** Mix crisp 8–12 word declarative sentences with 18–24 word explanatory
  sentences. Keep paragraphs ≤3 lines on desktop.
- **Reassurance Microcopy:** Place factual reassurance directly beside high-commitment controls
  (e.g., `"25-minute technical call with a principal engineer. No sales deck."`).
- **Banned Vocabulary (AI Slop Words):** Never use *delve, elevate, seamless, unleash, unlock,
  game-changer, cutting-edge, robust, leverage (as verb), empower, revolutionize, synergy,
  next-gen, frictionless*.

---

## 5. Agent & MCP Integration Context

```yaml
brand_contract_version: "1.0"
tokens_css_path: "src/styles/tokens.css"
tailwind_theme_path: "src/styles/theme.css"
ui_foundation: "shadcn/ui (Radix primitives)"
specialist_libraries:
  toasts: "sonner"
  mobile_drawers: "vaul"
  command_palette: "cmdk"
  animated_metrics: "number-flow"
verification_commands:
  contrast_check: "python3 scripts/verify_tokens.py src/styles/tokens.css"
required_checks_before_pr:
  - "Zero raw hex literals introduced outside src/styles/tokens.css"
  - "verify_tokens.py exits 0 across both dark and light scopes"
  - "No banned AI clichés or banned vocabulary present in modified pages"
  - "Body font-size >= 18px on desktop; all interactive controls >= 16px"
```

### Prompt Preamble for External Design / MCP Tools (FLORA, Figma MCP, Subagents)
When delegating visual asset generation or component authoring to another agent or MCP tool, pass
this 4-line summary verbatim:

> **Brand Context:** Northstar Systems — dark-first editorial-technical B2B cloud studio. Canvas
> `#0D1014`, elevated `#141920`, ink `#F2F4F7`, muted `#A3AEBD`, signal brass `#E5B85C`, crisp
> `1px` hairlines (`#2A3340`), `4px` max card radius, `Newsreader` headings + `Plus Jakarta Sans`
> body (≥18px) + `JetBrains Mono` metrics. Motif: `1px` architectural corner ticks. Ban purple
> gradients, glassmorphism, floating pills, and default shadcn zinc styling.
```

---

## Quick Adaptation Matrix by Brand Archetype

Use this table to tailor Section 2 when interviewing a client so two brands never receive the same
starter palette or geometry:

| Brand Archetype | Theme Default | Canvas / Accent Direction | Font Pairing | Radius Scale | Signature Motif |
|---|---|---|---|---|---|
| **Technical / DevTools / Cloud** | Dark-first | Warm obsidian `#0D1014` + brass `#E5B85C` or emerald `#4ADE80` | Serif or geometric display + clean sans + mono readouts | `2px / 4px / 6px` | `1px` corner ticks + `01` mono indices |
| **Editorial Consulting / Legal / Advisory** | Light-first | Warm paper `#FAF8F4` + deep ink `#171614` + oxblood `#8B2635` or forest `#1B4D3E` | High-contrast serif (`Newsreader` / `Fraunces`) + humanist sans | `0px / 2px / 4px` | Full-bleed `1px` editorial rules + pull-quote bars |
| **Modern B2B SaaS / Operations** | Light-first (+ Dark) | Cool alabaster `#F7F8FA` + slate ink `#111827` + cobalt `#1D4ED8` | Grotesque sans (`Instrument Sans` / `Satoshi`) + crisp sans | `4px / 8px / 12px` | Subtle grid background behind data schematics only |
| **Consumer / Tactile Product** | Light-first | Cream `#FBF7F0` + espresso `#1F1A17` + terracotta `#C2410C` | Expressive display + friendly humanist sans | `8px / 14px / 20px` | Custom hairline botanical/object spot illustrations |
