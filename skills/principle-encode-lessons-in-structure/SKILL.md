---
name: principle-encode-lessons-in-structure
description: "Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text."
metadata:
  version: "2.3.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Encode Lessons in Structure

Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text.

## Instructions

1. Notice the repeat: the same instruction written a second time, or the same correction given again.
2. Pick the structure that enforces it: a lint rule, a metadata flag, a runtime check or a script. Add it where the mistake is made.
3. Remove the written instruction that the structure replaces, and keep only the part that still needs judgment.

If the lesson needs judgment and cannot be encoded, make the instruction more prominent and add an example of the failure mode.

**Corollary:** If the fix is structural, only use the structural fix. The instruction is the symptom.

## Examples

Situation: For the third time, a review comment says "do not call the database from a view".

Applying the principle: An import rule is added to the linter that fails when a view module imports the database client. The sentence in the contributor guide that asked for the same thing is removed. The next violation fails in CI before a reviewer sees it.

## Prerequisites

Nothing to install. It needs a repeated instruction or correction, and somewhere to add a lint rule, a flag, a runtime check or a script.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The rule exists as a lint and as a written instruction | The instruction was not removed | Remove the text that the structure replaces |
| The lesson cannot be encoded | It needs judgment | Make the instruction more prominent and add an example of the failure |
| The same mistake returns | The check runs somewhere the mistake is not made | Add the check where the mistake is made |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-encode-lessons-in-structure/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
