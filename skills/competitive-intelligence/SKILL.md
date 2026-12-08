---
name: competitive-intelligence
description: "Track meaningful changes in named competitors' products, pricing, positioning, or partnerships. Use for a competitor monitoring brief, a comparison against a dated baseline, or a requested recurring competitor watch."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Competitive Intelligence

## Prerequisites

A set of tracked companies and the signals that would affect a decision. A dated snapshot is needed to compare changes. Use public sources or supplied evidence.

## Instructions

1. Define tracked products, markets, and material signals. Use the same plan, geography, units, and billing cadence when comparing prices. Record the scope beside the baseline and give each tracked fact a source and observation date.
2. Collect material changes from first-party sources and relevant corroboration. Keep announced, in preview, available, and retired states distinct. When a page disappears or failed to load, record the observation as a coverage gap.
3. Compare the observed facts against the saved baseline. A useful change record names the company, old and new states, source, effective date if known, and practical impact. Keep an event key based on company, product and event so repeated coverage of the same announcement does not generate another alert.
4. Return the baseline or a concise change report, including a coverage note. For a requested recurring watch, use a scheduler only if the host can retain the baseline and deliver future results. Confirm the actual schedule, timezone, scope and destination from the request before creating it. Reuse an equivalent existing schedule if present, and report a schedule ID only after creation or lookup succeeds.
5. Update the baseline only after a verified comparison. Keep the previous value for unverifiable fields and report incomplete sources. When a scheduler is unavailable, deliver the baseline and a repeatable monitoring brief.

## Examples

A US annual plan rises from $29 to $35 per month billed annually. The brief identifies the exact plan, old and new snapshots, and effective date when published. It keeps a monthly plan and a reposted announcement out of the change count.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Every price appears to change | Billing periods or currencies differ | Align scope before comparing and label any unmatched entries |
| A product page returns an error | The source is unreachable or moved | Keep the prior value and flag the coverage gap |
| A scheduled report repeats an announcement | Reporting lost its prior baseline or event key | Restore the last verified snapshot and deduplicate the event |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
