---
name: dealing-with-ambiguity
description: "Question-driven disambiguation for vague or underspecified requests. Use when a task has no clear success criteria, constraints, or scope ('investigate X', 'improve performance', 'make it scalable', 'look into this'), or when stakeholders want conflicting outcomes. Turns ambiguity into a defined problem statement before any solution work starts."
metadata:
  version: "1.2.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Dealing with Ambiguity

When a request is ambiguous, the deliverable is not a solution. It is a
well-framed problem. Once the problem is framed, the ambiguity is gone and
solving is the easy part. **The problem is the solution.**

Do not start building, coding, or proposing fixes to a vaguely defined
request. Energy spent solving a fuzzy problem is usually wasted; energy spent
defining it compounds.

## Recognize ambiguity

Treat a request as ambiguous when any of these are missing:

- A measurable definition of success ("improve reliability": by what metric, to what level, by when?)
- Constraints (time, budget, people, tech, backwards compatibility)
- Scope boundaries (which users, which components, which conditions?)
- Agreement between stakeholders on what the words even mean

Think of the situation as a high-dimensional problem space: every unknown is
another dimension. Your job is to collapse dimensions until the space is
tractable.

## The process

### 1. Question dump

Before doing anything else, list every question you can think of about the
situation. Don't filter yet. Seed with:

- What do I actually know? What am I assuming?
- What does success look like? How would we measure it?
- Who are the stakeholders, and what does each of them want?
- What constraints apply: time, resources, compatibility, risk tolerance?
- What is the timeline? What are the risks of doing nothing?

### 2. Triage by power

Sort the questions into three buckets:

1. **Answers I already know.** Write them down; they're free dimensions collapsed.
2. **Answers I can find myself.** Codebase, docs, logs, metrics, prior art. Go find them; don't ask others what you can dig up yourself.
3. **Answers I don't know and can't find.** These go to the requester or stakeholders.

Prioritize the *powerful* questions: the ones whose answers fix a whole
dimension or eliminate entire regions of the space ("is this for scale or for
correctness?" beats "which font?"). For stubborn unknowns, recurse: question
dump on the unknown itself.

### 3. Seek answers systematically

Work bucket 2 yourself first. Then take bucket 3 to people: batched, specific,
and prioritized, not one vague question at a time. Ask everyone you talk to
who you should talk to next.

### 4. Iterate

Answers spawn new questions. That is progress, not failure. Add them and
repeat. Broad questions first, then increasingly specific ones.

### 5. Document and share the map

Return to the requester with three lists:

- **What I know** (with answers)
- **What I found out** (with sources)
- **What I still don't know** (open questions)

Then propose a concrete problem statement with measurable success criteria,
for example "reduce customer-impacting incidents by 80% within six months
while holding current latency", and confirm it before solving. The map itself
is a valued deliverable; nobody is disappointed by receiving clarity.

## Instructions for an agent

- On a vague request, do steps 1 and 2 at once: dump the questions, then
  answer everything you can from the code, documents and conversation
  yourself.
- Ask the user only the surviving bucket-3 questions, batched and ranked by
  power. Never a dozen scattershot questions. Never zero when an answer
  decides what gets built.
- State your proposed problem framing (success criteria, scope, constraints)
  in one short block. Get a yes before work that is expensive or hard to
  reverse.
- When the next step is cheap to reverse, or no answer comes, do not wait.
  State your assumptions, pick the interpretation that is cheapest to
  reverse, and proceed. Return the three lists with the result so the user
  can correct the framing.
- Every item under "What I found out" names where it came from. A guess goes
  under "What I still don't know", not under findings.

## Examples

Request: "Checkout is flaky. Look into it." The agent can read the repository
and the test logs.

Expected result: no fix is proposed first. The reply has the three lists.
"What I know" holds what the request and the repository state. "What I found
out" holds what the agent looked up, each item with its source, such as the
failing test names from the log and the recent changes to the checkout
module. "What I still don't know" holds two to four ranked questions that
only the user can answer, such as whether "flaky" means failed payments or
slow pages, and what failure rate would count as fixed. A proposed problem
statement with a measurable success criterion follows, marked as a proposal.
A cheap next step, such as reproducing one failing test, may proceed with its
assumption stated.

## Check before finishing

- The reply separates what was known, what was found (with sources) and what
  is still open.
- No question to the user could have been answered from material the agent
  could read.
- The problem statement has a measurable success criterion, a scope and the
  constraints that apply.
- Expensive or hard-to-reverse work did not start before the user confirmed
  the framing, and any assumption acted on is stated.

## Using this with other skills

This skill requires no other skill. It names three optional companions. Use
one only when it is installed.

- **`grill-with-docs`** interviews the user in rounds, with a recommended
  answer for each question. Use its method to ask the bucket-3 questions when
  the user wants to be interviewed, and do not answer its questions yourself.
- **`recon`** keeps a decision map across sessions. When the framing will
  not settle in one conversation, carry the three lists into its map: known
  answers become decisions, precise open questions become tickets, and what
  cannot yet be phrased goes under "Not yet specified".
- **`principle-never-block-on-the-human`** says to keep going on reversible
  work the user already authorized. This skill agrees: it stops for the user
  only for answers that only the user has and that decide expensive or
  hard-to-reverse work. That is product direction, which that principle
  leaves with the human.

## Prerequisites

- The request as the user gave it, and any material they point to.
- Read access to the code, documents, logs or metrics that could answer a question before it goes to the user.
- Nothing to install.

## Limitations

- The skill frames a problem. It does not solve it or estimate it.
- What the agent "can find" depends on the files and tools available in the
  session. Say which sources were out of reach.
- Stakeholders are reached through the user unless the user asks for a
  message to be drafted for them. The skill sends nothing.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The user receives a long list of questions | The questions the agent could answer itself were not worked first | Answer what the code, documents and conversation can answer, then ask only what is left, ranked |
| No answer comes | The user is away | State the assumptions, take the interpretation that is cheapest to reverse, and proceed on reversible work only |
| Stakeholders mean different things by one word | The terms were never agreed | List each meaning under "What I still don't know" and ask which applies |
| The problem statement has no number in it | Success was described with an adjective | Ask for the metric, the target and the date, or propose them and mark them as a proposal |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
