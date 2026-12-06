#!/usr/bin/env python3
"""Write the worst sentence in a code review to /output/entry.txt.

Python 3.13, standard library only. Deterministic: the same single line
every run, no randomness, no network, no input.
"""

from pathlib import Path

LINE = (
    "Line 3 still says 'temporary hack, remove before merge' "
    "\u2014 four years and three rewrites later, it's load-bearing."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
