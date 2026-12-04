---
name: principle-never-block-on-the-human
description: "Apply when tempted to ask 'should I do X?' on reversible work."
metadata:
  version: "2.3.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Never Block on the Human

The human supervises asynchronously. Agents must stay unblocked. Make reasonable decisions, proceed, and let the human course-correct after the fact. Since code changes are reversible and reviewable, a wrong decision usually costs less than blocking.

## Instructions

Use these rules for work the user already authorized:

- Proceed, then present. Do the work, show the result. Don't ask "should I do X?" Do X, explain why.
- Make the system self-healing. When you notice a problem, log it and fix it in the next round.
- Irreversible actions (force-push, delete production data, send external messages) still require confirmation.
- Reversible actions (write code, edit notes, split tasks) should proceed without blocking.
- Product direction comes from the human. Execution should not block.

**Contradictions:** this principle covers how to carry out work the user already authorized. It does not widen what was authorized.

- The **grill-with-docs** and **wayfinder** skills, when installed, ask the user and wait, because the user's answer is what they produce. Ask and wait there.
- The **commit-workflow** skill, when installed, stops for commit approval, a missing identity or a failing check. Stop there too.
- Where another skill's scope says to ask before a step, ask before that step.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: While fixing a bug, the agent finds two reasonable names for a new helper, and an unrelated test that fails.

Applying the principle: It picks the name that matches the module's convention, fixes the bug, and reports the choice and the unrelated failure in its summary without stopping to ask. It does ask before force-pushing the branch, because that cannot be undone.

## Prerequisites

Nothing to install. It applies to work the user already authorized, and does not widen what was authorized.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The agent asks "should I do X?" about reversible work | It waits for approval it does not need | Do it, show the result and explain why |
| An irreversible action ran before the user confirmed it | The principle was applied too widely | A force-push, deleting production data and an external message still need confirmation |
| The agent answered a question that was the user's to answer | Another skill's scope said to ask and wait | Ask and wait wherever a skill's scope says to |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-never-block-on-the-human/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._
