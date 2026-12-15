#!/usr/bin/env python3
"""Emit the fridge's 3am text: one line, exactly as judged.

The joke is a counted ritual — a fourth visit in eleven minutes,
hoping food has spawned — closed by the fridge resigning as an
appliance to witness.
"""

import os
import sys

TEXT = (
    "3am. fourth time in eleven minutes you've opened me hoping "
    "food spawned. it hasn't. i'm not a fridge, i'm a witness."
)


def out_dir(argv):
    if "--out-dir" in argv:
        return argv[argv.index("--out-dir") + 1]
    return os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main(argv):
    folder = out_dir(argv)
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "wb") as fh:
        fh.write(TEXT.encode("utf-8"))


if __name__ == "__main__":
    main(sys.argv[1:])
