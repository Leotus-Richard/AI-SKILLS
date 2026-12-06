---
name: design-docs
description: "Templates for architecture design reviews (design docs, RFCs, tech specs) and product design reviews (PDRs, product specs). Use when writing, structuring, or reviewing a design document, architecture proposal, RFC, tech spec, or product spec, or when preparing for a design review meeting. Not for the short architecture decision record written after a decision is made."
metadata:
  version: "2.3.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Design Docs

A design review document is a proposal that people read before a decision.
This skill has two templates for it: one for architecture and one for
product. It is not the short architecture decision record that is written
after the decision, which some teams also abbreviate ADR.

Shared rules for both templates:

- **Problem before solution.** The problem statement gets written, agreed on,
  and only then does design start. A review that argues about the solution
  usually has an underspecified problem.
- **Non-goals are mandatory.** What you are deliberately not solving prevents
  scope arguments in the review.
- **Alternatives are mandatory.** One option means the decision was made
  before the doc; reviewers can only rubber-stamp it. Show 2–3 with honest
  tradeoffs and why they lost.
- **Absorb complexity.** The design's interface should be simple even when
  the internals aren't; the doc should make the complexity you're absorbing
  visible.
- Keep a **decision log** at the bottom: reviewers, date, what was decided,
  what was explicitly deferred. Docs without one get re-litigated.

## Architecture Design Review template

```markdown
# <Title>
Status: draft / in review / approved | Author: | Reviewers: | Date:

## Problem & context
What hurts today, for whom, with evidence. Link the data.

## Goals / Non-goals
Goals: measurable. Non-goals: what this design deliberately does not address.

## Constraints & assumptions
Time, compatibility, compliance, budget, team skills. Assumptions you are
betting on — mark the risky ones.

## Proposed design
Diagram first, then prose. Cover: components and responsibilities, data flow,
APIs/contracts, data model, failure modes and how each is handled.

## Alternatives considered
| Option | Pros | Cons | Why not |
|---|---|---|---|

## Cross-cutting concerns
- Security & privacy: authn/z, data classification, threat surface
- Scale & performance: expected load, limits, cost at scale
- Operations: monitoring, alerting, on-call impact, rollback story

## Rollout & migration
Phases, feature flags, backfill, kill switch, what "done" looks like.

## Open questions
Numbered, each with an owner.

## Decision log
| Date | Decision | Decided by | Notes |
|---|---|---|---|
```

## Product Design Review template

```markdown
# <Feature / Product name>
Status: | Author: | Reviewers: | Date:

## Problem & evidence
Who feels the pain, right now, with proof (tickets, data, quotes).
Apply the two tests: someone who matters feels it now; something real breaks
if we do nothing. If it fails either test, stop here.

## Target user & job to be done
Who exactly, and what they're trying to accomplish. Reference personas
(see the personas skill) rather than describing users ad hoc.

## Proposed experience
Flows, mocks or wireframes, key states (empty, error, success).
What the user sees — not how it's built.

## Success metrics & guardrails
Metric we expect to move + target. Guardrails we must not regress.
How and when we'll measure.

## Scope
MVP: the smallest version that tests the hypothesis.
Later: what's deliberately deferred. Non-goals: what's out.

## Dependencies & risks
Teams, systems, legal/compliance, and the riskiest assumption.

## Open questions
Numbered, each with an owner.

## Decision log
| Date | Decision | Decided by | Notes |
|---|---|---|---|
```

For an EARS product specification or a handoff from confirmed decisions to acceptance tests, use the [requirement forms and paired product/technical example](references/ears.md).

## Instructions for an agent

**Drafting.** Start with the problem and evidence sections. Fill them from
what the user and the project supply: tickets, data, quotes, existing docs.
Ask the user for evidence you cannot find, and write a missing item as a
numbered open question with an owner. Never invent evidence, a metric, a
reviewer or a decision. Leave the decision log empty until a real review has
decided something. Show the draft; saving it into the project is done where
the user asks.

**Reviewing someone else's doc.** Check the shared rules above in order
before commenting on the design itself: problem clarity, non-goals,
alternatives, decision log. Report each gap with the section it is in and
what would close it. A review is a report. Do not rewrite the doc unless the
user asks.

**Before a real review.** Offer a pre-review pass through reviewer personas
when the `personas` skill is installed.

## Examples

Request: "Draft a design doc for moving our session store from the database
to a cache. Latency data is in `docs/latency.md`."

Expected result: the architecture template, filled. Problem and context cite
the figures in the named file. Goals are measurable and non-goals are
listed. Constraints and assumptions mark the risky ones. Alternatives
considered has two or three options with honest tradeoffs and why each lost,
not one. Cross-cutting concerns, rollout and a kill switch are covered.
Facts the material does not give are numbered open questions with an owner.
The decision log is empty. Nothing in the doc is presented as measured or
decided that the user's material does not show.

## Check before finishing

- The problem section has evidence with a source, or an open question in its
  place.
- Non-goals and at least two alternatives are present.
- Every open question is numbered and has an owner.
- The decision log records only decisions that were actually made.
- In a review, findings follow the order of the shared rules, and the doc
  was not edited unless the user asked.

## Using this with other skills

This skill requires no other skill. It names four optional companions. Use
one only when it is installed.

- **`dealing-with-ambiguity`** turns a vague request into a problem
  statement with measurable success. Use it when the problem section cannot
  be written yet.
- **`personas`** holds user personas for the product template's target-user
  section and reviewer personas for a pre-review pass.
- **`grill-with-docs`** interviews the user about an open decision and
  writes the short architecture decision record once it is made. A design
  review doc proposes; that record states what was decided.
- **`adversarial-review`** reviews the design itself for correctness and
  maintainability against its own rubric. This skill's review checks that
  the document is complete enough to be reviewed.

## Prerequisites

- For a draft: the problem and its evidence, such as tickets, data, quotes or existing docs.
- For a review: the document to review.
- Nothing to install. A place to save the draft is needed only when the user asks for it to be saved.

## Limitations

- The templates structure a document. They do not make the design right.
- A doc drafted from thin material is mostly open questions. Say so instead
  of filling it out.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The problem section cannot be written | The request is still vague | Write the gaps as numbered open questions with owners. Use `dealing-with-ambiguity` when it is installed |
| Only one option is on the table | The decision was made before the doc | Ask which alternatives were considered and why they lost. Do not invent them |
| The draft is mostly open questions | The source material is thin | Say so, and list the evidence that would close each question |
| Reviewers reopen settled points | The decision log is empty | Record each real decision with its reviewers and date, and what was deferred |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
