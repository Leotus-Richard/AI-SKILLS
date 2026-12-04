# Ethical Consent, Anti-Dark-Patterns & Privacy UX

Grounded in ***The Ethical Design Handbook*** (Trine Falbe, Kim Andersen, Martin Michael
Frederiksen) and **Heather Burns' *Understanding Privacy***. Ethical UX is both a legal baseline
(GDPR/ePrivacy/CCPA/FTC Click-to-Cancel) and a long-term trust moat: manipulative patterns erode
brand credibility instantly among savvy B2B and consumer buyers.

---

## 1. Dark-Pattern Ban List (Zero-Tolerance Rules)

Never generate, suggest, or leave intact any of these deceptive UI patterns:

| Banned Dark Pattern | Manipulative Example (FORBIDDEN) | Ethical Replacement (REQUIRED) |
|---|---|---|
| **Confirmshaming** | Primary: `"Yes, save 20%!"` / Dismiss: `"No thanks, I prefer paying full price"` | Primary: `"Apply 20% discount"` / Dismiss: `"No thanks, continue"` |
| **Roach Motel** | 1-click self-serve signup; cancellation requires calling support 9am–5pm EST | Symmetric self-serve cancellation in Billing settings with clear confirmation & date |
| **Sneak Into Basket** | Pre-checking `"Add $14/mo shipping insurance"` or adding an ebook silently at checkout | Unchecked optional add-on with explicit price and clear opt-in click |
| **Trick Questions** | `"Uncheck this box if you do not want to opt out of partner emails"` | Single affirmative opt-in: `"Send me monthly product release notes (optional)"` — **unchecked by default** |
| **Fake Scarcity / Countdowns** | JavaScript timer resetting to `14:59` on every page reload; fake `"3 seats left"` | Only show real inventory or real cohort deadlines backed by server truth |
| **Asymmetric Cookie Walls** | Bright solid `"Accept All"` button + faint tiny `"Manage settings"` text link hiding Reject 3 clicks deep | Equal-size, equal-contrast `"Accept all"` and `"Reject non-essential"` buttons on Layer 1 |
| **Forced Continuity** | Free trial silently converts to annual billing without reminder or clear notice | Plain upfront renewal date/amount + pre-charge email reminder 3–7 days prior |

---

## 2. Symmetric Cookie Consent Banner (Layer 1 + Granular Preferences)

Under GDPR / ePrivacy and *Understanding Privacy*:
1. **Strictly necessary cookies** (session auth, CSRF, shopping cart, consent preference itself)
   do not require consent and stay on; **analytics, ads, and third-party tracking scripts MUST NOT
   fire before explicit opt-in consent**.
2. **Equal visual hierarchy on Layer 1:** `"Accept all"` and `"Reject non-essential"` MUST share
   the exact same size, height (≥44px), border/fill prominence, and click depth (1 click).
3. **Granular Layer 2 (`Customize`):** Every non-essential category starts **OFF** by default.
4. **Revocable anytime:** Keep a persistent `"Cookie preferences"` button in the global `<footer>`
   so users can change or withdraw consent in one click.

```html
<!-- Accessible, Symmetric Cookie Consent Banner -->
<aside
  id="cookie-banner"
  class="consent-banner"
  role="dialog"
  aria-labelledby="consent-title"
  aria-describedby="consent-desc"
>
  <div class="consent-banner__body">
    <h2 id="consent-title" class="consent-banner__title">Your privacy choices</h2>
    <p id="consent-desc" class="consent-banner__desc">
      We use strictly necessary cookies to keep this site secure and working. With your permission,
      we also use privacy-friendly analytics to understand which guides are helpful. No ads, no
      cross-site tracking, and we never sell your data.
      <a href="/privacy">Read our plain-language privacy policy</a>.
    </p>
  </div>

  <!-- Symmetric Primary Choices: Identical Weight, Size & Contrast -->
  <div class="consent-banner__actions">
    <button type="button" id="consent-reject" class="btn-symmetric">
      Reject non-essential
    </button>
    <button type="button" id="consent-accept" class="btn-symmetric">
      Accept all
    </button>
    <button
      type="button"
      id="consent-customize"
      class="btn-link"
      aria-expanded="false"
      aria-controls="consent-prefs"
    >
      Customize preferences
    </button>
  </div>

  <!-- Layer 2: Granular Toggles (All Non-Essential Unchecked by Default) -->
  <form id="consent-prefs" class="consent-prefs" hidden>
    <fieldset class="field-group">
      <legend class="sr-only">Cookie categories</legend>
      <label class="choice-row">
        <input type="checkbox" checked disabled />
        <span class="choice-row__text">
          <strong>Strictly necessary (always active)</strong>
          <span class="choice-row__hint">Session state, security tokens, and saving this preference.</span>
        </span>
      </label>
      <label class="choice-row">
        <input type="checkbox" name="analytics" value="true" />
        <span class="choice-row__text">
          <strong>Aggregated analytics (optional)</strong>
          <span class="choice-row__hint">Counts page visits and broken links without ad profiles.</span>
        </span>
      </label>
    </fieldset>
    <button type="submit" class="btn-symmetric">Save my preferences</button>
  </form>
</aside>
```

```css
.consent-banner {
  position: fixed;
  inset-inline: 1rem;
  bottom: max(1rem, env(safe-area-inset-bottom));
  z-index: 60;
  max-width: 46rem;
  margin-inline: auto;
  padding: 1.25rem 1.5rem;
  background: var(--bg-surface);
  color: var(--ink-primary);
  border: 1.5px solid var(--border-strong);
  border-radius: var(--radius-md, 4px);
  display: grid;
  gap: 1rem;
}

.consent-banner__actions {
  display: flex;
  flex-wrap: wrap;
  gap: 0.75rem;
  align-items: center;
}

/* Identical visual prominence for Accept & Reject */
.btn-symmetric {
  min-height: 2.75rem;
  padding: 0.625rem 1.125rem;
  font-size: var(--text-ui, 1rem);
  font-weight: 600;
  color: var(--ink-primary);
  background: var(--bg-elevated);
  border: 1.5px solid var(--border-strong);
  border-radius: var(--radius-sm, 4px);
  cursor: pointer;
}

.btn-link {
  min-height: 2.75rem;
  padding: 0.5rem 0.25rem;
  background: transparent;
  border: 0;
  color: var(--accent-link);
  text-decoration: underline;
  text-underline-offset: 3px;
  font-size: var(--text-ui, 1rem);
  cursor: pointer;
}
```

---

## 3. Zero Pre-Checked Opt-Ins & Plain-Language Privacy Microcopy

Every form collecting personal data MUST enforce two rules:

### Rule A: Unchecked Affirmative Opt-Ins Only
Never bundle marketing emails into "Terms of Service" acceptance, and never pre-check a
newsletter checkbox:

```html
<label class="choice-row">
  <input type="checkbox" name="newsletter_opt_in" value="yes" />
  <span class="choice-row__text">
    <strong>Send me quarterly architecture notes (optional)</strong>
    <span class="choice-row__hint">1 email per quarter. Unsubscribe in 1 click anytime.</span>
  </span>
</label>
```

### Rule B: Just-in-Time Privacy Microcopy at Data Collection Points
Instead of burying data handling inside a 6,000-word legalese wall, place one crisp sentence
directly below the input or submit button covering **purpose, retention, and non-abuse**:

- **Contact / Intake Form:**
  > *"We use your email solely to reply to this project inquiry and delete inactive threads after
  > 12 months. Never shared with third parties or added to marketing lists."*
- **Account / SaaS Signup:**
  > *"Your workspace data stays encrypted in `us-east-1` and is never used to train third-party AI
  > models. Export or permanently delete your account anytime from Settings."*
- **Billing / Cancellation Screen:**
  > *"Cancel in one click before May 1, 2026 to stop renewal. Your data remains downloadable for
  > 30 days after cancellation."*
