# Async and tasks

Checked against declarations in gpui 0.2.2 and Zed commit `a36d4850`; not compiled. Where the two differ, the text says so.

## Two executors

- **Foreground:** runs futures on the main thread, between frames. Code here may touch entities and windows. `cx.spawn(...)` uses it.
- **Background:** runs `Send` futures on other threads. Code here cannot touch entities. `cx.background_spawn(...)` and `cx.background_executor().spawn(...)` use it.

`render`, event handlers and action handlers all run on the main thread. Anything slow inside them, such as file reads, network calls, parsing or large computations, freezes the window until it returns.

## Spawning

On `App`, the closure receives an async context:

```rust
cx.spawn(async move |cx| {
    // cx: &mut AsyncApp
})
.detach();
```

On a view's `Context`, it also receives a weak handle to the view:

```rust
cx.spawn(async move |this, cx| {
    // this: WeakEntity<Self>, cx: &mut AsyncApp
    this.update(cx, |this, cx| {
        this.status = "done".into();
        cx.notify();
    })
    .ok();
})
.detach();
```

`cx.spawn_in(window, async move |this, cx| ...)` is the same with an `AsyncWindowContext`, for work that must touch the window afterwards.

These take async closures, written `async move |args| { ... }`. Use that form, as every upstream example does; it is what lets the body use `cx` across an `await`.

## Background work, then update the view

```rust
fn reload(&mut self, cx: &mut Context<Self>) {
    let path = self.path.clone();
    let read = cx.background_spawn(async move { std::fs::read_to_string(path) });

    self.loading = Some(cx.spawn(async move |this, cx| {
        let result = read.await;
        this.update(cx, |this, cx| {
            match result {
                Ok(text) => this.text = text.into(),
                Err(error) => this.error = Some(error.to_string().into()),
            }
            cx.notify();
        })
        .ok();
    }));
}
```

- The blocking read happens on a background thread.
- The foreground task awaits it, then updates the view through the weak handle.
- `this.update` on a `WeakEntity` returns a `Result`, because the view may have been dropped while the work ran. `.ok()` discards that case on purpose.
- The task is stored in a field, here `loading: Option<Task<()>>`. Starting a new reload replaces it, which cancels the old one.

To wait, use the executor's timer, not a thread sleep: `cx.background_executor().timer(Duration::from_millis(500)).await`.

## Task lifetime

A `Task` is a future. It is marked must-use because of this rule:

- **Dropping a task cancels it.** A `cx.spawn(...)` whose result is ignored never finishes.
- `.detach()` lets it run to completion with no way to get its result.
- Storing it in a field ties it to the owner: when the view is dropped or the field is overwritten, the work stops.
- Awaiting it from another task yields its output.

Choose deliberately. Detach fire-and-forget work. Store anything that should stop when its view goes away or when a newer request replaces it.

For a task that returns a `Result`, `.detach_and_log_err(cx)` detaches it and logs a failure instead of dropping the error silently.

## What can fail in async code

| Call from an async context | Published 0.2.2 | Zed source at `a36d4850` |
| --- | --- | --- |
| `weak.update(cx, ...)`, `weak.read_with(cx, ...)` | `Result` | `Result` |
| `entity.update(cx, ...)`, `entity.read_with(cx, ...)` on a strong handle | `Result` | The value directly |
| `cx.update(...)` on `AsyncApp` | `Result` | The value directly |
| Anything that needs the window, on `AsyncWindowContext` | `Result` | `Result` |

When moving code between the two, the compiler reports each place as a type mismatch on `?`, `.ok()` or `.unwrap()`. Fix them one by one from the table. Do not add or remove error handling blindly.

Prefer the weak handle that `cx.spawn` gives you inside async closures. A strong handle captured by a long-running task keeps the entity alive until the task ends.

## Tests

With the `test-support` feature enabled for test builds, `#[gpui::test]` supplies a `TestAppContext` and a deterministic executor.

```rust
#[gpui::test]
async fn detached_work_runs_when_the_test_yields(cx: &mut TestAppContext) {
    let counter = cx.new(|cx| Counter::new(cx));

    // bump_later spawns a detached task that adds 50 to the count
    counter.update(cx, |counter, cx| counter.bump_later(cx));
    assert_eq!(counter.read_with(cx, |counter, _cx| counter.count), 0);

    cx.run_until_parked();
    assert_eq!(counter.read_with(cx, |counter, _cx| counter.count), 50);
}
```

- Effects of an `update`, such as observers and event subscribers, run as soon as that `update` returns.
- Spawned tasks do not run until the test yields. `cx.run_until_parked()` runs everything that is ready.
- `entity.read(cx)` is not available on a `TestAppContext`. Use `read_with`.
- A test that awaits something outside GPUI's scheduler, such as a real thread, a real file or a real socket, panics unless it first calls `cx.executor().allow_parking()`. Prefer a fake for the outside system.
- For anything that depends on the element tree, such as action dispatch through focus, open a window in the test and wrap it: `VisualTestContext::from_window(window.into(), cx)`. The counter example, `example-counter.md`, includes such a test.
