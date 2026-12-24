"""Blue notice on a white post in the hedge of the car park, 0.85 x 0.62 m; its text cannot be read on the photo (2023) and is left as bars. Faces +y."""
import importlib.util
import math
import os
import random

from aptkit.mesh import PROTOTYPE, Mesh

_s = importlib.util.spec_from_file_location("skej_plants", os.path.join(os.path.dirname(os.path.abspath(__file__)), "plants.py"))
plants = importlib.util.module_from_spec(_s)
_s.loader.exec_module(plants)


def build(ap):
    m = Mesh("sign_planet", PROTOTYPE + "sign_planet")
    m.box(-.035, .035, -.035, .035, -.3, 1.05, "white")
    m.box(-.425, .425, .03, .06, .55, 1.17, "royal")
    for z, w, mat in ((1.06, .30, "white"), (.97, .32, "white"), (.86, .24, "avianca_red"), (.76, .30, "avianca_red")):
        m.box(-w, w, .055, .064, z - .022, z + .022, mat)
    m.done(30)
