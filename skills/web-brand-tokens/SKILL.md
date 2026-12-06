---
name: web-brand-tokens
description: "Codify a web brand's visual identity into machine-readable contracts and WCAG-verified CSS tokens before or during frontend implementation. Use when the user wants to define brand tokens, create a BRAND.md spec for AI coding agents, design light/dark color palettes and typography scales in tokens.css or Tailwind v4 @theme, fix dark-mode contrast regressions, or de-slop shadcn/ui, Base UI, or Radix defaults so a site stops looking AI-generated. Also use when starting a new web project's visual foundation or checking CSS custom property contrast ratios. Do NOT use for marketing copywriting or homepage section layout (use web-marketing-pages), post-build visual steering passes (use web-visual-polish), full site audits (use web-audit), or generic Figma and design-handoff workflows."
metadata:
  version: "2.1.0"
  author: "Leotus-Richard"
  tags: [design-and-formatting]
---

# Web Brand Tokens

AI coding agents drift visually across pages and sessions whenever brand rules live in vague chat
prompts instead of an explicit, machine-readable contract. This skill replaces ad-hoc styling with
four deterministic artifacts: a repository-root `BRAND.md`, a WCAG-verified `tokens.css` (or
Tailwind v4 `@theme`), a UI-library theme override kit, and an automated contrast check via
`scripts/verify_tokens.py`.

## When to Load References (Progressive Disclosure)

Load only the reference file needed for the current step:

- **Step 2 (`BRAND.md` contract):** Read `references/brand-md-template.md` for the complete
  drop-in template covering perceptual identity, signature visual motif, banned AI clichés, copy
  voice, functional pattern rules, and MCP/agent context block.
- **Step 3 (`tokens.css` & Tailwind v4 `@theme`):** Read `references/token-architecture-guide.md`
  for the 3-tier token taxonomy, dark-mode contrast pitfalls (muted grays, `(required)` labels,
  colored links), fluid `clamp()` typography with ≥18px body / ≥16px UI floors, and fixed spacing
  and radius scales.
- **Step 4 (UI library de-slopping):** Read `references/shadcn-radix-theming.md` when the project
  uses shadcn/ui, Base UI, Radix UI, or specialist primitives (Sonner, Vaul, cmdk, NumberFlow).
- **Step 5 (Automated WCAG verification):** Run `scripts/verify_tokens.py` on the generated CSS
  file before considering the token system complete.

---

## Prerequisites

- Python 3 for `scripts/verify_tokens.py`. It needs no packages.
- The brand inputs: colors, fonts, and any existing styles or logo.
- The project's CSS entry point, or its Tailwind v4 setup, where the tokens will live.

## Instructions: Core 5-Step Workflow

### Step 1: Brand Context Intake (5 Decisions)

Before writing a single hex code, settle five crisp decisions. Read them from the user's request,
repo, live URL, or brand brief first. Infer what remains and state each assumption in the handoff.
Ask only for a decision that cannot be inferred and would force the palette to be redone if
guessed wrong—never interrogate the user with 20 generic branding questions.

1. **Audience & Commercial Stakes:** Who buys or uses this, and what feeling must the interface
   project within 2 seconds? (e.g., *technical CTOs evaluating a cloud consultancy — calm precision,
   zero startup hype*; *operations leaders — crisp editorial authority*).
2. **Emotional Register & Density:** Where does the brand sit on the spectrum of **Editorial
   Warmth** vs. **Technical Precision** vs. **High-Contrast Bold**, and **Airy Marketing** vs.
   **Compact App Density**?
3. **Anti-References (Explicit Ban List):** What must this site *never* look like? Name 2–4
   visual clichés or competitor tropes to ban outright (e.g., purple-to-indigo SaaS gradients,
   generic white cards on `#f9fafb`, default rounded-lg shadcn zinc, neon cyberpunk glow).
4. **Signature Brand Motif (Exactly One):** Choose **one** subtle, repeatable visual detail that
   appears across 2–4 touchpoints (e.g., `1px` technical hairline crosshairs on section corners,
   left-border accent rules on callouts, monospaced index numbers `01 / 02 / 03`, or custom
   architectural line schematics). Never pile on four competing gimmicks.
5. **Theme Posture:** Light-first, dark-first, or full dual-theme (`light` + `dark`)? State the
   default canvas and whether semantic accents shift luminance between modes.

### Step 2: Author `BRAND.md` (Machine-Readable Agent Contract)

Write `BRAND.md` at the repository root (and link it from the project's agent instruction file,
such as `AGENTS.md` or `CLAUDE.md`, if one exists). Follow the structure in `references/brand-md-template.md` so both
humans and coding agents share one source of truth:

- **Perceptual Patterns** (Alla Kholmatova): mood, color posture, typography voice, photography
  or technical schematic direction, signature motif, and explicit banned AI-slop tropes.
- **Functional Patterns**: layout density, spacing rhythm, primary vs. secondary vs. ghost CTA
  semantics, border vs. elevation strategy, and keyboard/accessibility invariants.
- **Copy Voice Guardrails**: sentence rhythm, active verbs, vocabulary to use, and banned
  AI-boilerplate words (`delve`, `elevate`, `seamless`, `game-changing`, `unleash`, `robust`).
- **Agent / MCP Enforcement Block**: exact paths to `tokens.css`, Tailwind theme config, and the
  verification command (`python3 scripts/verify_tokens.py ...`) agents must run after edits.

### Step 3: Build `tokens.css` (and Tailwind v4 `@theme`)

Implement the 3-tier architecture from `references/token-architecture-guide.md`:

1. **Primitive Palette Tokens** (`--raw-*` / `--color-*`): brand ramp, tinted neutrals (never
   default un-tinted pure `#000000` / `#ffffff` slabs unless intentionally Swiss-editorial), and
   semantic status ramps.
2. **Semantic Surface & Ink Tokens** (`--bg-canvas`, `--bg-surface`, `--bg-elevated`,
   `--ink-primary`, `--ink-secondary`, `--ink-muted`, `--accent-primary`, `--accent-link`,
   `--border-subtle`, `--border-strong`, `--focus-ring`, `--status-*`).
3. **Typography, Spacing & Radius Scales**:
   - **Font cap:** ≤2 font families (e.g., 1 display/serif or geometric sans + 1 body sans), with
     optional monospace reserved strictly for code, metrics, and UI readouts—never long-form body.
   - **Size floors:** Desktop body copy **≥18px (`1.125rem`)**, UI controls/buttons/inputs
     **≥16px (`1rem`)**, compact metadata/chips **≥14px (`0.875rem`)** only when non-prose.
   - **Measure:** Prose line length capped at **`≤75ch`** (typically `62ch–70ch` / `≤800px`).
   - **Fluid display headings:** Use `clamp()` with `rem` + `vw` so headings scale cleanly while
     respecting 200% browser zoom (never pure `vw`).
   - **Fixed spacing scale:** Explicit tokens for section vertical rhythm, heading-to-body
     proximity (tighter above body than above next heading), card padding, and grid gaps.
   - **Deliberate radius scale:** Pick one coherent geometry (sharp `0–2px`, technical `4–6px`,
     or soft editorial `10–14px`)—never leave default `0.5rem` everywhere.

### Step 4: De-Slop UI Libraries (shadcn/ui, Base UI, Radix)

Never hand-roll accessible dialogs, popovers, selects, or command palettes from scratch—use
proven foundations (shadcn/ui, Base UI, Radix) and immediately strip their default look using
`references/shadcn-radix-theming.md`:

- Map every shadcn CSS variable (`--background`, `--foreground`, `--card`, `--muted-foreground`,
  `--primary`, `--border`, `--ring`, `--radius`) directly to your semantic `tokens.css` variables.
- Replace default Inter/Geist and neutral zinc/slate with the brand's font stack and tinted
  neutrals.
- Pair specialist primitives cleanly: **Sonner** (toasts), **Vaul** (mobile bottom drawers),
  **cmdk** (command menus), and **NumberFlow** (animated counters)—styled via the same tokens.

### Step 5: Verify Contrast Deterministically (`scripts/verify_tokens.py`)

Never eyeball contrast ratios—especially in dark mode, where muted grays, `(required)` form
labels, placeholder-adjacent hints, and warm gold/amber/cyan links routinely drop below 4.5:1.

Run the bundled Python script against the generated `tokens.css` (or Tailwind CSS entry):

```bash
python3 scripts/verify_tokens.py path/to/tokens.css
```

Or check explicit custom pairs and theme scopes:

```bash
python3 scripts/verify_tokens.py path/to/tokens.css \
  --pair --bg-canvas:--ink-primary \
  --pair --bg-surface:--ink-muted \
  --pair --bg-surface:--accent-link
```

`scripts/verify_tokens.py` sits in this skill's folder, so give its full path when the working directory is the
project. It needs Python 3 and no packages, reads the files it is given and changes nothing.
If Python 3 is not available, compute the ratios for the same pairs with the WCAG 2.1 formula
and say that the script was not run.

---

## Available Scripts

| Script | Purpose | Arguments |
| --- | --- | --- |
| `scripts/verify_tokens.py` | Checks WCAG 2.1 contrast ratios for the color custom properties in a CSS file, or for explicit pairs. Reads only. | `css_file` (optional when every `--pair` is a hex literal), `--pair BG:FG` (repeatable), `--theme NAME`, `--large-only` (3.0:1 threshold), `--json`. |

Run it with `python3` and the script's full path. In a host that provides a `run_script` tool, pass that tool the same script path and arguments.

## Non-Negotiable Token Invariants

Every deliverable produced by this skill MUST satisfy these hard floors before handoff:

| Invariant | Standard | Failure Mode Prevented |
|---|---|---|
| Body text contrast | **≥ 4.5:1** (target **≥ 7:1** AAA on primary body) | Low-contrast gray-on-dark or gray-on-white fatigue |
| Muted / hint / `(required)` text | **≥ 4.5:1** on every surface it sits on | Unreadable dark-mode metadata & form labels |
| Links & accent text | **≥ 4.5:1** on canvas & card surfaces (plus underline/non-color cue) | Failing gold, cyan, or brand-blue links in dark mode |
| UI controls, borders, focus rings | **≥ 3.0:1** against adjacent background (WCAG 1.4.11) | Invisible inputs, ghost borders, lost keyboard focus |
| Body typography floor | **≥ 18px** desktop body, **≥ 16px** inputs/buttons | Cramped 14px AI-dashboard text & iOS zoom on focus |
| Font discipline | **≤ 2** primary families (+ optional mono for UI/code) | Visual noise & bloated font payloads |
| Theme completeness | Both light & dark (if dual-theme) pass `verify_tokens.py` | Passing light mode with broken dark-mode tokens |

---

## Deliverable Output Checklist

When completing a request with this skill, deliver and verify:

1. `BRAND.md` — filled with concrete brand decisions, zero template placeholders left behind.
2. `tokens.css` (and Tailwind v4 `@theme` mapping if the project uses Tailwind) — 3-tier tokens
   with explicit light/dark blocks and fluid typography.
3. UI library theme override snippet (if shadcn/ui, Base UI, Radix, or specialist libs are used).
4. The output of `scripts/verify_tokens.py` as it actually ran, showing **0 AA contrast failures**
   across all foreground/background token pairs. If the script could not be run, say so and list
   the pairs checked by hand. Never report a pass that was not observed.
5. Clear handoff note naming the next step: marketing pages (`web-marketing-pages`),
   interactive components, forms and dashboards (`web-ui-patterns`), or post-build
   visual steering (`web-visual-polish`). Name a skill only when it is installed; otherwise
   describe the step in plain words.

---

## Examples

**Request:** "Set up the visual foundation for our Kubernetes consultancy site. Dark-first, calm
and technical, no purple gradients. We use Tailwind v4 and shadcn/ui."

**Expected result:** A `BRAND.md` with the five decisions filled in (audience, register, ban list,
one signature motif, dark-first dual theme); a `tokens.css` with primitive, semantic and scale
tiers for both themes; a Tailwind v4 `@theme` bridge and shadcn variable mapping; and the
`verify_tokens.py` output for that file showing no AA failures.

**Check the result:**

- `BRAND.md` holds no bracketed placeholders or "TBD".
- Every color a component uses is a semantic token, not a raw hex value.
- `python3 scripts/verify_tokens.py <tokens.css>` exits `0`, and with a dual theme both scopes
  appear in its table.
- The handoff says which checks ran and which values were only read.

## Using this with other skills

This skill works by itself and requires no other skill.

- `web-marketing-pages` and `web-ui-patterns` require this skill, because
  their CSS uses the token names defined here (`--bg-canvas`, `--bg-surface`, `--bg-elevated`,
  `--ink-*`, `--accent-primary`, `--ink-on-accent`, `--border-*`, `--focus-ring`, `--status-*`).
  Keep those names when extending the system, and add new tokens instead of renaming these.
- `web-visual-polish` and `web-audit` are optional companions for later polish
  and for a scored audit. This skill does not need them.

## Troubleshooting

| Symptom | Cause | Solution |
| --- | --- | --- |
| The script reports a failing pair | The ratio is under 4.5:1 for text, or under 3.0:1 for UI | Adjust the token and run the check again. A failing pair is not shipped |
| The script reads no colors from the file | The values are not hex, or the file path is wrong | Correct the path, or pass hex pairs with `--pair BG:FG` |
| Light mode passes and dark mode fails | Only one theme was checked | Run the check for each theme with `--theme` |
| Python 3 is not available | The environment has no interpreter | Work out the ratios another way, and say the script was not run |
| Pages drift from the tokens | Components use hardcoded colors | Replace them with the semantic custom properties |

## Left to a person

Some writing and some judgments belong to a person.

- Do not write a changelog or a comment on a pull request. They are written for people to understand the work, so refuse and leave them to the person.
- Emails and Teams chat messages are drafts only. Prepare the text and let the person send it.
- A work item can be written, but do not set or change its size (small, medium or large, or points such as 1, 3 or 7) or its impact (low, medium or high). A person sets those.
- Wiki documentation and comments in code are fine.

This does not otherwise change the output this skill defines.
