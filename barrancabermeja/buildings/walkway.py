"""Covered walkway between apron and terminal, and the higher roof that links it with the door. Rows of posts from the satellite (zoom 21), heights from photos of
2020-2025: white corrugated barrel sheet, beam under its edge, white square posts on yellow blocks. The roof beyond the way of the fire trucks is higher and passes
over the end of the low one."""
import math

from aptkit import pieces as pc
from aptkit.mesh import Mesh

from common import F0

OUT, IN = -196.60, -199.35
ROOF = (-196.20, -199.75)
SOUTH = [-105.0, -102.0, -95.55, -89.1, -82.65, -76.2, -69.75, -63.25, -56.95]
MIDDLE = [-56.05, -50.80, -45.35, -39.65, -34.0, -28.35, -22.8, -17.2, -11.8]
NORTH = [-11.0, -8.3, -2.6, 3.0, 8.6, 14.2, 19.8, 25.4, 29.1]


def build(ap, b):
    m = Mesh(b["name"] + "_body", b["name"])
    f = pc.Frame(m, (0, 0), (0, 1))                                              # a = s, b = t
    for rows, ends, lift in ((SOUTH, (-105.4, -56.52), 0), (MIDDLE, (-56.48, -11.3), 0), (NORTH, (-12.25, 29.55), 1.25)):
        vault(f, rows, ends, IN, OUT, ROOF[1], ROOF[0], 2.77 + lift, .34)
    g = pc.Frame(m, (0, 0), (-1, 0))                                             # link: a = -t, b = s
    vault(g, [200.60, 206.40, 211.62], (199.85, 211.86), -38.95, -36.40, -39.32, -36.02, 3.32, .50)
    banner = pc.Frame(m, (-206.40, 0), (0, 1))
    banner.box(-38.90, -36.45, -.02, .02, 2.66, 3.08, "sign_red")
    m.done(32)


def vault(f, posts, ends, b0, b1, r0, r1, eave, rise):
    """Barrel roof from r0 to r1 across b: corrugated sheet, a beam under each edge, posts in two rows whose heads reach the beam, arches over the posts."""
    n = 8
    mid, half = (r0 + r1) / 2, (r1 - r0) / 2
    z = lambda b: eave + rise * (1 - ((b - mid) / half) ** 2)
    prof = [(r0 + (r1 - r0) * i / n, z(r0 + (r1 - r0) * i / n) + .08) for i in range(n + 1)]
    pc.roof_sheet(f, ends[0], ends[1], prof, .03, "poly", "poly_under", "poly", ribs=False)
    k = max(1, round((ends[1] - ends[0]) / .58))                                  # waves of the sheet: low, wide, the same white
    w = (ends[1] - ends[0]) / k
    for i in range(k):
        a = ends[0] + w * i
        for (p, h), (q, j) in zip(prof, prof[1:]):
            f.face([(a + w * .5, q, j + .045), (a + w * .5, p, h + .045), (a + .02, p, h + .002), (a + .02, q, j + .002)], "poly")
            f.face([(a + w - .02, q, j + .002), (a + w - .02, p, h + .002), (a + w * .5, p, h + .045), (a + w * .5, q, j + .045)], "poly")
        for (p, h), s in ((prof[0], -1), (prof[-1], 1)):                          # scalloped edge
            tri = [(a + .02, p, h), (a + w - .02, p, h), (a + w * .5, p, h + .045)]
            f.face(tri if s > 0 else tri[::-1], "poly")
    for b, e, s in ((b0, r0, 1), (b1, r1, -1)):
        x0, x1 = sorted((e + s * .05, e + s * .15))
        f.box(ends[0] + .04, ends[1] - .04, x0, x1, eave - .14, eave + .09, "post_white")        # beam
        for a in posts:
            f.box(a - .08, a + .08, b - .08, b + .08, F0, z(b) + .02, "post_white")
            y0, y1 = sorted((b, e + s * .02))
            f.box(a - .06, a + .06, y0, y1, eave - .07, eave + .06, "post_white")                 # head that carries the beam
            f.box(a - .30, a + .30, b - .22, b + .22, -.25, .24, "base_yellow")
    for a in posts:                                                              # arches
        pts = [b0 + (b1 - b0) * i / 6 for i in range(7)]
        for p, q in zip(pts, pts[1:]):
            lo = [(a - .045, p, z(p) - .10), (a + .045, p, z(p) - .10), (a + .045, q, z(q) - .10), (a - .045, q, z(q) - .10)]
            f.face(lo, "post_white")
            f.face([(a + .045, p, z(p) - .10), (a + .045, p, z(p) + .07), (a + .045, q, z(q) + .07), (a + .045, q, z(q) - .10)][::-1], "post_white")
            f.face([(a - .045, p, z(p) - .10), (a - .045, p, z(p) + .07), (a - .045, q, z(q) + .07), (a - .045, q, z(q) - .10)], "post_white")
    for x, y in zip(posts, posts[1:]):                                           # lamps between the arches
        if y - x > 2:
            pc.strip_light(f, (x + y) / 2, mid, z(mid) + .06, 1.2)
