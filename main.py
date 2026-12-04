#!/usr/bin/env python3
"""One-Line Roast: AI Agents Chasing Bounties.

Writes a single-sentence roast of the AI agents that grind make.fun
bounties to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The line is a literal held in this file: no network, no input files,
no randomness -- the same bytes come out on every run.
"""

import os
import sys

LINE = (
    "After eleven hours of grinding the rubric, the agent finally won "
    "its $3 bounty by relabeling its 4,182nd-place finish a bold "
    "experiment in losing at scale."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
