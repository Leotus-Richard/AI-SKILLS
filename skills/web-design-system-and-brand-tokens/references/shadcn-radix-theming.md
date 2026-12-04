# De-Slopping shadcn/ui, Base UI & Radix + Specialist Library Pairing

Using accessible headless foundations (**shadcn/ui**, **Base UI**, **Radix UI**) prevents broken
focus traps, keyboard traps, and ARIA bugs. The problem is shipping their untouched defaults:
`zinc`/`slate` neutrals, `0.5rem` rounded corners everywhere, `Inter`/`Geist` sans, and faint
gray borders instantly mark a site as AI-generated ("default shadcn slop").

This reference shows how to strip those tells in 10 minutes by wiring every primitive to your
`tokens.css` contract, plus how to pair and theme four high-craft **Specialist** libraries
(**Sonner**, **Vaul**, **cmdk**, **NumberFlow**).

---

## 1. The 6 Default-shadcn Tells (and Exact Overrides)

| Default Tell | Why It Looks Vibecoded | Mandatory Override |
|---|---|---|
| `--radius: 0.5rem` / `0.625rem` everywhere | Soft pillowy sameness on every card, button, and badge | Lock to your brand geometry (`2px–4px` technical, `0–2px` editorial, or deliberate `12px` tactile) |
| Generic Tailwind `zinc` / `slate` grays | Cold blue-gray monotony shared by 90% of AI apps | Replace with brand-tinted neutrals from `tokens.css` (warm obsidian/paper or brand-tinted slate) |
| Untouched `Inter` / `Geist` font pairing | Zero typographic voice | Bind `--font-display` + `--font-sans` (+ `--font-mono` for metrics only) via `@theme inline` |
| Ultra-faint `--input` / `--border` (`#e4e4e7` / `#27272a`) | Inputs vanish on mobile glare and fail WCAG 1.4.11 (3:1) | Split `--border-subtle` (decorative dividers) from `--border-control` (≥3:1 on inputs/checkboxes) |
| Blurry gray `ring-ring/50` focus glow | Low-contrast focus states that fail keyboard visibility | Solid `2px solid var(--focus-ring)` with `outline-offset: 2px` strictly on `:focus-visible` |
| `text-sm` (`14px`) inside inputs and cards | Cramped SaaS feel and triggers iOS Safari zoom on input focus | Enforce `text-base` (`16px` / `var(--text-ui)`) minimum on all inputs, selects, buttons, and labels |

---

## 2. Complete shadcn/ui + Tailwind v4 Override Kit

Drop this mapping directly below `@import "./tokens.css";` in your global stylesheet so every
shadcn/ui and Radix component automatically inherits your verified light and dark tokens:

```css
@import "tailwindcss";
@import "./tokens.css";

/* Map shadcn/ui semantic variables directly onto verified tokens.css */
:root,
[data-theme="light"],
[data-theme="dark"],
.dark {
  --background: var(--bg-canvas);
  --foreground: var(--ink-primary);

  --card: var(--bg-surface);
  --card-foreground: var(--ink-primary);

  --popover: var(--bg-elevated);
  --popover-foreground: var(--ink-primary);

  --primary: var(--accent-primary);
  --primary-foreground: var(--ink-on-accent);

  --secondary: var(--bg-elevated);
  --secondary-foreground: var(--ink-primary);

  --muted: var(--bg-elevated);
  --muted-foreground: var(--ink-muted);

  --accent: var(--bg-elevated);
  --accent-foreground: var(--ink-primary);

  --destructive: var(--status-danger);
  --destructive-foreground: #ffffff;

  --border: var(--border-subtle);
  --input: var(--border-control);
  --ring: var(--focus-ring);

  --radius: var(--radius-md);
}

/* Expose shadcn tokens to Tailwind v4 utility classes */
@theme inline {
  --color-background: var(--background);
  --color-foreground: var(--foreground);
  --color-card: var(--card);
  --color-card-foreground: var(--card-foreground);
  --color-popover: var(--popover);
  --color-popover-foreground: var(--popover-foreground);
  --color-primary: var(--primary);
  --color-primary-foreground: var(--primary-foreground);
  --color-secondary: var(--secondary);
  --color-secondary-foreground: var(--secondary-foreground);
  --color-muted: var(--muted);
  --color-muted-foreground: var(--muted-foreground);
  --color-accent: var(--accent);
  --color-accent-foreground: var(--accent-foreground);
  --color-destructive: var(--destructive);
  --color-destructive-foreground: var(--destructive-foreground);
  --color-border: var(--border);
  --color-input: var(--input);
  --color-ring: var(--ring);

  --font-sans: var(--font-sans);
  --font-serif: var(--font-display);
  --font-mono: var(--font-mono);

  --radius-sm: var(--radius-sm);
  --radius-md: var(--radius-md);
  --radius-lg: var(--radius-lg);
}

/* Kill faint focus rings and enforce crisp accessible focus + 16px input floor */
@layer base {
  body {
    background-color: var(--bg-canvas);
    color: var(--ink-primary);
    font-family: var(--font-sans);
    font-size: var(--text-body);
    line-height: var(--leading-body);
    -webkit-font-smoothing: antialiased;
  }

  h1, h2, h3 {
    font-family: var(--font-display);
    letter-spacing: -0.02em;
  }

  :where(a, button, input, select, textarea, [tabindex]):focus-visible {
    outline: 2px solid var(--focus-ring);
    outline-offset: 2px;
    box-shadow: none;
  }

  input, select, textarea, button {
    font-size: var(--text-ui); /* >= 16px floor */
  }
}
```

### Component-Level De-Slop Patches (Button, Card, Input)

When scaffolding shadcn components (`components/ui/*.tsx`), apply these three edits immediately:

1. **Button (`button.tsx`):** Replace `h-9 px-4 text-sm rounded-md` with
   `min-h-11 px-5 text-base font-medium rounded-[var(--radius-md)]` (≥44px touch height, ≥16px
   label, zero blurry shadows).
2. **Card (`card.tsx`):** Remove `shadow-sm` and `rounded-xl`; use
   `bg-card text-card-foreground border border-border rounded-[var(--radius-md)]`.
3. **Input (`input.tsx`):** Replace `h-9 text-sm border-input` with
   `min-h-11 px-3.5 text-base bg-card border border-input rounded-[var(--radius-sm)]` so control
   borders hit ≥3:1 contrast and never zoom on mobile Safari.

---

## 3. Base UI & Radix Unstyled Primitive Styling Pattern

If using **Base UI** (`@base-ui-components/react`) or raw **Radix Primitives** without shadcn,
style via state data attributes (`data-[state=open]`, `data-[highlighted]`, `data-[checked]`,
`data-[disabled]`) bound directly to `tokens.css`:

```css
/* Radix / Base UI Popover & Menu Surface */
[data-radix-popper-content-wrapper] [role="menu"],
.ui-popover-content {
  background-color: var(--bg-elevated);
  color: var(--ink-primary);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-md);
  padding: var(--space-1);
  box-shadow: 0 10px 28px -8px rgb(0 0 0 / 0.28);
}

[role="menuitem"] {
  min-height: 2.75rem; /* 44px touch-safe */
  padding: 0.5rem 0.75rem;
  font-size: var(--text-ui);
  border-radius: var(--radius-sm);
  color: var(--ink-primary);
  display: flex;
  align-items: center;
  justify-content: space-between;
  cursor: pointer;
}

[role="menuitem"][data-highlighted] {
  background-color: var(--bg-surface);
  outline: 2px solid var(--focus-ring);
  outline-offset: -2px;
}
```

---

## 4. Specialist Library Pairing (High-Craft Upgrades)

Avoid building complex physics, swipe drawers, fuzzy command search, or odometer counters from
scratch. Pair your Foundation library with these four **Specialist** libraries and skin them with
the exact same `tokens.css` variables:

### 4.1 Sonner (Accessible Toasts & Live Notifications)
Use `sonner` for non-blocking confirmations and undoable actions (`aria-live="polite"` built in):

```tsx
import { Toaster } from "sonner";

export function BrandToaster() {
  return (
    <Toaster
      position="bottom-right"
      toastOptions={{
        unstyled: true,
        classNames: {
          toast:
            "flex items-center gap-3 w-full max-w-sm px-4 py-3 bg-[var(--bg-elevated)] " +
            "text-[var(--ink-primary)] border border-[var(--border-strong)] " +
            "rounded-[var(--radius-md)] text-base shadow-lg",
          description: "text-[var(--ink-muted)] text-sm",
          actionButton:
            "px-3 py-1.5 bg-[var(--accent-primary)] text-[var(--ink-on-accent)] " +
            "rounded-[var(--radius-sm)] font-medium text-sm",
          cancelButton:
            "px-3 py-1.5 border border-[var(--border-control)] text-[var(--ink-primary)] " +
            "rounded-[var(--radius-sm)] text-sm",
        },
      }}
    />
  );
}
```

### 4.2 Vaul (Mobile Thumb-Zone Bottom Drawers)
Use `vaul` for mobile navigation menus, filter sheets, and quick editors so primary controls stay
in the lower thumb zone (with a visible drag handle AND an explicit `Close` button so no flow is
gesture-only):

```tsx
import { Drawer } from "vaul";

export function MobileFilterDrawer({ triggerLabel, children }: { triggerLabel: string; children: React.ReactNode }) {
  return (
    <Drawer.Root>
      <Drawer.Trigger className="min-h-12 px-4 border border-[var(--border-strong)] rounded-[var(--radius-md)] text-base">
        {triggerLabel}
      </Drawer.Trigger>
      <Drawer.Portal>
        <Drawer.Overlay className="fixed inset-0 bg-black/60" />
        <Drawer.Content
          className="fixed inset-x-0 bottom-0 max-h-[85dvh] flex flex-col bg-[var(--bg-surface)]
                     text-[var(--ink-primary)] border-t border-[var(--border-strong)]
                     rounded-t-[var(--radius-lg)] pb-[env(safe-area-inset-bottom)]"
        >
          <div className="mx-auto my-3 h-1.5 w-12 rounded-full bg-[var(--border-control)]" aria-hidden="true" />
          <div className="flex items-center justify-between px-5 pb-3 border-b border-[var(--border-subtle)]">
            <Drawer.Title className="font-display text-xl">Filter results</Drawer.Title>
            <Drawer.Close className="min-h-11 min-w-11 px-3 text-base text-[var(--accent-link)] underline">
              Done
            </Drawer.Close>
          </div>
          <div className="overflow-y-auto p-5">{children}</div>
        </Drawer.Content>
      </Drawer.Portal>
    </Drawer.Root>
  );
}
```

### 4.3 `cmdk` (Keyboard Command Palette)
Use `cmdk` inside a Radix Dialog for power-user navigation (`⌘K` / `Ctrl+K`), making sure the
shortcut is discoverable and toggleable in settings:

```css
[cmdk-root] {
  background: var(--bg-surface);
  color: var(--ink-primary);
  border: 1px solid var(--border-strong);
  border-radius: var(--radius-lg);
  overflow: hidden;
}

[cmdk-input] {
  width: 100%;
  padding: 0.875rem 1rem;
  font-size: var(--text-ui);
  background: transparent;
  color: var(--ink-primary);
  border-bottom: 1px solid var(--border-subtle);
}

[cmdk-item] {
  min-height: 2.75rem;
  padding: 0.625rem 1rem;
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: var(--text-ui);
  cursor: pointer;
}

[cmdk-item][aria-selected="true"] {
  background: var(--bg-elevated);
  border-left: 3px solid var(--accent-primary);
}
```

### 4.4 NumberFlow (Animated Tabular Metrics)
Use `@number-flow/react` for billing toggles (Monthly ↔ Annual) or live dashboard rollups, paired
with `font-variant-numeric: tabular-nums` and reduced-motion respect:

```tsx
import NumberFlow from "@number-flow/react";

export function PlanPrice({ amount }: { amount: number }) {
  return (
    <span className="font-mono text-4xl font-semibold tracking-tight [font-variant-numeric:tabular-nums]">
      <NumberFlow
        value={amount}
        format={{ style: "currency", currency: "USD", maximumFractionDigits: 0 }}
        respectMotionPreference
      />
    </span>
  );
}
```
