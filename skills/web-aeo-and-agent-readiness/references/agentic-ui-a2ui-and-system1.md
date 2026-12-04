# Agentic UI: Google A2UI, System 1 vs. System 2 & Product Simplicity

Grounded in *Google Just Killed the Chatbot Reply (A2UI)*, *Autocomplete for Actions* (Scott Roberts,
Workday), and *Designing Product Simplicity for the Agentic AI Era* (Microsoft).

When your website or web application embeds AI capabilities (interactive assistants, guided product
finders, intake triage, workflow copilots), **do not default to a generic floating chatbot box that
outputs walls of prose**. Modern agentic UX renders **native interactive components** and delivers
**fast System 1 action previews** before falling back to slow System 2 chat loops.

---

## 1. Google A2UI: Declarative Native Component Rendering vs. Chat Walls

### Why Chatbot Text Walls Fail Users
When a buyer asks an embedded site assistant *"Which plan fits 40 engineers on AWS with SAML SSO,
and can I book a walkthrough next Tuesday?"*, a traditional chatbot dumps 250 words of markdown
bullet points and tells the user to click three links and re-enter their details.

**Agent-to-UI (A2UI)** flips the contract: the agent returns **structured, declarative UI payloads**
referencing components already built in your host application's design system—so the response renders
as a native pricing summary card, interactive tier toggle, and live Tuesday time-slot picker.

### Core A2UI Architectural Principles
1. **Strict Component Allowlist (Security First):** The agent NEVER emits raw HTML, `<script>`, or
   arbitrary CSS. It emits typed component descriptors (`type`, `props`, `actions`) validated against
   a strict host schema (e.g., Zod / JSON Schema). Unknown component types degrade safely to plain text.
2. **Host-Owned Styling & Accessibility:** Components render using your site's existing `tokens.css`
   and inclusive accessible primitives (Radix / Base UI / native `<button>`, `<dialog>`), guaranteeing
   brand cohesion, WCAG contrast, and keyboard navigation automatically.
3. **Structured Action Callbacks:** Clicking a rendered control emits a typed action event back to
   the app or agent (e.g., `select_plan`, `confirm_booking_slot`) instead of forcing the user to type
   another natural-language prompt.

### Payload and Catalog Contract

The payload schema, the component catalog and its versioning belong to the `a2ui-catalog-builder`
skill, which installs with this one. Design them there and keep one format for the product. This
reference covers what surrounds that contract: when to render a component instead of prose, how
fast each kind of action should feel, and how to keep the feature simple.

Whatever the catalog holds, the host renderer fails closed: a component type that is not in the
catalog is not rendered.

---

## 2. System 1 vs. System 2 UX Architecture (Workday / Scott Roberts)

Borrowing from cognitive psychology (*Autocomplete for Actions*), split embedded AI interactions into
two deliberate speeds rather than routing every user intent through a 6-second LLM loop:

| Dimension | System 1: Fast Autocomplete for Actions | System 2: Deliberate Agent Reasoning |
|---|---|---|
| **Latency target** | `< 150ms` (feels instantaneous, deterministic) | `2–15s` (streaming with explicit progress steps) |
| **Mechanism** | Predictive intent matching, structured command palette (`cmdk`), pre-computed actions, inline ghost suggestions | Multi-step LLM synthesis, RAG over docs/data, tool-calling chains |
| **User effort** | Zero prompt writing — press `Tab`, `Enter`, or 1 click | Express multi-constraint goal or review generated plan |
| **Best use cases** | Filter tables, jump to matching pricing tier, pre-fill intake fields from domain/email, draft routine status update, quick action suggestions | Compare 3 architectures against custom compliance constraints, synthesize 20 audit findings, build a custom migration plan |
| **Safety / Trust UX** | Instant inline preview + 1-click Undo for anything that can be undone | Visible plan/assumptions + "Approve & Run" on the plan; a step that cannot be undone keeps its own approval |

### System 1 Design Pattern: "Autocomplete for Actions"
Instead of waiting for the user to open a sidebar and type *"Can you filter this table to failed US
deployments from the last 24 hours and export CSV?"*:
1. Detect context (current page, cursor/selection, recent filter history, command-bar keystrokes).
2. Surface **1–3 high-confidence action pills** directly inline (`Filter: Failed US deploys (24h)`,
   `Estimate Scale tier for 150M events`, `Pre-fill AWS EKS scope`).
3. Show a **live visual preview** of what the action will change before committing.
4. Execute deterministically via typed client/API functions—never invoke an LLM to perform an action
   a deterministic function can execute in 20ms.

---

## 3. Designing Product Simplicity for the Agentic AI Era (Microsoft)

AI features fail adoption when they add cognitive clutter on top of an already dense UI. Apply five
simplicity rules:

1. **Kill Blank-Prompt Paralysis:** Never confront a first-time visitor with an empty `"Ask me
   anything..."` textarea. Provide 3–4 concrete, page-contextual starter prompts grounded in what the
   user is currently viewing (on `/pricing`: `"Estimate cost for my event volume"`, `"Compare Scale
   vs Enterprise"`).
2. **Contextual Embedding Over Floating Chat Bubbles:** Place AI assistance *at the point of
   hesitation* (inside the pricing calculator, next to complex documentation tables, inside the
   command menu) instead of an intrusive bottom-right chatbot widget that obscures mobile CTAs.
3. **Progressive Disclosure of Reasoning:** Show the concise answer and native A2UI control first;
   collapse citations, SQL/tool calls, and chain-of-thought details behind an optional `"View
   sources & assumptions"` `<details>` disclosure.
4. **Honest Uncertainty & Instant Human Escape Hatch:** When confidence is low or a question crosses
   commercial/legal boundaries (custom enterprise terms, security questionnaires), state clearly what
   the assistant cannot confirm and surface a direct human action (`Email solutions engineering` /
   `Book 15-min call`) pre-populated with conversation context.
5. **Reversible State & Clear Authorship:** Visually distinguish AI-suggested values from saved
   user data (subtle badge + accept/dismiss controls) and guarantee non-destructive undo for every
   automated change.

---

## 4. Quick Decision Matrix: Which Agentic UI Pattern to Ship?

| User Need on Website / App | Wrong Pattern | Right Pattern |
|---|---|---|
| Choose the right pricing tier | Multi-turn chatbot asking 6 text questions | Interactive 3-slider estimator + A2UI `PlanRecommendationCard` |
| Search docs or jump to an action | Slow LLM chat widget answering navigation queries | System 1 `cmdk` command bar with instant fuzzy search + action shortcuts |
| Diagnose an architecture or RFP fit | Wall of markdown paragraphs | System 2 streaming synthesis returning an A2UI `SpecComparisonTable` + pre-filled intake action |
| Book a discovery call | Chat bot asking for dates in plain text | Native A2UI `BookingSlotPicker` with timezone detection and 1-click hold |
