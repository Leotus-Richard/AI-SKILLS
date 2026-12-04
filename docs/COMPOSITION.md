# Using skills together

Every skill installs and works by itself. Some also name other skills. The registry records three kinds of link, and the [catalog](CATALOG.md) lists them all.

| Link | Meaning | Read more |
| --- | --- | --- |
| `requires` | The skill's workflow sends the agent to the other skill, so the two install together | [Skills that require other skills](INSTALLATION.md#skills-that-require-other-skills) |
| `related` | The skill names the other as an optional companion and works without it | [Skills that require other skills](INSTALLATION.md#skills-that-require-other-skills) |
| `contradictions` | The two give different guidance on purpose, and each says which applies when both are installed | [Skills that contradict each other](INSTALLATION.md#skills-that-contradict-each-other) |

Skills with no link between them can still serve one task. What passes between them is ordinary evidence: file paths, symbols, a decision record, a check result. Keep `requires` for a real workflow prerequisite.

## Example: GPUI and Understand Anything

| Skill | Use on its own | What it contributes when paired |
| --- | --- | --- |
| [GPUI](../skills/gpui/SKILL.md) | Build or review native Rust UI against the GPUI source pinned by the project. Start with Cargo metadata and inspect the relevant views, entities and input handlers. | Turn source-verified file and symbol leads into a version-appropriate implementation or review. |
| [Understand Anything](../skills/understand-anything/SKILL.md) | Answer codebase questions, explain modules, assess diff impact or onboard readers from an existing Understand-Anything graph. Check graph freshness and verify claims against source. | Identify candidate owners, callers and affected files before or after a GPUI change. |

For example, when changing keyboard focus in an existing GPUI app, use the graph if present to locate the view and callers, then use GPUI to check action binding and focus APIs against the pinned version. Hand off file paths, symbols, and any stale-graph findings. With no graph, locate the view and callers from source and continue the GPUI workflow. For a general codebase explanation, use Understand Anything on its own or [how-it-works](../skills/how-it-works/SKILL.md) for a source-first explanation.

From a checkout, select either name independently or use both:

```sh
npm run skills:install -- --skill gpui understand-anything --agent codex
```
