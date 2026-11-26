#!/usr/bin/env python3
"""One line of earned pride: one-line entry writer.

Writes the exact entry text to entry.txt in $MAKEFUN_OUTPUT_DIR
(default /output). Deterministic, standard library only, no network.
The entry is 114 characters, one line, no trailing newline.
The bounty allows 1-240 characters; this entry sits inside that range.
"""

import os

PARTS = [
    "After forty years of night shifts, ",
    "she hung up her uniform, ",
    "and the ward applauded the nurse who never missed one.",
]

ENTRY = "".join(PARTS)
assert len(ENTRY) == 114, "entry must be exactly 114 characters"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not ENTRY or "\n" in ENTRY or len(ENTRY) > 240:
        raise SystemExit("entry failed validation")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
