#!/usr/bin/env python3
"""Write the entry image to /output/entry.png (or $MAKEFUN_OUTPUT_DIR).

The picture is a composite of two freely licensed photographs (see the
README for credits): a tiny robot dusted in flour, hoisting a lopsided
sourdough loaf on a wooden board in a warm kitchen.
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
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(source, dest)
    size = os.path.getsize(dest)
    print(f"wrote {dest} ({size} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
