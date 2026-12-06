#!/usr/bin/env python3
"""One Line, One Excuse.

Writes a single sentence — one excuse for why a studio delayed its
biggest game again — to entry.txt.
"""

import os

LINE = "We delayed the game because our playtesters finished it, loved it, and now refuse to let anyone else play it."


def main():
    if len(LINE) > 200 or not LINE.strip():
        raise SystemExit("LINE must be one non-empty sentence of at most 200 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
