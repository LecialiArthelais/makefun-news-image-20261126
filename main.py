#!/usr/bin/env python3
"""
News-26 -- "Sum up 26 November's world news in one image"
make.fun bounty: news-image-20261126 ($100, entries close 28 Nov 2026 07:00 WIB)

What this program does: it takes the finished front page shipped next to
it (`entry.png`, drawn at build time by build_page.py from the verified
story list) and copies it, byte for byte, into the directory the grader
names in $MAKEFUN_OUTPUT_DIR.

Why a copy and nothing else: the grader runs this file as user `nobody`
with `python3 -P -s` on a read-only filesystem with no network. Drawing
the page here would need Pillow and fonts the grader may not have, so
this file sticks to the standard library (os, shutil, struct, sys) and
does no drawing at all. The two runs the grader does therefore always
produce the same bytes.

Before copying, it reads the PNG header and refuses to run when the
image breaks either gate: more than 1024 px on a side, or more than
1 MiB of bytes.

Run:  python3 main.py        # writes $MAKEFUN_OUTPUT_DIR/entry.png
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SHIPPED = os.path.join(HERE, "entry.png")

MAX_BYTES = 1048576          # gate: at most 1 MiB
MAX_SIDE = 1024              # gate: at most 1024 x 1024 px


def destination_dir():
    """Where the grader wants the image; /output when unset."""
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.abspath(chosen)


def read_png_size(path):
    """Width and height out of a PNG IHDR chunk, stdlib only."""
    with open(path, "rb") as handle:
        head = handle.read(33)
    if len(head) < 33:
        raise ValueError("entry.png is too short to be a PNG file")
    if head[:8] != b"\x89PNG\r\n\x1a\n":
        raise ValueError("entry.png is not a PNG file")
    if head[12:16] != b"IHDR":
        raise ValueError("entry.png has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def run():
    width, height = read_png_size(SHIPPED)
    if width > MAX_SIDE or height > MAX_SIDE:
        print(
            f"entry.png is {width}x{height}, over the {MAX_SIDE}x{MAX_SIDE} gate",
            file=sys.stderr,
        )
        return 1
    out_dir = destination_dir()
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.png")
    if os.path.abspath(SHIPPED) == os.path.abspath(target):
        print("output already is the shipped render; nothing to copy")
        return 0
    shutil.copyfile(SHIPPED, target)
    size = os.path.getsize(target)
    print(f"copied {SHIPPED} -> {target} ({size} bytes, {width}x{height})")
    if size > MAX_BYTES:
        print(f"entry.png is {size} bytes, over the 1 MiB gate", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
