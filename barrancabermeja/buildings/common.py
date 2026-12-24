"""Pieces shared by the buildings of SKEJ. Frames: A(t) looks at the apron (+t), a = s; L(t) at the land side (-t), a = -s; N(s) to +s, a = -t; S(s) to -s, a = t."""
import math
import os

from aptkit import pieces as pc

F0 = pc.FOUNDATION
DIN = "/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf"               # nearest shape to the letters of the airport; Blender's own font without it
DIN = DIN if os.path.exists(DIN) else None


def frames(m):
    return (lambda t: pc.Frame(m, (t, 0), (0, 1)), lambda t: pc.Frame(m, (t, 0), (0, -1)), lambda s: pc.Frame(m, (0, s), (-1, 0)), lambda s: pc.Frame(m, (0, s), (1, 0)))


def room(f, a0, a1, z0, z1, depth=2.6, b=-.24, mat="interior_wall", lamps=1, back="interior_wall"):
    """What is seen through a window: floor, ceiling, back and side walls, one lamp. Closed, so that no daylight comes through."""
    c = b - depth
    f.panel(a0, a1, z0, z1, c, back)
    f.face([(a0, c, z0), (a0, b, z0), (a0, b, z1), (a0, c, z1)][::-1], mat)
    f.face([(a1, b, z0), (a1, c, z0), (a1, c, z1), (a1, b, z1)][::-1], mat)
    f.face([(a0, b, z0), (a1, b, z0), (a1, c, z0), (a0, c, z0)], "concrete")
    f.face([(a0, c, z1), (a1, c, z1), (a1, b, z1), (a0, b, z1)], "ceiling")
    for i in range(lamps):
        a = a0 + (a1 - a0) * (i + .5) / lamps
        pc.strip_light(f, a, c + depth * .5, z1 - .02, min(1.25, (a1 - a0) * .6))


def slats(f, a0, a1, z0, z1, mat="slat", pitch=.19, width=.15, b=.0, tilt=.07, posts=()):
    """Open horizontal blades in front of the glass, with their upright carriers."""
    n = max(1, round((z1 - z0) / pitch))
    for i in range(n):
        z = z0 + (i + .5) * (z1 - z0) / n
        f.sheet([(a0, b, z - width / 2), (a1, b, z - width / 2), (a1, b - tilt, z + width / 2), (a0, b - tilt, z + width / 2)], mat)
    for a in posts:
        f.box(a - .03, a + .03, b - tilt - .05, b - tilt, z0, z1, mat)


def tubes(f, a0, a1, z0, z1, n, b, posts=(), wall=.0, radius=.058, mat="slat", rail="alu"):
    """Sunshade of round aluminium tubes on uprights, closed below by a lighter rail; `wall` = b of the wall its arms come from."""
    for i in range(n):
        z = z0 + (z1 - z0) * (i + .8) / (n - .1)
        f.tube((a0, b, z), (a1, b, z), radius, mat, 6)
    f.box(a0 + .03, a1 - .03, b - .09, b - .03, z0 - .02, z0 + .05, rail)
    for a in (a0 + .06, *posts, a1 - .06):
        f.box(a - .035, a + .035, b - .13, b - .05, z0, z1 + .07, rail)
        for z in (z0 + .25, z1 - .10):
            f.box(a - .02, a + .02, wall, b - .10, z - .02, z + .02, rail)


def split(f, a, z, w=.82, h=.56, d=.30, b=.12, mat="light_grey"):
    """Outdoor unit of a split air conditioner on two brackets, round fan towards the front."""
    f.box(a, a + w, b, b + d, z, z + h, mat)
    x, y, r = a + w * .38, z + h / 2, h * .40
    f.tube((x, b + d - .01, y), (x, b + d + .012, y), r, "grille", 18)
    f.tube((x, b + d, y), (x, b + d + .02, y), r * .25, mat, 10)
    for k in (.10, w - .15):
        f.box(a + k, a + k + .05, -.06, b + d + .02, z - .06, z + .015, "metal_grey")


def grid(f, a0, a1, z0, z1, cols, rows=1, b=-.10, glass="glass_dark", bar=.055, frame="metal_white"):
    f.panel(a0, a1, z0, z1, b, glass)
    for i in range(cols + 1):
        x = min(max(a0 + (a1 - a0) * i / cols, a0 + bar / 2), a1 - bar / 2)
        f.box(x - bar / 2, x + bar / 2, b - .035, b + .035, z0, z1, frame)
    for i in range(rows + 1):
        z = min(max(z0 + (z1 - z0) * i / rows, z0 + bar / 2), z1 - bar / 2)
        f.box(a0, a1, b - .03, b + .03, z - bar / 2, z + bar / 2, frame)


def joints(f, a0, a1, z0, z1, verticals=(), levels=(), mat="joint"):
    """Grooves between the panels of the grey concrete, as thin dark strips."""
    for a in verticals:
        f.box(a - .012, a + .012, -.01, .004, z0, z1, mat)
    for z in levels:
        f.box(a0, a1, -.01, .004, z - .012, z + .012, mat)


ADVANCE = {"i": .42, "í": .42, "r": .62, "t": .62, "s": .82, "e": .9, "A": 1.08, "Y": 1.0, "u": .95, "g": .95, "a": .9, "o": .95, "p": .95}


def spaced(f, word, a0, a1, z, size, mat, b=-.006, depth=.19):
    """Letters fixed one by one between a0 and a1, with the wide spacing of the real sign. z = middle of the line."""
    w = [ADVANCE.get(c, .9) for c in word]
    k, a = (a1 - a0) / sum(w), a0
    for c, x in zip(word, w):
        f.text(c, size, a + k * x / 2, z, mat, b, depth, resolution=2, bold=.018, stretch=1.14, font=DIN)
        a += k * x
