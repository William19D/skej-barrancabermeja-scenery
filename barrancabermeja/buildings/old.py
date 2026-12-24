"""Old white terminal of SKEJ with the control tower on it, and the grey volume at its south end. Measured on photos of 2022-2025, +-0.3 m."""
import math

from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c
from common import F0

OT, BACK = -216.4, -230.7
SOUTH, NORTH, EDGE = -84.5, -46.0, -70.55
ROOF = 7.5
FL = .10
TW, TE, TS, TN = -224.7, -217.9, -59.1, -52.9                                  # shaft of the tower


def build(ap, b):
    name = b["name"]
    body, tower, top = (Mesh(f"Antigua_{k}", name) for k in ("cuerpo", "torre", "antenas"))
    apron_front(body)
    south_volume(body)
    others(body)
    shaft(tower)
    cab(tower)
    antennas(top)
    for m in (body, tower, top):
        m.done(30)


def apron_front(m):
    """First floor: six single brown panes and three blind bays between white ribs, long blades at the north end (photos of 2020 and 2025)."""
    A, L, N, S = c.frames(m)
    f = A(OT)
    wins = [(-70.45, -69.12), (-68.76, -67.16), (-66.73, -65.18), (-64.79, -63.21), (-62.80, -61.21), (-60.81, -59.19)]
    gate, low = (-70.30, -64.90, F0, 3.12), (-61.62, -59.29, 1.30, 2.92)
    end = -53.02
    pc.wall(f, EDGE, end, F0, 7.50, "old_white", [(x, y, 4.76, 6.05) for x, y in wins] + [gate, low], .30, "interior_wall")
    for x, y in wins:
        pc.window(f, (x, y, 4.76, 6.05), 1, sill=None, depth=.24, glass="glass_brown", frame="slat_dark", bar=.045)
    c.room(f, -70.5, -58.9, 3.9, 6.5, 3.2, -.31, lamps=3)
    ribs = [(-68.94, .34), (-66.945, .40), (-64.985, .36), (-63.005, .38), (-61.01, .36), (-59.09, .20), (-57.13, .20), (-55.18, .20), (-53.10, .16)]
    for a, w in ribs:
        f.box(a - w / 2, a + w / 2, -.02, .17, 3.95, 6.08, "band_white")
    f.box(EDGE, end, -.02, .22, 6.06, 6.17, "band_white")
    edges = [EDGE] + [q for a, w in ribs for q in (a - w / 2, a + w / 2)]
    for x, y in zip(edges[::2], edges[1::2]):
        f.box(x, y, -.02, .12, 4.60, 4.73, "band_white")
    # eaves in two steps; they run over the blades up to the grey stair block
    f.box(EDGE, -45.99, -2.0, .02, 6.02, 7.50, "band_white")
    f.box(EDGE, -45.99, -.5, .36, 7.46, 7.98, "band_white", "roof_old")
    f.box(EDGE, -45.99, -.5, .18, 7.98, 8.72, "band_white", "roof_old")
    # ground floor: tinted glass behind white pickets, low window with a light curtain, condensers on brackets
    g0, g1 = gate[0], gate[1]
    c.grid(f, g0, g1, FL, 3.10, 4, 1, -.26, "glass_teal", .07)
    c.room(f, g0, g1, FL, 3.12, 3.0, -.31, lamps=2)
    f.box(g0, g1, -.30, .02, F0, FL, "concrete")
    f.box(g0, g1, -.09, -.03, 2.52, 2.62, "metal_white")
    f.box(g0, g1, -.09, -.03, .18, .24, "metal_white")
    for i in range(5):
        a = g0 + .05 + (g1 - g0 - .1) * i / 4
        f.box(a - .05, a + .05, -.11, -.01, FL, 3.10, "metal_white")
    n = 36
    for i in range(n):
        a = g0 + (g1 - g0) * (i + .5) / n
        f.sheet([(a - .012, -.06, .2), (a + .012, -.06, .2), (a + .012, -.06, 2.56), (a - .012, -.06, 2.56)], "metal_white")
    pc.window(f, low, 2, depth=.10, frame="slat_dark", glass="glass_curtain", sill=None)
    c.room(f, low[0] - .1, low[1] + .1, 1.2, 3.0, 1.6, -.31, lamps=1)
    c.split(f, -63.44, 1.42, .92, .72, .40, mat="slat")
    c.split(f, -58.77, 2.04, .80, .56)
    m.pipe([f.p(-62.35, .03, 1.9), f.p(-62.2, .03, 2.5), f.p(-62.35, .03, 3.4), f.p(-62.1, .03, 4.5)], .025, "metal_grey", 6)
    m.pipe([f.p(-58.1, .2, 2.4), f.p(-57.55, .01, 2.65), f.p(-57.5, .01, 2.2), f.p(-58.1, .2, 2.1)], .02, "metal_grey", 6)
    f.box(EDGE, end, -.01, .015, F0, .42, "taupe")
    # north end: blades flush with the front, thin dark slab under them, dark recess behind the plants
    x0, x1 = end, NORTH + .02
    h = f.at(0, .0)
    for i in range(8):
        z = 4.62 + .175 * i
        h.tube((x0, -.05, z), (x1, -.05, z), .055, "slat", 6)
    for a in (x0 + .06, -50.7, -48.4, x1 - .06):
        h.box(a - .03, a + .03, -.18, -.10, 4.50, 6.02, "slat_dark")
    f.box(x0, x1, -1.9, .10, 4.42, 4.52, "band_white")
    f.box(x0, x1, -1.9, .95, 3.93, 4.04, "slat_dark")
    g = A(OT - 1.9)
    pc.wall(g, x0 - .2, x1, F0, 6.1, "slat_dark", [(x0 + .3, x1 - .3, 4.6, 6.0), (x0 + .3, x1 - .3, 1.75, 3.85)], .12, "interior_wall")
    c.grid(g, x0 + .3, x1 - .3, 4.6, 6.0, 4, 1, -.06, "glass_brown", .05, "slat_dark")
    c.grid(g, x0 + .3, x1 - .3, 1.75, 3.85, 4, 1, -.06, "glass_brown", .05, "slat_dark")
    c.room(g, x0 + .2, x1 - .2, 1.7, 6.05, 2.4, -.13, lamps=2)
    pc.wall(S(end).at(0, 0, 0, 180), 216.4, 218.3, F0, 6.1, "old_white", (), .2)
    bank(m)


def bank(m):
    """Slope of earth and plants held by the rough concrete wall beside the central path (photos of 2020, 2023 and 2025): 1.6 m at the building, nothing at the walkway."""
    prof = [(-218.2, 1.62), (-215.9, 1.62), (-214.0, 1.60), (-212.0, 1.46), (-210.0, 1.24), (-207.0, .82), (-204.6, .44), (-202.6, .16), (-201.2, .03)]
    s0, s1 = -54.55, -54.27                                                     # wall
    for (t0, z0), (t1, z1) in zip(prof[1:], prof[2:]):
        z0, z1 = z0 + .10, z1 + .10
        m.face([(t0, s0, F0), (t1, s0, F0), (t1, s0, z1), (t0, s0, z0)], "concrete_old")
        m.face([(t1, s1, F0), (t0, s1, F0), (t0, s1, z0), (t1, s1, z1)], "concrete_old")
        m.face([(t0, s0, z0), (t1, s0, z1), (t1, s1, z1), (t0, s1, z0)], "concrete_light")
    t, z = prof[1][0], prof[1][1] + .10
    m.face([(t, s1, F0), (t, s0, F0), (t, s0, z), (t, s1, z)], "concrete_old")
    t, z = prof[-1][0], prof[-1][1] + .10
    m.face([(t, s0, F0), (t, s1, F0), (t, s1, z), (t, s0, z)], "concrete_old")
    rows = [(-54.30, 1.0), (-52.4, 1.0), (-50.4, .90), (-48.2, .66), (-46.0, .42)]
    fine = []
    for (t0, z0), (t1, z1) in zip(prof, prof[1:]):
        fine += [(t0, z0), ((t0 + t1) / 2, (z0 + z1) / 2)]
    fine.append(prof[-1])
    bump = lambda i, j: .05 * math.sin(i * 2.3 + j * 1.7)
    def at(i, j):
        t, z = fine[i]
        s, k = rows[j]
        if t > -206.3:                                                           # in front of the stair block it runs out before the kerb of the pavement
            s, k = rows[j][0] - .35 * j, [1.0, .9, .62, .28, 0][j]
        h = z * k + (bump(i, j) if 0 < j < 4 and i > 0 else 0)
        return (t, s, h if h > .05 else -.03)                                    # the foot of the slope goes under the lawn
    for i in range(len(fine) - 1):
        for j in range(4):
            q = [at(i, j), at(i + 1, j), at(i + 1, j + 1), at(i, j + 1)]
            for tri in ((q[0], q[1], q[2]), (q[0], q[2], q[3])):
                if max(x[2] for x in tri) > 0:
                    m.face(list(tri), "bank")


def south_volume(m):
    """White wall under a deep grey fascia with a ribbed roof; one grey pier at the north end and thin steel posts (photos of 2020 and 2023)."""
    A, L, N, S = c.frames(m)
    g = A(OT)
    a0, top, low = SOUTH, 8.75, 7.72
    front, corner = -213.5, -70.15
    slab = [(OT - .3, a0 - .02), (front, a0 - .02), (front, corner), (OT - .3, corner)]
    m.prism(slab, low, low + .17, "taupe", "ribbed")                                # thin slab that flies 2.5 m over the front
    m.flat(slab, low - .006, "light_grey", up=False)
    n = round((corner - a0) / .75)
    for i in range(1, n):                                                        # ribs of its roof sheet, seen from above
        s = a0 + (corner - a0) * i / n
        m.box(OT + .4, front - .12, s - .03, s + .03, low + .16, low + .215, "ribbed")
    m.box(-216.35, -216.0, a0, -70.86, low + .1, top, "taupe")                       # parapet in the plane of the pier
    m.box(-217.3, -216.0, -71.05, -70.86, low + .1, top, "taupe")
    c.joints(A(-216.0), a0, -70.9, low + .2, top, (-82.4, -79.0, -75.6, -72.5), ())
    m.box(-217.3, -216.0, -72.55, -70.86, F0, low + .02, "taupe")                   # pier
    c.joints(A(-216.0), -72.55, -70.86, .1, low, (), (3.55, 6.42))
    c.joints(N(-70.86), 216.0, 217.3, .1, low, (), (3.55, 6.42))
    for t, s in ((-214.75, -71.30), (-214.1, -77.95), (-213.95, -84.2)):
        m.box(t - .06, t + .06, s - .06, s + .06, F0, low, "slat_dark")
    blue, single, band = (-83.75, -80.60), (-79.83, -78.38), (-78.14, -72.90)
    wins = [(*w, 4.85, 6.43) for w in (blue, single, band)]
    doors = [(-84.0, -82.9), (-81.0, -79.92), (-77.08, -75.29), (-74.42, -72.86)]
    pc.wall(g, a0 + .3, -72.5, F0, low + .02, "old_white", wins + [(*d, FL, 2.60) for d in doors], .25, "interior_wall")
    pc.window(g, wins[0], 3, glass="glass_curtain", frame="slat_dark", sill=None, depth=.10)
    pc.window(g, wins[1], 1, glass="glass_brown", frame="slat_dark", sill=None, depth=.10)
    pc.window(g, wins[2], 5, glass="glass_dark", frame="slat_dark", sill=None, depth=.10)
    c.room(g, a0 + .35, -72.6, 3.9, 6.9, 3.0, -.26, lamps=4)
    for d0, d1 in doors:
        k = 2 if d1 - d0 > 1.5 else 1
        g.box(d0, d1, -.16, -.10, FL, 2.60, "door_blue")
        for i in range(k + 1):
            a = min(max(d0 + (d1 - d0) * i / k, d0 + .03), d1 - .03)
            g.box(a - .03, a + .03, -.11, -.06, FL, 2.60, "door_blue")
        for z in (FL + .03, .72, 1.34, 1.96, 2.57):
            g.box(d0, d1, -.11, -.07, z - .03, z + .03, "door_blue")
    c.split(g, -78.86, 2.70, 1.10, .66, .36)
    for a, z, w in ((-78.6, 2.02, .24), (-77.42, 1.92, .16), (-74.85, 1.92, .16)):
        g.box(a - w / 2, a + w / 2, 0, .06, z, z + w * 1.1, "slat_dark")
    pc.wall_light(g, -75.0, 3.1)
    pc.wall_light(g, -80.4, 3.1)
    g.box(a0 + .3, -72.5, -.02, 1.6, -.3, .10, "concrete")
    pc.wall(S(a0), BACK, OT, F0, top, "taupe", (), .3)
    c.joints(S(a0), BACK, OT, .1, top, (-226.5, -222.4, -218.3), (3.6, 7.6))


def others(m):
    """Back, roofs and what stands on them."""
    A, L, N, S = c.frames(m)
    pc.wall(L(BACK), -(-77.4), 84.5, F0, 7.8, "old_white", [(78.6, 80.4, 1.0, 2.2), (81.4, 83.2, 1.0, 2.2), (78.6, 80.4, 4.6, 5.8), (81.4, 83.2, 4.6, 5.8)], .22, "interior_wall")
    for a in (78.6, 81.4):
        for z in (1.0, 4.6):
            pc.window(L(BACK), (a, a + 1.8, z, z + 1.2), 2)
            c.room(L(BACK), a - .2, a + 2.0, z - .3, z + 1.4, 1.2, -.23, lamps=0)
    pc.wall(L(BACK + .6), 45.9, 77.6, 5.0, 7.8, "old_white", (), .22)
    m.flat([(BACK + .1, SOUTH + .2), (OT - .1, SOUTH + .2), (OT - .1, NORTH - .02), (-229.0, NORTH - .02), (-229.0, -77.5), (BACK + .1, -77.5)], ROOF + .012, "roof_stain")
    m.box(-230.9, OT - .4, -70.95, -70.65, ROOF - .1, 8.70, "old_white")
    m.box(-222.4, -219.4, -50.7, -45.4, ROOF - .05, 10.3, "slat_dark", "roof_stain")          # dark cabin beside the tower
    c.joints(A(-219.4), -50.7, -45.4, 8.7, 10.2, (-49.6, -48.6, -47.6, -46.6), (), "slat")
    f = A(-222.0)
    for a in (-75.5, -72.8, -66.8, -64.6, -62.4):
        pc.ac_unit(f, a, 0, ROOF, 1.5, .85, 1.0, 2)
    # square column with a light panel seen beside the tower (photo of 2022)
    pc.railing(A(-217.5), [(-68.0, 0, 0), (-60.0, 0, 0)], ROOF, .95, "metal_grey", 1.6)


def shaft(m):
    A, L, N, S = c.frames(m)
    f, l, n, s = A(TE), L(TW), N(TN), S(TS)
    front = [(-58.80, -56.68, 12.68, 13.58), (-58.80, -56.68, 9.66, 10.60), (-54.66, -53.70, 9.22, 10.16)]
    pc.wall(f, TS, TN, ROOF - .1, 16.45, "old_white", front, .22, "interior_wall")
    for w in front:
        pc.window(f, w, 3 if w[1] - w[0] > 1.5 else 1, () if w[1] - w[0] > 1.5 else (.5,), sill=None, glass="glass_brown", frame="slat_dark" if w[1] - w[0] > 1.5 else "metal_white")
        c.room(f, w[0] - .2, w[1] + .2, w[2] - .3, w[3] + .2, 1.6, -.23, lamps=1 if w[1] - w[0] > 1.5 else 0)
    back = [(55.6, 57.8, 12.35, 13.40)]
    pc.wall(l, -TN, -TS, 5.0, 16.45, "old_white", back, .22, "interior_wall")
    pc.window(l, back[0], 3, (.5,), sill=None)
    c.room(l, 55.4, 58.0, 12.1, 13.45, 1.6, -.23, lamps=0)
    pc.wall(n, -TE, -TW, ROOF - .1, 16.45, "old_white", (), .22)
    pc.wall(s, TW, TE, ROOF - .1, 16.45, "old_white", [(-222.0, -221.0, 12.7, 13.4)], .22)
    pc.window(s, (-222.0, -221.0, 12.7, 13.4), 2, sill=None)
    # balcony: a plain slab all round
    slab = [(-226.3, -59.6), (-216.7, -59.6), (-216.7, -51.6), (-226.3, -51.6)]
    m.prism(slab, 13.60, 13.94, "old_white", "concrete_light", bottom=True)
    r = pc.Frame(m, (0, 0), (1, 0))                                               # a = t, b = -s
    path = [(-226.2, 59.5), (-216.8, 59.5), (-216.8, 51.7), (-226.2, 51.7), (-226.2, 59.5)]
    pc.railing(r, path, 13.94, 1.0, "rail_dark", .95, ())
    for (a0, b0), (a1, b1) in zip(path, path[1:]):                                # slanted stays behind every second post
        n = round(math.dist((a0, b0), (a1, b1)) / 1.9)
        u, v = ((a1 - a0) / math.dist((a0, b0), (a1, b1)), (b1 - b0) / math.dist((a0, b0), (a1, b1)))
        for i in range(n):
            x, y = a0 + (a1 - a0) * (i + .5) / n, b0 + (b1 - b0) * (i + .5) / n
            r.tube((x, y, 14.9), (x + u * .22, y + v * .22, 13.95), .012, "rail_dark", 5)
    pc.ac_unit(l, 58.0, .12, 13.93, .8, .32, .62, 1)
    pc.ac_unit(s, -224.4, .10, 13.93, .8, .32, .62, 1)
    # cable tray on the south face down to the old roof
    s.box(-221.5, -221.2, 0, .10, ROOF, 13.5, "light_grey")
    ladder = N(TN)
    for a in (218.9, 219.35):
        ladder.box(a - .02, a + .02, .16, .20, ROOF, 13.5, "metal_grey")
    for i in range(20):
        ladder.box(218.9, 219.35, .165, .195, ROOF + .3 * i + .2, ROOF + .3 * i + .23, "metal_grey")


def cab(m):
    """Glass cab that leans outwards: three panes on the front, black band under the thin slab."""
    low = [(-224.45, -58.55), (-218.05, -58.65), (-218.05, -53.15), (-224.45, -53.15)]
    high = [(-225.05, -59.15), (-217.45, -59.15), (-217.45, -52.55), (-225.05, -52.55)]
    z0, z1 = 16.45, 18.25
    m.prism([(TW, TS), (TE, TS), (TE, TN), (TW, TN)], 16.40, 16.47, "band_white", "concrete_dark")
    for i in range(4):
        p, q, P, Q = low[i], low[(i + 1) % 4], high[i], high[(i + 1) % 4]
        at = lambda k, h: tuple((p[j] + (q[j] - p[j]) * k) * (1 - h) + (P[j] + (Q[j] - P[j]) * k) * h for j in (0, 1)) + (z0 + (z1 - z0) * h,)
        n = 3
        m.face([at(0, 0), at(1, 0), at(1, 1), at(0, 1)], "glass_tower")
        for k in range(n + 1):
            m.tube(at(k / n, 0), at(k / n, 1), .055 if k in (0, n) else .04, "metal_dark", 6)
        for h in (.02, .98):
            m.tube(at(0, h), at(1, h), .055, "metal_dark", 6)
    m.prism([(-224.2, -58.3), (-218.3, -58.3), (-218.3, -53.4), (-224.2, -53.4)], 16.44, 16.50, "concrete_dark", "concrete_dark")
    pc.parapet_roof(m, [(-225.30, -59.40), (-217.20, -59.40), (-217.20, -52.30), (-225.30, -52.30)], 18.25, 18.60, "band_white", "roof_stain", "ceiling", "band_white", .15, .12)
    # desk, screens and one chair, seen through the glass
    m.box(-219.2, -218.5, -58.0, -53.7, 17.02, 17.10, "dark_grey")
    m.box(-219.1, -218.6, -57.9, -53.8, 16.48, 17.03, "light_grey")
    d = pc.Frame(m, (-218.75, 0), (0, -1))
    for a in (54.6, 55.8, 57.0):
        d.box(a - .28, a + .28, -.03, .03, 17.08, 17.52, "black")
        d.panel(a - .26, a + .26, 17.18, 17.50, .032, "lamp_screen")
    m.tube((-221.3, -55.8, 18.27), (-221.3, -55.8, 18.20), .16, "lamp_warm", 12)
    m.tube((-220.6, -56.2, 16.5), (-220.6, -56.2, 16.95), .04, "metal_dark", 6)
    m.box(-220.85, -220.35, -56.45, -55.95, 16.95, 17.03, "seat")
    m.box(-220.9, -220.83, -56.45, -55.95, 17.03, 17.5, "seat")


def dish(m, centre, normal, radius, mat="light_grey", drum=.0):
    """Parabolic antenna: shallow bowl looking along `normal` (t, s), optional drum with a flat cover."""
    k = math.hypot(*normal)
    n = (normal[0] / k, normal[1] / k)
    side = (-n[1], n[0])
    at = lambda r, w, d: (centre[0] + side[0] * r * math.cos(w) + n[0] * d, centre[1] + side[1] * r * math.cos(w) + n[1] * d, centre[2] + r * math.sin(w))
    rings = [(radius * q, -.28 * radius * (1 - q * q)) for q in (.0, .35, .7, 1.0)]
    N = 20
    for (r0, d0), (r1, d1) in zip(rings, rings[1:]):
        for i in range(N):
            w0, w1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
            q = [at(r0, w0, d0), at(r1, w0, d1), at(r1, w1, d1), at(r0, w1, d0)] if r0 else [at(0, 0, d0), at(r1, w0, d1), at(r1, w1, d1)]
            m.double(q, mat)
    if drum:
        for i in range(N):
            w0, w1 = 2 * math.pi * i / N, 2 * math.pi * (i + 1) / N
            m.double([at(radius, w0, 0), at(radius, w1, 0), at(radius, w1, drum), at(radius, w0, drum)], mat)
            m.double([at(0, 0, drum), at(radius, w0, drum), at(radius, w1, drum)], "white")
    else:
        for w in (.6, 2.7, 4.7):
            m.tube(at(radius * .9, w, -.02), at(0, 0, radius * .75), .012, "metal_grey", 5)
        m.tube(at(0, 0, radius * .72), at(0, 0, radius * .82), .06, "metal_grey", 8)
    return at


def antennas(m):
    # drum of the radio link on the north corner of the balcony, white cover with the name of its maker towards the apron and the terminal
    m.tube((-217.05, -51.50, 13.2), (-217.05, -51.50, 15.9), .06, "metal_dark", 8)
    for z in (13.4, 13.8):                                                       # held by the edge of the balcony
        m.tube((-217.05, -51.46, z), (-217.05, -52.0, z), .04, "metal_dark", 6)
    for z in (14.6, 15.4):
        m.tube((-217.05, -51.50, z), (-216.95, -50.95, z), .045, "metal_dark", 8)
    at = dish(m, (-216.95, -50.90, 15.02), (.77, .64), 1.0, "light_grey", .42)
    k = math.hypot(.77, .64)
    m.text("ENTELCOM", .36, at(0, 0, .435), (.77 / k, .64 / k), "ink_drum", 0, stretch=1.15, font=c.DIN)
    for w in (-.5, 3.6):
        m.tube(at(.9, w, .02), (-217.1, -52.4, 14.9), .02, "metal_dark", 5)
    # grey dish south of the shaft, turned to the apron, and a small one on the old roof
    m.tube((-224.2, -59.0, 12.0), (-224.2, -60.0, 12.0), .05, "metal_grey", 8)
    m.tube((-224.2, -59.9, 11.2), (-224.2, -59.9, 12.5), .05, "metal_grey", 8)
    dish(m, (-224.0, -60.15, 12.0), (.62, -.78), .95, "light_grey")
    m.tube((-222.8, -67.5, ROOF - .1), (-222.8, -67.5, 9.85), .04, "metal_grey", 8)
    dish(m, (-222.65, -67.5, 9.85), (.9, .3), .46, "light_grey")
    m.tube((-222.6, -58.7, 10.4), (-222.6, -59.3, 10.4), .04, "metal_grey", 8)
    dish(m, (-222.6, -59.35, 10.4), (.15, -1), .55, "white")
    # lattice mast on the land side of the balcony, with the white pole that passes the cab
    t0, t1, s0, s1 = -226.25, -225.45, -55.85, -55.05
    legs = [(t0, s0), (t1, s0), (t1, s1), (t0, s1)]
    z0, z1, n = 12.95, 16.15, 5
    for t, s in legs:
        m.tube((t, s, z0), (t, s, z1), .032, "mast_red", 6)
    for i in range(n + 1):
        z = z0 + (z1 - z0) * i / n
        for p, q in zip(legs, legs[1:] + legs[:1]):
            m.tube((*p, z), (*q, z), .016, "mast_red", 5)
            if i < n:
                m.tube((*p, z), (*q, z + (z1 - z0) / n), .014, "mast_red", 4)
    c0 = ((t0 + t1) / 2, (s0 + s1) / 2)
    m.box(t0 - .02, t1 + .02, s0 - .02, s1 + .02, 13.98, 14.04, "mast_red")
    m.tube((*c0, 14.0), (*c0, 18.6), .075, "metal_white", 8)
    m.tube((*c0, 18.6), (*c0, 26.0), .030, "metal_white", 6, .008)
    for z in (16.9, 17.5, 18.1):
        m.pipe([(c0[0], c0[1], z), (c0[0], c0[1] + .55, z - .05), (c0[0], c0[1] + .55, z + .35)], .012, "metal_white", 5)
    m.tube((c0[0], c0[1], 17.9), (-225.3, c0[1], 17.9), .02, "metal_grey", 5)
    # roof, triangulated on the photos of 2020 and 2024: whips, banded mast with floodlight, orange beacon, lamps on bent arms, forked and tall aerials
    R = 18.57

    def whip(t, s, h, foot=.8, r=.014, mat="metal_grey"):
        m.tube((t, s, R - .25), (t, s, R + foot), .03, mat, 6)
        m.tube((t, s, R + foot), (t, s, R + h), r, mat, 5)

    def bent(t, s, h, dt, ds, rise=.45, cam=True):
        m.pipe([(t, s, R - .25), (t, s, R + h), (t + dt * .55, s + ds * .55, R + h + rise), (t + dt, s + ds, R + h + rise)], .022, "metal_grey", 6)
        if cam:
            m.tube((t + dt, s + ds, R + h + rise - .20), (t + dt, s + ds, R + h + rise + .03), .085, "metal_white", 8)
            m.tube((t + dt, s + ds, R + h + rise - .27), (t + dt, s + ds, R + h + rise - .20), .06, "black", 8)

    whip(-218.4, -58.9, 3.0, 1.35)
    whip(-219.6, -56.6, 2.7)
    whip(-220.6, -55.2, 3.1)
    whip(-220.4, -54.9, 2.5)
    whip(-221.2, -54.9, 6.4, 1.8, .020)
    whip(-221.0, -54.55, 6.1, 1.6, .014)
    for z in (3.4, 5.4):
        m.tube((-221.2, -54.9, R + z), (-221.0, -54.55, R + z), .012, "metal_grey", 5)
    m.box(-221.0, -220.3, -55.25, -54.85, R + .35, R + .42, "metal_grey")
    t, s = -218.7, -57.4                                                       # banded mast: box, floodlight, small arm
    for i in range(6):
        m.tube((t, s, R + (.46 * i or -.25)), (t, s, R + .46 * (i + 1)), .055, "mast_red" if i % 2 == 0 else "metal_white", 8)
    m.box(t - .16, t + .16, s + .03, s + .42, R + .30, R + 1.05, "metal_white")
    m.box(t - .30, t + .24, s - .92, s + .12, R + 1.72, R + 1.86, "light_grey")
    m.tube((t, s, R + 2.55), (t, s - .55, R + 2.55), .02, "metal_grey", 5)
    m.box(t - .11, t + .11, s - .66, s - .44, R + 2.48, R + 2.80, "light_grey")
    m.tube((t, s, R + 2.50), (t, s + .85, R + 2.42), .014, "metal_white", 5)
    m.tube((t, s + .85, R + 2.42), (t, s + .85, R + 2.90), .012, "metal_white", 5)
    bent(-218.3, -58.2, .55, .10, .75, .35)
    bent(-221.0, -57.0, 1.35, .25, 1.15, .40, False)
    bent(-224.0, -52.8, .95, -.35, -.55, .28)
    t, s = -218.6, -53.4                                                       # forked aerial
    m.tube((t, s, R - .25), (t, s, R + 1.10), .075, "metal_dark", 8)
    m.tube((t, s, R + 1.10), (t, s, R + 1.75), .045, "metal_grey", 8)
    m.tube((t, s - .52, R + 1.75), (t, s + .52, R + 1.75), .022, "metal_dark", 6)
    for d in (-1, 1):
        m.pipe([(t, s, R + 1.25), (t, s + d * .42, R + 1.42), (t, s + d * .52, R + 1.75)], .016, "metal_grey", 5)
        m.tube((t, s + d * .52, R + 1.70), (t, s + d * .52, R + 2.05), .035, "metal_dark", 6)
        m.tube((t, s + d * .52, R + 2.05), (t, s + d * .52, R + 3.2), .014, "metal_grey", 5)
    m.tube((-218.0, -52.7, R - .2), (-218.0, -52.7, R + .62), .02, "metal_grey", 6)
    m.tube((-218.0, -52.7, R + .62), (-218.0, -52.7, R + .86), .07, "light_grey", 8)
    t, s = -222.6, -57.2                                                       # beacon
    for k in (0, 1, 2):
        w = 2 * math.pi * k / 3
        m.tube((t + .17 * math.cos(w), s + .17 * math.sin(w), R - .2), (t + .13 * math.cos(w), s + .13 * math.sin(w), R + .22), .02, "metal_dark", 5)
    m.tube((t, s, R + .20), (t, s, R + .74), .20, "orange", 14)
    m.tube((t, s, R + .74), (t, s, R + .98), .24, "orange", 14, .16)
