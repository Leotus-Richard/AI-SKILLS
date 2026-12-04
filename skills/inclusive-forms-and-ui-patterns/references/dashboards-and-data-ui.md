# Dashboards, Data Tables, Pricing & Faceted Filters

Grounded in **Kole Jain's *3 Dashboard UI Flaws*** (data-driven form, semantic-only color +
avatars, progressive disclosure popovers) and **Vitaly Friedman's *Smart Interface Design Patterns
Checklists*** (scannable pricing/comparison tables and faceted search/filtering).

---

## 1. Kole Jain's 3 Dashboard UI Flaws (and Exact Fixes)

### Flaw 1: Treating Every Field as Plain Text Instead of Letting Data Drive Form
Amateur dashboards dump raw strings into identical table cells. Experienced dashboards shape each
data type so operators scan anomalies in milliseconds:

1. **Bounded Enums → Status Chips (Color + Shape/Icon):** Status fields (`Active`, `Degraded`,
   `Paused`, `Failed`) render as compact semantic chips with an icon or dot + text label—never
   plain unstyled text and never color alone.
2. **Numbers & Currencies → Right-Aligned `tabular-nums`:** Always right-align numeric, currency,
   percentage, and duration columns with `font-variant-numeric: tabular-nums` so decimal points
   and magnitude line up vertically.
3. **Long Identifiers & Descriptions → Intentional Truncation:** Cap noisy strings (URLs, commit
   hashes, long customer names) with `overflow: hidden; text-overflow: ellipsis; white-space: nowrap`
   inside a constrained column width, and expose the full value in the row detail drawer or an
   accessible focusable popover—never let one 90-character string wrap a row to 4 lines.
4. **Inactive / Archived / Canceled Rows → Visually Muted:** Lower visual salience on inactive
   records (subtle `--ink-muted` text + muted chip, still ≥4.5:1 contrast) so live operational rows
   command attention immediately.
5. **Chronological Events → Activity Timelines (Not Timestamp-Sorted Tables):** Audit logs,
   deployment histories, and incident updates read far faster as a vertical timeline grouped by
   day (`Today`, `Yesterday`) with actor avatars and relative/exact timestamps than as a flat
   5-column spreadsheet.
6. **Dense Logs → Rollup Summary Chart Above the Table:** Place a compact sparkline, bar rollup,
   or 3–4 KPI summary cards *above* high-volume tables so users see the trend and spike before
   drilling into individual rows.

### Flaw 2: Decorative Rainbow Chrome Instead of Semantic-Only Color + Avatars
- Keep navigation, cards, headers, and table chrome **strictly neutral** (`--bg-canvas`,
  `--bg-surface`, `--ink-primary`, `--border-subtle`).
- Reserve chromatic colors exclusively for **data meaning**:
  - Success / Healthy (`--status-success`)
  - Warning / Needs Action (`--status-warning`)
  - Danger / Error / SLA Breach (`--status-danger`)
  - Active / Informational (`--status-info`)
- Pair people, teams, and organizations with **real avatars or deterministic initials badges**
  (`28px–32px` circle/squircle) so users visually recognize owners without reading every full name.

### Flaw 3: Crowding Every Table Row with 4–6 Inline Action Buttons
- Repeating `View`, `Edit`, `Duplicate`, `Export`, and `Delete` buttons on every single row
  destroys scanability and wastes 25% of table width.
- **Fix (Progressive Disclosure):** Expose at most **1 primary action** (or make the row title a
  clean link to detail view) and tuck all secondary actions behind a single accessible `More
  actions` (`⋮`) popover/menu button (`aria-haspopup="menu"`, `aria-expanded`).

---

## 2. Production Dashboard Table & Activity Timeline Code

```html
<!-- Rollup Summary Strip Above Dense Table -->
<section class="kpi-strip" aria-label="Deployment summary (last 30 days)">
  <div class="kpi-card">
    <span class="kpi-card__label">Successful deploys</span>
    <strong class="kpi-card__value">142</strong>
    <span class="kpi-card__delta kpi-card__delta--up">+12% vs prior 30d</span>
  </div>
  <div class="kpi-card">
    <span class="kpi-card__label">Rollbacks</span>
    <strong class="kpi-card__value">2</strong>
    <span class="kpi-card__delta">1.4% failure rate</span>
  </div>
  <div class="kpi-card">
    <span class="kpi-card__label">Median build time</span>
    <strong class="kpi-card__value">1m 48s</strong>
    <span class="kpi-card__delta kpi-card__delta--up">-24s faster</span>
  </div>
</section>

<!-- Data-Driven Accessible Table -->
<div class="table-scroll" role="region" aria-labelledby="env-table-heading" tabindex="0">
  <table class="data-table">
    <caption id="env-table-heading" class="sr-only">Active customer environments</caption>
    <thead>
      <tr>
        <th scope="col">Environment</th>
        <th scope="col">Owner</th>
        <th scope="col" class="status">Status</th>
        <th scope="col" class="num">Monthly Spend</th>
        <th scope="col" class="num">P95 Latency</th>
        <th scope="col"><span class="sr-only">Actions</span></th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="cell-truncate" title="prod-us-east-billing-core-v4">
          <a href="/envs/billing-core" class="row-link">prod-us-east-billing-core-v4</a>
        </td>
        <td>
          <span class="actor">
            <span class="avatar" aria-hidden="true">MR</span>
            <span>Maya Rao</span>
          </span>
        </td>
        <td class="status"><span class="chip chip--success">● Healthy</span></td>
        <td class="num">$4,820.00</td>
        <td class="num">42 ms</td>
        <td class="cell-actions">
          <button
            type="button"
            class="kebab-btn"
            aria-label="Actions for prod-us-east-billing-core-v4"
            aria-haspopup="menu"
            aria-expanded="false"
          >⋮</button>
        </td>
      </tr>
      <tr class="row--inactive">
        <td class="cell-truncate" title="legacy-eu-staging-2024">
          <a href="/envs/legacy-eu" class="row-link">legacy-eu-staging-2024</a>
        </td>
        <td>
          <span class="actor">
            <span class="avatar" aria-hidden="true">DK</span>
            <span>Devon Kim</span>
          </span>
        </td>
        <td class="status"><span class="chip chip--muted">○ Archived</span></td>
        <td class="num">$0.00</td>
        <td class="num">—</td>
        <td class="cell-actions">
          <button
            type="button"
            class="kebab-btn"
            aria-label="Actions for legacy-eu-staging-2024"
            aria-haspopup="menu"
            aria-expanded="false"
          >⋮</button>
        </td>
      </tr>
    </tbody>
  </table>
</div>
```

```css
.kpi-strip {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(13rem, 1fr));
  gap: var(--space-4, 1rem);
  margin-block-end: var(--space-6, 1.5rem);
}
.kpi-card {
  padding: var(--space-4, 1rem) var(--space-6, 1.5rem);
  background: var(--bg-surface);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md, 4px);
  display: grid;
  gap: 0.25rem;
}
.kpi-card__label { font-size: 0.875rem; color: var(--ink-muted); }
.kpi-card__value { font-size: 1.75rem; font-variant-numeric: tabular-nums; }
.kpi-card__delta { font-size: 0.875rem; color: var(--ink-muted); }
.kpi-card__delta--up { color: var(--status-success); }

.table-scroll {
  overflow-x: auto;
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-md, 4px);
  background: var(--bg-surface);
}
.data-table {
  width: 100%;
  border-collapse: collapse;
  font-size: var(--text-ui, 1rem);
}
.data-table th,
.data-table td {
  padding: 0.875rem 1rem;
  border-bottom: 1px solid var(--border-subtle);
  text-align: left;
  vertical-align: middle;
}
.data-table th {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--ink-muted);
  background: var(--bg-elevated);
}
.data-table .num {
  text-align: right;
  font-variant-numeric: tabular-nums;
  white-space: nowrap;
}
/* Short status chips sit centred in their column; text stays left, numbers right */
.data-table .status {
  text-align: center;
}
.cell-truncate {
  max-width: 18rem;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}
.row--inactive td {
  color: var(--ink-muted);
}
.actor { display: inline-flex; align-items: center; gap: 0.5rem; }
.avatar {
  width: 1.75rem;
  height: 1.75rem;
  border-radius: 9999px;
  display: inline-grid;
  place-items: center;
  font-size: 0.75rem;
  font-weight: 700;
  background: var(--bg-elevated);
  border: 1px solid var(--border-control);
  color: var(--ink-primary);
}
.chip {
  display: inline-flex;
  align-items: center;
  gap: 0.375rem;
  padding: 0.2rem 0.6rem;
  border-radius: 9999px;
  font-size: 0.875rem;
  font-weight: 600;
  border: 1px solid currentColor;
  white-space: nowrap;
}
.chip--success { color: var(--status-success); }
.chip--muted { color: var(--ink-muted); }
.kebab-btn {
  min-width: 2.75rem;
  min-height: 2.75rem; /* 44px touch target */
  border: 1px solid transparent;
  background: transparent;
  color: var(--ink-primary);
  border-radius: var(--radius-sm, 4px);
  cursor: pointer;
}
.kebab-btn:hover { border-color: var(--border-control); background: var(--bg-elevated); }
```

---

## 3. Scannable Pricing & Comparison Tables (Vitaly Friedman)

When building SaaS pricing or tier comparison matrices:
1. **Sticky tier header row** (`position: sticky; top: 0`) so buyers never lose track of which
   column belongs to `Starter`, `Growth`, or `Enterprise` while scrolling down 15 feature rows.
2. **Explicit `"Best for"` qualifier row** right under the price (`"Best for 5–20 person teams
   shipping weekly"`), plus unambiguous numeric limits (`500 GB transfer`, `90-day retention`)—
   never vague checkmarks with hidden asterisks.
3. **"Show differences only" toggle** on tables with >8 rows so buyers compare what actually
   changes between tiers instead of scanning 14 identical checkmarks.
4. **Honest Billing Toggle:** If showing Annual vs. Monthly pricing, update the displayed price
   instantly (paired with `aria-live="polite"`) and state the exact annual total (`$948 billed
   annually`)—never trick users with `$79/mo*` in tiny gray print.
5. **Semantic HTML `<table>` always:** Screen readers and AI agents parse real `<thead>`/`<th scope="col">`
   and `<th scope="row">` far better than nested CSS grid `<div>` walls.

---

## 4. Faceted Search & Filtering Checklist

Every filterable catalog, directory, or dashboard view MUST implement five mechanics:
1. **Live Result Count:** Announce `"Showing 18 of 142 deployments"` inside a polite `role="status"`
   region whenever filters change.
2. **Removable Active Filter Chips:** Display currently applied filters above the results as
   explicit removable buttons (`Region: us-east-1 ×`, `aria-label="Remove Region us-east-1 filter"`)
   alongside a single **`Clear all filters`** action.
3. **Filter Counts Before Click:** Show result counts beside each facet option (`Degraded (3)`,
   `Healthy (139)`) so users never click into dead ends.
4. **Zero-Results Recovery State:** Never show a blank white box. Render `"No deployments match
   these 3 filters"` with a one-click `Reset all filters` button and suggestions to relax the
   strictest filter.
5. **Mobile Filter Drawer:** On viewports `<768px`, collapse multi-facet sidebars into a single
   `Filters (2 active)` button that opens a thumb-zone bottom sheet (`Vaul` or `<dialog>`) with
   a sticky `Show 18 results` footer button.
