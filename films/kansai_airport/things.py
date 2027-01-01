"""Everything that lives in the print: planes, ships, machines, people, blocks, the terminal, the sea floor. Units are feet unless noted."""
import functools
import math

import numpy as np

from kit.cut import cl, eo, mix, ss
from kit.mind import curve, figure, mix_hex

from .press import *

CLOTHES = [('#1f4c78', '#18233a'), ('#c8391f', '#2a2f45'), ('#dc9c38', '#3a3040'), ('#2f5b50', '#20283c'), ('#f6ebd0', '#1f4c78'), ('#8a5a3c', '#18233a'), ('#93bcc4', '#2a2f45')]


def man(p, x, y, h, n=0, face=1, helmet=None, line=True, arms=((-82, -76), (-98, -104)), top=None, legs=None, bag=None, **k):
    """A person with a key line around, standing at (x, y)."""
    if h <= 0:
        return
    t, l = CLOTHES[n % len(CLOTHES)]
    top, legs = top or t, legs or l
    if line:
        d = .011 * h
        for dx, dy in ((d, 0), (-d, 0), (0, d), (0, -d)):
            figure(p, x + dx, y + dy, h, INK, INK, INK, INK, face, arms=arms, **k)
    figure(p, x, y, h, top, legs, SKIN, '#1c1a26', face, arms=arms, **k)
    up = -.20 if k.get('sit') else 0
    if helmet:
        with p.at(x, y, k.get('lean', 0) * face, h, sx=h * face):
            p.poly(curve([(-.092, .935 + up), (-.075, 1.0 + up), (0, 1.03 + up), (.075, 1.0 + up), (.088, .945 + up)], 5, False) + [(.125, .935 + up)], helmet, edge=INK, ew=.012)
    if bag:
        with p.at(x, y, 0, h, sx=h * face):
            p.box(-.24, .02, -.06, .30, bag, edge=INK, ew=.012, r=.02)
            p.line([(-.08, .30), (-.05, .42)], INK, .014)


def crowd(p, x0, x1, y, n, h, t, seed=1, walk=0., bags=False, line=False):
    """Many people side by side, waiting or walking."""
    r = np.random.default_rng(seed)
    for j, (a, b, c) in enumerate(r.random((n, 3))):
        face = 1 if b > .5 else -1
        x = x0 + (a * (x1 - x0) + face * walk * t * h * (.5 + .4 * c)) % (x1 - x0)
        man(p, x, y - h * .10 * c, h * (.92 + .14 * c), j, face, line=line, step=.8 * math.sin(t * 6 + j) if walk else .1 * math.sin(t + j),
            arms=((-60 + 20 * math.sin(t * 2 + j), -20), (-95, -100)) if j % 3 == 0 else ((-82, -76), (-98, -104)), long_hair=j % 4 == 1, dress=j % 7 == 3,
            bag=(RED, OCHRE, BLUE)[j % 3] if bags and j % 2 else None)


# --- planes ---------------------------------------------------------------------------------------
def jet(p, x, y, s=1., face=1, pitch=0., gear=1., tail=PRUS, body=CREAM, old=False, t=0., lights=False):
    """Side view, 200 long, wheels on y when gear is 1. s: units per foot of the plane."""
    with p.at(x, y + 27 * s * math.cos(math.radians(pitch)), pitch * face, s, sx=s * face):
        w = .9 if s < 1.2 else 1.1 / s
        w = max(w, p.unit * 2.6 / s)
        q = .82 if old else 1.
        p.poly([(-90, 6), (-113, 15), (-104, 16), (-70, 7)], mix_hex(body, INK, .22), edge=INK, ew=w)
        p.poly(curve([(-93, 8), (-106, 39), (-91, 39), (-62, 9)], 2), tail, edge=INK, ew=w)
        p.poly([(-101.5, 27), (-104.5, 35), (-89.5, 35), (-84, 27)], RED)
        if gear > .02:
            for gx, r in ((74, 3.2), (-8, 4.4), (-20, 4.4)):
                p.line([(gx, -6), (gx, -6 - 17 * gear)], INK, 2.2)
                p.disc(gx, -6 - (17.4 if r > 4 else 18.4) * gear, r, INK, edge=CREAM, ew=.8)
        out = curve([(-99, 6), (-70, 9.5 * q), (-20, 10 * q), (60, 10 * q), (80, 8.6 * q), (92, 3.6), (99, -2), (92, -6.5 * q), (76, -9.6 * q), (50, -10 * q), (-30, -10 * q), (-66, -5)], 7)
        p.poly(out, body, edge=INK, ew=w)
        with p.clip(out):
            p.box(-110, -12, 110, -4.6 * q, mix_hex(body, BLUE, .35))
            p.box(-110, -3.0, 110, -1.0, RED)
            for k in range(30):
                p.box(-68 + k * 4.8, 1.6, -65.6 + k * 4.8, 4.6, OCHRE if lights else DEEP)
            for gx in (-74, -22, 34, 77):
                p.box(gx, -2.4, gx + 3.6, 6, body, edge=INK, ew=w * .6)
        p.poly([(84, 7.0 * q), (92.5, 3.2), (86, 2.6), (81, 3.6)], DEEP, edge=INK, ew=w * .6)
        p.line(out, INK, w)
        for ex, ey in (((26, -13), (-8, -17)) if old else ((14, -15),)):
            r = 3.2 if old else 5.6
            p.poly(curve([(ex - 15, ey + 1), (ex - 13, ey + r * .8), (ex + 6, ey + r), (ex + 9, ey), (ex + 6, ey - r), (ex - 13, ey - r * .8)], 5), GREY, edge=INK, ew=w)
            p.line([(ex + 6, ey + r), (ex + 6, ey - r)], INK, w)
        p.poly([(24, -5), (-34, -19), (-52, -20), (-14, -4)], mix_hex(body, GREY, .35), edge=INK, ew=w)
        p.poly([(-38, -19.4), (-49, -19.8), (-57, -12), (-51, -12)], tail, edge=INK, ew=w * .8)


def jet_front(p, x, y, s=1., roll=0., gear=1., tail=PRUS, body=CREAM, t=0., lamps=1.):
    """Coming at us. 200 wide."""
    with p.at(x, y, roll, s):
        w = max(.9, p.unit * 3 / s)
        p.poly([(-2.2, 8), (-1.2, 44), (1.2, 44), (2.2, 8)], tail, edge=INK, ew=w)
        for d in (-1, 1):
            p.poly([(d * 4, 11), (d * 38, 15.5), (d * 38, 14), (d * 4, 8)], mix_hex(body, GREY, .4), edge=INK, ew=w)
            p.poly([(d * 6, -9), (d * 100, 7), (d * 101, 9), (d * 60, 1.5), (d * 6, -2)], mix_hex(body, GREY, .25), edge=INK, ew=w)
            p.disc(d * 33, -10, 8.4, GREY, edge=INK, ew=w)
            p.disc(d * 33, -10, 6.2, INK)
            for k in range(9):
                a = t * 30 + k * .698
                p.line([(d * 33, -10), (d * 33 + 5.8 * math.cos(a), -10 + 5.8 * math.sin(a))], PALE, w * .5, .6)
            p.disc(d * 33, -10, 1.5, CREAM)
            if gear > .02:
                p.line([(d * 13, -8), (d * 13, -8 - 17 * gear)], INK, 2.6)
                p.box(d * 13 - 4.6, -30 * gear, d * 13 + 4.6, -30 * gear + 9, INK, r=2)
        if gear > .02:
            p.line([(0, -8), (0, -8 - 16 * gear)], INK, 2)
            p.box(-2.4, -29 * gear, 2.4, -29 * gear + 7, INK, r=1.6)
        p.disc(0, 0, 11, body, edge=INK, ew=w)
        p.poly(curve([(-7.5, 3.4), (-6, 6.4), (0, 7.4), (6, 6.4), (7.5, 3.4), (0, 2.2)], 5), DEEP, edge=INK, ew=w * .6)
        p.line([(0, 2.4), (0, 7.2)], body, w * .8)
        p.line([(-10.6, -2.4), (0, -4.0), (10.6, -2.4)], RED, 1.6)
    if lamps:
        for d in (-1, 1):
            p.lamp(x + d * 16 * s, y - 6 * s, 34 * s, '#fff2c8', .85 * lamps)
            p.disc(x + d * 16 * s, y - 6 * s, 2.6 * s, '#fffbe8')


def jet_top(p, x, y, s=1., turn=0., tail=PRUS, body=CREAM, shadow=True):
    """From above, nose along the turned x axis, 200 long."""
    shape = [([(8, 6), (-32, 96), (-46, 98), (-22, 6)], 1), ([(8, -6), (-32, -96), (-46, -98), (-22, -6)], 1), ([(-78, 4), (-98, 34), (-106, 34), (-94, 3)], 1), ([(-78, -4), (-98, -34), (-106, -34), (-94, -3)], 1)]
    if shadow:
        with p.at(x + 14 * s, y - 16 * s, turn, s):
            for q, _ in shape:
                p.poly(q, INK, .28)
            p.poly(curve([(100, 0), (86, 9), (-60, 9), (-104, 2), (-104, -2), (-60, -9), (86, -9)], 4), INK, .28)
    with p.at(x, y, turn, s):
        w = max(.9, p.unit * 2.4 / s)
        for d in (-1, 1):
            p.box(-2, d * 33 - 5, 20, d * 33 + 5, GREY, edge=INK, ew=w, r=3)
        for q, _ in shape:
            p.poly(q, mix_hex(body, GREY, .18), edge=INK, ew=w)
        p.poly(curve([(100, 0), (86, 9), (-60, 9), (-104, 2), (-104, -2), (-60, -9), (86, -9)], 4), body, edge=INK, ew=w)
        p.line([(80, 0), (-90, 0)], RED, 3)
        p.poly([(-70, 1.4), (-108, 2.2), (-108, -2.2), (-70, -1.4)], tail, edge=INK, ew=w * .7)
        p.poly([(90, 4), (94, 2), (94, -2), (90, -4)], DEEP)


# --- blocks, ships, machines ------------------------------------------------------------------------
def tetra(p, x, y, r, turn=0., tone=STONE, w=None):
    """A concrete block with four legs."""
    with p.at(x, y, turn, r):
        w = w or max(.05, p.unit * 2.4 / r)
        dark, mid = mix_hex(tone, INK, .32), mix_hex(tone, INK, .12)
        for a, c in ((90, mid), (212, tone), (328, dark)):
            u, v = math.cos(math.radians(a)), math.sin(math.radians(a))
            n = (-v, u)
            p.poly([(.12 * u + .36 * n[0], .12 * v + .36 * n[1]), (.94 * u + .23 * n[0], .94 * v + .23 * n[1]), (1.02 * u, 1.02 * v), (.94 * u - .23 * n[0], .94 * v - .23 * n[1]),
                    (.12 * u - .36 * n[0], .12 * v - .36 * n[1])], c, edge=INK, ew=w)
        p.disc(0, 0, .40, tone)
        p.disc(-.04, .02, .29, mix_hex(tone, CREAM, .45), edge=INK, ew=w)


def pile(p, x0, x1, height, r, seed=1, tone=STONE, base=0.):
    """A heap of blocks. height(x) gives its top."""
    g = np.random.default_rng(seed)
    y = base
    n = 0
    while True:
        xs = [x for x in np.arange(x0 + (n % 2) * r * .7, x1, r * 1.42) if height(x) > y + r * .3]
        if not xs or n > 40:
            return
        for x in xs:
            tetra(p, x + r * .2 * (g.random() - .5), y + r * .55 + r * .2 * g.random(), r, 360 * g.random(), mix_hex(tone, (CREAM, GREY, INK)[int(g.random() * 3)], .16 * g.random()))
        y += r * 1.02
        n += 1


def barge(p, x, y, s=1., tone=BROWN, load=SAND, full=1., tug=True, face=1, t=0., seed=1, hull=None):
    """A barge of 230 with a pusher behind it. y is the waterline."""
    with p.at(x, y, 0, s, sx=s * face):
        w = max(.8, p.unit * 2.6 / s)
        if full > 0:
            r = np.random.default_rng(seed)
            xs = np.linspace(-98, 98, 22)
            top = [14 + 26 * full * (1 - (abs(v) / 104) ** 2.6) * (.8 + .3 * r.random()) for v in xs]
            p.poly([(-104, 12), *zip(xs, top), (104, 12)], load, edge=INK, ew=w)
            for a, b in r.random((26, 2)):
                p.disc(-90 + 180 * a, 14 + 18 * b * full * (1 - abs(a - .5)), .9 + 1.4 * b, mix_hex(load, INK, .3))
        hullp = [(-114, 14), (112, 14), (124, 20), (116, -8), (-110, -8)]
        p.poly(hullp, hull or RED, edge=INK, ew=w)
        p.poly([(-113, 8), (119, 8), (121, 14), (-114, 14)], tone, edge=INK, ew=w)
        for v in range(-96, 110, 24):
            p.line([(v, 14), (v, 8)], INK, w * .8)
        if tug:
            p.poly([(-176, 10), (-116, 12), (-116, -7), (-168, -7)], DEEP, edge=INK, ew=w)
            p.box(-160, 10, -124, 24, CREAM, edge=INK, ew=w)
            p.box(-152, 24, -128, 36, CREAM, edge=INK, ew=w)
            for v in (-149, -141, -133):
                p.box(v, 27, v + 5, 33, BLUE)
            p.box(-146, 36, -138, 50, RED, edge=INK, ew=w)
            for k in range(4):
                u = (t * .5 + k / 4) % 1
                p.disc(-142 - 26 * u, 54 + 22 * u, 3 + 7 * u, INK, .34 * (1 - u))


def drain_ship(p, x, y, s=1., t=0., n=6, tall=150, down=None, face=1):
    """A ship that carries a row of towers and pushes pipes into the sea floor."""
    with p.at(x, y, 0, s, sx=s * face):
        w = max(.8, p.unit * 2.4 / s)
        p.poly([(-150, 16), (146, 16), (158, 22), (146, -8), (-146, -8)], PRUS, edge=INK, ew=w)
        p.box(-150, 11, 150, 16, RED, edge=INK, ew=w)
        p.box(-142, 16, -92, 34, CREAM, edge=INK, ew=w)
        p.box(-134, 34, -104, 48, CREAM, edge=INK, ew=w)
        for v in range(4):
            p.box(-131 + v * 7, 37, -126 + v * 7, 44, BLUE)
        for k in range(n):
            a = -72 + k * (190 / max(1, n - 1))
            for d in (-5, 5):
                p.line([(a + d, 16), (a + d * .8, tall)], INK, w * 1.8)
                p.line([(a + d, 16), (a + d * .8, tall)], RED if k % 2 == 0 else OCHRE, w * .9)
            for v in np.arange(16, tall - 6, 15):
                p.line([(a - 5, v), (a + 5, v + 15)], INK, w * .7)
                p.line([(a - 5, v), (a + 5, v)], INK, w * .7)
            p.box(a - 6, tall - 2, a + 6, tall + 5, CREAM, edge=INK, ew=w)
            g = mix(tall - 22, 30, down(k) if down else .5 + .5 * math.sin(t * .8 + k * 1.3))
            p.box(a - 5, g, a + 5, g + 15, INK, r=1.5)
            p.line([(a, g), (a, -8)], GREY, 3.4)
        p.line([(-72, tall + 1), (118, tall + 1)], INK, w * 1.2)


def tanker(p, x, y, s=1., pitch=0., face=1):
    """A small product tanker, empty and high in the water. 290 long, y is the waterline."""
    with p.at(x, y, pitch * face, s, sx=s * face):
        w = max(.8, p.unit * 3 / s)
        p.poly(curve([(-140, 26), (-146, 12), (-138, -6), (-120, -14), (120, -14), (132, -8), (134, 2), (146, 30)], 4, False), RED, edge=INK, ew=w)
        p.poly([(-144, 8), (136, 8), (147, 34), (96, 27), (-140, 27)], DEEP, edge=INK, ew=w)
        p.line([(-140, 27), (96, 27), (147, 34)], CREAM, w)
        p.line([(-90, 32), (92, 32)], OCHRE, 2.4)
        for v in range(-84, 92, 18):
            p.line([(v, 27), (v, 33)], INK, w)
            p.box(v + 4, 27, v + 10, 30, GREY, edge=INK, ew=w * .6)
        p.line([(4, 27), (4, 56)], INK, 2)
        p.line([(4, 54), (34, 40)], INK, 1.4)
        p.box(-136, 27, -96, 42, CREAM, edge=INK, ew=w)
        p.box(-132, 42, -98, 54, CREAM, edge=INK, ew=w)
        p.box(-134, 54, -96, 66, CREAM, edge=INK, ew=w)
        for v in range(5):
            p.box(-131 + v * 7, 57, -126 + v * 7, 63, BLUE, edge=INK, ew=w * .5)
            p.disc(-129 + v * 7, 34, 1.8, INK)
        p.box(-128, 66, -114, 84, RED, edge=INK, ew=w)
        p.line([(-105, 66), (-105, 88)], INK, 1.6)
        p.line([(-111, 80), (-99, 80)], INK, 1.2)


def truck(p, x, y, s=1., face=1, t=0., load=SAND, tone=RED, tip=0., go=1.):
    """A dump truck, 28 long, wheels on y."""
    with p.at(x, y, 0, s, sx=s * face):
        w = max(.22, p.unit * 2.2 / s)
        p.box(-14, 3, 13, 5, INK)
        with p.at(-13, 5, tip * 46):
            if load and tip < .8:
                p.poly(curve([(1, 8), (6, 11.4 - 3 * tip), (12, 10.6 - 3 * tip), (17, 8)], 5, False), load, edge=INK, ew=w)
            p.poly([(-1, 8.6), (18.6, 8.6), (18, 0), (0, 0)], tone, edge=INK, ew=w)
            for v in (4, 9, 14):
                p.line([(v, .6), (v, 8)], INK, w * .8)
        p.poly([(6.4, 4), (6.4, 12), (11, 12), (14, 8), (14, 4)], CREAM, edge=INK, ew=w)
        p.poly([(8, 8), (8, 11), (10.8, 11), (12.7, 8)], BLUE, edge=INK, ew=w * .7)
        for v in (-9.6, -4.6, 10):
            p.disc(v, 2.3, 2.4, INK)
            p.disc(v, 2.3, 1.1, STONE)
            a = -t * 6 * go
            p.line([(v - math.cos(a), 2.3 - math.sin(a)), (v + math.cos(a), 2.3 + math.sin(a))], INK, .3)


def dozer(p, x, y, s=1., face=1, t=0.):
    with p.at(x, y, 0, s, sx=s * face):
        w = max(.22, p.unit * 2.2 / s)
        p.box(-9, 0, 7, 4.4, INK, r=2.2)
        for v in range(5):
            p.disc(-7 + v * 3.2, 2.2, 1.2, STONE)
        p.box(-8, 4.2, 8, 8, OCHRE, edge=INK, ew=w)
        p.box(-6, 8, 1, 14, OCHRE, edge=INK, ew=w)
        p.box(-4.8, 9.4, -.2, 13, PALE, edge=INK, ew=w * .7)
        p.box(5, 8, 6.2, 12, INK)
        p.line([(2, 3), (11, 2)], INK, 1)
        p.poly(curve([(11, 7), (12.2, 3.5), (11.4, 0), (13.4, -.2), (13.8, 3.5), (12.6, 7.2)], 4), GREY, edge=INK, ew=w)


def digger(p, x, y, s=1., face=1, k=0.):
    """An excavator; k 0..1 swings the arm from the ground to high up."""
    with p.at(x, y, 0, s, sx=s * face):
        w = max(.22, p.unit * 2.2 / s)
        p.box(-9, 0, 8, 4, INK, r=2)
        p.box(-9, 4.6, 4, 11, OCHRE, edge=INK, ew=w)
        p.box(-1, 5.4, 5, 14, OCHRE, edge=INK, ew=w)
        p.box(.2, 8, 4.4, 13, PALE, edge=INK, ew=w * .7)
        e = (16, mix(18, 27, k))
        h = (mix(24, 22, k), mix(3, 24, k))
        for a, b in (((4, 8), e), (e, h)):
            p.line([a, b], INK, 2.6)
            p.line([a, b], OCHRE, 1.7)
        with p.at(*h, mix(-20, 40, k)):
            p.poly([(-2.6, 1), (2.6, 1.4), (3, -3), (0, -4.4), (-3, -2.4)], GREY, edge=INK, ew=w)


def crane(p, x, y, tall, reach, load=None, s=1., face=1, tone=RED, drop=.5, t=0.):
    """A lattice crane; load(p, x, y) draws what hangs from the hook."""
    with p.at(x, y, 0, s, sx=s * face):
        w = max(tall * .006, p.unit * 2.4 / s)
        p.box(-tall * .09, 0, tall * .09, tall * .06, INK, r=tall * .02)
        p.box(-tall * .10, tall * .06, tall * .06, tall * .17, OCHRE, edge=INK, ew=w)
        a, b = (0, tall * .12), (reach, tall)
        lattice(p, a, b, tall * .045, 12, tone, w)
        p.line([(-tall * .08, tall * .30), b], INK, w)
        p.line([(-tall * .08, tall * .30), (-tall * .06, tall * .12)], INK, w * 1.6)
        hy = mix(tall * .94, tall * .1, drop)
        hx = reach + tall * .012 * math.sin(t * 1.4)
        p.line([b, (hx, hy)], INK, w)
        p.disc(hx, hy, tall * .016, OCHRE, edge=INK, ew=w)
        if load:
            load(p, hx, hy - tall * .016)


def lattice(p, a, b, wide, n, colour=RED, w=1.):
    """A truss beam from a to b."""
    a, b = np.array(a, float), np.array(b, float)
    d = b - a
    q = np.array([-d[1], d[0]]) / np.hypot(*d) * wide / 2
    for tone, k in ((INK, 2.6), (colour, 1.4)):
        p.line([tuple(a + q), tuple(b + q * .5)], tone, w * k)
        p.line([tuple(a - q), tuple(b - q * .5)], tone, w * k)
        for j in range(n):
            u, v = a + d * j / n, a + d * (j + 1) / n
            s0, s1 = 1 - .5 * j / n, 1 - .5 * (j + 1) / n
            p.line([tuple(u + q * s0), tuple(v - q * s1), tuple(v + q * s1)], tone, w * k * .7)


def bridge(p, x0, x1, y, t=0., hit=None, k=0., span=490, train=True):
    """The double-deck bridge from the side: road on top, rails below. hit: x where the ship struck, k: how far it is pushed."""
    d = 62                                                                      # depth of the truss, a little generous
    push = lambda x: k * 26 * math.exp(-((x - hit) / 150) ** 2) if hit is not None else 0.
    w = max(1.4, p.unit * 3)
    for x in np.arange(math.floor(x0 / span) * span, x1 + span, span):
        p.poly([(x - 17, y), (x + 17, y), (x + 21, y - 260), (x - 21, y - 260)], STONE, edge=INK, ew=w)
        p.box(x - 30, y - 10, x + 30, y + 2, STONE, edge=INK, ew=w)
    xs = np.arange(math.floor(x0 / 61.25) * 61.25, x1 + 62, 61.25)
    for a, b in zip(xs, xs[1:]):
        pa, pb = push(a), push(b)
        m = int(round(a / 61.25))
        for c, lw in ((INK, w * 3.4), (PALE, w * 2.0)):
            p.line([(a, y + pa), (b, y + d + pb)] if m % 2 else [(a, y + d + pa), (b, y + pb)], c, lw)
            p.line([(a, y + pa), (a, y + d + pa)], c, lw * .7)
    for v, tone, h in ((0, PALE, 9), (d, STONE, 12)):
        top = [(x, y + v + push(x) + h / 2) for x in np.linspace(x0, x1, 120)]
        low = [(x, b - h) for x, b in top]
        p.poly(top + low[::-1], tone, edge=INK, ew=w)
    rail = [(x, y + d + push(x) + 13) for x in np.linspace(x0, x1, 120)]
    p.line(rail, INK, w * .8)


def house(p, x, y, w_, h_, n=0, lit=0.):
    """An Osaka street house with a tile roof."""
    w = max(.3, p.unit * 2.4)
    p.box(x - w_ / 2, y, x + w_ / 2, y + h_, (WOOD, '#d9b98a', BROWN, STONE)[n % 4], edge=INK, ew=w)
    for v in (-.30, .08):
        p.box(x + v * w_, y + h_ * .42, x + (v + .26) * w_, y + h_ * .80, mix_hex(CREAM, GOLD, lit), edge=INK, ew=w)
        p.line([(x + (v + .13) * w_, y + h_ * .42), (x + (v + .13) * w_, y + h_ * .80)], INK, w * .7)
        p.line([(x + v * w_, y + h_ * .61), (x + (v + .26) * w_, y + h_ * .61)], INK, w * .7)
    p.box(x - w_ * .16, y, x + w_ * .16, y + h_ * .34, BARK, edge=INK, ew=w)
    r = [(x - w_ * .64, y + h_ * .92), (x - w_ * .40, y + h_ * 1.10), (x - w_ * .26, y + h_ * 1.42), (x + w_ * .26, y + h_ * 1.42), (x + w_ * .40, y + h_ * 1.10), (x + w_ * .64, y + h_ * .92)]
    tone = (PRUS, '#4a5a6c', DEEP, '#5b6a70')[n % 4]
    p.poly(r, tone, edge=INK, ew=w)
    with p.clip(r):
        for v in np.linspace(-.62, .62, 15):
            p.line([(x + v * w_, y + h_ * .9), (x + v * w_ * .44, y + h_ * 1.44)], mix_hex(tone, CREAM, .3), w)
    p.line([(x - w_ * .28, y + h_ * 1.43), (x + w_ * .28, y + h_ * 1.43)], INK, w * 2.6)


# --- the terminal in section -------------------------------------------------------------------------
ROOF = curve([(-300, 56), (-240, 68), (-176, 92), (-96, 110), (0, 106), (84, 86), (132, 70), (182, 66), (232, 48), (264, 28), (276, 6)], 9, False)


def roof_y(x):
    return float(np.interp(x, [q[0] for q in ROOF], [q[1] for q in ROOF]))


def hall(p, t=0., open_=0., people=True, glass=1., floors=True, truss=1., line=1.):
    """The main building cut across: canopy on the left, planes on the right. Ground is y 0. open_ lifts the roof."""
    w = max(.7, p.unit * 2.6)
    if floors:
        for a, b, y in ((-200, 262, 0), (-190, 232, 20), (-176, 190, 38), (-176, 96, 56)):
            p.box(a, y - 2.6, b, y, STONE, edge=INK, ew=w)
        p.box(-200, 0, 262, 17.4, '#e6cf9e', .9)
        p.box(-190, 20, 232, 35.4, '#efdcb0', .9)
        p.box(-176, 38, 190, 53.4, '#f3e4bf', .9)
        for x in np.arange(-180, 240, 47.2):
            top = 56 if x < 96 else 38 if x < 190 else 20
            p.box(x - 1.3, 0, x + 1.3, top - 2.6, CREAM, edge=INK, ew=w * .8)
        for a, b, y in ((-200, 262, 0), (-190, 232, 20), (-176, 190, 38), (-176, 96, 56)):
            p.box(a, y - 2.6, b, y, STONE, edge=INK, ew=w)
    up = open_
    r = [(x, y + up) for x, y in ROOF]
    low = [(x, y - 11 * math.sin(math.pi * cl((x + 176) / 330)) ** .6 * (1 if -176 < x < 154 else 0) - 3) for x, y in r]
    p.poly(r + low[::-1], PALE, edge=INK, ew=w)
    if truss:
        k = [q for q in range(0, len(r) - 3, 3) if -176 < r[q][0] < 150]
        for q in k:
            p.line([r[q], low[min(q + 1, len(low) - 1)], r[min(q + 3, len(r) - 1)]], INK, w * .9)
    p.line(r, INK, w * 2)
    for x, d in ((-170, 26), (110, -30)):                                          # splayed legs
        y0 = 56 if x < 0 else 38
        for e in (-1, 1):
            p.line([(x, y0), (x + d * .5 + e * 14, roof_y(x + d * .5 + e * 14) - 6 + up)], INK, w * 3)
            p.line([(x, y0), (x + d * .5 + e * 14, roof_y(x + d * .5 + e * 14) - 6 + up)], CREAM, w * 1.4)
    if people:
        for q in range(24):
            x = -165 + (q * 37 + (4 * t if q % 2 else -4 * t)) % 250
            man(p, x, 56, 6.2, q, 1 if q % 2 else -1, line=False, step=.6 * math.sin(t * 5 + q))
        for q in range(16):
            x = -170 + (q * 53 + 3 * t) % 340
            man(p, x, (0, 20, 38)[q % 3], 6.2, q + 2, 1, line=False, step=.6 * math.sin(t * 5 + q))


# --- the ground ---------------------------------------------------------------------------------------
def band(p, x0, x1, top, bottom, colour, kind='clay', seed=1, line=True, n=60, size=1.):
    """One layer of the sea floor. top and bottom are heights or functions of x."""
    ft = top if callable(top) else lambda x: top
    fb = bottom if callable(bottom) else lambda x: bottom
    xs = np.linspace(x0, x1, 60)
    a, b = [(x, ft(x)) for x in xs], [(x, fb(x)) for x in xs]
    q = p.unit
    p.poly(a + b[::-1], colour)
    r = np.random.default_rng(seed)
    dark, light = mix_hex(colour, INK, .30), mix_hex(colour, CREAM, .45)
    for u, v, e in r.random((n, 3)):
        x = mix(x0, x1, u)
        y = mix(fb(x), ft(x), .06 + .88 * v)
        if kind == 'clay':
            s = (14 + 34 * e) * q * size
            p.line([(x - s, y), (x - s * .3, y + s * .06), (x + s * .4, y - s * .04), (x + s, y)], dark if e < .6 else light, q * 2.4, .8)
        elif kind == 'sand':
            p.disc(x, y, (2.0 + 2.4 * e) * q * size, dark if e < .6 else light, .85)
        else:                                                                    # rock fill
            s = (9 + 16 * e) * q * size
            an = 6.3 * v
            p.poly([(x + s * math.cos(an + w), y + s * .8 * math.sin(an + w)) for w in (0, 1.1, 2.3, 3.4, 4.9)], dark if e < .4 else light, .85, edge=INK, ew=q * 1.6)
    if line:
        p.line(a, INK, q * 3.6)


DEEP_LAYERS = [(-128, -150, 'sand'), (-150, -205, 'clay'), (-205, -232, 'sand'), (-232, -318, 'clay'), (-318, -342, 'sand'), (-342, -440, 'clay'), (-440, -476, 'sand'), (-476, -590, 'clay'), (-590, -626, 'sand'),
               (-626, -770, 'clay'), (-770, -808, 'sand'), (-808, -960, 'clay'), (-960, -1000, 'sand'), (-1000, -1180, 'clay'), (-1180, -1220, 'sand'), (-1220, -1360, 'clay')]


def deep(p, x0, x1, give=None, low=-1400, size=1., n=40):
    """The old layers. give(x, y) moves a height down."""
    g = give or (lambda x, y: 0.)
    for j, (a, b, kind) in enumerate(DEEP_LAYERS):
        if b < low:
            break
        wob = lambda y, s: (lambda x: y + 5 * math.sin(x * .006 + s) + 2.4 * math.sin(x * .021 + s * 2) + g(x, y))
        k = j / len(DEEP_LAYERS)
        tone = mix_hex(SAND if kind == 'sand' else CLAY, '#5f5148' if kind == 'sand' else DEEP, .12 + .5 * k)
        band(p, x0, x1, wob(a, j), wob(b, j + 1), tone, kind, 30 + j, n=n, size=size)


def fish(p, x, y, s, face=1, tone=OCHRE, t=0.):
    with p.at(x, y, 6 * math.sin(t * 3), s, sx=s * face):
        w = max(.05, p.unit * 2 / s)
        q = .25 * math.sin(t * 9)
        p.poly([(-.7, 0), (-1.35, .42 + q), (-1.2, q * .5), (-1.35, -.42 + q)], tone, edge=INK, ew=w)
        p.poly(curve([(1, 0), (.4, .42), (-.4, .32), (-.8, 0), (-.4, -.32), (.4, -.42)], 5), tone, edge=INK, ew=w)
        p.disc(.62, .10, .09, INK)
        p.line([(.30, .34), (.20, 0), (.30, -.34)], INK, w)


def bubbles(p, x, y, n, rise, spread, size, t, seed=1, rate=.4):
    r = np.random.default_rng(seed)
    for a, b, e in r.random((n, 3)):
        u = (a + t * rate * (.7 + .6 * e)) % 1
        p.disc(x + (b - .5) * spread + size * 1.5 * math.sin(t * 3 + a * 20), y + rise * u, size * (.4 + .8 * e) * (.6 + .6 * u), ICE, .35 * (1 - u) + .2, edge=FOAM, ew=p.unit * 2)
