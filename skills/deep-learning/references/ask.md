# Answer a question from the graph

Adapted from Understand-Anything's `understand-chat` skill.

These steps are written for a codebase graph. For a wiki or a design graph, `wiki.md` or `design.md` says what this mode does differently.

1. Locate the graph and check that it is current (`graph.md`).
2. Read the `project` object for the project's name, description, languages and frameworks. Read nothing else yet.
3. Take the key terms from the user's question and search the graph for them:
   - in node `name` values first,
   - then in `summary` values, for matches by meaning,
   - then in `tags`.

   Note the `id` of every matching node.
4. For each matched `id`, search the edges for it. This gives the one-step neighborhood: what the node imports, calls or depends on, and what imports, calls or depends on it.
5. Search `layers` for the matched ids to see which architectural layers they belong to.
6. Answer from that subgraph:
   - Name the files, functions and relationships the graph shows.
   - Say which layers are involved and why.
   - Tie each concept to a code location. Be concise.
   - When the question is about what the code does now, not how it is organized, open the file at the node's `filePath` and say which statements you checked there.
   - When nothing matches, say so and suggest related terms that do appear in the graph.
