"""Taxiway sign, holding point, faces the apron; only its back was seen."""
import importlib.util
import os

_s = importlib.util.spec_from_file_location("skej_signs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "signs.py"))
signs = importlib.util.module_from_spec(_s)
_s.loader.exec_module(signs)


def build(ap):
    signs.panel("sign_hold_a", [('loc', 'A'), ('rwy', '22-04')])
