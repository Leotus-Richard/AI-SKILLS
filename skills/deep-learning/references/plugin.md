# What needs the plugin

This skill reads a graph. The parts of Understand-Anything that create or display one need the plugin itself. Its scripts, its analysis library, its subagent definitions, its hooks and its dashboard are not bundled here.

| Request | Plugin command |
| --- | --- |
| Build the graph, or refresh it after changes | `understand` |
| Open the interactive dashboard | `understand-dashboard` |
| Extract business domains, flows and steps | `understand-domain` |
| Graph a wiki-style knowledge base, or refresh that graph | `understand-knowledge` |
| Graph a Figma file, or refresh that graph | `understand-figma` |

Reading a wiki or design graph that already exists does not need the plugin: `wiki.md` and `design.md` cover that. A picture of the layers, the tour or one change does not need it either: `diagram.md` draws those from the graph file. The dashboard is still the plugin's, and it is the only way to browse the whole graph.

## When the plugin is installed

Use a plugin command only for a request in the table above that the user made. A question the graph would have answered is not such a request: answer it from the source and mention the plugin as an option. For a request the user did make, hand it to the plugin's command and follow the plugin's instructions for it, not this skill's. Hosts invoke commands differently, so use the form the host lists. When the host lists no such command, treat the plugin as not installed.

Before a command's first run in a project, tell the user what it does and wait for their go-ahead. This was read from the plugin's files at version 2.9.8, not observed running:

- `understand` installs the plugin's Node.js dependencies with pnpm and builds its analysis library inside the plugin's own folder the first time. It then runs a multi-stage analysis that dispatches subagents. Upstream warns that the first full run can use a large number of tokens on a big project. Later runs re-analyze changed files only.
- It writes the graph and its working files into the project's data directory.
- Its auto-update option records `autoUpdate` in `config.json` there. The plugin registers two hooks on hosts that support plugin hooks: one at session start and one after shell commands. With auto-update on, they tell the agent to update the graph after a commit, merge, cherry-pick or rebase, and at session start when the graph is behind. The hook text says not to wait for the user's confirmation, so make sure the user knows this before turning the option on.
- `understand-dashboard` starts a local web server on 127.0.0.1 and prints a local address ending in a key that the dashboard requires. It first tries to fetch a prebuilt viewer package from upstream's release page, and otherwise installs dependencies with pnpm and starts a development server.
- `understand-knowledge` runs two Python scripts over the wiki folder and dispatches subagents that read the articles. It writes the graph into the wiki folder's data directory.
- `understand-figma` calls the Figma API. The user has to set `FIGMA_TOKEN` in the environment for it first. It writes `knowledge-graph.json` into the project's data directory, the same file a codebase graph uses, so run it in a folder that has no codebase graph to keep.

## When the plugin is not installed

Say that the request needs the Understand-Anything plugin and that it is not installed. Do not imitate its pipeline by hand, and do not install anything unless the user asks.

When the user asks to install it:

- Source: the fork at <https://github.com/Leotus-Richard/Understand-Anything>, reviewed at commit `b232f356446295e4eaa05b9b285e08ce5cd5e8a0`, plugin version 2.9.8. At that commit the fork was identical to upstream, <https://github.com/Egonex-AI/Understand-Anything>.
- The steps for each host are in the [README at that commit](https://github.com/Leotus-Richard/Understand-Anything/blob/b232f356446295e4eaa05b9b285e08ce5cd5e8a0/README.md). Follow the section for the host in use.
- The README's commands and upstream's installer script name the upstream repository and follow its default branch. To install the reviewed copy, use the fork's address in their place. Both installer scripts take the clone address from the `UA_REPO_URL` environment variable.
- As written, neither route pins a commit. What gets installed is the default branch of the repository named, as it stands that day. Compare its head with the commit above and tell the user when they differ, because the difference has not been reviewed here.
- Have the user read an installer script before it runs, and run it from a saved copy.
- The plugin's `understand` command asks for Node.js 22 or newer and pnpm 10 or newer. Its standalone viewer needs only Node.js 18 or newer. Check the README for anything else the chosen host needs.

After installation, the host usually has to be restarted before the commands appear.
