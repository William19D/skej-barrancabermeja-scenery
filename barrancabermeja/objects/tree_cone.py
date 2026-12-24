"""Tree clipped in two pieces, 5.2 m: a dark column and over it a wide cone (photos of 2020-2023 beside the garden path; photo 16: two in front of the white wing)."""
import importlib.util
import math
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)

RINGS = ((.60, .25), (.78, .80), (.92, 1.50), (1.95, 1.72), (2.52, 1.98), (2.50, 2.30), (2.05, 2.75), (1.45, 3.45), (.88, 4.25), (.34, 4.95))


def build(ap):
    m, rnd, n = Mesh("tree_cone", PROTOTYPE + "tree_cone"), random.Random(31), 16
    m.tube((0, 0, -.4), (0, 0, 1.6), .15, "trunk", 9, .12)
    rows = [[(r * math.cos(2 * math.pi * i / n) * rnd.uniform(.94, 1.04), r * math.sin(2 * math.pi * i / n) * rnd.uniform(.94, 1.04), z + rnd.uniform(-.04, .04)) for i in range(n)] for r, z in RINGS]
    m.face(rows[0][::-1], "leaf_core")
    for p, q in zip(rows, rows[1:]):
        for i in range(n):
            k = (i + 1) % n
            m.face([p[i], p[k], q[k], q[i]], "leaf_core")
    for i in range(n):
        m.face([rows[-1][i], rows[-1][(i + 1) % n], (0, 0, 5.25)], "leaf_core")
    for i in range(2100):
        f = 1 - math.sqrt(rnd.random())
        z = .85 + f * 4.30 if i % 7 else rnd.uniform(.35, 1.6)
        r = next(r0 + (r1 - r0) * (z - z0) / (z1 - z0) for (r0, z0), (r1, z1) in zip(RINGS, RINGS[1:] + ((.02, 5.26),)) if z <= z1 + .02)
        a = rnd.uniform(0, 2 * math.pi)
        plants.tuft(m, r * .93 * math.cos(a), r * .93 * math.sin(a), z, math.cos(a) * .88, math.sin(a) * .88, .47, rnd.uniform(.13, .24), rnd.choice(("leaf_dark", "leaf", "leaf", "leaf_fresh")), rnd)
    m.done(35)
