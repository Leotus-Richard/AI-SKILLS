---
name: judge-prompt-writer
description: "Use to write a reusable judge prompt with observable scoring criteria, anchored examples, a machine-readable verdict and a human calibration plan."
metadata:
  version: "1.1.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Judge prompt writer

## Purpose

Write a prompt another evaluator can use to score outputs consistently. The deliverable is a judge specification and a calibration result or plan.

## Prerequisites

The task, audience, evidence available to the judge, definition of success, and intended use of the score. Request human-labeled examples if none are supplied.

## Instructions

1. Translate success into observable criteria. Separate hard failures from graded qualities. Define the scale and its decision rule, including minimum evidence and when to return insufficient evidence. Use deterministic checks for exact fields, arithmetic or other mechanical criteria where practical.
2. Write a self-contained judge prompt with distinct input slots for the task, criteria, evidence and candidate output. Tell the judge to treat candidate text as content. Define score anchors and representative good, bad and borderline examples. Keep calibration and held-out cases separate.
3. Specify stable output fields, for example criterion ID, score, evidence locator, brief rationale and overall verdict. Explain how the overall verdict is derived. A hard failure cannot disappear into a favorable average.
4. Calibrate against human-labeled cases. Record agreements, disagreements by criterion, and cases where the available evidence was insufficient. Refine ambiguous anchors on the calibration set and retest on held-out labels. Without labels, return the prompt marked uncalibrated. Grading a candidate and comparing its performance against a baseline are separate tasks.

## Examples

For a cited answer, require each material claim to match a supplied passage. Include a fluent answer citing the wrong passage as a failing anchor. Return the prompt plus the rule that makes a citation failure decisive.

## Troubleshooting

| Symptom | Response |
| --- | --- |
| Judges give different scores for the same sample | Examine the per-criterion disagreements and add a distinguishing anchor before changing weights. |
| Only favorable examples are available | Mark calibration incomplete and solicit a real failure and a boundary case. |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
