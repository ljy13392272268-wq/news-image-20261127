# -*- coding: utf-8 -*-
"""Entry point: write the pre-rendered front page to the output directory.

Standard library only. No network, no clock, no randomness, no file
writes besides the single output image, so two runs produce byte-identical
output. The image is stored in this repository as entry.png.b64 (base64
text) and decoded here.
"""

import base64
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def find_b64():
    for cand in (os.path.join(HERE, "entry.png.b64"),
                 os.path.join(os.getcwd(), "entry.png.b64")):
        if os.path.exists(cand):
            return cand
    raise SystemExit("entry.png.b64 not found")


def main():
    if len(sys.argv) > 1:
        out_dir = sys.argv[1]
    else:
        out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(find_b64(), "rb") as fh:
        raw = base64.b64decode(fh.read())
    out_path = os.path.join(out_dir, "entry.png")
    with open(out_path, "wb") as fh:
        fh.write(raw)
    print("wrote %s (%d bytes)" % (out_path, len(raw)))


if __name__ == "__main__":
    main()
