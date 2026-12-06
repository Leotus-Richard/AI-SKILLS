---
name: principle-put-user-experience-first
description: "Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished features over more rough ones."
metadata:
  version: "3.1.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Put User Experience First (Experience First)

When implementation convenience conflicts with user delight, choose delight.

## Instructions

Use these rules when a product, UX or scope tradeoff comes up:

- Every feature, control, and option must be justified
- Ship less, ship better (polished experience with three features beats rough one with ten)
- Prototype before committing (design decisions are cheaper in throwaway HTML than production code)
- Get the details right (transitions, alignment, spacing, feedback, error states)
- Tighten the core loop (every feature should serve the central workflow or get out of the way)

The user is whoever consumes the work. For a UI that is the end user. For a library or an internal API it is the colleague who imports it. The engineer who maintains the code next is a user too. Weigh their experience the same way, and explain impact from their perspective.

Foundations should serve the experience. Foundational thinking governs the *sequence* of work. This principle governs the *target*.

**Contradictions:** the **principle-make-the-smallest-change** skill, when installed, asks for the smallest change. Apply that to how the work is built, not to what the user gets. Do the extra work a polished experience needs, and keep the rest of the diff small.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: An export feature can ship this week with CSV, PDF and spreadsheet formats but no progress indicator or error message, or with CSV alone and both.

Applying the principle: CSV ships alone, with a progress indicator, a clear message when the export is too large, and a file name the user can recognize. The other two formats wait until they can be finished to the same standard.

## Prerequisites

Nothing to install. It needs to be known who consumes the work: the end user, the colleague who imports it, or the next maintainer.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The diff balloons in the name of delight | Polish was applied to everything | Do the extra work the experience needs and keep the rest of the diff small |
| Ten rough features shipped | Scope was not cut | Ship fewer features, each one polished |
| A feature has no justification | It was added because it was easy | Remove it, or tie it to the central workflow |

_Source: [pstack](https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-experience-first) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
