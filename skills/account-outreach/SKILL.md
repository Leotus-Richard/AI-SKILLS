---
name: account-outreach
description: "Draft a personalized prospecting sequence for a named account or buyer. Use for cold outbound, a sales follow-up sequence, or coordinated email, social, and call drafts grounded in account evidence."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Account Outreach

## Prerequisites

An offer, target account or buyer, and a desired next step. Use a supplied account brief or public research. The deliverable is a draft.

## Instructions

1. Identify the buyer's role and one verifiable account fact relevant to the offer. Record why it matters and phrase any buyer priority you infer as a possibility. The `account-profiles` skill is optional for building the brief when installed.
2. Choose a small next step that fits the relationship. Give each touch a distinct purpose, such as showing relevance, adding proof, resolving one objection, or closing the loop. Carry the same accurate account facts through each channel.
3. Draft only the requested channels. Use a short subject for email, speakable language for calls, and context that fits the social surface. If a `voice-profile` is supplied or available through the optional skill, apply it to the draft. Otherwise use the requested tone or plain prose.
4. Deliver drafts with channel, order, and any requested cadence. List the evidence behind personalization and identify placeholders the user must fill. Include a variant only when it tests a meaningfully different angle.

## Examples

A prospect announced a second distribution center. The first note asks how the team handles stock visibility across sites. A follow-up adds a supplied case study with its actual measurement context. The script treats the prospect's operational pain as a question.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The same opening fits any prospect | The personalization is unrelated to the offer | Replace the opening with an account fact that changes the proposed conversation |
| A claim sounds stronger than the evidence | A hypothesis became a fact | Use conditional language or remove the claim |
| An account list has little evidence per recipient | The source is a segment definition | Draft a reusable segment message and mark account-level placeholders |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
