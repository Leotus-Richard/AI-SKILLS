---
name: reliability-design-review
description: "Review a service design or change against its availability SLOs, disaster recovery objectives and business KPIs. Use for architecture decisions, recovery exercises and post-rollout reliability reviews."
metadata:
  version: "1.1.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Reliability design review

## Prerequisites

Identify the affected user journey, design revision, expected load and failure scope. Use available service objectives, business metric definitions, dashboard queries, dependency maps and dated exercise results. A design draft alone is enough to propose tests and identify open decisions.

## Instructions

1. **Describe what must keep working.** Trace the critical path under normal load and a relevant failure, such as loss of a zone, region, dependency or data store. Compare design options for shared failure domains, surviving capacity, degraded behavior and data consistency. Identify which dependency could prevent recovery even if the application fails over.
2. **Make availability and business outcomes measurable.** For each affected journey, record the service level indicator (SLI) definition, eligible population, telemetry source and coverage. Pair it with its approved service level objective (SLO), threshold, comparison operator and window. Preserve the stated window and flag ambiguous boundaries. For each relevant business or operational key performance indicator (KPI), identify the outcome, definition, source, baseline, target if agreed, window and owner. Compare like populations and periods. If instrumentation or eligibility changes, compare the old and new definitions on overlapping traffic before carrying a baseline forward. A green infrastructure dashboard alone cannot establish that customers completed the journey. Mark missing telemetry, baselines or approvals explicitly.
3. **Evaluate disaster recovery for the selected scenario.** Obtain the approved recovery time objective (RTO, maximum time to restore the agreed service) and recovery point objective (RPO, maximum tolerable data loss measured in time). Compare each independently with a representative exercise for the design revision. Measure elapsed time from interruption to restoration of the user journey, and data loss from interruption back to the latest consistent recoverable data point. Check failover or backup restoration, dependencies, verification of recovered data and safe return to normal operation as applicable. Cite the exercise scope and dates. A replication setting, backup schedule or planned drill supplies design evidence only.
4. **Carry the measures into service operation.** For each material criterion record the approved target or open decision, observed result and evidence, risk or trade-off, accountable owner and next check. Give the service owner a post-rollout measurement plan with a source or query, baseline, review cadence and response to an SLO burn, KPI regression or failed recovery drill. Distinguish the metric window from the review cadence. Label suggested cadences, responses and release gates as proposals unless the cited policy requires them. Revisit assumptions after topology, dependency, traffic or telemetry changes.

## Handoff

SRE returns findings against the design revision and recommends a change, an exercise or a decision for the appropriate owner. The architect records the disposition, trade-offs and measurable acceptance criteria. Keep a failed criterion open until a retest passes or an authorized owner records a risk exception. An accepted exception and a passing test are different outcomes. A review request authorizes analysis and a proposed exercise plan. The operations owner controls live drills and failovers.

## Examples

A service meets its monthly availability SLO. A regional exercise restored healthy processes in eight minutes but customers could complete orders only after 24 minutes. Against a 15-minute RTO the drill missed by nine minutes. Review the dependency that delayed orders, then repeat the same customer transaction during the next exercise.

## Troubleshooting

| Evidence gap | Response |
| --- | --- |
| A business KPI fell while availability stayed green | Compare populations, windows and instrumentation. Record the divergence and investigate the affected journey before attributing cause. |
| A drill recovered reads, but the design also promises writes | Report the observed read result and specify the write and data-integrity checks still needed. |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
