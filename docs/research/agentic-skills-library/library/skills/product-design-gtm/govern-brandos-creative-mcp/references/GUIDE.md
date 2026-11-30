# Reference Guide: `govern-brandos-creative-mcp`

- **Domain:** `D7` (`07_Product_Design_BrandOS_GTM`)
- **Autonomy Tier:** `L3-RECOMMEND`
- **Recommended Model Tier:** `WORKHORSE`
- **Triggers:** `/brandos-mcp,/flora-creative`

## Refusal Codes Contract
- `hallucinated_brand_asset_regeneration`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `unapproved_video_render_spend`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `missing_brand_qa`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [FLORA MCP Server Directory](https://mcp.so/servers/flora)
- [FLORA AI API Overview](https://www.basedlabs.ai/articles/flora-ai-api)
- [APIs.io FLORA Provider Profile](https://apis.io/providers/flora-fauna/)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
