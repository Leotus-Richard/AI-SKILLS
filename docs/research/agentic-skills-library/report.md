# Domain-Grouped Agentic Skills Library: Cross-Notebook Analysis, 44-Skill Specification, and Turnkey Google Drive Implementation

> Captured on 2026-11-30 from a shared Gemini report. Its link and a few private references were removed before publishing. This is a conversion of that page, not original writing for this repository. See [README.md](README.md) for how it was captured and what was not checked.

Because this environment has no live OAuth credentials or write access to your Google Drive account, it cannot directly authenticate or create folders inside your Drive remotely. Instead, this report delivers the complete, implemented architecture ready to materialize into Google Drive in under two minutes: a cross-notebook analysis of all seven uploaded notebooks, a schema-validated **44-skill catalog grouped into 10 operational domains (D0–D9)**, production-ready `AGENTS.md`, `library.yaml`, flagship `SKILL.md`, and NVIDIA `SkillEvaluator` v1.2.0 CI configurations, and **two turnkey deployment scripts**—a zero-setup Google Colab materializer writing directly to `/content/drive/MyDrive/Agentic-Skills-Library` and an idempotent Python Google Drive API v3 CLI uploader targeting your existing Drive folder ID (`DRIVE_FOLDER_ID_REMOVED`) with optional Google Docs conversion.

Across the seven uploaded notebooks—`Agentic SDLC`, `Thinking in Platforms`, `Agentic Flywheel`, `Byte cloud`, `AI-Powered Thinking and Self-Education Mastery`, `Strategic Frameworks for Employee Growth and Career Advancement`, and `Career Advancement`—your corpus converges on a coherent operating thesis: reliable AI leverage comes from decoupling governed domain knowledge from bounded, progressive-disclosure agent procedures rather than relying on monolithic system prompts or ever-larger models. Grouping the resulting 44 skills by operational domain instead of source notebook removes cross-notebook duplication (such as Toyota Production System controls shared across `Thinking in Platforms` and `Agentic Flywheel`), elevates two previously under-indexed capabilities (`Data, Search & Applied ML` and `Product, Design & GTM`), and keeps full-catalog discovery overhead to an estimated **1,663 tokens (1.11% of a 150,000-token Smart Zone)**—preserving roughly **110,937 tokens** of working headroom inside a 120,000-token lower window even when three full skills are loaded simultaneously.

One epistemic caveat governs scope transparency: although extracted passages across all seven uploaded notebooks and external technical standards are verified and cited inline, several deep sub-queries targeting raw `notebook://` URIs were inaccessible during extraction. Applying the `[V]`/`[U]` epistemic discipline documented in your own consulting playbooks, every rule, metric, and architectural control below is grounded strictly in accessible evidence; where a skill touches a sub-topic whose full underlying pages were not extracted verbatim, the specification explicitly flags a `[U]` local enrichment checkpoint for that skill's `references/` directory rather than inventing details.

## Cross-Notebook Forensic Analysis and Domain Consolidation

Examining all seven uploaded notebooks together reveals an end-to-end blueprint for a **Two-Plane Agentic Operating System** spanning enterprise AI platform engineering, small-business consulting automation, creative and product craft, cognitive methodology, and staff-plus career advancement. Mirroring your notebooks 1-to-1 as Drive folders would split tightly coupled workflows across separate trees. Observability, for example, spans `Agentic SDLC` (OpenTelemetry `gen_ai.*`, sub-90ms MorphLLM Reflex classifiers, RCAtlas), `Thinking in Platforms` (GCP Cloud Monitoring, structured Andon logs), and `Career Advancement` (Azure Log Analytics KQL, Datadog). Similarly, Toyota Production System (TPS) controls originate in `Thinking in Platforms` (5S workspace discipline, 7-field Exec Plans, `WorkSource` marker labels, Harness Lock CI) and reach full operationalization in `Agentic Flywheel` (the 12 TPS/Honda principles, 18-step slice lifecycle, and N0–H3 small-business delivery assembly line).

The inventory table below reconciles every uploaded notebook against its verified frameworks, target domains, and local enrichment checkpoints.

| Uploaded Notebook | Verified Core Frameworks, Tools, and Evidence Extracted | Target Domains Fed | Coverage & `[U]` Local Enrichment Notes |
| --- | --- | --- | --- |
| **Agentic SDLC** | 6-Phase Agentic SDLC (`/grill-me`, `/wayfinder`, `/prototype`, AFK Software Factories, TDD proofs, Code Gardening); Agentic OS & 120k–150k Smart Zone; Harness² (Propose-Probe-Compose, 8 editable components, Experience Library); NVIDIA `SkillEvaluator`; `Understand-Anything`; Spring AI `ChatClient` & Embabel GOAP; MAF; LangGraph vs. CrewAI; AI-Powered Search (`treygrainger/ai-powered-search`, SKGs, SDBN, LTR, DSPy); RCAtlas (90 cases) & FaultInsight; BFSI SR 26-2 & FINRA 3110/24-09; SPARTA, SBOM/AI-BOM/DBoM, SLSA; Purpose-Directed Design Systems; HITL ML (`rmunro`); BioNeMo & ML Reproducibility Audit; Abilities vs. Procedures & Leading Words (`leitworts`); 4 AI-era durable skills | D0, D1, D2, D3, D4, D5, D7, D9 | Broadest engineering spine; HIPAA BAA and clinical sign-off controls verified, while granular FHIR R4.0.1 / CMS-0057-F build checklists remain `[U]` local `references/` enrichments |
| **Thinking in Platforms** | Two-Plane Architecture (Domain Knowledge Plane T0–T5 vs. Agent Capability Plane); TPS 5S workspace discipline, 7-field Exec Plan, 30-min takt, `WorkSource` Andon labels, Harness Lock CI; 81-criteria / 8-pillar Repo Readiness Assessment; `AGENT.md`/`AGENTS.md` (Geoffrey Huntley); ActPlane OS-level policy enforcement (`arXiv:2606.25189`); DORA 2025.1 AI Capabilities Model; Knowledge/Orchestration/Ethical/Explainable Agent archetypes; Microsoft Fabric Medallion Lakehouse, Spark/T-SQL notebooks & Semantic Link Labs; 6-Plane GCP AI/ML IDP (Vertex AI, GKE, Kubeflow IAP, OPA); Azure Marketplace SaaS Launch Plan | D0, D1, D2, D3, D5 | Core platform governance spine; external raw `readiness/SKILL.md` 81-item checklist URL returned inaccessible (`[U]` verify exact rubric criteria locally) |
| **Agentic Flywheel** | Cloud Byte Consulting TPS + AEP + ASDLC + TOC Small-Business Delivery Engine (12 TPS/Honda principles, Muda/Mura/Muri, Sangen Shugi, 18-step slice lifecycle, N0–H3 consult pipeline, Gates G1–G3, deterministic `filer_id == client_id`, [business name removed] case, TOC+RACE `[V]/[I]/[B]/[U]`, 5 falsifiable hypotheses, Personas P1–P5, FTC-compliant Review Engine & 4 Golden Path pilots, 16-case Golden Trap Suite); Ontology Ladder (Glossary → SKOS → RDF/RDFS/OWL → Knowledge Graph, Open-World Assumption, Palantir/Fabric IQ/Databricks Genie/Snowflake Semantic Views, FIBO, Schema.org); 10+ Fable 5.2 long-horizon business & Vibe Manufacturing hardware workflows | D0, D1, D3, D4, D6 | Complete end-to-end commercial delivery blueprint; directly anchors D6 (`06_SMB_Consulting_TOC_Flywheel`) and ontology engineering in D1 |
| **Byte cloud** | Flora BrandOS MCP governance (canonical asset vault vs. hallucinated regeneration, brand PDF audits, Figma/Flora cross-tool workflows); Linear Craft philosophy & intent-first Diffs/Guides (thematic grouping, Risk Scores 1–4, post-meeting issue triage); Cloud Byte Consulting UX/WCAG/Conversion Audit (P0–P2 findings on `/`, `/about`, `/intake`, `/services`, `tokens.css`); 7 AI Defensibility Moats; manual-first automation & Lovable lead-capture + AI triage prototyping; PM Artist/Scientist/GM & Chapter 10 stakeholder context gap | D3, D7 | Primary foundation for newly surfaced Domain D7 (`07_Product_Design_BrandOS_GTM`), paired with Design Systems from `Agentic SDLC` |
| **AI-Powered Thinking and Self-Education Mastery** | Claude + Zapier → Google Docs/Calendar 6-week curriculum execution; AI Librarian source triage (citing Stanford's 7,800-student literacy study) & NotebookLM Studio call-in podcasts; Bloom 2-Sigma Socratic voice tutoring; RemNote spaced repetition & `@` concept web; First Principles + Decompose-only + AIM (Actor-Input-Mission); VOICE 5-Step AI Writing System (claim verification, citing Cornell's 118-person US/India study, Move 37 taste); ACTOR 5-Move active reading (spy vs. tourist); ACT Personal Chief of Staff; 4 Mental Brakes; Granola interview recipes & 400+ problem Failure Log | D8, D9 | Core methods extracted; verbatim sub-prompts for DARE letters A/R/E and secondary frameworks not in extract are flagged `[U]` for local `references/` sync |
| **Strategic Frameworks for Employee Growth and Career Advancement** | Conceptual Learning & Mental Models (≤12 boxes, labeled causal links, rapid expert review, cross-domain transfer Books → Prime Video); Socratic Questions Document (progress map matching expert questions); Steve Huynh / A Life Engineered (AI career leverage, Notion Brag Book, Bar Raiser behavioral prep); Pre- vs. Post-AI Interviewing (Formation: process, taste, judgment over memorization); Harvard DCE (Salary Negotiation, Ethical Leadership, AI Product Dev); LinkedIn Top Companies 2026 (internal mobility); PNW Platform/AI salary listings; Drive folder `DRIVE_FOLDER_ID_REMOVED` | D8, D9 | Anchors conceptual learning transfer, career negotiation, and PNW market calibration; supplementary executive-presence rubrics flagged `[U]` for local verification |
| **Career Advancement** | Senior AI Platform Engineer 13+ year operational playbook (6,000-GPU NVIDIA B200 multi-tenant cluster, CNCF Volcano gang-scheduling, CDKTF → Platform Engineering API [-38% turnaround], multi-provider AI inference routing, 50+ Terraform + OPA modules [-90% post-deploy drift], HIPAA Azure Health Data Services + OpenAI, F5 MITRE ATT&CK + IriusRisk [-40% critical-threat remediation], BECU PCI-DSS & CIS Level 1); Amazon Bar Raiser promotion principles (measurable impact, duck-typing next level, I-statements); ATS single-column resume engineering; Engineering Value Loop; "Skillify" methodology; T-shaped growth under constraints | D0, D2, D4, D5, D9 | Bridges production hyperscale platform engineering (D2, D5) directly with career storytelling, ATS engineering, and skillification (D0, D9) |

![Figure 1: Seven Source Notebooks Consolidate into Ten Governed Google Drive Skill Domains](figures/figure-1.jpg)

**Figure 1. Seven Source Notebooks Consolidate into Ten Governed Google Drive Skill Domains**

Source knowledge from seven thematic notebooks is normalized into agentskills.io modular skill directories, validated through static security and compatibility checks, and routed into ten numbered Google Drive domain folders to eliminate duplication and enforce progressive disclosure.

Consolidating by operational domain addresses three recurring architectural pitfalls documented across your corpus. First, it aligns with FutureLearn's two-year empirical lessons on design-pattern libraries: alphabetical lists become unnavigable as libraries grow, whereas **grouping reusable modules by functional purpose** improves discoverability and adoption. Second, it enforces the **Two-Plane Architecture** boundary so shared enterprise infrastructure (ontologies, T0–T5 authority registries, zero-trust MCP gateways) evolves independently from individual business workflows. Third, clustering by capability elevates two high-leverage engineering domains that would otherwise stay fragmented across unrelated folders: **D2: Data, Search & Applied ML** (connecting hybrid BM25/vector search, Microsoft Fabric/Semantic Link Labs, 6-plane GCP AI/ML IDPs, and 6,000-GPU Volcano clusters) and **D7: Product Craft, Design Systems & GTM** (unifying purpose-directed UI systems, Flora BrandOS MCP vaults, WCAG/conversion audits, and AI defensibility moats).

## Architectural Standards: Progressive Disclosure, Smart Zone Hygiene, and Empirical Evidence

Before scaling to 44 modular skills, an AI platform architect must weigh an empirical design question: **when do structured skills and custom harnesses materially improve agent reliability, and when do they degrade accuracy through brittle over-prescription?** Two October 2026 research studies in your corpus frame this exact trade-off and establish disciplined authoring rules for every `SKILL.md` in the catalog.

**Figure 2. Flexible Harnesses Outdiagnose Rigid Agents, While Targeted Harness Edits Lift Accuracy**

On the source page this is an interactive chart in an embedded frame. Its visible labels and caption, in page order:

```text
Flexible Harnesses Outdiagnose Rigid Agents, While Targeted Harness Edits Lift Accuracy
PANEL A
RCAtlas Root Cause Analysis: PR@1 Accuracy (%)
RCAtlas-Core · 90 validated incidents · 23 scenarios
Reported family range (mid-tier models)
Named method (GPT-6 Luna / best non-LLM)
Flexible Simple Harnesses
0 prescribed steps · dynamic inquiry
65–77%
Codex 68.9%
Prescribed Published Agents
Hand-crafted workflows (FoA ratio: 0.51)
16–53%
Flow-of-Action 54.4%
Non-LLM Baselines
Statistical metric-column rankers
6–39%
NSigma 38.9%
0%
25%
50%
75%
100%
PR@1 Accuracy (%)
PANEL B
Harness² One-Step Recursive Harness Lift (Frozen Model Weights)
Propose-Probe-Compose · k=1 step
Baseline score
1-Step Harness² edited
+Δ
Score lift (points)
GLM-5 + OpenCode
WorkBuddy-Bench
64.2
75.7
+11.5
Gemini 3.5 Flash + OpenCode
WorkBuddy-Bench
72.4
77.5
+5.1
GLM-5 + Codex
JobBench
23.6
24.8
+1.2
0
25
50
75
100
Benchmark Score (0–100 scale)
Panel A (RCAtlas, 90 microservice incidents): Flexible harnesses that choose investigative steps dynamically achieved 65%–77% PR@1 across mid-tier models (with Codex reaching 68.9% on GPT-6 Luna), outperforming published prescribed agents (16%–53%; Flow-of-Action 54.4%) and non-LLM baselines (6%–39%; NSigma 38.9%). Panel B (Harness², frozen model weights): Editing prompts, skills, scripts, and guardrails in one Propose-Probe-Compose step raised GLM-5 under OpenCode by +11.5 points on WorkBuddy-Bench (64.2 to 75.7) and Gemini 3.5 Flash by +5.1 points (72.4 to 77.5), though gains varied sharply by substrate and task (+1.2 points for GLM-5 under Codex on JobBench).
Data sources: RCAtlas (arXiv:2610.35767), alphaXiv, FranklinAI Research, Remio (Google Harness²), We0.
```

Read together, the **RCAtlas** preprint (`arXiv:2610.35767`, October 2026) and Google Research's **Harness²** framework (October 9, 2026 paper; Apache 2.0 open-source research release, not an officially supported Google product) resolve the tension between agent freedom and procedural guardrails. On RCAtlas—90 validated microservice incidents drawn from eight public datasets—simple flexible coding and SQL harnesses reached 65%–77% PR@1 across three mid-tier models (with Codex averaging 68.9% across three passes on GPT-6 Luna at medium reasoning effort), outperforming published prescribed agents (16%–53%, with Flow-of-Action at 54.4% in a single reported run) and non-LLM baselines (6%–39%, with NSigma at 38.9%). While the authors caution that pass counts and model coverage were not identically matched across methods and that direct prescription-stripping ablations remain needed, their case study illustrates a clear mechanism: when `cart` throws conspicuous errors because `inventory` silently stopped serving requests, fixed procedures (`DecompRCA` prescribes 100% of calls; `Flow-of-Action` prescribes 51%) can skip decisive evidence that a flexible harness follows dynamically.

Conversely, **Harness²** demonstrates that refining the *eight editable harness files* around frozen weights—system prompt, guardrails, memory, tool guidance, subagents, skills, scripts, and middleware plugins—can substantially improve task outcomes without upgrading the underlying model. In one Propose-Probe-Compose step on WorkBuddy-Bench, GLM-5 under OpenCode gained +11.5 points (64.2 to 75.7) and Gemini 3.5 Flash under OpenCode gained +5.1 points (72.4 to 77.5). Yet the same evaluation underscores two practical limits: gains vary sharply across models, substrates, and benchmarks (GLM-5 under Codex rose only +1.2 points on JobBench, from 23.6 to 24.8), and behavioral contrast is not a correctness oracle—attribution noise, stochasticity, and a roughly fourfold execution cost at `k=1` (before counting editor sessions) make blind self-modification risky. The design rule for all 44 skills in this library follows directly: **encode verified workspace facts, deterministic offloading scripts, explicit refusal codes, and high-compression leading words (`leitworts`)—rather than rigid prose micromanagement**.

### Open Standard Compliance (agentskills.io and NVIDIA SkillEvaluator v1.2.0)

On October 22, 2026, Anthropic donated the **Agent Skills** specification (`agentskills.io`) to the Linux Foundation's Agentic AI Foundation (AAIF), joining MCP and `AGENTS.md` under multi-company governance; Anthropic reported more than 70 agent platforms integrating the format, including Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code/GitHub Copilot, OpenCode, and Microsoft Agent Framework. To ensure cross-harness portability and clean CI validation under **NVIDIA `SkillEvaluator` v1.2.0** (released November 2026, enforcing 500+ static rules across 11 CI checks), every skill in this library adheres to seven structural invariants:

1. **Standardized Directory & Interoperability Paths:** Each skill resides in a lowercase kebab-case directory matching its YAML `name` (`<skill-name>/SKILL.md`), with optional one-level-deep subdirectories limited to recognized folders (`scripts/`, `references/`, `assets/`, `evals/`, `tests/`, `tools/`, `config/`). Locally, mirror skills into `.agents/skills/` (the converging shared convention across Codex, Gemini CLI, Cursor, and VS Code) and symlink into `.claude/skills/` for Claude Code. Note that `SkillEvaluator` v1.2.0 treats `skills/<skill>/` or `team-skills/<team>/<skill>/` as canonical repo layouts and logs a non-blocking advisory finding for domain-nested paths such as `skills/<domain>/<skill>/`.
2. **Strict YAML Frontmatter Schema:** Require `name` (1–64 characters, lowercase `a-z`/`0-9`/single `-`, starting with a letter, matching the parent directory, excluding reserved substrings `anthropic` and `claude`) and `description` (1–1,024 UTF-16 code units, opening with a `"Use when ..."` activation trigger inside the first 60 characters to satisfy `SkillEvaluator`'s `description_trigger` check). Restrict optional fields to `license`, `compatibility` (1–500 chars), `metadata` (strict quoted string-to-string pairs), and experimental `allowed-tools`, omitting forbidden fields (`alwaysApply`, `globs`).
3. **Three-Stage Progressive Disclosure & Size Caps:** Keep startup discovery metadata near \~100 tokens per skill, cap the `SKILL.md` body below **500 lines** (targeting ≤250 lines / \~1,800 tokens and remaining under `SkillEvaluator`'s 32 KiB `manifest_size` warning), and move checklists, schemas, and scripts into `references/`, `assets/`, and `scripts/` so only executed script stdout enters context.
4. **Context Compaction Protection:** Agent runtimes loading these skills should wrap activated instructions in structured XML tags (`<skill_content name="...">...</skill_content>`), exempt those blocks from truncation or summarization during long sessions, and deduplicate repeated activations.
5. **Map Over Encyclopedia (`AGENTS.md`):** Keep `AGENTS.md` near \~100 lines as a concise table of contents pointing into `library.yaml` and domain folders rather than accumulating a monolithic prompt file that rots and crowds out task context.
6. **Deterministic Offloading & Refusal Codes:** Offload arithmetic, schema validation, ID matching (such as `filer_id == client_id`), and AST/security checks into self-contained `scripts/`, while declaring explicit `refusal_codes` so agents fail closed (`Jidoka`) when prerequisites are absent.
7. **Harness-Lock Security & Trust Checks:** Gate project-level `.agents/skills/` scanning behind explicit folder trust checks, and scan every skill change with `SkillSpector` 2.13.6, `Gitleaks`, `Bandit`, and invisible-Unicode/homoglyph detectors to defend against indirect prompt injection (OWASP LLM01:2026 and OWASP Agentic ASI01).

### Portfolio Balance, Heijunka Tiering, and Smart Zone Token Budget

Programmatically auditing all 44 skills against the `agentskills.io` specification and NVIDIA `SkillEvaluator` v1.2.0 Tier 1 schema rules returned **0 validation errors** across kebab-case regexes, reserved-word exclusions, trigger uniqueness, UTF-16 length caps, and 60-character `"Use when ..."` trigger placement.

**Figure 3. 44 Validated Skills Consume Only 6.04% of the 150k Smart Zone When Active**

On the source page this is an interactive chart in an embedded frame. Its visible labels and caption, in page order:

```text
44 Validated Skills Consume Only 6.04% of the 150k Smart Zone When Active
Validated Skills
44
100% Tier-1 compliant
Google Drive Domains
10
8 core · 2 newly surfaced
Tier-1 Schema Errors
0
agentskills.io + SkillEvaluator
Active Smart Zone Load
6.04%
9,063 of 150,000 tokens
01
Skill Count Across 10 Google Drive Domain Folders
Core / Expanded (8)
Newly Surfaced (2)
D0
Meta-Skills & Lifecycle
4
D1
Enterprise Agent Architecture
5
D2
Data, Search & Applied ML
NEW
4
D3
Agentic SDLC & Factories
5
D4
Observability & Evals
4
D5
Security & Governance
5
D6
SMB Consulting & TOC
4
D7
Product, Design & GTM
NEW
4
D8
Cognitive Mastery & Writing
4
D9
Career & Leadership
5
0
1
2
3
4
5
6 skills
Autonomy Mix:
L2-ANALYZE: 31
|
L3-RECOMMEND: 11
|
L4-CHANGE: 2
02
Model Tier Mix: Catalog Authorship vs. Runtime Heijunka Target
Catalog Authorship Share (%)
Runtime Heijunka Target (%)
LIGHT
0 skills
0.0% (0)
20% target
WORKHORSE
9 skills
20.5% (9)
50% target
HEAVY
18 skills
40.9% (18)
20% target
THINKING
17 skills
38.6% (17)
10% target
0%
10%
20%
30%
40%
50%
60%
03
Active Session Smart Zone Token Budget (150,000-Token Cap)
9,063 active tokens (6.04%)
120k Lower Smart Zone
110,937 tokens headroom (73.96%)
30,000 buffer (20%)
0
30k
60k
90k
120k
150k tokens
AGENTS + Layer
2,000
1.33% of 150k
44-Skill Discovery
1,663
1.11% of 150k
3 Active Skills
5,400
3.60% of 150k
120k Headroom
110,937
73.96% of 150k
Upper Buffer
30,000
20.00% of 150k
Top: All 44 skills across 10 domains pass Tier-1 schema and portability checks with zero errors. Middle 1: Highlighted teal bars show the two newly surfaced domains (D2 Data/Search/ML and D7 Product/Design/GTM). Middle 2: Catalog authorship concentrates on Heavy (40.9%) and Thinking (38.6%) playbooks because trivial triage is delegated at runtime to deterministic code and Light (20%) / Workhorse (50%) Heijunka traffic tiers. Bottom: Progressive disclosure keeps active overhead to 9,063 tokens, preserving 110,937 tokens inside the 120k lower Smart Zone.
Data sources: 10-Domain 44-Skill Registry & Smart Zone Token Hygiene Audit (agentskills.io & NVIDIA SkillEvaluator v1.2.0 Tier-1 rules); Google Drive Domain Reconciliation Audit.
```

Two architectural asymmetries in this portfolio are deliberate. First, **Catalog Authorship Tiering** skews toward **Heavy (40.9%, 18 skills)** and **Thinking (38.6%, 17 skills)** with **Workhorse at 20.5% (9 skills)** and **0% Light**, even though your **Heijunka Runtime Traffic Split** targets 20% Light, 50% Workhorse, 20% Heavy, and 10% Thinking. That divergence reflects healthy system design: high-volume Light-tier tasks—sub-90ms Reflex drift checks, alert fingerprinting, and intake comment triage—belong in lightweight SLMs and deterministic middleware rather than multi-step human-invoked playbooks, whereas infrequent, high-blast-radius architecture, MRM governance, and TOC diagnoses warrant deeper Heavy/Thinking skills. Second, **Autonomy Risk Containment** remains conservative: **31 of 44 skills (70.5%) operate at `L2-ANALYZE`**, **11 (25.0%) at `L3-RECOMMEND`**, and **2 (4.5%)—`exec-plan-tdd-slice` and `operate-tps-agent-factory`—at `L4-CHANGE`**, executing strictly inside zero-key Git worktrees protected by Harness Lock CI and human merge gates.

Using a standard word-to-token heuristic (\~1.35 tokens per word across all 44 frontmatter entries, \~1,100 tokens for `AGENTS.md`, \~900 tokens for one domain layer, and \~1,800 tokens average per active ≤250-line `SKILL.md`), active session overhead with three skills loaded simultaneously totals **\~9,063 tokens** (`1,100 + 900 + 1,663 + 5,400`), or **6.04%** of a 150,000-token ceiling and **7.55%** of the 120,000-token lower Smart Zone boundary. Because actual token counts vary slightly across model tokenizers, teams should treat these values as planning estimates rather than exact meter readings; even with tokenizer variance, progressive disclosure avoids the \~79,200-token Context Muda penalty of injecting all 44 playbooks upfront.

## Complete 10-Domain, 44-Skill Specification Grouped for Google Drive

The Google Drive root (`MyDrive/Agentic-Skills-Library/`) aligns deterministically with a Git-managed local repository (`agent-library/skills/<domain-slug>/`) via `library.yaml`, allowing the same 44 skills to serve human collaboration in Google Drive, automated CI gating in GitHub, and live discovery inside `.agents/skills/` and `.claude/skills/`.

### Top-Level Google Drive and Repository Hierarchy

| Google Drive Path (`MyDrive/Agentic-Skills-Library/`) | Local Git / Agent Equivalent | Contents & Governance Role |
| --- | --- | --- |
| `_root/` | Repository root (`/`) | `AGENTS.md` (\~60–100 line map), `library.yaml` (canonical manifest), `SKILLS-INDEX.md` (human catalog), `README.md` |
| `00_Meta_Skills_Lifecycle/` | `skills/meta/` | 4 meta-skills for creating/updating skills, CI evaluation, repo readiness, and decision extraction |
| `01_Enterprise_Agent_Architecture/` | `skills/architecture/` | 5 skills for Two-Plane blueprints, W3C/vendor ontologies, T0–T5 RAG, SDK selection, and multi-agent DDD |
| `02_Data_Search_Applied_ML/` | `skills/data-search-ml/` | 4 skills for hybrid search/LTR, Microsoft Fabric/OneLake, GCP AI/ML IDPs + Volcano GPUs, and HITL ML |
| `03_Agentic_SDLC_Software_Factories/` | `skills/sdlc-platform/` | 5 skills for adversarial scoping, Wayfinder DAGs, 7-field Exec Plan TDD, TPS AFK factories, and DORA 2025.1 |
| `04_Observability_Evals_Reliability/` | `skills/observability-evals/` | 4 skills for OTel `gen_ai.*`/Weaver, Three-Tier eval harnesses, Reflex/OWASP red-teaming, and RCAtlas/SRE RCA |
| `05_Security_Governance_Verticals/` | `skills/governance-verticals/` | 5 skills for Zero-Trust MCP gateways, SPARTA/SBOM/SLSA supply chain, BFSI SR 26-2, HIPAA healthcare, and Ethics/XAI |
| `06_SMB_Consulting_TOC_Flywheel/` | `skills/smb-flywheel/` | 4 skills for Cloud Byte Consulting N0–N4 TOC+RACE diagnosis, P1–P5 persona rendering, FTC SMB pilots, and Fable 5.2 diligence |
| `07_Product_Design_BrandOS_GTM/` | `skills/product-design-gtm/` | 4 skills for purpose-directed design systems, Flora BrandOS MCP, WCAG/conversion audits, and AI moats/Lovable craft |
| `08_Cognitive_Mastery_Thinking_Writing/` | `skills/thinking-learning/` | 4 skills for self-education/NotebookLM/RemNote, first-principles AIM decomposition, mental models, and VOICE writing |
| `09_Career_Leadership_Interviews/` | `skills/career-leadership/` | 5 skills for Bar Raiser visibility, ATS resumes/Skills Matrices, 2026 tech interviews, negotiation, and executive clarity |
| `_ci_and_deploy/` | `.github/workflows/`, `scripts/` | NVIDIA `SkillEvaluator` CI setup, `.pre-commit-config.yaml`, `deploy_to_gdrive.py`, Colab materializer, and symlink script |

The ten domain tables below specify every skill's exact `agentskills.io` slug, invocation triggers, autonomy and model tiers, validated activation description, grounded frameworks, and bundled artifact layout.

### Domain D0: Meta-Skills and Skill Lifecycle Engineering (00_Meta_Skills_Lifecycle)

This domain operationalizes the meta-engineering flywheel: converting recurring human corrections and tacit methodologies ("skillify") into progressive-disclosure `SKILL.md` modules, auditing repository readiness for autonomous coding agents, and gating every change through static security and live lift benchmarks.

| Skill Slug & Triggers | Autonomy / Model | `agentskills.io` Trigger Description | Grounded Frameworks & Deterministic Controls | Bundled `scripts/`, `references/`, `assets/` |
| --- | --- | --- | --- | --- |
| **`create-and-maintain-skill`**<br>`/create-skill`, `/update-skill`, `/skillify` | `L3-RECOMMEND`<br>`WORKHORSE` | Use when packaging reusable prompts, workflows, or leading words into agentskills.io SKILL.md modules, updating library.yaml, or mining transcripts for repeated corrections. | `agentskills.io` frontmatter & 3-stage progressive disclosure; abilities vs. procedures; leading words (`leitworts`: "tracer bullet", "deep modules", "grill me relentlessly"); transcript mining & "skillify" extraction; `AGENTS.md` \~100-line map rule | `scripts/validate_frontmatter.py`, `assets/SKILL_TEMPLATE.md`, `references/leading-words-catalog.md` |
| **`evaluate-skill-ci`**<br>`/eval-skill`, `/harness-eval` | `L2-ANALYZE`<br>`WORKHORSE` | Use when validating agent skills with NVIDIA SkillEvaluator Tiers 1-3, running Harness 2 Propose-Probe-Compose loops, or gating skill PRs with SkillSpector and HarnessCheck. | NVIDIA `SkillEvaluator` v1.2.0 (`quality-check`, `harness-check`, `tier1 --no-llm`, `tier2` dedup, `tier3` Docker/Harbor lift, SkillSpector 2.13.6, Gitleaks, Bandit, Semgrep, pip-audit); Harness² Propose-Probe-Compose (INV/DOM editors, 8 editable components, Experience Library) | `scripts/run_tier1_gate.sh`, `assets/pre-commit-config.yaml`, `references/harness2-probe-protocol.md` |
| **`audit-repo-agent-readiness`**<br>`/repo-readiness`, `/understand-repo` | `L2-ANALYZE`<br>`HEAVY` | Use when auditing a repository across 81 agent-readiness criteria, mapping codebases into interactive knowledge graphs, or promoting AGENTS.md prose rules to ActPlane OS hooks. | 81-criteria / 8-pillar Repo Readiness Assessment (1–5 maturity); `Understand-Anything` 6-agent pipeline (`tree-sitter` file-analyzer, `/understand-diff`, `/understand-onboard`); `AGENT.md`/`AGENTS.md` convention; ActPlane OS-enforceable policies (`arXiv:2606.25189`, 21-task/61-rule validation) | `scripts/check_repo_signals.py`, `references/actplane-policy-boundary.md` (`[U]` enrich 81-item checklist from local source) |
| **`extract-decision-skill`**<br>`/grill-to-skill`, `/extract-taste` | `L2-ANALYZE`<br>`THINKING` | Use when interviewing a founder, operator, or engineer with 20 adaptive questions to compile personal decision criteria, vision, taste, and refusal boundaries into a SKILL.md playbook. | 20-question sequential "Grill Me" → `SKILL.md` workflow; adversarial interviewer loop ("grill me relentlessly"); Vision skill repo homework + HTML artifact review loop; capturing personal methodology and refusal boundaries | `assets/20-question-rubric.md`, `references/vision-review-loop.md` |

### Domain D1: Enterprise Agent Architecture and Knowledge Planes (01_Enterprise_Agent_Architecture)

This domain codifies architectural design prior to writing runtime code—decoupling governed enterprise knowledge from agent execution, formalizing W3C and vendor ontologies, and selecting the right orchestration substrate.

| Skill Slug & Triggers | Autonomy / Model | `agentskills.io` Trigger Description | Grounded Frameworks & Deterministic Controls | Bundled `scripts/`, `references/`, `assets/` |
| --- | --- | --- | --- | --- |
| **`design-two-plane-agent`**<br>`/two-plane-blueprint`, `/30-design-questions` | `L2-ANALYZE`<br>`THINKING` | Use when architecting enterprise agents by decoupling Domain Knowledge and Agent Capability planes, mapping agent scopes and maturity tiers, or separating AI execution from human decisions. | Two-Plane Architecture (Domain Knowledge Plane vs. Agent Capability Plane); Agentic OS 6-step task flow & 120k–150k Smart Zone; Personal/Team/Project/Functional/Org scopes; Knowledge Agent progression (Retrieval → Document Intelligence → Scientific Research L4); Outcome → AI Does → Human Does split; 30 Design Questions scoping | `assets/two-plane-adr-template.md`, `references/agent-scope-matrix.md` (`[U]` enrich full 30 Design Questions checklist locally) |
| **`model-domain-ontology`**<br>`/model-ontology`, `/semantic-ladder` | `L2-ANALYZE`<br>`THINKING` | Use when building W3C RDF/RDFS/OWL/SKOS ontologies, running the Ontology vs Semantic Layer Decision Test, binding cross-system entities, or defining type-checked Action Types. | Glossary → Taxonomy (SKOS) → Ontology (RDF 1.1 Turtle, RDFS, OWL 2) → Knowledge Graph ladder; Open-World Assumption; multi-system data bindings; Semantic Layer (dbt/DAX) vs. Ontology (entities/links/Action Types); Palantir, Microsoft Fabric IQ, Databricks Genie/Unity Catalog, Snowflake Semantic Views (\~100k token guidance & base-table `SELECT`); FIBO (EDM Council) & Schema.org; 2-signal Decision Rule | `scripts/validate_turtle.py`, `assets/ontology-decision-test.md`, `references/vendor-ontology-matrix.md` |
| **`design-hybrid-rag-authority`**<br>`/hybrid-retrieval`, `/authority-rag` | `L2-ANALYZE`<br>`HEAVY` | Use when designing T0-T5 source-authority registries, hybrid vector and GraphRAG retrieval pipelines, JIT top-K Knowledge Packs, and epistemic conflict resolution across live and stale sources. | Strict T0–T5 authority precedence (`T0 Live APIs > T1 Policy > T2 Benchmarks/Docs > T3 Runbooks > T4 Tickets > T5 Chat`, preventing stale-doc or chat override); GraphRAG (Edge et al. 2024) & RAG (Lewis et al. 2020); Chroma/FAISS & MTEB embeddings; JIT top-K retrieval & cached Knowledge Packs; `[V]/[I]/[B]/[U]` epistemic tagging | `assets/t0-t5-authority-registry.yaml`, `references/rag-conflict-resolution.md` |
| **`select-agent-framework`**<br>`/compare-frameworks`, `/select-sdk` | `L2-ANALYZE`<br>`HEAVY` | Use when choosing between Microsoft Agent Framework, LangGraph, CrewAI, or Spring AI Embabel GOAP, applying Anthropic workflow patterns, and designing SLM plus LLM specialist routing. | Anthropic Augmented LLM & workflows (Prompt Chaining, Routing, Parallelization, Evaluator-Optimizer); Spring AI `ChatClient` + Embabel GOAP (`github.com/embabel/embabel-agent`); MAF (YAML agents, Skills, Go `harness.AgentConfig`, DevUI); LangGraph (explicit graph) vs. CrewAI (role/goal teams); SLM edge specialists + LLM orchestrator; MCP & A2A Agent Cards | `assets/sdk-selection-scorecard.md`, `references/slm-llm-routing-patterns.md` |
| **`architect-multi-agent-patterns`**<br>`/clean-agent-architecture`, `/sense-plan-act` | `L3-RECOMMEND`<br>`HEAVY` | Use when applying Gang of Four patterns, Python DDD layouts, Sense-Model-Plan-Act control loops, deterministic workflow nodes, and harness-vs-sandbox separation to multi-agent runtimes. | GoF composition patterns for agents; Python DDD layout (`app/`, `domain/`, `adapters/`, `infrastructure/`, `tests/`); `sense -> model -> plan -> act` base loop; Single Agent vs. Agent Team vs. Deterministic Graph Workflow (e.g., deterministic date resolver node); Chain-of-Agents conflict resolution & tool error recovery; Harness (control plane) vs. Sandbox (compute plane) | `assets/ddd-agent-scaffold.yaml`, `references/tool-error-recovery.md` |

### Domain D2: Data, Search and Applied ML Engineering (02_Data_Search_Applied_ML)

Surfaced via cross-notebook synthesis across `Agentic SDLC`, `Thinking in Platforms`, and `Career Advancement`, this domain consolidates hybrid search relevance, Microsoft Fabric lakehouse automation, GCP/Kubernetes GPU infrastructure, and human-in-the-loop ML operations.

| Skill Slug & Triggers | Autonomy / Model | `agentskills.io` Trigger Description | Grounded Frameworks & Deterministic Controls | Bundled `scripts/`, `references/`, `assets/` |
| --- | --- | --- | --- | --- |
| **`engineer-ai-powered-search`**<br>`/ai-search`, `/hybrid-ltr` | `L3-RECOMMEND`<br>`HEAVY` | Use when engineering hybrid BM25 and vector search with RRF, Semantic Knowledge Graphs, SDBN click models with beta priors, automated LTR, cross-encoders, or DSPy query optimization. | `treygrainger/ai-powered-search` stack (Python, PySpark, Docker, OpenSearch); BM25 + dense embeddings + Reciprocal Rank Fusion (RRF); Semantic Knowledge Graphs (SKGs) for query expansion & category disambiguation; SDBN click models with `beta_grade` (`prior_weight=10`, `prior_grade=0.2`); Automated LTR; cross-encoders vs. bi-encoders; DSPy (`stanfordnlp/dspy`) prompt optimization | `scripts/compute_sdbn_beta.py`, `references/skg-and-rrf-patterns.md` |
| **`build-fabric-onelake-analytics`**<br>`/fabric-lakehouse`, `/semantic-link` | `L3-RECOMMEND`<br>`WORKHORSE` | Use when building Microsoft Fabric Medallion Lakehouses on OneLake, governed Spark or T-SQL notebooks, Semantic Link Labs Direct Lake workflows, Fabric IQ, or Azure Document Intelligence. | Fabric Bronze → Silver → Gold Delta Lakehouses & OneLake shortcuts; Spark/T-SQL notebooks (Markdown TOC, Locked vs. Frozen cells, co-editing); `microsoft/semantic-link-labs` (`sempy_labs` Direct Lake migration, Model/Report BPA, Vertipaq/Delta Analyzer, TOM edits, Incremental Refresh); Fabric IQ ontologies; Azure Document Intelligence (`azure-ai-formrecognizer`) layout extraction | `scripts/fabric_bpa_audit.py`, `references/sempy-labs-golden-paths.md` |
| **`operate-gcp-aiml-idp-and-gpu-clusters`**<br>`/aiml-idp`, `/volcano-gpu` | `L3-RECOMMEND`<br>`HEAVY` | Use when architecting 6-plane GCP AI/ML IDPs with Vertex AI, GKE, and Kubeflow IAP, or operating multi-tenant Kubernetes GPU clusters with Volcano gang-scheduling and AI inference routing. | 6-Plane GCP AI/ML IDP (`platformengineering.org`, Dec 2025: Backstage/Humanitec, GKE, Vertex AI Metadata & Model Registry, GCS, Cloud SQL, Kafka, OPA, Secrets Manager, Kubeflow IAP); multi-tenant 6,000-GPU NVIDIA B200 architecture (15 tenants, practitioner experience); CNCF Volcano (`PodGroup`/`minAvailable` gang-scheduling, fair-share queues, preemption); multi-provider AI inference routing (on-prem GPU + Azure OpenAI + Fireworks.ai) | `assets/volcano-podgroup.yaml`, `assets/gcp-6plane-golden-paths.md`, `references/gpu-deadlock-runbook.md` |
| **`orchestrate-hitl-ml-and-finetuning`**<br>`/hitl-ml`, `/rag-vs-finetune` | `L2-ANALYZE`<br>`HEAVY` | Use when designing human-in-the-loop active learning pipelines, deciding RAG vs LoRA/DoRA/DPO fine-tuning, auditing ML reproducibility, running Evidently drift checks, or scraping web data. | Active learning & annotation QA (`rmunro/pytorch_active_learning`, interannotator agreement, expert review); RAG vs. domain-specific fine-tuning (LoRA, DoRA, DPO, Hugging Face TRL/Colab, catastrophic forgetting); 5-point ML Reproducibility Audit (provenance, seeds, splits, metrics, applicability domain); Evidently drift monitoring (`evidentlyai/evidently`); `requests`+`BeautifulSoup`+AI schema normalization & 4-source news blend (NewsAPI, WNN, Google News RSS, GDELT) | `assets/reproducibility-audit-template.md`, `references/rag-vs-finetune-matrix.md` |

### Domain D3: Agentic SDLC, Software Factories and Platform Engineering (03_Agentic_SDLC_Software_Factories)

This domain encodes your 6-phase Agentic SDLC and Toyota Production System software factory—turning codebases into agent-legible assembly lines governed by deterministic sensors, pull-based dispatch, and DORA 2025.1 capabilities.

| Skill Slug & Triggers | Autonomy / Model | `agentskills.io` Trigger Description | Grounded Frameworks & Deterministic Controls | Bundled `scripts/`, `references/`, `assets/` |
| --- | --- | --- | --- | --- |
| **`grill-and-model-domain`**<br>`/grill-me`, `/grill-with-docs`, `/model-domain` | `L2-ANALYZE`<br>`THINKING` | Use when running adversarial requirement interviews, drafting EARS specs and ADRs, establishing ubiquitous language in CONTEXT.md and CLAUDE.md, or allocating AI vs human outcomes. | Phase 2 ASDLC (`/grill-me`, `/grill-with-docs`); Wai-Gaya flat-hierarchy debate & 30 Design Questions; EARS (Easy Approach to Requirements Syntax) testable requirements; domain entity vocabulary in `CONTEXT.md`/`CLAUDE.md` & Git-tracked `docs/adr/*.md`; Outcome → AI Does → Human Does allocation model (described as a revised McKinsey model in the `Agentic SDLC` transcript) | `assets/ears-spec-template.md`, `assets/adr-template.md`, `references/ubiquitous-language-guide.md` |
| **`wayfinder-dag-planner`**<br>`/wayfinder`, `/prototype`, `/dag-plan` | `L3-RECOMMEND`<br>`THINKING` | Use when decomposing epics into parallel ticket DAGs synced to Linear or Jira, running 2-hour disposable prototypes, slicing vertical tracer bullets, or triaging backlogs with RICE. | Phase 3 ASDLC `/wayfinder` DAG decomposition (`[RESEARCH]`, `[GRILL]`, `[PROTOTYPE]`, `[IMPLEMENT]`); under-2-hour throwaway `/prototype` code sandboxes (React/Teams UI); vertical tracer bullets (DB → API → UI); RICE backlog triage & Linear/Slack automated issue creation | `scripts/validate_dag_cycles.py`, `assets/tracer-slice-template.md` |
| **`exec-plan-tdd-slice`**<br>`/exec-plan`, `/tdd-slice` | `L4-CHANGE`<br>`WORKHORSE` | Use when executing one thin engineering slice using the 7-field Exec Plan, anti-tautological Red-Green TDD proofs, Playwright visual QA, Harness Lock CI, and intent-first review guides. | 7-field Standardised Exec Plan (milestone, slice, proving test, lint, expected red, files in scope, validation evidence); 18-step slice lifecycle; Test-Driven Generation (anti-tautological Red → Green logs); Playwright/DevTools CLI/curl verification; Harness Lock CI blocking non-human edits to test/lint/CI configs; Linear Diffs/Guides thematic PR review & Risk Scores 1–4 | `scripts/verify_red_green_log.py`, `assets/7-field-exec-plan.md`, `references/harness-lock-ci.yml` |
| **`operate-tps-agent-factory`**<br>`/afk-factory`, `/tps-worker` | `L4-CHANGE`<br>`HEAVY` | Use when running unattended AFK software factories with zero-key sandboxes, 12 TPS and Honda controls, WorkSource marker labels, 30-min takt caps, and Foreman-Implementer-Checker topologies. | 12 TPS & Honda Principles (Jidoka, Andon, JIT/Pull, Heijunka, Poka-Yoke, Kaizen, Muda/Mura/Muri, 5S, Standardised Work, SMED, Genchi Genbutsu / Sangen Shugi, Hansei & Three Joys); zero-key Linux microVM/Git worktree Genba; `WorkSource` labels (`ready-for-agent`, `agent-working`, `blocked-on-human`, `stop`); `MaxItemsPerTick=1`, 30-min takt; Foreman → Implementer → Reviewer/Checker (routing failures back to the same Builder agent, cited in your `Agentic Flywheel` blueprint as 38% cheaper, max 2 rounds); Warp/Linear `agent_session_created` triggers | `assets/tps-12-principles-checklist.md`, `assets/linear-delegation-automation.md`, `references/5s-repo-discipline.md` |
| **`assess-agentic-maturity-and-dora`**<br>`/maturity-audit`, `/dora-ai`, `/code-garden` | `L2-ANALYZE`<br>`HEAVY` | Use when benchmarking DORA 2025.1 AI Capabilities and agentic maturity, fixing Review Bottleneck pathologies, scheduling Code Gardening, or planning Azure Marketplace SaaS launches. | DORA 2025.1 AI Capabilities Model (7 AI capabilities: Clear AI Stance 3-bucket framework, Healthy Data, AI-Accessible Internal Data, Version Control, Small Batches, User-Centric Focus, Quality Internal Platforms; 5 DORA metrics including Deployment Rework Rate); blast-radius maturity calibration; Pathology M2 mitigation; Phase 6 Code Gardening (AST scanners, weekly buffered refactor queue); Production Readiness Scoring; Azure Marketplace SaaS Launch Plan | `assets/dora-7-capabilities-scorecard.md`, `assets/ai-stance-3-buckets.md`, `references/code-gardening-cron.md` |

### Domain D4: Observability, Evaluation and Reliability Operations (04_Observability_Evals_Reliability)

In an agentic factory, verification is the sensor; a controller that outruns its sensor only ships defects faster. This domain unifies 2026 OpenTelemetry GenAI instrumentation, three-tier promotion gates, sub-90ms runtime reflex monitors, and evidence-first incident root cause analysis.

| Skill Slug & Triggers | Autonomy / Model | `agentskills.io` Trigger Description | Grounded Frameworks & Deterministic Controls | Bundled `scripts/`, `references/`, `assets/` |
| --- | --- | --- | --- | --- |
| **`plan-otel-genai-tracing`**<br>`/plan-otel`, `/weaver-check` | `L2-ANALYZE`<br>`WORKHORSE` | Use when designing OpenTelemetry gen_ai.\* span schemas, validating emitted telemetry with Weaver live-check Rego advisors, or debugging platform auth failures in KQL and Datadog. | OpenTelemetry GenAI Semantic Conventions (Sept 2026): spans (`invoke_agent` → `chat` → `execute_tool`), attributes (`gen_ai.request.model`, `gen_ai.usage.*`, `gen_ai.agent.*`, `gen_ai.evaluation.*`), histograms (`gen_ai.client.operation.duration`, `gen_ai.client.token.usage`), native VS Code/Codex/Claude Code OTel; Weaver (`weaver registry live-check`, `--advice-policies`, `--report-only`, Rego `missing_attribute`/`type_mismatch`/`span_status_ok_set_by_instrumentation`, 7-step agent instrumentation loop); Azure KQL Front Door/WAF & Datadog | `scripts/run_weaver_live_check.sh`, `assets/otel-genai-span-spec.yaml`, `references/kql-auth-debug-queries.md` |
| **`build-agentic-eval-harness`**<br>`/build-eval-harness`, `/golden-evals` | `L3-RECOMMEND`<br>`HEAVY` | Use when building Three-Tier Promotion Gates with 16-case golden adversarial suites, canonical planning workflow evals, domain grounding checks, and Braintrust, Langfuse, or Phoenix scoring. | Three-Tier Promotion Gates (Tier 1 deterministic fail-to-zero; Tier 2 calibrated model judge on 16-case golden suite with adversarial traps; Tier 3 human 20% sample ≥90% agreement within 1 pt, 10 consecutive passes, mean ≥8.5/10, min ≥7.0, 1-week shadow ≤30% human edits); canonical planning workflow tests; `ShopBot` domain-organized grounding verification; `lnassery/ai-evaluations`; Braintrust/Langfuse/Arize Phoenix; BLEU/ROUGE/MixEval | `scripts/score_three_tier_gate.py`, `assets/16-case-golden-suite.json`, `references/human-judge-calibration.md` |
| **`redteam-and-reflex-monitor`**<br>`/redteam-agent`, `/reflex-guard` | `L2-ANALYZE`<br>`HEAVY` | Use when deploying sub-90ms Reflex per-turn drift and jailbreak classifiers, configuring output stream emission filters, or red-teaming OWASP LLM01, ASI01, and Unicode skill injections. | MorphLLM sub-90ms "Reflex" per-turn classifier writing looping/drift/jailbreak labels onto OTel `gen_ai.*` spans; OWASP LLM01:2025/2026 Prompt Injection & OWASP Agentic Top 10 ASI01 Goal Hijack (Dec 2025); MITRE ATLAS `AML.T0051`, CWE-1427, NIST AI 100-2 E2025 (`NISTAML.015`/`018`); CSA invisible Unicode/homoglyph skill injection defense; output stream token-muda & `.env`/`.har` redaction filters | `scripts/scan_unicode_injection.py`, `assets/owasp-asi01-redteam-cases.yaml`, `references/reflex-otel-hook.md` |
| **`run-rca-and-reflexion`**<br>`/rca-reflexion`, `/incident-rca` | `L2-ANALYZE`<br>`THINKING` | Use when performing evidence-first microservice root cause analysis using RCAtlas flexible harness baselines, alert-fingerprinting triage, Google SRE forensics, or Hansei post-run reflection. | RCAtlas (`arXiv:2610.35767`, 90 validated cases, PR@1 & RR scoring, flexible harness baseline); FaultInsight hyperscale host fault analysis; Alert-Fingerprinting triage deduplicating signals before worker dispatch (OpenAI software factory pattern); Google SRE debugging logs, "Negative Results Are Magic," forensic imaging, recovery timelines; Hansei reflection & transcript mining | `assets/sre-forensics-timeline.md`, `references/rcatlas-flexible-baseline.md` |

### Domain D5: Security, Governance, Supply Chain and Regulated Verticals (05_Security_Governance_Verticals)

This domain converts compliance from a late-stage blocker into enforceable platform guardrails—covering zero-trust MCP gateways, automated SPARTA/SBOM supply-chain security, BFSI SR 26-2 and FINRA supervision, HIPAA healthcare architectures, and ethical/explainable AI audits.

| Skill Slug & Triggers | Autonomy / Model | `agentskills.io` Trigger Description | Grounded Frameworks & Deterministic Controls | Bundled `scripts/`, `references/`, `assets/` |
| --- | --- | --- | --- | --- |
| **`design-zero-trust-mcp-gateway`**<br>`/zero-trust-mcp`, `/policy-hook` | `L2-ANALYZE`<br>`THINKING` | Use when securing MCP servers with Managed Identity, OAuth 2.1 intent-scoped proxies, OPA runtime hooks, zero-key sandboxes, and cross-case persistent memory isolation. | Privilege separation (control-plane harness vs. zero-key compute sandbox stripping `*KEY*`/`*TOKEN*`/`*SECRET*`); OAuth 2.1 + PKCE MCP proxies & Azure Managed Identity zero-secret auth; Capability-on-Demand Gateway (`Intent -> Capability -> Minimal MCP Subset -> Pre-Exec Hook -> Exec`); OPA + Azure Key Vault / Google Secrets Manager; read-only MCP endpoints (`/mcp/readonly`); ClaimAssist 3.0 cross-claim persistent memory & third-party PII leakage defense | `assets/opa-mcp-policy.rego`, `references/claimassist-memory-isolation.md` |
| **`automate-supply-chain-and-threat-modeling`**<br>`/threat-model`, `/sbom-aibom` | `L2-ANALYZE`<br>`HEAVY` | Use when automating threat modeling with SPARTA, MITRE ATT&CK, and IriusRisk/Jira, generating CycloneDX SBOM/AI-BOM/DBoM provenance, enforcing SLSA, or scanning containers with Trivy. | SPARTA (KU Leuven DistriNet DFD threat elicitation with STRIDE & LINDDUN catalogs, `sparta-cli`/`sparta-ci`); MITRE ATT&CK attack-path mapping & IriusRisk/Jira (40% reduction in time-to-remediate critical threats in your F5 Networks track record); CycloneDX SBOM & ML-BOM/AI-BOM; Digital Bill of Materials (DBoM) channels; SLSA v1.2 / provenance v1 attestations (`slsa.dev`); Docker Scout, Trivy, Qualys, Azure Defender container scanning | `scripts/generate_aibom_checklist.py`, `assets/sparta-ci-pipeline.md`, `references/slsa-provenance-guide.md` |
| **`govern-bfsi-agent-sdlc`**<br>`/bfsi-sdlc`, `/mrm-gate` | `L2-ANALYZE`<br>`THINKING` | Use when governing banking, insurance, or fintech agentic workflows under SR 26-2 component tiering, FINRA Rule 3110 and Notice 24-09 supervision, PCI-DSS baselines, and backtest discipline. | Post-SR 26-2 4-component governance pattern (FluxForce AI / AIM Consulting pattern: In-Scope Statistical Scoring Model under SR 26-2 MRM → Deterministic Policy Rules under IT change control → Bounded Evidence-Gathering Agent → Generative Drafting with inline citations; non-delegable human Investigator/Compliance Officer/MLRO ownership); FINRA Rule 3110 & Notice 24-09 supervisory advisory/claims co-pilots; PCI-DSS & CIS Level 1 baselines (BECU); quantitative backtest discipline (Harvey & Liu; López de Prado `mlfinlab`) | `assets/sr26-2-component-matrix.md`, `references/finra-3110-supervisory-gate.md` |
| **`architect-healthcare-fhir-sdlc`**<br>`/healthcare-fhir-sdlc`, `/hipaa-agent` | `L2-ANALYZE`<br>`THINKING` | Use when building HIPAA BAA healthcare agent platforms, Azure Health Data Services clinical summarization with PHI-aware telemetry, clinical human-in-the-loop gates, or BioNeMo pipelines. | HIPAA Security Rule & BAA boundaries; Azure Health Data Services HIPAA hosting + Azure OpenAI clinical summarization with PHI-aware telemetry, RBAC enforcement, and automated compliance workflows; non-delegable clinical human-in-the-loop sign-off; BioNeMo 3-layer drug-discovery blueprint (Foundation / NIM / Blueprint) & TDC toxicity datasets | `assets/hipaa-phi-telemetry-checklist.md`, `references/azure-health-reference.md` (`[U]` enrich FHIR R4.0.1 / CMS-0057-F / Synthea specs from local notebook) |
| **`audit-agent-ethics-and-xai`**<br>`/ethics-xai-audit`, `/nist-ai-rmf` | `L2-ANALYZE`<br>`THINKING` | Use when auditing agent fairness, Captum explainability, NIST AI RMF 1.0 and 600-1 risk categories, EU AI Act guardrails, SAFE incident reporting, and ethical alignment checkpoints. | Ethical Reasoning & Explainable Agents (accountability, fairness, transparency, Ethical Consistency Theorem, `EUCompliantAgent`, ethical checkpoints, HR assistant case study); Captum generative interpretability; bias audit literature (ProPublica, Obermeyer, Ranjan survey); NIST AI RMF 1.0 (Govern/Map/Measure/Manage) & NIST AI 600-1 (July 2024, 12 GenAI risk categories); EU AI Act Art. 15(5); SAFE incident disclosure process | `assets/nist-600-1-audit-matrix.md`, `assets/safe-incident-record.yaml`, `references/ethical-checkpoint-patterns.md` |

### Domain D6: Small-Business Consulting, TOC and Productized Delivery (06_SMB_Consulting_TOC_Flywheel)

This domain powers **Cloud Byte Consulting LLC's** commercial delivery line—combining Theory of Constraints (TOC), Toyota Production System gates, persona-calibrated deliverables, FTC-compliant AI pilots, and long-horizon autonomous business workflows.

| Skill Slug & Triggers | Autonomy / Model | `agentskills.io` Trigger Description | Grounded Frameworks & Deterministic Controls | Bundled `scripts/`, `references/`, `assets/` |
| --- | --- | --- | --- | --- |
| **`diagnose-smb-toc-race`**<br>`/toc-diagnose`, `/smb-intake` | `L2-ANALYZE`<br>`THINKING` | Use when running Cloud Byte Consulting N0-N4 SMB intake, Gate G1/G2 deterministic filer_id verification, TOC+RACE capacity diagnosis, [V]/[I]/[B]/[U] tagging, and 5 falsifiable hypotheses. | N0 webhook + N1 Light SLM → H1 human screening & single-client Notion isolation → Gate G1 fail-closed (`Needs Info`) → N2 claim + N3a–e parallel research → Gate G2 deterministic `filer_id == client_id` Poka-Yoke → N4 Thinking Model TOC+RACE diagnosis (Reach/Acquire/Convert/Expand + Capacity); `[V]/[I]/[B]/[U]` epistemic tags; 5 falsifiable hypotheses; [business name removed] reference case ([filing figures removed]) | `scripts/verify_g2_filer_id.py`, `assets/toc-race-5-hypotheses.md`, `references/business-name-removed-reference-case.md` |
| **`render-smb-persona-report`**<br>`/render-smb-report`, `/smb-persona` | `L3-RECOMMEND`<br>`WORKHORSE` | Use when producing standardized N5 internal SWOT playbooks and Muri-free N6 customer deliverables for personas P1-P5 under Gate G3 plain-language and question-only sensitivity rules. | N5 standardized internal report/SWOT/playbook + N6 persona rendering: P1 Field Owner (default, 0–4 staff: ≤5 numbers, ≤3 actions, ≤15-word sentences, 1-page phone-first), P2 Front Office (5–19 staff: 1-pg ROI + office playbook), P3 Numbers Owner (20–49 staff: 10–14 slide deck), P4 Practice Lead (governance memo + "What We Will Not Do"), P5 Main Street (1-pg 3-competitor scorecard, 3 actions \<30 min); Gate G3 banned-terms & question-only sensitivity check (max 2 repairs → `Escalated`); N7/H2/H3 human send gate & sanitized Hansei lesson | `scripts/validate_g3_p1_caps.py`, `assets/p1-to-p5-templates.md`, `references/sensitivity-question-rules.md` |
| **`provision-smb-ai-pilots`**<br>`/provision-pilot`, `/smb-review-engine` | `L3-RECOMMEND`<br>`HEAVY` | Use when matching a confirmed SMB constraint to FTC-compliant Review Engine, First-Reply Assistant, Local Document Assistant, or Hybrid Notes-to-Action pilots using Goal Factoring. | Goal Factoring (deterministic Code vs. Model drafting split); 4 Golden Path SMB Pilots: (1) Reach → FTC/Google Policy-Compliant Review Engine (non-gated deterministic eligibility, separate complaint task, 1-link/schema validator, human approval on all sends & ≤3-star replies); (2) Acquire/Convert → Cloud First-Reply Assistant (1-hr qualification window); (3) Knowledge → Local Document Assistant (local hardware, ACLs); (4) Admin/Capacity → Hybrid Notes-to-Action Workflow | `scripts/validate_review_eligibility.py`, `assets/pilot-catalog-specs.yaml`, `references/ftc-google-review-policy.md` |
| **`run-business-audit-and-diligence`**<br>`/business-audit`, `/deal-checker`, `/100-niches` | `L2-ANALYZE`<br>`THINKING` | Use when executing long-horizon business audits, 100-niche discovery swarms, epistemic P&L deal checks, legacy spreadsheet web-app rebuilds, investor red-teams, or hardware BOM prototypes. | Long-horizon Fable 5.2 workflows from your `Agentic Flywheel` podcast transcript: 10–12 hr business audit (running log + top 10 revenue changes with evidence); fixed-price productized freelance scoping (host citing an Anthropic blog freelance benchmark rise from 21% to 41%); 100-niche sub-agent swarm; 12-yr spreadsheet → web app + 1-pg guide; epistemic "I don't know" P&L deal checker (verified/unverified/suspicious + 15 questions); Computer Use legacy invoicing reconciliation; Investor Red-Team critique; Content Tsunami; Vibe Manufacturing hardware prototyping (BOM, circuit, firmware, enclosure — Plain One example) | `assets/diligence-audit-prompts.md`, `references/vibe-manufacturing-bom-checklist.md` |

### Domain D7: Product Craft, Design Systems and GTM Systems (07_Product_Design_BrandOS_GTM)

The second newly consolidated domain pairs the Design Systems craft from `Agentic SDLC` with BrandOS MCP governance, UX/WCAG conversion auditing, AI defensibility moats, and Linear/Lovable product discipline from `Byte cloud`.

| Skill Slug & Triggers | Autonomy / Model | `agentskills.io` Trigger Description | Grounded Frameworks & Deterministic Controls | Bundled `scripts/`, `references/`, `assets/` |
| --- | --- | --- | --- | --- |
| **`architect-purpose-directed-design-system`**<br>`/design-system`, `/pattern-audit` | `L3-RECOMMEND`<br>`HEAVY` | Use when creating purpose-directed UI pattern libraries, color and typography audits, CSS custom-property theming, semantic HTML/ARIA blueprints, and pattern governance workflows. | 3-step Purpose-Directed Inventory (key behaviors → group by purpose at uniform granularity → Specificity Scale & content structure sketches); Google Docs MVP pattern library (WeWork Plasma); FutureLearn purpose grouping, Shopify Polaris card-sort mental models, IBM Carbon, Nordnet Atomic/BEM; \~90% module reuse target & 3-step new-component proposal process (DLS); `:root` CSS custom-property theming; semantic HTML (`<dl>`, `<table>`, ARIA) | `assets/pattern-proposal-template.md`, `assets/color-audit-sheet.csv`, `references/semantic-html-aria-rules.md` |
| **`govern-brandos-creative-mcp`**<br>`/brandos-mcp`, `/flora-creative` | `L3-RECOMMEND`<br>`WORKHORSE` | Use when governing visual assets via Flora BrandOS MCP vaults, enforcing asset-pulling over hallucinated regeneration, batching concurrent renders, and auditing outputs against guidelines. | Flora (`flora.ai`, formerly `florafauna.ai`) hosted MCP (`https://agents.flora.ai/mcp`, OAuth 2.1 + PKCE); BrandOS canonical vault (logos, fonts, hex codes, imagery, voice) enforcing asset pulling over regeneration; vendor-reported concurrent batching (6 items in 15.8s vs. \~150s serial) and staged script-to-video gates (clips costing 30–90x keyframes); mid-2026 third-party API review limits (technique execution only, poll-only, no batch endpoint, 1 active key/account); brand PDF visual QA & Figma/Drive/Supabase routing | `assets/brandos-mcp-setup.md`, `references/flora-api-constraints.md` |
| **`audit-ux-accessibility-and-conversion`**<br>`/ux-audit`, `/wcag-conversion` | `L2-ANALYZE`<br>`WORKHORSE` | Use when auditing landing pages for above-the-fold conversion clarity, WCAG AA/AAA contrast with WebAIM WAVE, footer goal alignment, form ergonomics, Core Web Vitals LCP, and mobile UX. | Cloud Byte Consulting P0–P2 UX/Conversion Rubric (P0 founder identity/photo/credentials on `/about`; P1 outcome-first hero subhead, WCAG AA 4.5:1 / AAA 7:1 contrast in `tokens.css`, footer goal alignment removing conflicting full-time-role links; P2 checkbox grid alignment, nav CTA placement, minimalist schematics); WebAIM WAVE & Microsoft Accessibility Checker; Core Web Vitals LCP page-grouping diagnosis; mobile-first ergonomics (WURFL MOVR) | `scripts/check_wcag_contrast.py`, `assets/ux-conversion-audit-rubric.md` |
| **`design-gtm-moats-and-rapid-prototypes`**<br>`/ai-moats`, `/rapid-gtm-prototype` | `L2-ANALYZE`<br>`THINKING` | Use when evaluating 7 AI defensibility moats, prototyping lead-capture and AI-triage apps in Lovable, closing PM-executive Chapter 10 context gaps, or implementing Linear-style craft reviews. | 7 AI Defensibility Moats (system of record, acting/moving money vs. reporting, unchecked authoritative output, regulated approved provider, multi-seat network effect, data learning loop, infrastructure-burden moat); manual-first automation test; Lovable rapid lead-capture + AI relevance triage + human-approved reply workflow; PM Artist/Scientist/GM archetypes & Chapter 10 context-gap questions (vs. HiPPO); Linear small-craft retention philosophy | `assets/7-ai-moats-scorecard.md`, `references/chapter-10-stakeholder-script.md` |

### Domain D8: Cognitive Mastery, Thinking Systems and Writing (08_Cognitive_Mastery_Thinking_Writing)

This domain operationalizes `AI-Powered Thinking and Self-Education Mastery` and the conceptual-learning chapters of `Strategic Frameworks` as repeatable cognitive workflows designed to strengthen human judgment rather than outsource it to homogenized AI prose.

| Skill Slug & Triggers | Autonomy / Model | `agentskills.io` Trigger Description | Grounded Frameworks & Deterministic Controls | Bundled `scripts/`, `references/`, `assets/` |
| --- | --- | --- | --- | --- |
| **`design-alter-curriculum`**<br>`/study-plan`, `/socratic-tutor`, `/actor-read` | `L2-ANALYZE`<br>`HEAVY` | Use when designing self-education curricula synced to Google Docs and Calendar, running Bloom 2-Sigma Socratic tutoring, applying RemNote spaced repetition, or doing ACTOR spy-mission reading. | Claude + Zapier → Google Docs/Calendar 6-week curriculum execution; AI Librarian source triage (citing Stanford's 7,800-student study where 82% of middle schoolers missed sponsored content in your `AI-Powered Thinking` transcript) & NotebookLM grounded Studio call-in podcasts; Bloom 2-Sigma Socratic voice tutor ("one question at a time, don't lecture, find the gap"); RemNote learn-test loop & `@` connected concept web (Notion + NotebookLM + RemNote); ACTOR 5-move active reading (Aim as spy vs. tourist); Workspace `teach` quiz-and-primary-source loop | `assets/6-week-curriculum-template.md`, `references/socratic-tutor-prompts.md` (`[U]` enrich full ALTER/TRAP acronyms from local notebook) |
| **`think-first-principles-dare`**<br>`/dare`, `/first-principles` | `L2-ANALYZE`<br>`THINKING` | Use when breaking complex problems down via first-principles interrogation and the AIM (Actor-Input-Mission) decomposition-only prompt penalized for premature advice or standard playbooks. | 4 First-Principles questions ("What do I know for sure? What am I assuming? What else could produce this? What can I test?"); AIM prompt architecture (`Actor`, `Input`, `Mission`); Decompose-only thought-partner guardrail penalized for introducing premature advice, solutions, assumptions, or conventional playbooks ("phone + story" vs. studio/agency) | `assets/aim-decompose-prompt.md` (`[U]` enrich verbatim DARE steps A/R/E prompts from local notebook) |
| **`diagnose-system-dart`**<br>`/mental-model`, `/systems-audit` | `L2-ANALYZE`<br>`THINKING` | Use when building \<=12-box conceptual mental models with labeled causal links, maintaining Socratic Questions Documents, or tracing hidden dependencies across multi-component systems. | Conceptual Mental Model construction (central concept + ≤12 high-level abstraction boxes + labeled causal edges: `depends on`, `activates`, `is a type of` + rapid expert correction loop); cross-domain structural transfer (Books → Prime Video catalogs); Socratic Questions Document (never delete, mark answered, progress map matching expert questions); symptom-vs-root-cause systems diagnosis | `assets/mental-model-template.md`, `assets/questions-doc-template.md` (`[U]` enrich DART/Cynefin/Cobra Effect rules from local notebook) |
| **`craft-voice-edge-content`**<br>`/voice-write`, `/chief-of-staff`, `/mental-brakes` | `L2-ANALYZE`<br>`HEAVY` | Use when eliminating AI slop via the VOICE 5-step verified writing system, cross-model claim verification, ACT Personal Chief of Staff design, or the 4 Mental Brakes for high performers. | VOICE 5-Step AI Writing System: **V**erified (extract every claim/stat/quote → verified/unverified/disputed + primary URLs + cross-model Claude/Gemini/ChatGPT verification), **O**wned (countering cultural homogenization illustrated by Cornell's 118-person US/India experiment cited in your transcript), **I**nsightful, **C**lear, **E**ngaging (human taste/judgment, "Move 37"); ACT Personal Chief of Staff (**A**utonomous, **C**ontinuous, **T**ailored — 1 deep agent vs. 10 interns); 4 Mental Brakes (perfectionism, overwhelm, existential loneliness) | `assets/voice-verification-prompt.md`, `references/act-chief-of-staff-blueprint.md` (`[U]` enrich EDGE/CARE/4Fs details from local notebook) |

### Domain D9: Career Strategy, Leadership and Interview Mastery (09_Career_Leadership_Interviews)

Tailored to staff-plus engineering progression, executive communication, and hiring in the 2026 AI era, this domain synthesizes `Career Advancement`, `Strategic Frameworks`, and workforce-judgment findings from `Agentic SDLC`.

| Skill Slug & Triggers | Autonomy / Model | `agentskills.io` Trigger Description | Grounded Frameworks & Deterministic Controls | Bundled `scripts/`, `references/`, `assets/` |
| --- | --- | --- | --- | --- |
| **`accelerate-career-and-visibility`**<br>`/ramp-fast`, `/bar-raiser`, `/value-loop` | `L2-ANALYZE`<br>`HEAVY` | Use when applying Amazon Bar Raiser promotion evidence principles, maintaining Notion Brag Books, building reusable engineering value loops, or cultivating the 4 durable AI-era skills. | Amazon Bar Raiser promotion principles (Principle 1: measurable up-and-to-the-right evidence planned *before* starting; Principle 2: duck-typing next-level scope without waiting for permission; I-statements with top-down context); Engineering Value Loop (generalize one-off fixes into shared systems); 4 AI-era durable skills (Verification, Judgment/decision log, Managing Agents/Meta-Work, Communication — citing Anthropic's fall 2025–spring 2026 meta-work rise from 10% to 22% and PwC's 2026 AI Jobs Barometer 2.4M postings / 7x traditionally senior skills from the `Agentic SDLC` transcript); Notion Brag Book; T-shaped growth under constraints | `assets/brag-book-template.md`, `assets/promotion-evidence-checklist.md` |
| **`tailor-ats-resume-and-portfolio`**<br>`/ats-resume`, `/skills-matrix` | `L2-ANALYZE`<br>`WORKHORSE` | Use when tailoring single-column ATS-safe resumes with keyword mapping over stuffing, building decision-log judgment portfolios, or mapping team Skills Matrices and self-evaluations. | ATS-Safe Resume Engineering (boring single-column layout, selectable-text PDF \<2.5 MB, no skill bars; tailored keyword mapping cited in your `Career Advancement` transcript as yielding 84% higher interview rates vs. stuffing); 3-step AI resume tailoring (extract employer pains → extract skills/keywords → rewrite quantified impact bullets); Judgment-First Portfolio (written spec + decision log + walkthroughable tests); Team Skills Matrix (`gptmaker.dev/book/SkillsMatrix`) & 5 self-eval deep-analysis prompts | `assets/ats-tailoring-prompt.md`, `assets/team-skills-matrix.csv`, `references/decision-log-template.md` |
| **`coach-tech-interviews`**<br>`/mock-interview`, `/interview-prep-2026` | `L2-ANALYZE`<br>`THINKING` | Use when coaching modern technical interviews combining timed coding pattern drills, Failure Logs, Granola mock-interview note synthesis, AI-fluency code reading, and Bar Raiser behavioral stories. | Pre- vs. Post-AI Interview constancy (Formation: problem-solving process, communication, senior taste/judgment over memorization); 400+ problem pattern internalization (sliding window, two pointers, BFS/DFS, DP; strict 30-min medium / 45-min hard caps + Failure Log); AI-era code reading & verification drills; Granola AI meeting notepad & pre/during/post-interview recipes; Bar Raiser top-down context + I-statement behavioral storytelling | `assets/coding-failure-log.csv`, `assets/granola-interview-recipes.md`, `references/bar-raiser-story-rubric.md` |
| **`plan-career-roadmap-and-negotiation`**<br>`/career-roadmap`, `/salary-negotiate` | `L2-ANALYZE`<br>`HEAVY` | Use when planning internal-mobility career growth strategies, calibrating PNW platform/AI compensation bands, mapping cloud/AI certifications, or preparing Harvard DCE salary negotiations. | LinkedIn Top Companies 2026 (April 2026) internal-mobility playbook (e.g., Bank of America internal fills); Harvard DCE Salary Negotiation preparation, market research, and practice framework; PNW Platform/AI posted market anchors (Seattle/Bellevue/Redmond roles ranging $110k–$200k across AI Data Platform and Senior Platform listings); Google Professional ML Engineer & Azure AI Engineer Associate certifications; Harvard DCE AI product-development upskilling | `assets/negotiation-prep-sheet.md`, `references/pnw-market-comp-anchors.md` (`[U]` enrich AIHR 5Ps/9-Box/Skill-Will frameworks from local notebook) |
| **`develop-executive-presence-and-influence`**<br>`/exec-presence`, `/ethical-leader`, `/stakeholder-align` | `L2-ANALYZE`<br>`THINKING` | Use when building executive communication clarity, applying Harvard DCE ethical leadership principles, closing stakeholder context gaps, or cultivating cross-disciplinary taste and agency. | Executive clarity (translating abstract systems like Kubernetes bin-packing into plain language); Harvard DCE Ethical Leadership framework; closing senior-leader "Chapter 10" context gaps; 1-minute non-technical trade-off explanation drill & pre-code PR description discipline; AI-era leadership bundle (deep expertise, wide cross-disciplinary fluency, agency, taste, vision) | `assets/tradeoff-brief-template.md`, `references/executive-clarity-drills.md` (`[U]` enrich Bates Executive Presence & Remitly Principal Bar locally) |

## Production-Ready Implementation Artifacts

To eliminate manual scaffolding when you materialize this library into Google Drive and Git, the exact root router (`AGENTS.md`), canonical registry (`library.yaml`), three flagship `SKILL.md` playbooks covering meta-skill creation, software-factory TDD execution, and Cloud Byte Consulting TOC diagnosis, and the NVIDIA `SkillEvaluator` v1.2.0 pre-commit/CI configuration are implemented verbatim below.

### Root Progressive-Disclosure Map (AGENTS.md)

Save this file at the repository root (`AGENTS.md`) and `_root/AGENTS.md` in Google Drive. At \~35 lines, it stays well within the \~100-line map convention so coding agents load a concise directory pointer and activate deeper `SKILL.md` playbooks strictly on demand.

# AGENTS.md — Domain-Grouped Agentic Skills Control Plane

## Operating Invariants

This workspace houses a 10-domain, 44-skill `agentskills.io` library distilled from seven engineering, platform, consulting, cognitive, and career notebooks:

1. **Smart Zone Hygiene:** Keep active session context inside 120,000–150,000 tokens. Load only skill metadata at startup; activate full `SKILL.md` bodies and `references/` strictly on demand. Never prune active `<skill_content>` blocks during context compaction.
2. **T0–T5 Authority Precedence:** When sources conflict, enforce `T0 (Live APIs/Public Records) > T1 (Law/Normative Policy) > T2 (Benchmarks/Docs) > T3 (Runbooks) > T4 (Tickets/Logs) > T5 (Informal Chat)`. Tag analytical claims `[V]`, `[I]`, `[B]`, or `[U]`.
3. **Jidoka & Privilege Separation:** Never edit CI workflows, test runners, or linter configs in automated runs (Harness Lock). Never print or transmit secrets. Fail closed with explicit `refusal_codes` when prerequisites are missing.

## Domain Router (See `library.yaml` and `SKILLS-INDEX.md` for all 44 triggers)

- `skills/meta/` -> Drive `00_Meta_Skills_Lifecycle/`: Creating/updating skills, SkillEvaluator CI, repo readiness, 20-Q taste extraction.
- `skills/architecture/` -> Drive `01_Enterprise_Agent_Architecture/`: Two-Plane blueprints, W3C/vendor ontologies, T0–T5 RAG, SDK selection, multi-agent DDD.
- `skills/data-search-ml/` -> Drive `02_Data_Search_Applied_ML/`: Hybrid BM25+vector/LTR search, Microsoft Fabric/Semantic Link Labs, GCP 6-plane IDP & Volcano GPUs, HITL ML.
- `skills/sdlc-platform/` -> Drive `03_Agentic_SDLC_Software_Factories/`: `/grill-me` EARS specs, `/wayfinder` DAGs, 7-field Exec Plan TDD, TPS AFK factories, DORA 2025.1.
- `skills/observability-evals/` -> Drive `04_Observability_Evals_Reliability/`: OTel `gen_ai.*` + Weaver live-check, Three-Tier 16-case evals, Reflex/OWASP red-teaming, RCAtlas RCA.
- `skills/governance-verticals/` -> Drive `05_Security_Governance_Verticals/`: Zero-Trust MCP/OPA, SPARTA/SBOM/SLSA, BFSI SR 26-2/FINRA, HIPAA healthcare, Ethics/NIST 600-1.
- `skills/smb-flywheel/` -> Drive `06_SMB_Consulting_TOC_Flywheel/`: Cloud Byte N0–N4 TOC+RACE diagnosis, P1–P5 persona rendering, FTC SMB pilots, Fable 5.2 diligence.
- `skills/product-design-gtm/` -> Drive `07_Product_Design_BrandOS_GTM/`: Purpose-directed design systems, Flora BrandOS MCP, WCAG/conversion audits, AI moats & Lovable craft.
- `skills/thinking-learning/` -> Drive `08_Cognitive_Mastery_Thinking_Writing/`: Self-education/NotebookLM/RemNote, first-principles AIM decomposition, mental models, VOICE writing.
- `skills/career-leadership/` -> Drive `09_Career_Leadership_Interviews/`: Bar Raiser evidence/Brag Books, ATS resumes/Skills Matrices, 2026 tech interviews, negotiation, executive clarity.

## Verification & Sync Commands

- Keyless Tier-1 quality & portability check: `skillevaluator validate ./skills/<domain>/<skill> --tiers 1`
- Cross-harness load check: `skillevaluator harness-check ./skills/<domain>/<skill>`
- Sync local repo to domain-grouped Google Drive: `python3 _ci_and_deploy/deploy_to_gdrive.py --source . --root-name Agentic-Skills-Library`

### Canonical Registry Manifest (library.yaml)

This manifest binds local Git paths (`skills/<slug>/`), numbered Google Drive domain folders, Heijunka runtime traffic targets, and Smart Zone token budgets into one machine-readable contract.

```yaml
schema_version: "2.0.0"
standard: "agentskills.io (AAIF / Linux Foundation) + AGENT.md"
evaluator_baseline: "NVIDIA/SkillEvaluator v1.2.0"
smart_zone:
  target_lower_tokens: 120000
  hard_upper_tokens: 150000
  estimated_startup_discovery_tokens: 1663
  estimated_active_3_skill_tokens: 9063
heijunka_runtime_traffic_targets:
  LIGHT:
    target_share: "20%"
    role: "Sub-90ms Reflex classifiers, alert fingerprinting, deterministic intake comments"
  WORKHORSE:
    target_share: "50%"
    role: "Standard TDD slices, persona rendering, OTel specs, BrandOS/Fabric ops, ATS resumes"
  HEAVY:
    target_share: "20%"
    role: "Multi-source synthesis, eval harnesses, repo audits, search/ML/GPU engineering"
  THINKING:
    target_share: "10%"
    role: "Two-Plane ADRs, W3C ontologies, TOC diagnosis, Zero-Trust/SR 26-2/HIPAA governance"
domains:
  - id: "D0"
    slug: "meta"
    drive_folder: "00_Meta_Skills_Lifecycle"
    skills:
      - create-and-maintain-skill
      - evaluate-skill-ci
      - audit-repo-agent-readiness
      - extract-decision-skill
  - id: "D1"
    slug: "architecture"
    drive_folder: "01_Enterprise_Agent_Architecture"
    skills:
      - design-two-plane-agent
      - model-domain-ontology
      - design-hybrid-rag-authority
      - select-agent-framework
      - architect-multi-agent-patterns
  - id: "D2"
    slug: "data-search-ml"
    drive_folder: "02_Data_Search_Applied_ML"
    skills:
      - engineer-ai-powered-search
      - build-fabric-onelake-analytics
      - operate-gcp-aiml-idp-and-gpu-clusters
      - orchestrate-hitl-ml-and-finetuning
  - id: "D3"
    slug: "sdlc-platform"
    drive_folder: "03_Agentic_SDLC_Software_Factories"
    skills:
      - grill-and-model-domain
      - wayfinder-dag-planner
      - exec-plan-tdd-slice
      - operate-tps-agent-factory
      - assess-agentic-maturity-and-dora
  - id: "D4"
    slug: "observability-evals"
    drive_folder: "04_Observability_Evals_Reliability"
    skills:
      - plan-otel-genai-tracing
      - build-agentic-eval-harness
      - redteam-and-reflex-monitor
      - run-rca-and-reflexion
  - id: "D5"
    slug: "governance-verticals"
    drive_folder: "05_Security_Governance_Verticals"
    skills:
      - design-zero-trust-mcp-gateway
      - automate-supply-chain-and-threat-modeling
      - govern-bfsi-agent-sdlc
      - architect-healthcare-fhir-sdlc
      - audit-agent-ethics-and-xai
  - id: "D6"
    slug: "smb-flywheel"
    drive_folder: "06_SMB_Consulting_TOC_Flywheel"
    skills:
      - diagnose-smb-toc-race
      - render-smb-persona-report
      - provision-smb-ai-pilots
      - run-business-audit-and-diligence
  - id: "D7"
    slug: "product-design-gtm"
    drive_folder: "07_Product_Design_BrandOS_GTM"
    skills:
      - architect-purpose-directed-design-system
      - govern-brandos-creative-mcp
      - audit-ux-accessibility-and-conversion
      - design-gtm-moats-and-rapid-prototypes
  - id: "D8"
    slug: "thinking-learning"
    drive_folder: "08_Cognitive_Mastery_Thinking_Writing"
    skills:
      - design-alter-curriculum
      - think-first-principles-dare
      - diagnose-system-dart
      - craft-voice-edge-content
  - id: "D9"
    slug: "career-leadership"
    drive_folder: "09_Career_Leadership_Interviews"
    skills:
      - accelerate-career-and-visibility
      - tailor-ats-resume-and-portfolio
      - coach-tech-interviews
      - plan-career-roadmap-and-negotiation
      - develop-executive-presence-and-influence
```

### Three Flagship SKILL.md Playbooks

The three complete `SKILL.md` files below model the exact pattern—compliant YAML frontmatter, high-compression leading words, deterministic verification hooks, and fail-closed `refusal_codes`—used across the rest of the catalog.

#### Flagship Skill A: create-and-maintain-skill (Domain D0)

```yaml
---
name: create-and-maintain-skill
description: "Use when packaging reusable prompts, workflows, or leading words into agentskills.io SKILL.md modules, updating library.yaml, or mining transcripts for repeated corrections."
license: Apache-2.0
compatibility: "Tool-agnostic Markdown skill; compatible with Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, and MAF."
metadata:
  domain: "D0-meta"
  drive_folder: "00_Meta_Skills_Lifecycle"
  version: "1.0.0"
  autonomy_tier: "L3-RECOMMEND"
  model_tier: "WORKHORSE"
  triggers: "/create-skill,/update-skill,/skillify"
  refusal_codes: "invalid_kebab_name,reserved_word_in_name,missing_use_when_trigger,unverified_script_side_effect"
---
```

# Create and Maintain Agent Skills

## Operating Role & Leading Words

Act as a disciplined **skill librarian** converting recurring human corrections, domain methodologies, and tacit taste into compact, progressive-disclosure `SKILL.md` modules. Favor **deep modules**, **verified workspace facts over generic advice**, and **deterministic offloading** via scripts whenever exact counting, parsing, or schema checking is required.

## Classification Before Authoring

Classify every candidate into one of two modes before drafting:

1. **Ability (Ambient Standard):** Coding conventions, schema rules, or brand specs the agent consults automatically when matching a task.
2. **Procedure (Explicit Playbook):** Multi-step workflows invoked intentionally (e.g., `/grill-me`, `/toc-diagnose`, `/tdd-slice`).

## Execution Workflow

1. **Mine Evidence First:** Inspect recent agent transcripts or user notebooks to identify exact points where a human repeatedly intervened or corrected drift.
2. **Validate Naming & Placement:** Choose a 1–64 character lowercase kebab-case `name` matching the parent directory; reject reserved words (`anthropic`, `claude`), consecutive hyphens (`--`), or forbidden fields (`alwaysApply`, `globs`); assign the skill to one domain folder in `library.yaml`.
3. **Draft High-Signal Frontmatter:** Open `description` with `"Use when ..."` inside the first 60 characters, stay under 1,024 UTF-16 code units, and quote all `metadata` keys and string values.
4. **Enforce Progressive Disclosure:** Target ≤250 lines (hard cap 500 lines / 32 KiB) in `SKILL.md`; place checklists and schemas one level deep in `references/` or `assets/`; move arithmetic, regex, or API validations into self-contained `scripts/` so only stdout enters context.
5. **Run Deterministic Quality Gates:** Run `skillevaluator quality-check`, `skillevaluator harness-check`, and `skillevaluator validate --tiers 1`. Confirm zero PII, zero hardcoded secrets, and zero invisible Unicode characters before syncing to Git and Google Drive.

## Refusal & Handoff Rules

- Emit `invalid_kebab_name` or `reserved_word_in_name` and halt rather than writing a non-portable folder.
- Emit `missing_use_when_trigger` if the description lacks explicit activation cues.
- Do not overwrite an active production skill without bumping `metadata.version` and updating `library.yaml`.

#### Flagship Skill B: exec-plan-tdd-slice (Domain D3)

```yaml
---
name: exec-plan-tdd-slice
description: "Use when executing one thin engineering slice using the 7-field Exec Plan, anti-tautological Red-Green TDD proofs, Playwright visual QA, Harness Lock CI, and intent-first review guides."
license: Apache-2.0
compatibility: "Requires git worktree or isolated Linux container, repo test runner, linter, and read-only access to issue tracker."
metadata:
  domain: "D3-sdlc-platform"
  drive_folder: "03_Agentic_SDLC_Software_Factories"
  version: "1.0.0"
  autonomy_tier: "L4-CHANGE"
  model_tier: "WORKHORSE"
  triggers: "/exec-plan,/tdd-slice"
  refusal_codes: "missing_7_field_plan,harness_lock_violation,tautological_test_proof,takt_time_exceeded"
---
```

# Execute One Thin Slice via 7-Field Exec Plan & Anti-Tautological TDD

## Operating Mandate (Single-Piece Flow)

Operate as a bounded factory implementer executing **one vertical tracer bullet** inside an isolated, zero-key Git worktree within a **30-minute takt time**. Verification is the sensor: never outrun the test harness.

## Pre-Flight Poka-Yoke Checks

Verify the issue body contains all **7 required Exec Plan fields** before modifying any file:

1. `milestone` — Parent delivery objective.
2. `next_slice` — Atomic scope sized to finish inside one 30-minute session.
3. `proving_test` — Exact test command that must fail first and pass after implementation.
4. `lint_command` — Exact formatter/linter command (`ruff`, `go vet`, `eslint`, etc.).
5. `expected_red` — Specific failure signature proving the test detects the missing behavior.
6. `files_in_scope` — Explicit allowlist of paths permitted for edits.
7. `validation_evidence` — Required logs, Playwright screenshots, or `curl` traces for PR proof.

If any field is missing or ambiguous, emit `missing_7_field_plan`, transition the issue to `blocked-on-human`, and halt immediately (`Jidoka`).

## Execution Sequence

1. **Genbutsu Read:** Read live repository files and `CONTEXT.md` directly; ignore stale summaries.
2. **Harness Lock Check:** Strictly refuse to edit CI workflows, test runner configs, or linter rules (`harness_lock_violation`).
3. **Red Phase (Anti-Tautological Proof):** Write the failing test first and execute `proving_test`. Capture verbatim stderr/stdout matching `expected_red`. If the test passes before production edits, reject as `tautological_test_proof`.
4. **Green Phase (Minimal Implementation):** Write the smallest clean code change strictly inside `files_in_scope` to turn `proving_test` green.
5. **Local Verification & Visual QA:** Run `lint_command`, full regression tests, and Playwright/DevTools CLI checks for UI slices.
6. **Intent-First PR & Hansei:** Open a pull request grouped thematically by intent (not alphabetically) with Red-Green logs, trace links, and a brief Hansei note documenting surprises.
7. **Bounded Self-Repair:** Route independent Reviewer/Checker or CI failures back to this same Builder session for at most **2 repair rounds**; on a third failure, apply `blocked-on-human` and stop.

#### Flagship Skill C: diagnose-smb-toc-race (Domain D6)

```yaml
---
name: diagnose-smb-toc-race
description: "Use when running Cloud Byte Consulting N0-N4 SMB intake, Gate G1/G2 deterministic filer_id verification, TOC+RACE capacity diagnosis, [V]/[I]/[B]/[U] tagging, and 5 falsifiable hypotheses."
license: Apache-2.0
compatibility: "Requires deterministic Python validator scripts, public-record API adapters, and single-client scoped Notion/Linear access."
metadata:
  domain: "D6-smb-flywheel"
  drive_folder: "06_SMB_Consulting_TOC_Flywheel"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "THINKING"
  triggers: "/toc-diagnose,/smb-intake"
  refusal_codes: "g1_missing_consent_or_scope,g2_filer_id_mismatch,capacity_unverified_muri_risk,untagged_claim"
---
```

# Cloud Byte Consulting: SMB Intake, Evidence Gates & TOC+RACE Diagnosis

## Core Premise (Genchi Genbutsu + TOC)

Only one constraint limits a small business at a time; automating a non-constraint creates **Muda** (waste), and driving leads to a maxed-out owner-operator creates **Muri** (overburden). Never assume an unmeasured funnel stage is healthy.

## Mandatory Pipeline & Deterministic Gates (N0 -> N4)

1. **N0 + N1 Intake & H1 Human Screening:** Confirm webhook idempotency, human-confirmed persona (`P1`–`P5`) and region, and single-client Notion token isolation (`5S`).
2. **Gate G1 (Fail-Closed Intake Gate):** Deterministically verify required labels, client consent, and single-client token scope. On any failure, emit `g1_missing_consent_or_scope`, move the ticket to `Needs Info` with exact missing fields, and stop.
3. **N2 Atomic Claim & N3a–N3e Parallel Research:** Claim the run key atomically; execute bounded parallel branches for Reputation, Local Peers, Market Benchmarks, State Public Records, and Prospects.
4. **Gate G2 (Deterministic Evidence Gate):** Verify live URLs, retrieval dates, and exact `filer_id == client_id` equality on public-record datasets (e.g., WA L&I prevailing-wage affidavits) to eliminate subcontractor misattribution. On mismatch, emit `g2_filer_id_mismatch` and exclude unattributed records.
5. **N4 TOC + RACE Diagnosis with Epistemic Tagging:** Tag every factual claim before synthesis as `[V]` Verified (live page/record with URL and date), `[I]` Inferred (falsifiable deduction from `[V]`), `[B]` Benchmark (dated SBA, Census, BrightLocal, or ServiceTitan figure), or `[U]` Unknown (converted into a priority owner questionnaire item). Score **Reach**, **Acquire**, **Convert**, **Expand**, and **Capacity**, treating **Capacity** as the primary risk gate for 0–4 employee owner-operators. Output the **5 Falsifiable Hypotheses Table** (`Reach`, `Capacity`, `Convert`, `Expand`, `Policy`) with explicit `Confirmed if` and `Refuted if` rules.

## Poka-Yoke Sensitivity Rule

Licensing, insurance, certifications, staffing, and owner capacity must **always** be framed as confirmation questions—never stated as conclusions. Hand off the validated bundle to `render-smb-persona-report` (N5/N6).

### Automated Skill Quality and Security Gate (NVIDIA SkillEvaluator v1.2.0)

Commit `.pre-commit-config.yaml` at your repository root to enforce offline Tier 1 quality, schema, and Python script checks before every push, while GitHub Actions runs full scanner-backed validation (SkillSpector 2.13.6, Gitleaks, Bandit, Semgrep, HarnessCheck, plus optional Tier 2 deduplication and Tier 3 sandbox evaluation).

```yaml
# _ci_and_deploy/.pre-commit-config.yaml (copy to repository root)
default_language_version:
  python: python3.13

repos:
  - repo: https://github.com/NVIDIA/SkillEvaluator
    rev: v1.2.0
    hooks:
      - id: skillevaluator-quality
        args: ["--min-score", "80"]
      - id: skillevaluator-schema
      - id: skillevaluator-lint-scripts
```

Generate the digest-pinned GitHub Actions workflow directly from your checked-out repository using the official `skillevaluator` CLI:

```bash
# Install SkillEvaluator (Python 3.12-3.14)
uv tool install --python 3.13 skillevaluator

# Preview and generate pinned GitHub Actions workflows for Tiers 1, 2, and 3
skillevaluator ci init \
  --platform github \
  --tiers 1,2,3 \
  --paths skills \
  --provider openai \
  --mode preview \
  --no-input \
  --show-files

# Run keyless Tier 1 validation + cross-harness compatibility check across all 44 skills
for d in skills/*/*; do
  [ -d "$d" ] || continue
  skillevaluator harness-check "$d"
  skillevaluator validate "$d" --tiers 1
done
```

## Turnkey Google Drive Deployment and Materialization Engine

Because your workflow spans local coding agents (Claude Code, Codex, Cursor, Gemini CLI) and cloud knowledge tools (Google Drive, NotebookLM, Google Colab), the cleanest topology keeps **Git as the versioned source of truth** and **Google Drive as the domain-grouped collaborative mirror**, synced idempotently so repeat runs update files in place without creating duplicate folders.

![Figure 4: Dual-Target Sync Pipeline Connects Governed Skill Packaging to Agents and Google Drive](figures/figure-4.jpg)

**Figure 4. Dual-Target Sync Pipeline Connects Governed Skill Packaging to Agents and Google Drive**

Skills authored from notebooks and agent transcripts pass through local pre-commit checks and three-tier CI evaluation before materializing concurrently into local coding-agent directories and idempotently synchronized Google Drive domain folders, with production telemetry feeding weekly Hansei updates.

Use **Option A** to materialize the complete 10-domain, 44-skill tree directly into Google Drive in under two minutes with zero GCP OAuth setup, or **Option B** to run an automated local CLI / CI sync job targeting your existing Google Drive folder (`DRIVE_FOLDER_ID_REMOVED`).

### Option A: Zero-Setup Google Colab Materializer (Run in Browser)

Open [Google Colab](https://colab.research.google.com), paste this self-contained Python cell, and run it. It mounts `/content/drive`, creates `/content/drive/MyDrive/Agentic-Skills-Library/` with all 10 numbered domain folders, writes `_root/AGENTS.md`, `_root/library.yaml`, `_root/SKILLS-INDEX.md`, `_ci_and_deploy/.pre-commit-config.yaml`, and scaffolds all **44 `agentskills.io`-compliant `SKILL.md` files** plus `scripts/`, `references/GUIDE.md`, and `assets/` subfolders directly into Google Drive.

```python
# Run in Google Colab to materialize the entire 10-Domain, 44-Skill Library directly into Google Drive
from collections import defaultdict
from pathlib import Path
from google.colab import drive

drive.mount("/content/drive", force_remount=False)
DRIVE_ROOT = Path("/content/drive/MyDrive/Agentic-Skills-Library")

SKILLS = [
    ("D0", "meta", "00_Meta_Skills_Lifecycle", "create-and-maintain-skill", "L3-RECOMMEND", "WORKHORSE", "/create-skill,/update-skill,/skillify", "Use when packaging reusable prompts, workflows, or leading words into agentskills.io SKILL.md modules, updating library.yaml, or mining transcripts for repeated corrections."),
    ("D0", "meta", "00_Meta_Skills_Lifecycle", "evaluate-skill-ci", "L2-ANALYZE", "WORKHORSE", "/eval-skill,/harness-eval", "Use when validating agent skills with NVIDIA SkillEvaluator Tiers 1-3, running Harness 2 Propose-Probe-Compose loops, or gating skill PRs with SkillSpector and HarnessCheck."),
    ("D0", "meta", "00_Meta_Skills_Lifecycle", "audit-repo-agent-readiness", "L2-ANALYZE", "HEAVY", "/repo-readiness,/understand-repo", "Use when auditing a repository across 81 agent-readiness criteria, mapping codebases into interactive knowledge graphs, or promoting AGENTS.md prose rules to ActPlane OS hooks."),
    ("D0", "meta", "00_Meta_Skills_Lifecycle", "extract-decision-skill", "L2-ANALYZE", "THINKING", "/grill-to-skill,/extract-taste", "Use when interviewing a founder, operator, or engineer with 20 adaptive questions to compile personal decision criteria, vision, taste, and refusal boundaries into a SKILL.md playbook."),
    ("D1", "architecture", "01_Enterprise_Agent_Architecture", "design-two-plane-agent", "L2-ANALYZE", "THINKING", "/two-plane-blueprint,/30-design-questions", "Use when architecting enterprise agents by decoupling Domain Knowledge and Agent Capability planes, mapping agent scopes and maturity tiers, or separating AI execution from human decisions."),
    ("D1", "architecture", "01_Enterprise_Agent_Architecture", "model-domain-ontology", "L2-ANALYZE", "THINKING", "/model-ontology,/semantic-ladder", "Use when building W3C RDF/RDFS/OWL/SKOS ontologies, running the Ontology vs Semantic Layer Decision Test, binding cross-system entities, or defining type-checked Action Types."),
    ("D1", "architecture", "01_Enterprise_Agent_Architecture", "design-hybrid-rag-authority", "L2-ANALYZE", "HEAVY", "/hybrid-retrieval,/authority-rag", "Use when designing T0-T5 source-authority registries, hybrid vector and GraphRAG retrieval pipelines, JIT top-K Knowledge Packs, and epistemic conflict resolution across live and stale sources."),
    ("D1", "architecture", "01_Enterprise_Agent_Architecture", "select-agent-framework", "L2-ANALYZE", "HEAVY", "/compare-frameworks,/select-sdk", "Use when choosing between Microsoft Agent Framework, LangGraph, CrewAI, or Spring AI Embabel GOAP, applying Anthropic workflow patterns, and designing SLM plus LLM specialist routing."),
    ("D1", "architecture", "01_Enterprise_Agent_Architecture", "architect-multi-agent-patterns", "L3-RECOMMEND", "HEAVY", "/clean-agent-architecture,/sense-plan-act", "Use when applying Gang of Four patterns, Python DDD layouts, Sense-Model-Plan-Act control loops, deterministic workflow nodes, and harness-vs-sandbox separation to multi-agent runtimes."),
    ("D2", "data-search-ml", "02_Data_Search_Applied_ML", "engineer-ai-powered-search", "L3-RECOMMEND", "HEAVY", "/ai-search,/hybrid-ltr", "Use when engineering hybrid BM25 and vector search with RRF, Semantic Knowledge Graphs, SDBN click models with beta priors, automated LTR, cross-encoders, or DSPy query optimization."),
    ("D2", "data-search-ml", "02_Data_Search_Applied_ML", "build-fabric-onelake-analytics", "L3-RECOMMEND", "WORKHORSE", "/fabric-lakehouse,/semantic-link", "Use when building Microsoft Fabric Medallion Lakehouses on OneLake, governed Spark or T-SQL notebooks, Semantic Link Labs Direct Lake workflows, Fabric IQ, or Azure Document Intelligence."),
    ("D2", "data-search-ml", "02_Data_Search_Applied_ML", "operate-gcp-aiml-idp-and-gpu-clusters", "L3-RECOMMEND", "HEAVY", "/aiml-idp,/volcano-gpu", "Use when architecting 6-plane GCP AI/ML IDPs with Vertex AI, GKE, and Kubeflow IAP, or operating multi-tenant Kubernetes GPU clusters with Volcano gang-scheduling and AI inference routing."),
    ("D2", "data-search-ml", "02_Data_Search_Applied_ML", "orchestrate-hitl-ml-and-finetuning", "L2-ANALYZE", "HEAVY", "/hitl-ml,/rag-vs-finetune", "Use when designing human-in-the-loop active learning pipelines, deciding RAG vs LoRA/DoRA/DPO fine-tuning, auditing ML reproducibility, running Evidently drift checks, or scraping web data."),
    ("D3", "sdlc-platform", "03_Agentic_SDLC_Software_Factories", "grill-and-model-domain", "L2-ANALYZE", "THINKING", "/grill-me,/grill-with-docs,/model-domain", "Use when running adversarial requirement interviews, drafting EARS specs and ADRs, establishing ubiquitous language in CONTEXT.md and CLAUDE.md, or allocating AI vs human outcomes."),
    ("D3", "sdlc-platform", "03_Agentic_SDLC_Software_Factories", "wayfinder-dag-planner", "L3-RECOMMEND", "THINKING", "/wayfinder,/prototype,/dag-plan", "Use when decomposing epics into parallel ticket DAGs synced to Linear or Jira, running 2-hour disposable prototypes, slicing vertical tracer bullets, or triaging backlogs with RICE."),
    ("D3", "sdlc-platform", "03_Agentic_SDLC_Software_Factories", "exec-plan-tdd-slice", "L4-CHANGE", "WORKHORSE", "/exec-plan,/tdd-slice", "Use when executing one thin engineering slice using the 7-field Exec Plan, anti-tautological Red-Green TDD proofs, Playwright visual QA, Harness Lock CI, and intent-first review guides."),
    ("D3", "sdlc-platform", "03_Agentic_SDLC_Software_Factories", "operate-tps-agent-factory", "L4-CHANGE", "HEAVY", "/afk-factory,/tps-worker", "Use when running unattended AFK software factories with zero-key sandboxes, 12 TPS and Honda controls, WorkSource marker labels, 30-min takt caps, and Foreman-Implementer-Checker topologies."),
    ("D3", "sdlc-platform", "03_Agentic_SDLC_Software_Factories", "assess-agentic-maturity-and-dora", "L2-ANALYZE", "HEAVY", "/maturity-audit,/dora-ai,/code-garden", "Use when benchmarking DORA 2025.1 AI Capabilities and agentic maturity, fixing Review Bottleneck pathologies, scheduling Code Gardening, or planning Azure Marketplace SaaS launches."),
    ("D4", "observability-evals", "04_Observability_Evals_Reliability", "plan-otel-genai-tracing", "L2-ANALYZE", "WORKHORSE", "/plan-otel,/weaver-check", "Use when designing OpenTelemetry gen_ai.* span schemas, validating emitted telemetry with Weaver live-check Rego advisors, or debugging platform auth failures in KQL and Datadog."),
    ("D4", "observability-evals", "04_Observability_Evals_Reliability", "build-agentic-eval-harness", "L3-RECOMMEND", "HEAVY", "/build-eval-harness,/golden-evals", "Use when building Three-Tier Promotion Gates with 16-case golden adversarial suites, canonical planning workflow evals, domain grounding checks, and Braintrust, Langfuse, or Phoenix scoring."),
    ("D4", "observability-evals", "04_Observability_Evals_Reliability", "redteam-and-reflex-monitor", "L2-ANALYZE", "HEAVY", "/redteam-agent,/reflex-guard", "Use when deploying sub-90ms Reflex per-turn drift and jailbreak classifiers, configuring output stream emission filters, or red-teaming OWASP LLM01, ASI01, and Unicode skill injections."),
    ("D4", "observability-evals", "04_Observability_Evals_Reliability", "run-rca-and-reflexion", "L2-ANALYZE", "THINKING", "/rca-reflexion,/incident-rca", "Use when performing evidence-first microservice root cause analysis using RCAtlas flexible harness baselines, alert-fingerprinting triage, Google SRE forensics, or Hansei post-run reflection."),
    ("D5", "governance-verticals", "05_Security_Governance_Verticals", "design-zero-trust-mcp-gateway", "L2-ANALYZE", "THINKING", "/zero-trust-mcp,/policy-hook", "Use when securing MCP servers with Managed Identity, OAuth 2.1 intent-scoped proxies, OPA runtime hooks, zero-key sandboxes, and cross-case persistent memory isolation."),
    ("D5", "governance-verticals", "05_Security_Governance_Verticals", "automate-supply-chain-and-threat-modeling", "L2-ANALYZE", "HEAVY", "/threat-model,/sbom-aibom", "Use when automating threat modeling with SPARTA, MITRE ATT&CK, and IriusRisk/Jira, generating CycloneDX SBOM/AI-BOM/DBoM provenance, enforcing SLSA, or scanning containers with Trivy."),
    ("D5", "governance-verticals", "05_Security_Governance_Verticals", "govern-bfsi-agent-sdlc", "L2-ANALYZE", "THINKING", "/bfsi-sdlc,/mrm-gate", "Use when governing banking, insurance, or fintech agentic workflows under SR 26-2 component tiering, FINRA Rule 3110 and Notice 24-09 supervision, PCI-DSS baselines, and backtest discipline."),
    ("D5", "governance-verticals", "05_Security_Governance_Verticals", "architect-healthcare-fhir-sdlc", "L2-ANALYZE", "THINKING", "/healthcare-fhir-sdlc,/hipaa-agent", "Use when building HIPAA BAA healthcare agent platforms, Azure Health Data Services clinical summarization with PHI-aware telemetry, clinical human-in-the-loop gates, or BioNeMo pipelines."),
    ("D5", "governance-verticals", "05_Security_Governance_Verticals", "audit-agent-ethics-and-xai", "L2-ANALYZE", "THINKING", "/ethics-xai-audit,/nist-ai-rmf", "Use when auditing agent fairness, Captum explainability, NIST AI RMF 1.0 and 600-1 risk categories, EU AI Act guardrails, SAFE incident reporting, and ethical alignment checkpoints."),
    ("D6", "smb-flywheel", "06_SMB_Consulting_TOC_Flywheel", "diagnose-smb-toc-race", "L2-ANALYZE", "THINKING", "/toc-diagnose,/smb-intake", "Use when running Cloud Byte Consulting N0-N4 SMB intake, Gate G1/G2 deterministic filer_id verification, TOC+RACE capacity diagnosis, [V]/[I]/[B]/[U] tagging, and 5 falsifiable hypotheses."),
    ("D6", "smb-flywheel", "06_SMB_Consulting_TOC_Flywheel", "render-smb-persona-report", "L3-RECOMMEND", "WORKHORSE", "/render-smb-report,/smb-persona", "Use when producing standardized N5 internal SWOT playbooks and Muri-free N6 customer deliverables for personas P1-P5 under Gate G3 plain-language and question-only sensitivity rules."),
    ("D6", "smb-flywheel", "06_SMB_Consulting_TOC_Flywheel", "provision-smb-ai-pilots", "L3-RECOMMEND", "HEAVY", "/provision-pilot,/smb-review-engine", "Use when matching a confirmed SMB constraint to FTC-compliant Review Engine, First-Reply Assistant, Local Document Assistant, or Hybrid Notes-to-Action pilots using Goal Factoring."),
    ("D6", "smb-flywheel", "06_SMB_Consulting_TOC_Flywheel", "run-business-audit-and-diligence", "L2-ANALYZE", "THINKING", "/business-audit,/deal-checker,/100-niches", "Use when executing long-horizon business audits, 100-niche discovery swarms, epistemic P&L deal checks, legacy spreadsheet web-app rebuilds, investor red-teams, or hardware BOM prototypes."),
    ("D7", "product-design-gtm", "07_Product_Design_BrandOS_GTM", "architect-purpose-directed-design-system", "L3-RECOMMEND", "HEAVY", "/design-system,/pattern-audit", "Use when creating purpose-directed UI pattern libraries, color and typography audits, CSS custom-property theming, semantic HTML/ARIA blueprints, and pattern governance workflows."),
    ("D7", "product-design-gtm", "07_Product_Design_BrandOS_GTM", "govern-brandos-creative-mcp", "L3-RECOMMEND", "WORKHORSE", "/brandos-mcp,/flora-creative", "Use when governing visual assets via Flora BrandOS MCP vaults, enforcing asset-pulling over hallucinated regeneration, batching concurrent renders, and auditing outputs against guidelines."),
    ("D7", "product-design-gtm", "07_Product_Design_BrandOS_GTM", "audit-ux-accessibility-and-conversion", "L2-ANALYZE", "WORKHORSE", "/ux-audit,/wcag-conversion", "Use when auditing landing pages for above-the-fold conversion clarity, WCAG AA/AAA contrast with WebAIM WAVE, footer goal alignment, form ergonomics, Core Web Vitals LCP, and mobile UX."),
    ("D7", "product-design-gtm", "07_Product_Design_BrandOS_GTM", "design-gtm-moats-and-rapid-prototypes", "L2-ANALYZE", "THINKING", "/ai-moats,/rapid-gtm-prototype", "Use when evaluating 7 AI defensibility moats, prototyping lead-capture and AI-triage apps in Lovable, closing PM-executive Chapter 10 context gaps, or implementing Linear-style craft reviews."),
    ("D8", "thinking-learning", "08_Cognitive_Mastery_Thinking_Writing", "design-alter-curriculum", "L2-ANALYZE", "HEAVY", "/study-plan,/socratic-tutor,/actor-read", "Use when designing self-education curricula synced to Google Docs and Calendar, running Bloom 2-Sigma Socratic tutoring, applying RemNote spaced repetition, or doing ACTOR spy-mission reading."),
    ("D8", "thinking-learning", "08_Cognitive_Mastery_Thinking_Writing", "think-first-principles-dare", "L2-ANALYZE", "THINKING", "/dare,/first-principles", "Use when breaking complex problems down via first-principles interrogation and the AIM (Actor-Input-Mission) decomposition-only prompt penalized for premature advice or standard playbooks."),
    ("D8", "thinking-learning", "08_Cognitive_Mastery_Thinking_Writing", "diagnose-system-dart", "L2-ANALYZE", "THINKING", "/mental-model,/systems-audit", "Use when building <=12-box conceptual mental models with labeled causal links, maintaining Socratic Questions Documents, or tracing hidden dependencies across multi-component systems."),
    ("D8", "thinking-learning", "08_Cognitive_Mastery_Thinking_Writing", "craft-voice-edge-content", "L2-ANALYZE", "HEAVY", "/voice-write,/chief-of-staff,/mental-brakes", "Use when eliminating AI slop via the VOICE 5-step verified writing system, cross-model claim verification, ACT Personal Chief of Staff design, or the 4 Mental Brakes for high performers."),
    ("D9", "career-leadership", "09_Career_Leadership_Interviews", "accelerate-career-and-visibility", "L2-ANALYZE", "HEAVY", "/ramp-fast,/bar-raiser,/value-loop", "Use when applying Amazon Bar Raiser promotion evidence principles, maintaining Notion Brag Books, building reusable engineering value loops, or cultivating the 4 durable AI-era skills."),
    ("D9", "career-leadership", "09_Career_Leadership_Interviews", "tailor-ats-resume-and-portfolio", "L2-ANALYZE", "WORKHORSE", "/ats-resume,/skills-matrix", "Use when tailoring single-column ATS-safe resumes with keyword mapping over stuffing, building decision-log judgment portfolios, or mapping team Skills Matrices and self-evaluations."),
    ("D9", "career-leadership", "09_Career_Leadership_Interviews", "coach-tech-interviews", "L2-ANALYZE", "THINKING", "/mock-interview,/interview-prep-2026", "Use when coaching modern technical interviews combining timed coding pattern drills, Failure Logs, Granola mock-interview note synthesis, AI-fluency code reading, and Bar Raiser behavioral stories."),
    ("D9", "career-leadership", "09_Career_Leadership_Interviews", "plan-career-roadmap-and-negotiation", "L2-ANALYZE", "HEAVY", "/career-roadmap,/salary-negotiate", "Use when planning internal-mobility career growth strategies, calibrating PNW platform/AI compensation bands, mapping cloud/AI certifications, or preparing Harvard DCE salary negotiations."),
    ("D9", "career-leadership", "09_Career_Leadership_Interviews", "develop-executive-presence-and-influence", "L2-ANALYZE", "THINKING", "/exec-presence,/ethical-leader,/stakeholder-align", "Use when building executive communication clarity, applying Harvard DCE ethical leadership principles, closing stakeholder context gaps, or cultivating cross-disciplinary taste and agency."),
]

def render_skill_md(dom_id, dom_slug, drive_folder, name, autonomy, model_tier, triggers, desc):
    title = name.replace("-", " ").title()
    return f'''---
name: {name}
description: "{desc}"
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, Codex, Gemini CLI, Cursor, VS Code Copilot)."
metadata:
  domain: "{dom_id}-{dom_slug}"
  drive_folder: "{drive_folder}"
  version: "1.0.0"
  autonomy_tier: "{autonomy}"
  model_tier: "{model_tier}"
  triggers: "{triggers}"
---

# {title}

## Activation & Scope
{desc}

## Operating Protocol
1. **Verify Inputs (T0-T5 Precedence):** Confirm authoritative grounding sources before reasoning; tag unverified claims `[U]`.
2. **Execute Bounded Steps:** Enforce domain invariants, offload deterministic validation to `scripts/`, and stay inside the 120k-150k Smart Zone.
3. **Fail Closed (`Jidoka`):** Stop and escalate with explicit gap lists if required schemas, permissions, or human sign-offs are missing.
4. **Hansei Reflection:** Log recurring friction points for weekly skill refinement.

## Bundled Resources
- See `references/GUIDE.md` for domain rubrics and `[U]` local notebook enrichments.
- Place deterministic validators in `scripts/` and reusable templates in `assets/`.
'''

(DRIVE_ROOT / "_root").mkdir(parents=True, exist_ok=True)
(DRIVE_ROOT / "_ci_and_deploy").mkdir(parents=True, exist_ok=True)

# 1. Materialize all 44 skills across 10 domain folders
domain_map = defaultdict(list)
index_lines = [
    "# SKILLS-INDEX — 10-Domain, 44-Skill Catalog\n",
    "| Domain Folder | Skill Name | Autonomy | Model Tier | Triggers |",
    "| :--- | :--- | :--- | :--- | :--- |",
]

for row in SKILLS:
    dom_id, dom_slug, folder, name, autonomy, model_tier, triggers, desc = row
    domain_map[(dom_id, dom_slug, folder)].append(name)
    skill_dir = DRIVE_ROOT / folder / name
    for sub in ("scripts", "references", "assets"):
        (skill_dir / sub).mkdir(parents=True, exist_ok=True)
    (skill_dir / "SKILL.md").write_text(render_skill_md(*row), encoding="utf-8")
    (skill_dir / "references" / "GUIDE.md").write_text(
        f"# Reference Guide — {name}\n\nPopulate domain rubrics and local notebook excerpts here.\n",
        encoding="utf-8",
    )
    index_lines.append(f"| `{folder}` | `{name}` | `{autonomy}` | `{model_tier}` | `{triggers}` |")

# 2. Write _root/SKILLS-INDEX.md, _root/AGENTS.md, _root/library.yaml, and _ci_and_deploy/.pre-commit-config.yaml
(DRIVE_ROOT / "_root" / "SKILLS-INDEX.md").write_text("\n".join(index_lines) + "\n", encoding="utf-8")

agents_lines = [
    "# AGENTS.md — Domain-Grouped Agentic Skills Control Plane\n",
    "Keep active context within the 120k-150k Smart Zone, enforce T0-T5 source precedence, and load `SKILL.md` playbooks strictly on demand.\n",
    "## Domain Folders",
]
yaml_lines = [
    'schema_version: "2.0.0"',
    'standard: "agentskills.io (AAIF / Linux Foundation) + AGENT.md"',
    'evaluator_baseline: "NVIDIA/SkillEvaluator v1.2.0"',
    "domains:",
]
for (dom_id, dom_slug, folder), skill_names in sorted(domain_map.items()):
    agents_lines.append(f"- `{folder}/` (`skills/{dom_slug}/`): {', '.join(skill_names)}")
    yaml_lines.extend([
        f'  - id: "{dom_id}"',
        f'    slug: "{dom_slug}"',
        f'    drive_folder: "{folder}"',
        "    skills:",
    ])
    for s in skill_names:
        yaml_lines.append(f"      - {s}")

(DRIVE_ROOT / "_root" / "AGENTS.md").write_text("\n".join(agents_lines) + "\n", encoding="utf-8")
(DRIVE_ROOT / "_root" / "library.yaml").write_text("\n".join(yaml_lines) + "\n", encoding="utf-8")
(DRIVE_ROOT / "_ci_and_deploy" / ".pre-commit-config.yaml").write_text(
    'default_language_version:\n  python: python3.13\n\nrepos:\n  - repo: https://github.com/NVIDIA/SkillEvaluator\n    rev: v1.2.0\n    hooks:\n      - id: skillevaluator-quality\n        args: ["--min-score", "80"]\n      - id: skillevaluator-schema\n      - id: skillevaluator-lint-scripts\n',
    encoding="utf-8",
)

print(f"Materialized {len(SKILLS)} skills, AGENTS.md, library.yaml, SKILLS-INDEX.md, and pre-commit config into {DRIVE_ROOT}")
```

### Option B: Production Local and CI Google Drive API v3 Uploader (deploy_to_gdrive.py)

For repeatable synchronization from a local Git repository (`agent-library/skills/<domain-slug>/`) or GitHub Actions runner into Google Drive—including direct upload into your existing folder ID (`DRIVE_FOLDER_ID_REMOVED`) and optional conversion of `.md` files into collaborative Google Docs—use this idempotent Drive API v3 script. It automatically translates local `skills/<domain-slug>/` folders into the 10 numbered Drive domain folders (`00_Meta_Skills_Lifecycle/` through `09_Career_Leadership_Interviews/`) while also supporting already-numbered source trees.

Install Google's official Drive API v3 Python libraries (Python 3.10.7+ required):

```bash
python3 -m pip install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
```

Save as `_ci_and_deploy/deploy_to_gdrive.py`:

```python
#!/usr/bin/env python3
"""
Idempotent Google Drive API v3 deployer for the Domain-Grouped Agentic Skills Library.
Maps local Git skills/<domain-slug>/ directories into numbered Google Drive domain folders
(or syncs pre-numbered trees as-is) and updates existing files in place without duplication.
"""
import argparse
import mimetypes
import os
from pathlib import Path
from typing import Dict, Optional

from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

FOLDER_MIME = "application/vnd.google-apps.folder"
GDOC_MIME = "application/vnd.google-apps.document"
SCOPES = ["https://www.googleapis.com/auth/drive.file"]

DOMAIN_DRIVE_MAP = {
    "meta": "00_Meta_Skills_Lifecycle",
    "architecture": "01_Enterprise_Agent_Architecture",
    "data-search-ml": "02_Data_Search_Applied_ML",
    "sdlc-platform": "03_Agentic_SDLC_Software_Factories",
    "observability-evals": "04_Observability_Evals_Reliability",
    "governance-verticals": "05_Security_Governance_Verticals",
    "smb-flywheel": "06_SMB_Consulting_TOC_Flywheel",
    "product-design-gtm": "07_Product_Design_BrandOS_GTM",
    "thinking-learning": "08_Cognitive_Mastery_Thinking_Writing",
    "career-leadership": "09_Career_Leadership_Interviews",
}

MIME_OVERRIDES = {
    ".md": "text/markdown",
    ".yaml": "text/yaml",
    ".yml": "text/yaml",
    ".json": "application/json",
    ".sh": "text/x-shellscript",
    ".py": "text/x-python",
    ".csv": "text/csv",
}


def get_credentials(credentials_json: Path, token_json: Path) -> Credentials:
    creds = None
    if token_json.exists():
        creds = Credentials.from_authorized_user_file(str(token_json), SCOPES)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file(str(credentials_json), SCOPES)
            creds = flow.run_local_server(port=0)
        token_json.write_text(creds.to_json(), encoding="utf-8")
    return creds


def guess_mime(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in MIME_OVERRIDES:
        return MIME_OVERRIDES[ext]
    mime, _ = mimetypes.guess_type(str(path))
    return mime or "text/plain"


def escape_q(val: str) -> str:
    return val.replace("\\", "\\\\").replace("'", "\\'")


def get_or_create_folder(service, name: str, parent_id: Optional[str] = None) -> str:
    parts = [
        f"mimeType = '{FOLDER_MIME}'",
        f"name = '{escape_q(name)}'",
        "trashed = false",
    ]
    if parent_id:
        parts.append(f"'{escape_q(parent_id)}' in parents")
    resp = (
        service.files()
        .list(
            q=" and ".join(parts),
            fields="files(id, name)",
            pageSize=10,
            supportsAllDrives=True,
            includeItemsFromAllDrives=True,
        )
        .execute()
    )
    existing = resp.get("files", [])
    if existing:
        return existing[0]["id"]

    body = {"name": name, "mimeType": FOLDER_MIME}
    if parent_id:
        body["parents"] = [parent_id]
    created = (
        service.files()
        .create(body=body, fields="id", supportsAllDrives=True)
        .execute()
    )
    return created["id"]


def upsert_file(service, local_path: Path, parent_id: str, convert_md_to_gdocs: bool = False) -> str:
    src_mime = guess_mime(local_path)
    is_gdoc = convert_md_to_gdocs and local_path.suffix.lower() == ".md"
    target_name = local_path.stem if is_gdoc else local_path.name

    query = (
        f"name = '{escape_q(target_name)}' "
        f"and '{escape_q(parent_id)}' in parents "
        f"and trashed = false"
    )
    resp = (
        service.files()
        .list(
            q=query,
            fields="files(id, name)",
            pageSize=10,
            supportsAllDrives=True,
            includeItemsFromAllDrives=True,
        )
        .execute()
    )
    media = MediaFileUpload(str(local_path), mimetype=src_mime, resumable=True)
    existing = resp.get("files", [])
    if existing:
        updated = (
            service.files()
            .update(
                fileId=existing[0]["id"],
                media_body=media,
                fields="id",
                supportsAllDrives=True,
            )
            .execute()
        )
        return updated["id"]

    body = {"name": target_name, "parents": [parent_id]}
    if is_gdoc:
        body["mimeType"] = GDOC_MIME
    created = (
        service.files()
        .create(body=body, media_body=media, fields="id", supportsAllDrives=True)
        .execute()
    )
    return created["id"]


def resolve_drive_rel_parts(rel_path: Path) -> Path:
    parts = list(rel_path.parts)
    if len(parts) >= 2 and parts[0] == "skills" and parts[1] in DOMAIN_DRIVE_MAP:
        return Path(DOMAIN_DRIVE_MAP[parts[1]], *parts[2:])
    if len(parts) == 1 and parts[0] in {"AGENTS.md", "library.yaml", "SKILLS-INDEX.md", "README.md"}:
        return Path("_root", parts[0])
    return rel_path


def sync_tree_to_gdrive(
    service,
    local_root: Path,
    root_folder_name: str,
    parent_folder_id: Optional[str] = None,
    convert_md_to_gdocs: bool = False,
) -> Dict[str, str]:
    root_id = get_or_create_folder(service, root_folder_name, parent_folder_id)
    folder_cache: Dict[Path, str] = {Path("."): root_id}
    uploaded: Dict[str, str] = {}

    def ensure_drive_dir(drive_rel_dir: Path) -> str:
        if drive_rel_dir in folder_cache:
            return folder_cache[drive_rel_dir]
        parent_id = ensure_drive_dir(drive_rel_dir.parent)
        fid = get_or_create_folder(service, drive_rel_dir.name, parent_id)
        folder_cache[drive_rel_dir] = fid
        return fid

    for dirpath, dirnames, filenames in os.walk(local_root):
        dirnames[:] = sorted(d for d in dirnames if d not in {".git", "__pycache__", "node_modules", ".venv"})
        cur = Path(dirpath)
        for f in sorted(filenames):
            if f.startswith(".DS_Store") or f in {"credentials.json", "token.json", ".env"}:
                continue
            fp = cur / f
            drive_rel = resolve_drive_rel_parts(fp.relative_to(local_root))
            target_dir_id = ensure_drive_dir(drive_rel.parent)
            uploaded[str(drive_rel)] = upsert_file(service, fp, target_dir_id, convert_md_to_gdocs)
    return uploaded


def main():
    parser = argparse.ArgumentParser(description="Sync domain-grouped Agentic Skills Library to Google Drive.")
    parser.add_argument("--source", type=Path, required=True, help="Local root folder of the skills repository")
    parser.add_argument("--root-name", default="Agentic-Skills-Library", help="Target Google Drive root folder name")
    parser.add_argument("--parent-folder-id", default=None, help="Optional existing Google Drive parent folder ID")
    parser.add_argument("--credentials", type=Path, default=Path("credentials.json"), help="OAuth 2.0 client secrets JSON")
    parser.add_argument("--token", type=Path, default=Path("token.json"), help="Cached OAuth token path")
    parser.add_argument("--convert-gdocs", action="store_true", help="Convert Markdown files to Google Docs on upload")
    args = parser.parse_args()

    creds = get_credentials(args.credentials, args.token)
    service = build("drive", "v3", credentials=creds)
    results = sync_tree_to_gdrive(
        service=service,
        local_root=args.source.resolve(),
        root_folder_name=args.root_name,
        parent_folder_id=args.parent_folder_id,
        convert_md_to_gdocs=args.convert_gdocs,
    )
    print(f"Synced {len(results)} files idempotently to Google Drive folder '{args.root_name}'.")


if __name__ == "__main__":
    main()
```

Execute against your local repository—automatically grouping `skills/<domain-slug>/` into numbered Drive folders under `DRIVE_FOLDER_ID_REMOVED`—and symlink every skill into local coding-agent paths:

```bash
# 1. Sync raw Markdown/YAML/scripts to Google Drive (grouped into 00_.. through 09_.. folders)
python3 _ci_and_deploy/deploy_to_gdrive.py \
  --source ./agent-library \
  --root-name Agentic-Skills-Library \
  --parent-folder-id DRIVE_FOLDER_ID_REMOVED

# 2. Optional: mirror human-editable Google Docs copy for team/client comments
python3 _ci_and_deploy/deploy_to_gdrive.py \
  --source ./agent-library \
  --root-name Agentic-Skills-Library-GoogleDocs \
  --convert-gdocs

# 3. Symlink all 44 skills into cross-client .agents/skills/ and .claude/skills/
mkdir -p ~/.agents/skills ~/.claude/skills
for skill_dir in ./agent-library/skills/*/*; do
  [ -d "$skill_dir" ] || continue
  skill_name=$(basename "$skill_dir")
  ln -sfn "$(realpath "$skill_dir")" ~/.agents/skills/"$skill_name"
  ln -sfn "$(realpath "$skill_dir")" ~/.claude/skills/"$skill_name"
done
```

## Operational Governance, Security Hygiene, and Rollout Roadmap

Maintaining a 44-skill library as dependable engineering infrastructure—rather than an aging prompt folder—requires four disciplined rollout phases aligned with your platform and security frameworks:

1. **Day 1 — Materialize & Pass Tier 1 Gates:** Run Option A (Colab) or Option B (`deploy_to_gdrive.py`) to populate the 10 Google Drive domain folders, replace the three scaffolded flagship `SKILL.md` files with the full playbooks above, and run `skillevaluator validate --tiers 1` plus `skillevaluator harness-check` across all 44 directories to verify clean loading across Claude Code, Codex, Gemini CLI, Cursor, and VS Code Copilot.
2. **Days 2–4 — Hydrate Priority Playbooks & Close `[U]` Checkpoints:** Activate `/create-skill` (`create-and-maintain-skill`) inside your coding agent to expand the remaining 41 `SKILL.md` files from the domain tables above, and enrich the seven flagged `[U]` `references/` directories directly from your local NotebookLM originals (the 81-criteria readiness rubric, full 30 Design Questions, FHIR R4.0.1/CMS-0057-F/Synthea healthcare checklists, DARE steps A/R/E, DART/Cynefin rules, EDGE/CARE/4Fs notes, and AIHR/Bates executive frameworks).
3. **Week 2 — Run Tier 2 Deduplication & Lock Credential Boundaries:** Execute `skillevaluator tier2` across your catalog to catch semantic overlap between neighboring skills (such as `design-two-plane-agent` vs. `architect-multi-agent-patterns`, or `audit-ux-accessibility-and-conversion` vs. `architect-purpose-directed-design-system`). Enforce zero-secret hygiene: never upload `.env`, `credentials.json`, `token.json`, or client PII into Google Drive skill folders or public custom GPTs, and keep Drive OAuth scoped strictly to `https://www.googleapis.com/auth/drive.file`.
4. **Weekly Cadence — Hansei Transcript Mining & Tier 3 Lift Verification:** Each week, mine agent transcripts and Cloud Byte Consulting post-delivery reviews (`N7`) for repeated human edits. Strip client identifiers, promote generalizable fixes into `SKILL.md` rules or deterministic `scripts/`, validate high-impact `L4-CHANGE` and consulting edits with `skillevaluator tier3` (Docker/Harbor paired-case lift with 95% bootstrap intervals) before merging, and re-run `deploy_to_gdrive.py` so Git and Google Drive stay continuously synchronized.
