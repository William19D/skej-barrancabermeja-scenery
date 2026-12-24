"""Plants of the slope between the old building and the grey block: dry shrubs, bougainvillea, a frangipani with few leaves and a red-stemmed dracaena (photos of 2020-2023).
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


def root(m, *feet, top=.12):
    """Stalks from the plants down to the ground: the slope they grow on belongs to the old building."""
    for t, s in feet:
        m.pipe([(t + 208, s + 50.4, -.15), (t + 208, s + 50.4, ground(t, s) + top)], .03, "trunk", 5)


def shrub(m, t, s, r, h, seed, mats=("leaf_core", "leaf_olive", "leaf_dark", "leaf_dry"), flowers=("flower_orange",), share=.03, leaves=230, size=.20):
    plants.bush(At(m, t, s), r, h, mats, flowers, seed, leaves, share, size)
    root(m, (t, s), top=h - .05)


def branches(m, t, s, h, mat, flower, leaf, seed, spread=.9, n=9):
    """Open shrub: bare branches with leaves and flowers at their ends."""
    a, rnd = At(m, t, s), random.Random(seed)
    root(m, (t, s))
    for i in range(n):
        w, e = i * 2.39996, rnd.uniform(.35, 1.0)
        c, k, r, z = math.cos(w), math.sin(w), spread * e, h * rnd.uniform(.72, 1.0)
        tip = (c * r, k * r, z)
        a.pipe([(0, 0, -.1), (c * r * .35, k * r * .35, z * .5), tip], .022, mat, 5)
        for j in range(16):
            u, v = rnd.uniform(0, 6.28), rnd.uniform(-.2, 1)
            d = (math.cos(u) * .8, math.sin(u) * .8, v)
            q = math.sqrt(sum(x * x for x in d))
            plants.tuft(a, tip[0] + d[0] * .10, tip[1] + d[1] * .10, tip[2] + d[2] * .08, *(x / q for x in d), rnd.uniform(.16, .26), rnd.choice(flower if j % 3 == 0 else leaf), rnd)


def dracaena(m, t, s, trunk, crown, seed):
    """Slim red trunk with a head of long hanging sword leaves."""
    a, rnd = At(m, t, s), random.Random(seed)
    a.pipe([(0, 0, -.2), (.05, .02, trunk * .5), (0, .06, trunk)], .07, "trunk_red", 8)
    for i in range(54):
        w, e = i * 2.39996, math.radians(84 - 1.75 * i)
        c, k, L = math.cos(w), math.sin(w), crown * rnd.uniform(.85, 1.1)
        p = [(0, .06, trunk + .05 - .006 * i)]
        for j in range(3):
            p.append((p[-1][0] + c * L / 3 * math.cos(e), p[-1][1] + k * L / 3 * math.cos(e), p[-1][2] + L / 3 * math.sin(e)))
            e -= .42
        for j, (x, y) in enumerate(zip(p, p[1:])):
            b0, b1 = (.055, .06, .045)[j], (.06, .045, .005)[j]
            a.double([(x[0] - k * b0, x[1] + c * b0, x[2]), (x[0] + k * b0, x[1] - c * b0, x[2]), (y[0] + k * b1, y[1] - c * b1, y[2]), (y[0] - k * b1, y[1] + c * b1, y[2])], rnd.choice(("leaf_palm", "leaf", "leaf_fresh")))


def build(ap):
    m, rnd = Mesh("garden_feather", PROTOTYPE + "garden_feather"), random.Random(61)
    for i, (t, s, r, h) in enumerate(((-214.6, -51.6, .70, .95), (-213.4, -52.9, .55, .70), (-212.2, -51.2, .80, 1.05), (-210.9, -52.7, .60, .75), (-209.7, -50.9, .85, 1.00), (-208.6, -52.5, .55, .60),
                                      (-206.9, -51.5, .75, .85), (-205.6, -52.8, .50, .55), (-212.6, -48.8, .85, 1.25), (-210.4, -48.6, .80, 1.15), (-208.2, -48.7, .75, 1.00))):
        shrub(m, t, s, r, h, 70 + i, share=.05 if i % 3 else .0)
    for i, (t, s, r, h) in enumerate(((-205.4, -49.4, .95, 1.55), (-204.5, -50.6, .75, 1.20))):                       # bougainvillea
        shrub(m, t, s, r, h, 90 + i, ("leaf_core", "leaf_dark", "leaf"), ("flower_pink", "flower_pink", "flower_magenta"), .42, 420, .17)
    branches(m, -204.0, -48.0, 2.55, "trunk", ("flower_red", "flower_pink"), ("leaf_olive", "leaf_dark"), 95, 1.15, 11)
    dracaena(m, -213.5, -50.6, 3.95, 1.45, 105)
    dracaena(m, -212.9, -50.1, 1.35, .95, 106)
    root(m, (-213.5, -50.6), (-212.9, -50.1))
    m.done(35)
