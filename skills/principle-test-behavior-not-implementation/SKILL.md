---
name: principle-test-behavior-not-implementation
description: "Apply when you write, change, or keep a test. Call the code as its users do and assert the exact result they see. Rewrite or delete a test that would pass if every imported function returned undefined."
metadata:
  version: "2.3.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Test Behavior, Not Implementation

A test calls the code as its users do and asserts the exact result they see. Rewrite or delete any test that would still pass if every imported function returned `undefined` or a wrong value.

## Instructions

These shapes fail that check:

- Loose or no assertion: `toBeDefined`, `toBeTruthy`, `not.toThrow`, `toBeGreaterThan(0)`.
- Call or absence only: `toHaveBeenCalled`, `not.toHaveBeenCalled`, `toBeUndefined`, `toEqual([])`.
- Expected value computed by the code under test: `expect(f(a)).toBe(f(a))`.
- Restated constant, config default, table row, or prompt string.
- Assertions on data the test built, with no call to the subject.

Fix: call the subject in the test body with one concrete input and assert the literal output or effect. For a mock, assert the payload it received. For an absence, also assert the presence on another input. For a constant, test the mechanism that reads it with one input instead of restating the value.

Keep relation checks across table rows (a key in two tables, a parent that exists) and `*.test-d.ts` type checks.

## Examples

Situation: A test for `formatPrice` asserts `expect(formatPrice(1999)).toBeDefined()`.

Applying the principle: That test would pass if the function returned any value at all. It is rewritten to call the function with one concrete input and assert the literal output: `expect(formatPrice(1999)).toBe('$19.99')`.

## Prerequisites

Nothing to install. It needs the project's test runner and the code under test.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| A test passes when the function returns `undefined` | The assertion is loose | Call the subject with one concrete input and assert the literal output |
| A test only checks that a mock was called | It asserts the call, not the payload | Assert the payload the mock received |
| The expected value comes from the code under test | The test restates the implementation | Write the expected value as a literal |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-test-behavior-not-implementation/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
