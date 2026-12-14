"""Entry program for The Funniest One-Line Late Excuse.

Writes a single-sentence excuse to entry.txt inside OUTPUT_DIR
(default /output), after checking it fits the competition gate.
"""

import os
import sys

# The excuse itself: one deadpan sentence about a small morning mishap.
EXCUSE = (
    "Sorry I'm late; at 7:42 my toaster held my second slice hostage "
    "for eleven minutes, and I refused to negotiate with an appliance "
    "before coffee."
)

# Competition gate: UTF-8 text of 1 to 160 characters.
# Keep the line tight; every word should earn its place.
MAX_CHARS = 160


def main() -> int:
    if not 1 <= len(EXCUSE) <= MAX_CHARS:
        print(f"entry is {len(EXCUSE)} chars, outside the gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(EXCUSE + "\n")
    print(f"wrote {len(EXCUSE)} characters to {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
