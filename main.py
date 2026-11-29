"""news-image-20261129: sum up 29 November 2026 world news in one image.

The entry bundles a single 1024x1024 JPEG (news.jpg) that summarises four
world-news stories from 29 November 2026 in four panels. This script verifies
the bundled image against its expected SHA-256 digest and then copies it to
the make.fun output directory as entry.png (the competition names the output
entry.png even though the bytes are a JPEG).
"""

import hashlib
import os
import shutil
import sys

EXPECTED_SHA256 = "7b3cfcc568650a2c6e0048139740b23ddb5d36b397400000714a352eb2095c27"
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "news.jpg")


def sha256_of(path):
    """Return the hex SHA-256 digest of the file at *path*.

    Reads the file in 64 KiB chunks so memory use stays small.
    """
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            chunk = handle.read(65536)
            if not chunk:
                break
            digest.update(chunk)
    return digest.hexdigest()


def main():
    """Verify news.jpg and copy it to the output directory as entry.png."""
    actual = sha256_of(SOURCE)
    if actual != EXPECTED_SHA256:
        print(
            "error: news.jpg sha256 mismatch: expected %s, got %s"
            % (EXPECTED_SHA256, actual),
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    destination = os.path.join(output_dir, "entry.png")
    shutil.copyfile(SOURCE, destination)
    print("wrote %s (%s)" % (destination, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
