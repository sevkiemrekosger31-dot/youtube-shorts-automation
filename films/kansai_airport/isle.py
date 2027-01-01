"""The island in space, in feet: x along the runway, y out to sea (the shore is at negative y), z up. And the long terminal."""
import math

import numpy as np

from kit.cut import cl, eo, mix, ss
from kit.mind import curve, mix_hex

from .press import *

HX, HY = 7400., 2050.                                                             # half the island
TERM = -760.                                                                      # the terminal's line


def tall(s):
    """Height of the terminal along its mile, s = -1..1."""
    a = abs(s)
    return 118. if a < .17 else mix(86, 20, ((a - .17) / .83) ** 1.35)


def wide(s):
    a = abs(s)
    return 520. if a < .17 else mix(150, 70, (a - .17) / .83)


def terminal(st, z=0., k=1., roof=PALE, glass=DEEP, n=44, w=1.6, lit=0., half=2790., ribs=True, y0=TERM, lift=0.):
    """The mile-long building as strips. k: how much of it exists, from the middle out."""
    segs = [(-1 + 2 * j / n, -1 + 2 * (j + 1) / n) for j in range(n)]
    segs = [q for q in segs if max(abs(q[0]), abs(q[1])) <= k + 1 / n]
    far = sorted(segs, key=lambda q: -np.hypot(*(np.array([(q[0] + q[1]) / 2 * half, y0]) - st.cam.e[:2])))
    front = st.cam.e[1] > y0
    for a, b in far:
        m = (a + b) / 2
        h, wd = tall(m), wide(m)
        prof = lambda s: [(s * half, y0 - wd / 2, z + h * .42), (s * half, y0 - wd * .30, z + h * .92 + lift), (s * half, y0 - wd * .02, z + h + lift), (s * half, y0 + wd * .26, z + h * .72 + lift), (s * half, y0 + wd / 2, z + h * .05)]
        pa, pb = prof(a), prof(b)
        order = range(4) if front else range(3, -1, -1)
        for q in order:
            tone = glass if q == 3 else (mix_hex(roof, INK, .16), roof, mix_hex(roof, CREAM, .5))[q]
            if q == 3 and lit:
                tone = mix_hex(glass, GOLD, lit)
            st.poly([pa[q], pb[q], pb[q + 1], pa[q + 1]], tone, edge=INK if ribs else tone, w=w)


def jet3(st, x, y, z=14., turn=0., s=1., body=CREAM, tail=PRUS, w=1.2):
    """A parked plane seen from anywhere above."""
    c, d = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    q = lambda pts, dz=0.: [(x + s * (a * c - b * d), y + s * (a * d + b * c), z + dz * s) for a, b in pts]
    for g in (1, -1):
        st.poly(q([(8, 6 * g), (-32, 96 * g), (-46, 98 * g), (-22, 6 * g)]), mix_hex(body, GREY, .3), w=w)
        st.poly(q([(-78, 4 * g), (-98, 34 * g), (-106, 34 * g), (-94, 3 * g)]), mix_hex(body, GREY, .3), w=w)
    st.poly(q([(100, 0), (86, 9), (-60, 9), (-104, 2), (-104, -2), (-60, -9), (86, -9)], 6), body, w=w)
    a, b, e, g = q([(-66, 0), (-104, 0)], 8) + q([(-108, 0), (-92, 0)], 40)
    st.poly([a, b, e, g], tail, w=w)


def ground(st, z=12., wall=True, k=1., top=MOSS, edge=STONE, shift=(0, 0), hx=HX, hy=HY, low=-20., w=2.):
    """The body of the island: a flat slab with a stone wall."""
    X, Y = shift
    st.box(X - hx, Y - hy, X + hx, Y + hy, low, z, edge if wall else top, mix_hex(edge, INK, .12), mix_hex(edge, INK, .3), w=w)
    if wall:
        m = 130
        st.poly([(X - hx + m, Y - hy + m, z), (X + hx - m, Y - hy + m, z), (X + hx - m, Y + hy - m, z), (X - hx + m, Y + hy - m, z)], top, w=w * .8)


def runway(st, y=1250., z=12., hx=5750., shift=0., w=1.4, tone='#4a5560', lamps=0.):
    st.poly([(shift - hx - 500, y - 210, z), (shift + hx + 500, y - 210, z), (shift + hx + 500, y + 210, z), (shift - hx - 500, y + 210, z)], LEAF, w=w * .6)
    st.poly([(shift - hx, y - 105, z), (shift + hx, y - 105, z), (shift + hx, y + 105, z), (shift - hx, y + 105, z)], tone, w=w)
    for x in np.arange(-hx + 400, hx - 300, 560):
        st.poly([(shift + x, y - 9, z), (shift + x + 300, y - 9, z), (shift + x + 300, y + 9, z), (shift + x, y + 9, z)], CREAM, edge=None)
    for e in (-1, 1):
        for q in range(-4, 5):
            st.poly([(shift + e * (hx - 60), y + q * 21 - 5, z), (shift + e * (hx - 300), y + q * 21 - 5, z), (shift + e * (hx - 300), y + q * 21 + 5, z), (shift + e * (hx - 60), y + q * 21 + 5, z)], CREAM, edge=None)
    if lamps:
        for x in np.arange(-hx, hx + 1, 500):
            for e in (-1, 1):
                st.dot((shift + x, y + e * 125, z), 22, GOLD, lamps)


def apron(st, z=12., w=1.2, planes=True, t=0., tone='#c9bfa4'):
    st.poly([(-3500, TERM - 60, z), (3500, TERM - 60, z), (3500, 420, z), (-3500, 420, z)], tone, w=w)
    st.poly([(-6100, 640, z), (6100, 640, z), (6100, 760, z), (-6100, 760, z)], '#8b8d8c', w=w * .7)
    for x in (-5600, -3000, 0, 3000, 5600):
        st.poly([(x - 60, 420, z), (x + 60, 420, z), (x + 60, 1145, z), (x - 60, 1145, z)], '#8b8d8c', w=w * .7)
    if planes:
        for j, x in enumerate(np.arange(-2550, 2600, 300)):
            if abs(x) > 460 or j % 2:
                jet3(st, x, TERM + (430 if abs(x) < 480 else 215) + 20 * (j % 3), z + 10, -90 + 4 * (j % 3 - 1), .92, tail=(PRUS, RED, PINE, OCHRE)[j % 4], w=w * .8)
        x = ((t * 260) % 12600) - 6300
        jet3(st, x, 700, z + 10, 0, .92, tail=RED, w=w * .8)


def cargo(st, z=12., w=1.2):
    for j, (x, y, a, b, h) in enumerate([(-5900, -1500, 700, 260, 60), (-4900, -1500, 700, 260, 55), (4700, -1500, 900, 280, 70), (5900, -1450, 520, 240, 50), (-900, -1500, 420, 200, 90), (900, -1500, 420, 200, 120), (0, -1480, 300, 190, 150), (3500, -1520, 500, 200, 45)]):
        st.box(x - a / 2, y - b / 2, x + a / 2, y + b / 2, z, z + h, (CREAM, ROSE, SAND, PALE)[j % 4], STONE, GREY, w=w)
    st.box(1700, -1540, 1760, -1480, z, z + 290, RED, CREAM, STONE, w=w)               # control tower
    st.box(1670, -1570, 1790, -1450, z + 250, z + 285, RED, DEEP, DEEP, w=w)


def road_bridge(st, y1=-14400., k=1., z=70., w=1.6):
    """From the island to the shore."""
    y0 = -HY
    n = 40
    for j in range(n):
        a, b = mix(y0, y1, j / n), mix(y0, y1, (j + 1) / n)
        if j / n > k:
            break
        if j % 2 == 0:
            st.line([(0, a, -5), (0, a, z - 20)], INK, 3)
        for x0, x1 in ((-50, -50), (50, 50)):
            st.poly([(x0, a, z - 24), (x0, b, z - 24), (x0, b, z), (x0, a, z)], GREY, w=w * .6)
        st.poly([(-50, a, z), (50, a, z), (50, b, z), (-50, b, z)], CREAM, w=w * .6)


def shore(st, y=-14400., w=2., hills=True, seed=3):
    r = np.random.default_rng(seed)
    xs = np.linspace(-52000, 52000, 40)
    edge = [(x, y + 500 * math.sin(x * .0006) + 300 * math.sin(x * .0017 + 1), 0) for x in xs]
    st.poly(edge + [(52000, y - 30000, 0), (-52000, y - 30000, 0)], LEAF, w=w)
    if hills:
        for j in range(3):
            base = y - 12000 - 7000 * j
            top = [(x, base, 1500 + 900 * j + (900 + 300 * j) * math.sin(x * .00023 * (1 + .2 * j) + j) + 320 * math.sin(x * .0011 + j * 2)) for x in np.linspace(-60000, 60000, 90)]
            st.poly([(-60000, base, 0)] + top + [(60000, base, 0)], (PINE, '#4d7a7c', '#7fa3a5')[j], w=w)
    for a, b, c in r.random((90, 3)):
        x, yy = -20000 + 40000 * a, y - 900 - 5000 * b
        s = 130 + 160 * c
        st.box(x - s, yy - s, x + s, yy + s, 0, 90 + 260 * c * c, (CREAM, ROSE, SAND, PALE)[int(c * 4) % 4], STONE, GREY, w=w * .5)


def dashes(st, pts, colour=RED, w=6., dash=(26, 18), t=0.):
    c = st.p.c
    for run in st.cam.line(pts):
        st.p.path(run, False)
        c.set_dash(list(dash), -t * 40)
        c.set_line_width(w)
        c.set_source_rgba(*col(colour))
        c.stroke()
        c.set_dash([])
