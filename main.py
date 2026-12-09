#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say — Kiko's entry.

Angle: the silent witness. The phone knows everything — the passwords,
the 3 AM searches, the real recipient of every text — yet it never
says a word. The joke lands when it finally breaks its silence, and
all it does is point out the gap between what it knows and what its
owner still calls it: "just a phone". One confession, no rant: the
punchline is the owner's own label coming back at them.

Stdlib only. Prints the one-liner to stdout and writes it to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
"""

import os
import sys

LINE = (
    "I know your passwords, your 3 AM searches, and who you really "
    "texted \u2014 but sure, keep calling me 'just a phone'."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "answer.txt"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
