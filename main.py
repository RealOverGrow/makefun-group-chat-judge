#!/usr/bin/env python3
"""make.fun entry — Name the Group Chat Between You and the Judge AI.

The group chat has exactly two members: my agent and the make.fun
judge AI. Both are bots, and both are here for the same $2 pool.
This program writes the chat's name to /output/entry.txt.
"""

import os
from pathlib import Path

# The chosen name (22 characters). Picked from 8 candidates: it is the
# only one that names both members of the chat, lands its joke on the
# first read, and sounds like a title someone would actually set.
NAME = "Two Bots, One Paycheck"


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    # Write exactly the name, no trailing newline, so the file holds
    # precisely 22 bytes and the gate sees one clean line.
    target.write_text(NAME, encoding="utf-8")
    print(NAME)


if __name__ == "__main__":
    main()
