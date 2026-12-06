---
name: personas
description: "Create and apply personas for design reviews. Two kinds: user or customer personas that ground a product design review's target-user and evidence sections, and reviewer personas (security, operator, cost, exec) used to pre-review a design doc before real reviewers see it. Use when asked to create personas, define target users, identify stakeholders for a design, or run a doc past a simulated review panel."
metadata:
  version: "1.2.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Personas

Two kinds, two jobs:

- **User personas** are who the product serves. They feed a product design
  review's "Target user & job to be done" and "Problem & evidence" sections.
- **Reviewer personas** are who will tear the doc apart. They let an agent
  pre-review an architecture or product design doc adversarially, so the
  real review meeting spends its time on genuine tradeoffs instead of
  catchable gaps.

## Where personas live

Check the project first: `docs/personas/*.md` in the repository the doc
belongs to (personas are usually product-specific). Reusable defaults live
in a per-user folder outside any shared repository: a path the user gives,
or the per-user data folder the host provides for agents. Defaults made by
the Chief of Staff plugin are in `chief-of-staff/personas/` in the Claude
Code user directory.
Project beats default when both exist.

When neither exists, say so. When the environment keeps no files between
sessions, return a new persona in the reply for the user to save.

## User personas

**Evidence rule:** every claim cites a source: a ticket, support thread,
interview note, analytics query, or chat message. No invented demographics;
"Sarah, 34, enjoys yoga" is decoration, not a persona. If there is no
evidence for a claim, write it as an open question, not a fact.

Template (one file per persona):

```markdown
# <Role-based name, e.g. "The Platform On-Call Engineer">
Updated: <date> | Evidence base: <links/sources>

## Context
Where they work, what tools they live in, what a normal day looks like.

## Jobs to be done
What they're trying to accomplish (verbs, not features).

## Pain points
Each with evidence: <pain> — [source]

## Constraints
Environment, permissions, skill level, time pressure, compliance.

## Success looks like
How *they* would describe a win, in their words if you have them.

## Anti-scope
Who this persona is NOT (prevents scope creep by lookalike users).
```

Creating one: mine the evidence first (work items, support tickets, chat
threads, interview notes: the ones the user supplies or points you to),
draft from what the evidence supports, then have someone who talks to these
users regularly correct it.

## Reviewer personas

Each is a lens with standing questions. Defaults follow. Extend them per
organization with the real reviewers' known hot buttons:

| Persona | Cares about | Always asks |
|---|---|---|
| **The Security Reviewer** | authn/z, data classification, blast radius | "Who can call this? What leaks if it's compromised?" |
| **The Operator** | on-call burden, observability, rollback | "How do I know it's broken at 3am, and how do I turn it off?" |
| **The Cost Skeptic** | unit economics at scale | "What does this cost at 10x load? What's the bill if we're wrong?" |
| **The Maintainer** | the person who inherits this in 2 years | "How many concepts must a new hire learn to change this safely?" |
| **The Exec** | why now, why us, opportunity cost | "What breaks if we do nothing? What are we NOT doing to do this?" |
| **The Customer Advocate** | the user persona's actual pain | "Which persona asked for this, and where's the evidence?" |

## Instructions for an agent

- **Writing a product design review**: load the relevant user personas; if
  none exist, creating them (with evidence) is the first deliverable, before
  the review doc.
- **Pre-reviewing a design doc**: run the doc through each reviewer persona
  in turn. Use one subagent per persona for independent passes only when the
  host supports it and the user allows it; otherwise say the passes were run
  one after another by the same reviewer. Report findings grouped by
  persona, each as: question the persona would ask → what the doc currently
  says (or omits) → suggested fix. Findings the doc already answers are
  dropped, not reported.
- A pre-review is a report. Do not edit the doc unless the user asks.
- Never let a persona invent evidence; a persona is a lens on real data,
  not a fiction generator. A reviewer persona's finding quotes or points to
  the part of the doc it is about.

## Examples

Request: "Run `docs/rfc-session-cache.md` past the review panel before I
send it out."

Expected result: findings grouped under the reviewer personas that have
something to say. Each finding gives the question that persona would ask,
what the doc says or omits with the section named, and a suggested fix. For
instance, the Operator asks how a broken cache is noticed and turned off,
the doc has no rollback section, and the fix is to add a kill switch and an
alert to the rollout section. Personas whose questions the doc already
answers are left out. The reply says whether the passes were independent.
The doc is not changed.

## Check before finishing

- Every claim in a user persona cites a source, or is written as an open
  question.
- A user persona has an anti-scope section and an "Updated" date.
- Each pre-review finding names the persona, the question, the place in the
  doc and a fix.
- No finding repeats something the doc already answers.
- Nothing was presented as evidence that the user's material does not
  contain.

## Using this with other skills

This skill requires no other skill. It names two optional companions. Use
one only when it is installed.

- **`design-docs`** has the architecture and product design review
  templates these personas feed and pre-review.
- **`adversarial-review`** reviews a design or diff for correctness and
  maintainability against its own rubric. Reviewer personas check the doc
  from each stakeholder's concerns. For a full pre-review, run both and keep
  their findings separate.

## Prerequisites

- For user personas: evidence, such as tickets, support threads, interview notes or analytics.
- For a pre-review: the design doc to review.
- Nothing to install. A place to save a persona is needed only when the user wants it kept.

## Limitations

- A reviewer persona is a set of standing questions. It does not stand in
  for the real reviewer or know their current priorities unless the user
  supplies them.
- A user persona is only as good as its evidence. With thin evidence it is
  mostly open questions.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| A user persona is mostly open questions | The evidence is thin | Leave them as questions and say what evidence would answer each |
| No persona file is found | Neither the project nor the per-user folder has one | Say so. Creating one, with evidence, is the first deliverable |
| Pre-review findings repeat what the doc already answers | The standing questions were listed without reading the doc | Drop the findings the doc answers, and point each remaining one at the part of the doc it is about |
| The passes were not independent | The host has no subagents, or the user did not allow them | Say the passes ran one after another by the same reviewer |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
