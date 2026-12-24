"""Everything that stands on the ground of SKEJ: fence, masts, garden, trees, vehicles, people and lights. Run after plan.py:
python3 barrancabermeja/tools/place.py airport-scenery/scripts barrancabermeja/airport.json"""
import json
import math
import os
import random
import sys

sys.path.insert(0, sys.argv[1])
from aptkit import config, geom  # noqa: E402

PATH = sys.argv[2]
ap = config.load(PATH)
with open(PATH, encoding="utf-8") as f:
    d = json.load(f)
rnd = random.Random(29)
H = lambda dt, ds: round(ap.frame.true_heading(dt, ds), 2)
NORTH, SOUTH, EAST, WEST = H(0, 1), H(0, -1), H(1, 0), H(-1, 0)              # directions of the plan (+s, -s, +t, -t), not of the compass
paved = [(p["name"], p["outline"]) for p in ap.pavements]
objects, library, raw = [], [], []


def put(model, t, s, heading, **k):
    objects.append(dict(model=model, ts=[round(t, 3), round(s, 3)], heading_true=round(heading % 360, 2), **k))


def lib(path, t, s, heading, **k):
    library.append(dict(path=path, ts=[round(t, 2), round(s, 2)], heading_true=round(heading % 360, 1), **k))


def own(name, t, s, heading, glass=False):
    for e in ("", "_vidrio") if glass else ("",):
        raw.append(dict(file=f"objects/xplane/EJA_{name}{e}.obj", ts=[round(t, 2), round(s, 2)], heading_true=round(heading % 360, 2), sims=["xp11", "xp12"]))


def along(a, b, step):
    """Sections from a to b, never farther apart than step."""
    long = math.dist(a, b)
    n = max(1, math.ceil(long / step - .02))
    u = ((b[0] - a[0]) / long, (b[1] - a[1]) / long)
    for i in range(n):
        yield (a[0] + u[0] * long * i / n, a[1] + u[1] * long * i / n), u, long / n


# ----------------------------------------------------------------------------- fence, dark green, 2.5 m sections, outside on the right
FENCE = [line for line in d["tools"]["fence"] if line[0][0] != -201.6] + [
    [(-201.8, -124.9), (-212.0, -125.4), (-222.0, -122.6), (-229.6, -118.3)],                               # yard of the loading canopy
    [(-229.6, -110.8), (-229.6, -86.4)],
    [(-201.6, -168), (-201.6, -125.2)][::-1],
    [(-252.6, 24.4), (-289.8, 24.4), (-303.0, 33.4), (-321.0, 45.4)],                                       # behind the north car park
    [(-320.8, 45.6), (-333.0, 61.0), (-345.0, 73.6), (-347.4, 76.8)][::-1],                                 # along the main road, up to the earth track
    [(-320.8, 45.4), (-320.8, -11.6)],
    [(-320.8, -11.8), (-320.8, -24.4), (-315.2, -28.2), (-313.2, -29.3)],                                   # turns in along the entrance up to the gate (Street View)
    [(-313.6, -46.7), (-317.4, -48.4), (-320.8, -52.6), (-320.8, -99.0)],
]
k = 0
for line in FENCE:
    for a, b in zip(line, line[1:]):
        for p, u, step in along(a, b, 2.57):
            c = (p[0] + u[0] * step / 2, p[1] + u[1] * step / 2)
            hit = [n for n, q in paved if geom.inside(c, q) and not n.startswith(("Franja", "Tierra", "Canal", "Zanja", "Patio sur"))]
            if hit:
                print(f"FAIL  fence over {hit[0]} at {c[0]:.1f}, {c[1]:.1f}")
            put("fence_brace" if k % 10 == 5 else "fence_section", *p, H(*u))
            k += 1
GATES = [(-229.75, -117.3, NORTH), (-229.75, -110.65, SOUTH),                                                  # yard, closed: supposed
         (-234.6, -16.4, NORTH), (-234.6, -9.8, SOUTH),                                                     # between terminal and fire station (photo 24)
         (-312.5, -29.7, H(1, -.16)), (-312.7, -37.05, EAST), (-312.7, -38.15, EAST), (-312.7, -46.3, H(1, .16))]   # entrance, four leaves open, two of them on the median (Street View, satellite)
for t, s, h in GATES:
    put("gate_leaf", t, s, h)

# --------------------------------------------------------------------------------------------------------------- masts, poles, signs
MASTS = [(-200.6, -126.6), (-201.6, -87.3), (-201.2, 53.5), (-200.3, 92.8)]
LAMPS = [(-252.75, -45.8, 90), (-259.6, -13.9, 90), (-260.9, 23.4, 90), (-301.4, 8.0, 0), (-288.0, -20.6, 50), (-309.0, -45.8, 60)]
POLES = [(-353.0, 71.4, (.62, .78)), (-338.4, 49.0, (-.86, .5)), (-323.2, -25.4, (-1, .1)), (-324.8, -59.6, (-1, 0))]
put("met_mast", -60.0, -555.6, EAST)                                                                         # weather enclosure seen on the satellite image, s -551 to -577
put("met_mast", -82.0, 386.5, EAST)                                                                          # small enclosure near end 22
SIGNS = [("sign_n_b", -33.3, -16.5, NORTH), ("sign_s_b", -33.3, -136.3, SOUTH), ("sign_n_c", -33.5, 202.2, NORTH), ("sign_s_c", -34.8, 83.8, SOUTH),
         ("sign_n_a", -33.5, -333.7, NORTH), ("sign_s_a", -34.2, -453.6, SOUTH),
         ("sign_out_b", -61.8, -97.9, EAST), ("sign_hold_b", -61.8, -56.0, WEST),
         ("sign_out_c", -59.8, 88.3, H(1, 1)), ("sign_hold_c", -77.3, 105.9, H(-1, -1)),
         ("sign_out_a", -75.9, -362.9, H(1, -1)), ("sign_hold_a", -57.3, -341.4, H(-1, 1))]
for q in SIGNS:
    put(*q)
put("billboard", -318.3, -17.3, WEST)
put("billboard_small", -318.3, -60.0, WEST)
put("hydrant", -211.2, -18.3, EAST)


# ------------------------------------------------------------------------------------------------------------------------- hedges
def hedge(model, points, gaps=()):
    for a, b in zip(points, points[1:]):
        for p, u, _ in along(a, b, 2.0):
            c = (p[0] + u[0], p[1] + u[1])
            if not any(lo < c[1] < hi for lo, hi in gaps):
                put(model, *p, H(*u))


hedge("hedge_green", [(-253.8, -92.0), (-253.8, -26.0)], [(-39.4, -34.0)])                                                   # between car park and arrival road (photos 12, 15, 16)
hedge("hedge_green", [(-253.7, -25.8), (-254.2, -18.6), (-256.6, -14.6)])
hedge("hedge_green", [(-261.0, -13.9), (-280.0, -14.1), (-284.6, -15.4), (-287.6, -19.0)])
hedge("hedge_green", [(-289.2, -23.4), (-289.3, -33.4)])
hedge("hedge_green", [(-289.3, -40.6), (-289.3, -60.0)])                                                     # west side, seen from the main road (Street View)
hedge("hedge_dark", [(-201.9, -85.6), (-201.9, -75.0)])                                                      # along the walkway (photos 9 and 19)
for t, s in ((-202.0, -73.9), (-202.4, -72.6)):
    put("bush_ixora", t, s, rnd.randrange(360))
for x in ("garden_feather", "garden_corner"):
    put(x, -208.0, -50.4, NORTH)                                                                     # slope between the old building and the grey block (photos of 2020-2023)
hedge("hedge_ixora", [(-210.3, -34.2), (-210.3, -29.6)])                                                     # garden in front of the letters, plant by plant (photo of January 2024)
hedge("hedge_ixora", [(-210.3, -25.2), (-210.3, -20.4)])
put("hedge_round", -209.7, -28.3, NORTH)
put("palm_areca", -209.4, -31.2, 30)
put("pebble_bed", -206.8, -29.5, NORTH)
for t, s in ((-204.8, -33.1), (-205.0, -32.1), (-205.9, -31.7), (-207.1, -31.4), (-208.1, -33.2), (-208.6, -32.0),
             (-205.15, -44.0), (-205.15, -42.7), (-205.2, -40.9)):                                             # dark red crotons, the last three at the foot of the grey block
    put("bush_croton", t, s, rnd.randrange(360))
for t, s in ((-205.0, -29.9), (-204.8, -26.6), (-204.9, -22.8), (-206.0, -21.7)):
    put("bush_croton_small", t, s, rnd.randrange(360))
put("tree_cone", -208.4, -62.1, 40)
put("tree_feather", -244.0, -41.2, 20)                                                                      # in front of the white wing and beside the hall (photo of the car park, 2023)
put("palm_low", -243.2, -38.9, 75)
put("sign_planet", -254.62, -40.7, WEST)
for i in range(5):
    put("bush_croton", -242.2 + rnd.uniform(-.06, .06), -46.0 - .85 * i, rnd.randrange(360))
put("tree_cone", -236.3, -22.0, 130)                                                                         # two in front of the white wing (photo 16)
put("tree_cone", -236.7, -30.4, 250)
for t, s in ((-242.8, -26.6), (-242.6, -32.0), (-241.2, -32.4)):
    put("bush_ixora", t, s, rnd.randrange(360))
put("palm_silver", -207.8, -80.6, 20)
for s in (-57.9, -59.6, -61.4, -68.0, -70.4):                                                                # in front of the glass of the hall (photos 12 and 15)
    put("palm_low", -243.1, s, rnd.randrange(360))
KERB = d["tools"]["kerb"]                                                                                     # lawn on the left of every line
cut = lambda q: next(i for i, x in enumerate(q) if x[0] > -256 and -37 < x[1] < -34)
KERBS = [KERB["north lawn"], KERB["south lawn"], KERB["island"][:cut(KERB["island"]) - 1], KERB["island"][cut(KERB["island"]):], KERB["median"] + KERB["median"][:1],
         KERB["south park"][:cut(KERB["south park"]) + 1], KERB["south park"][cut(KERB["south park"]) + 2:], KERB["north park"],
         [(-200.35, -54.8), (-200.35, -40.4)], [(-200.35, -37.0), (-200.35, -16.8)], [(-200.35, -99.0), (-200.35, -76.2)]]
for k, line in enumerate(x[::-1] for x in KERBS):
    for a, b in zip(line, line[1:]):
        if math.dist(a, b) < .02:
            continue
        long = math.dist(a, b) >= 4 and k < 8
        for p, u, _ in along(a, b, 4.0 if long else 1.0):
            put("kerb_long" if long else "kerb", *p, H(*u))
for t, s in ((-244.5, -17.2), (-244.2, -21.4)):
    put("palm_slim", t, s, rnd.randrange(360))
for t, s in ((-209.4, 50.6), (-214.6, 57.0)):
    put("palm_coco", t, s, rnd.randrange(360))
HEADS = {"este": .45, "oeste": .45, "oeste norte": .45, "norte oeste": .45, "norte sur 1": .45, "norte sur 2": .45, **{f"centro {x} {i}": .4 for x in ("este", "oeste") for i in range(5)}}
for p in d["paint"]:                                                                                         # yellow wheel stops, two to a bay (photo 15, video of the road, satellite)
    if p["kind"] == "stalls" and p["name"] in HEADS:
        (t0, s0), (t1, s1) = p["points"]
        long = math.dist((t0, s0), (t1, s1))
        u, n = ((t1 - t0) / long, (s1 - s0) / long), 2 * round(long / p["pitch"])
        for i in range(n):
            m, k = long * (i + .5) / n, HEADS[p["name"]]
            put("wheel_stop", t0 + u[0] * m - u[1] * k, s0 + u[1] * m + u[0] * k, H(-u[1], u[0]))

for s0 in (-25.9, -41.72):                                                                                    # two in each blue bay as well (photo of the car park, 2023)
    for i in (0, 2):
        for k in (.27, .73):
            put("wheel_stop", -255.85, s0 - 2.53 * (i + k), EAST)
# -------------------------------------------------------------------------------------------------------------- trees of the library
V = "opensceneryx/objects/vegetation/"
with open(os.path.join(os.path.dirname(PATH), "research", "trees.json"), encoding="utf-8") as f:
    for t, s, kind, h in json.load(f):
        lib(f"{V}ficus/{kind}.obj", t, s, h)
near = [  # one by one on the satellite image, crown for crown
    (-323.5, 26, "2/12m"), (-324.2, 13, "2/13m"), (-326, 38, "2/11m"), (-331, 47, "2/10m"), (-339, 59, "2/11m"), (-334, 74, "2/12m"), (-326, 69, "2/13m"), (-349, 73, "2/10m"),
    (-312, 25.5, "3/6m"), (-302.6, 28.6, "2/10m"), (-309.5, -5.2, "2/10m"), (-304.2, -12.6, "3/6m"), (-313.0, -20.4, "2/11m"), (-308.4, -21.8, "2/11m"), (-305.8, -46.6, "3/7m"),
    (-313.6, -55.2, "2/10m"), (-311, -66, "3/7m"), (-316.6, -73.4, "2/11m"), (-301.8, -71.6, "2/11m"), (-313.4, -81.4, "3/7m"), (-306.4, -80.2, "3/6m"),
    (-303.6, -95, "2/12m"), (-313, -98, "2/13m"), (-305, -106, "2/12m"), (-314, -108, "2/14m"), (-298, -112, "2/12m"), (-308, -118, "2/14m"), (-291, -119, "2/13m"), (-300, -126, "2/14m"), (-316, -120, "2/12m"), (-282, -119, "2/12m"),
    (-272, -120, "2/13m"), (-262, -119, "2/13m"), (-289.4, -62.4, "3/7m"), (-289.2, -70.8, "3/7m"), (-289.0, -92.6, "3/7m"), (-289.2, -26.8, "3/6m"),
    (-280.4, -101.6, "3/6m"), (-272.6, -102.2, "3/7m"), (-264.0, -101.4, "3/7m"), (-257.6, -100.0, "3/6m"),
    (-255.6, -16.0, "3/7m"), (-254.1, -29.6, "3/6m"), (-254.1, -61.4, "3/6m"), (-254.1, -72.8, "3/6m"), (-254.4, -96.4, "3/6m"),
    (-251.8, 28.6, "2/10m"), (-259, 28.8, "2/10m"), (-242.6, 4.8, "2/13m"), (-234.8, 4.6, "2/13m"), (-237.0, -7.6, "2/10m"),
    (-234.6, 24.4, "2/12m"), (-234.8, 32.0, "2/13m"), (-231.4, 45.0, "2/13m"), (-229.4, 54.6, "2/13m"), (-231, 65, "2/14m"), (-222.4, 62, "2/12m"), (-220.4, 71.4, "2/12m"), (-229, 75.4, "2/12m"), (-213.4, 28.4, "2/10m"), (-210.6, 36.8, "2/11m"),
    (-218.8, 45.6, "2/12m"), (-263.6, 77.4, "2/11m"), (-281, 118.6, "2/10m"), (-327.6, 104.4, "2/11m"), (-248, 122, "2/13m"),
    (-223, -93, "2/13m"), (-213.6, -93.6, "2/12m"), (-219.6, -101.6, "2/13m"), (-211.2, -101.6, "3/7m"), (-226.6, -100.6, "3/7m"), (-223.6, -105.0, "2/11m"), (-215.6, -103.4, "2/10m"),
    (-240.6, -121.4, "2/12m"), (-232.4, -121.6, "2/11m"), (-224.4, -127.4, "2/12m"), (-215.6, -130.4, "2/11m"), (-250.4, -121.6, "2/14m"), (-258, -129.6, "2/14m"), (-246.4, -131, "2/14m"), (-268, -132, "2/13m"),
]
for t, s, kind in near:
    lib(f"{V}ficus/{kind}.obj", t, s, rnd.randrange(360))
for t, s in ((-206.8, 44.4), (-207.0, 62.4), (-246.0, 35.0)):
    lib(f"{V}musa/1/{rnd.choice(('4.5m', '5m', '5.5m'))}.obj", t, s, rnd.randrange(360))

# ------------------------------------------------------------------------------------------- own ramp equipment (videos and photos of the apron)
own("Bomberos_124", -209.4, -4.4, EAST, True)                                                                # where the panorama of the apron shows it
for t, s in ((-198.3, 76.2), (-196.4, 76.0), (-198.2, 71.8), (-196.5, 71.9)):                                # stored equipment, spot by spot on the satellite image
    own("Carro_Inversa", t, s, NORTH + rnd.uniform(-2, 2))
for t, s in ((-197.4, 69.0), (-197.6, 67.0), (-197.3, 65.0), (-197.5, 63.0), (-184.4, 76.6), (-184.0, 74.4)):
    own("Carro_Inversa", t, s, WEST + rnd.uniform(-2, 2))
own("Escalera_Avianca", -192.8, 78.9, SOUTH + 1)
own("Escalera_Avianca", -190.4, 78.8, SOUTH - 1)
own("Banda_Avianca", -186.6, 67.5, WEST + 2)
own("Planta_Avianca", -185.0, 70.6, WEST - 2)
own("Tractor_Inversa", -190.0, 72.8, SOUTH + 4, True)
own("Barra_Remolque", -186.4, 62.4, WEST + 3)
own("Barra_Remolque", -186.2, 60.6, WEST)
own("Tractor_Inversa", -187.6, -39.2, H(-1, .12), True)                                                      # between stands 4 and 5
own("Carro_Inversa", -183.3, -39.6, H(-1, .06))
own("Carro_Inversa", -179.2, -39.8, WEST)
own("Banda_Avianca", -181.6, 4.6, H(.2, -1))
put("trolley_flat", -189.4, -33.6, H(.3, 1))
put("trolley_flat", -189.8, -29.9, H(.1, 1))
for t, s in ((-188.6, -62.0), (-188.6, -56.4), (-188.8, -21.6), (-188.6, -15.6), (-191.0, -41.8), (-203.6, -4.4)):
    put("cone", t, s, rnd.randrange(360))
T = "MisterX_Library/Airport/Vehicles/"
lib(T + "Trucks/Van_White.obj", -210.9, 12.7, EAST)                                                          # stands for the ambulance under the flat canopy
lib(T + "Trucks/Pickup_White.obj", -218.4, -120.0, EAST)
lib(T + "Fuel_Trucks/Small/Generic.obj", -203.7, -111.6, NORTH)

# ------------------------------------------------------------------------------------------------------------------- cars and taxis
C = "MisterX_Library/Vehicles/Cars/"
for t, s, h in ((-208.4, -110.4, NORTH + 8), (-211.8, -119.2, NORTH + 20), (-247.0, -46.8, NORTH), (-247.0, -56.4, NORTH), (-247.1, -63.4, NORTH + 1), (-296.7, -58.6, SOUTH), (-296.8, -64.4, SOUTH + 1), (-296.7, -70.2, SOUTH)):
    lib(C + "VW_Jetta_Yellow.obj", t, s, h)
CARS = ["Honda_CR_V_Silver", "Golf_Silver", "Toyota_Camry_Silver", "Dodge_Ram_White", "Toyota_Camry_Blue", "Honda_CR_V_Black", "VW_Jetta_Silver", "Toyota_Camry_Red", "BMW_3_Silver", "Honda_CR_V_Red", "Toyota_Camry_Black", "VW_Jetta_Blue"]
i = 0
for stall in [p for p in d["paint"] if p["kind"] == "stalls" and p["depth"] > 3.5]:
    (t0, s0), (t1, s1) = stall["points"][0], stall["points"][-1]
    long, depth, pitch = math.dist((t0, s0), (t1, s1)), stall["depth"], stall["pitch"]
    if pitch < 2.1:
        continue
    u = ((t1 - t0) / long, (s1 - s0) / long)
    n = (-u[1], u[0])                                                                                        # stalls open to the left of their line
    for j in range(round(long / pitch)):
        if rnd.random() < .27:
            m = pitch * (j + .5)
            c = (t0 + u[0] * m + n[0] * depth * .52, s0 + u[1] * m + n[1] * depth * .52)
            if any(geom.inside(c, b["outline"]) or geom.outline_distance(c, b["outline"]) < 2.6 for b in d["buildings"]):
                continue
            q = n if rnd.random() < .5 else (-n[0], -n[1])
            lib(f"{C}{CARS[i % len(CARS)]}.obj", *c, H(*q) + rnd.uniform(-2, 2))
            i += 1

# ------------------------------------------------------------------------------------------------------------------------- people
P3, MX = "3D_people_library/", "MisterX_Library/People/"
FLOOR = .16
people = [
    # the marshaller of this library looks backwards: heading WEST makes them face the runway (seen in the simulator, 2026-12-24)
    (P3 + "ground_crew_male_7_marshaling", -183.4, -59.4, WEST, 0), (P3 + "ground_crew_male_7_marshaling", -183.6, -18.6, WEST, 0),
    (MX + "Airport_Worker_1", -190.4, -43.8, EAST, 0), (MX + "Airport_Worker_2", -189.8, -36.4, H(.5, 1), 0), (MX + "Airport_Worker_3", -193.0, 68.0, EAST, 0), (MX + "Airport_Worker_4", -191.6, -61.4, EAST, 0),
    (P3 + "Fireman", -203.4, -7.6, EAST, 0), (P3 + "fireman2", -204.6, -1.0, H(.3, -1), 0),
    (P3 + "man_walking_2", -198.2, -72.6, NORTH, 0), (P3 + "man_walking_3", -198.4, -66.0, NORTH, 0), (P3 + "woman_black_skirt_walking", -197.4, -60.2, NORTH, 0), (P3 + "man_walking", -198.6, -48.6, NORTH, 0),
    (MX + "Man_Jacket_1", -201.4, -38.7, WEST, 0), (MX + "Woman_2", -204.6, -39.0, WEST, 0), (P3 + "commercial_pilot", -192.0, -38.4, WEST, 0),
    (MX + "Man_Shirt_1", -244.6, -50.6, WEST, .14), (MX + "Woman_1", -244.4, -52.0, WEST, .14), (MX + "Man_Shirt_2", -244.6, -65.8, H(-.3, 1), .14), (MX + "Woman_3", -244.6, -64.4, H(.2, -1), .14),
    (P3 + "man_walking_2", -250.0, -36.4, EAST, 0), (P3 + "woman_black_skirt_walking", -253.2, -37.4, WEST, 0), (MX + "Man_Suit_1", -244.0, -83.0, SOUTH, .14),
    (MX + "Man_Suit_1", -236.6, -58.0, WEST, FLOOR), (MX + "Woman_4", -235.4, -59.0, H(.2, 1), FLOOR), (MX + "Man_Shirt_1", -237.4, -68.0, EAST, FLOOR), (MX + "Woman_2", -236.6, -67.0, EAST, FLOOR),
    (MX + "Man_Jacket_1", -238.0, -52.0, NORTH, FLOOR), (MX + "Woman_3", -234.6, -72.2, NORTH, FLOOR),
]
for path, t, s, h, z in people:
    lib(path + ".obj", t, s, h, **({"agl": z} if z else {}))

# ------------------------------------------------------------------------------------------------------------------------- lights
WHITE, WARM = [1.0, .96, .88], [1.0, .84, .60]
d["lights"] = []
for i, (t, s) in enumerate(MASTS):
    d["lights"].append(dict(name=f"mastil {i + 1}", kind="flood", ts=[t + .2, s], z=24.8, aim_ts=[t + 46, s + (8, 4, -8, -26)[i]], color=WHITE, range_m=170, strength=.42, mast="mast_banded",
                            lamps=[[x, .30, 24.82] for x in (-.82, -.30, .30, .82)]))
for i, (t, s, turn) in enumerate(LAMPS):
    c, q = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    d["lights"].append(dict(name=f"farola {i + 1}", kind="street", ts=[t, s], z=9.8, aim_ts=[round(t + 5 * c, 2), round(s + 5 * q, 2)], color=WARM, range_m=48, mast="lamp_double", lamps=[[-1.15, 0, 9.93], [1.15, 0, 9.93]]))
for i, (t, s, u) in enumerate(POLES):
    d["lights"].append(dict(name=f"poste {i + 1}", kind="street", ts=[t, s], z=9.2, aim_ts=[round(t + 6 * u[0], 2), round(s + 6 * u[1], 2)], color=WARM, range_m=46, mast="pole_road", lamps=[[0, 1.62, 9.22]]))
d["xplane"].update(beacon=dict(ts=[-221.3, -55.8], z=20.3), tower_view=dict(ts=[-221.3, -55.8], z=16.6), windsocks=[[-82.0, -34.0]], taxi_edge_lights=True, raw_objects=raw)
d["objects"], d["library_objects"] = objects, library
with open(PATH, "w", encoding="utf-8", newline="\n") as f:
    json.dump(d, f, indent=1, ensure_ascii=False)
print(f"OK    {len(objects)} own objects ({k} fence sections), {len(library)} library objects, {len(raw)} vehicles, {i} poles")
