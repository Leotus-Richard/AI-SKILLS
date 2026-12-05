# Source and adaptation notes

Adapted from [Understand-Anything](https://github.com/Egonex-AI/Understand-Anything) by Egonex, plugin version 2.9.8, MIT (Copyright (c) 2026 Yuxiang Lin; Copyright (c) 2026 Infinite Universe, Inc.). The upstream `LICENSE` is bundled unchanged as `LICENSE.txt` (SHA-256 `24c4b35344840f1abaf3a3a4a44f5e29ee0e73b6bf25e42ef108e0afebd402bc`).

The files were read on 29 November 2026 from the repository owner's fork, <https://github.com/Leotus-Richard/Understand-Anything>, at commit `b232f356446295e4eaa05b9b285e08ce5cd5e8a0`. GitHub reported the fork as identical to upstream's `main` at that commit, with no commits ahead or behind.

## What was adapted

Four of the plugin's nine skills read an existing graph and need nothing else from the plugin. Their instructions are the basis of this skill. Paths are under `understand-anything-plugin/skills/` at the pinned commit.

| Upstream file | SHA-256 | Became |
| --- | --- | --- |
| `understand-chat/SKILL.md` | `5f1da70e0849ec2f3005fc232a95ab5f4b1c09cc062ced13945ce8516ca0e5f7` | `references/ask.md` |
| `understand-explain/SKILL.md` | `661389c81c9133e6cdc99ba033678300ba7a7a377031396b259a23dad39496fe` | `references/explain.md` |
| `understand-diff/SKILL.md` | `fc8dc1b216ee1a480daff421c41c27218d7a0db881d35d0c22e9858de5189379` | `references/diff.md` |
| `understand-onboard/SKILL.md` | `e5be45248859ca8255546a18a340bc1556984162f5b1a3f77da1e66136a557b3` | `references/onboard.md` |

The four upstream files open with the same graph description, reading advice and freshness check. That shared text is kept once, in `references/graph.md`. The hub (`SKILL.md`) and `references/plugin.md` were written for this library.

## Changes from upstream

- The steps name capabilities instead of one host's tools: "search the graph" where upstream says to use Grep, and no `$ARGUMENTS` placeholder or slash-command prefix.
- The data directory rule is stated in prose instead of a shell one-liner.
- The freshness check keeps upstream's commands and its `--verify --end-of-options` guard. The shell variables are replaced with named placeholders, so the file contains no `${...}` expansion that a static scanner cannot follow.
- The node and edge lists in `references/graph.md` are the complete sets from `packages/core/src/types.ts` (SHA-256 `333bf3dffeb9b1b46edbccca89a70ba87e83426920575e2c5e62ce94c79a9444`). Upstream's skills list the code, non-code, domain and knowledge node types and a subset of the edge types. Added from the declarations: the design node types, the optional `lineRange`, `kind` and edge `description` fields, and the note about `backward` and `bidirectional` edges.
- Diff analysis offers the dashboard overlay file and writes it only when the user wants it. Upstream writes it every time.
- The onboarding guide is saved only when the user agrees, and it states which graph it came from. Upstream offers to save it and suggests committing it.
- A missing graph is reported with an offer to answer from source. Upstream tells the user to run its `understand` command, which this skill cannot assume is installed.
- Added guidance: treat generated summaries as pointers and read the source before stating current behavior; report impact analysis as a lower bound; name changed files that have no node.

## Not included

- The five skills that create or display a graph: `understand`, `understand-dashboard`, `understand-domain`, `understand-knowledge` and `understand-figma`, with their scripts.
- The plugin's analysis library, dashboard, viewer, MCP server and tree-sitter packages, its twelve subagent definitions and its two hooks.
- The installers, `install.sh` and `install.ps1`.

Those parts depend on each other and on a build step inside the plugin folder, so they cannot run from a single skill folder. `references/plugin.md` routes those requests to the installed plugin and reports the gap when it is absent. What that file says the plugin does was read from these files at the pinned commit: the instruction files of the `understand`, `understand-dashboard` and `understand-figma` skills, `hooks/hooks.json`, both hook scripts, `README.md` (SHA-256 `0df07ff4dd191bbc1a50d86daa28f4e190c44aed725ef6d5999634fdfa632952`) and `install.sh` (SHA-256 `b94137cd0b1a348547f80071282d6a9f30242b445393eb35d792467329597c47`).

## Evidence limits

- The plugin was not installed or run for this import. Nothing here was observed building a graph, starting the dashboard or firing a hook.
- The graph format was checked against the type declarations and against the sample graph the plugin ships at `packages/dashboard/public/knowledge-graph.json` (97 nodes, 183 edges, SHA-256 `fb14ed41052a1aba51e462f31f54ab5f1595af1e43b6e7268540de57c19d141a`). That sample dates from March 2026 and contains only `file`, `function` and `class` nodes, so the other node types rest on the declarations alone.
- The search steps were tried by hand against that sample. No agent evaluation has measured whether this skill improves answers.
- The pinned commit says what was reviewed. It does not say the fork or upstream is unchanged since. Compare before installing the plugin.
- This skill starts at 1.0.0 in this library. The upstream plugin version is 2.9.8.

## Changes in 1.1.0 (30 November 2026)

Step 3 of the workflow and `references/plugin.md` now offer a source-based answer first, run a plugin command only for a request the user made, and wait for the user's go-ahead before a command's first run. The description also names the older `.understand-anything/` folder, which `references/graph.md` already handled.

## Changes in 1.2.0 (4 December 2026)

The workflow names `rapid-onboarding` as an optional companion: when it is installed and the user is ramping up on the project, the graph's layers, tour and key files serve as that skill's source material. Without it nothing changes. The Workflow heading became Instructions and the Example heading became Examples; the steps under them are the same. This is the library's own text, not the plugin's.

## Changes in 1.3.0 (4 December 2026)

`## Prerequisites` and `## Troubleshooting` sections are added, so the skill has the sections SkillEvaluator's Tier 1 reliability check looks for (issues #31 and #32). They are this library's text and restate what the skill already said. No step or rule changed.

## Changes in 1.4.0 (4 December 2026)

A diagram mode is added. It is this library's own work and has no upstream counterpart: upstream shows a graph in its dashboard, which needs the plugin.

- `scripts/graph_diagram.py` reads a graph and draws one of three views: the architectural layers with the links between them, the guided tour, or a change and its direct links. It prints Mermaid, or writes a draw.io file when asked. It uses the Python standard library only, opens no network connection, runs no other program, and writes only the file named with `--output`, without replacing an existing one unless `--force` is given.
- `references/diagram.md` is the mode's workflow. `SKILL.md` gains the mode in its table, an example, a prerequisite, a limitation and two troubleshooting rows, and its description names diagrams. The diff, explain and onboarding references point to the mode, and `references/plugin.md` says which pictures no longer need the plugin.
- The skill may now write three files instead of two, each only when the user asks.
- Graph text is data. The script escapes names for both formats, and `tests/graph-diagram.test.mjs` checks it with a name that contains markup.

Checked: the tests run the script on an invented graph and check the Mermaid text and the draw.io XML: ids used once, links joined to boxes that exist, boxes that do not overlap, the same output on every run. Two of the Mermaid diagrams were parsed by a Mermaid renderer. Not checked: no draw.io file was opened in draw.io, so how one looks there is unverified, and the script was not run on a graph the plugin wrote.
