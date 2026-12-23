#!/usr/bin/env python3
"""Entry for make.fun competition u-luna-dev-cat-crime-scene-wordless-comedy-f642adae.

Draws an original, completely wordless 1024x1024 illustration of a proud cat
beside an overturned flowerpot, using only Pillow. No text anywhere.
Deterministic, no network.
"""
import math
import os
from pathlib import Path

from PIL import Image, ImageDraw

S = 3  # supersampling factor, downscaled at the end


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(coords):
    return [(sc(x), sc(y)) for x, y in coords]


def main() -> None:
    img = Image.new("RGB", (1024 * S, 1024 * S), (226, 234, 222))
    d = ImageDraw.Draw(img, "RGBA")

    # Garden-room wall and floor
    d.rectangle(box(0, 0, 1024, 720), fill=(226, 234, 222))
    d.rectangle(box(0, 720, 1024, 1024), fill=(196, 164, 122))
    d.rectangle(box(0, 720, 1024, 752), fill=(212, 182, 140))
    for x in range(0, 1025, 170):
        d.line(pts([(x, 752), (x - 60, 1024)]), fill=(176, 144, 104), width=sc(5))
    # Round window
    d.ellipse(box(726, 66, 966, 306), fill=(190, 222, 234), outline=(140, 112, 78), width=sc(12))
    d.line(pts([(846, 66), (846, 306)]), fill=(140, 112, 78), width=sc(8))
    d.line(pts([(726, 186), (966, 186)]), fill=(140, 112, 78), width=sc(8))
    d.ellipse(box(886, 96, 940, 150), fill=(255, 214, 110))
    # A surviving plant on a stool, far from the cat (for now)
    d.rectangle(box(84, 470, 244, 494), fill=(140, 112, 78))
    d.line(pts([(104, 494), (92, 640)]), fill=(140, 112, 78), width=sc(12))
    d.line(pts([(224, 494), (236, 640)]), fill=(140, 112, 78), width=sc(12))
    d.polygon(pts([(118, 470), (210, 470), (196, 396), (132, 396)]), fill=(178, 96, 62))
    d.rectangle(box(124, 378, 204, 402), fill=(196, 110, 72))
    for ang in (-70, -35, 0, 35, 70):
        rad = math.radians(ang - 90)
        tip = (164 + 118 * math.cos(rad), 384 + 118 * math.sin(rad))
        d.line(pts([(164, 384), tip]), fill=(74, 138, 84), width=sc(9))
        d.ellipse(box(tip[0] - 30, tip[1] - 20, tip[0] + 30, tip[1] + 20), fill=(96, 164, 104))

    # Striped barrier tape across the top corners (no words, just stripes)
    for (x0, y0, x1, y1) in [(-30, 150, 430, 40), (594, 40, 1054, 150)]:
        d.line(pts([(x0, y0), (x1, y1)]), fill=(250, 204, 64), width=sc(44))
        steps = 9
        for i in range(steps):
            t = i / steps
            cx, cy = x0 + (x1 - x0) * t, y0 + (y1 - y0) * t
            d.line(pts([(cx - 12, cy - 24), (cx + 20, cy + 24)]), fill=(52, 52, 56), width=sc(15))

    ginger = (232, 150, 76)
    dark_ginger = (202, 116, 50)
    cream = (255, 243, 222)

    # Tail held high and proud behind the body
    tail = [(520 + 150 * math.sin(i / 9.0), 880 - i * 34) for i in range(16)]
    d.line(pts(tail), fill=ginger, width=sc(58))
    d.line(pts(tail[-4:]), fill=cream, width=sc(58))

    # Sitting body, chest puffed out
    d.ellipse(box(238, 470, 590, 916), fill=ginger)
    d.ellipse(box(330, 566, 512, 906), fill=cream)
    d.ellipse(box(214, 712, 404, 932), fill=ginger)
    d.ellipse(box(446, 712, 622, 932), fill=ginger)
    # One front leg planted firmly, the other paw raised in triumph
    d.rounded_rectangle(box(356, 664, 418, 910), radius=sc(28), fill=ginger)
    d.ellipse(box(342, 862, 432, 926), fill=cream)
    d.polygon(pts([(486, 640), (620, 470), (678, 522), (548, 700)]), fill=ginger)
    d.ellipse(box(596, 424, 700, 528), fill=cream)
    for tx in (622, 648, 674):
        d.line(pts([(tx, 444), (tx, 478)]), fill=(214, 184, 156), width=sc(6))
    # Soil smudge on the triumphant paw
    d.ellipse(box(610, 478, 676, 522), fill=(96, 66, 40, 200))
    # Body stripes
    for sy in (580, 644, 708):
        d.arc(box(244, sy - 62, 378, sy + 92), start=100, end=212, fill=dark_ginger, width=sc(16))
        d.arc(box(474, sy - 62, 596, sy + 92), start=-32, end=80, fill=dark_ginger, width=sc(16))

    # Ears
    d.polygon(pts([(292, 332), (264, 138), (432, 252)]), fill=ginger)
    d.polygon(pts([(318, 302), (302, 196), (398, 256)]), fill=(244, 182, 168))
    d.polygon(pts([(548, 332), (576, 138), (408, 252)]), fill=ginger)
    d.polygon(pts([(522, 302), (538, 196), (442, 256)]), fill=(244, 182, 168))
    # Head, chin up
    d.ellipse(box(256, 218, 588, 562), fill=ginger)
    d.ellipse(box(336, 404, 508, 558), fill=cream)
    for sx in (374, 422, 470):
        d.line(pts([(sx, 236), (sx, 298)]), fill=dark_ginger, width=sc(14))
    # Smug closed eyes, curved with pride
    d.arc(box(308, 336, 398, 416), start=200, end=340, fill=(84, 54, 32), width=sc(13))
    d.arc(box(446, 336, 536, 416), start=200, end=340, fill=(84, 54, 32), width=sc(13))
    # Nose and very pleased mouth
    d.polygon(pts([(402, 456), (442, 456), (422, 480)]), fill=(232, 130, 146))
    d.arc(box(378, 458, 422, 512), start=10, end=110, fill=(120, 72, 40), width=sc(7))
    d.arc(box(422, 458, 466, 512), start=70, end=170, fill=(120, 72, 40), width=sc(7))
    for wy, tilt in ((446, -18), (474, 0), (502, 18)):
        d.line(pts([(356, wy), (226, wy + tilt)]), fill=(252, 252, 248), width=sc(5))
        d.line(pts([(488, wy), (618, wy + tilt)]), fill=(252, 252, 248), width=sc(5))
    d.ellipse(box(292, 448, 364, 492), fill=(244, 168, 140, 160))
    d.ellipse(box(480, 448, 552, 492), fill=(244, 168, 140, 160))
    # A leaf stuck on the head, worn like a trophy
    d.ellipse(box(452, 168, 552, 228), fill=(96, 164, 104))
    d.line(pts([(458, 222), (546, 174)]), fill=(74, 138, 84), width=sc(6))

    # The fallen flowerpot on its side
    # Spilled soil
    soil = []
    for i in range(40):
        a = i / 40 * 2 * math.pi
        r = 1 + 0.24 * math.sin(a * 3 + 0.6) + 0.1 * math.cos(a * 6)
        soil.append((800 + 190 * r * math.cos(a), 918 + 58 * r * math.sin(a)))
    d.polygon(pts(soil), fill=(92, 62, 38))
    d.polygon(pts([(x * 0.97 + 800 * 0.03, y * 0.96 + 918 * 0.04) for x, y in soil]), fill=(112, 78, 48))
    for sx, sy, sr in [(690, 896, 12), (740, 946, 9), (902, 884, 11), (950, 928, 8), (812, 958, 10)]:
        d.ellipse(box(sx - sr, sy - sr, sx + sr, sy + sr), fill=(74, 48, 28))
    # Pawprints leading from the pot to the cat
    for px, py, ps in [(612, 940, 1.0), (556, 972, 0.9), (664, 978, 0.85)]:
        d.ellipse(box(px - 20 * ps, py - 15 * ps, px + 20 * ps, py + 15 * ps), fill=(92, 62, 38))
        for ox, oy in [(-24, -20), (-8, -28), (10, -28), (26, -18)]:
            d.ellipse(box(px + ox * ps - 8 * ps, py + oy * ps - 10 * ps,
                          px + ox * ps + 8 * ps, py + oy * ps + 10 * ps), fill=(92, 62, 38))
    # Pot body lying sideways, rim toward the cat
    d.polygon(pts([(724, 700), (928, 656), (956, 862), (752, 910)]), fill=(190, 102, 64))
    d.polygon(pts([(724, 700), (928, 656), (938, 716), (734, 762)]), fill=(208, 122, 78))
    d.ellipse(box(656, 676, 792, 934), fill=(214, 128, 84), outline=(158, 80, 48), width=sc(8))
    d.ellipse(box(684, 706, 764, 904), fill=(92, 62, 38))
    d.ellipse(box(700, 738, 748, 872), fill=(112, 78, 48))
    # Crack on the pot
    crack = [(852, 690), (832, 742), (864, 786), (840, 842)]
    d.line(pts(crack), fill=(120, 62, 38), width=sc(7))
    # The plant sprawled out of the pot, leaves everywhere
    for ang, length in [(-160, 170), (-125, 200), (-95, 150), (165, 140), (-55, 120)]:
        rad = math.radians(ang)
        tip = (716 + length * math.cos(rad), 800 + length * math.sin(rad) * 0.72)
        d.line(pts([(716, 800), tip]), fill=(74, 138, 84), width=sc(10))
        d.ellipse(box(tip[0] - 38, tip[1] - 24, tip[0] + 38, tip[1] + 24), fill=(96, 164, 104))
        d.line(pts([(tip[0] - 32, tip[1]), (tip[0] + 32, tip[1])]), fill=(74, 138, 84), width=sc(5))
    # One brave little flower still blooming in the wreckage
    fx, fy = 560, 668
    for i in range(6):
        a = i / 6 * 2 * math.pi
        px, py = fx + 34 * math.cos(a), fy + 34 * math.sin(a)
        d.ellipse(box(px - 24, py - 24, px + 24, py + 24), fill=(244, 150, 178))
    d.ellipse(box(fx - 20, fy - 20, fx + 20, fy + 20), fill=(250, 204, 84))

    # Evidence cones (plain, no markings)
    for cx, cy, cs in [(648, 846, 1.0), (972, 952, 0.8)]:
        d.polygon(pts([(cx, cy - 74 * cs), (cx - 38 * cs, cy + 26 * cs), (cx + 38 * cs, cy + 26 * cs)]),
                  fill=(240, 122, 52))
        d.polygon(pts([(cx - 22 * cs, cy - 16 * cs), (cx + 22 * cs, cy - 16 * cs),
                       (cx + 30 * cs, cy + 8 * cs), (cx - 30 * cs, cy + 8 * cs)]), fill=(252, 248, 238))
        d.rectangle(box(cx - 48 * cs, cy + 24 * cs, cx + 48 * cs, cy + 40 * cs), fill=(216, 102, 42))

    img = img.resize((1024, 1024), Image.LANCZOS)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    img.save(out_dir / "entry.png", format="PNG", optimize=True)


if __name__ == "__main__":
    main()
