#!/usr/bin/env python3
"""News-image entry for make.fun (Python 3.13, standard library only).

Copies the repo-held image news.png (the 4 December 2026 front page,
drawn by build_image.py) to /output/entry.png.

Outside the grader's container, MAKEFUN_OUTPUT_DIR stands in for /output:
    mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
"""
import os
import shutil
import struct
import sys

IMAGE = "news.png"
MAX_BYTES = 1_048_576
MAX_WIDTH = 1024
MAX_HEIGHT = 1024


def png_size(path):
    """Width and height from a PNG's IHDR chunk, or None if not a PNG."""
    with open(path, "rb") as fh:
        head = fh.read(33)
    if len(head) < 24 or head[:8] != b"\x89PNG\r\n\x1a\n":
        return None
    if head[12:16] != b"IHDR":
        return None
    w, h = struct.unpack(">II", head[16:24])
    return w, h


def gate_refusals(path):
    """Each gate limit the picture is past, one line each; [] when within."""
    size = os.path.getsize(path)
    dims = png_size(path)
    found = []
    if size > MAX_BYTES:
        found.append(f"picture cap: {IMAGE} is {size:,} bytes (max {MAX_BYTES:,})")
    if dims is None:
        found.append(f"picture: {IMAGE} is not a PNG whose size can be read")
    elif dims[0] > MAX_WIDTH or dims[1] > MAX_HEIGHT:
        found.append(
            f"picture cap: {IMAGE} is {dims[0]}x{dims[1]} pixels "
            f"(max {MAX_WIDTH}x{MAX_HEIGHT})"
        )
    return found


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, IMAGE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(src, dst)
    print(f"main.py: wrote {dst} ({os.path.getsize(dst):,} bytes)")
    for line in gate_refusals(src):
        print(f"main.py: copied {IMAGE}, but the gate refuses it: {line}",
              file=sys.stderr)


if __name__ == "__main__":
    main()
