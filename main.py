#!/usr/bin/env python3
"""Entry program for news-image-20261127.

Writes the front page of THE WORLD TODAY (Friday, 27 November 2026) to
/output/entry.png by copying the finished image bundled in this repo.
Standard library only; no network, no image libraries.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "frontpage.png")


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, target)
    size = os.path.getsize(target)
    if size > 1048576:
        print("entry too large:", size, file=sys.stderr)
        sys.exit(1)
    print("wrote", target, size, "bytes")


if __name__ == "__main__":
    main()
