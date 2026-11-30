"""Paint the cutest cat picture, three ways, with Pillow alone.

This module draws three kitten scenes (vA, vB, vC) as pure code: no
photos, no network, no clock, no dice. The same module always emits
the same PNG bytes, so the chosen picture is reproducible anywhere.
Run:  python3 gen.py    -> paints variants/vA/entry.png and friends.
      python3 main.py   -> paints only the chosen scene to the output dir.
"""
import hashlib  # digests, so the build log can prove a picture is unchanged
import os  # paths beside this file
from PIL import Image, ImageDraw  # the only drawing dependency

CANVAS = 1024  # square canvas, one edge in pixels
VARIANT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "variants")

# ---- paints on the palette -------------------------------------------------
CREAM_BG = (255, 244, 214)
PEACH_BG = (255, 214, 178)
PINK_SOFT = (255, 183, 197)
ROSE_DEEP = (244, 143, 177)
GINGER = (245, 158, 66)
GINGER_DARK = (224, 122, 40)
SNOW = (255, 255, 255)
SMOKE = (176, 190, 205)
SMOKE_DARK = (140, 155, 175)
INK = (74, 60, 52)
LEAF = (96, 165, 110)
SKY = (93, 156, 209)
SUN = (255, 213, 79)


def vblend(pen, top, bottom):
    """Paint a vertical blend, one one-pixel band per row."""
    for y in range(CANVAS):
        frac = y / (CANVAS - 1)
        shade = tuple(int(top[i] + (bottom[i] - top[i]) * frac) for i in range(3))
        pen.line([(0, y), (CANVAS, y)], fill=shade)


def draw_heart(pen, cx, cy, s, color):
    """A little heart centred on (cx, cy), s wide."""
    pen.ellipse([cx - s, cy - s * 0.7, cx, cy + s * 0.2], fill=color)
    pen.ellipse([cx, cy - s * 0.7, cx + s, cy + s * 0.2], fill=color)
    pen.polygon(
        [(cx - s, cy - s * 0.1), (cx + s, cy - s * 0.1), (cx, cy + s)],
        fill=color)


def sprinkle(pen, color, spots, r=10):
    """Scatter dots of one colour at fixed spots."""
    for (x, y) in spots:
        pen.ellipse([x - r, y - r, x + r, y + r], fill=color)


def paint_ear(pen, x, y, s, fur, inner, flip=False):
    """One triangle ear; (x, y) sits by its outer top corner, s its size."""
    if not flip:  # right-side ear
        pen.polygon([(x, y + s), (x + s * 0.55, y), (x + s, y + s * 0.9)], fill=fur)
        pen.polygon(
            [(x + s * 0.18, y + s * 0.75), (x + s * 0.5, y + s * 0.28),
             (x + s * 0.78, y + s * 0.78)], fill=inner)
    else:  # left-side ear, mirrored
        pen.polygon([(x - s, y + s * 0.9), (x - s * 0.55, y), (x, y + s)], fill=fur)
        pen.polygon(
            [(x - s * 0.78, y + s * 0.78), (x - s * 0.5, y + s * 0.28),
             (x - s * 0.18, y + s * 0.75)], fill=inner)


def paint_eye(pen, cx, cy, r, iris):
    """One big glossy cartoon eye: white, iris, pupil, glint."""
    pen.ellipse([cx - r, cy - r, cx + r, cy + r], fill=SNOW, outline=INK, width=5)
    pen.ellipse([cx - r * 0.62, cy - r * 0.62, cx + r * 0.62, cy + r * 0.62], fill=iris)
    pen.ellipse([cx - r * 0.34, cy - r * 0.34, cx + r * 0.34, cy + r * 0.34], fill=INK)
    pen.ellipse([cx - r * 0.42, cy - r * 0.55, cx - r * 0.05, cy - r * 0.18], fill=SNOW)


def paint_whiskers(pen, cx, cy, side, color=INK):
    """Three whiskers fanning out from one cheek."""
    for dy, lean in ((-28, -18), (0, 0), (28, 18)):
        if side < 0:  # left cheek
            pen.line([(cx, cy + dy), (cx - 150, cy + dy + lean)], fill=color, width=5)
        else:  # right cheek
            pen.line([(cx, cy + dy), (cx + 150, cy + dy + lean)], fill=color, width=5)


def paint_blush(pen, cx, cy, r=34):
    """One soft pink cheek."""
    pen.ellipse([cx - r, cy - r * 0.6, cx + r, cy + r * 0.6], fill=(255, 170, 180))


def paint_nose_mouth(pen, cx, cy, s=1.0):
    """Pink triangle nose, smiling mouth, one short line between."""
    pen.polygon(
        [(cx - 26 * s, cy - 12 * s), (cx + 26 * s, cy - 12 * s),
         (cx, cy + 16 * s)], fill=(232, 110, 130))
    pen.arc([cx - 52 * s, cy + 8 * s, cx, cy + 62 * s], 0, 180, fill=INK, width=5)
    pen.arc([cx, cy + 8 * s, cx + 52 * s, cy + 62 * s], 0, 180, fill=INK, width=5)
    pen.line([(cx, cy + 16 * s), (cx, cy + 30 * s)], fill=INK, width=5)


# ---- variant A: ginger tabby peeking out of a cardboard box ----------------
def paint_box_kitten():
    pic = Image.new("RGB", (CANVAS, CANVAS), CREAM_BG)
    g = ImageDraw.Draw(pic, "RGBA")
    vblend(g, (255, 236, 190), (255, 205, 180))
    # sun, drifting hearts, scattered dots
    g.ellipse([820, 70, 950, 200], fill=SUN)
    g.ellipse([845, 95, 925, 175], fill=(255, 236, 150))
    floating = [(110, 130, 26), (905, 330, 22), (80, 480, 20), (950, 640, 24)]
    for (x, y, s) in floating:
        draw_heart(g, x, y, s, (255, 150, 175))
    sprinkle(g, (255, 255, 255),
             [(180, 300), (330, 140), (700, 120), (940, 470), (60, 760), (980, 830)],
             r=12)
    # cardboard box: back wall first, kitten next, front wall last
    g.rounded_rectangle([150, 560, 874, 940], radius=28, fill=(196, 141, 84))
    g.rounded_rectangle([150, 560, 874, 640], radius=28, fill=(214, 164, 105))
    g.line([(150, 640), (874, 640)], fill=(170, 118, 66), width=4)
    # the kitten's head
    paint_ear(g, 300, 250, 190, GINGER, PINK_SOFT)
    paint_ear(g, 724, 250, 190, GINGER, PINK_SOFT, flip=True)
    g.ellipse([255, 330, 769, 760], fill=GINGER)  # head
    # stripes on the forehead
    for stripe_x in (400, 470, 540):
        g.polygon([(stripe_x, 350), (stripe_x + 26, 350), (stripe_x + 13, 420)],
                  fill=GINGER_DARK)
    # stripes on the cheeks
    g.polygon([(270, 560), (330, 545), (300, 600)], fill=GINGER_DARK)
    g.polygon([(754, 560), (694, 545), (724, 600)], fill=GINGER_DARK)
    paint_eye(g, 400, 540, 62, LEAF)
    paint_eye(g, 624, 540, 62, LEAF)
    paint_blush(g, 330, 640)
    paint_blush(g, 694, 640)
    paint_nose_mouth(g, 512, 620, 1.15)
    paint_whiskers(g, 330, 640, -1)
    paint_whiskers(g, 694, 640, 1)
    # paws resting on the box edge
    g.ellipse([300, 600, 420, 700], fill=GINGER)
    g.ellipse([604, 600, 724, 700], fill=GINGER)
    g.ellipse([322, 640, 398, 690], fill=(255, 228, 200))
    g.ellipse([626, 640, 702, 690], fill=(255, 228, 200))
    # the box front, with a heart sticker
    g.rounded_rectangle([150, 660, 874, 940], radius=28, fill=(196, 141, 84))
    g.rounded_rectangle([150, 660, 874, 720], radius=20, fill=(214, 164, 105))
    draw_heart(g, 512, 830, 52, ROSE_DEEP)
    g.rounded_rectangle([120, 900, 904, 940], radius=12, fill=(170, 118, 66))
    return pic


# ---- variant B: white kitten yawning under a pink blanket, yarn ball -------
def paint_blanket_kitten():
    pic = Image.new("RGB", (CANVAS, CANVAS), (255, 228, 235))
    g = ImageDraw.Draw(pic, "RGBA")
    vblend(g, (255, 214, 222), (255, 240, 214))
    # window light, with stars
    g.rounded_rectangle([70, 70, 954, 470], radius=30, outline=SNOW, width=10)
    g.line([(512, 70), (512, 470)], fill=SNOW, width=10)
    g.line([(70, 270), (954, 270)], fill=SNOW, width=10)
    g.ellipse([790, 120, 880, 210], fill=(255, 244, 170))
    sparkles = [(180, 160), (300, 120), (640, 180), (220, 380), (830, 360)]
    for (x, y) in sparkles:
        g.polygon(
            [(x, y - 16), (x + 5, y - 5), (x + 16, y), (x + 5, y + 5),
             (x, y + 16), (x - 5, y + 5), (x - 16, y), (x - 5, y - 5)],
            fill=(255, 255, 255))
    # the yarn ball
    g.ellipse([700, 700, 920, 920], fill=(232, 110, 150))
    g.arc([700, 700, 920, 920], 20, 160, fill=(190, 60, 100), width=6)
    g.arc([700, 700, 920, 920], 200, 340, fill=(190, 60, 100), width=6)
    g.arc([740, 740, 880, 880], 0, 360, fill=(190, 60, 100), width=5)
    g.line([(700, 800), (560, 880)], fill=(232, 110, 150), width=10)
    # the kitten's head (white, sleepy-happy shut eyes)
    paint_ear(g, 300, 300, 180, SNOW, PINK_SOFT)
    paint_ear(g, 724, 300, 180, SNOW, PINK_SOFT, flip=True)
    g.ellipse([260, 370, 764, 780], fill=SNOW, outline=(235, 215, 215), width=4)
    # shut happy eyes (arcs curving up)
    g.arc([330, 500, 430, 580], 180, 360, fill=INK, width=9)
    g.arc([594, 500, 694, 580], 180, 360, fill=INK, width=9)
    paint_blush(g, 340, 630, 40)
    paint_blush(g, 684, 630, 40)
    # a wide yawning mouth
    g.ellipse([462, 610, 562, 690], fill=(120, 50, 60))
    g.ellipse([480, 640, 544, 682], fill=(255, 130, 150))
    g.polygon([(486, 610), (538, 610), (512, 628)], fill=SNOW)
    paint_whiskers(g, 340, 630, -1)
    paint_whiskers(g, 684, 630, 1)
    # the pink blanket over the lower body
    g.rounded_rectangle([180, 740, 844, 950], radius=40, fill=PINK_SOFT)
    g.arc([220, 740, 420, 900], 180, 360, fill=ROSE_DEEP, width=6)
    g.arc([604, 740, 804, 900], 180, 360, fill=ROSE_DEEP, width=6)
    g.ellipse([380, 730, 470, 800], fill=SNOW)
    g.ellipse([554, 730, 644, 800], fill=SNOW)
    draw_heart(g, 512, 880, 34, ROSE_DEEP)
    return pic


# ---- variant C: grey kitten under the moon, holding a tiny fish ------------
def paint_moon_kitten():
    pic = Image.new("RGB", (CANVAS, CANVAS), (60, 70, 110))
    g = ImageDraw.Draw(pic, "RGBA")
    vblend(g, (52, 64, 110), (150, 170, 220))
    # the moon, with stars
    g.ellipse([760, 70, 920, 230], fill=(255, 246, 200))
    g.ellipse([790, 100, 830, 140], fill=(240, 225, 170))
    g.ellipse([850, 150, 880, 180], fill=(240, 225, 170))
    stars = [(120, 140, 7), (260, 90, 5), (420, 160, 7), (620, 90, 5),
             (950, 350, 6), (60, 330, 6), (330, 250, 5), (700, 300, 5)]
    for (x, y, r) in stars:
        g.ellipse([x - r, y - r, x + r, y + r], fill=SNOW)
    # a soft hill
    g.ellipse([-200, 820, 1224, 1150], fill=(120, 170, 120))
    # the kitten's head (grey-blue)
    paint_ear(g, 310, 300, 185, SMOKE, PINK_SOFT)
    paint_ear(g, 714, 300, 185, SMOKE, PINK_SOFT, flip=True)
    g.ellipse([265, 360, 759, 770], fill=SMOKE)
    g.ellipse([300, 390, 724, 740], fill=(200, 212, 224))  # paler muzzle patch
    paint_eye(g, 405, 545, 64, SKY)
    paint_eye(g, 619, 545, 64, SKY)
    paint_blush(g, 335, 640)
    paint_blush(g, 689, 640)
    paint_nose_mouth(g, 512, 625, 1.1)
    paint_whiskers(g, 335, 640, -1, color=(240, 240, 240))
    paint_whiskers(g, 689, 640, 1, color=(240, 240, 240))
    # the little fish toy between the paws
    g.ellipse([430, 760, 594, 850], fill=(255, 170, 90))
    g.polygon([(580, 780), (650, 745), (650, 855), (580, 830)], fill=(255, 140, 60))
    g.ellipse([455, 790, 480, 815], fill=INK)
    g.arc([500, 790, 560, 840], 300, 60, fill=GINGER_DARK, width=5)
    g.ellipse([400, 790, 460, 850], fill=SMOKE)
    g.ellipse([564, 790, 624, 850], fill=SMOKE)
    draw_heart(g, 512, 940, 26, ROSE_DEEP)
    return pic


PAINTERS = {"A": paint_box_kitten, "B": paint_blanket_kitten, "C": paint_moon_kitten}


def paint_variant(name):
    """Paint one variant by letter and hand back its picture."""
    return PAINTERS[name]()


def render_png(name):
    """Paint one variant and return its PNG bytes."""
    import io  # local import: only the render path needs a buffer
    sink = io.BytesIO()
    paint_variant(name).save(sink, format="PNG")
    return sink.getvalue()


def main() -> None:
    """Paint all three variants into variants/vA, vB, vC and log digests."""
    for name in "ABC":
        path = os.path.join(VARIANT_DIR, "v" + name, "entry.png")
        os.makedirs(os.path.dirname(path), exist_ok=True)  # make vA/vB/vC as needed
        data = render_png(name)
        with open(path, "wb") as out:
            out.write(data)
        print(f"v{name} {path} {len(data)} bytes sha256={hashlib.sha256(data).hexdigest()}")


if __name__ == "__main__":  # run as a script
    main()  # paint all three variants
