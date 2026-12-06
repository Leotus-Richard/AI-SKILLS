---
name: principle-exhaust-the-design-space
description: "Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. Build 2-3 competing prototypes and compare side by side before committing."
metadata:
  version: "2.4.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Exhaust the Design Space

Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. Build 2-3 competing prototypes and compare side by side before committing.

It also applies to product design decisions where user experience depends on feel, not logic.

## Instructions

1. Name the decision and what would make one option better than another.
2. Build two or three prototypes that differ in approach, not in detail. Keep each one small enough to throw away.
3. Put them side by side, compare them on the criteria from step 1, and commit to one. Say why the others lost.

Some skills in this library cap design candidates at two unless the user sets another limit. Where such a cap applies, build two and ask before building a third.

## Examples

Situation: The app needs a way to reorder items in a long list, and nothing like it exists in the codebase.

Applying the principle: Two throwaway prototypes are built on the same sample data: drag handles, and a "move to" menu. They are tried side by side on a phone and on a laptop. The menu wins because dragging across more than one screen was slow, and that reason is recorded with the choice.

## Prerequisites

Nothing to install. It needs a decision with no precedent in the codebase, and room to build two or three throwaway prototypes.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The prototypes differ only in detail | They share one approach | Rebuild them so each takes a different approach |
| No option wins | The criteria were not named first | Name what would make one option better, then compare |
| A third prototype is wanted where a skill caps candidates at two | The cap applies | Build two and ask before building a third |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-exhaust-the-design-space/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
