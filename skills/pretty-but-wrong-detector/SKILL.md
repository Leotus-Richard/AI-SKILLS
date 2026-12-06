---
name: pretty-but-wrong-detector
description: "Use before sending a deck, report or spreadsheet to check its numbers and factual claims against source data and rank consequential discrepancies."
metadata:
  version: "1.1.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Pretty-but-wrong detector

## Purpose

Give the author an exception list before distribution. Treat visual polish and confident wording as irrelevant to the strength of a claim.

## Prerequisites

The artifact or selected pages, intended audience and source data. State exactly which pages, cells and exhibits were available.

## Instructions

1. Inventory every number and material factual assertion in scope, including chart titles, labels, captions, footnotes and summaries. Assign a slide, page, table or cell locator. Preserve the original assertion for comparison.
2. Apply the **Build the claim ledger** procedure in `evidence-grounded-investigation` to trace each assertion to its primary source. Use only that procedure for a pre-send check.
3. Recalculate numerical claims using the cited numerator, denominator, filters, time window, units and rounding. Distinguish percent from percentage points and a change in the underlying population from a change in the reported measure. If data is missing, mark the claim unverified.
4. Return a coverage count and an exception list ordered by decision impact. Each entry gives the location, published claim, supported value or uncertainty, source, and proposed correction or owner question. Preserve the submitted artifact. An exception-free review still reports what was checked and what was unavailable.

## Examples

A slide says conversion “rose 20 percentage points.” The source shows 10% last month and 12% this month with matching definitions. Flag the unit error and propose **2 percentage points** or **20% relative growth**.

## Troubleshooting

| Symptom | Response |
| --- | --- |
| A chart appears to disagree with a table | Compare definitions, filters, units and reporting dates before declaring an error. |
| The deck cites a dashboard you cannot open | Mark the affected claims unsupported by accessible evidence. |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
