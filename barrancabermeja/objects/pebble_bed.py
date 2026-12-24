"""Bed of pale pebbles with a white stone edge on the lawn, 7.1 x 1.6 m (photo of January 2024). Long side along +y."""
import importlib.util
import math
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)


def build(ap):
    m, rnd = Mesh("pebble_bed", PROTOTYPE + "pebble_bed"), random.Random(59)
    L, W = 7.1, 1.6
    m.box(-W / 2, W / 2, 0, L, -.25, .05, "pebble")

    def stone(x, y, r, z, mat):
        n = 6
        ring = [(x + r * math.cos(2 * math.pi * i / n) * rnd.uniform(.8, 1.15), y + r * math.sin(2 * math.pi * i / n) * rnd.uniform(.8, 1.15), z) for i in range(n)]
        top = (x, y, z + r * rnd.uniform(.55, .8))
        for i in range(n):
            m.face([ring[i], ring[(i + 1) % n], top], mat)

    for i in range(230):
        stone(rnd.uniform(-W / 2 + .1, W / 2 - .1), rnd.uniform(.1, L - .1), rnd.uniform(.05, .10), .045, rnd.choice(("pebble", "pebble", "stone_white", "light_grey")))
    for x0, y0, x1, y1 in ((-W / 2, 0, -W / 2, L), (W / 2, 0, W / 2, L), (-W / 2, 0, W / 2, 0), (-W / 2, L, W / 2, L)):
        n = round(math.dist((x0, y0), (x1, y1)) / .22)
        for i in range(n + 1):
            stone(x0 + (x1 - x0) * i / n, y0 + (y1 - y0) * i / n, rnd.uniform(.10, .14), .0, "stone_white")
    m.done(30)
