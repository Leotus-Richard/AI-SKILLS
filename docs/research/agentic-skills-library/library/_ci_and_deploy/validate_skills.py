#!/usr/bin/env python3
"""Offline Tier-1 validator for agentskills.io SKILL.md compliance and Unicode injection checks."""
import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z][a-z0-9-]{0,63}$")
INVISIBLE_RE = re.compile(r"[\u200B-\u200F\u202A-\u202E\u2060-\u206F\uFEFF\U000E0000-\U000E007F]")

def validate_root(skills_root: Path) -> int:
    errors = []
    skill_files = sorted(skills_root.rglob("SKILL.md"))
    if not skill_files:
        print(f"ERROR: No SKILL.md files found under {skills_root}")
        return 1
    for sf in skill_files:
        text = sf.read_text(encoding="utf-8")
        if INVISIBLE_RE.search(text):
            errors.append(f"{sf}: invisible Unicode character detected")
        if "[cite:" in text:
            errors.append(f"{sf}: stray citation tag detected")
        if len(text.encode("utf-8")) > 32768:
            errors.append(f"{sf}: exceeds 32 KiB manifest cap")
        lines = text.splitlines()
        if len(lines) > 500:
            errors.append(f"{sf}: exceeds 500-line hard cap ({len(lines)} lines)")
        if not text.startswith("---\n"):
            errors.append(f"{sf}: missing YAML frontmatter")
            continue
        end = text.find("\n---\n", 4)
        if end == -1:
            errors.append(f"{sf}: unterminated YAML frontmatter")
            continue
        fm = text[4:end]
        m_name = re.search(r"^name:\s*([^\n]+)$", fm, re.M)
        m_desc = re.search(r'^description:\s*"([^"]+)"$', fm, re.M)
        if not m_name:
            errors.append(f"{sf}: missing name")
        else:
            name = m_name.group(1).strip()
            if not NAME_RE.match(name) or "--" in name:
                errors.append(f"{sf}: invalid kebab-case name '{name}'")
            if name != sf.parent.name:
                errors.append(f"{sf}: name '{name}' != directory '{sf.parent.name}'")
            if "anthropic" in name or "claude" in name:
                errors.append(f"{sf}: reserved word in name '{name}'")
        if not m_desc:
            errors.append(f"{sf}: missing quoted description")
        else:
            desc = m_desc.group(1)
            if not desc.startswith("Use when "):
                errors.append(f"{sf}: description must start with 'Use when '")
            if len(desc) > 1024:
                errors.append(f"{sf}: description exceeds 1024 chars")
        for forbidden in ("alwaysApply:", "globs:"):
            if forbidden in fm:
                errors.append(f"{sf}: forbidden frontmatter key '{forbidden}'")
    if errors:
        print("\n".join(errors))
        print(f"FAILED: {len(errors)} error(s) across {len(skill_files)} skills.")
        return 1
    print(f"PASSED: All {len(skill_files)} SKILL.md files comply with agentskills.io + Tier-1 checks.")
    return 0

if __name__ == "__main__":
    root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("./skills")
    sys.exit(validate_root(root))
