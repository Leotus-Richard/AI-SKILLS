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


def identifier(value):
    if not re.fullmatch(r"[a-z0-9][a-z0-9._/-]*", value):
        raise argparse.ArgumentTypeError("use a stable lower-case repository or job identifier")
    return value


def report(evidence, repository, job):
    categories = {s["category"] for s in evidence["signals"] if s["category"] in DIAGNOSES}
    # Two unrelated failure markers do not establish which caused the failed job.
    category = next(iter(categories)) if len(categories) == 1 else "unknown"
    cause, next_step = DIAGNOSES.get(category, (
        "The available evidence does not establish a specific failure class.",
        "Inspect the failed step's sanitized log in the CI system.",
    ))
    return {
        "failureCategory": category,
        "severity": "medium",
        "likelyCause": cause,
        "affectedResources": [],
        "recommendedNextStep": next_step,
        "dedupKey": f"{repository}:{job}:{category}",
        "confidence": 0 if category == "unknown" else (0.5 if evidence["truncated"] else 0.7),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log-path", required=True, type=Path)
    parser.add_argument("--repository", default="unknown", type=identifier)
    parser.add_argument("--job", default="unknown", type=identifier)
    args = parser.parse_args()
    try:
        evidence = extract(args.log_path)
    except (OSError, ValueError):
        print("Log unreadable. Returning a manual inspection report.", file=sys.stderr)
        evidence = {"truncated": False, "signals": []}
    print(json.dumps(report(evidence, args.repository, args.job)))
