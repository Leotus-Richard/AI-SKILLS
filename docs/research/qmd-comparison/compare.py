#!/usr/bin/env python3
"""Collect source passages for the QMD comparison. Gold citations stay out of retrieval."""
import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CORPUS = ROOT / "corpus"


def plain_search(query):
    hits = []
    for path in sorted(CORPUS.glob("*.md")):
        lines = path.read_text(encoding="utf-8").splitlines()
        if any(query.casefold() in line.casefold() for line in lines):
            hits.append({"file": path.name, "document": numbered(lines)})
    return hits


def numbered(lines):
    return "\n".join(f"{i}: {line}" for i, line in enumerate(lines, 1))


def measure(case, collect):
    started = time.perf_counter()
    modes, hits = collect(case)
    return {"id": case["id"], "question": case["question"], "modes": modes,
            "elapsed_ms": round(1000 * (time.perf_counter() - started), 2), "hits": hits}


def qmd_arms(cases, exe, directory):
    # Isolate collection settings and the index. Intentionally reuse the installed
    # runner's local model cache so the retrieval comparison can run warm.
    env = {**os.environ, "QMD_CONFIG_DIR": str(directory / "config"),
           "INDEX_PATH": str(directory / "comparison.sqlite")}
    def call(*args):
        return subprocess.run([exe, *args], env=env, cwd=directory, check=True,
                              capture_output=True, text=True, timeout=300).stdout.strip()

    version = call("--version")
    if not re.fullmatch(r"qmd 2\.9\.0(?: \([^)]+\))?", version):
        raise ValueError(f"expected qmd 2.9.0, found {version!r}")
    call("collection", "add", str(CORPUS), "--name", "comparison")
    call("embed")

    def retrieve(command, query):
        rows = json.loads(call(command, query, "-c", "comparison", "-n", "3", "--format", "json"))
        return [{"file": row["file"].rsplit("/", 1)[-1],
                 "document": call("get", row["docid"])} for row in rows]

    def search(case, arm):
        if arm == "upstream" and case["id"] != "exact":
            return ["query"], retrieve("query", case["semantic"])
        hits = retrieve("search", case["lexical"])
        if hits or arm == "upstream":
            return ["search"], hits
        return ["search", "query"], retrieve("query", case["semantic"])

    return {arm: [measure(c, lambda case: search(case, arm)) for c in cases]
            for arm in ("archive_corrected", "upstream")}, version


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--qmd", action="store_true", help="run both QMD arms in a temporary index")
    args = parser.parse_args()
    cases = json.loads((ROOT / "cases.json").read_text())
    report = {"plain": [measure(c, lambda case: (["literal"], plain_search(case["lexical"])))
                        for c in cases]}
    failed = False
    if args.qmd:
        exe = shutil.which("qmd")
        try:
            if exe is None:
                raise FileNotFoundError("qmd executable is unavailable")
            with tempfile.TemporaryDirectory(prefix="qmd-comparison-") as temp:
                arms, version = qmd_arms(cases, exe, Path(temp))
            report.update(arms, qmd_version=version)
        except (OSError, ValueError, subprocess.SubprocessError) as exc:
            report["qmd_error"] = str(exc)
            if isinstance(exc, subprocess.CalledProcessError) and exc.stderr:
                report["qmd_error"] += "\n" + exc.stderr.strip()
            failed = True
    print(json.dumps(report, indent=2))
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())
