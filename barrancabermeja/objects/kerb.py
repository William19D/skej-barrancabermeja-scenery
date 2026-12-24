"""One metre of the concrete kerb between lawn and road (photos 16 and 24): the road is on the left of +y."""
from aptkit.mesh import PROTOTYPE, Mesh


def build(ap):
    m = Mesh("kerb", PROTOTYPE + "kerb")
    m.box(0, .16, -.02, 1.02, -.25, .19, "concrete_old", "concrete")
    m.done()
