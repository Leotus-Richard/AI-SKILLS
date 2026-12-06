---
name: principle-migrate-callers-then-delete-legacy-apis
description: "Apply when introducing a new internal API while old callers still exist. Migrate callers and delete the old API in the same wave instead of preserving compatibility layers."
metadata:
  version: "2.3.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Migrate Callers Then Delete Legacy APIs

When we decide a new API is the right design, migrate callers and remove the old API in the same refactor wave instead of preserving compatibility layers.

## Instructions

**Rule:**
- Do not keep legacy API paths only because internal callers still exist
- Inventory callers, migrate them, and delete the old API immediately
- Treat temporary adapters as exceptional and time-boxed, not default architecture
- Update tests to assert the new contract, and delete tests that only protect pre-refactor implementation details

**When this applies:**
- No external users depend on backward compatibility
- The project can absorb coordinated breaking changes
- The new API is part of a simplification or refactor initiative

Keeping both old and new APIs creates dual-path complexity, slows cleanup, and makes the codebase feel append-only.

## Examples

Situation: In an internal service, `fetchUser(id)` is replaced by `users.get(id)`, and eleven callers still use the old function.

Applying the principle: The eleven callers are listed and migrated in the same change. The old function is deleted, and so are the tests that only checked its internals. No wrapper that forwards the old name to the new one is left behind.

## Prerequisites

Nothing to install. It needs an inventory of the old API's callers, and confirmation that no external user depends on it.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Old and new APIs both stay | Internal callers were not migrated | Migrate every caller and delete the old API in the same wave |
| A temporary adapter became permanent | It had no end date | Time-box it and remove it when the last caller moves |
| External users break | The rule was applied where compatibility is owed | Apply it only when no external user depends on the old API |
| Tests still assert the old contract | They protect pre-refactor details | Update them to the new contract and delete the ones that only protect old details |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
