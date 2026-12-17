#!/usr/bin/env python3
"""Draw a tiny proud robot baker holding a comically leaning sourdough loaf.

Rendered at 2x with Pillow, downscaled to a 1024x1024 entry.png.
No text, no clutter: warm kitchen, one robot, one very tilted loaf.
"""
import math
import os
import random

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor
W = H = 1024 * S

# Palette: warm bakery cream, terracotta, sage robot, golden crust.
CREAM = (252, 238, 214)
CREAM_D = (244, 222, 186)
WALL_SHADOW = (238, 205, 164)
TILE = (232, 178, 138)
TILE_LINE = (214, 152, 112)
WOOD = (168, 108, 66)
WOOD_D = (138, 84, 48)
WOOD_L = (196, 138, 90)
SAGE = (126, 184, 164)
SAGE_D = (88, 148, 128)
SAGE_L = (172, 216, 198)
METAL = (214, 224, 220)
INK = (62, 48, 44)
CRUST = (206, 132, 58)
CRUST_D = (164, 94, 38)
CRUST_L = (238, 176, 96)
CRUMB = (250, 226, 178)
FLOUR = (255, 252, 244)
BLUSH = (244, 150, 138)
RED = (208, 84, 70)


def sc(v):
    return int(round(v * S))


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(coords):
    return [(sc(x), sc(y)) for x, y in coords]


def ellipse(d, x0, y0, x1, y1, **kw):
    d.ellipse(box(x0, y0, x1, y1), **kw)


def rrect(d, x0, y0, x1, y1, r, **kw):
    d.rounded_rectangle(box(x0, y0, x1, y1), radius=sc(r), **kw)


def line(d, coords, fill, width):
    d.line(pts(coords), fill=fill, width=sc(width), joint="curve")


def poly(d, coords, **kw):
    d.polygon(pts(coords), **kw)


def arc(d, x0, y0, x1, y1, a0, a1, fill, width):
    d.arc(box(x0, y0, x1, y1), a0, a1, fill=fill, width=sc(width))


def soft_shadow(base, cx, cy, rx, ry, alpha=70):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=(90, 55, 30, alpha))
    base.alpha_composite(layer.filter(ImageFilter.GaussianBlur(sc(14))))


def background(img):
    d = ImageDraw.Draw(img)
    # Warm wall with a gentle vertical gradient.
    strip = Image.new("RGB", (1, 256))
    for y in range(256):
        t = y / 255
        strip.putpixel((0, y), tuple(
            int(CREAM[i] + (CREAM_D[i] - CREAM[i]) * t) for i in range(3)))
    img.paste(strip.resize((W, H)), (0, 0))
    d = ImageDraw.Draw(img)
    # Soft window light from upper left.
    light = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ld = ImageDraw.Draw(light)
    ld.polygon(pts([(40, 0), (430, 0), (760, 1024), (180, 1024)]),
               fill=(255, 246, 210, 52))
    img.alpha_composite(light.filter(ImageFilter.GaussianBlur(sc(40))))
    d = ImageDraw.Draw(img)
    # Arched window, simple, upper left.
    rrect(d, 86, 84, 330, 420, 110, fill=(255, 248, 224), outline=TILE_LINE, width=sc(10))
    line(d, [(208, 96), (208, 408)], TILE_LINE, 8)
    line(d, [(96, 262), (320, 262)], TILE_LINE, 8)
    ellipse(d, 128, 128, 190, 190, fill=(255, 214, 120))  # sun
    # A few terracotta tiles low on the wall, kept sparse.
    for row, yy in enumerate((560, 636)):
        offset = 60 if row else 0
        for xx in range(-40 + offset, 1024, 152):
            rrect(d, xx, yy, xx + 138, yy + 64, 10, fill=TILE, outline=TILE_LINE, width=sc(4))
    # Hanging utensil silhouettes, right side, minimal.
    line(d, [(856, 120), (856, 210)], WOOD_D, 9)
    ellipse(d, 822, 206, 890, 292, fill=METAL, outline=SAGE_D, width=sc(6))
    line(d, [(946, 120), (946, 196)], WOOD_D, 9)
    rrect(d, 922, 192, 970, 300, 16, fill=WOOD_L, outline=WOOD_D, width=sc(6))
    # Counter top + front.
    d.rectangle(box(0, 756, 1024, 1024), fill=WOOD)
    d.rectangle(box(0, 756, 1024, 788), fill=WOOD_L)
    for yy in (838, 916):
        line(d, [(0, yy), (1024, yy)], WOOD_D, 5)
    # Cabinet doors on the counter front so the lower frame is not empty.
    for cx0 in (70, 382, 694):
        rrect(d, cx0, 824, cx0 + 262, 976, 18, outline=WOOD_D, width=sc(6))
        rrect(d, cx0 + 24, 846, cx0 + 238, 954, 12, outline=(150, 94, 54), width=sc(4))
        ellipse(d, cx0 + 222, 892, cx0 + 242, 912, fill=(255, 214, 120),
                outline=WOOD_D, width=sc(3))
    rng = random.Random(7)
    for _ in range(26):  # faint wood grain
        x = rng.uniform(0, 980)
        y = rng.uniform(800, 1000)
        line(d, [(x, y), (x + rng.uniform(30, 90), y + rng.uniform(-3, 3))],
             (152, 96, 56), 3)


def loaf_and_board(img):
    d = ImageDraw.Draw(img)
    soft_shadow(img, 665, 762, 330, 30, 64)
    d = ImageDraw.Draw(img)
    # Tilted serving board: left end lifted, right end dipping.
    poly(d, [(385, 478), (945, 612), (938, 644), (378, 512)],
         fill=WOOD_L, outline=WOOD_D)
    line(d, [(392, 496), (938, 626)], WOOD, 6)
    ellipse(d, 404, 486, 438, 516, fill=CREAM_D, outline=WOOD_D, width=sc(5))
    # Loaf drawn on its own layer, flattened base, then rotated clockwise
    # so its nose dips toward the board's low end, mid-slide.
    lw, lh = sc(620), sc(380)
    layer = Image.new("RGBA", (lw, lh), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)

    def lbox(x0, y0, x1, y1):
        return [sc(x0), sc(y0), sc(x1), sc(y1)]

    ld.ellipse(lbox(20, 30, 600, 360), fill=CRUST, outline=CRUST_D, width=sc(7))
    ld.rectangle(lbox(20, 318, 600, 380), fill=(0, 0, 0, 0))
    # Re-clip: erase below the flat base with a mask.
    mask = Image.new("L", (lw, lh), 0)
    md = ImageDraw.Draw(mask)
    md.ellipse(lbox(20, 30, 600, 360), fill=255)
    md.rectangle(lbox(0, 322, 620, 380), fill=0)
    layer.putalpha(mask)
    ld = ImageDraw.Draw(layer)
    ld.line([(sc(60), sc(320)), (sc(560), sc(320))], fill=CRUST_D, width=sc(7))
    # Golden top sheen.
    ld.arc(lbox(70, 52, 550, 300), 180, 330, fill=CRUST_L, width=sc(26))
    # Scoring slashes opening to pale crumb.
    for i, cx in enumerate((170, 300, 430)):
        cy = 132 + (18 if i == 1 else 0)
        # Curved leaf-shaped score opening, not a flat diamond.
        leaf = [(cx - 66, cy + 14), (cx - 30, cy - 14), (cx + 18, cy - 24),
                (cx + 68, cy - 12), (cx + 30, cy + 16), (cx - 18, cy + 26)]
        ld.polygon([(sc(x), sc(y)) for x, y in leaf], fill=CRUMB, outline=CRUST_D)
        ld.line([(sc(cx - 48), sc(cy + 10)), (sc(cx), sc(cy - 6)),
                 (sc(cx + 50), sc(cy - 10))], fill=CRUST_L, width=sc(8))
        ld.arc(lbox(cx - 66, cy - 30, cx + 68, cy + 34), 190, 330,
               fill=CRUST_D, width=sc(6))
    # Flour dusting across the crust.
    rng = random.Random(11)
    for _ in range(46):
        x = rng.uniform(90, 530)
        y = rng.uniform(58, 190) + abs(x - 310) * 0.16
        r = rng.uniform(4, 13)
        ld.ellipse(lbox(x - r, y - r * 0.55, x + r, y + r * 0.55),
                   fill=(255, 250, 236, 205))
    rotated = layer.rotate(-15, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(rotated, (sc(685) - rotated.width // 2,
                                  sc(402) - rotated.height // 2))
    d = ImageDraw.Draw(img)
    # Steam curls rising off the warm loaf.
    for x, y, hgt in ((560, 252, 86), (668, 226, 104), (776, 258, 78)):
        pts_steam = [(x + 20 * math.sin(t * 2.6), y - t * hgt)
                     for t in (i / 24 for i in range(25))]
        line(d, pts_steam, (255, 255, 255), 11)
        line(d, pts_steam, (226, 214, 198), 4)


def robot(img):
    d = ImageDraw.Draw(img)
    soft_shadow(img, 345, 766, 190, 24, 78)
    d = ImageDraw.Draw(img)
    # Legs: left planted, right on tiptoe, body leaning back (left) against
    # the loaf's weight. Feet on the counter at y=756.
    line(d, [(318, 690), (300, 742)], SAGE_D, 34)
    line(d, [(392, 690), (428, 730)], SAGE_D, 34)
    rrect(d, 252, 736, 348, 762, 13, fill=RED, outline=INK, width=sc(5))
    poly(d, [(402, 716), (438, 724), (474, 754), (470, 764), (428, 762),
             (414, 740)], fill=RED, outline=INK)  # tiptoe shoe, heel raised
    line(d, [(428, 726), (452, 748)], (255, 200, 190), 6)
    # Body, shifted left of the feet for the counter-lean.
    rrect(d, 222, 596, 452, 716, 46, fill=SAGE, outline=INK, width=sc(6))
    rrect(d, 268, 626, 408, 700, 30, fill=SAGE_L, outline=SAGE_D, width=sc(5))
    # Glowing heart on the chest.
    hx, hy = 338, 656
    ellipse(d, hx - 30, hy - 24, hx - 2, hy + 6, fill=RED)
    ellipse(d, hx + 2, hy - 24, hx + 30, hy + 6, fill=RED)
    poly(d, [(hx - 28, hy - 4), (hx + 28, hy - 4), (hx, hy + 34)], fill=RED)
    for bx in (292, 384):
        ellipse(d, bx - 8, 636, bx + 8, 652, fill=(255, 214, 120), outline=INK, width=sc(3))
    # Head, leaning furthest left, proud face.
    ellipse(d, 150, 486, 196, 552, fill=SAGE_D, outline=INK, width=sc(5))  # ear dials
    ellipse(d, 458, 486, 504, 552, fill=SAGE_D, outline=INK, width=sc(5))
    ellipse(d, 162, 504, 184, 534, fill=(255, 214, 120))
    ellipse(d, 470, 504, 492, 534, fill=(255, 214, 120))
    rrect(d, 182, 408, 472, 628, 78, fill=SAGE, outline=INK, width=sc(6))
    rrect(d, 214, 440, 440, 596, 58, fill=(255, 248, 232), outline=SAGE_D, width=sc(5))
    # Proud closed happy eyes (upturned arcs) + raised brows.
    arc(d, 252, 492, 316, 548, 200, 340, INK, 11)
    arc(d, 348, 492, 412, 548, 200, 340, INK, 11)
    arc(d, 258, 466, 310, 500, 210, 330, INK, 7)
    arc(d, 354, 466, 406, 500, 210, 330, INK, 7)
    # Open delighted smile.
    d.pieslice(box(296, 528, 368, 592), 15, 165, fill=(146, 64, 54), outline=INK, width=sc(5))
    ellipse(d, 314, 560, 352, 584, fill=(240, 130, 128))
    ellipse(d, 238, 536, 292, 570, fill=BLUSH)   # blush
    ellipse(d, 378, 536, 432, 570, fill=BLUSH)
    # Flour smudges: cheek, chin, shoulder.
    rng = random.Random(23)
    for cx, cy, spread in ((250, 560, 26), (420, 578, 20), (262, 640, 30), (430, 470, 18)):
        for _ in range(9):
            x = cx + rng.uniform(-spread, spread)
            y = cy + rng.uniform(-spread * 0.5, spread * 0.5)
            r = rng.uniform(4, 11)
            ellipse(d, x - r, y - r * 0.6, x + r, y + r * 0.6, fill=FLOUR)
    # Chef hat sliding sideways off the head, band dipping over one brow.
    hat = Image.new("RGBA", (sc(360), sc(260)), (0, 0, 0, 0))
    hd = ImageDraw.Draw(hat)
    for cx, cy, rx, ry in ((110, 108, 78, 62), (185, 76, 88, 72), (262, 106, 76, 60)):
        hd.ellipse([sc(cx - rx), sc(cy - ry), sc(cx + rx), sc(cy + ry)],
                   fill=FLOUR, outline=(216, 202, 184), width=sc(5))
    hd.rounded_rectangle([sc(52), sc(140), sc(322), sc(202)], radius=sc(26),
                         fill=(255, 255, 255), outline=(216, 202, 184), width=sc(5))
    hd.line([(sc(70), sc(196)), (sc(304), sc(196))], fill=(232, 220, 202), width=sc(6))
    hat = hat.rotate(17, resample=Image.BICUBIC, expand=True)
    img.alpha_composite(hat, (sc(300) - hat.width // 2, sc(408) - hat.height // 2))
    d = ImageDraw.Draw(img)
    # One flour puff escaping where the board strains.
    for cx, cy, r in ((452, 452, 20), (486, 436, 15), (424, 432, 13)):
        ellipse(d, cx - r, cy - r * 0.7, cx + r, cy + r * 0.7, fill=FLOUR)
    # Arms drawn last so both read clearly: one stretched long under the
    # dipping board (waiter-style, one proud hand), the other flung back
    # for balance against the counter-lean.
    line(d, [(252, 628), (176, 664), (128, 628)], SAGE_D, 32)
    ellipse(d, 98, 600, 158, 648, fill=METAL, outline=INK, width=sc(5))
    for fx in (-14, 0, 14):
        line(d, [(128 + fx, 606), (128 + fx, 622)], INK, 4)
    line(d, [(432, 634), (518, 570), (598, 550)], SAGE_D, 32)
    for hx, hy in ((606, 544),):
        ellipse(d, hx - 30, hy - 24, hx + 30, hy + 24, fill=METAL,
                outline=INK, width=sc(5))
        for fx in (-16, 0, 16):
            line(d, [(hx + fx, hy - 20), (hx + fx, hy - 2)], INK, 4)


def flour_trail(img):
    d = ImageDraw.Draw(img)
    rng = random.Random(31)
    # Little flour footprints trailing across the counter to the robot.
    steps = [(70, 764, -8), (150, 772, 6), (96, 786, -6), (182, 792, 8)]
    for x, y, ang in steps:
        fp = Image.new("RGBA", (sc(76), sc(26)), (0, 0, 0, 0))
        fd = ImageDraw.Draw(fp)
        fd.ellipse([sc(8), sc(6), sc(52), sc(22)], fill=(255, 252, 244, 200))
        fd.ellipse([sc(54), sc(9), sc(68), sc(19)], fill=(255, 252, 244, 170))
        fp = fp.rotate(ang, resample=Image.BICUBIC, expand=True)
        img.alpha_composite(fp, (sc(x), sc(y)))
    d = ImageDraw.Draw(img)
    # Dusting of flour where the loaf was shaped, under the board's dip.
    for _ in range(60):
        x = rng.gauss(790, 120)
        y = rng.gauss(742, 16)
        r = rng.uniform(3, 9)
        ellipse(d, x - r, y - r * 0.45, x + r, y + r * 0.45,
                fill=(255, 252, 244))
    # Small flour pile with a scoop dip, far right, kept tiny.
    poly(d, [(884, 758), (934, 712), (984, 758)], fill=FLOUR, outline=(226, 214, 196))
    ellipse(d, 918, 716, 952, 736, fill=(240, 230, 212))


def main():
    img = Image.new("RGBA", (W, H), CREAM + (255,))
    background(img)
    flour_trail(img)
    loaf_and_board(img)
    robot(img)
    out = img.convert("RGB").resize((1024, 1024), Image.LANCZOS)
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.png")
    out.save(path, optimize=True)
    print(path, out.size, os.path.getsize(path))


if __name__ == "__main__":
    main()

