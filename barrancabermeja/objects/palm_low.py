"""Low palm in front of the glass of the hall, 3.9 m, under the canopy (photos 12 and 15)."""
import importlib.util
import math
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)


def build(ap):
    m, rnd = Mesh("palm_low", PROTOTYPE + "palm_low"), random.Random(17)
    h = 2.05
    m.pipe([(0, 0, -.3), (.02, 0, .3), (.04, .01, h * .5), (.03, .02, h)], .065, "trunk", 8)
    m.tube((.03, .02, h - .05), (.03, .02, h + .55), .06, "crownshaft", 8, .04)
    for i in range(12):
        plants.frond(m, (.03, .02, h + .5), i * 2.39996, math.radians(66 - 6.5 * i), rnd.uniform(1.15, 1.35), .34, math.radians(85), ("leaf_palm", "leaf", "leaf_palm"), rnd, 7)
    m.done(40)
