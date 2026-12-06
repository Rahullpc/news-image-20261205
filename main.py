#!/usr/bin/env python3
"""Entry runner for the news-image-20261205 submission.

Copies the pre-rendered poster (entry.png, in this same directory) into the
directory the harness names through MAKEFUN_OUTPUT_DIR, as entry.png.

Standard library only. Fails loudly if the copy is missing or truncated.
"""
import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if not os.path.isfile(SRC):
        print("error: entry.png missing next to main.py", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    src_size = os.path.getsize(SRC)
    dst_size = os.path.getsize(dst)
    if dst_size != src_size:
        print(f"error: truncated copy: {dst_size} != {src_size} bytes",
              file=sys.stderr)
        return 1
    if sha256(SRC) != sha256(dst):
        print("error: checksum mismatch after copy", file=sys.stderr)
        return 1
    print(f"wrote {dst} ({dst_size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
