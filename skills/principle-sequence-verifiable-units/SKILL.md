---
name: principle-sequence-verifiable-units
description: "Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small units that each end in a verifiable state, check each before the next, and order delivery so the sequence proves itself to a reviewer."
metadata:
  version: "2.4.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Sequence work into verifiable units

Order work as a sequence of small units, each ending in a state you can check, and don't advance until the current one is green.

**Why:** A break caught at the unit that caused it is cheap to localize. A break caught after a batch is buried, and you have already built further on a broken base. Sequencing those same units into a delivery a reviewer can replay turns "trust me" into "watch it go red, then green."

## Instructions

**Execution.** In a sweep, migration, or any run of similar edits, verify each change before starting the next. Each unit is a before/after bracket: known-good state, one change, run the check, then proceed. Rebase onto clean trunk first so every check measures against the real baseline. When a lever does the edits, the per-unit check is nearly free. Run it anyway.

**Delivery.** Stack commits and PRs in the order that proves the work. The canonical shape is the failing test first, then the fix on top. Other story orders are a subtraction before the reshape, a baseline capture before the treatment, the scaffold before the feature. Each commit lands on its own and the sequence reads as an argument.

The sequencing complement to the **principle-prove-it-works** skill, which keeps each check real, and the **principle-build-the-tool** skill, which makes the per-unit check cheap.

**Contradictions:**
- The **principle-converge-on-the-target** skill, when installed, accepts planned breakage inside a declared migration phase. Inside such a phase, the unit is the phase: verify at its boundary. Everywhere else, keep each small unit green.
- The **commit-workflow** skill, when installed, never commits a red slice, so do not commit the failing test on its own. Watch it fail, then commit the test and the fix together and name the observed failure in the message. Without that skill, the failing-test-first order above stands.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: Forty modules need the same API rename.

Applying the principle: The branch is rebased onto a clean trunk and the test suite is confirmed green. Each module is changed and its tests are run before the next one starts, so the first failure points at one module. The work is delivered as a stack whose order a reviewer can replay.

## Prerequisites

Nothing to install. It needs a check that can run after each unit, and a known-good state to start from.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| A break is found after a batch | Several changes were made before checking | Verify each change before starting the next |
| A check fails for a reason unrelated to the change | The base was not clean | Rebase onto clean trunk first, so each check measures one change |
| A unit is too large to check | It holds more than one change | Split it until each unit ends in a state that can be checked |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-sequence-verifiable-units/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
