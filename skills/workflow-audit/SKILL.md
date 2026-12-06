---
name: workflow-audit
description: "Use before automating an existing workflow to classify each step as automate, assist or keep human and recommend a bounded pilot."
metadata:
  version: "1.1.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Workflow audit

## Purpose

Give the process owner an annotated map of the work people actually do, including exceptions, queues and handoffs. Start with a recent completed case and one case that needed intervention.

## Prerequisites

A workflow, its intended outcome and some evidence of its current steps. Ask who makes consequential decisions and who handles mistakes when the answer affects a recommendation.

## Instructions

1. Trace the case from trigger to completion. Record each step’s actor, inputs, output, decision rule and downstream recipient. Mark accounts of the process as reported until confirmed by an artifact or participant.
2. Classify each step. **Automate** a repeatable step with stable inputs, a clear rule, a cheap check and a recovery path. Prefer an ordinary script when a rule is sufficient. **Assist** where a draft, lookup or recommendation saves effort and a named person can judge it. **Keep human** where discretion, relationship, sign-off or irreversible consequences belong to the owner.
3. Flag sensitive data, authority changes, failure impact, reversibility and exception handling. Unknown controls stay visible. If review would consume all the time saved, revisit the classification.
4. Return a table with step, owner, classification, rationale, check and escalation point. Recommend the smallest useful pilot, its owner and a measurable stop or success condition. This audit recommends changes to the process. It never grants execution authority.

Use the optional `work-shape-triage` skill when the remaining decision is whether the whole job warrants chat, an agent, a team or a simpler approach. Pass it this map.

## Examples

For expense reimbursement, deterministic checks can flag missing fields. An assistant can prepare an exception summary. The budget owner decides the exception and the authorized payment process handles disbursement.

## Troubleshooting

| Symptom | Response |
| --- | --- |
| The process diagram omits rework | Follow one rejected case until it reaches its actual end state. |
| Everyone says a step is routine, but nobody can verify it | Keep a reviewer on that decision and identify the missing check. |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
