"""The Gateway Arch, 1963 to 1965: two steel legs grow toward each other and have to meet 630 feet up, with the sun on one of them.

A real place in feet: x runs north, y runs west, z is up. The Arch stands in the plane y = 0 with its legs at x = -299 and +299.
The curve is the one of the real Arch (centre line of the triangular section). Light: a low sun, everything is a silhouette first.
"""
from contextlib import contextmanager
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, W, Art, Pen, cl, col, eo, mix, ss
from kit.mind import curve, figure, mix_hex

ID = 'gateway-arch-two-legs-one-gap'
TOPIC = 'Gateway Arch'
STRUCTURE = 'Gateway Arch'
WORLD = 'Crane at Dawn'
TELLING = 'The race'
KIND = 'arch'
COUNTRY = 'USA'
OPENING = 'two rivals'
ENDING_KIND = 'quiet number'
TITLE = 'The Two Legs of the Gateway Arch Had One Chance to Meet'
ABOUT = ('The Gateway Arch in St. Louis was built as two separate steel legs, 630 feet apart, that had to meet 630 feet up in the air. '
         'On October 28, 1965, the sun had already made one leg five inches longer, so firemen cooled it with hoses while the last piece went in. '
         'The insurers reportedly expected thirteen deaths. Drawings are simplified, and the bending in the sun is drawn larger than it was.')
TAGS = ['Gateway Arch', 'St Louis', 'Engineering History', 'Construction', 'Eero Saarinen']
SOURCES = [
    ('The building year by year: first section 12 February 1963, creeper derricks of 100 tons, strut in June 1965, jacks from 2 1/2 to 8 1/2 feet, 28 October 1965: '
     'hoisting from 9:25, 700 feet of hose, five inches of growth, in place at 11', 'https://www.npshistory.com/publications/jeff/adhi/chap7-1.htm'),
    ('Derricks that climb on tracks up the legs and lift sections of 50 tons', 'https://www.nps.gov/jeff/planyourvisit/creeper-derricks.htm'),
    ('Triangles with sides of 54 feet at the ground and 17 feet at the top, double steel walls', 'https://www.nps.gov/jeff/planyourvisit/materials-and-techniques.htm'),
    ('The legs stood alone without scaffolding, then a steel strut of 60 tons at 530 feet', 'https://www.nps.gov/jeff/planyourvisit/assembly-and-erection.htm'),
    ('Foundations 60 feet deep, half of it in bedrock', 'https://www.nps.gov/jeff/planyourvisit/foundation-depth.htm'),
    ('Measured at night, up to 13 deaths expected, none happened', 'https://time.com/4081892/gateway-arch-builders'),
    ('1/64 inch at the foundations', 'https://www.npr.org/2013/05/21/185767497/excerpt-the-gateway-arch'),
    ('1/64 inch, or the sides would not meet at the top', 'https://engines.egr.uh.edu/episode/2645'),
    ('The crane man on the ground who could not see, the radioman on top, water on the south leg, nobody died',
     'https://www.stlpr.org/arts/2009-10-23/arch-celebrates-44th-anniversary-of-topping-out-day-with-a-meet-the-builders-event'),
]
LINES = [
    ('*North leg. South leg.*|600 feet up,|they have to *meet.*', 'North leg. South leg. Six hundred feet up, they have to meet.', .26),
    ('But the *sun* is on one of them.|And steel *grows* in the sun.', None, .30),
    ('St. Louis, 1963.|They start *630 feet* apart,|and lean toward each other.', 'Saint Louis, nineteen sixty-three. They start six hundred thirty feet apart, and lean toward each other.', .26),
    ('No scaffolding.|Each leg stands *alone,*|on a root *sixty feet* deep.', None, .28),
    ('Every piece is|a hollow steel *triangle.*|The big ones weigh *fifty tons.*', None, .26),
    ('A crane lifts one into place.|Then the crane|*climbs the leg* after it.', None, .28),
    ('At the bottom,|they can be off by a *quarter*|of a penny\'s thickness.', None, .24),
    ('Any more,|and the tops will *miss.*', None, .30),
    ('So they measure after *midnight.*|By day, the sun *bends* the steel.', None, .28),
    ("At 530 feet, they can't|stand *alone* anymore.|A steel *bridge* holds them both.", "At five hundred thirty feet, they can't stand alone anymore. A steel bridge holds them both.", .28),
    ('The insurers expect|*thirteen* men to die.', None, .36),
    ('October 28, 1965.|The gap is *2½ feet.*|The last piece is *eight.*', 'October twenty-eighth, nineteen sixty-five. The gap is two and a half feet. The last piece is eight.', .26),
    ('So *jacks* shove the legs|*six feet* apart.', None, .28),
    ("9:25. Up it goes.|The crane man sits on the ground.|He *can't see* a thing.", "Nine twenty-five. Up it goes. The crane man sits on the ground. He can't see a thing.", .24),
    ('A man on top talks him in,|by *radio.*', None, .26),
    ('But the south leg|has grown *five inches.*|So firemen *hose it down.*', None, .30),
    ("Eleven o'clock.|It *slides in.*", None, .34),
    ('The jacks let go.|The legs lean on each other,|and *lock it tight.*', None, .32),
    ('And the men who died|building it?', None, .30),
    ('*Zero.*', None, .10),
]
ENDING = 1.0
PACE = 1.0
TYPE = dict(family='Anton', edge='#25304d')
CAPTION = dict(family='Fira Sans SemiBold', size=76, colour='#ffffff', strong='#ffd24a', edge='#1b2440', outline=.26, shadow=False, y=1424)
NAVY, GOLD, CORAL, PEACH, WHITE = '#25304d', '#f6b21b', '#f0675c', '#ffd7cf', (1, 1, 1)
UP = (0, 0, 1)


def aim(deg, high):
    """A direction: degrees from north towards west, and height above the horizon."""
    a, h = math.radians(deg), math.radians(high)
    return np.array([math.cos(h) * math.cos(a), math.cos(h) * math.sin(a), math.sin(h)], np.float32)


EAST = aim(-112, 13)                                        # the morning sun stands over Illinois, a little to the south
DAWN = [(-1, '#1f2c4a'), (-.03, '#e58a72'), (.0, '#ffc79c'), (.07, '#ffd9bd'), (.20, '#f9b9a8'), (.42, '#a9b4dc'), (.72, '#6fa9e0'), (1, '#4a86cc')]
DAY = [(-1, '#6d6a5c'), (-.03, '#cfe0ea'), (.0, '#e9f2f6'), (.10, '#c5dff2'), (.35, '#86bdea'), (.7, '#4d94da'), (1, '#2f74c0')]
NIGHT = [(-1, '#070b1c'), (-.03, '#1d2850'), (.0, '#33406e'), (.10, '#253160'), (.4, '#131b40'), (1, '#0a0f28')]
SUNNY = (('#ffb066', 6, .34), ('#ffd28a', 60, .5), ('#fff4d8', 900, 1.6))


# --- a camera in a real place: x, y on the ground, z up ---------------------------------------------
class Cam:
    def __init__(self, eye, to, fov=60., roll=0., mid=(W / 2, H / 2)):
        self.e = np.array(eye, float)
        d = np.array(to, float) - self.e
        d /= np.linalg.norm(d)
        r = np.cross(d, (0, 0, 1.))
        r /= np.linalg.norm(r)
        u, a = np.cross(r, d), math.radians(roll)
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

    def poly(self, pts, near=1.):
        q = (np.asarray(pts, float) - self.e) @ self.R.T
        if q[:, 2].min() < near:                                            # cut at the near plane
            out = []
            for a, b in zip(q, np.roll(q, -1, 0)):
                if a[2] >= near:
                    out.append(a)
                if (a[2] >= near) != (b[2] >= near):
                    out.append(a + (b - a) * (near - a[2]) / (b[2] - a[2]))
            if len(out) < 3:
                return None
            q = np.array(out)
        return np.stack([self.mid[0] + self.f * q[:, 0] / q[:, 2], self.mid[1] - self.f * q[:, 1] / q[:, 2]], 1)

    def rays(self, step):
        """Directions through a coarse grid of picture points."""
        y, x = np.mgrid[0:H:step, 0:W:step].astype(np.float32)
        d = np.stack([(x - self.mid[0]) / self.f, (self.mid[1] - y) / self.f, np.ones_like(x)], -1) @ self.R.astype(np.float32)
        return d / np.linalg.norm(d, axis=-1, keepdims=True)


def hard_hat(p, x, y, h, tone, face=1, lean=0., sit=False):
    """A helmet for a figure() of the same place, height and lean."""
    with p.at(x, y, lean * face, h, sx=h * face):
        u = -.20 if sit else 0
        p.poly(curve([(-.090, .925 + u), (-.082, .985 + u), (-.02, 1.035 + u), (.05, 1.015 + u), (.084, .965 + u), (.088, .925 + u)], 6), tone)
        p.line([(-.02, .930 + u), (.128, .924 + u)], mix_hex(tone, '#2a1c18', .22), .024)


class Bag:
    """Faces, lines and people in space. They are drawn from far to near."""

    def __init__(self, f, cam):
        self.f, self.cam, self.items = f, cam, []

    def _far(self, pts):
        return float(((np.asarray(pts, float) - self.cam.e) @ self.cam.R[2]).mean())

    def face(self, pts, colour, a=1., edge=None, ew=1., bias=0., to=None, back=True):
        """to: a second colour at the side of the last points (a gradient from the first edge to the opposite one)."""
        if not back:
            p = np.asarray(pts[:3], float)
            if np.dot(np.cross(p[1] - p[0], p[2] - p[0]), self.cam.e - p[0]) <= 0:
                return
        self.items.append((self._far(pts) + bias, 'face', (pts, colour, a, edge, ew, to)))

    def line(self, a, b, w, colour, al=1., bias=0., least=1.):
        self.items.append((self._far([a, b]) + bias, 'line', (a, b, w, colour, al, least)))

    def box(self, x0, y0, z0, x1, y1, z1, lit, side, dark, bias=0., edge=None, ew=1.):
        """lit: top, side: the walls that look along x, dark: the walls that look along y."""
        e = self.cam.e
        if e[2] > z1:
            self.face([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], lit, edge=edge, ew=ew, bias=bias - .5)
        elif e[2] < z0:
            self.face([(x0, y0, z0), (x1, y0, z0), (x1, y1, z0), (x0, y1, z0)], dark, edge=edge, ew=ew, bias=bias)
        for seen, x in ((e[0] < x0, x0), (e[0] > x1, x1)):
            if seen:
                self.face([(x, y0, z0), (x, y1, z0), (x, y1, z1), (x, y0, z1)], side, edge=edge, ew=ew, bias=bias)
        for seen, y in ((e[1] < y0, y0), (e[1] > y1, y1)):
            if seen:
                self.face([(x0, y, z0), (x1, y, z0), (x1, y, z1), (x0, y, z1)], dark, edge=edge, ew=ew, bias=bias)

    def man(self, x, y, z, h=5.8, bias=-2., **look):
        self.items.append((self._far([(x, y, z + 3)]) + bias, 'man', (x, y, z, h, look)))

    def call(self, at, fn, bias=0.):
        """fn(pen) draws in feet, y up, facing the camera, at a place in space."""
        self.items.append((self._far([at]) + bias, 'call', (at, fn)))

    def draw(self):
        cam, c = self.cam, self.f._open().c
        for far, kind, v in sorted(self.items, key=lambda i: -i[0]):
            if far < .6 and kind != 'face':
                continue
            if kind == 'face':
                pts, colour, a, edge, ew, to = v
                q = cam.poly(pts)
                if q is None or q[:, 0].max() < -40 or q[:, 0].min() > W + 40 or q[:, 1].max() < -40 or q[:, 1].min() > H + 40:
                    continue
                c.new_path()
                for p in q:
                    c.line_to(*p)
                c.close_path()
                if to is not None and len(q) == 4:
                    m, n = (q[0] + q[1]) / 2, (q[2] + q[3]) / 2
                    g = C.LinearGradient(*m, *n)
                    g.add_color_stop_rgba(0, *col(colour, a))
                    g.add_color_stop_rgba(1, *col(to, a))
                    c.set_source(g)
                else:
                    c.set_source_rgba(*col(colour, a))
                c.fill_preserve()
                c.set_source_rgba(*col(edge if edge is not None else colour, a))
                c.set_line_width(ew if edge is not None else .8)
                c.stroke()
            elif kind == 'line':
                a, b, w, colour, al, least = v
                qa, qb = cam.q(a), cam.q(b)
                if min(qa[2], qb[2]) < 1:
                    continue
                c.set_line_cap(C.LINE_CAP_ROUND)
                c.set_source_rgba(*col(colour, al))
                c.set_line_width(max(least, w * cam.f / far))
                c.move_to(*cam(a))
                c.line_to(*cam(b))
                c.stroke()
            else:
                at = v[0] if kind == 'call' else v[:3]
                (sx, sy), s = cam(at), cam.scale(at)
                c.save()
                c.translate(sx, sy)
                c.scale(s, -s)
                if kind == 'call':
                    v[1](Pen(c))
                else:
                    look = dict(v[4])
                    tone = look.pop('helmet', None)
                    figure(Pen(c), 0, 0, v[3], **look)
                    if tone:
                        hard_hat(Pen(c), 0, 0, v[3], tone, look.get('face', 1), look.get('lean', 0.), look.get('sit', False))
                c.restore()


def sky_grid(cam, stops, sun=None, glow=(), step=12):
    """The sky in every direction: stops are (height of the ray -1..1, colour). glow: (colour, sharpness, strength) around the sun."""
    d = cam.rays(step)
    hs, cs = [s[0] for s in stops], np.array([col(s[1])[2::-1] for s in stops])
    a = np.stack([np.interp(d[..., 2], hs, cs[:, k]) for k in range(3)], -1)
    if sun is not None:
        k = np.clip(d @ np.asarray(sun, np.float32), 0, 1)
        for colour, sharp, strength in glow:                                # the wide light is mixed in, the disc is added
            g = (k ** sharp * strength)[..., None]
            a = a + g * np.array(col(colour)[2::-1]) if strength > 1 else a * (1 - g) + g * np.array(col(colour)[2::-1])
    return np.clip(a, 0, 1.2).astype(np.float32)


def dome(f, cam, stops, sun=None, glow=()):
    a = cv2.resize(sky_grid(cam, stops, sun, glow), (W, H), interpolation=cv2.INTER_CUBIC) * 255
    f.img = np.clip(a + grit()[..., None], 0, 255).astype(np.uint8)


@functools.lru_cache(None)
def grit():
    return np.random.default_rng(4).uniform(-1.4, 1.4, (H, W)).astype(np.float32)


@functools.lru_cache(None)
def waves_tex():
    r, out = np.random.default_rng(9), np.zeros((512, 512), np.float32)
    for k, g in ((8, .5), (16, .7), (32, .8), (64, .8), (128, .6)):
        n = r.normal(size=(k, k)).astype(np.float32)
        n = np.pad(n, 2, mode='wrap')
        m = 512 // k
        out += cv2.resize(n, None, fx=m, fy=m, interpolation=cv2.INTER_CUBIC)[2 * m:2 * m + 512, 2 * m:2 * m + 512] * g
    return out / np.abs(out).max()


def land(f, cam, tex, box, haze, far, water=None, sky=None, t=0., z=0., wave=90., glint=None, step=2):
    """A map (BGR, north up) lying flat at height z, seen by the camera. The alpha channel says where water mirrors the sky."""
    f._bake()
    d = cam.rays(step)
    down = np.minimum(d[..., 2], -1e-4)
    k = (z - cam.e[2]) / down
    hit = np.clip(-d[..., 2] * cam.f / step * .7, 0, 1)
    x, y = cam.e[0] + k * d[..., 0], cam.e[1] + k * d[..., 1]
    x0, y0, x1, y1 = box
    h, w = tex.shape[:2]
    u, v = ((x - x0) / (x1 - x0) * w).astype(np.float32), ((y1 - y) / (y1 - y0) * h).astype(np.float32)
    a = cv2.remap(tex, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255
    img = a[..., :3]
    if water is not None:
        m = a[..., 3:]
        q = lambda s, sx, sy: cv2.remap(waves_tex(), ((x * s + t * sx) % 511).astype(np.float32), ((y * s + t * sy) % 511).astype(np.float32), cv2.INTER_LINEAR)
        near = np.clip(1 - k / (wave * 40), 0, 1)
        r = (q(512 / wave, 16, 9) * near + q(512 / wave / 5, 9, -7) * .8)
        e = np.clip(-d[..., 2] + r * .10, 0, 1)
        hs, cs = [s[0] for s in sky], np.array([col(s[1])[2::-1] for s in sky])
        mirror = np.stack([np.interp(e, hs, cs[:, n]) for n in range(3)], -1)
        show = np.clip(1.05 - 1.1 * np.abs(d[..., 2:]), .22, .92)
        wet = np.array(col(water)[2::-1]) * (1 + .35 * r[..., None]) * (1 - show) + mirror * show
        if glint is not None:
            sun, colour, strength = glint
            n = np.stack([r * .16, q(512 / wave, -11, 13) * .16, np.ones_like(r)], -1)
            o = d - 2 * (d * n).sum(-1, keepdims=True) * n / (n * n).sum(-1, keepdims=True)
            g = np.clip((o @ np.asarray(sun, np.float32)) / np.linalg.norm(o, axis=-1), 0, 1) ** 60 * strength
            wet = wet + g[..., None] * np.array(col(colour)[2::-1])
        img = img * (1 - m) + wet * m
    fog = (1 - np.exp(-np.maximum(k, 0) / far))[..., None]
    img = img * (1 - fog) + np.array(col(haze)[2::-1]) * fog
    img = cv2.resize(np.clip(img, 0, 1).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    hit = cv2.resize(hit.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    f.img = np.clip(f.img * (1 - hit) + img * 255 * hit, 0, 255).astype(np.uint8)


@contextmanager
def paper(f):
    """Draw straight in picture points, y down."""
    yield Pen(f._open().c)


def wind(f, i, n=3):
    """How far line i has come, 0..1."""
    a, b = f.q[i]
    return cl((f.t - a) / (b - a + .2))


# --- the curve of the Arch ---------------------------------------------------------------------------
def _stations(n=71):
    x = np.linspace(299.2239, 0, 4000)
    z = 693.8597 - 68.7672 * np.cosh(.0100333 * x)
    s = np.concatenate([[0], np.cumsum(np.hypot(np.diff(x), np.diff(z)))])
    at = np.linspace(0, s[-1], n + 1)
    return np.interp(at, s, x), np.interp(at, s, z)


XS, ZS = _stations()


def ring(x, z=None, swell=0.):
    """The three corners of the section at x: outer east, outer west, inner edge. Also the centre and the outward direction."""
    a = abs(x)
    z = 693.8597 - 68.7672 * math.cosh(.0100333 * a) if z is None else z
    slope = .68996 * math.sinh(.0100333 * a)
    n = np.array([slope, 0, 1.]) / math.hypot(slope, 1)
    s = math.sqrt(4 / math.sqrt(3) * (125.1406 + 1137.5245 * (625.0925 - z) / 625.0925)) + swell
    if x < 0:
        n = n * (-1, 1, 1)
    o = np.array([x, 0, z])
    return o + n * s / (2 * math.sqrt(3)) + (0, -s / 2, 0), o + n * s / (2 * math.sqrt(3)) + (0, s / 2, 0), o - n * s / math.sqrt(3), o, n, s


def shine(n, view, sun, sky, warm='#ffdca8', power=14, gain=.62):
    """Satin steel: what the face mirrors, soft."""
    r = view - 2 * np.dot(view, n) * n
    hs = [s[0] for s in sky]
    c = np.array([np.interp(r[2] * .92 + .06, hs, [col(s[1])[k] for s in sky]) for k in range(3)])
    g = max(0., float(np.dot(r, sun))) ** power * gain + .22 * max(0., float(np.dot(n, sun)))
    c = c * .62 + np.array([.64, .68, .76]) * .20 + np.array(col(warm)[:3]) * g
    return np.clip(c, 0, 1)


R_ = np.random.default_rng(6).normal(size=(2, 90, 3)) * .022


def leg(bag, side, top=71., sky=DAWN, sun=EAST, dim=1., heat=0., push=0., edge='#4a5068', shift=0., cap=True, hot='#ff5a36', lean=0., veer=0.):
    """One leg up to station `top`. push moves it away from the gap (feet, full at the top), heat colours it, lean bends it over."""
    cam, done = bag.cam, int(top)
    def place(k):
        x, z = float(np.interp(k, range(72), XS)), float(np.interp(k, range(72), ZS))
        a, b, c, o, n, s = ring(x * side, z)
        d = np.array([(push * side) * (z / 625) ** 2 + shift + lean * (z / 625) ** 2, veer * (z / 625) ** 3, 0])
        return a + d, b + d, c + d, o + d, n, s
    ks = [*range(done + 1)] + ([top] if top - done > .02 else [])
    rows = [place(k) for k in ks]
    for j, (u, v) in enumerate(zip(rows, rows[1:])):
        view = (u[3] + v[3]) / 2 - cam.e
        view /= np.linalg.norm(view)
        out = (u[4] + v[4]) / 2
        out /= np.linalg.norm(out)
        for m, (p, q, n) in enumerate(((0, 1, out), (0, 2, -out * .5 + np.array([0, -.866, 0])), (1, 2, -out * .5 + np.array([0, .866, 0])))):
            if np.dot(n, view) >= 0:
                continue
            tone = shine(n, view, sun, sky) * dim * (1 + R_[int(side > 0), j % 90, m])
            tone = np.clip(tone, 0, 1)
            if heat:
                tone = tone * (1 - .62 * heat) + np.array(col(hot)[:3]) * .62 * heat
            inner = tone * (.80 if m else 1.)
            pts = (u[p], v[p], v[q], u[q])
            bag.face(pts, tuple(tone), to=tuple(inner) if m else None, edge=tuple(tone * .74), ew=max(.7, .16 * cam.scale(u[3])))
    if cap:
        a, b, c, o, n, s = rows[-1]
        t = rows[-1][3] - rows[-2][3]
        t /= np.linalg.norm(t)
        if np.dot(cam.e - o, t) > 0:
            bag.face((a, b, c), (.16, .15, .20), bias=-.3, edge=(.93, .93, .96), ew=max(1.5, .8 * cam.scale(o)))
            g = (a + b + c) / 3
            bag.face([g + (p - g) * .80 for p in (a, b, c)], (.07, .07, .11), bias=-.5, edge=(.72, .58, .42), ew=max(1., .5 * cam.scale(o)))
    return rows[-1]


def creeper(bag, side, top, push=0., boom=46., load=None, tone=('#e8862a', '#b85a1c', '#7c3412'), dim=1., swing=0.):
    """The crane that climbs the back of the leg on two rails."""
    k = max(0., top - 8)
    x, z = float(np.interp(k, range(72), XS)), float(np.interp(k, range(72), ZS))
    a, b, c, o, n, s = ring(x * side, z)
    o = o + np.array([push * side * (z / 625) ** 2, 0, 0])
    tone = [tuple(v * dim for v in col(t)[:3]) for t in tone]
    back = o + n * s / (2 * math.sqrt(3))
    low = ring(float(np.interp(max(0, k - 5), range(72), XS)) * side)
    low = low[3] + low[4] * low[5] / (2 * math.sqrt(3)) + (push * side * (z / 625) ** 2, 0, 0)
    p = back + np.array([side * 17., 0, 5])
    x0, x1 = sorted((p[0] - side * 15, p[0] + side * 15))
    for y in (-8, 8):                                                                       # legs that keep the platform level
        bag.line(low + (0, y, 0), (p[0] + side * 13, y * 1.8, p[2] - 2), 1.5, tone[1])
        bag.line(back + (0, y, 0), (p[0] - side * 10, y * 1.8, p[2] - 2), 1.5, tone[1])
        bag.line(low + (0, y, 0), (p[0] - side * 10, y * 1.8, p[2] - 2), 1., tone[2])
    bag.box(x0, -18, p[2] - 3, x1, 18, p[2], *tone)
    for y in (-18, 18):                                                                     # hand rails
        bag.line((x0, y, p[2] + 4), (x1, y, p[2] + 4), .35, tone[0], bias=-1)
        for q in np.linspace(x0, x1, 6):
            bag.line((q, y, p[2]), (q, y, p[2] + 4), .3, tone[0], bias=-1)
    sx = sorted((p[0] + side * 4, p[0] + side * 13))
    bag.box(sx[0], 4, p[2], sx[1], 15, p[2] + 9, *[tuple(v * dim for v in col(t)[:3]) for t in ('#d9d2c6', '#a79e94', '#7d7470')], bias=-1)
    root, head = np.array([p[0] - side * 6, 0, p[2] + 1]), np.array([p[0] + side * 4, 0, p[2] + 34])
    for y in (-9, 9):
        bag.line((p[0] + side * 12, y, p[2]), head, 1.2, tone[1], bias=-1)
        bag.line(root + (0, y * .6, 0), head, 1.2, tone[0], bias=-1)
    tip = root + np.array([-side * boom * math.cos(.95 - swing), 0, boom * math.sin(.95 - swing)])
    side_ = np.array([0, 2.2, 0])
    for q in (-1, 1):                                                                       # lattice boom
        bag.line(root + side_ * q, tip + side_ * q * .4, .8, tone[0], bias=-2)
        bag.line(root + side_ * q + (side * -2, 0, 3), tip, .7, tone[1], bias=-2)
    for j in range(9):
        u, v = j / 9, (j + .5) / 9
        bag.line(root + (tip - root) * u + side_ * (1 if j % 2 else -1) * (1 - .6 * u), root + (tip - root) * v + side_ * (-1 if j % 2 else 1) * (1 - .6 * v), .45, tone[1], bias=-2)
    bag.line(head, tip, .35, '#2a2430', bias=-2)
    if load is not None:
        bag.line(tip, load, .35, '#2a2430', bias=-2)
    return p, tip


def strut(bag, z=530., k=1., dim=1.):
    """The steel bridge between the legs. k: how far it has been lifted."""
    x = math.acosh((693.8597 - 530) / 68.7672) / .0100333 - 12
    z = mix(20., z, k)
    c1, c2 = [tuple(v * dim for v in col(t)[:3]) for t in ('#d8553c', '#8f3226')]
    n = 12
    for y in (-18, 18):
        for dz in (-7, 7):
            bag.line((-x, y, z + dz), (x, y, z + dz), 2.0, c1)
        for j in range(n):
            a, b = -x + 2 * x * j / n, -x + 2 * x * (j + 1) / n
            bag.line((a, y, z - 7 if j % 2 else z + 7), (b, y, z + 7 if j % 2 else z - 7), 1.1, c1 if y < 0 else c2)
            bag.line((a, y, z - 7), (a, y, z + 7), .9, c2)
    for j in range(n + 1):
        a = -x + 2 * x * j / n
        bag.line((a, -18, z - 7), (a, 18, z - 7), .9, c2)
        if j < n:
            bag.line((a, -18, z - 7), (a + 2 * x / n, 18, z - 7), .7, c2)
    return x


def wedge(bag, x, y, z, turn=0., sky=DAWN, sun=EAST, half=4., ropes=None, dim=1., heat=0.):
    """The last piece: eight feet of hollow steel triangle, flat side up."""
    s = 17.
    ca, sa = math.cos(turn), math.sin(turn)
    go = lambda u, v, w: np.array([x + u * ca - v * sa, y + u * sa + v * ca, z + w])
    hi, lo = s / (2 * math.sqrt(3)), -s / math.sqrt(3)
    cam = bag.cam
    ends = [[go(e, -s / 2, hi), go(e, s / 2, hi), go(e, 0, lo)] for e in (-half, half)]
    for p, q, n in ((0, 1, go(0, 0, 1) - go(0, 0, 0)), (0, 2, go(0, -.866, -.5) - go(0, 0, 0)), (1, 2, go(0, .866, -.5) - go(0, 0, 0))):
        view = np.array([x, y, z]) - cam.e
        view /= np.linalg.norm(view)
        if np.dot(view, n) < 0:
            tone = shine(n, view, sun, sky) * dim
            pts = (ends[0][p], ends[1][p], ends[1][q], ends[0][q])
            bag.face(pts, tuple(tone), to=tuple(tone * .8), edge=tuple(tone * .6), ew=max(1, .18 * cam.scale((x, y, z))), bias=-2)
    for e, t in zip(ends, (-1, 1)):
        if np.dot(cam.e - e[0], go(t, 0, 0) - go(0, 0, 0)) > 0:
            g = sum(e) / 3
            bag.face(e, (.20, .19, .25), edge=(.95, .95, .98), ew=max(2, .7 * cam.scale((x, y, z))), bias=-2.4)
            bag.face([g + (p - g) * .78 for p in e], (.08, .08, .12), edge=(.75, .6, .42), ew=max(1, .4 * cam.scale((x, y, z))), bias=-2.6)
    if ropes is not None:
        for e in ends:
            for p in e[:2]:
                bag.line(p, ropes, .3, '#2a2430', bias=-2)


# --- St. Louis ----------------------------------------------------------------------------------------
BOX = (-3600, -3600, 3600, 3600)


@functools.lru_cache(None)
def city_map():
    """Seen from straight above: the river in the east, the cleared park, the grid of the city in the west. The last channel is the water."""
    def ground(p):
        r = np.random.default_rng(2)
        p.box(*BOX, '#7a7458')
        p.box(-3600, -3600, 3600, -2200, '#6f7a52')
        for _ in range(260):
            x, y = r.uniform(-3600, 3600), r.uniform(-3600, -2260)
            p.box(x, y, x + r.uniform(60, 300), y + r.uniform(40, 160), ['#8a8a5e', '#5d6b45', '#94855e', '#7c7f63'][r.integers(4)], .7)
        p.box(-3600, -2230, 3600, -2200, '#c9b68f')
        p.box(-3600, -610, 3600, -500, '#b9a68c')                                            # the levee
        for x in np.arange(-3600, 3600, 26):
            p.line([(x, -610), (x, -500)], '#9c8a74', 4, .5)
        p.box(-3600, 690, 3600, 3600, '#57525a')
        p.box(-1700, -500, 1700, 690, '#a98a62')                                            # the bare site
        for _ in range(420):
            x, y = r.uniform(-1700, 1700), r.uniform(-490, 680)
            p.disc(x, y, r.uniform(10, 60), ['#8f7350', '#bd9e72', '#7e8a52', '#99805a'][r.integers(4)], .35, squash=.6)
        for a in (-330, 330):
            p.line(curve([(a, -480), (a * .7, -120), (a * .45, 200), (a * .2, 690)], 12, False), '#d2b88c', 26, .8)
        for x in np.arange(-3600, 3600, 350):
            for y in np.arange(760, 3600, 350):
                if abs(x + 145) < 170:
                    p.box(x, y, x + 290, y + 290, '#6d8254')
                    continue
                p.box(x, y, x + 290, y + 290, ['#7d7074', '#867a78', '#746a72'][r.integers(3)])
        for y in np.arange(735, 3600, 350):
            p.line([(-3600, y), (3600, y)], '#8d8890', 5, .6, dash=[40, 40])
    def water(p):
        p.poly(curve([(-3700, -2220), (-1500, -2190), (800, -2170), (3700, -2230)], 8, False) + curve([(3700, -600), (1200, -622), (-900, -606), (-3700, -640)], 8, False), '#ffffff')
    a = Art(*BOX, .28, ground, grain=.10).levels[0]
    b = Art(*BOX, .28, water).levels[0]
    out = a.copy()
    out[..., 3] = b[..., 3]
    return out


@functools.lru_cache(None)
def houses():
    r, out = np.random.default_rng(8), []
    for x in np.arange(-3300, 3300, 350):
        for y in np.arange(760, 3000, 350):
            if abs(x + 145) < 170:
                continue
            for dx, dy in ((0, 0), (150, 0), (0, 150), (150, 150)):
                if r.random() < .84:
                    h = float(r.choice([40, 55, 70, 90, 130, 180, 260, 330], p=[.2, .2, .18, .14, .12, .09, .05, .02]))
                    w, d = r.uniform(95, 135), r.uniform(95, 135)
                    k = r.integers(5)
                    out.append((x + dx + 5, y + dy + 5, x + dx + 5 + w, y + dy + 5 + d, h, int(k)))
    return out


BRICKS = [('#a8776a', '#8a4f44', '#6e3d38'), ('#b9a595', '#9a8274', '#75625a'), ('#a59a9c', '#857a80', '#625862'), ('#c0a07a', '#a07a58', '#785640'), ('#8f8a98', '#6e6a7c', '#4f4a60')]


def town(bag, dim=1., far=2600., tint=None):
    """The blocks behind the park, and the white courthouse with the green dome on the axis."""
    e = bag.cam.e
    for x0, y0, x1, y1, h, k in houses():
        if math.hypot(x0 - e[0], y0 - e[1]) > far or bag.cam.q((x0, y0, h))[2] < 5:
            continue
        tone = [mix_hex(t, tint[0], tint[1]) if tint else col(t)[:3] for t in BRICKS[k]]
        bag.box(x0, y0, 0, x1, y1, h, *[tuple(v * dim for v in t) for t in tone])
    white = [tuple(v * dim for v in col(t)[:3]) for t in ('#efe6d8', '#cfc2b4', '#e2d6c6')]
    if bag.cam.q((0, 1270, 60))[2] > 5:
        bag.box(-110, 1200, 0, 110, 1330, 62, *white)
        bag.box(-50, 1160, 0, 50, 1400, 62, *white)
        bag.box(-34, 1232, 62, 34, 1300, 100, *white, bias=-20)
        def cupola(p):
            p.box(-30, 0, 30, 26, white[2])
            for q in np.arange(-26, 30, 8):
                p.box(q - 1.6, 2, q + 1.6, 22, tuple(v * dim for v in col('#8f8478')[:3]))
            p.poly(curve([(-32, 26), (-27, 46), (-14, 60), (0, 65), (14, 60), (27, 46), (32, 26)], 8, False), tuple(v * dim for v in col('#6fa08c')[:3]))
            p.box(-6, 62, 6, 76, white[2])
            p.line([(0, 76), (0, 92)], tuple(v * dim for v in col('#8f8478')[:3]), 1.6)
        bag.call((0, 1230, 100), cupola, bias=-40)


def place(f, cam, sky=DAWN, sun=EAST, glow=SUNNY, haze='#f2b9a0', water='#35506f', dim=1., far=3800., buildings=True, glint=('#ffcf8a', 1.5), tint=None, reach=2600.):
    """Sky, river, park and town around the Arch. Returns the bag for everything that stands there."""
    dome(f, cam, sky, sun, glow)
    tex = city_map() if dim == 1 else dark_map(dim)
    land(f, cam, tex, BOX, haze, far, water=water, sky=sky, t=f.t, wave=150., glint=(sun, *glint) if glint else None)
    bag = Bag(f, cam)
    if buildings:
        town(bag, dim, tint=tint, far=reach)
    return bag


@functools.lru_cache(3)
def dark_map(dim):
    a = city_map().copy()
    a[..., :3] = (a[..., :3] * np.float32([min(1, dim * 1.5), dim * 1.05, dim])).astype(np.uint8)
    return a


def crowd(bag, x0, x1, y0, y1, n, t, seed=3, dark=None, h=5.6):
    r = np.random.default_rng(seed)
    for x, y, a, b in r.random((n, 4)):
        tops = ['#5d6f9a', '#a4483c', '#3d5148', '#c9a24a', '#6b4a62', '#8c9aa8']
        up = max(0, math.sin(t * 2.2 + a * 20)) * 30
        look = dict(top=dark or tops[int(a * 6)], legs=dark or '#2b2a3a', skin=dark or '#d8a78c', hair=dark or '#3a2a22', face=1 if b > .5 else -1,
                    hat=(dark or '#e9dcc0') if b > .7 else None, arms=((40 + up, 60 + up) if a > .72 else (-82, -76), (-98, -104)), dress=b < .35, long_hair=b < .35)
        bag.man(mix(x0, x1, x), mix(y0, y1, y), 0, h * (.92 + .16 * a), **look)


def yard(bag, t, seed=4, x0=-330, x1=330, y0=-420, y1=-60, n=26):
    """What lies about on the site: steel, timber, sheds, trucks that drive."""
    r = np.random.default_rng(seed)
    for k in range(n):
        x, y, q = r.uniform(x0, x1), r.uniform(y0, y1), r.integers(4)
        if abs(abs(x) - 299) < 44 and abs(y) < 60 or bag.cam.q((x, y, 2))[2] < 24:
            continue
        if q == 0:
            for m in range(3):
                bag.box(x, y + 3 * m, 0, x + 26, y + 3 * m + 2.2, 2.2, '#dfe3ea', '#a9adbd', '#7f8398')
        elif q == 1:
            bag.box(x, y, 0, x + 16, y + 9, 4, '#d9b27a', '#b0854e', '#8a6238')
            bag.box(x + 3, y + 2, 4, x + 15, y + 8, 7, '#e2bd86', '#b88d54', '#926a3e')
        elif q == 2:
            bag.box(x, y, 0, x + 18, y + 10, 9, '#8fa0b4', '#c9d2dc', '#a2aebd')
        else:
            bag.box(x, y, 0, x + 8, y + 8, 5, '#d5563c', '#a83e2a', '#822c20')
    for k in range(4):
        d = 1 if k % 2 else -1
        x, y = ((t * 22 * d + 190 * k) % 720) - 360, y0 + (y1 - y0) * (.2 + .22 * k)
        if abs(abs(x) - 299) < 44 and abs(y) < 60 or bag.cam.q((x, y, 2))[2] < 24:
            continue
        tone = [('#e8b02e', '#b88618', '#8a6210'), ('#d5563c', '#a83e2a', '#822c20'), ('#4f86c4', '#3a659a', '#2a4a74'), ('#e8e2d6', '#b9b2a4', '#8d8678')][k]
        bag.box(x - 11, y - 4, 2, x + 6, y + 4, 9, *tone)
        bag.box(x + 7, y - 4, 2, x + 13, y + 4, 8, *tone, bias=-.5)
        for w in (-8, 9):
            bag.box(x + w - 2, y - 4.6, 0, x + w + 2, y + 4.6, 3.6, '#2a2632', '#22202a', '#1a1822', bias=-.6)


def mirror(f, y0, k=.4, top=None):
    """The picture above the line y0 (screen) lies upside down on the water below it."""
    f._bake()
    y0 = int(y0)
    n = min(H - y0, y0)
    if n < 8:
        return
    y = np.arange(n, dtype=np.float32)
    shift = (2 + y * .03) * np.sin(y * .22 - f.t * 5) + (1 + y * .02) * np.sin(y * .071 + f.t * 3)
    mx = np.repeat(np.arange(W, dtype=np.float32)[None], n, 0) + shift[:, None]
    my = np.repeat((y0 - 1 - y)[:, None], W, 1)
    up = cv2.remap(f.img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    a = (k * np.clip(1 - y / n * .7, 0, 1) * np.clip(y / 14, 0, 1))[:, None, None]
    f.img[y0:y0 + n] = (f.img[y0:y0 + n] * (1 - a) + up * a).astype(np.uint8)


HARD = ['#f4d23c', '#ffffff', '#f4d23c', '#e8603c']


def hand(bag, x, y, z, n=0, t=0., arms=None, face=1, bias=-3., step=0., lean=0., dark=None):
    """A man at work, with a helmet."""
    tops = ['#3f5f8c', '#a8452f', '#58684a', '#7d5a3c', '#3d4a63']
    a = 12 * math.sin(t * 2.3 + n)
    bag.man(x, y, z, 5.9, bias=bias, top=dark or tops[n % 5], legs=dark or '#2c3350', skin=dark or '#c98f70', hair=dark or '#2a1c18', helmet=dark or HARD[n % 4], face=face,
            arms=arms or ((-50 + a, -10 + a), (-75 - a, -40)), step=step, lean=lean)


# === the story ========================================================================================
def at(f, i, u, span=.4):
    """0..1, eased, from the moment when the share u of line i has been spoken."""
    a, b = f.q[i]
    return ss((f.t - a - u * (b - a)) / span)


def title(f, i, text, y=330, size=200, colour=WHITE, delay=.05, until=None, sub=None):
    f.big(i, text, y=y, size=size, colour=colour, delay=delay, until=until, sub=sub)


def s0(f, i=0, still=False):
    """Between the legs: they close above us, and a piece hangs in the gap."""
    t, u = f.t, wind(f, 0)
    cam = Cam((mix(26, 6, u), mix(338, 304, u), 9), (0, 0, mix(300, 318, u)), 103, roll=1.2 * math.sin(t * .8))
    sun = aim(-91.5, 62.5)
    b = place(f, cam, sun=sun, glow=(('#ffb57a', 6, .66), ('#ffe2a8', 50, .75), ('#fffbe8', 700, 1.6)), reach=100, glint=('#ffcf8a', .5), haze='#f7b99a')
    leg(b, -1, 65.2, sun=sun, heat=.34 + .1 * math.sin(t * 3), cap=True)
    leg(b, 1, 65.2, sun=sun)
    for s in (-1, 1):
        creeper(b, s, 61.5, boom=70)
    z = 640 + 5 * math.sin(t * 1.3)
    wedge(b, 4 * math.sin(t * 1.7), 0, z, turn=.3 * math.sin(t * 1.1), half=15, ropes=(0, 0, z + 34), sun=sun)
    b.line((0, 0, z + 34), (46, 0, 668), .8, '#2a2430')
    b.line((0, 0, z + 34), (-46, 0, 668), .8, '#2a2430')
    yard(b, t, 6, -330, 330, 40, 190, 16)
    crowd(b, -150, 150, 222, 290, 60, t, dark='#2a2140')
    b.draw()
    f.bloom(.42, 205)


def s1(f, i):
    """High above the south leg: the sun pours over it and it gets longer."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(-46, -30, u), mix(-62, -46, u), mix(676, 668, u)), (mix(-4, 1, u), 6, 612), 74, roll=-4)
    sun = aim(-128, 24)
    b = place(f, cam, sun=sun, glow=SUNNY, haze='#eec4b4', far=5200)
    k = at(f, i, .55, 1.6)
    leg(b, 1, 69.6, sun=sun)
    leg(b, -1, 69.6 + .22 * k, sun=sun, heat=.15 + .6 * k)
    for x in (-52, -38):
        hand(b, x, 3, 693.86 - 68.77 * math.cosh(.0100333 * x) + 5, int(-x), t, face=1)
    hand(b, 14, 0, 629.5, 2, t, face=-1, arms=((60, 80), (-80, -60)))
    b.draw()
    f.bloom(.45, 200)
    p = ring(-9 + 2.4 * k)[0]
    x, y = cam(p)
    if k > .05 and not f.clean:
        f.arrow_ = None
        px = lambda q: ((q[0] - W / 2) / f.z + f.cx, f.cy - (q[1] - f.mid) / f.z)
        f.arrow(px((x - 190, y + 190)), px((x + 10 + 60 * k, y + 190)), '#ff5a36', 16, k)
        f.s.text('+ 5 INCHES', x - 90, y + 320, 92, col('#ffffff')[:3], k, outline=.16, edge=col('#a82a1a')[:3])


def s2(f, i):
    """Three years in five seconds: the legs grow out of the ground."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(-120, 40, u), mix(-900, -780, u), mix(160, 120, u)), (0, 0, mix(250, 285, u)), 62)
    a = f.since(i)
    swing = (a * .55) % 1                                                                    # days fly by
    sun = aim(-170 + 160 * swing, 8 + 42 * math.sin(math.pi * swing))
    day = math.sin(math.pi * swing) ** .6
    sky = [(h, mix_hex(c, d, day)) for (h, c), (_, d) in zip(DAWN, [(-1, '#6d6a5c'), (0, '#cfe0ea'), (0, '#e9f2f6'), (0, '#c5dff2'), (0, '#a5cdee'), (0, '#86bdea'), (0, '#4d94da'), (0, '#2f74c0')])]
    b = place(f, cam, sky, sun, SUNNY, haze=mix_hex('#f2b9a0', '#dce8ec', day), reach=2400)
    for s, d in ((-1, 0), (1, .6)):
        top = 2 + 60 * eo(cl((a - d * .4) / 4.6))
        leg(b, s, top, sky, sun)
        creeper(b, s, top, boom=52, load=None if top < 8 else ring(float(np.interp(top, range(72), XS)) * s)[3] + (-s * 14, 0, 46 - 22 * ((a * 1.6 + d) % 1)))
    yard(b, t, 4, -420, 420, -660, -80, 40)
    b.draw()
    f.bloom(.35, 205)
    title(f, i, '630 FEET', 300, 210)


@functools.lru_cache(None)
def rock_art():
    """Earth and limestone under one foot of the Arch, cut open."""
    def paint(p):
        r = np.random.default_rng(5)
        p.box(-90, -130, 90, 0, p.shade(0, 0, 0, -130, [(0, '#8a6a46'), (.22, '#6e5038'), (.24, '#b9a98e'), (1, '#8b7c68')]))
        for y in np.arange(-34, -130, -8.5):
            pts = curve([(x, y + r.normal() * 1.1) for x in np.arange(-95, 100, 19)], 6, False)
            p.line(pts, '#6f6252', .8, .8)
            p.line([(x, y_ - .8) for x, y_ in pts], '#d8caae', .5, .5)
            for x in np.arange(-90, 90, r.uniform(16, 30)):
                x += r.uniform(-5, 5)
                p.line([(x, y), (x + r.normal() * 1.5, y - 8.5)], '#6f6252', .5, .6)
        for _ in range(420):
            x, y = r.uniform(-90, 90), r.uniform(-29, -1)
            p.disc(x, y, r.uniform(.4, 1.8), ['#5b4230', '#a58660', '#c9b28a'][r.integers(3)], .8, squash=.7)
    return Art(-90, -130, 90, 0, 11, paint, grain=.10)


def s3(f, i):
    """One leg, cut open at its root."""
    t, u = f.t, wind(f, i)
    down = at(f, i, .36, 1.3)
    f.view(mix(8, 2, u), mix(62, -18, down), mix(8.4, 9.6, down), mid=900, turn=0)
    f.sky([(-5, '#ffd0a6'), (30, '#ffc0a4'), (110, '#a9b4dc'), (190, '#6fa9e0')])
    f.s.glow(860, f.px(0, 24)[1], 900, (1, .74, .42), .8)
    with f.world() as p:
        for x, h in ((-86, 20), (-70, 32), (-52, 16), (44, 26), (62, 40), (80, 22)):
            p.box(x, 0, x + 17, h, '#8a7f9a', .55)
    f.art(rock_art())
    with f.world() as p:
        k = at(f, i, .5, 1.0)
        pit = [(-34, 0), (34, 0), (34, -60), (-34, -60)]
        p.poly(pit, p.shade(-34, 0, 34, 0, [(0, '#cfc8be'), (.5, '#e9e3d8'), (1, '#aaa296')]))
        for y in np.arange(-5, -60, -5):
            p.line([(-34, y), (34, y)], '#a69d90', .3, .7)
        for x in np.arange(-30, 31, 6.6):                                                    # steel tendons
            p.line([(x, 12), (x, mix(0, -56, k))], '#c7452e', .9)
            p.disc(x, mix(0, -56, k), 1.1, '#8c2a1c')
        lean = lambda x, y: (x + .10 * y + .0006 * y * y, y)
        left, right = [lean(-27 + .012 * y, y) for y in range(0, 190, 5)], [lean(27 - .05 * y, y) for y in range(0, 190, 5)]
        p.poly(left + right[::-1], p.shade(-27, 0, 34, 0, [(0, '#8fa0c4'), (.35, '#f0eef4'), (.7, '#cdb7bd'), (1, '#8d8fae')]), edge='#4a5068', ew=.3)
        for y in range(0, 190, 12):
            a, b = lean(-27 + .012 * y, y), lean(27 - .05 * y, y)
            p.line([a, b], '#5d6484', .35, .8)
        q = .0                                                                                # a window cut into the wall: steel, concrete, steel
        a, b, c, d = lean(-24, 14), lean(18, 14), lean(18, 44), lean(-24, 44)
        p.poly([a, b, c, d], '#3a3444', edge='#22202e', ew=.5)
        p.poly([a, lean(-17, 14), lean(-17, 44), d], '#c4beb4')
        p.poly([lean(11, 14), b, c, lean(11, 44)], '#b3aca2')
        for x in np.arange(-22, -17, 2.2):
            p.line([lean(x, 14), lean(x, 44)], '#c7452e', .5)
        for x in np.arange(13, 18, 2.2):
            p.line([lean(x, 14), lean(x, 44)], '#c7452e', .5)
        for n in range(9):
            y = 15 + 3.1 * n
            p.line([lean(-10, y), lean(4, y + 2.4 * (1 if n % 2 else -1) + 1)], '#8d8fae', .5)
        for n, (x, face) in enumerate(((-44, 1), (-53, 1), (47, -1))):
            figure(p, x, 0, 5.8, top=['#3f5f8c', '#a8452f', '#58684a'][n], legs='#2c3350', skin='#c98f70', face=face, arms=((30 + 20 * math.sin(t * 2 + n), 40), (-70, -40)))
            hard_hat(p, x, 0, 5.8, HARD[n], face)
        with p.at(66, 0):                                                                    # a pickup truck of 1963
            p.box(-9, 1.6, 9, 4.4, '#d5563c', r=.6)
            p.box(-3, 4.2, 3.6, 7.4, '#d5563c', r=.8)
            p.box(-2, 4.8, 2.8, 6.8, '#cfe6f2', r=.4)
            for x in (-5.6, 5.6):
                p.disc(x, 1.7, 1.7, '#201c28')
                p.disc(x, 1.7, .7, '#d9d4cc')
    if k > 0:
        f.arrow((46, 0), (46, -58), GOLD, 14, k)
        f.label('60 FT', 0, -34, 190, WHITE, k)
    title(f, i, 'NOTHING HOLDS IT', 300, 150, until=i)


def s4(f, i):
    """A triangle of steel turns on the hook. Men stand inside it."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(70, 52, u), mix(-62, -58, u), mix(36, 62, u)), (0, 0, mix(27, 17, u)), 70)
    sun = aim(-140, 22)
    b = place(f, cam, sun=sun, haze='#eec4b4', reach=1500)
    turn, z = .5 + .42 * a_(f, i), mix(20, 15, u) + 1.2 * math.sin(t * 1.4)
    s = 54.
    R = s / math.sqrt(3)
    pts = lambda r, h: [np.array([r * math.cos(turn + k * 2.0944), r * math.sin(turn + k * 2.0944), z + h]) for k in range(3)]
    o0, o1, i0, i1 = pts(R, 0), pts(R, 12), pts(R - 5.8, 0), pts(R - 5.8, 12)
    for k in range(3):
        m = (k + 1) % 3
        for a0, a1, sgn in ((o0, o1, 1), (i0, i1, -1)):
            n = (a0[k] + a0[m]) / 2 - (0, 0, z)
            n = n / np.linalg.norm(n) * sgn
            v = a0[k] - cam.e
            v = v / np.linalg.norm(v)
            if np.dot(n, v) < 0:
                tone = shine(n, v, sun, DAWN) if sgn > 0 else np.array(col('#8a5a44')[:3]) * (1.1 + .3 * np.dot(n, sun))
                b.face((a0[k], a0[m], a1[m], a1[k]), tuple(np.clip(tone, 0, 1)), to=tuple(np.clip(tone * .86, 0, 1)), edge=(.28, .28, .36), ew=3)
                for q in np.linspace(.12, .88, 8):
                    b.line(mix(a0[k], a0[m], q), mix(a1[k], a1[m], q), .25, (.38, .38, .46) if sgn > 0 else (.35, .22, .17), bias=-1)
        b.face((o1[k], o1[m], i1[m], i1[k]), '#f4e6d2', edge='#6b5a50', ew=2, bias=-2)
        for q in np.linspace(.1, .9, 9):
            b.line(mix(o1[k], o1[m], q), mix(i1[k], i1[m], q), .7, '#a5735a', bias=-3)
        b.line(o1[k], (0, 0, z + 78), .5, '#2a2430', bias=-4)
    b.line((0, 0, z + 78), (0, 0, z + 300), .9, '#2a2430')
    for n, (x, y) in enumerate(((-22, -33), (30, -36), (12, 44), (44, -12), (-44, 8))):
        hand(b, x, y, 0, n, t, arms=((70 + 15 * math.sin(t * 2 + n), 85), (-70, -40)), face=1 if x < 0 else -1, bias=0)
    for n, (x, y) in enumerate(((-3, 4), (5, -3))):
        hand(b, x, y, z + .5, n + 2, t, arms=((60, 80), (-70, -40)), bias=3)
    yard(b, t, 5, -130, 130, 30, 330, 22)
    b.draw()
    f.bloom(.35, 205)
    title(f, i, 'HOLLOW', 300, 230, until=None)
    g = at(f, i, .62)
    if g > 0:
        f.s.text('50 TONS', W / 2, 1240, 200 * (1.2 - .2 * g), col(GOLD)[:3], g, outline=.1, fit=900)


def a_(f, i):
    return f.since(i)


def s5(f, i):
    """On the back of the leg: the crane sets a piece, then crawls after it."""
    t, u = f.t, wind(f, i)
    climb = at(f, i, .52, 1.9)
    top = 38 + 1.0 * at(f, i, .30, .01)
    x, z = float(np.interp(38, range(72), XS)), float(np.interp(38, range(72), ZS))
    cam = Cam((x + 150, -138, z + mix(-30, -6, u)), (x + 24, 0, z + mix(-22, -12, u)), 66, roll=2)
    b = place(f, cam, sun=aim(-130, 18), haze='#f0c0ac', far=5200)
    leg(b, 1, top, sun=aim(-130, 18))
    drop = 1 - at(f, i, .02, 1.1)
    o = ring(float(np.interp(39, range(72), XS)))
    if top < 39:
        piece(b, 38, 39, 44 * drop, aim(-130, 18))
    for y in (-9, 9):                                                                        # the two rails
        pts = [ring(float(np.interp(k, range(72), XS))) for k in range(8, 38, 2)]
        for p, q in zip(pts, pts[1:]):
            back = lambda r: r[3] + r[4] * (r[5] / (2 * math.sqrt(3)) + .8) + (0, y, 0)
            b.line(back(p), back(q), .9, '#3a3040', bias=-1)
    creeper(b, 1, 34 + 3.4 * climb, boom=64, load=o[3] + (0, 0, 20 + 44 * drop) if top < 39 else None)
    for n, (dx, y) in enumerate(((10, -14), (20, 6), (24, -8))):
        k = 34 + 3.4 * climb - 8
        p = ring(float(np.interp(k, range(72), XS)))
        p = p[3] + p[4] * p[5] / (2 * math.sqrt(3))
        hand(b, p[0] + 2 + dx, y, p[2] + 5, n, t, face=-1, bias=-6)
    b.draw()
    f.bloom(.35, 205)
    title(f, i, '100-TON CRANE', 290, 160)
    if climb > .1:
        q = cam(ring(float(np.interp(30 + 3.4 * climb, range(72), XS)))[3] + (34, 0, 0))
        up_arrow(f, q[0] + 60, q[1] + 150, 210, climb)


def up_arrow(f, x, y, n, k, colour=GOLD, w=15):
    px = lambda a, b: ((a - W / 2) / f.z + f.cx, f.cy - (b - f.mid) / f.z)
    f.arrow(px(x, y), px(x, y - n), colour, w, k)


def piece(bag, lo, hi, lift, sun, side=1, sky=DAWN):
    """One section of a leg that hangs `lift` feet above its place."""
    a, b = [ring(float(np.interp(k, range(72), XS)) * side) for k in (lo, hi)]
    d = np.array([0, 0, lift])
    out = a[4]
    for p, q, n in ((0, 1, out), (0, 2, -out * .5 + np.array([0, -.866, 0])), (1, 2, -out * .5 + np.array([0, .866, 0]))):
        v = a[3] + d - bag.cam.e
        v = v / np.linalg.norm(v)
        if np.dot(n, v) < 0:
            tone = shine(n, v, sun, sky)
            bag.face((a[p] + d, b[p] + d, b[q] + d, a[q] + d), tuple(tone), to=tuple(tone * .82), edge=(.28, .28, .36), ew=2.5, bias=-1)
    for r in (a, b):
        t = (b[3] - a[3]) if r is b else (a[3] - b[3])
        if np.dot(bag.cam.e - r[3] - d, t) > 0:
            g = sum(r[:3]) / 3
            bag.face([v + d for v in r[:3]], (.2, .19, .25), edge=(.95, .95, .98), ew=5, bias=-1.5)
            bag.face([g + (v - g) * .82 + d for v in r[:3]], (.08, .08, .12), edge=(.72, .58, .42), ew=3, bias=-1.6)
    for k in range(3):
        bag.line(b[k] + d, b[3] + d + (0, 0, 26), .35, '#2a2430', bias=-3)


def penny(p, r, thick, turn):
    """A copper cent seen from the side by `turn` (1 = full face, 0 = edge), centre at 0, 0."""
    w, d = r * turn, thick / 2 * math.sqrt(max(0, 1 - turn * turn))
    oval = lambda x0, k=1.: [(x0 + w * k * math.cos(a), r * k * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 90)]
    p.poly(oval(-d), '#6e3216')
    p.box(-d, -r, d, r, p.shade(0, r, 0, -r, [(0, '#f6b27a'), (.18, '#c8743c'), (.5, '#a4532a'), (.8, '#7c3a1c'), (1, '#4e210f')]))
    p.poly(oval(d), p.shade(-w, r, w, -r, [(0, '#ffcf9c'), (.4, '#c97a42'), (1, '#8a4722')]), edge='#5c2812', ew=r * .012)
    if turn > .06:
        p.poly(oval(d, .90), None, edge='#8a4722', ew=r * .02)
        with p.at(d, 0, sx=turn * 1., scale=1.):
            p.line(curve([(-.02, -.30), (-.16, -.16), (-.12, .0), (-.20, .03), (-.13, .09), (-.15, .17), (-.02, .24), (.12, .18), (.13, .0), (.10, -.15), (.18, -.28)], 8, False), '#7a3c1c', .012)
            for n in range(5):
                p.line([(-.26, .12 - .05 * n), (-.20, .12 - .05 * n)], '#7a3c1c', .008)
    return d


def s6(f, i):
    """A cent turns on its edge, and a quarter of that edge is all the error there may be."""
    t, u = f.t, wind(f, i)
    spin, zoom = at(f, i, .12, 1.1), at(f, i, .50, .9)
    cam = Cam((-180, -210, 30), (-299, 0, 40), 60)
    b = place(f, cam, sun=aim(-130, 12), reach=1400)
    b.draw()
    f._bake()
    f.img = cv2.GaussianBlur(f.img, (0, 0), 14)
    f.view(0, mix(.02, .0, zoom), math.exp(mix(math.log(1120), math.log(5200), zoom)), mid=880)
    with f.world() as p:
        p.box(-1, -.9, 1, -.375, p.shade(0, -.375, 0, -.8, [(0, '#d9d2c6'), (.1, '#b3aa9c'), (1, '#6f675e')]))
        for n in range(60):
            a, q = np.random.default_rng(n).random(2)
            p.disc(-.6 + 1.2 * a, -.39 - .35 * q, .004 + .006 * q, '#8c8377', .7)
        p.disc(.02, -.385, .30, '#3a2c28', .35, squash=.05)
        d = penny(p, .375, .0598, 1 - .999 * spin)
    k = at(f, i, .62, .5)
    if k > 0:
        x0, _ = f.px(-d, 0)
        x1, _ = f.px(d, 0)
        w = (x1 - x0) / 4
        with paper(f) as p:
            for n in range(1, 4):
                p.line([(x0 + w * n, 340), (x0 + w * n, 1560)], '#ffe2b4', 4, .8 * k, dash=[18, 16])
            p.box(x0 + 3 * w, 300, x1, 1600, GOLD, .78 * k)
            for x, s in ((x0 + 3 * w, -1), (x1, 1)):
                p.line([(x + s * 150 * (1.6 - .6 * k), 900), (x + s * 10, 900)], '#ffffff', 12, k)
                p.poly([(x + s * 4, 900), (x + s * 50, 872), (x + s * 50, 928)], '#ffffff', k)
        f.s.text('1/64 INCH', W / 2, 330, 210, WHITE, k, outline=.10, fit=960)


def s7(f, i):
    """What happens if they are wrong: the tops slide past each other."""
    t, u = f.t, wind(f, i)
    k = mix(.30, 1, eo(cl((f.since(i) + .1) / 1.7)))
    cam = Cam((mix(50, 70, u), mix(-112, -92, u), 716), (0, 0, 606), 62, roll=mix(0, 5, u))
    sun = aim(-128, 20)
    b = place(f, cam, sun=sun, haze='#e8a890', far=5200)
    leg(b, -1, mix(61, 71, k), sun=sun, veer=-17)
    leg(b, 1, mix(61, 71, k), sun=sun, veer=17)
    b.draw()
    f.veil('#c02a1c', .16 * k)
    f.bloom(.4, 200)
    title(f, i, 'MISSED', 330, 300, '#ff6a4a', delay=.5)


def transit(p, t, dark=1.):
    """A surveyor bent over his telescope."""
    for x in (-2.2, 0, 2.2):
        p.line([(0, 4.3), (x, 0)], '#c9923c', .32)
    p.box(-.5, 4.2, .5, 4.9, '#3c3a48', r=.1)
    with p.at(0, 5.3, 34):
        p.box(-1.5, -.34, 1.3, .34, '#54586c', r=.2)
        p.box(1.2, -.44, 1.7, .44, '#2b2c3a', r=.1)
    figure(p, -2.7, 0, 5.9, top='#7d5a3c', legs='#2c3350', skin='#c98f70', lean=-12, arms=((8, 30), (-50, -5)))
    hard_hat(p, -2.7, 0, 5.9, HARD[0], 1, -12)


def s8(f, i):
    """Midnight, cold steel, straight. Morning: the same leg leans away from the sun."""
    t, u = f.t, wind(f, i)
    day = at(f, i, .52, .9)
    bend = at(f, i, .66, 1.3)
    cam = Cam((-190, -130, 6.5), (-236, 0, mix(76, 84, u)), 88)
    sky = [(h, mix_hex(a, b, day)) for (h, a), (_, b) in zip([(-1, '#070b1c'), (-.03, '#1d2850'), (0, '#33406e'), (.07, '#2a3766'), (.20, '#1c2650'), (.42, '#131b40'), (.72, '#0d1434'), (1, '#0a0f28')], DAWN)]
    sun = aim(-112, 16) if day > .3 else aim(150, 40)
    dome(f, cam, sky, sun, [(c, s, k * day) for c, s, k in SUNNY])
    if day < 1:
        from kit.cut import star_plate
        f.img = cv2.add(f.img, cv2.convertScaleAbs(star_plate(), alpha=.9 * (1 - day)))
    land(f, cam, dark_map(.22) if day < .5 else city_map(), BOX, mix_hex('#26325e', '#f2b9a0', day), 3800, water=mix_hex('#0e1630', '#35506f', day), sky=sky, t=t, wave=150)
    b = Bag(f, cam)
    if bend > 0:
        leg(b, -1, 52, sky, sun, dim=.9, heat=0, cap=False)
        ghost = Bag(f, cam)
        leg(ghost, -1, 52, sky, sun, heat=.5 * bend, lean=46 * bend, cap=False)
        # the straight leg stays as a pale outline
        pts = [cam(ring(float(np.interp(k, range(72), XS)) * -1)[j]) for j in (0,) for k in range(4, 52, 2)]
        ghost.draw()
        with paper(f) as p:
            p.line(pts, '#ffffff', 5, .85 * bend, dash=[26, 22])
    else:
        leg(b, -1, 52, sky, sun, dim=mix(.95, 1, day), cap=False)
        b.draw()
    front = Bag(f, cam)
    front.call((-201, -106, 0), lambda p: transit(p, t))
    front.draw()
    q = cam((-201, -106, 5.2))
    if day < .6:
        top = cam(ring(float(np.interp(34, range(72), XS)) * -1)[2])
        with paper(f) as p:
            p.line([(q[0] + 20, q[1] - 30), top], '#ffe9a8', 5, .8 * (1 - day) * at(f, i, .12, .5))
        f.s.glow(top[0], top[1], 90, (1, .9, .6), .9 * (1 - day) * at(f, i, .12, .5))
        f.s.glow(q[0] - 60, q[1] + 20, 300, (1, .78, .42), .38 * (1 - day))
        with paper(f) as p:
            p.disc(880, 210, 74, '#fff4d8', 1 - day)
            p.disc(912, 196, 66, sky[6][1], 1 - day)
    f.bloom(.45, 190)
    title(f, i, 'MIDNIGHT' if f.since(i) < .6 * (f.q[i][1] - f.q[i][0]) else 'MORNING', 470, 190)


def s9(f, i):
    """The strut: a whole steel bridge goes up between the legs."""
    t, u = f.t, wind(f, i)
    k = eo(at(f, i, .34, 2.6))
    cam = Cam((mix(-150, -70, u), mix(-500, -440, u), mix(300, 400, u)), (0, 0, mix(430, 478, u)), 66, roll=-2)
    b = place(f, cam, haze='#f0c0ac', far=5200)
    sway = 9 * (1 - k) * math.sin(t * 2.6)
    for s in (-1, 1):
        leg(b, s, 55, shift=sway)
        creeper(b, s, 54, boom=56, push=sway * s, load=None)
    x = strut(b, k=mix(.30, 1, k))
    z = mix(20, 530, mix(.30, 1, k))
    for s in (-1, 1):
        for y in (-18, 18):
            b.line((s * (x - 6), y, z + 7), (s * (x - 14), y * .3, 640), .5, '#2a2430')
    for n, q in enumerate((-70, -30, 24, 66)):
        hand(b, q, -14, z + 8, n, t, face=1 if n % 2 else -1)
    b.draw()
    f.bloom(.4, 205)
    title(f, i, '530 FEET UP', 300, 180)


def helmet(p, x, y, s, tone, a=1.):
    """A hard hat, seen from the side."""
    with p.at(x, y, 0, s):
        p.poly(curve([(-1, 0), (-.96, .46), (-.60, .92), (0, 1.10), (.60, .92), (.96, .46), (1, 0)], 10, False), p.shade(-1, 1, 1, 0, [(0, mix_hex(tone, '#ffffff', .55)), (.35, tone), (1, mix_hex(tone, '#3a1a20', .55))]), a)
        p.poly(curve([(-.16, .2), (-.18, .8), (0, 1.18), (.18, .8), (.16, .2)], 8, False), mix_hex(tone, '#ffffff', .25), a * .8)
        p.poly(curve([(-1.16, -.02), (0, .10), (1.44, -.10), (1.46, -.20), (0, -.06), (-1.16, -.12)], 8), mix_hex(tone, '#3a1a20', .25), a)


SEATS = [(x * 2.95, y) for y, n in ((6.0, 4), (1.6, 5), (-2.8, 4)) for x in np.arange(n) - (n - 1) / 2]


def rack(f, i, lift=0.):
    """Thirteen helmets on three steel beams, high over the river at dawn."""
    t, u = f.t, wind(f, i)
    cam = Cam((0, 200, 560), (30, 0, 560), 62)
    b = place(f, cam, sun=aim(-97, 9), haze='#f2b9a0', far=5200, buildings=False)
    b.draw()
    f.bloom(.6, 180)
    f.view(.35 * math.sin(t * .5), mix(1.9, 1.5, u), mix(66, 70, u), mid=870)
    with f.world() as p:
        for y in (6.0, 1.6, -2.8):
            p.box(-12, y - .9, 12, y - .05, p.shade(0, y, 0, y - .9, [(0, '#e58a62'), (.12, '#8a3c34'), (.85, '#5a2630'), (1, '#8a3c34')]))
            for x in np.arange(-11.5, 12, 1.1):
                p.disc(x, y - .47, .09, '#e0a088', .8)


def s10(f, i):
    t = f.t
    rack(f, i)
    with f.world() as p:
        for n, (x, y) in enumerate(SEATS):
            k = eo(cl((f.since(i) + .25 - .085 * n) / .28))
            helmet(p, x, y + 2.6 * (1 - k), 1.02, ['#f4d23c', '#f2efe8', '#e8603c'][n % 3], k)
    title(f, i, '13', 345, 360, WHITE, delay=.35)


def s18(f, i):
    rack(f, i)
    with f.world() as p:
        for n, (x, y) in enumerate(SEATS):
            helmet(p, x, y, 1.02, ['#f4d23c', '#f2efe8', '#e8603c'][n % 3])


def s19(f, i):
    """Under every helmet there is a man."""
    t = f.t
    rack(f, i)
    with f.world() as p:
        for n, (x, y) in enumerate(SEATS):
            k = eo(cl((f.since(i) + .18 - .03 * ((n * 5) % 13)) / .30))
            rise = 1.75 * k
            skin = ['#d8a07c', '#8a5638', '#e2b592', '#c98f70'][n % 4]
            top = ['#3f5f8c', '#a8452f', '#58684a', '#d9cbb0', '#7d5a3c'][n % 5]
            with p.clip([(x - 1.6, y - .05), (x + 1.6, y - .05), (x + 1.6, y + 5), (x - 1.6, y + 5)]):
                wave = 22 * math.sin(t * 7 + n)
                for s in (-1, 1):                                                            # arms up
                    a = math.radians(72 + wave * s)
                    p.line([(x + s * .8, y - 1.5 + rise), (x + s * (.9 + .9 * math.cos(a)), y - 1.5 + rise + 1.5 * math.sin(a) + .5)], top, .42)
                p.poly(curve([(x - 1.0, y - 3), (x - .95, y - 1.35 + rise), (x - .4, y - .95 + rise), (x + .4, y - .95 + rise), (x + .95, y - 1.35 + rise), (x + 1.0, y - 3)], 8), top)
                p.disc(x, y - .18 + rise, .62, skin, squash=1.14)
                p.line(curve([(x - .24, y - .40 + rise), (x, y - .52 + rise), (x + .24, y - .40 + rise)], 6, False), '#4a2a20', .09)
                for s in (-1, 1):
                    p.disc(x + s * .24, y - .08 + rise, .07, '#2a1c18')
            helmet(p, x, y + 1.95 * k - .05, .80 + .22 * (1 - k), ['#f4d23c', '#f2efe8', '#e8603c'][n % 3])
    title(f, i, '0', 345, 360, GOLD, delay=.02)


# --- 28 October 1965 -----------------------------------------------------------------------------------
NINE = aim(-128, 24)


def crown(f, i, eye, to, fov, gap, heat=.3, jack=True, men=True, roll=0., far=6000):
    """The two tips in the morning, `gap` feet apart."""
    t = f.t
    cam = Cam(eye, to, fov, roll=roll)
    b = place(f, cam, sun=NINE, haze='#eec4b4', far=far, reach=2200)
    leg(b, -1, 71, sun=NINE, push=gap / 2, heat=heat)
    leg(b, 1, 71, sun=NINE, push=gap / 2)
    if jack:
        for y in (-9.6, 9.6):
            for s in (-1, 1):
                x0, x1 = sorted((s * (gap / 2 + 1), s * (gap / 2 + 8)))
                b.box(x0, y - .9, 625.5, x1, y + .9, 628.2, '#f2c33c', '#c98f1e', '#9a6512', bias=-1)
            b.line((-gap / 2 - 1, y, 626.9), (gap / 2 + 1, y, 626.9), 1.0, '#dfe4ee', bias=-1.2)
    if men:
        for n, x in enumerate((-gap / 2 - 5.6, -gap / 2 - 11.5, gap / 2 + 6, gap / 2 + 12.5)):
            hand(b, x, [1, -3, 0, 3][n], 630.1 - .0035 * x * x, n, t, face=-1 if x > 0 else 1)
    return cam, b


def ruler(f, cam, x0, x1, z, text, k, y=-9.5, size=120, colour=GOLD, drop=86):
    """A measure between two points in space."""
    if f.clean or k <= 0:
        return
    (a, sy), (c, _) = cam((x0, y, z)), cam((x1, y, z))
    m, h = (a + c) / 2, (c - a) / 2 * k
    with paper(f) as p:
        for w, tone in ((20, NAVY), (9, colour)):
            p.line([(m - h, sy), (m + h, sy)], tone, w, k)
            for x in (m - h, m + h):
                p.line([(x, sy - 30), (x, sy + 30)], tone, w, k)
    f.s.text(text, m, sy + drop + size * .35, size, col(colour)[:3], k, outline=.12)


def s11(f, i):
    t, u = f.t, wind(f, i)
    cam, b = crown(f, i, (mix(-10, -3, u), mix(-64, -55, u), mix(637, 634, u)), (0, 0, 623.5), 62, 2.5)
    show = at(f, i, .62, .9)
    z = mix(672, 646.5, show) + .4 * math.sin(t * 1.5)
    wedge(b, .5 * math.sin(t), 0, z, turn=.05 * math.sin(t * 1.2), sun=NINE, ropes=(0, 0, 690))
    b.draw()
    f.bloom(.4, 205)
    ruler(f, cam, -1.25, 1.25, 632.6, '2½ FT', at(f, i, .36, .3) * (1 - at(f, i, .68, .2)), drop=-130)
    ruler(f, cam, -4, 4, z - 12.5, '8 FT', at(f, i, .74, .4), y=-4, drop=-150)


def s12(f, i):
    """The legs are pushed apart."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .18, 1.9)
    gap = mix(2.5, 8.5, k)
    cam, b = crown(f, i, (mix(-34, -40, u), mix(-34, -38, u), mix(652, 656, u)), (1, 0, 625), 66, gap, roll=3)
    for s in (-1, 1):
        b.line((s * (gap / 2 + 1), -9.6, 626.9), (s * (gap / 2 + 1.1), -9.6, 626.9), 2.2, '#e8603c', bias=-3)
    b.draw()
    if 0 < k < 1:
        f.shake(3)
    f.bloom(.4, 205)
    for s in (-1, 1):
        x, y = cam((s * (gap / 2 + 9), 0, 634))
        x2, y2 = cam((s * (gap / 2 + 20), 0, 634 - .0035 * 400))
        px = lambda a, b_: ((a - W / 2) / f.z + f.cx, f.cy - (b_ - f.mid) / f.z)
        f.arrow(px(x, y - 30), px(x2, y2 - 30), CORAL, 20, cl(k * 3))
    if not f.clean:
        f.s.text(f'{gap:.1f} FT', W / 2, 400, 230, col(GOLD)[:3], at(f, i, .05, .3), outline=.10)


def s13(f, i):
    """On the ground a man pulls levers in a shed. The cable runs up and out of his sight."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(-20, -14, u), mix(-34, -31, u), 8.5), (-1, 10, mix(8, 11, u)), 68, mid=(W / 2, 1080))
    b = place(f, cam, sun=NINE, haze='#eec4b4', reach=1400)
    leg(b, 1, 71, sun=NINE, push=4.2)
    leg(b, -1, 71, sun=NINE, push=4.2, heat=.3)
    z = 30 + 26 * at(f, i, .0, 4.2)
    wedge(b, 15, 24, z, turn=.5 + .2 * math.sin(t), half=4, sun=NINE, ropes=(8, 14, z + 34))
    b.line((8, 14, z + 34), (0, 0, 640), .4, '#2a2430')
    wood, wood2, wood3 = '#c98f58', '#9c673a', '#7a4c2a'
    b.box(-14, 0, 0, 6, 14, .6, wood, wood2, wood3)
    b.box(-14, 13, 0, 6, 14, 13, wood, wood2, wood3)
    b.box(-14, 0, 0, -13.2, 14, 13, wood, wood2, wood3)
    b.box(-15.5, -2, 13, 7.5, 15.5, 14, '#6b7486', '#4d5568', '#3a4154', bias=-4)
    for x in (-13.8, 5.4):
        b.box(x, 0, 0, x + .8, .8, 13, wood, wood2, wood3, bias=-3)
    b.draw()
    front = Bag(f, cam)
    def drum(p):
        p.box(-4.4, 0, 4.4, 1.2, '#3c3a48')
        p.disc(0, 4, 3.6, '#d5563c', edge='#7c2a1c', ew=.3)
        p.disc(0, 4, 2.5, '#8d8a96')
        for a in np.arange(0, 6.3, .52):
            q = a + t * 4.4
            p.line([(0, 4), (2.4 * math.cos(q), 4 + 2.4 * math.sin(q))], '#4f4c5c', .28)
        p.disc(0, 4, .7, '#d9d4cc')
    front.call((1.0, 6, .6), drum)
    def man(p):
        p.box(-1.6, 0, .9, 2.4, '#4a3a34', r=.2)
        a = 16 * math.sin(t * 3)
        figure(p, -.2, 0, 7.0, top='#7d5a3c', legs='#2c3350', skin='#d8a07c', sit=True, arms=((-28 + a, 12 + a), (-36 - a, 6 - a)))
        hard_hat(p, -.2, 0, 7.0, HARD[0], 1, 0., True)
        for n in range(3):
            q = math.radians(74 + (a if n == 0 else -a if n == 1 else 0))
            p.line([(2.6 + .7 * n, .2), (2.6 + .7 * n + 3.6 * math.cos(q), .2 + 3.6 * math.sin(q))], '#22202c', .2)
            p.disc(2.6 + .7 * n + 3.6 * math.cos(q), .2 + 3.6 * math.sin(q), .26, CORAL)
    front.call((-8.4, 4, .6), man)
    front.draw()
    x, y = cam((-8.4, 4, 9.4))
    f.bloom(.35, 210)
    k = at(f, i, .74, .3)
    if k > 0 and not f.clean:
        for n in range(3):
            f.s.text('?', x + 20 + 92 * n, y - 24 - 40 * n - 10 * math.sin(t * 3 + n), 130 + 22 * n, WHITE, cl(k * 3 - n), outline=.14)
    if not f.clean:
        f.s.text('9:25 A.M.', W / 2, 320, 190, WHITE, at(f, i, 0, .2), outline=.10)


def s14(f, i):
    """From the top, looking down: 630 feet of air, and the piece on its way."""
    t, u = f.t, wind(f, i)
    gap = 8.5
    eye = (mix(-38, -33, u), mix(-20, -24, u), mix(664, 661, u))
    cam, b = crown(f, i, eye, (7, -7, 606), 74, gap, men=False, roll=-3, far=9000)
    z = mix(430, 586, eo(u))
    wedge(b, 11, -26, z, turn=.35 + .25 * math.sin(t), sun=NINE, ropes=(11, -26, z + 28))
    b.line((11, -26, z + 28), (7, -10, 690), .3, '#1e1a26')
    hand(b, 14, 2, 629, 1, t, face=-1)
    hand(b, 24, 3, 627, 3, t, face=-1)
    def radio(p):
        figure(p, 0, 0, 6.0, top='#d5563c', legs='#2c3350', skin='#d8a07c', face=1, lean=-8, arms=((-20 + 5 * math.sin(t * 2), 66), (-30, 12 + 8 * math.sin(t * 3))))
        hard_hat(p, 0, 0, 6.0, HARD[1], 1, -8)
        p.box(.95, 5.1, 1.35, 6.0, '#22202c', r=.08)
        p.line([(1.25, 6.0), (1.5, 7.6)], '#22202c', .09)
    b.call((-8, -2, 630), radio, bias=-4)
    b.draw()
    f.bloom(.35, 210)
    x, y = cam((-7, -2, 636))
    with paper(f) as p:
        for n in range(3):
            k = (t * 1.5 + n / 3) % 1
            p.line([(x + 30 + (60 + 190 * k) * math.cos(a), y - 30 - (60 + 190 * k) * math.sin(a)) for a in np.linspace(-.3, 1.1, 14)], '#ffffff', 9, (1 - k) * .9)
    title(f, i, 'HIS EYES', 300, 210)


def s15(f, i):
    """Firemen on the south leg: water runs down the hot steel."""
    t, u = f.t, wind(f, i)
    wet = at(f, i, .50, .8)
    cam = Cam((mix(-226, -214, u), mix(-58, -70, u), mix(600, 584, u)), (-136, 0, mix(543, 528, u)), 66, roll=2)
    b = place(f, cam, sun=NINE, haze='#eec4b4', far=6000)
    heat = mix(.85, .18, at(f, i, .55, 2.0))
    leg(b, -1, 71, sun=NINE, heat=heat, push=4.2)
    leg(b, 1, 71, sun=NINE, push=4.2)
    surf = lambda k, y: (lambda r: r[3] + r[4] * (r[5] / (2 * math.sqrt(3)) + .25) + (0, y, 0))(ring(-float(np.interp(k, range(72), XS))))
    r = np.random.default_rng(3)
    for n in range(int(190 * wet)):                                                          # rills
        y, a, s = r.uniform(-13, 13), r.random(), r.uniform(.8, 1.4)
        k = 54 - ((a * 30 + t * 11 * s) % 30)
        if k > 25:
            b.line(surf(k, y), surf(k - .7, y + .1), .5, '#eafaff', .9, bias=-1, least=3)
    base = surf(55, 0)
    for n, y in enumerate((-6, 5)):
        p0 = base + (-9, y, 1.5)
        b.line(p0 + (-6, 0, -2.5), p0 + (-26, 2, -70), .7, '#b8322a', bias=-2)
    b.box(base[0] - 22, -14, base[2] - 4, base[0] - 4, 14, base[2] - 2.5, '#e8862a', '#b85a1c', '#7c3412', bias=3)
    for n, y in enumerate((-7, 4)):
        def fireman(p, n=n):
            figure(p, 0, 0, 6.0, top='#26242c', legs='#26242c', skin='#d8a07c', coat=True, hat='#c9302a', arms=((-14, 4), (-34, 0)))
            p.line([(-3.4, 2.2), (0, 3.9), (2.5, 4.5)], '#b8322a', .5)
            p.line([(2.3, 4.45), (3.6, 4.8)], '#d9b45a', .5)
        b.call((base[0] - 14, y, base[2] - 2.5), fireman, bias=-3)
    b.draw()
    for n, y in enumerate((-7, 4)):                                                          # the jets
        s = np.array([base[0] - 10.5, y, base[2] + 2.4])
        e = surf(53.5, y * .6)
        pts = [cam(s + (e - s) * q + (0, 0, 5 * q * (1 - q) * 1.5)) for q in np.linspace(0, 1, 14)]
        with paper(f) as p:
            for w, a in ((40, .16), (22, .36), (10, .9)):
                p.line(pts, '#eefaff', w, a * wet)
        sx, sy = pts[-1]
        f.view(W / 2, H / 2, 1, mid=H / 2)
        f.puffs(sx, H - sy, 14, 240, 170, 60, '#f2fbff', .20 * wet, 1.0, seed=n + 3)
    f.bloom(.4, 205)
    if not f.clean:
        k = at(f, i, .30, .3)
        f.s.text('+ 5 INCHES', W / 2, 330, 190, col('#ff6a4a' if wet < .5 else '#bfeaff')[:3], k, outline=.11, fit=960)


def s16(f, i):
    t, u = f.t, wind(f, i)
    k = at(f, i, .42, .75)
    gap = mix(8.9, 8.0, k)
    cam, b = crown(f, i, (mix(12, 8, u), mix(-52, -44, u), mix(646, 640, u)), (0, 0, mix(632, 627, k)), 62, gap, heat=.08, jack=True)
    wedge(b, .4 * (1 - k) * math.sin(t * 3), 0, mix(650, 625.05, k), turn=.06 * (1 - k) * math.sin(t * 2), sun=NINE, half=4, ropes=(0, 0, 690))
    b.draw()
    hit = f.since(i) - (.42 * (f.q[i][1] - f.q[i][0]) + .62)
    for s in (-1, 1):
        x, y = cam((s * 4, -8, 626))
        if 0 < hit < .7:
            f.s.glow(x, y, 420 * (1 + hit), (1, .9, .7), 1 - hit / .7)
    f.bloom(.4, 205)
    if not f.clean:
        f.s.text('11:00 A.M.', W / 2, 330, 190, WHITE, at(f, i, 0, .2), outline=.10)


def s17(f, i):
    """The whole Arch, closed, over the river."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(-90, 30, u), mix(-1010, -960, u), mix(40, 34, u)), (0, 0, mix(262, 268, u)), 63)
    b = place(f, cam, sun=NINE, haze='#eec4b4', glint=('#ffdca8', .6))
    push = 1 - at(f, i, .10, .8)
    for s in (-1, 1):
        leg(b, s, 71, sun=NINE, push=9 * push + 4, cap=False)
        creeper(b, s, 62, boom=54)
    wedge(b, 0, 0, 625.05, sun=NINE, half=4.3)
    yard(b, t, 7, -420, 420, -480, -60, 30)
    crowd(b, -330, 330, -575, -520, 90, t, seed=5, dark='#2a2c48', h=7)
    b.draw()
    mirror(f, cam((0, -612, 0))[1], .55)
    k = at(f, i, .42, .6)
    f.bloom(.45, 200)
    if k > 0 and not f.clean:
        for s in (-1, 1):
            a, c = cam((s * 262, -20, 460)), cam((s * 120, -20, 600))
            px = lambda q: ((q[0] - W / 2) / f.z + f.cx, f.cy - (q[1] - f.mid) / f.z)
            f.arrow(px(a), px(c), GOLD, 20, k)
        x, y = cam((0, -10, 630))
        with paper(f) as p:
            p.poly([(x + (70 + 50 * k) * math.cos(a), y + (70 + 50 * k) * math.sin(a)) for a in np.linspace(0, 6.28, 50)], None, edge='#ffffff', ew=10, a=k)
        f.s.text('LOCKED', W / 2, 320, 230, WHITE, k, outline=.10)


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]


def draw(f):
    SHOTS[f.i](f, f.i)
    if f.i == 0:
        title(f, 0, 'ONE CHANCE', 300, 230, delay=-.6)


def cover(f):
    f.t = .6
    f.clean = True
    s0(f, 0)
    f.clean = False
    f.s.text('MIND', W / 2, 400, 360, WHITE, outline=.09, fit=980)
    f.s.text('THE GAP', W / 2, 1560, 330, col(GOLD)[:3], outline=.09, fit=980)


def sound(m):
    at_, end = m.at, lambda i: m.q[i][1]
    m.score('earth', 0, at_(6), .9)
    m.score('space', at_(6), at_(9), .5)
    m.score('earth', at_(9), at_(10), .8)
    m.score('night', at_(10), at_(11), .0)
    m.score('time', at_(11), at_(16), 1.)
    m.score('earth', at_(16), m.seconds, .7, quiet=((at_(18), at_(19)),))
    wind_ = lambda i, j, g=.22: m.fx(m.rush(at_(j) - at_(i), 220, 900), at_(i), g)
    wind_(0, 2)
    wind_(5, 6)
    wind_(7, 8)
    wind_(9, 13, .2)
    wind_(14, 18, .2)
    m.fx(m.boom(1.8), .02, .8)
    m.fx(m.groan(2.2, 70, 60), .2, .5)
    m.fx(m.groan(1.8, 110, 130), at_(1) + 1.0, .6)
    m.fx(m.ping(88, 1.), at_(1) + 1.7, .35)
    for n in range(14):
        m.fx(m.clank(360 + 50 * (n % 4)), at_(2) + .2 + .31 * n, .20, (n * 5 % 9) / 4.5 - 1)
    m.fx(m.whoosh(1.3, 200, 1400, False), at_(3) + .9, .5)
    m.fx(m.boom(1.6, 40), at_(3) + 2.2, .8)
    for n in range(7):
        m.fx(m.knock(240), at_(3) + 1.9 + .11 * n, .25)
    m.fx(m.groan(2.0, 90, 84), at_(4), .5)
    m.fx(m.clank(210), at_(4) + .15, .7)
    m.fx(m.boom(1.2, 50), at_(4) + 2.3, .6)
    m.fx(m.clank(180), at_(5) + 1.0, .9)
    m.fx(m.boom(1.2, 46), at_(5) + 1.0, .7)
    for n in range(9):
        m.fx(m.clank(300 + 20 * (n % 2)), at_(5) + 1.9 + .2 * n, .25, .3)
    m.fx(m.ping(93, 1.4), at_(6) + .1, .5)
    m.fx(m.whoosh(1.0), at_(6) + 1.5, .5)
    m.fx(m.ping(81, 1.0), at_(6) + 2.2, .5)
    m.fx(m.whoosh(1.1, 300, 3000), at_(7), .6)
    m.fx(m.alarm(.9, 220), at_(7) + .6, .5)
    for n in range(5):
        m.fx(m.tick(1400), at_(8) + .2 + .36 * n, .5)
    m.fx(m.groan(1.6, 60, 92), at_(8) + 2.4, .7)
    m.fx(m.groan(2.4, 74, 64), at_(9) + .8, .7)
    m.fx(m.boom(1.8, 42), at_(9) + 3.8, .9)
    m.fx(m.clank(160), at_(9) + 3.8, .7)
    for n in range(13):
        m.fx(m.knock(300 + 20 * (n % 3)), at_(10) + .02 + .085 * n, .5, (n % 5) / 2.5 - 1)
    m.fx(m.bell(2.4, 330), at_(10) + .4, .5)
    m.fx(m.ping(76), at_(11) + 1.7, .5)
    m.fx(m.ping(69), at_(11) + 3.4, .5)
    m.fx(m.groan(2.0, 50, 78), at_(12) + .4, 1.0)
    m.fx(m.rumble(1.9, 110), at_(12) + .4, 1.3)
    m.fx(m.rumble(at_(14) - at_(13), 160), at_(13), .7)
    for n in range(12):
        m.fx(m.tick(700), at_(13) + .1 + .3 * n, .4, -.4)
    for n in range(3):
        m.fx(m.alarm(.16, 980), at_(14) + .5 + .55 * n, .5, .3)
    m.fx(m.rush(max(1.2, end(15) - at_(15) - 1.0), 900, 6500), at_(15) + 1.5, .9)
    m.fx(m.whoosh(1.2, 2000, 7000, False), at_(15) + 1.5, .5)
    m.fx(m.clank(140), at_(16) + 1.0, 1.0)
    m.fx(m.boom(2.0, 38), at_(16) + 1.0, 1.0)
    m.fx(m.crowd(at_(18) - at_(16) - .8), at_(16) + 1.2, 1.0)
    m.fx(m.horn(1.8, 147), at_(16) + 1.3, .5)
    m.fx(m.horn(1.6, 185), at_(17) + .9, .4)
    m.fx(m.boom(1.6, 44), at_(17) + .9, .8)
    m.fx(m.crowd(m.seconds - at_(19)), at_(19) + .05, 1.2)
    m.fx(m.bell(2.0, 523), at_(19) + .05, .5)
    m.fx(m.bell(2.0, 659), at_(19) + .2, .4)
