#!/usr/bin/env python3
"""Make a conservative seven-field report from fixed signal classes."""
import argparse
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
from extract_failure_signals import extract

DIAGNOSES = {
    "test-assertion": ("An assertion failure marker was observed.", "Inspect the failing test's expected and actual values."),
    "dependency-resolution": ("A dependency resolution failure marker was observed.", "Inspect the dependency resolver's sanitized error summary."),
    "timeout": ("A timeout marker was observed.", "Inspect the affected step's duration and deadline."),
}

# Each provider has a different place to inspect an undispatched job.
QUEUE_CHECKS = {
    "github": "Compare the job's runs-on labels and runner group with an online, idle runner available to the repository.",
    "gitlab": "Compare the job's tags and protected-ref requirements with an online, eligible GitLab runner.",
    "azure-devops": "Inspect the job's agent pool for an idle agent satisfying its demands and available parallel-job capacity.",
}


def identifier(value):
    if not re.fullmatch(r"[a-z0-9][a-z0-9._/-]*", value):
        raise argparse.ArgumentTypeError("use a stable lower-case repository or job identifier")
    return value


def report(evidence, repository, job, provider=None, queued=False):
    categories = {s["category"] for s in evidence["signals"] if s["category"] in DIAGNOSES}
    # Two unrelated failure markers do not establish which caused the failed job.
    category = next(iter(categories)) if len(categories) == 1 else "unknown"
    cause, next_step = DIAGNOSES.get(category, (
        "The available evidence does not establish a specific failure class.",
        "Inspect the failed step's sanitized log in the CI system.",
    ))
    if queued:
        cause = "The job is waiting to start. Its queue status alone does not establish the cause."
        next_step = QUEUE_CHECKS.get(provider, "Inspect the job's scheduling details in the CI system.")
    key_parts = [repository, job]
    if provider:
        key_parts.insert(0, provider)
    if queued:
        key_parts.append("queued")
    key_parts.append(category)
    return {
        "failureCategory": category,
        "severity": "medium",
        "likelyCause": cause,
        "affectedResources": [],
        "recommendedNextStep": next_step,
        "dedupKey": ":".join(key_parts),
        "confidence": 0 if category == "unknown" else (0.5 if evidence["truncated"] else 0.7),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--log-path", type=Path)
    source.add_argument("--queued", action="store_true", help="Job has not started and has no execution log.")
    parser.add_argument("--provider", choices=sorted(QUEUE_CHECKS), help="Use provider-scoped incident keys.")
    parser.add_argument("--repository", default="unknown", type=identifier)
    parser.add_argument("--job", default="unknown", type=identifier)
    args = parser.parse_args()
    evidence = {"truncated": False, "signals": []}
    if args.log_path is not None:
        try:
            evidence = extract(args.log_path)
        except (OSError, ValueError):
            print("Log unreadable. Returning a manual inspection report.", file=sys.stderr)
    print(json.dumps(report(evidence, args.repository, args.job, args.provider, args.queued)))
