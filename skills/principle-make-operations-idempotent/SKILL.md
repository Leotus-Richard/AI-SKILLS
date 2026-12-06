---
name: principle-make-operations-idempotent
description: "Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Converge to the same end state regardless of partial prior runs."
metadata:
  version: "2.3.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Make Operations Idempotent

Design operations so they converge to the correct state regardless of how many times they run or where they start from. Every state-mutating operation should answer: "What happens if this runs twice? What happens if the previous run crashed halfway?"

**Why:** Commands, lifecycle operations, and processing loops run where crashes, restarts, and retries are normal. If partial state changes the next run's outcome, every restart becomes a debugging session.

## Instructions

**The pattern:**
- Convergent startup: scan for existing state, clean stale artifacts, adopt live sessions
- Content-based cleanup: compare by content equivalence, not creation order
- Self-healing locks: use PID-based stale lock detection
- Idempotent scheduling: failed work respawns cleanly, fresh input regenerated after each cycle

**The test:**
1. What happens if this runs twice in a row?
2. What happens if the previous run crashed at every possible point?
3. Does re-execution converge to the same end state?

If any answer is "it depends on what state was left behind," the operation needs a reconciliation step.

## Examples

Situation: A deploy script creates a release directory, copies files and switches a symlink. After it crashed half-way, the next run failed because the directory already existed.

Applying the principle: The script is changed to converge: it cleans or reuses a partial release directory, copies by content, and switches the symlink atomically as the last step. In a test it is run twice in a row and killed at each step, and every rerun ends in the same state.

## Prerequisites

Nothing to install. It needs to be known what state each operation leaves behind, and what happens when it runs twice or stops half-way.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The second run fails or repeats work | The operation assumes a clean start | Scan for existing state first and converge on it |
| A stale lock blocks every later run | The lock cannot tell that its owner is gone | Record the owner's process ID and detect a stale lock |
| The outcome depends on what a crash left behind | There is no reconciliation step | Add one that cleans stale artifacts and adopts what is live |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-make-operations-idempotent/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
