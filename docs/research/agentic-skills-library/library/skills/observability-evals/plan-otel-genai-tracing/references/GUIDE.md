# Reference Guide: `plan-otel-genai-tracing`

- **Domain:** `D4` (`04_Observability_Evals_Reliability`)
- **Autonomy Tier:** `L2-ANALYZE`
- **Recommended Model Tier:** `WORKHORSE`
- **Triggers:** `/plan-otel,/weaver-check`

## Refusal Codes Contract
- `nonstandard_span_name`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `weaver_violation_unresolved`: Halt execution, log Andon reason, and escalate or request missing prerequisites.
- `span_status_ok_set_by_instrumentation`: Halt execution, log Andon reason, and escalate or request missing prerequisites.

## Authoritative Sources & Links
- [OpenTelemetry GenAI Observability Blog (2026)](https://opentelemetry.io/blog/2026/genai-observability/)
- [OTel Agent Harness GenAI Instrumentation](https://opentelemetry.io/blog/2026/agent-harness-genai-instrumentation/)
- [OTel GenAI Agent Spans Semantic Conventions](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md)
- [OTel GenAI Registry Attributes](https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/)
- [Braintrust OpenTelemetry LLM Tracing Guide](https://www.braintrust.dev/articles/opentelemetry-llm-tracing-guide)
- [Observability in the AI-Native Era (Packt)](https://github.com/PacktPublishing/Observability-in-the-AI-Native-Era)

## Local Workspace Enrichment Checklist
- Add project-specific schemas, scripts, or fixture test cases under `scripts/` and `assets/`.
- Keep `SKILL.md` under 250 lines (hard cap 500 lines / 32 KiB) so startup discovery stays within the 120k-150k Smart Zone.
