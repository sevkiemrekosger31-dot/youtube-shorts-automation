"""Niagara, summer 1969: the American Falls is switched off, looked at from inside, and switched on again.

A tray of vacation slides: strong Kodachrome colours, grain, dust and a slide that drops in with every line.
Front views are in feet: y = 0 is the river below, the crest is at 176. Views from the air use a small model: x to the right as seen from Canada,
y up the river, z up, the river above the falls lies at 0 and the gorge at -176.
"""
from contextlib import contextmanager
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, MID, W, Art, Pen, cl, cloud_plate, col, eo, mix, ss
from kit.mind import curve, figure, mix_hex

ID = 'niagara-the-summer-it-was-off'
TOPIC = 'Niagara Falls'
STRUCTURE = 'Niagara Falls'
WORLD = 'Vacation Slides'
TELLING = 'Taken apart'
KIND = 'waterfall'
COUNTRY = 'USA'
OPENING = 'question'
ENDING_KIND = 'quiet number'
TITLE = 'In 1969, They Turned Off the American Side of Niagara Falls'
ABOUT = ('In June 1969, the US Army Corps of Engineers built a 600-foot dam above the American Falls at Niagara and sent the river over the Horseshoe Falls instead. '
         'For 166 days, geologists could study the dry cliff, drill it, bolt it and keep it wet with sprinklers, while tourists came to see a waterfall without water. '
         'In the end, the huge pile of fallen rock that had started it all was left alone. Only the American side was turned off. Drawings are simplified.')
TAGS = ['Niagara Falls', '1969', 'Army Corps of Engineers', 'Engineering History', 'New York']
SOURCES = [
    ('Final report of the International Joint Commission, 1975: rockfalls, borings, water back on 25 November, no removal of the talus', 'https://apps.dtic.mil/sti/pdfs/ADA101298.pdf'),
    ('Army Corps of Engineers, Buffalo: who asked, where the water went, sprinklers, water back on 25 November', 'https://www.dvidshub.net/news/printable/326866'),
    ('The contract: 600 feet of dam, almost 28,000 tons, 9 to 12 June, a mere trickle, rocks almost halfway up, sprinklers, the boy with the horn, full flow the next day',
     'https://www.constructionequipmentguide.com/dewatering-the-american-falls-at-niagara/17175?markdown=1'),
    ('Day by day: 27,800 tons, three last truckloads, coins, police, cages, 185,000 tons in 1954', 'https://www.niagarafrontier.com/dewater.html'),
    ('The newspaper that warned in 1965, bolts and tendons, crowds, the decision to leave the rocks', 'https://www.history.com/articles/niagara-falls-dewatering-1969'),
    ('Visitors and the dry months', 'https://www.niagarafallsusa.com/the-source/when-and-why-the-falls-stopped-flowing'),
    ('Coins on the riverbed in the New York Times of July 1969', 'https://ca.news.yahoo.com/heres-niagara-falls-looked-turned-171241137.html'),
]
LINES = [
    ('How do you *turn off*|Niagara Falls?', None, .28),
    ('In 1969, the *Army* did it.|Not all of it.|Just the *American side.*', 'In nineteen sixty-nine, the Army did it. Not all of it. Just the American side.', .28),
    ('Why? The cliff keeps *falling.*|In 1954: *185,000 tons.*', 'Why? The cliff keeps falling. In nineteen fifty-four, a hundred eighty-five thousand tons.', .28),
    ('The rocks pile up below,|almost *halfway* up the falls.', None, .26),
    ('A local paper warns:|the falls are *dying.*', None, .30),
    ('So trucks back into the river,|right above the falls,|and dump *rock.*', None, .26),
    ('*27,800 tons* of it,|in *three days.*', 'Twenty-seven thousand eight hundred tons of it, in three days.', .28),
    ('The wall sends the river around,|over the *other* falls.', None, .26),
    ('June 12. Three last truckloads,|and it goes *quiet.*', 'June twelfth. Three last truckloads, and it goes quiet.', .50),
    ('*100,000 people* come|to see a waterfall|without *water.*', 'A hundred thousand people come to see a waterfall without water.', .28),
    ('They climb onto the riverbed,|and pick up *coins.*', None, .26),
    ('Men in hanging *cages*|knock loose rock|off the cliff.', None, .26),
    ('But the soft rock is *drying out.*|It starts to *crumble.*', None, .28),
    ('So they put *sprinklers*|on Niagara Falls.', None, .36),
    ('They pin the weak parts|with long steel *bolts.*', None, .28),
    ('And that giant *pile of rocks?*|The reason for all this?', None, .30),
    ('They *leave* it.|It may be holding up|the *cliff.*', None, .30),
    ('November 25. A boy of eleven|blows a *horn,*|and a digger opens the dam.', 'November twenty-fifth. A boy of eleven blows a horn, and a digger opens the dam.', .28),
    ('By the next day,|it *roars* again.', None, .34),
    ('It had been off|for *166 days.*', 'It had been off for a hundred sixty-six days.', .10),
]
ENDING = 1.1
PACE = 1.0
TYPE = dict(family='Permanent Marker', edge='#1b2430')
CAPTION = dict(family='Patrick Hand', size=88, colour='#1f2733', strong='#d2321e', plate=('#fbf8ee', .97), outline=0, shadow=False, y=1424)
INK, RED, WHITE, PAPER = '#1b2430', '#d8321e', (1, 1, 1), '#fbf8ee'
YELLOW, TEAL, GREEN, CREAM = '#ffc928', '#2c9aa6', '#3f8a3a', '#fff3d6'
CREST = 176.
SHIRTS = ['#e8432e', '#f6b91f', '#2f8fc4', '#f4efe2', '#3fa06a', '#ee7aa0', '#f28a2c', '#7a5ab0']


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


# --- time and film ---------------------------------------------------------------------------------------
def at(f, i, u, span=.4):
    """0..1, eased, from the moment when the share u of line i has been spoken."""
    a, b = f.q[i]
    return ss((f.t - a - u * (b - a)) / span)


def wind(f, i):
    a, b = f.q[i]
    return cl((f.t - a) / (b - a + .2))


def title(f, i, text, y=340, size=200, colour=WHITE, delay=.12, until=None, sub=None):
    f.big(i, text, y=y, size=size, colour=colour, delay=delay, until=until, sub=sub)


@functools.lru_cache(None)
def emulsion():
    """Grain, a darker rim and the curve of the film."""
    r = np.random.default_rng(3)
    g = cv2.GaussianBlur(r.normal(size=(H + 200, W + 200)).astype(np.float32), (0, 0), 1.3)
    g = g / g.std() * .030
    y, x = np.mgrid[-1:1:H * 1j, -1:1:W * 1j].astype(np.float32)
    rim = 1 - .34 * np.clip((x * x * .8 + y * y * .75) - .42, 0, 1)
    v = np.linspace(0, 1, 256)
    s = lambda a, lo, hi: np.clip(lo + (hi - lo) * (v + a * (v * v * (3 - 2 * v) - v)), 0, 1)
    lut = np.stack([s(.75, .030, .93), s(.80, .012, .975), s(.85, .018, 1.0)], 1)                     # blue, green, red
    return g, rim, (lut * 255).astype(np.uint8)[None]


def develop(f, slide=True, warm=1.):
    """Kodachrome: rich colours, deep shadows, grain that jumps, dust on the glass. Then the slide drops in."""
    f._bake()
    g, rim, lut = emulsion()
    img = f.img.astype(np.float32)
    grey = img @ np.float32([.114, .587, .299])
    img = grey[..., None] + (img - grey[..., None]) * 1.22
    n = int(f.t * 24)
    ox, oy = (n * 67) % 200, (n * 113) % 200
    img = img * rim[..., None] * (1 + g[oy:oy + H, ox:ox + W, None]) * (1 + .012 * math.sin(f.t * 43))
    img = cv2.LUT(np.clip(img, 0, 255).astype(np.uint8), lut)
    r = np.random.default_rng(f.i * 7 + 1)
    for a, b, c in r.random((9, 3)):                                                               # dust stays with its slide
        cv2.ellipse(img, (int(a * W), int(b * H)), (int(3 + 9 * c), int(1 + 2 * c)), int(c * 180), 0, 360, (26, 30, 34), -1, cv2.LINE_AA)
    k = cl((f.t - f.q[f.i][0] + .06) / .17) if slide and f.i else 1.
    if k < 1:
        d = int((1 - eo(k)) * H)
        out = np.full_like(img, 12)
        out[:H - d] = img[d:] if d else img
        y0 = H - d
        out[y0:min(H, y0 + 90)] = (226, 238, 244)
        img = out
    f.img = img


# --- rock and water ------------------------------------------------------------------------------------------
def noise(n, w, cy, cx, seed, octaves=4):
    r, out, a = np.random.default_rng(seed), np.zeros((n, w), np.float32), 1.
    for k in range(octaves):
        out += a * cv2.resize(r.normal(size=(max(2, cy * 2 ** k), max(2, cx * 2 ** k))).astype(np.float32), (w, n), interpolation=cv2.INTER_CUBIC)
        a *= .55
    return out / out.std()


def piece_of(a, box, ppf):
    art = object.__new__(Art)
    art.box, art.ppf, art.levels = box, ppf, Art._pyramid(np.ascontiguousarray(a))
    return art


def relief(h, tone, ppf, sun=(-.5, .62, .60), deep=1.):
    """Light on a height field. tone is BGR 0..1 per pixel."""
    gx, gy = cv2.Sobel(h, cv2.CV_32F, 1, 0, ksize=3) * ppf / 8 * deep, -cv2.Sobel(h, cv2.CV_32F, 0, 1, ksize=3) * ppf / 8 * deep
    n = np.sqrt(1 + gx * gx + gy * gy)
    s = np.array(sun) / np.linalg.norm(sun)
    light = np.clip((-gx * s[0] - gy * s[1] + s[2]) / n, 0, 1)
    low = cv2.GaussianBlur(h, (0, 0), 14) - h
    sky = np.exp(-np.clip(low, 0, 9) * .22)
    img = tone * (light[..., None] * np.float32([.96, 1.12, 1.25]) + (sky * .40)[..., None] * np.float32([1.25, 1.0, .82]))
    return np.clip(img * 255, 0, 255)


def lip(x):
    """The crest of the American Falls: nearly straight, with notches."""
    return CREST + 3.4 * np.sin(x * .021) + 2.2 * np.sin(x * .067 + 1) + 1.3 * np.sin(x * .19 + 2)


@functools.lru_cache(None)
def cliff(p=4, x0=-430, x1=430, y0=-6, y1=200, near=1.):
    """The dry face: a hard grey cap of dolomite, soft thin-bedded shale below it."""
    w, n = (x1 - x0) * p, (y1 - y0) * p
    x = np.linspace(x0, x1, w, dtype=np.float32)[None]
    y = np.linspace(y1, y0, n, dtype=np.float32)[:, None]
    top = lip(x)
    k = (x1 - x0) / 860
    cells = lambda c: max(2, int(round(c * k)))
    wob = noise(n, w, 4, cells(18), 1, 3)
    cap = y > 98 + 5 * wob
    bed = np.sin((y + 2.5 * wob) * .55) + .6 * np.sin((y + 3 * wob) * 1.7 + 1)
    joint = np.abs(((x + 7 * noise(n, w, 3, cells(40), 5, 3)) / 17) % 1 - .5) * 2
    h = 4.2 * noise(n, w, 5, cells(20), 2, 5 if near == 1 else 7) + np.where(cap, 5.5 + 2.6 * np.clip(joint * 7, 0, 1) + .8 * np.sign(np.sin(y * .33 + wob)), .9 * bed + 1.2 * noise(n, w, 60, cells(40), 3, 3 if near == 1 else 5))
    h = h + 1.1 * noise(n, w, 90, cells(380), 4, 2) * .5
    h = cv2.GaussianBlur(h.astype(np.float32), (0, 0), 1.0)
    grey, shale, rust = [np.array(col(c)[2::-1], np.float32) for c in ('#b3a58e', '#7d7268', '#9a6a48')]
    m = np.clip(noise(n, w, 6, cells(14), 6, 4) * .5 + .3, 0, 1)[..., None]
    tone = np.where(cap[..., None], grey * (1 - .25 * m) + rust * .25 * m, shale * (1 - .4 * m) + rust * .4 * m)
    moss = np.clip(noise(n, w, 10, cells(50), 8, 4) - 1.0, 0, 1)[..., None] * (y > 40)[..., None]
    tone = tone * (1 - .55 * moss) + np.array(col('#5f7a3a')[2::-1], np.float32) * .55 * moss
    tone = tone * (1 + .07 * np.sign(bed))[..., None]
    img = relief(h, tone.astype(np.float32), p, deep=.55 * near)
    a = np.clip((top - y) * p, 0, 1)
    a = np.repeat(a, 1, 1) * np.ones((n, w), np.float32)
    return piece_of(np.dstack([img * a[..., None], a * 255]).astype(np.uint8), (x0, y0, x1, y1), p)


def heap(x):
    """How high the fallen rock lies at x."""
    return 58 + 20 * np.sin(x * .013 + .6) + 9 * np.sin(x * .041 + 2) + 5 * np.sin(x * .11)


def stone(p, x, y, r, rnd, tone='#a89a86', turn=0., k=1.):
    """One block of dolomite, lit from the upper left."""
    m = 7 + int(rnd[0] * 3)
    pts = [(x + r * (1 + .30 * math.sin(a * 3 + rnd[1] * 9)) * math.cos(a + turn), y + r * .78 * (1 + .26 * math.sin(a * 2 + rnd[2] * 9)) * math.sin(a + turn)) for a in np.linspace(0, 2 * math.pi, m, endpoint=False)]
    c = mix_hex(tone, ['#c4b294', '#8f8478', '#a5784e'][int(rnd[1] * 2.99)], .5 * rnd[2])
    p.poly([(a, b - r * .08) for a, b in pts], mix_hex(c, '#171a22', .72), k)
    p.poly(pts, mix_hex(c, '#171a22', .34), k)
    q = [(x + (a - x) * .80 - r * .13, y + (b - y) * .74 + r * .16) for a, b in pts]
    p.poly(q, c, k)
    q = [(x + (a - x) * .46 - r * .25, y + (b - y) * .40 + r * .31) for a, b in pts]
    p.poly(q, mix_hex(c, '#fff2d8', .40), k)


@functools.lru_cache(None)
def talus():
    """280,000 cubic yards of it."""
    def paint(p):
        r = np.random.default_rng(7)
        xs = np.arange(-440, 441, 8)
        p.poly([(x, heap(x) - 8) for x in xs] + [(440, -30), (-440, -30)], '#3c3a3c')
        rows = []
        for x in np.arange(-440, 440, 6.5):
            for _ in range(9):
                u = r.random() ** .8
                xx = x + r.uniform(-5, 5)
                rows.append((heap(xx) * u - 4 * (1 - u), xx, mix(13, 4.5, u) * r.uniform(.5, 1.55), r.random(3), r.uniform(0, 6)))
        for y, x, s, q, turn in sorted(rows, key=lambda v: -v[0]):
            stone(p, x, y, s, q, turn=turn)
    return Art(-440, -14, 440, 110, 4, paint, grain=.12)


@functools.lru_cache(None)
def streaks():
    """Falling water, one tile of 512 x 1024: long soft threads."""
    r, out = np.random.default_rng(6), np.zeros((1024, 512), np.float32)
    for cy, cx, a in ((4, 64, 1.), (8, 128, .8), (16, 256, .5), (6, 32, .7)):
        n = np.pad(r.normal(size=(cy, cx)).astype(np.float32), ((2, 2), (2, 2)), mode='wrap')
        fy, fx = 1024 // cy, 512 // cx
        out += cv2.resize(n, None, fx=fx, fy=fy, interpolation=cv2.INTER_CUBIC)[2 * fy:2 * fy + 1024, 2 * fx:2 * fx + 512] * a
    out -= out.min()
    return out / out.max()


@functools.lru_cache(None)
def strength():
    """Where the river is strong: this water goes last."""
    n = noise(2, 1024, 1, 40, 12, 5)[0]
    n = (n - n.min()) / (n.max() - n.min())
    return n.astype(np.float32)


def falls(f, flow, t=None, x0=-430., x1=430., thick=1., low=.72):
    """The curtain in front of the cliff. flow: 0..1, a number or an array over the picture's columns (half size)."""
    f._bake()
    t = f.t if t is None else t
    h, w = H // 2, W // 2
    wx = f.cx + (np.arange(w, dtype=np.float32) * 2 + 1 - W / 2) / f.z
    wy = f.cy - (np.arange(h, dtype=np.float32) * 2 + 1 - f.mid) / f.z
    crest, foot = lip(wx), heap(wx) * low
    d = (crest[None] - wy[:, None])                                                                    # feet below the crest
    q = lambda sx, sy, v: cv2.remap(streaks(), np.repeat((wx[None] * sx % 511).astype(np.float32), h, 0), ((-d * sy - (t * v) * sy * 1.) % 1023).astype(np.float32), cv2.INTER_LINEAR)
    fall = np.sqrt(np.maximum(d, 0) + 4) * 7                                                           # it gets faster on the way
    a = cv2.remap(streaks(), np.repeat((wx[None] * 3.1 % 511).astype(np.float32), h, 0), ((fall * 5.2 - t * 330) % 1023).astype(np.float32), cv2.INTER_LINEAR)
    b = cv2.remap(streaks(), np.repeat(((wx[None] * 7.3 + 90) % 511).astype(np.float32), h, 0), ((fall * 7.5 - t * 520) % 1023).astype(np.float32), cv2.INTER_LINEAR)
    s = np.interp((wx + 500) % 1000, np.linspace(0, 1000, 1024), strength())
    k = np.broadcast_to(np.asarray(flow, np.float32), (w,))
    dens = np.clip((s - (1 - k) * 1.18) * (3.2 + 4 * (1 - k)) + .9 * k ** 2, 0, 1.25)                    # the curtain tears into strands
    tex = .55 * a + .45 * b
    alpha = np.clip(dens[None] * (.62 + .9 * (tex - .36) * 1.6) + np.clip(dens[None] - .9, 0, 1), 0, 1)
    alpha *= np.clip(d * .9, 0, 1) * np.clip((wy[:, None] - foot[None]) * .12 + 1.2, 0, 1)
    edge = np.clip((wx - x0) * .2, 0, 1) * np.clip((x1 - wx) * .2, 0, 1)
    alpha = alpha * edge[None]
    lipk = np.exp(-np.maximum(d, 0) / 7)[..., None]
    white, shade, glass = [np.array(col(c)[2::-1], np.float32) for c in ('#fbfdfb', '#8fb4c4', '#4f9a94')]
    v = np.clip((tex - .25) * 1.9, 0, 1)[..., None]
    c = (shade * (1 - v) + white * v) * (1 - .75 * lipk) + glass * .75 * lipk
    alpha = cv2.resize(alpha.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None] * thick
    c = cv2.resize(c.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    f.img = np.clip(f.img * (1 - alpha) + c * 255 * alpha, 0, 255).astype(np.uint8)


def mist(f, k=1., y=46, n=26, seed=3, x=0, spread=420, size=46, tone='#f4f8f8'):
    if k > .02:
        f.puffs(x, y - 20, n, 90, spread, size, tone, .30 * k, .22, seed=seed)
        f.puffs(x, y - 34, n, 60, spread, size * 1.3, tone, .34 * k, .30, seed=seed + 1)


def heaven(f, hi='#2f78c8', lo='#bfe0f0', y0=150, y1=420, cloud=.9, seed=5):
    f.sky([(y0, lo), (mix(y0, y1, .5), mix_hex(lo, hi, .62)), (y1, hi)])
    if cloud:
        f._bake()
        n = cloud_plate(seed, 3)
        n = np.hstack([n, n[:, ::-1]])
        s = int(f.t * 9) % W
        a = (np.clip((n[:, s:s + W] - .50) * 3.2, 0, 1) * cloud * .92)[..., None]
        f.img = np.clip(f.img * (1 - a) + np.float32([250, 250, 250]) * a, 0, 255).astype(np.uint8)


def trees(p, x0, x1, y, h=34, seed=2, tone='#3c6e34', step=9):
    """The far shore behind the crest."""
    r = np.random.default_rng(seed)
    for k, x in enumerate(np.arange(x0, x1, step)):
        g = h * r.uniform(.55, 1.1)
        c = mix_hex(tone, ['#6a9a3e', '#274f2a', '#4f7f38'][k % 3], .5)
        p.disc(x + r.uniform(-3, 3), y + g * .5, g * .5, mix_hex(c, '#10241a', .4), squash=1.1)
        p.disc(x - g * .10, y + g * .58, g * .38, c, squash=1.1)
        p.disc(x - g * .18, y + g * .68, g * .20, mix_hex(c, '#e6f09a', .3), squash=1.1)


def shore(f, far=True, river=0., deep=1.):
    """Behind and above the crest: trees of the park, the water or the bare bed of the river."""
    f.art(wood(), 0, CREST + 7)
    with f.world() as p:
        xs = np.arange(-440, 445, 6)
        bed = mix_hex('#a3937c', '#3f8f94', river)
        p.poly([(x, lip(x) + 11 + .8 * math.sin(x * .05)) for x in xs] + [(x, lip(x) - 2) for x in xs[::-1]], bed)
        r = np.random.default_rng(4)
        for a, b, c in r.random((120, 3)):
            x = -430 + 860 * a
            if river > .5:
                y = lip(x) + 1 + 9 * b
                q = (x + f.t * 30 * (.5 + c)) % 860 - 430
                p.line([(q - 4 - 9 * c, y), (q + 4 + 9 * c, y)], '#eef6f2', .8, .8 * river)
            else:
                p.disc(x, lip(x) + 1 + 8 * b, .6 + 1.6 * c, ['#8f8270', '#c0b096', '#6d655c'][int(c * 2.9)], 1 - river, squash=.5)


def below(f, k=1.):
    """The river at the foot of the rocks."""
    with f.world() as p:
        xs = np.arange(-440, 445, 8)
        p.poly([(x, 3 + 1.6 * math.sin(x * .07 + f.t * 2.2)) for x in xs] + [(440, -900), (-440, -900)], p.shade(0, 4, 0, -150, [(0, '#3f9a8c'), (.4, '#23707a'), (1, '#123f4e')]))
        r = np.random.default_rng(8)
        for a, b, c in r.random((220, 3)):
            y = -2 - 190 * b ** 1.4
            s = 1 + 3.2 * b
            x = ((a * 880 + f.t * 16 * (1 if c > .5 else -1) * (.4 + c)) % 880) - 440
            p.line([(x - 5 * s, y), (x + 5 * s, y + .4)], '#dff0ea', .5 * s, (.25 + .55 * c) * (.35 + .65 * k))


def front(f, flow, cam, sky=True, pile=True, water=True, river=None, fog=None):
    """The American Falls from the Canadian side."""
    f.view(*cam)
    if sky:
        heaven(f)
    m = float(np.mean(flow))
    shore(f, river=m if river is None else river)
    f.art(cliff())
    if m > 0:
        falls(f, flow)
    if pile:
        f.art(talus())
    below(f, m)
    mist(f, m if fog is None else fog)


def folk(p, x, y, h, n, t, face=1, arms=None, dress=None, back=False, camera=False, step=0., hat=None, lean=0.):
    """A tourist of 1969."""
    dress = n % 3 == 1 if dress is None else dress
    a = arms or [((-80, -60), (-98, -110)), ((20, 70), (10, 60)), ((-40, 20), (-70, -30)), ((50, 80), (-80, -70))][n % 4]
    if camera:
        a = ((-28, 62), (-40, 56))
    figure(p, x, y, h, top=SHIRTS[n % 8], legs=['#2b3a5c', '#e8dcc0', '#5a3a2c', '#3f6a5a'][n % 4], skin=['#e6b08c', '#a86a44', '#f0c4a0', '#7a4a30'][(n * 3) % 4],
           hair=['#4a2a18', '#d9a440', '#1f1612', '#8a3c1c'][(n * 5) % 4], face=face, arms=a, dress=dress, long_hair=dress, step=step, hat=hat or (['#fff6e0', None, None, '#e8432e', None][n % 5]), lean=lean)
    if camera:
        with p.at(x, y, lean * face, h, sx=h * face):
            p.box(.10, .84, .24, .93, '#1b1b20', r=.01)
            p.disc(.25, .885, .03, '#55606a')


@functools.lru_cache(None)
def wood(seed=2, tone='#3c6e34', w=900, h=46, step=4.2):
    """A row of full summer trees, leaf by leaf."""
    def paint(p):
        r = np.random.default_rng(seed)
        crowns = []
        for x in np.arange(-w / 2, w / 2, step):
            g = h * r.uniform(.42, .98) * (1 + .18 * math.sin(x * .03 + seed))
            crowns.append((r.random(), x + r.uniform(-4, 4), g, r.integers(4)))
        for _, x, g, k in sorted(crowns):
            c = [tone, '#4f7f38', '#2f5f30', '#6d8f3a'][k]
            p.disc(x, g * .55, g * .44, mix_hex(c, '#0e2018', .55), squash=1.1)
            for a, b, d in r.random((46, 3)):
                an, q = a * 6.283, g * .42 * math.sqrt(b)
                lx, ly = x + q * math.cos(an), g * .56 + 1.1 * q * math.sin(an)
                lit = cl(.5 - .55 * math.cos(an - .9) * 0 + .5 * (math.sin(an) * .8 - math.cos(an) * .5) * math.sqrt(b) + .25 * (d - .5))
                p.disc(lx, ly, g * (.05 + .07 * d), mix_hex(mix_hex(c, '#0e2018', .45), '#c9dd72', lit * .62))
    return Art(-w / 2, -2, w / 2, h * 1.35, 5, paint, grain=.10)


# --- from the air -----------------------------------------------------------------------------------------------
SHORE_US = [(-1500, -60), (-1490, 60), (-1380, 700), (-1180, 1350), (-980, 1900), (-860, 2250), (-700, 2900), (-620, 4300)]
ISLE_L = [(-480, 50), (-430, 500), (-380, 1000), (-260, 1600), (-100, 2050), (40, 2240)]
ISLE_R = [(350, 60), (400, 420), (470, 900), (480, 1400), (340, 1900), (160, 2190), (40, 2240)]
CREST_US = [(-1496, 40), (-1380, 8), (-1260, 34), (-1120, 4), (-980, 30), (-850, 2), (-720, 36), (-600, 20), (-480, 52)]
CREST_CA = [(350, 60), (385, 300), (440, 560), (560, 800), (740, 960), (950, 1020), (1160, 950), (1330, 780), (1440, 540), (1500, 280), (1530, 40)]
SHORE_CA = [(1530, -60), (1560, 300), (1640, 900), (1800, 1600), (2050, 2500), (2300, 4300)]
SKYBOX = (-2700, -500, 2700, 4300)
DAM = ((-905, 2110), (20, 2170))


def smooth(pts, n=10):
    return curve(pts, n, False)


@functools.lru_cache(None)
def model():
    """The plateau from straight above. Returns its picture and the masks: American water, Canadian water, plateau."""
    us, isl, isr, ca = smooth(SHORE_US), smooth(ISLE_L), smooth(ISLE_R), smooth(SHORE_CA)
    cu, cc = CREST_US, smooth(CREST_CA)
    def ground(p):
        r = np.random.default_rng(3)
        p.box(*SKYBOX, '#6f9a48')
        for _ in range(420):                                                                          # lawns, roofs, parking lots of 1969
            x, y = r.uniform(-2700, 2700), r.uniform(0, 4300)
            w, h = r.uniform(40, 170), r.uniform(40, 150)
            p.box(x, y, x + w, y + h, ['#7faa52', '#5d8a40', '#b9a98c', '#a5563e', '#d9d2c2', '#8f8f94'][r.integers(6)], .85)
        for x in (-2350, -2000, -1700, 1900, 2250, 2600):
            p.line([(x, -100), (x + 120, 4300)], '#b7b2aa', 26)
        for y in np.arange(200, 4300, 420):
            p.line([(-2700, y), (-1560 + y * .22, y)], '#b7b2aa', 20)
            p.line([(1720 + y * .15, y), (2700, y)], '#b7b2aa', 20)
        p.poly(us + [(2300, 4300)] + ca[::-1] + [(1530, -500), (-1500, -500)], '#a3957e')                  # the bed of the river
        for _ in range(900):
            x, y = r.uniform(-1500, 300), r.uniform(0, 2400)
            p.disc(x, y, r.uniform(6, 40), ['#8c7f6a', '#b9aa90', '#776c5c', '#99896e'][r.integers(4)], .55, squash=.5)
        for k in range(30):
            y = 60 + 75 * k
            p.line([(x, y + 22 * math.sin(x * .01 + k) + 8 * r.normal()) for x in range(-1500, 200, 40)], '#6f6454', 5, .5)
        p.poly(isl + isr[::-1], '#5d8a40')
        for _ in range(1500):                                                                          # woods on Goat Island and the shores
            x, y = r.uniform(-460, 480), r.uniform(70, 2230)
            if np.interp(y, [q[1] for q in isl], [q[0] for q in isl]) + 24 < x < np.interp(y, [q[1] for q in isr], [q[0] for q in isr]) - 24:
                g = r.uniform(14, 34)
                p.disc(x + g * .4, y - g * .4, g, '#1d3a20', .8)
                p.disc(x, y, g, ['#3f7336', '#568a3a', '#2f5f30'][r.integers(3)])
                p.disc(x - g * .3, y + g * .3, g * .5, '#8fb04e', .7)
        for _ in range(900):
            side = r.random() < .5
            y = r.uniform(-20, 4200)
            x = np.interp(y, [q[1] for q in us], [q[0] for q in us]) - r.uniform(30, 190) if side else np.interp(y, [q[1] for q in ca], [q[0] for q in ca]) + r.uniform(30, 190)
            g = r.uniform(14, 32)
            p.disc(x + g * .4, y - g * .4, g, '#1d3a20', .7)
            p.disc(x, y, g, ['#3f7336', '#568a3a', '#2f5f30'][r.integers(3)])
        p.line(isl, '#d9cbb0', 9)
        p.line(isr, '#d9cbb0', 9)
    shape = lambda pts: Art(*SKYBOX, .42, lambda p: p.poly(pts, '#ffffff')).levels[0][..., 3].astype(np.float32) / 255
    img = Art(*SKYBOX, .42, ground, grain=.10).levels[0][..., :3].copy()
    wa = shape(us[:0] + [q for q in us if 0 <= q[1] <= 2160] + [(-900, 2160), (20, 2200)] + isl[::-1] + cu[::-1])
    up = shape([(-900, 2160)] + [q for q in us if q[1] > 2160] + [(2300, 4300)] + ca[::-1] + cc[::-1] + isr + [(20, 2200)])
    plateau = shape([(-2700, 4300), (-2700, 0), (-1500, 30)] + cu + [(-470, 60), (340, 70)] + cc + [(2700, 0), (2700, 4300)])
    blur = lambda a, s: cv2.GaussianBlur(a, (0, 0), s)
    return img, blur(wa, 2), blur(up, 2), blur(plateau, .8)


@functools.lru_cache(4)
def strip_of(which):
    """The bare wall of a crest line laid flat, 1 pixel a foot: cliff, and on the American side the heap."""
    pts = CREST_US if which == 'us' else smooth(CREST_CA, 4) if which == 'ca' else [(-480, 52), (-400, 24), (-330, 20), (-230, 44), (-120, 46), (0, 22), (90, 16), (170, 40), (240, 40), (350, 60)]
    lengths = np.concatenate([[0], np.cumsum([math.dist(a, b) for a, b in zip(pts, pts[1:])])])
    n = int(lengths[-1])
    c = cliff().levels[2] if len(cliff().levels) > 2 else cliff().levels[0]
    k = c.shape[0] / 206
    base = cv2.resize(c[int(24 * k):int(200 * k), :, :3], (n, 176), interpolation=cv2.INTER_AREA)
    if which == 'us':
        h = talus().levels[2] if len(talus().levels) > 2 else talus().levels[0]
        kk = h.shape[0] / 124
        h = cv2.resize(h[int(0 * kk):int(110 * kk)], (n, 110), interpolation=cv2.INTER_AREA)
        a = h[..., 3:].astype(np.float32) / 255
        base = base.copy()
        base[66:] = (base[66:] * (1 - a) + h[..., :3]).astype(np.uint8)
    return pts, lengths, base


def wall_of_water(f, cam, which, flow):
    """Curtain and cliff along a crest line, in space."""
    pts, lengths, base = strip_of(which)
    n, t = base.shape[1], f.t
    y, x = np.mgrid[0:176, 0:n].astype(np.float32)
    fall = np.sqrt(y + 4) * 7
    a = cv2.remap(streaks(), (x * 1.7) % 511, (fall * 5.2 - t * 330) % 1023, cv2.INTER_LINEAR)
    s = np.interp((x[0] * 1.3) % 1000, np.linspace(0, 1000, 1024), strength())
    dens = np.clip((s - (1 - flow) * 1.18) * (3.2 + 4 * (1 - flow)) + .9 * flow ** 2, 0, 1.25)
    al = np.clip(dens[None] * (.6 + 1.3 * (a - .36)) + np.clip(dens[None] - .9, 0, 1), 0, 1) * (flow > 0)
    if which == 'us':
        al = al * np.clip((132 - y) / 26, 0, 1)
    v = np.clip((a - .25) * 1.9, 0, 1)[..., None]
    white, shade, glass = [np.array(col(c)[2::-1], np.float32) * 255 for c in ('#fbfdfb', '#9fbfcc', '#4f9a94')]
    g = np.exp(-y / 9)[..., None] * .8
    water = (shade * (1 - v) + white * v) * (1 - g) + glass * g
    img = (base * (1 - al[..., None]) + water * al[..., None]).astype(np.uint8)
    f._bake()
    for p, q, u0, u1 in sorted(zip(pts, pts[1:], lengths, lengths[1:]), key=lambda s_: -np.linalg.norm(cam.q((*s_[0], -88)))):
        quad = [(*p, 0), (*q, 0), (*q, -176), (*p, -176)]
        z = [cam.q(v_)[2] for v_ in quad]
        if min(z) < 5:
            continue
        P = np.float32([cam(v_) for v_ in quad])
        x0, y0 = np.floor(P.min(0)).astype(int) - 1
        x1, y1 = np.ceil(P.max(0)).astype(int) + 2
        x0, y0, x1, y1 = max(0, x0), max(0, y0), min(W, x1), min(H, y1)
        if x1 <= x0 or y1 <= y0:
            continue
        src = img[:, int(u0):max(int(u0) + 2, int(u1))]
        S = np.float32([(0, 0), (src.shape[1], 0), (src.shape[1], 176), (0, 176)])
        M = cv2.getPerspectiveTransform(S, P - np.float32([x0, y0]))
        out = cv2.warpPerspective(src, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        m = np.zeros((y1 - y0, x1 - x0), np.uint8)
        cv2.fillConvexPoly(m, np.round(P - [x0, y0]).astype(np.int32), 255, cv2.LINE_AA)
        m = m[..., None].astype(np.float32) / 255
        f.img[y0:y1, x0:x1] = (f.img[y0:y1, x0:x1] * (1 - m) + out * m).astype(np.uint8)


def aerial(f, cam, us=1., ca=1., hazy='#cfe4ee'):
    """The whole place from a helicopter. us, ca: how much water each side gets."""
    img, wa, up, plateau = model()
    sky = [(-1, '#1f5f74'), (-.02, '#dfeef2'), (0, '#e6f2f4'), (.10, '#a9d3ec'), (.4, '#5aa2dc'), (1, '#2f78c8')]
    dome(f, cam, sky)
    f._bake()
    d = cam.rays(2)
    down = np.minimum(d[..., 2], -1e-4)
    hit = np.clip(-d[..., 2] * cam.f * .35, 0, 1)
    t = f.t
    out = f.img[::2, ::2].astype(np.float32) / 255
    def plane(z):
        k = (z - cam.e[2]) / down
        return k, cam.e[0] + k * d[..., 0], cam.e[1] + k * d[..., 1]
    k, x, y = plane(-CREST)                                                                             # the green river in the gorge
    w = cv2.remap(waves_tex(), ((x * .9 + t * 9) % 511).astype(np.float32), ((y * .9 - t * 16) % 511).astype(np.float32), cv2.INTER_LINEAR)
    near = np.exp(-np.hypot((x - 950) / 620, (y - 420) / 430) ** 2) * ca + np.exp(-np.hypot((x + 980) / 620, (y + 40) / 110) ** 2) * us
    foam = np.clip(near * 1.5 + w * .5 - .25, 0, 1)[..., None]
    c = np.array(col('#1d7a78')[2::-1]) * (1 + .26 * w[..., None])
    c = c * (1 - foam) + np.array([.97, .98, .97]) * foam
    bank = np.clip((np.abs(x) - 1760) / 30, 0, 1)[..., None]
    c = c * (1 - bank) + np.array(col('#5f6f4a')[2::-1]) * bank
    fog = (1 - np.exp(-np.maximum(k, 0) / 9000))[..., None]
    hz = np.array(col(hazy)[2::-1])
    c = c * (1 - fog) + hz * fog
    h_ = hit[..., None]
    out = out * (1 - h_) + c * h_
    k, x, y = plane(0.)                                                                                 # the plateau
    bx0, by0, bx1, by1 = SKYBOX
    hh, ww = img.shape[:2]
    u, v = ((x - bx0) / (bx1 - bx0) * ww).astype(np.float32), ((by1 - y) / (by1 - by0) * hh).astype(np.float32)
    get = lambda a: cv2.remap(a, u, v, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    c = get(img).astype(np.float32) / 255
    A, B, P = get(wa), get(up), get(plateau)
    s = cv2.remap(streaks(), ((x * .55) % 511).astype(np.float32), ((y * .22 + t * 42) % 1023).astype(np.float32), cv2.INTER_LINEAR)
    s2 = cv2.remap(waves_tex(), ((x * .8) % 511).astype(np.float32), ((y * .5 + t * 110) % 511).astype(np.float32), cv2.INTER_LINEAR)
    for m, flow, rough in ((B, 1., np.clip(1.15 - y / 2300, .05, 1)), (A, us, np.clip(1.1 - y / 2600, .2, 1))):
        ww_ = np.clip((s - .44) * 3.0 + s2 * .55, 0, 1) * rough
        deep = np.array(col('#2f8f96')[2::-1])
        wet = deep * (1 + .12 * s2[..., None]) * (1 - ww_[..., None]) + np.array([.96, .98, .97]) * ww_[..., None]
        a = m * (np.clip(flow * 1.7 - (1 - s) * (1 - flow) * 1.6, 0, 1) if flow < 1 else 1.)
        c = c * (1 - a[..., None]) + wet * a[..., None]
    fog = (1 - np.exp(-np.maximum(k, 0) / 9000))[..., None]
    c = c * (1 - fog) + hz * fog
    a = (P * hit)[..., None]
    out = out * (1 - a) + c * a
    f.img = (cv2.resize(np.clip(out, 0, 1).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR) * 255).astype(np.uint8)
    wall_of_water(f, cam, 'us', us)
    wall_of_water(f, cam, 'ca', ca)
    bag = Bag(f, cam)                                                                                    # the cliff of Goat Island
    wall_of_water(f, cam, 'isle', 0.)
    for s_, e in ((-1, -1496), (1, 1530)):
        bag.face([(s_ * 2700, 0, 0), (e, 40, 0), (e, 40, -CREST), (s_ * 2700, 0, -CREST)], '#8f8468', to='#56584a', bias=2)
    bag.draw()


def steam(f, cam, pts, size, a, t, n=10, seed=1, rise=120, tone='#f6fafa'):
    """Clouds of spray at places in space."""
    f._bake()
    r, layer = np.random.default_rng(seed), np.zeros((H // 4, W // 4, 4), np.float32)
    for p in pts:
        for b, c, d in r.random((n, 3)):
            u = (b + t * (.18 + .12 * c)) % 1
            q = np.array(p, float) + ((c - .5) * size * 2.2, (d - .5) * size, rise * u)
            if cam.q(q)[2] < 20:
                continue
            s = size * (.5 + .9 * d) * (.7 + u) * cam.scale(q)
            sx, sy = cam(q)
            if -s < sx < W + s and -s < sy < H + s:
                f._blob(layer, sx, sy, s, col(tone), a * (1 - u) * min(1, u * 6))
    from kit.cut import over
    f.img = over(f.img, cv2.resize((layer * 255).clip(0, 255).astype(np.uint8), (W, H)))


def berm(f, cam, k, t, trucks=True, gap=0.):
    """The dam of rock and earth, built from the left bank. k: how far. gap: how wide it has been opened at the island."""
    b = Bag(f, cam)
    a, e = np.array([*DAM[0], 0.]), np.array([*DAM[1], 0.])
    d = (e - a) / np.linalg.norm(e - a)
    s = np.array([-d[1], d[0], 0])
    L = np.linalg.norm(e - a)
    r = np.random.default_rng(5)
    far = L * k - gap
    n = 34
    for j in range(n):
        u0, u1 = L * j / n, min(L * (j + 1) / n, far)
        if u1 <= u0:
            break
        p, q = a + d * u0, a + d * (u1 + 2)
        w0, w1 = 46 + 7 * math.sin(j * 1.7), 46 + 7 * math.sin(j * 1.7 + 1.7)
        b.face([p - s * 24 + (0, 0, 26), q - s * 24 + (0, 0, 26), q + s * 24 + (0, 0, 26), p + s * 24 + (0, 0, 26)], '#b89a6c', bias=-6)
        b.face([p - s * 24 + (0, 0, 26), q - s * 24 + (0, 0, 26), q - s * w1, p - s * w0], '#8c6f4a', bias=-4)
        b.face([p + s * 24 + (0, 0, 26), q + s * 24 + (0, 0, 26), q + s * w1, p + s * w0], '#6f583c', bias=-2)
        for c, g, h in r.random((7, 3)):
            z = 26 * g
            o = p + (q - p) * c - s * (24 + (w0 - 24) * (1 - g)) + (0, 0, z)
            b.call(o, lambda pen, h=h, c=c: stone(pen, 0, 0, 5 + 8 * h, (c, h, .5), '#a5927a'), bias=-9)
    if k < 1 or gap:
        o = a + d * far
        for c, g, h in r.random((26, 3)):
            b.call(o + d * 34 * (1 - g) * c + s * (h - .5) * 70 + (0, 0, 24 * g), lambda pen, h=h, c=c: stone(pen, 0, 0, 6 + 9 * h, (c, h, .5), '#a5927a'), bias=-8)
    if trucks:
        for m in range(5):
            u = (L * .98 * ((m / 5 + t * .05) % 1))
            if u < far - 40:
                lorry3(b, a + d * u + (0, 0, 26), d, ['#f2b81f', '#d8432b', '#3f7fc0', '#f2efe4', '#4f9a5a'][m])
    b.draw()


def lorry3(b, o, d, tone, tip=0., s=1.15):
    """A dump truck in space: o is the ground under it, d its direction."""
    n = np.array([-d[1], d[0], 0])
    def block(u0, u1, v, z0, z1, c, up=0.):
        P = lambda u, w, z: o + (d * u + n * w + np.array([0, 0, z])) * s
        dark = mix_hex(c, '#14161c', .35)
        q = [(u0, z0), (u1, z0), (u1, z1 + up), (u0, z1)]
        for w in (-v, v):
            b.face([P(u, w, z) for u, z in q], dark if w < 0 else mix_hex(c, '#14161c', .18), bias=-12)
        b.face([P(u0, -v, z1), P(u1, -v, z1 + up), P(u1, v, z1 + up), P(u0, v, z1)], c, bias=-14)
        b.face([P(u1, -v, z0), P(u1, v, z0), P(u1, v, z1 + up), P(u1, -v, z1 + up)], mix_hex(c, '#14161c', .25), bias=-13)
        b.face([P(u0, -v, z0), P(u0, v, z0), P(u0, v, z1), P(u0, -v, z1)], mix_hex(c, '#14161c', .28), bias=-13)
    block(-15, 6, 6, 5, 15, tone, tip)
    block(8, 16, 5.6, 4, 14, mix_hex(tone, '#ffffff', .15))
    block(-14, 5, 5, 15, 17, '#8c7a62')


# --- cut from the side ------------------------------------------------------------------------------------------
def crop(art, y0, y1, x0=None, x1=None):
    """A part of a finished drawing, as a piece of its own."""
    (ax0, ay0, ax1, ay1), p = art.box, art.ppf
    x0, x1 = ax0 if x0 is None else x0, ax1 if x1 is None else x1
    a = art.levels[0][int((ay1 - y1) * p):int((ay1 - y0) * p), int((x0 - ax0) * p):int((x1 - ax0) * p)].copy()
    a[..., 3] = 255
    return piece_of(a, (x0, y0, x0 + a.shape[1] / p, y0 + a.shape[0] / p), p)


@functools.lru_cache(None)
def parts(kind):
    c = cliff()
    return dict(cap=lambda: crop(c, 100, 168, -430, -130), shale=lambda: crop(c, 4, 109, -430, -130), chunk=lambda: crop(c, 100, 166, 20, 62), chip=lambda: crop(c, 106, 130, 90, 116))[kind]()


def slice_(f, water=1., gone=0., chunk=None, pile=1., brink=None):
    """The river bed, the overhanging cap, the hollow shale and the heap. x = 0 is the edge."""
    t = f.t
    heaven(f, y0=120, y1=420)
    with f.world() as p:
        p.poly([(-400, 176), (-400, 196), (-60, 190), (-38, 184), (-38, 176)], '#3f8f94' if water > .5 else '#a3937c')
    f.art(wood(5), -300, 190)
    with f.world() as p:
        p.poly([(40, 2), (40, 30), (140, 44), (420, 60), (420, 2)], '#4f7a3c')
        p.box(-400, -400, 420, 2, '#23707a')
    edge = -34 * gone
    brink = edge if brink is None else brink
    f.art(parts('shale'), x=130 - 26, y=0, keep=(None, -130), rough=5)
    f.art(parts('cap'), x=130, y=8, keep=(None, -130 + edge), rough=2.5)
    with f.world() as p:
        p.poly([(-26, 8), (-2 + edge, 102), (-2 + edge, 107), (-44, 104), (-44, 8)], '#16161c', .45)
        for y in (12, 30, 48, 66, 84):
            p.line([(-400, y + 2), (-30, y)], '#3d332e', .8, .5)
        for x in (-38, -86, -132):                                                                          # cracks in the cap
            p.line([(x, 176), (x + 5, 150), (x - 3, 126), (x + 3, 108)], '#1d1a1c', 1.6)
    if chunk is not None:
        x, y, a = chunk
        f.art(parts('chunk'), x=x, y=y, turn=a, pivot=(41, 133))
    if pile > 0:
        with f.world() as p:
            r = np.random.default_rng(5)
            rows = []
            for _ in range(230):
                u = r.random()
                x = mix(-20, 118, r.random())
                top = pile * 86 * (1 - cl((x + 18) / 132)) ** .8
                rows.append((top * u, x, r.uniform(4, 9.5), r.random(3), r.uniform(0, 6)))
            for y, x, s, q, turn in sorted(rows, key=lambda v: -v[0]):
                if y > -2:
                    stone(p, x, y, s, q, turn=turn)
    with f.world() as p:
        if water > 0:
            for n in range(54):                                                                            # the fall, seen from the side
                q = (n * .618 + t * .9) % 1
                x0 = brink
                s = 9 + 11 * ((n * .37) % 1)
                x, y = x0 + s * q * 2.1, 186 - 4 * ((n * .71) % 1) - 176 * q * q
                x2, y2 = x0 + s * max(0, q - .10) * 2.1, 186 - 4 * ((n * .71) % 1) - 176 * max(0, q - .10) ** 2
                p.line([(x2, y2), (x, y)], ['#fbfdfb', '#d3e8ee', '#9fc8d4'][n % 3], 2.0 + 2.2 * ((n * .53) % 1), .85 * water)
            p.poly([(-400, 190 + math.sin(t * 3)), (-60, 188), (brink, 186), (brink + 9, 181), (brink, 176), (-400, 176)], '#3f9a94', .9 * water)
            for n in range(14):
                x = ((n * 53 + t * 90) % 400) - 400 + brink
                p.line([(x, 184 + 4 * ((n * .3) % 1)), (min(brink, x + 22), 184 + 4 * ((n * .3) % 1))], '#eef8f6', 1.2)
        xs = np.arange(20, 430, 6)
        p.poly([(x, 3 + 1.5 * math.sin(x * .09 + t * 3)) for x in xs] + [(430, -400), (20, -400)], '#2c8f90', .9)
        for n in range(60):
            a, b = (n * .618) % 1, (n * .381) % 1
            p.line([(60 + 300 * a, -4 - 110 * b), (70 + 300 * a + 14 * b, -4 - 110 * b)], '#dff0ea', .9, .6)
        p.poly([(-400, 8), (-20, 8), (20, 2), (60, -30), (60, -400), (-400, -400)], '#5f564c')
        for n in range(12):
            p.line([(-400, -12 - 16 * n), (40 - 2 * n, -14 - 16 * n + 3 * math.sin(n))], '#463f39', 1.4, .7)
    if water > 0:
        f.puffs(40, 10, 24, 80, 90, 34, '#f6fafa', .34 * water, .35, seed=4)


# --- people in front ------------------------------------------------------------------------------------------------
@contextmanager
def near(f):
    """Foreground in picture points, y up from the lower edge."""
    c = f._open().c
    c.save()
    c.translate(0, H)
    c.scale(1, -1)
    yield Pen(c)
    c.restore()


def rail(p, y=300, t=0.):
    for k in range(7):
        x = -40 + 190 * k
        p.box(x, -40, x + 20, y, '#2f5f4a')
        p.box(x + 13, -40, x + 20, y, '#234a3a')
    for h in (y - 14, y - 130):
        p.box(-20, h, W + 20, h + 20, '#3f7a60')
        p.box(-20, h, W + 20, h + 6, '#234a3a')


def gallery(f, people, y=330, railing=True):
    """Visitors at the railing, seen from behind: (x, height, number, camera, face, extras)."""
    with near(f) as p:
        if railing:
            rail(p, y)
        for x, h, n, cam, face, more in people:
            folk(p, x, -40, h, n, f.t, face, camera=cam, **more)


def flash(f, x, y, t0, r=260):
    u = f.t - t0
    if 0 < u < .22:
        f.s.glow(x, y, r, (1, 1, .95), 1 - u / .22)


def path(f, pts, k, tone, w=26):
    """A curved arrow in picture points that grows with k."""
    if k <= 0 or f.clean:
        return
    q = curve(pts, 12, False)
    q = q[:max(3, int(len(q) * k))]
    c = f._open().c
    for extra, t_ in ((14, INK), (0, tone)):
        c.set_source_rgba(*col(t_)[:3], 1)
        c.set_line_width(w + extra)
        c.set_line_cap(C.LINE_CAP_ROUND)
        c.set_line_join(C.LINE_JOIN_ROUND)
        c.move_to(*q[0])
        for v in q[1:-2]:
            c.line_to(*v)
        c.stroke()
        a = math.atan2(q[-1][1] - q[-4][1], q[-1][0] - q[-4][0]) if len(q) > 4 else 0
        n = w * 2.3 + extra
        x, y = q[-1]
        c.new_path()
        c.line_to(x + n * .7 * math.cos(a), y + n * .7 * math.sin(a))
        for s in (2.3, -2.3):
            c.line_to(x + n * math.cos(a + s), y + n * math.sin(a + s))
        c.close_path()
        c.fill()


# === the story ==========================================================================================================
def s0(f, i=0):
    """Half of it is off already, and the edge moves on."""
    t, u = f.t, wind(f, 0)
    edge = mix(.44, 1.25, ss(cl((t - .25) / 2.0)))
    x = np.linspace(0, 1, W // 2)
    flow = np.clip((x - edge) * 7 + .5, 0, 1) * (1 - .0 * u)
    front(f, flow, (mix(-40, -30, u), mix(104, 108, u), mix(5.1, 5.5, u), 900), river=1 - edge * .6, fog=max(0, 1 - edge) * 1.3)
    gallery(f, [(190, 560, 3, False, 1, {}), (430, 360, 0, False, 1, dict(arms=((48 + 8 * math.sin(t * 7), 60), (-80, -70)))), (880, 540, 4, False, -1, {})], 250)
    develop(f)
    if i == 0:
        title(f, 0, 'TURNED OFF', 330, 190, delay=-.6)


def s1(f, i):
    """From a helicopter: left the American side, right the Horseshoe."""
    t, u = f.t, wind(f, i)
    off = at(f, i, .66, 1.0)
    cam = Cam((mix(-520, -180, u), mix(-2250, -2000, u), mix(1250, 1120, u)), (mix(-70, 0, u), 560, -60), 80)
    aerial(f, cam, 1 - off, 1)
    steam(f, cam, [(950, 560, -170), (760, 500, -170), (1150, 500, -170), (900, 200, -170)], 190, .5, t, 12, 1, 260)
    if off < 1:
        steam(f, cam, [(-1250, -60, -170), (-950, -60, -170), (-650, -50, -170)], 90, .4 * (1 - off), t, 9, 2, 120)
    develop(f)
    k, k2 = at(f, i, .70, .3), at(f, i, .36, .3)
    a, b = cam((-980, 0, -60)), cam((950, 900, -40))
    ax = max(200, a[0])
    path(f, [(ax + 10, a[1] + 400), (ax - 10, a[1] + 250), (ax - 20, a[1] + 110)], k, RED)
    if not f.clean:
        f.s.text('OFF', ax + 30, a[1] + 540, 190, col('#ff6a4a')[:3], k, outline=.13)
        f.s.text('STILL ON', min(b[0], 830), b[1] - 110, 96, WHITE, k2, outline=.15)
    title(f, i, '1969', 330, 250)


def s2(f, i):
    """1954: a piece of the edge as big as a building goes down."""
    t, u = f.t, wind(f, i)
    d = cl((f.since(i) - .40 * (f.q[i][1] - f.q[i][0])) / 1.5)
    f.view(mix(-6, 8, u), mix(104, 92, u), mix(5.0, 5.5, u), mid=900)
    hit = max(0, 1 - abs(d - .92) * 7)
    f.shake(9 * hit + (1.5 if 0 < d < .9 else 0))
    chunk = (mix(-17, 34, d ** .8), 141 - 122 * d * d, -74 * d * d) if d < 1 else (34, 19, -74)
    slice_(f, 1., gone=1., chunk=chunk, pile=.55, brink=mix(3, -34, cl(d * 5)))
    if d > .8:
        f.puffs(40, 10, 30, 120 * (d - .5), 120, 40, '#d9cdb8', .5 * (1 - u * .6), .6, seed=9)
    develop(f)
    title(f, i, '185,000 TONS', 330, 165, delay=.45 * (f.q[i][1] - f.q[i][0]))


def s3(f, i):
    """Year after year the heap gets higher."""
    t, u = f.t, wind(f, i)
    g = ss(cl(f.since(i) / 2.2))
    f.view(mix(90, 70, u), mix(96, 92, u), mix(5.0, 5.3, u), 900)
    heaven(f)
    shore(f, river=1)
    f.art(cliff())
    falls(f, 1., low=.72 * g)
    f.art(talus(), 0, mix(-76, 0, g))
    with f.world() as p:
        r = np.random.default_rng(3)
        for a, b, c in r.random((16, 3)):
            q = (a + t * .55) % 1
            stone(p, -20 + 180 * b, 176 - 150 * q * q, 5 + 8 * c, (a, b, c), turn=t * 4 * (b - .5), k=(1 - g * .6))
    below(f, 1)
    mist(f, .8, 30, x=70)
    develop(f)
    k = at(f, i, .46, .4)
    if k > 0 and not f.clean:
        x = f.px(150, 0)[0]
        y0, y1, ym = f.px(0, 4)[1], f.px(0, CREST)[1], f.px(0, 84)[1]
        with near(f) as p:
            for w, tone in ((26, INK), (13, YELLOW)):
                p.line([(x, H - y0), (x, H - mix(y0, ym, k))], tone, w)
                p.line([(x - 46, H - mix(y0, ym, k)), (x + 46, H - mix(y0, ym, k))], tone, w)
                p.line([(x - 46, H - y1), (x + 46, H - y1)], tone, w, k)
    title(f, i, 'HALFWAY UP', 330, 190, delay=1.3)


def s4(f, i):
    """A postcard from a sad future: no falls, just a slope of white water."""
    t, u = f.t, wind(f, i)
    f.view(0, 104, 5.4, 900)
    heaven(f, '#e0784a', '#f9dca8')
    shore(f, river=1)
    f.art(talus(), 0, -2, scale=1.75)
    falls(f, 1., thick=.74, low=0.)
    below(f, 1)
    mist(f, .7, 20)
    f._bake()
    card = cv2.resize(f.img[170:1560], (860, 1107), interpolation=cv2.INTER_AREA)
    table = cv2.resize(wood_top(), (W, H)).copy()
    k = eo(cl(f.since(i) / .5))
    turn = mix(-22, -4, k) + 1.2 * math.sin(t * 1.2)
    cw, ch = 960, 1320
    face = np.full((ch, cw, 3), (232, 246, 250), np.uint8)
    face[50:50 + 1107, 50:910] = card
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    M = np.float32([[c, s, W / 2 - c * cw / 2 - s * ch / 2], [-s, c, mix(1600, 860, k) + s * cw / 2 - c * ch / 2]])
    for off, tone in ((26, 0), (0, 1)):
        m = cv2.warpAffine(np.full((ch, cw), 255, np.uint8), M + np.float32([[0, 0, off], [0, 0, off]]), (W, H), flags=cv2.INTER_LINEAR)
        m = (cv2.GaussianBlur(m, (0, 0), 14) * .5 if not tone else m)[..., None].astype(np.float32) / 255
        layer = cv2.warpAffine(face, M, (W, H), flags=cv2.INTER_LINEAR) if tone else np.zeros_like(table)
        table = (table * (1 - m) + layer * m).astype(np.uint8)
    f.img = table
    develop(f)
    if not f.clean:
        cx = f._open().c
        cx.save()
        cx.translate(W / 2, mix(1600, 860, k))
        cx.rotate(math.radians(-turn) * -1 * -1)
        f.s.text('GREETINGS FROM', 0, -470, 92, WHITE, k, outline=.14)
        f.s.text('NIAGARA RAPIDS', 0, -345, 128, col(YELLOW)[:3], k, outline=.12, fit=820)
        cx.restore()


@functools.lru_cache(None)
def wood_top():
    """A kitchen table of the sixties."""
    r = np.random.default_rng(2)
    y, x = np.mgrid[0:960, 0:540].astype(np.float32)
    n = cv2.resize(r.normal(size=(6, 60)).astype(np.float32), (540, 960), interpolation=cv2.INTER_CUBIC)
    g = .5 + .5 * np.sin(x * .16 + n * 1.6 + .004 * y)
    a = np.array(col('#c8823c')[2::-1]) * (1 - g[..., None]) + np.array(col('#a9642a')[2::-1]) * g[..., None]
    a *= (1 + .03 * r.normal(size=(960, 540)))[..., None]
    a[:, ::135] *= .55
    return np.clip(a * 255, 0, 255).astype(np.uint8)


def s5(f, i):
    """On the dam: a truck backs up to the end and tips its load into the river."""
    t, u = f.t, wind(f, i)
    far = .46
    cam = Cam((mix(-210, -250, u), mix(1700, 1760, u), mix(150, 128, u)), (-470, 2160, 16), 56, roll=-2)
    aerial(f, cam, 1, 1)
    berm(f, cam, far, t, trucks=False)
    a, e = np.array([*DAM[0], 0.]), np.array([*DAM[1], 0.])
    d = (e - a) / np.linalg.norm(e - a)
    L = np.linalg.norm(e - a)
    back = ss(cl(f.since(i) / 1.4))
    tip = 15 * at(f, i, .56, .5)
    b = Bag(f, cam)
    o = a + d * (L * far - mix(250, 42, back)) + (0, 0, 26)
    lorry3(b, o, -d, '#f2b81f', tip * 1.0, 2.5)
    lorry3(b, o - d * 190 * (1.5 - back), -d, '#d8432b', 0, 2.5)
    end = a + d * L * far
    r = np.random.default_rng(6)
    for c, g, h in r.random((34, 3)):                                                                      # the load
        q = (c + t * 1.1) % 1
        if tip > 2:
            p_ = o + d * (36 + 70 * q) + (0, 0, 34 * (1 - q * q) - 24 * q * q) + np.array([0, 1, 0]) * (h - .5) * 24
            b.call(p_, lambda pen, h=h, g=g: stone(pen, 0, 0, 4 + 8 * h, (g, h, .4), '#a5927a', turn=t * 5), bias=-30)
    for n, w in enumerate((-1, 1)):
        b.man(*(end + np.array([-d[1], d[0], 0]) * w * 19 - d * 30 + (0, 0, 26)), h=15, bias=-25, top=['#e8432e', '#f6b91f'][n], legs='#2b3a5c', skin='#c98f6a', helmet='#f4efe2', face=-w, arms=((60 + 25 * math.sin(t * 5 + n), 90), (40, 70)))
    b.draw()
    k = at(f, i, .62, .3)
    steam(f, cam, [tuple(end + d * 40)], 46, .8 * k, t * 2.4, 16, 5, 90)
    steam(f, cam, [(-300, 2050, 2), (-200, 2150, 2), (-60, 2120, 2)], 50, .25, t * 2, 8, 6, 40)
    develop(f)
    title(f, i, 'DUMP IT', 330, 230, delay=.5 * (f.q[i][1] - f.q[i][0]))


def s6(f, i):
    """Three days and nights from above; the wall reaches the island."""
    t, u = f.t, wind(f, i)
    k = ss(cl((f.since(i) + .1) / 3.0))
    cam = Cam((mix(-880, -660, u), mix(150, 420, u), mix(1180, 1020, u)), (-400, 1950, 0), 58, roll=mix(-3, 0, u))
    aerial(f, cam, mix(1, .5, k), 1)
    berm(f, cam, mix(.10, 1, k), t * 2.2)
    day = .62 + .38 * math.cos(2 * math.pi * 3 * cl((f.since(i) + .1) / 3.0))                                # it gets dark three times
    if day < .98:
        f.img = np.clip(f.img.astype(np.float32) * np.float32([mix(.62, 1, day), mix(.42, 1, day), mix(.34, 1, day)]), 0, 255).astype(np.uint8)
    develop(f)
    if not f.clean:
        f.s.digits(f'{int(27800 * k / 100) * 100:,}', W / 2, 330, 230, WHITE, 1)
        f.s.text('TONS', W / 2, 450, 110, col(YELLOW)[:3], 1, outline=.14)


def s7(f, i):
    """The river takes the other way."""
    t, u = f.t, wind(f, i)
    dry = ss(cl(f.since(i) / 2.4))
    cam = Cam((mix(150, 330, u), mix(-1750, -1500, u), mix(2250, 2050, u)), (230, mix(1230, 1100, u), 0), 64)
    aerial(f, cam, 1 - dry * .96, 1)
    berm(f, cam, 1., t)
    steam(f, cam, [(950, 560, -170), (760, 500, -170), (1150, 500, -170), (900, 200, -170)], 200, .5, t, 12, 1, 260)
    develop(f)
    k = at(f, i, .18, 1.3)
    pts = [cam((x, y, 0)) for x, y in ((-420, 3300), (-250, 2760), (130, 2560), (560, 2300), (860, 1850), (950, 1330))]
    path(f, pts, k, YELLOW, 30)
    title(f, i, 'GO AROUND', 330, 200)


def s8(f, i):
    """Strand by strand, and then nothing."""
    t, u = f.t, wind(f, i)
    k = 1 - ss(cl((f.since(i) - .9) / 2.6))
    front(f, mix(.0, 1, k) if k > .02 else .12 * (1 - u) + .17, (mix(10, 0, u), mix(108, 112, u), mix(4.9, 5.3, u), 900), river=k, fog=k)
    gallery(f, [(150, 600, 2, True, 1, {}), (560, 380, 5, False, 1, {}), (930, 620, 1, False, -1, {})], 250)
    develop(f)
    f.big(i, 'QUIET', y=330, size=300, colour=WHITE, delay=.62 * (f.q[i][1] - f.q[i][0]))


def s9(f, i):
    """A crowd with cameras, and nothing to photograph."""
    t, u = f.t, wind(f, i)
    front(f, 0., (mix(-130, -90, u), mix(104, 108, u), mix(4.6, 5.0, u), 900))
    r = np.random.default_rng(4)
    back = sorted([(mix(-30, 1110, (k + .5 * r.random()) / 15), r.uniform(330, 400), int(r.integers(40)), r.random() < .5, 1 if r.random() < .5 else -1, {}) for k in range(15)], key=lambda v: v[1])
    with near(f) as p:
        rail(p, 560)
        for x, h, n, c, face, more in back:
            folk(p, x, 250, h, n, t, face, camera=c)
        for x, h, n, c, face in ((70, 590, 8, True, 1), (330, 520, 13, False, 1), (560, 560, 3, True, -1), (790, 530, 6, False, -1), (1010, 600, 12, True, -1)):
            folk(p, x, -60 + 10 * math.sin(t * 2 + n), h, n, t, face, camera=c)
    develop(f)
    for k, (x, y) in enumerate(((240, 1520), (900, 1380), (470, 1260), (700, 1500), (150, 1330), (1000, 1480))):
        flash(f, x, y, f.q[i][0] + .5 + .48 * k)
    title(f, i, '100,000', 330, 270)


@functools.lru_cache(None)
def bed_art():
    """The floor of the river: flat ledges, cracks, potholes."""
    p, w, n = 60, 20 * 60, 20 * 60
    y, x = np.mgrid[0:n, 0:w].astype(np.float32)
    far = 1 + (n - y) / n * 2.4                                                                            # foreshortened to the back
    nx, ny = (x - w / 2) * far, (n - y) * far * 1.5
    a = cv2.remap(noise(1400, 1400, 9, 9, 3, 6), ((nx * .30 + 700) % 1399), ((ny * .30) % 1399), cv2.INTER_LINEAR)
    b = cv2.remap(noise(1400, 1400, 30, 14, 5, 4), ((nx * .42 + 300) % 1399), ((ny * .42) % 1399), cv2.INTER_LINEAR)
    h = 9 * np.sign(a - .2) * np.clip(np.abs(a - .2) * 9, 0, 1) + 5 * a + 3 * b
    crack = np.minimum(np.abs(((nx * .9 + 60 * a) / 260) % 1 - .5), np.abs(((ny + 70 * b) / 330) % 1 - .5))
    h = h + 8 * np.clip(crack * 26, 0, 1)
    tone = np.array(col('#c9b797')[2::-1], np.float32) * (1 + .10 * b[..., None]) * (1 - .25 * np.clip(-a, 0, 1)[..., None])
    img = relief(cv2.GaussianBlur(h.astype(np.float32), (0, 0), 1.2), tone.astype(np.float32), 1., deep=.55)
    return piece_of(np.dstack([img, np.full((n, w), 255, np.float32)]).astype(np.uint8), (-10, -16, 10, 4), p)


def coin(p, x, y, r, tone, t, n):
    p.disc(x, y - r * .16, r, '#3a3026', .7, squash=.5)
    p.disc(x, y, r, tone, squash=.5, edge=mix_hex(tone, '#2a1c10', .45), ew=r * .12)
    p.disc(x - r * .2, y + r * .1, r * .42, mix_hex(tone, '#ffffff', .6), squash=.5)
    g = max(0, math.sin(t * 3.1 + n * 1.9)) ** 12
    if g > .05:
        for a in (0, math.pi / 2):
            p.line([(x - 2.2 * r * g * math.cos(a), y - 2.2 * r * g * math.sin(a)), (x + 2.2 * r * g * math.cos(a), y + 2.2 * r * g * math.sin(a))], '#ffffff', r * .16)


def stoop(p, x, y, h, n, t, face=1, pick=0.):
    """Down on the heels, one hand on the rock."""
    figure(p, x, y, h, top=SHIRTS[n % 8], legs=['#2b3a5c', '#e8dcc0', '#5a3a2c', '#3f6a5a'][n % 4], skin=['#e6b08c', '#a86a44', '#f0c4a0', '#7a4a30'][(n * 3) % 4],
           hair=['#4a2a18', '#d9a440', '#1f1612', '#8a3c1c'][(n * 5) % 4], face=face, sit=True, lean=-16 - 8 * pick, arms=((-34 - 16 * pick, -52), (-70, -50)), hat=['#fff6e0', None, '#e8432e'][n % 3])


def s10(f, i):
    """Where the river ran yesterday, people bend down."""
    t, u = f.t, wind(f, i)
    f.view(mix(-.8, .6, u), mix(.2, -.2, u), mix(64, 70, u), 960)
    heaven(f, y0=2, y1=14)
    f.art(wood(7), 0, 3.6, scale=.11)
    f.art(bed_art())
    with f.world() as p:
        for x, y, w in ((-5.4, -3.2, 2.2), (4.8, -5.8, 2.8), (-2.6, -9.2, 3.0)):                         # puddles
            p.disc(x, y, w, '#5fa6c8', .85, squash=.20)
            p.disc(x - .3, y + .05, w * .7, '#cfe8f2', .5, squash=.14)
        for n, (x, y, h, bend) in enumerate(((-5.6, 1.9, 2.9, 1), (-3.0, 2.3, 2.5, 0), (5.9, 2.0, 2.9, 1), (3.6, 2.5, 2.4, 0))):
            stoop(p, x, y, h, n + 2, t, 1 if x < 0 else -1) if bend else folk(p, x, y, h, n + 2, t, 1 if x < 0 else -1)
        pick = max(0, math.sin(t * 2.6))
        stoop(p, -3.4, -4.8, 7.4, 0, t, 1, pick)
        stoop(p, 4.2, -3.4, 6.6, 4, t, -1, 1 - pick)
        folk(p, 1.0, -1.2, 5.0, 11, t, -1, arms=((52, 86), (-60, -70)))
        r = np.random.default_rng(3)
        for n, (a, b, c) in enumerate(r.random((64, 3))):
            y = 1.4 - 9.6 * b ** .8
            coin(p, -7.5 + 15 * a, y, .07 + .021 * (1.4 - y) * (.8 + .5 * c), ['#e8b53c', '#cfd6dc', '#c97a3c'][n % 3], t, n)
    develop(f)
    title(f, i, 'COINS!', 330, 260)


@functools.lru_cache(None)
def close_wall():
    return cliff(13, -40, 40, 40, 184, 1.5)


def cage(p, x, y, t, n=0, tone='#f2b81f'):
    """A steel cage on a rope with two men who pry at the rock."""
    p.line([(x, y + 9), (x, y + 200)], INK, .35)
    for s in (-1, 1):
        p.line([(x, y + 12.5), (x + s * 5, y + 8)], INK, .35)
    p.box(x - 5, y - .6, x + 5, y, tone, edge=INK, ew=.2)
    for k, s in enumerate((-1, 1)):
        hit = math.sin(t * 6 + k * 1.8 + n)
        figure(p, x + 2.2 * s, y, 6.0, top=['#e8432e', '#2f8fc4'][k], legs='#2b3a5c', skin=['#c98f6a', '#8a5638'][k], face=s, arms=((2 + 24 * hit, 20 + 14 * hit), (-24 + 20 * hit, 8)), lean=-7)
        hard_hat(p, x + 2.2 * s, y, 6.0, '#f4efe2', s, -7)
        a = math.radians(14 + 18 * hit)
        p.line([(x + s * 3.2, y + 3.9), (x + s * (3.2 + 6.4 * math.cos(a)), y + 3.9 + 6.4 * math.sin(a))], '#4a5560', .34)
    for s in (-5, 5):
        p.line([(x + s, y), (x + s, y + 8)], tone, .42)
    for h in (2.6, 8):
        p.line([(x - 5, y + h), (x + 5, y + h)], tone, .42)
    for s in (-2.5, 0, 2.5):
        p.line([(x + s, y), (x + s, y + 2.6)], tone, .22)


def s11(f, i):
    t, u = f.t, wind(f, i)
    f.view(mix(-1, 2, u), mix(121, 117, u), mix(25, 27, u), 900)
    f.art(close_wall())
    with f.world() as p:
        sway = 1.0 * math.sin(t * 1.2)
        p.poly([(-15 + sway + 6 * math.cos(a), 110 + 7 * math.sin(a)) for a in np.linspace(0, 6.2, 20)], '#14161c', .30)
        cage(p, -9.5 + sway, mix(114, 107, u), t, 0)
        cage(p, 11 - sway * .7, mix(131, 126, u), t, 2, '#e8622e')
        r = np.random.default_rng(9)
        for a, b, c in r.random((26, 3)):
            q = (a + t * .8) % 1
            x0, y0 = [(-18, 112), (-1, 111), (19.5, 130), (2.5, 129)][int(b * 3.99)]
            stone(p, x0 + sway + 3 * (c - .5) * (1 + 3 * q), y0 - 62 * q * q, .5 + 2.3 * c * c, (a, b, c), turn=t * 6 * (b - .5))
    develop(f)
    title(f, i, 'LOOK OUT BELOW', 320, 165, delay=.55 * (f.q[i][1] - f.q[i][0]))


def s12(f, i):
    """Shale in the July sun."""
    t, u = f.t, wind(f, i)
    dry = ss(cl(f.since(i) / 2.0))
    f.view(mix(8, 5, u), mix(84, 80, u), mix(25, 28, u), 900)
    f.art(close_wall(), tone=(mix(.84, 1.24, dry), mix(.90, 1.12, dry), mix(.98, .96, dry)))
    with f.world() as p:
        r = np.random.default_rng(5)
        for k in range(9):                                                                                  # cracks run through the beds
            x, y = r.uniform(-16, 26), r.uniform(56, 94)
            pts = [(x, y)]
            for _ in range(7):
                pts.append((pts[-1][0] + r.uniform(-1.6, 2.4), pts[-1][1] - r.uniform(1.0, 3.4)))
            n = int(len(pts) * cl(dry * 1.6 - .05 * k))
            if n > 1:
                p.line(pts[:n], '#15120f', .42)
                p.line([(a + .22, b) for a, b in pts[:n]], '#f0dcb8', .12)
        for a, b, c in r.random((110, 3)):                                                                  # flakes
            q = (a + t * (.35 + .3 * b)) % 1
            x, y = -16 + 42 * b, mix(104, 66, c) - 52 * q * q
            s = (.35 + 1.3 * c * c) * (1 if at(f, i, .40, .4) > 0 else 0)
            g = t * 7 * (b - .5) + a * 6
            p.poly([(x + s * 1.7 * math.cos(g), y + s * .5 * math.sin(g)), (x + s * .5 * math.cos(g + 1.6), y + s * .7 * math.sin(g + 1.6)), (x + s * 1.6 * math.cos(g + 3.1), y + s * .5 * math.sin(g + 3.1)), (x + s * .5 * math.cos(g + 4.6), y + s * .6 * math.sin(g + 4.6))], ['#8f7a66', '#b09a80', '#6a5a4c'][int(a * 2.99)])
    f.s.glow(900, 120, 900, (1, .86, .5), .40 * dry)
    develop(f)
    title(f, i, 'TOO DRY', 330, 260, '#ffd24a', delay=.3)


def s13(f, i):
    """A garden pipe along the brink, and little fans of water on the largest dry wall in America."""
    t, u = f.t, wind(f, i)
    f.view(mix(-20, 0, u), mix(112, 108, u), mix(7.4, 5.4, u), 900)
    heaven(f)
    shore(f, river=0)
    f.art(cliff())
    on = at(f, i, .12, .5)
    with f.world() as p:
        for n, x in enumerate(np.arange(-136, 140, 17)):
            y = float(lip(x)) + 3
            a0 = 42 * math.sin(t * 2.6 + n * .8)
            for m in range(26):
                q = (m * .618 + t * 1.5) % 1
                g = math.radians(a0 + 30 * ((m * .37) % 1 - .5) - 90)
                vx, vy = 15 * math.cos(g), 9 + 8 * math.sin(g) * -1
                px_, py = x + vx * q * 1.5, y + vy * q * 1.5 - 46 * q * q
                p.disc(px_, py, .55 + .5 * (m % 3), '#f4fbff', .85 * on * (1 - q * .7))
            p.disc(x, y, 1.5, '#d8321e')
        p.line([(x, float(lip(x)) + 2) for x in np.arange(-150, 151, 6)], '#f2b81f', 2.0)
        p.line([(x, float(lip(x)) + 2.6) for x in np.arange(-150, 151, 6)], '#ffe28a', .6)
        for n in range(16):                                                                                 # wet stripes on the rock
            x = -136 + 17 * n
            p.poly([(x - 6, 174), (x + 6, 174), (x + 4, mix(172, 110, on * u)), (x - 3, mix(172, 104, on * u))], '#1f262c', .22 * on)
    c = f._open().c
    for k, tone in enumerate(('#ff5a4a', '#ffae3a', '#ffe95a', '#6ae07a', '#5ab4ff', '#a97aff')):              # of course there is a rainbow
        c.new_path()
        c.arc(W / 2 + 60, 1180, 520 - 20 * k, math.pi * 1.02, math.pi * 1.98)
        c.set_source_rgba(*col(tone)[:3], .38 * on)
        c.set_line_width(22)
        c.stroke()
    f.art(talus())
    below(f, .2)
    gallery(f, [(160, 520, 6, False, 1, dict(arms=((40, 60), (-80, -60)))), (900, 560, 9, True, -1, {})], 250)
    develop(f)
    title(f, i, 'SPRINKLERS', 330, 190)


def s14(f, i):
    """Long rods go through the loose cap into solid rock."""
    t, u = f.t, wind(f, i)
    f.view(mix(-58, -50, u), mix(132, 126, u), mix(7.0, 7.6, u), 900)
    slice_(f, 0., gone=1., pile=1.)
    k = at(f, i, .20, 1.7)
    with f.world() as p:
        for n, (x, y, a) in enumerate(((-40, 166, 186), (-38, 146, 190), (-38, 126, 184))):
            q = cl(k * 1.5 - .2 * n)
            L = 92 * q
            c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
            p.line([(x, y), (x - 96, y + 96 * math.tan(math.radians(a - 180)) * -1)], '#15120f', 3.4, .65)
            p.line([(x + 10 * (1 - q), y), (x - L, y - L * math.tan(math.radians(a - 180)))], '#dfe6ee', 2.0)
            p.line([(x + 10 * (1 - q), y + .5), (x - L, y + .5 - L * math.tan(math.radians(a - 180)))], '#ffffff', .6)
            if q > .96:
                p.box(x - 1, y - 4.6, x + 2, y + 4.6, '#f2b81f', edge=INK, ew=.5)
        for n, x in enumerate((-62, -108)):                                                                  # drill rigs on the dry bed
            j = .5 * math.sin(t * 40 + n)
            p.line([(x - 7, 176), (x, 204 + j)], '#e8622e', 1.6)
            p.line([(x + 7, 176), (x, 204 + j)], '#e8622e', 1.6)
            p.line([(x, 206 + j), (x, mix(176, 120, k))], '#4a5560', 1.1)
            p.box(x - 3, 184 + j, x + 3, 190 + j, '#f2b81f', edge=INK, ew=.4)
            figure(p, x + 13, 176, 7.5, top=SHIRTS[n], legs='#2b3a5c', skin='#c98f6a', face=-1, arms=((10, 30), (-20, 10)))
            hard_hat(p, x + 13, 176, 7.5, '#f4efe2', -1)
    develop(f)
    title(f, i, 'BOLTED', 330, 250)


def s15(f, i):
    """Down the heap, close, and then all of it."""
    t, u = f.t, wind(f, i)
    f.view(mix(110, 30, ss(u)), mix(46, 62, ss(u)), mix(13, 6.0, ss(u)), 900)
    heaven(f)
    shore(f)
    f.art(cliff())
    f.art(talus())
    below(f, .2)
    with f.world() as p:
        for n, (x, y) in enumerate(((84, 62), (58, 74), (20, 66))):
            figure(p, x, y, 7, top=SHIRTS[n * 2], legs='#2b3a5c', skin='#c98f6a', face=-1 if n else 1, arms=((50 + 20 * math.sin(t * 3 + n), 80), (-60, -40)))
            hard_hat(p, x, y, 7, '#f4efe2', -1 if n else 1)
    develop(f)
    k = at(f, i, .58, .3)
    if not f.clean:
        for n in range(3):
            f.s.text('?', 260 + 280 * n, 560 - 50 * (n == 1) + 12 * math.sin(t * 4 + n), 330, WHITE, cl(k * 3 - n), outline=.10)
    if not f.clean:
        f.s.text('358,000 TONS', W / 2, 330, 170, WHITE, at(f, i, .02, .2) * (1 - k), outline=.11, fit=980)


def s16(f, i):
    """It leans against the soft rock like a shoulder."""
    t, u = f.t, wind(f, i)
    f.view(mix(0, -8, u), mix(96, 92, u), mix(5.0, 5.5, u), 900)
    slice_(f, 0., gone=1., pile=1.)
    develop(f)
    k = at(f, i, .48, .5)
    push = 5 * math.sin(t * 4)
    for y in (26, 50, 72):
        f.arrow((46 - y * .25 + push, y), (-14 + push * .5, y + 3), YELLOW, 20, k)
    title(f, i, 'LEAVE IT', 330, 250)


def s17(f, i):
    """25 November: a boy, a horn, and a bucket on a long rope."""
    t, u = f.t, wind(f, i)
    gap = 190 * at(f, i, .62, 1.0)
    cam = Cam((mix(-640, -600, u), mix(1560, 1600, u), mix(170, 150, u)), (-90, 2180, 10), 54)
    aerial(f, cam, .06, 1, hazy='#dfe2e0')
    berm(f, cam, 1., t, trucks=False, gap=gap)
    b = Bag(f, cam)
    o = np.array([-190., 2155., 26.])
    b.box(o[0] - 34, o[1] - 20, 30, o[0] + 20, o[1] + 20, 62, '#f2b81f', '#c98f16', '#a8740e', bias=-20)                 # the dragline
    b.box(o[0] - 36, o[1] - 24, 26, o[0] + 24, o[1] + 24, 33, '#3a3a42', '#2a2a32', '#22222a', bias=-20)
    swing = math.sin(t * 1.8)
    tip = o + np.array([120, 30 * swing, 118])
    for s in (-5, 5):
        b.line(o + (16, s, 26), tip, 3, '#2f3a44', bias=-24)
    bucket = np.array([tip[0] + 6, tip[1], 26 + 40 * (.5 + .5 * math.sin(t * 2.6))])
    b.line(tip, bucket, 1.2, INK, bias=-24)
    b.line(o + (16, 0, 10), bucket, 1.0, INK, bias=-24)
    b.box(bucket[0] - 9, bucket[1] - 9, bucket[2] - 12, bucket[0] + 9, bucket[1] + 9, bucket[2] + 2, '#4a5560', '#39424c', '#2c333c', bias=-26)
    b.draw()
    if gap > 20:
        steam(f, cam, [(-30, 2130, 4), (-50, 2040, 2)], 46, .42, t * 2.2, 12, 8, 40)
    f._bake()
    f.img = np.clip(f.img.astype(np.float32) * np.float32([1.04, .97, .90]), 0, 255).astype(np.uint8)
    blow = at(f, i, .30, .2)
    with near(f) as p:                                                                                        # the boy
        with p.at(290, -190, 0, 1000, sx=1000):
            figure(p, 0, 0, 1., top='#d8321e', legs='#2b3a5c', skin='#f0c4a0', hair='#8a3c1c', face=1, arms=((10 + 6 * blow, 62), (-50, -20)), lean=-4)
            p.poly(curve([(-.09, .955), (-.085, 1.02), (0, 1.055), (.08, 1.02), (.085, .955)], 6), '#2f8fc4')
            p.disc(0, 1.07, .035, '#f4efe2')
            p.box(-.09, .945, .09, .975, '#f4efe2')
            p.poly([(-.07, .80), (.07, .80), (.06, .845), (-.06, .845)], '#f6b91f')
            s = 1 + .03 * math.sin(t * 50) * blow
            p.poly([(.085, .885), (.10, .915), (.34 * s, 1.02 * s), (.40 * s, .93 * s)], '#e8b53c', edge='#8a5a18', ew=.008)
            p.poly([(.34 * s, 1.03 * s), (.42 * s, .92 * s), (.44 * s, .935 * s), (.36 * s, 1.045 * s)], '#ffe28a', edge='#8a5a18', ew=.006)
        for n in range(3):
            q = (t * 1.8 + n / 3) % 1
            if blow > 0 and f.since(i) < .75 * (f.q[i][1] - f.q[i][0]):
                p.line([(715 + (40 + 230 * q) * math.cos(a), 795 + (40 + 230 * q) * math.sin(a)) for a in np.linspace(-.25, 1.1, 14)], '#ffffff', 16 * (1 - q) + 2, (1 - q) * blow)
    develop(f)
    title(f, i, 'NOVEMBER 25', 320, 190)


def s18(f, i):
    """It comes back from the right, white and loud."""
    t, u = f.t, wind(f, i)
    edge = mix(1.3, -.5, ss(cl((f.since(i) + .1) / 1.1)))
    x = np.linspace(0, 1, W // 2)
    flow = np.clip((x - edge) * 5 + .5, 0, 1)
    f.view(0, 0, 1)
    sh = 5 * u
    front(f, flow, (mix(20, 0, u) + sh * .25 * math.sin(t * 71), mix(104, 108, u) + sh * .2 * math.sin(t * 59), mix(5.0, 5.4, u), 900), fog=cl(1.2 - edge) * 1.5)
    hat = f.since(i) * 420
    gallery(f, [(150, 600, 2, False, 1, dict(arms=((70, 85), (80, 95)))), (470, 360, 0, False, 1, dict(arms=((75, 90), (85, 95)))), (910, 600, 8, False, -1, dict(arms=((66 + 12 * math.sin(t * 9), 80), (84, 95))))], 250)
    develop(f)
    title(f, i, 'ON', 340, 330, YELLOW, delay=.35)


def s19(f, i):
    """Night, and the coloured lights they have shone on it for generations."""
    t, u = f.t, wind(f, i)
    front(f, 1., (mix(0, -14, u), mix(110, 106, u), mix(5.2, 4.8, u), 900), sky=True)
    f._bake()
    x = np.linspace(0, 1, W, dtype=np.float32)[None] + .05 * math.sin(t * .6)
    tones = np.array([col(c)[2::-1] for c in ('#ff4f7a', '#ffb03a', '#58e0b0', '#4f9aff', '#b070ff')], np.float32)
    k = (x + t * .05) * 3.2 % 5
    lights = np.stack([np.interp(k[0], np.arange(6), np.append(tones[:, c], tones[0, c])) for c in range(3)], -1)[None].astype(np.float32)
    y = np.arange(H, dtype=np.float32)[:, None]
    y0, y1 = f.px(0, CREST + 4)[1], f.px(0, -14)[1]
    on = np.clip((y - y0) / 26, 0, 1) * np.clip((y1 + 220 - y) / 260, 0, 1)
    img = f.img.astype(np.float32)
    night = img * np.float32([.30, .17, .12])
    lit = (img.mean(2, keepdims=True) * .6 + img * .4) * (.16 + .84 * lights)
    f.img = np.clip(night * (1 - on[..., None]) + lit * on[..., None], 0, 255).astype(np.uint8)
    f.bloom(.45, 175)
    with near(f) as p:
        for k_ in range(5):
            x_ = -20 + 270 * k_
            p.box(x_, -40, x_ + 16, 300, '#0a0c12')
        p.box(-20, 286, W + 20, 304, '#0a0c12')
        p.box(-20, 170, W + 20, 184, '#0a0c12')
        for x_, h, face, dress in ((420, 560, 1, False), (560, 520, -1, True), (900, 340, -1, False)):
            figure(p, x_, -40, h, top='#0a0c12', legs='#0a0c12', skin='#0a0c12', hair='#0a0c12', face=face, dress=dress, long_hair=dress, arms=((-50, -10), (-100, -100)) if h > 400 else ((60, 80), (-80, -80)))
    develop(f)
    title(f, i, '166 DAYS', 330, 240, YELLOW)


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]


def draw(f):
    SHOTS[f.i](f, f.i)


def cover(f):
    f.t = .62
    s0(f, 1)
    f.s.text('OFF', 270, 760, 330, col('#ff5a3a')[:3], outline=.10, fit=480)
    f.s.text('ON', 820, 760, 330, WHITE, outline=.10, fit=420)


def sound(m):
    at_, end = m.at, lambda i: m.q[i][1]
    m.score('lounge', 0, at_(2), .9)
    m.score('tension', at_(2), at_(4), .8)
    m.score('lounge', at_(4), at_(5), .5)
    m.score('machine', at_(5), at_(8), 1.)
    m.score('lounge', at_(9), at_(12), .9, quiet=())
    m.score('carnival', at_(12), at_(14), .8)
    m.score('machine', at_(14), at_(15), .9)
    m.score('tension', at_(15), at_(17), .4)
    m.score('machine', at_(17), at_(18), .9)
    m.score('lounge', at_(18), m.seconds, 1.)
    roar = lambda a, b, g=1.: (m.fx(m.rush(b - a, 120, 3200), a, .62 * g), m.fx(m.rumble(b - a, 120), a, .8 * g))
    for i in range(1, len(m.q)):                                                                              # the projector
        m.fx(m.knock(210), at_(i) - .07, .7)
        m.fx(m.clank(880), at_(i) - .05, .22)
        m.fx(m.knock(140), at_(i) + .07, .6)
    roar(0, at_(1) - .5)
    m.fx(m.whoosh(1.6, 300, 5000, False), .5, .6)
    roar(at_(1), at_(1) + 3.6, .7)
    roar(at_(2), at_(3), .8)
    m.fx(m.crack(), at_(2) + .41 * (end(2) - at_(2)), 1.)
    m.fx(m.explosion(2.4), at_(2) + .41 * (end(2) - at_(2)) + 1.25, .9)
    roar(at_(3), at_(4), .6)
    for n in range(9):
        m.fx(m.boom(.7, 60 + 5 * (n % 3)), at_(3) + .1 + .25 * n, .6, (n % 5) / 2.5 - 1)
    m.fx(m.whoosh(.5, 400, 2600, False), at_(4) + .05, .5)
    m.fx(m.ping(64, 1.8), at_(4) + 1.3, .4)
    m.fx(m.ping(60, 2.2), at_(4) + 1.7, .4)
    roar(at_(5), at_(6), .5)
    for n in range(4):
        m.fx(m.alarm(.22, 900), at_(5) + .1 + .42 * n, .4, .5)
    for n in range(8):
        m.fx(m.boom(.7, 56), at_(5) + 1.9 + .2 * n, .7)
        m.fx(m.crack(), at_(5) + 1.9 + .2 * n, .18)
    for n in range(16):
        m.fx(m.tick(900 + 40 * n), at_(6) + .05 + .18 * n, .35)
    m.fx(m.rumble(at_(7) - at_(6), 90), at_(6), .9)
    roar(at_(7), at_(8), .6)
    m.fx(m.whoosh(1.4, 200, 3000), at_(7) + .5, .5)
    a = at_(8)
    for k, g in ((0., .9), (.9, .7), (1.7, .42), (2.4, .2)):
        m.fx(m.rush(1.3, 120, 3200), a + k, g * .7)
    for n in range(6):
        m.fx(m.ping(84 - 3 * (n % 3), .5), a + 3.0 + .24 * n, .16, (n % 3) - 1)
    m.fx(m.crowd(at_(10) - at_(9)), at_(9), 1.0)
    for n in range(6):
        m.fx(m.tick(2600), at_(9) + .5 + .48 * n, .8, (n % 3) - 1)
        m.fx(m.rush(.12, 2000, 9000), at_(9) + .5 + .48 * n, .5, (n % 3) - 1)
    for n in range(14):
        m.fx(m.ping(88 + (n * 5) % 9, .45), at_(10) + .1 + .2 * n, .22, (n % 5) / 2.5 - 1)
    m.fx(m.alarm(.3, 2100), at_(10) + 1.9, .35)
    m.fx(m.alarm(.5, 2100), at_(10) + 2.3, .35)
    for n in range(10):
        m.fx(m.clank(480 + 70 * (n % 3)), at_(11) + .1 + .28 * n, .35, (n % 2) - .5)
        m.fx(m.boom(.4, 90), at_(11) + .4 + .28 * n, .3)
    for n in range(14):
        m.fx(m.crack(), at_(12) + .3 + .2 * n, .16, (n % 5) / 2.5 - 1)
    for n in range(12):
        m.fx(m.rush(.20, 2500, 9000), at_(13) + .2 + .18 * n, .6, (n % 3) - 1)
    for n in range(14):
        m.fx(m.knock(120), at_(14) + .2 + .13 * n, .45)
    for n in range(3):
        m.fx(m.clank(240), at_(14) + 1.5 + .3 * n, .7)
    m.fx(m.boom(1.8, 42), at_(15) + .05, .8)
    m.fx(m.groan(2.0, 50, 46), at_(16) + 1.0, .7)
    m.fx(m.horn(1.3, 294), at_(17) + .30 * (end(17) - at_(17)), 1.0, -.3)
    m.fx(m.rumble(2.2, 100), at_(17) + .6 * (end(17) - at_(17)), 1.1)
    roar(at_(18), m.seconds, 1.)
    m.fx(m.whoosh(1.2, 200, 6000), at_(18), .9)
    m.fx(m.crowd(2.4), at_(18) + .6, 1.)
    for k, n in enumerate((65, 69, 72, 77)):
        m.fx(m.bell(2.4, 440 * 2 ** ((n - 69) / 12)), at_(19) + .1 + .14 * k, .3)
