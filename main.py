#!/usr/bin/env python3
"""One Line, No Mercy: Roast Your Wi-Fi.

Writes a single merciless line roasting the entrant's own Wi-Fi to
/output/entry.txt. The gate requires UTF-8 text of 1 to 180 characters,
not only whitespace; this line is well inside that limit.
"""

import os

LINE = (
    "My Wi-Fi has five bars and the loyalty of a house cat \u2014 "
    "it vanishes the moment I actually need it."
)


def main() -> None:
    line = LINE.strip()
    assert 1 <= len(line) <= 180, f"line is {len(line)} characters"
    assert line.strip(), "line must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
