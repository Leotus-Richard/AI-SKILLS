#!/usr/bin/env python3
"""
WCAG 2.1 Contrast Verifier for CSS Custom Properties (tokens.css / Tailwind @theme).

Stdlib-only Python 3 script. Parses hex color tokens across theme scopes (:root,
[data-theme="dark"], .dark, @media (prefers-color-scheme: dark), @theme), resolves
var(--token) indirections, pairs background tokens with foreground tokens (or evaluates
explicit --pair BG:FG flags), and prints a clean WCAG 2.1 contrast verdict table.

Examples:
    python3 verify_tokens.py src/styles/tokens.css
    python3 verify_tokens.py tokens.css --pair --bg-canvas:--ink-muted --pair --bg-surface:--accent-link
    python3 verify_tokens.py tokens.css --pair '#0d1014:#9aa5b4' --json
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

HEX_RE = re.compile(r"^#([0-9a-fA-F]{3}|[0-9a-fA-F]{4}|[0-9a-fA-F]{6}|[0-9a-fA-F]{8})$")
VAR_RE = re.compile(r"^var\(\s*(--[A-Za-z0-9_-]+)(?:\s*,\s*([^)]+))?\s*\)$")
DECL_RE = re.compile(r"(--[A-Za-z0-9_-]+)\s*:\s*([^;]+);")

BG_KEYWORDS = {"bg", "background", "surface", "canvas", "card", "popover", "elevated"}
FG_KEYWORDS = {"text", "ink", "fg", "foreground", "muted", "accent", "link", "primary"}
EXCLUDE_BG_KEYWORDS = {"fg", "foreground", "ink", "text", "border", "ring", "hover", "on", "raw"}
EXCLUDE_FG_KEYWORDS = {
    "bg",
    "background",
    "surface",
    "canvas",
    "card",
    "border",
    "ring",
    "hover",
    "font",
    "radius",
    "space",
    "leading",
    "measure",
    "duration",
    "ease",
    "size",
    "raw",
}


@dataclass(frozen=True)
class RGBA:
    r: int
    g: int
    b: int
    a: float = 1.0

    def to_hex(self) -> str:
        if self.a >= 0.999:
            return f"#{self.r:02x}{self.g:02x}{self.b:02x}"
        alpha_byte = round(self.a * 255)
        return f"#{self.r:02x}{self.g:02x}{self.b:02x}{alpha_byte:02x}"


@dataclass(frozen=True)
class PairResult:
    scope: str
    bg_label: str
    bg_hex: str
    fg_label: str
    fg_hex: str
    ratio: float
    aa_normal: bool
    aa_large: bool
    aaa_normal: bool


def parse_hex_color(value: str) -> Optional[RGBA]:
    """Parse #RGB, #RGBA, #RRGGBB, or #RRGGBBAA into RGBA."""
    cleaned = value.strip()
    match = HEX_RE.match(cleaned)
    if not match:
        return None
    h = match.group(1)
    if len(h) == 3:
        return RGBA(int(h[0] * 2, 16), int(h[1] * 2, 16), int(h[2] * 2, 16), 1.0)
    if len(h) == 4:
        return RGBA(
            int(h[0] * 2, 16),
            int(h[1] * 2, 16),
            int(h[2] * 2, 16),
            int(h[3] * 2, 16) / 255.0,
        )
    if len(h) == 6:
        return RGBA(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0)
    if len(h) == 8:
        return RGBA(
            int(h[0:2], 16),
            int(h[2:4], 16),
            int(h[4:6], 16),
            int(h[6:8], 16) / 255.0,
        )
    return None


def composite_over(fg: RGBA, bg: RGBA) -> RGBA:
    """Alpha-composite foreground over opaque background."""
    if fg.a >= 0.999:
        return fg
    a = fg.a
    r = round(fg.r * a + bg.r * (1.0 - a))
    g = round(fg.g * a + bg.g * (1.0 - a))
    b = round(fg.b * a + bg.b * (1.0 - a))
    return RGBA(r, g, b, 1.0)


def relative_luminance(color: RGBA) -> float:
    """Compute WCAG 2.1 relative luminance."""
    channels = []
    for channel in (color.r, color.g, color.b):
        c = channel / 255.0
        if c <= 0.04045:
            channels.append(c / 12.92)
        else:
            channels.append(((c + 0.055) / 1.055) ** 2.4)
    return 0.2126 * channels[0] + 0.7152 * channels[1] + 0.0722 * channels[2]


def contrast_ratio(bg: RGBA, fg: RGBA) -> float:
    """Compute exact WCAG 2.1 contrast ratio between background and foreground."""
    effective_bg = composite_over(bg, RGBA(255, 255, 255, 1.0)) if bg.a < 1.0 else bg
    effective_fg = composite_over(fg, effective_bg)
    l1 = relative_luminance(effective_bg)
    l2 = relative_luminance(effective_fg)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def strip_css_comments(css_text: str) -> str:
    return re.sub(r"/\*.*?\*/", "", css_text, flags=re.DOTALL)


def normalize_selector(selector: str) -> str:
    return re.sub(r"\s+", " ", selector.strip())


def parse_css_scopes(css_text: str) -> Dict[str, Dict[str, str]]:
    """
    Parse CSS custom properties grouped by selector scope.
    Handles nested @media blocks (e.g., @media (prefers-color-scheme: dark) { :root { ... } }).
    """
    cleaned = strip_css_comments(css_text)
    scopes: Dict[str, Dict[str, str]] = {}

    def walk(text: str, prefix: str = "") -> None:
        i = 0
        n = len(text)
        while i < n:
            brace_open = text.find("{", i)
            if brace_open == -1:
                break
            header = normalize_selector(text[i:brace_open])
            depth = 1
            j = brace_open + 1
            while j < n and depth > 0:
                if text[j] == "{":
                    depth += 1
                elif text[j] == "}":
                    depth -= 1
                j += 1
            body = text[brace_open + 1 : j - 1]
            if header.startswith("@media") or header.startswith("@supports") or header.startswith("@layer"):
                nested_prefix = f"{prefix} > {header}" if prefix else header
                walk(body, nested_prefix)
            else:
                scope_name = f"{prefix} :: {header}" if prefix else header
                decls = scopes.setdefault(scope_name, {})
                for match in DECL_RE.finditer(body):
                    prop, val = match.group(1).strip(), match.group(2).strip()
                    decls[prop] = val
            i = j

    walk(cleaned)
    return {k: v for k, v in scopes.items() if v}


def resolve_token_colors(
    scope_decls: Dict[str, str],
    fallback_decls: Dict[str, str],
) -> Dict[str, RGBA]:
    """Resolve hex values (including var(--ref) indirections) within a scope."""
    combined = {**fallback_decls, **scope_decls}
    resolved: Dict[str, RGBA] = {}

    def resolve_one(name: str, seen: set[str]) -> Optional[RGBA]:
        if name in resolved:
            return resolved[name]
        if name in seen or name not in combined:
            return None
        seen.add(name)
        raw_val = combined[name].strip()
        color = parse_hex_color(raw_val)
        if color is not None:
            resolved[name] = color
            return color
        var_match = VAR_RE.match(raw_val)
        if var_match:
            ref_name = var_match.group(1)
            fallback_val = var_match.group(2)
            ref_color = resolve_one(ref_name, seen)
            if ref_color is not None:
                resolved[name] = ref_color
                return ref_color
            if fallback_val:
                fb_color = parse_hex_color(fallback_val)
                if fb_color is not None:
                    resolved[name] = fb_color
                    return fb_color
        return None

    for prop in scope_decls:
        resolve_one(prop, set())
    return resolved


def token_segments(token_name: str) -> List[str]:
    return [seg.lower() for seg in token_name.lstrip("-").split("-") if seg]


def is_bg_token(token_name: str) -> bool:
    segs = set(token_segments(token_name))
    if segs & EXCLUDE_BG_KEYWORDS:
        return False
    return bool(segs & BG_KEYWORDS)


def is_fg_token(token_name: str) -> bool:
    segs = set(token_segments(token_name))
    if segs & EXCLUDE_FG_KEYWORDS:
        return False
    if "on" in segs:
        return False
    # Exclude non-color text-* scale tokens (already filtered by hex check, extra safety)
    return bool(segs & FG_KEYWORDS)


def find_special_fill_pairs(colors: Dict[str, RGBA]) -> List[Tuple[str, str]]:
    """Detect explicit on-accent / primary-foreground pairings against button fills."""
    pairs: List[Tuple[str, str]] = []
    candidates = [
        ("--accent-primary", "--ink-on-accent"),
        ("--accent", "--ink-on-accent"),
        ("--primary", "--primary-foreground"),
        ("--accent", "--accent-foreground"),
        ("--destructive", "--destructive-foreground"),
        ("--status-danger", "--ink-on-danger"),
    ]
    for bg_key, fg_key in candidates:
        if bg_key in colors and fg_key in colors:
            pairs.append((bg_key, fg_key))
    return pairs


def evaluate_pair(
    scope: str,
    bg_label: str,
    bg_color: RGBA,
    fg_label: str,
    fg_color: RGBA,
) -> PairResult:
    ratio = contrast_ratio(bg_color, fg_color)
    return PairResult(
        scope=scope,
        bg_label=bg_label,
        bg_hex=bg_color.to_hex(),
        fg_label=fg_label,
        fg_hex=fg_color.to_hex(),
        ratio=ratio,
        aa_normal=ratio >= 4.5,
        aa_large=ratio >= 3.0,
        aaa_normal=ratio >= 7.0,
    )


def build_auto_pairs(
    scopes: Dict[str, Dict[str, str]],
    theme_filter: Optional[str],
) -> List[PairResult]:
    base_decls: Dict[str, str] = {}
    for scope_name, decls in scopes.items():
        if ":root" in scope_name and "dark" not in scope_name.lower():
            base_decls.update(decls)

    results: List[PairResult] = []
    for scope_name, decls in scopes.items():
        if theme_filter and theme_filter.lower() not in scope_name.lower():
            continue
        colors = resolve_token_colors(decls, base_decls)
        bg_tokens = sorted(k for k in colors if is_bg_token(k))
        fg_tokens = sorted(k for k in colors if is_fg_token(k))

        seen_pairs: set[Tuple[str, str]] = set()
        for bg_tok in bg_tokens:
            for fg_tok in fg_tokens:
                if bg_tok == fg_tok:
                    continue
                seen_pairs.add((bg_tok, fg_tok))
                results.append(
                    evaluate_pair(scope_name, bg_tok, colors[bg_tok], fg_tok, colors[fg_tok])
                )

        for bg_tok, fg_tok in find_special_fill_pairs(colors):
            if (bg_tok, fg_tok) not in seen_pairs:
                results.append(
                    evaluate_pair(scope_name, bg_tok, colors[bg_tok], fg_tok, colors[fg_tok])
                )
    return results


def build_explicit_pairs(
    scopes: Dict[str, Dict[str, str]],
    pair_specs: Sequence[str],
    theme_filter: Optional[str],
) -> List[PairResult]:
    base_decls: Dict[str, str] = {}
    for scope_name, decls in scopes.items():
        if ":root" in scope_name and "dark" not in scope_name.lower():
            base_decls.update(decls)

    results: List[PairResult] = []
    for spec in pair_specs:
        if ":" not in spec:
            raise ValueError(f"Invalid --pair '{spec}'. Expected format BG:FG (e.g., --bg-canvas:--ink-muted).")
        bg_spec, fg_spec = [part.strip() for part in spec.split(":", 1)]
        raw_bg = parse_hex_color(bg_spec)
        raw_fg = parse_hex_color(fg_spec)

        if raw_bg is None and not bg_spec.startswith("--"):
            bg_spec = f"--{bg_spec}"
        if raw_fg is None and not fg_spec.startswith("--"):
            fg_spec = f"--{fg_spec}"

        if raw_bg is not None and raw_fg is not None:
            results.append(evaluate_pair("cli-literal", bg_spec, raw_bg, fg_spec, raw_fg))
            continue

        matched_any = False
        for scope_name, decls in scopes.items():
            if theme_filter and theme_filter.lower() not in scope_name.lower():
                continue
            colors = resolve_token_colors(decls, base_decls)
            bg_c = raw_bg if raw_bg is not None else colors.get(bg_spec)
            fg_c = raw_fg if raw_fg is not None else colors.get(fg_spec)
            if bg_c is not None and fg_c is not None:
                matched_any = True
                results.append(evaluate_pair(scope_name, bg_spec, bg_c, fg_spec, fg_c))
        if not matched_any:
            raise ValueError(
                f"Could not resolve pair '{spec}' to hex colors in any matching CSS scope."
            )
    return results


def format_table(results: Sequence[PairResult]) -> str:
    if not results:
        return "No background/foreground hex token pairs found."

    headers = ["Scope", "Background", "Foreground", "Ratio", "AA Normal (4.5)", "AA Large (3.0)", "AAA (7.0)"]
    rows = [
        [
            r.scope,
            f"{r.bg_label} ({r.bg_hex})",
            f"{r.fg_label} ({r.fg_hex})",
            f"{r.ratio:.2f}:1",
            "PASS" if r.aa_normal else "FAIL",
            "PASS" if r.aa_large else "FAIL",
            "PASS" if r.aaa_normal else "FAIL",
        ]
        for r in results
    ]

    widths = [max(len(headers[i]), *(len(row[i]) for row in rows)) for i in range(len(headers))]

    def fmt_row(cols: Sequence[str]) -> str:
        return "| " + " | ".join(cols[i].ljust(widths[i]) for i in range(len(cols))) + " |"

    sep = "|-" + "-|-".join("-" * widths[i] for i in range(len(widths))) + "-|"
    lines = [fmt_row(headers), sep, *(fmt_row(row) for row in rows)]

    total = len(results)
    aa_pass = sum(1 for r in results if r.aa_normal)
    aa_large_pass = sum(1 for r in results if r.aa_large)
    aaa_pass = sum(1 for r in results if r.aaa_normal)
    aa_fail = total - aa_pass

    lines.append("")
    lines.append(
        f"Summary: {total} pairs checked | "
        f"AA Normal (4.5:1): {aa_pass}/{total} passed ({aa_fail} failed) | "
        f"AA Large (3.0:1): {aa_large_pass}/{total} passed | "
        f"AAA (7.0:1): {aaa_pass}/{total} passed"
    )
    return "\n".join(lines)


def preprocess_pair_args(raw_argv: Sequence[str]) -> List[str]:
    """Allow '--pair --bg-canvas:--ink-muted' without argparse mistaking the token for a flag."""
    out: List[str] = []
    i = 0
    while i < len(raw_argv):
        arg = raw_argv[i]
        if arg == "--pair" and i + 1 < len(raw_argv):
            out.append(f"--pair={raw_argv[i + 1]}")
            i += 2
        else:
            out.append(arg)
            i += 1
    return out


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Verify WCAG 2.1 contrast ratios for CSS custom properties (tokens.css / @theme)."
    )
    parser.add_argument(
        "css_file",
        nargs="?",
        help="Path to CSS file containing custom properties (optional when using only raw hex --pair flags).",
    )
    parser.add_argument(
        "--pair",
        action="append",
        default=[],
        metavar="BG:FG",
        help="Explicit background:foreground pair to verify (CSS token names or #hex literals). Repeatable.",
    )
    parser.add_argument(
        "--theme",
        default=None,
        help="Optional case-insensitive substring to filter CSS scopes (e.g., 'dark' or 'light').",
    )
    parser.add_argument(
        "--large-only",
        action="store_true",
        help="Use AA Large / UI threshold (3.0:1) instead of AA Normal (4.5:1) for exit code.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Output machine-readable JSON instead of an ASCII table.",
    )
    effective_argv = preprocess_pair_args(sys.argv[1:] if argv is None else argv)
    args = parser.parse_args(effective_argv)

    scopes: Dict[str, Dict[str, str]] = {}
    if args.css_file:
        css_path = Path(args.css_file)
        if not css_path.is_file():
            print(f"Error: CSS file not found: {css_path}", file=sys.stderr)
            return 2
        scopes = parse_css_scopes(css_path.read_text(encoding="utf-8"))
    elif not args.pair:
        parser.error("Provide a css_file or at least one --pair '#bg:#fg' argument.")

    try:
        if args.pair:
            results = build_explicit_pairs(scopes, args.pair, args.theme)
        else:
            results = build_auto_pairs(scopes, args.theme)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    if args.as_json:
        payload = [
            {
                "scope": r.scope,
                "bg_label": r.bg_label,
                "bg_hex": r.bg_hex,
                "fg_label": r.fg_label,
                "fg_hex": r.fg_hex,
                "ratio": round(r.ratio, 2),
                "aa_normal": r.aa_normal,
                "aa_large": r.aa_large,
                "aaa_normal": r.aaa_normal,
            }
            for r in results
        ]
        print(json.dumps(payload, indent=2))
    else:
        print(format_table(results))

    if not results:
        return 2

    if args.large_only:
        failed = any(not r.aa_large for r in results)
    else:
        failed = any(not r.aa_normal for r in results)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
