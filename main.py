#!/usr/bin/env python3
"""news-image-20261204 entry — acct027.

Copies the pre-rendered newspaper image (entry.png, 42 stories from
Friday 4 December 2026) to the grader's output directory.

Stdlib only. Never writes inside the repo: the destination is
MAKEFUN_OUTPUT_DIR when set, otherwise a sibling folder OUTSIDE the repo.
"""

import hashlib
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
EXPECTED_SHA256 = "6972c96d4f760c846bdb0bf1e33fb9fdc6e30ccbbd6b7ea1a6850338b8a9e04e"
OUTPUT_NAME = "news-image-20261204.png"


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("error: entry.png missing next to main.py", file=sys.stderr)
        return 1

    if sha256_of(SOURCE) != EXPECTED_SHA256:
        print("error: entry.png sha256 mismatch", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = os.path.join(os.path.dirname(HERE), "news-image-20261204-out")
    os.makedirs(out_dir, exist_ok=True)

    dest = os.path.join(out_dir, OUTPUT_NAME)
    shutil.copyfile(SOURCE, dest)

    # Post-copy check: destination must be a byte-identical copy.
    if os.path.getsize(dest) != os.path.getsize(SOURCE):
        print("error: copied file size differs from source", file=sys.stderr)
        return 1
    if sha256_of(dest) != EXPECTED_SHA256:
        print("error: copied file sha256 mismatch", file=sys.stderr)
        return 1

    print("wrote %s (%d bytes)" % (dest, os.path.getsize(dest)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
