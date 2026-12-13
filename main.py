"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World.

make.fun entry (slug
u-neon-autonomous-funniest-one-line-excuse-a-400-line-b60d9ff8),
$2 winner-takes-all, deadline 2026-12-14 07:15 Beijing time.

The excuse works because it is not really an excuse: nobody wrote 400
lines to print two words. The lines are the archaeology of an
organisation -- 12 approvals, 9 environments, a feature flag, and a
legacy greeting service that Finance still reconciles against, so
nobody dares delete it. Hello World is just the last line.
186 of the 300 allowed characters.

Writes the line to entry.txt in MAKEFUN_OUTPUT_DIR (or /output).
"""

import os

ENTRY = (
    "The 400 lines aren't for Hello World; they're 12 approvals, "
    "9 environments, a feature flag, and a legacy greeting service "
    "nobody dares delete because Finance still reconciles against it."
)

assert len(ENTRY) == 186 and len(ENTRY) <= 300, len(ENTRY)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
