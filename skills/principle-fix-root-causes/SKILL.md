---
name: principle-fix-root-causes
description: "Apply when debugging. Trace each symptom to its root cause and fix it there; reproduce first, ask why until you reach it, resist nil-check guards that silence crashes."
metadata:
  version: "2.3.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Fix Root Causes

When debugging, do not fix symptoms. Trace every problem to its root cause and fix it there.

**Why:** Symptom fixes accumulate. Each workaround makes the system harder to reason about, and the real bug remains. Root-cause fixes are slower upfront but reduce total debugging time.

## Instructions

**Pattern:**
- Reproduce first
- Ask "why" until you hit the root cause
- Do not add guards (adding a nil check to silence a crash is a symptom fix)
- If a workaround needs a paragraph-long comment to justify it, the code is wrong (fix the code, not the comment)
- Check for the pattern, not just the instance (grep for the same pattern, fix all instances)
- When stuck, instrument. Don't guess (add logging, read the actual error)
- If the deciding fact took a deep dig to find, propose the cheap, always-on signal that would have shown it at first look

**Restart bugs: suspect state before code**

When something "fails after restart," suspect stale persistent state first: config files, caches, lock files, serialized state. If clearing a state file restores behavior, prioritize state validation as the fix.

## Examples

Situation: A report page crashes with a null reference when an order has no customer.

Applying the principle: The crash is reproduced with one such order. Asking why the order has no customer leads to an import job that writes orders before customers and drops the link when the customer row is missing. The import order is fixed, and the other import jobs are searched for the same pattern. No null check is added to the report page.

## Prerequisites

Nothing to install. It needs a way to reproduce the problem and to read the actual error, log or state.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The crash is gone and nobody knows why | A guard silenced the symptom | Take the guard back out, reproduce, and ask "why" until the cause is found |
| The bug returns somewhere else | Only one instance was fixed | Search for the same pattern and fix every instance |
| It fails only after a restart | Persistent state is stale | Check config files, caches, lock files and serialized state before the code |
| The investigation is stuck | The cause is being guessed | Instrument it: add logging and read the actual error |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-fix-root-causes/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
