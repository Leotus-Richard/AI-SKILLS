---
name: email-templates
description: "Templates for high-stakes work emails: delivering bad news early, proactive status pings, making an ask, escalations, and meeting follow-ups. Use when drafting, structuring, or rewriting a work email or message to a manager, stakeholder, or partner team. Drafts in the user's voice via the voice-profile skill."
metadata:
  version: "2.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Email Templates

This skill requires the `voice-profile` skill, which is installed with it.
The templates here are skeletons. The voice comes from the profile.

Rules for every email:

- Subject line states the point, not the topic: "Recommend 2-day delay on X
  release" beats "X release update".
- Lead with the ask or the TL;DR. The first two lines must carry the message
  for someone reading on a phone.
- One screen. Detail goes in a linked doc.
- Draft in the user's style with the `voice-profile` skill: read the profile
  before drafting and match the register to the recipient.

## 1. Bad news, early

Bad news early is just news; late, it's terrible. Send when confident, not
when the deadline is already gone.

```
Subject: <Problem> — recommendation: <your rec in 3 words>

<Problem>: what's wrong and how I found it.
Impact if unaddressed: <specific>.
Options:
  1. <option> — <cost/benefit>
  2. <option> — <cost/benefit>
Recommendation: option <n>, because <one sentence>.
Unless you object by <date/time>, I'll proceed.
```

## 2. Proactive status ping

Before they ask. Every time they have to ask, you lost.

```
Subject: <Project>: on track for <date> / at risk — <reason>

Done since last update: <1–3 bullets>
Next: <what lands when>
<If at risk> Risk: <what>. Mitigation: <plan>. Need: <ask or "nothing yet">.
```

## 3. The ask

Spend banked trust deliberately; make yes easy.

```
Subject: Request: <the thing> by <date>

Context (1–2 lines): <why this matters to *their* goals>
Ask: <specific, singular, with deadline>
To make it easy: <what you've already prepared / the 15-min version>
If now's wrong, <fallback: who else / later date>?
```

## 4. Escalation (blameless)

Escalate the blocked goal, not the person. CC the minimum.

```
Subject: Blocked on <goal> — need <decision/resource> by <date>

Goal: <what we're trying to deliver and why it matters>
Blocked on: <the specific dependency — facts, no blame>
Tried: <what you've already attempted>
Need: <the decision or action> by <date>, else <consequence>.
```

## 5. Meeting follow-up

Send within the hour while memory is shared; the writer of the recap owns
the record.

```
Subject: Recap + actions: <meeting> <date>

Decisions:
- <decision> (decided by <who>)
Actions:
- <owner>: <action> — by <date>
Open items:
- <item> — owner <who>, revisit <when>
Corrections welcome by <date>, then this stands as the record.
```

## Instructions for an agent

1. Pick the template by intent. When two fit, say which you chose and why.
2. Fill it from real data: the conversation, files the user supplies, and a
   tracker or mailbox only when the user points you to one and a tool for it
   is available. Leave a named placeholder such as `<date>` for anything you
   do not have, and list the placeholders after the draft. Never invent a
   date, a number, a decision or who made it.
3. Apply the `voice-profile` skill. When no profile exists and the user does
   not want to build one now, draft in plain, neutral prose and say that no
   profile was applied.
4. Show the draft. Do not send it, even when asked to and a tool for it is
   available. Sending is the user's action.

## Examples

Request: "The data migration will slip a week because the vendor's export
is late. Draft the email to my director."

Expected result: the "Bad news, early" template. A subject line that states
the slip and the recommendation. A body that gives the problem and how it
was found, the specific impact, two options with their cost, one
recommendation with its reason, and a date by which the director should
object. The draft uses the user's voice profile, or says none was applied.
Facts the user did not give, such as the new date, are placeholders listed
after the draft. The email is shown and not sent.

## Check before finishing

- The subject states the point and the first two lines carry the message.
- The draft fits one screen.
- Every fact comes from the user or a source they pointed to; what is
  missing is a listed placeholder.
- An escalation names the blocked goal and the dependency, and blames no
  person.
- The reply says which voice profile was applied, or that none was.
- Nothing was sent.

## Using this with other skills

- **`voice-profile`** is required and is installed with this skill. It holds
  how to find, build and apply the user's style.

This skill names no other skill.

## Prerequisites

- The `voice-profile` skill, which is installed with this one.
- The facts the email carries: what happened, the ask, the dates and the names.
- A mailbox or tracker tool only when the user points to one. Drafting needs none.

## Limitations

- The templates are for work email and messages. They are not legal, HR or
  customer-contract wording.
- A template cannot tell whether the recommendation in it is right. That
  judgment is the user's.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The draft has placeholders such as `<date>` | The fact was not in the material supplied | Ask the user for it. A placeholder is never filled with a guess |
| The draft does not sound like the user | There is no voice profile, or it is thin | Say that no profile was applied, or build one with `voice-profile` from real samples |
| The draft runs past one screen | Detail that belongs in a doc is in the email | Move the detail to a linked doc and keep the ask and the TL;DR |
| Two templates fit | The message delivers bad news and also asks for a decision | Choose by the main intent, and say which template was used and why |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
