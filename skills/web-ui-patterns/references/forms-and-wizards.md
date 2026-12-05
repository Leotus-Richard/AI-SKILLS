# Forms & Multi-Step Wizards Engineering Playbook

Grounded in **Adam Silver's *Form Design Patterns*** and real-world multi-step intake audit
findings (e.g., disconnected right-rail submit buttons, cross-page `/services` → `/intake` state
loss, misaligned checkbox grids, and unstyled native `<select>` controls).

---

## 1. Core Form Architecture Rules

### 1.1 Explicit Visible Labels & Hint Wiring
- Every `<input>`, `<select>`, and `<textarea>` MUST have a permanently visible `<label for="...">`
  placed **above** the control (not inside it as a placeholder, and not as a shrinking floating
  label that clips or obscures formatting hints).
- Link helper text and error messages with `aria-describedby` (space-separated IDs: hint first,
  error second so screen readers announce both).
- Mark **optional** fields (`Company name (optional)`) when most fields are required, OR mark
  required fields with visible text `(required)` rendered in `--ink-muted` (**≥4.5:1 contrast**,
  never a tiny red asterisk alone).

### 1.2 Single-Column Flow
- Stack form fields in **one vertical column** (`max-width: 38rem`). Users scan straight down
  without guessing whether to read left-to-right or top-to-bottom.
- Only group tightly coupled short inputs horizontally when they represent one mental concept
  (e.g., `MM` / `YY` card expiry or `City` / `State` / `ZIP`), and stack them vertically below
  `480px`.

### 1.3 Multi-Step Wizard Architecture & Inline Submit Placement
- **The Right-Rail Submit Bug (Critical Anti-Pattern):** Putting the primary `Submit Request`
  button inside a sticky right-hand summary card while the user's eye and keyboard focus sit at
  the bottom of the left-column Step 3 fields causes missed submissions and keyboard confusion.
- **Required Pattern:**
  1. Keep the desktop right rail strictly as a **read-only sticky selection summary** (chosen
     service, estimated timeline, selected add-ons).
  2. Place the primary action button (`Continue to Step 2` / `Submit Intake Request`) and
     secondary `Back` button **inline directly underneath the active step's final field**.
  3. On mobile (`<1024px`), collapse the summary into a `<details>` drawer at the top of the step
     and keep the primary submit button inline at the bottom of the form.
- **Cross-Page State Persistence (`/services` → `/intake`):** When a user clicks "Request Cloud
  Migration" on `/services`, pass `?service=cloud-migration` in the URL AND mirror draft wizard
  state in `sessionStorage` so refreshing or navigating back never wipes answers. Pre-select the
  corresponding option and display a clear confirmation chip (`Selected: Cloud Migration`).

---

## 2. Validation Timing, Error Summary & Forgiving Inputs

### 2.1 Validate on Submit (and Optionally on Blur After Error)
- **Never validate on every keystroke (`onInput`) before the user finishes typing**—screaming
  "Invalid email address" after typing `j` creates immediate anxiety.
- Validate the current step on **Submit / Next**. Once a field has been marked invalid, clearing
  the error on `blur` or `input` once it becomes valid gives helpful positive feedback.
- On submission failure:
  1. Render an **Error Summary** banner at the top of the form with `role="group"`,
     `aria-labelledby` pointing at its heading and `tabindex="-1"`, and move focus
     (`errorSummaryRef.focus()`) directly to it. Moving focus is what announces it, so it needs
     no `role="alert"`.
  2. List each error as an anchor link `<a href="#field-id">` whose text matches the inline field
     error verbatim.
  3. Set `aria-invalid="true"` on each invalid input and link its inline error via
     `aria-describedby`.

### 2.2 Forgiving Input Parsing & Native Hints
- Accept human formatting variations and normalize server-side / on blur:
  - Phone numbers: accept `(555) 123-4567`, `5551234567`, and the same number with dots or a `+1` prefix — strip whitespace,
    dashes, parentheses, and dots before validation.
  - Postal / ZIP codes & currency: trim spaces, accept lowercase, strip `$` and commas.
- Always pair `type`, `inputmode`, and `autocomplete` so mobile keyboards and password managers
  work effortlessly:
  - Email: `type="email" autocomplete="email" autocapitalize="none" spellcheck="false"`
  - Numeric code / ZIP: `type="text" inputmode="numeric" autocomplete="postal-code"` (never
    `type="number"` for ZIPs, credit cards, or phone numbers—`type="number"` strips leading zeros
    and adds accidental scroll-wheel increments!).

---

## 3. Production HTML + CSS Reference Patterns

### 3.1 Multi-Step Wizard Layout + Accessible Error Summary

```html
<div class="wizard-layout">
  <form id="intake-form" class="wizard-main" novalidate aria-labelledby="step-heading">
    <!-- Top Error Summary (hidden until validation fails; focus() on submit error) -->
    <div id="error-summary" class="error-summary" role="group" aria-labelledby="error-summary-heading" tabindex="-1" hidden>
      <h2 id="error-summary-heading" class="error-summary__title">There is a problem: fix 2 items before continuing</h2>
      <ul>
        <li><a href="#work-email">Enter a valid work email address, such as alex@example.com</a></li>
        <li><a href="#scope-cloud">Select at least one project scope</a></li>
      </ul>
    </div>

    <p class="step-indicator" aria-live="polite">Step 2 of 3 — Project Scope</p>
    <h1 id="step-heading">What are we building together?</h1>

    <!-- Text Field with Explicit Label, Hint, Inline Error, and Forgiving Attributes -->
    <div class="field">
      <label for="work-email" class="field__label">
        Work email <span class="field__req">(required)</span>
      </label>
      <p id="work-email-hint" class="field__hint">
        We send your architecture brief here. Never added to marketing lists.
      </p>
      <input
        id="work-email"
        name="email"
        type="email"
        autocomplete="email"
        autocapitalize="none"
        spellcheck="false"
        required
        aria-invalid="true"
        aria-describedby="work-email-hint work-email-error"
        class="field__input"
      />
      <p id="work-email-error" class="field__error">
        Enter a valid work email address, such as alex@example.com
      </p>
    </div>

    <!-- Aligned Checkbox Grid inside Fieldset + Legend -->
    <fieldset class="field-group" aria-describedby="scope-error">
      <legend class="field__label">
        Project scope <span class="field__req">(select all that apply)</span>
      </legend>
      <div class="choice-stack">
        <label class="choice-row">
          <input id="scope-cloud" type="checkbox" name="scope" value="cloud-migration" />
          <span class="choice-row__text">
            <strong>Cloud architecture & migration</strong>
            <span class="choice-row__hint">Zero-downtime AWS/GCP cutover and IaC baseline</span>
          </span>
        </label>
        <label class="choice-row">
          <input id="scope-audit" type="checkbox" name="scope" value="security-audit" />
          <span class="choice-row__text">
            <strong>Reliability & cost audit</strong>
            <span class="choice-row__hint">2-week codebase, observability, and spend review</span>
          </span>
        </label>
      </div>
      <p id="scope-error" class="field__error">Select at least one project scope</p>
    </fieldset>

    <!-- Styled Native Select (Accessible Chevron, Never Div-Replaced) -->
    <div class="field">
      <label for="timeline" class="field__label">Target kickoff window (optional)</label>
      <div class="select-wrap">
        <select id="timeline" name="timeline" class="field__select">
          <option value="">Choose a window</option>
          <option value="immediate">Within 2 weeks</option>
          <option value="month">Next 30–60 days</option>
          <option value="quarter">Next quarter</option>
        </select>
      </div>
    </div>

    <!-- Primary Submit CTA Inline Directly Beneath Final Field -->
    <div class="wizard-actions">
      <button type="button" class="btn-secondary">Back to Step 1</button>
      <button type="submit" class="btn-primary">Submit Intake Request</button>
    </div>
    <p class="reassurance-note">
      A principal engineer replies within 1 business day. No automated drip sequence.
    </p>
  </form>

  <!-- Read-Only Sticky Summary Rail (Zero Primary Submit CTAs Here) -->
  <aside class="wizard-summary" aria-label="Request summary">
    <h2>Your selections</h2>
    <dl class="summary-list">
      <div><dt>Service</dt><dd>Cloud Architecture</dd></div>
      <div><dt>Estimated duration</dt><dd>4–6 weeks</dd></div>
    </dl>
  </aside>
</div>
```

### 3.2 CSS for Checkbox Alignment, Styled `<select>`, Error Summary & Wizard Grid

```css
.wizard-layout {
  display: grid;
  gap: var(--space-8, 2rem);
  grid-template-columns: minmax(0, 1fr);
  align-items: start;
}

@media (min-width: 64rem) {
  .wizard-layout {
    grid-template-columns: minmax(0, 40rem) minmax(16rem, 22rem);
    justify-content: space-between;
  }
  .wizard-summary {
    position: sticky;
    top: var(--space-8, 2rem);
  }
}

.field,
.field-group {
  display: grid;
  gap: 0.375rem;
  margin-block-end: var(--space-6, 1.5rem);
  border: 0;
  padding: 0;
}

.field__label {
  font-size: var(--text-ui, 1rem);
  font-weight: 600;
  color: var(--ink-primary);
}

.field__req,
.field__hint {
  font-size: 0.9375rem;
  font-weight: 400;
  color: var(--ink-muted); /* Must pass >= 4.5:1 contrast */
  margin: 0;
}

.field__input,
.field__select {
  width: 100%;
  min-height: 2.75rem; /* 44px touch floor */
  padding: 0.625rem 0.875rem;
  font-size: var(--text-ui, 1rem); /* >= 16px prevents iOS Safari zoom */
  color: var(--ink-primary);
  background-color: var(--bg-surface);
  border: 1.5px solid var(--border-control); /* >= 3:1 contrast */
  border-radius: var(--radius-sm, 4px);
}

.field__input[aria-invalid="true"] {
  border-color: var(--status-danger);
  border-width: 2px;
}

.field__error {
  margin: 0.25rem 0 0;
  font-size: 0.9375rem;
  font-weight: 600;
  color: var(--status-danger);
}

/* Error Summary Box */
.error-summary {
  padding: var(--space-4, 1rem) var(--space-6, 1.5rem);
  margin-block-end: var(--space-6, 1.5rem);
  border-left: 4px solid var(--status-danger);
  background-color: var(--bg-surface);
  border-radius: var(--radius-sm, 4px);
}
.error-summary a {
  color: var(--status-danger);
  text-decoration: underline;
  text-underline-offset: 3px;
}

/* Aligned Checkbox & Radio Rows (align-items: start + vertical gap) */
.choice-stack {
  display: grid;
  gap: 0.75rem; /* Clear vertical separation between rows */
  margin-block-start: 0.5rem;
}

.choice-row {
  display: grid;
  grid-template-columns: auto minmax(0, 1fr);
  align-items: start;
  gap: 0.75rem;
  padding: 0.75rem 0.875rem;
  min-height: 3rem; /* 48px comfortable tap row */
  border: 1px solid var(--border-control);
  border-radius: var(--radius-sm, 4px);
  background-color: var(--bg-surface);
  cursor: pointer;
}

.choice-row input[type="checkbox"],
.choice-row input[type="radio"] {
  width: 1.25rem;
  height: 1.25rem;
  margin-top: 0.15rem; /* Optical align with first line of bold label */
  accent-color: var(--accent-primary);
  flex-shrink: 0;
}

.choice-row__text {
  display: grid;
  gap: 0.125rem;
}

.choice-row__hint {
  font-size: 0.9375rem;
  color: var(--ink-muted);
}

/* Styled Native Select with Custom Accessible Chevron */
.select-wrap {
  position: relative;
}

.field__select {
  appearance: none;
  padding-inline-end: 2.75rem;
  background-image: url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='16' height='16' viewBox='0 0 16 16' fill='none'%3E%3Cpath d='M4 6l4 4 4-4' stroke='%236e7b8d' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E");
  background-repeat: no-repeat;
  background-position: right 0.875rem center;
  background-size: 1rem;
}

.wizard-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  align-items: center;
  margin-block-start: var(--space-6, 1.5rem);
}
```

---

## 4. Data Minimization Checklist

Before keeping any field in a form, ask:
1. **Can we derive or omit this?** (Don't ask for City + State if ZIP suffices; don't ask for
   "Confirm Email" when you send a magic link or confirmation receipt.)
2. **Do we need this *now*?** (Collect billing address or team size after booking, not on an
   initial lead/intake screen.)
3. **Is there plain-language justification next to sensitive fields?** (If asking for phone number
   or budget range, state in one sentence why it helps the user—not the sales CRM.)
