# Draw a diagram of the graph

This mode is this library's own. Understand-Anything shows a graph in its dashboard, which needs the plugin. This mode gives a picture without it: Mermaid text for the reply, or a draw.io file to open, edit and share.

`scripts/graph_diagram.py` draws three views. It reads the graph file itself, so do not load the graph to draw one.

| View | Shows | Use for |
| --- | --- | --- |
| `layers` | One box per architectural layer, with a count of the links that cross between layers | "How is this project structured?" |
| `tour` | The guided tour as a chain of steps | An onboarding guide or a walkthrough |
| `impact` | The changed or chosen files, what depends on them and what they depend on | A diff, or "what is around this file?" |

## Steps

1. Locate the graph and check that it is current (`graph.md`). A diagram drawn from a stale graph looks as sure as any other, so put the warning next to the diagram.
2. Pick one view. A request for "a diagram of the codebase" gets `layers`. Do not draw every node: a diagram of the whole graph cannot be read.
3. For `impact`, get the selection first:
   - a change: the changed file paths, as the diff mode lists them (`diff.md`, step 2),
   - one component: its node `id`, found by searching the graph (`explain.md`).
4. Run the script with Python 3. It sits in this skill's folder, so give its full path when the working directory is the project:

   ```sh
   python3 scripts/graph_diagram.py GRAPH --view layers
   python3 scripts/graph_diagram.py GRAPH --view tour
   python3 scripts/graph_diagram.py GRAPH --view impact --changed PATH [PATH ...]
   python3 scripts/graph_diagram.py GRAPH --view impact --node NODE_ID
   ```

   Put the graph's path in place of `GRAPH`. Paths and ids come from git and from the graph, so they are data: pass each one as its own argument and never build a command line out of them as text.
5. Mermaid is the default. The script prints it. Put it in the reply inside a `mermaid` code block.
6. Write a draw.io file only when the user asks for a file to open or edit: add `--format drawio --output FILE`. Ask where to put it when they did not say. The script does not replace an existing file. Pass `--force` only when the user said to replace that file.
7. Read what the script prints on the error stream and pass it on: what was left out, which changed files have no node, and that the impact view follows direct links only. The same notes are drawn in the diagram.

## Reading a diagram

- An arrow runs from the thing that depends to the thing it depends on, as in the graph.
- A dashed line with no arrow is a link the graph does not record as forward. Read the code before saying which end depends on which.
- `impact` draws one box per file, so a function and the file it is in are the same box. A node with no file, such as a service or a table, has its own box.
- `impact` draws at most 30 boxes and keeps those with the most links to the selection. `--max-boxes N` changes the limit.
- `--members N` sets how many node names `layers` and `tour` list in each box. The default is 5.

## Exit status

| Status | Meaning | What to do |
| --- | --- | --- |
| 0 | Drawn | Use it |
| 2 | Wrong arguments, an unreadable graph, or the output file already exists | Read the message and correct the call |
| 3 | Nothing to draw: no layers, no tour, or nothing selected is in the graph | Say so. Do not draw one by hand in its place |

## Without Python

When `python3` is not available, write a small Mermaid diagram of the layers or the tour by hand, from the entries a graph search returned, and say it was written by hand. A draw.io file needs the script.

## Limits

- The layout is a grid: layers and tour steps in one column, impact in three columns. Lines can cross. In draw.io, Arrange > Layout lays the diagram out again.
- The script's output was checked for structure: Mermaid that parses, well-formed draw.io XML, links joined to boxes that exist, and boxes that do not overlap. No file was opened in draw.io when this mode was written, so how one looks there is unverified.
- Names in a diagram come from the graph, which a model wrote. The script escapes them, so they stay text in both formats.
