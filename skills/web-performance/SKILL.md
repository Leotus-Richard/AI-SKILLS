---
name: web-performance
description: "Engineer fast websites that pass Core Web Vitals (LCP <= 2.5s, INP <= 200ms, CLS <= 0.1) with modern image pipelines, disciplined font loading, minimal-JS islands architecture, and third-party script governance. Use this skill whenever the user asks to optimize page speed or Lighthouse scores, fix LCP/CLS/INP regressions, convert or compress images to AVIF/WebP, write responsive picture-element and srcset/sizes markup, preload or prioritize hero images, replace rasterized diagrams with crisp SVGs, optimize WOFF2 webfont loading and eliminate FOIT/FOUT shifts, trim JavaScript bundles, defer third-party scripts with facades, or run a media and performance budget check. Do NOT use for copywriting, brand token creation, visual art direction, form usability, or AEO."
metadata:
  version: "2.1.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# Web Performance

Grounded in Addy Osmani's *Image Optimization* and *Success at Scale*, plus *Smashing Book 6: New
Frontiers in Web Design*.

Performance is not an optional post-launch polish pass—it is a **conversion and crawlability
multiplier**. Unoptimized hero PNGs stall Largest Contentful Paint (LCP), un-dimensioned images and
late fonts trigger Cumulative Layout Shift (CLS), and oversized client JS bundles or analytics tags
block Interaction to Next Paint (INP).

## Reference & Tool Map (Load Only What You Need)

| Engineering Area | Load Reference or Script |
|---|---|
| AVIF/WebP `<picture>`, `srcset`/`sizes`, LCP hero preload, CLS=0 dimensions, LQIP, SVG cleanup | `references/image-optimization-playbook.md` |
| LCP/INP/CLS diagnostic playbooks, WOFF2 font loading, islands/partial hydration, 3rd-party facades, budgets | `references/cwv-and-js-budgets.md` |
| Automated static check for asset bytes, formats, `width`/`height`, lazy hero, and missing `alt` | `scripts/check_media_budget.py` |

## Prerequisites

- Python 3 for `scripts/check_media_budget.py`. It needs no packages.
- The site's source or built output, with its image files.
- For the image recipes: the image tools as dev dependencies in the project's lockfile. For a Core Web Vitals number: a measuring tool such as Lighthouse, or field data.

## Instructions: 5-Step Performance & Media Workflow

Execute in sequence when preparing a site for production, or jump to the bottleneck flagged by
field data (CrUX / RUM) or Lighthouse.

### Step 1: Lock Concrete Performance Budgets

Define hard budgets before compressing individual files so regressions fail fast in review and CI:

| Metric / Asset Class | Marketing / Content Site Budget | Interactive SaaS App Budget |
|---|---|---|
| **LCP** (Largest Contentful Paint) | **≤ 2.5s** (stretch: ≤ 1.8s) | **≤ 2.5s** |
| **INP** (Interaction to Next Paint) | **≤ 200ms** (stretch: ≤ 100ms) | **≤ 200ms** |
| **CLS** (Cumulative Layout Shift) | **≤ 0.1** (target: **0.00**) | **≤ 0.1** |
| **Hero / LCP Image Weight** | **≤ 150 KB** (AVIF/WebP) | **≤ 150 KB** |
| **General Content Image Weight** | **≤ 250 KB** | **≤ 250 KB** |
| **Initial JS Payload (gzipped)** | **≤ 100 KB** (ideal: ≤ 30 KB with Astro/HTML) | **≤ 250 KB** |
| **Webfont Total Weight (initial)** | **≤ 100 KB** (1–2 self-hosted WOFF2 files) | **≤ 120 KB** |

### Step 2: Responsive AVIF/WebP `<picture>` & LCP Hero Preload Pipeline

Images typically account for 50–80% of page transfer weight and are the #1 cause of LCP and CLS
failures.

1. **Serve next-gen formats with clean fallback:** Encode photographs and complex visuals to
   **AVIF** (primary) and **WebP** (secondary) with a compressed JPEG/PNG fallback inside `<picture>`.
   Never ship BMP, TIFF, or multi-megabyte raw PNG photographs.
2. **Match intrinsic size to viewport with `srcset` and `sizes`:** Generate 3–5 responsive widths
   (e.g., `480w`, `800w`, `1200w`, `1600w`) and write an accurate `sizes` attribute reflecting CSS
   layout breakpoints so mobile browsers never download desktop hero assets.
3. **Prioritize the LCP hero—never lazy-load above the fold:**
   - Place the hero `<img>` directly in initial server-rendered HTML (never hidden behind CSS
     `background-image` or JS hydration).
   - Add `fetchpriority="high"` and `decoding="async"` (omit `loading="lazy"` strictly!).
   - If the hero uses `<picture>` or loads after CSS discovery, add
     `<link rel="preload" as="image" imagesrcset="..." imagesizes="..." fetchpriority="high">` in `<head>`.
4. **Guarantee `CLS = 0` on every media slot:** Set explicit HTML `width` and `height` attributes
   on every `<img>`, `<video>`, and `<iframe>`, paired with `img { max-width: 100%; height: auto; }`
   (or CSS `aspect-ratio`).
5. **Convert UI schematics, logos, and icons to optimized SVG:** Replace blurry or heavy rasterized
   architecture diagrams and text graphics with crisp, SVGO-cleaned vector SVGs.
6. Read `references/image-optimization-playbook.md` for copy-paste `<picture>`, preload, LQIP, and
   encoding CLI commands.

### Step 3: Font Loading & Critical Rendering Path

1. **Self-host subsetted WOFF2 fonts:** Serve WOFF2 directly from your own origin (same TLS/HTTP2
   connection) instead of blocking on third-party font stylesheets. Subset to required Unicode ranges
   (e.g., Latin) and load only the 2–3 weights actually used.
2. **Eliminate FOIT and FOUT layout shifts:** Apply `font-display: swap` (or `optional` for body
   copy where zero shift matters most) and pair with a metric-matched fallback `@font-face`
   (`size-adjust`, `ascent-override`, `descent-override`, `line-gap-override`) so text never jumps
   when the webfont arrives.
3. **Preload selectively:** `<link rel="preload" as="font" type="font/woff2" crossorigin>` ONLY for
   the 1–2 above-the-fold faces (e.g., display headline + regular body). Preloading 6 font files
   starves the LCP hero image.
4. **Keep critical CSS lean:** Inline small critical above-the-fold styles or serve a single tiny
   stylesheet; eliminate render-blocking `@import` chains.

### Step 4: Minimal-JS / Islands Architecture, INP & Third-Party Governance

1. **Ship HTML first; hydrate only interactive islands:** For marketing sites and documentation,
   prefer static HTML + partial hydration (Astro islands with `client:visible` / `client:idle`, or
   React Server Components) over shipping a 300KB SPA bundle to render static text. Replace simple
   accordions, modals, and tabs with native `<details>`, `<dialog>`, and CSS before adding JS.
2. **Protect INP (≤ 200ms) on the main thread:**
   - Break up long tasks (>50ms) inside click/input handlers by yielding with `scheduler.yield()`
     (with a `setTimeout(0)` fallback) before heavy non-visual work.
   - Avoid forced synchronous layout (reading `offsetHeight` immediately after mutating styles in a
     loop) and keep page DOM size lean (`< 1,500` nodes).
3. **Govern third-party scripts with facades and deferral:**
   - Never block `<head>` with chat widgets, heatmaps, A/B testing scripts, or YouTube iframes.
   - Use **interaction facades** (static poster + play button for YouTube; lightweight local button
     that loads Intercom/Crisp only on click) and load analytics with `defer` or after consent/idle.
4. Read `references/cwv-and-js-budgets.md` for the 4-part LCP/INP/CLS diagnostic playbooks and
   concrete code patterns.

### Step 5: Deterministic Media Budget Verification

Always verify markup and image assets statically before shipping using `scripts/check_media_budget.py`:

```bash
python3 scripts/check_media_budget.py --root .
# Strict CI gate or JSON output:
python3 scripts/check_media_budget.py --root ./dist --json --strict
```

`scripts/check_media_budget.py` sits in this skill's folder, so give its full path when the working
directory is the project. It needs Python 3 and no packages, reads markup and image files and
changes nothing. It exits non-zero on any `ERROR`, and with `--strict` on any `WARN` as well. If
Python 3 is not available, check the same items by hand and say that the script was not run.

The script checks markup and file sizes. It does not measure LCP, INP or CLS. Report a Core Web
Vitals number only when a tool measured it, and name the tool and whether it was a lab run or
field data.

Fix every reported `ERROR` (oversized hero >150KB, oversized general asset >250KB, unoptimized
BMP/TIFF, `loading="lazy"` on first/LCP `<img>`, missing `width`/`height`, missing `alt`) and review
all `WARN` items (large PNGs >100KB, missing `fetchpriority="high"` on LCP image, non-AVIF/WebP hero,
intrinsic width >2400px).

## Available Scripts

| Script | Purpose | Arguments |
| --- | --- | --- |
| `scripts/check_media_budget.py` | Checks markup and image assets under a directory against the media budgets: file size, format, `width` and `height`, a lazy-loaded hero, and missing `alt`. Reads only. | `--root DIR`, `--hero-limit-kb N`, `--general-limit-kb N`, `--png-limit-kb N`, `--max-width PX`, `--json`, `--strict` (non-zero exit on warnings too). |

Run it with `python3` and the script's full path. In a host that provides a `run_script` tool, pass that tool the same script path and arguments.

## Quick-Triage Diagnostic Matrix (Symptom → Fix)

Use this table to jump straight to the right engineering layer when diagnosing slow pages:

| Observed Symptom | Primary CWV Impact | First Action to Execute |
|---|---|---|
| Hero image appears >1.5s after text | **LCP** (Resource Load Delay) | Remove `loading="lazy"`, add `fetchpriority="high"`, add `<link rel="preload" as="image">` |
| Hero image downloads slowly on 4G | **LCP** (Resource Load Duration) | Encode to AVIF/WebP (`<= 150 KB`), add responsive `srcset`/`sizes` |
| Page text flashes invisible or shifts | **LCP / CLS** (Webfonts) | Self-host WOFF2, add `font-display: swap` + metric-matched fallback `@font-face` |
| Content jumps while scrolling/loading | **CLS** | Add explicit `width`/`height` + CSS `aspect-ratio` on all media; fix late top banners |
| Clicks/filters lag >200ms after input | **INP** | Yield main thread (`scheduler.yield()`), trim DOM `< 1,500`, defer 3rd-party scripts |
| Lighthouse flags unused JS / heavy bundle | **LCP / INP** | Replace static JS with HTML/Astro islands (`client:visible`), add facades for embeds |

## Hard Non-Negotiables

- **Never put `loading="lazy"` on an above-the-fold / LCP image.** Only apply `loading="lazy"` to
  below-the-fold images.
- **Never ship `<img>` without `width` and `height`** (explicit intrinsic ratio prevents CLS).
- **Never hide the LCP hero inside CSS `background-image` or client-only JS rendering.**
- **Never exceed 150KB for a hero image or 250KB for a general content image** without explicit
  documented justification (e.g., full-screen art portfolio).
- **Never ship unowned synchronous third-party `<script>` tags in `<head>`.**
- **Always run `scripts/check_media_budget.py`** after optimizing assets or editing image markup.

## Pre-Ship Verification Checklist

Before signing off on performance and media optimization, verify every item:
- [ ] `python3 scripts/check_media_budget.py --root .` exits `0` with zero `ERROR` findings
- [ ] LCP hero image is `< 150 KB` (AVIF/WebP), uses `fetchpriority="high"`, and has no `loading="lazy"`
- [ ] Every `<img>`, `<video>`, and `<iframe>` declares explicit `width`/`height` or `aspect-ratio`
- [ ] Rasterized UI diagrams and icons are replaced with SVGO-cleaned SVGs (`< 30 KB`)
- [ ] Webfonts are self-hosted WOFF2 (`<= 100 KB`), subsetted, and metric-matched to prevent FOUT shifts
- [ ] Heavy embeds (YouTube, chat widgets) use click-to-load facades and non-critical JS is deferred or island-hydrated

## Examples

**Request:** "Our landing page scores 48 on mobile Lighthouse. The hero is a 2.1 MB PNG and the
text jumps when the fonts load."

**Expected result:** Budgets stated first. The hero re-encoded to AVIF and WebP inside a
`<picture>` with `srcset`, `sizes`, explicit `width` and `height`, `fetchpriority="high"` and no
lazy loading. Fonts self-hosted as subsetted WOFF2 with a metric-matched fallback. The media
budget script run before and after, with both outputs shown.

**Check the result:**

- `python3 scripts/check_media_budget.py --root <build dir>` exits `0`.
- The first image in the HTML has no `loading="lazy"` and has `fetchpriority="high"`.
- Every `<img>`, `<video>` and `<iframe>` has `width` and `height` or a CSS `aspect-ratio`.
- Any LCP, INP or CLS figure in the report names the tool that measured it. Figures that were not
  measured are listed as not measured.

## Using this with other skills

This skill works by itself and requires no other skill. Its markup rules (native
`<details>` and `<dialog>` before JavaScript widgets, explicit media dimensions, `alt` on every
image) agree with the accessibility skills in this library, so it can be installed beside them.

It names one optional companion. `web-audit`, when installed, scores a whole site
against a 20-point rubric. One of its points covers image optimization and Core Web Vitals, with
the same thresholds as here. Use it when the user wants a scored review of the site. Use this skill
to do the performance work its report calls for.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The script exits non-zero | It found an `ERROR`, or a `WARN` with `--strict` | Fix each reported item and run it again |
| The script cannot be found | It was run from the project with a relative path | Give the script's full path inside this skill's folder |
| An image command is not found | The tool is not installed in the project | Add it as a dev dependency with the user's go-ahead, so the lockfile pins the version |
| There is no LCP, INP or CLS number | The script checks markup and file sizes only | Measure with a tool and name it, or say that nothing was measured |
| Python 3 is not available | The environment has no interpreter | Check the same items by hand and say the script was not run |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
