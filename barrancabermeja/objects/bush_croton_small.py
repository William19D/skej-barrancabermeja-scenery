"""Dark red croton of the garden in front of the letters and of the grey block, young plant of 0.45 m on the lawn (photo of January 2024)."""
import importlib.util
import math
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)


def build(ap):
    m = Mesh("bush_croton_small", PROTOTYPE + "bush_croton_small")
    plants.bush(m, .27, .46, ("croton_core", "croton", "croton_dark", "croton", "leaf_olive"), ("flower_red",), 43, 130, .05, .13)
    m.done(35)
