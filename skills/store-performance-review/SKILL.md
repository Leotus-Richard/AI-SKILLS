---
name: store-performance-review
description: "Review the performance of an online store across orders, refunds, fulfillment costs, marketing spend, and inventory. Use for a weekly ecommerce operating review, explaining a revenue or margin change, or reconciling acquisition metrics across store and ad reports."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Store Performance Review

## Prerequisites

Store order and refund data for a stated period. Use cost, marketing and inventory exports when available. Identify the business time zone, currency, and treatment of shipping, taxes, returns and order cancellations.

## Instructions

1. Lock the comparison windows and use the same scope and cutoff. Anchor sales to store records and use stable order or transaction identifiers to eliminate duplicates. If gross sales are before discounts and returns, subtract each once. Show whether refunds were counted by refund date or original order date and keep tax separate from revenue.
2. Reconcile store net sales to the order and refund totals. For contribution margin, add customer shipping collected if excluded from net sales, then subtract applicable product, fulfillment, processing and acquisition costs once. Label estimated and missing components. Show the formula and the revenue denominator of any margin percentage.
3. Use the store's first-order definition for new customers. Compute blended CAC from included acquisition spend and identified new store customers when the coverage and denominator are known. Report channel-attributed conversions and revenue with their attribution windows. Channel totals can overlap, so use the store counts and revenue as the basis for blended metrics.
4. Explain the movement with supported comparisons such as orders, order value, refund rates, costs, customer mix, traffic and conversion. For products with stock and comparable recent sales velocity, give estimated days of cover. Mark zero or inadequate velocity as insufficient for that estimate.
5. Return a reconciled metric table for current and comparison periods and a short set of findings with amount, source, and next decision. When essential inputs are absent, deliver the metrics that can be supported and state which missing field would resolve each gap.

## Examples

An order export has $10,000 in gross sales, $800 in discounts, and $1,200 in returns. Net sales are $8,000 before separately reported shipping and taxes. With $500 shipping collected and $5,000 in applicable costs, contribution is $3,500 on $8,500 of net revenue. The brief reports the return timing and denominator.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Order totals disagree with the ad reports | Attribution windows or definitions differ | Reconcile to store orders and report ad-platform values with their own scope |
| CAC looks implausibly high | Returning orders or denominator gaps distorted the count | Rebuild the first-order cohort or mark CAC unavailable |
| Margin changes when a refund feed is added | Refunds were already netted in the sales field | Check source definitions and deduct each refund once |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
