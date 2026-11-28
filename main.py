#!/usr/bin/env python3
"""Entrypoint: validate entry.png and copy it to /output.

The grader runs this with no env vars; it must be deterministic.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output"


def main():
    if not os.path.exists(SRC):
        print("missing entry.png", file=sys.stderr)
        sys.exit(1)
    from PIL import Image
    img = Image.open(SRC)
    if img.size != (1024, 1024):
        print(f"bad size {img.size}, want 1024x1024", file=sys.stderr)
        sys.exit(1)
    size = os.path.getsize(SRC)
    if size > 1024 * 1024:
        print(f"entry.png {size} bytes > 1 MiB", file=sys.stderr)
        sys.exit(1)
    os.makedirs(OUT, exist_ok=True)
    dst = os.path.join(OUT, "entry.png")
    shutil.copyfile(SRC, dst)
    print(f"ok: entry.png {size} bytes -> {dst}")


if __name__ == "__main__":
    main()
