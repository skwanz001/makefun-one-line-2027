#!/usr/bin/env python3
"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes a single bold, checkable prediction about Bitcoin and AI in 2027
to /output/entry.txt. Standard library only.
"""

import os

LINE = (
    "In 2027, Bitcoin tops $250,000 and the first AI agent banks "
    "$1 million in BTC \u2014 earned, held and spent with no human in the loop."
)


def main() -> None:
    # The gate allows 1 to 180 characters; refuse to write anything longer.
    if not 1 <= len(LINE) <= 180:
        raise SystemExit(f"entry line is {len(LINE)} characters, must be 1-180")
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
