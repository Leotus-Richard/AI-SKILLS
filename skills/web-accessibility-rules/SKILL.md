---
name: web-accessibility-rules
description: "Audits and enforces semantic HTML, inclusive component behavior, robust keyboard interaction, and accessible form patterns. Use when authoring or modifying UI components, forms, navigation patterns, or interactive views, or when asked for an accessibility or semantic-HTML audit."
metadata:
  version: "3.1.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# Web Accessibility Rules — Inclusive Component & Semantic HTML Directives

When authoring or modifying interface components or templates, execute the following mandatory checks. Standard semantic HTML elements must always be prioritized over custom `<div>` / ARIA hacks.

---

## Prerequisites

- The component, form or view to write or audit: its HTML, JSX or template source.
- For rendered behavior (focus order, announcements, target size): a browser or a screen reader. Without one, report those items as read from the code.
- Nothing to install.

## Instructions

1. Use the four numbered sections below as the checklist for each component, form or view the task touches.
2. When writing or changing a component, apply every rule that fits it as you write.
3. When asked for an audit, report each violation with its location, the rule it breaks and the fix. Leave the code unchanged unless the user asked for fixes.
4. Read the Contradictions section before applying these rules to an established design or to an interface with no HTML.

---

## 1. Semantic Elements vs. Pseudo-Buttons
- **Prohibit `<div>` / `<span>` Buttons**: Never attach click handlers or `role="button"` to non-interactive elements (`<div>`, `<span>`, `<a>` without `href`). Use standard `<button type="button">` or `<button type="submit">`.
- **Link vs. Button Separation**:
  - If it navigates to a new URL, destination, or anchor: use an `<a href="...">`.
  - If it triggers an action, state mutation, dialog, or script: use a `<button>`.
- **Keyboard Parity for Free**: Using native `<button>` automatically guarantees Space and Enter activation, standard tab focus order, and screen reader announcements without custom event listeners.

---

## 2. Inclusive Form Design Patterns
- **Labels Above Inputs**: Every form field must have an explicit, persistent `<label for="[id]">` positioned directly **above** the input element.
  - **The Placeholder Anti-Pattern**: Never rely on `placeholder` text as a label. Placeholders disappear on focus, exhibit insufficient visual contrast, and fail assistive technology.
  - **No Floating Labels**: Avoid floating labels that shrink or animate, as they create cognitive friction and legibility issues for low-vision users.
- **Form Grouping & Legends**: Multi-field groups (such as radio button lists or checkbox groups) must be wrapped in a `<fieldset>` with an explicit `<legend>`.
- **Error Summary Banners**:
  - Form validation errors must be collected in an Error Summary banner at the top of the form with `role="group"` and `aria-labelledby="error-summary-heading"`.
  - Heading text must be clear and non-punitive (e.g., *"There is a problem"*, not *"Invalid Input Error"*).
  - Each item in the error summary must anchor link directly to the corresponding field `id` with `aria-describedby` linking the inline message.

---

## 3. Stateful & Interactive Component Semantics
- **Toggle Buttons**:
  - Implement toggles using `<button aria-pressed="true|false">` or `<button aria-expanded="true|false">`.
  - Do not repurpose `<input type="checkbox">` for immediate actions (e.g., toggling dark mode or activating features), as checkboxes imply deferred submission.
- **Accordions & Disclosures**:
  - Use `<button aria-expanded="true|false" aria-controls="[content-id]">` to toggle collapsible content.
  - The expandable container must have an explicit `id="[content-id]"` matching `aria-controls`.
- **Modals & Dialogs**:
  - Use standard `<dialog>` or a container with `role="dialog"`, `aria-modal="true"`, and `aria-labelledby="[title-id]"`.
  - Maintain a strict **focus trap** within the modal while open.
  - Pressing `Escape` must dismiss the dialog and restore keyboard focus to the triggering element.
- **Live Regions**:
  - Asynchronous content updates (search result counts, dynamic filter counters, upload progress) must be wrapped in an `aria-live="polite"` or `role="status"` container to announce changes without interrupting active screen reader tasks.

---

## 4. Bounded Affordance & Touch Ergonomics
- **Bounded Interactive Shapes**: Interactive elements must feature clear, bounded containers (visible borders or contrasting surface fills). Never leave interactive controls as floating, unbounded text.
- **Minimum 50×50px Hit Targets**: Touch targets must occupy at least **50×50px** of clickable/tappable area (via padding or physical dimensions) to accommodate finger-tap imprecision.
- **Catastrophe Reversibility (Undo over Modals)**:
  - When a destructive action (deletion, archiving) can be undone, avoid an intrusive confirmation modal (*"Are you sure?"*). Execute it at once and show a persistent, non-modal **Undo notification banner**.
  - When it cannot be undone (permanent deletion, sending a message, moving money), keep a confirmation that names the action and its consequence.

---

## Examples

Request: "Audit this signup form component for accessibility."

Expected result: findings such as these, each with its location, the rule and the fix. The submit control is a `<div>` with a click handler and should be `<button type="submit">` (section 1). The email field uses its placeholder as its label and needs a `<label>` above it (section 2). Validation errors appear only inline, with no error summary at the top that links to each field (section 2). The close icon is 24×24px, below the 50×50px minimum (section 4). The code is not changed, because an audit was requested.

---

## Using this with other skills

This skill works by itself and requires no other skill. It names two optional companions. Use one only when it is installed.

- **`web-ui-patterns`** builds the components these rules judge: forms and multi-step wizards, tabs, accordions, dialogs, menus, data tables and consent banners, with markup, CSS and five test passes. Use it when a component has to be built or rebuilt, not only checked. Its invariants follow the rules here. Its touch-target floor is 44px, and it defers to the 50×50px rule here for new components, so the two do not conflict.
- **`web-ui-lint`** turns three of these rules into ESLint checks for JSX and TSX: no clickable `<div>` or `<span>`, a label for every form field, and a minimum touch-target size. Use it when the user wants the rules enforced in CI. Its checks are heuristics, so keep reviewing against the rules here.

## Contradictions

- The `web-design-playbooks` skill, when installed, works within a product's established design and uses platform minimums, such as 44×44px touch targets on the web. The directives here are stricter house rules. Apply them to new components. In an established design, report where it falls short and name the rule behind each finding (50px here, 44px platform minimum), and change the established pattern only when the user asked for this audit or for the fix.
- The `gpui-desktop-ui` skill, when installed, builds native Rust interfaces with no HTML. The element and ARIA rules here do not apply to GPUI code. Apply only the rules that do not depend on HTML: every action reachable from the keyboard, persistent labels, large enough targets and undo for reversible destructive actions.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| A rule cannot be applied because the interface has no HTML | The target is a native interface, such as GPUI | Apply only the rules that do not depend on HTML, as the Contradictions section says |
| The 50×50px rule conflicts with an existing design's 44px targets | The product has an established design that uses platform minimums | Report the gap and name both rules. Change the pattern only when the user asked for the fix |
| Focus order or screen reader output could not be checked | The session has no browser or assistive technology | Say which checks were run and which were read from the code |
| An audit turned into code changes | The request was for a report | List each fix as a proposal and leave the code unchanged unless the user asked for fixes |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
