"""Things that several scenes share. Stage units: x -960..960, y up, 560 is the top edge, captions live between y -370 and -480."""
import math

import cv2
import numpy as np

from kit.cut import H, W, cl, eo, mix, over, ss
from kit.mind import curve, mix_hex, rgb

from .house import *
from .stage import *


def cam(f, a=(0, 0, 1), b=None, u=0., span=4.):
    """A slow push of the flat camera from a to b: (x, y, zoom)."""
    b = b or a
    k = ss(u / span)
    f.view(mix(a[0], b[0], k), mix(a[1], b[1], k), mix(a[2], b[2], k))


def star(p, x, y, r, n, tone, inner=.55, turn=0., seed=1, wob=.25):
    r_ = np.random.default_rng(seed).random(n * 2)
    p.poly([(x + r * (1 if k % 2 == 0 else inner) * (1 - wob * r_[k]) * math.cos(turn + math.pi * k / n),
             y + r * (1 if k % 2 == 0 else inner) * (1 - wob * r_[k]) * math.sin(turn + math.pi * k / n)) for k in range(2 * n)], tone)


def blast(f, x, y, size, v, seed=1, smoke=True, lift=12):
    """An explosion of cut paper at stage point x, y. v seconds since it went off."""
    if v < 0 or v > 3.2:
        return
    g = eo(v / .28)
    if smoke:
        r = np.random.default_rng(seed)
        for n in range(3):
            e = r.random((7, 3))
            k = eo((v - .05 * n) / 1.5)
            with sheet(f, lift, dark=.35, a=1 - ss((v - 1.9) / 1.1)) as p:
                for b, d, q in e:
                    an = math.radians(mix(20, 160, b))
                    p.disc(x + size * (.35 + 1.15 * k) * math.cos(an) * (.5 + .7 * d), y + size * (.25 + 1.5 * k) * math.sin(an) * (.45 + .75 * d) - size * .1,
                           size * (.20 + .30 * q) * (.4 + .6 * k), mix_hex(('#6a4a72', '#a07a92', '#e0b6a6')[n], PLUM, .10 * d))
    fade = 1 - ss((v - .45) / .5)
    if fade > 0:
        for n, (q, tone) in enumerate(((1.25, VELVET), (1., '#f2602f'), (.72, AMBER), (.46, BUTTER), (.22, SNOW))):
            with sheet(f, lift, dark=.3, a=fade) as p:
                star(p, x, y + size * .18, size * q * g * (1 + .05 * math.sin(f.t * 40 + n)), 11 + 2 * (n % 2), tone, .5, .3 * n + .12 * math.sin(f.t * 23), seed + n)


def bridge(f, x, y, s, tone, lift=6, a=1.):
    """The Harbour Bridge as a far silhouette; s is half its length."""
    with sheet(f, lift, a=a) as p:
        arc = lambda h: [(x + s * v, y + s * .06 + h * s * (1 - v * v)) for v in np.linspace(-.62, .62, 30)]
        lo, hi = arc(.40), arc(.50)
        p.line(lo, tone, s * .020)
        p.line(hi, tone, s * .016)
        for k in range(0, 30, 2):
            p.line([lo[k], hi[k]], tone, s * .009)
            p.line([lo[k], (lo[k][0], y + s * .17)], tone, s * .006)
        p.box(x - s * 1.3, y + s * .145, x + s * 1.3, y + s * .175, tone)
        for e in (-1, 1):
            for d in (.64, .72):
                p.box(x + e * s * d - s * .034, y - s * .1, x + e * s * d + s * .034, y + s * .33, tone)
            for q in (.95, 1.15):
                p.box(x + e * s * q - s * .01, y - s * .1, x + e * s * q + s * .01, y + s * .15, tone)


def skyline(f, y, tone, seed=2, h=(60, 210), w=(40, 92), x0=-1000, x1=1000, lift=6, lit=None, a=1., base=-700, par=1.):
    r = np.random.default_rng(seed)
    with sheet(f, lift, a=a, par=par) as p:
        x = x0
        while x < x1:
            b, d, e, q = r.random(4)
            ww, hh = mix(*w, b), mix(*h, d ** 1.5)
            p.box(x, base, x + ww + 1, y + hh, mix_hex(tone, PLUM, .14 * e))
            if q > .7:
                p.box(x + ww * .3, y + hh, x + ww * .6, y + hh + 14, tone)
            if lit:
                for i in range(int(ww // 13)):
                    for j in range(int(hh // 18)):
                        if r.random() < .5:
                            p.box(x + 6 + i * 13, y + hh - 14 - j * 18, x + 12 + i * 13, y + hh - 5 - j * 18, lit, .85)
            x += ww


def clockface(f, x, y, r, h, m, tone=CREAM, ring=GOLD, lift=16, ink=PLUM):
    with sheet(f, lift) as p:
        p.disc(x, y, r * 1.12, ring)
        p.disc(x, y, r, tone)
        for k in range(12):
            a = math.pi * k / 6
            p.line([(x + .80 * r * math.sin(a), y + .80 * r * math.cos(a)), (x + .92 * r * math.sin(a), y + .92 * r * math.cos(a))], ink, r * (.05 if k % 3 == 0 else .025))
    with sheet(f, lift * .6, rim=.2) as p:
        for ang, ln, w in ((math.pi * (h + m / 60) / 6, .50, .09), (math.pi * m / 30, .76, .06)):
            p.line([(x - .12 * r * math.sin(ang), y - .12 * r * math.cos(ang)), (x + ln * r * math.sin(ang), y + ln * r * math.cos(ang))], ink, r * w)
        p.disc(x, y, r * .08, VELVET)


def column(p, x, y0, y1, w=54, tone=CONC, cap=True, crack=0.):
    p.box(x - w / 2, y0, x + w / 2, y1, p.shade(x - w / 2, 0, x + w / 2, 0, [(0, mix_hex(tone, SNOW, .30)), (.45, tone), (1, mix_hex(tone, PLUM, .45))]))
    if cap:
        p.poly([(x - w * .5, y1 - w * .5), (x + w * .5, y1 - w * .5), (x + w * .9, y1), (x - w * .9, y1)], mix_hex(tone, SNOW, .15))
    if crack > 0:
        r = np.random.default_rng(int(abs(x)) + 1)
        pts = [(x + w * .42 * (r.random() * 2 - 1), mix(y1 - w * .6, y0 + 10, v)) for v in np.linspace(0, crack, 9)]
        p.line(pts, PLUM, w * .09)
        p.line([pts[3], (pts[3][0] + w * .4, pts[3][1] - w * .5)], PLUM, w * .06)
        p.line([pts[6], (pts[6][0] - w * .4, pts[6][1] - w * .4)], PLUM, w * .06)


def chunk(p, x, y, s, turn, tone=CONC, seed=3):
    r = np.random.default_rng(seed).random(9)
    with p.at(x, y, turn, s):
        pts = [((.75 + .3 * r[k]) * math.cos(k * 2 * math.pi / 9), (.65 + .3 * r[k]) * math.sin(k * 2 * math.pi / 9)) for k in range(9)]
        p.poly(pts, tone)
        p.poly([pts[0], pts[1], pts[2], (.1, .05), pts[8]], mix_hex(tone, SNOW, .35))
        p.poly([pts[5], pts[6], pts[7], (.1, .05)], mix_hex(tone, PLUM, .35))
        for e in (.2, -.25):
            p.line([(.6, e), (1.25, e + .18)], '#a8553a', .07)


def floor(f, y, tone=WINE, lift=10, top=None, boards=True):
    """The stage floor."""
    with sheet(f, lift, dark=.3) as p:
        p.box(-4000, -2000, 4000, y, p.shade(0, y, 0, -520, [(0, top or mix_hex(tone, AMBER, .22)), (1, mix_hex(tone, PLUM, .45))]))
        if boards:
            for k in range(-9, 10):
                p.line([(k * 110, y), (k * 290, -560)], PLUM, 3, .25)


def easel_sheet(f, x, y, w, h, turn=0., tone=SNOW, lift=14, pins=True):
    with sheet(f, lift) as p:
        with p.at(x, y, turn):
            p.box(-w / 2, -h / 2, w / 2, h / 2, tone)
            if pins:
                for a in (-1, 1):
                    p.disc(a * (w / 2 - 18), h / 2 - 18, 8, VELVET)


SKETCH = [  # Utzon's loose profile of the sails, 0..1 wide
    [(.02, .10), (.06, .30), (.14, .47), (.24, .52), (.20, .36), (.27, .10)],
    [(.22, .30), (.30, .62), (.42, .88), (.58, .97), (.49, .70), (.50, .38), (.55, .10)],
    [(.50, .40), (.58, .62), (.70, .74), (.80, .76), (.73, .52), (.76, .10)],
    [(.74, .36), (.82, .48), (.93, .52), (.89, .34), (.94, .10)],
]


def sketch(p, x, y, w, h, k, tone=PLUM, lw=6, ground=True):
    """The competition sketch draws itself, k 0..1."""
    n = len(SKETCH)
    for i, s in enumerate(SKETCH):
        v = cl(k * (n + 1) - i)
        if v > 0:
            c = curve(s, 12, False)
            c = c[:max(2, int(len(c) * v))]
            pts = [(x + a * w, y + b * h) for a, b in c]
            p.line(pts, tone, lw)
            p.line([(a + lw * .8, b - lw * .5) for a, b in pts], tone, lw * .4, .5)
    if ground:
        v = cl(k * (n + 1) - n)
        if v > 0:
            p.line([(x - .06 * w, y + .09 * h), (x + w * mix(-.06, 1.06, v), y + .10 * h)], tone, lw * 1.2)
            for q in range(5):
                p.line([(x - .1 * w, y - (.02 + .05 * q) * h), (x + w * mix(-.1, 1.1, v), y - (.03 + .05 * q) * h)], tone, lw * .5, .5)


def flat_sails(p, x, y, s, tone=SNOW, shade='#cdbfd6', ribs=True, k=1., base=GRAN, podium_=True):
    """The side view of the house as a cut-out, s is its length."""
    if podium_:
        p.box(x - .04 * s, y - .09 * s, x + 1.04 * s, y, base)
        p.box(x + .02 * s, y - .055 * s, x + .98 * s, y - .035 * s, mix_hex(base, PLUM, .5))
    for i, q in enumerate(SKETCH):
        c = curve(q, 10, False)
        pts = [(x + a * s, y + (b - .10) * s * .44 * k) for a, b in c]
        p.poly(pts, mix_hex(tone, shade, .10 + .18 * (i % 2)))
        if ribs:
            foot = ((pts[0][0] + pts[-1][0]) / 2, y)
            tip = pts[int(len(pts) * .60)]
            for v in np.linspace(.12, .9, 7):
                e = pts[int(v * .6 * len(pts))]
                p.line([foot, e], shade, s * .0035, .8)


def cord(p, x, y, tone=BUTTER, w=3):
    p.line([(x, y), (x, 900)], tone, w, .8)


def grow(u, t0, d=.5):
    """Springy 0..1."""
    v = cl((u - t0) / d)
    return eo(v) * (1 + .22 * math.sin(math.pi * v) * (1 - v))


LAND = None


def landmask():
    """The continents cut from the texture of the kit, as a mask."""
    global LAND
    if LAND is None:
        from kit.draw import EARTH
        a = EARTH[max(EARTH)].astype(np.int16)
        sea = (a[:, :, 0] > a[:, :, 2] + 12) & (a[:, :, 0] > a[:, :, 1] - 4)
        m = (~sea).astype(np.uint8) * 255
        LAND = cv2.medianBlur(m, 7)
    return LAND


def worldmap(f, lon, lat, span, land='#e8c98b', sea=None, lift=10, mid=(W / 2, 430)):
    """Paper continents around a point; span degrees fill the width. Returns a function from (lon, lat) to picture points."""
    m = landmask()
    h, w = m.shape
    k = W / span * 360 / w                                          # picture points per texture point
    dbl = np.hstack([m, m])
    cx, cy = (lon + 180) / 360 * w, (90 - lat) / 180 * h
    if cx < w / 2:
        cx += w
    mat = np.float32([[k, 0, mid[0] - cx * k], [0, k, mid[1] - cy * k]])
    al = cv2.warpAffine(dbl, mat, (W, H), flags=cv2.INTER_LINEAR)
    al = cv2.GaussianBlur(al, (0, 0), max(1., k * .8))
    al = np.clip((al.astype(np.int16) - 118) * 14, 0, 255).astype(np.uint8)
    f._bake()
    c = rgb(land)
    b = np.dstack([cv2.convertScaleAbs(al, alpha=c[2]), cv2.convertScaleAbs(al, alpha=c[1]), cv2.convertScaleAbs(al, alpha=c[0]), al])
    lay(f, b, lift, dark=.45)

    def at(lo, la):
        x = (lo + 180) / 360 * w
        x += w * round((cx - x) / w)
        return x * k + mat[0, 2], (90 - la) / 180 * h * k + mat[1, 2]
    return at


def pin(f, x, y, text=None, tone=VELVET, k=1., size=44, dy=-78, board=CREAM):
    """A pin in picture points."""
    if k <= 0:
        return
    d = (1 - eo(k)) * 300
    with sheet(f, 12, screen=True) as p:
        p.line([(x, y), (x + 9, y - 52 - d)], GREY, 5)
        p.disc(x + 10, y - 60 - d, 19, tone)
        p.disc(x + 4, y - 66 - d, 6, SNOW, .7)
    if text:
        sign(f, text, x, y + dy - 44, size, cl((k - .5) * 2), board)


def crowd(f, y, n, h, seed=1, tones=(CORAL, TEAL, VIOLET, AMBER, '#3a3f63', VELVET), rows=3, lift=8, backs=True, hats=.4, bounce=0., x0=-1000, x1=1000, arms=False, sink=.55):
    """Rows of people from behind, nearest row last and largest."""
    r = np.random.default_rng(seed)
    for q in range(rows):
        hh = h * (1 + .32 * q)
        yy = y - h * .42 * q
        with sheet(f, lift, dark=.4) as p:
            for k in range(n):
                b, d, e, g = r.random(4)
                x = mix(x0, x1, (k + .5 * (q % 2) + .3 * b) / (n - .5))
                jump = bounce * hh * abs(math.sin(f.t * (5 + 2 * d) + 9 * e))
                yb = yy + jump - hh * sink * .2
                tone = tones[int(g * len(tones)) % len(tones)]
                if arms and d > .45:
                    a = .5 + .2 * math.sin(f.t * 7 + 9 * b)
                    for s_ in (-1, 1):
                        p.line([(x + s_ * hh * .14, yb + hh * .5), (x + s_ * hh * .24, yb + hh * .78), (x + s_ * hh * (.16 + .1 * a), yb + hh * 1.05)], tone, hh * .075)
                        p.disc(x + s_ * hh * (.16 + .1 * a), yb + hh * 1.07, hh * .045, SKIN)
                p.poly(curve([(x - hh * .22, yb - hh * .6), (x - hh * .21, yb + hh * .42), (x - hh * .09, yb + hh * .58), (x + hh * .09, yb + hh * .58), (x + hh * .21, yb + hh * .42), (x + hh * .22, yb - hh * .6)], 4, False), tone)
                hair = ('#33202a', '#6b4327', '#b98a4a', '#1f1620', '#8d8087')[int(e * 5) % 5]
                p.disc(x, yb + hh * .74, hh * .115, mix_hex(SKIN, EARTH, .5 * (b > .75)), squash=1.15)
                p.disc(x, yb + hh * .77, hh * .12, hair, squash=1.05)
                if b < hats:
                    p.disc(x, yb + hh * .80, hh * .20, mix_hex(tone, PLUM, .3), squash=.28)
                    p.box(x - hh * .11, yb + hh * .80, x + hh * .11, yb + hh * .95, mix_hex(tone, PLUM, .3), r=hh * .04)


def spotman(f, x=0, y=-330, r=420, tone=GOLD, k=1.):
    """Position of a pool of light on the floor for lamps(), from stage units."""
    return f.px(x, y)
