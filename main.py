"""Entry program for make.fun news-image-20261129: "Sum up 29 November's
world news in one image" — The World in One Day, Sunday 29 November 2026.

The finished front page lives in this repository as entry.png (drawn by
build_image.py in pure PIL type, so every headline is crisp and spelled
right). All this program does is copy that file to the output directory
and check the copy byte for byte. It needs no network, writes the same
bytes on every run, and uses only the Python standard library.
"""

import os
import struct
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "entry.png"
DEST_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
DEST = DEST_DIR / "entry.png"

MAGIC = b"\x89PNG\r\n\x1a\n"
LIMIT_BYTES = 1_048_576
WANT = (1024, 1024)


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def read_dimensions(path):
    """Read (width, height) from a PNG header, or fail loudly."""
    try:
        head = path.read_bytes()[:33]
    except OSError as exc:
        fail(f"cannot read {path}: {exc}")
    if head[:8] != MAGIC:
        fail(f"{path} does not start with a PNG signature")
    if head[12:16] != b"IHDR":
        fail(f"{path} has no IHDR chunk")
    width, height = struct.unpack(">II", head[16:24])
    return width, height


def run():
    if not SOURCE.exists():
        fail("entry.png is missing next to main.py")
    size = SOURCE.stat().st_size
    dims = read_dimensions(SOURCE)
    if dims != WANT:
        fail(f"entry.png is {dims[0]}x{dims[1]}, expected 1024x1024")
    if size > LIMIT_BYTES:
        fail(f"entry.png is {size} bytes, over the 1 MiB cap")
    DEST_DIR.mkdir(parents=True, exist_ok=True)
    DEST.write_bytes(SOURCE.read_bytes())
    out_dims = read_dimensions(DEST)
    out_size = DEST.stat().st_size
    if out_dims != dims or out_size != size:
        fail(f"copy mismatch: wrote {out_dims[0]}x{out_dims[1]} "
             f"({out_size} bytes), source is {dims[0]}x{dims[1]} "
             f"({size} bytes)")
    print(f"Wrote {DEST} ({out_size} bytes, {out_dims[0]}x{out_dims[1]})")
    return 0


if __name__ == "__main__":
    raise SystemExit(run())
