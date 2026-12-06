---
name: principle-converge-on-the-target
description: "Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smooth intermediate states with throwaway compatibility code."
metadata:
  version: "3.1.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Converge on the Target (Outcome-Oriented Execution)

Optimize for the intended, verifiable end state rather than preserving smooth intermediate states.

**Why:** Keeping every intermediate step fully stable often creates temporary compatibility code that becomes long-lived debt. Converge on the target architecture and prove correctness at explicit verification boundaries.

## Instructions

**Core rule:**
- Prioritize end-state integrity over transitional stability
- Intermediate breakage is acceptable when it is planned, scoped, and reversible

**Guardrails:**
- Use this for planned rewrites and migrations with explicit phase boundaries
- Declare where temporary breakage is acceptable
- Keep high-signal checks for actively touched areas while migrating
- Require full static and runtime verification at plan completion

**Contradictions:**
- The **principle-sequence-verifiable-units** skill, when installed, says not to advance until the current unit is green. That is the default. This principle applies only inside a migration phase that was declared with its verification boundary. Outside one, keep each unit green.
- The **commit-workflow** skill, when installed, never commits a red slice. Planned breakage stays in the working tree. Commit at the phase's verification boundary, when the checks pass.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: A storage layer is being migrated from one ORM to another in three declared phases. After phase one the admin pages will not compile.

Applying the principle: The plan states that the admin pages are broken during phases one and two and are verified at the end of phase three. No adapter is written to keep them compiling in between. Tests for the modules being touched keep running in each phase, and the full static and runtime checks run at the end.

## Prerequisites

Nothing to install. It needs a planned rewrite or migration with declared phase boundaries, and a check for each boundary.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Something breaks outside the declared area | The breakage was not scoped | Declare where temporary breakage is acceptable, and keep checks on the areas being touched |
| Temporary compatibility code stays for good | Every intermediate step was kept fully stable | Converge on the target and verify at the phase boundary |
| The migration ends with failing checks | Full verification was left out at completion | Run full static and runtime verification when the plan completes |

_Source: [pstack](https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-outcome-oriented-execution) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
