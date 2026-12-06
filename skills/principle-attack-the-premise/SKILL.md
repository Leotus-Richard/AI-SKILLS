---
name: principle-attack-the-premise
description: "Apply when two or more fixes that share one premise have failed the same gate. Take a census of which actors hold the imbalance before the next fix, then question the premise instead of writing another fix that assumes it."
metadata:
  version: "2.3.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Attack the Premise

When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes.

**Why:** Each failure under a shared premise is evidence about the premise.

## Instructions

**Pattern:**
- **Write the premise down.** The premise is the one sentence that every failed fix assumed.
- **Take a census before the next fix.** Count the imbalance per actor. The census shows which actors hold the imbalance, not how large it is. Write the census as a rerunnable script per Build the Lever (the **principle-build-the-tool** skill).
- **Read the skew.** If the same few actors hold most of the imbalance on every run, something assigns them that role. Find what assigns the role. That assignment is the next "why" per Fix Root Causes (the **principle-fix-root-causes** skill).
- **Remove the asymmetry instead of compensating for it**, per the Laziness Protocol (the **principle-make-the-smallest-change** skill). Rotate the role between actors, randomize the assignment, or move the role, so that no actor holds it on every run. A return path, a shared pool, a batched hand-off, or a periodic rebalance leaves the assignment in place and adds work on every run.

**Stop:**
- Do not start the next fix before the premise is written down and the census exists.
- If the census is even across actors, the premise is not the cause. Look for the cause elsewhere and keep the census as evidence.

This principle is distinct from Redesign from First Principles (the **principle-redesign-from-first-principles** skill), which rebuilds a design around a new requirement. It questions a fact the current design assumes.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: A job queue keeps backing up on two of eight workers. A retry policy and then a larger worker pool were tried, and the same backlog alert fired after each.

Applying the principle: Both fixes assumed the load was spread evenly, so that premise is written down and a script counts queued jobs per worker on each run. The same two workers hold most of the backlog every time, because jobs are hashed by tenant and two tenants dominate. The hash key is changed so that no worker draws the heavy tenants on every run. No rebalancer is added.

## Prerequisites

Nothing to install. It needs at least two failed fixes that share a premise, and a way to count the imbalance per actor on each run.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| A third fix is started before the premise is written down | The fixes look different from each other | Stop. Write the one sentence that every failed fix assumed |
| The census is even across actors | The premise is not the cause | Look for the cause elsewhere and keep the census as evidence |
| The asymmetry is compensated for and stays | A balancing step was added on top | Rotate, randomize or move the role, so no actor holds it on every run |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-attack-the-premise/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
