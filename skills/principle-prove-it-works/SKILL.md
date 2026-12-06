---
name: principle-prove-it-works
description: "Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.'"
metadata:
  version: "2.3.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Prove It Works

Verify every task output by checking the real thing directly. Do not infer from proxies, self-reports, or "it compiles."

**Why:** Unverified work has unknown correctness. Indirect verification (file mtimes, output freshness, agent self-reports, cached screenshots) feels cheaper than direct observation. Acting on a wrong inference costs far more than checking the source.

## Instructions

Check the real thing, not a proxy:
- Check process liveness directly, not indirectly through derived state
- Read the actual value, not a cached or derived representation
- When verification fails, suspect the observation method before suspecting the system

### Script the check when you can

The strongest proof is a deterministic script that re-runs the same comparison, not a one-time eyeball. Write the script, run it, and keep its output as an artifact a reviewer can re-run instead of trusting your word.

Keep the artifact visible for the human. Commit it only for large or complex work where the trail has to be auditable later, like a big port or migration (the **decision-trail** skill).

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: A fix to a scheduled job is written, and the unit tests pass.

Applying the principle: The job is run for real against a test database. A short script reads back the rows it wrote and compares them with the expected values. The script and its output go into the report. "The tests pass" is not reported as proof that the job works.

## Prerequisites

Nothing to install. It needs access to the real output: the running process, the actual value or the rendered result.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The work is reported as passing and is wrong | A proxy was checked, such as a file time or a self-report | Check the real thing directly |
| A check fails and the system looks fine | The observation method is faulty | Suspect the method before the system |
| A reviewer cannot repeat the check | It was a one-time look | Script the comparison and keep its output |

_Source: [pstack](https://github.com/cursor/plugins/blob/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-prove-it-works/SKILL.md) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
