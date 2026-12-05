# State and contexts

Checked against declarations in gpui 0.2.2 and Zed commit `a36d4850`; not compiled. Where the two differ, the text says so.

## The model

- The `App` owns the data of every entity. Your code holds handles.
- `Entity<T>` is a strong, clonable handle to a `T` owned by the app. `WeakEntity<T>` is the non-owning form; get one with `entity.downgrade()` and turn it back with `upgrade()`, which returns an `Option`.
- A **view** is an entity whose type implements `Render`. A window has one root view.
- You reach entity data only through a context. That is how GPUI knows what changed and what to repaint.

## Contexts and what they are for

- `App`: the root context. Passed as `cx: &mut App` to the launch callback and to most element callbacks.
- `Context<T>`: passed when you create or update an `Entity<T>`. It dereferences to `App`, so anything that takes `&mut App` accepts it, and it adds entity services such as `notify`, `emit`, `observe`, `subscribe`, `spawn` and `listener`.
- `AsyncApp` and `AsyncWindowContext`: owned contexts for async code, given to the closures you pass to `spawn` and `spawn_in`.
- `TestAppContext` and `VisualTestContext`: test versions, available with the `test-support` feature.
- `Window` is not a context. Functions that need the window receive it as a separate `window: &mut Window` argument next to `cx`.

## Create, read, update

```rust
struct Counter {
    count: usize,
}

// cx is &mut App or any Context
let counter: Entity<Counter> = cx.new(|_cx| Counter { count: 0 });

let current = counter.read(cx).count;

counter.update(cx, |counter, cx| {
    counter.count += 1;
    cx.notify();
});
```

- `cx.new` takes a closure that receives a `Context` for the new entity and returns the value.
- `entity.read(cx)` needs a `&App` and returns a reference. In tests and async code use `entity.read_with(cx, |value, _cx| ...)`.
- `entity.update(cx, |value, cx| ...)` gives mutable access plus a `Context` for that entity, and returns whatever the closure returns.
- `cx.notify()` tells observers, and the window showing the view, that the entity changed. Nothing repaints without it.
- Inside an entity's own methods, `cx.entity()` returns a strong handle to itself and `cx.weak_entity()` a weak one.

## Observe: react to another entity changing

```rust
let second = cx.new(|cx: &mut Context<Counter>| {
    cx.observe(&first, |second, first, cx| {
        second.count = first.read(cx).count * 2;
    })
    .detach();

    Counter { count: 0 }
});
```

The callback runs after `first` calls `cx.notify()`. Called on a `Context`, `observe` passes the observing entity's own state, the observed handle and a context. Called on `App`, it passes only the observed handle and `&mut App`.

## Emit and subscribe: typed events

```rust
struct Change {
    increment: usize,
}

impl EventEmitter<Change> for Counter {}

// inside an update of the emitting entity
cx.emit(Change { increment: 2 });

// inside the subscriber's constructor or update
cx.subscribe(&counter, |subscriber, _emitter, event, _cx| {
    subscriber.count += event.increment * 2;
})
.detach();
```

`cx.emit` only compiles when the entity's type implements `EventEmitter` for that event type. Use `observe` for "something changed, re-read it" and `subscribe` for "this specific thing happened".

## Subscriptions have a lifetime

`observe`, `subscribe`, `on_window_closed` and similar calls return a `Subscription`. Dropping it cancels the callback. Either:

- store it in a field of the entity that owns the relationship, so it ends with that entity, or
- call `.detach()`, so it lasts until the entities it refers to are dropped.

Discarding the return value is the usual reason a callback never fires. The type is marked must-use, so the compiler warns.

## Window-aware variants

Callbacks that need the window have `_in` forms that take a `window` argument and pass `&mut Window` to the callback: `observe_in`, `subscribe_in`, `spawn_in`, `defer_in`, and `entity.update_in` from a window-aware context. Use them when the reaction must focus something, measure, or open a prompt.

## Globals

App-wide state that is not tied to one window:

```rust
struct Theme {
    accent: gpui::Hsla,
}

impl Global for Theme {}

cx.set_global(Theme { accent: gpui::blue() });
let accent = cx.global::<Theme>().accent;
cx.update_global::<Theme, _>(|theme, _cx| theme.accent = gpui::red());
```

- `cx.global` panics when the global was never set. `cx.try_global` returns an `Option`.
- `cx.observe_global::<Theme>(...)` runs a callback when the global is set or mutably accessed.
- Prefer an entity when only part of the app needs the state. A global is reachable from everywhere.

## Windows

- `cx.open_window(options, |window, cx| ...)` returns a `Result` holding a `WindowHandle` typed by the root view.
- `handle.update(cx, |root, window, cx| ...)` runs code against the root view and its window. It returns a `Result`, because the window may be closed.
- `cx.windows()` lists open windows. `window.remove_window()` closes the current one.
- `cx.on_window_closed(...)` runs after a window closes. See setup and versions, `setup-and-versions.md`, for the callback's arguments in each version and for quit behavior.
- `cx.quit()` ends the app.

## Re-entrancy

While an entity is being updated the app has lent its data out. Reading or updating the same entity again from inside that update panics with a message of the form "cannot update ... while it is already being updated". Typical causes:

- an event handler on a view that updates a child, which in its update calls back into the parent synchronously;
- calling `entity.update(cx, ...)` on `cx.entity()` inside the entity's own method.

Fixes: take what you need from `self` directly since you already hold it, emit an event and let the other side react, or schedule the work with `cx.defer(|cx| ...)`, which runs after the current update finishes.

## Ownership habits

- A parent view stores `Entity` handles for the children it owns and renders.
- A child that needs to reach its parent stores a `WeakEntity`, or emits events the parent subscribes to. Two strong handles pointing at each other keep both alive for the life of the app.
- Callbacks stored for later, such as async closures and listeners kept in fields, capture weak handles.
