# Setup and versions

Everything here was read from two snapshots and not compiled:

- **Published:** `gpui` 0.2.2 on crates.io, published 22 October 2025.
- **Zed source:** the Zed repository at commit `a36d4850f3c087bfef8a3552e2e15d72d97efdf4` (29 November 2026), folder `crates/gpui`. Its `Cargo.toml` still says version 0.2.2, but the API has moved on.

State of the project on 29 November 2026:

- crates.io's newest `gpui` was still 0.2.2.
- `gpui_platform`, which the Zed-source README tells you to add, was not on crates.io.
- A separate `zed-industries/gpui` repository existed and held only a short README saying more was coming.

Expect this to change. Check crates.io and the repository before starting a new project.

## Which GPUI does this project use?

Read `Cargo.lock` first. The `source` line of the `gpui` package says where it came from:

- A `registry+` source with version 0.2.2 is the published line.
- A `git+https://github.com/zed-industries/zed` source ends in the commit that was built. That is the Zed-source line; compare the commit with the one above.
- Any other git URL or a differently named crate is a fork. Read that fork's own source. Nothing here is guaranteed to match it.

Without a lockfile, the code tells you:

- `Application::new().run(...)` is the published line.
- `gpui_platform::application().run(...)` is the Zed-source line.

## Dependency lines

Published line. The upstream README writes `version = "*"`; pin a version instead so a later release does not change the API under you.

```toml
[dependencies]
gpui = "0.2.2"
```

Zed-source line. Both crates come from the same repository and must use the same revision. Replace `REV` with a full commit hash.

```toml
[dependencies]
gpui = { git = "https://github.com/zed-industries/zed", rev = "REV" }
gpui_platform = { git = "https://github.com/zed-industries/zed", rev = "REV", features = ["font-kit", "wayland", "x11"] }
```

That feature list is the README's cross-platform default. Per platform:

- **macOS:** `font-kit`. Without it text is laid out but no glyphs are drawn.
- **Linux and FreeBSD:** at least one of `wayland` and `x11`.
- **Windows:** no feature is required.

A git dependency on the Zed repository builds GPUI together with the workspace crates it depends on, so the first build is long. This form follows normal Cargo rules for a crate inside a git workspace; it was not built here.

For tests, enable GPUI's `test-support` feature in test builds. `TestAppContext` and the test module are only exported with it.

```toml
[dev-dependencies]
gpui = { version = "0.2.2", features = ["test-support"] }
```

Use the same source as the main dependency: the git form with the same `REV` on the Zed-source line.

## Toolchain and platform prerequisites

- Both snapshots use Rust edition 2024, and the README asks for the latest stable Rust. At the pinned commit the Zed repository's own toolchain file selects 1.100.0.
- The spawn functions take async closures (`async move |cx| ...`), so an old toolchain fails on them.
- **macOS:** the README requires Xcode and its command line tools, because rendering uses Metal.
- **Linux and Windows:** the pinned README does not list packages. Read the compiler and linker errors and the project's own setup notes. Do not guess package names.

These are things the user installs. Report what is missing; do not install it unasked.

## Entry point

Zed-source line:

```rust
use gpui::{App, Bounds, WindowBounds, WindowOptions, prelude::*, px, size};

fn main() {
    gpui_platform::application().run(|cx: &mut App| {
        let bounds = Bounds::centered(None, size(px(500.), px(500.)), cx);
        cx.open_window(
            WindowOptions {
                window_bounds: Some(WindowBounds::Windowed(bounds)),
                ..Default::default()
            },
            |_window, cx| cx.new(|_cx| RootView::default()),
        )
        .unwrap();
        cx.activate(true);
    });
}
```

Published line: the same, except the first line of `main` is `gpui::Application::new().run(|cx: &mut App| {`.

`open_window` takes the options and a closure that returns the root view as an `Entity` of a type implementing `Render`. It returns a `Result` holding a `WindowHandle`. `RootView` stands for your own view type.

## Differences between the two snapshots

| Area | Published 0.2.2 | Zed source at `a36d4850` |
| --- | --- | --- |
| Create the app | `gpui::Application::new()` | `gpui_platform::application()`, or `Application::with_platform(...)` |
| App without windows | `Application::headless()` | `gpui_platform::headless()` |
| Focus a handle | `window.focus(&handle)` and `handle.focus(window)` | `window.focus(&handle, cx)` and `handle.focus(window, cx)` |
| `Entity::update` and `read_with` in an async context | Return a `Result` | Return the value directly |
| `AsyncApp::update` | Returns a `Result` | Returns the value directly |
| `WeakEntity::update` and window handle updates | Return a `Result` | Return a `Result` |
| `App::on_window_closed` callback | Receives `&mut App` | Receives `&mut App` and the `WindowId` |
| Quit when the last window closes | Do it yourself in `on_window_closed` | `Application::with_quit_mode(QuitMode::...)`; the default is explicit quit on macOS and quit on last window elsewhere |
| `detach_and_log_err` | Method on a task of a `Result` | Same call, provided by the `TaskExt` trait in the prelude |
| `secondary-` in `KeyBinding::new` | Resolved for the compile target | Not resolved; the call panics. Use `KeyBinding::load` |

The parts used most are the same in both: `Render::render(&mut self, window, cx)`, `cx.new`, `cx.notify`, `cx.listener`, `actions!`, `cx.bind_keys`, `cx.on_action`, `div()` and the styling methods, `uniform_list`, `cx.spawn` with an async closure, and `Task` cancellation on drop.

## Upstream examples

The crate's `examples` folder is the best reference for the version in use. In a checkout of the Zed repository they run from the root as `cargo run -p gpui --example hello_world`. Useful starting points named by the upstream examples README: `hello_world`, `input`, `uniform_list`, `testing`, `scrollable`, `popover`, `set_menus`, `window` and `on_window_close_quit`.

Read the examples that ship with the version the project uses. The published crate contains its own `examples` folder, written against its own API. It is smaller than the one in current Zed source: `testing` and `popover`, for instance, are not in 0.2.2.
