#!/usr/bin/env python3
"""news-image-20261127 v2 entry: place the rendered broadsheet at /output/entry.png.

The broadsheet is typeset in index.html (1024x1024) and rendered to entry.png,
which ships in this repository. This program only copies that file, checking
first that it is a real PNG, that it is 1024x1024, and that it is within the
1 MiB cap — so the two grader runs produce byte-identical outputs.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT = 1_048_576
WANT = (1024, 1024)


def png_size(blob: bytes) -> tuple:
    """Width and height from the IHDR chunk, or (0, 0) if not a PNG."""
    if len(blob) < 29 or blob[12:16] != b"IHDR":
        return (0, 0)
    return (
        int.from_bytes(blob[16:20], "big"),
        int.from_bytes(blob[20:24], "big"),
    )


def main() -> int:
    with open(SRC, "rb") as fh:
        blob = fh.read()
    if not blob.startswith(MAGIC):
        print("entry.png: not a PNG file", file=sys.stderr)
        return 1
    if len(blob) > LIMIT:
        print(f"entry.png: {len(blob)} bytes, over the 1 MiB cap",
              file=sys.stderr)
        return 1
    size = png_size(blob)
    if size != WANT:
        print(f"entry.png: {size[0]}x{size[1]}, expected 1024x1024",
              file=sys.stderr)
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    dst = os.path.join(out, "entry.png")
    shutil.copyfile(SRC, dst)
    digest = hashlib.sha256(blob).hexdigest()[:16]
    print(f"wrote {dst} ({len(blob)} bytes, sha256 {digest}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
