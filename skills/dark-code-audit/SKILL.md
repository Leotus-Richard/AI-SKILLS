---
name: dark-code-audit
description: "Use before a refactor or risk review to rank poorly understood code by blast radius and obscurity, with evidence for ownership, coverage and unknowns."
metadata:
  version: "1.1.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Dark code audit

## Purpose

Find where a change could have a wide effect while the team has little reliable information about the code. Deliver a read-only risk inventory.

## Prerequisites

A repository, revision and scope. Use available ownership records, tests, runbooks and history. Distinguish information unavailable to the reviewer from a confirmed organizational gap.

## Instructions

1. Inventory candidate paths. Check callers, scheduled entry points, data written, consumer contracts, relevant tests, ownership records and recent changes. Complex or rarely edited code is a lead. Look for independent evidence before classifying it.
2. Assess **blast radius** from affected consumers, shared state, recovery cost and critical flows. Assess **obscurity** from evidence such as missing behavioral tests, unresolved ownership or conflicting documentation. Record both judgments and their confidence. Prioritize paths with high impact and high obscurity. Keep potentially high-impact unknowns visible for further tracing.
3. Return a ranked list with path and revision, affected flow, evidence for both axes, known facts, unknowns, and the cheapest next action (confirm an owner, document an invariant, add a characterization test or investigate a refactor). The optional `how-it-works` skill can explain a particular subsystem identified by the audit.
4. Stop at findings. Missing ownership metadata does not prove nobody understands the code. Avoid refactoring or deleting a path merely because its consumers were hard to locate.

## Examples

An undocumented settlement adapter called by three billing jobs has no tests for replay. A well-tested formatter has a higher line count. Prioritize the adapter and propose a replay characterization test, citing the jobs and test search scope.

## Troubleshooting

| Symptom | Response |
| --- | --- |
| No callers appear in a text search | Inspect registration, configuration, reflection and scheduled jobs. Mark dynamic reachability unknown when necessary. |
| An owner file names a team | Distinguish declared ownership from observed maintenance and confirmed operational knowledge. |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
