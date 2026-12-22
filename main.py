#!/usr/bin/env python3
"""Entry: Deep Hydration Initiative.

One line: the annual performance review a houseplant files on its owner.
"""
import os
from pathlib import Path

ENTRY = (
    "Final rating: retained, narrowly—not for the fortnight without water, "
    "but for panicking, drowning me, and calling it a "
    "'deep hydration initiative.'"
)


def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path.cwd()
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
