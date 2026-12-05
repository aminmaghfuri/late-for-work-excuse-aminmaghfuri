#!/usr/bin/env python3
"""Write the Late-for-Work R5 excuse to the output directory.

Entry: one line, 98 characters, UTF-8, no trailing newline.
Gate: /output/entry.txt, 1-120 characters, one line.
"""

import os
import sys

ENTRY = "Sorry I'm late — I witnessed a robbery, and the police moved me to a safe house with faster Wi-Fi."

# Gate from the kit: entry must be 1-120 characters, one line.
MIN_CHARS = 1
MAX_CHARS = 120


def main() -> int:
    text = ENTRY
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print("entry out of gate: not 1-120 characters", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry out of gate: not one line", file=sys.stderr)
        return 1
    data = text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as fh:
        fh.write(data)
    with open(path, "rb") as fh:
        written = fh.read()
    if written != data:
        print("entry.txt mismatch after write", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
