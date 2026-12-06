---
name: evaluate-skill
description: "Assess when an agent skill is selected and whether it improves task outcomes using matched baseline and candidate runs."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [workflow]
---

# Evaluate skill

## Prerequisites

A versioned candidate, comparable baseline, held-out prompts, explicit success criteria and an available evaluator. Identify access to a model before claiming measured lift.

## Instructions

1. Freeze the skill revision, model, tools, fixtures and scoring rubric. Include positive, near-miss and insufficient-evidence cases. Keep expected outputs out of the agent's context.
2. Check metadata, links, package contents and deterministic helpers. Where the library harness is available, use its SkillSpector and SkillEvaluator Tier 1 checks. Record these as static results.
3. For a behavioral comparison run the same cases with and without the skill under comparable conditions. Record selected skill, observed output, side effects and per-case score. Track missed triggers separately from incorrect selections. A missing attempt leaves the comparison incomplete.
4. Return a versioned table with model/provider, attempts, outcomes, failures and paired score differences. State the limits of the sample and distinguish a smoke test from measured lift.

## Examples

A candidate passes four cases and skips the hardest fifth case. Show the missing trial and withhold a lift claim until both arms complete the paired set.

## Troubleshooting

| Symptom | Next step |
| --- | --- |
| Only static checks are available | Report them and list the behavioral cases and missing runtime. |
