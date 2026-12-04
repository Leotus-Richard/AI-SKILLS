---
name: plan-otel-genai-tracing
description: "Use when designing OpenTelemetry gen_ai.* span schemas, validating emitted telemetry with Weaver live-check Rego advisors, or debugging platform auth failures in KQL and Datadog."
license: Apache-2.0
compatibility: "Tool-agnostic agentskills.io skill (Claude Code, OpenAI Codex, Gemini CLI, Cursor, VS Code Copilot, OpenCode, Microsoft Agent Framework)."
metadata:
  domain: "D4-observability-evals"
  drive_folder: "04_Observability_Evals_Reliability"
  version: "1.0.0"
  autonomy_tier: "L2-ANALYZE"
  model_tier: "WORKHORSE"
  triggers: "/plan-otel,/weaver-check"
  refusal_codes: "nonstandard_span_name,weaver_violation_unresolved,span_status_ok_set_by_instrumentation"
---

# Plan OTEL Genai Tracing

## Activation & Scope
Use when designing OpenTelemetry gen_ai.* span schemas, validating emitted telemetry with Weaver live-check Rego advisors, or debugging platform auth failures in KQL and Datadog.

## Leading Words & Cognitive Stance
> Plan span schemas before writing instrumentation; validate live OTLP spans with Weaver Rego advisors; leave success span status UNSET.

## Standardised Operating Procedure
1. Design the OpenTelemetry GenAI span hierarchy: create_agent / invoke_agent -> chat -> execute_tool using standard gen_ai.* and mcp.* attributes (gen_ai.request.model, gen_ai.usage.input_tokens/output_tokens, gen_ai.agent.*, gen_ai.evaluation.*).
2. Configure standard metrics histograms: gen_ai.client.operation.duration and gen_ai.client.token.usage (filtered by gen_ai.token.type) alongside tail-based Collector sampling.
3. Enable native OTel telemetry export from developer and production runtimes (VS Code Copilot, OpenAI Codex, Claude Code, MAF, Spring AI).
4. Validate live OTLP traces via weaver registry live-check (--advice-policies, --report-only) ensuring zero missing_attribute, type_mismatch, or span_status_ok_set_by_instrumentation violations.
5. Correlate cross-boundary OAuth and Managed Identity failures using Azure Log Analytics KQL (Front Door/WAF diagnostic logs) and Datadog distributed traces.

## Poka-Yoke Guardrails & Jidoka Stop Conditions
- Never set span status.code to OK inside instrumentation libraries (leave UNSET; OK is reserved for application code).
- Store tamper-resistant agent reasoning traces outside the agent's writable reach.

## Verification & Evaluation Checks
- Weaver live-check reports 0 violation-level findings across a full end-to-end multi-tool trace.
- Every tool call span records inputs, outputs, latency, tokens, and caller/agent identity.

## Reference Links
- [OpenTelemetry GenAI Observability Blog (2026)](https://opentelemetry.io/blog/2026/genai-observability/)
- [OTel Agent Harness GenAI Instrumentation](https://opentelemetry.io/blog/2026/agent-harness-genai-instrumentation/)
- [OTel GenAI Agent Spans Semantic Conventions](https://github.com/open-telemetry/semantic-conventions-genai/blob/main/docs/gen-ai/gen-ai-agent-spans.md)
- [OTel GenAI Registry Attributes](https://opentelemetry.io/docs/specs/semconv/registry/attributes/gen-ai/)
- [Braintrust OpenTelemetry LLM Tracing Guide](https://www.braintrust.dev/articles/opentelemetry-llm-tracing-guide)
- [Observability in the AI-Native Era (Packt)](https://github.com/PacktPublishing/Observability-in-the-AI-Native-Era)
