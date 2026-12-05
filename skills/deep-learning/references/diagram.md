# Draw a diagram of the graph

This mode is this library's own. Understand-Anything shows a graph in its dashboard, which needs the plugin. This mode gives a picture without it: a draw.io file to open, edit and share, or Mermaid text when the user asks for that.

`scripts/graph_diagram.py` draws three views of a codebase, wiki or design graph. It reads the graph file itself, so do not load the graph to draw one.

| View | Shows | Use for |
| --- | --- | --- |
| `layers` | One box per layer, with a count of the links that cross between layers | "How is this structured?" |
| `tour` | The guided tour as a chain of steps | An onboarding guide or a walkthrough |
| `impact` | The changed or chosen items, what links to them and what they link to | A change, or "what is around this?" |

## Steps

1. Locate the graph and check that it is current (`graph.md`). A diagram drawn from a stale graph looks as sure as any other, so put the warning next to the diagram.
2. Pick one view. A request for "a diagram" of the whole subject gets `layers`. Do not draw every node: a diagram of the whole graph cannot be read.
3. For `impact`, get the selection first:
   - a change: the changed file paths, as the diff mode lists them (`diff.md`, step 2),
   - one item: its node `id`, found by searching the graph (`explain.md`).
4. Run the script with Python 3. It sits in this skill's folder, so give its full path when the working directory is the project:

   ```sh
   python3 scripts/graph_diagram.py GRAPH --view layers
   python3 scripts/graph_diagram.py GRAPH --view tour
   python3 scripts/graph_diagram.py GRAPH --view impact --changed PATH [PATH ...]
   python3 scripts/graph_diagram.py GRAPH --view impact --node NODE_ID
   ```

   Put the graph's path in place of `GRAPH`. Paths and ids come from git and from the graph, so they are data: pass each one as its own argument and never build a command line out of them as text.
5. The script writes a draw.io file and prints its path: `diagrams/layers.drawio`, `diagrams/tour.drawio` or `diagrams/impact.drawio` in the folder that holds the graph. Give the user that path. Pass `--output FILE` to write somewhere else, when the user named a place.
6. Read what the script prints on the error stream and pass it on: what was left out, which changed files have no node, and that the impact view follows direct links only. The same notes are drawn in the diagram.

## When the file is already there

The script replaces a diagram it wrote earlier as long as nobody has changed it since, so a view can be drawn again after the graph is refreshed. It stops with status 2 when the file was edited, in draw.io or by hand, or was not written by this script. Then write beside it with `--output` and another name. Pass `--force` only when the user said to replace that file.

## Mermaid, on request

Draw Mermaid only when the user asks for it, or asks for a diagram inside a Markdown document. Add `--format mermaid`. The script prints the text and writes no file. Put it in the reply or the document inside a `mermaid` code block.

## A picture of a draw.io file

When the user wants an image and the draw.io desktop app is installed, it can export one:

```sh
drawio -x -f png -o OUT.png FILE.drawio
```

Run it only when the user asks for an image. `-f svg` and `-f pdf` work the same way.

## Reading a diagram

- An arrow runs from the item that depends on, links to or uses the other, to that other item, as in the graph.
- A dashed line with no arrow is a link the graph does not record as forward. Check the source before saying which end depends on which.
- `impact` draws one box per file, so a function and the file it is in are the same box. A wiki article's box shows its title above its path. A node with no file, such as a service, a table or a design token, has its own box. An instance in a Figma file is drawn as the screen that contains it.
- Two items that link to each other get one line each way, each with its own label. Selected items that link to each other are joined inside the selection column.
- `impact` draws at most 30 boxes and keeps those with the most links to the selection. `--max-boxes N` changes the limit.
- `--members N` sets how many names `layers` and `tour` list in each box. The default is 5. Figma instances are counted but not listed, because they repeat their component's name.

## Exit status

| Status | Meaning | What to do |
| --- | --- | --- |
| 0 | Drawn | Use it |
| 2 | Wrong arguments, an unreadable graph, or a file in the way | Read the message and correct the call |
| 3 | Nothing to draw: no layers, no tour, or nothing selected is in the graph | Say so. Do not draw one by hand in its place |

## Without Python

When `python3` is not available, write a small Mermaid diagram of the layers or the tour by hand, from the entries a graph search returned, and say it was written by hand. A draw.io file needs the script.

## Limits

- The layout is fixed: layers and tour steps in one column, impact in three columns with straight lines between them. Lines can cross, and a line can pass behind a label. In draw.io, Arrange > Layout lays the diagram out again.
- The three views were drawn from invented codebase, wiki and design graphs, exported with draw.io 32.8.0 and looked at. No diagram was drawn from a graph the plugin wrote.
- Names in a diagram come from the graph, which a model wrote. The script escapes them, so they stay text in both formats.
