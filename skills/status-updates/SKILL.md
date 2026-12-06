---
name: status-updates
description: "Templates and rules for weekly, monthly, and quarterly status updates. Use when writing or generating a status report, weekly update, monthly review, quarterly business review (QBR), or sprint or progress summary. Fills them from the project's real work items and drafts in the user's voice via the voice-profile skill."
metadata:
  version: "2.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Status Updates

This skill requires the `voice-profile` skill, which is installed with it.

The altitude rule: each level up reports less activity and more outcome.
Weekly = what happened. Monthly = what changed. Quarterly = what it meant.
A quarterly update that lists tasks, or a weekly that philosophizes, has the
altitude wrong.

Sourcing: take done, in-flight and blocked items for the period from where
the work is tracked: the tracker, the repository history, or what the user
pastes. Use a tracker or chat tool only when the environment has one and the
user's request covers it. Drafting: match the user's style with the
`voice-profile` skill. Offer wins worth keeping for the user's brag
document, when they keep one.

Universal rules:

- Numbers over adjectives ("cut p99 from 800ms to 210ms", not "much faster").
- Every blocker ships with a mitigation and an ask. Never a bare problem.
- Write for skip-level readability: no unexplained acronyms or internal codenames.
- The reader should never need to ask a follow-up to know where things stand.

## Weekly template

Keep it to one screen. If your manager has to ask for a status, you lost.

```markdown
**[Project/Team] Weekly Update — <Mon date>–<Fri date>**

**TL;DR:** <one sentence: the headline of the week>

**Done**
- <outcome, linked to item/PR> 

**In flight**
- <item> — expected <date>

**Blockers & risks**
- <what> — impact: <what it threatens>. Mitigation: <plan>. Ask: <who/what would unblock>

**Next week**
- <top 3 only>

**Asks**
- <decision or help needed, with deadline> (or "None")
```

## Monthly template

Outcomes against goals, not a concatenation of weeklies.

```markdown
**[Project/Team] Monthly Update — <Month>**

**Headline:** <the one thing leadership should remember>

**Goals check**
| Goal | Status | Evidence |
|---|---|---|
| <goal> | on track / at risk / off track / done | <metric or artifact> |

**Outcomes & metrics** — what actually changed for customers/systems this month
**Wins to amplify** — with who did them (visibility for the team)
**Risks & watch items** — trend, not incident
**Next month priorities** — 3 max, with the why
**Asks**
```

## Quarterly template

A narrative with a scorecard: the story of the quarter, written so it could
be read a year later and still make sense.

```markdown
**[Project/Team] Quarterly Review — <Q# YYYY>**

**Narrative** (3–5 sentences): what we set out to do, what happened, what it means

**Scorecard**
| Goal / OKR | Result | Grade |
|---|---|---|

**Impact** — business/customer metrics moved, with before → after
**Learnings** — what we'd do differently; failures included, with what they taught (scars are content, not shame)
**Next quarter bets** — each with rationale and the two right-problem tests: who feels the pain now, what breaks if we do nothing
**Resource asks** — people, budget, decisions
```

## Instructions for an agent

1. Determine the cadence and the period. When the request does not say, infer
   it from the wording and state what you chose.
2. Gather the period's items from the sources above. Read only. Do not
   change a ticket, a board or a message while writing an update.
3. Draft in the template for that cadence, at its altitude.
4. Flag gaps you could not fill ("no metric found for goal X: what should I
   cite?") rather than padding with vagueness. Never invent an item, a
   metric, a date or a grade.
5. Apply the `voice-profile` skill. When no profile exists and the user does
   not want to build one now, draft in plain, neutral prose and say that no
   profile was applied.
6. Show the draft. Sending it by email or in chat is the user's action, even
   when they ask you to and a tool for it is available. Post it to a wiki
   page only when they explicitly ask you to and a tool for it is available.

## Examples

Request: "Write my weekly update. The work is in this repository's issues."

Expected result: the weekly template for the current week, with the period
stated. Done items come from issues closed in the period, each linked. In
flight items carry an expected date where the tracker has one, and a flagged
gap where it does not. Each blocker has its impact, a mitigation and an ask.
Next week has at most three items. The draft uses the user's voice profile,
or says none was applied. A list of what could not be filled follows the
draft. Nothing is posted.

## Check before finishing

- The altitude matches the cadence: activity weekly, change monthly, meaning
  quarterly.
- Every item, number and date traces to a source the user gave or pointed
  to. Gaps are flagged, not filled.
- Every blocker has a mitigation and an ask.
- The reply says which sources were read and which voice profile was
  applied, or that none was.
- Nothing was posted, sent or changed in a tracker.

## Using this with other skills

- **`voice-profile`** is required and is installed with this skill. It holds
  how to find, build and apply the user's style.

This skill names no other skill.

## Prerequisites

- The `voice-profile` skill, which is installed with this one.
- The period's work items: a tracker, the repository history or what the user pastes.
- A tracker or chat tool only when the environment has one and the request covers it.

## Limitations

- An update is only as complete as the tracker. Work that was never recorded
  will be missing: ask the user what the record leaves out.
- The skill reports status. It does not judge whether the goals were the
  right ones.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The update misses work the user did | It was never recorded in the tracker | Ask the user what the record leaves out |
| A goal has no metric | None was found in the sources | Flag the gap and ask what to cite. Do not invent a number |
| A weekly update philosophizes, or a quarterly one lists tasks | The altitude does not match the cadence | Rewrite at the cadence's altitude: activity, change or meaning |
| A blocker stands alone | It has no mitigation or ask | Add both, or ask the user for them |
| The draft does not sound like the user | There is no voice profile | Say that no profile was applied, or build one with `voice-profile` |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
