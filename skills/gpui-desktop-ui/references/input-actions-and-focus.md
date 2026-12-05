# Input, actions and focus

Checked against declarations in gpui 0.2.2 and Zed commit `a36d4850`; not compiled. Where the two differ, the text says so.

## Mouse handlers

Handlers are chained onto elements. Each receives the event, the window and the app context:

```rust
div()
    .id("save")
    .on_click(|_event, _window, _cx| {
        // runs on a completed click
    })
```

Common ones:

- `on_click` (needs an id): a click on the element. The event is a `ClickEvent`.
- `on_mouse_down(MouseButton::Left, ...)` and `on_mouse_up(MouseButton::Left, ...)`: a `MouseDownEvent` or `MouseUpEvent` with `position`, `modifiers` and `click_count`.
- `on_mouse_move`, `on_scroll_wheel`.
- `on_hover` (needs an id): called with `&bool` when the hover state changes.
- `on_key_down`, `on_key_up`: raw key events. Prefer actions for anything that is a command.

### Reaching view state from a handler

The plain closures above receive `&mut App`, not your view. Wrap a closure with `cx.listener` inside `render` to get the view and its `Context`:

```rust
.on_click(cx.listener(|this, _event, _window, cx| {
    this.count += 1;
    cx.notify();
}))
```

A method with the matching shape can be passed by name:

```rust
fn on_mouse_down(&mut self, event: &MouseDownEvent, window: &mut Window, cx: &mut Context<Self>) {
    // ...
}

// in render
.on_mouse_down(MouseButton::Left, cx.listener(Self::on_mouse_down))
```

`cx.listener` holds the view weakly, so a handler does not keep a closed view alive.

## Actions

An action is a named command. Keys are bound to actions, and elements handle actions. That keeps shortcuts, menus and buttons on one code path.

Declare unit actions with the macro. The first argument is a namespace:

```rust
use gpui::actions;

actions!(counter, [Increment, Decrement, Reset]);
```

An action that carries data derives `Action`:

```rust
#[derive(Clone, PartialEq, serde::Deserialize, schemars::JsonSchema, gpui::Action)]
#[action(namespace = counter)]
pub struct Add {
    pub amount: i32,
}
```

The derive needs `Clone` and `PartialEq`. It also needs `serde::Deserialize` and `schemars::JsonSchema`, unless you add `no_json` inside the `action` attribute. Two actions registered under the same name panic when the app is created.

The older `docs/key_dispatch.md` inside the crate shows a `#[gpui::action]` attribute. Neither snapshot exports one; use `actions!` or the derive.

### Handling an action

A handler takes the action by reference, then the window and the view's context:

```rust
impl Counter {
    fn increment(&mut self, _: &Increment, _window: &mut Window, cx: &mut Context<Self>) {
        self.count += 1;
        cx.notify();
    }
}

impl Render for Counter {
    fn render(&mut self, _window: &mut Window, cx: &mut Context<Self>) -> impl IntoElement {
        div()
            .key_context("Counter")
            .track_focus(&self.focus_handle)
            .on_action(cx.listener(Self::increment))
    }
}
```

App-wide commands such as Quit register on the app instead, once at startup:

```rust
cx.on_action(|_: &Quit, cx| cx.quit());
```

A global handler runs at the end of dispatch, so it only runs when no element handled the action or a handler called `cx.propagate()`.

## Key bindings

Bind keys once, in the launch callback:

```rust
cx.bind_keys([
    KeyBinding::new("up", Increment, Some("Counter")),
    KeyBinding::new("down", Decrement, Some("Counter")),
    KeyBinding::new("cmd-q", Quit, None),
]);
```

- The third argument is the key context. `Some("Counter")` applies only while focus is inside an element that declared `.key_context("Counter")`. `None` applies everywhere.
- Keystroke syntax: modifiers joined to the key with `-`. The modifiers are `ctrl`, `alt`, `shift`, `fn`, and `cmd` (also written `super` or `win`) for the platform key. A sequence is written with a space: `"cmd-k left"`.
- `cmd` is the Command key on macOS and the Super or Windows key elsewhere. A shortcut meant to be Command on macOS and Control elsewhere needs two bindings chosen per platform, or the `secondary` modifier, which behaves differently in the two snapshots; see setup and versions, `setup-and-versions.md`.
- `KeyBinding::new` panics on a keystroke or context it cannot parse. That happens at startup, so a typo fails fast.

## Focus

Key dispatch starts at the focused element and walks up through its ancestors. When nothing is focused it starts at the window's root. So an element that tracks a focus handle or declares a key context receives actions only while focus is inside it.

1. Create a handle when the view is built: `focus_handle: cx.focus_handle()`.
2. Attach it in `render`: `.track_focus(&self.focus_handle)`.
3. Implement `Focusable` so other code can focus the view:

    ```rust
    impl Focusable for Counter {
        fn focus_handle(&self, _cx: &App) -> FocusHandle {
            self.focus_handle.clone()
        }
    }
    ```

4. Give it focus, usually when the window opens:

    ```rust
    // Zed source
    counter.focus_handle(cx).focus(window, cx);

    // published 0.2.2
    counter.focus_handle(cx).focus(window);
    ```

`handle.is_focused(window)` reports whether that handle has focus. Use it in `render` to style the focused state.

For moving focus with the Tab key, elements take `.tab_stop(true)` and `.tab_index(n)`. The upstream `tab_stop` example shows the full pattern.

## Dispatching an action from code

- From a click handler, call the handler method directly: `this.increment(&Increment, window, cx)`.
- To send an action through normal dispatch from the focused element: `window.dispatch_action(Box::new(Increment), cx)`.
- To send it from a specific handle, which is what tests do: `focus_handle.dispatch_action(&Increment, window, cx)`.

## Propagation

- Mouse and key event handlers let the event continue to other handlers by default. Call `cx.stop_propagation()` to end it there.
- An action handler consumes the action by default. Call `cx.propagate()` inside the handler to let ancestors and the global handlers see it as well.

## Text input

There is no text field element. The upstream `input` example builds one: a view with a focus handle, actions for editing keys, and an implementation of the platform text input trait so that composed characters work. Plan for that amount of code, or use a component crate the project already depends on.
