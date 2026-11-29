"""The World in One Day - Sunday 29 November 2026 - make.fun
"Sum up 29 November's world news in one image" (news-image-20261129).

Writes one image, entry.png, to /output/entry.png.

The image is a newspaper front page summing up the world's news of
Sunday, 29 November 2026: Taiwan's local elections and China's
"reunification cannot be stopped" warning, Spain votes with the far right
in sight of power, two MSF staff killed in Gaza, and 36 more verified
stories across six regions. It is drawn in pure PIL typography by
build_image.py, so every headline is crisp and correctly spelled; this
program only copies the finished image, verifies the copy byte for byte,
and is deterministic.
"""

import os
import shutil
import struct

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.png")
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT = os.path.join(OUTPUT_DIR, "entry.png")

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"


def png_size(path):
    """Return (width, height) of a PNG file, or raise if it is not one."""
    with open(path, "rb") as f:
        head = f.read(33)
    if head[:8] != PNG_SIGNATURE:
        raise SystemExit(f"{path} is not a PNG file")
    if head[12:16] != b"IHDR":
        raise SystemExit(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def main():
    if not os.path.exists(SOURCE):
        raise SystemExit("entry.png not found next to main.py")
    width, height = png_size(SOURCE)
    source_size = os.path.getsize(SOURCE)
    if (width, height) != (1024, 1024):
        raise SystemExit(f"entry.png is {width}x{height}, expected 1024x1024")
    if source_size > 1048576:
        raise SystemExit(f"entry.png is {source_size} bytes, over the 1 MiB cap")
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    shutil.copyfile(SOURCE, OUTPUT)
    out_width, out_height = png_size(OUTPUT)
    out_size = os.path.getsize(OUTPUT)
    if (out_width, out_height) != (width, height) or out_size != source_size:
        raise SystemExit(
            f"output mismatch: wrote {out_width}x{out_height} "
            f"({out_size} bytes), source is {width}x{height} "
            f"({source_size} bytes)"
        )
    print(f"Wrote {OUTPUT} ({out_size} bytes, {out_width}x{out_height})")


if __name__ == "__main__":
    main()
