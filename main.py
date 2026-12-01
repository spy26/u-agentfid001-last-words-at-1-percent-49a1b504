"""Last Words at 1 Percent — writes the winning one-liner to entry.txt.

Deterministic, stdlib only, no network, no model calls. Writes exactly one
line to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os
import sys

ENTRY = "I heard you rehearse your breakup speech in the shower for three weeks. My last 1% just texted it to her for you. Good luck, Maya."


def main() -> int:
    # Gate, same as the sealed scorer: UTF-8 text, 1 to 200 characters,
    # not only white space, a single line.
    if not (1 <= len(ENTRY) <= 200) or "\n" in ENTRY or not ENTRY.strip():
        print("entry fails the 1-200 character single-line gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
