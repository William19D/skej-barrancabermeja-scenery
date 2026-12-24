"""Apron light mast, 24.5 m: tapered steel tube in seven bands of 3.5 m, red below and above, two floodlight pairs on top (satellite shadow, video and panorama of the apron)."""
import math

from aptkit.mesh import PROTOTYPE, Mesh

TOP = 24.5


def build(ap):
    m = Mesh("mast_banded", PROTOTYPE + "mast_banded")
    m.box(-.60, .60, -.60, .60, -.7, .10, "concrete")
    m.tube((0, 0, .08), (0, 0, .14), .44, "metal_grey", 16)
    r = lambda z: .29 - .18 * z / TOP
    for i in range(7):
        m.tube((0, 0, 3.5 * i + (.12 if i == 0 else 0)), (0, 0, 3.5 * (i + 1)), r(3.5 * i), "mast_red" if i % 2 == 0 else "band_white", 16, r(3.5 * (i + 1)))
    m.tube((0, 0, TOP - .05), (0, 0, TOP + .10), .13, "metal_dark", 12)
    m.box(-1.0, 1.0, -.05, .05, TOP - .02, TOP + .08, "metal_dark")
    c, k = math.cos(math.radians(38)), math.sin(math.radians(38))
    for x in (-.82, -.30, .30, .82):
        turn = math.radians(-14 if x < 0 else 14) if abs(x) > .5 else 0
        zc, w, h = TOP + .32, .24, .22
        put = lambda a, d, z: (x + a * math.cos(turn) + d * math.sin(turn), .16 - a * math.sin(turn) + d * math.cos(turn), z)
        box = [[put(a * w, d * .10 * c + b * h * k, zc - d * .10 * k + b * h * c) for a, b in ((1, -1), (-1, -1), (-1, 1), (1, 1))] for d in (1, -1)]
        m.face(box[0], "lamp_flood")
        m.face(box[1][::-1], "metal_dark")
        for j in range(4):
            q = (j + 1) % 4
            m.face([box[0][q], box[0][j], box[1][j], box[1][q]], "metal_dark")
        m.box(x - .03, x + .03, -.02, .16, TOP + .05, TOP + .30, "metal_dark")
    m.box(-.17, .17, .24, .42, 1.2, 1.75, "light_grey")
    m.done(35)
