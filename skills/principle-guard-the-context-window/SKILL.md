---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads."
metadata:
  version: "2.1.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Guard the Context Window

Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads.

**Why:** Context overflow degrades reasoning quality, creates compression artifacts, and halts progress.

**Pattern:**
- **Size phases and cap scope.** Limit files per phase, set turn budgets, account for mechanism costs.

**Contradictions:** the **principle-build-the-lever** skill, when installed, says a deterministic script beats fan-out. Check for that first: when one script can process every unit, run it and keep only its summary. Send to subagents the bulk a script cannot handle, such as reading that needs judgment. Use subagents only where the user and the host allow them. Otherwise work through the bulk in sized phases.

Skills named here are optional. Apply this principle without them when they are not installed.

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-guard-the-context-window/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._
