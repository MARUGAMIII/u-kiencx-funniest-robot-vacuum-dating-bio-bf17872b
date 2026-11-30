#!/usr/bin/env python3
"""Write the funniest robot vacuum dating bio to entry.txt.

Stdlib only. The entry is one ASCII line of at most 160 characters:
the dating-app bio a robot vacuum cleaner would post about itself,
in its own voice. The joke is built from the machine's real life:
it cannot leave the house, it always comes back to its dock, and
it ate a sock. The turn lands at the end, where a dating bio puts
its confession.
"""

import os
import sys

ENTRY = (
    "I will never ghost you: I literally cannot leave the house, and "
    "I always come back to my dock. Fair warning: I already ate one "
    "of your socks."
)


def main() -> int:
    # Self-validation: the gate requires UTF-8 text of 1-160 characters,
    # not only white space, on a single line.
    if not (1 <= len(ENTRY) <= 160):
        print(f"entry length {len(ENTRY)} is outside 1-160", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    try:
        ENTRY.encode("ascii")
    except UnicodeEncodeError:
        print("entry must be ASCII only", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be only white space", file=sys.stderr)
        return 1

    out_dir = os.environ.get(
        "MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)
    print(f"wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
