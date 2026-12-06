---
name: a2ui-catalog-builder
description: "Constructs and enforces client-side Agent-to-User Interface (A2UI) component catalogs, separating generative UI layout specs from raw data payloads. Use when designing generative UI pipelines, agent-driven action cards, or conversational interface surfaces."
metadata:
  version: "2.3.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# A2UI Catalog Builder — Generative UI Architecture & Catalog Directives

When building interfaces where artificial intelligence or autonomous agents generate user interfaces, eliminate unstructured markdown chat streams. Enforce the **A2UI protocol** and **System 1 Action Autocomplete** to render native, secure, interactive components.

These directives govern the product's runtime agents: the ones that emit interface specifications for end users while the product runs. They do not restrict a coding agent that writes the application's source, which includes the catalog's own components.

---

## Prerequisites

- The product's client component library or design system. The catalog registers components that already exist on the client.
- The actions the runtime agent may trigger, and which of them cannot be undone.
- Nothing to install. The catalog schema and the macro expander are written in the project's own stack.

## Instructions

1. Use sections 1 and 2 to define the catalog: the registered components, their typed properties, and the JSON specification an agent may emit.
2. Add server-side macros (section 3) where an agent would otherwise repeat component boilerplate.
3. Use section 4 to decide which actions get an inline action card with undo, and which keep an explicit approval step.
4. Check the result: no agent output path can deliver HTML, JSX or script to the client, and every component an agent may reference is in the catalog.

---

## 1. Strict Separation of Layout and Data (Security Invariant)
- **Zero Raw Executable Code**: Autonomous agents are strictly prohibited from generating raw HTML strings, JSX snippets, or executable JavaScript scripts.
- **Lightweight Declarative Schema**: Agents emit only declarative JSON specifications referencing pre-registered, client-side native components (React, SwiftUI, Flutter).
- **Injection Defense**: Client applications bind live database records to pre-vetted catalog components. Unsanitized LLM output can never execute malicious scripts or alter DOM structure beyond declared component schemas.

---

## 2. The A2UI Catalog Specification
Every A2UI interface must be composed from a versioned, strictly typed component catalog adhering to the following schema:

```json
{
  "version": "v1.0",
  "surfaceId": "unique-surface-guid",
  "catalogId": "enterprise_design_system_v2",
  "components": [
    {
      "id": "action-card-root",
      "component": "ActionCard",
      "properties": {
        "title": "Approve Vendor Invoice #4092",
        "badge": { "label": "Requires Review", "variant": "warning" },
        "fields": [
          { "label": "Vendor", "value": "Acme Industrial Logistics" },
          { "label": "Amount", "value": "$14,820.00", "numericAlign": "right" }
        ],
        "actions": [
          {
            "id": "approve-btn",
            "type": "button",
            "variant": "primary",
            "label": "Approve Transfer",
            "actionPayload": { "endpoint": "/api/v1/invoices/4092/approve", "method": "POST" }
          },
          {
            "id": "reject-btn",
            "type": "button",
            "variant": "destructive",
            "label": "Reject",
            "actionPayload": { "endpoint": "/api/v1/invoices/4092/reject", "method": "POST" }
          }
        ]
      }
    }
  ]
}
```

---

## 3. Server-Side Macro Optimization (Token Reduction)
- **Avoid Verbose Repetition**: Do not require frontier models to generate repetitive component boilerplate (CSS classes, padding tokens, container wrappers).
- **Macro Expansion Engine**: Agents emit compact functional intents (e.g., `{"macro": "ReviewInvoice", "invoiceId": 4092}`); a lightweight server-side pre-processor expands this macro into the full A2UI JSON tree before transmission.
- **Inference Efficiency**: Cuts LLM token generation overhead (the author estimates by up to 75%; not measured here) and keeps the output on the design system tokens the macros expand to.

---

## 4. System 1 Autocomplete for Actions
- **Action-Oriented Anticipation**: Rather than waiting for conversational back-and-forth, monitor live user inputs, keystrokes, and workspace state to proactively render progressive action cards.
- **Micro-Decision Cards**: When intent confidence exceeds threshold (e.g., matching a candidate profile, scheduling a meeting, triggering a deployment), render a pre-populated action card directly inline with keyboard-accessible approval toggles.
- **Instant Reversibility**: When an action can be undone, pair its card with an immediate undo buffer instead of an intrusive modal confirmation. An action that cannot be undone, such as moving money or starting a deployment, keeps an explicit approval step that names the action and its consequence. The `enterprise-agent-architecture` skill, when installed, sets the approval rules for such high-risk actions.

---

## Examples

Request: "Our support agent replies with long markdown. Design the A2UI surface for refund requests."

Expected result: a catalog entry for a `RefundCard` component with typed properties (order, amount, reason, actions). An example JSON specification references it by name, with a `catalogId` and a version. A macro such as `{"macro": "ReviewRefund", "orderId": 1182}` is expanded on the server. Issuing the refund cannot be undone, so its card keeps an explicit approval step that names the amount. Adding an internal note can be undone, so it gets an undo buffer instead. The agent emits no HTML or script.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| An agent response contains HTML, JSX or script | The output path accepts free text | Accept only JSON that validates against the catalog schema, and reject the rest on the server |
| The agent references a component that does not render | The component is not in the catalog, or the catalog version differs | Add it to the catalog with typed properties, or correct `catalogId` and the version |
| Agent output is long and repeats boilerplate | No macro covers the pattern | Add a server-side macro and have the agent emit the compact intent |
| An action that cannot be reversed ran before anyone approved it | It was given an undo buffer where an approval step was needed | Keep the explicit approval step for every action that cannot be undone |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
