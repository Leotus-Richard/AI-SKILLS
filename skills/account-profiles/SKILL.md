---
name: account-profiles
description: "Prepare a sourced briefing on one company before an account review, discovery call, sales meeting, or partnership discussion. Resolve which organization the user means, summarize its business and recent changes, and add internal relationship context when the user supplies it or permits access."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Account Profiles

## Prerequisites

A company name, domain, or other identifier and the decision or meeting the brief should support. Use supplied records or public research. Internal records are optional and scoped to the account and the user's access.

## Instructions

1. Resolve the organization before combining sources. Use domain, geography, parent or subsidiary and, when applicable, a registry identifier. When multiple candidates still fit, show the candidates and request the distinguishing detail before drawing conclusions.
2. Capture the current business, relevant products and buyers, and recent changes that affect the meeting. For decisive facts, keep the source, publication date, and effective date when different. Use first-party disclosures for the organization's stated position and identify outside corroboration when available.
3. When private notes or records are available, add the last meaningful interaction, unresolved commitment, and recorded relationship status. Apply the optional `workplace-evidence` skill if installed when sources disagree. Omit private facts from externally shareable briefs by default. Make the scope and date of any internal search clear.
4. Deliver a brief with the company identity, facts with sources, why the facts matter for this meeting, and open questions. Label an opportunity or likely need as a hypothesis. Include only professionally relevant contacts supported by a source.

## Examples

For a discovery call with the UK company named Atlas, a matching UK domain identifies the organization. A first-party launch announcement supports the new product line. A supplied meeting note supports the existing relationship, and the reason for the reorganization remains an open question.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Multiple companies share a name | The name is an ambiguous identifier | Check domains and jurisdictions, then get a distinguishing detail if needed |
| Only public information is available | No internal records were supplied or accessible | Deliver the public brief and mark relationship history as unavailable |
| Sources give different headcounts | Dates or entity boundaries differ | Show both dates and scopes, or leave the current count unverified |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
