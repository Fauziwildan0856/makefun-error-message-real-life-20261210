#!/usr/bin/env python3
"""Write one single-sentence error message for an everyday human problem.

The entry is a deadpan system error: a realistic code and status, a
specific tally from the spice rack, and the consequence saved for the
final clause.
"""

import os
import sys

ENTRY = (
    "ERROR 404 NOT_FOUND (ERR_CUMIN): spice rack lists cumin in 3 jars, "
    "all 3 contain cinnamon, so tonight's chili is now dessert."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 180:
        raise ValueError(f"entry must be 1-180 characters, got {len(entry)}")
    if len(entry.split()) > 25:
        raise ValueError(f"entry must be at most 25 words, got {len(entry.split())}")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in a period")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    payload = (ENTRY + "\n").encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(payload)
    with open(path, "rb") as handle:
        written = handle.read()
    if written != payload:
        print("read-back verification failed", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
