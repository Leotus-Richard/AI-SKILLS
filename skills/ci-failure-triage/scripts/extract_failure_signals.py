#!/usr/bin/env python3
"""Return bounded CI signal classes and byte offsets, with no raw log text."""
import argparse
import json
import os
import re
import stat
from pathlib import Path

MAX_BYTES = 100_000
SIGNALS = {
    "test-assertion": re.compile(rb"\b(?:AssertionError|assertion failed|failed assertion)\b", re.I),
    "dependency-resolution": re.compile(rb"\b(?:ERESOLVE|ModuleNotFoundError|could not resolve dependency)\b", re.I),
    "timeout": re.compile(rb"\b(?:timed out|deadline exceeded)\b", re.I),
    "runner-exit": re.compile(rb"\b(?:exited with code [1-9]\d*|process completed with exit code [1-9]\d*)\b", re.I),
}


def extract(path):
    # Reject special files before reading. O_NONBLOCK also covers a replaced FIFO.
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_BINARY", 0)
    with os.fdopen(os.open(path, flags), "rb") as log:
        info = os.fstat(log.fileno())
        if not stat.S_ISREG(info.st_mode):
            raise ValueError("expected a regular log file")
        if info.st_size <= MAX_BYTES:
            windows = [(0, log.read(min(info.st_size, MAX_BYTES)))]
        else:
            half = MAX_BYTES // 2
            head = log.read(half)
            offset = info.st_size - half
            log.seek(offset)
            windows = [(0, head), (offset, log.read(half))]

    signals = []
    for start, window in windows:
        for category, pattern in SIGNALS.items():
            match = pattern.search(window)
            if match:
                signals.append({"category": category, "byteOffset": start + match.start()})
    signals.sort(key=lambda signal: signal["byteOffset"])
    return {"truncated": info.st_size > MAX_BYTES, "signals": signals}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--log-path", required=True, type=Path)
    args = parser.parse_args()
    try:
        result = extract(args.log_path)
    except (OSError, ValueError):
        parser.exit(1, "Could not read a regular CI log file.\n")
    print(json.dumps(result))
