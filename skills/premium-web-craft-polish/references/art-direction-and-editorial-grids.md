# Art Direction & Editorial Grids

Translating Andy Clarke's *Art Direction for the Web* into modern CSS Grid—breaking 12-column Bootstrap sameness with compound grids, editorial pacing, art-directed photography, and minimalist on-brand technical schematics.

---

## 1. Breaking 12-Column Sameness With Compound Grids

Standard symmetrical 12-column grids (6+6, 4+4+4) produce predictable, interchangeable layouts. **Compound grids** overlay two simple grids (e.g., 2 columns + 3 columns, or 3 columns + 4 columns) to generate natural, harmonious asymmetry.

### A. The `2 + 3` Compound Grid (LCM = 6 → Tracks `2fr 1fr 1fr 2fr`)

Overlaying a 2-column grid (`3 + 3`) on a 3-column grid (`2 + 2 + 2`) produces 4 asymmetric tracks with rhythmic ratio **`2 : 1 : 1 : 2`**.

```css
/* 2+3 Compound Grid: ideal for editorial heroes, about spreads, and case studies */
.grid-compound-2-3 {
  display: grid;
  grid-template-columns: 2fr 1fr 1fr 2fr;
  gap: clamp(1.25rem, 2.5vw, 2.5rem);
  align-items: start;
}

/* Editorial split: wide headline spans tracks 1–3, supporting media anchors tracks 3–5 */
.grid-compound-2-3 .lead-copy  { grid-column: 1 / 3; }   /* 3 units wide (50%) */
.grid-compound-2-3 .aside-meta { grid-column: 3 / 4; }   /* 1 narrow editorial rail */
.grid-compound-2-3 .focal-art  { grid-column: 4 / 5; }   /* 2 units wide (33%) */

/* Alternate spread: wide media left (4 units), tight prose right (2 units) */
.grid-compound-2-3 .wide-media { grid-column: 1 / 4; }
.grid-compound-2-3 .side-prose { grid-column: 4 / 5; align-self: end; }

@media (max-width: 900px) {
  .grid-compound-2-3 {
    grid-template-columns: 1fr;
  }
  .grid-compound-2-3 > * {
    grid-column: 1 / -1;
  }
}
```

### B. The `3 + 4` Compound Grid (LCM = 12 → Tracks `3fr 1fr 2fr 2fr 1fr 3fr`)

Overlaying a 3-column grid (`4 + 4 + 4`) on a 4-column grid (`3 + 3 + 3 + 3`) produces 6 tracks with musical cadence **`3 : 1 : 2 : 2 : 1 : 3`**—ideal for flagship launch pages, editorial narratives, and mixed text/schematic layouts.

```css
.grid-compound-3-4 {
  display: grid;
  grid-template-columns: 3fr 1fr 2fr 2fr 1fr 3fr;
  gap: clamp(1rem, 2vw, 2rem);
}

/* Asymmetric headline + offset narrative prose (creates intentional left margin) */
.grid-compound-3-4 .display-head { grid-column: 1 / 5; }  /* Spans 8/12 */
.grid-compound-3-4 .offset-prose { grid-column: 2 / 6; }  /* Indented editorial measure */
.grid-compound-3-4 .margin-note  { grid-column: 6 / 7; font-size: 0.9375rem; color: var(--ink-muted); }

@media (max-width: 960px) {
  .grid-compound-3-4 { grid-template-columns: 1fr; }
  .grid-compound-3-4 > * { grid-column: 1 / -1; }
}
```

### C. Subgrid Alignment Across Cards & Rows

When cards sit inside a multi-column grid and contain variable-length titles, descriptions, and footers, use `subgrid` so every internal row locks across siblings:

```css
.editorial-cards {
  display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: 2rem;
}

.editorial-card {
  display: grid;
  grid-row: span 3;                    /* Row 1: title, Row 2: body, Row 3: footer/CTA */
  grid-template-rows: subgrid;
  row-gap: 0.875rem;
  padding-top: 1.5rem;
  border-top: 1px solid var(--border-subtle);
}
```

---

## 2. Editorial Pacing & Section Rhythm

A page feels "AI-generated" when every band repeats the same centered heading + 3-card row. Choreograph contrast in **density, alignment, and scale** from top to bottom:

```text
Band 1 (Hero)         → Left-aligned asymmetric 2+3 split (copy left, real photo/schematic right)
Band 2 (Proof Anchor) → Compact horizontal trust strip or single oversized pull-quote band
Band 3 (Problem)      → Offset 3+4 editorial prose + margin annotations (zero boxes)
Band 4 (Plan / Offer) → Crisp hairline-ruled 3- or 4-step horizontal progression with tabular indices
Band 5 (Visual Proof) → Full-width technical schematic or before/after visual comparison
Band 6 (Testimonials) → 1 featured hero quote + 2-column balanced comparative proof cards
Band 7 (Closing CTA)  → High-contrast inverted tonal band (calm, spacious, unmistakable button)
```

**Pacing Rule:** Never place two bordered card grids directly back-to-back. Separate structured grids with an open editorial band, a pull-quote, or a visual anchor.

---

## 3. Art-Directed Photography Framing

Generic stock photography (smiling people pointing at laptops, glowing blue circuit boards) instantly kills trust.

- **Match Visual Subject to Adjacent Copy:** If the paragraph talks about walking a client's kitchen remodel or inspecting an AWS architecture diagram, show *that* exact scene—never abstract filler.
- **Deliberate Crop & Focal Control:** Use explicit `aspect-ratio` and `object-position` so portraits never slice off foreheads and mobile crops keep the subject centered:

```css
.portrait-frame {
  aspect-ratio: 4 / 5;
  overflow: hidden;
  border-radius: var(--radius-md);
  background: var(--bg-elevated);
}

.portrait-frame img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: 50% 22%;            /* Protects eyes/headroom on responsive crops */
}
```

- **Art Direction Across Breakpoints:** Use `<picture>` with wide landscape crops (`16/9`) on desktop and tighter square/vertical crops (`4/5`) on mobile so focal subjects stay legible without shrinking into postage stamps.
- **Visual Cohesion:** Keep photography lighting, warmth, and contrast consistent across the page (e.g., natural daylight editorial portraits across Hero + About + Testimonials—never mixing flash studio headshots with dim phone selfies).

---

## 4. Minimalist On-Brand Technical Schematics

For SaaS, cloud, developer tools, and B2B consulting sites, replace generic illustrations or text-card walls with **inline SVG technical schematics** styled directly with your CSS design tokens.

**Schematic Craft Rules:**
1. **Use CSS Custom Properties** (`stroke="var(--border-strong)"`, `fill="var(--bg-surface)"`, `stroke="var(--accent-primary)"`) so diagrams automatically adapt to light/dark themes and never look pasted from another tool.
2. **Maximum 2 Stroke Weights:** `1.25px` for structure/connectors, `1.75px` for primary signal flow.
3. **Real Text Elements (`<text>`):** Never rasterize text into blurry PNGs; render crisp SVG `<text>` using `var(--font-mono)` or `var(--font-sans)` with `role="img"` and `<title>` for accessibility.

```html
<figure class="schematic-frame">
  <svg viewBox="0 0 680 180" role="img" aria-labelledby="flow-title" class="brand-schematic">
    <title id="flow-title">Three-stage architecture: Audit, Pull Request Fixes, Automated Cost Guardrails</title>
    <!-- Connectors -->
    <line x1="200" y1="90" x2="245" y2="90" stroke="var(--border-strong)" stroke-width="1.5" />
    <line x1="435" y1="90" x2="480" y2="90" stroke="var(--accent-primary)" stroke-width="1.75" />

    <!-- Node 1 -->
    <rect x="20" y="45" width="180" height="90" rx="4" fill="var(--bg-surface)" stroke="var(--border-strong)" stroke-width="1.25" />
    <text x="36" y="78" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="12">01 · DAY 1–5</text>
    <text x="36" y="104" fill="var(--ink-primary)" font-family="var(--font-sans)" font-size="15" font-weight="600">Cost &amp; Bottleneck Map</text>

    <!-- Node 2 (Accent Highlight) -->
    <rect x="245" y="45" width="190" height="90" rx="4" fill="var(--bg-surface)" stroke="var(--accent-primary)" stroke-width="1.75" />
    <text x="261" y="78" fill="var(--accent-primary)" font-family="var(--font-mono)" font-size="12">02 · WEEK 2</text>
    <text x="261" y="104" fill="var(--ink-primary)" font-family="var(--font-sans)" font-size="15" font-weight="600">Zero-Downtime PRs</text>

    <!-- Node 3 -->
    <rect x="480" y="45" width="180" height="90" rx="4" fill="var(--bg-surface)" stroke="var(--border-strong)" stroke-width="1.25" />
    <text x="496" y="78" fill="var(--ink-muted)" font-family="var(--font-mono)" font-size="12">03 · ONGOING</text>
    <text x="496" y="104" fill="var(--ink-primary)" font-family="var(--font-sans)" font-size="15" font-weight="600">Automated Alerts</text>
  </svg>
  <figcaption>Direct engineering execution—every optimization ships as a reviewed pull request.</figcaption>
</figure>
```
