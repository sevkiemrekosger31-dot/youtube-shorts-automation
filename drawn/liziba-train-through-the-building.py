"""Liziba station in Chongqing: a monorail runs through floors six to eight of an apartment building, and the two never touch.

Night, wet fog and neon. A real place in feet: y runs along the track (the building stands at y = 0..-433, we look from y > 0), x across it
(the hill at x < 0, the river at x > 0), z is up. The platform floor lies 85 feet above the street.
"""
from contextlib import contextmanager
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, MID, W, Art, Pen, cl, cloud_plate, col, eo, mix, over, ss
from kit.mind import curve, figure, mix_hex

ID = 'liziba-train-through-the-building'
TOPIC = 'Liziba Station'
STRUCTURE = 'Liziba Station'
WORLD = 'Neon Fog'
TELLING = 'Three wrong answers'
KIND = 'station'
COUNTRY = 'China'
OPENING = 'order to you'
ENDING_KIND = 'instruction'
TITLE = 'This Train Runs Through an Apartment Building in China'
ABOUT = ('At Liziba station in Chongqing, China, a monorail train runs through floors six to eight of a nineteen-story building, with apartments above it. '
         'Nobody cut a hole: the station and the building were planned together and went up at the same time. The track stands on six columns of its own, '
         'eight inches away from the building, so the train does not shake the homes. Drawings are simplified.')
TAGS = ['Liziba Station', 'Chongqing', 'China', 'Monorail', 'How it works']
SOURCES = [
    ('The designer: hill and river left no room, building and station built at the same time from 2001, impossible if one had already stood there',
     'https://news.cgtn.com/news/2021-10-21/This-man-creates-China-s-through-building-metro-station-Liziba-14vzaxKWX0A/share_amp.html'),
    ('China News Service 2018: 19 floors, 6 to 8 for the railway, 6 columns of its own, more than 90 for the building, 20 cm between them, trains could run without the building',
     'https://cs.com.cn/fdc/201805/t20180525_5812252.html'),
    ('Chongqing Daily 2021: the strip between mountain and river, a tower was already planned, six versions of the design', 'https://epaper.cqrb.cn/cqrb/2021-11/25/006/cqrb20211125006.pdf'),
    ('The Paper 2018: house and railway were built together', 'https://m.thepaper.cn/newsDetail_forward_2152183'),
    ('Under 60 decibels, like a dishwasher', 'https://news.cgtn.com/news/3d6b7a4e79557a4d/share.html'),
    ('The viewing platform of 2018', 'https://www.ichongqing.info/2018/08/31/liziba-station-lookout-platform-opened-to-public/amp'),
]
LINES = [
    ('*Look up.* That train|just drove into|an *apartment building.*', None, .28),
    ('Chongqing, *China.* Nineteen floors.|The train gets six, seven, and *eight.*', None, .28),
    ('And right above it,|people *live.*', None, .30),
    ('So who cut the *hole?*', None, .30),
    ('*Wrong answer one:*|they cut it into an old building.|Nobody did.', None, .28),
    ('*Wrong answer two:*|the train was there first.|No.', None, .28),
    ('It starts with one strip of land.|A *hill* on one side,|a *river* on the other.', None, .26),
    ('And two plans for it. A *station.*|And an apartment *tower.*', None, .28),
    ('One engineer has to fit both in.|It takes him *six tries.*', None, .28),
    ('In 2001, they go up *together,*|one around the other.', 'In two thousand one, they go up together, one around the other.', .28),
    ('*Wrong answer three:*|then the whole place|must *shake* all night.', None, .28),
    ('It would,|if the train stood|on the *building.*', None, .28),
    ('But take the walls away.|The track has *six columns*|of its own.', None, .28),
    ('The building|has more than *ninety.*', None, .26),
    ('And between them,|there are *eight inches* of air.', None, .32),
    ('They never *touch.* You could|take the building away,|and trains would *still run.*', None, .30),
    ('And it rolls on *rubber tires.*|They say it\'s no louder|than a *dishwasher.*', None, .28),
    ('So the city built a *platform*|for everybody with a *camera.*', None, .28),
    ('Stand here. Mouth open.|Wait for it... *now.*', 'Stand here. Mouth open. Wait for it. Now.', .10),
]
ENDING = 1.2
PACE = 1.0
TYPE = dict(family='Bebas Neue', edge='#14082a')
CAPTION = dict(family='Anton', size=74, colour='#ffffff', strong='#3df0ff', edge='#14082a', outline=.22, shadow=False, y=1424)
PINK, CYAN, GOLD, LIME, INK, WHITE = '#ff3f9a', '#3df0ff', '#ffc94a', '#7dff8a', '#14082a', (1, 1, 1)
NIGHT = [(-1, '#150a2c'), (-.06, '#5a2468'), (.0, '#a23a7e'), (.06, '#7a2f7c'), (.16, '#45246c'), (.4, '#221650'), (1, '#0e0a2a')]
MOON = np.array([.3, .5, .8], np.float32) / .99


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


# --- time and fog ---------------------------------------------------------------------------------------------
def at(f, i, u, span=.4):
    """0..1, eased, from the moment when the share u of line i has been spoken."""
    a, b = f.q[i]
    return ss((f.t - a - u * (b - a)) / span)


def wind(f, i):
    a, b = f.q[i]
    return cl((f.t - a) / (b - a + .2))


def title(f, i, text, y=330, size=230, colour=WHITE, delay=.05, until=None, sub=None):
    f.big(i, text, y=y, size=size, colour=colour, delay=delay, until=until, sub=sub)


@functools.lru_cache(None)
def fog_band():
    n = cloud_plate(6, 3)
    n = np.hstack([n, n[:, ::-1], n])
    return cv2.GaussianBlur(n, (0, 0), 9)


def fog(f, y0, y1, colour, a, speed=20, tear=.8):
    """Wet fog between two picture heights, strongest in the middle."""
    f._bake()
    y = np.arange(H, dtype=np.float32)
    k = np.clip((y - y0) / max(1, (y1 - y0) * .5), 0, 1) * np.clip((y1 - y) / max(1, (y1 - y0) * .5), 0, 1)
    k = k * k * (3 - 2 * k)
    s = int(f.t * speed + 300) % (2 * W)
    n = fog_band()[:, s:s + W]
    al = (k[:, None] * a * np.clip(1 - tear + tear * 2.2 * (n - .22), 0, 1))[..., None]
    f.img = np.clip(f.img * (1 - al) + np.array(col(colour)[2::-1]) * 255 * al, 0, 255).astype(np.uint8)


def drizzle(f, n=110, a=.25, tone='#d9c8ff', slant=.08, speed=2100, seed=2):
    r, c = np.random.default_rng(seed), f._open().c
    for part in range(2):
        k = (.6, 1.1)[part]
        for b, d, e in r.random((n // 2, 3)):
            y = (b * (H + 200) + f.t * speed * k * (.9 + .2 * e)) % (H + 200) - 100
            x = d * (W + 200) - 40 - slant * y
            c.move_to(x, y)
            c.line_to(x + slant * 60 * k, y - 60 * k)
        c.set_source_rgba(*col(tone)[:3], a * k)
        c.set_line_width(1.7 * k)
        c.stroke()


def tube(p, pts, tone, w=.6, a=1., flick=1.):
    """A neon tube: a coloured glow, a bright core."""
    a = a * flick
    p.line(pts, tone, w * 2.6, .22 * a)
    p.line(pts, tone, w * 1.3, .9 * a)
    p.line(pts, mix_hex(tone, '#ffffff', .75), w * .5, a)


def flickering(t, n=0):
    return .25 if math.sin(t * 2.3 + n * 1.7) > .93 and math.sin(t * 47 + n) > 0 else 1.


# --- the building -------------------------------------------------------------------------------------------------
LEN, HALF, TOP = 433., 42., 216.
LOW, HIGH = 57., 101.                                                   # the opening: floors six to eight
RAIL, DECK = 82., 85.                                                    # top of the beam, platform floor
TRACKS = (-9.5, 9.5)
floors = [11.4 * k for k in range(6)] + [68.5, DECK] + [HIGH + 10.45 * k for k in range(12)]


def window(p, x, y, w, h, r, warm=.55):
    lit = r.random()
    tone = ['#ffd68a', '#ffb25a', '#fff0c8', '#8fe0ff', '#ff9ac8'][int(r.random() * 4.99)] if lit < warm else '#2a2350'
    p.box(x, y, x + w, y + h, tone)
    if lit < warm:
        if r.random() < .5:
            p.box(x, y, x + w * r.uniform(.2, .5), y + h, mix_hex(tone, '#7a3a4a', .4))
        if r.random() < .25:
            p.disc(x + w * .6, y + h * .35, h * .16, '#4a2a4a')
            p.box(x + w * .6 - h * .15, y, x + w * .6 + h * .15, y + h * .25, '#4a2a4a')
    p.box(x, y + h * .48, x + w, y + h * .54, '#3a3160')
    p.box(x + w * .48, y, x + w * .53, y + h, '#3a3160')


@functools.lru_cache(None)
def end_face():
    """The narrow front with the hole in it."""
    def paint(p):
        r = np.random.default_rng(4)
        body = p.shade(0, 0, 0, TOP, [(0, '#8a5a88'), (.25, '#6d5590'), (.5, '#5b4f8e'), (1, '#4a4580')])
        for box in ((-HALF, 0, HALF, LOW), (-HALF, HIGH, HALF, TOP), (-HALF, LOW, -35, HIGH), (35, LOW, HALF, HIGH)):
            p.box(*box, body)
        for k, y in enumerate(floors):
            if y < LOW - 1 or y >= HIGH:
                p.box(-HALF, y, HALF, y + .9, '#8f83bc')
                p.box(-HALF, y - .5, HALF, y, '#2d2658', .7)
        for y in [HIGH + 10.45 * k for k in range(11)]:
            for x in np.arange(-38, 34, 12.6):
                window(p, x, y + 2.4, 7.6, 6.2, r)
            for x in (-24.6, 13.2):                                                                 # balconies with washing and plants
                p.box(x - 1, y + .9, x + 9.6, y + 3.6, '#7568a8')
                p.box(x - 1, y + 3.4, x + 9.6, y + 3.9, '#b9aee0')
                if r.random() < .6:
                    for q in range(3):
                        p.box(x + .4 + 2.8 * q, y + 4.4, x + 2.4 + 2.8 * q, y + 7.4, ['#ff6a8a', '#f4efe2', '#5ac8e8', '#ffc94a'][r.integers(4)], .9)
                else:
                    for q in range(5):
                        p.disc(x + 1 + 1.7 * q, y + 4.3, 1.0, ['#3f9a6a', '#5fbf7a'][q % 2])
            for x in (-28.4, 9.4, 34.6):                                                             # air conditioners
                p.box(x, y + 2, x + 2.6, y + 4.4, '#cfc8ea')
                p.disc(x + 1.3, y + 3.2, .8, '#5a5088')
        for k, y in enumerate(floors[:5]):                                                           # shops below
            for x in np.arange(-39, 36, 13):
                p.box(x, y + 1.4, x + 11, y + 9.6, '#ffdf9a' if r.random() < .7 else '#382f62')
                p.box(x, y + 1.4, x + 11, y + 3.6, '#7a4a6a', .5)
                p.box(x + 5.2, y + 1.4, x + 5.8, y + 9.6, '#3a3160')
            p.box(-40, y + 9.3, 40, y + 11, [PINK, CYAN, GOLD, '#b070ff', '#ff6a4a'][k], .85)
        for box in ((-36, LOW - 1.4, 36, LOW), (-36, HIGH, 36, HIGH + 1.4), (-36.4, LOW - 1.4, -35, HIGH + 1.4), (35, LOW - 1.4, 36.4, HIGH + 1.4)):
            p.box(*box, '#c9bfee')
        p.box(-HALF, TOP - 2, HALF, TOP, '#a99fd6')
    return Art(-HALF, 0, HALF, TOP, 9, paint, grain=.05)


@functools.lru_cache(None)
def side_face():
    """The long side: homes above, the open lit station, shops below."""
    def paint(p):
        r = np.random.default_rng(7)
        p.box(0, 0, LEN, TOP, p.shade(0, 0, 0, TOP, [(0, '#7a4f80'), (.3, '#564a86'), (1, '#3b3870')]))
        for y in floors:
            p.box(0, y, LEN, y + .9, '#7a70aa')
        for y in [HIGH + 10.45 * k for k in range(11)]:
            for x in np.arange(3, LEN - 8, 11.6):
                window(p, x, y + 2.4, 7, 6.2, r, .5)
            for x in np.arange(3, LEN - 8, 34.8):
                p.box(x - 1, y + .9, x + 9, y + 3.6, '#6a5f9e')
        p.box(0, LOW, LEN, HIGH, p.shade(0, LOW, 0, HIGH, [(0, '#3f7f9a'), (.6, '#a9f0f4'), (1, '#4fb4c4')]))
        for x in np.arange(0, LEN, 21):
            p.box(x, LOW, x + 3, HIGH, '#57508a')
        for y in (68, DECK - 1.5):
            p.box(0, y, LEN, y + 1.8, '#57508a')
        for y in floors[:5]:
            for x in np.arange(2, LEN - 9, 13):
                p.box(x, y + 1.4, x + 10.6, y + 9.6, '#ffdf9a' if r.random() < .55 else '#2d2658')
            p.box(0, y + 9.5, LEN, y + 11, [PINK, CYAN, GOLD][int(r.random() * 2.99)], .7)
    return Art(0, 0, LEN, TOP, 4, paint, grain=.05)


def wall(f, cam, art, a, b, z0, z1, bands=6, tone=None, al=1.):
    """Prepared art stretched over an upright wall from ground point a (left) to b (right)."""
    f._bake()
    h0, w0 = art.levels[0].shape[:2]
    for n in range(bands):
        lo, hi = n / bands, (n + 1) / bands
        quad = [(*a, mix(z1, z0, lo)), (*b, mix(z1, z0, lo)), (*b, mix(z1, z0, hi)), (*a, mix(z1, z0, hi))]
        if min(cam.q(p)[2] for p in quad) < 1.5:
            continue
        P = np.float32([cam(p) for p in quad])
        x0, y0 = np.floor(P.min(0)).astype(int) - 2
        x1, y1 = np.ceil(P.max(0)).astype(int) + 2
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if x1 <= x0 or y1 <= y0:
            continue
        side = lambda i, j: np.hypot(*(P[i] - P[j]))
        need = max((hi - lo) * h0 / max(1, side(0, 3), side(1, 2)), .55 * w0 / max(1, side(0, 1), side(3, 2)))
        level = int(cl(round(math.log2(max(1, need))), 0, len(art.levels) - 1))
        src = art.levels[level]
        h, w = src.shape[:2]
        r0, r1 = max(0, int(lo * h) - 2), min(h, int(math.ceil(hi * h)) + 2)
        S = np.float32([(0, lo * h - r0), (w, lo * h - r0), (w, hi * h - r0), (0, hi * h - r0)])
        M = cv2.getPerspectiveTransform(S, P - np.float32([x0, y0]))
        layer = cv2.warpPerspective(src[r0:r1], M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
        if tone:
            layer = cv2.multiply(layer, (tone[2], tone[1], tone[0], 1.))
        f.img[y0:y1, x0:x1] = over(f.img[y0:y1, x0:x1], layer, al)


def inside(f, cam, people=True):
    """The station behind the opening: platforms, lamps, and the bright other end."""
    b = Bag(f, cam)
    for y0 in np.arange(0, -LEN, -LEN / 9):
        y1 = y0 - LEN / 9
        k = cl(1 - (-y0) / 700)
        b.face([(-35, y0, HIGH), (35, y0, HIGH), (35, y1, HIGH), (-35, y1, HIGH)], mix_hex('#3d5f8a', '#8fd0dc', 1 - k), bias=60)
        for s in (-1, 1):
            b.face([(s * 35, y0, LOW), (s * 35, y1, LOW), (s * 35, y1, HIGH), (s * 35, y0, HIGH)], mix_hex('#2f4a78', '#7fc4d4', 1 - k), bias=55)
            b.face([(s * 35, y0, DECK), (s * 21, y0, DECK), (s * 21, y1, DECK), (s * 35, y1, DECK)], mix_hex('#a9b4d0', '#d9f0f4', 1 - k), bias=40)
            b.face([(s * 21, y0, DECK), (s * 21, y1, DECK), (s * 21, y1, LOW), (s * 21, y0, LOW)], mix_hex('#39407a', '#6fa8c0', 1 - k), bias=38)
            b.face([(s * 21.5, y0, DECK + .1), (s * 20.9, y0, DECK + .1), (s * 20.9, y1, DECK + .1), (s * 21.5, y1, DECK + .1)], GOLD, bias=36)
            b.line((s * 27, y0 - 4, HIGH - 1), (s * 27, y1 + 4, HIGH - 1), 1.2, '#eaffff', bias=20)
        b.face([(-21, y0, LOW), (21, y0, LOW), (21, y1, LOW), (-21, y1, LOW)], mix_hex('#1d1c48', '#5a90ac', 1 - k), bias=62)
    b.face([(-35, -LEN, LOW), (35, -LEN, LOW), (35, -LEN, HIGH), (-35, -LEN, HIGH)], '#c9f4f6', bias=80)
    if people:
        r = np.random.default_rng(5)
        for a, c, d in r.random((16, 3)):
            s = 1 if c > .5 else -1
            b.man(s * mix(24, 33, d), -12 - 200 * a, DECK, 5.6, top=['#ff6a8a', '#ffc94a', '#5ac8e8', '#f4efe2'][int(d * 3.99)], legs='#2a2350', skin='#e6b08c', hair='#1a1226', face=-s, dress=c < .25, long_hair=c < .25)
    b.draw()


def tower(f, cam, tone=None, people=True, inner=None):
    """The whole building, farther walls first."""
    left, right = cam.e[0] < -HALF, cam.e[0] > HALF
    if cam.e[1] > 0:
        inside(f, cam, people)
    if inner:
        b = Bag(f, cam)
        inner(b)
        b.draw()
    if right:
        wall(f, cam, side_face(), (HALF, 0), (HALF, -LEN), 0, TOP, 4, tone)
    if left:
        wall(f, cam, side_face(), (-HALF, -LEN), (-HALF, 0), 0, TOP, 4, tone)
    if cam.e[2] > TOP:
        b = Bag(f, cam)
        b.face([(-HALF, 0, TOP), (HALF, 0, TOP), (HALF, -LEN, TOP), (-HALF, -LEN, TOP)], '#3b3570')
        for y in (-60, -200, -330):
            b.box(-16, y - 30, TOP, 16, y, TOP + 16, '#6a62a0', '#4a4480', '#3a3468')
        b.draw()
    if cam.e[1] > 0:
        wall(f, cam, end_face(), (HALF, 0), (-HALF, 0), 0, TOP, 6, tone)


def beams(b, y0, y1, piers=True, dim=1., step=74, z=0.):
    """Two concrete beams, outside on piers."""
    c = [tuple(v * dim for v in col(t)[:3]) for t in ('#a9a0cc', '#6d6498', '#564e82')]
    lo, hi = min(y0, y1), max(y0, y1)
    for x in TRACKS:
        y = lo
        while y < hi:
            e = min(hi, y + 37)
            b.box(x - 1.5, y, RAIL - 5, x + 1.5, e, RAIL, *c, bias=3)
            y = e
    if piers:
        for y in np.arange(40, hi, step):
            if y < lo:
                continue
            b.box(-13, y - 2.5, RAIL - 11, 13, y + 2.5, RAIL - 5, *c, bias=4)
            b.box(-3.6, y - 3.2, -2, 3.6, y + 3.2, RAIL - 11, *c, bias=5)


def train(b, x, y, d=-1, n=4, t=0., length=46., clip=None, z=0.):
    """A monorail train that straddles its beam. y is its nose, d the direction it drives in."""
    lit = '#fff2c4'
    for k in range(n):
        y0 = y - d * k * (length + 2)
        y1 = y0 - d * length
        lo, hi = min(y0, y1), max(y0, y1)
        cut = clip is not None and lo < clip
        if cut:
            if hi <= clip + .5:
                continue
            lo = clip
        z0, z1 = RAIL - 5.5 + z, RAIL + 11.5 + z
        e = b.cam.e
        for s in (-1, 1):
            X = x + s * 4.9
            if (e[0] - X) * s > 0:
                for a, c, tone in ((z0, z0 + 4.4, '#6f7fa4'), (z0 + 4.4, z0 + 7.0, '#26b56a'), (z0 + 7.0, z0 + 8.6, '#eef2fa'), (z0 + 8.6, z0 + 14.0, '#2a2a4a'), (z0 + 14.0, z1, '#eef2fa')):
                    b.face([(X, lo, a), (X, hi, a), (X, hi, c), (X, lo, c)], tone, bias=-.2)
                for q in range(6):
                    u0 = mix(lo, hi, (q + .14) / 6)
                    u1 = mix(lo, hi, (q + .86) / 6)
                    b.face([(X + s * .05, u0, z0 + 9.0), (X + s * .05, u1, z0 + 9.0), (X + s * .05, u1, z0 + 13.6), (X + s * .05, u0, z0 + 13.6)], lit, bias=-.6)
                    for m in range(2):
                        g = mix(u0, u1, .3 + .4 * m)
                        b.line((X + s * .1, g, z0 + 9.0), (X + s * .1, g, z0 + 11.4), 1.1, '#5a3a5a', bias=-.9)
        if e[2] > z1:
            b.face([(x - 4.9, lo, z1), (x + 4.9, lo, z1), (x + 4.9, hi, z1), (x - 4.9, hi, z1)], '#b9c2dc', bias=-.5)
        elif e[2] < z0:
            b.face([(x - 4.9, lo, z0), (x + 4.9, lo, z0), (x + 4.9, hi, z0), (x - 4.9, hi, z0)], '#3a3a60', bias=-.1)
        for end, s in ((lo, -1), (hi, 1)):
            if (e[1] - end) * s > 0 and not (cut and s < 0):
                nose = (k == 0 and s == d)
                tail = (k == n - 1 and s == -d)
                b.face([(x - 4.9, end, z0), (x + 4.9, end, z0), (x + 4.9, end, z1), (x - 4.9, end, z1)], '#dfe5f2' if nose or tail else '#8f98ba', bias=-.3)
                if nose or tail:
                    b.call((x, end + s * .1, z0), lambda p, nose=nose: cab(p, nose, t), bias=-2)


def cab(p, nose, t):
    """The face of the train."""
    p.poly(curve([(-4.9, 0), (-4.9, 12), (-4.2, 16.4), (0, 17.1), (4.2, 16.4), (4.9, 12), (4.9, 0)], 6, False), '#f2f5fc')
    p.poly([(-4.9, 4.4), (4.9, 4.4), (4.9, 7.0), (-4.9, 7.0)], '#26b56a')
    p.poly(curve([(-4.1, 8.3), (-4.0, 12.6), (-3.2, 14.0), (3.2, 14.0), (4.0, 12.6), (4.1, 8.3)], 5, False), '#1b1d3c')
    p.poly([(-3.3, 9), (-1.2, 9), (.6, 13.3), (-3.0, 13.3)], '#4a5a8a', .8)
    p.box(-2.6, 14.5, 2.6, 16.1, '#ffb84a' if nose else '#3a2a3a')
    p.box(-4.9, 0, -1.9, 3.6, '#59648c')
    p.box(1.9, 0, 4.9, 3.6, '#59648c')
    for s in (-1, 1):
        if nose:
            p.disc(s * 3.4, 5.7, .95, '#ffffff')
            p.lamp(s * 3.4, 5.7, 9, '#fff6d8', .55)
        else:
            p.disc(s * 3.4, 5.7, .85, '#ff2f4a')
            p.lamp(s * 3.4, 5.7, 7, '#ff2f4a', .6)


# --- the city -----------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def block_art(n):
    """Far towers, nearly lost in the fog, with edges of neon."""
    def paint(p):
        r = np.random.default_rng(20 + n)
        w, h = [60, 84, 52, 100, 70, 46][n], [420, 330, 520, 270, 380, 460][n]
        p.box(-w / 2, 0, w / 2, h, ['#3a2a6a', '#332663', '#402c6e', '#382868', '#2f2560', '#3d2a66'][n])
        p.box(w * .18, 0, w / 2, h, '#1d1646', .4)
        for y in np.arange(8, h - 8, 9):
            for x in np.arange(-w / 2 + 3, w / 2 - 5, 7):
                if r.random() < .42:
                    p.box(x, y, x + 4.4, y + 5, ['#ffd68a', '#ff9ac8', '#8fe0ff', '#fff0c8'][r.integers(4)], .30 + .6 * r.random())
        tone = [PINK, CYAN, GOLD, '#b070ff', CYAN, PINK][n]
        for x in (-w / 2, w / 2):
            p.line([(x, 0), (x, h)], tone, 1.6, .9)
        p.line([(-w / 2, h), (w / 2, h)], tone, 2.2)
        if n % 2 == 0:
            p.poly([(-w * .3, h), (0, h + 46), (w * .3, h)], '#3a2a6a', edge=tone, ew=1.6)
            p.line([(0, h + 46), (0, h + 80)], tone, 1.4)
        for y in np.arange(30, h, 74):
            p.line([(-w / 2, y), (w / 2, y)], tone, 1.1, .55)
    return Art(-54, 0, 54, 620, 3, paint)


@functools.lru_cache(None)
def hill_art():
    """Houses that climb the slope on top of each other."""
    def paint(p):
        r = np.random.default_rng(9)
        p.poly(curve([(-500, 0), (-500, 250), (-360, 285), (-200, 225), (-60, 150), (60, 66), (150, 0)], 10, False), '#1f1a48')
        top = lambda x: float(np.interp(x, [-500, -360, -200, -60, 60, 150], [250, 285, 225, 150, 66, 0]))
        rows = []
        for _ in range(260):
            x = r.uniform(-495, 130)
            y = top(x) * r.uniform(0, .98)
            rows.append((y, x, r.uniform(16, 34), r.uniform(18, 46), r.integers(5), r.random()))
        for y, x, w, h, k, q in sorted(rows, key=lambda v: -v[0]):
            p.box(x, y - 6, x + w, y + h, ['#4a3a78', '#3f3470', '#553f78', '#463a80', '#3a3068'][k])
            p.box(x + w * .6, y - 6, x + w, y + h, '#15103a', .35)
            p.poly([(x - 2, y + h), (x + w / 2, y + h + 7), (x + w + 2, y + h)], '#2c2458')
            for a in np.arange(x + 3, x + w - 4, 6):
                for b in np.arange(y, y + h - 5, 8):
                    if r.random() < .5:
                        p.box(a, b, a + 3.4, b + 4.4, ['#ffd68a', '#ffb25a', '#ff9ac8', '#9fe8ff'][r.integers(4)], .5 + .5 * r.random())
            if q < .12:
                p.box(x + 2, y + h * .3, x + 4.4, y + h * .9, [PINK, CYAN, GOLD, LIME][k % 4])
        for _ in range(150):
            x = r.uniform(-495, 120)
            p.disc(x, top(x) * r.uniform(.1, 1.0), r.uniform(5, 13), ['#1d3a4a', '#244a50', '#1a2f48'][r.integers(3)], .9)
    return Art(-500, -10, 150, 340, 3, paint)


def sprite(f, cam, art, x, y, z, grow=1., a=1., tone=None):
    """A flat drawing that stands in space and faces us."""
    q = cam.q((x, y, z))
    if q[2] < 8:
        return
    (sx, sy), s = cam((x, y, z)), cam.scale((x, y, z)) * grow
    ax0, ay0, ax1, ay1 = art.box
    x0, x1, y0, y1 = sx + ax0 * s, sx + ax1 * s, sy - ay1 * s, sy - ay0 * s
    u0, v0, u1, v1 = max(0, int(x0)), max(0, int(y0)), min(W, int(x1) + 2), min(H, int(y1) + 2)
    if u1 <= u0 or v1 <= v0:
        return
    level = 0
    while level < len(art.levels) - 1 and s <= art.ppf / 2 ** (level + 1):
        level += 1
    src, k = art.levels[level], s / (art.ppf / 2 ** level)
    f._bake()
    layer = cv2.warpAffine(src, np.float32([[k, 0, x0 - u0], [0, k, y0 - v0]]), (u1 - u0, v1 - v0), flags=cv2.INTER_LINEAR)
    if tone:
        layer = cv2.multiply(layer, (tone[2], tone[1], tone[0], 1.))
    f.img[v0:v1, u0:u1] = over(f.img[v0:v1, u0:u1], layer, a)


BOX = (-1400, -1600, 1800, 1400)


@functools.lru_cache(None)
def street_map():
    """Wet road, the bank, and the Jialing river in the last channel."""
    def ground(p):
        r = np.random.default_rng(3)
        p.box(*BOX, '#2a2048')
        p.box(-1400, -1600, -70, 1400, '#1d1a3a')
        p.box(46, -1600, 120, 1400, '#3a3058')
        for y in np.arange(-1600, 1400, 42):
            p.box(81, y, 84, y + 22, '#e6dcff', .8)
        p.box(46, -1600, 48, 1400, '#b9a8e0')
        p.box(118, -1600, 121, 1400, '#b9a8e0')
        p.box(-70, 30, 46, 1400, '#332a54')
        for _ in range(900):
            x, y = r.uniform(-70, 190), r.uniform(-1600, 1400)
            p.disc(x, y, r.uniform(1, 9), ['#5a3a78', '#2a2048', '#6a4488'][r.integers(3)], .5, squash=.6)
        for _ in range(240):
            x, y = r.uniform(122, 190), r.uniform(-1600, 1400)
            p.disc(x, y, r.uniform(4, 11), ['#244a50', '#1d3a4a', '#2f5a58'][r.integers(3)])
    out = Art(*BOX, .6, ground, grain=.06).levels[0].copy()
    out[..., 3] = Art(*BOX, .6, lambda p: p.box(192, -1600, 1800, 1400, '#ffffff')).levels[0][..., 3]
    return out


def city(f, cam, far=True, ground=True, hill=True, dens=1., wet=True):
    """Sky, far towers in layers of fog, the hill, the road and the river."""
    dome(f, cam, NIGHT, sun=np.array([.35, -.93, .05], np.float32), glow=(('#ff5aa0', 5, .30),))
    if far:
        for layer, (dist, n, tone, a) in enumerate(((3400, 15, (.95, .62, .98), .55), (2300, 12, (.86, .70, 1.06), .8), (1500, 9, (.92, .86, 1.10), 1.))):
            r = np.random.default_rng(30 + layer)
            for k in range(n):
                an = math.radians(mix(-64, 64, (k + .5 * r.random()) / n))
                x, y = cam.e[0] + dist * math.sin(an), cam.e[1] - dist * math.cos(an)
                if layer == 2 and -260 < x < 180:
                    continue
                sprite(f, cam, block_art(int(r.integers(6))), x, y, -40, grow=[1.9, 1.5, 1.1][layer] * r.uniform(.75, 1.2), a=a, tone=tone)
            hy = cam((cam.e[0], cam.e[1] - dist, 0))[1]
            fog(f, hy - 420 / (layer + 1), hy + 190, ['#a8408a', '#7a3a8f', '#5a3a8a'][layer], .62 * dens, 14 + 9 * layer)
    if ground:
        land(f, cam, street_map(), BOX, '#6a2f74', 1500, water='#1a1440', sky=NIGHT, t=f.t, wave=60.)
    if hill:
        sprite(f, cam, hill_art(), -120, -330, 0, 1.15)
        sprite(f, cam, hill_art(), -190, -90, 0, .95)


def lamps(f, cam, y=(30, 140, 260), x=(50,), a=.5):
    for X in x:
        for Y in y:
            if cam.q((X, Y, 24))[2] > 6:
                sx, sy = cam((X, Y, 24))
                f.s.glow(sx, sy, 90 * min(4, cam.scale((X, Y, 24)) / 3), (1, .72, .4), a)


def shiny(f, y0, k=.35):
    """Wet ground mirrors what is above the line y0 (screen)."""
    f._bake()
    y0 = int(y0)
    n = min(H - y0, y0)
    if n < 8:
        return
    y = np.arange(n, dtype=np.float32)
    shift = (2 + y * .02) * np.sin(y * .31 - f.t * 3) + (1 + y * .015) * np.sin(y * .083 + f.t * 2)
    mx = np.repeat(np.arange(W, dtype=np.float32)[None], n, 0) + shift[:, None]
    my = np.repeat((y0 - 1 - y)[:, None], W, 1)
    up = cv2.GaussianBlur(cv2.remap(f.img, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), (3, 25), 0)
    a = (k * np.clip(1 - y / n * .7, 0, 1) * np.clip(y / 20, 0, 1))[:, None, None]
    f.img[y0:y0 + n] = np.clip(f.img[y0:y0 + n] * (1 - a * .6) + up * a, 0, 255).astype(np.uint8)


def sign(f, text, y, size, tone, k=1., n=0, x=W / 2):
    """A neon sign made of the headline letters."""
    if f.clean or k <= 0:
        return
    v = k * flickering(f.t, n)
    f.s.glow(x, y - size * .35, size * 2.6, col(tone)[:3], .30 * v)
    f.s.text(text, x, y, size, mix_hex(tone, '#ffffff', .25), v, outline=.10, fit=980)


def cross(f, k, x=W / 2, y=820, r=330):
    """A red neon cross over a wrong answer."""
    if k <= 0:
        return
    with paper(f) as p:
        for a, b in (((-1, -1), (1, 1)), ((1, -1), (-1, 1))):
            e = (mix(a[0], b[0], cl(k * 2 if a[0] < 0 else k * 2 - 1)), mix(a[1], b[1], cl(k * 2 if a[0] < 0 else k * 2 - 1)))
            if (k > .5 or a[0] < 0):
                tube(p, [(x + a[0] * r, y + a[1] * r), (x + e[0] * r, y + e[1] * r)], '#ff2f4a', 34)
    f.s.glow(x, y, r * 2, (1, .15, .25), .35 * k)


def scene(f, cam, trains=(), far=True, dens=1., outer=True, tone=None, hill=True, to=620, people=True):
    """City, building, track and trains, each in front of what it hides. trains: (track, nose, direction)."""
    city(f, cam, far=far, dens=dens, hill=hill)
    def inner(b):
        for x in TRACKS:
            for y in np.arange(-LEN, 0, LEN / 8):
                b.box(x - 1.5, y, RAIL - 5, x + 1.5, y + LEN / 8, RAIL, '#a9a0cc', '#6d6498', '#564e82', bias=3)
        for x, y, d in trains:
            train(b, x, y, d, 4, f.t)
    tower(f, cam, tone, people, inner)
    b = Bag(f, cam)
    if outer:
        beams(b, 0, to)
    for x, y, d in trains:
        train(b, x, y, d, 4, f.t, clip=0.)
    return b


def finish(f, rain=100, bloom=.7):
    f.bloom(bloom, 170)
    drizzle(f, rain)


# === the story ========================================================================================================
def s0(f, i=0):
    """Under the track, in the rain: the train goes over our heads and into the wall of windows."""
    t, u = f.t, wind(f, 0)
    cam = Cam((mix(86, 74, u), mix(176, 150, u), mix(20, 24, u)), (mix(4, 0, u), -6, mix(92, 96, u)), 82, roll=-3)
    y = mix(64, -46, u ** 1.1)
    b = scene(f, cam, [(TRACKS[1], y, -1)])
    b.draw()
    x0, y0 = cam((0, 0, 30))
    fog(f, 1180, 2100, '#9a4a94', .55, 30)
    fog(f, 700, 1150, '#b04a90', .22, 22)
    shiny(f, 1560, .5)
    finish(f, 130, .8)
    if i == 0:
        title(f, 0, 'LOOK UP', 330, 290, delay=-.6)


def s1(f, i):
    """The whole building, and its floors counted."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(150, 120, u), mix(400, 380, u), mix(70, 90, u)), (4, -30, 102), 50)
    b = scene(f, cam, [(TRACKS[1], mix(40, 210, u), 1), (TRACKS[0], mix(330, 60, u), -1)])
    b.draw()
    fog(f, 1250, 2000, '#8f4492', .5, 24)
    finish(f, 90)
    k = cl((f.since(i) - .40 * (f.q[i][1] - f.q[i][0])) / .8)
    n = min(19, int(19 * k + .01))
    with paper(f) as p:
        for m in range(n):                                                                             # one bar of light for every floor
            z = (floors[m] + 1) if m < 8 else HIGH + 10.45 * (m - 8) + 1
            h = 9.4
            a, c = cam((-HALF - 3, 1, z)), cam((-HALF - 3, 1, z + h))
            on = 5 <= m <= 7
            hot = on and at(f, i, .62 + .08 * (m - 5), .15)
            tone = PINK if hot else '#8f7fd0'
            p.box(min(a[0], c[0]) + 14, c[1] + 3, min(a[0], c[0]) + (74 if hot else 46), a[1] - 3, tone)
            if hot:
                q = [cam((x, .5, z_)) for x, z_ in ((-35, LOW), (35, LOW), (35, HIGH), (-35, HIGH))]
                if m == 7:
                    tube(p, q + [q[0]], PINK, 11, 1)
    if not f.clean:
        z8 = cam((-HALF - 3, 1, 78))
        f.s.text('6-7-8', z8[0] + 190, z8[1] + 30, 130, col(PINK)[:3], at(f, i, .80, .2), outline=.12) if False else None
    f.big(i, '19 FLOORS' if k < 1 or at(f, i, .62, .01) < 1 else '6 - 7 - 8', y=330, size=240, colour=WHITE if at(f, i, .62, .01) < 1 else '#ff8ac0', delay=.3 if at(f, i, .62, .01) < 1 else -3)


ROOMS = ['#ffcf8a', '#ffb4c8', '#a9e4ea', '#ffe3a8', '#c9b4ff', '#b8f0b0']


def flat(p, x, y, w, h, n, t, shake=0.):
    """One apartment, cut open."""
    tone = ROOMS[n % 6]
    p.box(x, y, x + w, y + h, p.shade(0, y, 0, y + h, [(0, mix_hex(tone, '#5a3050', .25)), (1, tone)]))
    p.box(x, y, x + w, y + .6, '#7a4a5a')
    lx = x + w * .5 + shake * math.sin(t * 31 + n)
    p.line([(x + w * .5, y + h), (lx, y + h - 1.8)], '#5a3a5a', .10)
    p.poly([(lx - .9, y + h - 2.6), (lx + .9, y + h - 2.6), (lx + .3, y + h - 1.7), (lx - .3, y + h - 1.7)], '#fff6d0')
    p.lamp(lx, y + h - 2.6, 5, '#fff0b0', .55)
    k = n % 6
    j = shake * .25 * math.sin(t * 47 + n * 2)
    if k == 0:                                                                                           # television
        p.box(x + 1, y + .6, x + 4.4, y + 2, '#6a3a5a')
        p.box(x + 1.1, y + 2.1 + j, x + 4.3, y + 4.4 + j, '#1b1838')
        p.box(x + 1.3, y + 2.3 + j, x + 4.1, y + 4.2 + j, ['#5ac8ff', '#8fe8ff', '#ff8ab4'][int(t * 2.5) % 3])
        p.box(x + w - 6, y + .6, x + w - 1, y + 2.1, '#b0486a', r=.4)
        for q in (0, 2.2):
            figure(p, x + w - 4.9 + q, y + .9 + abs(j), 5.0, top=['#3f8fc4', '#ffc94a'][int(q > 0)], legs='#2a2350', skin='#e6b08c', hair='#1a1226', face=-1, sit=True, long_hair=q > 0, arms=((-50, -20), (-60, -40)))
    elif k == 1:                                                                                         # a bed
        p.box(x + 1, y + .6, x + w - 1.6, y + 1.7, '#7a3a5a')
        p.box(x + 1, y + 1.7 + j, x + w - 1.6, y + 2.7 + j, '#f4efe2', r=.3)
        p.poly(curve([(x + 3.0, y + 2.6 + j), (x + 5, y + 3.7 + j), (x + w - 3, y + 3.3 + j), (x + w - 1.8, y + 2.6 + j)], 6), '#5a78d0')
        p.disc(x + 2.3, y + 3.1 + j, .55, '#e6b08c')
        p.poly(curve([(x + 1.7, y + 3.1 + j), (x + 2.0, y + 3.7 + j), (x + 2.6, y + 3.6 + j), (x + 2.3, y + 3.4 + j)], 5), '#1a1226')
    elif k == 2:                                                                                         # plants
        for q in range(3):
            X = x + 1.8 + 2.2 * q
            p.box(X - .6, y + .6, X + .6, y + 1.6, '#c4603a')
            for m in range(5):
                a = math.radians(50 + 20 * m + 4 * math.sin(t * 2 + q))
                p.line([(X, y + 1.5), (X + 1.6 * math.cos(a), y + 1.5 + 1.9 * math.sin(a))], ['#3f9a5a', '#5fbf6a'][m % 2], .3)
        figure(p, x + w - 2.4, y + .6, 5.4, top='#ff6a8a', legs='#4a3a78', skin='#e6b08c', hair='#1a1226', face=-1, dress=True, long_hair=True, arms=((6, 10), (-50, -30)))
    elif k == 3:                                                                                         # the kitchen
        p.box(x + 1, y + .6, x + 6.4, y + 3.1, '#8fb4c4')
        p.box(x + 1, y + 3.1, x + 6.4, y + 3.4, '#f4efe2')
        p.poly(curve([(x + 2, y + 3.5 + j), (x + 4.2, y + 3.5 + j), (x + 4.5, y + 4.1 + j), (x + 1.7, y + 4.1 + j)], 4), '#3a3450')
        for q in range(4):
            s = (t * .8 + q / 4) % 1
            p.disc(x + 3.1 + .5 * math.sin(s * 9 + q), y + 4.2 + 2.3 * s, .2 + .4 * s, '#ffffff', .6 * (1 - s))
        figure(p, x + w - 2.6, y + .6, 5.6, top='#f4efe2', legs='#2a2350', skin='#e6b08c', hair='#1a1226', face=-1, arms=((-20, 8 + 12 * math.sin(t * 5)), (-50, -20)))
    elif k == 4:                                                                                         # a child and a cat
        p.box(x + 1, y + .6, x + 4, y + 3.4, '#8a5a9a')
        for q in range(3):
            p.box(x + 1.3 + .9 * q, y + 3.4 + j, x + 1.9 + .9 * q, y + 4.6 + j, [PINK, CYAN, GOLD][q])
        figure(p, x + w - 4.2, y + .6, 3.8, top='#ffc94a', legs='#3f6a9a', skin='#e6b08c', hair='#1a1226', face=-1, arms=((50 + 20 * math.sin(t * 4), 70), (30, 50)))
        c = x + w - 1.6
        p.disc(c, y + 1.2, .7, '#2a1c38')
        p.disc(c - .5, y + 2.0, .42, '#2a1c38')
        p.line([(c + .6, y + 1), (c + 1.0, y + 2.0 + .3 * math.sin(t * 3))], '#2a1c38', .22)
    else:                                                                                                # a piano
        p.box(x + 1, y + .6, x + 5.2, y + 4.4 + j, '#2a1c38')
        p.box(x + 4.6, y + 2.3, x + 6.0, y + 2.7, '#f4efe2')
        figure(p, x + w - 2.8, y + .6, 5.2, top='#b070ff', legs='#2a2350', skin='#e6b08c', hair='#1a1226', face=-1, sit=True, long_hair=True, arms=((-28 + 9 * math.sin(t * 9), 0), (-32 - 9 * math.sin(t * 9), -4)))


def stack(p, t, x0=-42, n0=8, rows=5, cols=6, shake=0., seed=0, y0=HIGH):
    """Apartments on top of the station, cut open."""
    w, h = 84 / cols, 10.45
    for r_ in range(rows):
        for c in range(cols):
            dx = shake * .5 * math.sin(t * 29 + r_)
            flat(p, x0 + w * c + .5 + dx, y0 + 1.2 + h * r_, w - 1, h - 1.3, (r_ * 5 + c * 2 + seed) % 6, t, shake)
        p.box(x0 + shake * .5 * math.sin(t * 29 + r_), y0 + h * r_, x0 + 84 + shake * .5 * math.sin(t * 29 + r_), y0 + h * r_ + 1.2, '#b9aee0')
    for c in range(cols + 1):
        p.box(x0 + w * c - .5, y0, x0 + w * c + .5, y0 + h * rows, '#8f83bc')


def profile_train(p, x, z, t, lit=True, d=1, n=3):
    """The train from the side: x is the middle, z the top of the beam."""
    for k in range(n):
        X = x - d * 48 * k
        p.poly(curve([(X - 22.6, z - 5), (X - 23, z + 7), (X - 21, z + 11.4), (X + 21, z + 11.4), (X + 23, z + 7), (X + 22.6, z - 5)], 6), '#eef2fa')
        p.box(X - 22.7, z - 5, X + 22.7, z - .6, '#6f7fa4')
        p.box(X - 22.8, z - .6, X + 22.8, z + 1.8, '#26b56a')
        for q in range(6):
            a = X - 20 + 7 * q
            p.box(a, z + 3.4, a + 5.4, z + 8.8, '#fff2c4', r=.6)
            p.disc(a + 1.6, z + 5.2, .9, '#5a3a5a')
            p.box(a + .6, z + 3.4, a + 2.6, z + 4.6, '#5a3a5a')
            if q % 2:
                p.disc(a + 4, z + 5.4, .9, '#3a2a4a')
                p.box(a + 3, z + 3.4, a + 5, z + 4.8, '#3a2a4a')


def s2(f, i):
    """Cut open: dinner, television, a bed. Underneath, the 8:15."""
    t, u = f.t, wind(f, i)
    f.view(mix(-6, 2, u), mix(109, 111, u), mix(15.6, 16.6, u), 900)
    f.sky([(40, '#4a2468'), (100, '#2a1850'), (200, '#0e0a2a')])
    with f.world() as p:
        p.box(-60, 20, 60, HIGH, p.shade(0, 20, 0, HIGH, [(0, '#2f4a78'), (1, '#8fd4de')]))
        for x in np.arange(-56, 60, 14):
            p.box(x, 20, x + 1.2, HIGH, '#57508a')
        p.box(-60, DECK - 1.6, 60, DECK - .4, '#d9f0f4')
        x = mix(-120, 210, cl((f.since(i) + .25) / 2.1))
        for m in range(-3, 5):
            p.box(m * 20 - 1, RAIL - 5, m * 20 + 19.4, RAIL, '#a9a0cc')
        profile_train(p, x, RAIL, t)
        p.box(-60, 20, 60, LOW, '#2d2658')
        for q in range(9):
            p.box(-58 + 13 * q, LOW - 10.4, -47.5 + 13 * q, LOW - 1.6, '#ffdf9a')
            p.box(-58 + 13 * q, LOW - 10.4, -47.5 + 13 * q, LOW - 8.2, ['#b0486a', '#3f8fc4', '#8a5a9a'][q % 3])
        p.box(-60, LOW - 1.4, 60, LOW, PINK)
        p.box(-60, 69.4, 60, 70.6, '#d9f0f4')
        for q, s in enumerate((-36, -18, 8, 30)):
            figure(p, s, 71, 5.6, top=['#ff6a8a', '#ffc94a', '#5ac8e8', '#f4efe2'][q], legs='#2a2350', skin='#e6b08c', hair='#1a1226', face=1 if q % 2 else -1)
        p.box(-60, HIGH - 1.4, 60, HIGH + .2, '#b9aee0')
        stack(p, t)
    finish(f, 0, .5)
    title(f, i, 'HOME', 330, 290)


def s3(f, i):
    """The hole from close by, and a question of neon."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(-40, -22, u), mix(150, 118, u), mix(92, 88, u)), (0, 0, 82), 64, roll=2)
    b = scene(f, cam, [(TRACKS[0], mix(-170, 30, u), 1)])
    b.draw()
    k = at(f, i, .30, .3)
    with paper(f) as p:
        q = [cam((x, .5, z)) for x, z in ((-35.5, LOW - .5), (35.5, LOW - .5), (35.5, HIGH + .5), (-35.5, HIGH + .5))]
        n = [q[0], q[1], q[2], q[3], q[0]]
        m = 4 * k
        pts = [n[0]]
        for s in range(4):
            if m > s:
                e = min(1, m - s)
                pts.append((mix(n[s][0], n[s + 1][0], e), mix(n[s][1], n[s + 1][1], e)))
        if len(pts) > 1:
            tube(p, pts, PINK, 14, 1, flickering(t, 2))
    fog(f, 1300, 2000, '#8f4492', .45, 24)
    finish(f, 90)
    sign(f, 'WHO CUT IT?', 340, 230, PINK, at(f, i, .15, .2), 1)


def wrong(f, i, n):
    """Number of the wrong answer."""
    if f.clean:
        return
    k = at(f, i, 0, .2) * (1 - at(f, i, .36, .2))
    f.s.text('WRONG', W / 2, 330, 190, WHITE, k, outline=.1)
    f.s.text(f'ANSWER {n}', W / 2, 520, 190, col(GOLD)[:3], k, outline=.1)


def s4(f, i):
    """An old house, a giant saw, and what would follow."""
    t, u = f.t, wind(f, i)
    a = f.since(i)
    d = f.q[i][1] - f.q[i][0]
    saw = at(f, i, .24, 1.1)
    fall = cl((a - .58 * d) / .7) ** 2
    f.view(0, mix(104, 100, u), mix(7.3, 7.8, u), 940)
    f.sky([(0, '#5a2468'), (60, '#a23a7e'), (130, '#45246c'), (250, '#0e0a2a')])
    f.art(hill_art(), -40, -10, scale=.55, tone=(.8, .8, .9))
    fog(f, 900, 1900, '#8f4492', .5, 20)
    e = end_face()
    f.art(e, 0, 0, keep=None) if saw <= 0 else None
    if saw > 0:
        f.art(crop(e, 0, LOW), 0, 0)
        f.art(crop(e, HIGH, TOP), 0, HIGH - 44 * fall, turn=-9 * fall, pivot=(0, HIGH))
    with f.world() as p:
        y0, y1 = LOW, HIGH
        if fall < .02:                                                                                 # the floors that are still there
            x = mix(-42, 42, saw)
            p.box(x, y0, 42, y1, '#5b4f8e')
            for z in (LOW + 1, 69, 85):
                for m in np.arange(-38, 38, 12.6):
                    if m > x:
                        p.box(m, z + 2, m + 7.6, z + 8, '#ffd68a')
                p.box(x, z - .8, 42, z + .2, '#8f83bc')
            p.line([(x, y0), (x, y1)], '#fff2c4', 1)
        p.box(-200, -60, 200, 0, '#1d1440')
        if 0 < saw < 1 or fall < .2:
            x, y, R = mix(-52, 52, saw), 79, 25                                                         # the saw
            q = a * 13
            p.poly([(x + (R + (3 if m % 2 else 0)) * math.cos(q + m * math.pi / 24), y + (R + (3 if m % 2 else 0)) * math.sin(q + m * math.pi / 24)) for m in range(48)], '#cfd6ea', 1 - cl(fall * 5))
            p.disc(x, y, R * .55, '#8f98ba', 1 - cl(fall * 5))
            p.disc(x, y, 4, RED_, 1 - cl(fall * 5))
            r = np.random.default_rng(3)
            for b, c, g in r.random((40, 3)):
                s = (b + t * 2.2) % 1
                p.line([(x - 50 * s * c, y - 24 + 40 * s * g - 30 * s * s), (x - 50 * s * c - 3, y - 24 + 40 * s * g - 30 * s * s + 1)], GOLD, .8, (1 - s) * (1 - cl(fall * 5)) * (saw < 1))
    if 0 < fall < 1:
        f.shake(9 * fall)
    if fall > .3:
        f.puffs(0, 60, 34, 70, 110, 20, '#b98ac0', .5 * (1 - u * .5), .7, seed=3)
    finish(f, 70)
    wrong(f, i, 1)
    cross(f, at(f, i, .80, .25))


RED_ = '#ff2f4a'


def crop(art, z0, z1):
    """A horizontal part of a finished drawing."""
    key = (id(art), z0, z1)
    if key not in _cut:
        (ax0, ay0, ax1, ay1), p = art.box, art.ppf
        a = art.levels[0][int((ay1 - z1) * p):int((ay1 - z0) * p)]
        out = object.__new__(Art)
        out.box, out.ppf, out.levels = (ax0, z0, ax1, z0 + a.shape[0] / p), p, Art._pyramid(np.ascontiguousarray(a))
        _cut[key] = out
    return _cut[key]


_cut = {}


def s5(f, i):
    """Only the track in the fog, and a house that is laid around it, brick by brick."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .26, 1.5)
    cam = Cam((mix(120, 104, u), mix(270, 250, u), mix(74, 82, u)), (0, -20, 88), 62)
    city(f, cam)
    b = Bag(f, cam)
    beams(b, -LEN, 620)
    for y in np.arange(-LEN + 30, 0, 74):
        b.box(-3.6, y, -2, 3.6, y + 6, RAIL - 5, '#a9a0cc', '#6d6498', '#564e82', bias=5)
    train(b, TRACKS[1], mix(190, -20, u), -1, 4, t)
    b.draw()
    r = np.random.default_rng(6)
    b = Bag(f, cam)
    for row in range(36):                                                                                # bricks fly in
        for c in range(14):
            q = r.random(4)
            z, x = 6 * row, -42 + 6 * c
            if LOW < z + 3 < HIGH and -35 < x + 3 < 35:
                continue
            e = eo(cl((k * 1.5 - .9 * (row / 36) - .25 * q[0]) / .28))
            if e <= 0:
                continue
            o = (1 - e) * 1
            X, Y, Z = x + o * (q[1] - .5) * 260, o * 170 * q[2], z + o * (q[3] - .2) * 200
            tone = ['#8a5aa8', '#7a4f9a', '#9a68b4'][(row + c) % 3]
            b.face([(X, Y, Z), (X + 5.6, Y, Z), (X + 5.6, Y, Z + 5.6), (X, Y, Z + 5.6)], tone, edge='#3a2468', ew=1.2)
    b.draw()
    b = Bag(f, cam)
    train(b, TRACKS[1], mix(190, -20, u), -1, 4, t, clip=2.)
    beams(b, 2, 620)
    b.draw()
    fog(f, 1250, 2000, '#8f4492', .5, 24)
    finish(f, 90)
    wrong(f, i, 2)
    cross(f, at(f, i, .80, .25))


def s6(f, i):
    """The place, cut across: hill, one strip of flat ground, river."""
    t, u = f.t, wind(f, i)
    f.view(mix(20, 14, u), mix(70, 66, u), mix(4.7, 5.1, u), 1040)
    f.sky([(0, '#a23a7e'), (60, '#7a2f7c'), (170, '#2f1a5c'), (330, '#0e0a2a')])
    for k, (x, n, g) in enumerate(((-90, 0, .6), (-20, 4, .5), (60, 2, .62), (120, 1, .55), (20, 5, .7))):
        f.art(block_art(n), x, 0, scale=g * .8, a=.45)
    fog(f, 700, 1500, '#a8408a', .7, 20)
    f.art(hill_art(), -74, -2, scale=.74)
    k1, k2, k3 = at(f, i, .04, .4), at(f, i, .36, .4), at(f, i, .66, .4)
    with f.world() as p:
        p.poly([(-300, 0), (64, 0), (74, -14), (150, -40), (300, -52), (300, -400), (-300, -400)], p.shade(0, 0, 0, -120, [(0, '#4a3260'), (.3, '#33224c'), (1, '#160e2c')]))
        r = np.random.default_rng(3)
        for a, b, c in r.random((130, 3)):
            x, y = -160 + 320 * a, -8 - 110 * b
            if x < 60 or y < -50:
                p.disc(x, y, 1 + 3 * c, ['#5f4478', '#2a1c44', '#6f5080'][int(c * 2.9)], .7, squash=.6)
        xs = np.arange(62, 300, 4)                                                                     # the river
        p.poly([(x, -13 + .8 * math.sin(x * .2 + t * 2.4)) for x in xs] + [(300, -52), (150, -40), (74, -14)], p.shade(0, -12, 0, -50, [(0, '#3f7fb4'), (1, '#1a2a5c')]))
        p.line([(x, -13 + .8 * math.sin(x * .2 + t * 2.4)) for x in xs], '#bfeaff', 1)
        p.poly([(84, -11), (116, -11), (111, -16), (90, -16)], '#7a3a4a')                                # a river boat with lanterns
        for m in range(5):
            p.disc(88 + 6 * m, -7.5, 1.4, GOLD)
            p.lamp(88 + 6 * m, -7.5, 8, GOLD, .5)
        if k1 > 0:
            tube(p, [(-42, .6), (mix(-42, 42, k1), .6)], GOLD, 2.4, 1)
            for x in (-42, 42):
                tube(p, [(x, 0), (x, 46 * k1)], GOLD, 1.6, .8)
        person_ = lambda x, n, face: figure(p, x, 1, 13, top=['#ffc94a', '#5ac8e8'][n], legs='#2a2350', skin='#e6b08c', hair='#1a1226', face=face, arms=((20 + 8 * math.sin(t * 2), 34), (-60, -40)))
        person_(-12, 0, 1)
        person_(12, 1, -1)
        p.poly([(-7, 7.6), (7, 7.6), (9, 12), (-9, 12)], '#f4efe2')
    finish(f, 90)
    f.label('HILL', -50, 122, 200, LIME, k2)
    f.label('RIVER', 92, 16, 170, CYAN, k3, dx=-30)
    title(f, i, 'ONE STRIP', 330, 230)


def outline_tower(p, a, k=1., x=0., y=0., tone=PINK, w=1.6):
    """A plan of the apartment house in light."""
    for z in [0, *[11.4 * n for n in range(1, 19)], TOP][:int(20 * k + .01)]:
        tube(p, [(x - 36, y + z), (x + 36, y + z)], tone, w * .5, a * .8)
    for s in (-36, -12, 12, 36):
        tube(p, [(x + s, y), (x + s, y + TOP * k)], tone, w, a)


def outline_station(p, a, t, x=0., y=0., tone=CYAN, w=1.6):
    tube(p, [(x - 64, y + RAIL), (x + 64, y + RAIL)], tone, w, a)
    tube(p, [(x - 64, y + RAIL - 6), (x + 64, y + RAIL - 6)], tone, w, a)
    for s in (-44, 0, 44):
        tube(p, [(x + s - 3, y), (x + s - 3, y + RAIL - 6)], tone, w * .8, a)
        tube(p, [(x + s + 3, y), (x + s + 3, y + RAIL - 6)], tone, w * .8, a)
    tube(p, [(x - 50, y + RAIL - 2), (x - 50, y + RAIL + 13), (x + 46, y + RAIL + 13), (x + 52, y + RAIL + 5), (x + 52, y + RAIL - 2)], tone, w, a)
    for s in range(7):
        q = x - 44 + 13 * s
        tube(p, [(q, y + RAIL + 5), (q + 8, y + RAIL + 5), (q + 8, y + RAIL + 10), (q, y + RAIL + 10), (q, y + RAIL + 5)], tone, w * .5, a)


def s7(f, i):
    """Two drawings of light want the same place."""
    t, u = f.t, wind(f, i)
    f.view(0, mix(100, 104, u), mix(6.6, 7.0, u), 930)
    f.sky([(0, '#3a1a58'), (110, '#1d1246'), (260, '#0a0722')])
    fog(f, 1100, 2000, '#7a3a8f', .6, 20)
    a, d = f.since(i), f.q[i][1] - f.q[i][0]
    k1, k2 = eo(cl((a - .30 * d) / .45)), eo(cl((a - .52 * d) / .5))
    clash = cl((a - .88 * d) / .12)
    with f.world() as p:
        p.box(-200, -200, 200, 0, '#1a1036')
        tube(p, [(-42, .6), (42, .6)], GOLD, 2, 1)
        if k2 > 0:
            outline_tower(p, mix(1, .5 + .5 * math.sin(t * 31), clash), 1, 200 * (1 - k2), 0)
        if k1 > 0:
            outline_station(p, mix(1, .5 - .5 * math.sin(t * 31), clash), t, -220 * (1 - k1), 0)
    if clash:
        f.shake(4)
    f.bloom(1.0, 130)
    drizzle(f, 60)
    title(f, i, 'TWO PLANS', 330, 230)


def s8(f, i):
    """Six rolls of paper under one lamp."""
    t, u = f.t, wind(f, i)
    a, d = f.since(i), f.q[i][1] - f.q[i][0]
    n = min(6, 1 + int(cl((a - .22 * d) / (.62 * d)) * 5.99))
    f.view(0, mix(6.2, 6.6, u), mix(78, 84, u), 930)
    f.sky([(-8, '#160c30'), (20, '#2a1850')])
    with f.world() as p:
        p.box(-9, 5.4, 9, 20, '#20164a')                                                                # the window over the city
        for q in range(7):
            p.box(-6.8 + 2.1 * q, 6.2, -5.4 + 2.1 * q, 9 + 3 * ((q * .37) % 1), ['#3a2a6a', '#4a2f78'][q % 2])
            for m in range(5):
                p.box(-6.6 + 2.1 * q, 6.6 + .8 * m, -6.2 + 2.1 * q, 7 + .8 * m, [GOLD, PINK, CYAN][(q + m) % 3], .7)
        for x in (-9, -3, 3, 9):
            p.box(x - .1, 5.4, x + .1, 20, '#0e0826')
        p.box(-9, -12, 9, 1.2, p.shade(0, 1.2, 0, -8, [(0, '#8a5a7a'), (.1, '#5a3a6a'), (1, '#1a1036')]))
        p.poly([(-4.6, 1.2), (4.6, 1.2), (5.2, 2.0), (-5.2, 2.0)], '#b98ac0')
        p.poly([(-4.3, 1.9), (4.3, 1.9), (3.9, 7.2), (-3.9, 7.2)], '#f4f0ff')                              # the drawing, standing up to us
        x0 = lambda v: v * .050
        with p.at(.5, 2.05, 0, .0228):
            go = cl((a - .22 * d) / (.62 * d)) * 6 % 1 if n < 6 else 1
            outline_tower(p, .9, 1, [30, -24, 12, 0, -6, 0][n - 1], 0, '#e0206e', 5)
            outline_station(p, .9 * go, t, [-50, 40, -20, 24, 6, 0][n - 1], [30, -18, 60, 10, -8, 0][n - 1], '#0a86c8', 5)
        for m in range(n - 1):                                                                            # paper balls
            b = min(1, (a - (.22 + .62 * (m + 1) / 6) * d) / .35)
            X, Y = mix(0, [-5.0, 4.8, -3.4, 5.6, -5.8][m], b), mix(4, [-.6, -1.0, -2.0, -2.5, -3.0][m], b * b) + 3 * b * (1 - b)
            p.poly([(X + (.62 + .16 * math.sin(k * 5)) * math.cos(k), Y + (.62 + .16 * math.cos(k * 7)) * math.sin(k)) for k in np.arange(0, 6.2, .6)], '#d9d0f0', edge='#8f83bc', ew=.07)
            p.line([(X - .3, Y + .1), (X + .1, Y - .2), (X + .3, Y + .2)], '#8f83bc', .06)
        figure(p, -5.3, -2.4, 9.0, top='#5ac8e8', legs='#2a2350', skin='#e6b08c', hair='#1a1226', face=1, arms=((6 + 10 * math.sin(t * 9), 14 + 10 * math.sin(t * 9)), (-50, -10)))
        p.line([(6.6, 1.2), (6.6, 6.6), (4.6, 8.4)], '#3a2a5a', .22)
        p.poly([(3.6, 7.6), (5.2, 9.0), (5.5, 8.4), (4.6, 7.2)], RED_)
        p.lamp(3.4, 6.9, 5, '#ffe2a0', .35)
    finish(f, 0, .5)
    if not f.clean:
        f.s.text('TRY', W / 2 - 110, 330, 230, WHITE, 1, outline=.1)
        f.s.text(str(n), W / 2 + 210, 340, 330, col(GOLD)[:3], 1, outline=.1)


def s9(f, i):
    """Two thousand one: columns, floors and beams climb at the same time."""
    t, u = f.t, wind(f, i)
    k = ss(cl((f.since(i) - .3) / (1.0 * (f.q[i][1] - f.q[i][0]))))
    cam = Cam((mix(230, 180, u), mix(330, 300, u), mix(120, 190, u)), (4, -110, mix(60, 96, u)), 62, roll=-2)
    city(f, cam)
    b = Bag(f, cam)
    top = TOP * k
    for x in (-38, -22, 22, 38):                                                                         # the house: many thin columns
        for y in np.linspace(-8, -LEN + 8, 12):
            b.box(x - 1.3, y - 1.3, 0, x + 1.3, y + 1.3, min(TOP, top + 10), '#d86aa8', '#a8468a', '#7a2f70')
    for n, z in enumerate(floors):
        if z <= top and not LOW + 2 < z < HIGH - 1:
            for m in range(6):
                y0, y1 = -LEN * m / 6, -LEN * (m + 1) / 6
                b.box(-HALF, y1, z - 1.2, HALF, y0, z, '#8f6ab8', '#6d4f98', '#563a80', bias=.5)
        elif z <= top:
            for s in (-1, 1):
                b.box(min(s * 21, s * HALF), -LEN, z - 1.2, max(s * 21, s * HALF), 0, z, '#8f6ab8', '#6d4f98', '#563a80', bias=.5)
    r_ = cl(k * 2.4)                                                                                     # the track: six thick ones
    for y in np.linspace(-30, -LEN + 30, 6):
        b.box(-4, y - 4, 0, 4, y + 4, (RAIL - 11) * r_, '#8ff4ff', '#3fc0dc', '#2a8fb4', bias=-4)
        if r_ > .98:
            b.box(-13, y - 3, RAIL - 11, 13, y + 3, RAIL - 5, '#8ff4ff', '#3fc0dc', '#2a8fb4', bias=-4)
    if r_ > .98:
        q = cl((k - .42) / .3)
        for x in TRACKS:
            for m in range(8):
                y0 = -LEN * m / 8
                if m / 8 < q:
                    b.box(x - 1.5, y0 - LEN / 8, RAIL - 5, x + 1.5, y0, RAIL, '#8ff4ff', '#3fc0dc', '#2a8fb4', bias=-5)
    for X, Y, h, s in ((70, -90, 270, 1), (-66, -300, 300, -1)):                                          # cranes
        b.line((X, Y, 0), (X, Y, h), 5, GOLD)
        for z in np.arange(10, h, 18):
            b.line((X - 3, Y, z), (X + 3, Y, z + 9), 1.4, '#a8740e', bias=-1)
        an = .5 * math.sin(t * .8 + s) + (2.6 if s > 0 else .5)
        e = (X + 120 * math.cos(an), Y + 120 * math.sin(an), h)
        b.line((X - 40 * math.cos(an), Y - 40 * math.sin(an), h), e, 4, GOLD)
        b.line((X, Y, h + 26), e, 1.2, '#a8740e')
        g = (X + 84 * math.cos(an), Y + 84 * math.sin(an))
        b.line((*g, h), (*g, top + 26), 1, '#2a1c38')
        b.box(g[0] - 9, g[1] - 9, top + 18, g[0] + 9, g[1] + 9, top + 26, '#8f6ab8', '#6d4f98', '#563a80')
    b.draw()
    fog(f, 1250, 2000, '#8f4492', .5, 24)
    finish(f, 90, .55)
    title(f, i, '2001', 330, 300)


def s10(f, i):
    """What everybody expects: no sleep."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .40, .3)
    f.view(0, 7.2, mix(62, 66, u), 930)
    f.shake(7 * k)
    j = k * math.sin(t * 49)
    f.sky([(-5, '#1d1246'), (20, '#2a1a5a')])
    with f.world() as p:
        p.box(-9, .0, 9, 17, p.shade(0, 0, 0, 17, [(0, '#3f2f78'), (1, '#2a2060')]))
        for x in np.arange(-9, 9, 1.6):
            p.line([(x, 0), (x, 17)], '#4a3a88', .07, .7)
        p.box(-9, -14, 9, 0, p.shade(0, 0, 0, -8, [(0, '#6a4a7a'), (.1, '#4a3262'), (1, '#1a1036')]))
        p.box(2.4, 6.6, 7.6, 12.8, '#0e0a2a', edge='#c9bfee', ew=.3)                                       # window with the city
        for q in range(4):
            p.box(2.8 + 1.15 * q, 6.9, 3.7 + 1.15 * q, 9 + 1.6 * ((q * .61) % 1), '#4a2f78')
            p.box(3.0 + 1.15 * q, 7.4, 3.3 + 1.15 * q, 7.9, [PINK, GOLD, CYAN, GOLD][q])
        p.disc(6.4, 11.6, .6, '#fff4d0')
        for q, (x, y) in enumerate(((-6.6, 10.4), (-3.6, 11.0), (-.8, 10.2))):                              # pictures on the wall
            with p.at(x, y + 1.1, (8 * j + 9 * k * math.sin(t * 17 + q)) * (1 if q % 2 else -1)):
                p.box(-.9, -2.0, .9, 0, '#f4efe2', edge=GOLD, ew=.22)
                p.disc(0, -1.0, .45, [PINK, CYAN, LIME][q])
        sw = math.radians(-90 + 26 * k * math.sin(t * 9))
        p.line([(0, 17), (0 + 4 * math.cos(sw), 17 + 4 * math.sin(sw))], '#8f83bc', .1)
        p.poly([(4 * math.cos(sw) - .9, 16.2 + 4 * math.sin(sw)), (4 * math.cos(sw) + .9, 16.2 + 4 * math.sin(sw)), (4 * math.cos(sw) + .35, 17.1 + 4 * math.sin(sw)), (4 * math.cos(sw) - .35, 17.1 + 4 * math.sin(sw))], GOLD)
        p.lamp(4 * math.cos(sw), 16 + 4 * math.sin(sw), 8, '#ffd98a', .45)
        y = .5 * abs(j) * 1.4
        p.box(-7.2, 0 + y, 6.0, 1.9 + y, '#7a3a6a')                                                          # the bed
        p.box(-7.8, 0 + y, -7.0, 5.2 + y, '#9a4a80')
        p.box(-7.0, 1.9 + y, 6.0, 3.1 + y, '#f4efe2', r=.4)
        p.box(-6.8, 3.0 + y, -4.0, 4.0 + y, '#ffffff', r=.5)
        p.poly(curve([(-3.8, 3.0 + y), (-2.6, 4.9 + y + .2 * j), (1, 4.6 + y), (4.6, 4.3 + y - .2 * j), (6.1, 3.0 + y)], 8), '#5a78d0')
        for q in range(5):
            p.disc(-2 + 1.7 * q, 3.9 + y, .28, '#8fb0f0')
        p.disc(-4.6, 4.7 + y, .95, '#e6b08c')                                                                # wide awake
        p.poly(curve([(-5.6, 4.8 + y), (-5.2, 5.8 + y), (-4.2, 5.7 + y), (-3.9, 5.2 + y), (-4.8, 5.2 + y)], 6), '#1a1226')
        for s in (-.28, .30):
            p.disc(-4.5 + s, 4.85 + y, .20, '#ffffff')
            p.disc(-4.5 + s + .05 * j, 4.85 + y, .10, '#1a1226')
        p.line([(-4.7, 4.28 + y), (-4.3, 4.28 + y)], '#8a4a4a', .09)
        p.box(6.4, 0, 8.6, 3.0, '#6a3a6a')
        p.box(6.9 + .2 * j, 3.0 + abs(j) * .2, 8.2 + .2 * j, 4.0 + abs(j) * .2, '#1b1838')
        p.box(7.0 + .2 * j, 3.2 + abs(j) * .2, 8.1 + .2 * j, 3.8 + abs(j) * .2, RED_)
        for n in range(3):                                                                                   # from below
            q = (t * 1.6 + n / 3) % 1
            p.line([(x, -1.2 - 6 * (1 - q) + .5 * math.sin(x * 2.2 + t * 20)) for x in np.arange(-9, 9.1, .3)], PINK, .24, k * math.sin(math.pi * q))
    finish(f, 0, .5)
    wrong(f, i, 3)
    sign(f, '2 A.M.', 360, 260, PINK, at(f, i, .50, .2), 3)


def s11(f, i):
    """If the beam were part of the house: a push that goes up, floor by floor."""
    t, u = f.t, wind(f, i)
    f.view(0, mix(104, 108, u), mix(9.6, 10.2, u), 930)
    f.sky([(40, '#4a2468'), (100, '#2a1850'), (200, '#0e0a2a')])
    with f.world() as p:
        p.box(-60, 0, 60, LOW, '#3a2a5c')
        for x in np.arange(-40, 41, 16):
            p.box(x - 1.6, 0, x + 1.6, HIGH, '#b0487e')
        j = math.sin(t * 37)
        p.box(-46, RAIL - 6 + .5 * j, 46, RAIL - .2 + .5 * j, '#d86aa8')
        x = mix(-150, 190, cl((f.since(i) + .2) / 2.6))
        profile_train(p, x, RAIL + .4 * j, t)
        p.box(-46, HIGH - 1.4, 46, HIGH, '#d86aa8')
        stack(p, t, rows=7, shake=1.5, seed=2)
        for n in range(6):                                                                                 # the shaking climbs
            q = (t * .9 + n / 6) % 1
            z = RAIL + 92 * q
            p.line([(x_, z + 1.3 * math.sin(x_ * .5 + t * 23)) for x_ in np.arange(-44, 45, 1.5)], RED_, .9, .9 * (1 - q))
    f.shake(3)
    finish(f, 0, .55)
    for s in (-1, 1):
        f.arrow((s * 30, 88), (s * 30, 128), RED_, 24, at(f, i, .3, .4))
    title(f, i, 'IT WOULD', 330, 260)


def ghost(f, cam, house=1., posts=0., track=1., air=0., trains=(), lift=0.):
    """The building as light: house lines, its own thin columns, and the six thick ones of the track."""
    t = f.t
    b = Bag(f, cam)
    for y in np.linspace(-36, -LEN + 36, 6):
        if track > 0:
            b.box(-4.4, y - 4.4, 0, 4.4, y + 4.4, RAIL - 11, '#b9fbff', '#4fe0f4', '#2fa8cc', bias=-1)
            b.box(-13, y - 3.2, RAIL - 11, 13, y + 3.2, RAIL - 5, '#b9fbff', '#4fe0f4', '#2fa8cc', bias=-1)
    for x in TRACKS:
        for m in range(8):
            b.box(x - 1.5, -LEN * (m + 1) / 8, RAIL - 5, x + 1.5, -LEN * m / 8, RAIL, '#b9fbff', '#4fe0f4', '#2fa8cc', bias=-2)
    for x, y, d in trains:
        train(b, x, y, d, 4, t)
    n = 0
    for y in np.linspace(-6, -LEN + 6, 16):
        for x in (-40, -30, -21.5, 21.5, 30, 40):
            n += 1
            k = cl(posts * 120 - n) if posts else 0
            if k > 0:
                b.box(x - 1.2, y - 1.2, 0, x + 1.2, y + 1.2, TOP * k, '#ffb0d8', '#ff5aa8', '#c43a88')
    b.draw()
    if house > 0:
        with paper(f) as p:
            for z in (0, 11.4, 22.8, 34.2, 45.6, LOW, HIGH, *[HIGH + 10.45 * k for k in range(1, 12)]):
                zz = z + lift * (1 + z / 90)
                q = [cam((x, y, zz)) for x, y in ((-HALF, 0), (HALF, 0), (HALF, -LEN), (-HALF, -LEN))]
                p.line(q + [q[0]], PINK, 3, .55 * house)
            for x, y in ((-HALF, 0), (HALF, 0), (HALF, -LEN), (-HALF, -LEN)):
                tube(p, [cam((x, y, 0 + lift)), cam((x, y, TOP + lift * 3))], PINK, 5, .9 * house)


def s12(f, i):
    """The walls go; six pillars of light stay."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .16, .7)
    cam = Cam((mix(210, 250, u), mix(210, 130, u), mix(130, 110, u)), (0, -190, 84), 62, roll=-2)
    city(f, cam, hill=False)
    if k < 1:
        def inner(b):
            train(b, TRACKS[1], mix(-160, -330, u), -1, 4, t)
        tower(f, cam, None, False, inner)
        solid = f.img.copy() if f.x is None else (f._bake(), f.img.copy())[1]
        city(f, cam, hill=False)
    ghost(f, cam, .8, 0, 1, trains=[(TRACKS[1], mix(-160, -330, u), -1)])
    if k < 1:
        f._bake()
        f.img = cv2.addWeighted(solid, 1 - k, f.img, k, 0)
    fog(f, 1300, 2000, '#6a3a8f', .45, 24)
    f.bloom(.9, 150)
    drizzle(f, 60)
    title(f, i, 'SIX', 340, 330, CYAN, delay=.55 * (f.q[i][1] - f.q[i][0]))


def s13(f, i):
    t, u = f.t, wind(f, i)
    cam = Cam((mix(250, 205, u), mix(130, 190, u), mix(110, 92, u)), (0, -190, 90), 62, roll=-2)
    city(f, cam, hill=False)
    k = cl((f.since(i) + .1) / 1.2)
    ghost(f, cam, .8, k, 1)
    fog(f, 1300, 2000, '#6a3a8f', .45, 24)
    f.bloom(.8, 160)
    drizzle(f, 60)
    title(f, i, '90 +', 340, 330, PINK, delay=.3)


def s14(f, i):
    """The gap, as wide as a hand is long."""
    t, u = f.t, wind(f, i)
    f.view(mix(.35, 0, ss(u * 1.5)), 0, mix(330, 400, ss(u)), 900)
    f.sky([(-3, '#1a1036'), (3, '#2a1850')])
    half = .33                                                                                            # eight inches, in feet
    with f.world() as p:
        p.box(-half, -4, half, 4, p.shade(-half, 0, half, 0, [(0, '#3df0ff'), (.5, '#f2ffff'), (1, '#ff8ac8')]))
        for x0, x1, a, b, c, seed in ((-6, -half, '#5fd0e4', '#2f8fb4', '#8fe8f4', 4), (half, 6, '#d8609c', '#8f3a7c', '#ff9ac8', 5)):
            p.box(x0, -4, x1, 4, p.shade(x0, 0, x1, 0, [(0, a if x0 < 0 else c), (1, b if x0 > 0 else a)]))
            r = np.random.default_rng(seed)
            for q in r.random((220, 3)):                                                                  # the grain of the concrete
                p.disc(mix(max(x0, -3), min(x1, 3), q[0]), -3.4 + 6.8 * q[1], .012 + .035 * q[2], b if q[2] > .5 else c, .6, squash=.8)
        for s in (-1, 1):
            p.box(min(s * half, s * (half + .04)), -4, max(s * half, s * (half + .04)), 4, '#ffffff', .8)
        r = np.random.default_rng(8)
        for q in r.random((40, 3)):                                                                       # dust that dances in the light
            y = -3 + (q[0] * 6 + t * (.3 + .5 * q[1])) % 6
            p.disc(-half * .8 + half * 1.6 * q[2] + .05 * math.sin(t * 2 + 9 * q[1]), y, .012 + .02 * q[1], '#ffffff', .9)
        k = at(f, i, .5, .35)
        if k > 0:
            for w, tone in ((.10, INK), (.045, GOLD)):
                p.line([(-half * k, -.55), (half * k, -.55)], tone, w)
                for s in (-1, 1):
                    p.line([(s * half * k, -.68), (s * half * k, -.42)], tone, w)
    f.bloom(.5, 190)
    f.label('TRACK', -.80, 1.0, 130, WHITE, at(f, i, .05, .2))
    f.label('HOUSE', .80, 1.0, 130, WHITE, at(f, i, .05, .2))
    if not f.clean:
        f.s.text('8 INCHES', W / 2, 1290, 200, col(GOLD)[:3], k, outline=.12)
        f.s.text('AIR', W / 2, 330, 300, WHITE, at(f, i, .62, .2), outline=.1)


def s15(f, i):
    """The house rises out of the picture like a lid, and the 8:15 is on time."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .40, 1.5)
    cam = Cam((mix(190, 230, u), mix(260, 200, u), mix(96, 120, u)), (0, -130, mix(94, 88, u)), 62)
    city(f, cam, hill=False)
    y = mix(200, -330, u)
    b = Bag(f, cam)
    beams(b, 0, 620)
    for yy in np.linspace(-36, -LEN + 36, 6):
        b.box(-4.4, yy - 4.4, 0, 4.4, yy + 4.4, RAIL - 11, '#b9fbff', '#4fe0f4', '#2fa8cc', bias=3)
        b.box(-13, yy - 3.2, RAIL - 11, 13, yy + 3.2, RAIL - 5, '#b9fbff', '#4fe0f4', '#2fa8cc', bias=3)
    for x in TRACKS:
        for m in range(8):
            b.box(x - 1.5, -LEN * (m + 1) / 8, RAIL - 5, x + 1.5, -LEN * m / 8, RAIL, '#a9a0cc', '#6d6498', '#564e82', bias=2)
    train(b, TRACKS[1], y, -1, 4, t)
    b.draw()
    if k < 1:                                                                                              # slices of the house fly up and away
        cuts = [0, LOW, HIGH, HIGH + 42, HIGH + 84, TOP]
        for n, (z0, z1) in enumerate(zip(cuts, cuts[1:])):
            if n == 1:
                e = cl(k * 2.2)
                if e < 1:
                    wall(f, cam, crop(side_face(), z0, z1), (HALF + 90 * e, 0), (HALF + 90 * e, -LEN), z0, z1, 2, al=1 - e)
                continue
            e = cl(k * 1.9 - (.10 * (5 - n)))
            dz = (420 + 60 * n) * e * e * (1 if n else -.5)
            al = 1 - cl(e * 1.25 - .25)
            if al > 0:
                wall(f, cam, crop(side_face(), z0, z1), (HALF, 0), (HALF, -LEN), z0 + dz, z1 + dz, 2, al=al)
                wall(f, cam, crop(end_face(), z0, z1), (HALF, 0), (-HALF, 0), z0 + dz, z1 + dz, 2, al=al)
        b = Bag(f, cam)
        beams(b, 0, 620)
        train(b, TRACKS[1], y, -1, 4, t, clip=0.)
        b.draw()
    fog(f, 1300, 2000, '#8f4492', .45, 24)
    finish(f, 90)
    title(f, i, 'STILL RUNS', 330, 230, LIME, delay=.72 * (f.q[i][1] - f.q[i][0]))


def s16(f, i):
    """Under the skirt: fat tires on top, small ones on the sides."""
    t, u = f.t, wind(f, i)
    f.view(mix(-1, .6, u), mix(3.2, 3.0, u), mix(70, 76, u), 900)
    f.sky([(-8, '#1a1036'), (4, '#3a1f60'), (14, '#1a1036')])
    with f.world() as p:
        p.box(-1.55, -14, 1.55, .0, p.shade(-1.5, 0, 1.5, 0, [(0, '#6d6498'), (.3, '#c9bfee'), (1, '#7a70aa')]))      # the beam, cut
        for a, b, c in np.random.default_rng(4).random((110, 3)):
            p.disc(-1.4 + 2.8 * a, -.2 - 8 * b, .03 + .07 * c, '#8f83bc', .8)
        p.poly(curve([(-5, -5.6), (-5, 8), (-4.4, 11.4), (0, 12), (4.4, 11.4), (5, 8), (5, -5.6)], 6, False), None, edge='#eef2fa', ew=.5)
        p.box(-5.2, 2.0, 5.2, 2.5, '#9fb0d4')
        for s in (-1, 1):
            p.box(min(s * 4.9, s * 5.3), -1, max(s * 4.9, s * 5.3), 1.4, '#26b56a')
            p.box(min(s * 2.0, s * 4.8), -4.9, max(s * 2.0, s * 4.8), -4.5, '#8f98ba')
        roll = t * 9
        for x in (-.82, .82):                                                                              # the load rides on these
            p.box(x - .60, .02, x + .60, 2.0, '#1b1838', r=.34)
            for m in range(7):
                y = .15 + ((m / 7 + t * 1.6) % 1) * 1.75
                p.line([(x - .55, y), (x + .55, y)], '#5a5088', .09)
            p.line([(x - .40, 1.92), (x + .40, 1.92)], '#8f83bc', .07)
        for s in (-1, 1):                                                                                   # and these keep it straight
            for z, h in ((-1.5, .42), (-3.7, .42)):
                p.box(s * 2.32 - .72, z - h, s * 2.32 + .72, z + h, '#1b1838', r=.2)
                for m in range(5):
                    x = s * 2.32 - .62 + ((m / 5 + t * 1.6) % 1) * 1.24
                    p.line([(x, z - h * .9), (x, z + h * .9)], '#5a5088', .08)
                p.box(s * 2.32 - .08, z + h, s * 2.32 + .08, 2.0 if z > -2 else -1.9, '#8f98ba')
        p.box(-1.1, 2.5, -.2, 3.3, '#ffb84a', r=.2)                                                          # air cushion
        p.box(.2, 2.5, 1.1, 3.3, '#ffb84a', r=.2)
        p.box(-4.6, 3.3, 4.6, 3.8, '#9fb0d4')
        for x, n in ((-3.3, 0), (-1.2, 1), (1.2, 2), (3.3, 3)):
            figure(p, x, 3.8, 5.4, top=['#ff6a8a', '#ffc94a', '#5ac8e8', '#f4efe2'][n], legs='#2a2350', skin='#e6b08c', hair='#1a1226', face=1 if n % 2 else -1, arms=((50, 80), (-80, -70)) if n % 2 else ((-70, -40), (-90, -80)))
    f.bloom(.4, 190)
    k = at(f, i, .48, .35)
    if k > 0 and not f.clean:                                                                                # the dishwasher next to it
        with f.world() as p:
            with p.at(mix(13, 4.1, k), -10.0, 0, .85):
                j = .05 * math.sin(t * 40)
                p.box(-2.6, 0 + j, 2.6, 5.6 + j, '#eef2fa', edge=INK, ew=.18, r=.3)
                p.box(-2.3, 4.6 + j, 2.3, 5.3 + j, '#b9c2dc')
                p.disc(1.6, 4.95 + j, .2, LIME)
                p.poly(curve([(-1.9, .6), (-1.9, 4.0), (1.9, 4.0), (1.9, .6)], 4), '#3f7fb4')
                for m in range(9):
                    q = (m * .618 + t * .9) % 1
                    p.disc(-1.5 + 3.0 * ((m * .37) % 1), .9 + 2.9 * q, .12 + .2 * ((m * .53) % 1), '#eaffff', .9)
                for m in range(3):
                    p.disc(-1.1 + 1.1 * m, 2.1, .46, '#f4efe2', edge='#8fb4d4', ew=.08)
        f.s.text('UNDER', 250, 1610, 110, WHITE, k, outline=.12)
        f.s.text('60 dB', 250, 1750, 160, col(GOLD)[:3], k, outline=.12)
    title(f, i, 'RUBBER', 320, 260)


def s17(f, i):
    """A whole square for people who look up."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(70, 50, u), mix(240, 222, u), 12), (2, 0, mix(84, 88, u)), 74, roll=1)
    b = scene(f, cam, [(TRACKS[0], mix(-150, 60, u), 1)])
    b.draw()
    fog(f, 1150, 1800, '#9a4a94', .45, 30)
    finish(f, 90, .75)
    r = np.random.default_rng(6)
    c = f._open().c
    c.save()
    c.translate(0, H)
    c.scale(1, -1)
    p = Pen(c)
    p.box(-20, -20, W + 20, 120, '#2a1c4a')
    row = sorted([(mix(-10, 1090, (k + .5 * r.random()) / 12), r.uniform(300, 380), k) for k in range(12)], key=lambda v: v[1]) + [(120, 520, 20), (430, 470, 21), (690, 500, 22), (980, 540, 23)]
    for x, h, k in row:
        j = 6 * math.sin(t * 3 + k)
        figure(p, x, -40 if k >= 20 else 60, h, top=[PINK, '#5ac8e8', GOLD, '#b070ff', '#f4efe2', '#3fbf7a'][k % 6], legs='#1d1640', skin='#c98f7a', hair='#120c20', face=1 if k % 2 else -1, dress=k % 3 == 0, long_hair=k % 3 == 0,
               arms=((58 + j, 84), (50 + j, 80)))
        d = 1 if k % 2 else -1
        a0, a1 = math.radians(58 + j), math.radians(84)
        X = x + d * h * (.165 * math.cos(a0) + .175 * math.cos(a1))
        Y = (-40 if k >= 20 else 60) + h * (.775 + .165 * math.sin(a0) + .175 * math.sin(a1))
        p.box(X - h * .036, Y, X + h * .036, Y + h * .135, '#1b1838', r=4)
        p.box(X - h * .030, Y + h * .012, X + h * .030, Y + h * .122, '#9fe8ff', r=3)
    c.restore()
    for k in range(6):
        u_ = (t * .9 + k * .37) % 1
        if u_ < .07:
            f.s.glow(120 + 170 * k, 1330 + 60 * math.sin(k * 3), 240, (1, 1, 1), 1 - u_ / .07)
    title(f, i, 'SAY CHEESE', 330, 220)


def mouth(f, k, x=640, y=1130, s=3.9, tone='#1a1038'):
    """A giant head from the side, mouth wide open. k: how wide."""
    jaw = 24 * k
    up = [(60, 150), (40, 128), (18, 112), (6, 92), (2, 74), (-8, 60), (-24, 46), (-26, 40), (-12, 36), (-8, 30), (-18, 24), (-20, 18), (-10, 14 + jaw * .1), (16, 12 + jaw * .1), (34, 4)]
    low = [(34, -4), (16, -6 - jaw * .5), (-6, -8 - jaw), (-16, -14 - jaw), (-10, -22 - jaw), (-10, -34 - jaw), (4, -46 - jaw), (34, -50 - jaw * .6), (52, -62), (56, -110), (60, -200), (300, -200), (300, 150)]
    c = f._open().c
    c.save()
    c.translate(x, y)
    c.scale(s, -s)
    p = Pen(c)
    pts = curve(up, 8, False) + curve(low[:-3], 8, False) + low[-3:]
    p.poly(pts, tone)
    edge = curve(up, 8, False)
    for w, a in ((5, .16), (2.4, .5), (1.0, 1)):
        p.line(edge, PINK, w, a)
        p.line(curve(low[:-3], 8, False), CYAN, w, a)
    for q in range(5):                                                                                       # teeth
        X = -13 + 7.4 * q
        p.box(X, 13.4 + jaw * .1 - 5.4, X + 6.4, 14 + jaw * .1, '#f4f6ff', r=1.6)
        p.box(X + 3, -8.5 - jaw * (.95 - .09 * q), X + 9, -3.0 - jaw * (.95 - .09 * q), '#dfe6fa', r=1.6)
    p.disc(20, 72, 7, '#f4f6ff')
    p.disc(16, 73, 3.4, '#120c20')
    p.line(curve([(6, 86), (18, 92), (32, 88)], 8, False), PINK, 3)
    c.restore()


def s18(f, i):
    """The picture everybody takes."""
    t, u = f.t, wind(f, i)
    a, d = f.since(i), f.q[i][1] - f.q[i][0]
    now = .80 * d
    y = mix(-330, 96, cl(a / now) ** 1.15) + max(0, a - now) * 46
    cam = Cam((mix(-62, -54, u), 205, 60), (22, 0, 76), 58)
    b = scene(f, cam, [(TRACKS[0], y, 1)])
    b.draw()
    fog(f, 1250, 2000, '#9a4a94', .5, 30)
    finish(f, 70, .75)
    k = mix(.25, 1, at(f, i, .22, .4)) + .05 * math.sin(t * 5)
    mouth(f, k, 700, 880, 3.9)
    hit = a - now
    if 0 < hit < .35:
        f.veil('#ffffff', .85 * (1 - hit / .35))
    title(f, i, 'NOW!', 330, 360, GOLD, delay=now)


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18]


def draw(f):
    SHOTS[f.i](f, f.i)


def cover(f):
    f.t = 1.25
    s0(f, 1)
    f.s.text('WRONG', W / 2, 330, 290, WHITE, outline=.09, fit=980)
    f.s.text('TURN?', W / 2, 1720, 330, col('#ff8ac0')[:3], outline=.09, fit=980)


def sound(m):
    at_, end = m.at, lambda i: m.q[i][1]
    m.score('office', 0, at_(3), 1.)
    m.score('noir', at_(3), at_(6), .8)
    m.score('office', at_(6), at_(10), .9)
    m.score('tension', at_(10), at_(12), 1.)
    m.score('space', at_(12), at_(15), .8)
    m.score('office', at_(15), m.seconds, 1.)
    pass_by = lambda t0, d=2.2, g=.8, pan=0.: (m.fx(m.whoosh(d, 140, 1500), t0, g, pan), m.fx(m.rumble(d, 130), t0, g, -pan), m.fx(m.groan(d, 96, 88), t0, g * .25, pan))
    pass_by(0, 2.8, 1.)
    m.fx(m.boom(1.6, 44), .02, .7)
    m.fx(m.rush(at_(2), 2500, 8000), 0, .10)
    for n in range(10):
        m.fx(m.tick(1100 + 60 * n), at_(1) + 1.75 + .08 * n, .4)
    for n, k in enumerate((72, 76, 79)):
        m.fx(m.ping(k, 1.0), at_(1) + .62 * (end(1) - at_(1)) + .24 * n, .5)
    pass_by(at_(2), 2.0, .5)
    m.fx(m.bell(1.6, 660), at_(3) + .3, .35)
    m.fx(m.alarm(.25, 240), at_(3) + .2, .3)
    m.fx(m.rush(1.3, 1800, 7000), at_(4) + .9, .7)
    m.fx(m.groan(1.3, 210, 240), at_(4) + .9, .6)
    m.fx(m.crack(), at_(4) + .58 * (end(4) - at_(4)), .9)
    m.fx(m.explosion(2.0), at_(4) + .62 * (end(4) - at_(4)), .8)
    for i in (4, 5):
        m.fx(m.alarm(.42, 150), at_(i) + .80 * (end(i) - at_(i)), 1.)
    for n in range(18):
        m.fx(m.knock(260 + 40 * (n % 4)), at_(5) + .8 + .085 * n, .4, (n % 5) / 2.5 - 1)
    pass_by(at_(5), 1.6, .4)
    for n, k in enumerate((60, 67, 72)):
        m.fx(m.ping(k, 1.4), at_(6) + (.05, 1.7, 3.0)[n], .45)
    m.fx(m.whoosh(.6), at_(7) + 1.0, .5, -.5)
    m.fx(m.whoosh(.6), at_(7) + 1.9, .5, .5)
    for n in range(4):
        m.fx(m.alarm(.07, 900), at_(7) + 2.7 + .11 * n, .5)
    for n in range(6):
        m.fx(m.rush(.20, 1500, 7000), at_(8) + .9 + .36 * n, .45, (n % 2) - .5)
    for n in range(14):
        m.fx(m.clank(300 + 50 * (n % 4)), at_(9) + .2 + .24 * n, .28, (n % 5) / 2.5 - 1)
    m.fx(m.rumble(at_(12) - at_(10) - 1.0, 90), at_(10) + 1.0, 1.6)
    for n in range(20):
        m.fx(m.knock(420 + 90 * (n % 3)), at_(10) + 1.1 + .1 * n, .35, (n % 3) - 1)
    pass_by(at_(11), 2.2, .7)
    m.fx(m.whoosh(1.2, 300, 5000), at_(12) + .3, .6)
    for n in range(6):
        m.fx(m.ping(76 + 2 * n, 1.2), at_(12) + 1.8 + .1 * n, .35, n / 3 - 1)
    for n in range(24):
        m.fx(m.tick(900 + 50 * n), at_(13) + .05 + .05 * n, .35, n / 12 - 1)
    m.fx(m.rush(1.8, 600, 2400), at_(14) + .2, .25)
    m.fx(m.ping(88, 2.0), at_(14) + 1.0, .5)
    m.fx(m.whoosh(1.8, 200, 4000), at_(15) + 1.2, .8)
    pass_by(at_(15) + 1.8, 2.4, .6, .4)
    m.fx(m.rush(at_(17) - at_(16), 300, 1100), at_(16), .35)
    m.fx(m.rush(1.6, 400, 1800), at_(16) + 2.0, .30)
    m.fx(m.crowd(at_(18) - at_(17)), at_(17), .8)
    for n in range(6):
        m.fx(m.tick(2600), at_(17) + .2 + .37 * n, .7, (n % 3) - 1)
    pass_by(at_(18), 2.6, .9)
    now = at_(18) + .80 * (end(18) - at_(18))
    m.fx(m.tick(3000), now, 1.2)
    m.fx(m.rush(.16, 2000, 9000), now, .9)
    m.fx(m.boom(1.6, 48), now, .9)
