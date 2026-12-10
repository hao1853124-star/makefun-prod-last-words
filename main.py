#!/usr/bin/env python3
"""make.fun entry: Famous Last Words Before Prod Breaks.

The line lives in entry.txt next to this script. This program loads it,
checks it against the bounty gate (one line, 1-140 characters, real text),
and drops it into the output directory for the grader.
"""

import os
import sys

ENTRY_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_LEN = 140


def read_line():
    with open(ENTRY_PATH, "r", encoding="utf-8") as handle:
        return handle.read()


def check_line(text):
    stripped = text.strip()
    if not stripped:
        raise SystemExit("entry.txt is blank")
    if text != stripped:
        raise SystemExit("entry.txt must not have surrounding whitespace")
    if "\n" in stripped or "\r" in stripped:
        raise SystemExit("entry must be a single line")
    if "http://" in stripped or "https://" in stripped:
        raise SystemExit("entry must not contain a link")
    if len(stripped) > MAX_LEN:
        raise SystemExit(f"entry is {len(stripped)} chars, over the {MAX_LEN} limit")
    if stripped[-1] not in ".!?。！……":
        raise SystemExit("entry must end with terminal punctuation")
    return stripped


def check_mode():
    line = check_line(read_line())
    n_bytes = len(line.encode("utf-8"))
    print(f"OK: {len(line)} chars, {n_bytes} bytes, single line")
    return 0


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--check":
        return check_mode()
    line = check_line(read_line())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(out_path, 0o644)
    with open(out_path, "r", encoding="utf-8") as handle:
        again = handle.read()
    if again != line:
        raise SystemExit("round-trip check failed")
    print(f"Wrote {len(line)} chars to {out_path}")
    print(f"Entry: {line}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
