---
name: principle-laziness-protocol
description: "Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem."
metadata:
  version: "2.1.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Laziness Protocol

Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem.

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate.

**Contradictions:**
- The **principle-redesign-from-first-principles** skill, when installed, says not to bolt a new requirement onto an existing design. Follow it when the requirement changes what the design assumes. Make the smallest change when the design's assumptions still hold.
- The **principle-experience-first** skill, when installed, chooses user delight over implementation convenience. Where the user's experience needs more than the smallest diff, do that work, and keep everything else small.

Skills named here are optional. Apply this principle without them when they are not installed.

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-laziness-protocol/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._
