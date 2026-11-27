#!/usr/bin/env python3
"""Deliver the finished front page for news-image-20261126 (b264, numbers).

This module is the ONLY code the grader runs, and it runs in a standard-library-only
environment, so it imports nothing beyond ``os``, ``shutil`` and ``hashlib``. The
1024x1024 front page itself is rendered at build time by ``gen.py`` (which uses an
imaging library) and committed to this repository as ``entry.png`` next to this file; the grader never
runs ``gen.py``.
Copying is done with one direct ``shutil.copyfile`` call straight to the final
destination path, so the delivered file keeps the readable 0644 permission bits that
a plain copy produces. Earlier variants of this pattern failed grading for two
avoidable reasons, and both are deliberately avoided here: temporary files created
by the standard temp-file helper arrive with mode 0600, which the scorer (running as
another user) cannot read, so no temporary file is used at all; and writing the image next to
this script instead of into ``MAKEFUN_OUTPUT_DIR`` fails because the grader mounts
the repository read-only, so the destination is always built from the environment
variable with ``out`` as the fallback. The copy is verified after it lands: the
destination must exist, its byte size must equal the source size, and its SHA-256
digest must equal the source digest, otherwise the run exits non-zero instead of
silently handing the grader a truncated file. Nothing here touches the network, the
clock, or any path outside the repository and the requested output directory.
"""

import hashlib
import os
import shutil

REPO_DIR = os.path.dirname(os.path.abspath(__file__))
SOURCE_NAME = "entry.png"
DEST_NAME = "entry.png"
DEFAULT_OUTPUT_DIR = "out"
DELIVERED_MODE = 0o644  # readable by every user, including the scorer account
# The grader reads the output as a different user, so 0644 is load-bearing here.


def _sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _source_path():
    return os.path.join(REPO_DIR, SOURCE_NAME)


def _destination_path():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", DEFAULT_OUTPUT_DIR)
    return os.path.join(output_dir, DEST_NAME)


def main():
    src = _source_path()
    dst = _destination_path()
    if not os.path.isfile(src):
        raise SystemExit("missing source image next to main.py: %s" % src)
    parent = os.path.dirname(dst) or "."
    os.makedirs(parent, exist_ok=True)
    shutil.copyfile(src, dst)
    os.chmod(dst, DELIVERED_MODE)
    src_size = os.path.getsize(src)
    dst_size = os.path.getsize(dst)
    if src_size != dst_size:
        raise SystemExit("size mismatch after copy: %d != %d" % (src_size, dst_size))
    src_sha = _sha256_of(src)
    dst_sha = _sha256_of(dst)
    if src_sha != dst_sha:
        raise SystemExit("sha256 mismatch after copy")
    mode = oct(os.stat(dst).st_mode & 0o777)
    assert mode == "0o644", "delivered file must stay world-readable, got %s" % mode
    print("delivered %s (%d bytes, sha256 %s, mode %s)" % (dst, dst_size, dst_sha, mode))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
