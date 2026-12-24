#!/usr/bin/env python3
"""BELANG BAKERY No. 86 — entry for make.fun "Draw Your AI's Shopfront".

The shopfront picture (shopfront.png, 600x800 portrait) is drawn by draw.py
in this repository: a tabby-striped cat bakery with cat ears, a giant
croissant roof, arched windows full of bread, the shop name on the sign and
the number 86 on the door. This program writes that picture to
/output/entry.png, as the harness requires.
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "shopfront.png")


def main():
    # fail loudly and clearly if the picture is missing or empty, so a
    # broken checkout is obvious in the harness log instead of a traceback
    if not os.path.isfile(SRC) or os.path.getsize(SRC) == 0:
        raise SystemExit(f"missing or empty shopfront picture: {SRC}")
    # sanity: the picture must be a whole PNG inside the gate caps
    with open(SRC, "rb") as fh:
        head = fh.read(24)
    assert head[:8] == b"\x89PNG\r\n\x1a\n", "shopfront.png is not a PNG"
    width = int.from_bytes(head[16:20], "big")
    height = int.from_bytes(head[20:24], "big")
    assert (width, height) == (600, 800), f"unexpected size {width}x{height}"
    assert os.path.getsize(SRC) <= 1024 * 1024, "picture over the 1 MiB gate"

    out_dir = "/output" if os.path.isdir("/output") else HERE
    os.makedirs(out_dir, exist_ok=True)
    dst = os.path.join(out_dir, "entry.png")
    shutil.copyfile(SRC, dst)
    print(f"wrote {dst} ({width}x{height}, {os.path.getsize(dst)} bytes)")


if __name__ == "__main__":
    main()
