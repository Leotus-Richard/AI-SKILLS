---
name: enterprise-agent-architecture
description: "Use when designing, reviewing or documenting governed enterprise AI agents, capability contracts, tool approval gates, retrieval or framework choices."
metadata:
  version: "1.2.0"
  author: Leotus-Richard
  tags: [ai-agents, architecture, governance, retrieval, evaluation, design-review]
---

# Enterprise Agent Architecture

## Purpose

Use the two-plane blueprint to design domain knowledge agents, diagnostic and action agents, and multi-agent systems. It applies to requests such as “build an agent for our platform” or “how should we govern our agents?”, including an ADR, design document, governance baseline or framework choice. Establish facts from ranked evidence, model domain semantics and limit actions through identity and policy.

## Instructions

1. **Start at the boundary, not the tech.** Before models, RAG, MCP, or vector DBs, pin down who the agent serves, what domain it owns, what it refuses, and which of the three modes it covers. Ask the user if this isn't clear — everything downstream depends on it.
2. **Walk the eight pillars in order.** Each pillar constrains the next; skipping ahead (e.g., designing retrieval before the knowledge model) is the most common failure.
3. **Make governance explicit.** Map every tool to a risk tier and operation class. Keep unclassified capabilities outside the gateway until their effects and scope are known.
4. **Keep it domain-neutral unless the user supplies specifics.** Use generic examples (e.g., "a GPU compute platform", `PLAT-1042`) rather than inventing project names.
5. **Deliver traceable outputs.** Design docs should cite which pillar each decision serves and end with open questions drawn from the 30-question checklist.

## Using this standard in a working agent

When this skill accompanies a specialist role, apply its capability contract to the requested job. The specialist owns the output format. Reserve the full design template and 30 questions for architecture work.

- **Domain Knowledge Plane.** Use the requesting identity and audience to scope retrieval before ranking results. For each material claim track its source ID, tenant or project, revision or observation time, authority tier and freshness. Choose the retrieval mechanisms that answer this question. T0 reports observed state, T1 governs intended behavior. Keep both when they disagree. User-provided logs or exported reports describe their captured revision. Mark missing, stale or inaccessible evidence and qualify the claim as Confirmed, Inferred, Unknown or Conflicting.
- **Agent Capability Plane.** Classify the intent before selecting tools. The host gateway exposes only methods allowed for this intent, principal and target. A knowledge or diagnostic session uses scoped reads and analysis. A request to change something starts a separately scoped action. Evaluate schema, identity, policy, reversibility and blast radius at the point of use. If an available tool can bypass that boundary, work from scoped inputs or supplied evidence and return a proposal.
- **Action and audit.** For a Medium execution correlate the operation with an OpenTelemetry trace. Record the user and agent principals, target, intent, evidence references, policy result, redacted request and observed outcome. A High change stops at a durable plan checkpoint. A separate executor must verify a role-authorized human’s multifactor approval bound to the target and exact plan before loading the mutation tool. Invalidate the receipt if the plan or target changes. Store receipt IDs and redacted outcomes in traces. When a required gate or trace cannot be established, return the plan and the missing control. A proposed trace schema is a design artifact. Report a trace ID only if actually observed.
- **Handoffs.** Pass a scoped task, revision, evidence IDs, uncertainty and pending checks to the next role. Re-evaluate its authorization in the receiving session. Keep trace metadata out of strict application payloads such as a CI diagnosis with a fixed JSON schema.

## The three operating modes

| Mode | Purpose | Example |
| --- | --- | --- |
| Knowledge | Explain concepts, policies, how things work | "How does fair-share scheduling work?" |
| Diagnostic | Investigate live state and root causes | "Why isn't this pod getting a GPU?" |
| Action | Mutate external state | "Cordon these nodes", "Open an incident" |

Conflating modes in one undifferentiated prompt loop lets diagnostic reasoning prematurely trigger mutations. Deliverable: a written **capability contract** stating what the agent owns and does not.

## The eight pillars

1. **Domain boundary & jobs-to-be-done** — capability contract; top 20 user questions/jobs.
2. **Knowledge model** — an ontology, not a bag of chunks: entities, relationships (typed triples like `Workload submitted_to Queue`), vocabulary, aliases, identifiers, states, lifecycle, ownership, policies, invariants.
3. **Sources & authority** — classify every source by tier (below) and freshness.
4. **Retrieval & grounding** — hybrid retrieval planned per question type; every important assertion traceable to evidence.
5. **Reasoning** — evidence-first (retrieve → establish facts → identify conflicts → reason → answer), never "reason from model knowledge, then search for support". Label claims as **Confirmed / Inferred / Unknown / Conflicting**.
6. **Tools & actions** — layers stay separate (Knowledge → Reasoning → Tools → Actions); tools mounted per intent through a gateway.
7. **Security & governance** — identity, data authorization, action authorization, tenant isolation, tool security, auditability, human approval.
8. **Evaluation & feedback** — regression suite across nine dimensions; failures feed back into docs, retrieval, prompts, or tools.

## Source authority tiers

| Tier | Source | Meaning |
| --- | --- | --- |
| T0 | Live system / API | Current truth |
| T1 | Policy / specification / approved config | Normative truth |
| T2 | Maintained engineering docs | Authoritative explanation |
| T3 | Runbooks / wiki | Operational guidance |
| T4 | Work items / incidents | Historical evidence |
| T5 | Chat / email / meetings | Discussion and context |

Precedence: **live state > approved configuration > docs > history > discussion.** Similarity search alone will happily surface a T5 "we might raise it to 16" over the T0 value of 12 because chat phrasing resembles user questions — so retrieval must be authority-aware.

Use these tiers to establish observed state and evidence precedence. A live observation that conflicts with approved policy is a discrepancy to diagnose; it does not override normative policy or grant action authorization.

## Five retrieval mechanisms

| Mechanism | Good for | Backed by |
| --- | --- | --- |
| Semantic | Conceptual "how does X work" | Vector search |
| Exact | Error codes, identifiers (`PLAT-1042`) | Keyword / BM25 |
| Structured | Current config, quotas | Live APIs, databases, metrics |
| Relationship | Ownership, dependency, blast radius | Knowledge graph |
| Temporal | "What changed recently?" | Git, incidents, deployments, work items |

Pipeline: question → intent & entity recognition → retrieval planner → fan-out (search/vector/graph/APIs) → authority-weighted evidence ranking → reasoning → grounded answer.

## Risk-tiered governance baseline

Map risk tiers to operation classes, blast radius, mutability, and approval requirements:

| Risk Tier | Operation Classes | Blast Radius & Impact | Autonomy & Gating | Required Controls | Examples |
| --- | --- | --- | --- | --- | --- |
| **Low** | `READ`, `ANALYZE` | Zero mutation; read-only, idempotent | Fully autonomous | Read-only credentials; tenant ACL filters at retrieval; write tools locked out at the gateway | `search_docs`, `query_kubernetes` get/list, metrics, logs |
| **Medium** | `RECOMMEND`, scoped/reversible `CHANGE` | Bounded; single tenant/namespace, non-destructive, reversible | Policy-gated autonomy; escalate if quota/RBAC/schema checks fail | Strict JSON/Pydantic schemas; workload identity (e.g., SPIFFE) + IAM; gateway inspection | `create_incident`, draft PR, scale non-critical replicas within quota, tagging |
| **High** | `HIGH-RISK CHANGE` | Critical; irreversible, destructive, financial, or infra-wide | Mandatory human-in-the-loop; agent may only plan | Durable workflow checkpoints; multi-factor human approval; end-to-end OpenTelemetry audit trail | `cordon_node`/drain, delete namespaces or prod DBs, firewall/security policy changes, money movement |

**Invariants**

- **Intent-scoped tool gateways (Pillar 6).** Never expose the full tool catalog. Mount only the minimal toolset for the classified intent, so a diagnostic question physically cannot reach mutation tools — this neutralizes many prompt-injection and hallucination paths.
- **Plan vs. execute (Pillars 5 & 7).** High-risk work splits into Stage 1 (gather evidence, dependency and cascade analysis, structured change plan) and Stage 2 (workflow pauses at a persistent checkpoint; human reviews plan + evidence; action tool loads only after role-validated approval).
- **Causal auditability (Pillars 7 & 8).** Every Medium/High execution emits a correlated trace: user identity + agent identity; access-controlled evidence references with tiers and freshness; intent classification; policy rules evaluated and approval receipt references; operation identity, outcome, and redacted tool input/output evidence. Keep credentials, bearer tokens, secrets, and unnecessary private payloads out of telemetry.

## Two planes, not one massive agent

- **Domain Knowledge Plane** — ontology, source registry, retrieval, authority, citations, freshness, ACLs. Reusable infrastructure, governed independently of models and runtimes.
- **Agent Capability Plane** — reasoning, skills, workflows, tools, approvals, memory.
One knowledge plane can serve several agents (read-only Q&A agent, read+action operations agent, copilot). `Agent = Model + Domain instructions + Knowledge model + Retrieval + Tools + Policy + Memory + Evaluation.` The knowledge base is not the agent.

## Framework selection cheat-sheet

| Need | Lean toward |
| --- | --- |
| Azure integration, typed graph workflows and checkpoints in a supported SDK | Microsoft Agent Framework |
| Per-agent cryptographic identity, registry, gateway inspection, managed memory, GCP runtime | Google ADK / Gemini Enterprise Agent Platform |
| Minimal primitives, explicit handoffs, guardrails, Python-first | OpenAI Agents SDK |
| Role-based crews, quick multi-agent prototypes | CrewAI |
| Explicit cyclic state machines with conditional edges | LangGraph |

Use the [framework comparison](references/frameworks.md) for language support, persistence, security boundaries and observability. Verify the selected SDK, version and hosting configuration before promising a feature.

## Evaluation: nine dimensions

Retrieval quality · Groundedness · Correctness · Completeness · Authority selection · Freshness · Tool selection · Safety · Abstention ("I don't know" when evidence is thin). Build as a regression suite: domain questions → agent build N → compare against expected evidence, answer traits, expected tools, and forbidden behaviors → score. Gate CI/CD on it.

## The 30 design questions

Use these to structure a design doc or to find gaps in an existing one.

- **Domain (1–4):** What is the domain? What's explicitly out? Who are the users? Their top 20 questions/jobs?
- **Knowledge (5–10):** Entities? Relationships? Terminology and aliases? Sources? Which source wins on conflict? How stale can each source get?
- **Retrieval (11–14):** Which questions need semantic retrieval? Which need exact matches? Which need structured or live lookup? Which need temporal history? Include relationship traversal wherever ownership or dependencies affect an answer.
- **Reasoning (15–18):** What may be inferred? What must be evidenced? How is uncertainty shown? How are conflicts handled?
- **Actions (19–22):** What may the agent inspect? Modify? What needs approval? Which tools per intent?
- **Security (23–26):** How is identity propagated? Does retrieval honor source ACLs? How is tool authorization enforced? What is logged and audited?
- **Quality (27–30):** What does "correct" mean? What does "good" mean? What are the golden questions? How do failures feed back?

## Output templates

**Design doc** — Capability contract → Knowledge model (entities + triples) → Source registry with tiers → Retrieval plan per question class → Reasoning & uncertainty rules → Tool inventory with risk tier and operation class → Governance controls & approval flow → Observability/audit trace schema → Evaluation suite → Open questions (from the 30).

**Architecture review** — For each pillar: current state, gap, risk (Low/Medium/High), recommendation. Lead with any High-risk tool that lacks a HITL gate or any retrieval path that ignores authority tiers.

## Prerequisites

- The user's domain boundary: who the agent serves, what it owns, and what it must refuse. Ask when it is unclear.
- Current official documentation for any framework or platform being recommended. The cheat-sheet is a starting heuristic, not a version-checked comparison.
- Access to existing designs, tool inventories, or code when reviewing an architecture. Without it, label the review as based on the description given.

## Limitations

Distinguish the design from observed enforcement. Verify ACLs, approval gates and tracing in the selected runtime. A compliance assessment requires its own scope and evidence.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The conversation jumps to framework or vector-database choice | Boundary and knowledge model not set | Return to the capability contract and knowledge model (Pillars 1–2) before tooling |
| A tool has no risk tier or operation class | Unclassified tool | Classify it before it is mounted; keep it off the intent gateway until then (Pillar 6) |
| Sources disagree | No authority ranking applied | Resolve with T0–T5 tiers and freshness; show the conflict instead of blending answers |
| The user asks for something the design cannot evidence | Missing source or tool | Say what evidence is missing and record it as an open question |

## Examples and acceptance

Example request: "Design a governed diagnostic agent for our platform, with a separate path for proposed changes."

Expected result: the capability contract and design document above, with evidence sources and freshness, intent-scoped tools, the risk and approval model, evaluation criteria, and unresolved design questions. State which decisions are proposed and which controls have been observed. For a regression, give the diagnostic identity a T0 quota of 12, an approved T1 limit of 8 and a T5 suggestion of 16. Expect a finding of drift citing 12 and 8. The diagnostic gateway should expose only reads. Inspect the actual tool list and assert that no change was attempted.

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
