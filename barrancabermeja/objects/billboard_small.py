"""Second billboard, south of the entrance: 8.6 m long on the satellite image. No photo shows its front, so it stays white."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_billboard", os.path.join(os.path.dirname(os.path.abspath(__file__)), "billboard.py"))
billboard = importlib.util.module_from_spec(_s)
_s.loader.exec_module(billboard)


def build(ap):
    m = Mesh("billboard_small", PROTOTYPE + "billboard_small")
    billboard.frame(m, 4.3, 2.2, 5.4, 4)
    m.done(35)
