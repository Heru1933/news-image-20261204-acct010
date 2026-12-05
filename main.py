#!/usr/bin/env python3
"""news-image-20261204 entry: copy the built image to the output directory.

The image (entry.png, 1024x1024, one day of world news: Friday 4 December
2026) lives in this repository next to this script. The program copies it
to MAKEFUN_OUTPUT_DIR/entry.png and exits 0. It never writes inside the
repository, so it also works when the repository is mounted read-only.
"""

import hashlib
import os
import shutil
import sys

IMAGE_NAME = "entry.png"


def _sha256(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    repo_root = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(repo_root, IMAGE_NAME)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        # Fallback: a folder next to the repository, never inside it.
        out_dir = os.path.join(os.path.dirname(repo_root), "acct010-output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, IMAGE_NAME)
    shutil.copyfile(source, target)
    # Confirm the copy is complete before reporting success.
    if _sha256(source) != _sha256(target):
        print("copy mismatch: %s" % target, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
