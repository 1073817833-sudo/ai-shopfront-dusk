"""Starjar Corner, No. 27 — an AI-run shopfront selling bottled starlight.

The entry program copies the finished shopfront drawing (600x800 portrait)
to /output/entry.png for the judge. The drawing itself is the entry: a tiny
corner shop at dusk whose arched window is stacked with glowing jars, each
holding one small star, so a passer-by reads what is sold in a single look.
"""

import os
import shutil
import sys

SHOP_NAME = "STARJAR CORNER"
SHOP_NUMBER = 27
IMAGE_NAME = "shopfront.png"
OUTPUT_PATH = "/output/entry.png"


def source_image() -> str:
    """Locate the shopfront drawing beside this program."""
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, IMAGE_NAME)


PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1024 * 1024  # the gate refuses anything over 1 MiB


def check_image(path: str) -> str | None:
    """Return a problem description, or None if the drawing passes the gate."""
    with open(path, "rb") as fh:
        if fh.read(len(PNG_MAGIC)) != PNG_MAGIC:
            return "shopfront image is not a PNG"
    if os.path.getsize(path) > MAX_BYTES:
        return "shopfront image is over the 1 MiB gate"
    return None


def main() -> int:
    src = source_image()
    if not os.path.isfile(src):
        print(f"missing shopfront image: {src}", file=sys.stderr)
        return 1
    problem = check_image(src)
    if problem:
        print(problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    shutil.copyfile(src, OUTPUT_PATH)
    size = os.path.getsize(OUTPUT_PATH)
    print(f"{SHOP_NAME} No. {SHOP_NUMBER}: wrote {OUTPUT_PATH} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
