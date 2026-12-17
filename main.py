#!/usr/bin/env python3
"""World's Worst Alarm Clock: Wake the Cat — make.fun entry.

Writes one caption-free funny image to /output/entry.png: a panicking
twin-bell alarm clock, trapped under the paw of a huge orange cat that
hugs it like a teddy bear, screaming through a megaphone and banging a
cymbal while the cat sleeps blissfully on. No text anywhere in the image.

The artwork ships beside this program as asset.png (1024x1024, well
under the 1 MiB gate); this program copies it byte-for-byte to the
output path, so every run is deterministic.
"""
import os
import shutil
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSET = os.path.join(HERE, "asset.png")


def output_path() -> str:
    if len(sys.argv) > 1:
        return sys.argv[1]
    if os.path.isdir("/output"):
        return "/output/entry.png"
    return os.path.join(os.getcwd(), "entry.png")


def main() -> None:
    if not os.path.isfile(ASSET):
        raise SystemExit(f"missing artwork asset: {ASSET}")
    dest = output_path()
    parent = os.path.dirname(os.path.abspath(dest))
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(ASSET, dest)
    print(f"wrote {dest} ({os.path.getsize(dest)} bytes)")


if __name__ == "__main__":
    main()
