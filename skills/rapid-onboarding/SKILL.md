---
name: rapid-onboarding
description: "Framework for getting up to speed fast in a new role, team, codebase, or domain. Use when starting a new job or project, ramping up on an unfamiliar system, onboarding, or drowning in docs, meetings and acronyms without traction. Sorts incoming information into Facts, Processes, and Concepts, each learned differently, and uses a question log to measure progress."
metadata:
  version: "1.4.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Rapid Onboarding

Getting up to speed is a skill, not a talent. The failure mode is treating all
incoming information the same: hoarding every doc, transcribing every meeting,
and ending up with a jumbled pile of acronyms. Not all knowledge is equally
useful. Bucket it as it arrives and treat each bucket differently.

## The three buckets

### 1. Facts: the *what*

True statements that describe something. Split them again:

- **Working-memory facts** are the handful you must know cold to function:
  the system's core purpose, key identifiers, main pipeline stages, SLAs.
  Keep a running list on page one of your notes; review it periodically.
- **Reference facts** are error codes, server names, format specs, exhaustive
  lists. Never memorize these. Instead maintain a personal directory of links
  to the docs, dashboards, and people where they live. Don't assume you'll
  find something again. Capture the pointer the first time.

### 2. Processes: the *how*

How code ships, how issues are triaged, how clients are billed. Don't
transcribe processes step-by-step and study them like facts. Procedural
knowledge only sticks through **doing**.

- Learn the current process as it is, warts and all. As the new person, it's
  not your job to fix it yet; you can only improve a process credibly once
  you're genuinely up to speed on it.
- Ask a colleague to shadow or pair with you the **first time you perform**
  a process (first deploy, first on-call shift), rather than asking them to
  explain it in the abstract. Active participation with a safety net is the
  fastest way in, and it earns goodwill.

### 3. Concepts: the *why*

Ideas and how they relate to other ideas. This is the most powerful bucket:
concepts transfer across teams, projects, and industries, while facts and
processes expire. A mental model of "what a catalog system fundamentally is"
carries from books to concert tickets to streaming video.

Build a **mental map**:

- Put the most central concept in the middle; branch related ideas from it.
- Label the *relationships*, not just the nodes: "is caused by", "is a type
  of", "depends on", "leads to". Defining the connections is what clarifies
  the domain.
- Treat the map as living. Redraw it as understanding grows.
- When you get time with an expert, walk them through your map and ask:
  "Are these connections accurate? What am I missing or misinterpreting?"
  This maximizes scarce expert time far better than open-ended questions.

## The question log

Keep a running list of the questions that arise. Log the questions
themselves, not just their answers. The list is:

- **A progress record.** Questions from weeks ago that now look obvious are
  proof you're ramping.
- **A graduation signal.** Early questions are about basic facts and
  processes; you've truly arrived when your open questions match the ones the
  team's experts are also wrestling with. At that point, you're the person
  others sync with to ramp up.

## Instructions for an agent

When dropped into an unfamiliar codebase or domain:

- Bucket what you read: pin the few working-memory facts (purpose, entry
  points, core invariants) at the top of your notes; keep reference facts as
  paths and links, not copied content.
- Learn processes by running them (build, test and other local scripts)
  rather than only reading about them. Run only what is safe to run locally.
  A process that deploys, publishes or changes shared systems needs the
  user's go-ahead first.
- Invest most in the concept map: module relationships and data flow. State
  it explicitly so the user can correct it cheaply.
- Track open questions; surface them batched, and note which ones resolved
  themselves as understanding grew.
- Say what you read and ran, and what you only inferred. A relationship you
  did not check in the source is a guess on the map: mark it.

When helping a person ramp up, sort what they give you into the three
buckets, draft the page-one fact list, the pointer directory and the concept
map from their material, and start their question log. Keep the notes where
the user asks. When nothing persists between sessions, return the notes in
the reply for the user to save.

## What the project measures and what has shipped

For project onboarding, look in the team wiki or charter for the goals, owners, KPI definitions and milestone exit criteria. Follow them to recorded work, release evidence and measurements. For a service, look for its critical journey, SLI definition, SLO target and window, and DR targets and observed exercises where applicable. In the first-week brief, pair each decision-relevant target with the latest observed value, date, scope and source, or say what is missing. Show the next milestone, owner, baseline or forecast date and the last verified progress toward its exit. Turn discrepancies into specific first-week questions. Supplied wiki pages, work logs or exports are sufficient to begin.

## Project memory

When the user wants continuity, use the exact memory.md location they choose in their project, consuming repository, or personal notes. On first setup, read an existing file before editing it, or initialize the selected file with goals, system behavior, standards, decisions and open questions. Keep the path in the corresponding project or personal instructions when requested. On later sessions, verify relevant entries against current evidence, update only the affected entries and preserve the reader's notes. Record source, scope, exception and last-verified date for a standard. Limit shared notes to evidence appropriate for that audience. If writing is unavailable, return a proposed edit.

## Examples

Request: "I just joined the payments team. Here are the architecture doc,
the on-call runbook and my notes from three meetings. Help me get up to
speed."

Expected result: a short list of working-memory facts taken from the
material. A pointer directory that says where the reference facts live,
without copying them. The processes named in the runbook, each with a
suggestion to do it once alongside a colleague, such as shadowing the next
deploy. A concept map with labelled relationships and the uncertain links
marked. A question log with the open questions, the most basic first, and
the two or three to take to an expert. Nothing is stated as a fact that the
material does not support.

## Check before finishing

- Facts are split into the few to know cold and pointers to the rest.
- Each process comes with a way to do it, not a transcript to memorize.
- The concept map labels its relationships and marks the ones that were not
  checked.
- The question log exists and separates open questions from resolved ones.

## Using this with other skills

This skill can run on supplied material alone. When available, `workplace-evidence` adds a procedure for tracing a wiki claim through recorded work and telemetry. The graph workflow below is also optional.

- **`deep-learning`**, when installed and when the project has an
  Understand-Anything knowledge graph, is a fast source for a codebase's layers, guided tour and
  key files. Use it to draft the concept map and the pointer directory, then
  check the relationships you rely on in the source. That skill reads a
  graph; this one decides what belongs in which bucket and what to learn by
  doing.

## Prerequisites

- The material to learn from: the codebase, docs, meeting notes or a domain brief.
- For processes: a local environment where build and test commands are safe to run.
- A place to keep notes, or the reply when nothing persists between sessions.

## Limitations

- The framework organizes learning. It does not replace doing the work or
  time with the people who know the system.
- A concept map drawn from documents can be out of date. Date it and say
  what it was drawn from.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The notes are a pile of copied content | All information was treated the same | Sort it into the three buckets, and keep reference facts as paths and links |
| A process fails when run | The environment is not set up, or the docs are out of date | Record the failure in the question log. Ask before running anything that changes shared systems |
| The concept map is wrong | It was drawn from documents and not checked | Mark the unchecked relationships, check them in the source, and date the map |
| The question log only grows | Resolved questions are not being closed | Review it each session and move resolved questions out of the open list |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
