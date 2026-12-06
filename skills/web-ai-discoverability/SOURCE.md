# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 3 December 2026, as one of seven website skills imported together.

## Sources the owner names

The owner describes the skill as synthesized from a private reading library. For this skill the owner's notes name:

- "How to Get AI Agents to Recommend Your Business" (a talk by Vercel's COO)
- "How to Rank in ChatGPT: Data From 5,983 B2B Software Products"
- "OpenAI Just Turned ChatGPT Into a Marketing Platform"
- "Google Just Killed the Chatbot Reply (A2UI)"
- "Autocomplete for Actions" by Scott Roberts
- "Designing product simplicity for the agentic AI era"

This attribution is **user-supplied and was not checked**. None of these works was read during the import, so no claim here is verified against them, and the figures and thresholds in the skill are the owner's reading of them. The text was contributed as the owner's own wording and was not compared with these works. It is not presented as a copy or an endorsed summary of any of them, and no source file is bundled.

## Changes at import

- Frontmatter is the repository's form: a one-line `description`, and `metadata` with `version` (starting at 1.0.0), `author` and `tags`.
- `references/agentic-ui-a2ui-and-system1.md` defined its own A2UI payload format and a React renderer. The library already has `a2ui-catalog-builder`, whose catalog schema differs, so two formats would have contradicted each other. The payload and renderer were removed, Stage 5 sends that design to `a2ui-catalog-builder`, and the skill now requires it.
- Stage 5's confirmation rule now matches `a2ui-catalog-builder`: undo for an action that can be undone, explicit approval for one that cannot.
- Setting up OpenAI Business Hub and similar accounts is limited to drafting unless the user asks for the account change and gives access.
- The prompt battery is run only on engines the agent can reach, and scores are reported only for runs that happened.
- The dark-traffic share of about 55% is marked as the source's figure, not verified.
- The worked `llms.txt` example uses a fictional company on an `.example` domain.
- An example request, the expected result and checks were added, with a statement of what the skill requires and which skills are optional companions. Handoffs now apply only to skills that are installed.

## Evidence

`scripts/generate_llms_txt.py` was run with Python 3 on a two-page fixture. It wrote an `llms.txt` with two links, and `--validate` on that file reported PASS with no errors or warnings. No answer engine was queried, the crawler names in the `robots.txt` examples were not checked against current vendor documentation, and the Astro and Next.js templates were not built.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`, `references/aeo-content-and-comparison-pages.md`, `references/aeo-eval-prompt-battery.md`, `references/agentic-ui-a2ui-and-system1.md`, `references/llms-txt-and-markdown-twins.md`, `scripts/generate_llms_txt.py`.

## Changes in 1.1.0 (4 December 2026)

An `## Available Scripts` table with the script's arguments was added, with a line for hosts that provide a `run_script` tool. The workflow heading now starts with `Instructions:` and `## Example` became `## Examples`, so the skill has the sections SkillEvaluator's Tier 1 check recommends. The description's `/llms.txt or /llms-full.txt` became `an llms.txt or llms-full.txt file`, because SkillSpector read the leading slash as a slash command, and 'general copywriting' became 'copywriting'.

## Changes in 1.2.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 1.3.0 (4 December 2026)

"Using this with other skills" names `website-audit-master` as an optional companion: it scores a whole site, including AEO readiness, and this skill does the work its report calls for. That skill already named this one for the same hand-off. The five stages and the script are unchanged.

## Changes in 2.0.0 (4 December 2026)

Renamed from `web-aeo-and-agent-readiness` to `web-ai-discoverability`. The new name says what the acronym is for. The title is now "Web AI Discoverability — AEO & Agent Readiness". The eval dataset moved to `evals/web-ai-discoverability/`. The registry keeps `web-aeo-and-agent-readiness` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 2.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
