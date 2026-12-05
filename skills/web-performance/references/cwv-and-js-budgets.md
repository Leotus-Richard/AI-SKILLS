# Core Web Vitals, Font Loading, Islands & Third-Party JS Budgets

Grounded in Addy Osmani's *Success at Scale* and *Smashing Book 6: New Frontiers in Web Design*.

---

## 1. Concrete Performance Budget Table

Enforce budgets in pull requests and CI. A regression is easier to prevent at merge time than to
reverse after six months of feature creep.

| Budget Category | Marketing / Content Site | SaaS Web App | Measurement Tool |
|---|---|---|---|
| **LCP** (75th percentile field) | ≤ 2.5s (target ≤ 1.8s) | ≤ 2.5s | CrUX / RUM / Lighthouse |
| **INP** (75th percentile field) | ≤ 200ms (target ≤ 100ms) | ≤ 200ms | CrUX / `web-vitals` JS |
| **CLS** (75th percentile field) | ≤ 0.1 (target 0.00) | ≤ 0.1 | CrUX / Lighthouse |
| **TTFB** (Time to First Byte) | ≤ 400ms (CDN / static edge) | ≤ 600ms | DevTools / WebPageTest |
| **Hero / LCP Image** | ≤ 150 KB | ≤ 150 KB | `scripts/check_media_budget.py` |
| **General Content Image** | ≤ 250 KB | ≤ 250 KB | `scripts/check_media_budget.py` |
| **Initial JS (gzipped)** | ≤ 100 KB (ideal ≤ 30 KB) | ≤ 250 KB | Vite/Webpack bundle analyzer |
| **Initial CSS (gzipped)** | ≤ 30 KB | ≤ 50 KB | Build output |
| **Webfonts (initial load)** | ≤ 100 KB (≤ 2 WOFF2 files) | ≤ 120 KB | Network tab |
| **Third-Party JS (total)** | ≤ 50 KB (deferred/facade) | ≤ 100 KB | Lighthouse Third-Party audit |
| **DOM Node Count** | ≤ 1,200 nodes | ≤ 1,500 nodes | Lighthouse DOM size audit |

---

## 2. Diagnostic Playbooks for LCP, INP, and CLS

### A. LCP Diagnostic Playbook (4 Sub-Parts)

Decompose LCP into its four exact phases—fixing the wrong phase wastes days:

| LCP Sub-Part | Target Share | Common Root Causes | Exact Fix |
|---|---|---|---|
| **1. TTFB** | ~40% (≤ 400ms) | Slow origin SSR, uncached HTML, redirect chains (`http://` → `https://www.`) | Static/edge-cached HTML (Cloudflare/Vercel/CDN), eliminate redirects, cache DB queries |
| **2. Resource Load Delay** | < 10% (near 0ms) | Hero image hidden in CSS `background-image`, JS-rendered `<img>`, or `loading="lazy"` | Emit `<img fetchpriority="high">` in raw HTML + `<link rel="preload" as="image">` |
| **3. Resource Load Duration** | ~40% | Oversized PNG/JPEG (>300KB), missing `srcset`, slow third-party image host | Convert to AVIF/WebP (≤150KB), ship responsive `srcset`, serve from same-origin CDN |
| **4. Element Render Delay** | < 10% (near 0ms) | Render-blocking CSS/JS in `<head>`, client hydration blocking paint, webfont FOIT | Inline critical CSS, `defer` scripts, remove hydration blocker, `font-display: swap` |

### B. INP Diagnostic Playbook (≤ 200ms Responsiveness)

INP measures the worst-case latency from user click/tap/keypress to the next painted frame across
three phases: **Input Delay + Processing Duration + Presentation Delay**.

1. **Eliminate Input Delay:** Stop running heavy hydration, analytics init, or JSON parsing in
   synchronous `<script>` blocks during page load. Defer non-essential work until idle.
2. **Break Up Long Tasks (>50ms) in Event Handlers:** Paint visual feedback (e.g., pressed state,
   loading spinner, optimistic toggle) immediately, then yield to the main thread before heavy work:
   ```js
   async function yieldToMain() {
     if ("scheduler" in globalThis && typeof globalThis.scheduler.yield === "function") {
       return globalThis.scheduler.yield();
     }
     return new Promise((resolve) => setTimeout(resolve, 0));
   }

   async function handleFilterChange(items, query) {
     setPendingIndicator(true);
     await yieldToMain(); // Let the browser paint instant feedback first
     const filtered = runExpensiveFilter(items, query);
     renderRows(filtered);
     setPendingIndicator(false);
   }
   ```
3. **Prevent Presentation Delay:**
   - Avoid **layout thrashing** (interleaving DOM writes and layout reads like `el.getBoundingClientRect()`
     inside loops). Batch all reads first, then batch all writes.
   - Keep DOM trees small (`< 1,500` nodes); use `content-visibility: auto; contain-intrinsic-size: 0 500px;`
     on long below-the-fold sections to skip offscreen layout work.

### C. CLS Diagnostic Playbook (Target 0.00)

1. **Unsized media:** Always set `width` + `height` attributes on every `<img>`, `<video>`, and
   `<iframe>`.
2. **Late-injected banners / embeds / consent bars:** Never inject an announcement bar at the top of
   the document after load; render consent UI as a bottom fixed overlay (`position: fixed`) or
   reserve exact container height in CSS.
3. **Webfont swap jump:** Match fallback font metrics via `@font-face` overrides (Section 3 below).
4. **Layout-triggering animations:** Animate ONLY compositor-friendly properties (`transform`,
   `opacity`)—never animate `top`, `left`, `width`, `height`, or `margin`.

---

## 3. Webfont Loading & Zero-Shift Fallback Metrics

Self-hosted WOFF2 eliminates extra DNS/TLS handshakes to `fonts.googleapis.com` and gives you full
caching and subsetting control.

```html
<!-- Preload ONLY the 1–2 above-the-fold critical font files -->
<link
  rel="preload"
  href="/fonts/inter-var-latin.woff2"
  as="font"
  type="font/woff2"
  crossorigin
/>
```

```css
/* Self-hosted WOFF2 with subsetting & swap */
@font-face {
  font-family: "BrandSans";
  src: url("/fonts/inter-var-latin.woff2") format("woff2");
  font-weight: 400 700;
  font-style: normal;
  font-display: swap;
  /* Latin, punctuation and symbol blocks. Narrow this to the exact list in
     the font's own Latin subset when the foundry publishes one. */
  unicode-range: U+00??, U+01??, U+02??, U+20??, U+21??, U+22??, U+FEFF, U+FFFD;
}

/* Metric-matched fallback prevents CLS when BrandSans swaps in */
@font-face {
  font-family: "BrandSans Fallback";
  src: local("Arial"), local("Helvetica Neue");
  size-adjust: 107%;
  ascent-override: 90%;
  descent-override: 22%;
  line-gap-override: 0%;
}

:root {
  --font-sans: "BrandSans", "BrandSans Fallback", system-ui, -apple-system, sans-serif;
}
```

### Font Checklist
- Prefer 1 variable WOFF2 file (or 2 static weights: `400` and `600/700`) over 6 separate font files.
- Never load italic or extra weights unless visibly rendered on the page.
- Never use `font-display: block` (causes invisible text / FOIT and harms LCP when the hero element
  is an `<h1>`).

---

## 4. Minimal-JS & Islands Architecture

From *Success at Scale* and *Smashing Book 6*: **the fastest JavaScript is the JavaScript you never
ship.**

1. **Default to Static HTML + CSS:** Marketing pages, pricing tables, FAQ accordions (`<details>`),
   and navigation menus rarely need a client-side framework runtime.
2. **Use Islands / Partial Hydration for Interactive Widgets:**
   In Astro, choose the narrowest hydration directive:
   - `client:load` — ONLY for critical above-the-fold controls needed immediately on first paint.
   - `client:idle` — Non-urgent interactive components (search palette, theme toggle).
   - `client:visible` — Below-the-fold widgets (pricing estimator, interactive demo, intake wizard).
   ```astro
   ---
   import PricingCalculator from "../components/PricingCalculator.tsx";
   ---
   <!-- Zero JS downloaded until the user scrolls near the calculator -->
   <PricingCalculator client:visible />
   ```
3. **Code-split heavy dependencies dynamically:** Never import chart libraries, PDF viewers, or
   syntax highlighters into the main entry chunk—`import()` them only on the route or interaction
   that needs them.

---

## 5. Third-Party Script Governance & Facades

A single unoptimized chat widget or video embed can add 400–900KB of JS and 300ms of INP blocking.

### The Facade Pattern (YouTube / Vimeo / Chat Widgets)
Render a lightweight static HTML/CSS placeholder (~2KB) on initial load, and inject the heavy
third-party iframe or SDK ONLY when the user clicks or hovers:

```html
<!-- Static YouTube Facade: 0 third-party bytes until clicked -->
<div class="video-facade" data-youtube-id="dQw4w9WgXcQ">
  <img
    src="/images/demo-poster.webp"
    width="1280"
    height="720"
    alt="Watch 2-minute product walkthrough"
    loading="lazy"
    decoding="async"
  />
  <button type="button" class="video-facade__play" aria-label="Play 2-minute product walkthrough">
    Play Video
  </button>
</div>

<script type="module">
  document.querySelectorAll(".video-facade").forEach((el) => {
    el.querySelector("button")?.addEventListener("click", () => {
      const id = el.getAttribute("data-youtube-id");
      const iframe = document.createElement("iframe");
      iframe.src = `https://www.youtube-nocookie.com/embed/${id}?autoplay=1`;
      iframe.title = "Product walkthrough video";
      iframe.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
      iframe.allowFullscreen = true;
      iframe.width = "1280";
      iframe.height = "720";
      el.replaceChildren(iframe);
    }, { once: true });
  });
</script>
```

### Third-Party Governance Rules
1. **Maintain a script registry:** Every external `<script>` must have a named owner, documented
   business purpose, and measurable byte/INP cost. Remove unowned tags quarterly.
2. **Always load non-critical scripts asynchronously (`defer` or after `load`/idle):** Never place
   synchronous third-party `<script src="...">` tags in `<head>`.
3. **Gate marketing pixels on consent:** Load ad/retargeting scripts only after explicit opt-in,
   reducing initial main-thread contention while respecting privacy.
4. **Prefer lightweight privacy-friendly analytics** (Plausible, Fathom, Cloudflare Web Analytics —
   `< 2KB`) over heavy tag managers loading 12 chained scripts.
