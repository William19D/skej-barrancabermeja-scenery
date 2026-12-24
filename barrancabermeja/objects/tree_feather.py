"""Light green feathery tree in front of the white wing, 5 m, several stems (photo of the car park, 2023; satellite image)."""
import importlib.util
import math
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)


def build(ap):
    m, rnd = Mesh("tree_feather", PROTOTYPE + "tree_feather"), random.Random(83)
    tips = []
    for i in range(6):                                                           # stems opening from the foot, each with branches
        a, r = i * 2.39996, rnd.uniform(.6, 1.05)
        c, k, z = math.cos(a), math.sin(a), rnd.uniform(2.3, 2.9)
        fork = (c * r, k * r, z)
        m.pipe([(.05 * c, .05 * k, -.3), (.28 * c * r, .28 * k * r, z * .5), fork], .055, "trunk", 6)
        for j in range(7):
            b, q = a + rnd.uniform(-1.1, 1.1), rnd.uniform(.5, 1.05)
            tip = (fork[0] + q * math.cos(b), fork[1] + q * math.sin(b), z + rnd.uniform(-.25, 2.0) - .22 * q)
            m.pipe([(fork[0], fork[1], fork[2] - .03), tip], .022, "trunk", 5)
            tips.append(tip)
    for x, y, z in tips:                                                         # drooping sprays of fine leaves around every tip
        for j in range(54):
            a, e, L = rnd.uniform(0, 6.283), rnd.uniform(-.7, .9), rnd.uniform(.28, .58)
            c, k = math.cos(a), math.sin(a)
            p = [(x, y, z), (x + c * L * .5, y + k * L * .5, z + e * L * .5), (x + c * L, y + k * L, z + e * L * .5 - L * .28)]
            mat, w = rnd.choice(("leaf_feather", "leaf_feather", "leaf_lime", "leaf_fresh")), rnd.uniform(.045, .075)
            up = rnd.uniform(-.05, .05)
            m.double([p[0], (p[1][0] - k * w, p[1][1] + c * w, p[1][2] + up), (p[1][0] + k * w, p[1][1] - c * w, p[1][2] - up)][::1], mat)
            m.double([(p[1][0] - k * w, p[1][1] + c * w, p[1][2] + up), p[2], (p[1][0] + k * w, p[1][1] - c * w, p[1][2] - up)], mat)
    m.done(40)
