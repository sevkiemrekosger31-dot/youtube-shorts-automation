"""The look of this film: a Japanese woodblock print that moves.

Paper, blue-black key lines, few flat colours, a dark band at the top of the sky (bokashi), mist in rounded bars, rain as straight lines.
Every new chapter is printed again in front of the viewer: first the key block, then the blue, then the red.
"""
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, W, Art, Pen, cl, col, eo, mix, over, ss
from kit.mind import curve, figure, mix_hex

INK, PAPER, CREAM, FOAM = '#18233a', '#f1e3c4', '#f6ebd0', '#fbf3de'
NIGHT, DEEP, PRUS, BLUE, PALE, ICE = '#0f1f3a', '#17345a', '#1f4c78', '#3f7fa6', '#93bcc4', '#c6dad2'
RED, ROSE, PEACH, OCHRE, GOLD = '#c8391f', '#e08c6a', '#f0c49a', '#dc9c38', '#f0bf4e'
PINE, MOSS, LEAF = '#2f5b50', '#6f8f62', '#a9b878'
MUD, CLAY, CLAY2, SAND, STONE, GREY = '#54606b', '#7d8f94', '#9fb0ad', '#ecd296', '#b7ad98', '#8b8d8c'
BROWN, WOOD, BARK = '#8a5a3c', '#c08a58', '#5a3a2e'
SKIN = '#efcfa4'


# --- paper and ink ------------------------------------------------------------------------------
@functools.lru_cache(None)
def _grain():
    """Paper fibres and the grain of the wooden block, as a factor around 1."""
    r = np.random.default_rng(7)
    big = lambda h, w: cv2.resize(r.normal(size=(h, w)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    warp = big(5, 7) * 26 + big(12, 9) * 7
    wood = np.sin((y + warp) * .52) * .5 + np.sin((y + warp * 1.6) * .19 + 2) * .5
    g = 1 + .013 * wood + .012 * big(H // 2, W // 2) + .012 * big(H // 5, W // 26) + .018 * big(9, 14)
    return cv2.merge([np.clip(g * 226, 0, 255).astype(np.uint8)] * 3)


@functools.lru_cache(None)
def _frame():
    """The unprinted edge of the sheet with its key line."""
    a = np.zeros((H, W), np.uint8)
    m = 17
    cv2.rectangle(a, (m, m), (W - m - 1, H - m - 1), 255, -1)
    r = np.random.default_rng(3)
    wob = cv2.resize(r.normal(size=(40, 70)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * 1.5
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    return cv2.remap(cv2.GaussianBlur(a, (0, 0), 1.), x + wob, y - wob, cv2.INTER_LINEAR)


bgr = lambda c: tuple(round(v * 255) for v in col(c)[2::-1])


def finish(f, edge=True):
    """Grain on everything, then the paper edge. Last call of every picture, before captions."""
    f._bake()
    f.img = cv2.multiply(f.img, _grain(), scale=1 / 226)
    if edge:
        k = _frame()
        line = cv2.absdiff(cv2.erode(k, np.ones((7, 7), np.uint8)), k)
        paper = np.empty_like(f.img)
        paper[:] = bgr(CREAM)
        keep = cv2.merge([k] * 3)
        f.img = cv2.add(cv2.multiply(f.img, keep, scale=1 / 255), cv2.multiply(paper, cv2.bitwise_not(keep), scale=1 / 255))
        f.img = cv2.multiply(f.img, cv2.merge([cv2.convertScaleAbs(line, alpha=-1, beta=255)] * 3), scale=1 / 255) if False else f.img
        cv2.rectangle(f.img, (18, 18), (W - 19, H - 19), bgr(INK), 3, cv2.LINE_AA)


def printing(f, u, span=1.15):
    """The picture is printed again: key lines, then blue, then the other colours, each slightly out of place at first."""
    if not 0 <= u < span:
        return
    f._bake()
    img = f.img
    a = [cl((u / span - s) / .26) for s in (.0, .28, .62)]
    lum = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    ink = cv2.LUT(lum, np.uint8([round(255 * cl((78 - v) / 26)) for v in range(256)]))
    b, _, r = cv2.split(img)
    blue = cv2.subtract(cv2.subtract(b, r), np.full_like(b, 4))
    blue = cv2.LUT(blue, np.uint8([min(255, v * 9) for v in range(256)]))
    paper = np.empty_like(img)
    paper[:] = bgr(CREAM)

    def plate(base, mask, k, dx, dy):
        if k <= 0:
            return base
        src = img
        if dx or dy:
            m = np.float32([[1, 0, dx], [0, 1, dy]])
            src, mask = cv2.warpAffine(img, m, (W, H), borderMode=cv2.BORDER_REPLICATE), cv2.warpAffine(mask, m, (W, H))
        layer = cv2.merge([*cv2.split(cv2.multiply(src, cv2.merge([mask] * 3), scale=1 / 255)), mask])
        return over(base, layer, k)
    out = plate(paper, blue, a[1], round(13 * (1 - a[1])), round(-7 * (1 - a[1])))
    out = plate(out, cv2.bitwise_not(cv2.max(blue, ink)), a[2], round(-15 * (1 - a[2])), round(8 * (1 - a[2])))
    f.img = plate(out, ink, min(1, .25 + a[0]), 0, 0)
    if a[2] >= 1:
        k = cl((u / span - .88) / .12)
        f.img = cv2.addWeighted(img, k, f.img, 1 - k, 0)


def chapter(f, u, number, name):
    """The red title slip of a print."""
    k = ss((u - .15) / .3) * (1 - ss((u - 3.6) / .4))
    if f.clean or k <= 0:
        return
    s = f.s
    w = s.width(name, 50, 'Abril Fatface') + 150
    x, y = 62 - 60 * (1 - k), 62
    s.pill(x + 5, y + 6, w, 86, col(INK)[:3], .35 * k, 4)
    s.pill(x, y, w, 86, col(RED)[:3], k, 4)
    s.pill(x + 6, y + 6, 76, 74, col(CREAM)[:3], k, 3)
    s.text(str(number), x + 44, y + 62, 54, col(RED)[:3], k, outline=0, shadow=False)
    s.text(name, x + 106, y + 60, 50, col(CREAM)[:3], k, align='l', outline=0, shadow=False)


# --- sky and air ----------------------------------------------------------------------------------
SKIES = {
    'day': [(0, PRUS), (.07, BLUE), (.20, PALE), (.40, '#e4e3c9'), (.62, PAPER), (.80, PEACH), (1, PEACH)],
    'dawn': [(0, DEEP), (.10, '#4d6f94'), (.26, '#a9b3b0'), (.44, PEACH), (.62, '#ea9a6c'), (.74, '#d9593a'), (1, '#d9593a')],
    'noon': [(0, BLUE), (.12, PALE), (.38, ICE), (.7, PAPER), (1, CREAM)],
    'dusk': [(0, NIGHT), (.14, DEEP), (.34, '#5a6f8e'), (.52, '#c79a86'), (.68, '#e58a55'), (1, '#c8391f')],
    'night': [(0, '#0a1530'), (.25, NIGHT), (.62, DEEP), (1, '#28587e')],
    'storm': [(0, '#101a30'), (.12, '#24374f'), (.34, '#4c6070'), (.62, '#82908a'), (1, '#a8ab96')],
    'paper': [(0, '#dccfae'), (.10, PAPER), (.9, CREAM), (1, '#e2d3b0')],
    'under': [(0, '#5fa3b0'), (.16, BLUE), (.5, PRUS), (1, DEEP)],
    'grey': [(0, '#52616e'), (.2, '#93a09c'), (.6, '#d6d3bd'), (1, PAPER)],
    'room': [(0, '#8a5a3c'), (.05, '#c79a68'), (.4, '#ecd3a0'), (1, '#e2c48c')],
}


def wash(f, sky, shift=0.):
    """Bokashi: the sky as a hand-wiped gradient over the height of the picture."""
    stops = SKIES[sky] if isinstance(sky, str) else sky
    y = np.arange(H) / H + shift
    c = [col(s[1]) for s in stops]
    rows = np.stack([np.interp(y, [s[0] for s in stops], [q[k] * 255 for q in c]) for k in (2, 1, 0)], 1)
    f.img = np.repeat(rows.clip(0, 255).astype(np.uint8)[:, None], W, 1)


def screen(f):
    """Pen in picture points, y down."""
    return Pen(f._open().c, 1.)


def bars(p, x, y, w, colour, seed=1, n=4, h=22, a=1., edge=None):
    """Mist the way printers cut it: long bars with round ends. In whatever units the pen has."""
    r = np.random.default_rng(seed)
    c = p.c
    c.new_path()
    for k in range(n):
        ln = w * (.45 + .55 * r.random())
        x0 = x + (w - ln) * r.random() - w / 2
        yy = y + (k - n / 2) * h * .92
        c.new_sub_path()
        c.arc(x0 + ln, yy, h / 2, -math.pi / 2, math.pi / 2)
        c.arc(x0, yy, h / 2, math.pi / 2, math.pi * 1.5)
        c.close_path()
    p._fill(colour, a, edge, p.unit * 2)


def mist(f, items, colour=CREAM, a=.9, speed=8):
    """items: (x, y, width, bars, height, seed) in picture points, drifting."""
    p = screen(f)
    for x, y, w, n, h, seed in items:
        xx = (x + f.t * speed * (1 + seed % 3 * .4) + w) % (W + 2 * w) - w
        bars(p, xx, y, w, colour, seed, n, h, a)


def sun(p, x, y, r, colour=RED, ring=None):
    p.disc(x, y, r, colour)
    if ring:
        p.disc(x, y, r, None, edge=ring, ew=r * .03)


def stars(f, n=60, seed=5, low=.55, a=.8):
    p, r = screen(f), np.random.default_rng(seed)
    for x, y, z in r.random((n, 3)):
        p.disc(x * W, y * H * low, 1.4 + 2.2 * z, CREAM, a * (.5 + .5 * math.sin(f.t * (1 + z) + 9 * x)))


def rain(f, n=170, slant=.32, a=.6, tone=INK, length=300, speed=2600, wide=2.2, seed=1, light=None):
    """Hard rain as long straight lines, some dark, some light."""
    r, c = np.random.default_rng(seed), f._open().c
    c.set_line_cap(C.LINE_CAP_BUTT)
    for part in range(2):
        q = r.random((n // 2, 3))
        k = (.8, 1.2)[part]
        for b, d, e in q:
            ln = length * k * (.6 + .7 * e)
            span = H + ln * 2
            y = (b * span + f.t * speed * k) % span - ln
            x = d * (W + H * abs(slant) * 2) - H * abs(slant) - slant * (y - H / 2)
            c.move_to(x, y)
            c.line_to(x + slant * ln, y - ln)
        c.set_source_rgba(*col(light or tone if part else tone)[:3], a * (.7 if part else 1))
        c.set_line_width(wide * k)
        c.stroke()


def gusts(f, n=9, a=.8, tone=CREAM, speed=1500, seed=4, y0=80, y1=900):
    """Wind as curling lines that run across the picture."""
    p, r = screen(f), np.random.default_rng(seed)
    for b, d, e in r.random((n, 3)):
        ln = 380 + 420 * e
        x = (b * (W + 2 * ln) + f.t * speed * (.7 + .5 * d)) % (W + 2 * ln) - ln
        y = mix(y0, y1, (d + .13 * n * e) % 1)
        pts = [(x - ln * (1 - q), y + 12 * math.sin(q * 7 + b * 9)) for q in np.linspace(0, 1, 24)]
        curl = [(x + 34 * math.sin(v), y + 12 * math.sin(7 + b * 9) - 34 + 34 * math.cos(v) * (1 - v * .08)) for v in np.linspace(0, 4.6, 16)]
        p.line(pts + curl, tone, 4.5, a)


# --- water ---------------------------------------------------------------------------------------
def crest(x, t, amp, length, speed=1., seed=0.):
    """A wave line with sharp tops and wide valleys."""
    k = 2 * math.pi / length
    a = .5 + .5 * np.sin(k * x - t * speed + seed)
    b = .5 + .5 * np.sin(k * .43 * x - t * speed * .7 + seed * 2.1)
    return amp * (1.25 * a ** 2.2 + .75 * b ** 1.6 - .8)


def row(p, x0, x1, y, bottom, t, colour, amp=4., length=60., speed=1.4, seed=0., line=INK, lw=3., caps=True, stripes=3, tone=None, n=150):
    """One row of the sea: a flat shape, its key line, a paper-white crest and lines that follow it."""
    xs = np.linspace(x0, x1, n)
    ys = y + crest(xs, t, amp, length, speed, seed)
    p.poly([*zip(xs, ys), (x1, bottom), (x0, bottom)], colour)
    q = p.unit
    if caps:
        c = p.c
        top = y + amp * .28
        c.new_path()
        for x, v in zip(xs, ys):
            c.line_to(x, v)
        for x, v in zip(xs[::-1], ys[::-1]):
            c.line_to(x, v - max(0, v - top) * .62)
        c.close_path()
        p._fill(FOAM, .95, None, 0)
    for k in range(stripes):
        dy = amp * (.55 + .62 * k)
        p.line([(x, v - dy - amp * .12 * math.sin(x * .05 / max(q, .01) * .3 + k)) for x, v in zip(xs, y + (ys - y) * (1 - .22 * (k + 1)))], tone or mix_hex(colour, FOAM, .34), q * lw * .7, .75 - .16 * k)
    if line:
        p.line(list(zip(xs, ys)), line, q * lw)


def sea(p, x0, x1, rows, t, bottom, **k):
    """rows: (y, amp, length, colour), farthest first."""
    for n, (y, amp, length, colour) in enumerate(rows):
        row(p, x0, x1, y, bottom, t, colour, amp, length, 1.1 + .25 * n, 1.7 * n, **k)


SWELL = [(-2.7, 0), (-1.9, .10), (-1.15, .30), (-.55, .52), (-.12, .62), (.20, .56), (.42, .44), (.50, .36), (.52, .32), (.56, .26), (.70, .15), (.95, .06), (1.3, 0)]
CURL = [(-2.7, 0), (-1.9, .14), (-1.2, .42), (-.62, .80), (-.10, 1.02), (.34, 1.0), (.68, .82), (.80, .60), (.62, .70), (.40, .62), (.28, .36), (.42, .12), (.85, 0)]
CRASH = [(-2.7, 0), (-1.9, .12), (-1.2, .34), (-.60, .60), (-.02, .74), (.55, .72), (1.05, .50), (1.36, .16), (1.24, .20), (1.02, .24), (.86, .18), (.92, .08), (1.35, 0)]


def _wave(k):
    a, b, u = (SWELL, CURL, ss(k * 2)) if k < .5 else (CURL, CRASH, ss(k * 2 - 1))
    return [(mix(p[0], q[0], u), mix(p[1], q[1], u)) for p, q in zip(a, b)]


def breaker(p, x, y, h, t, k, face=1, body=PRUS, seed=0, foam=1.):
    """One big breaking wave, h high. k: 0 a swell, .5 the claw, 1 falling over. It travels towards `face`."""
    pts = [(x + face * h * a, y + h * b) for a, b in _wave(k)]
    out = curve(pts, 9, False)
    q = p.unit
    lip = 8 * 9                                                                 # index of the tip along the outline
    p.poly(out, body)
    with p.clip(out):
        back, inner = out[:lip], out[lip:]
        for n in range(1, 9):                                                   # lines that climb the back and bend over with the crest
            v = n / 9
            ln = [(mix(a, x + face * h * (.36 if k < .5 else .8), v * .62), mix(b, y - .02 * h, v * (.72 + .10 * math.sin(t * 1.5 + n)))) for a, b in back]
            p.line(ln, (FOAM, PALE, BLUE)[n % 3], q * (7 - .4 * n), .95)
        side = lambda n: [(a - face * h * .052 * n * math.sin(math.pi * min(1, j / len(inner) * 1.15)) ** .5, b - h * .010 * n) for j, (a, b) in enumerate(inner)]
        p.poly(inner + side(5.4)[::-1], DEEP)                                    # the hollow face
        for n in range(1, 6):
            p.line(side(n), (PALE, BLUE, FOAM)[n % 3], q * 4.5, .95)
        p.line(side(5.4), INK, q * 2.5)
    p.line(out, INK, q * 5)
    if foam <= 0:
        return
    r = np.random.default_rng(11 + seed)
    grow = foam * (.35 + .65 * ss(k * 2.4))
    s0, s1 = int(lip * .46), lip + 6                                            # foam along the lip
    n = 34
    for j in range(n):
        u = j / (n - 1)
        a, b = out[int(mix(s0, s1, u))]
        e = r.random(4)
        rr = h * (.030 + .040 * e[0] + .034 * u) * grow
        a += face * h * .03 * (e[1] - .5) + h * .008 * math.sin(t * 5 + j)
        b += h * .035 * (e[2] - .35) * grow
        p.disc(a, b, rr, FOAM, edge=INK, ew=q * 2.6)
    for j in range(n):                                                          # cover the inner halves of the lines
        u = j / (n - 1)
        a, b = out[int(mix(s0, s1, u))]
        p.disc(a, b - h * .012, h * .036 * grow, FOAM)
    for j in range(11):                                                         # fingers, like claws
        u = j / 10
        a, b = out[int(mix(lip * .74, lip + 3, u))]
        e = r.random(3)
        ln = h * (.12 + .08 * e[0]) * grow
        an = math.radians(mix(34, -72, u) + 9 * math.sin(t * 3 + j * 2) + 10 * (e[1] - .5))
        ux, uy = face * math.cos(an), math.sin(an)
        nx, ny = -uy, ux
        w = h * .026 * grow
        at = lambda d, o: (a + ux * ln * d + nx * o * w * face, b + uy * ln * d + ny * o * w * face)
        p.poly(curve([at(-.25, 1.3), at(.35, 1.25), at(.82, .75), at(1.12, -.9), at(1.02, -2.4), at(.86, -1.0), at(.45, -.9), at(-.25, -1.3)], 5), FOAM, edge=INK, ew=q * 2.6)
    for j in range(9):
        a, b = out[int(mix(lip * .72, lip, j / 8))]
        p.disc(a - face * h * .02, b - h * .01, h * .052 * grow, FOAM)
    for j in range(40):                                                         # thrown drops
        e = r.random(4)
        u = (e[0] + t * (.5 + .4 * e[1])) % 1
        a, b = out[int(mix(lip * .7, lip, e[2]))]
        d = h * (.12 + .55 * u)
        an = math.radians(mix(95, -10, e[3]))
        p.disc(a + face * d * math.cos(an), b + d * math.sin(an) - h * .55 * u * u, h * .013 * (1 - .6 * u) * grow, FOAM, edge=INK, ew=q * 1.6)


def splash(p, x, y, h, k, seed=1, wide=1., n=26, tone=FOAM):
    """White water thrown up. k runs 0..1."""
    if not 0 < k < 1:
        return
    r, q = np.random.default_rng(seed), p.unit
    e = r.random((n, 4))
    for a, b, c_, d in e:
        an = math.radians(mix(150, 30, a) if wide < 1.5 else mix(165, 15, a))
        v = h * (.5 + .9 * b)
        xx = x + wide * v * math.cos(an) * k * 1.5
        yy = y + v * math.sin(an) * (4 * k * (1 - k)) ** .8 * (.75 + .5 * c_)
        p.disc(xx, yy, h * (.05 + .13 * d) * (1 - .55 * k), tone, 1 - ss((k - .7) / .3), edge=INK, ew=q * 2.2)
    for a, b, c_, d in e[: n // 2]:
        p.disc(x + (a - .5) * h * 1.1 * wide * (.5 + k), y + h * .10 * b, h * (.12 + .10 * d) * math.sin(math.pi * min(1, k * 1.2)) ** .6 if k < .83 else 1e-3, tone, edge=INK, ew=q * 2)


def ripples(p, x0, x1, y0, y1, t, n=60, tone=FOAM, seed=2, a=.8, ln=None, w=3.):
    """Short dashes on flat water, closer and shorter in the distance. y0 is the near side."""
    r, q = np.random.default_rng(seed), p.unit
    for b, d, e in r.random((n, 3)):
        v = d ** 1.7                                                            # 0 far
        y = mix(y1, y0, v)
        s = (ln or (x1 - x0) * .05) * (.18 + .82 * v) * (.5 + e)
        x = x0 + (b * (x1 - x0) + t * s * .22) % (x1 - x0)
        p.line([(x - s, y), (x - s * .3, y + s * .035), (x + s * .4, y - s * .02), (x + s, y)], tone, q * w * (.35 + .65 * v), a * (.4 + .6 * math.sin(t * .9 + b * 20) ** 2))


# --- a camera in space ----------------------------------------------------------------------------
class Cam:
    """x east, y north, z up, in feet."""

    def __init__(self, eye, to, fov=50., mid=(W / 2, H / 2), roll=0.):
        self.e = np.array(eye, float)
        d = np.array(to, float) - self.e
        d /= np.linalg.norm(d)
        r = np.cross(d, (0, 0, 1.))
        r /= np.linalg.norm(r)
        u = np.cross(r, d)
        a = math.radians(roll)
        r, u = r * math.cos(a) + u * math.sin(a), u * math.cos(a) - r * math.sin(a)
        self.R, self.f, self.mid = np.array([r, u, d]), H / 2 / math.tan(math.radians(fov) / 2), mid

    def q(self, p):
        return self.R @ (np.asarray(p, float) - self.e)

    def __call__(self, p):
        x, y, z = self.q(p)
        z = max(z, .5)
        return self.mid[0] + self.f * x / z, self.mid[1] - self.f * y / z

    def scale(self, p):
        return self.f / max(.5, self.q(p)[2])

    def poly(self, pts, near=2.):
        q = [self.q(p) for p in pts]
        out = []
        for a, b in zip(q, q[1:] + q[:1]):
            if a[2] >= near:
                out.append(a)
            if (a[2] >= near) != (b[2] >= near):
                k = (near - a[2]) / (b[2] - a[2])
                out.append(a + (b - a) * k)
        return [(self.mid[0] + self.f * x / z, self.mid[1] - self.f * y / z) for x, y, z in out]

    def line(self, pts, near=2.):
        """Runs of a line that lie in front of the camera."""
        runs, now = [], []
        for p in pts:
            q = self.q(p)
            if q[2] >= near:
                now.append((self.mid[0] + self.f * q[0] / q[2], self.mid[1] - self.f * q[1] / q[2]))
            elif now:
                runs.append(now)
                now = []
        return runs + [now] if now else runs

    @property
    def horizon(self):
        d = self.R[2] * 1.
        d[2] = 0
        return self(self.e + d / np.linalg.norm(d) * 1e6)[1]


class Stage:
    """Draws flat shapes in space with the pen of the picture."""

    def __init__(self, f, cam):
        self.f, self.cam, self.p = f, cam, screen(f)

    def poly(self, pts, colour, a=1., edge=INK, w=2.5):
        q = self.cam.poly(pts)
        if len(q) > 2:
            self.p.poly(q, colour, a, edge=edge, ew=w)

    def line(self, pts, colour=INK, w=2.5, a=1., dash=None):
        for run in self.cam.line(pts):
            if len(run) > 1:
                self.p.line(run, colour, w, a, dash=dash)

    def dot(self, q, r, colour, a=1., edge=None, w=2.):
        if self.cam.q(q)[2] > 2:
            x, y = self.cam(q)
            self.p.disc(x, y, r * self.cam.scale(q), colour, a, edge=edge, ew=w)

    def box(self, x0, y0, x1, y1, z0, z1, top, side, dark=None, edge=INK, w=2.5):
        """An upright block, only the sides that face the camera."""
        ex, ey, ez = self.cam.e
        dark = dark or side
        walls = []
        if ex < x0:
            walls.append(([(x0, y0), (x0, y1)], dark))
        if ex > x1:
            walls.append(([(x1, y0), (x1, y1)], dark))
        if ey < y0:
            walls.append(([(x0, y0), (x1, y0)], side))
        if ey > y1:
            walls.append(([(x0, y1), (x1, y1)], side))
        for (a, b), c in walls:
            self.poly([(*a, z0), (*b, z0), (*b, z1), (*a, z1)], c, edge=edge, w=w)
        if ez > z1:
            self.poly([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top, edge=edge, w=w)

    def ocean(self, near=PRUS, far=PALE, t=0., n=120, tone=FOAM, seed=3, reach=60000., a=.7, size=1.):
        """Flat sea to the horizon, with dashes that get finer in the distance."""
        y = max(0, self.cam.horizon)
        c = self.p.c
        g = self.p.shade(0, y, 0, H, [(0, far), (.10, mix_hex(far, near, .5)), (.45, near), (1, mix_hex(near, INK, .25))])
        c.rectangle(0, y, W, H - y)
        c.set_source(g)
        c.fill()
        r = np.random.default_rng(seed)
        for b, d, e in r.random((n, 3)):
            v = d ** 2.
            sy = mix(y + 6, H, v)
            s = 150 * size * (.10 + .9 * v) * (.5 + e)
            x = (b * (W + 2 * s) + t * s * .15) % (W + 2 * s) - s
            self.p.line([(x - s, sy), (x - s * .3, sy - s * .05), (x + s * .35, sy + s * .03), (x + s, sy)], tone, 1 + 3 * v, a * (.35 + .65 * math.sin(t * .8 + b * 20) ** 2))


# --- words ---------------------------------------------------------------------------------------
def big(f, i, text, y=190, size=150, colour=CREAM, sub=None, delay=.1, until=None):
    f.big(i, text, y, size, colour, sub, delay, until)


def note(f, text, x, y, size=46, k=1., colour=INK, back=CREAM, align='c'):
    """A paper slip with words, in picture points."""
    if f.clean or k <= 0:
        return
    s = f.s
    w = s.width(text, size, 'Abril Fatface') + size * .9
    x0 = x - (w / 2 if align == 'c' else 0 if align == 'l' else w)
    s.pill(x0 + 4, y - size * .86 + 5, w, size * 1.42, col(INK)[:3], .35 * k, 5)
    s.pill(x0, y - size * .86, w, size * 1.42, col(back)[:3], k, 5)
    s.text(text, x0 + w / 2, y + size * .20, size, col(colour)[:3], k, outline=0, shadow=False)


def staff(p, x, top, bottom, feet, per, w=14, first=0):
    """The tide staff: red and white, one stripe per foot, numbers belong to the caller. World units are feet when per is 1."""
    q = p.unit
    n0, n1 = int(math.floor(bottom / per)), int(math.ceil(top / per))
    with p.clip([(x - w / 2, bottom), (x + w / 2, bottom), (x + w / 2, top), (x - w / 2, top)]):
        for n in range(n0, n1 + 1):
            p.box(x - w / 2, n * per, x + w / 2, (n + 1) * per, RED if n % 2 == 0 else CREAM)
            if n % 5 == 0:
                p.box(x - w / 2, n * per - per * .08, x + w / 2, n * per + per * .08, INK)
    p.box(x - w / 2, bottom, x + w / 2, top, None, edge=INK, ew=q * 4)
