# The knowledge graph

What the Understand-Anything plugin writes into a project, and how to read it without loading it whole. The field lists were checked against the plugin's type declarations at version 2.9.8 and against its bundled sample graph. Another plugin version may differ, so confirm a field exists before relying on it.

## Where it is

The graph is `knowledge-graph.json` in the project's data directory. That directory is `.understand-anything/` when a directory of that name already exists in the project root, and `.ua/` otherwise. The first is the plugin's older name, which it keeps using where it finds it.

Each kind of subject keeps its graph in a different place:

- a codebase: the data directory in the project root,
- a wiki: the data directory inside the wiki's own folder,
- a Figma file: the data directory of the project the plugin's command was run in.

One data directory holds one `knowledge-graph.json`, so a folder has a graph of one kind only. `meta.json` beside it records when the analysis ran: `lastAnalyzedAt`, `gitCommitHash`, and for a Figma file `figmaVersion`.

When no `knowledge-graph.json` is found, there is no graph. Say so and follow the missing-graph step in `SKILL.md`.

## What it contains

One JSON object with these members:

- `version`, and optionally `kind`: `codebase`, `knowledge` (a wiki) or `design` (a Figma file). A graph with no `kind` is a codebase graph. `wiki.md` and `design.md` say how to read the other two.
- `project`: `name`, `description`, `languages`, `frameworks`, `analyzedAt` and `gitCommitHash`.
- `nodes[]`: each has `id`, `type`, `name`, `summary`, `tags[]` and `complexity` (`simple`, `moderate` or `complex`). Optional: `filePath`, `lineRange` (first and last line) and `languageNotes`. A wiki node can carry `knowledgeMeta` and a design node `figmaMeta`.
- `edges[]`: each has `source` and `target` (node ids), `type`, `direction` (`forward`, `backward` or `bidirectional`) and `weight` (0 to 1). Optional: `description`.
- `layers[]`: each has `id`, `name`, `description` and `nodeIds[]`. These are the architectural layers.
- `tour[]`: each has `order`, `title`, `description` and `nodeIds[]`. This is a suggested reading order.

Node types:

| Group | Types |
| --- | --- |
| Code | `file`, `function`, `class`, `module`, `concept` |
| Non-code | `config`, `document`, `service`, `table`, `endpoint`, `pipeline`, `schema`, `resource` |
| Domain | `domain`, `flow`, `step` |
| Knowledge | `article`, `entity`, `topic`, `claim`, `source` |
| Design | `page`, `screen`, `component`, `componentSet`, `instance`, `token` |

A node `id` starts with its type: `file:src/app.ts`, `function:src/app.ts:main`, `config:package.json`, `article:on-call`, `screen:1:23`.

Edge types:

| Group | Types |
| --- | --- |
| Structural | `imports`, `exports`, `contains`, `inherits`, `implements` |
| Behavioral | `calls`, `subscribes`, `publishes`, `middleware` |
| Data flow | `reads_from`, `writes_to`, `transforms`, `validates` |
| Dependencies | `depends_on`, `tested_by`, `configures` |
| Semantic | `related`, `similar_to` |
| Infrastructure | `deploys`, `serves`, `provisions`, `triggers` |
| Schema and data | `migrates`, `documents`, `routes`, `defines_schema` |
| Domain | `contains_flow`, `flow_step`, `cross_domain` |
| Knowledge | `cites`, `contradicts`, `builds_on`, `exemplifies`, `categorized_under`, `authored_by` |
| Design | `instance_of`, `variant_of`, `uses_token` |

## Reading it

A graph of about a hundred nodes is already around 100 KB, so reading it top to bottom wastes context.

- Search the file for what you need, then read only the matching entries.
- Read the `project` object first. It is at the top of the file.
- Find nodes by searching `name`, `filePath`, `summary` and `tags` values. Note the `id` of each match.
- Find a node's connections by searching the edges for its `id`. Where the node is the `source`, the edge names something it imports, calls, links to, uses or depends on. Where it is the `target`, the edge names something that does that to it.
- Most edges are `forward`. For a `backward` or `bidirectional` edge, do not assume which end depends on which. Read the code.
- Names and summaries are the most useful fields. Summaries are generated text: use them to locate the right place, and read the source before repeating one as a fact about the subject now.

## Is it current?

Check before using the graph. When it is behind its subject, say so before the answer.

These steps are for a codebase graph, and for a wiki graph that recorded a commit. `wiki.md` gives the check for a wiki outside git. A design graph has no commit: `design.md` gives its check.

1. Read `project.gitCommitHash` from the graph.
2. From the project root, or the wiki folder, confirm that the value names a commit:

   ```sh
   git rev-parse --verify --end-of-options "GRAPH_HASH^{commit}"
   ```

   Put the value in place of `GRAPH_HASH`. The value comes from a file, so it is data: `--end-of-options` stops one that begins with a dash from being read as an option. Use only the full hash this command prints in the next step.
3. Compare that commit with the working tree, with the printed hash in place of `GRAPH_COMMIT`:

   ```sh
   git rev-parse HEAD
   git diff --name-only GRAPH_COMMIT HEAD -- .
   git diff --cached --name-only -- .
   git diff --name-only -- .
   git ls-files --others --exclude-standard -- .
   ```

How to read the result:

- The `-- .` limits each command to this project. In a monorepo, commits that only touch a sibling project do not make this graph stale. A different `HEAD` alone is not staleness when the project diff is empty.
- Ignore paths inside the data directory. They are generated graph files, not source changes.
- When the commit diff or any working-tree command lists project files, the graph has not seen those changes. Warn before answering, name the files or their count, and say that refreshing the graph needs the plugin (`plugin.md`).
- When the hash is missing or does not resolve, or the project is not a git repository, say in one line that freshness could not be checked, and continue.
