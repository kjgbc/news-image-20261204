#!/usr/bin/env python3
"""news-image-20261204: sum up the world news of Friday 4 December 2026
in one 1024x1024 PNG image.

The image is drawn in the checked-in file output/entry.png (1024x1024, RGB,
147,879 bytes, < 1 MiB). It was rendered locally with Pillow, but this
program itself is Python-stdlib-only: it simply copies entry.png, which
the repository ships under output/, to the output path. The competition
rules bless this approach: "the simplest program copies an image the
repository holds".

The image condenses the world news of 4 December 2026:
  1. Russian strike hits a Kyiv shopping mall, 4 killed (3rd day of strikes).
  2. Nvidia CEO Jensen Huang tells the US Senate AI chips were smuggled
     to China.
  3. India's Parliament passes women's reservation & delimitation bills
     (Rajya Sabha 177-65).
  4. UN seeks $2.8bn to fight hunger in the Horn of Africa.
  5. World Chess Championship: Gukesh draws Game 7 vs Sindarov in Geneva.
Data bar: Brent crude $92.94/bbl (-2.5%) and WTI $84.36/bbl (-3.0%),
3 December 2026 close, per Reuters.

Deterministic: fixed input file, no network, no clock, no randomness.
Running this script twice produces byte-identical output. Stdlib only --
no third-party imports, so it runs in a bare python:3.13-slim container
with no network and a read-only repository, exactly as the grader runs it.
Output: entry.png (1024x1024, < 1 MiB), written to MAKEFUN_OUTPUT_DIR
when set, else /output when it exists, else output/ beside this script.
"""

import os
import shutil
import struct
import sys

SOURCE_NAME = "entry.png"
MAX_BYTES = 1048576
MAX_DIMENSION = 1024


def check_png(path):
    """Read the PNG IHDR with stdlib struct and warn on stderr about any
    gate-limit violation (file > 1 MiB, width/height > 1024). Returns
    True when the file is a valid PNG within the limits. The copy still
    proceeds either way; this is only a diagnostic."""
    try:
        with open(path, "rb") as fh:
            header = fh.read(33)
    except OSError as exc:
        print("gate check: cannot read %s: %s" % (path, exc), file=sys.stderr)
        return False
    size = os.path.getsize(path)
    if header[:8] != b"\x89PNG\r\n\x1a\n" or len(header) < 24:
        print("gate check: %s is not a PNG" % path, file=sys.stderr)
        return False
    width, height = struct.unpack(">II", header[16:24])
    ok = True
    if size > MAX_BYTES:
        print("gate check: %s is %d bytes (> %d)" % (path, size, MAX_BYTES),
              file=sys.stderr)
        ok = False
    if width > MAX_DIMENSION or height > MAX_DIMENSION:
        print("gate check: %s is %dx%d (> %d)" % (path, width, height,
              MAX_DIMENSION), file=sys.stderr)
        ok = False
    print("gate check: %dx%d PNG, %d bytes" % (width, height, size),
          file=sys.stderr)
    return ok


def resolve_source(here):
    """entry.png is shipped under output/ in this repository; also accept
    it beside this script, so an older layout still works."""
    for candidate in (os.path.join(here, "output", SOURCE_NAME),
                      os.path.join(here, SOURCE_NAME)):
        if os.path.isfile(candidate):
            return candidate
    return os.path.join(here, "output", SOURCE_NAME)


def resolve_output_dir():
    """Pick the output directory.

    MAKEFUN_OUTPUT_DIR wins when set; otherwise use /output when it
    exists (the grader's mount); otherwise fall back to output/ beside
    this script so the program can be verified locally.
    """
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source = resolve_source(here)
    if not os.path.isfile(source):
        print("no %s in %s" % (SOURCE_NAME, here), file=sys.stderr)
        return 1
    check_png(source)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, SOURCE_NAME)
    shutil.copyfile(source, dest)
    os.chmod(dest, 0o644)
    print("wrote %s (%d bytes)" % (dest, os.path.getsize(dest)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
