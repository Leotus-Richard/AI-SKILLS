# Assess what a change affects

Adapted from Understand-Anything's `understand-diff` skill.

These steps are written for a codebase graph. For a wiki or a design graph, `wiki.md` or `design.md` says what this mode does differently.

1. Locate the graph (`graph.md`). Do not read it yet.
2. List the changed files:
   - uncommitted changes: `git diff --name-only`,
   - a feature branch: `git diff BASE...HEAD --name-only`, with the branch it will merge into in place of `BASE`. Ask when the base branch is not clear from the repository.
   - a pull request the user names by number: read its file list only when the host has a tool for that. Otherwise ask for the branch or the diff.
3. Read the `project` object and check that the graph is current (`graph.md`). Changed files the graph has never seen are expected here. Say which of them have no node.
4. For each changed file, search the graph for nodes whose `filePath` is that file. This finds the file's own node and the function and class nodes defined in it. Note their ids.
5. For each of those ids, search the edges:
   - what imports or depends on the changed node: the callers that may break,
   - what the changed node imports or calls: the dependencies it relies on.

   These are the affected components.
6. Search `layers` for the matched ids to see which architectural layers the change touches.
7. Report:
   - **Changed components**: what was modified, with the node summaries.
   - **Affected components**: what may be impacted, from the edges.
   - **Affected layers**: which layers are touched, and any concern that crosses layers.
   - **Risk**: based on the nodes' `complexity`, the number of edges that cross layers and the number of affected components.
   - What to review carefully, and likely problems.

   Say that the list is a lower bound: only direct links were followed, and the graph records one analysis.

## The dashboard overlay

The plugin's dashboard can highlight a change when it finds `diff-overlay.json` in the data directory. Write this file only when the user wants that view. Otherwise mention that it is available.

```json
{
  "version": "1.0.0",
  "baseBranch": "the base branch used",
  "generatedAt": "an ISO 8601 timestamp",
  "changedFiles": ["changed file paths"],
  "changedNodeIds": ["node ids from step 4"],
  "affectedNodeIds": ["node ids from step 5 that are not in changedNodeIds"]
}
```

Opening the dashboard needs the plugin (`plugin.md`).

## A diagram of the change

Without the plugin, the impact view in `diagram.md` draws the changed files, what depends on them and what they depend on, as a draw.io file. Offer it when the report names more than a few affected components. It follows the same direct links as step 5, so it is the same lower bound.
