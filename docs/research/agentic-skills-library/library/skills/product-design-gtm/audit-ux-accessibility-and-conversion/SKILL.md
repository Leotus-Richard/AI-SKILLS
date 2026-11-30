---
name: audit-ux-accessibility-and-conversion
description: "Use when auditing landing pages for above-the-fold conversion clarity, WCAG AA/AAA contrast with WebAIM WAVE, footer goal alignment, form ergonomics, Core Web Vitals LCP, and mobile UX."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D7-product-design-gtm"
  drive_folder: "07_Product_Design_BrandOS_GTM"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "WORKHORSE"
  triggers: "/ux-audit,/wcag-conversion"
  refusal_codes: "wcag_aa_contrast_failure,conflicting_cta_goal_leak"
---

# Audit UX Accessibility And Conversion

## Activation & Scope
Use when auditing landing pages for above-the-fold conversion clarity, WCAG AA/AAA contrast with WebAIM WAVE, footer goal alignment, form ergonomics, Core Web Vitals LCP, and mobile UX.

## Leading Words & Cognitive Stance
> Pass the Caveman Test above the fold; clear P0 launch/trust blockers first; enforce WCAG AA 4.5:1 (AAA 7:1 body) contrast and single-goal CTAs.

## Standardised Operating Procedure
1. Audit P0 Conversion & Trust Blockers: check primary form/wizard CTA placement (directly beneath final input, not stranded in sidebars), remove placeholder/draft notices, and confirm founder name, photo, credentials, and results-focused proof on /about.
2. Audit P1 Above-the-Fold Story (Caveman Test): ensure a visitor grasps in 2 seconds what you offer, how it improves their life, and what to click next—eliminating generic AI tropes ('we've got you covered').
3. Audit P1 Contrast, Typography & Goal Alignment: verify all muted text, labels, and links in tokens.css clear WCAG AA 4.5:1 (targeting AAA 7:1 for body prose); pair crisp sans-serif body text with monospace chrome; remove conflicting footer links (e.g., job-seeking links on consulting sites).
4. Audit P2 Form Ergonomics, Nav & Brand DNA: fix checkbox grid alignment (align-items: start + gap), style native selects, anchor primary CTA far right in top nav, and add 1-2 intentional visual schematics reflecting business DNA.
5. Verify Core Web Vitals LCP by URL template grouping and inspect mobile responsiveness alongside WebAIM WAVE.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Flag any text/background contrast ratio under WCAG AA 4.5:1 as wcag_aa_contrast_failure.
- Flag conflicting buyer journeys (e.g., full-time job links in consulting footers) as conflicting_cta_goal_leak.

## Verification & Evaluation Checks
- Prioritized action plan classifies every finding into P0 Critical, P1 High, or P2 Medium with exact target files/pages.

## Reference Links
- Agentic SDLC Notebook (private notebook, link removed)
