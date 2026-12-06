---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads."
metadata:
  version: "2.4.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Guard the Context Window

Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads.

**Why:** Context overflow degrades reasoning quality, creates compression artifacts, and halts progress.

## Instructions

**Pattern:**
- **Size phases and cap scope.** Limit files per phase, set turn budgets, account for mechanism costs.

**Contradictions:** the **principle-build-the-tool** skill, when installed, says a deterministic script beats fan-out. Check for that first: when one script can process every unit, run it and keep only its summary. Send to subagents the bulk a script cannot handle, such as reading that needs judgment. Use subagents only where the user and the host allow them. Otherwise work through the bulk in sized phases.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: A task needs facts from forty log files of about 5,000 lines each.

Applying the principle: The files are not read into the main thread. A script extracts the matching lines and a count per file, and only its summary is kept. The three files that need judgment are read in separate phases, or by subagents where the user and the host allow them, and each returns a short summary.

## Prerequisites

Nothing to install. Subagents are used only where the user and the host allow them. Without them, keep summaries and drop the raw payloads.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Raw output fills the main thread | A large payload was read in full | Keep the summary and a pointer to the payload |
| Subagents hand-apply what a script could do | Fan-out was chosen first | Run one script over every unit and keep its summary |
| A phase runs out of room | It was not sized | Limit the files per phase and set a turn budget |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-guard-the-context-window/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
