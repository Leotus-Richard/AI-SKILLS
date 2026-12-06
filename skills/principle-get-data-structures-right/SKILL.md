---
name: principle-get-data-structures-right
description: "Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. Get the data structures right so downstream code becomes obvious."
metadata:
  version: "3.1.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Get Data Structures Right (Foundational Thinking)

**Structural decisions** protect option value. **Code-level decisions** protect simplicity.

## Instructions

**Data structures first.** Get the data shape right before writing logic. Define core types early, trace every access pattern, and choose structures that match the dominant paths.

At code level, DRY the structure, not every line. Types and data models should converge. Three similar statements still beat a premature abstraction. Prefer explicit over clever. Test behavior and edge cases, not line counts.

**Concurrency corollary.** Before sharing state between actors, ask "what happens if another actor modifies this concurrently?" If not "nothing", isolate.

**Scaffold first.** If something helps every later phase, do it first. Ask "does every subsequent phase benefit from this existing?" CI, linting, test infrastructure, and shared types are scaffold. Sequence for option value: setup before features, tests before fixes. Keep commits small and single-purpose.

Each increment should land a coherent abstraction or deepen one that exists. Do not spread a new capability across callers as special-case coordination.

Subtraction comes before scaffolding. Remove dead code first, then lay foundations.

## Examples

Situation: A notifications feature is about to start with the code that sends email.

Applying the principle:

- The `Notification` type and its states are defined first.
- Every read path (inbox list, unread count, daily digest) is traced against that type, which shows that a per-user index is needed.
- The shared type and the test fixture land before any channel is written, because every later step uses them.

## Prerequisites

Nothing to install. It needs the core types and the access patterns of the data before the logic is written.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The logic keeps being rewritten | The data shape was chosen late | Define the core types and trace each access pattern first |
| An abstraction serves three similar statements | It was extracted too early | Inline it. Converge the types and data models, not every line |
| Every phase rebuilds the same setup | The scaffold was left for later | Do first what every later phase benefits from: CI, linting, test infrastructure and shared types |

_Source: [pstack](https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-foundational-thinking) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
