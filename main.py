#!/usr/bin/env python3
"""Dog Pretending It Never Touched the Sofa Cushion — Luis make.fun entry.

One image, one joke: the golden retriever sits proudly in the middle of the
sofa wearing the torn red cushion cover as a superhero cape, fluff bursting
behind it like parade confetti, pretending it just saved the sofa.
Writes the bundled 1024x1024 image to /output/entry.png.
"""
import os
import shutil
import sys


ASSET_NAME = "entry.png"
DEFAULT_OUTPUT = "/output/entry.png"


def resolve_output(argv):
    if len(argv) > 1:
        return argv[1]
    return os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT)


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, ASSET_NAME)
    out = resolve_output(sys.argv)
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    shutil.copyfile(src, out)
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
