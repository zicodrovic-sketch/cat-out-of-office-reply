#!/usr/bin/env python3
"""Cat's Out-of-Office — make.fun bounty entry.

Writes one line to /output/entry.txt: the out-of-office auto-reply a cat
sets up while its owner is away at a resort. The cat has reassigned the
reader's 4:30 presentation to the sitter, who only accepted after a
campaign of feline coercion.
"""

import os
import sys

LINE = (
    "Out of office: The owner left for a resort yesterday. "
    "I assigned your 4:30 presentation to the sitter, who accepted after "
    "I sat on page 6, hid the charger, and withheld the Wi-Fi."
)

OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> None:
    """Check the entry against the bounty gate and its comedy beats."""
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(line) <= 200:
        raise ValueError(f"entry must be 1-200 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    line.encode("utf-8")  # gate requires UTF-8; fail loudly if not encodable
    # Comedy beats in order: auto-reply frame, owner away on vacation,
    # the cat seizing authority over a specific office task, then the
    # escalating coercion that makes the sitter comply — payoff last.
    beats = (
        "Out of office:",
        "owner left for a resort",
        "assigned your 4:30 presentation to the sitter",
        "sat on page 6",
        "hid the charger",
        "withheld the Wi-Fi",
    )
    positions = []
    for beat in beats:
        pos = line.find(beat)
        if pos < 0:
            raise ValueError(f"missing comedy beat: {beat!r}")
        positions.append(pos)
    if positions != sorted(positions):
        raise ValueError("comedy beats out of order; the payoff must land last")


def main() -> int:
    validate(LINE)
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        print(f"wrote {OUTPUT_PATH}: {len(LINE)} chars")
    except OSError as exc:
        # Local fallback for machines where /output is not writable.
        fallback = os.path.join(
            os.path.dirname(os.path.abspath(__file__)), "output", "entry.txt"
        )
        os.makedirs(os.path.dirname(fallback), exist_ok=True)
        with open(fallback, "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
        print(f"{OUTPUT_PATH} not writable ({exc}); wrote {fallback} instead")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
