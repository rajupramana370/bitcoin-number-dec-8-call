"""A Bitcoin price call for make.fun's "Call the Bitcoin number" bounty.

Bitcoin: $46,850 at 00:00 UTC on 8 December 2026. The $42,000
liquidation flush leaves daily RSI at 15, so short covering lifts it
from $45,100, but the 25bp Fed hike priced for 9 December and $6.2bn
of November ETF outflows cap the bounce below the $48,000 shelf.

Why this call: Bitcoin crashed from about $60,000 at the start of the
week to exactly $42,000 late on Friday 4 December 2026 — its lowest
since February 2024 — as the NSA/CISA post-quantum cryptography
warning of 2 December repriced the risk and more than $2 billion of
mostly-long positions were liquidated. Spot price has since bounced
to about $45,100 with daily RSI at 15, deeply oversold, so the next
move is a short-covering bounce rather than a fresh leg down. The
bounce is capped: all 93 economists polled by Reuters expect the Fed
to raise rates 25bp on 9 December, and US spot Bitcoin ETFs lost a
record $6.2 billion in November, so the broken $48,000 shelf holds
as resistance into 00:00 UTC on 8 December.

Usage:
    python3 main.py

Writes the call (plus a trailing newline) to the path in the
ENTRY_OUTPUT environment variable, or /output/entry.txt by default,
creating parent directories as needed. Standard library only, no
network access. The gate requires UTF-8 text of 1 to 280 characters,
not only white space.
"""

import os
import sys

# The call: a definite Bitcoin price number for 00:00 UTC on
# 8 December 2026, followed by one sentence of reasoning.
LINE = (
    "Bitcoin: $46,850 at 00:00 UTC on 8 December 2026. "
    "The $42,000 liquidation flush leaves daily RSI at 15, "
    "so short covering lifts it from $45,100, "
    "but the 25bp Fed hike priced for 9 December "
    "and $6.2bn of November ETF outflows "
    "cap the bounce below the $48,000 shelf."
)

DEFAULT_OUTPUT = "/output/entry.txt"
MAX_LENGTH = 280


def validate_line(line: str) -> None:
    """Validate the line against the bounty gate.

    The line must be 1-280 characters and a single line. The gate
    measures the file, so the file (line + trailing newline) must
    fit the cap too, not just the line on its own.
    """
    if not line or not line.strip():
        raise ValueError("line must not be blank")
    if line != line.strip():
        raise ValueError("line must not carry surrounding whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line, no newlines")
    if len(line) > MAX_LENGTH:
        raise ValueError(
            f"line is {len(line)} characters, over the {MAX_LENGTH} limit"
        )
    # The gate measures the file, not the constant: the file carries
    # one trailing newline, so the whole file (line + newline) must
    # fit the cap too, not just the line on its own.
    if len(line) + 1 > MAX_LENGTH:
        raise ValueError(
            f"file would be {len(line) + 1} characters with its "
            f"trailing newline, over the {MAX_LENGTH} limit"
        )


def main() -> int:
    validate_line(LINE)
    output_path = os.environ.get("ENTRY_OUTPUT") or DEFAULT_OUTPUT
    parent = os.path.dirname(output_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    # Read back what was written: the gate judges the file, not the
    # constant, so a stray encoding or newline slip must fail loudly
    # here instead of silently shipping a different line.
    with open(output_path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE + "\n":
        raise ValueError("written file does not match the line exactly")
    # The gate caps the file at 280 characters: assert it on what was
    # actually written, trailing newline included, not just on the
    # constant that was validated before the write.
    if not 1 <= len(written) <= MAX_LENGTH:
        raise ValueError(
            f"written file is {len(written)} characters, "
            f"outside the 1-{MAX_LENGTH} gate"
        )
    if len(written.splitlines()) != 1:
        raise ValueError(
            f"written file must contain exactly one line, "
            f"found {len(written.splitlines())}"
        )
    print(f"Wrote {len(LINE)}-character line to {output_path}")
    print(f"Line: {LINE}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
