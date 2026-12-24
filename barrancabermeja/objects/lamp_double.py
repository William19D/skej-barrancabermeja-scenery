"""Street light of the car park: grey tapered pole of 9.4 m with two arms in a V and two heads (photos 12, 15 and 16)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("lamp_double", PROTOTYPE + "lamp_double")
    m.box(-.30, .30, -.30, .30, -.6, .18, "concrete")
    m.tube((0, 0, .16), (0, 0, 9.4), .095, "metal_grey", 12, .05)
    for s in (-1, 1):
        m.pipe([(0, 0, 9.25), (s * .28, 0, 9.55), (s * .78, 0, 9.92)], .028, "metal_grey", 8)
        low, high = [(s * .70, -.13, 9.86), (s * 1.40, -.11, 10.02), (s * 1.40, .11, 10.02), (s * .70, .13, 9.86)], [(s * .72, -.09, 9.98), (s * 1.34, -.07, 10.11), (s * 1.34, .07, 10.11), (s * .72, .09, 9.98)]
        m.hexa(low if s > 0 else low[::-1], high if s > 0 else high[::-1], "light_grey")
        glow = [(s * .92, -.09, 9.895), (s * .92, .09, 9.895), (s * 1.34, .08, 9.992), (s * 1.34, -.08, 9.992)]
        m.face(glow if s > 0 else glow[::-1], "lamp_warm")
    m.done(35)
