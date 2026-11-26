#!/usr/bin/env python3
"""News-26 v2 entrypoint (make.fun): copy entry.png to $MAKEFUN_OUTPUT_DIR.

Stdlib only. Deterministic: copies the committed entry.png byte-for-byte
and verifies the 1024x1024 + 1 MiB gates before exiting 0.
"""
import os
import shutil
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def png_size(path):
    with open(path, "rb") as fh:
        head = fh.read(33)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 2
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(SRC, dst)
    w, h = png_size(dst)
    size = os.path.getsize(dst)
    assert (w, h) == (1024, 1024), f"bad dimensions: {(w, h)}"
    assert size <= 1048576, f"entry.png too big: {size} bytes"
    print(f"entry.png -> {dst} ({w}x{h}, {size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
