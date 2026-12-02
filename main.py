#!/usr/bin/env python3
"""Where the GPS Finally Gives Up — entry program.

Writes a single original one-liner, spoken by a GPS at the moment it
finally gives up on the driver, to /output/entry.txt.

The program only ever creates the output directory if it is missing and
writes the one file inside it; it never removes or replaces /output
itself, and it runs fine from a read-only working directory.
"""

import os
import sys

# The entry: one line, spoken by the GPS itself as it stops helping.
# 62 characters, plain UTF-8, no trailing newline so the file holds
# exactly this line and nothing else.
LINE = "Please pull over and ask a stranger who still believes in you."


def main() -> int:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError as exc:
        sys.stderr.write(f"failed to write entry: {exc}\n")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
