# Skill overlap and composition

## GPUI and Understand Anything

| Skill | Use on its own | What it contributes when paired |
| --- | --- | --- |
| [GPUI](../../../skills/gpui/SKILL.md) | Build or review native Rust UI against the GPUI source pinned by the project. Start with Cargo metadata and inspect the relevant views, entities and input handlers. | Turn source-verified file and symbol leads into a version-appropriate implementation or review. |
| [Understand Anything](../../../skills/understand-anything/SKILL.md) | Answer codebase questions, explain modules, assess diff impact or onboard readers from an existing Understand-Anything graph. Check graph freshness and verify claims against source. | Identify candidate owners, callers and affected files before or after a GPUI change. |

For example, when changing keyboard focus in an existing GPUI app, use the graph if present to locate the view and callers, then use GPUI to check action binding and focus APIs against the pinned version. Hand off file paths, symbols, and any stale-graph findings. With no graph, locate the view and callers from source and continue the GPUI workflow. For a general codebase explanation, use Understand Anything on its own or [how-it-works](../../../skills/how-it-works/SKILL.md) for a source-first explanation.

From a checkout, select either name independently or use both:

```sh
npm run skills:install -- --skill gpui understand-anything --agent codex
```

## Overlap with the research library

These are the closest overlaps in the [proposal index](proposed-skills.json). The catalog skills own the reusable jobs listed below. The research provides possible inputs for later, narrower adaptations.

| Research proposal | Existing catalog coverage | Distinct contribution to consider |
| --- | --- | --- |
| `grill-and-model-domain`, `model-domain-ontology` | `grill-with-docs` runs the decision interview. `domain-modeling` maintains the glossary and architecture decisions. | Ontology deliverables that exceed a project glossary, with a concrete consumer. |
| `wayfinder-dag-planner`, `exec-plan-tdd-slice`, `operate-tps-agent-factory` | `wayfinder` carries long-running planning decisions. `agile-work-hierarchy` structures work items. `orchestrate` coordinates independent workstreams. | A specific delivery workflow can consume decision records, work items and verification evidence. |
| `architect-multi-agent-patterns`, `design-two-plane-agent`, `design-hybrid-rag-authority`, `select-agent-framework` | `enterprise-agent-architecture` covers architecture, source authority and framework choice. `graph-engineering` covers execution graphs. | A specialized architecture deliverable with a distinct trigger and verified sources. |
| `architect-purpose-directed-design-system`, `audit-ux-accessibility-and-conversion`, `design-gtm-moats-and-rapid-prototypes` | `impeccable` covers UI craft and design systems. `a11y-semantic-audit` covers accessibility. `agentic-design-lint` enforces JSX/TSX rules. `prototype` answers a design question. `gpui` handles Rust framework mechanics. | Product conversion evidence and go-to-market decisions can inform UI work. Keep JSX enforcement scoped to JSX/TSX and native focus implementation scoped to GPUI. |
| `create-and-maintain-skill`, `evaluate-skill-ci`, `build-agentic-eval-harness` | `create-verification-skill` and `maintain-verification-skill` handle project-local app verification. Repository CI evaluates this library. | An evaluation harness with its own inputs, scoring contract and reusable output. |
| `audit-repo-agent-readiness`, `extract-decision-skill`, `run-rca-and-reflexion` | `understand-anything` can surface repository evidence. `show-me-your-work` records decisions. `retro` and `principle-fix-root-causes` cover retrospective and root-cause work. | A readiness assessment or incident report can consume source evidence, a decision trail or verification results. |

For future adoption, compare the proposed skill's trigger, required inputs and deliverable with the current catalog. Fold matching jobs into the existing owner. If a proposal has a distinct job, give it its own skill with its own sources, notice and standalone workflow. Use a file or evidence handoff for optional composition and reserve `requires` for an actual workflow prerequisite.
