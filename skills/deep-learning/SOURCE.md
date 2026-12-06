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

## Changes in 2.0.0 (5 December 2026)

Three changes, all at the repository owner's request. A version 1.4.0 with the diagram mode alone was drafted and never merged, so its change is recorded here.

### Renamed to `deep-learning`

The skill was `understand-anything`. It now calls itself Deep Learning: the title, the opening paragraph and the description, which also says it is not about neural networks or machine learning. "Understand-Anything" still names the upstream plugin, its commands, its data directory and the graph it writes. The registry keeps `understand-anything` under `aliases`, so the installer still accepts it and prints the new name. Earlier notes in this file keep the names in use when they were written.

### It reads wiki and design graphs

Until now the skill read codebase graphs and sent a wiki or Figma question to the plugin. It now reads the graphs the plugin writes for those two subjects. Building or refreshing one still needs the plugin.

- `references/wiki.md` and `references/design.md` are new and are this library's own text. Each says what the node and link types mean, which were written by a parser and which by a model, how to check that the graph is current, and what each mode does differently.
- `SKILL.md` gains a table for the graph's `kind` and a step that reads it. `references/graph.md` says where each kind of graph is kept. The four mode files point to the two new files. `references/plugin.md` says that reading these graphs no longer needs the plugin.

The two files were written from these upstream files, read from the fork at the pinned commit on 5 December 2026. Paths are under `understand-anything-plugin/`.

| Folder | File | SHA-256 |
| --- | --- | --- |
| `skills/understand-knowledge/` | `SKILL.md` | `e2b225a82d0fc59a83b8391afe17d1ff7f84acb831d2cf716f0ab583ba09c010` |
| `skills/understand-knowledge/` | `parse-knowledge-base.py` | `4eb78d9a8a628bb4547a0c88cb57c2b2a22ba595664736a579ad56d9e46d7249` |
| `skills/understand-knowledge/` | `merge-knowledge-graph.py` | `97e625234ce28bec7b1b02ec7191c70c6c75a54dda3579f7e94bc06ec10679f3` |
| `agents/` | `article-analyzer.md` | `322609af02f9b2ab8dfd5e22d2062857c23006a31df9545b5fa5ac96b08de6ae` |
| `agents/` | `knowledge-graph-guide.md` | `42b5c7ae961aed2b8e1991341b8c8172a215dc69142c0f717f6fd7173beaed95` |
| `skills/understand-figma/` | `SKILL.md` | `b8f76ffb75250a265d609d597c218d1884e220618065240748f2256ef10c475d` |
| `skills/understand-figma/` | `figma-scan.mjs` | `257a23096534bd32047a294ffbcc84019d85e85a8b7b58aeb4ad69de105a6805` |
| `skills/understand-figma/` | `figma-merge.mjs` | `29018498529cf26be6166639ee6e93573b7cd16dba87def29c16f78fa9100797` |
| `packages/core/src/figma/parse/` | `parse-document.ts` | `884cb38f0abf8b9a078a3fcf5509c8016035b697b543694547947b347ca63915` |
| `packages/core/src/figma/parse/` | `tokens.ts` | `e70c9b27f34f9791a8909ce698cd6b17f7e62b89f1c4cdb8e9de66a6c012530e` |
| `packages/core/src/figma/` | `merge.ts` | `03c2499f53df51d5ea86c7df4f482fd09db1298c8b2213df565bd349cf4361f5` |
| `packages/core/src/figma/source/` | `api-source.ts` | `202e2f580aa671098444ef30eb1eba5941881074bff450390b4d2465598011d1` |

### A diagram mode

This is this library's own work and has no upstream counterpart: upstream shows a graph in its dashboard, which needs the plugin.

- `scripts/graph_diagram.py` reads a graph and draws one of three views: the layers with the links between them, the guided tour, or a selection and its direct links. It uses the Python standard library only, opens no network connection and runs no other program.
- It writes a draw.io file by default, to `diagrams/` beside the graph, and prints the path. Mermaid is printed on request. The owner chose draw.io as the default.
- It replaces an existing file only when that file is one it wrote and nobody has changed since, or when `--force` is given. It tells from a digest of the file's text, stored in the file's first tag. It compares text and never parses a file it finds.
- For a design graph it draws an instance as the screen that contains it. For a wiki graph an article's box shows its title above its path. The headings and notes use words that fit the kind of graph.
- `references/diagram.md` is the workflow. The skill may now write diagram files as well as the diff overlay and a saved guide, each only when the user asks.
- Graph text is data. The script escapes names for both formats, and `tests/graph-diagram.test.mjs` checks it with a name that contains markup.

### Evidence

Checked:

- The tests run the script on three invented graphs, one of each kind, and check the Mermaid text and the draw.io XML: ids used once, links joined to boxes that exist, boxes that do not overlap, the same output on every run, and the rules for replacing a file.
- All three views of all three graphs were exported to PNG with draw.io 32.8.0 and looked at. Overlapping link labels found that way were fixed. Two Mermaid diagrams were parsed by a Mermaid renderer.
- The modification-time check in `references/wiki.md` was run with GNU find 4.11.0 and bfs 4.1.1.

Not checked:

- No graph written by the plugin was read: not a codebase graph newer than its sample, and no wiki or design graph at all. The invented graphs follow the shapes in the files listed above.
- The Figma link form in `references/design.md` was not opened.
- No agent evaluation was run.

## Changes in 2.1.0

AI-SKILLS added the setup and resume procedure for a consumer-selected project, repository or personal memory file.

## Changes in 2.2.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
