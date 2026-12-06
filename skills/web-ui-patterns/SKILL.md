---
name: web-ui-patterns
description: "Engineer accessible, ergonomic, and ethical interactive web UI patterns from scratch or during component refactoring. Use whenever the user asks to build or fix a web form, multi-step intake wizard, checkout/onboarding flow, accessible tabs, accordion, modal dialog, menu, tooltip, responsive data table, SaaS dashboard, activity timeline, pricing/comparison table, faceted filter bar, mobile bottom sheet/touch ergonomics, or GDPR/privacy cookie consent banner. Also use for ARIA keyboard maps, form validation/error summaries, dashboard data presentation, or anti-dark-pattern consent flows. Do NOT use for scored whole-site audits (use web-audit), marketing hero copywriting (use web-marketing-pages), brand token authoring (use web-brand-tokens), or Core Web Vitals image optimization (use web-performance)."
metadata:
  version: "2.1.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# Web UI Patterns — Inclusive Forms & Interactive Components

Marketing copy skills do not solve interactive engineering failures. Real web products lose users
on multi-step wizards with stranded submit buttons, placeholder-only forms, keyboard-hostile
custom widgets, amateur SaaS dashboards buried in unformatted timestamps, tiny mobile tap
targets, and dark-pattern cookie modals.

This skill routes every interactive UI task into one or more of **4 specialist pattern tracks**,
loads only the matching reference file (progressive disclosure), and enforces non-negotiable
engineering invariants across HTML, CSS, ARIA, touch ergonomics, and privacy ethics.

It covers HTML rendered in a browser, in any web framework. Its element and ARIA rules do not
apply to native interfaces that have no HTML.

---

## Prerequisites

- The `web-brand-tokens` skill, which installs with this one, and the project's `tokens.css`.
- The HTML, JSX or template of the form or component.
- For the five verification passes: a browser, and a screen reader where one is available.

## Instructions

Use Steps 1 to 4 in order, then the Deliverable Output Checklist:

1. Route the task to its pattern track or tracks, and load only the matching reference.
2. Apply the universal invariants and the invariants of each selected track.
3. Check the anti-pattern table before writing code.
4. Implement, then verify as Step 4 describes.

---

## Step 1: Route to the Right Pattern Track(s)

Identify the interactive surface being built or refactored, and read **only** the corresponding
reference file(s) before writing code:

| Track | Surface / User Request | Reference to Load |
|---|---|---|
| **Track 1: Forms & Wizards** | Contact/intake forms, multi-step wizards, cross-page quote flows, checkout, validation, custom checkboxes/radios/selects | `references/forms-and-wizards.md` |
| **Track 2: Inclusive Components** | Nav bars, tabs, accordions, modals, dropdown disclosures, clickable cards, tooltips/toggletips, tables, toast/live regions, keyboard shortcuts | `references/inclusive-components.md` |
| **Track 3: Dashboards & Data UI** | SaaS dashboards, data tables, status chips, numeric metrics, activity feeds/timelines, row action menus, pricing/comparison tables, faceted filters | `references/dashboards-and-data-ui.md` |
| **Track 4A: Mobile Touch & AT Testing** | Thumb-zone layouts, mobile menus/sheets, touch-target sizing, gesture alternatives, keyboard/screen-reader/zoom verification | `references/mobile-touch-and-a11y-testing.md` |
| **Track 4B: Privacy & Ethical Consent** | Cookie consent banners, newsletter/marketing opt-ins, cancellation flows, checkout add-ons, privacy microcopy | `references/ethical-consent-and-privacy-ux.md` |

> **Compound Surfaces:** A multi-step intake wizard with a newsletter opt-in on mobile loads
> **Track 1** + **Track 4A** + **Track 4B**. A SaaS dashboard with modal row editors loads
> **Track 3** + **Track 2**.

---

## Step 2: Enforce Universal Non-Negotiable Invariants

Regardless of framework (vanilla HTML, Astro, React, Next.js, Vue, Svelte), **never ship** an
interactive component that violates these baseline rules:

### Track 1 Invariants — Forms & Multi-Step Wizards
1. **Explicit visible `<label for="...">` above the input, always.** Never rely on `placeholder`
   text as a label; placeholders vanish on focus and fail contrast/memory checks. No floating
   labels that shrink or move.
2. **Single-column vertical flow by default.** Multi-column forms split eye scanning and raise
   abandonment. Only pair tightly coupled short fields (e.g., `MM` / `YY`).
3. **Inline primary submit / next button directly beneath the active step.** If a multi-step
   wizard includes a desktop right-hand summary rail, keep that rail strictly read-only—never
   strand the primary submit CTA in a separate column away from the final field.
4. **Validate on submit (and optionally on blur after first error)—never on every keystroke
   before completion.** On error, render an error summary at the top of the form (`role="group"`,
   `aria-labelledby` pointing at its heading, `tabindex="-1"`) and move focus to it. Give it
   `<a href="#field-id">` jump links, plus inline field messages wired via `aria-describedby` and
   `aria-invalid="true"`. Word the heading without blame (*"There is a problem"*).
5. **Forgiving inputs & aligned controls.** Strip spaces/dashes in phone, card, and postal fields
   automatically. Align checkboxes and radios with `display: grid; grid-template-columns: auto 1fr;
   align-items: start; gap: 0.75rem;` inside `<fieldset>` + `<legend>`.
6. **Minimize data collected.** Justify every field. Never ask for phone number, company size, or
   job title unless the workflow genuinely requires it.

### Track 2 Invariants — Inclusive Components
1. **Native HTML first.** Use `<button type="button">` for actions, `<a href>` for navigation,
   `<dialog>` (`.showModal()`) for modals, `<details>`/`<summary>` for simple disclosures, and
   semantic landmarks (`<header>`, `<nav>`, `<main>`, `<footer>`) with a skip-to-content link.
2. **Full keyboard parity.** Every interactive widget must be operable with `Tab`, `Shift+Tab`,
   `Enter`, `Space`, `Escape`, and arrow keys (for composite widgets like tabs/menus), with a
   high-contrast `:focus-visible` ring (`≥2px`, `≥3:1` contrast).
3. **Never rely on color alone.** Active navigation states (`aria-current="page"`), validation
   errors, and status indicators must pair color with shape, underline, border, weight, or icon.
4. **No single-key shortcut hijacks.** Custom character-key shortcuts (`j`/`k`, `/`, `c`) must
   either require a modifier (`Cmd`/`Ctrl`/`Alt`) or include a user-accessible setting to disable
   them (WCAG 2.1.4).

### Track 3 Invariants — Dashboards & Data UI
1. **Let data drive form.** Bounded enums render as status chips; numbers right-align with
   `font-variant-numeric: tabular-nums`; long strings truncate cleanly with accessible full-text
   access; inactive/archived rows visually recede; chronological events render as timelines rather
   than flat timestamp-sorted tables; rollup summary charts precede dense log tables.
2. **Reserve color strictly for semantic data meaning.** Keep dashboard chrome neutral so red,
   amber, green, and entity avatars/initials immediately convey signal.
3. **Progressive disclosure on row actions.** Keep at most one primary row action visible; tuck
   Edit, Duplicate, Archive, and Delete behind a single accessible popover/kebab trigger.
4. **Scannable pricing & faceted filters.** Pricing tables keep sticky headers, explicit tier
   limits, and clear "Best for" rows; faceted filters show live result counts, removable active
   chips, a `Clear all` control, and a helpful zero-results recovery state.

### Track 4 Invariants — Mobile Touch, AT Testing & Ethical Privacy UX
1. **Touch target geometry.** Minimum **`44px × 44px`** (target **`48px × 48px`**) hit areas with
   **≥`8px`** spacing between adjacent controls. Where the project or another installed skill
   sets a larger minimum, meet the larger one. Place primary mobile actions in the natural lower
   thumb zone (bottom sheets / sticky bottom bar with `env(safe-area-inset-bottom)`).
2. **Zero gesture-only critical flows.** Every swipe-to-delete, drag-to-reorder, pinch, or
   long-press action must expose an equivalent single-tap button.
3. **Ethical, symmetric consent.** Cookie banners give **Accept** and **Reject** equal visual
   weight on the first layer. Zero pre-checked marketing checkboxes. Zero confirmshaming, fake
   countdowns, roach-motel cancellations, or sneak-into-basket add-ons.
4. **Plain-language privacy microcopy.** At every data-collection point, explain in one plain
   sentence why the data is needed, how long it is kept, and that it will not be sold or spammed.

---

## Step 3: Anti-Pattern Guardrail Table (Catch Before Coding)

Reject these frequent AI-generated interactive UI defects on sight:

| Defect Pattern | Why It Fails Users | Mandatory Replacement |
|---|---|---|
| Placeholder-only inputs | Vanishes on focus; fails contrast & memory for cognitive/screen-reader users | Permanent `<label for="...">` above input + `aria-describedby` hint |
| Stranded right-rail submit button in multi-step wizard | Eye and keyboard focus sit below the last field; users miss submit CTA | Keep right rail read-only sticky summary; place Submit inline below final field |
| `<div onclick>` or `role="menu"` for site navigation | Breaks Enter/Space activation, focus order, and screen-reader expectations | Native `<button type="button">` / `<a href>` + `aria-expanded` disclosure |
| Flat timestamp-sorted table for activity logs | Forces eye scanning across noisy columns with zero hierarchy | Day-grouped vertical activity timeline + rollup KPI strip above dense tables |
| 5 inline action buttons per table row | Destroys scanability and crowds narrow viewports | 1 primary row link/action + single `⋮` accessible popover menu |
| Swipe-only delete or hover-only tooltips | Unusable for keyboard, switch, mobile touch, and low-dexterity users | Visible single-tap button alternative + click/tap toggletip (`role="status"`) |
| Asymmetric cookie modal ("Accept" bold, "Reject" hidden) | Dark pattern eroding trust and violating GDPR/ePrivacy symmetry | Equal-weight `Accept all` + `Reject non-essential` on Layer 1 |

---

## Step 4: Implementation & Verification Workflow

1. **Design tokens check:** Consume semantic CSS custom properties (`--bg-surface`, `--ink-primary`,
   `--border-control`, `--focus-ring`, `--status-danger`) from `tokens.css` rather than hardcoding
   colors. If the project has no token file yet, run the `web-brand-tokens`
   workflow first; that skill installs with this one.
2. **Build with semantic markup + minimal progressive JS:** Prefer native browser state
   (`<dialog>`, `<details>`, `<fieldset>`, `form.reportValidity()` enhanced with custom accessible
   error summaries) or headless primitives (Radix / Base UI / Vaul / Sonner) over fragile `<div>`
   widgets.
3. **Run the 5-Pass Assistive-Tech & Ergonomics Check** from
   `references/mobile-touch-and-a11y-testing.md` before finishing:
   - Pass 1: Keyboard-only flow (tab order, focus trap, Escape return-focus, zero focus loss).
   - Pass 2: Screen reader announcement check (landmarks, labels, `aria-expanded`, `aria-live`).
   - Pass 3: 200% browser zoom & `320px` mobile reflow (zero horizontal scroll, zero overlap).
   - Pass 4: `prefers-reduced-motion` & `forced-colors` high-contrast mode check.
   - Pass 5: Cognitive load & ethical review (plain language, forgiving errors, symmetric consent).

---

## Deliverable Output Checklist

Every implementation produced by this skill MUST include:

1. Clean semantic HTML/JSX with explicit ARIA contracts only where native HTML falls short.
2. Responsive CSS respecting `≥16px` input/button font floor, `≥44px` touch targets (or the larger
   minimum in force), `tabular-nums` where numeric, and `:focus-visible` styling.
3. Complete error, empty, loading, and keyboard-interaction states (never "happy-path only").
4. Plain-language microcopy free of dark patterns or confirmshaming.
5. Brief verification notes summarizing keyboard controls and assistive-tech behavior. Say which of
   the five passes were actually run and with what (a browser, a screen reader, a zoom level), and
   which were only reasoned from the code.
6. A clear handoff when adjacent work is needed, as set out below.

---

## Examples

**Request:** "Our three-step quote form loses people on step 3. The submit button is in the summary
column on the right and errors only show as red borders. Fix it."

**Expected result:** Track 1 loaded, plus Track 4A if the form is used on phones. The summary rail
becomes read-only and the submit button moves inline under the last field. Validation runs on
submit, an error summary at the top takes focus and links to each invalid field, and each field has
a visible label above it and an inline message. The notes list the passes that were run.

**Check the result:**

- Every input has a `<label for>` above it; no placeholder stands in for a label.
- Submitting with errors moves focus to the summary, and each link in it lands on its field.
- The whole form can be completed with the keyboard alone, and focus is always visible.
- At `320px` wide and at 200% zoom nothing scrolls sideways or overlaps.
- Colors come from the project's tokens.

## Using this with other skills

- `web-brand-tokens` is required and installs with this skill. The CSS in the
  references uses its token names.
- `web-accessibility-rules`, when installed, sets fixed house rules for the same components. The
  invariants here follow them: native buttons and links, labels above inputs with no floating
  labels, the grouped error summary, focus trapped in dialogs with `Escape` to close, polite live
  regions, and undo instead of a confirmation dialog for an action that can be undone. One of its
  rules is stricter than the floor here: touch targets of 50×50px. Meet 50×50px in new components.
  The 44px floor is for an existing design that the user has not asked to change.
- `web-dashboard-rules`, when installed, gives the directives for dashboards and data
  tables. Track 3 follows them (right-aligned tabular numbers, centred status chips, timelines for
  event sequences, secondary actions in one menu that keyboard and touch can reach, empty states
  that explain themselves) and adds the markup and CSS.
- `web-audit`, `web-marketing-pages`, `web-performance` and
  `web-visual-polish` are optional companions for the work this skill's description rules
  out. Hand off only to one that is installed; otherwise say what work remains.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Components render with missing colors | The project has no token file, so the custom properties are undefined | Run the `web-brand-tokens` workflow first |
| A verification pass could not be run | The session has no browser or screen reader | Say which passes were run and with what, and which were reasoned from the code |
| The 44px floor conflicts with a 50×50px house rule | `web-accessibility-rules` is also installed | Meet 50×50px in new components. Keep 44px only for an existing design the user has not asked to change |
| The interface is native and has no HTML | The element and ARIA rules assume a browser | Do not apply them. This skill covers HTML rendered in a browser |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
