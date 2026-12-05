#!/usr/bin/env python3
"""Deterministic git commit guard and convention detector (stdlib-only Python 3).

Modes:
  --init          Inspect repo conventions (CONTRIBUTING.md -> commitlint -> git log -n 100),
                  default branch, and git author identity.
  --check-staged  Verify staged index against branch, author, .env/key, build-output,
                  large-binary, inline-secret, and stray-debug rules.
  --msg TEXT      Optional commit message check (forbids AI Co-authored-by trailers,
                  validates subject length and trailing period).

Reads the repository through git and never changes it: no file, index, config or ref is written,
and nothing is sent over the network.
"""

from __future__ import annotations

import argparse
import collections
import json
import os
import pathlib
import re
import subprocess
import sys
from dataclasses import asdict, dataclass
from typing import Iterable


# An identity is an agent's when its email is a vendor's agent address, when it carries GitHub's
# [bot] mark, or when its whole name is a product name. A word inside a longer name is not enough:
# people are called Claude, Devin and Ai.
AGENT_EMAIL_RE = re.compile(
    r"^(noreply@(anthropic|openai|google|github)\.com|cursoragent@cursor\.com|[^@\s]+@aider\.chat)$", re.I
)
BOT_MARK_RE = re.compile(r"\[bot\]", re.I)
AGENT_NAME_RE = re.compile(
    r"^(claude (code|opus|sonnet|haiku|fable|mythos|\d)\b.*|github copilot|copilot|chatgpt|openai( codex)?|codex"
    r"|cursor( agent)?|windsurf|gemini (cli|\d).*|devin ai|aider \(.*|ai assistant|ai agent)$",
    re.I,
)
# Product names that are also people's names. Alone they earn a warning, not a refusal.
AMBIGUOUS_AGENT_NAMES = {"claude", "devin", "gemini", "aider", "ai", "bot"}

TRAILER_RE = re.compile(r"^\s*Co-authored-by:\s*(?P<name>[^<]*?)\s*(<(?P<email>[^>]*)>)?\s*$", re.I)
AI_FOOTER_RE = re.compile(r"^\W*(Generated (by|with)|Created by)\W+(Claude|Gemini|Codex|ChatGPT|Copilot|AI)\b", re.I)


def agent_identity(name: str, email: str) -> str | None:
    """'agent' for an AI agent's or a bot's identity, 'maybe' when only a bare name suggests one."""
    name = " ".join(name.split())
    email = email.strip()
    if AGENT_EMAIL_RE.match(email) or BOT_MARK_RE.search(name) or BOT_MARK_RE.search(email):
        return "agent"
    if AGENT_NAME_RE.match(name):
        return "agent"
    if name.lower() in AMBIGUOUS_AGENT_NAMES:
        return "maybe"
    return None

SAFE_ENV_NAMES = {
    ".env.example",
    ".env.sample",
    ".env.template",
    ".env.schema",
    ".env.dist",
}

SENSITIVE_FILE_PATTERNS = [
    re.compile(r"(^|/)\.env(\.[^/]+)?$", re.I),
    re.compile(r"\.(pem|key|p12|pfx|jks|keystore)$", re.I),
    re.compile(r"(^|/)(id_rsa|id_dsa|id_ecdsa|id_ed25519)(\.pub)?$"),
    re.compile(r"(^|/)(credentials\.json|service-account.*\.json|\.netrc)$", re.I),
    re.compile(r"(^|/)secrets?\.(ya?ml|json|toml)$", re.I),
]

# Package-manager settings files are committed in many projects (a registry, save-exact). They are
# blocked only when the staged copy holds a credential that is not an environment reference.
PACKAGE_CONFIG_RE = re.compile(r"(^|/)(\.npmrc|\.pypirc)$", re.I)
PACKAGE_CREDENTIAL_RE = re.compile(r"(?i)^\s*(\S*:)?(_authToken|_auth|_password|password)\s*[=:]\s*(?![$][{])\S")

BUILD_OUTPUT_SEGMENTS = {
    "node_modules",
    "dist",
    "build",
    "out",
    ".next",
    ".nuxt",
    ".astro",
    "target",
    "coverage",
    "__pycache__",
    ".venv",
    "venv",
    ".pytest_cache",
    ".mypy_cache",
}

BUILD_OUTPUT_EXTENSIONS = (".pyc", ".pyo", ".class", ".o", ".obj", ".exe", ".dll")

SECRET_LINE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("PEM private key header", re.compile(r"-----BEGIN [A-Z0-9 ]*PRIVATE KEY-----")),
    ("AWS Access Key ID", re.compile(r"\b(AKIA|ASIA)[0-9A-Z]{16}\b")),
    ("GitHub token", re.compile(r"\b(ghp_[A-Za-z0-9]{20,}|gho_[A-Za-z0-9]{20,}|ghs_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("Anthropic API key", re.compile(r"\bsk-ant-[A-Za-z0-9_-]{20,}\b")),
    ("OpenAI API key", re.compile(r"\bsk-(proj-)?[A-Za-z0-9_-]{24,}\b")),
    ("Slack token", re.compile(r"\bxox[baprs]-[0-9A-Za-z-]{10,}\b")),
    ("Stripe live secret key", re.compile(r"\bsk_live_[0-9A-Za-z]{16,}\b")),
    (
        "Hardcoded credential assignment",
        re.compile(
            r"""(?i)\b(api_?key|secret_?key|access_?token|auth_?token|private_?key|db_?password|password)\b\s*[:=]\s*['"][A-Za-z0-9/+_=-]{12,}['"]"""
        ),
    ),
]

SECRET_PLACEHOLDER_HINTS = re.compile(
    r"(?i)(example|sample|dummy|placeholder|changeme|change_me|your_|redacted|xxxx|test_key|fake_|mock_)"
)

DEBUG_LINE_PATTERNS: list[tuple[str, re.Pattern[str]]] = [
    ("console.log/debug", re.compile(r"\bconsole\.(log|debug|trace)\s*\(")),
    # A statement, not the word in a sentence: at the start of a line or after ; { } or ).
    ("JS debugger statement", re.compile(r"(^|[;{})])\s*debugger\s*(;|$|//|/\*)")),
    # A bare call with no arguments, so a CSS or theme helper named breakpoint(...) is left alone.
    ("Python breakpoint/pdb", re.compile(r"((?<![.\w@])breakpoint\s*\(\s*\)|\bpdb\.set_trace\s*\(|\bipdb\.set_trace\s*\()")),
    ("Ruby debugger", re.compile(r"((^|[;{(\s])binding\.pry\b|^\s*byebug\b)")),
    ("Temporary debug print", re.compile(r"""\b(print|fmt\.Println|System\.out\.println)\s*\(\s*['"]\s*(DEBUG|TEMP|XXX)""", re.I)),
    ("Temporary TODO/FIXME marker", re.compile(r"\b(TODO|FIXME)\s*\(\s*(remove|temp|delete|debug)\s*\)", re.I)),
]

CONVENTIONAL_RE = re.compile(
    r"^(?P<type>feat|fix|refactor|style|perf|test|docs|build|ci|chore|deps|revert)(\((?P<scope>[^)]+)\))?(?P<breaking>!)?: (?P<subject>.+)$"
)

COMMITLINT_FILES = [
    "commitlint.config.js",
    "commitlint.config.cjs",
    "commitlint.config.mjs",
    "commitlint.config.ts",
    ".commitlintrc",
    ".commitlintrc.json",
    ".commitlintrc.yaml",
    ".commitlintrc.yml",
    ".commitlintrc.js",
    ".commitlintrc.cjs",
    ".commitlintrc.ts",
]


@dataclass
class Finding:
    severity: str  # PASS, WARN, FAIL
    rule: str
    message: str
    path: str | None = None
    line: int | None = None


def run_git(args: list[str], cwd: pathlib.Path, binary: bool = False) -> subprocess.CompletedProcess:
    # A staged file or a file name need not be UTF-8. surrogateescape keeps every byte, so a name
    # read here can be handed back to git unchanged.
    decode = {} if binary else {"encoding": "utf-8", "errors": "surrogateescape"}
    return subprocess.run(["git", *args], cwd=str(cwd), capture_output=True, **decode)


def staged_paths(root: pathlib.Path, *extra: str) -> list[str]:
    """Staged file names, exactly as git stores them. -z stops git quoting non-ASCII names."""
    res = run_git(["diff", "--cached", "--name-only", "-z", *extra], root)
    return [path for path in res.stdout.split("\0") if path]


def unquote_git_path(text: str) -> str:
    """Undo git's C-style quoting of a file name in a diff header."""
    if not (len(text) >= 2 and text.startswith('"') and text.endswith('"')):
        return text
    simple = {"a": 7, "b": 8, "f": 12, "n": 10, "r": 13, "t": 9, "v": 11, '"': 34, "\\": 92}
    raw = text[1:-1].encode("utf-8", "surrogateescape")
    out = bytearray()
    index = 0
    while index < len(raw):
        char = chr(raw[index])
        if char != "\\" or index + 1 >= len(raw):
            out.append(raw[index])
            index += 1
            continue
        following = chr(raw[index + 1])
        if following in simple:
            out.append(simple[following])
            index += 2
        elif raw[index + 1:index + 4].isdigit() and len(raw[index + 1:index + 4]) == 3:
            out.append(int(raw[index + 1:index + 4], 8) & 0xFF)
            index += 4
        else:
            out.append(raw[index])
            index += 1
    return out.decode("utf-8", "surrogateescape")


def get_repo_root(start: pathlib.Path) -> pathlib.Path:
    res = run_git(["rev-parse", "--show-toplevel"], start)
    if res.returncode != 0:
        raise RuntimeError(f"Not inside a git repository: {res.stderr.strip()}")
    return pathlib.Path(res.stdout.strip())


def detect_branches(root: pathlib.Path) -> tuple[str, str]:
    cur_res = run_git(["symbolic-ref", "--short", "HEAD"], root)
    current = cur_res.stdout.strip() if cur_res.returncode == 0 else "(detached)"

    default = ""
    sym = run_git(["symbolic-ref", "--short", "refs/remotes/origin/HEAD"], root)
    if sym.returncode == 0 and sym.stdout.strip():
        default = sym.stdout.strip().split("/", 1)[-1]

    def has_branch(name: str) -> bool:
        return run_git(["show-ref", "--verify", "--quiet", f"refs/heads/{name}"], root).returncode == 0

    # init.defaultBranch is what a new repository would get. It says something about this one
    # only when a branch of that name exists here.
    if not default:
        cfg = run_git(["config", "--get", "init.defaultBranch"], root)
        if cfg.returncode == 0 and cfg.stdout.strip() and has_branch(cfg.stdout.strip()):
            default = cfg.stdout.strip()

    if not default:
        for candidate in ("main", "master"):
            if has_branch(candidate):
                default = candidate
                break

    if not default:
        default = "main"

    return current, default


def check_author(root: pathlib.Path) -> list[Finding]:
    findings: list[Finding] = []
    name = os.environ.get("GIT_AUTHOR_NAME") or run_git(["config", "--get", "user.name"], root).stdout.strip()
    email = os.environ.get("GIT_AUTHOR_EMAIL") or run_git(["config", "--get", "user.email"], root).stdout.strip()

    if not name or not email:
        findings.append(
            Finding(
                "FAIL",
                "author-identity",
                f"Git user.name ({name!r}) or user.email ({email!r}) is unset. Ask the user to configure their git identity.",
            )
        )
        return findings

    identity = f"{name} <{email}>"
    kind = agent_identity(name, email)
    if kind == "agent":
        findings.append(
            Finding(
                "FAIL",
                "author-not-agent",
                f"Configured git author looks like an AI agent or bot: {identity}. Author must be the human user.",
            )
        )
        return findings
    if kind == "maybe":
        findings.append(
            Finding(
                "WARN",
                "author-name",
                f"Git author name is also the name of an AI product: {identity}. Confirm it is the human user.",
            )
        )
        return findings

    findings.append(Finding("PASS", "author-identity", f"Human git author configured: {identity}"))
    return findings


def find_contributing(root: pathlib.Path) -> tuple[str | None, list[str]]:
    candidates = [root, root / ".github", root / "docs"]
    for directory in candidates:
        if not directory.is_dir():
            continue
        for entry in sorted(directory.iterdir()):
            if entry.is_file() and entry.name.lower() in ("contributing.md", "contributing.rst", "contributing.txt"):
                rel = str(entry.relative_to(root))
                lines = entry.read_text(errors="replace").splitlines()
                excerpts: list[str] = []
                capture = 0
                for idx, line in enumerate(lines, 1):
                    if re.search(r"commit|conventional|branch|sign-?off|trailer|pr title", line, re.I):
                        capture = 4
                    if capture > 0:
                        excerpts.append(f"L{idx}: {line[:140]}")
                        capture -= 1
                        if len(excerpts) >= 18:
                            break
                return rel, excerpts
    return None, []


def find_commitlint(root: pathlib.Path) -> tuple[str | None, str]:
    for fname in COMMITLINT_FILES:
        fpath = root / fname
        if fpath.is_file():
            snippet = fpath.read_text(errors="replace")[:1200].strip()
            return fname, snippet
    pkg = root / "package.json"
    if pkg.is_file():
        try:
            data = json.loads(pkg.read_text(errors="replace"))
            if "commitlint" in data:
                return "package.json#commitlint", json.dumps(data["commitlint"], indent=2)[:1200]
        except json.JSONDecodeError:
            pass
    return None, ""


def analyze_git_log(root: pathlib.Path) -> dict:
    res = run_git(["log", "-n", "100", "--oneline", "--no-merges"], root)
    if res.returncode != 0 or not res.stdout.strip():
        return {"commit_count": 0, "style": "none (greenfield — use Conventional Commits fallback)"}

    subjects = []
    for line in res.stdout.splitlines():
        parts = line.split(" ", 1)
        if len(parts) == 2:
            subjects.append(parts[1].strip())

    conv_count = 0
    types: collections.Counter[str] = collections.Counter()
    scopes: collections.Counter[str] = collections.Counter()
    ticket_count = 0
    lowercase_subjects = 0

    for subj in subjects:
        m = CONVENTIONAL_RE.match(subj)
        if m:
            conv_count += 1
            types[m.group("type")] += 1
            if m.group("scope"):
                scopes[m.group("scope")] += 1
            if m.group("subject") and m.group("subject")[0].islower():
                lowercase_subjects += 1
        elif re.match(r"^(\[?[A-Z]{2,10}-\d+\]?|\[?#\d+\]?)", subj):
            ticket_count += 1

    total = len(subjects)
    conv_ratio = conv_count / total if total else 0.0
    if conv_ratio >= 0.6:
        inferred = f"Conventional Commits ({conv_count}/{total} commits = {conv_ratio:.0%})"
    elif ticket_count / total >= 0.4:
        inferred = f"Ticket-prefixed ({ticket_count}/{total} commits)"
    else:
        inferred = f"Freeform / mixed ({conv_count}/{total} conventional)"

    return {
        "commit_count": total,
        "style": inferred,
        "top_types": types.most_common(6),
        "top_scopes": scopes.most_common(8),
        "lowercase_conventional_subjects": f"{lowercase_subjects}/{conv_count}" if conv_count else "n/a",
        "sample_recent": subjects[:5],
    }


def run_init(root: pathlib.Path, as_json: bool) -> int:
    current_branch, default_branch = detect_branches(root)
    author_findings = check_author(root)
    contributing_path, contributing_excerpts = find_contributing(root)
    commitlint_path, commitlint_snippet = find_commitlint(root)
    log_summary = analyze_git_log(root)

    if contributing_path and contributing_excerpts:
        primary_source = f"1. {contributing_path} (explicit repo docs)"
    elif commitlint_path:
        primary_source = f"2. {commitlint_path} (commitlint config)"
    elif log_summary["commit_count"] > 0:
        primary_source = f"3. git log -n 100 --oneline ({log_summary['style']})"
    else:
        primary_source = "Fallback: Conventional Commits (no CONTRIBUTING.md, commitlint, or history)"

    on_default = current_branch == default_branch or current_branch in ("main", "master")
    payload = {
        "repo_root": str(root),
        "current_branch": current_branch,
        "default_branch": default_branch,
        "on_default_branch": on_default,
        "author_checks": [asdict(f) for f in author_findings],
        "convention_precedence": {
            "selected_source": primary_source,
            "1_contributing_md": {
                "path": contributing_path,
                "commit_excerpts": contributing_excerpts,
            },
            "2_commitlint": {
                "path": commitlint_path,
                "config_preview": commitlint_snippet,
            },
            "3_git_log_100": log_summary,
        },
    }

    if as_json:
        print(json.dumps(payload, indent=2))
    else:
        print("# Git Commit Discipline — Repo Init Report\n")
        print(f"- **Repo:** `{root}`")
        print(f"- **Branch:** `{current_branch}` (default: `{default_branch}`) {'— **BLOCKED: switch off default branch before committing**' if on_default else '— OK'}")
        for f in author_findings:
            print(f"- **Author [{f.severity}]:** {f.message}")
        print(f"\n## Convention Detection (Precedence: CONTRIBUTING.md -> commitlint -> git log -n 100)\n")
        print(f"- **Primary Source:** {primary_source}")
        print(f"- **1. CONTRIBUTING.md:** {contributing_path or 'Not found'}")
        for ex in contributing_excerpts[:8]:
            print(f"  - `{ex}`")
        print(f"- **2. commitlint:** {commitlint_path or 'Not found'}")
        if commitlint_snippet:
            first_lines = " | ".join(l.strip() for l in commitlint_snippet.splitlines()[:4] if l.strip())
            print(f"  - `{first_lines[:180]}`")
        print(f"- **3. git log -n 100 --oneline:** {log_summary['style']} ({log_summary['commit_count']} non-merge commits)")
        if log_summary.get("top_types"):
            print(f"  - Top types: {', '.join(f'{k}({v})' for k, v in log_summary['top_types'])}")
        if log_summary.get("top_scopes"):
            print(f"  - Top scopes: {', '.join(f'{k}({v})' for k, v in log_summary['top_scopes'])}")
        if log_summary.get("sample_recent"):
            print("  - Recent subjects:")
            for s in log_summary["sample_recent"]:
                print(f"    - `{s}`")

    has_fail = any(f.severity == "FAIL" for f in author_findings)
    return 1 if has_fail else 0


def is_sensitive_path(rel_path: str) -> bool:
    name = pathlib.PurePosixPath(rel_path).name.lower()
    if name in SAFE_ENV_NAMES:
        return False
    return any(p.search(rel_path) for p in SENSITIVE_FILE_PATTERNS)


def package_config_credential(root: pathlib.Path, rel_path: str) -> bool:
    """True when a staged .npmrc or .pypirc holds a literal credential."""
    if not PACKAGE_CONFIG_RE.search(rel_path):
        return False
    res = run_git(["show", f":{rel_path}"], root)
    if res.returncode != 0:
        return True  # unreadable: refuse instead of guessing
    return any(PACKAGE_CREDENTIAL_RE.search(line) for line in res.stdout.splitlines())


def is_build_output_path(rel_path: str) -> bool:
    parts = pathlib.PurePosixPath(rel_path).parts
    if any(seg in BUILD_OUTPUT_SEGMENTS for seg in parts[:-1]):
        return True
    if parts and parts[-1] in BUILD_OUTPUT_SEGMENTS:
        return True
    return rel_path.lower().endswith(BUILD_OUTPUT_EXTENSIONS)


def inspect_staged_blob(root: pathlib.Path, rel_path: str, max_binary_bytes: int) -> Finding | None:
    size_res = run_git(["cat-file", "-s", f":{rel_path}"], root)
    if size_res.returncode != 0:
        return None
    try:
        size = int(size_res.stdout.strip())
    except ValueError:
        return None
    if size <= max_binary_bytes:
        return None

    head_res = run_git(["show", f":{rel_path}"], root, binary=True)
    if head_res.returncode != 0:
        return None
    sample = head_res.stdout[:8192]
    if sample.startswith(b"version https://git-lfs.github.com/spec/v1"):
        return None
    if b"\x00" in sample:
        mb = size / (1024 * 1024)
        return Finding(
            "FAIL",
            "large-binary",
            f"Staged binary exceeds {max_binary_bytes // 1024} KB limit ({mb:.2f} MB).",
            path=rel_path,
        )
    return None


def iter_staged_added_lines(root: pathlib.Path, paths: Iterable[str]) -> Iterable[tuple[str, int, str]]:
    res = run_git(
        [
            "-c",
            "core.quotePath=false",
            "diff",
            "--cached",
            "-U0",
            "--no-color",
            "--no-ext-diff",
            "--src-prefix=a/",
            "--dst-prefix=b/",
            "--",
            *list(paths),
        ],
        root,
    )
    if res.returncode != 0:
        return
    cur_file: str | None = None
    cur_line = 0
    for raw in res.stdout.splitlines():
        if raw.startswith("diff --git "):
            cur_file = None
            continue
        if raw.startswith("+++ ") and cur_file is None:
            # git adds a tab after a name that contains a space, and quotes a name with a
            # quote, a backslash or a control character in it.
            name = unquote_git_path(raw[4:].rstrip("\t"))
            cur_file = name[2:] if name.startswith("b/") else None
            continue
        if raw.startswith("@@ "):
            m = re.search(r"\+(\d+)", raw)
            cur_line = int(m.group(1)) if m else 0
            continue
        if raw.startswith("+") and not raw.startswith("+++") and cur_file is not None:
            yield cur_file, cur_line, raw[1:]
            cur_line += 1


def check_commit_message(msg: str) -> list[Finding]:
    findings: list[Finding] = []
    lines = msg.splitlines()
    if not lines or not lines[0].strip():
        return [Finding("FAIL", "empty-message", "Commit message subject line is empty.")]

    subject = lines[0].strip()
    if len(subject) > 72:
        findings.append(
            Finding("WARN", "subject-length", f"Subject line is {len(subject)} chars (keep <= 72).")
        )
    if subject.endswith("."):
        findings.append(
            Finding("WARN", "subject-trailing-period", "Subject line should not end with a trailing period.")
        )

    for idx, line in enumerate(lines, 1):
        trailer = TRAILER_RE.match(line)
        kind = agent_identity(trailer.group("name") or "", trailer.group("email") or "") if trailer else None
        if kind == "agent" or (not trailer and AI_FOOTER_RE.search(line)):
            findings.append(
                Finding(
                    "FAIL",
                    "no-ai-trailer",
                    f"Forbidden AI attribution / Co-authored-by trailer detected: {line.strip()!r}",
                    line=idx,
                )
            )
        elif kind == "maybe":
            findings.append(
                Finding(
                    "WARN",
                    "co-author-name",
                    f"Co-author name is also the name of an AI product. Keep it only for a person the user asked to credit: {line.strip()!r}",
                    line=idx,
                )
            )
    if not any(f.severity == "FAIL" for f in findings):
        findings.append(Finding("PASS", "commit-message", f"Message passes authorship and format hygiene: {subject!r}"))
    return findings


def run_check_staged(
    root: pathlib.Path,
    max_binary_kb: int,
    allow_default_branch: bool,
    allow_debug: bool,
    allow_large: bool,
    msg: str | None,
    as_json: bool,
    allow_build_output: Iterable[str] = (),
) -> int:
    findings: list[Finding] = []
    # Paths the user named as build output this repository commits on purpose, relative to its root.
    allowed_outputs = {pathlib.PurePosixPath(path.replace("\\", "/")).as_posix() for path in allow_build_output}

    # 1. Branch guardrail
    current_branch, default_branch = detect_branches(root)
    if not allow_default_branch and (current_branch == default_branch or current_branch in ("main", "master")):
        findings.append(
            Finding(
                "FAIL",
                "default-branch-guard",
                f"Refusing commit directly on default branch '{current_branch}'. Create a feature/fix branch first (`git switch -c feat/<slug>`).",
            )
        )
    else:
        findings.append(Finding("PASS", "branch-guard", f"On non-default branch '{current_branch}' (default: '{default_branch}')."))

    # 2. Author guardrail
    findings.extend(check_author(root))

    # 3. Staged files
    all_staged = staged_paths(root)
    added_or_mod = staged_paths(root, "--diff-filter=ACMR")

    if not all_staged:
        findings.append(
            Finding("FAIL", "no-staged-files", "No staged changes found. Stage explicit file paths with `git add <file1> <file2>`.")
        )
    else:
        findings.append(Finding("PASS", "staged-files", f"{len(all_staged)} explicitly staged file(s)."))

    # 4-6. Per-file path and binary checks
    scannable_paths: list[str] = []
    for rel_path in added_or_mod:
        if is_sensitive_path(rel_path):
            findings.append(
                Finding("FAIL", "sensitive-file", "Blocked sensitive/credential/env file from being committed.", path=rel_path)
            )
            continue
        if package_config_credential(root, rel_path):
            findings.append(
                Finding(
                    "FAIL",
                    "sensitive-file",
                    "Blocked package-manager settings file that holds a credential. Use an environment reference in place of the value.",
                    path=rel_path,
                )
            )
            continue
        if is_build_output_path(rel_path) and pathlib.PurePosixPath(rel_path).as_posix() in allowed_outputs:
            findings.append(
                Finding("WARN", "build-output-allowed", "Build output committed on the user's instruction.", path=rel_path)
            )
        elif is_build_output_path(rel_path):
            findings.append(
                Finding("FAIL", "build-output", "Blocked build output / cache / dependency directory artifact.", path=rel_path)
            )
            continue
        if not allow_large:
            bin_finding = inspect_staged_blob(root, rel_path, max_binary_kb * 1024)
            if bin_finding:
                findings.append(bin_finding)
                continue
        scannable_paths.append(rel_path)

    # 7-8. Added-line secret & debug code scan
    if scannable_paths:
        for fpath, lineno, content in iter_staged_added_lines(root, scannable_paths):
            if not SECRET_PLACEHOLDER_HINTS.search(content):
                for label, pat in SECRET_LINE_PATTERNS:
                    if pat.search(content):
                        findings.append(
                            Finding("FAIL", "inline-secret", f"Potential {label} detected in staged diff.", path=fpath, line=lineno)
                        )
                        break

            if not allow_debug:
                # Documentation in Markdown shows debug statements as examples; skip it.
                if fpath.lower().endswith(".md"):
                    continue
                for label, pat in DEBUG_LINE_PATTERNS:
                    if pat.search(content):
                        findings.append(
                            Finding("FAIL", "stray-debug", f"Stray debug code ({label}) detected in staged diff.", path=fpath, line=lineno)
                        )
                        break

    # 9. Optional message check
    if msg is not None:
        findings.extend(check_commit_message(msg))

    fails = [f for f in findings if f.severity == "FAIL"]
    warns = [f for f in findings if f.severity == "WARN"]
    passes = [f for f in findings if f.severity == "PASS"]

    if as_json:
        print(
            json.dumps(
                {
                    "ok": len(fails) == 0,
                    "summary": {"pass": len(passes), "warn": len(warns), "fail": len(fails)},
                    "staged_files": all_staged,
                    "findings": [asdict(f) for f in findings],
                },
                indent=2,
            )
        )
    else:
        status = "PASS" if not fails else "BLOCKED"
        print(f"# Pre-Commit Guard: {status} ({len(passes)} PASS · {len(warns)} WARN · {len(fails)} FAIL)\n")
        for f in findings:
            loc = ""
            if f.path and f.line:
                loc = f" `{f.path}:{f.line}`"
            elif f.path:
                loc = f" `{f.path}`"
            print(f"- **[{f.severity}]** `{f.rule}`{loc}: {f.message}")

    return 0 if not fails else 1


def main() -> int:
    parser = argparse.ArgumentParser(description="Git commit discipline initializer and pre-commit hygiene guard.")
    parser.add_argument("--repo", default=".", help="Path inside the target git repository (default: current directory)")
    parser.add_argument("--init", action="store_true", help="Detect repo conventions (CONTRIBUTING.md -> commitlint -> git log -n 100), branch, and author")
    parser.add_argument("--check-staged", action="store_true", help="Audit staged changes against branch, author, secret, binary, build-output, and debug rules")
    parser.add_argument("--msg", default=None, help="Optional commit message string to validate for format and forbidden AI trailers")
    parser.add_argument("--max-binary-kb", type=int, default=1024, help="Max staged binary size in KB (default: 1024)")
    parser.add_argument("--allow-default-branch", action="store_true", help="Explicit human override allowing commit on default branch")
    parser.add_argument("--allow-debug", action="store_true", help="Explicit override allowing debug statements in staged diff")
    parser.add_argument("--allow-large", action="store_true", help="Explicit override allowing large binary files")
    parser.add_argument(
        "--allow-build-output",
        nargs="+",
        default=[],
        metavar="PATH",
        help="Staged paths, relative to the repository root, of build output this repository commits on purpose",
    )
    parser.add_argument("--json", action="store_true", help="Output structured JSON")
    args = parser.parse_args()

    if not args.init and not args.check_staged and args.msg is None:
        parser.print_help()
        return 2

    try:
        root = get_repo_root(pathlib.Path(args.repo).resolve())
    except RuntimeError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2

    rc = 0
    if args.init:
        rc = max(rc, run_init(root, args.json))
    if args.check_staged:
        rc = max(rc, run_check_staged(
            root=root,
            max_binary_kb=args.max_binary_kb,
            allow_default_branch=args.allow_default_branch,
            allow_debug=args.allow_debug,
            allow_large=args.allow_large,
            msg=args.msg,
            as_json=args.json,
            allow_build_output=args.allow_build_output,
        ))
    elif args.msg is not None:
        msg_findings = check_commit_message(args.msg)
        fails = [f for f in msg_findings if f.severity == "FAIL"]
        if args.json:
            print(json.dumps({"ok": not fails, "findings": [asdict(f) for f in msg_findings]}, indent=2))
        else:
            for f in msg_findings:
                print(f"- **[{f.severity}]** `{f.rule}`: {f.message}")
        rc = max(rc, 1 if fails else 0)

    return rc


if __name__ == "__main__":
    raise SystemExit(main())
