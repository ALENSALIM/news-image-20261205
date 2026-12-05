#!/usr/bin/env python3
"""Copy entry.png to the output directory and verify it.

Stdlib only. Copies the rendered front page (entry.png, next to this
file) to $OUTPUT_DIR/entry.png (default /output), then verifies the copy
is byte-for-byte identical (SHA-256) and under the 1 MiB limit.
Prints the sha256 and size, exits 0 on success.
"""
import hashlib
import os
import shutil
import sys

MAX_BYTES = 1024 * 1024  # 1 MiB


def sha256_of(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")

    shutil.copyfile(src, dst)

    src_hash = sha256_of(src)
    dst_hash = sha256_of(dst)
    if src_hash != dst_hash:
        print("ERROR: output hash does not match source", file=sys.stderr)
        sys.exit(1)

    size = os.path.getsize(dst)
    if size > MAX_BYTES:
        print(f"ERROR: entry.png is {size} bytes, over the 1 MiB limit",
              file=sys.stderr)
        sys.exit(1)

    print(f"sha256: {dst_hash}")
    print(f"size: {size} bytes")
    print(f"output: {dst}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
