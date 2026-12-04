#!/usr/bin/env python3
"""Static media & Core Web Vitals markup budget checker.

Scans HTML/Astro/JSX/TSX files and image assets using Python 3 stdlib only.
Checks:
  - Oversized hero images (>150KB default) and general images (>250KB default)
  - Unoptimized legacy formats (BMP/TIFF) and large PNGs (>100KB) or GIFs (>100KB)
  - Oversized intrinsic dimensions (>2400px wide) via stdlib binary header inspection
  - <img> tags missing width or height attributes (CLS risk)
  - First / hero <img> using loading="lazy" (LCP risk) or missing fetchpriority="high"
  - <img> tags missing alt attribute completely (alt="" is valid for decorative images)
  - Hero raster images not served as AVIF/WebP or wrapped in <picture> with AVIF/WebP

Examples:
  python3 check_media_budget.py --root .
  python3 check_media_budget.py --root ./dist --json --strict
"""

from __future__ import annotations

import argparse
import json
import os
import re
import struct
import sys
from dataclasses import asdict, dataclass
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Set, Tuple

IGNORED_DIRS = {
    "node_modules",
    ".git",
    ".next",
    ".vercel",
    ".netlify",
    ".cache",
    "__pycache__",
    ".astro",
    "venv",
    ".venv",
}

MARKUP_EXTENSIONS = {".html", ".htm", ".astro", ".jsx", ".tsx"}
IMAGE_EXTENSIONS = {
    ".jpg",
    ".jpeg",
    ".png",
    ".webp",
    ".avif",
    ".gif",
    ".bmp",
    ".tif",
    ".tiff",
    ".svg",
}
LEGACY_UNOPTIMIZED_EXTS = {".bmp", ".tif", ".tiff"}
MODERN_RASTER_EXTS = {".avif", ".webp"}
HERO_NAME_TOKENS = ("hero", "banner", "cover", "above-fold", "above_fold", "jumbotron")
ICON_NAME_TOKENS = ("icon", "favicon", "logo", "avatar", "badge", "emoji")


@dataclass
class Finding:
    severity: str  # "ERROR" or "WARN"
    code: str
    path: str
    message: str
    line: Optional[int] = None


@dataclass
class AssetSummary:
    path: str
    ext: str
    size_kb: float
    width: Optional[int]
    height: Optional[int]
    is_hero: bool


def read_image_dimensions(path: Path) -> Tuple[Optional[int], Optional[int]]:
    """Pure-stdlib pixel dimension parser for PNG, GIF, JPEG, and WebP."""
    ext = path.suffix.lower()
    try:
        with path.open("rb") as f:
            head = f.read(64)
            if len(head) < 16:
                return None, None

            # PNG
            if ext == ".png" and head[:8] == b"\x89PNG\r\n\x1a\n":
                w, h = struct.unpack(">II", head[16:24])
                return int(w), int(h)

            # GIF
            if ext == ".gif" and head[:6] in (b"GIF87a", b"GIF89a"):
                w, h = struct.unpack("<HH", head[6:10])
                return int(w), int(h)

            # WebP
            if ext == ".webp" and head[:4] == b"RIFF" and head[8:12] == b"WEBP":
                chunk = head[12:16]
                if chunk == b"VP8X" and len(head) >= 30:
                    w = 1 + int.from_bytes(head[24:27], "little")
                    h = 1 + int.from_bytes(head[27:30], "little")
                    return w, h
                if chunk == b"VP8 " and len(head) >= 30:
                    w, h = struct.unpack("<HH", head[26:30])
                    return int(w & 0x3FFF), int(h & 0x3FFF)
                if chunk == b"VP8L" and len(head) >= 25:
                    bits = struct.unpack("<I", head[21:25])[0]
                    w = (bits & 0x3FFF) + 1
                    h = ((bits >> 14) & 0x3FFF) + 1
                    return int(w), int(h)

            # JPEG
            if ext in {".jpg", ".jpeg"} and head[:2] == b"\xff\xd8":
                f.seek(2)
                while True:
                    byte = f.read(1)
                    if not byte:
                        break
                    if byte != b"\xff":
                        continue
                    marker = f.read(1)
                    while marker == b"\xff":
                        marker = f.read(1)
                    if not marker:
                        break
                    m = marker[0]
                    # Standalone markers without length
                    if m in (0xD8, 0xD9, 0x01) or (0xD0 <= m <= 0xD7):
                        continue
                    size_bytes = f.read(2)
                    if len(size_bytes) < 2:
                        break
                    seg_len = struct.unpack(">H", size_bytes)[0]
                    if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                        sof = f.read(5)
                        if len(sof) == 5:
                            h, w = struct.unpack(">HH", sof[1:5])
                            return int(w), int(h)
                        break
                    if seg_len < 2:
                        break
                    f.seek(seg_len - 2, os.SEEK_CUR)
    except OSError:
        return None, None
    return None, None


@dataclass
class ImgOccurrence:
    line: int
    attrs: Dict[str, Optional[str]]
    in_picture: bool
    picture_has_modern_source: bool


class MarkupMediaParser(HTMLParser):
    """Parse <picture>, <source>, and <img> tags from HTML/Astro templates."""

    def __init__(self, line_offset: int = 0) -> None:
        super().__init__(convert_charrefs=True)
        self.line_offset = line_offset
        self.images: List[ImgOccurrence] = []
        self._in_picture = False
        self._picture_has_modern = False

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        self._process_tag(tag, attrs)

    def handle_startendtag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        self._process_tag(tag, attrs)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() == "picture":
            self._in_picture = False
            self._picture_has_modern = False

    def _process_tag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        tag_l = tag.lower()
        attr_map = {k.lower(): v for k, v in attrs}
        if tag_l == "picture":
            self._in_picture = True
            self._picture_has_modern = False
        elif tag_l == "source" and self._in_picture:
            mime = (attr_map.get("type") or "").lower()
            srcset = (attr_map.get("srcset") or "").lower()
            if "image/avif" in mime or "image/webp" in mime or ".avif" in srcset or ".webp" in srcset:
                self._picture_has_modern = True
        elif tag_l == "img":
            lineno, _ = self.getpos()
            self.images.append(
                ImgOccurrence(
                    line=lineno + self.line_offset,
                    attrs=attr_map,
                    in_picture=self._in_picture,
                    picture_has_modern_source=self._picture_has_modern,
                )
            )


JSX_IMG_RE = re.compile(r"<img\b([^>]*?)/?>", flags=re.IGNORECASE | re.DOTALL)
JSX_ATTR_RE = re.compile(
    r"([a-zA-Z_:][a-zA-Z0-9_:\-]*)(?:\s*=\s*(?:\"([^\"]*)\"|'([^']*)'|\{([^}]*)\}))?"
)


def parse_jsx_images(content: str) -> List[ImgOccurrence]:
    """Fallback parser for JSX/TSX files where HTMLParser struggles with JS expressions."""
    occurrences: List[ImgOccurrence] = []
    # Find <picture>...</picture> spans to detect modern sources
    picture_spans: List[Tuple[int, int, bool]] = []
    for pm in re.finditer(r"<picture\b[^>]*>(.*?)</picture>", content, flags=re.IGNORECASE | re.DOTALL):
        inner = pm.group(1).lower()
        has_modern = any(tok in inner for tok in ("image/avif", "image/webp", ".avif", ".webp"))
        picture_spans.append((pm.start(), pm.end(), has_modern))

    for m in JSX_IMG_RE.finditer(content):
        attr_text = m.group(1)
        # Skip spread props like {...props} by noting them
        has_spread = "{..." in attr_text
        attrs: Dict[str, Optional[str]] = {}
        for am in JSX_ATTR_RE.finditer(attr_text):
            k = am.group(1).lower()
            val = am.group(2) if am.group(2) is not None else (
                am.group(3) if am.group(3) is not None else am.group(4)
            )
            attrs[k] = val
        if has_spread:
            attrs["__spread__"] = "1"

        pos = m.start()
        lineno = content.count("\n", 0, pos) + 1
        in_pic = False
        has_modern = False
        for start, end, mod in picture_spans:
            if start <= pos <= end:
                in_pic = True
                has_modern = mod
                break

        occurrences.append(
            ImgOccurrence(
                line=lineno,
                attrs=attrs,
                in_picture=in_pic,
                picture_has_modern_source=has_modern,
            )
        )
    return occurrences


def extract_images_from_markup(path: Path) -> List[ImgOccurrence]:
    try:
        content = path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return []

    ext = path.suffix.lower()
    if ext in {".jsx", ".tsx"}:
        return parse_jsx_images(content)

    line_offset = 0
    body = content
    if ext == ".astro" and content.startswith("---"):
        m = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", content, flags=re.DOTALL)
        if m:
            line_offset = content[: m.end()].count("\n")
            body = content[m.end() :]

    parser = MarkupMediaParser(line_offset=line_offset)
    try:
        parser.feed(body)
    except Exception:
        return parse_jsx_images(content)
    return parser.images


def looks_like_small_icon(img: ImgOccurrence) -> bool:
    src = (img.attrs.get("src") or "").lower()
    cls = (img.attrs.get("class") or img.attrs.get("classname") or "").lower()
    if any(tok in src for tok in ICON_NAME_TOKENS) or any(tok in cls for tok in ("logo", "icon", "avatar")):
        return True
    try:
        w = int(str(img.attrs.get("width") or "").strip())
        h = int(str(img.attrs.get("height") or "").strip())
        if w <= 64 and h <= 64:
            return True
    except ValueError:
        pass
    return False


def looks_like_hero_img(img: ImgOccurrence) -> bool:
    haystack = " ".join(
        str(img.attrs.get(k) or "") for k in ("src", "class", "classname", "id", "alt")
    ).lower()
    return any(tok in haystack for tok in HERO_NAME_TOKENS)


def check_markup_file(
    path: Path, root: Path, hero_basenames: Set[str]
) -> Tuple[List[Finding], int]:
    findings: List[Finding] = []
    rel = str(path.relative_to(root))
    imgs = extract_images_from_markup(path)
    if not imgs:
        return findings, 0

    # Pick the primary LCP candidate: first non-icon content image, or very first <img>
    lcp_idx: Optional[int] = None
    for idx, img in enumerate(imgs):
        if not looks_like_small_icon(img):
            lcp_idx = idx
            break
    if lcp_idx is None:
        lcp_idx = 0

    for idx, img in enumerate(imgs):
        attrs = img.attrs
        src = (attrs.get("src") or "").strip()
        src_clean = src.split("?")[0].split("#")[0]
        src_ext = Path(src_clean).suffix.lower() if src_clean else ""
        is_lcp_candidate = idx == lcp_idx or looks_like_hero_img(img)
        has_spread = "__spread__" in attrs

        if is_lcp_candidate and src_clean:
            hero_basenames.add(Path(src_clean).name.lower())

        # 1. Missing alt attribute (alt="" is explicitly allowed for decorative images)
        if "alt" not in attrs and not has_spread:
            findings.append(
                Finding(
                    severity="ERROR",
                    code="MISSING_ALT",
                    path=rel,
                    line=img.line,
                    message=f'<img> ({src or "unknown src"}) is missing an `alt` attribute (use `alt=""` if decorative).',
                )
            )

        # 2. Missing width or height (CLS risk)
        if not has_spread and ("width" not in attrs or "height" not in attrs):
            missing = [a for a in ("width", "height") if a not in attrs]
            findings.append(
                Finding(
                    severity="ERROR",
                    code="MISSING_DIMENSIONS",
                    path=rel,
                    line=img.line,
                    message=f'<img> ({src or "unknown src"}) is missing `{"` and `".join(missing)}` (CLS risk).',
                )
            )

        # 3. LCP / first image checks
        loading_val = (attrs.get("loading") or "").strip().lower()
        fetchpriority_val = (attrs.get("fetchpriority") or "").strip().lower()

        if is_lcp_candidate:
            if loading_val == "lazy":
                findings.append(
                    Finding(
                        severity="ERROR",
                        code="LCP_LAZY_LOADED",
                        path=rel,
                        line=img.line,
                        message=f'First/hero <img> ({src or "unknown src"}) uses `loading="lazy"` — remove lazy loading above the fold to protect LCP.',
                    )
                )
            if fetchpriority_val != "high" and not looks_like_small_icon(img):
                findings.append(
                    Finding(
                        severity="WARN",
                        code="LCP_MISSING_FETCHPRIORITY",
                        path=rel,
                        line=img.line,
                        message=f'LCP candidate <img> ({src or "unknown src"}) is missing `fetchpriority="high"`.',
                    )
                )
            if (
                src_ext in {".jpg", ".jpeg", ".png"}
                and not (img.in_picture and img.picture_has_modern_source)
                and not looks_like_small_icon(img)
            ):
                findings.append(
                    Finding(
                        severity="WARN",
                        code="HERO_LEGACY_FORMAT",
                        path=rel,
                        line=img.line,
                        message=f'Hero/LCP <img> ({src}) uses {src_ext} without AVIF/WebP sources in a <picture> element.',
                    )
                )

    return findings, len(imgs)


def check_asset_file(
    path: Path,
    root: Path,
    hero_basenames: Set[str],
    hero_limit_kb: float,
    general_limit_kb: float,
    png_limit_kb: float,
    max_width: int,
) -> Tuple[List[Finding], AssetSummary]:
    findings: List[Finding] = []
    rel = str(path.relative_to(root))
    ext = path.suffix.lower()
    size_bytes = path.stat().st_size
    size_kb = round(size_bytes / 1024.0, 1)

    name_lower = path.name.lower()
    rel_lower = rel.lower()
    is_hero = (
        name_lower in hero_basenames
        or any(tok in name_lower for tok in HERO_NAME_TOKENS)
        or "/hero/" in rel_lower
    )

    width, height = read_image_dimensions(path)

    # 1. Legacy unoptimized formats (BMP, TIFF)
    if ext in LEGACY_UNOPTIMIZED_EXTS:
        findings.append(
            Finding(
                severity="ERROR",
                code="UNOPTIMIZED_FORMAT",
                path=rel,
                message=f"Unoptimized {ext.upper()} asset ({size_kb} KB). Convert to AVIF/WebP (or SVG for graphics).",
            )
        )

    # 2. Byte-weight budgets
    if is_hero and size_kb > hero_limit_kb:
        findings.append(
            Finding(
                severity="ERROR",
                code="HERO_OVER_BUDGET",
                path=rel,
                message=f"Hero image is {size_kb} KB (budget: <= {hero_limit_kb:.0f} KB). Re-encode to AVIF/WebP and resize.",
            )
        )
    elif not is_hero and size_kb > general_limit_kb:
        findings.append(
            Finding(
                severity="ERROR",
                code="IMAGE_OVER_BUDGET",
                path=rel,
                message=f"Image asset is {size_kb} KB (budget: <= {general_limit_kb:.0f} KB). Compress or serve responsive sizes.",
            )
        )

    # 3. Large PNGs (>100KB)
    if ext == ".png" and size_kb > png_limit_kb:
        findings.append(
            Finding(
                severity="WARN",
                code="LARGE_PNG",
                path=rel,
                message=f"Large PNG ({size_kb} KB > {png_limit_kb:.0f} KB). Convert photos/screenshots to AVIF/WebP or diagrams to SVG.",
            )
        )

    # 4. Large GIFs (>100KB)
    if ext == ".gif" and size_kb > 100.0:
        findings.append(
            Finding(
                severity="WARN",
                code="LARGE_GIF",
                path=rel,
                message=f"Large GIF ({size_kb} KB). Replace animated GIFs with muted looping MP4/WebM <video> or animated AVIF/WebP.",
            )
        )

    # 5. Large SVGs (>50KB)
    if ext == ".svg" and size_kb > 50.0:
        findings.append(
            Finding(
                severity="WARN",
                code="LARGE_SVG",
                path=rel,
                message=f"Large SVG ({size_kb} KB > 50 KB). Run SVGO and check for embedded base64 raster images.",
            )
        )

    # 6. Oversized intrinsic width
    if width is not None and width > max_width:
        findings.append(
            Finding(
                severity="WARN",
                code="OVERSIZED_DIMENSIONS",
                path=rel,
                message=f"Intrinsic dimensions are {width}x{height}px (>{max_width}px wide). Downscale and provide responsive srcset.",
            )
        )

    summary = AssetSummary(
        path=rel,
        ext=ext,
        size_kb=size_kb,
        width=width,
        height=height,
        is_hero=is_hero,
    )
    return findings, summary


def scan_project(
    root: Path,
    hero_limit_kb: float,
    general_limit_kb: float,
    png_limit_kb: float,
    max_width: int,
) -> Dict[str, object]:
    markup_files: List[Path] = []
    asset_files: List[Path] = []

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in IGNORED_DIRS)
        for fname in sorted(filenames):
            fpath = Path(dirpath) / fname
            ext = fpath.suffix.lower()
            if ext in MARKUP_EXTENSIONS:
                markup_files.append(fpath)
            elif ext in IMAGE_EXTENSIONS:
                asset_files.append(fpath)

    findings: List[Finding] = []
    hero_basenames: Set[str] = set()
    total_img_tags = 0

    for mf in markup_files:
        m_findings, count = check_markup_file(mf, root, hero_basenames)
        findings.extend(m_findings)
        total_img_tags += count

    assets: List[AssetSummary] = []
    for af in asset_files:
        a_findings, summary = check_asset_file(
            af,
            root,
            hero_basenames=hero_basenames,
            hero_limit_kb=hero_limit_kb,
            general_limit_kb=general_limit_kb,
            png_limit_kb=png_limit_kb,
            max_width=max_width,
        )
        findings.extend(a_findings)
        assets.append(summary)

    assets.sort(key=lambda a: a.size_kb, reverse=True)
    errors = [f for f in findings if f.severity == "ERROR"]
    warnings = [f for f in findings if f.severity == "WARN"]

    return {
        "root": str(root),
        "budgets": {
            "hero_limit_kb": hero_limit_kb,
            "general_limit_kb": general_limit_kb,
            "png_limit_kb": png_limit_kb,
            "max_width_px": max_width,
        },
        "stats": {
            "markup_files_scanned": len(markup_files),
            "img_tags_scanned": total_img_tags,
            "image_assets_scanned": len(assets),
            "total_image_weight_kb": round(sum(a.size_kb for a in assets), 1),
            "errors": len(errors),
            "warnings": len(warnings),
        },
        "passed": len(errors) == 0,
        "findings": [asdict(f) for f in findings],
        "largest_assets": [asdict(a) for a in assets[:10]],
    }


def format_markdown_report(result: Dict[str, object]) -> str:
    stats = result["stats"]
    budgets = result["budgets"]
    findings = result["findings"]
    largest = result["largest_assets"]
    status = "PASS" if result["passed"] else "FAIL"

    lines = [
        f"# Media & CWV Budget Report: {status}",
        "",
        f"- **Scanned Root:** `{result['root']}`",
        f"- **Budgets:** Hero `<= {budgets['hero_limit_kb']:.0f} KB` | General `<= {budgets['general_limit_kb']:.0f} KB` | PNG warn `> {budgets['png_limit_kb']:.0f} KB` | Max width `<= {budgets['max_width_px']}px`",
        f"- **Coverage:** {stats['markup_files_scanned']} markup files ({stats['img_tags_scanned']} `<img>` tags), {stats['image_assets_scanned']} image assets ({stats['total_image_weight_kb']} KB total)",
        f"- **Results:** **{stats['errors']} Errors**, **{stats['warnings']} Warnings**",
        "",
    ]

    if findings:
        lines.append("## Findings")
        lines.append("")
        lines.append("| Severity | Code | Location | Details |")
        lines.append("|---|---|---|---|")
        for f in findings:
            loc = f"`{f['path']}:{f['line']}`" if f["line"] else f"`{f['path']}`"
            msg = str(f["message"]).replace("|", "\\|")
            lines.append(f"| **{f['severity']}** | `{f['code']}` | {loc} | {msg} |")
        lines.append("")
    else:
        lines.append("All scanned images and markup pass the configured media budgets.")
        lines.append("")

    if largest:
        lines.append("## Largest Image Assets (Top 10)")
        lines.append("")
        lines.append("| Asset | Role | Size | Dimensions |")
        lines.append("|---|---|---:|---|")
        for a in largest:
            role = "Hero" if a["is_hero"] else "General"
            dims = f"{a['width']}x{a['height']}px" if a["width"] and a["height"] else "—"
            lines.append(f"| `{a['path']}` | {role} | {a['size_kb']} KB | {dims} |")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Check static HTML/Astro/JSX markup and image assets against Core Web Vitals & media budgets."
    )
    parser.add_argument(
        "--root",
        default=".",
        help="Project or build directory to scan (default: current directory).",
    )
    parser.add_argument(
        "--hero-limit-kb",
        type=float,
        default=150.0,
        help="Maximum hero image size in KB (default: 150).",
    )
    parser.add_argument(
        "--general-limit-kb",
        type=float,
        default=250.0,
        help="Maximum general image size in KB (default: 250).",
    )
    parser.add_argument(
        "--png-limit-kb",
        type=float,
        default=100.0,
        help="Warning threshold for PNG assets in KB (default: 100).",
    )
    parser.add_argument(
        "--max-width",
        type=int,
        default=2400,
        help="Warning threshold for intrinsic image width in pixels (default: 2400).",
    )
    parser.add_argument("--json", action="store_true", help="Output report as JSON.")
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero if any warnings are found (in addition to errors).",
    )

    args = parser.parse_args(argv)
    root = Path(args.root).resolve()
    if not root.exists() or not root.is_dir():
        print(f"Error: root directory does not exist: {root}", file=sys.stderr)
        return 1

    result = scan_project(
        root=root,
        hero_limit_kb=args.hero_limit_kb,
        general_limit_kb=args.general_limit_kb,
        png_limit_kb=args.png_limit_kb,
        max_width=args.max_width,
    )

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(format_markdown_report(result), end="")

    stats = result["stats"]
    if stats["errors"] > 0 or (args.strict and stats["warnings"] > 0):
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
