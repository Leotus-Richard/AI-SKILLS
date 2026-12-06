---
name: verify-branch-ci
description: "Verify merge readiness against required branch checks on the actual revision in GitHub Actions, GitLab CI/CD or Azure Pipelines."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Verify branch CI

## Prerequisites

The PR or merge request, target branch, latest source revision, applicable check policy and job results. An authorized read connector or supplied metadata is sufficient.

## Instructions

1. Record the current source SHA and base target. Determine the applicable required workflows, jobs or build policies and their expected triggers. If the policy cannot be read, list observed checks and keep readiness unverified.
2. On GitHub match check suites and workflow runs to the PR and source SHA. On GitLab match the MR pipeline, ref, SHA and pipeline source. On Azure DevOps match PR iteration, build definition and source version to the build validation policy. For a synthetic merge revision, verify its source and target parents or the provider's equivalent revision mapping.
3. Use the latest applicable run and attempt for each required check. Missing, queued, running, failed, canceled, or stale evidence keeps the gate open. Treat a skipped or neutral result according to the actual policy. Report separate evidence for expected behavior if a test suite has gaps.
4. Re-read the source and target immediately before reporting readiness. Return the revisions, check identities, run references, outcomes and unmet conditions. This skill reports readiness.

## Examples

The previous commit was green but a new commit is queued. Report pending against the new SHA and include the old run only as historical context.

## Troubleshooting

| Symptom | Next step |
| --- | --- |
| A PR shows many green jobs but one required policy is absent | Identify the missing job and its expected trigger. |
