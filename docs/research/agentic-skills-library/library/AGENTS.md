# AGENTS.md — Domain-Grouped Agentic Skills Control Plane

## Operating Invariants
1. **Smart Zone Hygiene:** Keep active session context inside 120,000-150,000 tokens. Load only skill metadata at startup; activate full `SKILL.md` playbooks strictly on demand.
2. **T0-T5 Authority Precedence:** Enforce `T0 (Live APIs/Public Records) > T1 (Law/Policy) > T2 (Benchmarks/Docs) > T3 (Runbooks) > T4 (Tickets/Logs) > T5 (Informal Chat)`. Tag analytical claims `[V]`, `[I]`, `[B]`, or `[U]`.
3. **Jidoka & Harness Lock:** Never edit CI workflows, test runners, or linter configs in automated runs. Never print or leak secrets. Fail closed with explicit `refusal_codes`.

## Domain Router (10 Domains, 44 Skills)
- **`00_Meta_Skills_Lifecycle/`** (`skills/meta/`) — Meta-Skills & Skill Lifecycle Engineering: `create-and-maintain-skill`, `evaluate-skill-ci`, `audit-repo-agent-readiness`, `extract-decision-skill`
- **`01_Enterprise_Agent_Architecture/`** (`skills/architecture/`) — Enterprise Agent Architecture & Knowledge Planes: `design-two-plane-agent`, `model-domain-ontology`, `design-hybrid-rag-authority`, `select-agent-framework`, `architect-multi-agent-patterns`
- **`02_Data_Search_Applied_ML/`** (`skills/data-search-ml/`) — Data, Search & Applied ML Engineering: `engineer-ai-powered-search`, `build-fabric-onelake-analytics`, `operate-gcp-aiml-idp-and-gpu-clusters`, `orchestrate-hitl-ml-and-finetuning`
- **`03_Agentic_SDLC_Software_Factories/`** (`skills/sdlc-platform/`) — Agentic SDLC, Software Factories & Platform Engineering: `grill-and-model-domain`, `wayfinder-dag-planner`, `exec-plan-tdd-slice`, `operate-tps-agent-factory`, `assess-agentic-maturity-and-dora`
- **`04_Observability_Evals_Reliability/`** (`skills/observability-evals/`) — Observability, Evaluation & Reliability Operations: `plan-otel-genai-tracing`, `build-agentic-eval-harness`, `redteam-and-reflex-monitor`, `run-rca-and-reflexion`
- **`05_Security_Governance_Verticals/`** (`skills/governance-verticals/`) — Security, Governance, Supply Chain & Regulated Verticals: `design-zero-trust-mcp-gateway`, `automate-supply-chain-and-threat-modeling`, `govern-bfsi-agent-sdlc`, `architect-healthcare-fhir-sdlc`, `audit-agent-ethics-and-xai`
- **`06_SMB_Consulting_TOC_Flywheel/`** (`skills/smb-flywheel/`) — Small-Business Consulting, TOC & Productized Delivery: `diagnose-smb-toc-race`, `render-smb-persona-report`, `provision-smb-ai-pilots`, `run-business-audit-and-diligence`
- **`07_Product_Design_BrandOS_GTM/`** (`skills/product-design-gtm/`) — Product Craft, Design Systems & GTM Systems: `architect-purpose-directed-design-system`, `govern-brandos-creative-mcp`, `audit-ux-accessibility-and-conversion`, `design-gtm-moats-and-rapid-prototypes`
- **`08_Cognitive_Mastery_Thinking_Writing/`** (`skills/thinking-learning/`) — Cognitive Mastery, Thinking Systems & Writing: `design-alter-curriculum`, `think-first-principles-dare`, `diagnose-system-dart`, `craft-voice-edge-content`
- **`09_Career_Leadership_Interviews/`** (`skills/career-leadership/`) — Career Strategy, Leadership & Interview Mastery: `accelerate-career-and-visibility`, `tailor-ats-resume-and-portfolio`, `coach-tech-interviews`, `plan-career-roadmap-and-negotiation`, `develop-executive-presence-and-influence`

## Verification & Install Commands
- Install symlinks across local clients: `bash _ci_and_deploy/setup.sh`
- Run offline Tier-1 validator: `python3 _ci_and_deploy/validate_skills.py ./skills`
- Run NVIDIA SkillEvaluator: `skillevaluator validate ./skills/<domain>/<skill> --tiers 1`
