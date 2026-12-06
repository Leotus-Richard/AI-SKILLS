---
name: project-learning
description: "Learn how a project works, connect its goals to delivery and code, and document existing standards, evidence and exceptions."
metadata:
  version: "1.1.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Project learning

## Prerequisites

Access to the requested project or supplied material. A knowledge graph is optional.

## Instructions

1. Trace a goal through a work item, decision and merged change. Identify its owner, scope and measure of success. Use workplace-evidence for the requested sources. Distinguish stated objectives from measured outcomes.
2. Use how-it-works to trace a representative path through entry points, state changes, failure handling, tests and dependencies. When a current graph is present, the optional deep-learning skill can help locate files. Check the underlying source, including when the graph is absent or stale.
3. Make a standards register with each rule's scope, rationale, evidence, exceptions and verification method. Distinguish a documented rule, an enforced check, an observed convention and a suggestion. Classify a single reviewer preference as a suggestion. Record an exception only with evidence for the exception itself. Show one worked example and identify unresolved contradictions.
4. Return the project guide, walkthrough, standards register and open questions. When the user wants continuity, use the exact memory.md location they choose in their project, consuming repository, or personal notes. On first setup, read an existing file before editing it, or initialize the selected file with goals, system behavior, standards, decisions and open questions. Keep the path in the corresponding project or personal instructions when requested. On later sessions, verify relevant entries against current evidence, update only the affected entries and preserve the reader's notes. Record source, scope, exception and last-verified date for a standard. Limit shared notes to evidence appropriate for that audience. If writing is unavailable, return a proposed edit.

## Examples

A reviewer suggests snake case once, but an ADR and a test require stable delivery IDs on retries. Record the former as a suggestion and the latter as a requirement with its test and relevant exceptions.

## Troubleshooting

| Symptom | Next step |
| --- | --- |
| Roadmap and code disagree | Date each, describe what is shipped and identify the evidence still needed for rollout. |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
