# Mobile Touch Ergonomics & Assistive-Tech Testing Script

Grounded in **Steven Hoober's *Touch Design for Mobile Interfaces*** (thumb zones, hit-area
geometry, one-handed ergonomics) and **Michele A. Williams' *Accessible UX Research***
(repeatable assistive-technology verification script).

---

## 1. Mobile Touch Ergonomics (Steven Hoober)

### 1.1 Thumb-Zone Placement Rules
Field research shows roughly **49% of mobile users hold and operate phones one-handed**, resting
the device on their fingers and sweeping with the thumb:
- **Natural Zone (Bottom-center & lower third):** Place primary actions here—sticky CTA bars,
  bottom navigation tabs, filter triggers, and modal confirmation buttons.
- **Stretch Zone (Top corners):** Reserve strictly for low-frequency or secondary chrome (brand
  home mark, static breadcrumbs). Never force users to reach the top-left corner repeatedly to
  save, submit, or advance a wizard.
- **Safe-Area Awareness:** Always add `padding-bottom: max(0.75rem, env(safe-area-inset-bottom))`
  on sticky bottom bars and drawers so buttons never collide with the iOS home indicator.

### 1.2 Touch Target Sizing & Spacing Floors
- **Minimum hit area:** **`44px × 44px`** (WCAG 2.5.5 / Apple HIG); **target `48px × 48px`**
  (Material Design / comfortable thumb pad) for primary buttons, list rows, and bottom nav items.
  These are floors. Where the project or another installed skill sets a larger minimum, such as
  50×50px, meet the larger one.
- **Minimum separation:** **`≥8px`** clear gap between adjacent interactive targets so thumbs do
  not accidentally tap `Delete` when aiming for `Edit`.
- **Expanding Small Visual Icons Without Breaking Layout:** When a compact `20px` icon button
  sits in a dense header or chip, expand its touch target invisibly using a `::after` pseudo-element:

```css
.icon-btn {
  position: relative;
  display: inline-grid;
  place-items: center;
  width: 2rem;   /* Visual icon box: 32px */
  height: 2rem;
  background: transparent;
  border: 0;
  color: var(--ink-primary);
  cursor: pointer;
}

/* Invisible 44x44px hit-area expansion centered on the button */
.icon-btn::after {
  content: "";
  position: absolute;
  inset: 50% auto auto 50%;
  width: max(100%, 44px);
  height: max(100%, 44px);
  transform: translate(-50%, -50%);
}
```

### 1.3 Bottom Sheets & Sticky Thumb-Zone Action Bars

```css
.mobile-sticky-bar {
  position: sticky;
  bottom: 0;
  z-index: 40;
  display: flex;
  gap: 0.75rem;
  padding: 0.75rem 1rem max(0.75rem, env(safe-area-inset-bottom));
  background: var(--bg-surface);
  border-top: 1px solid var(--border-strong);
}

.mobile-sticky-bar .btn-primary {
  flex: 1 1 auto;
  min-height: 3rem; /* 48px primary thumb target */
  font-size: var(--text-ui, 1rem);
}

/* Prevent horizontal scroll & address-bar jump on mobile viewports */
html, body {
  overflow-x: clip; /* Prefer clip over hidden so position: sticky still works! */
}
.full-height-sheet {
  max-height: 85dvh; /* Dynamic viewport height avoids mobile browser chrome clipping */
}
```

### 1.4 Zero Gesture-Only Critical Flows (WCAG 2.5.1 Pointer Gestures)
Never trap essential actions behind hidden gestures:
- **Swipe-to-delete / Swipe-to-archive** → MUST also expose a single-tap button in the row menu.
- **Drag-and-drop reordering** → MUST also expose `Move up` / `Move down` buttons (or keyboard
  Space + Arrow reordering with `aria-live` status feedback).
- **Pinch-to-zoom maps/charts** → MUST also expose `+` / `−` / `Reset` single-tap buttons.
- **Hover-only reveals** → Never hide edit icons, dropdowns, or tooltips exclusively behind `:hover`;
  always support tap/click and `:focus-visible`.

---

## 2. 5-Pass Assistive-Tech & Accessibility Test Script (Michele A. Williams)

Run this exact 10-minute verification script on every interactive flow before shipping. Do not
rely solely on automated linters (automated tools catch ~30% of real accessibility barriers).

| Pass | How to Run | Must-Pass Verification Criteria |
|---|---|---|
| **Pass 1: Keyboard-Only** | Unplug mouse / don't touch trackpad. Navigate solely with `Tab`, `Shift+Tab`, `Enter`, `Space`, `Escape`, and Arrow keys. | 1. Skip link appears on first `Tab` and jumps to `<main>`.<br>2. Focus order matches visual reading order.<br>3. High-contrast `:focus-visible` ring is never clipped or invisible.<br>4. Modals trap focus inside and return focus to trigger on `Escape`.<br>5. Zero keyboard traps anywhere on the page. |
| **Pass 2: Screen Reader** | Open **VoiceOver** (`Cmd+F5` macOS / iOS), **NVDA** (Windows), or **Orca** (Linux). Walk landmarks, headings, and forms. | 1. Landmarks (`header`, `nav`, `main`, `footer`) and heading outline (`h1`→`h2`→`h3`) make sense out of context.<br>2. Every form input announces its `<label>`, `(required)` state, hint, and error message.<br>3. Submitting an invalid form moves focus to the Error Summary and announces the count.<br>4. Dynamic updates (toasts, filter counts, toggles) announce via `aria-live` / `aria-expanded`. |
| **Pass 3: 200% Zoom & `320px` Reflow** | Set browser zoom to **200%** (`Cmd/Ctrl +`) AND test at **`320px`** viewport width (WCAG 1.4.4 & 1.4.10). | 1. Zero horizontal page scrolling (only intentional scrollable data tables with `tabindex="0"`).<br>2. Text scales cleanly (no fixed-pixel clipped containers or overlapping sticky headers).<br>3. Buttons, labels, and price badges never collide or truncate critical numbers. |
| **Pass 4: Motion & High Contrast** | Enable OS **Reduce Motion** (`prefers-reduced-motion: reduce`) and **Forced Colors / High Contrast** (`forced-colors: active`). | 1. All animations, smooth scrolls, and NumberFlow/drawer slides settle cleanly without jarring parallax or looping motion.<br>2. Custom checkboxes, focus rings, borders, and active nav indicators remain clearly visible in `forced-colors` mode (`outline: 2px solid transparent` fallback). |
| **Pass 5: Cognitive Load & Error Recovery** | Read the screen cold as a stressed first-time user. Deliberately submit bad data and try to cancel/go back. | 1. Plain language everywhere (no jargon error codes like `ERR_422_SCHEMA`).<br>2. Error messages tell the user *how to fix it* (`Enter a date like 04/15/2026`).<br>3. Destructive actions ask for clear confirmation or offer `Undo`.<br>4. Navigating Back preserves entered wizard data. |

---

## 3. Reduced Motion & Forced-Colors Hardening CSS

Drop this baseline into your global stylesheet so every interactive component passes Pass 4 by
default:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}

@media (forced-colors: active) {
  /* Ensure borders and focus outlines remain visible when background fills are stripped */
  button,
  .card,
  .chip,
  dialog {
    border: 1px solid CanvasText;
  }
  :focus-visible {
    outline: 2px solid Highlight;
    outline-offset: 2px;
  }
}
```
