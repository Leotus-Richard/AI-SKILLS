# Runtime Profilers and Stack Rubrics

Use this reference during a performance review to match each runtime to its primary bottleneck traps, profiling commands, and verification harnesses. Never report a profiler run's timing as a benchmark number (profilers add overhead); take timings in a separate unprofiled interleaved A/B run.

## Cross-Stack Measurement Baseline

Before trusting any local measurement:

1. Check host load (`uptime`, `nproc`) and use release/production builds with production env flags.
2. Separate **timing runs** (≥5 interleaved A/B runs: `A, B, A, B, ...`, reporting median and range) from **profiling runs** (used only to identify the limiter).
3. Verify error counts, output equivalence, and that the work actually executed (avoid dead-code elimination, unawaited promises, unconsumed iterators, or silent error fast-paths).
4. Check OS-level limiters when language profilers look flat:
   - CPU / wait split: `pidstat -u -d 1` or `top -H`
   - Syscall / I/O amplification: `strace -f -c <cmd>` (Linux)
   - Hardware counters / IPC / cache misses: `perf stat <cmd>` (Linux)

---

## TypeScript / JavaScript / Node.js

### High-Signal Bottleneck Traps
- **Event-loop blocking:** Synchronous `fs.*Sync`, `crypto.*Sync`, heavy `JSON.parse`/`JSON.stringify`, catastrophic regex backtracking, or large CPU loops running on the main thread.
- **Promise & I/O serialization:** `await` inside `for`/`for...of` loops causing sequential network/DB calls instead of bounded concurrency or batching; unbounded `Promise.all` causing connection-pool or memory spikes.
- **Allocation & V8 pressure:** Re-creating RegExp/Intl/Ajv validators per request, spreading large objects/arrays inside `reduce` (`{ ...acc, [k]: v }` is $O(n^2)$), mutating object shapes polymorphically on hot paths, retaining closures/listeners on long-lived emitters.
- **Buffer & stream misuse:** Reading whole uploads/responses into strings or Buffers (`response.text()` / `fs.readFile`) instead of streaming.

### Profiling & Benchmark Commands
- **CPU profile (built-in):** `node --cpu-prof --cpu-prof-dir=./profiles <entry.js>`
- **Heap allocation profile (built-in):** `node --heap-prof --heap-prof-dir=./profiles <entry.js>`
- **Event-loop lag:** `monitorEventLoopDelay` from `node:perf_hooks` during a load run
- **Timing & microbenchmarks:** `performance.now()` / `node:perf_hooks` (or `mitata` / `tinybench` if already in the project) alongside an end-to-end HTTP/handler run (e.g., `autocannon` or project load script)

---

## Python

### High-Signal Bottleneck Traps
- **Async event-loop blocking:** Calling blocking libraries (`requests`, `time.sleep`, sync DB drivers, heavy CPU/compression) inside `async def` coroutines instead of async drivers or bounded executor offload.
- **ORM & DB N+1 queries:** Lazy relationship traversal inside loops (Django ORM missing `select_related`/`prefetch_related`, SQLAlchemy missing `joinedload`/`selectinload`), per-row `INSERT`/`UPDATE` instead of bulk operations.
- **Pure-Python hot loops over tabular/numeric data:** Row-by-row `DataFrame.iterrows()` / Python loops over NumPy arrays instead of vectorized operations; repeated list/string concatenation or membership checks on `list` instead of `set`/`dict`.
- **Serialization & regex overhead:** Re-compiling regexes, Pydantic/dataclass validation inside tight inner loops instead of at boundaries, unnecessary `copy.deepcopy`.
- **GIL & multiprocessing overhead:** Using threads for CPU-bound Python bytecode, or pickling massive payloads across `multiprocessing` boundaries.

### Profiling & Benchmark Commands
- **Sampling wall/CPU flamegraph (low overhead, attachable):** `py-spy record -o profile.svg -- python <script.py>` (add `--native` for C extensions, `--idle` for wall-clock/I/O)
- **Deterministic call profile (built-in):** `python -m cProfile -s cumtime <script.py>`
- **Memory allocations:** `tracemalloc` (built-in) or `memray run <script.py> && memray flamegraph <output.bin>`
- **Benchmarks:** `pytest --benchmark-only` (when `pytest-benchmark` is installed) or a standalone `time.perf_counter()` interleaved harness with warmups

---

## Rust / Go / Systems

### High-Signal Bottleneck Traps
- **Unnecessary allocations & copies in hot loops:**
  - *Rust:* `.clone()` on `String`/`Vec`/`HashMap` inside loops, collecting intermediate iterators (`Vec`) when streaming iterators suffice, unbuffered `Read`/`Write` (missing `BufReader`/`BufWriter`), `format!` allocations for discardable logs, boxing small values (`Box<dyn ...>`).
  - *Go:* Slice growth without preallocated capacity (`make([]T, 0, n)`), string-to-`[]byte` conversions in loops, `fmt.Sprintf` on hot paths, values escaping to heap (increasing GC scan pause), `defer` misuse only if on ultra-hot inner loops or holding locks too long.
- **Lock contention & concurrency:**
  - Holding a `Mutex`/`RwLock` across `.await` (Rust) or network/disk I/O (Rust/Go), coarse global maps instead of sharded state, goroutine/task leaks without cancellation (`context.Context` / `CancellationToken`), false sharing on adjacent atomic counters across cores.
- **Debug-mode illusions:** Benchmarking `cargo run` (debug) instead of `cargo build --release` / `cargo bench`.

### Profiling & Benchmark Commands
- **Rust CPU flamegraph:** `cargo flamegraph --release -- <args>` (or `perf record -g target/release/<bin>`)
- **Rust benchmarks:** `cargo bench` (`criterion` / `divan`; always ensure `std::hint::black_box` prevents dead-code elimination)
- **Go CPU / heap / mutex / block profiles:**
  - `go test -bench=. -benchmem -count=5 -cpuprofile=cpu.out -memprofile=mem.out ./...`
  - `go tool pprof -top cpu.out` / `go tool pprof -alloc_space mem.out`
  - Escape analysis: `go build -gcflags='-m' ./...`
  - Compare A/B runs statistically: `benchstat before.txt after.txt`
- **Linux systems counters:** `perf stat -d <bin>` (cycles, instructions, branches, cache misses), `strace -f -c <bin>`

---

## Database / SQL & Network I/O

### High-Signal Bottleneck Traps
- **Query plan regressions:** Sequential scans on large filtered/joined tables, missing composite index matching `WHERE` + `ORDER BY`, non-sargable predicates (`WHERE LOWER(email) = ...` without functional index), `OFFSET` pagination on deep pages instead of keyset pagination.
- **Query amplification:** N+1 queries inside application loops, chatty per-row transactions (`autocommit` per row), `SELECT *` pulling wide JSONB/TEXT/BLOB columns unused by callers.
- **Pool & timeout hazards:** Unbounded concurrent queries exhausting pool slots, missing read/connect timeouts allowing slow dependencies to pile up workers.

### Verification Commands
- **PostgreSQL:** `EXPLAIN (ANALYZE, BUFFERS, FORMAT TEXT) <query>;` (check actual rows vs estimated rows, shared buffer hits/reads, and sort/hash spills to disk)
- **SQLite:** `EXPLAIN QUERY PLAN <query>;`
- **MySQL:** `EXPLAIN ANALYZE <query>;`
- **Query count assertion:** Capture SQL query count per request in an integration test and assert a bounded $O(1)$ query count as input items grow from $N=1$ to $N=100$.

---

## Web Frontend

When `web-performance` is installed, delegate detailed Core Web Vitals (LCP, INP, CLS), image/font pipelines, islands/hydration, and third-party script governance to it.

### Quick Code-Review Triggers (When Reviewing Web Code)
- **Main-thread & INP:** Expensive synchronous work in input/scroll/resize handlers, layout thrashing (interleaved DOM reads like `getBoundingClientRect()` and style writes inside a loop), rendering huge unvirtualized lists/tables, redundant re-renders from unstable references or broad context providers.
- **LCP & network waterfalls:** Hero images lazy-loaded (`loading="lazy"`) or missing `fetchpriority="high"` / dimensions, client-side fetch waterfalls (`useEffect` chains) blocking primary content, synchronous render-blocking `<script>` or bloated webfont subsets.
- **Bundle & hydration bloat:** Importing entire utility/icon/date/chart libraries into client bundles instead of tree-shakable or server-only imports, hydrating static marketing/content sections unnecessarily.

### Verification Commands
- **Bundle inspection:** Project build stats / source-map explorer / Vite/Webpack bundle analyzer on a production build (`npm run build`).
- **Runtime audit:** Project-installed Lighthouse CLI (`lighthouse <url> --only-categories=performance`, without unpinned package downloads) or Playwright/DevTools Performance trace across ≥5 runs on production builds (not dev/HMR servers).
