# Inclusive Components: HTML, ARIA & Keyboard Contracts

Grounded in **Heydon Pickering's *Inclusive Design Patterns* & *Inclusive Components*** and WAI-ARIA
Authoring Practices. The first rule of ARIA is: **do not use ARIA if a native HTML element already
gives you the semantics and keyboard behavior for free.**

---

## 1. Document Landmarks, Skip Link & Non-Color Active States

Every page shell needs five clean landmarks and a keyboard-first skip link:

```html
<a href="#main-content" class="skip-link">Skip to main content</a>

<header>
  <a href="/" class="brand">Northstar Systems</a>
  <nav aria-label="Primary">
    <ul class="nav-list">
      <li><a href="/services" aria-current="page">Services</a></li>
      <li><a href="/case-studies">Case Studies</a></li>
      <li><a href="/intake">Start Project</a></li>
    </ul>
  </nav>
</header>

<main id="main-content" tabindex="-1">
  <!-- Single <h1> per page; never skip heading levels (h1 -> h2 -> h3) -->
</main>

<footer><!-- Secondary links, legal, privacy preferences trigger --></footer>
```

```css
.skip-link {
  position: absolute;
  left: -9999px;
  top: 0.5rem;
  z-index: 1000;
  padding: 0.75rem 1.25rem;
  background: var(--accent-primary);
  color: var(--ink-on-accent);
  font-weight: 600;
}
.skip-link:focus {
  left: 0.5rem;
}

/* Active Nav State: NEVER color-only — pair weight + crisp underline/indicator */
.nav-list a[aria-current="page"] {
  color: var(--ink-primary);
  font-weight: 700;
  text-decoration: underline;
  text-decoration-thickness: 2px;
  text-underline-offset: 6px;
}
```

### Native Elements First
- **`<button type="button">`** for in-page actions (opening dialogs, toggling menus, sorting).
  Never `<div onclick>` or `<a href="#">`.
- **`<a href="...">`** for navigation that changes URL or jumps to an anchor.
- **`<dialog>`** with `.showModal()` for modals (free top-layer stacking, inert background, native
  `Escape` dismissal).
- **`<details>` + `<summary>`** for standalone disclosures and simple FAQs (zero JS required).

---

## 2. Complete ARIA & Keyboard Map by Component

| Component | Required Semantics / ARIA | Mandatory Keyboard Map |
|---|---|---|
| **Tabs** | `role="tablist"`, `<button role="tab" aria-selected aria-controls>`, `<div role="tabpanel" aria-labelledby tabindex="0">` | `ArrowLeft` / `ArrowRight` moves between tabs (roving `tabindex="0"` / `-1`), `Home` / `End` jump to first/last, `Tab` enters active panel |
| **Accordion** | Native `<details>`/`<summary>`, OR `<h3><button aria-expanded="false" aria-controls="panel-id">` | `Tab` moves between headers; `Enter` / `Space` toggles panel; optional `ArrowUp`/`ArrowDown` |
| **Modal Dialog** | Native `<dialog aria-labelledby="title-id">` opened via `.showModal()` | Focus moves inside modal on open; `Tab` / `Shift+Tab` stays trapped; `Escape` closes and **returns focus to the trigger button** |
| **Disclosure Menu** (Site Nav / Filters) | `<button aria-expanded="false" aria-controls="menu-id">` + plain `<ul><li><a>` or `<button>` (do **NOT** use `role="menu"` for web nav!) | `Enter`/`Space` toggles; `Tab` moves through items; `Escape` closes and returns focus to toggle button |
| **App Action Menu** (Row Kebab) | `<button aria-haspopup="menu" aria-expanded>` + `<div role="menu">` + `<button role="menuitem">` | `ArrowDown`/`ArrowUp` moves items, `Home`/`End`, `Enter`/`Space` activates, `Escape` closes & restores trigger focus |
| **Tooltip vs. Toggletip** | **Tooltip** (supplementary text on focus/hover): `aria-describedby`. **Toggletip** (clickable info icon): `<button aria-label="More info">` injecting text into `<span role="status">` | Tooltip appears on `:focus-visible` and hover; dismissible with `Escape` without moving pointer (WCAG 1.4.13). Toggletip toggles on `Enter`/`Space` and closes on `Escape`/outside click |
| **Responsive Data Table** | `<div role="region" aria-labelledby="tbl-title" tabindex="0">` wrapping `<table><caption>`, `<th scope="col|row">` | Keyboard users tab into the scroll container (`tabindex="0"`) and scroll horizontally with `ArrowLeft`/`ArrowRight` |
| **Live Notifications** | Pre-mounted `<div role="status" aria-live="polite" aria-atomic="true">` (toasts/counts) or `role="alert"` (urgent errors) | Container MUST exist in DOM **before** text is injected so screen readers reliably announce updates |

---

## 3. Concrete Production Patterns

### 3.1 Accessible Tabs (Roving Tabindex)

```html
<div class="tabs">
  <div role="tablist" aria-label="Deployment environments">
    <button role="tab" id="tab-prod" aria-selected="true" aria-controls="panel-prod" tabindex="0">
      Production
    </button>
    <button role="tab" id="tab-stage" aria-selected="false" aria-controls="panel-stage" tabindex="-1">
      Staging
    </button>
  </div>

  <section role="tabpanel" id="panel-prod" aria-labelledby="tab-prod" tabindex="0">
    <p>us-east-1 primary cluster — 99.99% uptime.</p>
  </section>
  <section role="tabpanel" id="panel-stage" aria-labelledby="tab-stage" tabindex="0" hidden>
    <p>us-west-2 staging cluster — mirrors production schema.</p>
  </section>
</div>
```

```js
// Wire roving tabindex + Left/Right/Home/End on any [role="tablist"]
document.querySelectorAll('[role="tablist"]').forEach((list) => {
  const tabs = [...list.querySelectorAll('[role="tab"]')];
  const activate = (nextTab) => {
    tabs.forEach((tab) => {
      const selected = tab === nextTab;
      tab.setAttribute("aria-selected", String(selected));
      tab.tabIndex = selected ? 0 : -1;
      const panel = document.getElementById(tab.getAttribute("aria-controls"));
      if (panel) panel.hidden = !selected;
    });
    nextTab.focus();
  };

  list.addEventListener("click", (e) => {
    const tab = e.target.closest('[role="tab"]');
    if (tab) activate(tab);
  });

  list.addEventListener("keydown", (e) => {
    const idx = tabs.indexOf(document.activeElement);
    if (idx === -1) return;
    if (e.key === "ArrowRight") { e.preventDefault(); activate(tabs[(idx + 1) % tabs.length]); }
    if (e.key === "ArrowLeft") { e.preventDefault(); activate(tabs[(idx - 1 + tabs.length) % tabs.length]); }
    if (e.key === "Home") { e.preventDefault(); activate(tabs[0]); }
    if (e.key === "End") { e.preventDefault(); activate(tabs[tabs.length - 1]); }
  });
});
```

### 3.2 Native `<dialog>` Modal with Guaranteed Focus Restoration

Keep a confirmation dialog for an action that cannot be undone, and name the action and its
consequence in it. An action that can be undone (archiving, a soft delete) runs at once and shows
a persistent, non-modal **Undo** notice instead of a dialog.

```html
<button type="button" id="open-delete-modal">Delete project</button>

<dialog id="confirm-dialog" aria-labelledby="dialog-title" aria-describedby="dialog-desc">
  <h2 id="dialog-title">Delete "Northstar Billing" permanently?</h2>
  <p id="dialog-desc">This removes the project and its 14 environments for every team member. It cannot be restored.</p>
  <form method="dialog" class="dialog-actions">
    <button value="cancel" class="btn-secondary">Cancel</button>
    <button value="confirm" class="btn-danger">Delete project</button>
  </form>
</dialog>
```

```js
const trigger = document.getElementById("open-delete-modal");
const dialog = document.getElementById("confirm-dialog");

trigger.addEventListener("click", () => dialog.showModal());
dialog.addEventListener("click", (e) => {
  // Close on backdrop click
  const rect = dialog.getBoundingClientRect();
  const outside = e.clientX < rect.left || e.clientX > rect.right || e.clientY < rect.top || e.clientY > rect.bottom;
  if (outside) dialog.close("cancel");
});
dialog.addEventListener("close", () => trigger.focus());
```

### 3.3 Inclusive Clickable Card (Zero Screen-Reader Bloating)

**Anti-pattern:** Wrapping an entire card (image + heading + 3 paragraphs + tags) inside one
`<a>` tag forces screen readers to announce a 60-word link and breaks text selection.

**Pickering Stretched-Link Pattern:** Place the `<a>` strictly inside the card's heading and
expand its click hit-area via `::after`:

```html
<article class="card">
  <h3 class="card__title">
    <a href="/case-studies/finops" class="card__link">Cutting AWS spend by 41% in 6 weeks</a>
  </h3>
  <p>Eliminated idle NAT gateways and right-sized RDS clusters with zero downtime.</p>
  <a href="/topics/finops" class="card__tag">FinOps</a>
</article>
```

```css
.card {
  position: relative;
  padding: 1.5rem;
  border: 1px solid var(--border-subtle);
  background: var(--bg-surface);
}
.card__link::after {
  content: "";
  position: absolute;
  inset: 0;
}
/* Secondary interactive links inside the card sit above the stretched pseudo-element */
.card__tag {
  position: relative;
  z-index: 1;
}
```

### 3.4 Toggletip (Works on Touch, Keyboard & Screen Readers)

Tooltips fail on mobile (no hover). For explanatory help icons, use a **toggletip**:

```html
<span class="toggletip-wrap">
  <button
    type="button"
    class="toggletip-btn"
    aria-label="Explain dedicated SLA response time"
    data-toggletip="Response time is measured 24/7 for Severity-1 production outages."
  >?</button>
  <span role="status" class="toggletip-bubble"></span>
</span>
```

On click, inject `button.dataset.toggletip` into the adjacent `role="status"` span; clear it on
`Escape`, second click, or outside click.

### 3.5 Toggleable Custom Keyboard Shortcuts (WCAG 2.1.4)

If an app exposes single-key shortcuts (e.g., `c` to compose, `/` to search, `j`/`k` to navigate
rows), speech-recognition users will accidentally trigger them while dictating. Always:
1. Prefer modifier combinations (`Cmd/Ctrl + K`) for global triggers.
2. Wrap any single-character listener in a persisted user preference (`shortcutsEnabled`, toggleable
   in keyboard help / settings) and ignore keystrokes when focus is inside `input`, `textarea`,
   `select`, or `[contenteditable="true"]`.
