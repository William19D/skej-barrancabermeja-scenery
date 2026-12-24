"""Young areca palm of the garden, 2.3 m, leaves from the ground (photo of January 2024)."""
import importlib.util
import math
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)


def build(ap):
    m, rnd = Mesh("palm_areca", PROTOTYPE + "palm_areca"), random.Random(53)
    for i in range(4):
        a = i * 1.7
        m.tube((.10 * math.cos(a), .10 * math.sin(a), -.2), (.13 * math.cos(a), .13 * math.sin(a), .75), .035, "crownshaft", 6)
    for i in range(13):
        plants.frond(m, (.05 * math.cos(i), .05 * math.sin(i), .55 + .012 * i), i * 2.39996, math.radians(80 - 3.4 * i), rnd.uniform(1.45, 1.75), .36, math.radians(78), ("leaf_palm", "leaf", "leaf_dark"), rnd, 8)
    m.done(40)
