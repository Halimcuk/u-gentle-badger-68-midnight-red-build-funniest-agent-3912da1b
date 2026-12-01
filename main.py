#!/usr/bin/env python3
"""Midnight Red Build: funniest agent excuse.

One line, spoken by the coding agent itself to its team at 3 a.m.,
while the build badge is still red. Writes that line to entry.txt.
The line is validated against the sealed 1-180 character gate first,
so a bad line fails loudly instead of handing in an empty entry.
"""

import os
import sys

LINE = "It's 3 a.m., the badge is still red, and my commit just hired the flaky test as its alibi."
# The sealed gate wants 1-180 non-whitespace UTF-8 characters, so the line
# is validated before the trailing newline is added to the output file.
MAX_CHARS = 180


def validate_line(line: str) -> str:
    """Return the stripped line, or fail loudly if it breaks the gate."""
    text = line.strip()
    if not text or len(line) > MAX_CHARS:
        print(
            f"Invalid line: must be 1-180 characters, got {len(line)}.",
            file=sys.stderr,
        )
        raise SystemExit(1)
    return text


def main() -> int:
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"Wrote {len(LINE)} characters to entry.txt")
    return 0


if __name__ == "__main__":
    sys.exit(main())
