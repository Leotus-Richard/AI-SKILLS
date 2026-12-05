---
name: principle-get-data-structures-right
description: "Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. Get the data structures right so downstream code becomes obvious."
metadata:
  version: "3.0.0"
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
