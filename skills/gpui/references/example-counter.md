# Example: a counter app

A complete small app: one window, one view, a button, three key bindings and a test. Use it as the starting shape for a new app, or as a reference for how the pieces connect.

It is written for the Zed-source line at commit `a36d4850` and modelled on the upstream `testing` and `input` examples. It was checked against the declarations at that commit. **It was not compiled or run.** Build it before relying on it, and expect small fixes if the version in use differs.

## Cargo.toml

Replace `REV` with the full commit hash the project pins.

```toml
[package]
name = "counter"
version = "0.1.0"
edition = "2024"

[dependencies]
gpui = { git = "https://github.com/zed-industries/zed", rev = "REV" }
gpui_platform = { git = "https://github.com/zed-industries/zed", rev = "REV", features = ["font-kit", "wayland", "x11"] }

[dev-dependencies]
gpui = { git = "https://github.com/zed-industries/zed", rev = "REV", features = ["test-support"] }
```

## src/main.rs

```rust
use gpui::{
    App, Bounds, Context, FocusHandle, Focusable, KeyBinding, Window, WindowBounds, WindowOptions,
    actions, div, prelude::*, px, rgb, size,
};

actions!(counter, [Increment, Decrement, Quit]);

struct Counter {
    count: i32,
    focus_handle: FocusHandle,
}

impl Counter {
    fn new(cx: &mut Context<Self>) -> Self {
        Self {
            count: 0,
            focus_handle: cx.focus_handle(),
        }
    }

    fn increment(&mut self, _: &Increment, _window: &mut Window, cx: &mut Context<Self>) {
        self.count += 1;
        cx.notify();
    }

    fn decrement(&mut self, _: &Decrement, _window: &mut Window, cx: &mut Context<Self>) {
        self.count -= 1;
        cx.notify();
    }
}

impl Focusable for Counter {
    fn focus_handle(&self, _cx: &App) -> FocusHandle {
        self.focus_handle.clone()
    }
}

impl Render for Counter {
    fn render(&mut self, _window: &mut Window, cx: &mut Context<Self>) -> impl IntoElement {
        div()
            .id("counter")
            .key_context("Counter")
            .track_focus(&self.focus_handle)
            .on_action(cx.listener(Self::increment))
            .on_action(cx.listener(Self::decrement))
            .flex()
            .flex_col()
            .gap_4()
            .size_full()
            .justify_center()
            .items_center()
            .bg(rgb(0x1e1e2e))
            .text_color(rgb(0xcdd6f4))
            .child(div().text_3xl().child(format!("{}", self.count)))
            .child(
                div()
                    .id("increment")
                    .px_4()
                    .py_2()
                    .rounded_md()
                    .cursor_pointer()
                    .bg(rgb(0x313244))
                    .hover(|style| style.bg(rgb(0x45475a)))
                    .on_click(cx.listener(|this, _event, window, cx| {
                        this.increment(&Increment, window, cx)
                    }))
                    .child("Add one"),
            )
            .child(div().text_sm().child("Up and Down change the count"))
    }
}

fn main() {
    gpui_platform::application().run(|cx: &mut App| {
        cx.bind_keys([
            KeyBinding::new("up", Increment, Some("Counter")),
            KeyBinding::new("down", Decrement, Some("Counter")),
            KeyBinding::new("cmd-q", Quit, None),
        ]);
        cx.on_action(|_: &Quit, cx| cx.quit());

        let bounds = Bounds::centered(None, size(px(300.), px(200.)), cx);
        cx.open_window(
            WindowOptions {
                window_bounds: Some(WindowBounds::Windowed(bounds)),
                ..Default::default()
            },
            |window, cx| {
                let counter = cx.new(|cx| Counter::new(cx));
                counter.focus_handle(cx).focus(window, cx);
                counter
            },
        )
        .unwrap();
        cx.activate(true);
    });
}

#[cfg(test)]
mod tests {
    use super::*;
    use gpui::{TestAppContext, VisualTestContext};

    #[gpui::test]
    fn up_action_increments(cx: &mut TestAppContext) {
        let window = cx.update(|cx| {
            cx.open_window(Default::default(), |_, cx| cx.new(|cx| Counter::new(cx)))
                .unwrap()
        });
        let mut cx = VisualTestContext::from_window(window.into(), cx);
        let counter = window.root(&mut cx).unwrap();

        let focus_handle = counter.read_with(&cx, |counter, _| counter.focus_handle.clone());
        cx.update(|window, cx| {
            focus_handle.dispatch_action(&Increment, window, cx);
        });

        assert_eq!(counter.read_with(&cx, |counter, _| counter.count), 1);
    }
}
```

## How the pieces connect

1. `actions!` declares the commands. Nothing happens until something handles them.
2. The view owns a `FocusHandle`, attaches it with `track_focus`, and names its key context `"Counter"`.
3. `on_action(cx.listener(...))` on that same element connects each action to a method on the view.
4. `bind_keys` maps keystrokes to actions. The `Some("Counter")` bindings apply only while focus is inside the element with that context. The `None` binding applies everywhere and is answered by the global `cx.on_action`.
5. The window's build closure focuses the view. Without that step the arrow keys do nothing until something is focused.
6. Each handler changes a field and calls `cx.notify()`, which schedules `render`.
7. The button reuses the action handler, so the click and the key take the same path.

## Changes for published gpui 0.2.2

- `Cargo.toml`: `gpui = "0.2.2"` in both sections, with the `test-support` feature in the dev section. Remove `gpui_platform`.
- Add `Application` to the `use gpui::{...}` list and start with `Application::new().run(|cx: &mut App| {`.
- Focus without the context argument: `counter.focus_handle(cx).focus(window);`.
- The test is modelled on an upstream example that exists only in Zed source. Check `VisualTestContext` and `dispatch_action` against the 0.2.2 declarations before relying on it there.

## Platform notes

- `cmd-q` is Command-Q on macOS. On Linux and Windows `cmd` is the Super or Windows key, so bind `ctrl-q` there as well if the app should quit from the keyboard.
- On macOS the Zed-source line does not quit when the last window closes unless a quit mode or an `on_window_closed` handler says so. See [setup and versions](setup-and-versions.md).
