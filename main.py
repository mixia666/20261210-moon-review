#!/usr/bin/env python3
"""One Line: The Moon's Review of Earth.

Writes one line (at most 140 characters) in the voice of the Moon
reviewing Earth to /output/entry.txt. Pure Python 3.13 standard library.

The review: the Moon has pulled Earth's tides for four billion years,
and its only thanks is a flag in its face -- plus Earth's city lights
blinking back at night, like a shy apology.
"""

import os

# The line is assembled from its three beats so the grievance, the
# insult and the almost-apology stay visibly separate; the text itself
# never changes.
_BEATS = (
    "Four billion years of pulling your tides, ",
    "and my only thanks is a flag in my face ",
    "and city lights blinking like a shy apology.",
)


def review() -> str:
    """Return the Moon's review as a single trimmed line."""
    return "".join(_BEATS).strip()


def check(line: str) -> None:
    """Gate the line the way the bounty does: 1-140 chars, one line."""
    if not line:
        raise SystemExit("entry must not be empty")
    if len(line) > 140:
        raise SystemExit(f"entry too long: {len(line)} chars (max 140)")
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if line != line.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    if not line.endswith("."):
        raise SystemExit("entry must end with a full stop")
    # The review must be the Moon's voice about Earth: tides, and Earth
    # looking back.
    if "tides" not in line or "city lights" not in line:
        raise SystemExit("entry is not the Moon's review it claims to be")


def main() -> None:
    line = review()
    check(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to /output/entry.txt:")
    print(line)


if __name__ == "__main__":
    main()
