"""Green shrubs at the corner of the grey stair block, at the foot of the slope (photos of 2020-2023).
Local x = t, y = s of the plan; origin at (-208, -50.4)."""
import importlib.util
import math
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)


PROF = [(-218.2, 1.62), (-215.9, 1.62), (-214.0, 1.60), (-212.0, 1.46), (-210.0, 1.24), (-207.0, .82), (-204.6, .44), (-202.6, .16), (-201.2, .03)]
ROWS = [(-54.30, 1.0), (-52.4, 1.0), (-50.4, .90), (-48.2, .66), (-46.0, .42)]


def ground(t, s):
    """Height of the slope modelled in buildings/old.py."""
    line = lambda q, v: next((a[1] + (b[1] - a[1]) * (v - a[0]) / (b[0] - a[0]) for a, b in zip(q, q[1:]) if a[0] <= v <= b[0]), q[0][1] if v < q[0][0] else q[-1][1])
    return line(PROF, t) * line(ROWS, s)


class At:
    """The mesh seen from another origin, so that the helpers can plant anywhere on the slope."""

    def __init__(self, m, t, s, sink=.06):
        self.m, self.o = m, (t + 208.0, s + 50.4, ground(t, s) - sink)

    def q(self, p):
        return tuple(a + b for a, b in zip(p, self.o))

    def face(self, p, mat):
        self.m.face([self.q(x) for x in p], mat)

    def double(self, p, mat):
        self.m.double([self.q(x) for x in p], mat)

    def pipe(self, p, *a, **k):
        self.m.pipe([self.q(x) for x in p], *a, **k)

    def tube(self, a, b, *r, **k):
        self.m.tube(self.q(a), self.q(b), *r, **k)


def root(m, t, s, top):
    """Stalk down to the ground: the slope belongs to the old building."""
    m.pipe([(t + 208, s + 50.4, -.15), (t + 208, s + 50.4, ground(t, s) + top)], .03, "trunk", 5)


def shrub(m, t, s, r, h, seed, mats=("leaf_core", "leaf_olive", "leaf_dark", "leaf_dry"), flowers=("flower_orange",), share=.03, leaves=230, size=.20):
    plants.bush(At(m, t, s), r, h, mats, flowers, seed, leaves, share, size)
    root(m, t, s, h - .05)


def build(ap):
    m = Mesh("garden_corner", PROTOTYPE + "garden_corner")
    for i, (t, s, r, h) in enumerate(((-203.4, -46.6, .95, 1.05), (-203.2, -44.9, .90, 1.00), (-203.4, -48.6, .70, .70), (-203.3, -43.4, .70, .80))):      # green mass at the corner of the block
        shrub(m, t, s, r, h, 100 + i, ("leaf_core", "leaf_dark", "leaf", "leaf"), ("flower_orange",), .02, 330)
    m.done(35)
