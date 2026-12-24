"""Concrete pole of the main road, 10 m, with one street lamp towards +y (Street View of July 2025)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("pole_road", PROTOTYPE + "pole_road")
    m.tube((0, 0, -.6), (0, 0, 10.0), .15, "concrete_old", 12, .085)
    m.box(-.45, .45, -.05, .05, 9.35, 9.45, "metal_grey")
    for x in (-.40, .40):
        m.tube((x, 0, 9.43), (x, 0, 9.62), .045, "light_grey", 8)
    m.pipe([(0, .02, 8.3), (0, .55, 8.95), (0, 1.35, 9.25)], .030, "metal_grey", 7)
    m.hexa([(-.13, 1.25, 9.16), (.13, 1.25, 9.16), (.13, 1.95, 9.32), (-.13, 1.95, 9.32)], [(-.08, 1.27, 9.30), (.08, 1.27, 9.30), (.08, 1.92, 9.43), (-.08, 1.92, 9.43)], "light_grey")
    m.face([(-.10, 1.40, 9.188), (-.10, 1.88, 9.298), (.10, 1.88, 9.298), (.10, 1.40, 9.188)], "lamp_warm")
    m.done(35)
