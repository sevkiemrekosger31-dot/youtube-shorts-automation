"""The Maeslant Barrier near Rotterdam: two floating steel gates that a computer closes, told as numbered steps.

A real place in feet: x runs across the river, y runs out to the sea, z is up, 0 is the normal sea level. Each gate lies on a circle
around its ball joint on the bank (radius 800 feet), so the arcs bulge toward the sea and meet in the middle of the river.
Light: a green-grey storm day, then the night of 21 December 2023 under floodlights.
"""
from contextlib import contextmanager
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, W, Art, Pen, cl, cloud_plate, col, eo, mix, ss
from kit.mind import curve, figure, mix_hex

ID = 'maeslant-nobody-pushes-the-button'
TOPIC = 'Maeslant Barrier'
STRUCTURE = 'Maeslant Barrier'
WORLD = 'Storm Gate'
TELLING = 'Instructions'
KIND = 'barrier'
COUNTRY = 'Netherlands'
OPENING = 'negative'
ENDING_KIND = 'last action'
TITLE = 'This Giant Sea Gate Decides by Itself When to Close'
ABOUT = ('The Maeslant Barrier near Rotterdam is a pair of floating steel gates, and a computer decides when they close. '
         'They float out, sink, stop three feet above the bottom and let the river sweep its own floor clean before they touch down. '
         'On December 21, 2023, during Storm Pia, they closed for the first time at their normal trigger level. '
         'A crew stands by and can step in. Drawings are simplified.')
TAGS = ['Maeslant Barrier', 'Rotterdam', 'Storm Surge', 'Netherlands', 'Flood Protection']
SOURCES = [
    ('The owner: two gates of 210 by 22 m, ball joint 10 m and 680 t, closes by itself above 3.00 m, a team can step in',
     'https://www.rijkswaterstaat.nl/en/about-us/gems-of-rijkswaterstaat/maeslant-barrier'),
    ('The builders in 1995: the steps and their times, sinking to 1 m above the sill, the current washes the silt away, size next to the Eiffel Tower',
     'https://www.vliz.be/imisdocs/publications/ocrd/86/299686.pdf'),
    ('Brochure of about 1994: one gate with its arm is about 50 m shorter than the Eiffel Tower', 'https://www.vliz.be/imisdocs/publications/ocrd/05/371205.pdf'),
    ('Official report on storm Pia: first time at 3 m, the crew called at 1:00, gates moving at 20:10 as predicted, 3.13 m at sea, floating home in the morning',
     'https://open.rws.nl/publish/pages/195559/stormvloedrapport_101_van_21_en_22_december_2023_storm_pia_.pdf'),
    ('First closure at the normal level, December 2023', 'https://nos.nl/l/2502459'),
    ('The flood of 1953: 1,836 people died', 'https://www.rijkswaterstaat.nl/water/waterbeheer/bescherming-tegen-het-water/watersnoodramp-1953'),
    ('The computer looks every ten minutes, and why no human decides', 'https://www.cgi.com/uk/en/media/case-study/intelligent-decision-and-support-system-control-flood-barrier'),
    ('The software builders: people fail more often than a machine may', 'https://link.springer.com/content/pdf/10.1007/3-540-48118-4_30.pdf'),
    ('Rotterdam is the biggest port in Europe', 'https://portofrotterdam.com/en/experience-online/facts-and-figures'),
]
LINES = [
    ('*Nobody* pushes the button.|This sea gate closes *by itself.*', None, .28),
    ('It guards *Rotterdam,*|the biggest port in *Europe.*', None, .28),
    ('Two gates. Each one, with its *arm,*|is almost as long as|the *Eiffel Tower* is tall.', None, .28),
    ('In 1953, the sea|came in at *night.*', 'In nineteen fifty-three, the sea came in at night.', .26),
    ('More than *1,800* people died.', 'More than one thousand eight hundred people died.', .40),
    ('So no tired *human* decides.|A *computer* does.', None, .30),
    ('*Step one.* Every ten minutes,|it asks how high|the sea will *get.*', None, .28),
    ('*Step two.* Almost ten feet|above normal?|Stop the *ships.*', None, .28),
    ('*Step three.* Flood the docks,|so the gates can *float.*', None, .28),
    ('*Step four.* Swing them out.|Each arm turns on a *steel ball,*|33 feet wide.', '*Step four.* Swing them out. Each arm turns on a steel ball, thirty-three feet wide.', .28),
    ('*Step five.* Let the water in.|They *sink.*', None, .22),
    ('But *stop.* Three feet|above the bottom.', None, .30),
    ("There's *mud* down there.|And a gate can't seal on *mud.*", None, .26),
    ('So the river cleans up. It shoots|through the gap, and *sweeps*|*its own floor.*', None, .30),
    ('*Step six.*|*Down.*', None, .40),
    ('December 2023. *Storm Pia.*|For the first time in 26 years,|the forecast *hits the line.*', 'December, twenty twenty-three. Storm Pia. For the first time in twenty-six years, the forecast hits the line.', .28),
    ('At one in the morning, the computer|picks a time: *ten past eight,*|tonight.', None, .28),
    ('*Ten past eight.* The gates move.|A crew stands by, and *watches.*', None, .30),
    ('Outside, the sea climbs|past *ten feet.* The gates *hold.*', None, .32),
    ('Last step: pump them dry,|*float home,* and wait.', None, .10),
]
ENDING = 1.0
PACE = 1.0
TYPE = dict(family='Bebas Neue', edge='#16262a')
CAPTION = dict(family='Fira Sans SemiBold', size=70, colour='#ffffff', strong='#ffe27a', plate=('#c93a24', .97), outline=0, shadow=False, y=1424)
RED, FOAM, DEEP, GOLD, WHITE = '#d8432b', '#e6ece6', '#16262a', '#ffd24a', (1, 1, 1)
GREY = [(-1, '#2c3d40'), (-.02, '#a9b79a'), (.0, '#c3ccae'), (.06, '#a4b2a0'), (.18, '#7f9492'), (.45, '#55676a'), (1, '#33484b')]
DARK = [(-1, '#06100f'), (-.02, '#22403e'), (.0, '#2e504a'), (.07, '#1f3a3c'), (.25, '#132629'), (.6, '#0c181c'), (1, '#070f13')]
SUNLESS = np.array([.35, .55, .76], np.float32)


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


# --- the gates --------------------------------------------------------------------------------------------
BX, BY, R, ARC = 628., 0., 800., .861                           # ball joint, radius of the gate, its length as an angle
SHUT = math.radians(51.7)                                       # the river end of a closed gate, from the direction of the sea


def spot(side, a, r, z=0.):
    """A point of a gate: a is the angle from the sea direction towards the river, r the distance from the ball."""
    return np.array([side * (BX - r * math.sin(a)), BY + r * math.cos(a), z])


def light(n, tone, sky, up=.5):
    k = .60 + .34 * max(0., float(np.dot(n, sky))) + .18 * max(0., n[2])
    return tuple(cl(v * k * 1.25) for v in col(tone)[:3])


def gate(bag, side, shut, z, tone='#eef2ea', dim=1., arm=True, n=22, lamps=0., edge=.5):
    """One gate. shut: 0 in its dock, 1 in the river. z: height of its upper edge."""
    cam = bag.cam
    a1 = SHUT - ARC * 1.04 * (1 - shut)
    white = tuple(v * dim for v in col(tone)[:3])
    at = np.linspace(a1, a1 - ARC, n + 1)
    for j, (a, b) in enumerate(zip(at, at[1:])):
        m = (a + b) / 2
        out = np.array([side * -math.sin(m), math.cos(m), 0])
        for r, sgn in ((R, 1), (R - 20, -1)):                                                 # the wall, sea side and land side
            p = [spot(side, a, r, z), spot(side, b, r, z), spot(side, b, r, z - 72), spot(side, a, r, z - 72)]
            mid = (p[0] + p[2]) / 2
            if np.dot(cam.e - mid, out * sgn) > 0:
                c = light(out * sgn, white, SUNLESS)
                k = 1 - .05 * (j % 2)
                c = tuple(v * k for v in c)
                wet = mix_hex(c, '#4a5a48', .55)
                lo = max(z - 72, -6.)
                cut = min(z, 7.)
                up = [p[0], p[1], spot(side, b, r, cut), spot(side, a, r, cut)]
                bag.face(up, c, edge=mix_hex(c, '#2a3a3c', edge), ew=max(.8, .35 * cam.scale(mid)))
                bag.face([spot(side, a, r, cut), spot(side, b, r, cut), spot(side, b, r, lo), spot(side, a, r, lo)], wet, bias=.1)
                s = cam.scale(mid)
                if s > 2.2:
                    for q in (.25, .5, .75):
                        aa = mix(a, b, q)
                        bag.line(spot(side, aa, r + .3 * sgn, z), spot(side, aa, r + .3 * sgn, 2), .5, mix_hex(c, '#2a3a3c', .35), bias=-.5)
                    for h in (z - 9, z - 20):
                        bag.line(spot(side, a, r + .3 * sgn, h), spot(side, b, r + .3 * sgn, h), .5, mix_hex(c, '#2a3a3c', .35), bias=-.5)
        if cam.e[2] > z:
            bag.face([spot(side, a, R, z), spot(side, b, R, z), spot(side, b, R - 20, z), spot(side, a, R - 20, z)], light(np.array([0, 0, 1.]), white, SUNLESS), bias=-.4,
                     edge=tuple(v * .8 for v in white), ew=.8)
            bag.face([spot(side, a, R - 20, z - 44), spot(side, b, R - 20, z - 44), spot(side, b, R - 49, z - 44), spot(side, a, R - 49, z - 44)],
                     light(np.array([0, 0, 1.]), white, SUNLESS * .8), bias=.4) if z - 44 > 0 else None
        for h in (z + 4,):                                                                       # railing
            bag.line(spot(side, a, R - 2, h), spot(side, b, R - 2, h), .4, '#d8dcd4' if dim > .6 else '#8a958e', bias=-1, least=.8)
        if lamps and j % 3 == 1:
            bag.line(spot(side, a, R - 2, z), spot(side, a, R - 2, z + 16), .5, '#3a4a4a', bias=-1)
            bag.call(spot(side, a, R - 2, z + 16), lambda p: p.disc(0, 0, 2.2, '#fff3cc'), bias=-2)
    for a, sgn in ((a1, 1), (a1 - ARC, -1)):                                                     # the blunt ends
        t = np.array([side * -math.cos(a), -math.sin(a), 0]) * sgn
        if np.dot(cam.e - spot(side, a, R - 10, z), t) > 0:
            lo = max(z - 72, -6.)
            c = light(t, white, SUNLESS)
            p = [spot(side, a, R, z), spot(side, a, R - 20, z), spot(side, a, R - 20, max(lo, z - 44)), spot(side, a, R, max(lo, z - 44))]
            bag.face(p, c, edge=mix_hex(c, '#2a3a3c', edge), ew=1.5, bias=-.6)
            if z - 44 > lo:
                bag.face([spot(side, a, R, z - 44), spot(side, a, R - 49, z - 44), spot(side, a, R - 49, lo), spot(side, a, R, lo)], c, bias=-.6)
    if arm:
        truss(bag, side, a1 - ARC / 2, z, white)
    return a1


def truss(bag, side, a0, z, white):
    """The arm: two lattice legs that spread from the ball to the gate, three thick tubes each."""
    low, high = z - 40, z + 18
    shade = tuple(v * .80 for v in white)
    for e in (-.235, .235):
        tubes = []
        for da, h0, h1 in ((0., 26, high), (-.035, 12, low), (.035, 12, low)):
            pts = [np.array([*spot(side, a0 + (e + da) * (.25 + .75 * u) * 1., 24 + (R - 62) * u)[:2], mix(h0, h1, u)]) for u in np.linspace(0, 1, 10)]
            tubes.append(pts)
        for m, pts in enumerate(tubes):
            for p, q in zip(pts, pts[1:]):
                bag.line(p, q, 5.9, white if m == 0 else shade)
                bag.line(p + (0, 0, 1.6), q + (0, 0, 1.6), 1.6, '#ffffff', .5, bias=-1)
        for j in range(1, 10):
            for m in (1, 2):
                bag.line(tubes[0][j], tubes[m][j], 2.2, shade)
                bag.line(tubes[0][j - 1], tubes[m][j], 2.0, shade)
            bag.line(tubes[1][j], tubes[2][j], 2.0, shade)
    for u in (.42, .7, .97):
        p, q = [np.array([*spot(side, a0 + e * (.25 + .75 * u), 24 + (R - 62) * u)[:2], mix(20, (low + high) / 2, u)]) for e in (-.235, .235)]
        bag.line(p, q, 4.2, shade)


def knuckle(bag, side, k=1., dim=1.):
    """The ball joint in its block of concrete."""
    c = [tuple(v * dim for v in col(t)[:3]) for t in ('#c9cabb', '#a3a698', '#858a7e')]
    x = side * (BX + 8)
    bag.box(x - 62, BY - 92, 0, x + 62, BY - 22, 9, *c)
    bag.box(x - 36, BY - 22, 0, x + 36, BY + 24, 5, *c)
    def ball(p):
        g = C.RadialGradient(-6, 7, 1, 0, 0, 17)
        for s, t in ((0, '#ffffff'), (.35, '#c9d2d0'), (.8, '#6f7f80'), (1, '#3c4a4c')):
            g.add_color_stop_rgba(s, *[v * dim for v in col(t)[:3]], 1)
        p.disc(0, 0, 16.5, g)
    bag.call((side * BX, BY, 18), ball, bias=-6)


BOX = (-3000, -3000, 3000, 3000)


@functools.lru_cache(None)
def polder(flooded):
    """Seen from above: the channel to the sea, the two curved docks, green dikes, roads. The last channel is water."""
    dock = lambda side: [tuple(spot(side, a, R + 12)[:2]) for a in np.linspace(SHUT - ARC, SHUT - 2.12 * ARC, 30)] + \
        [tuple(spot(side, a, R - 62)[:2]) for a in np.linspace(SHUT - 2.12 * ARC, SHUT - ARC, 30)]
    def ground(p):
        r = np.random.default_rng(3)
        p.box(*BOX, '#5f7350')
        for _ in range(500):
            x, y = r.uniform(-3000, 3000), r.uniform(-3000, 3000)
            w, h = r.uniform(80, 420), r.uniform(60, 300)
            p.box(x, y, x + w, y + h, ['#6d8257', '#566b48', '#7b8a5c', '#61784f', '#4f6345'][r.integers(5)], .55)
        for s in (-1, 1):
            p.box(*sorted((s * 590, s * 640)), -3000, 3000, '#8d8f7a') if False else p.box(min(s * 590, s * 640), -3000, max(s * 590, s * 640), 3000, '#8f9180')
            p.line([(s * 700, -3000), (s * 700, -260)], '#9aa08f', 18)
            p.line([(s * 1420, -3000), (s * 1420, 3000)], '#9aa08f', 26)
            p.line([(s * 1420, -3000), (s * 1420, 3000)], '#c9ccb8', 2, dash=[40, 40])
            d = dock(s)
            p.poly(d, '#b3b5a4', edge='#c9cabb', ew=26)
            p.poly(d, '#8d8f80')
            for a in np.linspace(SHUT - ARC, SHUT - 2.1 * ARC, 26):                          # concrete slabs of the dock floor
                p.line([tuple(spot(s, a, R + 8)[:2]), tuple(spot(s, a, R - 58)[:2])], '#7a7d70', 3)
    def water(p):
        p.box(-590, -3000, 590, 3000, '#ffffff')
        if flooded:
            for s in (-1, 1):
                p.poly(dock(s), '#ffffff')
                p.poly([tuple(spot(s, SHUT - ARC + .03, R + 12)[:2]), tuple(spot(s, SHUT - ARC + .03, R - 62)[:2]), tuple(spot(s, SHUT - ARC * 1.05, R - 62)[:2]), tuple(spot(s, SHUT - ARC * 1.05, R + 12)[:2])], '#ffffff')
    out = Art(*BOX, .34, ground, grain=.09).levels[0].copy()
    out[..., 3] = Art(*BOX, .34, water).levels[0][..., 3]
    return out


@functools.lru_cache(4)
def toned(flooded, dim):
    a = polder(flooded).copy()
    a[..., :3] = (a[..., :3] * np.float32([dim * 1.08, dim, dim * .86])).astype(np.uint8)
    return a


@functools.lru_cache(4)
def cloud_band(seed):
    n = cloud_plate(seed, 3)
    return np.hstack([n, n[:, ::-1], n])


def clouds_at(seed, x):
    s = int(x) % (2 * W)
    return cloud_band(seed)[:, s:s + W]


def scud(f, cam, k=.5, speed=26, dark='#26363a', light='#dfe6cf', seed=8):
    """Torn clouds that race over the sky."""
    f._bake()
    n = clouds_at(seed, f.t * speed)
    hx = cam.rays(40)[..., 2]
    up = cv2.resize(np.clip(hx * 7, 0, 1).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    a = (np.clip((n - .44) * 2.4, 0, 1) * k * up)[..., None]
    b = (np.clip((.46 - n) * 3.2, 0, 1) * k * .7 * up)[..., None]
    img = f.img.astype(np.float32)
    img = img * (1 - a) + np.array(col(dark)[2::-1]) * 255 * a
    img = img * (1 - b) + np.array(col(light)[2::-1]) * 255 * b
    f.img = np.clip(img, 0, 255).astype(np.uint8)


def squall(f, n=170, a=.34, tone='#e9f0ea', slant=.42, speed=2500, seed=2):
    """Rain driven by the wind."""
    r, c = np.random.default_rng(seed), f._open().c
    c.set_line_cap(C.LINE_CAP_BUTT)
    for part in range(3):
        k = (.5, .8, 1.2)[part]
        for b, d, e in r.random((n // 3, 3)):
            y = (b * (H + 300) + f.t * speed * k * (.9 + .2 * e)) % (H + 300) - 150
            x = d * (W + 1100) - 100 - slant * y
            c.move_to(x, y)
            c.line_to(x + slant * 80 * k, y - 80 * k)
        c.set_source_rgba(*col(tone)[:3], a * k)
        c.set_line_width(1.9 * k)
        c.stroke()


def swell(f, y0, rows=5, amp=34, step=86, tones=('#6f8688', '#33484b'), foam='#eef4ee', speed=1., tilt=0., seed=5, a=1.):
    """Rows of waves between the camera and the scene, in picture points."""
    c, t = f._open().c, f.t * speed
    r = np.random.default_rng(seed)
    for k in range(rows):
        u = k / max(1, rows - 1)
        big = amp * (.45 + .95 * u)
        ln = 210 + 330 * u
        ph = r.uniform(0, 6.3) + t * (1.5 - .5 * u) * (1 if k % 2 else -1) * 1.0
        base = y0 + step * k * (.7 + .55 * u) + big * .5 * math.sin(t * 1.3 + k * 1.9)
        line = []
        for x in range(-30, W + 46, 16):
            q = x / ln * 6.283 + ph
            line.append((x, base + tilt * (x - W / 2) - big * (.62 * math.sin(q) + .25 * math.sin(2 * q + 1.2) + .16 * math.sin(3.7 * q + t))))
        g = C.LinearGradient(0, base - big, 0, base + step * 2.4)
        g.add_color_stop_rgba(0, *mix_hex(tones[0], '#cfdccb', .22 - .1 * u), a)
        g.add_color_stop_rgba(.3, *mix_hex(tones[0], tones[1], .35 + .3 * u), a)
        g.add_color_stop_rgba(1, *mix_hex(tones[0], tones[1], 1.), a)
        c.new_path()
        c.move_to(-30, H + 40)
        for p in line:
            c.line_to(*p)
        c.line_to(W + 46, H + 40)
        c.close_path()
        c.set_source(g)
        c.fill()
        for p, q in zip(line, line[1:]):                                                     # foam on the steep crests
            high = cl((base - (p[1] - tilt * (p[0] - W / 2))) / big)
            if high > .25:
                c.set_source_rgba(*col(foam)[:3], a * (high - .25) * 1.1)
                c.set_line_width(3 + 11 * high * (.5 + .6 * u))
                c.set_line_cap(C.LINE_CAP_ROUND)
                c.move_to(*p)
                c.line_to(*q)
                c.stroke()
        for b, d, e in r.random((26, 3)):                                                    # flecks that drift
            x = (b * (W + 200) + t * (50 + 60 * u) * (1 if k % 2 else -1)) % (W + 200) - 100
            i = int(cl((x + 30) / 16, 0, len(line) - 1))
            y = line[i][1] + 14 + 60 * d * (.5 + u)
            c.set_source_rgba(*col(foam)[:3], a * .30 * e)
            c.set_line_width(2 + 3 * u)
            c.move_to(x - 16 - 20 * e, y)
            c.line_to(x + 16 + 20 * e, y + 2)
            c.stroke()


def spray(f, x, y, t0, n=46, speed=900, seed=1, size=7, life=1.1):
    """Water thrown up, in picture points."""
    u = f.t - t0
    if not 0 < u < life:
        return
    r, s = np.random.default_rng(seed), f._open()
    for b, d, e in r.random((n, 3)):
        an, v = math.pi * (.15 + .7 * b), speed * (.25 + .75 * d)
        s.dot(x + math.cos(an) * v * u * .6, y - math.sin(an) * v * u + 950 * u * u, size * (.4 + e), col(FOAM)[:3], (1 - u / life) * .9)


def sea(f, cam, night=0., flooded=True, far=3600., buildings=True, wave=150., clouds=.55):
    """Sky, river and polder in a storm. Returns the bag."""
    sky = [(h, mix_hex(a, b, night)) for (h, a), (_, b) in zip(GREY, DARK)]
    dome(f, cam, sky)
    if clouds:
        scud(f, cam, clouds, dark=mix_hex('#26363a', '#050b0d', night), light=mix_hex('#dfe6cf', '#3a5a54', night))
    tex = toned(flooded, 1 - .72 * night) if night else polder(flooded)
    land(f, cam, tex, BOX, mix_hex('#b4c0a8', '#264542', night), far, water=mix_hex('#4f6a68', '#0b1c1e', night), sky=sky, t=f.t * 2.2, wave=wave)
    bag = Bag(f, cam)
    if buildings:
        harbour(bag, 1 - .72 * night, f.t)
    return bag


def harbour(bag, dim, t):
    """Cranes, tanks and turbines on both banks."""
    r = np.random.default_rng(12)
    tone = lambda c: tuple(v * dim for v in col(c)[:3])
    for k in range(26):
        s = 1 if k % 2 else -1
        x, y = s * r.uniform(1500, 2900), r.uniform(-2900, 2400)
        if bag.cam.q((x, y, 50))[2] < 60:
            continue
        if k % 5 == 0:                                                                       # wind turbine
            bag.line((x, y, 0), (x, y, 260), 9, tone('#e6ebe2'))
            for m in range(3):
                q = t * 3 + k + m * 2.094
                bag.line((x, y - 4, 260), (x + 120 * math.cos(q), y - 4, 260 + 120 * math.sin(q)), 6, tone('#f2f5ee'))
        elif k % 5 in (1, 2):
            bag.box(x, y, 0, x + 130, y + 90, 60, tone('#c9ccb8'), tone('#9aa094'), tone('#7f8a84'))
        else:
            for q in (-20, 20):
                bag.line((x + q, y, 0), (x + q, y, 130), 7, tone('#c4552e'))
            bag.line((x - 90, y, 130), (x + 130, y, 150), 8, tone('#c4552e'))
            bag.line((x, y, 185), (x + 130, y, 150), 3, tone('#8a3a1e'))
            bag.line((x, y, 130), (x, y, 185), 6, tone('#c4552e'))
    for k in range(40):                                                                      # containers by the port, far inland
        s = 1 if k % 2 else -1
        x, y = s * r.uniform(720, 1380), r.uniform(-2900, -1100)
        h = 14 * r.integers(1, 6)
        c = ['#b8432c', '#3f6f8f', '#c9922e', '#4f7f5c', '#9aa59a'][k % 5]
        bag.box(x, y, 0, x + 110, y + 40, h, tone(c), tone(mix_hex(c, '#1a2628', .3)), tone(mix_hex(c, '#1a2628', .45)))


def freighter(bag, x, y, s=1., face=-1, dim=1., load=True, n=7):
    """A container ship that sails along y; face -1 comes in from the sea."""
    tone = lambda c: tuple(v * dim for v in col(c)[:3])
    L, B, D = 420 * s, 58 * s, 42 * s
    a = lambda u, v, z: (x + v, y + face * u, z)
    hull = [(-L / 2, -B / 2), (L / 2 - 70 * s, -B / 2), (L / 2, 0), (L / 2 - 70 * s, B / 2), (-L / 2, B / 2)]
    for p, q in zip(hull, hull[1:] + hull[:1]):
        nrm = np.array([(q[1] - p[1]), -(q[0] - p[0])])
        mid = np.array(a((p[0] + q[0]) / 2, (p[1] + q[1]) / 2, 20))
        side_ = np.array([-nrm[1] * 1., nrm[0] * face, 0])
        bag.face([a(*p, D), a(*q, D), a(*q, 9 * s), a(*p, 9 * s)], tone('#2f4a5c'), bias=2)
        bag.face([a(*p, 9 * s), a(*q, 9 * s), a(*q, -3), a(*p, -3)], tone('#a5402c'), bias=2)
    bag.face([a(*p, D) for p in hull], tone('#8b9a94'), bias=1)
    if load:
        r = np.random.default_rng(5)
        for k in range(n):
            u = -L / 2 + 105 * s + k * 36 * s
            for v in (-1, 0, 1):
                h = 11 * s * r.integers(2, 6)
                c = ['#c4472e', '#3f7fa0', '#d9a02e', '#4f8a62', '#b8c0b4', '#8a4a72'][r.integers(6)]
                y0, y1 = sorted((y + face * u, y + face * (u + 32 * s)))
                bag.box(x + v * 18 * s - 8.4 * s, y0, D, x + v * 18 * s + 8.4 * s, y1, D + h, tone(c), tone(mix_hex(c, '#101c20', .28)), tone(mix_hex(c, '#101c20', .42)), bias=-3)
    y0, y1 = sorted((y + face * (-L / 2 + 10 * s), y + face * (-L / 2 + 62 * s)))
    bag.box(x - B / 2 + 4, y0, D, x + B / 2 - 4, y1, D + 62 * s, tone('#eef0e8'), tone('#c6ccc2'), tone('#a9b2aa'), bias=-3)
    bag.box(x - B / 2 - 2, y0 + 6, D + 50 * s, x + B / 2 + 2, y1 - 6, D + 58 * s, tone('#33484b'), tone('#2a3c40'), tone('#22343a'), bias=-5)


# === the story ==============================================================================================
def at(f, i, u, span=.4):
    """0..1, eased, from the moment when the share u of line i has been spoken."""
    a, b = f.q[i]
    return ss((f.t - a - u * (b - a)) / span)


def title(f, i, text, y=330, size=210, colour=WHITE, delay=.05, until=None, sub=None):
    f.big(i, text, y=y, size=size, colour=colour, delay=delay, until=until, sub=sub)


def stepno(f, i, n, text, y=330):
    """A round number and what to do."""
    if f.clean:
        return
    k = eo(cl((f.since(i) - .02) / .22)) * (1 - ss((f.t - f.q[min(i + 1, len(f.q) - 1)][0] + .12) / .1) if i + 1 < len(f.q) else 1)
    if k <= 0:
        return
    w = f.s.width(text, 190)
    w = min(w, 760)
    x0 = W / 2 - (w + 190) / 2
    with paper(f) as p:
        p.disc(x0 + 72, y - 64, 92 * (1.3 - .3 * k), DEEP, k)
        p.disc(x0 + 72, y - 64, 78 * (1.3 - .3 * k), RED, k)
    f.s.text(str(n), x0 + 72, y - 64 + 50, 142, WHITE, k, outline=0, shadow=False)
    f.s.text(text, x0 + 190, y, 190, WHITE, k, align='l', outline=.10, fit=760)


def s0(f, i):
    """On a small boat between the two gates, and they come together."""
    t, u = f.t, wind(f, 0)
    roll = 4.2 * math.sin(t * 1.15 + .5)
    cam = Cam((mix(214, 196, u), mix(742, 722, u), 15 + 4 * math.sin(t * 1.3)), (mix(-16, -30, u), 500, 25), 80, roll=roll, mid=(W / 2, 880))
    b = sea(f, cam, buildings=False, clouds=.8)
    k = mix(.84, .965, u)
    gate(b, 1, k, 46)
    gate(b, -1, k, 46)
    b.draw()
    swell(f, 1150, 5, 46, 92, tilt=-math.tan(math.radians(roll)) * .6)
    for n, x in enumerate((180, 900, 520)):
        spray(f, x, 1190, .15 + 1.0 * n, 60, 1000, n + 2, 9)
    squall(f, 190)
    with paper(f) as p:                                                                      # the bow of our boat
        y = 1900 + 26 * math.sin(t * 1.3)
        with p.at(540, y, roll * 1.2):
            p.poly(curve([(-330, 120), (-190, -30), (0, -130), (190, -30), (330, 120)], 10, False), '#c93a24')
            p.poly(curve([(-250, 120), (-140, 0), (0, -84), (140, 0), (250, 120)], 10, False), '#7c2416')
            p.line(curve([(-330, 120), (-190, -30), (0, -130), (190, -30), (330, 120)], 10, False), '#f4f1e4', 13)
    if i == 0:
        title(f, 0, 'NO BUTTON', 320, 270, delay=-.6)


def s1(f, i):
    """From the air: the river to Rotterdam, the two arms at rest on the banks, and a ship that sails in between them."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(-620, -460, u), mix(2250, 2050, u), mix(1500, 1320, u)), (20, 160, 0), 70, roll=-3)
    b = sea(f, cam, flooded=False, far=5200, clouds=.4, wave=110)
    for s in (-1, 1):
        gate(b, s, 0, 30, n=14)
        knuckle(b, s)
    freighter(b, 60, mix(900, 420, u), 1.3)
    freighter(b, -230, -1300 + 60 * t, .9, face=1)
    b.draw()
    squall(f, 90, .2)
    title(f, i, 'ROTTERDAM', 300, 230)


def eiffel(bag, base, fall, along, tone='#8a6248'):
    """Four lattice legs that lean together; fall 0 stands, 1 lies on the ground."""
    al = np.array([along[0], along[1], 0.])
    ac = np.array([-along[1], along[0], 0.])
    a = math.pi / 2 * (1 - fall)
    axis = al * math.cos(a) + np.array([0, 0, math.sin(a)])
    deep = np.cross(axis, ac) * (1 - .88 * fall)
    hs = [0, 70, 130, 187, 280, 377, 520, 680, 906, 1000, 1083]
    ws = [205, 168, 135, 110, 84, 62, 42, 28, 16, 9, 1]
    lift = np.array([0, 0, 1.]) * 205 * fall * 0
    pt = lambda h, w, p, q: np.array([base[0], base[1], 0.]) + lift + axis * h + ac * w * p + deep * w * q + np.array([0, 0, w * fall * .12])
    dark = mix_hex(tone, '#2a1a14', .35)
    flat = lambda h, w: np.array([base[0], base[1], 0.]) + axis * h + ac * w + np.array([0, 0, 14 * fall])
    for p in (-1, 1):                                                                    # its outline, so that everybody knows it
        for (h0, w0), (h1, w1) in zip(zip(hs[:5], ws[:5]), zip(hs[1:6], ws[1:6])):
            i0, i1 = [[60, 74, 84, 88, 52, 46][hs.index(h)] for h in (h0, h1)]
            bag.face([flat(h0, p * w0), flat(h1, p * w1), flat(h1, p * max(0, w1 - i1)), flat(h0, p * max(0, w0 - i0))], tone, .92)
    bag.face([flat(377, -62), flat(520, -42), flat(520, 42), flat(377, 62)], tone, .92)
    bag.face([flat(520, -42), flat(680, -28), flat(680, 28), flat(520, 42)], tone, .92)
    bag.face([flat(680, -28), flat(1083, -2), flat(1083, 2), flat(680, 28)], tone, .92)
    for (h0, w0), (h1, w1) in zip(zip(hs, ws), zip(hs[1:], ws[1:])):
        for p, q in ((-1, -1), (1, -1), (1, 1), (-1, 1)):
            bag.line(pt(h0, w0, p, q), pt(h1, w1, p, q), 9 if h0 < 377 else 7, tone)
            if h0 < 377:
                i0, i1 = max(0, w0 - 46) / w0, max(0, w1 - 40) / w1
                bag.line(pt(h0, w0, p * i0, q), pt(h1, w1, p * i1, q), 6, dark)
                bag.line(pt(h0, w0, p, q), pt(h1, w1, p * i1, q), 3.5, dark)
                bag.line(pt(h0, w0, p * i0, q), pt(h1, w1, p, q), 3.5, dark)
        if h0 >= 377:
            for p, q, m, n in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)):
                bag.line(pt(h0, w0, p, q), pt(h1, w1, m, n), 3.2, dark)
                bag.line(pt(h0, w0, m, n), pt(h1, w1, p, q), 3.2, dark)
    for h, w in ((187, 118), (377, 68), (906, 22)):
        for e in (0, 12):
            for p, q, m, n in ((-1, -1, 1, -1), (1, -1, 1, 1), (1, 1, -1, 1), (-1, 1, -1, -1)):
                bag.line(pt(h + e, w, p, q), pt(h + e, w, m, n), 8, tone)


def s2(f, i):
    t, u = f.t, wind(f, i)
    fall = at(f, i, .50, 1.0)
    fall = fall * fall
    cam = Cam((mix(1980, 1700, u), mix(-760, -380, u), mix(560, 2350, ss(u * 1.25))), (mix(930, 1150, u), mix(330, 430, u), mix(200, 0, u)), mix(62, 54, u), roll=3)
    b = sea(f, cam, flooded=False, far=6000, clouds=.5, buildings=False)
    gate(b, 1, 0, 30)
    knuckle(b, 1)
    gate(b, -1, 0, 30, n=10)
    d = (math.sin(.424), math.cos(.424))
    eiffel(b, (BX + 400 * d[1], BY - 400 * d[0] + 40), fall, d)
    b.draw()
    if fall > .98:
        f.shake(3)
    squall(f, 90, .2)
    k = at(f, i, .36, .4)
    if k > 0 and not f.clean:
        a, c = cam((BX, BY, 40)), cam(spot(1, SHUT - ARC * 1.54, R, 40))
        f.s.text('GATE + ARM', (a[0] + c[0]) / 2 - 90, (a[1] + c[1]) / 2 + 40, 84, WHITE, k, outline=.16)
    title(f, i, 'EIFFEL TOWER', 300, 190, GOLD, delay=1.6)


@functools.lru_cache(None)
def village():
    """A row of Dutch houses and a small church."""
    def paint(p):
        r = np.random.default_rng(3)
        def house(x, w, h, tone, roof):
            p.box(x, 0, x + w, h, tone)
            for y in np.arange(1, h, 1.1):
                p.line([(x, y), (x + w, y)], '#1a1416', .12, .35)
            n = 4
            pts = [(x - .4, h)]
            for k in range(n):
                pts += [(x - .4 + (w / 2 - 1.4) * k / n, h + 9 * k / n), (x - .4 + (w / 2 - 1.4) * k / n, h + 9 * (k + 1) / n)]
            pts += [(2 * x + w - a, b) for a, b in pts[::-1]]
            p.poly(pts, mix_hex(tone, '#000000', .12), edge='#cfc8b4', ew=.5)
            p.box(x + w * .5 - 1.5, 0, x + w * .5 + 1.5, 7, '#2c3a30')
            for a in (.2, .8):
                p.box(x + w * a - 1.7, 3, x + w * a + 1.7, 7.4, '#20262a', edge='#cfc8b4', ew=.4)
            for a in (.22, .78):
                p.box(x + w * a - 1.5, h - 5.4, x + w * a + 1.5, h - 1, '#20262a', edge='#cfc8b4', ew=.4)
            p.box(x + w * .5 - 1.3, h + 2, x + w * .5 + 1.3, h + 5.4, '#20262a', edge='#cfc8b4', ew=.4)
            p.box(x + w - 5, h + 3, x + w - 2.6, h + 12, '#4a2c28')
        x = -52
        for k in range(6):
            w = [17, 19, 16, 20, 17, 18][k]
            house(x, w, [15, 17, 14, 16, 18, 15][k], ['#5a3a36', '#6b5148', '#4f4a4e', '#70443a', '#58504a', '#63403c'][k], None)
            x += w + .8
    return Art(-54, 0, 58, 34, 15, paint, grain=.08)


WINDOWS = [(-52 + 17 * .2, 5.2), (-52 + 17 * .8, 5.2), (-34.2 + 19 * .22, 13.8), (-34.2 + 19 * .8, 5.2), (-14.4 + 16 * .5, 17.6), (2.4 + 20 * .22, 12.8), (2.4 + 20 * .8, 5.2), (23.2 + 17 * .5, 21.6), (23.2 + 17 * .78, 14.8), (41 + 18 * .2, 5.2)]


def flood(f, i, level, lit, people=0., wide=0.):
    """A village at night. level: the water in feet."""
    t, u = f.t, wind(f, i)
    f.view(mix(0, 3, u), mix(20, 21, u), mix(18.5, 14.5, wide), mid=900, turn=0)
    f.sky([(-20, '#0a1a1d'), (0, '#20403f'), (20, '#1a3236'), (60, '#0c191e')])
    f._bake()
    n = clouds_at(3, t * 40)
    a = (np.clip((n - .45) * 2, 0, 1) * .6)[..., None]
    f.img = (f.img * (1 - a) + np.float32([40, 46, 30]) * a).astype(np.uint8)
    f.art(village())
    with f.world() as p:
        for k, (x, y) in enumerate(WINDOWS):
            on = lit * cl((y + 2.5 - level) / 3) * (1 if k < 10 * lit + 1 else 0)
            if on > 0:
                p.box(x - 1.3, y - 2, x + 1.3, y + 2, '#ffc867', on)
                p.line([(x, y - 2), (x, y + 2)], '#5a3a20', .25, on)
                p.lamp(x, y, 9, '#ffb84a', .35 * on)
    top = lambda x: level + .55 * math.sin(x * .32 + t * 2.3) + .35 * math.sin(x * .71 - t * 3.1)
    xs = np.arange(-64, 66, 1.6)
    with f.world() as p:
        p.poly([(x, top(x)) for x in xs] + [(66, -60), (-66, -60)], p.shade(0, level, 0, level - 46, [(0, '#39635f'), (.12, '#1f4443'), (1, '#050e10')]), .94)
        p.line([(x, top(x)) for x in xs], '#cfe0d6', .32, .8)
        for k, (x, y) in enumerate(WINDOWS):
            on = lit * cl((y + 2.5 - level) / 3)
            if on > 0:
                for m in range(9):
                    yy = level - 1.5 - m * 2.2
                    w = (1.6 + .5 * math.sin(t * 4 + m * 2 + k)) * (1 - m / 10)
                    p.line([(x - w + math.sin(t * 2 + m), yy), (x + w + math.sin(t * 2 + m), yy)], '#ffc867', .5, .42 * on * (1 - m / 9))
        if people:
            for x, y, h, tone in ((30, 27, 5.4, '#5d7276'), (33.2, 27, 4.0, '#8a6a5a')):
                figure(p, x, y, h, top=tone, legs='#161c20', skin='#b8937c', arms=((60 + 20 * math.sin(t * 2.5), 80), (-70, -60)), a=people)
            bx = mix(-60, -22, ss(people)) + 1.5 * u
            by = top(bx)
            with p.at(bx, by, 3 * math.sin(t * 2)):
                p.poly(curve([(-9, 2.4), (-7, -.8), (6, -.8), (9.4, 3.2)], 6, False), '#3d2c22', edge='#8a6a4a', ew=.3)
                figure(p, -2, .5, 5.6, top='#3a4a44', legs='#161c20', skin='#b8937c', arms=((-10, 10), (-30, -10)))
                p.disc(4.6, 4.4, .8, '#ffe2a0')
                p.lamp(4.6, 4.4, 11, '#ffcf7a', .6)


def s3(f, i):
    flood(f, i, mix(-1.5, 9.5, ss(wind(f, i))), 1.)
    squall(f, 150, .22, '#a9c4bc')
    title(f, i, '1953', 340, 300)


def s4(f, i):
    k = wind(f, i)
    flood(f, i, 9.5 + 4 * k, 1 - .9 * k, people=ss(k * 1.5), wide=k)
    squall(f, 90, .14, '#a9c4bc')
    if not f.clean:
        f.s.text('1,836', W / 2, 400, 270, WHITE, at(f, i, .15, .5), outline=.08)


def console(p, t, glow=1.):
    """A desk with a keyboard nobody touches and an empty chair."""
    p.box(-30, 0, 30, 1.2, '#4d5f5e')
    p.box(-28, -13, -25, 0, '#33444a')
    p.box(25, -13, 28, 0, '#33444a')
    p.box(-9, 1.2, 9, 2.0, '#20292c', r=.3)
    for k in range(14):
        p.box(-8.4 + 1.2 * k, 1.9, -7.5 + 1.2 * k, 2.3, '#8fa39c')
    p.box(15, 1.2, 18.4, 5.4, '#c93a24', r=.5)                                                    # a cold mug
    p.poly(curve([(18.4, 4.4), (20, 4.2), (19.8, 2.4), (18.4, 2.2)], 6, False), None, edge='#c93a24', ew=.6)


def s5(f, i):
    """The control room: the chair is empty, the machine is awake."""
    t, u = f.t, wind(f, i)
    f.view(mix(0, 1.5, u), mix(13, 14, u), mix(17.5, 20.5, u), mid=930)
    f.sky([(-40, '#131d20'), (20, '#22343a'), (60, '#16262a')])
    k = at(f, i, .55, .25)
    with f.world() as p:
        p.box(-60, -14, 60, -60, p.shade(0, -14, 0, -44, [(0, '#3a4c4c'), (1, '#1c282a')]))
        for x, w in ((-27, 15), (12, 15)):                                                         # windows with rain
            p.box(x, 14, x + w, 38, '#62777a', edge='#0f191c', ew=1.2)
            p.poly([(x, 14), (x + w, 14), (x + w, 21), (x, 23)], '#3f5759')
            for n in range(12):
                a, b = np.random.default_rng(n).random(2)
                y = 38 - ((b * 24 + t * 14) % 24)
                p.line([(x + a * w, y), (x + a * w - .6, max(14, y - 2.6))], '#cfdcd4', .16, .7)
        console(p, t)
        p.box(-11.5, 4.5, 11.5, 20.5, '#0c1416', r=.8)
        p.box(-10.5, 5.5, 10.5, 19.5, mix_hex('#0d2a24', '#1d6a4c', k), r=.4)
        pulse = .6 + .4 * math.sin(t * 6)
        for n in range(7):
            w = [13, 9, 16, 11, 15, 8, 12][(n + int(t * 3)) % 7]
            p.line([(-9, 17.8 - 1.7 * n), (-9 + w * mix(.4, 1, k), 17.8 - 1.7 * n)], '#7dffc0', .55, mix(.35, .95, k))
        p.lamp(0, 12, 34, '#5affb0', (.10 + .30 * k) * (.85 + .15 * pulse))
        turn = 24 * math.sin(t * .9) * (1 - u * .5)                                               # the chair swings as if somebody had just left
        with p.at(0, -13):
            p.line([(0, 0), (0, 8)], '#0e1517', 1.2)
            for a in (-1, 0, 1):
                p.line([(0, 1), (a * 6, -1)], '#0e1517', 1.0)
            w = 6.4 * (.75 + .25 * math.cos(math.radians(turn * 2)))
            p.box(-w, 8, w, 10.4, '#8a2e20', r=1)
            p.box(-w * .86, 11, w * .86, 23, '#b23a26', r=2)
            p.box(-w * .7, 12.4, w * .7, 21.4, '#c93a24', r=1.6)
    if not f.clean:
        f.s.text('NO HUMAN', W / 2, 330, 250, WHITE, at(f, i, .1, .25) * (1 - k), outline=.09)
        f.s.text('COMPUTER', W / 2, 330, 250, col('#7dffc0')[:3], k, outline=.09)


def s6(f, i):
    """What the computer sees: the forecast, drawn again every ten minutes."""
    t, u = f.t, wind(f, i)
    f.view(0, 0, 100, mid=930)
    f.sky([(-10, '#06140f'), (0, '#0e2c22'), (10, '#06140f')])
    a = f.since(i)
    with f.world() as p:
        for x in np.arange(-5, 5.1, .5):
            p.line([(x, -9), (x, 9)], '#2c6a50', .012, .6)
        for y in np.arange(-9, 9, .5):
            p.line([(-5.5, y), (5.5, y)], '#2c6a50', .012, .6)
        lim = 2.6
        p.line([(-5.5, lim), (5.5, lim)], RED, .07, .95, dash=[.3, .16])
        n = int(a / .5)
        for m in range(max(0, n - 4), n + 1):                                                     # each new run replaces the one before
            r = np.random.default_rng(m + 3)
            lift = min(1.15, .10 + .135 * m) + r.normal() * .05
            pts = [(x, -2.4 + 1.25 * math.sin(x * 1.5 + .4) + (2.0 + 2.1 * lift) * math.exp(-((x - 1.7) / 1.5) ** 2)) for x in np.arange(-5.5, 5.6, .12)]
            k = eo(cl((a - m * .5) / .2)) if m == n else 1
            q = pts[:max(2, int(len(pts) * k))]
            new = m == n
            if new:
                p.poly(q + [(q[-1][0], -9), (q[0][0], -9)], '#58e6a8', .13)
            p.line(q, '#baffdd' if new else '#3f9a74', .10 if new else .05, 1 if new else .25 + .12 * (m - n + 4))
            if new:
                p.disc(*q[-1], .15, '#ffffff')
        sweep = (a * 4) % 13 - 6.5
        p.box(sweep - .6, -9.5, sweep, 9.5, '#7dffc0', .05)
    f.bloom(.9, 150)
    f.label('ALMOST 10 FT', -3.3, 2.6, 74, '#ff8a70', 1, dy=-26)
    mins = 10 * int(a / .5)
    if not f.clean:
        f.s.digits(f'{13 + (40 + mins) // 60:02d}:{(40 + mins) % 60:02d}', W / 2, 1600, 150, col('#7dffc0')[:3], 1)
    stepno(f, i, 1, 'LOOK AHEAD')


def s7(f, i):
    """Red lights, and a ship that has to wait."""
    t, u = f.t, wind(f, i)
    roll = 2.4 * math.sin(t * 1.1)
    cam = Cam((-250, 420, 52), (40, mix(1130, 1100, u), 64), 66, roll=roll)
    b = sea(f, cam, night=.25, far=3400)
    ship = mix(1000, 940, eo(u))
    freighter(b, 120, ship, 1.25, n=6)
    b.draw()
    swell(f, 1330, 4, 30, 110, tilt=-math.tan(math.radians(roll)) * .6)
    squall(f, 130, .26)
    k = at(f, i, .52, .15)
    with paper(f) as p:
        p.box(806, 420, 832, 1920, '#8d978e')
        p.box(700, 430, 940, 960, '#22343a', r=24)
        for n in range(3):
            on = at(f, i, .50 + .08 * n, .12)
            p.disc(820, 530 + 165 * n, 66, mix_hex('#3a2422', '#ff3b22', on), edge='#0f191c', ew=8)
        x = 190                                                                                 # the tide staff
        p.box(x - 52, 560, x + 52, 1920, '#f2f4ea')
        for n in range(24):
            p.box(x - 52, 560 + 60 * n, x - 52 + (60 if n % 2 else 34), 574 + 60 * n, '#1d2c30')
        p.box(x - 96, 690, x + 96, 712, RED)
        lv = mix(1050, 700, at(f, i, .0, 1.9)) + 10 * math.sin(t * 3)
        p.box(x - 52, lv, x + 52, 1920, '#3f6a6a', .8)
        p.poly([(x + 60, lv), (x + 130, lv - 40), (x + 130, lv + 40)], GOLD)
    for n in range(3):
        on = at(f, i, .50 + .08 * n, .12)
        f.s.glow(820, 530 + 165 * n, 300, (1, .25, .14), .55 * on)
    stepno(f, i, 2, 'STOP SHIPS')


# --- cut through the gate ---------------------------------------------------------------------------------------
def body(b):
    """The L-shaped section, standing with its foot at height b."""
    return [(0, b), (49, b), (49, b + 24), (18, b + 30), (18, b + 72), (0, b + 72)]


def hull(f, b, fill=0., cut='#c8cec2', seed=1, arm=True, man=True, dim=1.):
    """The hollow steel gate, cut open. fill: how much water is inside."""
    t = f.t
    tone = lambda c: tuple(v * dim for v in col(c)[:3])
    with f.world() as p:
        if arm:
            for (x0, y0), (x1, y1), w in (((18, b + 62), (420, b + 78), 5.9), ((49, b + 12), (420, b + 30), 5.9)):
                p.line([(x0, y0), (x1, y1)], tone('#5c6b6a'), w + 1.2)
                p.line([(x0, y0), (x1, y1)], tone('#e6eae0'), w)
                p.line([(x0, y0 + 1.5), (x1, y1 + 1.5)], tone('#ffffff'), 1.2, .8)
            for k in range(9):
                x = 60 + 42 * k
                p.line([(x, b + 12 + (x - 49) * .0485), (x + 21, b + 62 + (x + 3) * .04)], tone('#c2c9bd'), 2.6)
                p.line([(x + 42, b + 12 + (x - 7) * .0485), (x + 21, b + 62 + (x + 3) * .04)], tone('#c2c9bd'), 2.6)
        out = body(b)
        p.poly(out, tone('#20302f'))
        inner = [(1.6, b + 1.6), (47.4, b + 1.6), (47.4, b + 22.6), (16.4, b + 28.5), (16.4, b + 70.4), (1.6, b + 70.4)]
        p.poly(inner, p.shade(0, b, 0, b + 72, [(0, tone('#31474a')), (1, tone('#5f7673'))]))
        if fill > 0:
            with p.clip(inner):
                lv = b + 1.6 + 46 * fill
                xs = np.arange(0, 50, 1.2)
                p.poly([(x, lv + .5 * math.sin(x * .6 + t * 5) + .35 * math.sin(x * 1.3 - t * 7)) for x in xs] + [(50, b), (0, b)], p.shade(0, lv, 0, b, [(0, tone('#5fa39c')), (1, tone('#1f5654'))]), .95)
                p.line([(x, lv + .5 * math.sin(x * .6 + t * 5) + .35 * math.sin(x * 1.3 - t * 7)) for x in xs], tone('#d9eee4'), .5)
        with p.clip(inner):
            for y in (b + 12, b + 44, b + 57):
                p.line([(0, y), (50, y)], tone('#a9b3a8'), .8)
            for x in (16.5, 32):
                p.line([(x, b), (x, b + 28)], tone('#a9b3a8'), .8)
            for y0, y1, x0, x1 in ((b, b + 12, 0, 16.5), (b + 12, b + 28, 16.5, 32), (b, b + 12, 32, 49), (b + 30, b + 44, 0, 17), (b + 57, b + 72, 0, 17)):
                p.line([(x0, y0), (x1, y1)], tone('#8f9a90'), .5)
        p.poly(out, None, edge=tone('#f0f3ea'), ew=1.9)
        p.poly(out, None, edge=tone('#5c6b6a'), ew=.3)
        p.line([(1, b + 72), (1, b + 76.5), (17, b + 76.5), (17, b + 72)], tone('#d8ddd2'), .4)
        if man:
            figure(p, 9, b + 72, 5.9, top='#f08a24', legs='#243238', skin='#c99a7c', arms=((-60, -30), (-90, -80)))
            hard_hat(p, 9, b + 72, 5.9, HARD_)


HARD_ = '#f4f1e4'


def bed(f, mud=1., night=0., dock=False):
    """Sill, river bottom and the sand below."""
    tone = lambda c: mix_hex(c, '#06100f', night * .6)
    with f.world() as p:
        p.box(-260, -200, 420, -60, p.shade(0, -60, 0, -130, [(0, tone('#8a7a58')), (.2, tone('#6e6046')), (1, tone('#33302a'))]))
        r = np.random.default_rng(6)
        for _ in range(260):
            x, y = r.uniform(-250, 410), r.uniform(-150, -62)
            p.disc(x, y, r.uniform(.5, 2.4), tone(['#a59470', '#57503c', '#94845f'][r.integers(3)]), .7, squash=.6)
        for x in np.arange(-30, 84, 14):
            p.box(x, -190, x + 4.5, -74, tone('#8f8a78'))
            p.line([(x + 1.2, -190), (x + 1.2, -74)], tone('#b9b39c'), .6)
        for y in (-88, -108, -134):
            p.line(curve([(q, y + 2.2 * math.sin(q * .07 + y)) for q in range(-260, 430, 30)], 6, False), tone('#4a4234'), .8, .7)
        p.poly([(-26, -56), (76, -56), (88, -74), (-38, -74)], p.shade(0, -56, 0, -74, [(0, tone('#d3d4c6')), (.2, tone('#b1b4a6')), (1, tone('#7d8278'))]), edge=tone('#5f655c'), ew=.6)
        for x in (8, 42):
            p.line([(x, -56), (x, -74)], tone('#8a8f84'), .5)
        if mud > 0:
            xs = np.arange(-60, 112, 2.)
            p.poly([(x, -56 - (2.0 if x < -26 or x > 76 else 0) + mud * (2.0 + .9 * math.sin(x * .33) + .5 * math.sin(x * .9 + 1))) for x in xs] + [(112, -62), (-60, -62)], tone('#5a4630'))


def waters(f, left, right, night=0., rough=1., x0=0., x1=49.):
    """The sea on the left, the river on the right, and both meet below the gate."""
    t = f.t
    tone = lambda c: mix_hex(c, '#04100f', night * .62)
    top = lambda x, lv, k: lv + k * (2.6 * math.sin(x * .09 + t * 2.1) + 1.3 * math.sin(x * .21 - t * 2.9))
    with f.world() as p:
        g = p.shade(0, 12, 0, -60, [(0, tone('#7fa5a0')), (.16, tone('#4f7f7c')), (1, tone('#1c3f42'))])
        a = [(x, top(x, left, rough)) for x in np.arange(-260, x0 + 2, 3.)]
        b = [(x, top(x, right, .35 * rough)) for x in np.arange(x1 - 32, 422, 3.)]
        p.poly(a + [(x0, -61), (-260, -61)], g)
        p.poly(b + [(420, -61), (x1 - 32, -61)], g)
        p.box(x0 - 1, -61, x1 + 1, -40, g)
        for line, k in ((a, 1), (b, .5)):
            p.line(line, tone('#f2f7f0'), 1.5 * k, .9)
            p.line([(x, y - 2.2) for x, y in line], tone('#cfe2da'), .7, .5)
        r = np.random.default_rng(4)
        for u, v, w in r.random((70, 3)):                                                     # bubbles and grit
            x = (u * 680 + t * 9 * (.4 + w)) % 680 - 260
            p.disc(x, -58 + 50 * v, .3 + .7 * w, tone('#cfe2da'), .35)


def backdrop(f, night=0.):
    """The other bank behind the cut."""
    f.sky([(-60, mix_hex('#a9b79a', '#16302e', night)), (30, mix_hex('#c3ccae', '#24443f', night)), (90, mix_hex('#7f9492', '#10201f', night)), (190, mix_hex('#4f6265', '#070f13', night))])
    f._bake()
    n = clouds_at(8, f.t * 30)
    a = (np.clip((n - .44) * 2.4, 0, 1) * .5)[..., None]
    f.img = (f.img * (1 - a) + np.array(col(mix_hex('#33484b', '#070f13', night))[2::-1]) * 255 * a).astype(np.uint8)
    with f.world() as p:
        tone = lambda c: mix_hex(c, '#06100f', night * .7)
        p.poly([(-260, 8), (-260, 20), (-120, 17), (40, 22), (200, 18), (420, 21), (420, 8)], tone('#6f8560'))
        for x in (-150, -60, 130, 260):
            p.line([(x, 18), (x, 84)], tone('#dfe5da'), 2.2)
            for m in range(3):
                q = f.t * 3 + x + m * 2.094
                p.line([(x, 84), (x + 30 * math.cos(q), 84 + 30 * math.sin(q))], tone('#eef2ea'), 1.5)


def s8(f, i):
    """The dock fills and the gate lifts off its blocks."""
    t, u = f.t, wind(f, i)
    fill = at(f, i, .16, 1.7)
    lift = at(f, i, .58, .9)
    b = -56 + 15 * lift + .8 * math.sin(t * 2) * lift
    f.view(mix(34, 30, u), mix(-12, -10, u), mix(8.6, 8.0, u), mid=930)
    backdrop(f)
    lv = mix(-58, -14, fill)
    with f.world() as p:
        p.box(-260, -200, 420, -4, p.shade(0, -4, 0, -140, [(0, '#6f7d58'), (.05, '#7a6a4c'), (1, '#33302a')]))
        for x in np.arange(-28, 130, 13):
            p.box(x, -150, x + 4, -66, '#8f8a78')
            p.line([(x + 1, -150), (x + 1, -66)], '#b9b39c', .6)
        for y in (-84, -104, -128):
            p.line(curve([(q, y + 2.2 * math.sin(q * .07 + y)) for q in range(-260, 430, 30)], 6, False), '#4a4234', .8, .7)
        p.box(-34, -66, 132, -4, '#a9ac9e')
        p.box(-26, -58, 124, 0, p.shade(0, 0, 0, -58, [(0, '#b9bdae'), (1, '#8b9186')]))
        for y in np.arange(-54, -4, 8):
            p.line([(-26, y), (124, y)], '#858b80', .4)
        for x in np.arange(-20, 124, 16):
            p.line([(x, -58), (x, 0)], '#858b80', .3)
        for x in (3, 20, 37):
            p.box(x, -58, x + 9, -56, '#5a4a38')
    hull(f, b)
    with f.world() as p:
        xs = np.arange(-26, 125, 2.)
        p.poly([(x, lv + .8 * math.sin(x * .2 + t * 4)) for x in xs] + [(124, -58), (-26, -58)], p.shade(0, lv, 0, -58, [(0, '#8fbfb8'), (1, '#2f6a68')]), .72)
        p.line([(x, lv + .8 * math.sin(x * .2 + t * 4)) for x in xs], '#f2f7f0', 1.0)
        if fill < .98:                                                                         # water shoots in through a pipe
            for k in range(26):
                q = (k / 26 + t * 1.5) % 1
                x = -26 + 34 * q
                p.disc(x, mix(-16, lv, q * q) + .8 * math.sin(k), 2.6 * (1 - .3 * q), '#e2f0ea', .8)
            p.box(-38, -21, -24, -11, '#58625a')
        p.box(-60, 0, -26, 3, '#c9cabb')
        p.box(124, 0, 170, 3, '#c9cabb')
    f.view(f.cx, f.cy, f.z)
    k = lift * (1 if not f.clean else 0)
    if k > 0:
        f.arrow((-12, b + 20), (-12, b + 46), GOLD, 18, k)
    stepno(f, i, 3, 'FLOOD IT')


def s9(f, i):
    """Under the arm, at the joint: the whole bank seems to turn."""
    t, u = f.t, wind(f, i)
    swing = mix(.04, .46, ss(u))
    cam = Cam((mix(742, 730, u), mix(-104, -98, u), 31), (mix(600, 575, u), 90, mix(40, 36, u)), 72, roll=-2, mid=(W / 2, 850))
    b = sea(f, cam, far=3800, clouds=.7)
    gate(b, 1, swing, 42)
    gate(b, -1, swing, 42, n=12)
    knuckle(b, 1)
    knuckle(b, -1)
    for n, (x, y) in enumerate(((676, -52), (684, -47), (590, -60))):
        b.man(x, y, 9, 6, bias=-8, top='#f08a24', legs='#243238', skin='#c99a7c', helmet=HARD_, face=-1, arms=((20 + 10 * math.sin(t * 2), 30), (-80, -70)))
    b.draw()
    squall(f, 110, .22)
    k = at(f, i, .68, .3)
    x, y = cam((BX, BY, 18))
    r = cam.scale((BX, BY, 18)) * 16.5
    if k > 0 and not f.clean:
        with paper(f) as p:
            p.line([(x - r, y), (x + r, y)], DEEP, 20, k)
            p.line([(x - r, y), (x + r, y)], GOLD, 9, k)
            for s in (-1, 1):
                p.line([(x + s * r, y - 30), (x + s * r, y + 30)], GOLD, 9, k)
        f.s.text('33 FT', x, y - 40, 120, col(GOLD)[:3], k, outline=.12)
    stepno(f, i, 4, 'SWING OUT')


def s10(f, i):
    """In the river: valves open, the gate goes down."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .18, 2.2)
    b = mix(-30, -44, k)
    f.view(mix(26, 24, u), mix(-10, -16, u), mix(7.6, 8.2, u), mid=930)
    backdrop(f)
    bed(f)
    waters(f, 6, 3)
    hull(f, b, fill=mix(.05, .80, k))
    with f.world() as p:
        for n in range(18):                                                                    # water jets inside
            q = (n / 18 + t * 2) % 1
            p.disc(2 + 11 * q, b + 20 - 14 * q * q, .9, '#e2f0ea', .9)
        r = np.random.default_rng(2)
        for a, c, d in r.random((60, 3)):                                                       # air leaves
            y = ((c * 40 + t * 22 * (.6 + d)) % 42)
            p.disc(-3 - 9 * a, b + 10 + y, .5 + d, '#eef6f0', .6 if b + 10 + y < 4 else 0)
    f.arrow((70, b + 64), (70, b + 34), GOLD, 20, at(f, i, .3, .4))
    stepno(f, i, 5, 'SINK IT')


def s11(f, i):
    """Three feet of water are left under it."""
    t, u = f.t, wind(f, i)
    z = eo(at(f, i, .15, 1.0))
    b = mix(-44, -51.6, eo(cl((f.since(i) + .1) / .55)))
    f.view(mix(24, 31, z), mix(-20, -47, z), math.exp(mix(math.log(8.2), math.log(21), z)), mid=900)
    backdrop(f)
    bed(f)
    waters(f, 6, 3)
    hull(f, b, fill=.8)
    title(f, i, 'STOP', 380, 380, '#ff6a50', delay=.12)
    k = at(f, i, .58, .3)
    if k > 0:
        for s in (-1, 1):
            f.arrow((13, -53.0 + s * 6.5), (13, -53.0 + s * 1.9), GOLD, 16, k)
        f.label('3 FT', 31, -57.5, 150, GOLD, k, dy=50)


def s12(f, i):
    """Close to the sill: a soft brown bed."""
    t, u = f.t, wind(f, i)
    f.view(mix(20, 34, u), -50.5, mix(33, 36, u), mid=900)
    bed(f)
    waters(f, 6, 3)
    bed(f, .72)
    with f.world() as p:
        r = np.random.default_rng(9)
        for a, c, d in r.random((170, 3)):                                                     # silt that sinks
            y = -40 - ((c * 16 + t * 1.3 * (.4 + d)) % 15)
            p.disc(6 + 60 * a + .6 * math.sin(t + d * 9), y, .10 + .22 * d, '#7a6040', .75)
        for x, s in ((26, 1.), (47, .7)):                                                      # a flatfish and a crab live here
            with p.at(x + math.sin(t * .8 + x), -53.0, 4 * math.sin(t * 2 + x), s):
                p.poly(curve([(-2.6, 0), (-1.2, .9), (1.2, .9), (2.4, .1), (1.2, -.5), (-1.2, -.5)], 6), '#8c7350')
                p.poly([(2.2, .1), (3.4, .8), (3.4, -.6)], '#7a6344')
                p.disc(-1.7, .45, .16, '#161410')
    hull(f, -51.6, fill=.8, arm=False, man=False)
    title(f, i, 'MUD', 380, 330, '#d9a866', delay=.15)


def s13(f, i):
    """The current squeezes through and takes the mud along."""
    t, u = f.t, wind(f, i)
    a = f.since(i)
    k = at(f, i, .12, .5)
    gone = at(f, i, .42, 1.8)
    f.view(mix(40, 50, u), -49, mix(24, 21, u), mid=900)
    f.shake(2.5 * k)
    bed(f, 0)
    waters(f, 7, 3)
    bed(f, 1.1 * (1 - gone))
    with f.world() as p:
        r = np.random.default_rng(5)
        for a_, c, d, e in r.random((150, 4)):                                                  # fast water
            q = (a_ + t * (1.1 + .8 * d)) % 1
            x = mix(-42, 104, q)
            squeeze = math.exp(-((x - 24) / 30) ** 2)
            y = mix(-50 + 22 * (c - .3), -55.4 + 3.2 * c, squeeze)
            l = 6 + 10 * d
            y2 = mix(-50 + 22 * (c - .3), -55.4 + 3.2 * c, math.exp(-((x - l - 24) / 30) ** 2))
            p.line([(x - l, y2), (x, y)], '#eefaf4', .22 + .3 * e, .75 * k)
        for a_, c, d, e in r.random((240, 4)):                                                  # mud on its way out
            q = (a_ + t * (.9 + .6 * d)) % 1
            x = mix(4, 110, q)
            y = -54.6 + 2.2 * c + max(0, x - 50) * (.05 + .30 * c * d) + .8 * math.sin(t * 5 + 9 * e)
            p.disc(x, y, .5 + 1.9 * e * (.5 + q), ['#5a4630', '#7a6040', '#483623'][int(e * 3)], .85 * k * (1 - .75 * gone) * (1 - q * .4))
    hull(f, -51.6, fill=.8, arm=False, man=False)
    title(f, i, 'SWEPT CLEAN', 360, 200, WHITE, delay=1.7)


def s14(f, i):
    """It lands."""
    t, u = f.t, wind(f, i)
    d = cl((f.since(i) - .48 * (f.q[i][1] - f.q[i][0])) / .22)
    b = mix(-51.6, -56, d * d)
    f.view(24, mix(-34, -22, u), mix(13, 10.5, u), mid=930)
    hit = f.since(i) - .48 * (f.q[i][1] - f.q[i][0]) - .22
    if 0 < hit < .4:
        f.shake(10 * (1 - hit / .4))
    backdrop(f)
    bed(f, 0)
    waters(f, 7, 2.5, rough=1.2)
    hull(f, b, fill=.9)
    if hit > 0:
        with f.world() as p:
            r = np.random.default_rng(5)
            for a, c, e in r.random((50, 3)):
                s = 1 if a > .5 else -1
                x = (52 if s > 0 else -3) + s * hit * 60 * c
                p.disc(x, -56 + hit * 24 * e, 1.5 + 4 * hit * e, '#e2eee6', .5 * max(0, 1 - hit / 1.1))
    stepno(f, i, 6, 'DOWN')


# --- 21 December 2023 -----------------------------------------------------------------------------------------------
UK = [(-3.2, 9.5), (-2.0, 8.9), (-1.7, 8.0), (-2.6, 7.2), (-1.6, 6.6), (-1.2, 5.4), (-.2, 4.6), (.2, 3.6), (.1, 2.9), (1.2, 2.9), (1.75, 2.3), (1.5, 1.6), (.8, 1.2), (1.3, .9), (.2, .4), (-2, .2), (-6, 0), (-6, 9.5)]
MAIN = [(1.6, .5), (2.6, .95), (3.4, 1.35), (4.0, 1.95), (4.5, 2.7), (4.8, 3.2), (6.0, 3.6), (7.2, 3.8), (8.3, 3.9), (8.6, 4.6), (8.2, 5.6), (8.1, 6.6), (9.0, 7.4), (10, 7.6), (14, 9), (14, -12), (-9, -12), (-9, -1.2), (-4, -.9), (-1, -.3)]


def s15(f, i):
    """The North Sea on a weather map: the storm pushes the water into the corner where the gate stands."""
    t, u = f.t, wind(f, i)
    f.view(mix(3.0, 3.7, u), mix(5.0, 3.7, u), mix(110, 165, u), mid=900)
    f.sky([(-6, '#20474b'), (12, '#183338')])
    with f.world() as p:
        for n in range(10):
            k = n / 10
            p.line(curve([(-6, 9.6 - .9 * n + .3 * math.sin(t + n)), (1, 9.0 - .9 * n), (6, 8.4 - .8 * n + .2 * math.sin(t * 1.3 + n)), (14, 8.8 - .8 * n)], 10, False), '#3c6c6e', .035, .8)
        for n in range(44):                                                                      # wind arrows toward the corner
            r = np.random.default_rng(n).random(3)
            q = (r[0] + t * (.35 + .2 * r[1])) % 1
            x, y = mix(1.2 + 5 * r[2], 3.0 + 1.6 * r[2], q), mix(9.6, 2.6, q)
            p.line([(x - .28 * (1.4 - r[2]), y + .62), (x, y)], '#e6f2ea', .055, .8 * math.sin(math.pi * q))
        for land_ in (UK, MAIN):
            p.poly([(x + .10, y - .12) for x, y in land_], '#0c1d20', .5)
            p.poly(land_, '#7f9468', edge='#dfe6cf', ew=.05)
        for pts in ([(4.05, 1.98), (4.8, 1.85), (5.8, 1.9), (6.6, 1.2), (7.0, .2), (7.6, -1.2), (8.2, -3)], [(4.5, 1.7), (5.4, 1.5), (5.9, .6), (5.6, -.8), (5.2, -2.6)], [(3.4, 1.35), (4.2, 1.1), (4.0, .2), (3.2, -.8)]):
            p.line(curve(pts, 8, False), '#4f7f86', .06)
        r = np.random.default_rng(2)
        for a_, b_, c_ in r.random((26, 3)):
            p.disc(3.6 + 6 * a_, -2.4 + 4.4 * b_, .04 + .05 * c_, '#e6e2c4', .8)
    f.cloud([(7.2 + 2.6 * math.cos(a + t * .5) * (1 - .06 * n), 8.0 + 1.7 * math.sin(a + t * .5) * (1 - .06 * n), .9 - .03 * n) for n, a in enumerate(np.linspace(0, 11, 20))], '#eef3ea', '#8fa09a', .55)
    x, y = f.px(4.15, 1.98)
    f.s.glow(x, y, 190 + 40 * math.sin(t * 6), (1, .35, .2), .8)
    f.s.dot(x, y, 22, col(RED)[:3])
    f.s.dot(x, y, 10, WHITE)
    f.label('ROTTERDAM', 4.15, 1.98, 62, WHITE, 1, dy=-50, dx=130)
    k = at(f, i, .40, 2.2)                                                                       # the forecast climbs to the line
    with paper(f) as p:
        p.box(70, 560, 250, 1250, '#0c1d20', .82, r=26)
        top = mix(1180, 704, k)
        p.box(110, top, 210, 1210, p.shade(0, 700, 0, 1210, [(0, '#ff6a50' if k > .97 else '#7fd0c0'), (1, '#2f7a72')]))
        p.box(84, 696, 236, 710, RED if k < .97 or math.sin(t * 16) > 0 else '#ffffff')
    if not f.clean:
        f.s.text('10 FT', 160, 672, 70, WHITE, 1, outline=.12)
    title(f, i, 'STORM PIA', 330, 240)


def s16(f, i):
    """One in the morning. Nobody is in the room."""
    t, u = f.t, wind(f, i)
    f.view(0, mix(11, 12, u), mix(40, 46, u), mid=930)
    f.sky([(-20, '#05090a'), (12, '#0c1a1c'), (40, '#05090a')])
    say = 'CLOSE AT 20:10'
    n = int(cl((f.since(i) - .45 * (f.q[i][1] - f.q[i][0])) / .8) * len(say))
    with f.world() as p:
        p.box(-30, -30, 30, 1, '#101a1c')
        p.box(-12.6, 2.6, 12.6, 21.8, '#04080a', r=.8)
        p.box(-11.6, 3.6, 11.6, 20.8, '#0b241c', r=.4)
        p.lamp(0, 12, 26, '#5affb0', .30)
        for k in range(13):
            p.box(-7.2 + 1.13 * k, -1.2, -6.2 + 1.13 * k, -.4, '#3f5f56')
    f.bloom(.5, 120)
    f.label('STORM SURGE FORECAST', 0, 18.4, 52, '#58e6a8', 1)
    f.label('OVER THE LINE' if int(t * 2) % 2 or u > .3 else ' ', 0, 14.2, 96, '#ff8a70', 1)
    f.label(say[:n] + ('_' if int(t * 3) % 2 else ''), 0, 7.6, 120, '#baffdd', 1, fit=900)
    with f.world() as p:                                                                       # a pager that dances on the desk
        j = .25 * math.sin(t * 60) * (1 if (t * 1.2) % 1 < .6 else 0)
        with p.at(6.6 + j, -5.6, 8 + 6 * j):
            p.box(-3, -1.9, 3, 1.9, '#1e2a2c', edge='#4d6a66', ew=.2, r=.5)
            p.box(-2.4, -.8, 2.4, 1.3, '#a8e08a' if (t * 1.2) % 1 < .6 else '#4a6a4a', r=.2)
    if not f.clean:
        f.s.text('1:00 A.M.', W / 2, 330, 230, WHITE, at(f, i, 0, .2) * (1 - at(f, i, .55, .2)), outline=.09)
        f.s.text('8:10 P.M.', W / 2, 330, 230, col(GOLD)[:3], at(f, i, .60, .2), outline=.09)


def s17(f, i):
    """Night, floodlights, and the white walls slide out. Two people watch with their hands in their pockets."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(742, 730, u), mix(1010, 990, u), 30), (mix(250, 220, u), 610, mix(20, 16, u)), 70, roll=1)
    b = sea(f, cam, night=1., far=2600, clouds=.7)
    k = mix(.25, .82, ss(u))
    gate(b, 1, k, 43, dim=.86, lamps=1)
    gate(b, -1, k, 43, dim=.72, lamps=1)
    b.draw()
    for s, n in ((1, 7), (-1, 5)):
        for a in np.linspace(SHUT - ARC * 1.04 * (1 - k), SHUT - ARC * 1.04 * (1 - k) - ARC, n):
            x, y = cam(spot(s, a, R - 2, 59))
            if cam.q(spot(s, a, R - 2, 59))[2] > 5:
                f.s.glow(x, y, 150 * (1 if s > 0 else .6), (1, .88, .62), .5)
    f.bloom(.6, 170)
    squall(f, 210, .34, '#dfeae4')
    with paper(f) as p:
        p.poly([(0, 1660), (1080, 1600), (1080, 1920), (0, 1920)], '#0a1413')
        p.line([(0, 1660), (1080, 1600)], '#4a5c56', 8)
        for x, h, face, tone in ((360, 560, 1, '#f08a24'), (600, 600, -1, '#f0b024')):
            with p.at(x, 1700, 0, h, sx=h):
                p.c.scale(1, -1)
                figure(p, 0, 0, 1., top=tone, legs='#1a2628', skin='#c99a7c', face=face, arms=((-104, -58), (-76, -118)))
                p.line([(-.09, .60), (.09, .60)], '#f4f1e4', .03, .9)
                hard_hat(p, 0, 0, 1., HARD_, face)
    if not f.clean:
        f.s.text('8:10 P.M.', W / 2, 330, 230, col(GOLD)[:3], at(f, i, 0, .2), outline=.09)


def s18(f, i):
    """Cut through the closed gate at night: high sea on the left, low river on the right."""
    t, u = f.t, wind(f, i)
    lv = mix(4, 10.3, at(f, i, .05, 2.0))
    f.view(mix(4, 22, u), mix(-14, -18, u), mix(9.0, 7.0, u), mid=950)
    beat = (t * .8) % 1
    f.shake(3.5 * math.exp(-beat * 6))
    backdrop(f, 1.)
    bed(f, 0, 1.)
    waters(f, lv, 1.5, .75, rough=1.5)
    hull(f, -56, fill=.95, dim=.92)
    with f.world() as p:
        p.lamp(9, 30, 60, '#ffe2a0', .45)
        r = np.random.default_rng(7)
        for a, c, e in r.random((60, 3)):                                                         # a wave breaks on the wall
            q = beat * 1.25
            p.disc(-2 - 26 * a * q * 1.5, lv + 30 * (c + .2) * q * 2.2 - 34 * q * q, .5 + 1.3 * e, '#f2f7f0', .85 * (1 - beat))
    squall(f, 170, .26, '#dfeae4')
    k = at(f, i, .42, .3)
    f.arrow((-62, lv - 20), (-8, lv - 20), '#ff7a5c', 24, at(f, i, .1, .5))
    f.label('10.3 FT', -26, lv, 130, GOLD, k, dy=-150)
    title(f, i, 'IT HOLDS', 330, 250, delay=1.9)


def s19(f, i):
    """Morning: the gates float home, and the first ship sails through."""
    t, u = f.t, wind(f, i)
    cam = Cam((mix(-420, -260, u), mix(2050, 1850, u), mix(1180, 980, u)), (20, 260, 0), 70, roll=mix(-3, 0, u))
    k = ss(u)
    f.morning = True
    sky = [(-1, '#3b4a46'), (-.02, '#f0c9a0'), (.0, '#f6dcb4'), (.06, '#dccfb4'), (.2, '#9fb0aa'), (.5, '#6d8688'), (1, '#4a6468')]
    dome(f, cam, sky)
    scud(f, cam, .45, dark='#5d7072', light='#ffe6c4')
    land(f, cam, polder(True), BOX, '#e2cdae', 4200, water='#55716c', sky=sky, t=t * 1.4, wave=130)
    b = Bag(f, cam)
    harbour(b, 1, t)
    for s in (-1, 1):
        gate(b, s, mix(.72, .02, k), 43)
        knuckle(b, s)
    freighter(b, -40, mix(1500, 760, u), 1.15)
    b.draw()
    f.bloom(.3, 215)
    title(f, i, 'AND WAIT', 300, 230, delay=2.0)


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]


def draw(f):
    SHOTS[f.i](f, f.i)


def cover(f):
    f.t = 1.35
    f.clean = True
    s0(f, 0)
    f.clean = False
    f.s.text('NO', W / 2, 420, 420, WHITE, outline=.08, fit=980)
    f.s.text('BUTTON', W / 2, 760, 400, col('#ffe27a')[:3], outline=.08, fit=1000)


def sound(m):
    at_, end = m.at, lambda i: m.q[i][1]
    m.score('deep', 0, at_(3), .9)
    m.score('night', at_(3), at_(5), .0)
    m.score('machine', at_(5), at_(8), .9)
    m.score('deep', at_(8), at_(11), .8)
    m.score('tide', at_(11), at_(13), .4)
    m.score('machine', at_(13), at_(15), 1.)
    m.score('tension', at_(15), at_(18), .9)
    m.score('deep', at_(18), at_(19), 1.)
    m.score('tide', at_(19), m.seconds, .6)
    storm = lambda i, j, g=.5: m.fx(m.rush(at_(j) - at_(i), 160, 1500), at_(i), g)
    storm(0, 3, .55)
    storm(3, 5, .35)
    storm(7, 8, .5)
    storm(9, 10, .35)
    storm(15, 16, .5)
    storm(17, 19, .6)
    m.fx(m.rush(m.seconds - at_(19), 200, 900), at_(19), .25)
    m.fx(m.boom(2.2, 36), .02, 1.)
    m.fx(m.groan(2.6, 58, 50), .2, .8)
    m.fx(m.horn(1.8, 98), .9, .5, -.4)
    m.fx(m.horn(2.0, 87), at_(1) + .4, .5, .4)
    m.fx(m.whoosh(1.0, 200, 1600, False), at_(2) + 1.7, .6)
    m.fx(m.boom(2.0, 34), at_(2) + 2.6, 1.1)
    m.fx(m.clank(150), at_(2) + 2.6, .6)
    m.fx(m.bell(2.6, 262), at_(3) + .1, .5)
    m.fx(m.bell(2.6, 262), at_(3) + 1.5, .4)
    m.fx(m.rumble(at_(5) - at_(3), 100), at_(3), .8)
    m.fx(m.bell(3.0, 220), at_(4) + .3, .4)
    m.fx(m.knock(180), at_(5) + .2, .4)
    for n in range(8):
        m.fx(m.tick(2100), at_(5) + 1.1 + .09 * n, .5)
    for n in range(9):
        m.fx(m.ping(79 + 2 * (n % 3), .5), at_(6) + .05 + .42 * n, .28)
    for n in range(3):
        m.fx(m.alarm(.30, 620), at_(7) + 1.7 + .38 * n, .6)
    m.fx(m.horn(1.6, 110), at_(7) + .4, .5)
    m.fx(m.rush(2.4, 300, 4200), at_(8) + .4, .9)
    m.fx(m.groan(1.3, 60, 74), at_(8) + 1.7, .7)
    m.fx(m.groan(3.2, 46, 42), at_(9) + .2, 1.)
    m.fx(m.rumble(3.0, 80), at_(9) + .2, .9)
    m.fx(m.ping(74, 1.2), at_(9) + 3.0, .4)
    m.fx(m.rush(2.0, 500, 3600), at_(10) + .3, .8)
    m.fx(m.groan(1.8, 70, 44), at_(10) + .6, .7)
    m.fx(m.clank(190), at_(11) + .45, 1.)
    m.fx(m.boom(1.4, 52), at_(11) + .45, .9)
    m.fx(m.ping(86, 1.0), at_(11) + 1.4, .4)
    for n in range(6):
        m.fx(m.knock(90 + 9 * (n % 2)), at_(12) + .3 + .4 * n, .35)
    m.fx(m.rush(max(2., at_(14) - at_(13) - .3), 400, 6000), at_(13) + .3, 1.2)
    m.fx(m.rumble(max(2., at_(14) - at_(13) - .3), 120), at_(13) + .3, 1.)
    m.fx(m.boom(2.6, 32), at_(14) + .7, 1.4)
    m.fx(m.clank(120), at_(14) + .7, 1.)
    for n in range(8):
        m.fx(m.ping(67 + n, .5), at_(15) + 2.0 + .25 * n, .2)
    m.fx(m.alarm(.6, 500), at_(15) + 4.3, .5)
    for n in range(3):
        m.fx(m.rush(.45, 90, 260) * 2, at_(16) + .1 + .83 * n, .5, .5)
    for n in range(14):
        m.fx(m.tick(1900), at_(16) + 1.9 + .057 * n, .5)
    m.fx(m.groan(3.0, 50, 46), at_(17) + .3, 1.)
    m.fx(m.horn(1.6, 92), at_(17) + .1, .5, -.3)
    for n in range(4):
        m.fx(m.explosion(1.4), at_(18) + .1 + 1.15 * n, .55)
    m.fx(m.boom(2.0, 36), at_(18) + 2.0, 1.)
    m.fx(m.horn(2.2, 131), at_(19) + 1.5, .5)
    for n in range(5):
        m.fx(m.ping(88 + 3 * (n % 2), .3), at_(19) + .5 + .5 * n, .12, .5)
