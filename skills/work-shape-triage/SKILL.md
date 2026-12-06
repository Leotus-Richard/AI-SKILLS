---
name: work-shape-triage
description: "Use to decide whether work belongs in chat, an agent, an agent team or a simpler process, and which recurring automation is worth building first."
metadata:
  version: "1.1.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Work-shape triage

## Purpose

Recommend the least costly way to deliver a checkable outcome. Answer “should this be an agent?” for one task, a backlog or an organizational workflow. Triage makes a recommendation and grants no authority to execute it.

## Prerequisites

The intended outcome, examples of real work, frequency, cost of error and how a person could verify success. Reuse an existing step map. If deciding where automation fits inside individual steps, the optional `workflow-audit` skill produces that map.

## Instructions

1. **Estimate four things.** Size includes volume, sequential depth and context. Independence asks which pieces can finish without each other. Separation asks whether the maker and checker need distinct judgment, context or permissions. Checkability asks how cheaply a test, trusted source or qualified reviewer can distinguish success from a plausible failure. Name the actual check.
2. **Choose a shape.** Use **chat** for a bounded question or interactive draft. Use a **single agent** for a goal requiring it to choose steps or tools, inspect results and adapt until a checkable stopping condition. Consider a **team** only when independent partitions exceed one worker’s practical capacity, independently checked attempts are worthwhile, or maker/checker or access separation has value. Specify the handoff, who checks the join, and coordination cost. Coupled steps and routine test execution usually benefit from one owner. Use **don’t build** when verification, review burden or economics defeat delegation. Known deterministic steps may need only a script, and high-judgment work can stay with a person.
3. **Apply the economic veto.** Estimate recurrence × value of a better result over an explicit period, and compare with build, run, coordination, review and recovery costs. Give assumptions or ranges. A rare high-impact case may still pay. If inputs are missing, name the measurement that would change the verdict.
4. **Choose the next experiment.** Return verdict, decisive constraint, acceptance check, single owner, handoff if needed and the smallest pilot. Compare actual time saved with review burden and error cost. Check whether the team would keep using it. For a backlog, rank surviving candidates and identify shared components that make later work cheaper.
5. For role exposure, recurring workflow selection, interface inventory or a build/buy/hire/wait decision, use the [organizational worksheet](references/organizational-triage.md). A recommended team can hand off to the optional `orchestrate` skill when execution is separately authorized. A governed design can hand off to `enterprise-agent-architecture` for permissions and approvals.

## Examples

A weekly discrepancy report needs ten independent source extracts and a deterministic reconciliation. Compare one scripted extraction plus a reviewer with a parallel approach that has a measured capacity advantage. A one-off change in wording can stay in chat. A required independent reviewer can justify a separate role even when the artifact is small.

## Troubleshooting

| Symptom | Response |
| --- | --- |
| The pitch lists several agents doing one dependent sequence | Ask which result can be checked independently or which authority must be separate. Retain a single owner if neither applies. |
| Ten generated answers disagree and verification costs as much as production | Stop sampling. Narrow the question or route judgment to its accountable owner. |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
