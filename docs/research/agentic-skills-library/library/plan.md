# Agentic Skills Library — Implementation Plan (`plan.md`)

## Executive Summary
This repository implements **44 tool-agnostic `agentskills.io` skills organized across 10 operational domains (D0-D9)**, synthesized from all seven source notebooks: `Agentic SDLC`, `Thinking in Platforms`, `Agentic Flywheel`, `Byte cloud`, `AI-Powered Thinking and Self-Education Mastery`, `Strategic Frameworks for Employee Growth and Career Advancement`, and `Career Advancement`.

## Architecture & Token Budget
- **Open Standard:** `agentskills.io` (AAIF / Linux Foundation) + `AGENTS.md` + NVIDIA `SkillEvaluator` v1.2.0.
- **Smart Zone Cap:** ~1,663 startup discovery tokens across all 44 skills (~1.11% of 150k Smart Zone); ~9,063 tokens with 3 active skills loaded.
- **Governance:** 31 skills at `L2-ANALYZE`, 11 at `L3-RECOMMEND`, and 2 at `L4-CHANGE` (`exec-plan-tdd-slice` and `operate-tps-agent-factory`), strictly bounded by Harness Lock CI and human merge gates.

## Domain Architecture
### D0 — Meta-Skills & Skill Lifecycle Engineering (`00_Meta_Skills_Lifecycle/` -> `skills/meta/`)
Packaging reusable workflows into agentskills.io modules, running NVIDIA SkillEvaluator CI gates, auditing repository agent readiness, and extracting tacit founder/engineer decision taste.
- **`create-and-maintain-skill`** (`L3-RECOMMEND` | `WORKHORSE` | `/create-skill,/update-skill,/skillify`): Use when packaging reusable prompts, workflows, or leading words into agentskills.io SKILL.md modules, updating library.yaml, or mining transcripts for repeated corrections.
- **`evaluate-skill-ci`** (`L2-ANALYZE` | `WORKHORSE` | `/eval-skill,/harness-eval`): Use when validating agent skills with NVIDIA SkillEvaluator Tiers 1-3, running Harness 2 Propose-Probe-Compose loops, or gating skill PRs with SkillSpector and HarnessCheck.
- **`audit-repo-agent-readiness`** (`L2-ANALYZE` | `HEAVY` | `/repo-readiness,/understand-repo`): Use when auditing a repository across 81 agent-readiness criteria, mapping codebases into interactive knowledge graphs, or promoting AGENTS.md prose rules to ActPlane OS hooks.
- **`extract-decision-skill`** (`L2-ANALYZE` | `THINKING` | `/grill-to-skill,/extract-taste`): Use when interviewing a founder, operator, or engineer with 20 adaptive questions to compile personal decision criteria, vision, taste, and refusal boundaries into a SKILL.md playbook.

### D1 — Enterprise Agent Architecture & Knowledge Planes (`01_Enterprise_Agent_Architecture/` -> `skills/architecture/`)
Decoupling Domain Knowledge Planes from Agent Capability Planes, formalizing W3C/vendor ontologies, T0-T5 hybrid RAG, framework selection (MAF, ADK, OpenAI SDK, LangGraph, CrewAI, Embabel), and GoF/DDD multi-agent patterns.
- **`design-two-plane-agent`** (`L2-ANALYZE` | `THINKING` | `/two-plane-blueprint,/30-design-questions`): Use when architecting enterprise agents by decoupling Domain Knowledge and Agent Capability planes, mapping agent scopes and maturity tiers, or separating AI execution from human decisions.
- **`model-domain-ontology`** (`L2-ANALYZE` | `THINKING` | `/model-ontology,/semantic-ladder`): Use when building W3C RDF/RDFS/OWL/SKOS ontologies, running the Ontology vs Semantic Layer Decision Test, binding cross-system entities, or defining type-checked Action Types.
- **`design-hybrid-rag-authority`** (`L2-ANALYZE` | `HEAVY` | `/hybrid-retrieval,/authority-rag`): Use when designing T0-T5 source-authority registries, hybrid vector and GraphRAG retrieval pipelines, JIT top-K Knowledge Packs, and epistemic conflict resolution across live and stale sources.
- **`select-agent-framework`** (`L2-ANALYZE` | `HEAVY` | `/compare-frameworks,/select-sdk`): Use when choosing between Microsoft Agent Framework, LangGraph, CrewAI, or Spring AI Embabel GOAP, applying Anthropic workflow patterns, and designing SLM plus LLM specialist routing.
- **`architect-multi-agent-patterns`** (`L3-RECOMMEND` | `HEAVY` | `/clean-agent-architecture,/sense-plan-act`): Use when applying Gang of Four patterns, Python DDD layouts, Sense-Model-Plan-Act control loops, deterministic workflow nodes, and harness-vs-sandbox separation to multi-agent runtimes.

### D2 — Data, Search & Applied ML Engineering (`02_Data_Search_Applied_ML/` -> `skills/data-search-ml/`)
Hybrid BM25+vector search with RRF/SKGs/SDBN LTR, Microsoft Fabric Medallion Lakehouses & Semantic Link Labs, 6-plane GCP AI/ML IDPs & CNCF Volcano GPU clusters, and HITL active learning / fine-tuning.
- **`engineer-ai-powered-search`** (`L3-RECOMMEND` | `HEAVY` | `/ai-search,/hybrid-ltr`): Use when engineering hybrid BM25 and vector search with RRF, Semantic Knowledge Graphs, SDBN click models with beta priors, automated LTR, cross-encoders, or DSPy query optimization.
- **`build-fabric-onelake-analytics`** (`L3-RECOMMEND` | `WORKHORSE` | `/fabric-lakehouse,/semantic-link`): Use when building Microsoft Fabric Medallion Lakehouses on OneLake, governed Spark or T-SQL notebooks, Semantic Link Labs Direct Lake workflows, Fabric IQ, or Azure Document Intelligence.
- **`operate-gcp-aiml-idp-and-gpu-clusters`** (`L3-RECOMMEND` | `HEAVY` | `/aiml-idp,/volcano-gpu`): Use when architecting 6-plane GCP AI/ML IDPs with Vertex AI, GKE, and Kubeflow IAP, or operating multi-tenant Kubernetes GPU clusters with Volcano gang-scheduling and AI inference routing.
- **`orchestrate-hitl-ml-and-finetuning`** (`L2-ANALYZE` | `HEAVY` | `/hitl-ml,/rag-vs-finetune`): Use when designing human-in-the-loop active learning pipelines, deciding RAG vs LoRA/DoRA/DPO fine-tuning, auditing ML reproducibility, running Evidently drift checks, or scraping web data.

### D3 — Agentic SDLC, Software Factories & Platform Engineering (`03_Agentic_SDLC_Software_Factories/` -> `skills/sdlc-platform/`)
6-phase Agentic SDLC, adversarial requirement grilling & EARS/ADRs, Wayfinder DAG planning & spikes, 7-field Exec Plan anti-tautological TDD, 12-principle TPS AFK software factories, and DORA 2025.1 maturity.
- **`grill-and-model-domain`** (`L2-ANALYZE` | `THINKING` | `/grill-me,/grill-with-docs,/model-domain`): Use when running adversarial requirement interviews, drafting EARS specs and ADRs, establishing ubiquitous language in CONTEXT.md and CLAUDE.md, or allocating AI vs human outcomes.
- **`wayfinder-dag-planner`** (`L3-RECOMMEND` | `THINKING` | `/wayfinder,/prototype,/dag-plan`): Use when decomposing epics into parallel ticket DAGs synced to Linear or Jira, running 2-hour disposable prototypes, slicing vertical tracer bullets, or triaging backlogs with RICE.
- **`exec-plan-tdd-slice`** (`L4-CHANGE` | `WORKHORSE` | `/exec-plan,/tdd-slice`): Use when executing one thin engineering slice using the 7-field Exec Plan, anti-tautological Red-Green TDD proofs, Playwright visual QA, Harness Lock CI, and intent-first review guides.
- **`operate-tps-agent-factory`** (`L4-CHANGE` | `HEAVY` | `/afk-factory,/tps-worker`): Use when running unattended AFK software factories with zero-key sandboxes, 12 TPS and Honda controls, WorkSource marker labels, 30-min takt caps, and Foreman-Implementer-Checker topologies.
- **`assess-agentic-maturity-and-dora`** (`L2-ANALYZE` | `HEAVY` | `/maturity-audit,/dora-ai,/code-garden`): Use when benchmarking DORA 2025.1 AI Capabilities and agentic maturity, fixing Review Bottleneck pathologies, scheduling Code Gardening, or planning Azure Marketplace SaaS launches.

### D4 — Observability, Evaluation & Reliability Operations (`04_Observability_Evals_Reliability/` -> `skills/observability-evals/`)
OpenTelemetry gen_ai.* semantic conventions & Weaver live-check, Three-Tier Promotion Gates & 16-case golden eval harnesses, sub-90ms Reflex drift/OWASP ASI01 red-teaming, and RCAtlas/SRE root cause analysis.
- **`plan-otel-genai-tracing`** (`L2-ANALYZE` | `WORKHORSE` | `/plan-otel,/weaver-check`): Use when designing OpenTelemetry gen_ai.* span schemas, validating emitted telemetry with Weaver live-check Rego advisors, or debugging platform auth failures in KQL and Datadog.
- **`build-agentic-eval-harness`** (`L3-RECOMMEND` | `HEAVY` | `/build-eval-harness,/golden-evals`): Use when building Three-Tier Promotion Gates with 16-case golden adversarial suites, canonical planning workflow evals, domain grounding checks, and Braintrust, Langfuse, or Phoenix scoring.
- **`redteam-and-reflex-monitor`** (`L2-ANALYZE` | `HEAVY` | `/redteam-agent,/reflex-guard`): Use when deploying sub-90ms Reflex per-turn drift and jailbreak classifiers, configuring output stream emission filters, or red-teaming OWASP LLM01, ASI01, and Unicode skill injections.
- **`run-rca-and-reflexion`** (`L2-ANALYZE` | `THINKING` | `/rca-reflexion,/incident-rca`): Use when performing evidence-first microservice root cause analysis using RCAtlas flexible harness baselines, alert-fingerprinting triage, Google SRE forensics, or Hansei post-run reflection.

### D5 — Security, Governance, Supply Chain & Regulated Verticals (`05_Security_Governance_Verticals/` -> `skills/governance-verticals/`)
Zero-Trust MCP/OPA gateways & SPIFFE identities, SPARTA/MITRE ATT&CK/CycloneDX AI-BOM/SLSA supply chain, BFSI SR 26-2 & FINRA 3110/24-09, HIPAA healthcare/FHIR/BioNeMo, and Ethics/XAI/NIST AI 600-1.
- **`design-zero-trust-mcp-gateway`** (`L2-ANALYZE` | `THINKING` | `/zero-trust-mcp,/policy-hook`): Use when securing MCP servers with Managed Identity, OAuth 2.1 intent-scoped proxies, OPA runtime hooks, zero-key sandboxes, and cross-case persistent memory isolation.
- **`automate-supply-chain-and-threat-modeling`** (`L2-ANALYZE` | `HEAVY` | `/threat-model,/sbom-aibom`): Use when automating threat modeling with SPARTA, MITRE ATT&CK, and IriusRisk/Jira, generating CycloneDX SBOM/AI-BOM/DBoM provenance, enforcing SLSA, or scanning containers with Trivy.
- **`govern-bfsi-agent-sdlc`** (`L2-ANALYZE` | `THINKING` | `/bfsi-sdlc,/mrm-gate`): Use when governing banking, insurance, or fintech agentic workflows under SR 26-2 component tiering, FINRA Rule 3110 and Notice 24-09 supervision, PCI-DSS baselines, and backtest discipline.
- **`architect-healthcare-fhir-sdlc`** (`L2-ANALYZE` | `THINKING` | `/healthcare-fhir-sdlc,/hipaa-agent`): Use when building HIPAA BAA healthcare agent platforms, Azure Health Data Services clinical summarization with PHI-aware telemetry, clinical human-in-the-loop gates, or BioNeMo pipelines.
- **`audit-agent-ethics-and-xai`** (`L2-ANALYZE` | `THINKING` | `/ethics-xai-audit,/nist-ai-rmf`): Use when auditing agent fairness, Captum explainability, NIST AI RMF 1.0 and 600-1 risk categories, EU AI Act guardrails, SAFE incident reporting, and ethical alignment checkpoints.

### D6 — Small-Business Consulting, TOC & Productized Delivery (`06_SMB_Consulting_TOC_Flywheel/` -> `skills/smb-flywheel/`)
Cloud Byte Consulting N0-H3 small-business consult pipeline, Gates G1-G3 deterministic verification, TOC+RACE capacity diagnosis, P1-P5 Muri-free persona rendering, FTC-compliant AI pilots, and long-horizon diligence.
- **`diagnose-smb-toc-race`** (`L2-ANALYZE` | `THINKING` | `/toc-diagnose,/smb-intake`): Use when running Cloud Byte Consulting N0-N4 SMB intake, Gate G1/G2 deterministic filer_id verification, TOC+RACE capacity diagnosis, [V]/[I]/[B]/[U] tagging, and 5 falsifiable hypotheses.
- **`render-smb-persona-report`** (`L3-RECOMMEND` | `WORKHORSE` | `/render-smb-report,/smb-persona`): Use when producing standardized N5 internal SWOT playbooks and Muri-free N6 customer deliverables for personas P1-P5 under Gate G3 plain-language and question-only sensitivity rules.
- **`provision-smb-ai-pilots`** (`L3-RECOMMEND` | `HEAVY` | `/provision-pilot,/smb-review-engine`): Use when matching a confirmed SMB constraint to FTC-compliant Review Engine, First-Reply Assistant, Local Document Assistant, or Hybrid Notes-to-Action pilots using Goal Factoring.
- **`run-business-audit-and-diligence`** (`L2-ANALYZE` | `THINKING` | `/business-audit,/deal-checker,/100-niches`): Use when executing long-horizon business audits, 100-niche discovery swarms, epistemic P&L deal checks, legacy spreadsheet web-app rebuilds, investor red-teams, or hardware BOM prototypes.

### D7 — Product Craft, Design Systems & GTM Systems (`07_Product_Design_BrandOS_GTM/` -> `skills/product-design-gtm/`)
Purpose-directed UI pattern libraries & semantic HTML/ARIA, Flora BrandOS MCP creative vaults, WCAG AA/AAA UX & conversion audits, 7 AI defensibility moats, Lovable rapid prototyping, and Linear craft.
- **`architect-purpose-directed-design-system`** (`L3-RECOMMEND` | `HEAVY` | `/design-system,/pattern-audit`): Use when creating purpose-directed UI pattern libraries, color and typography audits, CSS custom-property theming, semantic HTML/ARIA blueprints, and pattern governance workflows.
- **`govern-brandos-creative-mcp`** (`L3-RECOMMEND` | `WORKHORSE` | `/brandos-mcp,/flora-creative`): Use when governing visual assets via Flora BrandOS MCP vaults, enforcing asset-pulling over hallucinated regeneration, batching concurrent renders, and auditing outputs against guidelines.
- **`audit-ux-accessibility-and-conversion`** (`L2-ANALYZE` | `WORKHORSE` | `/ux-audit,/wcag-conversion`): Use when auditing landing pages for above-the-fold conversion clarity, WCAG AA/AAA contrast with WebAIM WAVE, footer goal alignment, form ergonomics, Core Web Vitals LCP, and mobile UX.
- **`design-gtm-moats-and-rapid-prototypes`** (`L2-ANALYZE` | `THINKING` | `/ai-moats,/rapid-gtm-prototype`): Use when evaluating 7 AI defensibility moats, prototyping lead-capture and AI-triage apps in Lovable, closing PM-executive Chapter 10 context gaps, or implementing Linear-style craft reviews.

### D8 — Cognitive Mastery, Thinking Systems & Writing (`08_Cognitive_Mastery_Thinking_Writing/` -> `skills/thinking-learning/`)
ALTER/ACTOR/TRAP self-education & NotebookLM/RemNote spaced repetition, first-principles DARE/AIM decomposition, <=12-box conceptual mental models & DART systems diagnosis, VOICE/EDGE anti-slop writing, and ACT Chief of Staff.
- **`design-alter-curriculum`** (`L2-ANALYZE` | `HEAVY` | `/study-plan,/socratic-tutor,/actor-read`): Use when designing self-education curricula synced to Google Docs and Calendar, running Bloom 2-Sigma Socratic tutoring, applying RemNote spaced repetition, or doing ACTOR spy-mission reading.
- **`think-first-principles-dare`** (`L2-ANALYZE` | `THINKING` | `/dare,/first-principles`): Use when breaking complex problems down via first-principles interrogation and the AIM (Actor-Input-Mission) decomposition-only prompt penalized for premature advice or standard playbooks.
- **`diagnose-system-dart`** (`L2-ANALYZE` | `THINKING` | `/mental-model,/systems-audit`): Use when building <=12-box conceptual mental models with labeled causal links, maintaining Socratic Questions Documents, or tracing hidden dependencies across multi-component systems.
- **`craft-voice-edge-content`** (`L2-ANALYZE` | `HEAVY` | `/voice-write,/chief-of-staff,/mental-brakes`): Use when eliminating AI slop via the VOICE 5-step verified writing system, cross-model claim verification, ACT Personal Chief of Staff design, or the 4 Mental Brakes for high performers.

### D9 — Career Strategy, Leadership & Interview Mastery (`09_Career_Leadership_Interviews/` -> `skills/career-leadership/`)
Amazon Bar Raiser promotion evidence & Value Loops, ATS single-column resume engineering & judgment portfolios, 2026 AI-era technical interview coaching, internal mobility & Harvard DCE salary negotiation, and executive clarity.
- **`accelerate-career-and-visibility`** (`L2-ANALYZE` | `HEAVY` | `/ramp-fast,/bar-raiser,/value-loop`): Use when applying Amazon Bar Raiser promotion evidence principles, maintaining Notion Brag Books, building reusable engineering value loops, or cultivating the 4 durable AI-era skills.
- **`tailor-ats-resume-and-portfolio`** (`L2-ANALYZE` | `WORKHORSE` | `/ats-resume,/skills-matrix`): Use when tailoring single-column ATS-safe resumes with keyword mapping over stuffing, building decision-log judgment portfolios, or mapping team Skills Matrices and self-evaluations.
- **`coach-tech-interviews`** (`L2-ANALYZE` | `THINKING` | `/mock-interview,/interview-prep-2026`): Use when coaching modern technical interviews combining timed coding pattern drills, Failure Logs, Granola mock-interview note synthesis, AI-fluency code reading, and Bar Raiser behavioral stories.
- **`plan-career-roadmap-and-negotiation`** (`L2-ANALYZE` | `HEAVY` | `/career-roadmap,/salary-negotiate`): Use when planning internal-mobility career growth strategies, calibrating PNW platform/AI compensation bands, mapping cloud/AI certifications, or preparing Harvard DCE salary negotiations.
- **`develop-executive-presence-and-influence`** (`L2-ANALYZE` | `THINKING` | `/exec-presence,/ethical-leader,/stakeholder-align`): Use when building executive communication clarity, applying Harvard DCE ethical leadership principles, closing stakeholder context gaps, or cultivating cross-disciplinary taste and agency.

## GitHub Quickstart
1. Unzip `agentic-skills-library.zip` into your local GitHub repository root.
2. Run `python3 _ci_and_deploy/validate_skills.py ./skills` to verify all 44 skills locally.
3. Run `bash _ci_and_deploy/setup.sh` to symlink all 44 skills into `~/.agents/skills/` and `~/.claude/skills/`.
4. Copy `_ci_and_deploy/pre-commit-config.yaml` to `.pre-commit-config.yaml` and run `pre-commit install`.
5. Commit and push: `git add . && git commit -m 'feat: initialize 10-domain 44-skill agentic library' && git push`.
