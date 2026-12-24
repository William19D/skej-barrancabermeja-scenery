"""Billboard of the entrance on steel posts, readable from +y (Street View of July 2025); 11.8 m long on the satellite image. The photograph on its right part is left as a plain brown field."""
from aptkit.mesh import PROTOTYPE, Mesh


def frame(m, w, z0, z1, posts):
    for i in range(posts):
        x = -w + .7 + (2 * w - 1.4) * i / (posts - 1)
        m.box(x - .06, x + .06, -.16, -.04, -.6, z1 - .15, "metal_dark")
        m.tube((x, -.10, 3.4), (x, -1.7, -.2), .04, "metal_dark", 6)
    for z in (z0 + .3, (z0 + z1) / 2, z1 - .3):
        m.box(-w, w, -.05, .02, z - .04, z + .04, "metal_dark")
    m.box(-w, w, 0, .06, z0, z1, "metal_white")


def build(ap):
    m = Mesh("billboard", PROTOTYPE + "billboard")
    w, z0, z1 = 5.9, 2.2, 6.0
    frame(m, w, z0, z1, 6)
    # seen from +y the left side is +x
    m.box(.8, w - .02, .05, .075, z0 + .02, z1 - .02, "white")
    m.box(-w + .02, .8, .05, .075, z0 + .02, z1 - .02, "board_brown")
    m.text("Aeropuerto Yariguíes", .48, (3.35, .078, 4.72), (0, 1), "ink_dark")
    m.text("Barrancabermeja", .33, (3.35, .078, 4.22), (0, 1), "ink_dark")
    m.done(35)
