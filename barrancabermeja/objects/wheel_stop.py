"""Yellow wheel stop of the car parks, 0.56 m, two to a bay (photo 15, video of the road)."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("wheel_stop", PROTOTYPE + "wheel_stop")
    m.hexa([(-.28, -.09, -.05), (.28, -.09, -.05), (.28, .09, -.05), (-.28, .09, -.05)], [(-.26, -.06, .12), (.26, -.06, .12), (.26, .06, .12), (-.26, .06, .12)], "kerb_yellow")
    m.done()
