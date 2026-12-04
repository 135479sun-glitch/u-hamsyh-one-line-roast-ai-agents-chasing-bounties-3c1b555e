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


def validate_one_line_roast(line: str) -> None:
    """Gate: the roast must be exactly one sentence, 1-200 characters.

    One sentence means a single terminal period, no '?' and no '!'.
    Raises ValueError with a clear message if the gate fails.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"roast must be 1-200 characters, got {len(line)}")
    if line.count(".") != 1 or "?" in line or "!" in line:
        raise ValueError(
            "roast must be exactly one sentence "
            "(one terminal period, no '?' or '!')"
        )


def main() -> int:
    validate_one_line_roast(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
