"""Funniest One-Line Excuse: A 400-Line Config File to Print Hello World (make.fun entry).

Packaged 2026-12-13 for submission with the user's confirmation.

Writes one line (186/300 chars) to entry.txt in
MAKEFUN_OUTPUT_DIR (falling back to /output).
"""

import os

ENTRY = "The 400 lines aren't for Hello World; they're 12 approvals, 9 environments, a feature flag, and a legacy greeting service nobody dares delete because Finance still reconciles against it."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
