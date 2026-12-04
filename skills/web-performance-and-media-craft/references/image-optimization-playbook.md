# Image Optimization Playbook

Grounded in Addy Osmani's *Image Optimization*. Use this playbook whenever adding, refactoring, or
auditing images, hero banners, diagrams, or icons on a website.

---

## 1. Format Selection Decision Tree

| Visual Type | Primary Format | Fallback Format | Target Weight | Notes |
|---|---|---|---|---|
| **Hero photo / complex raster** | AVIF (`q=50–60`) | WebP (`q=78`) → JPEG (`q=80`, progressive) | **≤ 150 KB** | Serve via `<picture>` + `srcset` |
| **Content photo / portrait** | AVIF (`q=50–60`) | WebP (`q=78`) → JPEG (`q=80`) | **≤ 120–250 KB** | Apply `loading="lazy"` below the fold |
| **UI screenshot / crisp edges + text** | WebP lossless/high (`q=85`) or AVIF (`q=65`) | Optimized PNG (quantized) | **≤ 150 KB** | Prefer HTML/SVG component over raster screenshot when possible |
| **Logo, icon, architecture diagram, chart** | **SVG** (SVGO-optimized) | — | **≤ 5–30 KB** | Never rasterize line diagrams or UI icons into PNG/JPEG |
| **Short looping product demo** | `<video>` MP4 (H.264) + WebM (VP9/AV1) | Poster AVIF/WebP | **≤ 500 KB–1.5 MB** | Never use animated GIFs (10–20× larger than MP4/WebM) |

### Local CLI Encoding Recipes

```bash
# AVIF from source PNG/JPEG (libavif / avifenc)
avifenc --min 20 --max 36 --speed 6 hero-1600.jpg hero-1600.avif

# WebP from source PNG/JPEG (cwebp)
cwebp -q 78 -m 6 hero-1600.jpg -o hero-1600.webp

# Sharp (Node.js) multi-width responsive pipeline.
# Run the copy in the project's lockfile: add sharp-cli as a dev dependency first.
./node_modules/.bin/sharp -i src/hero.png -o public/images/hero-800.avif resize 800 -- --quality 55
./node_modules/.bin/sharp -i src/hero.png -o public/images/hero-1600.avif resize 1600 -- --quality 55

# Optimize SVG with SVGO (preserving viewBox for responsive scaling!).
# Same rule: svgo as a dev dependency, run from node_modules.
./node_modules/.bin/svgo --multipass input.svg -o output.svg
```

---

## 2. Production `<picture>` + `srcset` / `sizes` Templates

### A. LCP Hero Image (Above the Fold — Zero Lazy Load, High Priority)

Pair the `<head>` preload with the exact same `imagesrcset` and `imagesizes` so the browser
downloads only the single breakpoint candidate it needs on the very first round-trip.

```html
<!-- In <head>: preload the LCP hero candidate -->
<link
  rel="preload"
  as="image"
  type="image/avif"
  imagesrcset="/images/hero-640.avif 640w, /images/hero-1024.avif 1024w, /images/hero-1600.avif 1600w"
  imagesizes="(max-width: 768px) 100vw, (max-width: 1280px) 90vw, 1200px"
  fetchpriority="high"
/>
```

```html
<!-- In <body> hero section: NO loading="lazy" -->
<picture>
  <source
    type="image/avif"
    srcset="/images/hero-640.avif 640w, /images/hero-1024.avif 1024w, /images/hero-1600.avif 1600w"
    sizes="(max-width: 768px) 100vw, (max-width: 1280px) 90vw, 1200px"
  />
  <source
    type="image/webp"
    srcset="/images/hero-640.webp 640w, /images/hero-1024.webp 1024w, /images/hero-1600.webp 1600w"
    sizes="(max-width: 768px) 100vw, (max-width: 1280px) 90vw, 1200px"
  />
  <img
    src="/images/hero-1024.jpg"
    srcset="/images/hero-640.jpg 640w, /images/hero-1024.jpg 1024w, /images/hero-1600.jpg 1600w"
    sizes="(max-width: 768px) 100vw, (max-width: 1280px) 90vw, 1200px"
    width="1600"
    height="900"
    alt="Dashboard showing real-time API trace latency across three AWS regions"
    fetchpriority="high"
    decoding="async"
  />
</picture>
```

### B. Below-the-Fold Content Image (Lazy Loaded + Zero CLS)

```html
<picture>
  <source
    type="image/avif"
    srcset="/images/case-study-480.avif 480w, /images/case-study-960.avif 960w"
    sizes="(max-width: 768px) 100vw, 640px"
  />
  <source
    type="image/webp"
    srcset="/images/case-study-480.webp 480w, /images/case-study-960.webp 960w"
    sizes="(max-width: 768px) 100vw, 640px"
  />
  <img
    src="/images/case-study-960.jpg"
    width="960"
    height="600"
    alt="Before-and-after Kubernetes deployment pipeline latency chart"
    loading="lazy"
    decoding="async"
  />
</picture>
```

### C. Art Direction (Portrait Crop on Mobile, Wide Crop on Desktop)

```html
<picture>
  <source
    media="(max-width: 640px)"
    type="image/avif"
    srcset="/images/founder-portrait-480.avif 480w, /images/founder-portrait-720.avif 720w"
    sizes="100vw"
    width="720"
    height="900"
  />
  <source
    type="image/avif"
    srcset="/images/founder-wide-960.avif 960w, /images/founder-wide-1440.avif 1440w"
    sizes="(max-width: 1200px) 90vw, 1120px"
  />
  <img
    src="/images/founder-wide-960.jpg"
    width="1440"
    height="810"
    alt="Principal engineer reviewing cloud topology with a client team"
    loading="lazy"
    decoding="async"
  />
</picture>
```

### D. Astro Built-In `<Picture />` Component Pattern

```astro
---
import { Picture } from "astro:assets";
import heroImg from "../assets/hero-platform.png";
---

<Picture
  src={heroImg}
  widths={[640, 1024, 1600]}
  sizes="(max-width: 768px) 100vw, 1200px"
  formats={["avif", "webp"]}
  alt="Acme Cloud Kubernetes observability dashboard"
  fetchpriority="high"
  loading="eager"
  decoding="async"
/>
```

---

## 3. LCP Hero Rules (Eliminate Resource Load Delay)

1. **Ban `loading="lazy"` above the fold:** Lazy-loading defers image fetch until layout finishes
   and intersection triggers, routinely adding 400–1,500ms directly to LCP.
2. **Keep LCP discoverable in raw HTML:** Never render the hero image via CSS `background-image`
   inside an external stylesheet or after React/Vue client hydration. The browser preload scanner
   only discovers `<img>`, `<picture>`, and `<link rel="preload">` in the HTML byte stream.
3. **One `fetchpriority="high"` per page:** Reserve `fetchpriority="high"` strictly for the single
   LCP candidate. Tagging 8 images as high priority cancels the benefit.
4. **Set `decoding="async"` carefully:** On normal images, `decoding="async"` prevents blocking main
   thread decode; if an above-the-fold hero is small and preloaded, `decoding="sync"` or omitting
   `decoding` ensures it paints on the very first frame without a brief blank flash.

---

## 4. Zero-CLS Media Dimensions & Responsive Containers

Browsers compute an image's aspect ratio before download ONLY when both `width` and `height` HTML
attributes are present (or explicit CSS `aspect-ratio` is set).

```css
/* Base reset that preserves intrinsic aspect ratio while scaling responsively */
img,
picture,
svg,
video {
  display: block;
  max-width: 100%;
  height: auto;
}

/* Fixed-aspect card thumbnails or video embeds (CLS = 0) */
.media-frame {
  aspect-ratio: 16 / 9;
  width: 100%;
  overflow: hidden;
  background-color: var(--bg-elevated, #16181d);
}

.media-frame > img,
.media-frame > iframe {
  width: 100%;
  height: 100%;
  object-fit: cover;
}
```

---

## 5. Perceived Performance: Lightweight LQIP / Dominant Color

Avoid shipping 15KB base64 blur strings inline in HTML—they bloat the document and delay first
paint. Prefer:
1. **CSS dominant background color** on the reserved aspect-ratio frame (`background: #141923`) —
   0 bytes of HTML overhead, zero layout shift.
2. **Tiny CSS linear-gradient or ≤500-byte SVG blur placeholder** only for editorial photography
   heavy pages, removed once the real image paints.
3. **Never let an LQIP placeholder become the LCP element** (browsers measure LCP against the
   largest visible image element; a large upscaled blurry SVG/base64 image can skew LCP metrics
   or delay real hero paint).

---

## 6. SVG Craft & Replacing Rasterized Diagrams

Rasterized PNGs of flowcharts, system architectures, and UI badges look blurry on Retina displays
and routinely weigh 180–600KB.

- **Replace raster diagrams with inline or external SVGs** styled via CSS custom properties
  (`stroke: var(--border-strong)`, `fill: var(--ink-primary)`) so they stay razor-sharp at every
  DPI and adapt to dark/light themes automatically.
- **Run SVGO before committing:** Strip Figma/Illustrator editor metadata, unused `<defs>`,
  redundant groups, and precision beyond 2 decimal places (`floatPrecision: 2`), while keeping
  `viewBox` intact.
- **Flag oversized SVGs (>50KB):** An SVG above 50KB almost always contains an embedded base64
  raster `<image>` or thousands of traced photo paths—convert photographic layers back to AVIF/WebP.
- **Accessible SVG rules:**
  - Decorative icon inside a labeled `<button>`: `aria-hidden="true" focusable="false"`.
  - Meaningful diagram: `<svg role="img" aria-labelledby="diag-title"><title id="diag-title">...</title>...</svg>`.
