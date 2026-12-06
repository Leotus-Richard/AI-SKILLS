---
name: recursive-review
description: "Resolve actionable code review findings and re-review the resulting changes until verified. Use when asked to fix a findings list, address deep review feedback, or run a review-and-fix loop. Skip nits and informational comments."
metadata:
  version: "1.1.0"
  tags: [workflow]
---

# Recursive review

## Prerequisites

Identify the change under review, its comparison base, and the user's request to fix findings. Use the current working tree, including uncommitted fixes. The review pass uses the `adversarial-review` skill. Applying fixes needs an editable checkout and access to the relevant checks. For an ordinary request for review alone, return findings.

## Instructions

1. Start with the supplied findings. If none were supplied, run a deep review of the selected diff and affected callers using `adversarial-review`. Anchor evidence to the revision reviewed. Treat review comments as claims to check against the current code.
2. Track each finding by location and behavior. Skip nits, informational notes and style preferences. Investigate every substantive finding, including low-severity ones. Combine duplicates under one fix and account for each original finding. If a comment is stale, already fixed, or incorrect, cite the evidence. If its impact or intended behavior is unclear, leave it open and continue with the others.
3. For each confirmed issue, identify the failing case, fix its cause, and run a focused check that distinguishes the faulty and corrected behaviors. Use a regression test where it can capture that difference. Record the changed location and actual result. When a dependency is missing, record what remains unverified.
4. Re-run the review against the full updated diff and affected callers. Look for regressions from the fixes, unresolved earlier findings and new substantive findings. Add each new issue to the same list and repeat the fix and verification steps. Retain the original comparison base so committed or staged fixes stay in view.
5. Finish after a fresh review finds no remaining actionable issue and the relevant verification passes on the final revision. State whether checks ran locally or on branch CI. If a finding recurs without progress, exhaust the other actionable work and return the blocker, its evidence, and the decision or input needed. A pending check or blocked finding stays open.

Return a short disposition for each finding (fixed and verified, already resolved, unsupported by the evidence, skipped nit/informational, or open), then the final review result and checks. Resolving a finding here means correcting and verifying the underlying behavior. Changing a remote review thread, pushing, or merging follows the user's separate request.

## Examples

Request: “Fix the findings on this billing diff and review the fixes. The reviewer found a double refund on retry and suggested renaming a local variable as a nit.”

Expected result: confirm the retry path, fix it, and exercise two deliveries of the same refund. Skip the rename. If reviewing the updated diff reveals that distinct refunds now share a key, fix that and verify both repeated and distinct deliveries. Report both fixes with their checks and list the skipped nit.

## Troubleshooting

| Symptom | Likely cause | Next step |
| --- | --- | --- |
| A comment points to a line that moved | The finding was written against an older revision | Follow the symbol and its callers, then verify whether the behavior still exists. |
| The same finding returns on the next pass | The fix missed a path or the review used stale input | Inspect the current diff and exercise the missed path. If progress stops, return the specific blocker. |
| The tests are green but the issue remains | The test misses the reported condition | Exercise the exact input or ordering from the finding and check the observable result. |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
