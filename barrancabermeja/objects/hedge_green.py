"""Two metres of the loose light green hedge between car park and arrival road, 1.15 m (photos 12, 15 and 16, photo of the car park of 2023)."""
import importlib.util
import os

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)



def build(ap):
    m = Mesh("hedge_green", PROTOTYPE + "hedge_green")
    plants.hedge(m, 2.06, 1.05, 1.08, ("leaf", "leaf", "leaf_fresh", "leaf_fresh", "leaf_lime"), ("leaf_lime",), 5, 900, .15, .10, .85)
    m.done(35)
