# Troubleshooting

Causes below were derived from declarations and upstream examples in gpui 0.2.2 and Zed commit `a36d4850`. None was reproduced by compiling or running. Treat each row as the first thing to check, then confirm it against the project.

Before anything else, confirm which GPUI the project builds against. See setup and versions, `setup-and-versions.md`. Many "this API does not exist" errors are code written for the other version.

## Compile errors

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| `Application::new` is not found | The project is on the Zed-source line, where the app is created by the platform crate | Use `gpui_platform::application()` and add `gpui_platform` at the same revision as `gpui` |
| The `gpui_platform` crate cannot be resolved | The project uses published 0.2.2, or lists `gpui_platform` as a crates.io dependency it is not published under | On 0.2.2 use `Application::new()`. On the Zed-source line use git dependencies for both crates |
| `on_click`, `on_hover`, `active`, `tooltip` or `overflow_y_scroll` is not found on a `div()` | These belong to stateful elements | Call `.id(...)` on the element before them |
| `flex`, `child`, `when` or other builder methods are not found | The traits that provide them are not imported | Add `use gpui::prelude::*;` |
| `cx.emit(...)` does not compile | The entity type does not declare that event | Add an empty `impl EventEmitter` of the event type for the entity type |
| A type is rejected by `set_global` or `global` | It does not implement the marker trait | Add an empty `impl Global` for it |
| A handler closure has the wrong type for `on_click` or `on_action` | Element handlers receive the event, the window and `&mut App`; the closure expects view state | Wrap it in `cx.listener(...)`. A method passed by name must take `&mut self`, the event by reference, `&mut Window` and `&mut Context` of the view |
| `#[derive(Action)]` complains about `Deserialize` or `JsonSchema` | The derive needs both unless told otherwise | Derive them, or add `no_json` in the `action` attribute |
| Type mismatch on `?`, `.ok()` or `.unwrap()` after `entity.update` or `cx.update` in async code | The two versions disagree on which async calls return a `Result` | Use the table in async and tasks, `async-and-tasks.md` |
| Wrong number of arguments to `window.focus` or `handle.focus` | The Zed-source line added a context argument | Match the form for the version in use |
| Lifetime errors inside a `cx.spawn` closure | The closure is not an async closure | Write it as `async move`, then the argument list, then the body |
| A warning that a `Task` or `Subscription` is unused | The value is dropped immediately, which cancels it | This is a real bug. Store the value or call `.detach()` |

## Nothing happens

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| The view does not repaint after its state changed | The write path has no `cx.notify()` | Call it after the change, inside the same update |
| An `observe` or `subscribe` callback never runs | Its `Subscription` was dropped | Keep it in a field of the owner, or `.detach()` it |
| Async work starts but never finishes | Its `Task` was dropped | Store it, await it, or `.detach()` it |
| A key binding does nothing | Focus is not inside the element that handles the action | Give the view a focus handle, attach it with `track_focus`, and focus it when the window opens |
| A key binding does nothing even with focus | The binding's context string differs from the element's `key_context`, or no element on the path from the focused element to the root handles the action | Make the strings identical and register the handler on the element with that context, or bind with no context and add a global handler |
| A shortcut works on macOS only | `cmd` is the platform key, which is Super or Windows elsewhere | Add a `ctrl` binding for the other platforms |
| The window opens behind other apps | The app was not activated | Call `cx.activate(true)` after opening the window |
| A list shows nothing, or lays out every row | `uniform_list` has no bounded height from its container | Give the container a fixed or full height, and the list `h_full()` |
| Content does not scroll | The container lacks an id, a scrolling overflow, or a bounded height | Add `.id(...)`, `overflow_y_scroll()` and a height |
| Text is laid out but invisible on macOS, Zed-source line | `gpui_platform` was built without its `font-kit` feature | Enable `font-kit` |
| No window on Linux, Zed-source line | No windowing backend feature is enabled | Enable `wayland`, `x11` or both on `gpui_platform` |

## Panics

| Message or moment | Likely cause | What to do |
| --- | --- | --- |
| "cannot update ... while it is already being updated" | An entity was read or updated from inside its own update | Use the `self` you already hold, emit an event, or move the inner call into `cx.defer` |
| "no state of type ... exists" | A global was read before it was set | Call `cx.set_global` during startup, or read with `cx.try_global` |
| At startup, inside `KeyBinding::new` | A keystroke or context string does not parse; on the Zed-source line, `secondary-` is one such case | Fix the string. For `secondary-` use `KeyBinding::load` or bind per platform |
| At startup, "Action with name ... already registered" | Two actions share a namespace and name | Rename one, or change its namespace |
| In a test, "Parking forbidden" (wording from the Zed-source scheduler) | The test awaits something outside GPUI's scheduler | Replace the outside system with a fake, or call `cx.executor().allow_parking()` first |

## Wrong behavior

| Symptom | Likely cause | What to do |
| --- | --- | --- |
| The window freezes during an action | Slow work runs in `render` or a handler, on the main thread | Move it to `cx.background_spawn` and update the view when it completes |
| Clicks or hover states land on the wrong row | Sibling elements share an id | Derive each id from the item, for example a name paired with the index |
| An old result overwrites a newer one | Earlier tasks were detached and finish late | Store the task in a field so a new request replaces and cancels the old one |
| A closed view keeps receiving callbacks, or memory grows | A callback or task holds a strong `Entity` | Capture a `WeakEntity`; `cx.listener` and the handle passed by `cx.spawn` are already weak |
| The app keeps running with no windows, or quits when the last one closes | Quit policy differs by version and platform | Set it explicitly: a quit mode on the Zed-source line, or an `on_window_closed` handler that calls `cx.quit()` |
| A test sees the old value after spawning work | Spawned tasks have not run | Call `cx.run_until_parked()` before asserting |

## When none of these fit

1. Find the nearest upstream example for the feature, in the examples folder of the version in use, and compare call by call.
2. Read the declaration of the method that fails. Signatures are short and say exactly which context and arguments they need.
3. Reduce the view to the smallest tree that still shows the problem.
4. Report what you checked and what you could not, including whether anything was built or run.
