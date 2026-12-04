#!/usr/bin/env python3
"""Generate or validate /llms.txt for static, HTML, Astro, and Markdown sites.

Python 3 standard library only — zero third-party dependencies.

Examples:
  # Generate an llms.txt draft from a site directory
  python3 generate_llms_txt.py --root ./dist --base-url https://example.com \
    --site-name "Acme Cloud" --output ./dist/llms.txt

  # Validate an existing llms.txt file
  python3 generate_llms_txt.py --validate ./public/llms.txt
"""

from __future__ import annotations

import argparse
import json
import os
import re
import sys
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Dict, List, Optional, Tuple
from urllib.parse import urlparse

IGNORED_DIRS = {
    "node_modules",
    ".git",
    ".astro",
    ".next",
    ".vercel",
    ".netlify",
    ".cache",
    "__pycache__",
    "components",
    "layouts",
    "partials",
    "includes",
    "styles",
    "assets",
    "images",
    "scripts",
    "api",
}

PAGE_EXTENSIONS = {".html", ".htm", ".astro", ".md", ".mdx"}

OPTIONAL_ROUTE_TOKENS = (
    "/privacy",
    "/terms",
    "/legal",
    "/cookies",
    "/security",
    "/changelog",
    "/brand",
    "/press",
    "/careers",
)

SKIP_FILENAMES = {
    "404",
    "500",
    "llms",
    "llms-full",
    "readme",
    "license",
    "contributing",
}


@dataclass
class PageRecord:
    source_path: Path
    route: str
    title: str
    description: str
    h1: str
    section: str


class SimpleHTMLMetaParser(HTMLParser):
    """Extract <title>, <meta name='description'>, and first <h1> from HTML."""

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.in_title = False
        self.in_h1 = False
        self.title_parts: List[str] = []
        self.h1_parts: List[str] = []
        self.description: str = ""
        self._h1_done = False

    def handle_starttag(self, tag: str, attrs: List[Tuple[str, Optional[str]]]) -> None:
        tag_l = tag.lower()
        attr_map = {k.lower(): (v or "") for k, v in attrs}
        if tag_l == "title":
            self.in_title = True
        elif tag_l == "h1" and not self._h1_done:
            self.in_h1 = True
        elif tag_l == "meta":
            name = attr_map.get("name", "").strip().lower()
            prop = attr_map.get("property", "").strip().lower()
            content = attr_map.get("content", "").strip()
            if content and (name == "description" or (not self.description and prop == "og:description")):
                self.description = content

    def handle_endtag(self, tag: str) -> None:
        tag_l = tag.lower()
        if tag_l == "title":
            self.in_title = False
        elif tag_l == "h1" and self.in_h1:
            self.in_h1 = False
            self._h1_done = True

    def handle_data(self, data: str) -> None:
        if self.in_title:
            self.title_parts.append(data)
        if self.in_h1:
            self.h1_parts.append(data)

    @property
    def title(self) -> str:
        return clean_ws("".join(self.title_parts))

    @property
    def h1(self) -> str:
        return clean_ws("".join(self.h1_parts))


def clean_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def strip_markdown_inline(text: str) -> str:
    text = re.sub(r"!\[([^\]]*)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
    text = re.sub(r"[`*_~]", "", text)
    return clean_ws(text)


def parse_yaml_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    """Parse simple key: value YAML frontmatter from Markdown/MDX files."""
    if not text.startswith("---"):
        return {}, text
    match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, flags=re.DOTALL)
    if not match:
        return {}, text
    raw_fm = match.group(1)
    body = text[match.end() :]
    meta: Dict[str, str] = {}
    for line in raw_fm.splitlines():
        m = re.match(r"^\s*([A-Za-z0-9_-]+)\s*:\s*(.+?)\s*$", line)
        if not m:
            continue
        key = m.group(1).lower()
        val = m.group(2).strip().strip("\"'")
        meta[key] = val
    return meta, body


def extract_astro_frontmatter(text: str) -> Tuple[Dict[str, str], str]:
    """Extract common title/description assignments from Astro --- frontmatter."""
    if not text.startswith("---"):
        return {}, text
    match = re.match(r"^---\s*\n(.*?)\n---\s*(?:\n|$)", text, flags=re.DOTALL)
    if not match:
        return {}, text
    fm = match.group(1)
    body = text[match.end() :]
    meta: Dict[str, str] = {}
    for key in ("title", "description", "pageTitle", "pageDescription"):
        m = re.search(
            rf"(?:const|let|var)\s+{key}\s*=\s*(['\"`])([^'\"`\n]+)\1",
            fm,
        )
        if m:
            norm_key = "title" if "title" in key.lower() else "description"
            meta.setdefault(norm_key, clean_ws(m.group(2)))
    # Also check Layout props in template body, e.g. <Layout title="..." description="...">
    for attr in ("title", "description"):
        if attr not in meta:
            m = re.search(rf"<\w+Layout[^>]*\b{attr}=(['\"])([^'\"]+)\1", body, flags=re.DOTALL)
            if m:
                meta[attr] = clean_ws(m.group(2))
    return meta, body


def extract_page_metadata(file_path: Path) -> Optional[Tuple[str, str, str]]:
    """Return (title, description, h1) for a page file, or None if draft."""
    try:
        content = file_path.read_text(encoding="utf-8", errors="replace")
    except OSError:
        return None

    ext = file_path.suffix.lower()
    title = ""
    description = ""
    h1 = ""

    if ext in {".md", ".mdx"}:
        fm, body = parse_yaml_frontmatter(content)
        if fm.get("draft", "").lower() == "true":
            return None
        title = fm.get("title", "")
        description = fm.get("description", "") or fm.get("summary", "")
        h1_match = re.search(r"^\s*#\s+(.+)$", body, flags=re.MULTILINE)
        if h1_match:
            h1 = strip_markdown_inline(h1_match.group(1))
        if not description:
            # First prose paragraph fallback
            for block in re.split(r"\n\s*\n", body):
                stripped = block.strip()
                if not stripped or stripped.startswith(("#", "```", ">", "-", "*", "|", "import ", "export ")):
                    continue
                description = strip_markdown_inline(stripped)[:200]
                break
        if not title:
            title = h1

    elif ext == ".astro":
        fm, body = extract_astro_frontmatter(content)
        parser = SimpleHTMLMetaParser()
        try:
            parser.feed(body)
        except Exception:
            pass
        title = fm.get("title", "") or parser.title
        description = fm.get("description", "") or parser.description
        h1 = parser.h1
        if not title:
            title = h1

    else:  # .html / .htm
        parser = SimpleHTMLMetaParser()
        try:
            parser.feed(content)
        except Exception:
            pass
        title = parser.title or parser.h1
        description = parser.description
        h1 = parser.h1

    return clean_ws(title), clean_ws(description), clean_ws(h1)


def derive_route(file_path: Path, root: Path) -> str:
    rel = file_path.relative_to(root)
    parts = list(rel.parts)
    stem = file_path.stem.lower()
    if stem == "index":
        parts = parts[:-1]
    else:
        parts[-1] = file_path.stem
    if not parts:
        return "/"
    return "/" + "/".join(parts)


def humanize_route(route: str) -> str:
    if route == "/":
        return "Home"
    slug = route.strip("/").split("/")[-1]
    return slug.replace("-", " ").replace("_", " ").title()


def classify_section(route: str) -> str:
    r = route.lower()
    if any(r == tok or r.startswith(tok + "/") for tok in OPTIONAL_ROUTE_TOKENS):
        return "Optional"
    if r.startswith(("/docs", "/guide", "/guides", "/api", "/reference", "/mcp", "/cli")):
        return "Documentation & Developer Interfaces"
    if r.startswith(("/compare", "/vs", "/alternatives")):
        return "Comparisons"
    if r.startswith(("/blog", "/articles", "/posts", "/news", "/resources")):
        return "Blog & Resources"
    return "Core Pages"


def discover_pages(root: Path) -> List[PageRecord]:
    pages: List[PageRecord] = []
    seen_routes: set[str] = set()

    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(
            d for d in dirnames if d not in IGNORED_DIRS and not d.startswith((".", "_"))
        )
        for fname in sorted(filenames):
            if fname.startswith((".", "_", "[")):
                continue
            fpath = Path(dirpath) / fname
            if fpath.suffix.lower() not in PAGE_EXTENSIONS:
                continue
            if fpath.stem.lower() in SKIP_FILENAMES:
                continue

            route = derive_route(fpath, root)
            if route in seen_routes:
                continue

            extracted = extract_page_metadata(fpath)
            if extracted is None:
                continue
            title, description, h1 = extracted
            if not title:
                title = humanize_route(route)
            if not description:
                description = h1 if (h1 and h1.lower() != title.lower()) else f"Overview of {title}."

            seen_routes.add(route)
            pages.append(
                PageRecord(
                    source_path=fpath,
                    route=route,
                    title=title,
                    description=description,
                    h1=h1,
                    section=classify_section(route),
                )
            )

    # Ensure root page appears first within Core Pages
    pages.sort(key=lambda p: (p.route != "/", p.route.count("/"), p.route))
    return pages


def build_url(base_url: str, route: str, md_twins: bool) -> str:
    base = base_url.rstrip("/")
    if md_twins:
        if route == "/":
            return f"{base}/index.md"
        return f"{base}{route}.md"
    if route == "/":
        return f"{base}/"
    return f"{base}{route}"


def generate_llms_txt(
    root: Path,
    base_url: str,
    site_name: Optional[str],
    summary: Optional[str],
    md_twins: bool,
    include_optional: bool,
) -> Tuple[str, List[PageRecord]]:
    pages = discover_pages(root)
    home = next((p for p in pages if p.route == "/"), None)

    resolved_name = site_name
    if not resolved_name:
        if home and home.title and home.title.lower() != "home":
            resolved_name = re.split(r"\s*[|\-–—]\s*", home.title)[0].strip()
        else:
            parsed = urlparse(base_url)
            resolved_name = (parsed.netloc or root.name).replace("www.", "")

    resolved_summary = summary
    if not resolved_summary:
        if home and home.description:
            resolved_summary = home.description
        else:
            resolved_summary = (
                f"{resolved_name} official documentation, product overview, pricing, and technical resources."
            )

    section_order = [
        "Core Pages",
        "Comparisons",
        "Documentation & Developer Interfaces",
        "Blog & Resources",
        "Optional",
    ]
    grouped: Dict[str, List[PageRecord]] = {sec: [] for sec in section_order}
    for page in pages:
        if page.section == "Optional" and not include_optional:
            continue
        grouped.setdefault(page.section, []).append(page)

    lines: List[str] = [
        f"# {resolved_name}",
        "",
        f"> {clean_ws(resolved_summary)}",
        "",
    ]

    for sec in section_order:
        items = grouped.get(sec, [])
        if not items:
            continue
        lines.append(f"## {sec}")
        lines.append("")
        for p in items:
            url = build_url(base_url, p.route, md_twins=md_twins)
            desc = clean_ws(p.description).rstrip(".") + "."
            # Strip trailing site-name suffix from page titles for cleaner links
            clean_title = p.title
            if resolved_name and f" | {resolved_name}" in clean_title:
                clean_title = clean_title.split(f" | {resolved_name}")[0].strip()
            elif resolved_name and f" - {resolved_name}" in clean_title:
                clean_title = clean_title.split(f" - {resolved_name}")[0].strip()
            lines.append(f"- [{clean_title}]({url}): {desc}")
        lines.append("")

    return "\n".join(lines).rstrip() + "\n", pages


@dataclass
class ValidationReport:
    path: str
    errors: List[str] = field(default_factory=list)
    warnings: List[str] = field(default_factory=list)
    h1_title: str = ""
    blockquote: str = ""
    sections: List[str] = field(default_factory=list)
    link_count: int = 0

    @property
    def valid(self) -> bool:
        return len(self.errors) == 0


LINK_LINE_RE = re.compile(r"^\s*[-*]\s+\[([^\]]*)\]\(([^)\s]*)\)(?:\s*:\s*(.*))?\s*$")


def validate_llms_txt(path: Path) -> ValidationReport:
    report = ValidationReport(path=str(path))
    if not path.exists():
        report.errors.append(f"File not found: {path}")
        return report
    if not path.is_file():
        report.errors.append(f"Path is not a regular file: {path}")
        return report

    try:
        raw = path.read_text(encoding="utf-8")
    except UnicodeDecodeError as exc:
        report.errors.append(f"File is not valid UTF-8: {exc}")
        return report

    if not raw.strip():
        report.errors.append("File is empty.")
        return report

    lines = raw.splitlines()
    first_non_empty_idx: Optional[int] = None
    for idx, line in enumerate(lines):
        if line.strip():
            first_non_empty_idx = idx
            break

    if first_non_empty_idx is None:
        report.errors.append("File contains only whitespace.")
        return report

    if first_non_empty_idx > 0:
        report.warnings.append(f"Line {first_non_empty_idx + 1}: Avoid leading blank lines before the H1 title.")

    first_line = lines[first_non_empty_idx]
    h1_match = re.match(r"^#\s+(.+?)\s*$", first_line)
    if not h1_match:
        report.errors.append(
            f"Line {first_non_empty_idx + 1}: First non-empty line must be an H1 heading (`# Brand Name`)."
        )
    else:
        report.h1_title = h1_match.group(1).strip()
        if not report.h1_title:
            report.errors.append(f"Line {first_non_empty_idx + 1}: H1 title cannot be empty.")

    # Track structure across all lines
    in_section = False
    seen_blockquote = False
    seen_h1_count = 0
    seen_urls: Dict[str, int] = {}
    blockquote_lines: List[str] = []

    for lineno, line in enumerate(lines, start=1):
        stripped = line.strip()
        if not stripped:
            continue

        if re.match(r"^#\s+", stripped):
            seen_h1_count += 1
            if seen_h1_count > 1:
                report.errors.append(
                    f"Line {lineno}: Multiple H1 headings found; llms.txt must have exactly one `#` H1 title."
                )
            continue

        if re.match(r"^##\s+(.+)$", stripped):
            sec_name = re.match(r"^##\s+(.+)$", stripped).group(1).strip()
            report.sections.append(sec_name)
            in_section = True
            continue

        if re.match(r"^###+\s+", stripped):
            if not in_section:
                report.errors.append(
                    f"Line {lineno}: Subheading (`###`) appeared before any `##` section heading."
                )
            else:
                report.warnings.append(
                    f"Line {lineno}: Nested heading (`###`) inside section; flat `##` sections are preferred by parsers."
                )
            continue

        if stripped.startswith(">"):
            if in_section:
                report.warnings.append(
                    f"Line {lineno}: Blockquote found inside a `##` section; keep the summary blockquote directly after H1."
                )
            else:
                seen_blockquote = True
                blockquote_lines.append(stripped.lstrip(">").strip())
            continue

        if in_section and stripped.startswith(("-", "*")):
            m = LINK_LINE_RE.match(line)
            if not m:
                report.errors.append(
                    f"Line {lineno}: Malformed Markdown link item. Expected `- [Title](https://...): description`."
                )
                continue
            link_text = m.group(1).strip()
            url = m.group(2).strip()
            desc = (m.group(3) or "").strip()

            if not link_text:
                report.errors.append(f"Line {lineno}: Empty Markdown link title `[]()`.")
            parsed = urlparse(url)
            if not url or parsed.scheme not in {"http", "https"} or not parsed.netloc:
                report.errors.append(
                    f"Line {lineno}: Invalid or non-absolute URL `{url}`; use full `https://...` URLs."
                )
            else:
                if url in seen_urls:
                    report.warnings.append(
                        f"Line {lineno}: Duplicate URL `{url}` (first seen on line {seen_urls[url]})."
                    )
                else:
                    seen_urls[url] = lineno

            if not desc:
                report.warnings.append(
                    f"Line {lineno}: Link `[{link_text}]` has no `: description` suffix; add a factual 1-sentence summary."
                )
            report.link_count += 1
        elif in_section and "[" in stripped and "]" in stripped:
            report.errors.append(
                f"Line {lineno}: Link inside `##` section must be formatted as a Markdown bullet `- [Title](URL): description`."
            )

    if not seen_blockquote:
        report.errors.append("Missing required blockquote summary (`> ...`) directly after the `# H1` title.")
    else:
        report.blockquote = clean_ws(" ".join(blockquote_lines))
        if len(report.blockquote) < 20:
            report.warnings.append(
                f"Blockquote summary is very short ({len(report.blockquote)} chars); state category, buyer, and value clearly."
            )
        elif len(report.blockquote) > 320:
            report.warnings.append(
                f"Blockquote summary is long ({len(report.blockquote)} chars); keep under ~260–300 chars."
            )

    if not report.sections:
        report.errors.append("Missing `##` section headings; add at least one grouped link section (e.g., `## Core Pages`).")
    if report.link_count == 0:
        report.errors.append("No valid Markdown links found under `##` sections.")

    return report


def format_validation_report(report: ValidationReport) -> str:
    status = "PASS" if report.valid else "FAIL"
    lines = [
        f"# llms.txt Validation Report: {status}",
        "",
        f"- **File:** `{report.path}`",
        f"- **H1 Title:** `{report.h1_title or '(missing)'}`",
        f"- **Sections:** {len(report.sections)} ({', '.join(report.sections) if report.sections else 'none'})",
        f"- **Valid Links:** {report.link_count}",
        f"- **Errors:** {len(report.errors)} | **Warnings:** {len(report.warnings)}",
        "",
    ]
    if report.errors:
        lines.append("## Errors")
        for err in report.errors:
            lines.append(f"- {err}")
        lines.append("")
    if report.warnings:
        lines.append("## Warnings")
        for warn in report.warnings:
            lines.append(f"- {warn}")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Generate a clean /llms.txt draft from a static/Astro/HTML/Markdown site or validate an existing llms.txt."
    )
    parser.add_argument(
        "--validate",
        metavar="PATH",
        help="Validate an existing llms.txt file instead of generating one.",
    )
    parser.add_argument(
        "--root",
        default=".",
        help="Site directory to scan in generate mode (default: current directory).",
    )
    parser.add_argument(
        "--base-url",
        default="https://example.com",
        help="Canonical base URL used for generated links (default: https://example.com).",
    )
    parser.add_argument("--site-name", help="Override H1 site/brand name.")
    parser.add_argument("--summary", help="Override blockquote positioning summary.")
    parser.add_argument(
        "--output",
        help="Write generated llms.txt to this file path (prints to stdout if omitted).",
    )
    parser.add_argument(
        "--md-twins",
        action="store_true",
        help="Emit .md twin URLs (e.g. /pricing.md) in generated links.",
    )
    parser.add_argument(
        "--include-optional",
        action="store_true",
        help="Include legal/privacy/changelog pages under an `## Optional` section.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Output validation results as JSON (for --validate mode).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Exit non-zero if validation warnings are present.",
    )

    args = parser.parse_args(argv)

    if args.validate:
        report = validate_llms_txt(Path(args.validate))
        if args.json:
            payload = {
                "path": report.path,
                "valid": report.valid and (not args.strict or len(report.warnings) == 0),
                "h1_title": report.h1_title,
                "blockquote": report.blockquote,
                "sections": report.sections,
                "link_count": report.link_count,
                "errors": report.errors,
                "warnings": report.warnings,
            }
            print(json.dumps(payload, indent=2))
        else:
            print(format_validation_report(report), end="")
        if not report.valid or (args.strict and report.warnings):
            return 1
        return 0

    root = Path(args.root).resolve()
    if not root.exists() or not root.is_dir():
        print(f"Error: root directory does not exist: {root}", file=sys.stderr)
        return 1

    output_text, pages = generate_llms_txt(
        root=root,
        base_url=args.base_url,
        site_name=args.site_name,
        summary=args.summary,
        md_twins=args.md_twins,
        include_optional=args.include_optional,
    )

    if not pages:
        print(f"Warning: no HTML/Astro/Markdown pages discovered under {root}", file=sys.stderr)

    if args.output:
        out_path = Path(args.output)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(output_text, encoding="utf-8")
        print(f"Wrote {out_path} ({len(pages)} pages indexed).", file=sys.stderr)
    else:
        print(output_text, end="")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
