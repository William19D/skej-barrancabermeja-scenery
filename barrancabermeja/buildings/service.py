"""Fire station, vaults, tank and small constructions of SKEJ. Plans from the satellite; fronts of the fire station from photos and videos of 2022-2025.
Walls and heights of what only the satellite shows (fuel plant, houses, huts, VOR) are plain on purpose: see research/evidence.md."""
import math

from aptkit import pieces as pc
from aptkit.mesh import Mesh

import common as c
from common import F0

FL = .08


def build(ap, b):
    m = Mesh(b["name"] + "_body", b["name"])
    key = b["name"].lower()
    house(m, *HOUSES[key]) if key in HOUSES else globals()[key](m)
    m.done(30)


# ------------------------------------------------------------------------------------------------ fire station
def bomberos(m):
    A, L, N, S = c.frames(m)
    # white cube: the upper floor flies over the lower one towards the apron and the south
    t0, t1, s0, s1, top, mid = -228.4, -216.8, -10.0, -3.4, 6.70, 2.75
    f, s, n, l = A(t1), S(s0), N(s1), L(t0)
    up = [(-9.85, -7.38), (-6.95, -4.48)]                                        # four sashes each: two closed with white panels, two of dark glass
    pc.wall(f, s0, s1, mid, top, "worn_white", [(*w, 3.95, 5.28) for w in up], .2, "interior_wall")
    for x0, x1 in up:
        x = x0 + 1.22
        f.box(x0, x, -.12, -.05, 3.95, 5.28, "band_white")
        f.box(x0 + .66, x0 + .69, -.06, -.035, 3.95, 5.28, "joint")
        pc.window(f, (x, x1, 3.95, 5.28), 2, sill=None, glass="glass_brown", frame="slat_dark")
        f.box(x0 - .05, x1 + .05, -.02, .06, 3.87, 3.95, "band_white")
    c.room(f, s0 + .3, s1 - .3, 3.0, 6.0, 3.2, -.21, lamps=2)
    pc.wall(s, t0, t1, mid, top, "worn_white", (), .2)
    pc.wall(n, -t1, -t0, mid, top, "worn_white", (), .2)
    pc.wall(l, -s1, -s0, F0, top, "old_white", [(4.4, 6.0, 4.0, 5.2), (7.2, 8.8, 4.0, 5.2)], .2, "interior_wall")
    for a in (4.4, 7.2):
        pc.window(l, (a, a + 1.6, 4.0, 5.2), 2)
        c.room(l, a - .1, a + 1.7, 3.6, 5.5, 1.5, -.21, lamps=0)
    g, k = A(t1 - 1.0), S(s0 + 1.1)
    pc.wall(g, s0 + 1.1, s1, F0, mid, "old_white", [(-7.40, -3.9, 1.28, 2.62)], .2, "interior_wall")
    pc.window(g, (-7.40, -3.9, 1.28, 2.62), 4, sill=None, glass="glass_brown", frame="slat_dark")
    c.room(g, -7.6, -3.7, .4, 2.6, 2.4, -.21, lamps=1)
    pc.wall(k, t0, t1 - 1.0, F0, mid, "old_white", [(-227.6, -225.3, FL, 2.4), (-222.0, -221.1, FL, 2.2)], .2, "interior_wall")
    pc.door(k.at(0, 0, FL), -227.6, -225.3, 2.3, 2, "navy_door", glass="glass_dark")
    pc.door(k.at(0, 0, FL), -222.0, -221.1, 2.1, 1, "grey_panel")
    for fr, a0, a1 in ((g, s0 + 1.1, s1), (k, t0, t1 - 1.0)):                     # dark skirting
        cuts = [a0, a1] if fr is g else [a0, -227.6, -225.3, -222.0, -221.1, a1]
        for x0, x1 in zip(cuts[::2], cuts[1::2]):
            fr.box(x0, x1, -.01, .012, .0, .38, "slat")
    m.flat([(t0, s0), (t1, s0), (t1, s1), (t0, s1)], mid, "soffit", up=False)
    pc.strip_light(k, -223.8, .55, mid, 1.2)
    k.box(-218.6, -218.0, -.01, .20, .75, 1.65, "red")
    k.box(-218.54, -218.06, .19, .21, .85, 1.55, "glass_dark")
    m.flat([(t0 + .2, s0 + .2), (t1 - .2, s0 + .2), (t1 - .2, s1 - .2), (t0 + .2, s1 - .2)], top - .30, "roof_stain")
    for t, w in ((-223.6, 1.5), (-223.9, 1.1)):
        m.box(t - w / 2, t + w / 2, -8.8 + (0 if w > 1.2 else 2.0), -7.4 + (0 if w > 1.2 else 2.0), top - .32, top + .55, "light_grey")
    m.tube((-222.6, -4.4, top - .3), (-222.6, -4.4, top + 3.6), .035, "metal_grey", 6)

    # truck bay between the cube and the green building: dark sheet roof, sign band
    bay = (-3.4, 1.3)
    fb = A(-217.6)
    pc.roof_sheet(fb, bay[0] + .02, bay[1] - .02, [(.55, 4.35), (-10.9, 4.95)], .07, "sheet_dark", "poly_under", "metal_grey")
    for i in range(5):                                                           # translucent sheets
        m.face([fb.p(-2.9 + (i % 2) * 2.2, -1.4 - 2.0 * i, 4.500 + .105 * i), fb.p(-1.9 + (i % 2) * 2.2, -1.4 - 2.0 * i, 4.500 + .105 * i),
                fb.p(-1.9 + (i % 2) * 2.2, -2.6 - 2.0 * i, 4.500 + .105 * i), fb.p(-2.9 + (i % 2) * 2.2, -2.6 - 2.0 * i, 4.500 + .105 * i)], "poly")
    fb.box(bay[0], bay[1], .0, .12, 3.55, 4.25, "band_white")
    fb.text("BOMBEROS AERONÁUTICOS", .36, (bay[0] + bay[1]) / 2, 3.90, "ink_red", .135)
    for a in (bay[0] + .12, bay[1] - .12):
        fb.box(a - .12, a + .12, -.12, .12, F0, 4.2, "band_white")
    pc.wall(A(-228.4), bay[0], bay[1], F0, 4.8, "old_white", (), .2)
    m.flat([(-228.2, bay[0]), (-217.3, bay[0]), (-217.3, bay[1]), (-228.2, bay[1])], .03, "concrete_old")
    for t in (-225.5, -220.5):
        pc.strip_light(A(t), -1.05, 0, 4.15, 1.25)
        m.box(t - .05, t + .05, bay[0], bay[1], 4.14, 4.30, "metal_grey")

    # green building: gable roof with the ridge towards the apron, white front with glazed upper part, porch on posts
    g0, g1, gb, gf = 1.3, 8.5, -228.4, -217.4
    ridge, eave, mid_s = 5.35, 3.55, (1.3 + 8.5) / 2
    fg = A(gf)
    holes = [(1.9, 3.0, FL, 2.3), (3.4, 5.2, .95, 2.3), (5.6, 7.9, .95, 2.3), (2.0, 4.6, 2.55, 3.35), (5.2, 7.8, 2.55, 3.35)]
    pc.wall(fg, g0, g1, F0, eave, "old_white", holes, .2, "interior_wall")
    pc.door(fg.at(0, 0, FL), 1.9, 3.0, 2.2, 1, "metal_white", glass="glass_dark")
    for h, p in zip(holes[1:], (2, 3, 3, 3)):
        pc.window(fg, h, p, sill=None)
    c.room(fg, g0 + .3, g1 - .3, .05, 3.45, 3.0, -.21, lamps=2)
    for fr in (fg, A(gb + .2)):
        fr.extrude([(0, eave), (-.2, eave), (-.2, eave + .01), (0, eave + .01)], g0, g1, "old_white")
        fr.face([(g0, 0, eave), (g1, 0, eave), (mid_s, 0, ridge)], "old_white")
        fr.face([(g1, -.2, eave), (g0, -.2, eave), (mid_s, -.2, ridge)], "old_white")
    pc.wall(L(gb), -g1, -g0, F0, eave, "old_white", (), .2)
    pc.wall(N(g1), 217.4, 228.4, F0, eave, "old_white", (), .2)
    pc.wall(S(g0), gb, gf, F0, eave, "old_white", (), .2)
    r = pc.Frame(m, (0, 0), (1, 0))                                               # a = t, b = -s
    k_ = (ridge - eave) / (mid_s - g0)
    pc.roof_sheet(r, gb - .35, gf + .55, [(-g1 - .35, eave - .35 * k_ + .08), (-mid_s, ridge + .08), (-g0 + .35, eave - .35 * k_ + .08)], .07, "fire_green", "poly_under", "fire_green")
    pc.roof_sheet(r, gf + .1, -212.4, [(-4.7, 2.62), (-1.5, 2.62)], .07, "fire_green", "poly_under", "band_white")
    for s_ in (1.65, 4.55):
        for t in (-212.7, -215.0):
            m.box(t - .07, t + .07, s_ - .07, s_ + .07, F0, 2.58, "band_white")
    m.prism([(-217.4, 1.3), (-212.2, 1.3), (-212.2, 4.9), (-217.4, 4.9)], -.3, .06, "concrete")
    pc.wall_light(fg, 1.55, 2.4)


def bovedas(m):
    """Five white barrel vaults; the apron ends have a dark-blue glazed arch over a white wall with doors (video of 2022). Later white flat carport in front."""
    A, L, N, S = c.frames(m)
    t0, t1, s0, w, spring, rise = -228.8, -217.0, 8.5, 4.0, 3.15, 1.45
    f, back = A(t1), L(t0)
    r = pc.Frame(m, (0, 0), (1, 0))
    arc = lambda i, n=12: [(s0 + w * i + w * (.5 - .5 * math.cos(math.pi * k / n)), spring + rise * math.sin(math.pi * k / n) ** .9) for k in range(n + 1)]
    for i in range(5):
        a0, a1 = s0 + w * i, s0 + w * (i + 1)
        pts = arc(i)
        prof = sorted((-s, z + .10) for s, z in pts)
        pc.roof_sheet(r, t0 - .35, t1 + .45, prof, .10, "vault_white", "ceiling", "vault_white", ribs=False)
        if i in (0, 1):
            hole = (a0 + .35, a1 - .35, FL, 2.75) if i == 0 else (a0 + .5, a1 - .5, 1.0, 2.0)
        elif i == 2:
            hole = (a0 + .8, a0 + 1.8, FL, 2.3)
        else:
            hole = (a0 + .7, a1 - .7, 1.0, 2.0)
        extra = [(a0 + .4, a1 - .4, 2.35, 2.85)] if i in (1, 2) else []
        pc.wall(f, a0, a1, F0, spring, "old_white", [hole, *extra], .2, "interior_wall")
        if i == 0:
            c.grid(f, hole[0], hole[1], 2.25, 2.75, 3, 1, -.12, "glass_dark", .06, "vault_blue")
            pc.door(f.at(0, 0, FL), hole[0], hole[1], 2.17, 3, "vault_blue", glass="glass_dark")
        elif i == 2:
            pc.door(f.at(0, 0, FL), hole[0], hole[1], 2.2, 1, "grey_panel")
        else:
            pc.window(f, hole, 4)
        for h in extra:
            pc.window(f, h, 5, sill=None)
        c.room(f, a0 + .15, a1 - .15, .05, spring - .05, 3.0, -.21, lamps=1)
        for fr, flip in ((f, 1), (back, -1)):                                     # arch: blue glass with bars, white edge
            b = -.05
            line = [(s * flip, z) for s, z in pts][::flip]
            base = [(line[0][0], spring), (line[-1][0], spring)]
            mid = ((base[0][0] + base[1][0]) / 2, spring)
            for p, q in zip(line, line[1:]):
                tri = [(q[0], b, q[1]), (p[0], b, p[1]), (mid[0], b, mid[1])]
                fr.face(tri, "vault_blue" if flip > 0 else "old_white")
            if flip > 0:
                for k in range(1, 6):
                    a = a0 + w * k / 6
                    h = max(z for s, z in pts) if k == 3 else spring + rise * math.sin(math.acos(max(-1, min(1, 1 - 2 * k / 6)))) ** .9
                    f.box(a - .02, a + .02, b, b + .03, spring, h - .04, "metal_grey")
        pc.wall(back, -a1, -a0, F0, spring, "old_white", [(-a1 + 1.2, -a0 - 1.2, 1.2, 2.2)], .2)
        pc.window(back, (-a1 + 1.2, -a0 - 1.2, 1.2, 2.2), 2)
        c.room(back, -a1 + 1.0, -a0 - 1.0, .9, 2.5, 1.2, -.21, lamps=0)
        f.box(a0 - .10, a0 + .10, -.3, .30, F0, spring + .05, "old_white")
    f.box(28.4, 28.6, -.3, .30, F0, spring + .05, "old_white")
    pc.wall(N(28.5), -t1, -t0, F0, spring, "old_white", (), .2)
    pc.wall(S(s0), t0, t1, F0, spring, "old_white", (), .2)
    pc.ac_unit(f, 13.2, .10, 2.95, .8, .32, .60, 1)
    for a in (13.3, 13.85):
        f.box(a, a + .05, -.02, .42, 2.90, 2.97, "metal_grey")
    # carport
    x0, x1, y0, y1 = -216.4, -205.0, 8.7, 16.8
    m.prism([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], 3.30, 3.48, "vault_white", "vault_white", bottom=True)
    for t in (x0 + .5, (x0 + x1) / 2, x1 - .4):
        for s in (y0 + .4, y1 - .4):
            m.box(t - .08, t + .08, s - .08, s + .08, F0, 3.32, "post_white")
        m.box(t - .06, t + .06, y0 + .1, y1 - .1, 3.10, 3.31, "post_white")
    for t in (-213.4, -207.9):
        pc.strip_light(A(t), 12.7, 0, 3.30, 1.25)


def cubierta_norte(m):
    """Open shed between the trees north of the vaults: corrugated roof with white strips, white wall behind."""
    A, L, N, S = c.frames(m)
    f = S(34.0)
    pc.roof_sheet(f, -227.8, -215.9, [(.35, 2.95), (-5.0, 3.55)], .07, "roof_zinc", "poly_under", "metal_grey")
    for i in range(7):
        a = -227.0 + 1.55 * i
        f.face([(a, .3, 2.94), (a + .45, .3, 2.94), (a + .45, -4.9, 3.60), (a, -4.9, 3.60)], "poly")
    pc.wall(f.at(0, -4.8), -227.5, -216.2, F0, 3.45, "old_white", (), .2)
    for a in (-227.4, -223.7, -220.0, -216.3):
        f.box(a - .06, a + .06, -.06, .06, F0, 2.95, "metal_grey")
    m.flat([(-227.6, 34.0), (-216.0, 34.0), (-216.0, 38.7), (-227.6, 38.7)], .04, "concrete_old")


def tanque_elevado(m):
    """White water tank on columns with a railing and a siren on the roof, inside its low enclosure (photo of 2025 from an aircraft).
    Place: on the satellite image high things lean away from their foot (control tower: -.14 t, +.21 s per metre) and shadows fall to the
    south (-.15 t, -.55 s per metre). Roof and shadow of the tank give the same foot, +-0.7 m."""
    A, L, N, S = c.frames(m)
    t, s = -241.2, 43.8
    for x in (-1.95, 1.95):
        for y in (-1.95, 1.95):
            m.box(t + x - .22, t + x + .22, s + y - .22, s + y + .22, F0, 13.1, "old_white")
    for z in (4.6, 8.8):
        for y in (-1.95, 1.95):
            m.box(t - 1.95, t + 1.95, s + y - .15, s + y + .15, z, z + .4, "old_white")
            m.box(t + y - .15, t + y + .15, s - 1.95, s + 1.95, z, z + .4, "old_white")
    m.box(t - 2.4, t + 2.4, s - 2.7, s + 2.7, 13.0, 13.35, "old_white")
    m.box(t - 2.2, t + 2.2, s - 2.5, s + 2.5, 13.34, 15.6, "old_white", "roof_stain")
    pc.railing(pc.Frame(m, (t, s), (1, 0)), [(-2.1, -2.4, 0), (2.1, -2.4, 0), (2.1, 2.4, 0), (-2.1, 2.4, 0), (-2.1, -2.4, 0)], 15.6, .95, "metal_white", 1.4)
    m.tube((t + .6, s - .4, 15.6), (t + .6, s - .4, 17.0), .05, "metal_grey", 8)
    m.tube((t + .25, s - .4, 17.05), (t + .95, s - .4, 17.05), .28, "light_grey", 14, .28)
    for y in (-.22, .22):                                                        # ladder on the north side, clear of the room at the foot
        m.box(t + y - .02, t + y + .02, s + 2.67, s + 2.73, 1.0, 15.7, "metal_grey")
    for i in range(46):
        m.box(t - .22, t + .22, s + 2.68, s + 2.72, 1.2 + .31 * i, 1.225 + .31 * i, "metal_grey")
    m.pipe([(t - 1.0, s, 13.1), (t - 1.0, s, .2)], .09, "metal_white", 8)
    # white pump room at the foot; its door looks at the gap of the low wall
    t0, t1, s0, s1 = -241.3, -237.7, 41.0, 46.0
    f = S(s0)
    pc.wall(f, t0, t1, F0, 2.7, "old_white", [(-240.6, -239.7, FL, 2.15), (-239.2, -238.2, 1.0, 2.0)], .18)
    pc.door(f.at(0, 0, FL), -240.6, -239.7, 2.07, 1, "grey_panel")
    pc.window(f, (-239.2, -238.2, 1.0, 2.0), 2)
    pc.wall(A(t1), s0, s1, F0, 2.7, "old_white", (), .18)
    pc.wall(N(s1), -t1, -t0, F0, 2.7, "old_white", (), .18)
    pc.wall(L(t0), -s1, -s0, F0, 2.7, "old_white", (), .18)
    m.box(t0 - .3, t1 + .3, s0 - .3, s1 + .15, 2.68, 2.85, "band_white", "roof_stain")
    # white ground cistern beside it, with a raised cover (satellite image; heights supposed from the short shadow)
    m.box(-252.0, -244.6, 39.4, 45.8, F0, .9, "old_white", "roof_stain")
    m.box(-250.1, -245.3, 42.0, 44.4, .88, 2.6, "old_white", "light_grey")
    o = [(-239.5, 38.9), (-237.2, 38.9), (-237.2, 46.3), (-252.4, 46.3), (-252.4, 38.9), (-240.8, 38.9)]
    for p, q in zip(o, o[1:]):
        fr = pc.facade(m, p, q)
        fr.box(-.08, fr.length + .08, -.08, .08, F0, 1.0, "old_white")


def porteria_parqueo(m):
    """Pay booth of the car park: grey base, glass, white roof that flies over both lanes (Street View of 2025)."""
    A, L, N, S = c.frames(m)
    t0, t1, s0, s1 = -287.6, -285.6, -45.6, -41.2
    m.prism([(-288.0, -47.6), (-285.2, -47.6), (-285.2, -39.4), (-288.0, -39.4)], -.3, .16, "concrete")
    fr = [(A(t1), s0, s1), (L(t0), -s1, -s0), (N(s1), -t1, -t0), (S(s0), t0, t1)]
    for i, (f, a0, a1) in enumerate(fr):
        door = i == 3
        h = [(a0 + .5, a1 - .5, .16, 2.25)] if door else [(a0 + .12, a1 - .12, 1.05, 2.35)]
        pc.wall(f, a0, a1, F0, 2.6, "paint_grey", h, .12, "interior_wall")
        if door:
            pc.door(f.at(0, 0, .16), a0 + .5, a1 - .5, 2.09, 1, "metal_white", glass="glass_dark", depth=.05)
        else:
            pc.window(f, h[0], 3 if a1 - a0 > 3 else 2, depth=.05, sill=None)
    m.flat([(t0 + .1, s0 + .1), (t1 - .1, s0 + .1), (t1 - .1, s1 - .1), (t0 + .1, s1 - .1)], .2, "concrete")
    m.box(-287.5, -285.7, -45.5, -41.3, 2.55, 2.62, "ceiling")
    m.box(-288.1, -284.2, -47.9, -39.3, 2.62, 2.92, "band_white", "roof_stain")
    pc.strip_light(A(-286.6), -43.4, 0, 2.55, 1.2)
    pc.counter(A(-286.0).at(0, 0, .16), -43.4, -.4, 2.6, belt=False, mat="light_grey")


def cubierta_blanca(m):
    """White cover over the vehicle gate of the south yard: arched light sheet on white posts, turned 15 degrees. The satellite shows the lane, 6.5 m wide with its
    arrow and edge line, going under the south half. No picture shows the posts: three rows, on the south verge, on the kerb north of the lane and at the north end."""
    q = [(-248.4, -112.8), (-244.7, -99.8), (-235.4, -102.4), (-238.9, -115.2)]
    f = pc.facade(m, q[0], q[1])                                                   # a towards north, outside = east (b from 0 to the other side)
    w = 9.6
    n = 10
    z = lambda b: 3.65 + .75 * (1 - ((b - w / 2) / (w / 2)) ** 2)
    pc.roof_sheet(f, 0, f.length, [(w * i / n, z(w * i / n)) for i in range(n + 1)], .05, "poly", "poly_under", "metal_white", pitch=.6)
    for a in (.35, 7.55, f.length - .35):
        for b in (.3, w / 2, w - .3):
            f.box(a - .08, a + .08, b - .08, b + .08, F0, 3.66, "post_white")
            f.box(a - .22, a + .22, b - .22, b + .22, -.3, .16, "concrete")
        for i in range(n):
            b0, b1 = w * i / n, w * (i + 1) / n
            f.tube((a, max(b0, .3), z(max(b0, .3)) - .12), (a, min(b1, w - .3), z(min(b1, w - .3)) - .12), .05, "post_white", 6)
    for b in (.3, w - .3):
        f.box(.05, f.length - .05, b - .05, b + .05, 3.50, 3.64, "post_white")
    for a in (f.length * .25, f.length * .75):
        pc.strip_light(f, a, w / 2, z(w / 2) - .04, 1.25)


# ------------------------------------------------------------------------------------------------ fuel plant, seen from above
def planta_combustible(m):
    """Walled yard with two horizontal white tanks, pipes and pumps, office with a tile roof, dark shed. Only the satellite shows it."""
    wall = [(-217.4, -193.0), (-192.2, -209.4), (-180.6, -190.4), (-190.0, -184.6), (-206.0, -183.4)]
    for p, q in zip(wall, wall[1:]):
        f = pc.facade(m, p, q)
        f.box(-.10, f.length + .10, -.10, .10, F0, 1.1 if p != wall[0] else 2.2, "concrete_old", "concrete_light")
    for (t, s), (dt, ds), ln in (((-197.9, -199.7), (.50, .866), 8.2), ((-193.7, -203.0), (.50, .866), 6.4), ((-179.0, -184.0), (1, 0), 4.6)):
        r = 1.2 if ln > 5 else 1.05
        z = 1.95
        p, q = (t - dt * ln / 2, s - ds * ln / 2), (t + dt * ln / 2, s + ds * ln / 2)
        m.tube((*p, z), (*q, z), r, "metal_white", 24, caps=False)
        for e, d in ((p, -1), (q, 1)):
            for r0, r1, k0, k1 in ((r, r * .72, 0, .22), (r * .72, .02, .22, .34)):
                m.tube((e[0] + dt * d * k0, e[1] + ds * d * k0, z), (e[0] + dt * d * k1, e[1] + ds * d * k1, z), r0, "metal_white", 24, r1, caps=False)
        fr = pc.Frame(m, (t, s), (dt, ds))
        for a in (-ln * .3, ln * .3):
            fr.box(a - .15, a + .15, -r * .85, r * .85, F0, z - r * .55, "concrete")
        m.tube((t, s, z + r - .05), (t, s, z + r + .22), .30, "metal_white", 14)
        fr.box(ln * .12, ln * .12 + .9, -.35, .35, z + r - .06, z + r + .06, "metal_grey")
    k = pc.Frame(m, (-189.6, -191.0), (.50, .866))
    k.box(-1.9, 1.9, -1.5, 1.5, F0, 2.5, "old_white", "vault_white")               # white box in the middle of the pipes
    k.box(-2.1, 2.1, -1.7, 1.7, 2.45, 2.6, "band_white", "vault_white")
    for b in (2.5, 3.1, 3.7):
        k.tube((-6.0, b, .55), (5.0, b, .55), .08, "metal_white", 8)
    for b in (-2.6, -3.3):
        k.tube((-9.0, b, .55), (4.2, b, .55), .08, "metal_white", 8)
    for a in (-5.5, -2.5, .5, 3.5):
        k.box(a - .08, a + .08, 2.3, 3.9, F0, .50, "concrete_old")
        k.box(a - .08, a + .08, -3.5, -2.4, F0, .50, "concrete_old")
    for a in (-1.2, .4, 2.0):
        k.box(a - .35, a + .35, 4.3, 5.1, F0, .9, "light_grey")
        k.tube((a, 4.7, .9), (a, 4.7, 1.3), .16, "red", 10)
    # office: orange tiles to the east, flat dark roof to the west
    A, L, N, S = c.frames(m)
    pc.wall(A(-156.5), -204.6, -194.6, F0, 3.0, "old_white", [(-203.4, -201.8, 1.0, 2.1), (-200.4, -199.5, FL, 2.15), (-198.0, -196.4, 1.0, 2.1)], .18)
    for a in (-203.4, -198.0):
        pc.window(A(-156.5), (a, a + 1.6, 1.0, 2.1), 2)
    pc.door(A(-156.5).at(0, 0, FL), -200.4, -199.5, 2.07, 1, "navy_door")
    pc.wall(L(-163.8), 194.6, 204.6, F0, 3.9, "old_white", (), .18)
    for f, a0, a1 in ((N(-194.6), 156.5, 163.8), (S(-204.6), -163.8, -156.5)):
        pc.wall(f, a0, a1, F0, 3.0, "old_white", (), .18)
        z = (2.98, 3.92) if a0 > 0 else (3.92, 2.98)
        f.extrude([(0, 2.98), (-.18, 2.98), (-.18, 2.99), (0, 2.99)], a0, a1, "old_white")
        f.face([(a0, 0, 2.98), (a1, 0, 2.98), (a1, 0, z[1]), (a0, 0, z[0])], "old_white")
    pc.roof_sheet(A(-160.0), -205.2, -194.0, [(4.1, 2.92), (-3.9, 4.08)], .10, "house_orange", "wood", "house_orange", pitch=.24)
    m.prism([(-171.0, -205.4), (-163.7, -205.4), (-163.7, -194.4), (-171.0, -194.4)], 2.75, 2.95, "band_white", "roof_dark", bottom=True)
    for t in (-170.7, -167.3):
        for s in (-205.0, -200.0, -194.8):
            m.box(t - .09, t + .09, s - .09, s + .09, F0, 2.77, "band_white")
    # long dark shed against the east fence, small tiled house to the north
    f = L(-156.0)
    pc.roof_sheet(f, 196.0, 217.6, [(.2, 2.55), (-4.2, 3.05)], .06, "sheet_dark", "sheet_dark", "sheet_dark")
    for a in (196.4, 201.6, 206.8, 212.0, 217.2):
        f.box(a - .06, a + .06, -.06, .06, F0, 2.52, "metal_grey")
        f.box(a - .06, a + .06, -4.06, -3.94, F0, 2.96, "metal_grey")
    house(m, (-163.0, -186.0), (-156.7, -186.0), 4.4, 2.6, 3.5, "old_white", "house_orange")
    house(m, (-156.4, -188.8), (-153.0, -188.8), 2.6, 2.3, 0, "old_white", "house_pink")


def vor(m):
    """Doppler VOR/DME: ring of antennas, central dome and counterpoise. Plan from the satellite; heights from the usual size of this equipment."""
    c0, n = (-114.0, 473.6), 16
    ring = lambda r, z, k=n: [(c0[0] + r * math.cos(2 * math.pi * i / k), c0[1] + r * math.sin(2 * math.pi * i / k), z) for i in range(k)]
    m.prism([p[:2] for p in ring(13.2, 0)], -.4, .35, "concrete_old", "roof_stain")
    m.prism([p[:2] for p in ring(3.3, 0, 24)], .3, 1.15, "old_white", "roof_stain")
    for i, p in enumerate(ring(6.75, 0, 48)):
        m.tube((*p[:2], .33), (*p[:2], .95), .035, "metal_grey", 5)
        m.tube((*p[:2], .95), (*p[:2], 1.40), .13, "white", 8, .11)
    for q in (6.2, 7.3):
        pts = ring(q, .36, 48)
        for a, b in zip(pts, pts[1:] + pts[:1]):
            m.tube(a, b, .03, "metal_white", 4, caps=False)
    m.tube((*c0, 1.1), (*c0, 1.6), .22, "metal_grey", 10)
    m.tube((*c0, 1.6), (*c0, 2.1), .62, "white", 18, .62)
    m.tube((*c0, 2.1), (*c0, 2.45), .62, "white", 18, .15)
    house(m, (-100.6, 473.2), (-97.2, 475.6), 2.3, 2.4, 0, "old_white", "house_pink")
    m.tube((-103.6, 471.6, F0), (-103.6, 471.6, 7.0), .06, "metal_white", 8)
    m.tube((-103.6, 471.6, 7.0), (-103.6, 471.6, 8.4), .07, "white", 10)


def jardin_meteorologico(m):
    """Fenced lawn with two white shelters and an anemometer pole."""
    o = [(-299.4, 72.8), (-291.0, 62.6), (-283.2, 68.0), (-291.4, 78.4)]
    pc.fence(m, o, 1.5, 2.2, barbed=0, closed=True)
    for t, s in ((-292.4, 66.0), (-293.2, 71.6)):
        for x in (-.32, .32):
            for y in (-.32, .32):
                m.box(t + x - .03, t + x + .03, s + y - .03, s + y + .03, -.3, 1.25, "metal_white")
        f = pc.Frame(m, (t, s - .42), (1, 0))
        m.box(t - .42, t + .42, s - .42, s + .42, 1.22, 1.95, "metal_white")
        for k in range(6):
            m.box(t - .45, t + .45, s - .45, s + .45, 1.28 + .11 * k, 1.31 + .11 * k, "white")
        m.box(t - .52, t + .52, s - .52, s + .52, 1.95, 2.02, "white")
    m.tube((-288.0, 69.5, -.3), (-288.0, 69.5, 6.0), .04, "metal_white", 8)
    m.tube((-288.35, 69.5, 6.0), (-287.65, 69.5, 6.0), .015, "metal_dark", 5)
    for x in (-.33, .33):
        m.tube((-288.0 + x, 69.5, 6.0), (-288.0 + x, 69.5, 6.22), .05, "metal_dark", 8)


# ------------------------------------------------------------------------------------------------ houses around: position and roof from the satellite
def house(m, p, q, depth, eave, ridge, wall, roof):
    """Front from p (left, seen from outside) to q; ridge = 0 makes a flat slab."""
    w = math.dist(p, q)
    f = pc.facade(m, p, q)
    n = max(1, int((w - 1.6) / 2.8))
    door = w * .5 - .45
    wins = [] if w < 4 else [x for x in (w * .22 - .55, w * .78 - .55)]
    holes = [(door, door + .9, FL, 2.1)] + [(a, a + 1.1, 1.0, 2.05) for a in wins]
    pc.wall(f, 0, w, F0, eave, wall, holes, .18)
    pc.wall(f.at(w, 0, 0, 90), 0, depth, F0, eave, wall, (), .18)
    pc.wall(f.at(w, -depth, 0, 180), 0, w, F0, eave, wall, (), .18)
    pc.wall(f.at(0, -depth, 0, -90), 0, depth, F0, eave, wall, (), .18)
    f.face([(.1, -.1, .03), (.1, -depth + .1, .03), (w - .1, -depth + .1, .03), (w - .1, -.1, .03)][::-1], "concrete")
    f.box(door - .12, door + 1.02, -.17, .42, -.3, FL + .02, "concrete")                # doorstep
    pc.door(f.at(0, 0, FL), door, door + .9, 2.02, 1, "wood")
    for a in wins:
        pc.window(f, (a, a + 1.1, 1.0, 2.05), 2)
    if ridge:
        over, k = .45, (ridge - eave) / (depth / 2)
        for a0, a1 in ((0, .18), (w - .18, w)):
            f.extrude([(0, eave - .01), (-depth, eave - .01), (-depth / 2, ridge)], a0, a1, wall)
        pc.roof_sheet(f, -.4, w + .4, [(over, eave - k * over + .09), (-depth / 2, ridge + .09), (-depth - over, eave - k * over + .09)], .09, roof, "wood", roof, pitch=.3)
    else:
        f.box(-.25, w + .25, -depth - .25, .35, eave - .02, eave + .14, "band_white", roof)


HOUSES = {
    "caseta_vor": ((-86.8, 389.4), (-83.8, 389.4), 2.6, 2.4, 0, "old_white", "roof_stain"),
    "caseta_este": ((59.4, 858.0), (62.6, 858.0), 3.2, 2.4, 0, "old_white", "roof_old"),
    "casa_oeste_1": ((-326.7, 88.6), (-314.9, 101.4), 4.2, 2.6, 3.4, "cream_wall", "roof_zinc"),
    "casa_oeste_2": ((-316.3, 94.8), (-309.7, 89.6), 5.6, 2.7, 3.6, "cream_wall", "roof_zinc"),
    "casa_oeste_3": ((-267.6, 65.6), (-261.8, 64.9), 6.2, 2.7, 3.5, "cream_wall", "roof_zinc"),
    "bodega_norte": ((-259.1, 138.3), (-241.9, 133.0), 12.8, 3.6, 5.0, "cream_wall", "roof_dark"),
    "casa_sur_1": ((-285.2, -136.4), (-281.2, -136.4), 3.4, 2.5, 0, "cream_wall", "roof_old"),
    "casa_sur_2": ((-287.6, -133.0), (-281.8, -133.0), 2.9, 2.55, 0, "cream_wall", "roof_zinc"),
}
