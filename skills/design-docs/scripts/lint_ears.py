#!/usr/bin/env python3
"""Check the two EARS tables documented in references/ears.md."""
import argparse
import json
import re
from pathlib import Path

SECTIONS = {"requirements": "Requirement", "acceptance criteria": "Acceptance criterion"}
ID = re.compile(r"REQ-[0-9]+")
FORMS = re.compile(
    r"(?:The .+|When .+, the .+|While .+, the .+|Where .+, the .+|"
    r"If .+, then the .+|While .+, when .+, the .+) shall .+\.", re.IGNORECASE
)


def lint(text):
    rows = {section: {} for section in SECTIONS}
    issues = []
    section = None
    fence = None
    for number, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        marker = re.match(r"^(\x60{3,}|~{3,})", line)
        if fence:
            if line.startswith(fence) and not line.rstrip(fence[0]):
                fence = None
            continue
        if marker:
            fence = marker.group()
            continue
        heading = re.fullmatch(r"#{1,6}\s+(.+)", line)
        if heading:
            section = heading[1].casefold()
            continue
        if section not in rows or not line.startswith("|"):
            continue
        cells = [c.strip() for c in re.split(r"(?<!\\)\|", line.strip("|"))]
        if cells == ["ID", SECTIONS[section]] or all(re.fullmatch(r":?-+:?", c) for c in cells):
            continue
        if len(cells) != 2 or not ID.fullmatch(cells[0]) or not cells[1]:
            issues.append(f"Line {number}: expected a REQ-<digits> ID and nonempty text.")
            continue
        ident, statement = cells
        if ident in rows[section]:
            issues.append(f"Line {number}: duplicate {ident} in {section}.")
        rows[section][ident] = number
        if section == "requirements" and not FORMS.fullmatch(statement):
            issues.append(f"Line {number}: {ident} does not match a documented EARS form.")

    requirements, criteria = rows["requirements"], rows["acceptance criteria"]
    if not requirements:
        issues.append("No requirements found.")
    for ident in sorted(requirements.keys() - criteria.keys()):
        issues.append(f"{ident} lacks an acceptance criterion.")
    for ident in sorted(criteria.keys() - requirements.keys()):
        issues.append(f"{ident} has no corresponding requirement.")
    return {"requirements_checked": len(requirements), "passed": not issues, "findings": issues}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("spec", type=Path)
    args = parser.parse_args()
    try:
        report = lint(args.spec.read_text(encoding="utf-8"))
    except (OSError, UnicodeError) as exc:
        parser.exit(2, f"Cannot read spec: {exc}\n")
    print(json.dumps(report, indent=2))
    raise SystemExit(0 if report["passed"] else 1)
