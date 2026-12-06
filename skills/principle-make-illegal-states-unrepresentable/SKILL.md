---
name: principle-make-illegal-states-unrepresentable
description: "Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. Make illegal states unrepresentable, brand semantic primitives, parse external data at boundaries, refuse to lie to the compiler, exhaust variants, derive from authoritative schemas."
metadata:
  version: "3.1.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Make Illegal States Unrepresentable (Type System Discipline)

Make the compiler reject impossible states, mismatched primitives, and unhandled variants. Prefer defining errors and special cases out of existence over proliferating handlers. For TypeScript syntax, use a TypeScript-specific skill if one is installed. This library does not include one.

## Instructions

- **Make illegal states unrepresentable.** Model variants as sum types (discriminated unions, enums with payloads, sealed classes), not as a bag of optional fields where contradictory combinations compile. `{ completed: boolean; completedAt?: Date }` admits `completed: true` with no date. Derive the boolean from `completedAt`, or model `{ kind: 'open' } | { kind: 'done'; at: Date }`. If you can write a comment explaining when a combination of fields is valid, split it into a sum type.
- **Types are constructions, not restrictions.** Build the type up from the values you want instead of carving them out of a looser type with checks. A non-empty list is a head plus a rest. A valid time range is a start plus a duration. Choose the shape that cannot build the illegal value and expose the interface callers need on top.
- **Brand semantic primitives.** `UserId` and `OrderId` are strings underneath but should not be interchangeable. Give each its own type, such as a branded intersection in TypeScript or a newtype elsewhere. Validate once at creation, trust the type downstream. If two arguments share a primitive type but mean different things, brand them.
- **External data is untyped until parsed.** RPC payloads, JSON, IPC messages, CLI args, config files, environment variables, database rows. Have a parse function at every boundary that turns unstructured input into the typed model. The **principle-validate-at-boundaries** skill says where to put validation.
- **Don't lie to the type system.** Casts, unsafe coercions, and assertion functions that bypass the compiler are latent runtime crashes. If the compiler can't prove a fact, prove it (validate, narrow, refine the model) or accept that the cast is a hazard. Trace each `any`, `as`, or `assertNotNull` to the boundary and validate there.
- **Exhaustive matching is the compiler's job.** A match on a sum type must fail compilation when a new variant is added without handling, so the compiler tells the next agent where to add a case. Use your language's idiom: a `never`-typed binding in TypeScript, an unannotated `match` in Rust, `-Wincomplete-patterns` in Haskell, sealed-class match exhaustiveness in Kotlin.
- **Derive types from authoritative schemas.** When a protocol buffer, OpenAPI spec, GraphQL schema, database migration, design-token file, or another file owns a shape, derive from it instead of hand-rolling a parallel type. See the **principle-encode-lessons-in-structure** skill.
- **Strengthen a type only where partiality appears.** A runtime assertion, null check, or "this should never happen" throw marks the place a type is too weak. Push that check up into the type. Then stop. The type system's job is to track the cases each use site must handle, not to describe the data as precisely as possible. Prefer total functions. `sum` of an empty list is 0, so it takes the plain list. `head` of an empty list has no answer, so it demands the non-empty one. If nothing would otherwise panic, keep the plain type.

**Contradictions:** the **negative-space-programming** skill, when installed, adds fail-fast assertions for internal invariants. Fix the type first where the language can express the condition. Keep an assertion only for what the type system cannot express, or for a type you cannot change. Such an assertion is a check that runs, not a cast, so it does not lie to the compiler.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: A function `transfer(from: string, to: string, amount: number)` was called once with the two account IDs swapped.

Applying the principle: `AccountId` becomes a branded type that only a parser at the boundary can create, and the function takes `{ from: AccountId; to: AccountId; amount: Cents }`. A raw string no longer compiles as an account, and the named fields remove the positional mix-up.

## Prerequisites

Nothing to install. It needs a language with a static type system, and its compiler or type checker.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Contradictory field combinations compile | The variants are a bag of optional fields | Model them as a sum type |
| Two IDs are swapped and nothing complains | Both are plain strings | Give each its own branded type or newtype |
| A cast hides a runtime crash | The compiler could not prove the fact | Validate, narrow or refine the model |
| A new variant goes unhandled | The match is not exhaustive | Use the language's exhaustive-match idiom, so compilation fails |

_Source: [pstack](https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-type-system-discipline) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
