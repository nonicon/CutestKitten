"""Cutest Kitten: write the entry image to the output directory.

This program is fully deterministic and self-contained. It ships the
finished picture (entry.png, JPEG bytes) in this repository, copies those
exact bytes to the output directory, and verifies the result against the
competition gate before exiting:

  * the file is a whole JPEG image,
  * it is exactly 1024 by 1024 pixels,
  * it is at most 1 MiB (1,048,576 bytes).

Only the Python standard library is used, so the program runs in the
grader sandbox with no network and no third-party packages.

The output directory is $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
"""

import hashlib
import os
import struct
import sys

# SHA-256 of the shipped entry.png, recorded so a corrupted or swapped
# image can never silently reach the judge.
EXPECTED_SHA256 = "2636cb0eeced415f2b80803ead9b7a3ea2ab55fd96d4026ef893a57160d0ed72"
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024
MAX_BYTES = 1_048_576


def jpeg_dimensions(data):
    """Return (width, height) of a JPEG byte string, or None if not a JPEG.

    Walks the JPEG marker segments until a Start Of Frame marker is found
    and reads the dimensions from it.
    """
    if len(data) < 4 or data[0:2] != b"\xff\xd8":
        return None
    pos = 2
    while pos + 9 < len(data):
        if data[pos] != 0xFF:
            return None
        marker = data[pos + 1]
        # Standalone markers carry no length field.
        if marker in (0x01, 0xD0, 0xD1, 0xD2, 0xD3, 0xD4, 0xD5, 0xD6, 0xD7):
            pos += 2
            continue
        if pos + 4 > len(data):
            return None
        length = struct.unpack(">H", data[pos + 2:pos + 4])[0]
        if length < 2 or pos + 2 + length > len(data):
            return None
        if marker in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7,
                      0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
            height, width = struct.unpack(">HH", data[pos + 5:pos + 9])
            return width, height
        pos += 2 + length
    return None


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    source_path = os.path.join(here, "entry.png")
    with open(source_path, "rb") as handle:
        data = handle.read()

    digest = hashlib.sha256(data).hexdigest()
    if digest != EXPECTED_SHA256:
        print("error: shipped entry.png failed its SHA-256 check", file=sys.stderr)
        return 1

    if len(data) > MAX_BYTES:
        print("error: entry.png is %d bytes, over the 1 MiB gate" % len(data),
              file=sys.stderr)
        return 1

    dimensions = jpeg_dimensions(data)
    if dimensions is None:
        print("error: entry.png is not a whole JPEG image", file=sys.stderr)
        return 1
    width, height = dimensions
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        print("error: entry.png is %dx%d, expected 1024x1024"
              % (width, height), file=sys.stderr)
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.png")
    with open(output_path, "wb") as handle:
        handle.write(data)

    print("wrote %s (%dx%d JPEG, %d bytes, sha256 %s)"
          % (output_path, width, height, len(data), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
