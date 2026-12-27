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


def main() -> int:
    src = source_image()
    if not os.path.isfile(src):
        print(f"missing shopfront image: {src}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    shutil.copyfile(src, OUTPUT_PATH)
    size = os.path.getsize(OUTPUT_PATH)
    print(f"{SHOP_NAME} No. {SHOP_NUMBER}: wrote {OUTPUT_PATH} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
