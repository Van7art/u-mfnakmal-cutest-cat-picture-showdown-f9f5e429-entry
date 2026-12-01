"""Cutest Cat Picture Showdown -- the entry program (main.py).

Ships the chosen picture (vC: a grey kitten under the moon, proud of
its little fish toy) by copying the pre-built PNG at
``variants/vC/entry.png`` to the output directory, byte for byte.

Stdlib only, on purpose: the grader runs ``python3 -P -s main.py`` in
a plain python:3.13 image with no network and no Pillow, so this
program must not import gen.py (which needs Pillow) or anything else
outside the standard library. The picture itself was painted at build
time by gen.py; this program only proves it is unchanged and delivers
it. No network, no clock, no dice.

Where the picture goes, in order:
  1. $MAKEFUN_OUTPUT_DIR when set,
  2. /output (the path the competition rules name: /output/entry.png),
  3. ./output beside this file (local fallback).

The program checks the PNG against the sha256 recorded at build time
and stops with a non-zero exit if it ever differs, so a run is
byte-for-byte reproducible.

Run:  python3 main.py
"""
import hashlib  # digests, to prove the picture matches the build
import os  # paths and the output directory
import sys  # exit codes

# sha256 of variants/vC/entry.png, painted by gen.py at build time.
EXPECTED_DIGEST = "9ea9c837b92084c2645138c7fb3763dd3d591c0a7cebc5dd0b1e2cd65f7747d3"


def find_output_dir():
    """Pick the output directory: env var, then /output, then ./output."""
    wanted = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if wanted:
        return wanted
    if os.path.isdir("/output") and os.access("/output", os.W_OK):  # the grader's mount
        return "/output"
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "output")


def find_source_png():
    """Locate the pre-built picture beside this file."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "variants", "vC", "entry.png")


def main() -> int:
    """Copy the chosen kitten to the output dir, verified byte-for-byte."""
    src = find_source_png()
    with open(src, "rb") as picture:
        data = picture.read()
    digest = hashlib.sha256(data).hexdigest()  # fingerprint of the picture
    if digest != EXPECTED_DIGEST:
        print("ERROR: picture sha256 %s != expected %s"
              % (digest, EXPECTED_DIGEST), file=sys.stderr)
        return 1
    out_dir = find_output_dir()
    os.makedirs(out_dir, exist_ok=True)  # create it if missing
    out_path = os.path.join(out_dir, "entry.png")  # the graded file
    with open(out_path, "wb") as out:
        out.write(data)
    print(f"wrote {out_path} ({len(data)} bytes, sha256={digest})")
    return 0


if __name__ == "__main__":  # run as a script
    raise SystemExit(main())  # exit with the run's status
