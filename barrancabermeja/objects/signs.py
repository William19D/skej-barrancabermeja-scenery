"""Shared builder of the taxiway signs of SKEJ, read in the video of the taxi in (V2, seconds 260 to 283) and placed on the satellite image."""
from aptkit.mesh import PROTOTYPE, Mesh

H, Z0, CELL, Y = .80, .28, .62, .09
KEY = {"r": 0, "u": 90, "l": 180}


def panel(name, cells):
    """cells: list of (kind, value). kind: 'loc' yellow letter on black, 'dir' black letter on yellow, 'arrow' r/u/l, 'rwy' white on red, 'vacated' the holding pattern, 'bar'.
    Written as the reader sees it, left to right; the reader stands at +y."""
    import math
    m = Mesh(name, PROTOTYPE + name)
    wide = {"rwy": 1.75, "vacated": 1.36, "bar": .05}
    total = sum(wide.get(k, CELL) for k, _ in cells)
    x0 = total / 2
    m.box(-x0 - .05, x0 + .05, -Y, Y, Z0 - .05, Z0 + H + .05, "black", "black")
    for x in (-x0 * .62, x0 * .62):
        m.tube((x, 0, -.05), (x, 0, Z0), .035, "metal_grey", 8)
        m.box(x - .14, x + .14, -.14, .14, -.15, .03, "concrete")
    f, n = Y + .006, (0, 1)
    quad = lambda u0, u1, z0, z1, mat, y=f: m.box(-u1, -u0, y - .012, y, z0, z1, mat, mat)
    u, zc = -x0, Z0 + H / 2
    for kind, v in cells:
        w = wide.get(kind, CELL)
        c = u + w / 2
        if kind == "bar":
            quad(u, u + w, Z0, Z0 + H, "black")
        else:
            quad(u, u + w, Z0, Z0 + H, {"loc": "black", "rwy": "sign_red"}.get(kind, "sign_yellow"))
        if kind == "loc":
            for a in ((u + .05, u + w - .05, Z0 + .05, Z0 + .08), (u + .05, u + w - .05, Z0 + H - .08, Z0 + H - .05), (u + .05, u + .08, Z0 + .05, Z0 + H - .05), (u + w - .08, u + w - .05, Z0 + .05, Z0 + H - .05)):
                quad(*a, "sign_yellow", f + .006)
        if kind in ("loc", "dir", "rwy"):
            size = {"rwy": .62}.get(kind, .68)
            m.text(v, size, (-c, f - .004, zc - .01), n, {"loc": "sign_yellow", "dir": "black", "rwy": "white"}[kind], .012, bold=.03)
        if kind == "arrow":
            a = math.radians(KEY[v])
            ca, sa = math.cos(a), math.sin(a)
            shape = [(-.22, -.045), (.02, -.045), (.02, -.17), (.24, 0), (.02, .17), (.02, .045), (-.22, .045)]
            pts = [(c + x * ca - y * sa, zc + x * sa + y * ca) for x, y in shape]
            at = lambda q: (-q[0], f + .004, q[1])
            m.face([at(pts[i]) for i in (0, 1, 5, 6)], "black")
            m.face([at(pts[i]) for i in (2, 3, 4)], "black")
        if kind == "vacated":
            for z in (.50, .40):
                quad(u + .06, u + w - .06, Z0 + z, Z0 + z + .055, "black", f + .006)
            for z in (.28, .17):
                for i in range(6):
                    s = u + .06 + i * (w - .12) / 5.6
                    quad(s, min(s + .125, u + w - .06), Z0 + z, Z0 + z + .06, "black", f + .006)
        u += w
    m.done()
