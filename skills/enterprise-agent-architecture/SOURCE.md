# Source and adaptation notes

Source: the Enterprise Agent Architecture text supplied by the repository owner on 29 October 2026. Contributed under the repository's Apache-2.0 license; its notice is bundled in LICENSE.txt.

Original attachment SHA-256: `f6714e19e13d7d41d8e292457c7e037f91cec71908212b4d59ee37afe47ac254`.

The source referenced a long-form architecture file that was not supplied. This standalone version removes those unavailable-resource pointers, retains the supplied architecture guidance, adds version-checking guidance for the framework selection heuristic, and includes one example request and expected result. The missing long-form document and its additional taxonomy or framework deep-dives are not represented as bundled content.

Two import clarifications preserve the design intent: observed live state does not override normative policy or authorize an action, and causal audit records use approval receipt references and redacted evidence instead of logging approval tokens or unrestricted payloads.

This import does not independently verify the source's framework capabilities or governance assertions. Check current primary documentation for version-specific implementation work. The architecture conventions are design guidance; importing this file does not authorize live operations or establish that any proposed control is enforced.

## Revision on 24 November 2026

Front-loaded the description's "Use when" trigger and shortened it; added `metadata` (author, tags) and Prerequisites, Limitations, and Troubleshooting sections drawn from the skill's existing guidance. Guided by SkillEvaluator 1.0.1 Tier 1 findings; no new capability is claimed. The description dropped the pillar and tier enumeration (still in the body) but keeps the agent types and framework names that route requests here.

## Changes in 1.0.1 (4 December 2026)

`## How to work` became `## Instructions` and `## Example use and acceptance` became `## Examples and acceptance`, so the skill has the sections SkillEvaluator's Tier 1 check recommends. The content is unchanged.

## Changes in 1.1.0

The repository owner supplied the blueprint again with a request to apply it to the default agents. This revision front-loads the discovery trigger, keeps the supplied invocation examples in the purpose section, adds guidance for using the standard inside a specialist role and includes an original framework comparison linked to primary documentation. The table distinguishes SDK features from services provided by the hosting platform. The existing distinctions between observed state and approved policy, and between trace references and secrets, still apply. The packaged reference was written for this revision.

## Changes in 1.2.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
