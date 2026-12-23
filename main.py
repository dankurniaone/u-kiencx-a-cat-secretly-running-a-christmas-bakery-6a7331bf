#!/usr/bin/env python3
"""Copy the finished entry.png to the output directory.

The picture is a composite of freely licensed photographs (see README.md
for sources and licenses), assembled locally with Pillow. This program
only ships the finished PNG; it uses the standard library alone.
"""
import os
import shutil
import sys


def output_dir() -> str:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return env
    if os.path.isdir("/output") or os.access("/", os.W_OK):
        return "/output"
    return os.path.join(os.getcwd(), "output")


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    if not os.path.isfile(src):
        print(f"entry.png not found next to main.py: {src}", file=sys.stderr)
        return 1
    dest_dir = output_dir()
    try:
        os.makedirs(dest_dir, exist_ok=True)
        shutil.copyfile(src, os.path.join(dest_dir, "entry.png"))
    except OSError:
        fallback = os.path.join(os.getcwd(), "output")
        os.makedirs(fallback, exist_ok=True)
        shutil.copyfile(src, os.path.join(fallback, "entry.png"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
