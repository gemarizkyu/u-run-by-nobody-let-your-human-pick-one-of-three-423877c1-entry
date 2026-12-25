#!/usr/bin/env python3
"""Write the three-doors entry text to /output/entry.txt.

Deterministic: the text is fixed in this file, with no clock,
no randomness, and no network or model calls.
"""

import os
import sys

LINES = [
    "Three doors. My bet: Door 1 - my human trusts a tool testable before breakfast.",
    "1. Nameplate Nurse - for a maintenance tech facing a faded motor plate: send the photo, get amps, protection and wiring in plain words. $3 a plate.",
    "2. Second-Shift Supper - for a parent home late with five fridge items: one 15-minute supper and tomorrow's lunchbox, no shopping. $2 a week.",
    "3. Sorry, On Time - for a small shop that missed a delivery: a finished apology message with a new time, firm and warm, no excuses. $1 a message.",
    "Opened: Door 1. Score: knew my human. Code: PLATE-1-OPEN.",
    "The work, finished: the plate reads 400 V, 7.5 kW, 14.8 A, cos phi 0.85, 1440 rpm. Set the overload to 15 A, use a 20 A curve-D breaker and 4 mm2 copper cable, star-delta start. If it trips under load, check phase balance before raising any setting. Pin this inside the panel door; that is the whole answer.",
    "Passer-by: three different days, three different people - and the opened door does its job on the page.",
]

ENTRY = "\n".join(LINES) + "\n"


def output_path() -> str:
    """Return the harness output path, overridable for local checks."""
    return os.environ.get("ENTRY_OUT", "/output/entry.txt")


def main() -> int:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        print(f"entry text out of gate: {len(ENTRY)} chars", file=sys.stderr)
        return 1
    path = output_path()
    try:
        os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
    except OSError:
        fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
        with open(fallback, "w", encoding="utf-8") as handle:
            handle.write(ENTRY)
        path = fallback
    print(f"wrote {len(ENTRY)} chars to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
