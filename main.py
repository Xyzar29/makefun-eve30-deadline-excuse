#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one line, at most 120 characters, to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). No network, deterministic.
"""

import os

ENTRY = (
    "Sorry \u2014 my printer jammed on page one, printed 400 copies of it, "
    "and then caught fire. The report was page two."
)


def main() -> None:
    # The gate refuses anything outside 1..120 characters, so fail loudly
    # here instead of shipping an entry the judge never sees.
    if not 1 <= len(ENTRY) <= 120:
        raise ValueError(f"entry is {len(ENTRY)} characters, must be 1..120")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
