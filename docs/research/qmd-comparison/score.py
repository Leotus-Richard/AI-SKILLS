#!/usr/bin/env python3
"""Score citation choices against retrieved documents and the frozen cases."""
import argparse
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def indexed(rows, expected_ids):
    by_id = {row["id"]: row for row in rows}
    if len(rows) != len(by_id) or set(by_id) != expected_ids:
        raise ValueError("expected exactly one row for every case ID")
    return by_id


def score(cases, retrieval, choices):
    ids = {case["id"] for case in cases}
    hits, answers = indexed(retrieval, ids), indexed(choices, ids)
    results = []
    for case in cases:
        key, expected = case["id"], case["expected"]
        choice = answers[key]["citation"]
        evidence_found = False
        if choice is not None and choice == expected:
            reference = (ROOT / "corpus" / expected["file"]).read_text().splitlines()[expected["line"] - 1]
            line = re.compile(r"^\s*" + str(expected["line"]) + r":\s*" + re.escape(reference) + r"\s*$", re.M)
            evidence_found = any(hit["file"] == expected["file"] and line.search(hit["document"])
                                 for hit in hits[key]["hits"])
        passed = (choice is None and expected is None) or evidence_found
        results.append({"id": key, "passed": passed})
    return {"cases": results, "passed": sum(r["passed"] for r in results), "total": len(cases)}


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("retrieval", type=Path)
    p.add_argument("arm", choices=("plain", "archive_corrected", "upstream"))
    p.add_argument("choices", type=Path)
    args = p.parse_args()
    try:
        cases = json.loads((ROOT / "cases.json").read_text())
        runs = json.loads(args.retrieval.read_text())
        result = score(cases, runs[args.arm], json.loads(args.choices.read_text()))
    except (KeyError, ValueError, OSError, TypeError, IndexError) as exc:
        p.exit(2, f"Incomplete or invalid comparison: {exc}\n")
    print(json.dumps(result, indent=2))
