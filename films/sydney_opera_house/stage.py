"""The look of this film: a theatre made of cut paper.

Every layer is drawn on its own sheet (sheet), gets fibres, a light cut edge, and throws a soft shadow on everything behind it.
Then the lamps go on (lamps): a base colour for the whole stage and round or cone-shaped spots. There are no ink outlines anywhere.
"""
from contextlib import contextmanager
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, W, Canvas, Pen, cl, col, eo, mix, over, ss
from kit.mind import curve, figure, mix_hex, rgb

# paper colours
PLUM, WINE, VELVET, ROSE, CORAL = '#1d0a24', '#4a1237', '#9c1f3f', '#e0526b', '#ff7f66'
AMBER, GOLD, BUTTER, CREAM, SNOW = '#f59a31', '#ffc845', '#ffe3a1', '#fff1da', '#fffaf0'
TEAL, LAGOON, MINT, SKYB, NAVY = '#0e5f6e', '#1b94a0', '#8fd6c4', '#5fb4e0', '#14264f'
VIOLET, LILAC, INDIGO, GREY, SLATE = '#5b3a8c', '#b79be0', '#2a2464', '#a89fae', '#5d5668'
CONC, CONC2, GRAN, EARTH, MOSS = '#b9afa6', '#8f857f', '#cf9f86', '#7a4a35', '#4f7d4d'
SKIN = '#e8b795'


# --- sheets ---------------------------------------------------------------------------------------
@functools.lru_cache(None)
def fibre():
    """Paper fibres as a factor around 1 (232 is 1)."""
    r = np.random.default_rng(21)
    big = lambda h, w: cv2.resize(r.normal(size=(h, w)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    g = 1 + .012 * big(H, W) + .014 * big(H // 2, W // 2) + .010 * big(H // 5, W // 9) + .012 * big(H // 30, W // 40) + .020 * big(7, 11)
    hair = np.zeros((H, W), np.float32)
    for x, y, a, n, v in r.random((1500, 5)):
        x, y, a, n = x * W, y * H, a * 6.3, 8 + 22 * n
        cv2.line(hair, (int(x), int(y)), (int(x + n * math.cos(a)), int(y + n * math.sin(a))), .05 if v > .5 else -.05, 1, cv2.LINE_AA)
    return cv2.merge([np.clip((g + hair) * 232, 0, 255).astype(np.uint8)] * 3)


_spare = []


@contextmanager
def sheet(f, lift=12, soft=None, dark=.5, par=1., rim=.42, grain=True, a=1., screen=False, shift=(0, 0)):
    """with sheet(f) as p: draw in world units on a new sheet of paper. lift is its height above the sheet behind, in pixels.

    par moves the sheet with only that share of the camera's travel (farther away is smaller). screen=True gives picture points, y down.
    """
    f._bake()
    b = _spare.pop() if _spare else np.empty((H, W, 4), np.uint8)
    b[:] = 0
    s = C.ImageSurface.create_for_data(memoryview(b.reshape(-1)), C.FORMAT_ARGB32, W, H, W * 4)
    c = C.Context(s)
    if not screen:
        c.translate(W / 2 + shift[0], f.mid + shift[1])
        c.scale(f.z, -f.z)
        c.translate(-f.cx * par, -f.cy * par)
    yield Pen(c, 1. if screen else 1 / f.z)
    s.flush()
    lay(f, b, lift, soft, dark, rim, grain, a)
    _spare.append(b)


def lay(f, b, lift=12, soft=None, dark=.5, rim=.42, grain=True, a=1.):
    """Put a finished sheet on the picture, with its shadow, cut edge and fibres."""
    al = b[:, :, 3]
    tiny = al[::6, ::6]
    ys, xs = np.flatnonzero(tiny.any(1)), np.flatnonzero(tiny.any(0))
    if not len(ys) or a <= 0:
        return
    soft = soft if soft is not None else 4 + lift * .8
    lx, ly = getattr(f, 'sun', (.55, .8))
    dx, dy = int(round(lift * lx)), int(round(lift * ly))
    m = int(soft * 2.4 + lift + 8)
    y0, y1, x0, x1 = max(0, ys[0] * 6 - 6), min(H, ys[-1] * 6 + 12), max(0, xs[0] * 6 - 6), min(W, xs[-1] * 6 + 12)
    Y0, Y1, X0, X1 = max(0, y0 - m), min(H, y1 + m), max(0, x0 - m), min(W, x1 + m)
    img = f.img
    if lift and dark:
        q = 4
        part = al[Y0:Y1, X0:X1]
        w, h = max(2, (X1 - X0) // q), max(2, (Y1 - Y0) // q)
        sh = cv2.resize(part, (w, h), interpolation=cv2.INTER_AREA)
        sh = cv2.warpAffine(sh, np.float32([[1, 0, dx / q], [0, 1, dy / q]]), (w, h), borderMode=cv2.BORDER_REPLICATE)
        sh = cv2.GaussianBlur(sh, (0, 0), max(.6, soft / q))
        sh = cv2.resize(cv2.convertScaleAbs(sh, alpha=-dark * a, beta=255), (X1 - X0, Y1 - Y0), interpolation=cv2.INTER_LINEAR)
        img[Y0:Y1, X0:X1] = cv2.multiply(img[Y0:Y1, X0:X1], cv2.merge([sh] * 3), scale=1 / 255)
    part = b[y0:y1, x0:x1]
    rgb_, pa = part[:, :, :3], part[:, :, 3]
    if grain:
        rgb_ = cv2.multiply(rgb_, fibre()[y0:y1, x0:x1], scale=1 / 232)
    else:
        rgb_ = rgb_.copy()
    if rim:
        k = 2
        far = pa.copy()                                                            # no edge where a sheet leaves the picture
        far[k:, k:] = pa[:-k, :-k]
        light = cv2.convertScaleAbs(cv2.subtract(pa, far), alpha=rim)
        rgb_ = cv2.add(rgb_, cv2.merge([light] * 3))
        far[:] = pa
        far[:-k, :-k] = pa[k:, k:]
        deep = cv2.convertScaleAbs(cv2.subtract(pa, far), alpha=-rim * .75, beta=255)
        rgb_ = cv2.multiply(rgb_, cv2.merge([deep] * 3), scale=1 / 255)
    rgb_ = cv2.min(rgb_, cv2.merge([pa] * 3))
    img[y0:y1, x0:x1] = over(img[y0:y1, x0:x1], np.dstack([rgb_, pa]), a)


def back(f, *stops, shift=0.):
    """The painted cloth at the back: (height 0 top .. 1 bottom, colour)."""
    y = np.arange(H) / H + shift
    c = [col(s[1]) for s in stops]
    rows = np.stack([np.interp(y, [s[0] for s in stops], [q[k] * 255 for q in c]) for k in (2, 1, 0)], 1)
    f._bake()
    f.img = np.repeat(rows.clip(0, 255).astype(np.uint8)[:, None], W, 1)
    f.img = cv2.multiply(f.img, fibre(), scale=1 / 232)


def lamps(f, base=(1, 1, 1), spots=(), glow=.0):
    """Stage light over everything drawn so far. base is the colour of the dark; spots are (x, y, radius, colour, strength[, squash]) in picture points,
    or ('cone', x0, y0, x1, y1, width, colour, strength) for a beam from a lamp at x0, y0."""
    f._bake()
    w, h = W // 8, H // 8
    m = np.empty((h, w, 3), np.float32)
    m[:] = col(base)[2::-1]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    for s in spots:
        if s[0] == 'cone':
            _, xa, ya, xb, yb, wide, tone, k = s
            ln = math.hypot(xb - xa, yb - ya)
            ux, uy = (xb - xa) / ln, (yb - ya) / ln
            px, py = xx * 8 - xa, yy * 8 - ya
            d, o = px * ux + py * uy, abs(px * uy - py * ux)
            half = np.maximum(20, wide * d / ln)
            e = np.clip((1.15 - o / half) / .35, 0, 1) * np.clip(d / 60, 0, 1) * np.clip((1.5 - d / ln) / .5, 0, 1)
            e = e * e * (3 - 2 * e)
        else:
            x, y, r, tone, k = s[:5]
            q = s[5] if len(s) > 5 else 1.
            e = np.clip(1 - np.hypot(xx * 8 - x, (yy * 8 - y) / q) / r, 0, 1)
            e = e * e * (3 - 2 * e)
        m += e[..., None] * np.float32(col(tone)[2::-1]) * k
    m = np.where(m > .92, .92 + (m - .92) * .42, m)                                # white paper must not burn out
    m = cv2.resize((m.clip(0, 1.7) * 150).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)
    f.img = cv2.multiply(f.img, m, scale=1 / 150)
    if glow:
        f.bloom(glow, 190)


def dust(f, n=46, seed=3, tone=BUTTER, a=.5, up=14):
    """Paper dust in the light."""
    r, s = np.random.default_rng(seed), f.s
    for b, d, e, g in r.random((n, 4)):
        x = (b * W + f.t * (6 + 16 * e) + 30 * math.sin(f.t * .6 + 9 * d)) % W
        y = (d * H - f.t * up * (.4 + e)) % H
        s.dot(x, y, 1.2 + 2.4 * g, rgb(tone), a * (.25 + .75 * math.sin(f.t * (.6 + e) + 9 * b) ** 2))


def scraps(f, x, y, t0, n=40, speed=900, tones=(CREAM, GOLD, CORAL), size=16, life=2.2, seed=5, g=1100., spread=(20, 160), lift=8):
    """Bits of paper thrown out at time t0, in picture points, spinning."""
    u = f.t - t0
    if not 0 < u < life:
        return
    r = np.random.default_rng(seed)
    with sheet(f, lift, dark=.35, screen=True) as p:
        for b, d, e, q, k in r.random((n, 5)):
            an = math.radians(mix(*spread, b))
            v = speed * (.3 + .8 * d)
            xx, yy = x + math.cos(an) * v * u, y - math.sin(an) * v * u + g * u * u / 2
            s = size * (.5 + 1.1 * e) * (1 - ss((u / life - .7) / .3))
            if s < 1 or not (-60 < xx < W + 60 and -60 < yy < H + 60):
                continue
            ph = u * (4 + 9 * q) + 9 * k
            sq = .25 + .75 * abs(math.cos(ph * .8))
            pts = [(xx + s * (ca * math.cos(ph) - sq * sa * math.sin(ph)), yy + s * (ca * math.sin(ph) + sq * sa * math.cos(ph)))
                   for ca, sa in ((1, .5), (-.2, 1), (-1, .1), (-.4, -.9), (.8, -.7))]
            p.poly(pts, tones[int(k * len(tones)) % len(tones)])


# --- water, clouds, curtains ------------------------------------------------------------------------
def swell(f, y, amp, length, colour, speed=1., seed=0., lift=14, x0=-3000, x1=3000, bottom=None, par=1., top=None, dark=.45, sharp=1.5):
    """One row of the paper sea: a strip with a wavy upper edge, like the rollers in an old theatre."""
    z = f.z
    lo, hi = f.cx * par - W / 2 / z - length, f.cx * par + W / 2 / z + length
    lo, hi = max(lo, x0), min(hi, x1)
    if hi <= lo:
        return
    xs = np.linspace(lo, hi, 150)
    k = 2 * math.pi / length
    wave = lambda xx: amp * (2 * (.5 + .5 * np.sin(k * xx - f.t * speed + seed)) ** sharp - 1 + .28 * np.sin(k * 2.3 * xx + f.t * speed * 1.4 + seed))
    ys = y + wave(xs)
    b = bottom if bottom is not None else f.cy * par - (H - f.mid) / z - 50 / z
    with sheet(f, lift, dark=dark, par=par) as p:
        p.poly([*zip(xs, ys), (hi, b), (lo, b)], p.shade(0, y + amp, 0, b, [(0, colour), (1, mix_hex(colour, PLUM, .38))]))
        for n in range(1, 4):                                                       # cut lines that follow the edge
            p.line([(a, v - amp * (.9 * n) - 3 / z) for a, v in zip(xs, y + wave(xs) * (1 - .22 * n))], top or mix_hex(colour, SNOW, .45), p.unit * (5 - n), .55 - .13 * n)


def cloud(f, x, y, s, tone=CREAM, lift=16, seed=1, par=1., string=False, a=1., screen=True):
    """A cut-out cloud, in picture points, on two threads if it is a stage cloud."""
    r = np.random.default_rng(seed)
    with sheet(f, lift, screen=screen, par=par, a=a) as p:
        d = 1 if screen else -1
        if string:
            for e in (-.45, .4):
                p.line([(x + e * s, y - d * 20), (x + e * s, y - d * 1400)], CREAM, 2, .5)
        n = 6
        p.box(x - s * .9, y - s * .02 if d > 0 else y - s * .2, x + s * .9, y + s * .2 if d > 0 else y + s * .02, tone, r=s * .1)
        for q in range(n):
            u = q / (n - 1)
            rr = s * (.20 + .20 * math.sin(math.pi * u) + .07 * r.random())
            p.disc(x + mix(-.72, .72, u) * s, y - d * rr * .35, rr, tone)


def curtain(f, k, tone=VELVET, lift=26, folds=9, sway=0.):
    """The great curtain: k 1 closed, 0 open. Two halves that run to the sides, gathered as they go."""
    if k <= 0:
        return
    for side in (-1, 1):
        edge = W / 2 * k + 6
        with sheet(f, lift, 30, .6, screen=True, rim=.2) as p:
            x0 = 0 if side < 0 else W
            n = folds
            for q in range(n):
                a, b = q / n, (q + 1) / n
                xa, xb = [x0 - side * edge * v + side * 10 * math.sin(f.t * 1.7 + v * 9) * (v > .05) * (1 + sway) for v in (a, b)]
                bot = lambda v: H + 12 - 18 * math.cos(v * n * 2 * math.pi)
                g = p.shade(xa, 0, xb, 0, [(0, mix_hex(tone, PLUM, .62)), (.34, tone), (.52, mix_hex(tone, CORAL, .34)), (.72, tone), (1, mix_hex(tone, PLUM, .62))])
                p.poly([(xa, -10), (xb, -10), (xb, bot(b)), ((xa + xb) / 2, bot((a + b) / 2)), (xa, bot(a))], g)


def arch(f, k=1., tone='#7a1733', gold=GOLD):
    """The frame of the stage, seen from a seat: gilded border, swag, and a row of footlights. k 1 in place, 0 out of the picture."""
    o = (1 - k) * 420
    with sheet(f, 30, 40, .62, screen=True, rim=.5) as p:
        m = 96
        outer = [(-500, -500), (W + 500, -500), (W + 500, H + 500), (-500, H + 500)]
        c = p.c
        c.new_path()
        for q in outer:
            c.line_to(*q)
        c.close_path()
        top = [(mix(W - m + o, m - o, v), m * .55 - o + 54 * (2 * v - 1) ** 2) for v in np.linspace(0, 1, 24)]
        c.new_sub_path()
        for q in [(m - o, H - 60 + o)] + [(W - m + o, H - 60 + o)] + top:
            c.line_to(*q)
        c.close_path()
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
        c.set_source_rgba(*col(tone))
        c.fill_preserve()
        c.set_source_rgba(*col(gold))
        c.set_line_width(12)
        c.stroke()
        c.set_fill_rule(C.FILL_RULE_WINDING)
        for n in range(15):
            y = 130 + n * 62
            for x in (34 - o, W - 34 + o):
                p.disc(x, y, 9, gold)
    with sheet(f, 14, screen=True) as p:
        for n in range(9):
            x = 180 + n * 195
            y = H - 30 + o
            p.poly(curve([(x - 54, y + 40), (x - 50, y - 8), (x, y - 34), (x + 50, y - 8), (x + 54, y + 40)], 6), mix_hex(gold, EARTH, .3))


# --- chapter boards -----------------------------------------------------------------------------------
TURN = .95


def scene_change(f, u, number, name, kind=0):
    """A new act. Coloured flats cross the stage in front of the new picture, and a board comes down on two cords."""
    tones = [(VELVET, CORAL), (TEAL, MINT), (INDIGO, LILAC), (AMBER, BUTTER), (WINE, ROSE), (NAVY, SKYB)][number % 6]
    k = cl(u / TURN)
    if k < 1 and u > -.02:
        for n in range(3):                                                       # the flats leave; they stood closed at u = 0
            v = ss((k - .10 * (2 - n)) / .72)
            tone = mix_hex(tones[0], tones[1], n * .32)
            with sheet(f, 30, 34, .6, screen=True) as p:
                if kind == 0:                                                    # up into the fly loft, scalloped hem
                    y = H + 60 - v * (H + 260)
                    xs = np.linspace(-20, W + 20, 90)
                    p.poly([(-20, -20), (W + 20, -20)] + [(x, y + 46 * abs(math.sin(x / 120 + n))) for x in xs[::-1]], tone)
                elif kind == 1:                                                  # to both sides, like doors
                    for s_ in (-1, 1):
                        e = W / 2 + s_ * v * (W / 2 + 120)
                        x0 = -20 if s_ < 0 else W + 20
                        ys = np.linspace(-20, H + 20, 50)
                        p.poly([(x0, -20)] + [(e + s_ * (26 * math.sin(y / 90 + n * 2) - 60 * (1 - v)), y) for y in ys] + [(x0, H + 20)], tone)
                elif kind == 2:                                                  # a fan that folds away to the lower left
                    a1 = math.pi / 2 * (1 - v) - .05
                    if a1 > 0:
                        p.poly([(-30, H + 30)] + [(-30 + 2400 * math.cos(a), H + 30 - 2400 * math.sin(a)) for a in np.linspace(-.05, a1 + .05, 20)], tone)
                        for q in range(7):
                            a = a1 * q / 7
                            p.line([(-30, H + 30), (-30 + 2400 * math.cos(a), H + 30 - 2400 * math.sin(a))], PLUM, 3, .25)
                else:                                                            # one wave to the right
                    e = v * (W + 300) - 40
                    ys = np.linspace(-20, H + 20, 60)
                    p.poly([(W + 20, -20)] + [(e + 70 * math.sin(y / 130 + n + 2 * v), y) for y in ys] + [(W + 20, H + 20)], tone)
    a = eo((u - .25) / .55) * (1 - ss((u - 3.5) / .45))
    if a > 0 and not f.clean:
        w = f.s.width(name, 58, 'Limelight') + 190
        f._bake()
        y = mix(-170, 62, a) + 3 * math.sin(f.t * 2)
        x = 74
        with sheet(f, 18, 16, .55, screen=True) as p:
            for e in (x + 46, x + w - 46):
                p.line([(e, -20), (e, y + 10)], BUTTER, 5)
            p.box(x, y, x + w, y + 104, WINE, r=12)
            p.box(x + 8, y + 8, x + w - 8, y + 96, None, edge=GOLD, ew=3.5, r=8)
            p.disc(x + 62, y + 52, 37, GOLD)
        s = f.s
        s.text(str(number), x + 62, y + 71, 54, rgb(WINE), 1, 'Limelight', outline=0, shadow=False)
        s.text(name, x + 118, y + 71, 58, rgb(CREAM), 1, 'Limelight', align='l', outline=0, shadow=False)


# --- words ---------------------------------------------------------------------------------------------
def sign(f, text, x, y, size=54, k=1., tone=CREAM, ink=WINE, sub=None, turn=0., cords=False, family='Limelight', lift=14, edge=None):
    """Words on a cut board, in picture points, centred on x, y. k 0..1 lets it pop up."""
    if f.clean or k <= 0:
        return
    s = f.s
    w = max(s.width(text, size, family), s.width(sub, size * .5, 'Fira Sans SemiBold') if sub else 0) + size * 1.1
    h = size * (1.5 if not sub else 2.15)
    e = eo(k) * (1 + .10 * math.sin(math.pi * cl(k)))
    with sheet(f, lift, screen=True) as p:
        if cords:
            for q in (-.38, .38):
                p.line([(x + q * w, y), (x + q * w, -20)], BUTTER, 4)
        with p.at(x, y, turn, max(.01, e)):
            p.box(-w / 2, -h / 2, w / 2, h / 2, tone, r=size * .16, edge=edge, ew=5)
            c = p.c
            for line, yy, sz, fam in ((text, (size * .36 if not sub else size * .06), size, family), (sub, size * .78, size * .5, 'Fira Sans SemiBold')):
                if line:
                    c.select_font_face(fam, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
                    c.set_font_size(sz)
                    ext = c.text_extents(line)
                    c.move_to(-ext[4] / 2, yy)
                    c.set_source_rgba(*col(ink))
                    c.show_text(line)


def letters(f, text, x, y, size, tones=(GOLD,), k=1., family='Limelight', wave=0., lift=16, align='c', step=.05):
    """Big cut-out letters that stand up one after another. k counts from 0; each letter needs .3 of it."""
    if f.clean or k <= 0:
        return
    s = f.s
    widths = [s.width(ch, size, family) for ch in text]
    at = x - (sum(widths) / 2 if align == 'c' else 0 if align == 'l' else sum(widths))
    with sheet(f, lift, 12, .55, screen=True) as p:
        c = p.c
        for n, (ch, w) in enumerate(zip(text, widths)):
            v = cl((k - step * n) / .32)
            if v > 0 and ch != ' ':
                e = eo(v) * (1 + .18 * math.sin(math.pi * v))
                with p.at(at + w / 2, y + wave * math.sin(f.t * 2.4 + n), (1 - v) * 40, max(.01, e)):
                    c.select_font_face(family, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
                    c.set_font_size(size)
                    c.move_to(-w / 2, 0)
                    c.text_path(ch)
                    c.set_source_rgba(*col(tones[n % len(tones)]))
                    c.fill()
            at += w


def pulse(x, y=0.):
    return .5 + .5 * math.sin(x + y)


# --- people and things -----------------------------------------------------------------------------------
def walk(f, seed=0., pace=6.):
    return math.sin(f.t * pace + seed)


SUIT = dict(top='#3a3f63', legs='#262a47')


def person(p, x, y, h, face=1, top='#3a3f63', legs='#262a47', skin=SKIN, hair='#33202a', helmet=None, **k):
    """A faceless paper person; helmet is a colour."""
    figure(p, x, y, h, top=top, legs=legs, skin=skin, hair=hair, face=face, **k)
    if helmet:
        up = -.20 if k.get('sit') else 0.
        lean = math.radians(k.get('lean', 0.) * face)
        with p.at(x, y, k.get('lean', 0.) * face, h, sx=h * face):
            p.poly(curve([(-.098, .935 + up), (-.085, .995 + up), (0, 1.03 + up), (.085, .995 + up), (.098, .935 + up)], 6) + [(.14, .93 + up), (-.098, .93 + up)], helmet)


def hand(p, x, y, s=1., turn=0., cuff='#3a3f63', skin=SKIN, pose='point', flip=1):
    """A large paper hand, its wrist to the left. pose: point, flat, grip."""
    dark = mix_hex(skin, EARTH, .28)
    with p.at(x, y, turn, s, sx=s * flip):
        p.poly([(-420, -58), (-120, -50), (-120, 50), (-420, 62)], cuff)
        p.poly([(-150, -58), (-112, -56), (-112, 56), (-150, 58)], SNOW)
        if pose == 'flat':
            p.poly(curve([(-114, -44), (-30, -52), (60, -46), (70, 30), (-20, 52), (-114, 44)], 6), skin)
            for n in range(4):
                yy = -36 + n * 24
                ln = (150, 172, 164, 128)[n]
                p.line([(40, yy), (ln, yy + (n - 1.5) * 5)], dark if n % 2 else skin, 25)
                p.line([(40, yy), (ln, yy + (n - 1.5) * 5)], skin, 22)
            p.line([(-40, 40), (20, 80), (66, 92)], skin, 27)
        elif pose == 'grip':
            p.poly(curve([(-114, -44), (-30, -54), (40, -44), (52, 26), (-20, 50), (-114, 44)], 6), skin)
            for n in range(4):
                yy = -34 + n * 22
                p.line([(26, yy), (74 - 5 * abs(n - 1), yy + 2), (50, yy + 9)], dark, 25)
                p.line([(26, yy - 1), (72 - 5 * abs(n - 1), yy + 1), (50, yy + 7)], skin, 21)
            p.line([(-30, 38), (30, 48), (70, 30)], mix_hex(skin, SNOW, .18), 25)
        else:
            p.poly(curve([(-114, -44), (-30, -52), (44, -44), (54, 28), (-20, 50), (-114, 44)], 6), skin)
            p.line([(30, -28), (110, -30), (176, -26)], skin, 25)
            for n in range(3):
                yy = -4 + n * 20
                p.line([(28, yy), (70 - 6 * n, yy + 3), (44, yy + 9)], dark, 24)
                p.line([(28, yy - 1), (68 - 6 * n, yy + 2), (44, yy + 7)], skin, 20)
            p.line([(-34, 36), (22, 50), (70, 34)], mix_hex(skin, SNOW, .18), 25)


def truss(p, a, b, w0, w1, n, tone, lw):
    """A lattice boom between two points."""
    (x0, y0), (x1, y1) = a, b
    ln = math.hypot(x1 - x0, y1 - y0) or 1
    nx, ny = -(y1 - y0) / ln, (x1 - x0) / ln
    at = lambda u, s: (mix(x0, x1, u) + nx * s * mix(w0, w1, u) / 2, mix(y0, y1, u) + ny * s * mix(w0, w1, u) / 2)
    for s in (-1, 1):
        p.line([at(0, s), at(1, s)], tone, lw)
    p.line([at(k / n, 1 if k % 2 else -1) for k in range(n + 1)], tone, lw * .7)
    for k in range(n + 1):
        p.line([at(k / n, 1), at(k / n, -1)], tone, lw * .5)


def tower_crane(p, x, y, h, reach, back=.3, tone=AMBER, lw=1.6, n=14, hook=None, face=1, w=8.):
    """A tower crane. hook = (place on the jib 0..1, length of the rope); returns the hook point."""
    truss(p, (x, y), (x, y + h), w, w, n, tone, lw)
    top = y + h
    truss(p, (x - face * reach * back, top), (x + face * reach, top), w * .7, w * .45, int(n * 1.3), tone, lw)
    p.line([(x - face * reach * back, top), (x, top + h * .16), (x + face * reach * .72, top)], tone, lw * .8)
    p.line([(x, top), (x, top + h * .16)], tone, lw * 1.6)
    p.box(x - face * reach * back - w * .9, top - w * 1.5, x - face * reach * back + w * .9, top + w * .3, CONC2)
    p.box(x + (w * .5 if face > 0 else -w * 1.9), top - w * 1.5, x + (w * 1.9 if face > 0 else -w * .5), top - w * .2, CREAM)
    if hook:
        hx, hy = x + face * reach * hook[0], top - hook[1]
        p.line([(hx, top), (hx, hy)], PLUM, lw * .6)
        return hx, hy


def car(p, x, y, s=1., tone=CORAL, face=1, t=0., van=False):
    """A car of 1963 from the side, about 16 units long at s = 1."""
    with p.at(x, y, 0, s, sx=s * face):
        roof = [(-4.6, 3), (-3.4, 5.3), (1.8, 5.3), (3.9, 3)] if not van else [(-7.4, 3), (-7.2, 6.8), (4, 6.8), (5.4, 3)]
        p.poly(curve([(-8.2, 1.2), (-8.3, 2.9), (-4.6, 3.3), (4.1, 3.3), (7.9, 2.8), (8.2, 1.2)], 5), tone)
        p.poly(roof, mix_hex(tone, SNOW, .35))
        p.poly([(-3.9, 3.2), (-3, 4.8), (-.9, 4.8), (-.9, 3.2)], NAVY)
        p.poly([(-.4, 3.2), (-.4, 4.8), (1.5, 4.8), (3, 3.2)], NAVY)
        p.box(-8.5, 1.3, 8.4, 1.75, CREAM)
        p.disc(7.9, 2.4, .5, BUTTER)
        p.disc(-7.9, 2.4, .4, VELVET)
        for w in (-4.9, 4.9):
            p.disc(w, 1.1, 1.25, PLUM)
            p.disc(w, 1.1, .6, CREAM)


def ferry(p, x, y, s=1., t=0., face=1, tilt=0., people=True, hull='#1f6b4a', house='#f3dfae'):
    """A Sydney ferry, green and cream, wheelhouses at both ends, about 110 units long at s = 1."""
    with p.at(x, y, tilt, s, sx=s * face):
        p.poly(curve([(-60, 9), (-56, -4), (-40, -9), (40, -9), (56, -4), (60, 9)], 5, False), hull)
        p.box(-58, 7, 58, 9.6, GOLD)
        p.box(-46, 9.6, 46, 21, house)
        p.box(-49, 20.4, 49, 22.6, hull)
        p.box(-34, 22.6, 34, 32, house)
        p.box(-38, 31.4, 38, 33.4, hull)
        for n in range(11):
            p.box(-42 + n * 7.8, 12.2, -37.2 + n * 7.8, 18.2, NAVY, r=.8)
        for n in range(8):
            p.box(-30.5 + n * 7.8, 24.8, -26 + n * 7.8, 29.6, NAVY, r=.8)
        for e in (-1, 1):
            p.box(e * 26 - 5, 33.4, e * 26 + 5, 42, CREAM)
            p.box(e * 26 - 3.8, 36.6, e * 26 + 3.8, 40.4, NAVY)
            p.box(e * 26 - 6, 41.6, e * 26 + 6, 43.2, hull)
        p.box(-5, 33.4, 5, 52, VELVET)
        p.box(-5.6, 48, 5.6, 52.6, PLUM)
        if people:
            for n in range(7):
                a = -46 + n * 15.3
                h = 5.6 + .3 * math.sin(t * 3 + n)
                p.box(a - 1.1, 9.6, a + 1.1, 9.6 + h * .7, (CORAL, TEAL, VIOLET, AMBER)[n % 4], r=.8)
                p.disc(a, 9.6 + h * .88, 1.15, SKIN)


def paper_page(p, x0, y0, x1, y1, tone=SNOW, lines=0, curl=18):
    p.poly([(x0, y0), (x1 - curl, y0), (x1, y0 + curl), (x1, y1), (x0, y1)], tone)
    p.poly([(x1 - curl, y0), (x1 - curl, y0 + curl), (x1, y0 + curl)], mix_hex(tone, GREY, .5))
    for n in range(lines):
        y = y0 + (y1 - y0) * (n + 1.5) / (lines + 2)
        p.line([(x0 + 30, y), (x1 - 30 - (n * 37) % 90, y)], GREY, 5, .7)
