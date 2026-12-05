# Linear-Grade Micro-Interactions & Motion Craft

Precision interaction physics modeled on the Linear design team—hover-delay warm-up, directional menu/tab motion, safe-triangle submenu corridors, tactile feedback, and strict `prefers-reduced-motion` compliance.

---

## Core Motion Philosophy

- **Fast, Calm, Purposeful:** Interactive transitions belong in **`120ms–200ms`** using crisp deceleration (`cubic-bezier(0.22, 1, 0.36, 1)` or `cubic-bezier(0.16, 1, 0.3, 1)`). Never use sluggish `500ms` fades or theatrical elastic bounces on business UI.
- **Animate Only Compositor Properties:** Prefer `transform` and `opacity` (and `clip-path` where needed) so animations run smoothly at 60–120fps without layout thrashing.
- **Motion Explains Spatial Relationships:** Menus open *from* their trigger; active tabs glide *toward* the newly clicked item; tooltips stay quiet until intent is confirmed.

---

## 1. Tooltip Hover-Delay Warm-Up

**Problem:** Tooltips with `0ms` delay flicker annoyingly as a cursor sweeps across a toolbar. Tooltips with a fixed `500ms` delay on *every* icon feel painfully slow when scanning 5 adjacent tools.

**Linear Pattern:**
- **Cold state:** Wait `450ms` before showing the first tooltip.
- **Warm state:** Once one tooltip opens, moving to a sibling tooltip within a `300ms` grace window opens it in **`0ms`** instantly.

### Option A: Radix UI / Base UI (Zero Custom Boilerplate)

```tsx
import * as Tooltip from "@radix-ui/react-tooltip";

export function AppToolbar({ children }: { children: React.ReactNode }) {
  return (
    <Tooltip.Provider delayDuration={450} skipDelayDuration={300}>
      {children}
    </Tooltip.Provider>
  );
}
```

### Option B: Lightweight Vanilla TypeScript State Machine

```ts
let warmUntil = 0;
let openTimer: number | null = null;
const INITIAL_DELAY = 450;
const WARM_WINDOW = 300;

export function bindWarmTooltip(trigger: HTMLElement, tip: HTMLElement) {
  const show = () => {
    tip.dataset.state = "open";
    warmUntil = Date.now() + WARM_WINDOW;
  };

  trigger.addEventListener("pointerenter", () => {
    const isWarm = Date.now() < warmUntil;
    if (isWarm) {
      show();
    } else {
      openTimer = window.setTimeout(show, INITIAL_DELAY);
    }
  });

  trigger.addEventListener("pointerleave", () => {
    if (openTimer) clearTimeout(openTimer);
    if (tip.dataset.state === "open") {
      warmUntil = Date.now() + WARM_WINDOW;
      tip.dataset.state = "closed";
    }
  });
}
```

---

## 2. Directional Menu-Open & Active Tab Animations

Menus and popovers should emerge subtly from their anchor edge (`4px` travel + `0.97` scale), never popping flatly out of nowhere or flying across the screen.

```css
:root {
  --ease-out-quint: cubic-bezier(0.22, 1, 0.36, 1);
  --dur-fast: 150ms;
  --dur-ui: 180ms;
}

/* Origin-aware menu animation using Radix/Base UI data-side attributes */
.menu-content {
  opacity: 0;
  transform: scale(0.97);
  transition: opacity var(--dur-fast) var(--ease-out-quint),
              transform var(--dur-ui) var(--ease-out-quint);
  will-change: transform, opacity;
}

.menu-content[data-side="bottom"] { transform-origin: top center;    --slide-y: -4px; --slide-x: 0; }
.menu-content[data-side="top"]    { transform-origin: bottom center; --slide-y:  4px; --slide-x: 0; }
.menu-content[data-side="right"]  { transform-origin: left center;   --slide-x: -4px; --slide-y: 0; }
.menu-content[data-side="left"]   { transform-origin: right center;  --slide-x:  4px; --slide-y: 0; }

.menu-content[data-state="closed"] {
  opacity: 0;
  transform: translate3d(var(--slide-x, 0), var(--slide-y, -4px), 0) scale(0.97);
  pointer-events: none;
}

.menu-content[data-state="open"] {
  opacity: 1;
  transform: translate3d(0, 0, 0) scale(1);
}
```

### Directional Sliding Tab Indicator

Track the active tab's `offsetLeft` and `offsetWidth` to glide a single indicator pill/underline cleanly between tabs:

```css
.tab-list {
  position: relative;
  display: inline-flex;
  gap: 0.25rem;
}

.tab-indicator {
  position: absolute;
  bottom: 0;
  left: 0;
  height: 2px;
  background: var(--accent-primary);
  transform: translateX(var(--indicator-x, 0px));
  width: var(--indicator-w, 0px);
  transition: transform 180ms var(--ease-out-quint),
              width 180ms var(--ease-out-quint);
}
```

---

## 3. Submenu Safe-Triangle Hover Corridor

**Problem:** When moving a cursor diagonally from a parent menu item toward a flyout submenu on the right, the cursor briefly crosses neighboring parent items and accidentally closes the submenu.

**Solution:** Compute a triangle from the cursor's previous position `P` to the submenu's top-left corner `A` and bottom-left corner `B`. While the cursor moves inside triangle `P-A-B`, defer switching parent items.

```ts
type Point = { x: number; y: number };

function cross(o: Point, a: Point, b: Point): number {
  return (a.x - o.x) * (b.y - o.y) - (a.y - o.y) * (b.x - o.x);
}

/** Returns true if cursor `cur` lies inside the safe triangle (prev -> submenuTop, submenuBottom). */
export function isInSafeTriangle(cur: Point, prev: Point, submenuRect: DOMRect): boolean {
  const topCorner: Point = { x: submenuRect.left, y: submenuRect.top };
  const botCorner: Point = { x: submenuRect.left, y: submenuRect.bottom };

  const d1 = cross(cur, prev, topCorner);
  const d2 = cross(cur, topCorner, botCorner);
  const d3 = cross(cur, botCorner, prev);

  const hasNeg = d1 < 0 || d2 < 0 || d3 < 0;
  const hasPos = d1 > 0 || d2 > 0 || d3 > 0;
  return !(hasNeg && hasPos);
}
```

*(Note: Radix UI DropdownMenu/NavigationMenu and Base UI Menu include safe-polygon pointer intent out of the box—prefer Tier 1 foundations before hand-rolling.)*

---

## 4. Opinionated Defaults, Tactile Controls & Specialist Polish

- **Instant Tactile Press:** Give primary buttons subtle physical depression without layout shift:

```css
.btn {
  transition: background-color 140ms ease, border-color 140ms ease, transform 90ms ease;
}
.btn:active:not(:disabled) {
  transform: scale(0.985);
}
```

- **Opinionated Keyboard & Shortcut Hints:** Show compact `<kbd>` hints inside buttons/command palettes (`⌘K`, `Esc`) styled in `var(--font-mono)` with `1px solid var(--border-subtle)`—never blocking mouse users.
- **Mobile Bottom Drawers (`Vaul`):** Replace cramped mobile top dropdown menus and modal sheets with swipe-to-dismiss bottom drawers featuring subtle drag handles and velocity-based snap points.
- **Actionable Toasts (`Sonner`):** Use clean stacked toasts anchored bottom-right (desktop) / top-center (mobile) with an explicit `Undo` action on destructive changes instead of modal confirmation nag boxes.

---

## 5. Non-Negotiable `prefers-reduced-motion` Compliance

Never break interactive state transitions when reduced motion is enabled—replace spatial slides/scales with instant or near-instant opacity transitions:

```css
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    scroll-behavior: auto !important;
  }

  .menu-content,
  .tab-indicator,
  .btn {
    transition-duration: 1ms !important;
    animation-duration: 1ms !important;
  }

  .menu-content[data-state="closed"],
  .btn:active {
    transform: none !important;
  }
}
```

```ts
export const prefersReducedMotion = () =>
  typeof window !== "undefined" &&
  window.matchMedia("(prefers-reduced-motion: reduce)").matches;
```
