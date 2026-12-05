# Elements and styling

Checked against declarations in gpui 0.2.2 and Zed commit `a36d4850`; not compiled. The names below exist in both snapshots unless a line says otherwise.

## Views and components

A view implements `Render`. GPUI calls it when the window is redrawn, which `cx.notify()` on the view schedules, and it returns a fresh element tree each time.

```rust
impl Render for Counter {
    fn render(&mut self, _window: &mut Window, cx: &mut Context<Self>) -> impl IntoElement {
        div().child(format!("Count: {}", self.count))
    }
}
```

A reusable piece with no state of its own implements `RenderOnce` and derives `IntoElement`. It is plain data consumed when drawn, so it can be passed to `.child(...)` like any element.

```rust
#[derive(IntoElement)]
struct Badge {
    label: SharedString,
}

impl RenderOnce for Badge {
    fn render(self, _window: &mut Window, _cx: &mut App) -> impl IntoElement {
        div().px_2().rounded_md().bg(rgb(0x313244)).child(self.label)
    }
}
```

Choose a view when the piece owns state that changes, or needs focus, subscriptions or tasks. Choose `RenderOnce` for stateless layout that the parent fully describes.

## Building the tree

- `div()` is the general container. Chain style methods, then children.
- `.child(x)` adds one child and `.children(iterator)` adds many. Both accept anything implementing `IntoElement`.
- Text children can be a `&'static str`, a `String` (so `format!(...)` works) or a `SharedString`. `SharedString` is a cheaply clonable string; build one with `.into()` from a `&str` or `String`.
- An `Entity` whose type implements `Render` is itself a child: `.child(self.sidebar.clone())`.
- Import `gpui::prelude::*`. The builder methods come from traits (`Styled`, `ParentElement`, `InteractiveElement`, `StatefulInteractiveElement`, `FluentBuilder`), and a missing import shows up as "method not found".

Conditional pieces without breaking the chain:

```rust
div()
    .when(self.selected, |el| el.bg(rgb(0x45475a)))
    .when_some(self.error.clone(), |el, message| el.child(message))
```

`when` applies the closure if the condition holds. `when_some` applies it if the option has a value and passes the value in.

## Layout

The style methods follow Tailwind's naming, as Rust methods.

- Display and direction: `flex`, `flex_col`, `flex_row`, `grid`, `block`, `hidden`.
- Growth: `flex_1`, `flex_shrink_0`, `flex_none`, `flex_wrap`. `flex_grow` takes no argument in 0.2.2 and a factor in Zed source.
- Alignment: `items_start`, `items_center`, `items_end`, `justify_start`, `justify_center`, `justify_end`, `justify_between`, `justify_around`.
- Grid: `grid_cols(n)`, `grid_rows(n)`, `col_span(n)`, `row_span(n)`.
- Position: `relative`, `absolute`, then `top_*`, `bottom_*`, `left_*`, `right_*`, `inset_*`.
- Overflow: `overflow_hidden`, `overflow_x_hidden`, `overflow_y_hidden`. Scrolling is separate; see below.

### Sizes and spacing

These prefixes take a suffix from the shared scale: `w`, `h`, `size` (both), `min_w`, `min_h`, `max_w`, `max_h`, `gap`, `gap_x`, `gap_y`, `p`, `px`, `py`, `pt`, `pb`, `pl`, `pr`, `m`, `mx`, `my`, `mt`, `mb`, `ml`, `mr`.

| Suffix | Value |
| --- | --- |
| `_0` | 0 |
| `_0p5`, `_1`, `_1p5`, `_2`, `_2p5`, `_3`, `_3p5`, `_4` | 2, 4, 6, 8, 10, 12, 14, 16 px |
| `_5`, `_6`, `_7`, `_8`, `_9`, `_10`, `_11`, `_12` | 20, 24, 28, 32, 36, 40, 44, 48 px |
| `_16`, `_20`, `_24`, `_32`, `_40`, `_48`, `_56`, `_64` | 64, 80, 96, 128, 160, 192, 224, 256 px |
| `_px` | 1 px |
| `_full` | 100% |
| `_1_2`, `_1_3`, `_2_3`, `_1_4`, `_3_4` | Fractions of the parent |
| `_auto` | Automatic. Not generated for padding or gap |

Examples: `gap_2()`, `px_4()`, `w_full()`, `size_8()`, `h_1_2()`.

For any other value, call the prefix as a method with a length: `.w(px(240.))`, `.h(rems(2.))`, `.size(px(500.))`. `px(f32)` makes pixels and `rems(f32)` makes root-em units.

## Appearance

- Background: `.bg(color)`.
- Text: `.text_color(color)`, sizes `text_xs`, `text_sm`, `text_base`, `text_lg`, `text_xl`, `text_2xl`, `text_3xl`, or `.text_size(px(13.))`; `font_weight(...)`, `font_family(...)`, `italic`, `underline`, `line_through`, `text_center`, `truncate`, `line_clamp(n)`, `whitespace_nowrap`.
- Border: `border_1`, `border_2` and sided forms such as `border_b_1`; `.border_color(color)`; `border_dashed`.
- Corners: `rounded_sm`, `rounded_md`, `rounded_lg`, `rounded_xl`, `rounded_full`, and sided forms such as `rounded_t_md`.
- Shadow: `shadow_sm`, `shadow_md`, `shadow_lg`, `shadow_xl`.
- Cursor: `cursor_pointer`, `cursor_text`, `cursor_default`, `cursor_not_allowed`, `cursor_grab`.
- `opacity(f32)`, `visible`, `invisible`.

Colors: `rgb(0xRRGGBB)`, `rgba(0xRRGGBBAA)`, `hsla(h, s, l, a)` with every component from 0 to 1, and the constants `gpui::black()`, `white()`, `red()`, `green()`, `blue()`, `yellow()`.

State styles take a closure over the style:

```rust
div()
    .id("save")
    .bg(rgb(0x313244))
    .hover(|style| style.bg(rgb(0x45475a)))
    .active(|style| style.opacity(0.8))
```

`hover` and `focus` work on any element. `active` needs an id.

## Element ids

`.id(...)` turns an element into a stateful one. An id is required for:

- `on_click`, `on_hover`, `active`, tooltips and drag sources;
- scrolling with `overflow_scroll`, `overflow_x_scroll` or `overflow_y_scroll`.

Ids accept a `&'static str`, a `SharedString`, a `usize`, or a pair such as `("row", index)`. An id must be unique among the children of the nearest ancestor that has an id. In a loop, derive it from the item, never from a constant.

## Scrolling and long lists

Scrollable container:

```rust
div()
    .id("log")
    .h(px(300.))
    .overflow_y_scroll()
    .children(self.lines.iter().cloned())
```

Here `self.lines` is a `Vec<SharedString>`. Every line is laid out even when off screen.

For many rows of equal height use `uniform_list`, which builds only the visible range. It needs a bounded height from its container.

```rust
uniform_list(
    "entries",
    self.items.len(),
    cx.processor(|this, range: std::ops::Range<usize>, _window, _cx| {
        let mut rows = Vec::new();
        for ix in range {
            rows.push(div().id(ix).px_2().child(this.items[ix].clone()));
        }
        rows
    }),
)
.h_full()
```

`cx.processor` adapts a closure that wants view state, the same way `cx.listener` does for event handlers. For rows of varying height the crate has `list`; read its declaration in the version in use before relying on it.

## Other element constructors

`img(source)` for images, `svg()` for vector icons, `canvas(...)` for custom painting, `anchored()` and `deferred(...)` for popovers and floating layers. The upstream examples `image`, `svg` and `painting` show the first three, and `popover` (Zed source only) shows the floating layers. Read the example for the version in use; their arguments are not described here.

## What the crate does not provide

There is no built-in button, checkbox, text field, menu or dialog element. A button is a `div()` with an id, padding, a hover style and `on_click`. A text field means implementing text input handling yourself, as the upstream `input` example does. If the project already depends on a component crate built on GPUI, use its widgets and read its documentation; they are outside this reference.
