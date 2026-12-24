"""Big silver fan palm (Bismarckia) of the garden beside the apron walkway: crown of 8 m on a short trunk hidden by a skirt of dry leaves (photos of 2022 and 2023)."""
import math
import random

from aptkit.mesh import PROTOTYPE, Mesh


def fan(m, rnd, base, turn, rise, stalk, r, mats, hang=.18, n=26):
    """Stalk and round pleated leaf split in long points; `hang` = how far the points fall."""
    c, k = math.cos(turn), math.sin(turn)
    mid = (base[0] + c * stalk * .55 * math.cos(rise), base[1] + k * stalk * .55 * math.cos(rise), base[2] + stalk * .55 * math.sin(rise))
    q = (base[0] + c * stalk * math.cos(rise * .92), base[1] + k * stalk * math.cos(rise * .92), base[2] + stalk * math.sin(rise * .92) - .10)
    m.pipe([base, mid, q], .040, mats[0], 5)
    lean = rise - .35                                                            # the blade bends down from its stalk
    ahead, side = (c * math.cos(lean), k * math.cos(lean), math.sin(lean)), (-k, c, 0)
    up = (-c * math.sin(lean), -k * math.sin(lean), math.cos(lean))
    pts = []
    for j in range(2 * n + 1):
        g = math.radians(-128 + 256 * j / (2 * n))
        tip = j % 2 == 1
        rr = r * (rnd.uniform(.92, 1.06) if tip else .60)
        f = .10 if tip else -.05
        cup = .30 * abs(math.sin(g))                                                # both sides rise a little, like a cup
        pts.append(tuple(q[x] + rr * (math.cos(g) * ahead[x] + math.sin(g) * side[x]) + (f + cup) * up[x] - (0, 0, hang * rr if tip else 0)[x] for x in range(3)))
    for a, b in zip(pts, pts[1:]):
        m.double([q, a, b], rnd.choice(mats))


def build(ap):
    m, rnd = Mesh("palm_silver", PROTOTYPE + "palm_silver"), random.Random(13)
    m.tube((0, 0, -.5), (0, 0, .6), .46, "trunk_dark", 12, .38)
    m.tube((0, 0, .5), (0, 0, 6.1), .38, "trunk_dark", 12, .30)
    for i in range(26):                                                          # skirt of dry brown leaves, 1.2 to 4 m
        turn = i * 2.39996 + rnd.uniform(-.2, .2)
        fan(m, rnd, (0, 0, 5.3 - .05 * i), turn, math.radians(rnd.uniform(-72, -54)), rnd.uniform(.9, 1.4), rnd.uniform(1.3, 1.7), ("leaf_dead", "leaf_dead", "trunk_dark"), .22, 9)
    for i in range(38):
        rise = math.radians(80 - 3.55 * i)
        fan(m, rnd, (0, 0, 6.05 - .012 * i), i * 2.39996, rise, rnd.uniform(2.1, 2.6), rnd.uniform(1.6, 2.0), ("leaf_silver", "leaf_silver", "leaf_grey", "leaf_silver_dark"), .16 + .008 * i)
    m.done(40)
