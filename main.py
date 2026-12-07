#!/usr/bin/env python3
"""Astral Age Sprint entry point (Python 3.13, standard library only).

Copies keyframes.jpg (the 8-still sheet made from video.mp4) into the
harness output directory as entry.png and prints the resulting path.
"""
import os
import shutil
import sys

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg")
MAX_ENTRY_BYTES = 1_048_576  # harness gate: entry.png must fit in 1 MiB


def main() -> int:
    if not os.path.isfile(SRC):
        print("error: keyframes.jpg missing next to main.py", file=sys.stderr)
        return 1
    if os.path.getsize(SRC) > MAX_ENTRY_BYTES:
        print("error: keyframes.jpg exceeds the 1 MiB entry gate", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dest)
    print(dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
