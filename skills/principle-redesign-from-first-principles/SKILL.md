---
name: principle-redesign-from-first-principles
description: "Apply when integrating a new requirement into an existing design."
metadata:
  version: "2.4.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Redesign From First Principles

When integrating a change, don't bolt it onto the existing design. Redesign as if the requirement had been a foundational assumption from the start.

## Instructions

Use these steps when the requirement changes what the design assumes:

- Read all affected files and understand the current design
- Ask: "if we were writing this from scratch with this new requirement, what would we build?"
- Propagate the change through every reference: types, docs, examples, rationale sections
- Think about the whole redesign, then deliver it incrementally

This is the method for preserving option value when integrating changes into an existing design.

**Contradictions:** the **principle-make-the-smallest-change** skill, when installed, asks for the smallest change that solves the problem. That is the default for a refactor and for a requirement the current design already fits. Redesign only when the new requirement changes what the design assumes, and then deliver the redesign in small steps.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: A single-tenant app must now serve several tenants. The quick path is a `tenantId` parameter added to a few queries.

Applying the principle: All the data access code is read first. Asking what the app would look like if tenants had existed from the start leads to a tenant-scoped repository that every query goes through. Types, docs and examples are updated to match, and the redesign is delivered in small steps.

## Prerequisites

Nothing to install. It needs a requirement that changes what the current design assumes, and every file the design touches.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The change is bolted on | The existing design was kept as it was | Ask what would be built from scratch with this requirement |
| Docs and examples describe the old design | The change was not propagated | Update every reference: types, docs, examples and rationale |
| A small requirement set off a rewrite | The design's assumptions still held | Make the smallest change, as the Contradictions note says |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-redesign-from-first-principles/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
