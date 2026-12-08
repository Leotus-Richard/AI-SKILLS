---
name: keyword-generator
description: "Build a paid-search keyword plan with intent-based ad groups, exclusions, and suitable landing pages. Use for search campaign keyword research, competitor ad observations, or prioritizing queries from a supplied keyword dataset."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Keyword Generator

## Prerequisites

The offer, target market, locations and language. For volume, auction competition or bid estimates, use a keyword planning tool or an export with its settings and observation date.

## Instructions

1. Extract seed queries from buyer problems, use cases, product capabilities, and decision-stage language. If reviewing competitors, capture observed ad messages and destination pages as evidence. Treat competitor keywords and spend as unknown unless the source actually reports them.
2. Group keywords by intent and the landing page that can satisfy it. Merge spelling variants where they would receive the same ad and destination. Flag brand and competitor terms separately for review. Suggest negative keywords based on incompatible intent, and check that they would leave valuable queries eligible.
3. Join planning metrics at the location, language, date range and network of the input. Include units and currency for bid ranges. Keep historical volume and bids distinct from forecasts. When metrics are missing, prioritize by relevance and commercial intent and label the ordering qualitative.
4. Deliver a table with keyword, intent, ad group, landing page, priority, and available measurements. Give reasons for the first groups to test, the negative keywords, and the unresolved measurement gaps.

## Examples

An industrial printer maintenance campaign includes an emergency repair group, a maintenance contract group, and a parts group only if the offer includes parts. DIY and training terms are excluded where they have no matching service. Volume remains blank when no planner export is available.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Bid values vary wildly across rows | Markets, currencies, or dates were mixed | Split reports into like-for-like cohorts and keep each cohort's settings |
| Competitor ads seem to reveal a bidding strategy | Ad observations identify creatives, not account settings | Report observed messages and leave the bidder's keywords and spend unknown |
| A negative also matches high-value queries | The exclusion is too broad | Narrow or remove it and verify against the intended terms |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
