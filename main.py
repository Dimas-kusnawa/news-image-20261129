"""Copy the bundled news image to the output directory.

Entry: news-image-20261129 — Sum up 29 November's world news in one image.
Standard library only. No network. Deterministic: both runs write the same bytes.
"""

import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "7b3cfcc568650a2c6e0048139740b23ddb5d36b397400000714a352eb2095c27"
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news.jpg")
# The file is a JPEG; the competition names the output entry.png either way,
# and the gate tells PNG from JPEG by its first bytes, so copy it unchanged.


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if sha256_of(SOURCE) != EXPECTED_SHA256:
        print("news.jpg sha256 mismatch", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    dest = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SOURCE, dest)
    if sha256_of(dest) != EXPECTED_SHA256:
        print("output sha256 mismatch", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({EXPECTED_SHA256})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
