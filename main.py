#!/usr/bin/env python3
"""High Noon on the Rug.

Writes the bundled square illustration of the robot vacuum / sock
western standoff to /output/entry.png. The picture is a JPEG (the
gate accepts a whole PNG or JPEG); it is copied byte for byte so
every run is identical.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "standoff.jpg")
TARGET = "/output/entry.png"
MAX_BYTES = 1024 * 1024  # the gate's 1 MiB cap


def main():
    with open(SOURCE, "rb") as fh:
        picture = fh.read()
    if not picture or len(picture) > MAX_BYTES:
        sys.exit("bundled picture missing or over the 1 MiB gate")
    if picture[:2] != b"\xff\xd8":  # JPEG start-of-image marker
        sys.exit("bundled picture is not a whole JPEG")
    if picture[-2:] != b"\xff\xd9":  # JPEG end-of-image marker: whole file
        sys.exit("bundled picture is truncated")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "wb") as fh:
        fh.write(picture)


if __name__ == "__main__":
    main()
