#!/usr/bin/env python3
"""Deterministic static HTML/Astro/CSS website audit verifier.

Zero-dependency Python 3 standard-library checker for `website-audit-master`.
Audits local `.html`, `.htm`, `.astro`, and `.css` files (or directories) for:
  1. Single `<h1>` presence & non-generic heading text
  2. Heading outline jumps (e.g., h1 -> h3 skipping h2)
  3. `<img>` alt text, explicit width/height (CLS), hero loading="lazy" (LCP),
     and non-modern image format hints
  4. Unlabelled form controls (`<input>`, `<select>`, `<textarea>`)
  5. Missing `<meta name="viewport">` or `<main>` landmark
  6. WCAG 2.1 contrast ratios across CSS hex custom properties (`tokens.css` / `.css` / `<style>`)
  7. Presence of `llms.txt` / `public/llms.txt` (AEO readiness)
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

SUPPORTED_MARKUP_EXTS = {".html", ".htm", ".astro"}
SUPPORTED_STYLE_EXTS = {".css"}
IGNORED_DIRS = {
    "node_modules",
    ".git",
    ".astro",
    ".next",
    ".nuxt",
    ".svelte-kit",
    ".venv",
    "venv",
    "__pycache__",
    ".cache",
}

GENERIC_H1_PATTERNS = [
    re.compile(r"^home(\s*\d+)?$", re.IGNORECASE),
    re.compile(r"^welcome(\s+to\s+my\s+site)?$", re.IGNORECASE),
    re.compile(r"^untitled(\s+page)?$", re.IGNORECASE),
    re.compile(r"^(page|hero|main|site)\s*(title|heading|headline)$", re.IGNORECASE),
    re.compile(r"^lorem\s+ipsum", re.IGNORECASE),
    re.compile(r"^coming\s+soon$", re.IGNORECASE),
    re.compile(r"^template(\s*\d+)?$", re.IGNORECASE),
    re.compile(r"^(your|insert)\s+(headline|title)\s+here$", re.IGNORECASE),
]

NON_LABELLED_INPUT_TYPES = {"hidden", "submit", "button", "reset", "image"}
LEGACY_RASTER_EXTS = {".jpg", ".jpeg", ".png", ".gif", ".bmp"}

CSS_COMMENT_RE = re.compile(r"/\*.*?\*/", re.DOTALL)
CSS_VAR_HEX_RE = re.compile(
    r"(--[a-zA-Z0-9_-]+)\s*:\s*(#[0-9a-fA-F]{3,8})\b"
)

BG_TOKEN_PARTS = {"bg", "background", "surface", "canvas", "card", "panel", "page", "base"}
BG_EXCLUDE_PARTS = {"border", "hover", "shadow", "text", "ink", "fg", "foreground", "ring", "outline"}
FG_TEXT_PARTS = {
    "text",
    "ink",
    "fg",
    "foreground",
    "body",
    "heading",
    "muted",
    "subtle",
    "secondary",
    "label",
    "placeholder",
    "caption",
    "link",
    "danger",
    "error",
    "success",
    "warning",
}
ACCENT_PARTS = {"accent", "primary", "brand"}


@dataclass
class Finding:
    severity: str  # "PASS" | "WARN" | "FAIL"
    check: str
    file: str
    message: str
    line: Optional[int] = None


@dataclass
class ContrastResult:
    file: str
    scope: str
    bg_var: str
    bg_hex: str
    fg_var: str
    fg_hex: str
    role: str  # "text" | "accent"
    ratio: float
    status: str  # "PASS" | "WARN" | "FAIL"
    wcag_level: str


def strip_astro_frontmatter(text: str) -> str:
    """Replace the leading Astro frontmatter block with blank lines to preserve line numbers."""
    if not text.startswith("---"):
        return text
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        return text
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            blank_prefix = ["\n"] * (idx + 1)
            return "".join(blank_prefix + lines[idx + 1 :])
    return text


class DocumentAuditParser(HTMLParser):
    """Collects headings, images, forms, landmarks, meta viewport, and inline styles."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.has_html_tag = False
        self.has_head_tag = False
        self.has_body_tag = False
        self.has_main_landmark = False
        self.has_slot_tag = False
        self.viewport_metas: List[Tuple[int, str]] = []

        self.headings: List[Tuple[int, int, str, bool]] = []  # (level, line, text, has_img_alt)
        self._active_heading_level: Optional[int] = None
        self._active_heading_line: int = 0
        self._active_heading_chunks: List[str] = []
        self._active_heading_has_img_alt: bool = False

        self.images: List[Dict[str, object]] = []
        self._in_main = False
        self._picture_stack: List[bool] = []  # whether current <picture> has modern <source>

        self.label_for_ids: Set[str] = set()
        self._label_depth = 0
        self.form_controls: List[Dict[str, object]] = []

        self.style_blocks: List[Tuple[int, str]] = []
        self._in_style = False
        self._style_start_line = 0
        self._style_chunks: List[str] = []

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        t = tag.lower()
        line = self.getpos()[0]
        attr_map = {k.lower(): ("" if v is None else v) for k, v in attrs}

        if t == "html":
            self.has_html_tag = True
        elif t == "head":
            self.has_head_tag = True
        elif t == "body":
            self.has_body_tag = True
        elif t == "slot":
            self.has_slot_tag = True
        elif t == "main":
            self.has_main_landmark = True
            self._in_main = True
        elif attr_map.get("role", "").strip().lower() == "main":
            self.has_main_landmark = True

        if t == "meta" and attr_map.get("name", "").strip().lower() == "viewport":
            self.viewport_metas.append((line, attr_map.get("content", "")))

        if t in {"h1", "h2", "h3", "h4", "h5", "h6"}:
            self._active_heading_level = int(t[1])
            self._active_heading_line = line
            self._active_heading_chunks = []
            self._active_heading_has_img_alt = False

        if t == "picture":
            self._picture_stack.append(False)
        elif t == "source" and self._picture_stack:
            src_type = attr_map.get("type", "").lower()
            srcset = attr_map.get("srcset", "").lower()
            if (
                "image/avif" in src_type
                or "image/webp" in src_type
                or ".avif" in srcset
                or ".webp" in srcset
            ):
                self._picture_stack[-1] = True

        if t == "img":
            has_alt = "alt" in attr_map
            if self._active_heading_level is not None and attr_map.get("alt", "").strip():
                self._active_heading_has_img_alt = True
            self.images.append(
                {
                    "line": line,
                    "src": attr_map.get("src", ""),
                    "has_alt": has_alt,
                    "alt": attr_map.get("alt", ""),
                    "has_width": "width" in attr_map and bool(attr_map.get("width", "").strip()),
                    "has_height": "height" in attr_map and bool(attr_map.get("height", "").strip()),
                    "width": attr_map.get("width", ""),
                    "loading": attr_map.get("loading", "").strip().lower(),
                    "class": attr_map.get("class", "").lower(),
                    "id": attr_map.get("id", "").lower(),
                    "in_main": self._in_main,
                    "in_modern_picture": bool(self._picture_stack and self._picture_stack[-1]),
                }
            )

        if t == "label":
            self._label_depth += 1
            for_id = attr_map.get("for", "").strip()
            if for_id:
                self.label_for_ids.add(for_id)

        if t in {"input", "select", "textarea"}:
            input_type = attr_map.get("type", "text").strip().lower() if t == "input" else t
            if t != "input" or input_type not in NON_LABELLED_INPUT_TYPES:
                self.form_controls.append(
                    {
                        "tag": t,
                        "type": input_type,
                        "line": line,
                        "id": attr_map.get("id", "").strip(),
                        "name": attr_map.get("name", "").strip(),
                        "aria_label": attr_map.get("aria-label", "").strip(),
                        "aria_labelledby": attr_map.get("aria-labelledby", "").strip(),
                        "wrapped_in_label": self._label_depth > 0,
                    }
                )

        if t == "style":
            self._in_style = True
            self._style_start_line = line
            self._style_chunks = []

    def handle_startendtag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        self.handle_starttag(tag, attrs)
        self.handle_endtag(tag)

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t == "main":
            self._in_main = False
        elif t == "picture" and self._picture_stack:
            self._picture_stack.pop()
        elif t == "label" and self._label_depth > 0:
            self._label_depth -= 1
        elif t == "style" and self._in_style:
            self._in_style = False
            self.style_blocks.append((self._style_start_line, "".join(self._style_chunks)))
            self._style_chunks = []
        elif t in {"h1", "h2", "h3", "h4", "h5", "h6"} and self._active_heading_level == int(t[1]):
            text = " ".join("".join(self._active_heading_chunks).split())
            self.headings.append(
                (
                    self._active_heading_level,
                    self._active_heading_line,
                    text,
                    self._active_heading_has_img_alt,
                )
            )
            self._active_heading_level = None
            self._active_heading_chunks = []
            self._active_heading_has_img_alt = False

    def handle_data(self, data: str) -> None:
        if self._active_heading_level is not None:
            self._active_heading_chunks.append(data)
        if self._in_style:
            self._style_chunks.append(data)


def _is_generic_h1(text: str) -> bool:
    cleaned = text.strip()
    if not cleaned:
        return True
    for pat in GENERIC_H1_PATTERNS:
        if pat.match(cleaned):
            return True
    return False


def _is_small_icon_or_logo(img: Dict[str, object]) -> bool:
    src = str(img.get("src", "")).lower()
    cls = str(img.get("class", "")).lower()
    alt = str(img.get("alt", "")).lower()
    width_str = str(img.get("width", "")).strip()
    if any(tok in src for tok in ("logo", "favicon", "icon", "badge")):
        return True
    if any(tok in cls for tok in ("logo", "icon", "avatar")) or "logo" in alt:
        return True
    if width_str.isdigit() and int(width_str) <= 64:
        return True
    return False


def _extract_ext(src: str) -> str:
    clean = src.split("?", 1)[0].split("#", 1)[0].strip().lower()
    if not clean or clean.startswith("data:"):
        return ""
    return Path(clean).suffix


def audit_markup_file(
    path: Path, display_path: str, is_single_target: bool
) -> Tuple[List[Finding], List[Tuple[int, str]]]:
    findings: List[Finding] = []
    raw = path.read_text(encoding="utf-8", errors="replace")
    content = strip_astro_frontmatter(raw) if path.suffix.lower() == ".astro" else raw

    parser = DocumentAuditParser()
    parser.feed(content)
    parser.close()

    is_full_html_doc = parser.has_html_tag or parser.has_head_tag or (
        is_single_target and path.suffix.lower() in {".html", ".htm"}
    )
    is_body_doc = parser.has_body_tag or is_full_html_doc
    in_pages_dir = "pages" in [p.lower() for p in path.parts] and not path.name.startswith("_")
    expects_h1 = (is_body_doc or in_pages_dir or is_single_target) and not parser.has_slot_tag

    # 1. Single H1 & non-generic text
    h1s = [h for h in parser.headings if h[0] == 1]
    if len(h1s) > 1:
        lines = ", ".join(str(h[1]) for h in h1s)
        findings.append(
            Finding(
                "FAIL",
                "h1",
                display_path,
                f"Multiple <h1> tags found ({len(h1s)} at lines {lines}); enforce exactly one <h1> per page.",
                h1s[1][1],
            )
        )
    elif len(h1s) == 0:
        if expects_h1:
            findings.append(
                Finding(
                    "FAIL",
                    "h1",
                    display_path,
                    "Missing <h1> tag; every page requires one semantic <h1> holding the primary headline.",
                )
            )
    else:
        _, h1_line, h1_text, has_img_alt = h1s[0]
        is_dynamic_expr = "{" in h1_text and "}" in h1_text
        if not is_dynamic_expr and not has_img_alt and _is_generic_h1(h1_text):
            shown = h1_text if h1_text else "(empty)"
            findings.append(
                Finding(
                    "FAIL",
                    "h1",
                    display_path,
                    f'Generic or empty <h1> text "{shown}" — replace with a concrete buyer outcome headline.',
                    h1_line,
                )
            )
        else:
            findings.append(
                Finding(
                    "PASS",
                    "h1",
                    display_path,
                    f'Single semantic <h1> present: "{h1_text[:80]}"',
                    h1_line,
                )
            )

    # 2. Heading outline jumps
    jump_found = False
    prev_level: Optional[int] = None
    for level, line, text, _ in parser.headings:
        if prev_level is not None and level > prev_level + 1:
            jump_found = True
            findings.append(
                Finding(
                    "WARN",
                    "heading-outline",
                    display_path,
                    f'Heading level jump h{prev_level} -> h{level} ("{text[:50]}"); do not skip heading levels.',
                    line,
                )
            )
        prev_level = level
    if parser.headings and not jump_found:
        findings.append(
            Finding(
                "PASS",
                "heading-outline",
                display_path,
                f"Clean heading outline across {len(parser.headings)} headings (no skipped levels).",
            )
        )

    # 3. Image checks (alt, width/height, hero loading="lazy", non-modern formats)
    if parser.images:
        img_issues = 0
        # Identify hero/first candidate image
        hero_indices: Set[int] = set()
        first_main_content_idx: Optional[int] = None
        first_content_idx: Optional[int] = None
        for idx, img in enumerate(parser.images):
            cls_id_alt = f"{img['class']} {img['id']} {str(img['alt']).lower()}"
            if "hero" in cls_id_alt:
                hero_indices.add(idx)
            if not _is_small_icon_or_logo(img):
                if first_content_idx is None:
                    first_content_idx = idx
                if img["in_main"] and first_main_content_idx is None:
                    first_main_content_idx = idx
        if first_main_content_idx is not None:
            hero_indices.add(first_main_content_idx)
        elif first_content_idx is not None:
            hero_indices.add(first_content_idx)
        else:
            hero_indices.add(0)

        for idx, img in enumerate(parser.images):
            line = int(img["line"])
            src = str(img["src"]) or "(inline/missing src)"
            if not img["has_alt"]:
                img_issues += 1
                findings.append(
                    Finding(
                        "FAIL",
                        "img-alt",
                        display_path,
                        f'<img> missing alt attribute (src="{src}"). Use descriptive alt text or alt="" if decorative.',
                        line,
                    )
                )
            if not (img["has_width"] and img["has_height"]):
                img_issues += 1
                findings.append(
                    Finding(
                        "FAIL",
                        "img-dimensions",
                        display_path,
                        f'<img> missing explicit width/height attributes (CLS risk, src="{src}").',
                        line,
                    )
                )
            if idx in hero_indices and img["loading"] == "lazy":
                img_issues += 1
                findings.append(
                    Finding(
                        "FAIL",
                        "img-lcp-lazy",
                        display_path,
                        f'First/hero <img> uses loading="lazy" (LCP anti-pattern, src="{src}"). Use eager + fetchpriority="high".',
                        line,
                    )
                )
            ext = _extract_ext(src)
            if ext in LEGACY_RASTER_EXTS and not img["in_modern_picture"]:
                img_issues += 1
                findings.append(
                    Finding(
                        "WARN",
                        "img-format",
                        display_path,
                        f'Legacy raster format "{ext}" without AVIF/WebP <picture> fallback (src="{src}").',
                        line,
                    )
                )

        if img_issues == 0:
            findings.append(
                Finding(
                    "PASS",
                    "images",
                    display_path,
                    f"All {len(parser.images)} <img> tags pass alt, dimension, LCP, and format checks.",
                )
            )

    # 4. Form controls without associated label
    if parser.form_controls:
        unlabelled = 0
        for ctrl in parser.form_controls:
            ctrl_id = str(ctrl["id"])
            has_label = (
                bool(ctrl["wrapped_in_label"])
                or (bool(ctrl_id) and ctrl_id in parser.label_for_ids)
                or bool(ctrl["aria_label"])
                or bool(ctrl["aria_labelledby"])
            )
            if not has_label:
                unlabelled += 1
                ident = ctrl_id or str(ctrl["name"]) or f'type="{ctrl["type"]}"'
                findings.append(
                    Finding(
                        "FAIL",
                        "form-label",
                        display_path,
                        f'<{ctrl["tag"]}> ({ident}) lacks an associated <label for>, wrapping <label>, or aria-label.',
                        int(ctrl["line"]),
                    )
                )
        if unlabelled == 0:
            findings.append(
                Finding(
                    "PASS",
                    "form-label",
                    display_path,
                    f"All {len(parser.form_controls)} form controls have accessible labels.",
                )
            )

    # 5. Viewport & <main> landmark
    if is_full_html_doc:
        if not parser.viewport_metas:
            findings.append(
                Finding(
                    "FAIL",
                    "viewport",
                    display_path,
                    'Missing <meta name="viewport" content="width=device-width, initial-scale=1">.',
                )
            )
        else:
            vp_line, vp_content = parser.viewport_metas[0]
            vp_lower = vp_content.lower().replace(" ", "")
            if "user-scalable=no" in vp_lower or "maximum-scale=1" in vp_lower:
                findings.append(
                    Finding(
                        "WARN",
                        "viewport",
                        display_path,
                        f'Viewport restricts pinch-zoom ("{vp_content}"); remove user-scalable=no / maximum-scale=1.',
                        vp_line,
                    )
                )
            else:
                findings.append(
                    Finding(
                        "PASS",
                        "viewport",
                        display_path,
                        "Responsive <meta name=\"viewport\"> present without zoom restrictions.",
                        vp_line,
                    )
                )

    if is_body_doc:
        if not parser.has_main_landmark:
            findings.append(
                Finding(
                    "FAIL",
                    "landmark-main",
                    display_path,
                    'Missing <main> (or role="main") landmark on page document.',
                )
            )
        else:
            findings.append(
                Finding(
                    "PASS",
                    "landmark-main",
                    display_path,
                    "<main> landmark present.",
                )
            )

    return findings, parser.style_blocks


def _parse_hex_rgba(hex_str: str) -> Optional[Tuple[int, int, int, float]]:
    h = hex_str.lstrip("#").strip()
    if len(h) == 3:
        r, g, b = (int(c * 2, 16) for c in h)
        return (r, g, b, 1.0)
    if len(h) == 4:
        r, g, b, a = (int(c * 2, 16) for c in h)
        return (r, g, b, a / 255.0)
    if len(h) == 6:
        return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 1.0)
    if len(h) == 8:
        return (
            int(h[0:2], 16),
            int(h[2:4], 16),
            int(h[4:6], 16),
            int(h[6:8], 16) / 255.0,
        )
    return None


def _composite_over(
    fg: Tuple[int, int, int, float], bg: Tuple[int, int, int, float]
) -> Tuple[float, float, float]:
    alpha = fg[3]
    r = fg[0] * alpha + bg[0] * (1.0 - alpha)
    g = fg[1] * alpha + bg[1] * (1.0 - alpha)
    b = fg[2] * alpha + bg[2] * (1.0 - alpha)
    return (r, g, b)


def _relative_luminance(rgb: Tuple[float, float, float]) -> float:
    def lin(c255: float) -> float:
        c = c255 / 255.0
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

    r, g, b = rgb
    return 0.2126 * lin(r) + 0.7152 * lin(g) + 0.0722 * lin(b)


def wcag_contrast_ratio(
    fg_rgba: Tuple[int, int, int, float], bg_rgba: Tuple[int, int, int, float]
) -> float:
    # The colour behind a translucent background is not known here, so it is taken as white.
    if bg_rgba[3] < 1.0:
        bg_rgb = _composite_over(bg_rgba, (255, 255, 255, 1.0))
    else:
        bg_rgb = (float(bg_rgba[0]), float(bg_rgba[1]), float(bg_rgba[2]))
    fg_rgb = _composite_over(fg_rgba, (bg_rgb[0], bg_rgb[1], bg_rgb[2], 1.0))
    l1 = _relative_luminance(fg_rgb)
    l2 = _relative_luminance(bg_rgb)
    lighter, darker = (l1, l2) if l1 >= l2 else (l2, l1)
    return (lighter + 0.05) / (darker + 0.05)


def _classify_css_var(var_name: str) -> Optional[str]:
    """Return 'bg', 'text', 'accent', or None."""
    parts = [p for p in re.split(r"[-_]+", var_name.lstrip("-").lower()) if p]
    part_set = set(parts)
    if part_set & {"border", "shadow", "ring", "outline"}:
        return None
    # Text that sits on a fill (--ink-on-accent, --text-on-primary) is not read against
    # page surfaces, so pairing it with them reports failures that no page shows.
    if "on" in part_set:
        return None
    if part_set & FG_TEXT_PARTS:
        return "text"
    if (part_set & BG_TOKEN_PARTS) and not (part_set & BG_EXCLUDE_PARTS):
        return "bg"
    if part_set & ACCENT_PARTS:
        return "accent"
    return None


def _detect_scope(header: str) -> str:
    h = header.lower()
    if "dark" in h:
        return "dark"
    if "light" in h:
        return "light"
    return "default"


def extract_css_var_scopes(css_text: str) -> Dict[str, Dict[str, str]]:
    """Parse CSS blocks into theme scopes (`default`, `dark`, `light`) of `--var: #hex`."""
    cleaned = CSS_COMMENT_RE.sub("", css_text)
    scopes: Dict[str, Dict[str, str]] = {"default": {}, "dark": {}, "light": {}}

    stack: List[str] = []
    buf: List[str] = []
    for ch in cleaned:
        if ch == "{":
            header = "".join(buf).strip()
            buf = []
            scope = _detect_scope(header)
            if scope == "default" and stack:
                scope = stack[-1]
            stack.append(scope)
        elif ch == "}":
            body = "".join(buf)
            buf = []
            current_scope = stack.pop() if stack else "default"
            for var_name, hex_val in CSS_VAR_HEX_RE.findall(body):
                if _parse_hex_rgba(hex_val) is not None:
                    scopes[current_scope][var_name] = hex_val.lower()
        else:
            buf.append(ch)

    # Catch any loose top-level custom property declarations
    leftover = "".join(buf)
    for var_name, hex_val in CSS_VAR_HEX_RE.findall(leftover):
        if _parse_hex_rgba(hex_val) is not None:
            scopes["default"][var_name] = hex_val.lower()

    return scopes


def _grade_contrast(role: str, ratio: float) -> Tuple[str, str, str]:
    """Grade one foreground/background pair.

    Returns (status, WCAG level label, reason). The reason is empty for a pass
    and otherwise ends the finding message.
    """
    if role == "text":
        if ratio < 4.5:
            return "FAIL", "Fail (<4.5:1 AA)", "fails WCAG AA 4.5:1 normal text."
    elif ratio < 3.0:
        return "FAIL", "Fail (<3.0:1 UI)", "fails WCAG 3.0:1 UI/large-text floor."
    elif ratio < 4.5:
        return (
            "WARN",
            "UI/Large Only (3.0:1+)",
            "passes 3:1 UI/large text but fails 4.5:1 normal link/body text.",
        )
    if ratio < 7.0:
        return "PASS", "AA (4.5:1+)", ""
    return "PASS", "AAA (7.0:1+)", ""


def audit_css_contrast(
    css_text: str, display_path: str
) -> Tuple[List[Finding], List[ContrastResult]]:
    findings: List[Finding] = []
    results: List[ContrastResult] = []
    raw_scopes = extract_css_var_scopes(css_text)

    effective_scopes: Dict[str, Dict[str, str]] = {}
    if raw_scopes["default"]:
        effective_scopes["default"] = dict(raw_scopes["default"])
    for themed in ("dark", "light"):
        if raw_scopes[themed]:
            merged = dict(raw_scopes["default"])
            merged.update(raw_scopes[themed])
            effective_scopes[themed] = merged

    for scope_name, var_map in effective_scopes.items():
        bgs: List[Tuple[str, str]] = []
        fgs: List[Tuple[str, str, str]] = []  # (name, hex, role)
        for name, hex_val in sorted(var_map.items()):
            kind = _classify_css_var(name)
            if kind == "bg":
                bgs.append((name, hex_val))
            elif kind in {"text", "accent"}:
                fgs.append((name, hex_val, kind))

        if not bgs or not fgs:
            continue

        scope_fails = 0
        scope_warns = 0
        graded = 0
        not_graded: List[str] = []
        for bg_var, bg_hex in bgs:
            bg_rgba = _parse_hex_rgba(bg_hex)
            if bg_rgba is None:
                continue
            if bg_rgba[3] < 0.99:
                # Text on a translucent surface is read against whatever lies behind it,
                # which the tokens do not say. Report the token instead of guessing.
                not_graded.append(f"{bg_var} ({bg_hex})")
                continue
            for fg_var, fg_hex, role in fgs:
                fg_rgba = _parse_hex_rgba(fg_hex)
                if fg_rgba is None:
                    continue
                ratio = round(wcag_contrast_ratio(fg_rgba, bg_rgba), 2)
                graded += 1

                status, level, reason = _grade_contrast(role, ratio)
                if status == "FAIL":
                    scope_fails += 1
                elif status == "WARN":
                    scope_warns += 1
                if reason:
                    findings.append(
                        Finding(
                            status,
                            "css-contrast",
                            display_path,
                            f"[{scope_name}] {fg_var} ({fg_hex}) on {bg_var} ({bg_hex}) = {ratio}:1 — {reason}",
                        )
                    )

                results.append(
                    ContrastResult(
                        file=display_path,
                        scope=scope_name,
                        bg_var=bg_var,
                        bg_hex=bg_hex,
                        fg_var=fg_var,
                        fg_hex=fg_hex,
                        role=role,
                        ratio=ratio,
                        status=status,
                        wcag_level=level,
                    )
                )

        if not_graded:
            findings.append(
                Finding(
                    "WARN",
                    "css-contrast",
                    display_path,
                    f"[{scope_name}] Not graded: text on translucent background "
                    f"{', '.join(not_graded)}. The colour behind it is not known from the "
                    "tokens; check those pairs by hand.",
                )
            )

        if graded and scope_fails == 0 and scope_warns == 0:
            findings.append(
                Finding(
                    "PASS",
                    "css-contrast",
                    display_path,
                    f"[{scope_name}] All {graded} graded foreground/background token pairs pass WCAG AA.",
                )
            )

    return findings, results


def check_llms_txt(target: Path) -> Finding:
    root = target if target.is_dir() else target.parent
    candidates = [
        root / "llms.txt",
        root / "public" / "llms.txt",
        root / "static" / "llms.txt",
        root / "dist" / "llms.txt",
        root / "src" / "pages" / "llms.txt",
        root / "src" / "pages" / "llms.txt.ts",
        root / "src" / "pages" / "llms.txt.js",
    ]
    for candidate in candidates:
        if candidate.is_file():
            rel = str(candidate.relative_to(root))
            size = candidate.stat().st_size
            if size == 0:
                return Finding(
                    "WARN",
                    "aeo-llms-txt",
                    rel,
                    f"Found {rel}, but the file is empty (0 bytes).",
                )
            return Finding(
                "PASS",
                "aeo-llms-txt",
                rel,
                f"Found machine-readable AEO index at {rel} ({size} bytes).",
            )
    return Finding(
        "WARN",
        "aeo-llms-txt",
        str(root.name or root),
        "No llms.txt or public/llms.txt found (AEO Pillar 5 gap — add a curated /llms.txt index).",
    )


def collect_files(target: Path) -> Tuple[List[Path], List[Path]]:
    markup_files: List[Path] = []
    style_files: List[Path] = []
    if target.is_file():
        ext = target.suffix.lower()
        if ext in SUPPORTED_MARKUP_EXTS:
            markup_files.append(target)
        elif ext in SUPPORTED_STYLE_EXTS:
            style_files.append(target)
        return markup_files, style_files

    for path in sorted(target.rglob("*")):
        if any(part in IGNORED_DIRS for part in path.parts):
            continue
        if not path.is_file():
            continue
        ext = path.suffix.lower()
        if ext in SUPPORTED_MARKUP_EXTS:
            markup_files.append(path)
        elif ext in SUPPORTED_STYLE_EXTS:
            style_files.append(path)
    return markup_files, style_files


def render_markdown(
    target: Path,
    files_scanned: int,
    findings: List[Finding],
    contrast_results: List[ContrastResult],
) -> str:
    pass_count = sum(1 for f in findings if f.severity == "PASS")
    warn_count = sum(1 for f in findings if f.severity == "WARN")
    fail_count = sum(1 for f in findings if f.severity == "FAIL")

    lines = [
        f"# Static Audit Report — `{target}`",
        "",
        f"- **Files Scanned:** {files_scanned}",
        f"- **Summary:** **{pass_count} PASS** · **{warn_count} WARN** · **{fail_count} FAIL**",
        "",
        "## Findings",
        "",
        "| Severity | Check | File | Line | Detail |",
        "|---|---|---|---|---|",
    ]
    severity_order = {"FAIL": 0, "WARN": 1, "PASS": 2}
    for f in sorted(findings, key=lambda x: (severity_order[x.severity], x.file, x.line or 0)):
        line_str = str(f.line) if f.line is not None else "—"
        msg = f.message.replace("|", "\\|")
        lines.append(f"| **{f.severity}** | `{f.check}` | `{f.file}` | {line_str} | {msg} |")

    if contrast_results:
        lines.extend(
            [
                "",
                "## CSS Custom Property WCAG 2.1 Contrast Matrix",
                "",
                "| Status | Scope | File | Foreground | Background | Ratio | WCAG |",
                "|---|---|---|---|---|---|---|",
            ]
        )
        for c in sorted(contrast_results, key=lambda x: (severity_order[x.status], x.ratio)):
            lines.append(
                f"| **{c.status}** | `{c.scope}` | `{c.file}` | `{c.fg_var}` (`{c.fg_hex}`) | "
                f"`{c.bg_var}` (`{c.bg_hex}`) | {c.ratio:.2f}:1 | {c.wcag_level} |"
            )

    return "\n".join(lines) + "\n"


def main(argv: Optional[List[str]] = None) -> int:
    argp = argparse.ArgumentParser(
        description="Deterministic HTML/Astro/CSS static audit verifier for website-audit-master."
    )
    argp.add_argument("path", help="Path to an HTML/Astro/CSS file or site directory.")
    argp.add_argument("--json", action="store_true", help="Output structured JSON report.")
    argp.add_argument(
        "--strict",
        action="store_true",
        help="Exit with code 1 if any FAIL finding is detected.",
    )
    args = argp.parse_args(argv)

    target = Path(args.path).resolve()
    if not target.exists():
        sys.stderr.write(f"Error: path does not exist: {target}\n")
        return 2

    markup_files, style_files = collect_files(target)
    if not markup_files and not style_files:
        sys.stderr.write(
            f"Error: no supported .html, .htm, .astro, or .css files found under: {target}\n"
        )
        return 2

    base_dir = target if target.is_dir() else target.parent
    is_single_target = target.is_file()
    findings: List[Finding] = []
    contrast_results: List[ContrastResult] = []

    for mf in markup_files:
        rel = str(mf.relative_to(base_dir))
        f_list, style_blocks = audit_markup_file(mf, rel, is_single_target)
        findings.extend(f_list)
        if style_blocks:
            combined_css = "\n".join(block for _, block in style_blocks)
            c_findings, c_results = audit_css_contrast(combined_css, rel)
            findings.extend(c_findings)
            contrast_results.extend(c_results)

    for sf in style_files:
        rel = str(sf.relative_to(base_dir))
        css_text = sf.read_text(encoding="utf-8", errors="replace")
        c_findings, c_results = audit_css_contrast(css_text, rel)
        findings.extend(c_findings)
        contrast_results.extend(c_results)

    if target.is_dir() or markup_files:
        findings.append(check_llms_txt(target))

    pass_count = sum(1 for f in findings if f.severity == "PASS")
    warn_count = sum(1 for f in findings if f.severity == "WARN")
    fail_count = sum(1 for f in findings if f.severity == "FAIL")

    if args.json:
        payload = {
            "target": str(target),
            "files_scanned": len(markup_files) + len(style_files),
            "summary": {"PASS": pass_count, "WARN": warn_count, "FAIL": fail_count},
            "findings": [asdict(f) for f in findings],
            "contrast_matrix": [asdict(c) for c in contrast_results],
        }
        sys.stdout.write(json.dumps(payload, indent=2) + "\n")
    else:
        sys.stdout.write(
            render_markdown(
                target, len(markup_files) + len(style_files), findings, contrast_results
            )
        )

    if args.strict and fail_count > 0:
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
