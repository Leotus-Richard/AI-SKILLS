# Explain a file, function or module

Adapted from Understand-Anything's `understand-explain` skill.

These steps are written for a codebase graph. For a wiki or a design graph, `wiki.md` or `design.md` says what this mode does differently.

1. Locate the graph and check that it is current (`graph.md`).
2. Find the target node:
   - For a file path such as `src/auth/login.ts`, search `filePath` values.
   - For a function such as `src/auth/login.ts:verifyToken`, search `name` values for the function and keep the match whose `filePath` is that file.

   Note the node's `id`, `type`, `summary`, `tags` and `complexity`. When no node matches, say so and explain from the source file alone, labeled as not graph-based.
3. Search the edges for the node's `id`:
   - where it is the `source`: what this node calls, imports or depends on,
   - where it is the `target`: what calls, imports or depends on this node.

   Note the connected ids and edge types.
4. For each connected id, read that node's `name`, `summary` and `type`. This is the component's neighborhood.
5. Search `layers` for the target's `id` to find its architectural layer and that layer's description.
6. Read the source file at the node's `filePath`. The explanation of what the code does comes from this file, not from the summary.
7. Explain the component in context:
   - its role in the architecture: which layer, and why it exists,
   - its internal structure: the functions and classes it contains, from `contains` edges,
   - its external connections: what it imports, what calls it and what it depends on, from the edges,
   - its data flow: inputs, processing and outputs, from the source,
   - any patterns, idioms or complexity worth understanding.

   Write for a reader who may not know the programming language.
8. When the component has many connections, offer the impact view in `diagram.md` with the node's `id`: it draws what depends on the component and what the component depends on, as a draw.io file.
