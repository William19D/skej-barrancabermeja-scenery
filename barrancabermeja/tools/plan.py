"""Writes the layout of SKEJ into airport.json:  python3 barrancabermeja/tools/plan.py airport-scenery/scripts barrancabermeja/airport.json

Frame: s along the runway (+ = towards threshold 22, north-east), t across it (+ = south-east, away from the terminal), z = 0 the apron.
Every number was measured on the satellite captures of research/satellite.json; see research/evidence.md."""
import json
import math
import random
import sys

sys.path.insert(0, sys.argv[1])
from aptkit import geom  # noqa: E402

PATH = sys.argv[2]
with open(PATH, encoding="utf-8") as f:
    d = json.load(f)
rnd = random.Random(11)
AXIS = d["origin"]["heading_true"]
C = -1.7                                                                                        # axis of the runway paint


def r(p):
    return [[round(a, 2), round(b, 2)] for a, b in p]


def hdg(dt, ds):
    return round((AXIS + math.degrees(math.atan2(dt, ds))) % 360, 2)


def band(line, width):
    return r(geom.offset(line, width / 2) + geom.offset(line, -width / 2)[::-1])


def ragged(*pts, amp=.7, step=11.0):
    """Edge of graded earth through the points: never ruled."""
    out = []
    for a, b in zip(pts, pts[1:]):
        n = max(1, int(math.dist(a, b) // step))
        u = ((b[0] - a[0]) / math.dist(a, b), (b[1] - a[1]) / math.dist(a, b))
        out.append(a)
        for i in range(1, n):
            e = rnd.uniform(-amp, amp)
            out.append((a[0] + (b[0] - a[0]) * i / n - u[1] * e, a[1] + (b[1] - a[1]) * i / n + u[0] * e))
    return out + [pts[-1]]


def box(t0, t1, s0, s1):
    return [(t0, s0), (t1, s0), (t1, s1), (t0, s1)]


d.update(version="1.0.0", sims=["xp11", "xp12"], package="", creator="El Eden Scenery", short_name="Barrancabermeja_Yariguies")
d["origin"].update(anchor_ts=[-200, -50], elevation_m=125.6)                       # AIP: ACL of the main apron 412 ft
d["todo"] = []
d["ground"] = {"seed": 23, "wear": 1.0, "colors": {"dirt": [206, 164, 112], "blue": [44, 98, 168]}, "slabs": "research/losas.json"}      # tone and joints of every slab: tools/losas.py
d["xplane"] = {"ground": "ales", "grass": "3d", "always_flatten": True, "windsocks": []}

# ---------------------------------------------------------------------------------------------------------------- runway
common = dict(bars=12, bar_width=1.72, digit_height=9.2, digit_gap=2.5, centre_width=.9, centre_on=30.0, centre_off=20.5, side_width=.9, end_stripe=2.1,
              end_stripe_width=44, aim_length=46, aim_width=6.1, touchdown=4, touch_length=22.8, touch_width=3.0, touch_skip=[2], arrows=2, arrow_tip=14.2,
              arrow_length=29.5, arrow_pitch=50.5, arrow_head="solid")
A0, B0 = -897.5, 903.0
d["runways"] = [{
    "ids": ["04", "22"], "ends_ts": [[C, A0], [C, B0]], "width": 45, "surface": "asphalt", "displaced": [100.4, 91.3], "overrun": [0, 0], "shoulder": 0,
    "markings": "nonprecision", "rubber": [.85, .45],
    "marking_sizes": [dict(common, bar_start=6.4, bar_length=30.5, digit_clear=11.4, aim_start=241, aim_inner=11.6),
                      dict(common, bar_start=6.3, bar_length=30.5, digit_clear=11.8, aim_start=301, aim_inner=11.4)],
    "sections": [{"from": 0, "to": 59.5, "surface": "concrete", "slab": [5.0, 5.0]}],
    "tones": [{"from": 59.5, "to": 100.4, "tone": "dark"}],
    # AIP AD 2.14: edge, threshold and end lights, PAPI on the left of 04 (3 degrees), nothing on the axis
    "lights": {"edge": True, "threshold": True, "centerline": False, "papi": ["04"]}}]

# ------------------------------------------------------------------------------------------------------------- pavements
P = []


def add(name, use, surface, outline, **k):
    P.append(dict(name=name, use=use, surface=surface, outline=r(outline), holes=k.pop("holes", []), **k))


WEATHERED = [142, 131, 114, .55]                                                                 # concrete as old as the apron
# graded earth of the runway strip, as on the image
W0, E0 = C - 22.4, C + 22.4
add("Franja 04 oeste", "shoulder", "dirt", [(W0, -897.6), (W0, -580.5)] + ragged((-26, -580.5), (-59.5, -579)) + ragged((-60, -579), (-60.5, -700), (-60, -800), (-59.5, -897.6)))
add("Franja 04 sur", "shoulder", "dirt", [(55.5, -897.6), (-59.5, -897.6)] + ragged((-59.3, -905), (-56, -917), (-46, -926), (-40, -941), (-18, -957), (4, -962), (34, -957), (55, -946), (56, -920)))
add("Franja este", "shoulder", "dirt", [(20.6, 484), (20.6, -840), (30.0, -857.5), (30.0, -897.6), (55.5, -897.6)] +
    ragged((55.3, -890), (55, -700), (54, -500), (52.8, -340), (52, -100), (51.6, 100), (52.4, 300), (51.6, 484)))
add("Tierra 04 este", "shoulder", "dirt", ragged((55.2, -915), (68, -915), (72, -900), (81, -875), (79, -852), (66, -825), (64, -800), (70, -762), (81, -740), (88, -702), (90, -650), (91, -600),
                                                  (90, -552), (84, -520), (72, -500), (64, -478), (74, -452), (62, -431), (52.6, -428), amp=1.6) + [(52.6, -520), (53.2, -700), (53.8, -915)])
add("Franja 22 este", "shoulder", "dirt", ragged((51.6, 484), (50.6, 600), (52, 700), (53, 850), (53.6, 907)) +
    ragged((37, 907), (35, 852), (33, 816), (38, 811), (37, 762), (33, 712), (33, 681), (30, 641), (32.5, 602), (38, 590), (37, 521), (27, 514), (26.5, 486), amp=.5) + [(20.6, 484)])
add("Franja 22 norte", "shoulder", "dirt", [(-28, 907), (53.6, 907)] + ragged((54, 930), (48.5, 947), (35, 954), (0, 957), (-35, 956), (-48, 950), (-54, 935), (-55, 907)))
add("Franja 22 oeste", "shoulder", "dirt", ragged((-55, 907), (-55.5, 850), (-57.2, 700), (-57.2, 520), (-62, 440), (-62, 340), (-61, 133)) + [(-50.8, 131.4)] +
    ragged((-51, 170), (-50.4, 200), (-50, 260), (-48, 300), (-43.5, 340), (-46, 380), (-48, 420), (-49, 450), (-47, 500), (-41, 545), (-37, 556), (-46, 570), (-47, 600), (-45, 640),
           (-43, 690), (-46, 720), (-47, 780), (-46, 815), (-36, 850), (-32, 880), (-28, 907)))
add("Rampa tierra C", "shoulder", "dirt", [(-61, 133), (-61.2, 128), (-67, 117), (-77, 104.5), (-88.6, 92.6), (-87.2, 91.4), (-50.8, 131.4)])
add("Patio tierra", "shoulder", "dirt", ragged((-57.4, 702), (-73, 694), (-78, 676), (-72, 652), (-66, 637), (-57.4, 633), amp=1.4))
add("Cruce de grava", "shoulder", "dirt", [(-45.6, 638), (-24.0, 637), (-24.0, 629.5), (-46, 628.5)], tint=[128, 124, 116, .7])
add("Zanja", "shoulder", "dirt", ragged((-85.4, -112), (-88.4, -170), (-87.6, -215), (-88.6, -262), (-86.6, -291)) + ragged((-80.4, -292), (-78.6, -262), (-79.6, -215), (-79.6, -165), (-81.2, -112)))
add("Camino del VOR", "shoulder", "dirt", band([(-100, 474.5), (-80, 473.5), (-61.6, 473.0)], 3.0))
add("Losa 04", "shoulder", "concrete", [(20.6, -838.2), (30.0, -857.5), (30.0, -897.5), (20.6, -897.5)], slab=[5.0, 5.0])
add("Calle de rodaje A", "taxiway", "asphalt",
    [(-116.5, -157.0), (-92.6, -157.0), (-92.8, -300), (-91.8, -306), (-89.6, -311.5), (-85.6, -317.5), (-79, -326), (-43.4, -362.8), (-39.4, -366.4), (-34, -368.2), (-28.6, -366.4),
     (-25.6, -363.4), (-24.1, -360), (-24.1, -417), (-26.4, -410), (-31, -402), (-39.6, -392), (-60, -371.4), (-88.6, -340.4), (-100, -327.4), (-105.6, -318), (-109, -308), (-110.3, -299),
     (-110.0, -181), (-111.4, -173), (-114.6, -166.6), (-119.4, -161.6), (-126.4, -158.2), (-130, -157.0)])
add("Calle de rodaje B", "taxiway", "asphalt",
    [(-92.8, -44), (-92.2, -48), (-90, -54), (-86, -59.6), (-80.4, -64.2), (-73, -67.2), (-60, -68.0), (-49, -68.0), (-42, -66.4), (-35, -62.4), (-29, -56.6), (-25.6, -49.6), (-24.1, -43),
     (-24.1, -107), (-25.8, -101.2), (-29.4, -95.6), (-35.4, -90.6), (-42, -87), (-48.4, -85.6), (-70, -85.5), (-76.4, -86.8), (-82.4, -90.2), (-87.6, -95.4), (-91.2, -101.6), (-92.8, -107)])
add("Calle de rodaje C", "taxiway", "asphalt",
    [(-93.2, 47), (-93.0, 52), (-91.6, 59), (-88.6, 65.6), (-84, 71.4), (-76.6, 78.6), (-60, 95.2), (-45.8, 109.6), (-41.6, 113.8), (-37, 115.8), (-32, 115), (-27.4, 111.2), (-25.0, 106.6),
     (-24.1, 101), (-24.1, 166), (-25.4, 158.4), (-27.6, 153.4), (-30.6, 149.8), (-50.4, 130.4), (-88.4, 91.0), (-91.4, 88.6), (-93.9, 87.0), (-93.4, 83)])
add("Plataforma", "apron", "concrete", [(-200.3, -157.0), (-92.7, -157.0), (-92.8, -60), (-93.2, 10), (-93.4, 83), (-94.0, 87.0), (-98.4, 85.0), (-104, 83.6), (-200.3, 83.4)], slab=[3.555, 5.0], axis_true=AXIS)
# concrete drains on the grass
for i, line in enumerate(([(-69.4, -150), (-68.6, -190), (-67.6, -208)], [(-68, -217), (-70.6, -258), (-67, -278), (-57.4, -324)], [(-60, -110), (-64, -125), (-69.4, -150)], [(-50, -53), (-70, 3), (-44.6, 95)],
                          [(-198, -161.6), (-134, -162.6), (-127.4, -168), (-121.4, -178), (-118.8, -190), (-118.8, -309), (-116.4, -319), (-110.6, -329), (-61, -385), (-59.4, -392), (-59.8, -430)])):
    add(f"Canal {i + 1}", "shoulder", "concrete", band(line, 1.0), slab=[3.0, 1.0])

# landside
add("Via al Aeropuerto", "road", "asphalt", band(geom.simplify(geom.smooth_curve([(-400, 98), (-380, 89), (-362, 75), (-349, 58), (-340, 38), (-335, 10), (-333, -20), (-332, -60), (-328.6, -95), (-320.6, -125),
     (-309, -152), (-290, -175), (-262, -192), (-235, -205.5), (-206, -225), (-181, -250), (-163, -280), (-153.6, -312), (-151, -350)], 8), .05), 8.4))
# landside, traced again on the sharpest capture (zoom 21), kerb by kerb. place.py lays the kerbs along the same lines
KERB = {
    "north lawn": [(-320.4, -27.4), (-317.4, -28.0), (-313.4, -30.4), (-308.9, -31.1), (-303.9, -30.9), (-300.6, -30.1), (-298.0, -28.6), (-296.1, -26.1), (-295.2, -23.0), (-295.2, -18.4), (-294.4, -14.0), (-292.2, -10.2), (-289.0, -7.7),
                   (-285.0, -6.7), (-262.0, -6.7), (-256.0, -6.4), (-253.4, -5.0), (-252.4, -2.6)],
    "south lawn": [(-256.4, -113.8), (-268.0, -114.0), (-281.0, -112.2), (-287.0, -108.8), (-290.9, -105.9), (-294.0, -102.7), (-295.8, -98.0), (-297.0, -93.3), (-297.9, -87.0), (-297.9, -52.6), (-299.7, -49.0), (-301.5, -47.0), (-303.4, -45.5),
                   (-306.0, -44.4), (-311.1, -44.7), (-315.0, -45.4), (-317.8, -46.9), (-319.8, -49.2), (-320.4, -51.4)],
    "island": [(-290.3, -39.6), (-290.3, -90.0), (-289.4, -97.0), (-287.2, -101.4), (-283.6, -104.4), (-278.0, -106.0), (-268.0, -107.0), (-259.0, -106.5), (-255.0, -105.2), (-252.8, -102.6), (-252.1, -99.0), (-252.1, -38.4), (-252.1, -35.0),
               (-252.2, -17.0), (-253.0, -14.4), (-255.0, -13.0), (-259.0, -12.8), (-280.0, -13.1), (-283.2, -13.5), (-286.2, -15.2), (-288.4, -18.4), (-289.8, -22.4), (-290.3, -26.0), (-290.3, -34.6)],
    "median": [(-319.6, -37.5), (-319.0, -38.5), (-293.0, -38.5), (-292.4, -37.6), (-293.0, -36.7), (-319.0, -36.6)],
    "south park": [(-287.4, -34.6), (-287.4, -24.0), (-286.6, -19.6), (-284.6, -16.6), (-281.6, -15.2), (-262.0, -15.0), (-258.0, -16.2), (-255.7, -19.4), (-254.9, -24.0), (-254.9, -35.0), (-254.9, -38.4), (-254.9, -94.2), (-260.0, -93.8),
                   (-262.4, -94.8), (-265.0, -96.5), (-268.0, -97.2), (-280.0, -97.2), (-284.4, -96.0), (-286.8, -93.6), (-287.4, -90.4), (-287.4, -48.0)],
    "north park": [(-252.4, -2.4), (-253.2, -4.0), (-255.0, -4.9), (-300.6, -4.9), (-300.6, 21.6), (-252.2, 20.8), (-246.6, 19.0), (-246.6, -2.4)],
}


def bend(p, closed=False, most=3.0):
    """Rounded corners: each one becomes a short curve that starts and ends on its own two sides."""
    out, n = [], len(p)
    for i, v in enumerate(p):
        if not closed and i in (0, n - 1):
            out.append(v)
            continue
        a, b = p[i - 1], p[(i + 1) % n]
        la, lb = math.dist(a, v), math.dist(b, v)
        c = min(la * .44, lb * .44, most)
        q, w = [(v[k] + (a[k] - v[k]) * c / la) for k in (0, 1)], [(v[k] + (b[k] - v[k]) * c / lb) for k in (0, 1)]
        out += [tuple(q[k] * (1 - x) ** 2 + 2 * v[k] * x * (1 - x) + w[k] * x * x for k in (0, 1)) for x in (0, .33, .67, 1)]
    return out


KERB = {k: bend(q, k == "median") for k, q in KERB.items()}
add("Via interna", "road", "asphalt", [(-328.9, -24.4), (-325.2, -26.0)] + KERB["north lawn"] + [(-246.6, -2.6), (-246.2, -8.0), (-245.4, -14.0), (-245.4, -98.0), (-245.6, -112.4)] + KERB["south lawn"] + [(-325.0, -52.6), (-328.8, -53.6)],
    holes=[r(KERB["island"]), r(KERB["median"])])
add("Parqueadero", "parking", "asphalt", KERB["south park"])
add("Parqueadero norte", "parking", "asphalt", KERB["north park"])
add("Acceso parqueadero", "parking", "asphalt", [(-290.4, -34.6), (-287.3, -34.6), (-287.3, -39.6), (-290.4, -39.6)])
add("Paso parqueadero", "walkway", "concrete", [(-255.0, -38.4), (-255.0, -35.0), (-252.0, -35.0), (-252.0, -38.4)], slab=[1.5, 1.5])
add("Anden norte", "walkway", "concrete", [(-289.4, -7.5), (-285.0, -6.6), (-262.0, -6.6), (-256.0, -6.3), (-253.5, -4.9), (-252.4, -2.6), (-253.1, -4.0), (-255.0, -5.0), (-289.4, -5.0)], slab=[1.7, 1.7])      # video of the road, 48 s
add("Anden entrada", "walkway", "concrete", [(-320.3, -25.4), (-315.0, -28.6), (-312.4, -30.0), (-311.9, -30.7), (-313.4, -30.3), (-317.4, -27.9), (-320.3, -27.2)], slab=[1.4, 1.4])                                  # Street View of 2025
add("Anden terminal", "walkway", "concrete", [(-245.55, -103.6), (-244.6, -101.0), (-242.6, -101.53), (-242.6, -94.6), (-243.2, -90.4), (-231.9, -90.4), (-231.9, -108.3), (-230.3, -108.62), (-230.4, -84.4), (-215.0, -84.6), (-214.0, -46.6), (-206.8, -46.0), (-206.8, -38.6),
     (-211.0, -38.4), (-211.0, -16.8), (-245.6, -16.8)], slab=[2.0, 2.0])
add("Patio sur", "road", "asphalt", [(-245.6, -112.4), (-245.6, -106.35), (-237.3, -108.6), (-229.9, -109.9), (-228.4, -106.4), (-219.6, -106.6), (-212.8, -104.4), (-209.8, -101.4), (-203.8, -101.6), (-200.2, -103.2), (-200.2, -122.4), (-212, -124.4),
     (-222, -121), (-231.6, -116.4)])
add("Anden porteria", "walkway", "concrete", [(-246.45, -106.1), (-237.3, -108.6), (-229.9, -109.9), (-229.9, -108.7), (-235.6, -107.6), (-235.7, -103.4), (-244.6, -101.0)], slab=[1.6, 1.6])   # north half under the white roof
add("Bordillo bloque", "walkway", "concrete", [(-204.9, -47.6), (-204.6, -47.6), (-204.6, -40.0), (-204.9, -40.0)], slab=[1.7, 1.7])                          # kerb of the bed at the foot of the stair block (photo of January 2024)
add("Paso central", "walkway", "concrete", [(-215.4, -59.9), (-215.4, -55.0), (-200.2, -55.0), (-200.2, -59.9)], slab=[2.5, 2.4], tint=WEATHERED)
add("Entrada garaje", "road", "asphalt", [(-216.2, -70.6), (-216.2, -64.0), (-214.4, -65.2), (-212.0, -67.2), (-200.2, -67.2), (-200.2, -75.9), (-203.8, -75.9), (-203.8, -70.6)])
add("Sendero norte", "walkway", "concrete", [(-211.0, -40.0), (-211.0, -36.4), (-200.2, -36.4), (-200.2, -40.0)], slab=[1.8, 1.8], tint=WEATHERED)
add("Patio bomberos", "road", "concrete", [(-245.6, -16.6), (-200.2, -16.6), (-200.2, 40.6), (-205.0, 40.6), (-205.0, 17.6), (-216.8, 17.6), (-216.8, 1.6), (-216.8, -9.6), (-245.6, -9.6)], slab=[4.0, 4.0], tint=WEATHERED,
    holes=[r([(-212.3, .2), (-206.4, .2), (-206.4, 8.3), (-212.3, 8.3)])])                                                        # lawn with a small tree
add("Anden bomberos", "walkway", "concrete", [(-217.4, 1.3), (-212.2, 1.3), (-212.2, 8.4), (-217.4, 8.4)], slab=[2.0, 2.0], tint=WEATHERED)
add("Via de tierra", "road", "dirt", band(geom.simplify(geom.smooth_curve([(-207.5, 79.5), (-222, 83), (-240, 84.6), (-258, 85.4), (-270, 90), (-281, 99), (-291, 111), (-301, 116.6), (-314, 117.0), (-330, 110), (-343, 95), (-352, 80), (-360.4, 73.5)], 6), .05), 3.4))
add("Patio de tierra", "shoulder", "dirt", ragged((-200.4, 83), (-210, 80.6), (-215.6, 75), (-214.4, 61), (-209.6, 50.4), (-204.6, 46.6), (-200.4, 48), amp=.8, step=6))
add("Salida sur", "road", "dirt", [(-170.0, -157.2), (-162.6, -157.2), (-164.6, -161.4), (-164.8, -164.6), (-151, -165.4), (-151, -170.6), (-199, -170.0), (-199, -164.4), (-169.0, -164.4), (-168.6, -161.4)])
d["pavements"] = P

# ----------------------------------------------------------------------------------------------------------------- paint
def trace(pts, step=.8):
    """Curve through points measured on the image (centripetal, so a long straight does not bend the curve after it)."""
    q = [(2 * pts[0][0] - pts[1][0], 2 * pts[0][1] - pts[1][1])] + list(pts) + [(2 * pts[-1][0] - pts[-2][0], 2 * pts[-1][1] - pts[-2][1])]
    out = []
    for a, b, c, e in zip(q, q[1:], q[2:], q[3:]):
        k = [0]
        for x, y in ((a, b), (b, c), (c, e)):
            k.append(k[-1] + math.dist(x, y) ** .5)
        n = max(1, round(math.dist(b, c) / step))
        for i in range(n):
            u = k[1] + (k[2] - k[1]) * i / n
            mix = lambda x, y, m, w: tuple((x[r_] * (w - u) + y[r_] * (u - m)) / (w - m) for r_ in (0, 1))
            f, g, h = mix(a, b, k[0], k[1]), mix(b, c, k[1], k[2]), mix(c, e, k[2], k[3])
            out.append(mix(mix(f, g, k[0], k[2]), mix(g, h, k[1], k[3]), k[1], k[2]))
    return geom.simplify(out + [tuple(pts[-1])], .015)


line = lambda name, pts, smooth=True, **k: dict(name=name, points=r(trace(pts) if smooth else pts), smooth=False, **k)
# One taxilane runs along the apron, t = -107: from A through spot 1 and into B, and from the exit of stands 1 to 3 through spots 2, 3 and 4 into C. A second one, t = -104, and its
# branches were painted over in grey: the video of 11 Sep 2022 (V2, seconds 302 to 320) shows which ones are yellow. The grey ones are in OLD_LINES, below.
NEW = -107.1
NARROW = .75
d["taxi_lines"] = [
    line("A", [(C, -416.5), (-46.2, -372.2), (-85.6, -331.6), (-96.4, -320.2), (-100.8, -308), (-101.3, -296), (-101.3, -170), (-101.3, -150), (-101.6, -143), (-102.4, -131), (-102.9, -125.2), (-104.0, -122.2),
               (-105.4, -119.6), (-106.4, -117.0), (-106.8, -113.8), (-106.8, -104), (-106.7, -97), (-106.5, -91.0), (-106.0, -87.9), (-104.9, -84.8), (-103.4, -82.1), (-101.7, -80.1), (-99.0, -78.3), (-95.6, -77.0),
               (-93.6, -76.6), (-91.6, -76.5)]),
    line("C", [(-111.9, -93.2), (-110.9, -93.0), (-109.7, -92.0), (-108.5, -90.3), (-107.6, -88.0), (-107.2, -85.6), (NEW, -83), (NEW, -60), (NEW, 38), (NEW, 43.7), (-106.9, 47.5), (-106.1, 51.2), (-104.95, 55.2),
               (-103.6, 59.3), (-102.2, 62.3), (-100.2, 65.4), (-97.7, 68.4), (-94.5, 71.5), (-91.4, 74.5), (-87.5, 78.6), (-70, 97.0), (-49, 118.6), (-24, 143.0), (-10, 157.6), (-4.6, 167), (C, 180)]),
    line("A2", [(-46.2, -372.2), (-34.5, -381.6), (-20, -381.6), (-6.0, -372), (C, -352)]),
    line("C2", [(-49, 118.6), (-38, 129.4), (-20, 127.0), (-7.0, 119.5), (C, 96)]),
    line("B", [(-91.6, -76.5), (-22, -76.6)], False),
    line("B1", [(-22, -76.6), (-9, -74), (C, -52)]),
    line("B2", [(-22, -76.6), (-8, -80.6), (C, -106)]),
    line("B a 4", [(-91.6, -76.5), (-93.6, -76.4), (-96.0, -75.9), (-98.7, -74.9), (-101.1, -73.6), (-103.3, -71.9), (-105.0, -69.8), (-106.8, -67.5), (-108.1, -65.4), (-110.2, -62.9), (-112.9, -60.7), (-115.0, -59.6), (-118, -59.3)]),
    line("3-2-1 sur", [(-111.9, -93.2), (-110.4, -93.6), (-108.9, -94.7), (-107.8, -96.4), (-107.0, -99.0), (-106.8, -102.4)]),
    # Backtrack at 04. On the asphalt as painted (S1, traced at 0.08 m per pixel): from the runway centre, between the 0 and the 4, through the bar of the threshold to the east side.
    # On the concrete pad no paint can be seen any more: the turn that joins both ends, 11.4 m of radius and 3 m or more inside the widened pad, is supposed.
    line("Giro 04", [(C, -727.6), (C, -760)], False, border=False, width=.25),
    line("Giro 04 b", [(C, -760), (C, -785), (-1.0, -791), (-.6, -797.5), (-.1, -802.3), (1.0, -807.8), (3.1, -813.7), (5.7, -820.3), (8.2, -825.8), (10.4, -831.6), (13.1, -837.5), (15.4, -842.5),
                       (18.1, -847.6), (20.3, -851.8), (21.5, -855.8), (21.6, -859.6), (20.4, -863.4), (18.1, -866.6), (14.6, -868.9), (10.3, -869.6), (6.2, -868.9), (2.6, -866.8), (.2, -863.6), (-.8, -860.2), (C, -856.6), (C, -852)],
         border=False, width=.25),
    line("Giro 04 c", [(C, -852), (C, -843.4)], False, border=False, width=.25),
    line("1-3 entrada", [(-102.4, -132.4), (-104.1, -134.5), (-105.9, -136.3), (-107.3, -137.3), (-109.5, -137.5)]), line("1-3 entrada recta", [(-109.5, -137.5), (-170, -137.4)], False),
    line("1 entrada", [(-170, -137.4), (-174.4, -136.4), (-177.2, -133.4), (-178.1, -129), (-178.1, -124)]),
    line("1-3 entrada sur", [(-101.7, -142.6), (-102.8, -141.4), (-105.1, -139.5), (-107.3, -137.8), (-109.5, -137.5)]),
    line("2 entrada", [(-153, -137.4), (-157.0, -136.4), (-159.7, -133.4), (-160.5, -129), (-160.5, -124)]), line("3 entrada", [(-135, -137.4), (-139.3, -136.4), (-142.0, -133.4), (-142.8, -129), (-142.8, -124)]),
    line("1 recta", [(-178.1, -124), (-178.1, -101)], False), line("2 recta", [(-160.5, -124), (-160.5, -100.6)], False), line("3 recta", [(-142.8, -124), (-142.8, -100.2)], False),
    line("1 salida", [(-178.1, -101), (-177.4, -97.6), (-174.6, -95.2), (-170, -94.6)]), line("salida recta", [(-170, -94.6), (-111.9, -93.2)], False),
    line("2 salida", [(-160.5, -100.6), (-159.8, -97.2), (-157.0, -94.9), (-152.4, -94.2)]), line("3 salida", [(-142.8, -100.2), (-142.1, -96.8), (-139.3, -94.4), (-134.7, -93.75)]),
    line("4", [(-172.3, -59.4), (-118, -59.3)], False),
    line("4 norte", [(-118, -59.3), (-114.3, -58.7), (-112.2, -57.2), (-110.2, -54.7), (-108.5, -52.4), (-107.6, -50), (NEW, -46.5)]),
    line("5", [(-172.7, -18.6), (-117, -18.4)], False),
    line("5 sur", [(-117, -18.4), (-114.4, -18.7), (-112.1, -20.0), (-110.1, -21.9), (-108.4, -24.1), (-107.4, -26.6), (NEW, -29)]),
    line("5 norte", [(-117, -18.4), (-114.6, -18.1), (-112.6, -17.0), (-110.1, -15.0), (-108.1, -12.4), (-107.3, -9.1), (NEW, -5.9)]),
    line("6 sur", [(-119, 30.9), (-116.4, 30.6), (-113.2, 29.9), (-110.5, 28.2), (-108.1, 25.6), (-107.3, 23.1), (NEW, 20.6)]),
    line("6 norte", [(-119, 30.9), (-117, 31.0), (-114.1, 31.7), (-112.4, 32.8), (-110.5, 34.7), (-108.7, 37.0), (-107.6, 38.8), (NEW, 41)])]
d["holds"] = [
    {"runway": "04/22", "name": "A", "ts": [-81.0, -336.6], "heading_true": hdg(1, -1), "width": 15.8, "pattern": "A", "instruction": "22-04", "instruction_height": 3.0, "enhanced": False},
    {"runway": "04/22", "name": "B", "ts": [-75.9, -76.7], "heading_true": hdg(1, 0), "width": 17.8, "pattern": "A", "instruction": "22-04", "instruction_height": 3.0, "enhanced": False},
    {"runway": "04/22", "name": "C", "ts": [-82.4, 84.6], "heading_true": hdg(1, 1), "width": 15.6, "pattern": "A", "instruction": "22-04", "instruction_height": 3.0, "enhanced": False}]
edge = dict(kind="line", style="edge", group="taxi", smooth=False)
paint = [
    dict(edge, name="borde A este", points=[(-93.2, -158), (-93.4, -300), (-92.3, -306.2), (-90.1, -311.8), (-86.0, -317.9), (-79.4, -326.4), (-43.8, -363.2), (-39.6, -366.9), (-34, -368.8), (-28.4, -367.0), (-25.4, -364.4)]),
    dict(edge, name="borde A oeste", points=[(-113.6, -167.6), (-110.8, -173.2), (-109.4, -181), (-109.7, -299), (-108.4, -307.8), (-105.1, -317.6), (-99.5, -327.0), (-88.2, -340.0),
                                             (-59.6, -371.0), (-39.2, -391.6), (-30.5, -401.6), (-25.9, -409.6)]),
    dict(edge, name="borde B norte", points=[(-92.6, -48.2), (-90.5, -54.2), (-86.4, -60.0), (-80.6, -64.8), (-73.1, -67.8), (-60, -68.6), (-49, -68.6), (-41.8, -67.0), (-34.7, -62.9), (-28.5, -57.0), (-25.2, -50)]),
    dict(edge, name="borde B sur", points=[(-91.7, -101.4), (-88.1, -95.1), (-82.8, -89.7), (-76.6, -86.2), (-70, -84.9), (-48.4, -85.0), (-41.8, -86.4), (-35.1, -90.1), (-29.0, -95.2), (-25.3, -101)]),
    dict(edge, name="borde C norte", points=[(-93.2, 86.8), (-91.0, 88.0), (-88.0, 90.5), (-50.0, 129.9), (-30.2, 149.3), (-27.1, 153.0), (-25.2, 157)]),
    dict(edge, name="borde C sur", points=[(-92.2, 59.2), (-89.1, 66.0), (-84.4, 71.9), (-77.0, 79.1), (-60.4, 95.7), (-46.2, 110.0), (-41.9, 114.3), (-37, 116.4), (-31.8, 115.6), (-27.0, 111.6), (-25.0, 108)])]
sign = lambda name, text, ts, h, height, style="location", **k: dict(kind="sign", style=style, name=name, text=text, ts=list(ts), heading_true=h, height=height, group="taxi", **k)
paint += [sign("letra A1", "A", (-97.7, -181.4), hdg(0, -1), 2.9), sign("letra A2", "A", (-66.8, -347.0), hdg(1, -1), 2.9), sign("letra A3", "A", (-49.9, -375.4), hdg(-1, 1), 2.9),
          sign("letra B1", "B", (-66.3, -73.4), hdg(1, 0), 2.9), sign("letra B2", "B", (-42.4, -81.4), hdg(-1, 0), 2.9),
          sign("letra C1", "C", (-69.4, 102.7), hdg(1, 1), 2.9), sign("letra C2", "C", (-49.0, 113.4), hdg(-1, -1), 2.9),
          sign("a 1-3", "1-2-3", (-118.3, -137.4), hdg(-1, 0), 1.3, "stand"), sign("de 1-3", "3-2-1", (-118.4, -93.0), hdg(-1, 0), 1.3, "stand"),
          sign("max span", "MAX SPAN 24M", (-126.9, 30.9), hdg(-1, 0), 1.7, "stand")]
for n, t, a, b in (("1", -178.1, (-177.6, -133.6), (-177.5, -98.4)), ("2", -160.5, (-159.6, -133.1), (-159.6, -98.0)), ("3", -142.8, (-142.2, -133.4), (-141.4, -97.0))):
    paint += [sign(f"numero {n} sur", n, a, hdg(-.45, 1), 1.55, "stand"), sign(f"numero {n} norte", n, b, hdg(.45, 1), 1.55, "stand")]
for n, s in (("4", -59.3), ("5", -18.5), ("6", 30.8)):
    paint += [sign(f"numero {n} a", n, (-110.2, s + 4.4), hdg(-.8, -.6), 1.7, "stand"), sign(f"numero {n} b", n, (-110.2, s - 3.9), hdg(-.8, .6), 1.7, "stand")]
# spots where an aircraft waits after the pushback: yellow disc of 1.5 m with a thin bar across the lane and, on the side of the runway, S1 to S4 in yellow letters of 2.2 m
# along the lane, without a plate. S1 is read on the video of 2022 (V2, second 319), S2 is seen on it, and the satellite shows the same marks at 3 and 4.
for n, t, s in (("1", -102.75, -126.35), ("2", -107.05, -60.35), ("3", -107.15, -18.85), ("4", -107.15, 30.05)):
    paint.append(dict(kind="polygon", name=f"spot {n}", color="yellow", group="taxi", z_order=50, over_lines=True, outline=r([(t + .74 * math.cos(math.radians(a)), s + .74 * math.sin(math.radians(a))) for a in range(0, 360, 12)])))
    paint.append(dict(kind="line", name=f"spot {n} barra", color="yellow", width=.12, group="taxi", z_order=50, points=r([(t - 1.35, s), (t + 1.35, s)])))
    paint.append(dict(kind="text", name=f"spot {n} letras", color="yellow", text=f"S{n}", ts=[round(t + 2.62, 2), s], heading_true=hdg(0, 1), height=2.2, narrow=NARROW, group="taxi", z_order=50))
paint.append(dict(kind="polygon", name="spot 1 marca tapada", color="patch", group="road", z_order=-24, outline=r([(-105.35, -127.3), (-104.1, -127.3), (-104.1, -125.4), (-105.35, -125.4)])))   # V2, second 319
# taxi lines that were painted over in grey and still show, traced on the satellite captures at zoom 22
OLD_LINES = [[(-102.9, -124.6), (-103.3, -117), (-103.5, -101), (-103.9, -91), (-103.9, -40), (-104.0, -14)],
             [(-94.0, -76.8), (-95.6, -77.7), (-97.3, -78.4), (-100.7, -81.8), (-103.6, -86.5), (-105.3, -90.3), (-107.2, -92.0), (-109.6, -93.0)],
             [(-94.4, -76.0), (-95.6, -75.6), (-98.0, -74.2), (-99.9, -72.2), (-101.8, -69.8), (-103.1, -67.5), (-103.8, -65.0)],
             [(-107.0, -95.4), (-105.7, -96.4), (-104.6, -97.6), (-103.9, -99.6)],
             [(-121.0, -55.8), (-118.1, -53.9), (-115.1, -52.7), (-112.0, -52.4)], [(-106.2, -53.4), (-104.1, -54.4)], [(-113.0, -66.0), (-111.2, -66.2)],
             [(-122.4, -19.6), (-119.7, -21.8), (-117.5, -23.5), (-114.4, -24.7), (-111.3, -25.2)], [(-117.5, -13.3), (-115.1, -11.9), (-112.0, -11.2)], [(-106.2, -12.4), (-104.2, -13.3)],
             [(-123.6, 29.5), (-119.2, 26.6)], [(-106.6, 24.6), (-104.1, 25.8)], [(-106.5, 37.5), (-103.9, 36.3)]]
for i, q in enumerate(OLD_LINES):
    paint.append(dict(kind="line", name=f"linea tapada {i}", color="patch", width=.42, group="road", z_order=-24, points=r(trace(q) if len(q) > 2 else q)))
paint.append(sign("numero 4 frente", "4", (-187.3, -59.4), hdg(-1, 0), .9, "stand"))
# stop bars and type boxes of 4 and 5: nose wheel bars at two distances, names on both sides (photo p_atr)
for s in (-59.4, -18.6):
    for t in (-172.3, -175.1):
        paint.append(dict(kind="line", name=f"barra {t}", color="yellow", width=.42, group="apron", points=[(t, s - 1.0), (t, s + 1.0)]))
    for side in (1, -1):
        for t, text in ((-172.3, ("ATR42", "ATR72")), (-176.5, ("A318", "A319", "A320"))):
            for i, word in enumerate(text):
                n = len(text)
                paint.append(sign(f"tipo {word} {s} {side}", word, (t - .55 * n + 1.1 * i + .51, s + side * 2.25), hdg(-1, 0), .58, "plain", size=[2.3, 1.02]))
    paint.append(dict(kind="line", name=f"eje blanco {s}", color="white", width=.3, points=[(-186.2, s), (-175.4, s)]))
for t in (-178.1, -160.5, -142.8):
    paint.append(dict(kind="line", name=f"barra {t}", color="yellow", width=.3, points=[(t - 3.4, -114.2), (t + 3.4, -114.0)]))
paint += [dict(kind="line", name="6 eje", color="yellow", width=.2, style="dashed", on=2.0, off=1.4, points=[(-134.4, 30.7), (-164.0, 30.5)]),
          dict(kind="line", name="6 eje sur", color="yellow", width=.2, style="dashed", on=2.0, off=1.0, points=[(-119.0, 30.9), (-125.2, 30.9)]),
          dict(kind="line", name="6 barra", color="yellow", width=.3, points=[(-155.2, 29.5), (-155.2, 31.7)])]


def tick(t, s, h):
    """The small arrow heads on the lead-in lines."""
    u = (math.sin(math.radians(h)), math.cos(math.radians(h)))
    v = (u[1], -u[0])
    paint.append(dict(kind="line", name=f"punta {t} {s}", color="yellow", width=.18, group="taxi", points=[(t - u[0] * .8 + v[0] * .75, s - u[1] * .8 + v[1] * .75), (t + u[0] * .2, s + u[1] * .2),
                                                                                                      (t - u[0] * .8 - v[0] * .75, s - u[1] * .8 - v[1] * .75)]))


for t in (-178.1, -160.5, -142.8):
    tick(t, -103.4, 0)
for t in (-171.0, -153.0, -134.0):
    tick(t, -137.4, 270)
for t, s in ((-166.6, -94.6), (-146, -93.85), (-125.4, -93.15)):
    tick(t, s, 90)

# service road, crossings, zones
W = lambda name, pts, width=.15, **k: paint.append(dict(kind="line", name=name, color="white", width=width, group="road", points=pts, **k))
R = lambda name, pts, width=.15, **k: paint.append(dict(kind="line", name=name, color="red", width=width, points=pts, **k))
Y = lambda name, pts, width=.15, **k: paint.append(dict(kind="line", name=name, color="yellow", width=width, group="road", points=pts, **k))
gaps = [(-108.4, -105.4), (-69.2, -66.2), (-27.4, -24.4)]                                                        # the crossings that continue under the walkway
W("via borde oeste", [(-196.1, -156.4), (-195.65, -100), (-195.6, 36.4)], .32)
W("via borde oeste n", [(-195.6, 43.8), (-195.6, 48.0)], .32)
for i, t in enumerate((-196.45, -196.80)):
    Y(f"franja amarilla {i}", [(t - .4, -156.4), (t, -100), (t, 36.4)], .16)
for i, t in enumerate((-197.10, -198.95)):
    W(f"franja blanca {i}", [(t - .4, -156.4), (t, -100), (t, 36.4)], .12)
for a, b in ((-104.6, -16.6), (-9.4, 36.4)):
    W(f"eje pasarela {a}", [(-198.0, a), (-198.0, b)], .12, style="dashed", on=.9, off=.9)
paint.append(dict(kind="zebra", name="paso pasarela", points=[(-198.0, -16.2), (-198.0, -9.8)], width=1.6))
W("via borde este", [(-143.0, -156.4), (-143.0, -150.0), (-183.6, -150.0), (-187.6, -147.6), (-189.0, -143.2), (-189.05, 48.0)], .2)
R("via borde rojo", [(-143.3, -149.72), (-183.5, -149.72), (-187.3, -147.4), (-188.7, -143.1), (-188.8, 3.0)], .15)
W("via eje", [(-192.75, -146.5), (-192.75, -112.5)], .15, style="dashed", on=2.8, off=4.6)
for a, b in ((-103, -71.5), (-64.0, -30.0), (-22.5, 11.8), (14.5, 46.0)):
    W(f"via eje {a}", [(-192.6, a), (-192.6, b)], .15, style="dashed", on=2.8, off=4.6)
W("via eje sur", [(-190.6, -153.3), (-146.5, -153.3)], .15, style="dashed", on=2.8, off=5.0)
for s in (-106.9, -67.9, -25.9, 49.4):
    paint.append(dict(kind="zebra", name=f"cruce {s}", points=[(-195.0, s), (-189.4, s)], width=2.3))
paint.append(dict(kind="zebra", name="cruce 40", points=[(-198.0, 37.4), (-198.0, 42.2)], width=2.2))
for s, up in ((-103.9, 1), (-63.6, 1), (-22.6, 1), (-110.9, -1), (-70.2, -1), (-29.0, -1), (-7.6, -1)):              # stop bars and yield triangles
    t0, t1, tc = (-195.3, -192.4, -193.9) if up > 0 else (-192.3, -189.2, -190.8)
    W(f"pare {s}", [(t0, s), (t1, s)], .45)
    a, b = s + up * 2.3, s + up * 5.2
    if s != -7.6:
        W(f"ceda {s}", [(tc - .62, a), (tc + .62, a), (tc, b), (tc - .62, a), (tc + .62, a)], .22)
for t0, t1, s in ((-195.3, -192.8, 12.4),):
    W(f"pare {s}", [(t0, s), (t1, s)], .3)
# red line with white dashes: limits of stands 4 and 5
for name, pts in (("zona 45 sur", [(-188.7, -28.4), (-177.5, -28.4), (-170.0, -39.0), (-177.5, -49.3), (-188.7, -49.3)]), ("zona 5 norte", [(-188.7, -8.2), (-177.8, -8.2), (-169.4, 3.4), (-141.0, 3.4)]),
                  ("zona 4 sur", [(-188.7, -69.2), (-177.4, -69.2), (-169.0, -81.6), (-188.7, -82.0)]), ("zona 4 este", [(-169.0, -81.6), (-141.0, -80.9), (-141.0, 3.4)])):
    R(name, pts, .15)
    if name != "zona 4 este":
        W(name + " b", [(a, b + .22) for a, b in pts], .12, style="dashed", on=.9, off=.7)
R("zona 4 este b", [(-142.75, -81.0), (-142.75, -11.0)], .15)                                                    # second line, 2.1 m inside the first
W("limite 5 norte", [(-141.0, 3.6), (-107.2, 3.7)], .2)
paint.append(dict(kind="red_zone", name="zona entre 4 y 5", outline=[(-169.8, -38.8), (-167.4, -36.9), (-140.9, -36.7), (-140.9, -40.6), (-167.4, -40.9)], pitch=1.1, stripe=.36, frame=.26, edge=.06, angle=50))
R("zona 1-3", [(-185.8, -106.6), (-135.4, -105.2), (-135.3, -125.4), (-185.8, -125.7), (-185.8, -106.6), (-184.0, -106.55)], .22)
for t0, t1 in ((-170.7, -167.8), (-153.1, -150.0)):
    paint.append(dict(kind="red_zone", name=f"zona {t0}", outline=box(t0, t1, -125.3, -106.2), pitch=1.3, stripe=.40, frame=.22, edge=.06, angle=55))
W("linea 1-3", [(-186.4, -128.8), (-162.0, -128.8)], .15)
# helipads: white H in a yellow circle, white lane with yellow hatched links
W("helipuertos caja", [(-107.2, 12.8), (-189.0, 12.5)], .25)
W("carril helipuertos 1", [(-188.9, 48.6), (-136.0, 49.0), (-136.0, 51.2), (-188.9, 50.9)], .22)
W("carril helipuertos 2", [(-188.9, 49.75), (-136.0, 50.1)], .16)
for name, t, s in (("A", -137.4, 69.6), ("B", -163.8, 68.9), ("C", -170.8, 30.6), ("D", -144.2, 30.7)):
    ring = [(t + 8.7 * math.cos(math.radians(a)), s + 8.7 * math.sin(math.radians(a))) for a in range(0, 366, 6)]
    Y(f"helipuerto {name}", ring, .32)
    for x in (-2.15, 2.15):
        paint.append(dict(kind="polygon", name=f"H {name} {x}", color="white", z_order=4, outline=box(t + x - .62, t + x + .62, s - 4.7, s + 4.7)))
    paint.append(dict(kind="polygon", name=f"H {name}", color="white", z_order=4, outline=box(t - 1.6, t + 1.6, s - .62, s + .62)))
    lo, hi = ((51.4, s - 8.8) if s > 50 else (s + 8.8, 48.4))
    for x in (-.95, .95):
        Y(f"enlace {name} {x}", [(t + x, lo), (t + x, hi)], .12)
    k = lo + .3
    while k + 1.0 < hi:
        Y(f"enlace {name} {k:.1f}", [(t - .95, k), (t + .95, k + 1.0)], .22)
        k += .95
# slabs of newer concrete, as pale squares on the image
for i, q in enumerate((box(-184.8, -181.0, -113.6, -108.6), box(-133.0, -129.0, -66.6, -60.6), box(-161.2, -157.4, -27.0, -21.2), box(-154.0, -150.4, -21.6, -16.6), box(-103.4, -99.6, -11.2, -6.4),
                      box(-103.4, -99.6, -26.2, -21.4), box(-103.4, -99.6, -36.6, -33.4), box(-106.6, -102.8, 54.6, 64.0), box(-100.0, -96.6, 69.4, 74.4), box(-101.2, -97.6, 31.8, 34.2), box(-115.0, -112.0, -95.0, -91.2),
                      box(-114.8, -111.8, -139.4, -135.6))):
    paint.append(dict(kind="polygon", name=f"losa nueva {i}", color="patch", group="road", z_order=-28, outline=q))
# painted-over marks of the old runway, still visible as dark patches
old = [(-747, -724, -15, -11), (-747, -724, 7, 10), (-580, -550, -19, -11), (-580, -550, 7, 15), (-431, -410, -14.5, -11), (-431, -410, 7, 10.5), (-373, -327, -19, -11), (-373, -327, 7, 15),
       (-280, -258, -13, -11), (-280, -258, 7, 9), (-221, -199, -15.5, -12), (-221, -199, 6, 10), (-72, -49, -13, -11), (-72, -49, 7, 9), (266, 287, -12.5, -10.5), (266, 287, 8, 10),
       (417, 439, -14, -10.5), (417, 439, 7.5, 11), (545, 590, -19, -11), (545, 590, 7.5, 16), (731, 754, -13.8, -10.6), (731, 754, 8, 11.4)]
for i, (s0, s1, t0, t1) in enumerate(old):
    paint.append(dict(kind="polygon", name=f"marca vieja {i}", color="erased", group="road", z_order=-20, outline=box(t0, t1, s0, s1)))
paint.append(dict(kind="polygon", name="umbral viejo 04", color="erased", group="road", z_order=-20, outline=box(-23.6, 20.2, -653.4, -652.4)))
for i in range(5):
    t = -17.6 + 7.4 * i
    paint.append(dict(kind="line", name=f"flecha vieja {i}", color="erased", width=.8, group="road", points=[(t - 1.5, -665), (t, -655.4), (t + 1.5, -665)]))
for g in (-1, 1):
    for k in range(6):
        a = C + g * 1.8 * (1 + 2 * k)
        paint.append(dict(kind="polygon", name=f"barra vieja {g} {k}", color="erased", group="road", z_order=-20, outline=box(min(a, a + g * 1.8), max(a, a + g * 1.8), 868.6, 898.0)))
# car parks and roads of the landside: every line read on the satellite image at zoom 21
def stalls(name, a, b, depth, n, color="white"):
    """n bays along a -> b, to the left of it."""
    paint.append(dict(kind="stalls", name=name, points=[a, b], depth=depth, pitch=round(math.dist(a, b) / n, 4), color=color))


BLOCKS = [(-20.95, -33.45, 5), (-41.0, -53.45, 5), (-54.95, -67.4, 5), (-68.9, -81.4, 5), (-82.9, -92.9, 4)]                  # middle island: five bays, then a passage 1.5 m wide
for i, (s0, s1, n) in enumerate(BLOCKS):
    stalls(f"centro oeste {i}", (-271.95, s1), (-271.95, s0), 4.4, n, "yellow")
    stalls(f"centro este {i}", (-269.5, s0), (-269.5, s1), 4.4, n, "yellow")
    if i > 1:
        for t in (-276.35, -265.1):
            Y(f"paso {i} {t}", [(t, s0), (t, s0 + 1.5)], .1)
for t in (-271.5, -270.4):
    W(f"eje parqueadero {t} a", [(t, -33.6), (t, -20.8)], .14)
    W(f"eje parqueadero {t} b", [(t, -93.0), (t, -39.4)], .14)
stalls("este", (-260.0, -49.32), (-260.0, -92.4), 5.0, 17, "yellow")
stalls("oeste", (-286.4, -49.95), (-286.4, -87.9), 4.3, 15)
stalls("oeste norte", (-285.7, -19.9), (-285.7, -34.9), 4.3, 6)
stalls("norte oeste", (-298.3, 17.0), (-298.3, -2.9), 4.1, 8)
stalls("norte centro 1", (-281.35, 11.9), (-268.85, 11.9), 4.3, 5)
stalls("norte centro 2", (-267.2, 11.9), (-252.1, 11.9), 4.3, 6)
stalls("norte centro 3", (-268.85, 10.1), (-281.35, 10.1), 4.5, 5)
stalls("norte centro 4", (-252.1, 10.1), (-267.2, 10.1), 4.5, 6)
stalls("norte sur 1", (-288.8, -4.4), (-268.9, -4.4), 4.4, 8)
stalls("norte sur 2", (-260.0, -4.4), (-255.1, -4.4), 4.4, 2)
for t in (-285.7, -281.35):                                                                                                  # motorcycles
    stalls(f"motos {t}", (t, 5.5), (t, 16.5), 2.2, 11)
    W(f"motos fondo {t}", [(t, 5.5), (t, 16.5)], .14)
W("paso norte fin", [(-268.85, 5.6), (-267.2, 5.6)], .1)
for z in (10.1, 11.9):
    W(f"franja norte {z} a", [(-281.35, z), (-268.85, z)], .14)
    W(f"franja norte {z} b", [(-267.2, z), (-252.1, z)], .14)


# yellow edges, white frame around the symbol: photo of the car park, 2023
def blue(name, o, u, v, w=2.53, long=4.6):
    """Two bays for wheelchairs with the hatched aisle between: o = corner, u = along the row, v = from the head of the bay to the lane."""
    at = lambda a, b: (o[0] + u[0] * a + v[0] * b, o[1] + u[1] * a + v[1] * b)
    paint.append(dict(kind="polygon", name=f"azul {name}", color="blue", group="road", z_order=-10, outline=[at(0, 0), at(3 * w, 0), at(3 * w, long), at(0, long)]))
    for k in range(4):
        b = .15 + .82 * k
        paint.append(dict(kind="polygon", name=f"azul {name} raya {k}", color="white", group="road", z_order=-8, outline=[at(w + .06, b), at(2 * w - .06, b + 1.2), at(2 * w - .06, b + 1.62), at(w + .06, b + .42)]))
    for a in (0, w, 2 * w, 3 * w):
        Y(f"azul {name} borde {a:.1f}", [at(a, 0), at(a, long)], .12)
    Y(f"azul {name} frente", [at(0, long), at(3 * w, long)], .10)
    for a in (w / 2, 2.5 * w):                                                                                              # symbol: head, back, seat, leg, wheel
        c = long / 2
        W(f"azul {name} marco {a:.1f}", [at(a - .82, c - 1.05), at(a + .82, c - 1.05), at(a + .82, c + 1.05), at(a - .82, c + 1.05), at(a - .82, c - 1.05)], .06)
        dot = [at(a - .08 + .13 * math.cos(math.pi * i / 4), c - .62 + .13 * math.sin(math.pi * i / 4)) for i in range(8)]
        paint.append(dict(kind="polygon", name=f"azul {name} cabeza {a:.1f}", color="white", group="road", z_order=-8, outline=dot))
        W(f"azul {name} cuerpo {a:.1f}", [at(a - .08, c - .42), at(a - .05, c + .1), at(a + .32, c + .12), at(a + .46, c + .55)], .13)
        W(f"azul {name} rueda {a:.1f}", [at(a - .02 + .42 * math.cos(math.radians(x)), c + .22 + .42 * math.sin(math.radians(x))) for x in range(10, 235, 25)], .11)


blue("1", (-255.4, -25.9), (0, -1), (-1, 0))
blue("2", (-255.4, -41.72), (0, -1), (-1, 0))
blue("3", (-267.6, -4.4), (1, 0), (0, 1), 2.53, 4.4)
paint.append(dict(kind="zebra", name="paso terminal", points=[(-251.9, -36.7), (-245.6, -36.9)], width=3.0))
paint.append(dict(kind="zebra", name="paso norte", points=[(-251.8, -.5), (-247.0, -.5)], width=1.6))
W("eje front", [(-248.9, -104), (-248.9, -16)], .12, style="dashed", on=2.0, off=4.0)
# lane of the taxis on the west leg: two edges and white bars in the bend
for i, q in enumerate(([(-302.2, -46.2), (-301.3, -46.9), (-299.55, -48.9), (-297.75, -52.4), (-297.75, -65.0), (-297.75, -87.0)], [(-301.5, -44.9), (-299.4, -45.7), (-297.8, -47.1), (-296.4, -49.5), (-295.6, -52.0), (-295.5, -55.2), (-295.6, -64.0), (-295.7, -90.0)])):
    W(f"taxis borde {i}", geom.smooth_curve(q, 5), .14)
for i, q in enumerate(([(-302.3, -46.0), (-301.7, -44.9), (-300.8, -45.1), (-301.4, -46.7)], [(-299.9, -48.4), (-298.6, -46.6), (-298.0, -47.1), (-299.4, -49.1)], [(-298.3, -51.5), (-296.5, -49.6), (-296.1, -50.3), (-297.9, -52.2)],
                       [(-297.7, -55.2), (-295.6, -53.5), (-295.5, -54.7), (-296.2, -55.3)])):
    paint.append(dict(kind="polygon", name=f"taxis barra {i}", color="white", group="road", z_order=-8, outline=q))
for name, q in KERB.items():                                                                                                 # white edge line along the kerbs of the road (video of the road)
    if name in ("north lawn", "south lawn"):
        W(f"borde {name}", geom.offset(q, -.35), .12)
    elif name == "island":
        k = next(i for i, x in enumerate(q) if x[0] > -253 and -37 < x[1] < -34)
        for i, part in enumerate((q[:k - 1], q[k:])):
            W(f"borde isla {i}", geom.offset(part, -.35), .12)
for i, (a, b) in enumerate((((-314.3, -41.1), (-311.3, -41.1)), ((-306.1, -41.2), (-303.2, -41.4)), ((-298.4, -43.2), (-296.1, -45.0)), ((-293.6, -49.2), (-292.9, -52.0)), ((-313.3, -33.9), (-310.3, -33.9)), ((-305.0, -34.1), (-302.0, -33.9)),
                            ((-278.6, -9.3), (-275.4, -9.3)), ((-270.8, -9.3), (-267.8, -9.3)), ((-263.0, -9.4), (-259.8, -9.6)), ((-255.6, -10.8), (-253.4, -12.6)), ((-292.6, -20.0), (-292.4, -17.0)), ((-292.8, -28.0), (-292.8, -25.0)))):
    W(f"eje corto {i}", [a, b], .14)
for t, s, h in ((-247.2, -26, 0), (-247.2, -58, 0), (-247.2, -84, 0), (-250.5, -30, 0), (-250.5, -58, 0), (-279.2, -28, 0), (-279.2, -47.5, 180), (-279.2, -60.2, 180), (-279.2, -73.5, 180), (-279.2, -87, 180),
                (-262.6, -28.5, 0), (-262.6, -46.6, 0), (-262.6, -59.8, 0), (-262.6, -73.5, 0), (-262.6, -85.6, 0), (-270.6, -18.9, 270), (-270.8, -36.3, 270), (-270.4, -94.9, 90),
                (-278.8, 18.6, 270), (-268.6, 18.6, 270), (-254.4, 18.6, 270), (-291.2, 11.5, 180), (-279.3, 2.7, 90), (-254.8, 2.7, 90), (-249.3, 11.5, 0),
                (-309.0, -39.75, 90), (-309.4, -42.2, 90), (-308.6, -35.2, 270), (-309.0, -32.6, 270), (-294.2, -59.0, 180), (-294.1, -86.5, 180), (-206, -57.8, 270), (-206, -13.4, 90), (-226.6, -110.4, 90)):
    paint.append(dict(kind="arrow", name=f"flecha {t} {s}", color="white", group="road", ts=[t, s], heading_true=round((AXIS + h) % 360, 2), length=3.6, width=.22))
W("carretera borde 1", geom.offset([(-349, 58), (-340, 38), (-335, 10), (-333, -20)], 3.7), .12)
for p in paint:
    for k in ("points", "outline"):
        if k in p:
            p[k] = r(p[k])
d["paint"] = paint
d["stands"] = [dict(name=n, ts=list(ts), heading_true=h, size=z, kind=k, airlines=a, label=False, stop_bar=False, lead_in=False) for n, ts, h, z, k, a in (
    ("1", (-178.1, -114.1), hdg(0, 1), "B", "tie_down", []), ("2", (-160.5, -114.1), hdg(0, 1), "B", "tie_down", []), ("3", (-142.8, -114.1), hdg(0, 1), "B", "tie_down", []),
    ("4", (-172.3, -59.4), hdg(-1, 0), "C", "gate", ["ava", "efy"]), ("5", (-172.7, -18.6), hdg(-1, 0), "C", "gate", ["ava", "efy"]), ("6", (-155.2, 30.6), hdg(-1, 0), "B", "tie_down", []))]
N = {"r04": [C, -797], "rA": [C, -414], "rA2": [C, -352], "rB": [C, -76], "rC2": [C, 98], "rC": [C, 178], "r22": [C, 811.6], "a1": [-46.2, -372.2], "a2": [-81, -336.6], "a3": [-101.4, -300], "a4": [-101.3, -157],
     "l1": [-102.0, -137.4], "l2": [-106.7, -94.6], "l3": [-95.6, -77.0], "l4": [NEW, -59.3], "l5": [NEW, -18.5], "l6": [NEW, 30.8], "l7": [-106.1, 51.2], "b1": [-76, -76.6], "b2": [-24, -76.6], "c1": [-93, 73.6], "c2": [-82.4, 84.6], "c3": [-49, 118.6],
     "p1a": [-178.1, -137.4], "p2a": [-160.5, -137.4], "p3a": [-142.8, -137.4], "p1b": [-178.1, -94.6], "p2b": [-160.5, -94.3], "p3b": [-142.8, -93.8], "p1": [-178.1, -114.1], "p2": [-160.5, -114.1], "p3": [-142.8, -114.1], "p4": [-172.3, -59.4], "p5": [-172.7, -18.6], "p6": [-155.2, 30.6]}
RW = ["r04", "rA", "rA2", "rB", "rC2", "rC", "r22"]
E = [(a, b, "", "runway") for a, b in zip(RW, RW[1:])] + [(a, b, "A", "taxi") for a, b in (("rA", "a1"), ("rA2", "a1"), ("a1", "a2"), ("a2", "a3"), ("a3", "a4"))] + [("rB", "b2", "B", "taxi"), ("b2", "b1", "B", "taxi"), ("b1", "l3", "B", "taxi")] + [
    (a, b, "C", "taxi") for a, b in (("rC", "c3"), ("rC2", "c3"), ("c3", "c2"), ("c2", "c1"), ("c1", "l7"))] + [(a, b, "", "taxi") for a, b in (
        ("a4", "l1"), ("l1", "l2"), ("l2", "l3"), ("l2", "l4"), ("l3", "l4"), ("l4", "l5"), ("l5", "l6"), ("l6", "l7"), ("l1", "p3a"), ("p3a", "p2a"), ("p2a", "p1a"), ("p1a", "p1"), ("p2a", "p2"), ("p3a", "p3"), ("p1", "p1b"), ("p2", "p2b"), ("p3", "p3b"),
        ("p1b", "p2b"), ("p2b", "p3b"), ("p3b", "l2"), ("l4", "p4"), ("l5", "p5"), ("l6", "p6"))]
d["taxi_network"] = {"nodes": N, "edges": [{"from": a, "to": b, "name": n, "kind": k} for a, b, n, k in E]}

# ----------------------------------------------------------------------------------------------------- fence and boundary
FENCE = [  # perimeter: clear edge of the strip against the forest, traced where the image shows the line
    [(-201.6, -168), (-201.6, -159.5), (-201.6, -124.6)],
    [(-149.6, -175), (-134, -175), (-127, -183), (-124.4, -192), (-124.4, -310), (-121, -322), (-115, -332), (-66.6, -387), (-63.6, -396), (-63.4, -560), (-63.6, -800), (-63.0, -903), (-60, -917), (-50, -928), (-44, -943), (-20, -960.4), (4, -965.4),
     (35, -960.4), (57.8, -948.4), (59.4, -915)],
    [(56.6, -424), (55.6, -340), (55.0, -100), (54.6, 100), (55.4, 300), (54.6, 480), (53.8, 600), (55.2, 700), (56.4, 850), (57.0, 930), (51.0, 949.6), (36.0, 957.4), (0, 960.4), (-36, 959.4), (-50, 953.0), (-57.4, 936), (-58.6, 850), (-60.4, 705)],
    [(-65.6, 380), (-65.4, 330), (-64.4, 134), (-70.4, 119), (-80.0, 106.6), (-92.0, 95.6), (-106, 89.4), (-150, 90.4), (-199, 91.6), (-226.6, 92)]]
d["tools"] = {"fence": [r(f) for f in FENCE], "kerb": {k: r(q) for k, q in KERB.items()}}
d["boundary"] = r([(-201.6, -168), (-149.6, -176)] + FENCE[1][1:] + [(82, -880), (92, -700), (92, -550), (72, -440)] + FENCE[2] + [(-79, 700), (-79, 640), (-61.5, 625), (-64, 545), (-139, 545), (-139, 372), (-66, 372)] + FENCE[3][1:] +
                  [(-240, 100), (-275, 118), (-318, 122), (-348, 96), (-362, 74), (-346, 40), (-341, 5), (-338, -60), (-333, -100), (-322, -130), (-306, -140), (-262, -122), (-240, -122), (-224, -128), (-203, -128)])

# ------------------------------------------------------------------------------------------------------------- buildings
B = lambda name, outline, height, module, origin, **k: dict(name=name, outline=r(outline), height=height, module=module, origin_ts=list(origin), **k)
SV = "buildings/service.py"
room = lambda o, z, cell, range_m, strength: dict(outline=r(o), z=z, cell=cell, range_m=range_m, strength=strength)
rect = lambda t0, t1, s0, s1: [(t0, s0), (t1, s0), (t1, s1), (t0, s1)]
turned = lambda p, q, depth: (lambda k, u: [p, q, (q[0] - u[1] * depth, q[1] + u[0] * depth), (p[0] - u[1] * depth, p[1] + u[0] * depth)])(0, ((q[0] - p[0]) / math.dist(p, q), (q[1] - p[1]) / math.dist(p, q)))
d["buildings"] = [
    B("Terminal", [(-241.0, -77.5), (-231.0, -77.5), (-231.0, -46.0), (-206.3, -46.0), (-206.3, -39.5), (-211.9, -39.5), (-211.9, -16.6), (-233.5, -16.6), (-233.5, -33.6), (-240.5, -33.6), (-241.0, -43.4)], 10.0,
      "buildings/terminal.py", (-211.9, -28), night_ref=80, rooms=[room(rect(-240.4, -231.6, -77.0, -43.8), 4.3, 5.0, 11, 1.0)]),
    B("Antigua", [(-230.7, -84.5), (-214.2, -84.5), (-214.2, -68.8), (-216.4, -68.8), (-216.4, -46.0), (-229.0, -46.0), (-230.7, -77.5)], 18.7, "buildings/old.py", (-216.4, -58), night_ref=80),
    B("Pasarela", [(-199.8, -105.4), (-196.2, -105.4), (-196.2, 29.6), (-199.8, 29.6), (-199.8, -37.3), (-211.8, -37.3), (-211.8, -40.2), (-199.8, -40.2)], 4.2, "buildings/walkway.py", (-196.4, -38)),
    B("Bomberos", rect(-228.6, -216.8, -10.0, 8.6), 6.7, SV, (-217, 0)),
    B("Bovedas", [(-229.1, 8.5), (-205.0, 8.5), (-205.0, 16.8), (-216.6, 16.8), (-216.6, 28.6), (-229.1, 28.6)], 4.7, SV, (-217, 18)),
    B("Cubierta_norte", rect(-227.8, -215.9, 33.6, 39.1), 3.6, SV, (-216, 36)),
    B("Tanque_elevado", rect(-252.5, -237.1, 38.8, 46.3), 15.6, SV, (-245, 42.6), lawn=True),
    B("Porteria_parqueo", rect(-288.1, -284.2, -47.9, -39.3), 2.9, SV, (-286.6, -43.4)),
    B("Cubierta_blanca", [(-248.4, -112.8), (-238.9, -115.2), (-235.4, -102.4), (-244.7, -99.8)], 4.4, SV, (-241.9, -107.5), lawn=True),
    B("Planta_combustible", [(-217.6, -193.0), (-192.2, -209.6), (-184, -205.8), (-171, -205.8), (-160, -205.8), (-156, -218), (-151.6, -218), (-151.6, -181.5), (-190, -181.5), (-206.2, -183.2)], 4.1, SV, (-165, -200), lawn=True),
    B("VOR", [(-100.3, 472.7), (-96.7, 475.5), (-98.2, 478.1)] + [(-114 + 13.2 * math.cos(math.pi * i / 8), 473.6 + 13.2 * math.sin(math.pi * i / 8)) for i in range(1, 16)], 2.5, SV, (-114, 473.6)),
    B("Jardin_meteorologico", [(-299.4, 72.8), (-291.0, 62.6), (-283.2, 68.0), (-291.4, 78.4)], 6, SV, (-291.5, 70), lawn=True),
]
for name, p, q, depth, h in (("Caseta_VOR", (-86.8, 389.4), (-83.8, 389.4), 2.6, 2.5), ("Caseta_este", (59.4, 858.0), (62.6, 858.0), 3.2, 2.5), ("Casa_oeste_1", (-326.7, 88.6), (-314.9, 101.4), 4.2, 3.4),
                             ("Casa_oeste_2", (-316.3, 94.8), (-309.7, 89.6), 5.6, 3.6), ("Casa_oeste_3", (-267.6, 65.6), (-261.8, 64.9), 6.2, 3.5), ("Bodega_norte", (-259.1, 138.3), (-241.9, 133.0), 12.8, 5.0),
                             ("Casa_sur_1", (-285.2, -136.4), (-281.2, -136.4), 3.4, 2.6), ("Casa_sur_2", (-287.6, -133.0), (-281.8, -133.0), 2.9, 2.6)):
    o = turned(p, q, depth)
    d["buildings"].append(B(name, o, h, SV, (sum(x for x, _ in o) / 4, sum(y for _, y in o) / 4)))
d["fences"] = []
d["clear"] = {"vegetation": [{"name": "aeropuerto", "outline": d["boundary"]}], "objects": [{"name": "aeropuerto", "outline": d["boundary"]}]}
# X-Plane 12: its own roads go inside the airport and under the roads traced here
d["clear"]["roads"] = [{"name": "aeropuerto", "outline": d["boundary"]}] + [{"name": p["name"], "outline": p["outline"]} for p in d["pavements"] if p["use"] == "road"]
d["frequencies"] = [{"kind": "tower", "mhz": 118.45, "name": "Yariguies TWR"}, {"kind": "approach", "mhz": 119.0, "name": "Bucaramanga APP"}]
d["terrain"] = {}
walk = lambda name, p, q, width=1.2: dict(name=name, from_tsz=list(p), to_tsz=list(q), width=width)
d["links"] = [
    walk("Pasarela, de punta a punta", (-197.98, -108.0, 0), (-197.98, 34.0, 0), 1.6),
    walk("Pasarela - ramal", (-198.2, -37.7, 0), (-209.9, -37.7, 0)),
    walk("Ramal - puerta de vidrio del bloque de escaleras", (-209.9, -37.7, 0), (-209.9, -39.15, 0), .8),
    walk("Ramal - entrada de pasajeros", (-209.9, -37.85, 0), (-215.8, -37.85, 0), 1.2),
    walk("Paso central - anden de la fachada vieja", (-201.0, -57.2, 0), (-215.3, -57.2, 0)),
    walk("Anden de la terminal - porteria, junto a la via", (-244.0, -88.0, 0), (-243.5, -102.6, 0), .9),
    walk("Anden de la terminal - porteria, junto a la cerca", (-231.1, -86.0, 0), (-231.1, -109.2, 0), .9),
    walk("Via interna - Patio sur, bajo la cubierta blanca", (-250.6, -108.6, 0), (-232.0, -113.1, 0), 5.2),
]
d["sense_ok"] = [
    dict(ts=[-210.7, 9.1], radius=5.6, why="S1: columns on the edge of the carport of the fire station; trucks go in from the apron side"),
    dict(ts=[-210.7, 16.4], radius=5.6, why="S1: columns on the edge of the carport of the fire station; trucks go in from the apron side"),
    dict(ts=[-229.75, -113.9], radius=3.5, why="S1: gate of the south yard, closed"),
    dict(ts=[-315.3, -28.6], radius=2, why="P3: short pavement beside the entrance"),
]
for k in ("objects", "library_objects", "lights"):
    d.setdefault(k, [])
with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, indent=1, ensure_ascii=False)
print("OK   ", len(P), "pavements,", len(d["buildings"]), "buildings,", len(d["paint"]), "paint entries")
