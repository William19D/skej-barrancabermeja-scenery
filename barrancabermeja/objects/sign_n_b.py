"""Taxiway sign, facing north before B."""
import importlib.util
import os

_s = importlib.util.spec_from_file_location("skej_signs", os.path.join(os.path.dirname(os.path.abspath(__file__)), "signs.py"))
signs = importlib.util.module_from_spec(_s)
_s.loader.exec_module(signs)


def build(ap):
    signs.panel("sign_n_b", [('arrow', 'r'), ('dir', 'B'), ('bar', 0), ('arrow', 'u'), ('dir', 'A')])
