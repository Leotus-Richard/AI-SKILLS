---
name: principle-outcome-oriented-execution
description: "Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smooth intermediate states with throwaway compatibility code."
metadata:
  version: "2.1.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Outcome-Oriented Execution

Optimize for the intended, verifiable end state rather than preserving smooth intermediate states.

**Why:** Keeping every intermediate step fully stable often creates temporary compatibility code that becomes long-lived debt. Converge on the target architecture and prove correctness at explicit verification boundaries.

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

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-outcome-oriented-execution/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._
