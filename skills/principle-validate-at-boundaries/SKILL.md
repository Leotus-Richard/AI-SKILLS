---
name: principle-validate-at-boundaries
description: "Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions."
metadata:
  version: "3.1.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Validate at Boundaries (Boundary Discipline)

Place validation, type narrowing, and error handling at system boundaries. Trust internal code unconditionally. Business logic lives in pure functions. The shell is thin and mechanical.

**Why:** Scattered validation is noisy, redundant, and gives a false sense of safety. Keep logic out of framework wiring so it can be tested without the framework.

## Instructions

**The pattern:**
- **At boundaries** (CLI args, config files, external APIs, network protocols): validate, return errors, handle defensively.
- **Inside the system:** typed data, error propagation, no re-validation. Trust the types.
- **Across the boundary.** Expose domain concepts, not the boundary's private representation. Keep general-purpose mechanism inside and special-purpose policy at the edge.

**Applications:**

Validation and error handling:
- Validate config at parse time (the boundary), not inside business logic
- Parse raw data into domain types at the boundary
- Do not re-export transport, storage, framework, or wire types through the public surface
- No redundant nil checks deep in call chains if the boundary already validated

Code organization:
- Business logic in pure functions with no framework dependencies
- Parse functions: pure transforms from raw bytes to typed state
- Prompt construction: structured state in, string out
- Scoring and assessment: pure transforms from state to results

**The tests:**
- "Is this data crossing a system boundary right now?" If not, validation is redundant.
- "Can this be a pure function that the shell just calls?" If yes, extract it.

**Contradictions:** the **negative-space-programming** skill, when installed, asserts internal invariants at the point the code relies on them. That is not the validation this principle keeps at the boundary. Do not repeat boundary validation inside the system. Do keep an assertion that stops on a broken internal assumption.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: A CLI reads a YAML config and passes it through four functions, each of which checks again that `timeout` is a positive number.

Applying the principle: The config is parsed once at load into a typed `Config` whose `timeout` is already validated, and a bad file is rejected there with a message that names the field. The four inner checks are deleted. The scheduling logic becomes a pure function that takes a `Config` and is tested without the CLI.

## Prerequisites

Nothing to install. It needs to be known where data enters the system: CLI arguments, config files, external APIs and network protocols.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| One value is validated in several layers | The boundary's validation is not trusted | Validate once at the boundary, parse into a typed value, and remove the inner checks |
| Business logic cannot be tested without the framework | The logic lives in framework wiring | Extract it into a pure function that the shell calls |
| A wire or storage type shows up in the public surface | The boundary's own representation was re-exported | Expose domain concepts, and keep transport, storage and framework types inside |

_Source: [pstack](https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-boundary-discipline) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
