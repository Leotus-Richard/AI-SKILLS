---
name: principle-exhaust-the-design-space
description: "Apply when facing a novel UI interaction or architectural decision with no precedent in the codebase. Build 2-3 competing prototypes and compare side by side before committing."
metadata:
  version: "2.2.0"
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

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-exhaust-the-design-space/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._
