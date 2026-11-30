---
name: govern-brandos-creative-mcp
description: "Use when governing visual assets via Flora BrandOS MCP vaults, enforcing asset-pulling over hallucinated regeneration, batching concurrent renders, and auditing outputs against guidelines."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D7-product-design-gtm"
  drive_folder: "07_Product_Design_BrandOS_GTM"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "WORKHORSE"
  triggers: "/brandos-mcp,/flora-creative"
  refusal_codes: "hallucinated_brand_asset_regeneration,unapproved_video_render_spend,missing_brand_qa"
---

# Govern BRANDOS Creative MCP

## Activation & Scope
Use when governing visual assets via Flora BrandOS MCP vaults, enforcing asset-pulling over hallucinated regeneration, batching concurrent renders, and auditing outputs against guidelines.

## Leading Words & Cognitive Stance
> Pull canonical brand assets from BrandOS rather than regenerating them; gate expensive video clips behind keyframe approval; organize canvas fields explicitly.

## Standardised Operating Procedure
1. Connect agent clients to FLORA hosted MCP (https://agents.flora.ai/mcp, OAuth 2.1 + PKCE) and bind the workspace's canonical BrandOS vault (logos, fonts, hex codes, imagery, verbal voice & tone).
2. Instruct agents to pull approved BrandOS imagery, vector logos, and typography rules directly rather than regenerating flat guessed assets; specify explicit canvas field names so generated nodes stay tidy.
3. Batch independent image concepts concurrently while gating script-to-video generation behind human keyframe approval (video clips cost 30-90x keyframes).
4. Run automated Brand Guideline PDF QA flagging off-brand typography, oversized headlines, or garbled labels before handing editable layouts to Figma, Google Drive, or paused ad campaigns.
5. Generate a handoff deck on the canvas summarizing creative iterations and context for colleagues and their agents.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never regenerate locked brand logos or canonical hero imagery when BrandOS vault assets exist.
- Account for Flora API limits (workflow execution only, poll-only status, 1 active API key/account); never let prompt exceptions mutate the canonical BrandOS vault.

## Verification & Evaluation Checks
- 100% of exported brand layouts pass typography, hex-code, and logo-integrity QA against BrandOS.

## Reference Links
- [FLORA MCP Server Directory](https://mcp.so/servers/flora)
- [FLORA AI API Overview](https://www.basedlabs.ai/articles/flora-ai-api)
- [APIs.io FLORA Provider Profile](https://apis.io/providers/flora-fauna/)
