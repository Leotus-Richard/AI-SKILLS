---
name: architect-purpose-directed-design-system
description: "Use when creating purpose-directed UI pattern libraries, color and typography audits, CSS custom-property theming, semantic HTML/ARIA blueprints, and pattern governance workflows."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D7-product-design-gtm"
  drive_folder: "07_Product_Design_BrandOS_GTM"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "HEAVY"
  triggers: "/design-system,/pattern-audit"
  refusal_codes: "mixed_granularity_inventory,non_semantic_markup"
---

# Architect Purpose Directed Design System

## Activation & Scope
Use when creating purpose-directed UI pattern libraries, color and typography audits, CSS custom-property theming, semantic HTML/ARIA blueprints, and pattern governance workflows.

## Leading Words & Cognitive Stance
> Organize patterns by user purpose, not alphabetically; start content-first with an MVP doc before custom portals; target ~90% module reuse.

## Standardised Operating Procedure
1. Run the 3-Step Purpose-Directed Inventory: identify core user behaviors -> group supporting UI elements by purpose at uniform granularity -> refine via Specificity Scale and content-structure sketches.
2. Audit color palettes and interactive states by purpose (Type, Example, Hex, Feel) and implement theming through :root CSS custom properties.
3. Bootstrap with a collaborative MVP pattern library (Google Doc / Notion) organized by purpose (FutureLearn) or card-sorted team mental models (Shopify Polaris / IBM Carbon / BEM).
4. Enforce a 3-step new-component proposal gate (proposal template -> duplicate check -> design system review) targeting ~90% module reuse.
5. Specify native semantic HTML (<dl> for key-value metadata, <table> for tabular comparison) and minimal, compliant ARIA attributes.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never mix high-level page modules and atomic controls in the same inventory tier (mixed_granularity_inventory).
- Do not invent custom ARIA roles when native semantic HTML elements already provide keyboard and screen-reader behavior.

## Verification & Evaluation Checks
- Component inventory shows uniform granularity and maps every token to CSS custom properties.

## Reference Links
- [Styleguides.io Directory](http://styleguides.io/)
- Agentic SDLC Notebook (private notebook, link removed)
