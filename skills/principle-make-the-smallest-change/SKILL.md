---
name: principle-make-the-smallest-change
description: "Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem."
metadata:
  version: "3.1.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Make the Smallest Change (Laziness Protocol)

Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem.

## Instructions

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate.

**Contradictions:**
- The **principle-redesign-from-first-principles** skill, when installed, says not to bolt a new requirement onto an existing design. Follow it when the requirement changes what the design assumes. Make the smallest change when the design's assumptions still hold.
- The **principle-put-user-experience-first** skill, when installed, chooses user delight over implementation convenience. Where the user's experience needs more than the smallest diff, do that work, and keep everything else small.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: Three modules each decide on their own whether a user is on the trial plan, and a new rule changes that decision.

Applying the principle: The decision moves into one function, and the three modules receive its result as a flag. The three copies are deleted. The diff removes more lines than it adds, and no new layer is introduced.

## Prerequisites

Nothing to install. It needs the diff or the design under consideration.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The smallest diff left a design that no longer fits the requirement | The requirement changed what the design assumes | Redesign, as the Contradictions note says |
| One decision is made in several places | It has no single source of truth | Put it behind one and pass the result as a simple flag |
| The user's experience got worse to keep the diff small | Smallness was applied to what the user gets | Do the work the experience needs and keep everything else small |

_Source: [pstack](https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-laziness-protocol) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
