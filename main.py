#!/usr/bin/env python3
"""ETH Tomorrow: Sharpest Price Call Wins.

Writes a one-to-two sentence ETH call for the next trading day to
/output/entry.txt. The call commits to a direction, names one key
catalyst, and gives an exact invalidation price level.
"""

import os

CALL = (
    "ETH rallies tomorrow as traders digest the Fed's December 9 "
    "rate decision and the oversold bounce off the $1,242 low extends "
    "toward $1,565. The call is wrong if ETH's daily close falls "
    "below $1,450."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(text: str) -> None:
    """Enforce the competition gate: UTF-8 text, 1-240 chars, not only whitespace."""
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    if not 1 <= len(text) <= 240:
        raise ValueError(f"call must be 1-240 chars, got {len(text)}")
    if not text.strip():
        raise ValueError("call must not be only whitespace")


def main() -> None:
    validate(CALL)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file is exactly the call text.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(CALL)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == CALL, "round-trip mismatch"
    print(f"Wrote {len(written.encode('utf-8'))} bytes "
          f"({len(written)} chars) to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
