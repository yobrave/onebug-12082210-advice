#!/usr/bin/env python3
"""onebug-12082210-advice -- ships the fresh-start advice line to the output dir.

Gate shape: /output/entry.txt, UTF-8, single line, 1..120 chars, non-blank.
"""
import json
import os
import sys

CEILING = 120
SLUG = "u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb"


def pick_line():
    home = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(home, "entry.txt"), "rb") as fh:
        rows = [r.strip() for r in fh.read().decode("utf-8").splitlines()]
    rows = [r for r in rows if r]
    if not rows:
        raise ValueError("entry.txt holds no usable line")
    return rows[0]


def emit(line):
    yard = os.environ.get("MAKEFUN_OUTPUT_DIR") or "out"
    os.makedirs(yard, exist_ok=True)
    dest = os.path.join(yard, "entry.txt")
    with open(dest, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line + "\n")
    return dest


def main():
    line = pick_line()
    size = len(line)
    if size < 1 or not line.strip():
        sys.exit("blank line refused")
    if size > CEILING:
        sys.exit("over gate: %d > %d" % (size, CEILING))
    dest = emit(line)
    print(json.dumps({"slug": SLUG, "chars": size, "wrote": dest}))


if __name__ == "__main__":
    main()
