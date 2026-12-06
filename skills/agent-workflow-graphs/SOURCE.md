# Source and contribution notes

This is the user-supplied Graph Engineering runbook, contributed to this repository under Apache-2.0. Its core guide and all three design, review, and incident references are retained. Host-specific interface metadata is omitted.

The publication attribution in SKILL.md is user-supplied and was not independently verified. It is preserved as an attribution caveat, not a claim that this repository owns or republishes the attributed publication. No additional publication text is included.

The contribution license is provided in LICENSE.txt. No verified upstream repository revision is asserted for this user-supplied material.

## Revision on 24 November 2026

Front-loaded the description's "Use when" trigger and shortened it; added `metadata` (author, tags) and Prerequisites, Limitations, and Troubleshooting sections drawn from the skill's existing guidance. Guided by SkillEvaluator 1.0.1 Tier 1 findings; no new capability is claimed. Added an Examples section with a short review example; the incident example reference is unchanged.

## Changes in 1.0.1 (4 December 2026)

The `## Choose the scope` heading became `## Usage: choose the scope`, so the skill has the sections SkillEvaluator's Tier 1 check recommends. The content is unchanged.

## Changes in 2.0.0 (4 December 2026)

Renamed from `graph-engineering` to `agent-workflow-graphs`. "Graph" otherwise reads as the knowledge graph another skill uses. The registry keeps `graph-engineering` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 2.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
