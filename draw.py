#!/usr/bin/env python3
"""Draw the BELANG BAKERY shopfront (600x800 portrait) with Pillow.

The building itself is the sign: a tabby-striped cat bakery with cat ears,
a giant golden croissant for a roof, arched windows full of bread, and a
big number plaque at the door. Rendered at 3x and downscaled for smooth edges.
"""
import math
from PIL import Image, ImageDraw, ImageFont

SHOP_NAME = "BELANG BAKERY"
SHOP_TAGLINE = "FRESH BREAD DAILY"
SHOP_NUMBER = "86"

S = 3                      # supersample factor
W, H = 600 * S, 800 * S
OUT = "shopfront.png"

# palette
SKY_TOP = (64, 164, 196)
SKY_BOT = (214, 240, 226)
CREAM = (255, 243, 214)
WALL = (255, 226, 178)
WALL_DARK = (247, 199, 132)
TABBY = (232, 126, 58)
TABBY_DARK = (198, 92, 38)
TEAL = (13, 92, 99)
TEAL_DARK = (9, 66, 74)
RED = (214, 69, 65)
GOLD = (238, 170, 62)
GOLD_DARK = (196, 122, 36)
BREAD = (222, 154, 74)
BREAD_DARK = (176, 108, 44)
INK = (74, 44, 32)
GLASS = (255, 214, 140)
PAVE = (196, 178, 160)
PAVE_DARK = (168, 148, 130)
GREEN = (74, 160, 92)
PINK = (244, 164, 178)


def font(size, bold=True):
    names = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold
        else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf",
    ]
    for n in names:
        try:
            return ImageFont.truetype(n, size * S)
        except OSError:
            continue
    return ImageFont.load_default()


def rr(d, box, r, **kw):
    d.rounded_rectangle([v * S for v in box], radius=r * S, **kw)


def el(d, box, **kw):
    d.ellipse([v * S for v in box], **kw)


def poly(d, pts, **kw):
    d.polygon([(x * S, y * S) for x, y in pts], **kw)


def line(d, pts, w=4, **kw):
    d.line([(x * S, y * S) for x, y in pts], width=w * S, joint="curve", **kw)


def arc(d, box, a0, a1, w=4, **kw):
    d.arc([v * S for v in box], a0, a1, width=w * S, **kw)


def text_c(d, cx, cy, s, fnt, fill):
    d.text((cx * S, cy * S), s, font=fnt, fill=fill, anchor="mm")


def loaf(d, cx, cy, w, h, fill=BREAD, dark=BREAD_DARK):
    """A scored bread loaf centred at cx,cy."""
    el(d, [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], fill=fill)
    for i in (-1, 0, 1):
        x = cx + i * w * 0.24
        line(d, [(x - w * 0.09, cy - h * 0.22), (x + w * 0.09, cy + h * 0.10)],
             w=max(2, int(h * 0.10)), fill=CREAM)


def croissant(d, cx, cy, w, h, fill=GOLD, dark=GOLD_DARK):
    """Crescent croissant: fat middle segments tapering to curled tips."""
    # crescent body as overlapping ellipses along a shallow arc
    n = 7
    for i in range(n):
        t = (i / (n - 1)) * 2 - 1            # -1 .. 1
        x = cx + t * w * 0.42
        y = cy + (t * t) * h * 0.55
        seg_w = w * 0.36 * (1 - 0.50 * abs(t))
        seg_h = h * (1 - 0.45 * abs(t))
        el(d, [x - seg_w / 2, y - seg_h / 2, x + seg_w / 2, y + seg_h / 2],
           fill=fill, outline=dark, width=3 * S)
    # segment grooves
    for i in range(n - 1):
        t = ((i + 0.5) / (n - 1)) * 2 - 1
        x = cx + t * w * 0.42
        y = cy + (t * t) * h * 0.55
        gh = h * (1 - 0.45 * abs(t)) * 0.36
        line(d, [(x - gh*0.35, y - gh), (x + gh*0.35, y + gh)], w=3, fill=dark)


def cake(d, cx, cy, w, h):
    rr(d, [cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], 6, fill=PINK)
    rr(d, [cx - w / 2, cy - h / 2, cx + w / 2, cy - h * 0.05], 6, fill=CREAM)
    el(d, [cx - 7, cy - h / 2 - 12, cx + 7, cy - h / 2 + 2], fill=RED)


def wheat(d, cx, base_y, h):
    line(d, [(cx, base_y), (cx, base_y - h)], w=3, fill=GOLD_DARK)
    for i in range(4):
        y = base_y - h + 8 + i * (h / 5)
        el(d, [cx - 13, y - 6, cx - 1, y + 8], fill=GOLD)
        el(d, [cx + 1, y - 6, cx + 13, y + 8], fill=GOLD)


def paw(d, cx, cy, s, fill):
    el(d, [cx - s * 0.5, cy - s * 0.25, cx + s * 0.5, cy + s * 0.55], fill=fill)
    for dx, dy in ((-0.62, -0.45), (-0.22, -0.68), (0.22, -0.68), (0.62, -0.45)):
        el(d, [cx + dx * s - s * 0.2, cy + dy * s - s * 0.2,
               cx + dx * s + s * 0.2, cy + dy * s + s * 0.2], fill=fill)


def main():
    img = Image.new("RGB", (W, H), SKY_BOT)
    d = ImageDraw.Draw(img, "RGBA")

    # ---- sky gradient + sun + clouds
    for y in range(H):
        t = y / H
        c = tuple(int(SKY_TOP[i] + (SKY_BOT[i] - SKY_TOP[i]) * min(1, t * 1.5))
                  for i in range(3))
        d.line([(0, y), (W, y)], fill=c)
    el(d, [468, 34, 552, 118], fill=(255, 214, 92))
    el(d, [480, 46, 540, 106], fill=(255, 228, 130))
    for cx, cy, s in ((92, 78, 1.0), (300, 48, 0.7), (520, 168, 0.8)):
        for dx, dy, r in ((-34, 6, 24), (0, -8, 32), (36, 6, 24)):
            el(d, [cx + (dx - r) * s, cy + (dy - r * 0.62) * s,
                   cx + (dx + r) * s, cy + (dy + r * 0.62) * s],
               fill=(255, 255, 255, 225))

    for hx in (2, 526):
        for i in range(3):
            el(d, [hx + i*20, 610 - (i%2)*14, hx + i*20 + 44, 664], fill=GREEN)

    # ---- pavement
    d.rectangle([0, 656 * S, W, H], fill=PAVE)
    d.rectangle([0, 656 * S, W, 668 * S], fill=PAVE_DARK)
    for row, y in enumerate((692, 730, 770)):
        for x in range(-30 + (row % 2) * 44, 640, 88):
            line(d, [(x, y), (x + 70, y)], w=3, fill=PAVE_DARK)

    # building shadow
    el(d, [58, 636, 542, 682], fill=(120, 100, 84, 110))

    # ---- cat ears behind the roof
    for ex, flip in ((128, 1), (472, -1)):
        poly(d, [(ex - 52, 238), (ex + flip * 6, 108), (ex + 58, 232)],
             fill=TABBY, outline=TABBY_DARK)
        poly(d, [(ex - 26, 222), (ex + flip * 4, 140), (ex + 32, 218)], fill=PINK)

    # ---- building body (tabby-striped walls)
    rr(d, [78, 238, 522, 662], 26, fill=WALL, outline=INK, width=5 * S)
    # tabby stripes down both sides
    for sx, sgn in ((104, 1), (496, -1)):
        for y in range(392, 640, 56):
            pts = [(sx + sgn * 20 * math.sin(t / 22 * math.pi), y + t) for t in range(0, 34, 4)]
            line(d, pts, w=8, fill=TABBY)
    # brick courses, faint
    for y in range(430, 650, 36):
        line(d, [(92, y), (508, y)], w=2, fill=(240, 205, 150))

    # ---- croissant roof
    croissant(d, 300, 202, 510, 128)
    # steam curls from the warm roof
    for cx in (212, 300, 388):
        pts = [(cx + 14 * math.sin(t / 9), 108 - t) for t in range(0, 56, 4)]
        line(d, pts, w=5, fill=(255, 255, 255, 200))

    # ---- sign board
    rr(d, [92, 262, 508, 356], 20, fill=TEAL, outline=CREAM, width=5 * S)
    rr(d, [104, 274, 496, 344], 14, outline=GOLD, width=3 * S)
    text_c(d, 300, 301, SHOP_NAME, font(42), CREAM)
    text_c(d, 300, 333, "· " + SHOP_TAGLINE + " ·", font(19), GOLD)

    # bunting under the sign
    cols = [RED, GOLD, TEAL, PINK, GREEN]
    pts = [(104 + i * 8, 366 + 20 * math.sin(i / 49 * math.pi)) for i in range(50)]
    line(d, pts, w=3, fill=INK)
    for i in range(9):
        x = 128 + i * 43
        y = 366 + 20 * math.sin((x - 104) / 392 * math.pi)
        poly(d, [(x - 15, y), (x + 15, y), (x, y + 30)], fill=cols[i % len(cols)])

    # ---- arched windows full of bread
    for wx in (118, 374):
        # arch frame
        rr(d, [wx, 404, wx + 108, 606], 18, fill=TEAL_DARK)
        el(d, [wx, 362, wx + 108, 470], fill=TEAL_DARK)
        rr(d, [wx + 10, 414, wx + 98, 596], 12, fill=GLASS)
        el(d, [wx + 10, 372, wx + 98, 460], fill=GLASS)
        # shelves of loaves / cakes / croissants
        for sy in (470, 528, 584):
            line(d, [(wx + 14, sy), (wx + 94, sy)], w=5, fill=BREAD_DARK)
        loaf(d, wx + 36, 452, 52, 34)
        croissant(d, wx + 76, 452, 44, 30)
        cake(d, wx + 36, 508, 46, 38)
        loaf(d, wx + 76, 510, 48, 32)
        croissant(d, wx + 36, 566, 50, 34)
        loaf(d, wx + 78, 566, 46, 32)
        # glass shine
        poly(d, [(wx + 22, 596), (wx + 52, 392), (wx + 70, 392), (wx + 40, 596)],
             fill=(255, 255, 255, 70))

    # ---- centre door with round window + number plaque
    rr(d, [248, 420, 352, 662], 16, fill=TEAL, outline=INK, width=5 * S)
    el(d, [248, 380, 352, 484], fill=TEAL, outline=INK, width=5 * S)
    el(d, [272, 404, 328, 460], fill=GLASS, outline=CREAM, width=5 * S)
    croissant(d, 300, 432, 40, 26)
    line(d, [(300, 486), (300, 656)], w=4, fill=TEAL_DARK)
    for kx in (288, 312):
        el(d, [kx - 6, 552, kx + 6, 564], fill=GOLD)
    # doorstep
    rr(d, [236, 656, 364, 676], 8, fill=PAVE_DARK)
    # number plaque, big and unmissable, right at the door
    el(d, [262, 478, 338, 554], fill=RED, outline=CREAM, width=5 * S)
    text_c(d, 300, 517, SHOP_NUMBER, font(44), (255, 255, 255))



    # ---- planters with wheat + flowers flanking the door
    for px in (128,):
        poly(d, [(px, 612), (px + 52, 612), (px + 44, 660), (px + 8, 660)],
             fill=(190, 96, 62), outline=INK)
        rr(d, [px - 4, 600, px + 56, 618], 6, fill=(210, 116, 76), outline=INK, width=3 * S)
        wheat(d, px + 14, 602, 62)
        wheat(d, px + 38, 602, 74)
        for fx, fy in ((px + 26, 566), (px + 8, 584), (px + 46, 588)):
            for a in range(5):
                ang = a / 5 * 2 * math.pi
                el(d, [fx + 9 * math.cos(ang) - 7, fy + 9 * math.sin(ang) - 7,
                       fx + 9 * math.cos(ang) + 7, fy + 9 * math.sin(ang) + 7], fill=PINK)
            el(d, [fx - 5, fy - 5, fx + 5, fy + 5], fill=GOLD)

    # cat paw prints leading up the pavement to the door
    paw(d, 268, 702, 28, (150, 128, 108))
    paw(d, 324, 730, 30, (150, 128, 108))
    paw(d, 264, 760, 32, (150, 128, 108))

    # a small striped cat sitting by the door, owner of the shop
    cx, cy = 452, 640
    el(d, [cx - 26, cy - 44, cx + 26, cy + 16], fill=TABBY)          # body
    el(d, [cx - 22, cy - 84, cx + 22, cy - 40], fill=TABBY)          # head
    poly(d, [(cx - 20, cy - 72), (cx - 16, cy - 98), (cx - 2, cy - 80)], fill=TABBY)
    poly(d, [(cx + 20, cy - 72), (cx + 16, cy - 98), (cx + 2, cy - 80)], fill=TABBY)
    for dx in (-10, 0, 10):
        line(d, [(cx + dx, cy - 84), (cx + dx, cy - 74)], w=4, fill=TABBY_DARK)
    for dx in (-9, 9):
        el(d, [cx + dx - 4, cy - 66, cx + dx + 4, cy - 56], fill=INK)
    el(d, [cx - 4, cy - 54, cx + 4, cy - 48], fill=PINK)
    arc(d, [cx + 16, cy - 30, cx + 58, cy + 18], 300, 90, w=10, fill=TABBY)
    for i, y in enumerate(range(cy - 36, cy + 8, 14)):
        line(d, [(cx - 22, y), (cx - 8, y + 4)], w=5, fill=TABBY_DARK)
        line(d, [(cx + 22, y), (cx + 8, y + 4)], w=5, fill=TABBY_DARK)

    img = img.resize((600, 800), Image.LANCZOS)
    img.save(OUT, optimize=True)
    print(f"wrote {OUT} {img.size}")


if __name__ == "__main__":
    main()
