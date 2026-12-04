---
name: agentic-design-lint
description: "Adds a bundled ESLint plugin and GitHub Actions gate that mechanically enforce semantic buttons, explicit form labels, right-aligned numeric table cells and 50x50px touch targets in JSX/TSX. Use when setting up CI quality gates for UI code, especially agent-submitted pull requests."
metadata:
  version: "1.1.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# Agentic Design Lint — AST Linter Rules for CI

Enforce design invariants mechanically instead of relying on review. The rules turn parts of `a11y-semantic-audit` and `dashboard-data-orchestrator` into lint errors. Those skills are optional companions for the judgment calls a linter cannot make.

## Bundled files

- `assets/eslint-plugin-agentic-design.cjs`: an ESLint plugin with four rules, read from the JSX AST.
- `assets/design-invariants.yml`: a GitHub Actions workflow that runs the rules on pull requests that touch `src/**/*.{tsx,jsx,html}`.

| Rule | Type | Flags |
| --- | --- | --- |
| `agentic-design/no-pseudo-buttons` | problem | `<div>` or `<span>` with `onClick` or `role="button"` |
| `agentic-design/require-explicit-form-labels` | problem | `<input>`, `<select>` or `<textarea>` with no `id`, `aria-label` or `aria-labelledby`, and a `placeholder` used instead of a label. Hidden, submit and button inputs are skipped |
| `agentic-design/tabular-numeric-alignment` | suggestion | `<td>` or `<th>` whose text holds a currency amount or a comma-grouped number but whose `className` lacks `text-right` and `align` is not `right` |
| `agentic-design/minimum-touch-target` | suggestion | `<button>` or `<IconButton>` with a `w-*` or `h-*` utility class and none of `min-h-[50px]`, `min-h-[48px]`, `min-h-12`, `min-h-14`, `p-*`, `py-3`, `h-12`, `h-14` |

## Instructions

1. Confirm the target project lints JSX/TSX with ESLint and find its config file. Do not change linters or add one the user did not ask for.
2. Copy `assets/eslint-plugin-agentic-design.cjs` into the project, for example under `tools/eslint/`. The `.cjs` extension keeps it loadable when `package.json` sets `"type": "module"`.
3. Register the plugin under the name `agentic-design`. In a flat config (`eslint.config.js`, ESLint 9 and later):

   ```js
   import agenticDesign from './tools/eslint/eslint-plugin-agentic-design.cjs';

   export default [
     {
       files: ['src/**/*.{jsx,tsx}'],
       plugins: { 'agentic-design': agenticDesign },
       rules: {
         'agentic-design/no-pseudo-buttons': 'error',
         'agentic-design/require-explicit-form-labels': 'error',
         'agentic-design/tabular-numeric-alignment': 'warn',
         'agentic-design/minimum-touch-target': 'error',
       },
     },
   ];
   ```

   In a legacy `.eslintrc.js`, load the file with `require` and pass it through the config's plugin mechanism for the installed ESLint version. The `--rule` flags in the workflow only work once the plugin is registered.
4. Make sure `eslint` is a dev dependency in the project's lockfile. The workflow runs `./node_modules/.bin/eslint` after `npm ci`, so it fails rather than downloading an unpinned ESLint.
5. Copy `assets/design-invariants.yml` to `.github/workflows/` and adjust the paths filter to the project's source layout. Adding a workflow is a change to the repository's CI, so make it only when the user asked for the gate.
6. Run ESLint locally on the source tree and report the findings per rule. Report which commands ran and what they printed. A workflow file that exists is not evidence that CI passed.

## Examples

Request: "Add the design lint gate to this React project's CI."

Expected result: the project's ESLint flat config is found. The plugin file is copied under `tools/eslint/` and registered as `agentic-design` with the four rules. `eslint` is confirmed as a dev dependency in the lockfile. The workflow is copied to `.github/workflows/` with its paths filter adjusted. ESLint is run locally, and the findings are reported per rule with the command and what it printed. The reply says the rules are heuristics, that a pass does not show the 50×50px rule is met, and it does not claim that CI passed.

## Limits

The rules are syntactic heuristics. They read string literal attributes only, so a `className` built from an expression, a utility library such as `clsx`, or a styled component is not seen. `require-explicit-form-labels` accepts any `id`; it does not look for a matching `<label htmlFor>` or where that label sits. `minimum-touch-target` understands Tailwind-style class names only. It also passes 48px utilities (`min-h-[48px]`, `min-h-12`, `h-12`) and any padding class, so a pass does not show that the 50×50px rule in `a11y-semantic-audit` is met. Treat a clean run as "no listed pattern found", not as an accessibility audit.
