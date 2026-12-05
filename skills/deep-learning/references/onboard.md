# Write an onboarding guide

Adapted from Understand-Anything's `understand-onboard` skill.

These steps are written for a codebase graph. For a wiki or a design graph, `wiki.md` or `design.md` says what this mode does differently.

1. Locate the graph and check that it is current (`graph.md`). A guide written from a stale graph misleads new readers, so put the warning in the guide as well as in the reply.
2. Read the `project` object: name, description, languages and frameworks.
3. Read `layers`. They define the architecture and give the guide its structure.
4. Read `tour`. It is the recommended learning path.
5. Read the file-level nodes only: types `file`, `config`, `document`, `service`, `pipeline`, `table`, `schema`, `resource` and `endpoint`. Skip function and class nodes to keep the guide high-level. Take each node's `name`, `filePath`, `summary` and `complexity`.
6. From those nodes, pick the ones with the highest `complexity`, normally those marked `complex`. New developers should approach these carefully.
7. Write the guide in Markdown with these sections:
   - **Project overview**: name, languages, frameworks and description, from the project object.
   - **Architecture layers**: each layer's name, description and key files.
   - **Key concepts**: the important patterns and design decisions, from node summaries and tags.
   - **Guided tour**: the walkthrough, step by step, from the tour.
   - **File map**: what each key file does, organized by layer.
   - **Complexity hotspots**: the areas to approach carefully.
8. When Python 3 is available, draw the `layers` and `tour` views (`diagram.md`) and name the two draw.io files in the architecture and tour sections. Put Mermaid in the guide instead only when the user asks for diagrams inside the document. Leave both out when the script cannot run.
9. State in the guide which graph it came from: the `analyzedAt` date and the commit.
10. Show the guide in the reply. Offer to save it as `docs/UA_ONBOARDING.md` in the project, and save it only when the user agrees. Committing it is the user's choice.
