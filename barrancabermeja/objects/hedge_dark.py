"""Two metres of the low dark hedge along the apron walkway, 0.75 m (photo 9)."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)


def build(ap):
    m = Mesh("hedge_dark", PROTOTYPE + "hedge_dark")
    plants.hedge(m, 2.06, .85, .75, ("leaf_core", "leaf_dark", "leaf_dark", "leaf"), ("leaf",), 6, 430, .1)
    m.done(35)
