# Source and contribution notes

Original skill for this repository, contributed by the repository owner under Apache-2.0 (`LICENSE.txt`). The text is original. No upstream file is bundled. The API facts and the short code snippets were taken from the sources below.

## Sources

Retrieved on 29 November 2026, except the `gpui-macros` crate, fetched a few minutes after midnight on 30 November.

- **Zed repository, current source.** [`crates/gpui` at commit `a36d4850f3c087bfef8a3552e2e15d72d97efdf4`](https://github.com/zed-industries/zed/tree/a36d4850f3c087bfef8a3552e2e15d72d97efdf4/crates/gpui), the head of `main` on that day. Its `Cargo.toml` declares version 0.2.2 and license Apache-2.0, with `LICENSE-APACHE` (Copyright 2022 - 2025 Zed Industries, Inc.). Also read at the same commit: `crates/gpui_macros`, `crates/gpui_platform`, `crates/gpui_shared_string` and `crates/scheduler`, each version 0.1.0 and Apache-2.0.
- **Published release.** [`gpui` 0.2.2 on crates.io](https://crates.io/crates/gpui/0.2.2), published 22 October 2025, Apache-2.0. Crate file SHA-256 `979b45cfa6ec723b6f42330915a1b3769b930d02b2d505f9697f8ca602bee707`. Its style macros come from [`gpui-macros` 0.2.2](https://crates.io/crates/gpui-macros/0.2.2), SHA-256 `bcb02dd63a2859714ac7b6b476937617c3c744157af1b49f7c904023a79039be`.
- **Dedicated repository.** [`zed-industries/gpui` at commit `8d31300b294f`](https://github.com/zed-industries/gpui/tree/8d31300b294f), which held only a README reading "See you in a few weeks."
- **Registry state.** The crates.io API listed 0.2.2 as the newest `gpui` and returned "does not exist" for `gpui_platform`.
- The project homepage <https://gpui.rs> and <https://docs.rs/gpui/0.2.2> both responded. Their content was not used.

## What was done with them

- Every type, method, macro and feature name in the skill was looked up in the declarations of one or both snapshots. Where the two snapshots differ, the references say which is which.
- Code snippets are modelled on upstream examples in `crates/gpui/examples` at the pinned commit: `hello_world.rs`, `testing.rs`, `input.rs`, `on_window_close_quit.rs`, `ownership_post.rs`, `uniform_list.rs`, `data_table.rs`, `scrollable.rs`, `set_menus.rs`, and on the examples in `src/_ownership_and_data_flow.rs`. They are short and rewritten; the counter example follows the structure of `testing.rs` most closely.
- The size and spacing table restates values from the style macro definitions.
- Three panic messages are quoted from source: the re-entrant update message, the missing global message and the duplicate action name message. "Parking forbidden" is quoted from the scheduler crate in Zed source only.
- Explanations, the workflow, the rules list and the troubleshooting tables are the author's own synthesis. No upstream prose was copied.

## Limits on the evidence

- **Nothing was compiled or run.** The authoring machine had no Rust toolchain. Signatures were read, not exercised. The counter example and every snippet may need small fixes.
- The troubleshooting rows were reasoned from declarations and example comments. None was reproduced.
- Not checked against source, and stated from general Rust and Cargo behavior: that a git dependency can name a crate inside the Zed workspace, that listing `gpui` again under dev-dependencies adds the `test-support` feature for test builds, and that lifetime errors in a spawn closure come from not using an async closure.
- The pinned README lists build prerequisites for macOS only. Linux and Windows packages are deliberately left out.
- That a new release or repository may follow rests on the placeholder README and the registry state above, not on an announcement from the project.
- Forks of GPUI and component crates built on it were not read.
- GPUI is pre-1.0. Re-verify against the version in use before relying on a signature. A release after 0.2.2 makes these notes out of date.
- SkillSpector 2.13.6 was run on the folder without its model pass and reported no findings. SkillEvaluator was not run. `evals/gpui/` holds Tier 3 cases; no live evaluation has run.

## Changes in 1.1.0 (30 November 2026)

Added a sentence that points to `impeccable` for visual design, and a Contradictions section for `a11y-semantic-audit`. Neither changes the GPUI notes.

## Changes in 1.1.1 (4 December 2026)

The `## Workflow` heading became `## Instructions` and `## Example` became `## Examples`, so the skill has the sections SkillEvaluator's Tier 1 check recommends. Six links from one reference to another became plain file names, because the check wants every reference one link from `SKILL.md`. No guidance changed.

## Changes in 2.0.0 (4 December 2026)

Renamed from `gpui` to `gpui-desktop-ui`. The four-letter name was the last medium finding in SkillEvaluator's Tier 1 check, which wants five characters or more. The eval dataset moved to `evals/gpui-desktop-ui/`. The registry keeps `gpui` under `aliases`, so the installer still accepts it and prints the new name. Other skills this one names are given their current names. Earlier notes in this file keep the names in use when they were written. No step, rule or output changed.

## Changes in 2.1.0 (6 December 2026)

Added the `## Left to a person` section that every skill in this library carries. It refuses a changelog or a comment on a pull request, keeps emails and Teams chat messages as drafts the person sends, and leaves a work item's size and impact for a person to set. Wiki documentation and comments in code stay allowed. Nothing else in the skill changed.
