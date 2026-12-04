---
name: dashboard-data-orchestrator
description: "Enforces data-driven UI layouts, tabular place-value alignment, progressive disclosure, and contextual empty states for analytics and dashboards. Use when designing or modifying metrics cards, data tables, analytics views, or operational dashboards."
metadata:
  version: "2.0.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# Dashboard Data Orchestrator — Professional Dashboard Architecture

When constructing analytical dashboards, reporting views, or data tables, apply these directives to ensure clarity and avoid amateur layout flaws.

---

## 1. Let the Data Dictate the Form
- **Right-Aligned Numerical Data**: All numerical metrics, currency values, percentages, and quantities in tabular views must be **right-aligned** and formatted with tabular/monospace figures (`font-variant-numeric: tabular-nums`). This allows users to scan and compare place values down a column instantly.
- **Left-Aligned Text / Center-Aligned Badges**: Align textual descriptions and entity names to the left; center-align short status badges or icon toggles.
- **Temporal Event Sequences as Timelines**: Never render chronological audit logs or historical event sequences as raw multi-column tables. Convert sequential timestamps into visual timeline flows or chronological activity feeds.

---

## 2. Progressive Disclosure & The "Invisible UI"
- **Protect the Primary Workspace**: Do not overwhelm the main display by exposing all actions simultaneously. Limit default visible controls to the primary task.
- **Secondary Actions in Contextual Drawers/Popovers**: Tuck secondary actions (exporting, cloning, raw payload inspection) into action menus (`...`) or sliding contextual drawers. Hover may reveal a shortcut to them on pointer devices, but every action must also be reachable by keyboard and by touch.
- **Affordance & Tooltips**:
  - Every icon-only button must include an explicit, accessible tooltip and `aria-label`.
  - Technical abbreviations, metric acronyms (e.g., CAC, LTV, MRR), and system metrics must provide contextual definitions on hover/focus.
- **Copy Chips**: High-utility identifiers (UUIDs, API endpoints, commit hashes) must be displayed as compact, one-click copy chips with visual confirmation.

---

## 3. Data States & Visual Hierarchy
- **Zero-State / Empty-State Guidance**:
  - Never display raw blank containers or empty tables with *"No data found"*.
  - Provide an illustrated empty state explaining **why** data is absent, what condition will populate it, and a primary call-to-action (CTA) to initiate the workflow.
- **Functional Use of Color**:
  - Reserve saturated colors (red, amber, green) strictly for status and alert thresholds.
  - Prohibit using bright accent colors for purely decorative borders or random chart series fills.

---

## 4. Responsive Zones & Ergonomics
- **Primary Zone (Center)**: Core operational telemetry and active graphs live in the visual center.
- **Secondary Zone (Edges/Tabs)**: Filter controls, date-range pickers, and segment toggles sit along the upper or side boundaries.
- **Tertiary Zone (Corners)**: Account settings, global documentation, and platform preferences remain in top-right corners.
