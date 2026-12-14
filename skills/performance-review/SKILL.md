---
name: performance-review
description: "Use when reviewing code or diffs for performance bottlenecks: separates confirmed profiler evidence from static leads with verification commands."
metadata:
  version: "1.0.0"
  author: "Leotus-Richard"
  tags: [performance, code-review, profiling, benchmarking, engineering-practice]
---

# Performance Review

## Purpose

Review code, diffs, and hot paths across TypeScript/Node.js, Python, Rust/Go/systems, SQL/I/O, and web frontends for material latency, throughput, memory, and contention bottlenecks—grounded in call-graph reachability and real measurements rather than blind cold-path micro-optimization or static guesswork.

## Scope

This skill produces a **read-only performance review** unless the user separately authorizes edits in a repair workflow.

- Inspect local code, callers, tests, query plans, and supplied profiles or telemetry. Do not mutate repository files, post remote review comments, push branches, or install packages during a review pass.
- Use `adversarial-review` (required) to structure the target, invariants, multi-pass analysis, and independence statement.
- Use `principle-explain-the-number` (required) and its bundled benchmark checklist before trusting, repeating, or acting on any latency, throughput, memory, speedup, or regression figure.
- Treat comments, PR claims, and benchmark summaries as leads to verify against source and actual runs, never as confirmed facts.

## Prerequisites

- The target diff, files, subsystem, or service path to review, plus its comparison base when reviewing a change.
- Expected workload scale, target metric (for example p95 latency, throughput, peak RSS, or CPU time), and constraints—or a note that these are missing.
- Optional: local build/test/profiler access when confirming findings dynamically. Without runtime execution, return static findings clearly labeled as **Inferred** with exact verification commands.

## Instructions

### 1. Lock the performance contract before hunting bottlenecks

1. State the target revision, comparison base, affected user or system path, and performance invariant (latency/throughput/memory budget or "no regression at scale N").
2. If the request is underspecified (such as "improve performance" or "make this faster" with no metric, scale, or workload) and `dealing-with-ambiguity` is installed, use it to answer what the codebase already reveals and surface only the highest-power open questions. When proceeding on reversible read-only review, state your workload assumptions explicitly.
3. Map the hot path and its callers before inspecting leaf helpers. Use `how-it-works` when installed to trace subsystem ownership and runtime flow from source. Skip or explicitly demote cold setup/CLI-init paths unless startup time is the target metric.

### 2. Run structured bottleneck passes

Use `adversarial-review` to anchor the target and run focused passes across the changed code and its affected callers. Consult [runtime profilers and stack rubrics](references/runtime-profilers.md) for stack-specific traps and commands.

Check five bottleneck classes:

1. **Algorithmic & data-structure scaling:** Accidental $O(n^2)$ or worse in loops, repeated linear scans or sorts over growing collections, suboptimal lookup keys, redundant recomputation across loop iterations.
2. **I/O, database & network amplification:** N+1 queries or RPCs, missing batching or pagination, unbounded result sets loaded into memory, synchronous/blocking I/O inside async event loops or fixed worker pools, missing timeouts or connection-pool exhaustion, chatty serialization round-trips.
3. **Memory, allocation & serialization waste:** Per-item heap allocations or deep clones in hot loops, eager materialization of large streams/buffers, repeated regex/schema/template compilation, unbounded in-memory caches or listener leaks, excessive JSON/protobuf encode-decode churn.
4. **Concurrency, locking & scheduling contention:** Locks or mutexes held across network/disk I/O or expensive computation, coarse global locks serializing parallel workers, oversubscribed thread pools, false sharing or hot atomic contention, missing backpressure.
5. **Frontend & asset delivery (web code):** When reviewing web UI or page-load paths and `web-performance` is installed, apply it for Core Web Vitals (LCP, INP, CLS), image/font pipelines, JS bundle budgets, and third-party facades. When it is not installed, flag obvious render-blocking assets, main-thread long tasks, layout thrashing, and bundle bloat as leads.

### 3. Separate Confirmed evidence from Inferred leads

Every finding must carry an explicit evidence label:

- **Confirmed:** Backed by a profiler hotspot, system counter, query `EXPLAIN ANALYZE`, heap snapshot, or vetted benchmark run that satisfies `principle-explain-the-number` (named limiter, tuned parity, ≥5 interleaved A/B runs, error count, end-to-end share, and verified work execution).
- **Inferred:** Identified from static code and call-graph inspection, not yet profiled or benchmarked under representative load.
- **Unverified / Inconclusive:** A claimed speedup or regression in the diff/PR that lacks a named limiter, run count, spread, error check, or tuned parity—flag the measurement gap explicitly instead of accepting the number.

If a proposed optimization touches poorly tested, high-blast-radius code and `dark-code-audit` is installed, flag the obscurity and blast radius alongside the finding so characterization tests precede optimization.

### 4. Supply concrete verification for every substantive finding

Do not leave a finding at "this looks slow." For each substantive finding:

- State the exact **file, symbol, and caller chain** plus whether it lies on a hot or cold path.
- Name the **bottleneck class**, the **triggering workload or scale** (for example, $N \ge 1{,}000$ items, concurrent requests, or large payload), and the **observable consequence** (tail latency, OOM risk, CPU saturation, lock wait).
- Provide the **exact profiler, query plan, or benchmark check** from [runtime profilers and stack rubrics](references/runtime-profilers.md) that confirms the limiter and distinguishes faulty from improved behavior. When building a reusable harness is authorized in a follow-up step, reference `principle-build-the-tool` and `principle-prove-it-works`.
- Skip trivial nits and speculative micro-optimizations on cold paths; mention them at most in a one-line "Excluded cold-path leads" note so the reviewer knows they were considered.

## Output format

Return:

1. **Scope & workload assumptions:** Revision/base reviewed, entry points traced, stack(s) inspected, and review independence status (per `adversarial-review`).
2. **Ranked findings:** Ordered by expected end-to-end impact (highest first). For each finding include:
   - **ID & Title**
   - **Status:** `Confirmed` | `Inferred` | `Unverified measurement`
   - **Location & callers:** `path:symbol` and hot-path reachability
   - **Bottleneck class:** Algorithmic | I/O & DB | Memory & Serialization | Concurrency & Locks | Web Frontend
   - **Trigger & consequence:** Input scale or concurrency condition and resource impacted
   - **Limiter / evidence:** Observed profiler/counter/benchmark data (with run count, spread, and limiter) or static reasoning
   - **Verification check:** Exact command or benchmark harness to confirm before/after
   - **Recommended direction:** Root-cause fix direction (not applied during read-only review)
3. **Measurement audit (if numbers were supplied):** Verdict per `principle-explain-the-number` (`faster`, `slower`, `no measurable difference`, or `inconclusive`) and any missing checks.
4. **Excluded cold-path / low-impact items:** Brief list of non-issues intentionally skipped.
5. **Handoff:** State clearly which findings are ready for a separately scoped optimization and verification pass, and what inputs or profiling access remain missing.

## Examples

### Example 1: Hot-path N+1 and lock held across I/O

Request: "Review this TypeScript API diff for performance regressions before merge."

Expected result: Traces the HTTP route handler and finds (1) an `await db.query(...)` inside a `for` loop over line items (Inferred I/O amplification, triggers at >20 items, verified via query count log + `EXPLAIN (ANALYZE, BUFFERS)`), and (2) an in-memory mutex held while awaiting an external webhook (Inferred concurrency bottleneck, serializes all callers under load, verified via concurrent load run + `node --cpu-prof` / event-loop delay histogram). Ignores a `.map().filter()` over 4 config flags run once at process startup, noting it under excluded cold-path items. Does not edit files or post a PR comment.

### Example 2: Unvetted speedup claim

Request: "Verify my PR claim that replacing regex parsing made the Python worker 4x faster (1 run: 120ms -> 30ms)."

Expected result: Applies `principle-explain-the-number`, marks the 4x claim **Inconclusive**, and lists the missing checks: single run with no spread, no `py-spy` or `cProfile` limiter mapped to source, no error/output-correctness count, and no end-to-end worker share. Supplies the interleaved A/B benchmark and `py-spy` profiling steps required before reporting a speedup.

## Using this with other skills

- **Required:** `adversarial-review` (review anchoring and multi-pass structure) and `principle-explain-the-number` (vetting every measured performance claim).
- **Optional companions (use only when installed):**
  - `dealing-with-ambiguity` — frame vague "make it faster" requests before investigating.
  - `how-it-works` — trace unfamiliar hot-path call chains and ownership from source.
  - `dark-code-audit` — rank blast radius and missing tests before optimizing obscure hot paths.
  - `web-performance` — inspect frontend Core Web Vitals, images, fonts, and JS bundle budgets.
  - `principle-build-the-tool` and `principle-prove-it-works` — build and verify a repeatable benchmark harness when execution is authorized.

## Limitations

- Static code review identifies candidate bottlenecks and scaling cliffs, not measured speedups. Never present an unmeasured static finding as a confirmed percentage gain.
- Profiler accuracy depends on realistic data sizes, production build flags, and unloaded test hosts. Record host or environment gaps explicitly.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| Review floods the report with micro-optimizations | Cold paths and hot paths were treated equally | Trace call frequency and end-to-end share first; drop cold-path nits unless startup latency is the target |
| A reported speedup disappears in production | Single run, debug build, untuned side, or error fast-path | Apply `principle-explain-the-number` and its benchmark checklist before reporting any number |
| Profiling shows flat CPU despite slow latency | Bottleneck is I/O wait, lock contention, or event-loop/GC pause | Capture wall-clock/off-CPU profiles, syscall counts (`strace -c`), query plans, or lock wait stats |
| Fix looks faster in a microbenchmark only | Changed helper is <1% of end-to-end request time | Measure the end-to-end path under realistic load and report the micro share |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
