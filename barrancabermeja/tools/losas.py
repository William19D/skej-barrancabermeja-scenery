"""Slabs of the apron, read on the satellite captures: one straight grid and the tone of every slab.
Writes research/losas.json (used by ground.slabs in airport.json). Run it only when a newer capture arrives:

  <python with numpy> barrancabermeja/tools/losas.py airport-scenery/scripts FOLDER_WITH_PPM     (captures of research/satellite converted to .ppm)

Slabs of 5.0 x 3.56 m in straight rows and columns, turned 0.2 degrees from the runway. Joints measured where the capture shows them best: s = -147.3, -107.0, -66.0, -46.1 and -1.25,
29 slabs between the first and the last. An earlier build had them staggered like bricks: the test in the simulator showed that this was wrong."""
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, sys.argv[1])
from aptkit import config  # noqa: E402

ap = config.load(os.path.join(HERE, "airport.json"))
K, T0, T1, S0, S1, PITCH = 6, -200.3, -92.9, -157.0, 83.4, 3.555
col = lambda k, s: -142.62 + PITCH * k - .0035 * (s + 20)


def capture(name):
    """The capture seen in the frame of the airport, K pixels per metre."""
    with open(os.path.join(sys.argv[2], name + ".ppm"), "rb") as f:
        b = f.read()
    w, h = (int(x) for x in b.split(maxsplit=3)[1:3])
    im = np.frombuffer(b[-w * h * 3:], np.uint8).reshape(h, w, 3).astype(float)
    q = next(x for x in json.load(open(os.path.join(HERE, "research", "satellite.json"))) if x["name"] == name)["points"]
    m = np.linalg.lstsq(np.c_[np.array([ap.frame.from_lonlat(*p["lonlat"]) for p in q]), np.ones(len(q))], np.array([p["px"] for p in q], float), rcond=None)[0]
    t, s = np.meshgrid(np.arange(T0, T1, 1 / K), np.arange(S0, S1, 1 / K))
    xy = np.stack([t, s, np.ones_like(t)], -1) @ m - .5
    x, y = xy[..., 0], xy[..., 1]
    ok = (x > 1) & (y > 1) & (x < w - 3) & (y < h - 3)
    i, j = np.clip(x.astype(int), 0, w - 2), np.clip(y.astype(int), 0, h - 2)
    u, v = (x - i)[..., None], (y - j)[..., None]
    out = im[j, i] * (1 - u) * (1 - v) + im[j, i + 1] * u * (1 - v) + im[j + 1, i] * (1 - u) * v + im[j + 1, i + 1] * u * v
    out[~ok] = np.nan
    return out


im = capture("z20_b")
for n in ("z20_a", "z20_h", "z20_d", "s3"):
    o = capture(n)
    hole = np.isnan(im[..., 0])
    im[hole] = o[hole]
H, W = im.shape[:2]
light = im.mean(-1)
paint = (light > 207) | (im.max(-1) - im.min(-1) > 52) | (light < 75)            # lines, letters and shadows do not count
row = lambda i: float(np.interp(i, [-2, 0, 8, 16, 20, 29, 49], [-157.4, -147.3, -107.0, -66.0, -46.1, -1.25, 98.75]))      # joint number i across the columns
edge = lambda s: float(np.interp(s, [-157, -60, 10, 83], [-92.7, -92.8, -93.2, -93.4])) - .08     # east border of the apron in plan.py: nothing goes over the grass
KS, IS = range(-17, 15), range(-2, 47)
tone = np.full((len(IS), len(KS)), np.nan)
for i in IS:
    for k in KS:
        s0, s1 = max(row(i), S0), min(row(i + 1), S1 - .1)
        if s1 - s0 < .8:
            continue
        t = col(k, (s0 + s1) / 2)
        a, b = round((t + .4 - T0) * K), round((t + PITCH - .4 - T0) * K)
        c, e = round((s0 + .4 - S0) * K), round((s1 - .4 - S0) * K)
        a, b = max(0, a), min(W, b)
        if b - a < 4 or e - c < 3:
            continue
        q, p = im[c:e, a:b].reshape(-1, 3), paint[c:e, a:b].ravel()
        if (~p).sum() < .35 * len(p):
            continue
        m = np.median(q[~p], 0)
        if m[0] - m[1] > 24 or m[1] - m[2] > 40 or t + PITCH / 2 < -181.5 and s0 > 46:            # red or yellow paint, stored equipment
            continue
        tone[i - IS[0], k - KS[0]] = m.mean()
known = np.argwhere(~np.isnan(tone))
for i, k in np.argwhere(np.isnan(tone)):                                         # a slab hidden by paint takes the tone of those around it
    n = known[np.argsort(((known - (i, k)) ** 2 * (2.0, 1.0)).sum(1))[:4]]
    tone[i, k] = tone[n[:, 0], n[:, 1]].mean()
w = np.exp(-np.arange(-4, 5) ** 2 / 4.5)
pad = np.pad(tone, 4, "edge")
soft = np.apply_along_axis(lambda x: np.convolve(x, w / w.sum(), "valid"), 0, pad)
soft = np.apply_along_axis(lambda x: np.convolve(x, w / w.sum(), "valid"), 1, soft)
# The capture is sharpened: on the ground photos (N1 to N3) one slab hardly differs from the next. Wide stains keep half of their strength, single slabs a fifth.
light = np.clip((.5 * (soft - np.median(tone)) + .2 * (tone - soft)) / 170, -.14, .08)
cells = []
for i in IS:
    for k in KS:
        q = []
        for x, y in ((0, 0), (1, 0), (1, 1), (0, 1)):
            s = min(max(row(i + y), S0), S1 - .1)
            t = min(max(col(k + x, s), T0 + .02), edge(s))
            q.append([round(t, 3), round(s, 3), round(k + (t - col(k, s)) / PITCH, 4), round(i + (s - row(i)) / (row(i + 1) - row(i)), 4)])
        if q[1][0] - q[0][0] > .05 and q[3][1] - q[0][1] > .05:
            cells.append([round(float(light[i - IS[0], k - KS[0]]), 3), q])
with open(os.path.join(HERE, "research", "losas.json"), "w") as f:
    json.dump({"color": [156, 146, 131], "size": [PITCH, 5.0], "cells": cells}, f, separators=(",", ":"))
print(len(cells), "slabs; tone from", light.min().round(3), "to", light.max().round(3), "; spread", light.std().round(3))
