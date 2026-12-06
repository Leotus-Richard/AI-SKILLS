# Source and contribution notes

Written by the repository owner and contributed here under Apache-2.0 (`LICENSE.txt`) on 29 November 2026. The owner supplied the ESLint plugin and the workflow as code to add to a project; this skill wraps them with the steps to install them. No upstream source is cited.

Changes at import:

- The plugin is bundled as `assets/eslint-plugin-agentic-design.cjs` rather than `.js`, so it loads in projects whose `package.json` sets `"type": "module"`.
- `minimum-touch-target` had a broken pattern. Inside a regex literal, `\\[?(50px|48px|12|14)\\]?` matches a backslash and then opens a character class, so `min-h-[50px]` never counted as an adequate target. The pattern now matches `min-h-[50px]`, `min-h-[48px]`, `min-h-12`, `min-h-14`, `p-*`, `py-3`, `h-12` and `h-14` as whole class names. The small-size check now matches `w-*` and `h-*` only at the start of a class, so `min-h-*` no longer counts as a small size.
- The workflow's `node-version: 20` is `lts/*`, because Node.js 20 left support in April 2026.
- The workflow started an unpinned ESLint through the npm package runner, which downloads the latest ESLint when the project has none installed. It now runs `./node_modules/.bin/eslint`, the version in the project's lockfile, and SKILL.md asks for ESLint as a dev dependency.
- The other three rules and the workflow are otherwise unchanged.

## Evidence

`tests/agentic-design-lint.test.mjs` runs each rule's visitor against hand-built JSX AST nodes. It has not been run inside ESLint itself, against a real parser, or in GitHub Actions.

Bundled files: `LICENSE.txt`, `SKILL.md`, `SOURCE.md`, `assets/eslint-plugin-agentic-design.cjs`, `assets/design-invariants.yml`.

## Changes in 1.0.1 (30 November 2026)

Limits now says that `minimum-touch-target` also passes 48px utilities and any padding class. The plugin and the workflow file are unchanged.

## Changes in 1.1.0 (4 December 2026)

The `## Workflow` heading became `## Instructions` and an `## Examples` section with one worked request and result was added, so the skill has the sections SkillEvaluator's Tier 1 check recommends. This is the library's own text.

## Changes in 1.2.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 2.0.0 (4 December 2026)

Renamed from `agentic-design-lint` to `web-ui-lint`. The skill is an ESLint plugin for JSX and TSX. The plugin file and its rule names are unchanged. The title is now "Web UI Lint — AST Linter Rules for CI". The test file is now `tests/web-ui-lint.test.mjs`. The registry keeps `agentic-design-lint` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 2.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
