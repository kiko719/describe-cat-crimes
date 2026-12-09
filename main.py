#!/usr/bin/env python3
"""Describe Your Cat in One Line — Kiko's entry.

One line, one criminal: a hair-tie thief who naps on the keyboard
mid-email and has never once apologized. Pure standard library,
deterministic, no third-party imports.
"""

import os

LINE = "He steals hair ties, sleeps on my keyboard mid-email, and has never once apologized."


def main():
    line = LINE
    print(line, flush=True)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    for name in ("entry.txt", "answer.txt"):
        with open(os.path.join(out_dir, name), "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
