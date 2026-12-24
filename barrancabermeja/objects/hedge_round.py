"""Clipped green block with yellow flowers in the middle of the garden, 2.8 x 1.5 x 1.15 m (photo of January 2024)."""
import importlib.util
import math
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)


def build(ap):
    m = Mesh("hedge_round", PROTOTYPE + "hedge_round")
    plants.hedge(m, 2.80, 1.50, 1.15, ("leaf_core", "leaf", "leaf_dark", "leaf", "leaf_fresh"), ("leaf_yellow",), 47, 900, .035)
    m.done(35)
