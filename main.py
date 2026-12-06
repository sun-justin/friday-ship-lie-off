#!/usr/bin/env python3
"""The Friday Ship Lie-Off — one-liner entry.

Writes the most convincing lie a developer tells themselves right
before shipping on a Friday, to $MAKEFUN_OUTPUT_DIR/entry.txt.
Python standard library only.
"""

import os

LINE = (
    "It's 4:58 on a Friday, tests are green, and if it breaks "
    "this weekend, that's Monday me's problem — and I barely "
    "know that guy."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
