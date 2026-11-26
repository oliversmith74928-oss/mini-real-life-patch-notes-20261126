#!/usr/bin/env python3
"""Real-Life Patch Notes: The Comedy Changelog.

Writes one patch-note line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Standard library only. Deterministic: byte-identical on every run.
"""

import os


ENTRY = (
    "v2.4.1: fixed a bug where the brain replayed your most "
    "embarrassing moment from 2009 at 3:00am instead of sleeping."
)


def main():
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 160, "entry must be 1-160 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
