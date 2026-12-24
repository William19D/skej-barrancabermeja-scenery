"""Terminal of SKEJ after the 2014-2016 enlargement: grey stair block, block with the letters, white wing and hall of the land side with its canopy.
Plan from the satellite, heights from eleven photos solved together (tools/README of research/cameras), +-0.3 m. The land side lies about 2 m higher
than the apron; the simulator's ground is flat there, so the hall is built from its own floor (roof 8.7 instead of 9.9 above the apron)."""
import math
import os

from aptkit import pieces as pc
from aptkit.mesh import Mesh, logo_layers

import common as c
from common import F0

T, TW = -211.9, -227.0                                                        # front of the block with the letters; line where the wing begins
S0, S1 = -43.4, -16.6                                                         # block
BT, BS, BN = -206.3, -46.0, -39.5                                             # stair block: front, south, north
TOP, BOX, WING, HALL = 8.46, 10.05, 7.05, 8.70
H0, H1, HT = -77.5, -43.4, -241.0                                             # hall
FL = .12


def logo(name):
    """Official mark of an airline (logos.json) for Frame.art()."""
    return logo_layers(os.path.join(os.path.dirname(os.path.abspath(__file__)), "logos.json"), name)


def build(ap, b):
    name = b["name"]
    block, wing, hall, inside, canopy = (Mesh(f"Terminal_{k}", name) for k in ("bloque", "ala", "sala", "interior", "marquesina"))
    letters_block(block)
    stair_box(block)
    white_wing(wing)
    land_hall(hall)
    hall_inside(inside)
    land_canopy(canopy)
    for m in (block, wing, hall, inside, canopy):
        m.done(30)


def letters_block(m):
    A, L, N, S = c.frames(m)
    f = A(T)
    o0, o1, z0, z1 = -36.25, -19.6, .68, 7.25                                  # opening of the grey frame
    way = (-39.18, -36.95, F0, 2.42)                                           # open way in for the passengers, beside the stair block (photos of 2020, 2024 and 2025)
    pc.wall(f, BN + .0, S1, F0, TOP, "taupe", [(o0, o1, z0, z1), way], .55, "taupe")
    for x0, x1, y0, y1 in ((o0 - .02, o0, z0, z1), (o1, o1 + .02, z0, z1)):
        f.box(x0, x1, -.56, -.01, y0, y1, "taupe")
    passage(f, way)
    c.joints(f, BN, S1, 7.3, TOP, (-36.75, -27.8, S1 - 2.6), ())
    c.joints(f, BN, S1, .1, 7.3, (-36.75, S1 - 2.6)[1:], ())
    c.joints(f, o1, S1, .1, TOP, (), (1.12, 4.25, 5.95))
    c.joints(f, BN, S1, 7.3, TOP, (), (7.72,))
    c.joints(f, BN, o0, .1, TOP, (), (7.36,))
    g = f.at(0, -.42)                                                          # the recessed front
    bays = [(o0, -31.0), (-30.4, -25.4), (-24.8, o1)]
    levels = ((1.05, 1.80, 3.10, 7), (4.00, 4.90, 6.20, 8))
    pc.wall(g, o0, o1, z0, z1, "band_white", [(x0 + .03, x1 - .03, lo, hi) for x0, x1 in bays for lo, mid, hi, n in levels], .13, "interior_wall")
    for x0, x1 in bays:
        posts = [x0 + (x1 - x0) * i / 4 for i in range(5)]
        for lo, mid, hi, n in levels:
            c.grid(g, x0 + .03, x1 - .03, lo, hi, 4, 1, -.09, "glass_dark", .06, "alu")
            c.tubes(g, x0 - .13, x1 + .13, mid, hi, n, .50, posts[1:4], -.05)
        for lo, hi in ((.9, 3.2), (3.8, 6.3)):
            c.room(g, x0 + .02, x1 - .02, lo, hi, 3.2, -.14, lamps=2)
    for a in (-30.7, -25.1):
        f.box(a - .29, a + .29, -.43, -.03, z0, z1, "band_white")
    c.spaced(f, "Aeropuerto", -35.25, -27.95, 7.86, 1.18, "letter_white")
    c.spaced(f, "Yariguíes", -26.95, -21.25, 7.86, 1.18, "letter_red")
    # north side: grey portal, white upper floor with a window band, plain ground floor with a thin canopy (video of 2022, seconds 155-166)
    n = N(S1)
    a0, a1 = -T, -TW + 4.0
    p0, p1 = a0 + 3.4, a1 - 1.9
    pc.wall(n, a0, a1, F0, TOP, "taupe", [(p0, p1, F0, 7.30)], .55, "band_white")
    c.joints(n, a0, p0, .1, TOP, (), (1.12, 4.25, 7.25))
    k = n.at(0, -.50)
    k.box(p0, p1, -.2, .12, 3.30, 3.52, "band_white", "roof_old")
    x0, x1 = p0 + .4, p1 - .6                                                   # light awning that climbs outwards on white arms (photo of 2024)
    pc.roof_sheet(k, x0, x1, [(.05, 3.12), (2.35, 3.62)], .035, "poly", "poly_under", "metal_white", ribs=False)
    for i in range(6):
        a = x0 + .05 + (x1 - x0 - .1) * i / 5
        k.tube((a, -.02, 3.02), (a, 2.33, 3.53), .045, "metal_white", 6)
        k.tube((a, -.02, 2.45), (a, 1.30, 3.30), .030, "metal_white", 6)
    for b_ in (.15, 1.2, 2.25):
        k.tube((x0, b_, 3.09 + .217 * (b_ - .05)), (x1, b_, 3.09 + .217 * (b_ - .05)), .03, "metal_white", 6)
    pc.wall(k, p0, p1, F0, 7.30, "band_white", [(p0 + .1, p1 - .1, 5.0, 6.25), (p0 + .55, p0 + 1.45, FL, 2.2)], .2, "interior_wall")
    c.grid(k, p0 + .1, p1 - .1, 5.0, 6.25, 9, 1, -.09, "glass_dark")
    c.room(k, p0 + .05, p1 - .05, 4.0, 6.5, 3.0, -.21, lamps=3)
    pc.door(k.at(0, 0, FL), p0 + .55, p0 + 1.45, 2.08, 1, "dark_grey")
    k.box(p0 + .1, p0 + .35, .1, .9, 0, 2.3, "band_white")                      # free-standing panel at the corner
    k.box(p0 + 2.2, p1 - .3, .0, .02, 0, 3.2, "grey_panel")
    for a in (p0 + 4.6, p0 + 7.2, p0 + 9.8):
        k.box(a - .015, a + .015, .0, .03, 0, 3.2, "joint")
    pc.wall_light(k, p0 + 1.0, 2.75)
    # rear and south parapets above the lower roofs
    pc.wall(L(TW), -S1, -S0, WING - .9, TOP, "taupe", (), .3)
    pc.wall(S(S0), TW, -219.0, 4.0, TOP, "taupe", (), .3)
    deck = [(TW + .3, S0 + .3), (T - .55, S0 + .3), (T - .55, S1 - .55), (TW + .3, S1 - .55)]
    m.flat(deck, TOP - .55, "roof_stain")
    for t, s, w in ((-221.5, -28.2, 1.1), (-221.5, -30.6, 1.1), (-216.5, -36.0, 1.3)):
        m.box(t - w / 2, t + w / 2, s - w / 2, s + w / 2, TOP - .6, TOP - .1, "light_grey")
        m.box(t - w * .32, t + w * .32, s - w * .32, s + w * .32, TOP - .1, TOP - .06, "grille")


def passage(f, way):
    """Way in beside the stair block: grey side wall with a notice board, dark inside, doors at the end, hazard stripes on the threshold."""
    a0, a1, _, top = way
    d = 5.2
    f.face([(a0, -d, .03), (a0, -.5, .03), (a0, -.5, top), (a0, -d, top)][::-1], "grey_panel")
    f.face([(a1, -.5, .03), (a1, -d, .03), (a1, -d, top), (a1, -.5, top)][::-1], "grey_panel")
    f.face([(a0, .0, .03), (a1, .0, .03), (a1, -d, .03), (a0, -d, .03)], "concrete")
    f.face([(a0, -d, top), (a1, -d, top), (a1, -.5, top), (a0, -.5, top)], "ceiling")
    f.panel(a0, a1, .03, top, -d, "dark_grey")
    pc.door(f.at(0, -d + .12, .03), a0 + .35, a1 - .35, 2.15, 2, "metal_white", glass="glass_dark")
    pc.strip_light(f, (a0 + a1) / 2, -2.6, top - .02, 1.2)
    f.box(a0, a0 + .07, -.30, .04, .03, top, "metal_white")
    n = pc.Frame(f.mesh, f.p(a0, 0, 0)[:2], (-1, 0))                               # south wall of the passage, looks north
    n.box(1.25, 2.35, .0, .03, 1.05, 2.0, "metal_white")
    n.box(1.30, 2.30, .02, .04, 1.10, 1.95, "sign_grey")
    hazard(f, a0 + .08, a1, .02, .42)


def hazard(f, a0, a1, b0, b1, pitch=.36, z=.045):
    """Yellow and black slanted stripes painted on a threshold."""
    f.face([(a0, b1, z), (a1, b1, z), (a1, b0, z), (a0, b0, z)], "ink_dark")
    k = (b1 - b0) * .8
    a = a0
    while a + pitch / 2 + k <= a1:
        f.face([(a, b0, z + .004), (a + pitch / 2, b0, z + .004), (a + pitch / 2 + k, b1, z + .004), (a + k, b1, z + .004)][::-1], "kerb_yellow")
        a += pitch


def stair_box(m):
    A, L, N, S = c.frames(m)
    f, n, s, l = A(BT), N(BN), S(BS), L(-219.0)
    # apron side: one tall window with a white frame inside a projecting frame of the same concrete
    w = (-45.08, -43.62, 2.06, 6.40)
    pc.wall(f, BS, BN, F0, BOX, "taupe", [w], .25, "interior_wall")
    pc.window(f, w, 1, (.20, .36), "glass_dark", "metal_white", sill=None, bar=.08)
    a0, a1, z0, z1 = w
    for x0, x1, y0, y1 in ((a0 - .20, a0, z0 - .2, z1 + .2), (a1, a1 + .20, z0 - .2, z1 + .2), (a0, a1, z0 - .2, z0), (a0, a1, z1, z1 + .2)):
        f.box(x0, x1, -.02, .20, y0, y1, "taupe")
    c.joints(f, BS, BN, .1, BOX, (), (3.0, 5.9, 8.2))
    c.joints(f, BS, BN, 6.62, BOX, (-44.2,))
    c.joints(f, BS, BN, .1, 1.84, (-44.2,))
    c.joints(f, BS, BN, .1, BOX, (-41.8,))
    f.tube((-40.72, -.01, 2.28), (-40.72, .035, 2.28), .20, "royal", 20)
    f.text("A", .34, -40.72, 2.28, "ink_white", .04, font=c.DIN)
    c.room(f, BS + .3, BN - .3, .5, 7.2, 3.2, -.26, lamps=1)
    # north side: door under the link roof and the big window of the landing, white reveal on their right
    big, door = (208.68, 210.78, 4.18, 7.38), (208.52, 210.30, F0, 3.12)
    pc.wall(n, -BT, -T + .0, F0, BOX, "taupe", [big, door], .32, "band_white")
    pc.wall(n, -T, 219.0, TOP - .7, BOX, "taupe", (), .25)
    c.grid(n, 208.70, 210.60, 4.20, 7.28, 2, 2, -.20, "glass_dark", .06, "alu")
    n.box(210.60, 210.78, -.30, .03, 4.18, 7.38, "metal_white")
    n.box(208.68, 210.78, -.30, .03, 7.28, 7.40, "metal_white")
    n.box(door[0], door[1], -.5, .02, F0, .02, "concrete")
    n.box(door[0], door[1], -.30, -.02, 2.86, 3.12, "band_white")
    n.box(210.16, 210.30, -.30, .02, .02, 3.12, "metal_white")
    c.grid(n, door[0], 210.16, 2.36, 2.86, 2, 1, -.18, "glass_dark", .07)
    pc.door(n.at(0, -.06, .02), door[0] + .02, 210.14, 2.36, 2, "metal_white", glass="glass_dark")
    hazard(n, door[0], 210.3, .02, .42)
    c.joints(n, -BT, 211.9, .1, BOX, (207.6,)[:0], (8.05, 8.45))
    c.joints(n, -BT, 211.9, 8.45, BOX, (209.6,))
    c.room(n, 208.3, 211.6, .02, 3.6, 3.4, -.33, lamps=2)
    c.room(n, 208.4, 211.4, 3.9, 7.7, 3.0, -.33, lamps=1)
    n.tube((207.62, .42, .03), (207.62, .42, .50), .20, "sign_red", 14, .25)                                   # red pot
    n.tube((207.62, .42, .49), (207.62, .42, .505), .23, "trunk_dark", 14)
    # south side: one dark window beside the old building
    pc.wall(s, -219.0, BT, F0, BOX, "taupe", [(-216.2, -214.1, 4.45, 5.96)], .25, "interior_wall")
    pc.window(s, (-216.2, -214.1, 4.45, 5.96), 2, sill=None, glass="glass_brown", frame="slat_dark")
    c.room(s, -216.4, -213.9, 4.3, 6.2, 1.6, -.26, lamps=0)
    c.joints(s, -219.0, BT, .1, BOX, (-212.4, -208.65), (3.0, 5.7, 8.2))
    pc.wall(l, -BN, -BS, 5.5, BOX, "taupe", (), .25)
    m.flat([(-218.75, BS + .25), (BT - .25, BS + .25), (BT - .25, BN - .25), (-218.75, BN - .25)], BOX - .35, "roof_stain")
    pc.flood_light(f, -42.0, BOX + .22, b=-.1, reach=.2)
    f.box(-42.06, -41.94, -.16, -.04, BOX - .3, BOX + .2, "dark_grey")
    f.tube((BS + .12, -.06, 6.30), (BS + .12, .45, 6.30), .03, "metal_white", 6)                                # camera on its arm
    f.tube((BS + .12, .45, 6.02), (BS + .12, .45, 6.32), .09, "metal_white", 10)
    f.tube((BS + .12, .45, 5.95), (BS + .12, .45, 6.02), .07, "black", 10)


def white_wing(m):
    """Two white storeys: long blades above, open ground floor below."""
    A, L, N, S = c.frames(m)
    l, k = L(-233.5), L(-240.5)
    E0, E1, G = 33.6, 43.4, 2.95                                               # a = -s
    for f, a0, a1 in ((l, -S1, E0), (k, E0, E1)):
        pc.wall(f, a0, a1, G, WING - .62, "band_white", [(a0 + .35, a1 - (.35 if f is l else 1.5), 3.55, 5.95)], .2, "interior_wall")
        x0, x1 = a0 + .35, a1 - (.35 if f is l else 1.5)
        n = round((x1 - x0) / 1.4)
        c.grid(f, x0, x1, 3.55, 5.95, n, 1, -.14, "glass_dark")
        c.slats(f, x0, x1, 3.95, 5.95, "slat", .20, .15, .10, .08, [x0 + (x1 - x0) * i / n for i in range(1, n)])
        for i in range(n):                                                       # lower strip: white infill, some small windows open
            if i % 4 != 1:
                f.box(x0 + (x1 - x0) * i / n + .03, x0 + (x1 - x0) * (i + 1) / n - .03, -.13, -.04, 3.55, 3.95, "band_white")
        c.room(f, x0 - .1, x1 + .1, 3.2, 6.2, 3.0, -.21, lamps=3)
        f.box(a0 - (.25 if f is k else 0), a1, -.3, .25, WING - .62, WING - .22, "band_white")
        f.box(a0 - (.32 if f is k else 0), a1, -.3, .32, WING - .22, WING, "band_white", "roof_old")
        f.box(a0 - (.1 if f is k else 0), a1, -.3, .10, G - .35, G, "band_white")
    # return of the projecting part (looks north) and north end of the wing
    n = N(-33.6)
    pc.wall(n, 233.5, 240.5, G, WING - .62, "band_white", [(233.9, 240.0, 3.95, 5.95)], .2, "interior_wall")
    c.grid(n, 233.9, 240.0, 3.95, 5.95, 4, 1, -.14, "glass_dark")
    c.slats(n, 233.9, 240.0, 3.95, 5.95, "slat", .20, .15, .10, .08, (235.4, 237.0, 238.5))
    n.box(233.5, 240.5, -.3, .25, WING - .62, WING - .22, "band_white")
    n.box(233.5, 240.5, -.3, .32, WING - .22, WING, "band_white", "roof_old")
    n.box(233.5, 240.5, -.3, .10, G - .35, G, "band_white")
    e = N(S1 - .02)
    pc.wall(e, 230.4, 233.5, F0, WING - .3, "band_white", [(231.0, 231.5, 3.9, 6.0), (231.9, 232.4, 3.9, 6.0)], .2, "interior_wall")
    for a in (231.0, 231.9):
        pc.window(e, (a, a + .5, 3.9, 6.0), 1, glass="glass_dark", frame="mast_red", sill=None)
        c.room(e, a - .1, a + .6, 3.8, 6.1, 1.0, -.21, lamps=0)
    # ground floor: piers, dark setback with doors, white wall to the hall
    for a in (17.0, 22.2, 27.6, 33.2):
        l.box(a - .25, a + .25, -.5, 0, F0, G - .3, "band_white")
    l.box(16.6, 22.4, -.25, -.02, F0, G - .3, "band_white")
    pc.wall(L(-230.6), 22.0, 43.4, F0, G - .3, "old_white", [(24.0, 25.0, FL, 2.3), (29.5, 32.0, .9, 2.3)], .2)
    pc.door(L(-230.6).at(0, 0, FL), 24.0, 25.0, 2.18, 1, "dark_grey")
    pc.window(L(-230.6), (29.5, 32.0, .9, 2.3), 3)
    c.room(L(-230.6), 29.3, 32.2, .8, 2.5, 1.5, -.21, lamps=0)
    pc.wall(k, 38.2, E1, F0, G - .3, "old_white", [(38.7, 42.9, 1.75, 2.45)], .2)
    pc.louvre(k, (38.7, 42.9, 1.75, 2.45), "grey_panel", .05, .10)
    pc.wall(N(-38.2), 230.6, 240.5, F0, G - .3, "old_white", (), .2)
    k.box(34.4, 38.2, -.12, .03, 1.72, 2.60, "band_white")
    k.text("+", .7, 36.6, 2.14, "ink_red", .035)
    k.box(33.65, 34.1, -.45, 0, F0, G - .3, "band_white")
    m.flat([(-240.3, -43.4), (-227.0, -43.4), (-227.0, -16.8), (-233.3, -16.8), (-233.3, -33.6), (-240.3, -33.6)], G - .32, "soffit", up=False)
    m.flat([(-240.4, -43.4), (-227.0, -43.4), (-227.0, -16.8), (-233.4, -16.8), (-233.4, -33.7), (-240.4, -33.7)], WING - .32, "roof_stain")
    m.flat([(-240.4, -43.4), (-227.0, -43.4), (-227.0, -16.8), (-233.4, -16.8), (-233.4, -33.7), (-240.4, -33.7)], .03, "stone_grey")
    # railing, tanks and units seen over the parapet
    r = L(-230.0)
    pc.railing(r, [(26.0, 0, 0), (40.0, 0, 0)], WING - .3, 1.05, "metal_grey", 1.6)
    for t, s, h, mat in ((-229.0, -37.2, 1.3, "dark_grey"), (-229.0, -38.8, 1.3, "dark_grey"), (-228.6, -34.4, 1.5, "light_grey")):
        m.tube((t, s, WING - .32), (t, s, WING - .32 + h), .55, mat, 14)
    for s in (-20.0, -23.0):
        pc.ac_unit(r, -s, 0, WING - .32, 1.3, .8, .9, 1)


def land_hall(m):
    A, L, N, S = c.frames(m)
    f = L(HT)
    a0, a1 = -H1, -H0
    cols = [46.1 + 5.3 * i for i in range(6)] + [75.2]
    G1, SILL = 5.05, FL                                                        # top of the glass, floor
    pc.wall(f, a0, cols[0], F0, G1, "taupe", (), .30, "interior_wall")
    pc.wall(f, cols[-1], a1, F0, G1, "taupe", (), .30, "interior_wall")
    pc.wall(f, a0, a1, G1, HALL, "taupe", (), .30, "interior_wall")
    c.joints(f, a0, a1, G1, HALL, [a0 + (a1 - a0) * i / 7 for i in range(1, 7)], (8.05,))
    c.joints(f, a0, cols[0], .1, G1, (), (1.12, 3.0))
    c.joints(f, cols[-1], a1, .1, G1, (), (1.12, 3.0))
    c.spaced(f, "Aeropuerto", 52.25, 58.85, 6.62, 1.20, "letter_white")
    c.spaced(f, "Yariguíes", 59.95, 65.75, 6.62, 1.20, "letter_red")
    f.text("Aeropuerto", .20, 76.3, 2.42, "ink_white", .012)
    f.text("Yariguíes", .42, 76.3, 2.08, "ink_white", .012)
    f.text("Barrancabermeja", .22, 76.3, 1.74, "ink_white", .012)
    doors = {1: 1, 3: 1}                                                       # bays with the two entrances
    for i, (x0, x1) in enumerate(zip(cols, cols[1:])):
        f.box(x0 - .22, x0 + .22, -.32, .02, F0, G1, "band_white")
        y0, y1 = x0 + .22, x1 - .22
        n = 4
        if i in doors:
            c.grid(f, y0, y1, 2.95, G1, n, 2, -.16, "glass_dark", .06)
            c.slats(f, y0, y1, 3.02, G1 - .06, "slat_light", .235, .15, -.02, .08, [y0 + (y1 - y0) * j / n for j in range(1, n)])
            f.box(y0, y1, -.22, -.06, 2.72, 2.95, "metal_white")
            w = (y1 - y0) / 4
            for j in range(4):                                                # two fixed leaves, two slid open behind them
                x = y0 + w * j if j in (0, 3) else y0 + w * (.35 if j == 1 else 2.65)
                b = -.12 if j in (0, 3) else -.19
                f.sheet([(x + .05, b, FL + .05), (x + w - .05, b, FL + .05), (x + w - .05, b, 2.68), (x + .05, b, 2.68)], "glass")
                for z in (FL, 2.64):
                    f.box(x, x + w, b - .025, b + .025, z, z + .08, "metal_white")
                for a in (x, x + w - .06):
                    f.box(a, a + .06, b - .025, b + .025, FL, 2.72, "metal_white")
            f.box(y0, y1, -.3, .02, F0, FL, "concrete")
        else:
            c.grid(f, y0, y1, .32, G1, n, 3, -.16, "glass_dark", .06)
            c.slats(f, y0, y1, 1.50, G1 - .06, "slat_light", .235, .15, -.02, .08, [y0 + (y1 - y0) * j / n for j in range(1, n)])
            f.box(y0, y1, -.3, .02, F0, .32, "taupe")
    q = [(-42.0, .24), (-45.4, 1.20)]                                           # white wall of the ramp at the north corner
    for t in (-244.0, -243.8):
        w = [(t, q[0][0], F0), (t, q[1][0], F0), (t, q[1][0], q[1][1]), (t, q[0][0], q[0][1])]
        m.face(w if t < -243.9 else w[::-1], "band_white")
    m.face([(-244.0, q[0][0], q[0][1]), (-244.0, q[1][0], q[1][1]), (-243.8, q[1][0], q[1][1]), (-243.8, q[0][0], q[0][1])], "band_white")
    m.face([(-243.8, q[0][0], F0), (-244.0, q[0][0], F0), (-244.0, q[0][0], q[0][1]), (-243.8, q[0][0], q[0][1])], "band_white")
    m.face([(-244.0, q[1][0], F0), (-243.8, q[1][0], F0), (-243.8, q[1][0], q[1][1]), (-244.0, q[1][0], q[1][1])], "band_white")
    # roof and the other sides
    pc.wall(N(H1), 231.0, 241.0, WING - .5, HALL, "taupe", (), .3)
    s = S(H0)
    pc.wall(s, -241.0, -231.0, F0, HALL, "band_white", [(-238.6, -235.6, 2.95, 5.0)], .3, "interior_wall")
    c.grid(s, -238.6, -235.6, 2.95, 5.0, 3, 2, -.16, "glass", .06)
    c.slats(s, -238.6, -235.6, 3.0, 4.95, "slat", .22, .15, -.02, .08, (-237.6, -236.6))
    s.box(-241.0, -231.0, 0, .02, HALL - 1.2, HALL, "taupe")
    pc.wall(A(-231.0), H0 + .012, H1 - .012, 3.0, HALL - .012, "band_white", (), .3, "interior_wall")          # the grey front runs over its end at the corner
    m.flat([(-240.7, H0 + .3), (-231.3, H0 + .3), (-231.3, H1 - .3), (-240.7, H1 - .3)], HALL - .45, "roof_stain")
    for x in (-52.6, -60.4, -68.0):
        m.box(-237.0, -235.4, x - 1.2, x + 1.2, HALL - .46, HALL + .15, "light_grey")
        for k in (-.6, .6):
            m.tube((-236.2, x + k, HALL + .15), (-236.2, x + k, HALL + .17), .42, "grille", 14)


def hall_inside(m):
    """Photos of 2023 and video of 2022: polished granite, round concrete columns, white desks under a hanging sign panel, black posts with red tape."""
    A, L, N, S = c.frames(m)
    plan = [(-240.75, H0 + .25), (-231.2, H0 + .25), (-231.2, H1 - .25), (-240.75, H1 - .25)]
    m.prism(plan, -.25, FL, "concrete", "granite")
    m.flat(plan, HALL - .9, "ceiling", up=False)
    w = L(-231.6)                                                             # wall behind the desks, looks at the entrance
    a0, a1 = -H1 - 0.0, -H0
    pc.wall(w, a0 + .2, a1 - .2, FL, HALL - .9, "interior_wall", [(50.0, 62.5, 2.75, 3.25), (65.0, 66.1, FL, 2.4)], .12)
    c.grid(w, 50.0, 62.5, 2.75, 3.25, 10, 1, -.06, "glass_green", .05, "light_grey")
    c.room(w, 49.8, 62.7, 2.3, 3.4, .25, -.12, lamps=0)
    pc.door(w.at(0, 0, FL), 65.0, 66.1, 2.28, 1, "exit_green", depth=.05)
    m.box(-236.6, -231.3, H0 + .3, H1 - .3, 4.55, 5.0, "ceiling")              # lower ceiling over the desks
    m.flat([(-240.7, H0 + .32), (-240.7 + 1.0, H0 + .32), (-240.7 + 1.0, H1 - .32), (-240.7, H1 - .32)], HALL - .95, "ceiling", up=False)
    m.box(-239.6, -238.4, H0 + 3, H1 - 3, HALL - 1.02, HALL - .90, "dark_grey")
    for s in (-49.0, -55.2, -61.4, -67.6, -73.4):
        m.tube((-236.9, s, FL), (-236.9, s, 4.58), .30, "stone_grey", 18)
    # check-in desks and the hanging panel with the airlines
    d = L(-233.4)
    for i in range(5):
        pc.counter(d.at(0, 0, FL), 50.0 + 2.6 * i, 0, 2.0, belt=False, mat="white")
    p = L(-234.3)
    p.box(49.6, 63.0, -.10, 0, 2.95, 3.75, "sign_grey")
    for a in (51.0, 56.3, 61.6):
        p.tube((a, -.05, 3.75), (a, -.05, 4.56), .03, "light_grey", 6)
    for a in (50.8, 52.6, 54.8):
        p.box(a - .72, a + .72, 0, .02, 3.02, 3.62, "avianca_red")
        p.art(logo("avianca"), 1.22, a, 3.32, .026)
    p.box(56.0 - .55, 56.0 + .55, 0, .02, 3.02, 3.62, "black")
    p.art(logo("avianca"), .92, 56.0, 3.32, .026)
    for a in (58.2, 59.9):
        p.box(a - .72, a + .72, 0, .02, 3.02, 3.62, "white")
        p.art(logo("clic"), .68, a, 3.32, .026)
    q = L(-237.6).at(0, 0, FL)
    for a in (50.4, 53.0, 55.6, 58.4, 61.0):
        for y in (0, 1.3, 2.4):
            q.tube((a, -y, 0), (a, -y, 1.0), .035, "black", 8)
            q.tube((a, -y, 0), (a, -y, .03), .17, "black", 12)
    for a in (50.4, 55.6):
        for y in (0, 1.3, 2.4):
            for x0, x1 in ((a, a + 2.6),):
                q.box(x0, x1, -y - .006, -y + .006, .88, .96, "rope_red")
    # exit sign, seats by the glass, vending machine, stairs at both ends
    e = S(-58.0)
    e.box(-238.6, -237.0, -.04, .04, 3.1, 3.5, "exit_green")
    e.text("Salida / Exit", .20, -237.8, 3.3, "ink_white", .045)
    for t in (-238.4, -237.2):
        m.tube((t, -58.0, 3.5), (t, -58.0, HALL - .9), .010, "steel", 5)
    for a in (47.0, 57.2, 68.0):
        pc.seats(L(-239.9).at(0, 0, FL), a, 0, 4, "metal_dark")
    m.box(-237.6, -236.7, H0 + .35, H0 + 1.15, FL, FL + 1.9, "blue")
    m.box(-237.5, -236.8, H0 + 1.14, H0 + 1.17, FL + .5, FL + 1.75, "lamp_screen")
    st = N(-76.0)
    pc.stairs(N(-74.6).at(0, 0, 0), 231.8, 233.6, -.2, FL, FL + 1.5, .30, "concrete", "concrete_light")
    # lamps
    for s in range(6):
        y = -47.0 - 5.4 * s
        for t in (-235.6, -233.2):
            m.tube((t, y, 4.555), (t, y, 4.535), .11, "lamp_white", 12)
        m.tube((-239.0, y, HALL - 1.03), (-239.0, y, HALL - 1.05), .14, "lamp_white", 12)


def land_canopy(m):
    """Translucent sheet on inclined white beams, hung from two big round columns south of the hall (photos of 2022 and 2024)."""
    A, L, N, S = c.frames(m)
    f = L(HT)
    y0, y1 = 43.6, 89.6
    b0, z0, b1, z1 = .30, 4.05, 4.75, 4.90
    slope = lambda b: z0 + (z1 - z0) * (b - b0) / (b1 - b0)
    pc.roof_sheet(f, y0, y1, [(b1, z1 + .05), (b0, z0 + .05)], .035, "poly", "poly_under", "metal_white", ribs=False)
    n = round((y1 - y0) / 1.5)
    for i in range(n + 1):
        a = y0 + .02 + (y1 - y0 - .04) * i / n
        f.face([(a - .03, b0, z0 - .06), (a - .03, b1, z1 - .06), (a - .03, b1, z1 + .02), (a - .03, b0, z0 + .02)], "metal_white")
        f.face([(a + .03, b0, z0 + .02), (a + .03, b1, z1 + .02), (a + .03, b1, z1 - .06), (a + .03, b0, z0 - .06)], "metal_white")
        f.face([(a - .03, b0, z0 - .06), (a + .03, b0, z0 - .06), (a + .03, b1, z1 - .06), (a - .03, b1, z1 - .06)], "metal_white")
    for b in (b0 + .05, 1.7, 3.1, b1 - .05):
        z = slope(b)
        f.box(y0, y1, b - .05, b + .05, z - .16, z - .05, "metal_white")
    f.tube((y0, b1 + .04, z1 + .02), (y1, b1 + .04, z1 + .02), .07, "metal_white", 8)
    big = (80.2, 86.7)
    for a in [46.1 + 5.3 * i for i in range(6)] + [75.2]:                       # brackets from the columns of the hall
        beam(f, a, (0, 3.35), (b1, z1 - .10), .24)
    for a in big:
        f.tube((a, .75, F0), (a, .75, 8.4), .33, "metal_white", 22)
        f.tube((a, .75, -.1), (a, .75, .12), .45, "concrete", 18)
        beam(f, a, (.75, 3.75), (b1, z1 - .10), .30)
        for d in (-3.0, 3.0):
            f.tube((a, .75, 8.1), (a + d, b1 - .1, z1), .018, "steel", 5)
        f.tube((a, .75, 8.1), (a, b1 - .1, z1), .018, "steel", 5)
    for i in range(8):
        a = 47.5 + 5.4 * i
        z = slope(2.4)
        f.box(a - .8, a + .8, 2.33, 2.47, z - .12, z - .02, "light_grey")
        f.box(a - .57, a + .57, 2.35, 2.45, z - .135, z - .115, "lamp_white")


def beam(f, a, p, q, h, w=.10):
    """Straight beam in the plane a = const from p = (b, z) to q; h = depth."""
    (b0, z0), (b1, z1) = p, q
    lo = [(a - w / 2, b0, z0 - h), (a + w / 2, b0, z0 - h), (a + w / 2, b1, z1 - h * .55), (a - w / 2, b1, z1 - h * .55)]
    hi = [(a - w / 2, b0, z0), (a + w / 2, b0, z0), (a + w / 2, b1, z1), (a - w / 2, b1, z1)]
    f.face(lo, "metal_white")
    f.face([lo[0], lo[3], hi[3], hi[0]][::-1], "metal_white")
    f.face([lo[1], lo[2], hi[2], hi[1]], "metal_white")
    f.face([lo[3], lo[2], hi[2], hi[3]][::-1], "metal_white")
    f.face(hi[::-1], "metal_white")
