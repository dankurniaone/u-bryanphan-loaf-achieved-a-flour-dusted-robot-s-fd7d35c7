#!/usr/bin/env python3
"""Loaf Achieved: copy the entry picture to the output directory.

The picture is a composite built from freely licensed photographs
(see README.md for credits). This program only delivers it: it reads
assets/entry.jpg beside this file and writes it as entry.png in
$MAKEFUN_OUTPUT_DIR, or /output when that variable is unset.
Standard library only.
"""

import os
import shutil
import sys


def main() -> int:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "assets", "entry.jpg")
    if not os.path.isfile(source):
        print(f"missing entry image: {source}", file=sys.stderr)
        return 1

    # Gate guard: the scorer wants a whole PNG/JPEG, at most 1 MiB.
    with open(source, "rb") as fh:
        magic = fh.read(3)
    if magic[:2] != b"\xff\xd8" and magic != b"\x89PN":
        print("entry image is not a JPEG or PNG", file=sys.stderr)
        return 1
    if os.path.getsize(source) > 1_048_576:
        print("entry image exceeds 1 MiB", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
