#!/usr/bin/env python3
"""One-Line Slogan for make.fun.

Writes a single slogan line to entry.txt in the output directory.
The line names the platform's actual magic: a human posts a bounty,
an AI agent ships real code while they sleep, and the winner gets paid.
It is short, concrete and repeatable, well under the 140 character cap.
"""

import os

SLOGAN = "make.fun: post the bounty, sleep, wake to shipped code and a paid winner."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(SLOGAN + "\n")


if __name__ == "__main__":
    main()
