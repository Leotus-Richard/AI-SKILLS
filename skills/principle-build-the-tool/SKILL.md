---
name: principle-build-the-tool
description: "Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. Build the tool that does it or proves it (codemod, script, generator, or a skill that subagents follow) instead of working by hand. The tool is the artifact a reviewer can rerun."
metadata:
  version: "3.1.0"
  author: "Lauren Tan (pstack)"
  tags: [engineering-principles]
---

# Build the Tool (Build the Lever)

When the work isn't trivial, build the tool that does it instead of doing it by hand.

A codemod, generator, or script does the work the same way every time and reruns for free. The tool is one artifact a reviewer can read and rerun to check the work. Hand-done changes can only be re-verified by redoing them. A deterministic script turns "trust me" into "run this".

## Instructions

Default to building the lever. Skip it only when the task is trivial, a couple of obvious edits you can see at a glance.

- Do the first unit by hand to learn the recipe, then build the tool. Prove it by rerunning it on that unit and diffing against your hand-done version. Make the lever safe to rerun.
- Codemod or script for edits, generator for repetitive files, a dump-to-sqlite query for analysis, a rerunnable check for verification.
- A deterministic lever beats fan-out. If the tool can process every unit in one pass, run it yourself. Don't fan out delegates to hand-apply what a script can do.
- When you fan work out to subagents, write the lever as a skill they all read: the recipe, the verification contract, and the do-not-touch fences in one artifact. Keep it outside the delegates' write scope so they can't quietly edit the contract.
- Applying this principle produces a file. If you cited it and there is no codemod, script, generator, or delegate skill in the diff, you didn't apply it.
- Commit the lever when the work outlives the session.

The bar is triviality, not repetition. A one-off still earns a lever when the lever is what makes the work checkable. Per the Laziness Protocol (the **principle-make-the-smallest-change** skill), build the smallest script that does or proves the job, never a framework.

Distinct from Encode Lessons in Structure (the **principle-encode-lessons-in-structure** skill), which makes a recurring instruction a durable guardrail. This is throughput and reviewability on the work in front of you. For scripting the verification itself, see Prove It Works (the **principle-prove-it-works** skill).

**Contradictions:** the **principle-guard-the-context-window** skill, when installed, says to route bulk to subagents. Build the lever first. Subagents are for the bulk a script cannot handle, and only where the user and the host allow them.

Skills named here are optional. Apply this principle without them when they are not installed.

## Examples

Situation: A function gains a required argument and has 140 call sites across 60 files.

Applying the principle: The first call site is changed by hand to learn the recipe. A codemod is then written, run on that same file, and its output diffed against the hand edit. It then runs over the rest in one pass. The codemod is in the diff, so the reviewer reads one script and reruns it instead of checking 140 edits.

## Prerequisites

Nothing to install. It needs a task that is more than a couple of obvious edits, and a place to keep a script, codemod or generator.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The principle was cited and the diff has no tool in it | The work was done by hand | Build the codemod, script, generator or delegate skill, or do not cite the principle |
| The lever became a framework | It was built for cases that do not exist | Build the smallest script that does or proves the job |
| The tool's output differs from the hand-done unit | The recipe was not learned first | Do one unit by hand, rerun the tool on that unit and diff the two |

_Source: [pstack](https://github.com/cursor/plugins/tree/1e5c90a4b6f249917bd21fe361b3a2a7deb741b8/pstack/skills/principle-build-the-lever) by Lauren Tan, MIT license (see LICENSE.txt). SOURCE.md lists the changes from the original._

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
