---
name: market-map
description: "Map a market landscape by identifying companies, grouping them by how they serve buyers, and producing a sourced comparison table. Use for an industry scan, vendor landscape, ecosystem overview, or a market segmentation brief."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Market Map

## Prerequisites

A market or buyer problem, an intended use, and any geography or stage constraints. Use public sources or a supplied company list.

## Instructions

1. Define the inclusion rule in one sentence using buyer, use case, geography, and scope of the product. Give each segment a rule that another reader can apply. Start with the requested decision, such as vendor selection or investment scanning.
2. Collect companies across distinct discovery sources. Resolve each to its canonical domain and identify parent, product, or regional aliases so they contribute one row at the chosen unit of analysis. Keep a company in one primary segment and use tags for secondary activities.
3. Build one comparison table with company, domain, primary segment, buyer and use case, concrete differentiation, and dated source links or supplied record IDs. Label any inclusion criterion the records cannot establish, such as buyer or geography. Add stage, funding, or traction only when relevant. Use the currency and status in the source and distinguish a reported round from total funding.
4. Inspect thin segments and unsupported conclusions. Search targeted sources for gaps within the requested source scope. Return the table in the requested format with the inclusion rule, as-of date, meaningful coverage gaps, and implications supported by the rows.

## Examples

A map of backup software for regulated SMBs groups vendors by the system they protect. A renamed product appears once under its current domain, a consultancy without a backup product falls outside the inclusion rule, and two sparsely sourced segments are flagged.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| One vendor appears in several segments | It sells several products | Identify its primary fit for the market and keep secondary tags |
| Several rows repeat the same launch | Syndicated coverage amplified one source | Trace claims to the original announcement and count each company once |
| Funding or traction is unavailable | The company has limited disclosure | Mark the field undisclosed and keep the sourced product and buyer facts |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
