---
name: web-visual-polish
description: "Refine an existing website, landing page, or web app with visual polish, editorial art direction, or hover/menu/drawer micro-interactions. Use for AI/default-shadcn cleanup, bolder or quieter design, typography, grid rhythm, spacing, alignment or contrast, and competitor visual reference boards. Uses the steering verbs ban-ai-slop, polish, typeset, bolder, quieter, distill, delight and harden. For greenfield copy or page builds use web-marketing-pages, scored audits use web-audit, initial brand tokens use web-brand-tokens, component accessibility use web-ui-patterns, CWV or image compression use web-performance, and AEO or llms.txt use web-ai-discoverability."
metadata:
  version: "2.2.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# Web Visual Polish

Surgical **post-build** visual elevation, editorial art direction, and micro-interaction craft for websites and web apps that already have working copy and structure—replacing generic AI or template sameness with quiet, unmistakable human craft.

## Usage & Scope Boundaries

- **Use this skill when:**
  - The user already has a built site, landing page, or React/Astro/HTML codebase (especially from Lovable, v0, Bolt, Cursor, or default shadcn/Tailwind) and wants it visually elevated to look bespoke and human-crafted.
  - The user asks to steer a design in a specific direction: *"make it less vibecoded"*, *"make it bolder"*, *"tone down the noise"*, *"fix spacing/alignment/typography"*, *"break out of this 12-col Bootstrap grid"*, or *"add Linear-level micro-interactions."*
  - The user asks for a competitor visual reference board. Use the reference-board workflow below. The board can inform a future direction or support an existing design.
- **Do NOT use this skill for:**
  - Writing StoryBrand homepage copy, offer separation, or greenfield site builds from scratch → use `web-marketing-pages`.
  - Running a full scored 12-point or 20-point site audit with P0/P1/P2 backlog → use `web-audit`.
  - Authoring a net-new `BRAND.md` and token system before coding → use `web-brand-tokens`.

---

## Prerequisites

- For a polish pass, use a built site or page with working copy and structure and its HTML/CSS or project source.
- For a reference board, use a brand or design brief and competitor URLs, screenshots, or access to public pages.
- For the hardening checks: a browser at 375px width and at 200% zoom. Without one, the checks are reported as read from the code.

## Instructions for a competitor reference board

1. Identify the buyer, site type and design decision. Choose comparable pages serving a similar audience and page intent. Note any outlier included for a specific pattern.
2. Capture or inspect the relevant pages if the host can render them. For each reference card, record the URL, page region, date and viewport when known. Describe one observable choice in composition, type, hierarchy, CTA, or proof, then describe its relevance to the brief. If a page cannot be rendered, label text-only findings and leave visual details open.
3. Group related reference cards by design decision. Propose original treatments using the user's brand and constraints. Keep competitor artwork, copy and layouts as attributed reference material. A reference-board request ends with the board and directions. Apply changes only when the user also requests implementation.

## Step 1: Triage & Select Steering Verb(s)

Never run an unfocused *"make it prettier"* pass. Diagnose the exact visual symptom on screen, pick **1 to 3 named steering verbs** (the names come from Impeccable's vocabulary), and load only the matching reference file:

| Steering Verb | Symptom on Screen | Primary Transformation | Reference |
|---|---|---|---|
| **`ban-ai-slop`** | Looks like default v0, Lovable, or stock shadcn/Tailwind | Strip soft-gray cards, purple/indigo gradients, stock radius/fonts, decorative sparkle pill badges, and boilerplate AI phrasing | `references/impeccable-steering-verbs.md` |
| **`polish`** | Structurally sound, yet feels subtly amateur or "off" | Execute all **7 Boring Details** (proximity, contrast/size floors, caveman hero polish, 1 brand motif, image cadence, curated quotes, baseline alignment) | `references/impeccable-steering-verbs.md` |
| **`typeset`** | Copy feels flat, cramped, hard to scan, or lacks hierarchy | Fluid `clamp()` scale, optical leading/tracking, mono-chrome vs sans-body readability split, `text-wrap: balance`, `≤75ch` measure, `tabular-nums` | `references/impeccable-steering-verbs.md` |
| **`bolder`** | Layout feels timid, symmetrical, or stuck in 12-col boxes | Compound editorial grids (`2+3`, `3+4`), asymmetric spreads, dramatic display scale, decisive tonal contrast, art-directed photography & schematics | `references/art-direction-and-editorial-grids.md` |
| **`quieter`** | UI feels noisy, heavy-bordered, or visually loud | Linear-style calm density, `1px` hairline borders, single restrained accent, subtle surface steps, wider quiet negative space | `references/impeccable-steering-verbs.md` |
| **`distill`** | Too many nested cards, borders, badges, or competing widgets | Ruthlessly strip decorative containers, redundant borders, icon circles, and cognitive noise until only signal remains | `references/impeccable-steering-verbs.md` |
| **`delight`** | Interactions feel stiff, flickery, or stock-browser clumsy | Tooltip hover-delay warm-up, directional menu-open motion, submenu safe-triangle corridor, tactile Vaul/Sonner feedback, reduced-motion safe | `references/linear-micro-interactions.md` |
| **`harden`** | Only looks aligned with ideal 3-word demo text on desktop | Stress-test extreme copy lengths, empty/loading/error states, dark-mode muted-ink & link contrast, 200% zoom, and `375px` mobile viewports | `references/impeccable-steering-verbs.md` |

### Quick Symptom → Steering Combo Recipes

- *"This AI-built landing page looks like every Lovable/v0 template."* → **`ban-ai-slop` → `polish` → `typeset` → `harden`**
- *"The site is clean, but completely forgettable and looks like Bootstrap."* → **`distill` → `bolder` → `typeset`**
- *"Our SaaS marketing/app UI feels busy, loud, and slightly janky."* → **`quieter` → `distill` → `delight` → `harden`**
- *"Do a final pre-launch craft pass on spacing, alignment, and contrast."* → **`polish` → `harden`**

### Instant AI-Slop & Default-Shadcn Kill List (`ban-ai-slop`)

Replace only defaults that nobody chose. A font, palette, radius or motif that the brand, a `BRAND.md` or the user has pinned stays as it is.

| Generic AI / Template Tell (Remove) | High-Craft Replacement (Apply) |
|---|---|
| Soft-gray card spam (`#f8fafc`, `rounded-xl border shadow-sm`) | Open canvas whitespace, `1px` hairline dividers, and intentional surface shifts |
| Purple/indigo gradients & floating `✨ AI-Powered` hero pill badges | Single restrained brand accent on tinted neutral surface; plain typographic eyebrow or none |
| Stock shadcn `--radius: 0.5rem`, Zinc grays, Inter everywhere | Brand-specific radius (`2px–4px` editorial / `6px–8px` crisp SaaS), tinted neutrals, ≤ 2 fonts |
| Centered 3-card row repeated 4 times down the page | Alternating editorial rhythm: `2+3` split → pull-quote band → ruled steps → schematic visual |
| Faint `11px` wide-tracked uppercase micro-labels | Legible `15px–16px` sentence/title case labels meeting WCAG AA `≥ 4.5:1` |
| Boilerplate *"Whether you're X or Y, we've got you covered"* | Concrete audience-specific outcome copy and 2–5 word CTA labels |

---

## Step 2: Execute the 7 Boring Details (`polish` Baseline)

Whenever polishing any built surface, enforce these 7 quiet craft invariants that visitors feel immediately even when they cannot articulate why:

1. **Proximity Spacing (Visual Grouping):** Eliminate random vertical gaps that disconnect headings from their paragraphs and CTAs. Keep heading + body + CTA bonded tightly (`12px–24px` internal gap, always ≤ 1/3 of the `64px–96px` section gap). Give standalone brand statements and pull-quotes their own dedicated band of breathing room.
2. **Readability & Contrast Floors:** Enforce **≥ `18px`** desktop body (`line-height: 1.5–1.6`), **≥ `16px`** buttons/nav/UI labels, **≤ `75ch` (`800px`)** prose measure, and **WCAG AA ≥ `4.5:1`** contrast across light and dark themes. Explicitly audit dark-mode muted grays, `(required)` markers, and colored inline links; delete tiny wide-tracked all-caps tags.
3. **Above-the-Fold Caveman Sanity Check:** Tighten existing hero phrasing so a 2-second glance answers what is offered, how it helps, and what to click next. Delete interchangeable AI fillers (*"Whether you're X or Y, we've got you covered"*, empty 3-word slogans). Keep CTA labels to **2–5 words**.
4. **One Signature Brand DNA Detail:** Weave **1 subtle, non-cliché visual motif** tied to the brand's world across **2–4 touchpoints** (e.g., `8px` hairline corner brackets on photo frames, a `3px` accent rule on featured quotes, custom tabular step indices). Restraint builds brand recall; overuse creates clutter.
5. **Copy-Matched Visual Cadence:** Break up long stacks of styled text cards by pairing sections with cohesive real photography (`aspect-ratio` + intentional `object-position`) or minimalist **on-brand inline SVG schematics** bound directly to site CSS tokens (`var(--border-strong)`, `var(--accent-primary)`, `var(--ink-primary)`). Never place two bordered card grids back-to-back.
6. **Curated Testimonials for Skimmers:** Never dump raw multi-paragraph reviews. Trim verbatim quotes to **2–3 punchy sentences** (zero paraphrasing), prioritize comparative proof, include full name + role + real photo, and bold the **4–6 highest-impact words**.
7. **Precision Edge & Baseline Alignment:** Lock multi-column card prices, badges, and buttons onto identical horizontal baselines (`display: grid; align-items: stretch;`, card flex column + `margin-top: auto` on footers, or CSS `subgrid`) **and** copy-edit parallel benefit columns to matched word counts (~15–18 words each) so text lines end evenly.

---

## Step 3: Elevate Grids & Art Direction (`bolder` / `typeset`)

Break 12-column Bootstrap sameness with Andy Clarke's *Art Direction for the Web* techniques (full CSS in `references/art-direction-and-editorial-grids.md`):

- **Compound Grids:** Use **`2+3`** (`grid-template-columns: 2fr 1fr 1fr 2fr`) for asymmetric hero/about spreads and **`3+4`** (`3fr 1fr 2fr 2fr 1fr 3fr`) for offset editorial narratives with margin notes.
- **Typographic Readability Split:** Reserve monospace strictly for short UI chrome, indices, and technical readouts—keep body prose in a highly legible sans or serif with `text-wrap: pretty` and `tabular-nums` on numbers.
- **Section Rhythm Alternation:** Choreograph contrast across bands: asymmetric split → compact proof anchor → open offset prose → hairline-ruled steps → full-width schematic/visual → inverted closing CTA band.

```css
/* Drop-in craft floor + baseline alignment + compound 2+3 grid */
body { font-size: 1.125rem; line-height: 1.6; }
button, .btn, nav a { font-size: 1rem; min-height: 44px; } /* a floor: use the project's larger minimum where it has one */
.prose { max-width: min(800px, 75ch); text-wrap: pretty; }
h1, h2 { text-wrap: balance; letter-spacing: -0.02em; }

.card-grid { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 1.75rem; align-items: stretch; }
.card { display: flex; flex-direction: column; }
.card-footer { margin-top: auto; padding-top: 1.5rem; }

.grid-2-3 { display: grid; grid-template-columns: 2fr 1fr 1fr 2fr; gap: clamp(1.25rem, 2.5vw, 2.5rem); }
@media (max-width: 900px) {
  .card-grid, .grid-2-3 { grid-template-columns: 1fr; }
  .grid-2-3 > * { grid-column: 1 / -1; }
}
```

---

## Step 4: Apply Linear-Grade Micro-Interactions (`delight`)

Add calm, responsive interaction physics without gimmicks (full CSS/TS in `references/linear-micro-interactions.md`):

- **Tooltip Hover-Delay Warm-Up:** `450ms` delay on cold hover so accidental cursor sweeps stay quiet; `0ms` instant switch across sibling tooltips inside a `300ms` warm window (built into Radix/Base UI `Tooltip.Provider`).
- **Directional Menu & Tab Motion:** Slide `4px` from the trigger's actual `data-side` origin (`150ms–180ms`, `cubic-bezier(0.22, 1, 0.36, 1)`) and glide tab underlines smoothly to the active tab.
- **Submenu Safe-Triangle Corridor:** Protect diagonal cursor paths from parent item to open submenu so flyouts never collapse prematurely.
- **Tactile Controls & Reduced Motion:** Crisp `scale(0.985)` press feedback, Vaul mobile bottom drawers, Sonner stacked toasts with `Undo`, and strict `@media (prefers-reduced-motion: reduce)` overrides replacing spatial motion with instant `1ms` opacity switches.

```css
/* Linear-grade menu + press + reduced-motion floor */
:root { --ease-craft: cubic-bezier(0.22, 1, 0.36, 1); }
.btn { transition: background-color 140ms ease, transform 90ms ease; }
.btn:active:not(:disabled) { transform: scale(0.985); }
.menu[data-state="closed"] { opacity: 0; transform: translateY(-4px) scale(0.97); pointer-events: none; }
.menu[data-state="open"]   { opacity: 1; transform: translateY(0) scale(1); transition: 160ms var(--ease-craft); }

@media (prefers-reduced-motion: reduce) {
  .btn, .menu { transition-duration: 1ms !important; }
  .btn:active, .menu[data-state="closed"] { transform: none !important; }
}
```

---

## Step 5: Harden & Deliver (`harden`)

Run the pre-delivery hardening checklist before finishing any polish pass:

- [ ] **Extreme Copy Stress:** Verify long wrapped headings (12+ words), short 2-word titles, unbroken URLs/emails (`overflow-wrap: anywhere`), and 1-line vs. 4-line card bodies.
- [ ] **Real UI States:** Confirm intentional empty, height-matched loading skeleton, actionable error, and success states.
- [ ] **Dark & Light Contrast:** Verify `--ink-muted`, `(required)` markers, input borders, and colored inline links meet WCAG AA (`≥ 4.5:1` text, `≥ 3:1` UI graphics).
- [ ] **Viewport & Accessibility:** Confirm zero horizontal overflow at `375px` width, clean `200%` text zoom, visible `:focus-visible` rings, `≥ 44px` touch targets (or the project's larger minimum), and `prefers-reduced-motion` safety.

### Delivery Report Format

Always report back in three crisp sections:
1. **Applied Steering Verbs:** Exact verbs executed (e.g., `ban-ai-slop` + `polish` + `delight`).
2. **Concrete Before/After Changes:** Specific token overrides, grid/alignment fixes, copy trims, and micro-interaction patches made (with file paths).
3. **Hardening Sign-Off:** Confirmation of viewport, contrast, copy-parity, and reduced-motion verification. Say which items were checked in a rendered page and which were only read from the code.

## Examples

**Request:** "This landing page came out of an AI builder and looks like every other one. Copy and structure are fine. Make it look like ours."

**Expected result:** The combination `ban-ai-slop` → `polish` → `typeset` → `harden` is named. Stock radius, zinc grays and the default font are replaced through the project's tokens, the card soup becomes open bands with hairline rules, the 7 Boring Details are applied, and the three-section report lists the changes with file paths. The copy is not rewritten beyond trims.

**Check the result:**

- The report names the verbs that were applied.
- No pinned brand font, color or motif was replaced.
- Body text is at least `18px` on desktop, prose is at most `75ch` wide, and text contrast is at least `4.5:1` in every theme.
- Nothing overflows sideways at `375px`, and motion is removed under `prefers-reduced-motion`.
- The sign-off says what was checked in a rendered page and what was not.

## Using this with other skills

This skill works by itself and requires no other skill. Every skill named here is an optional companion. Hand off only to one that is installed; when it is not, say what work remains.

- **`web-design-playbooks`**, when installed, carries full playbooks named `polish`, `typeset`, `bolder`, `quieter`, `distill`, `delight` and `harden`. The verbs here are short forms of the same moves for marketing websites. With both installed, follow the Impeccable playbook for the chosen verb and keep its limits: stay inside an established identity, do not turn a refinement request into a redesign, and stop after its stated number of rounds. Use this skill for what it adds: the kill list, the 7 Boring Details, the compound grids and the micro-interaction values. `ban-ai-slop` exists only here.
- Weak StoryBrand messaging, resume homepage, or unclear offer architecture? → **`web-marketing-pages`**
- Need to establish `BRAND.md` and a reusable `tokens.css` contract from scratch? → **`web-brand-tokens`**
- Need a full scored 12-pt or 20-pt diagnostic audit with P0/P1/P2 backlog? → **`web-audit`**
- Fixing multi-step forms, accessible ARIA components, consent bars, or SaaS dashboards? → **`web-ui-patterns`**
- Optimizing AVIF/WebP images, LCP/CLS/INP, or font/JS budgets? → **`web-performance`**
- Adding `/llms.txt`, Markdown twins, or JSON-LD? → **`web-ai-discoverability`**

## Gotchas

- **Never polish into noise:** Heavy parallax, glowing mesh gradients, and theatrical scroll-jacking scream "AI demo," not human craft. When in doubt, invoke `distill` and `quieter`.
- **Never rewrite testimonial words:** Trim strictly verbatim and bold 4–6 real words—never alter or fabricate client quotes.
- **Do not silently mask broken messaging:** If the page lacks clear positioning or has a Resume Homepage, polish what was asked *and* explicitly flag a handoff to `web-marketing-pages`.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The page still looks generic after the pass | The copy and structure are the problem | Flag the handoff to `web-marketing-pages` when it is installed, and say what work remains |
| The polish added noise | Parallax, gradients or scroll effects were stacked | Apply `distill` and `quieter` |
| The page overflows sideways at 375px | A long word, a URL or a fixed width | Add `overflow-wrap: anywhere` and remove the fixed width |
| A hardening item could not be checked | The session has no rendered page | Say which items were checked in a rendered page and which were read from the code |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
