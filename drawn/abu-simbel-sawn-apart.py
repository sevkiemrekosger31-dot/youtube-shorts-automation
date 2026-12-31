"""Abu Simbel, sawn apart and put together again. The king is a small stone relief: a height field that is really lit by the noon sun.

Units are feet. The king sits on y = 0, his axis is x = 0; x to the right, y up, z towards us.
"""
import functools
import hashlib
import math
import os
from pathlib import Path
import tempfile

import cv2
import numpy as np

from kit.cut import C, H, MID, W, Art, cl, eo, mix, ss
from kit.mind import curve, figure, mix_hex

ID = 'abu-simbel-sawn-apart'
TOPIC = 'Abu Simbel'
STRUCTURE = 'Abu Simbel'
WORLD = 'Desert Noon'
TELLING = 'Taken apart'
KIND = 'temple'
COUNTRY = 'Egypt'
OPENING = 'action'
ENDING_KIND = 'quiet number'
TITLE = 'They Sawed This Temple Into 1,000 Pieces to Save It'
ABOUT = ('In the 1960s a new dam was about to drown Abu Simbel, a temple cut into a cliff on the Nile more than 3,000 years ago. '
         'So it was sawn into more than a thousand blocks, carried up the hill and put back together under a hollow, man-made mountain. '
         'Only one thing had to stay exactly the same: twice a year, the sunrise has to reach the last room.')
TAGS = ['Abu Simbel', 'Ancient Egypt', 'Ramses II', 'Engineering History', 'Aswan High Dam']
SOURCES = [
    ('Article by the consulting engineers: visible cuts at most 8 mm and by hand saw, sand in front of the kings, cofferdam, no block lost, dome 60 m wide, about 100,000 tons on it, 65 m up and 208 m back, crushed sandstone in the joints, about 50 nations', 'https://www.icomos.org/public/monumentum/vol17/vol17_2.pdf'),
    ('More than a thousand blocks of about 30 tons, numbered; statues 21 m; opened 22 September 1968; some 50 countries paid half', 'https://whc.unesco.org/en/story-abu-simbel'),
    ('October 1965: the 19-ton face goes onto a truck; Jacqueline Kennedy asked for American money; numbered blocks', 'https://www.nationalgeographic.com/history/article/abu-simbel-jackie-kennedy'),
    ('Four statues 20 m tall, about 3,300 years old, 807 + 235 blocks, hill of 330,000 cubic meters of rock', 'https://www.amusingplanet.com/2020/07/the-relocation-of-abu-simbel-temples.html?m=0'),
    ('Temporary dam, concrete domes, saws, the sun twice a year', 'https://www.nationalgeographic.com/history/world-history-magazine/article/egyptian-temples-excavation-abu-simbel'),
    ('The contractor: temporary dam 370 m long and 25 m high, sand in front of the Great Temple', 'https://www.webuildvalue.com/en?p=524882'),
    ('22 February and 22 October, one day later than before the move; 60 m into the rock; Ptah stays in shadow', 'https://english.ahram.org.eg/News/580591.aspx'),
    ('October 21 at the old place, October 22 at the new one, because the new site is higher', 'https://pureniletours.com/abu-simbel-sun-festival-the-solar-alignment-explained/'),
]
LINES = [
    ('First, they sawed a *king*|into *pieces.*', None, .30),
    ('*Ramses the Second.* As tall as|a six-story building. *Sitting down.*', None, .28),
    ('More than *three thousand* years ago,|his temple was cut|into a cliff *by the Nile.*', None, .28),
    ('But in the sixties, Egypt builds a *dam.*|The river will become a *lake.*', None, .26),
    ('And the water will close|*over his head.*', None, .32),
    ('Jackie Kennedy asks for *money.*|*Fifty countries* pay to move him.', None, .28),
    ('First, a *wall* holds back the Nile.', None, .22),
    ("Then they bury the king in *sand,*|so falling rock can't *hurt* him.", None, .26),
    ('And they take the whole *mountain*|off his roof.', None, .28),
    ('Now, the *saws.* Wherever it shows,|they cut *by hand.*', None, .26),
    ('No cut wider than|*a third of an inch.*|Or the *scars* would show.', None, .32),
    ('October 1965. His *face* comes off.|*Nineteen tons.*', 'October, nineteen sixty-five. His face comes off. Nineteen tons.', .28),
    ('More than *a thousand* blocks|ride up the hill. Not one gets *lost.*', None, .30),
    ("But up there, there's *no mountain.*|They have to *build* one.", None, .28),
    ("And it's *hollow.* Inside: a concrete dome,|*two hundred feet* wide.", "And it's hollow. Inside, a concrete dome, two hundred feet wide.", .28),
    ('Crushed sandstone closes the cuts.|He gets his *face* back.', None, .34),
    ('Now one last thing has to match.|The *sun.*', None, .28),
    ('In the old temple,|it reached the last room|only *twice a year.*', None, .26),
    ('The new one faces *exactly* the same way.|September *1968:* open.', 'The new one faces exactly the same way. September, nineteen sixty-eight. Open.', .30),
    ('His old seat is at the *bottom*|of the lake.', None, .30),
    ('But twice a year, the sun|*still finds him.*', None, .42),
    ('*One day late.*', None, .10),
]
ENDING = 1.3
TYPE = dict(family='Alfa Slab One', edge='#fff1d2')
CAPTION = dict(family='Bebas Neue', colour='#43180f', strong='#c22a12', edge='#fff4dc', outline=.20, size=94, y=1418, shadow=False)
RUST, CREAM, TEAL, VIOLET, SKIN = '#8f2412', '#fff1d2', '#1aa6a0', '#6b3a5b', '#8a5636'


# --- a small stone workshop: heights, and the light that falls on them ---------------------------
class Slab:
    """A height field over a box of feet. Every shape is laid on top of what is there."""

    def __init__(self, x0, y0, x1, y1, ppf):
        self.box, self.ppf = (x0, y0, x1, y1), ppf
        self.w, self.n = int((x1 - x0) * ppf), int((y1 - y0) * ppf)
        self.x = (x0 + (np.arange(self.w, dtype=np.float32) + .5) / ppf)[None]
        self.y = (y1 - (np.arange(self.n, dtype=np.float32) + .5) / ppf)[:, None]
        self.h = np.full((self.n, self.w), -99, np.float32)
        self.paint = []

    def _part(self, x0, y0, x1, y1):
        """Rows and columns that a shape can touch."""
        i0, i1 = int((x0 - self.box[0]) * self.ppf) - 2, int((x1 - self.box[0]) * self.ppf) + 3
        j0, j1 = int((self.box[3] - y1) * self.ppf) - 2, int((self.box[3] - y0) * self.ppf) + 3
        clamp = lambda v, top: max(0, min(top, v))
        return slice(clamp(j0, self.n), clamp(j1, self.n)), slice(clamp(i0, self.w), clamp(i1, self.w))

    def _dots(self, pts, rows=None, cols=None):
        dx, dy = (cols.start, rows.start) if rows else (0, 0)
        return np.round(np.array([[((x - self.box[0]) * self.ppf - .5 - dx) * 16, ((self.box[3] - y) * self.ppf - .5 - dy) * 16] for x, y in pts], np.float32)).astype(np.int32)

    def mask(self, pts):
        m = np.zeros((self.n, self.w), np.uint8)
        cv2.fillPoly(m, [self._dots(pts)], 255, cv2.LINE_8, 4)
        return m

    def _round(self, pts, r):
        """The part of the slab under a shape, its mask, and 0 at the rim to 1 in the middle."""
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        rows, cols = self._part(min(xs), min(ys), max(xs), max(ys))
        if rows.stop - rows.start < 1 or cols.stop - cols.start < 1:
            return None
        m = np.zeros((rows.stop - rows.start + 2, cols.stop - cols.start + 2), np.uint8)
        cv2.fillPoly(m, [self._dots(pts, rows, cols) + 16], 255, cv2.LINE_8, 4)
        m[0], m[-1], m[:, 0], m[:, -1] = 0, 0, 0, 0
        k = 1 - np.clip(cv2.distanceTransform(m, cv2.DIST_L2, 5)[1:-1, 1:-1] / self.ppf / max(r, 1e-3), 0, 1)
        return rows, cols, m[1:-1, 1:-1] > 0, np.sqrt(np.clip(1 - k * k, 0, 1))

    def puff(self, pts, z, h, r):
        """A shape with rounded edges: z at the rim, z + h in the middle, r feet of rounding."""
        q = self._round(pts, r)
        if q:
            rows, cols, m, k = q
            self.h[rows, cols] = np.where(m, np.maximum(self.h[rows, cols], z + h * k), self.h[rows, cols])

    def tilt(self, pts, r, z0, z1, h):
        """A puff whose depth changes on the way up: z0 at the low end, z1 at the high end."""
        q = self._round(pts, r)
        if q:
            rows, cols, m, k = q
            ys = [p[1] for p in pts]
            u = np.clip((self.y[rows] - min(ys)) / (max(ys) - min(ys)), 0, 1)
            self.h[rows, cols] = np.where(m, np.maximum(self.h[rows, cols], z0 + (z1 - z0) * u + h * k), self.h[rows, cols])

    def barrel(self, pts, z, h, power=2.):
        """Round from left to right only, like a column or an arm. z and h may be (low end, high end)."""
        m = self.mask(pts) > 0
        rows = m.any(1)
        if not rows.any():
            return
        a, b = m.argmax(1), m.shape[1] - m[:, ::-1].argmax(1)
        ok = np.flatnonzero(rows)
        even = lambda v: np.interp(np.arange(self.n), ok, cv2.GaussianBlur(np.interp(np.arange(ok[0], ok[-1] + 1), ok, v[ok]).astype(np.float32)[:, None], (1, 2 * int(.8 * self.ppf) + 1), .35 * self.ppf + .1)[:, 0] if len(ok) > 3 else v[ok])
        c, half = even((a + b) / 2)[:, None], np.maximum(1, even((b - a) / 2.))[:, None]
        k = np.clip(1 - (np.abs(np.arange(self.w)[None] + .5 - c) / half) ** power, 0, 1) ** (1 / power)
        ys = [p[1] for p in pts]
        u = np.clip((self.y - min(ys)) / (max(ys) - min(ys)), 0, 1)
        z, h = (z if isinstance(z, tuple) else (z, z)), (h if isinstance(h, tuple) else (h, h))
        self.h = np.where(m, np.maximum(self.h, z[0] + (z[1] - z[0]) * u + (h[0] + (h[1] - h[0]) * u) * k), self.h).astype(np.float32)

    def ball(self, x, y, rx, ry, z, rz, power=2.):
        rows, cols = self._part(x - rx, y - ry, x + rx, y + ry)
        q = np.abs((self.x[:, cols] - x) / rx) ** power + np.abs((self.y[rows] - y) / ry) ** power
        self.h[rows, cols] = np.where(q < 1, np.maximum(self.h[rows, cols], z + rz * np.clip(1 - q, 0, 1) ** (1 / power)), self.h[rows, cols])

    def bump(self, x, y, sx, sy, a):
        rows, cols = self._part(x - 3 * sx, y - 3 * sy, x + 3 * sx, y + 3 * sy)
        part = self.h[rows, cols]
        part += a * np.exp(-((self.x[:, cols] - x) / sx) ** 2 - ((self.y[rows] - y) / sy) ** 2) * (part > -50)

    def ridge(self, pts, w, a):
        """A soft raised (a > 0) or sunk line along the points."""
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        rows, cols = self._part(min(xs) - 3 * w, min(ys) - 3 * w, max(xs) + 3 * w, max(ys) + 3 * w)
        part = self.h[rows, cols]
        if part.size:
            m = np.full(part.shape, 255, np.uint8)
            cv2.polylines(m, [self._dots(pts, rows, cols)], False, 0, 1, cv2.LINE_8, 4)
            d = cv2.distanceTransform(m, cv2.DIST_L2, 5) / self.ppf
            part += a * np.exp(-np.minimum(d / w, 6) ** 2) * (part > -50)

    def lit(self, sun=(-.42, .78, .46), stone='#efba74', dark='#6b3a5b', soft=1.6, grain=.05, seed=1, reach=30., lift=1., bands=1., low=None, beds=None):
        """Sunlight, its cast shadows, sky light from above, sand and layers in the stone. Returns an Art."""
        p, h = self.ppf, self.h.copy()
        solid = h > -50
        base = cv2.medianBlur(np.where(solid, h, h[solid].min() if solid.any() else 0).astype(np.float32), 5)
        r = np.random.default_rng(seed)
        rough = cv2.resize(r.normal(size=(self.n // 3 + 1, self.w // 3 + 1)).astype(np.float32), (self.w, self.n), interpolation=cv2.INTER_CUBIC) * .5
        rough += cv2.resize(r.normal(size=(self.n // 14 + 2, self.w // 14 + 2)).astype(np.float32), (self.w, self.n), interpolation=cv2.INTER_CUBIC)
        g = cv2.GaussianBlur(base, (0, 0), max(.6, soft * .5)) + rough * grain * .55
        gx, gy = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3) * p / 8, -cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3) * p / 8
        n = np.sqrt(1 + gx * gx + gy * gy)
        s = np.array(sun, np.float32)
        s /= np.linalg.norm(s)
        face = np.clip((-gx * s[0] - gy * s[1] + s[2]) / n, 0, 1)
        free = np.ones_like(h)                                              # walk towards the sun: is anything in the way?
        small = max(1, int(p // 14))
        q = cv2.resize(base, (self.w // small, self.n // small), interpolation=cv2.INTER_AREA)
        pp, shade_ = p / small, np.zeros_like(q)
        for k in np.geomspace(.25, reach, 54):
            m = np.float32([[1, 0, -k * s[0] / s[2] * pp], [0, 1, k * s[1] / s[2] * pp]])
            there = cv2.warpAffine(q, m, (q.shape[1], q.shape[0]), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
            shade_ = np.maximum(shade_, np.clip((there - q - k) / (.10 + .05 * k), 0, 1))
        free = 1 - cv2.GaussianBlur(cv2.resize(shade_, (self.w, self.n), interpolation=cv2.INTER_LINEAR), (0, 0), max(.6, p * .04))
        hollow = np.zeros_like(h)
        for size, a in ((.35, .8), (1.3, .34), (4., .10)):
            k = max(1, int(size * p / 5))                                    # wide blurs are made small first
            thin = cv2.resize(base, (max(2, self.w // k), max(2, self.n // k)), interpolation=cv2.INTER_AREA) if k > 1 else base
            thin = cv2.resize(cv2.GaussianBlur(thin, (0, 0), max(.8, size * p / k)), (self.w, self.n), interpolation=cv2.INTER_LINEAR)
            hollow += np.clip(thin - base, 0, 3) * a / size ** .4
        sky = np.clip(.60 + .40 * (-gy / n), .15, 1) * np.exp(-1.0 * hollow)
        light = face * free
        a, b = np.array(mix_hex(stone, stone, 0)[::-1], np.float32), np.array(mix_hex(dark, dark, 0)[::-1], np.float32)
        tone = 1 + .045 * rough
        if bands:                                                           # the sandstone lies in layers
            rows = np.interp(np.arange(self.n) / p, np.arange(60) * 1.7, r.normal(size=60))[:, None].astype(np.float32)
            tone = tone + .045 * bands * rows + .02 * cv2.resize(r.normal(size=(self.n // 5 + 2, 5)).astype(np.float32), (self.w, self.n), interpolation=cv2.INTER_CUBIC)
        if beds is not None:
            tone = tone * beds
        warm = np.float32([.84, .98, 1.08]) * lift
        img = a * tone[..., None] * (1.16 * light[..., None] * warm + .44 * sky[..., None] * np.float32([1.12, .92, .90])) + b * (.34 * sky * (1 - light))[..., None]
        if low is not None:                                                 # light thrown back by the sand
            back = np.clip(gy / n, 0, 1) * np.exp(-1.2 * hollow)
            img += low * back[..., None] * np.float32([.22, .46, .70])
        out = np.clip(img * 255, 0, 255)
        edge = cv2.GaussianBlur(solid.astype(np.float32), (0, 0), .7)
        edge = np.where(solid, np.clip(edge * 2 - 1, 0, 1), 0)
        return piece_of(np.dstack([out * edge[..., None], edge * 255]).astype(np.uint8), self.box, p)


def piece_of(a, box, ppf):
    """Finished pixels as an Art of the kit."""
    art = object.__new__(Art)
    art.box, art.ppf, art.levels = box, ppf, Art._pyramid(np.ascontiguousarray(a))
    return art


def kept(make):
    """Carved once per machine: the stone is slow to light, so the finished pixels are kept in a folder for temporary files."""
    def get(*key):
        name = '-'.join([make.__name__, *map(str, key)])
        if name not in _shelf:
            text = Path(__file__).read_text(encoding='utf-8').split('\n# === the story\n')[0]
            home = Path(tempfile.gettempdir()) / f'{ID}-{hashlib.sha256(text.encode()).hexdigest()[:12]}'
            file = home / (name + '.npz')
            if file.exists():
                d = np.load(file)
                _shelf[name] = piece_of(d['a'], tuple(d['box']), float(d['ppf']))
            else:
                art = _shelf[name] = make(*key)
                home.mkdir(parents=True, exist_ok=True)
                part = home / f'{name}.{os.getpid()}.npz'
                np.savez(part, a=art.levels[0], box=art.box, ppf=art.ppf)
                os.replace(part, file)
        return _shelf[name]
    return get


_shelf = {}


def face_on(s, cx=0., cy=53., z=9.5):
    """Ramses: broad face, almond eyes, a small smile. Laid into slab s."""
    at = lambda pts: [(cx + x, cy + y) for x, y in pts]
    s.ball(cx, cy, 5.35, 6.7, z, 6.6, 2.35)
    top = s.h.copy()
    for k in (-1, 1):
        m = lambda pts: at([(k * x, y) for x, y in pts])
        s.puff(m(curve([(5.0, 2.6), (6.3, 3.1), (7.2, 2.5), (7.1, .9), (6.4, -.4), (5.7, -1.35), (5.1, -.9)], 6)), z + 2.2, 1.7, .55)       # ears
        s.ridge(m(curve([(5.6, 2.1), (6.5, 2.3), (6.7, 1.2), (6.1, .3), (5.7, -.3)], 6, False)), .20, -.55)
        s.ridge(m(curve([(5.55, .9), (6.1, .9), (6.0, .2)], 6, False)), .16, -.4)
        s.bump(cx + k * 2.2, cy + 1.55, 1.55, .80, -.95)                       # sockets
        s.bump(cx + k * 3.0, cy - 1.5, 1.5, 1.5, .55)                           # cheeks
        s.bump(cx + k * 1.55, cy - .3, .55, 1.6, -.35)
        s.ridge(m(curve([(.75, 2.75), (2.2, 3.25), (3.7, 2.95), (4.9, 2.35)], 8, False)), .30, .42)                                             # brows
    s.bump(cx, cy + 3.6, 3.6, .9, .25)
    for k in (-1, 1):
        m = lambda pts: at([(k * x, y) for x, y in pts])
        lid = curve([(.85, 1.22), (1.5, 1.95), (2.4, 2.18), (3.3, 1.82), (3.95, 1.42), (3.2, 1.05), (2.2, .82), (1.4, .92)], 8)
        d = s.mask(m(lid)) > 0
        eye = -(((s.x - cx - k * 2.35) / 2.6) ** 2 + ((s.y - cy - 1.45) / 1.4) ** 2) * .55
        s.h = np.where(d, np.maximum(s.h, cv2.GaussianBlur(s.h, (0, 0), s.ppf * .5) + .42 + eye), s.h)
        s.ridge(m(curve([(.80, 1.20), (1.5, 2.02), (2.4, 2.28), (3.35, 1.90), (4.1, 1.44)], 8, False)), .17, .36)                                    # lids
        s.ridge(m(curve([(.80, 1.20), (1.4, .82), (2.2, .72), (3.2, .95), (4.1, 1.40)], 8, False)), .13, .22)
        s.ridge(m([(4.0, 1.42), (5.2, 1.5)]), .17, .25)
    nose = [(-.42, 2.6), (.42, 2.6), (.62, .4), (1.02, -.75), (.95, -1.5), (0, -1.78), (-.95, -1.5), (-1.02, -.75), (-.62, .4)]
    m = s.mask(at(curve(nose, 6))) > 0
    u = np.clip((cy + 2.6 - s.y) / 4.2, 0, 1)
    ridge_ = z + 6.55 + .15 + 1.85 * u - .9 * np.abs((s.x - cx) / (.35 + .75 * u)) ** 2.2 * (.55 + .7 * u)
    s.h = np.where(m, np.maximum(s.h, ridge_), s.h)
    for k in (-1, 1):
        s.ball(cx + k * .98, cy - 1.20, .52, .50, z + 6.2, 1.15)
        s.bump(cx + k * .52, cy - 1.72, .24, .13, -.8)
        s.ridge(at([(k * 1.35, -1.6), (k * 2.0, -2.35), (k * 2.25, -3.0)]), .30, -.16)
    s.ridge(at([(0, -1.9), (0, -2.3)]), .22, -.22)
    s.puff(at(curve([(-1.95, -2.86), (-1.0, -2.45), (-.32, -2.20), (0, -2.32), (.32, -2.20), (1.0, -2.45), (1.95, -2.86), (1.0, -2.95), (0, -3.0), (-1.0, -2.95)], 6)), z + 5.75, .85, .36)
    s.puff(at(curve([(-1.75, -2.96), (0, -3.04), (1.75, -2.96), (1.15, -3.52), (0, -3.78), (-1.15, -3.52)], 6)), z + 5.65, .90, .42)
    s.ridge(at(curve([(-2.15, -2.72), (-1.2, -2.93), (0, -3.0), (1.2, -2.93), (2.15, -2.72)], 6, False)), .11, -.75)
    for k in (-1, 1):
        s.bump(cx + k * 2.25, cy - 2.75, .34, .34, -.32)
    s.bump(cx, cy - 4.05, 1.3, .30, -.35)
    s.bump(cx, cy - 5.1, 1.2, .8, .65)


def headdress(s, cx=0., cy=53., z=9.5, crown=True):
    """Striped cloth, cobra, false beard and the double crown."""
    at = lambda pts: [(cx + x, cy + y) for x, y in pts]
    wing = curve([(-5.6, 7.0), (-7.4, 5.2), (-9.0, 1.4), (-9.9, -2.4), (-9.4, -5.2), (-7.2, -6.2), (-5.0, -6.6), (0, -6.0), (5.0, -6.6), (7.2, -6.2), (9.4, -5.2), (9.9, -2.4), (9.0, 1.4), (7.4, 5.2), (5.6, 7.0), (0, 8.4)], 8)
    s.puff(at(wing), z - 4.5, 3.4, 1.4)
    before, cloth = s.h.copy(), s.mask(at(wing)) > 0
    for k in (-1, 1):                                                       # stripes of the cloth
        for n in range(15):
            a = 1.15 * n
            s.ridge(at([(k * 4.0, 6.6 - a * 1.0), (k * 7.0, 5.9 - a * .92), (k * 10.4, 4.3 - a * .84)]), .21, -.42)
    s.h = np.where(cloth, s.h, before)
    s.puff(at([(-5.8, 6.9), (5.8, 6.9), (5.55, 5.2), (4.3, 5.75), (0, 6.1), (-4.3, 5.75), (-5.55, 5.2)]), z + 5.3, 1.0, .45)                          # band
    s.ball(cx, cy + 7.3, 5.9, 2.4, z, 5.4)
    if crown:
        s.barrel(at(curve([(-4.9, 12.0), (-4.95, 14.4), (-4.3, 16.6), (-2.9, 18.3), (-1.2, 19.2), (0, 19.4), (1.2, 19.2), (2.9, 18.3), (4.3, 16.6), (4.95, 14.4), (4.9, 12.0)], 6)), z - 3.4, (6.4, 1.6))
        s.barrel(at([(-5.7, 7.2), (5.7, 7.2), (6.6, 13.2), (6.6, 13.7), (-6.6, 13.7), (-6.6, 13.2)]), z - 2.4, (6.6, 7.0))
        s.ridge(at([(-6.5, 13.3), (6.5, 13.3)]), .22, .3)
    s.puff(at(curve([(-.62, 6.2), (-.95, 8.0), (-1.05, 9.4), (-.5, 10.4), (.5, 10.4), (1.05, 9.4), (.95, 8.0), (.62, 6.2)], 6)), z + 5.6, 2.2, .7)                # cobra
    s.ridge(at([(-.7, 8.0), (.7, 8.0)]), .12, -.3)
    s.ridge(at([(-.8, 8.9), (.8, 8.9)]), .12, -.3)


def beard(s, cx=0., cy=53., z=9.5):
    at = lambda pts: [(cx + x, cy + y) for x, y in pts]
    s.barrel(at([(-1.35, -6.0), (1.35, -6.0), (1.85, -12.6), (-1.85, -12.6)]), z + 1.4, 2.8)
    for n in range(8):
        s.ridge(at([(-1.9, -7.3 - .72 * n), (0, -7.6 - .72 * n), (1.9, -7.3 - .72 * n)]), .16, -.34)


def body(s, cx=0., small=True):
    """The seated king from the pedestal to the shoulders, hands flat on his knees."""
    at = lambda pts: [(cx + x, y) for x, y in pts]
    s.puff(at([(-13.6, 0), (13.6, 0), (13.6, 4), (-13.6, 4)]), 0, 25, .5)                                      # pedestal
    s.puff(at([(-12.6, 3.8), (12.6, 3.8), (12.6, 29.5), (-12.6, 29.5)]), 2, 5, .5)                            # throne
    for k in (-1, 1):
        for n in range(4):
            s.ridge(at([(k * 12.2, 7 + 5.2 * n), (k * 9.4, 7 + 5.2 * n)]), .16, -.4)
    s.barrel(at([(-7.6, 24), (7.6, 24), (7.2, 31), (8.9, 39), (10.8, 44), (-10.8, 44), (-8.9, 39), (-7.2, 31)]), 4, 8.2, 2.6)      # chest
    s.puff(at(curve([(-12.6, 40), (-12.9, 44.6), (-10.6, 47.4), (-5.6, 48.7), (0, 49.0), (5.6, 48.7), (10.6, 47.4), (12.9, 44.6), (12.6, 40), (0, 36)], 8)), 3.6, 8.0, 4.6)
    for k in (-1, 1):
        s.bump(cx + k * 4.2, 41.8, 3.4, 1.9, 1.15)
        s.ridge(at(curve([(k * 1.0, 40.2), (k * 4.0, 39.4), (k * 7.2, 40.6)], 6, False)), .5, -.55)
    s.bump(cx, 31.6, .45, .5, -.9)
    s.ridge(at([(-7.6, 29.6), (0, 28.4), (7.6, 29.6)]), .35, .5)                                              # belt
    s.tilt(at([(-7.4, 21.5), (7.4, 21.5), (7.6, 29.2), (-7.6, 29.2)]), 1.6, 19.5, 9, 2.4)                       # lap
    s.barrel(at([(-2.2, 7), (2.2, 7), (2.4, 25), (-2.4, 25)]), 8, 1.6)
    for k in (-1, 1):
        m = lambda pts: at([(k * x, y) for x, y in pts])
        s.barrel(m([(9.0, 30), (13.0, 30), (13.6, 37), (12.9, 45.5), (8.9, 45.5), (9.3, 37)]), 5.4, 4.6)            # upper arm
        s.ball(cx + k * 11.0, 45.2, 2.7, 2.5, 5.6, 4.4)
        s.barrel(m([(2.35, 6.2), (7.0, 6.2), (7.9, 13.8), (8.35, 19.5), (7.9, 23.5), (2.0, 23.5), (1.7, 19.5), (2.0, 13.8)]), 13.0, 7.8)       # shin
        s.ridge(m([(4.6, 7), (5.0, 21)]), .45, .55)
        s.puff(m(curve([(1.7, 21.2), (1.55, 24.6), (3.0, 27.4), (5.0, 28.0), (7.2, 27.4), (8.6, 24.6), (8.4, 21.2), (5.0, 19.9)], 8)), 17.4, 5.4, 3.2)                 # knee
        s.tilt(m(curve([(3.0, 26.0), (5.0, 24.2), (7.4, 25.6), (10.4, 28.6), (12.9, 30.4), (13.0, 32.6), (10.4, 33.4), (7.2, 31.4), (4.2, 29.2)], 8)), 2.0, 21.4, 7.2, 2.9)       # forearm
        for q in range(4):                                                    # fingers
            s.puff(m([(2.75 + 1.08 * q, 23.6 + .28 * abs(q - 1.4)), (3.7 + 1.08 * q, 23.6 + .28 * abs(q - 1.4)), (3.9 + 1.08 * q, 27.6), (2.95 + 1.08 * q, 27.6)]), 22.2, 1.25, .5)
        s.tilt(m([(1.9, 25.6), (2.75, 25.0), (3.4, 27.8), (2.9, 28.4)]), .45, 21.6, 20.4, 1.2)
        s.tilt(m([(1.9, 3.9), (7.3, 3.9), (7.1, 6.0), (6.3, 8.4), (2.9, 8.4), (2.1, 6.0)]), 1.3, 21.5, 16.0, 1.6)            # foot
        for q in range(5):
            s.ball(cx + k * (2.5 + 1.06 * q), 4.75, .56, .85 - .06 * q, 21.4, 2.0)
    if small:                                                                 # his family stands between his legs
        for x, h, z in ((0, 11.5, 12.5), (-10.8, 14.5, 9.5), (10.8, 14.5, 9.5)):
            s.barrel(at([(x - 1.35, 4), (x + 1.35, 4), (x + 1.15, 4 + h * .5), (x + 1.55, 4 + h * .74), (x - 1.55, 4 + h * .74), (x - 1.15, 4 + h * .5)]), z, 1.8)
            s.ball(cx + x, 4 + h * .87, 1.0, 1.35, z + .3, 1.7)
            s.barrel(at([(x - 1.5, 4 + h * .70), (x + 1.5, 4 + h * .70), (x + 1.25, 4 + h * 1.0), (x - 1.25, 4 + h * 1.0)]), z - .6, 1.6)
            s.ridge(at([(x, 4.4), (x, 4 + h * .45)]), .16, -.4)


def signs(s, x0, y0, x1, y1, step=2.3, depth=-.45, seed=3):
    """Rows of carved picture signs, too small to read."""
    r = np.random.default_rng(seed)
    for y in np.arange(y0 + step * .5, y1, step):
        for x in np.arange(x0 + step * .5, x1, step * .9):
            q, k = step * .32, r.integers(6)
            if k == 0:
                s.ridge(curve([(x + q * math.cos(a), y + q * math.sin(a)) for a in np.linspace(0, 6.28, 9)[:-1]], 3) + [(x + q, y)], step * .07, depth)
            elif k == 1:
                s.ridge([(x - q, y - q), (x - q, y + q), (x + q * .6, y + q)], step * .07, depth)
            elif k == 2:
                s.ridge([(x - q + 2 * q * n / 6, y + (q * .4 if n % 2 else -q * .4)) for n in range(7)], step * .06, depth)
            elif k == 3:
                s.ridge([(x, y - q), (x, y + q)], step * .09, depth)
                s.ridge([(x - q * .7, y + q * .5), (x + q * .7, y + q * .5)], step * .07, depth)
            elif k == 4:
                s.ridge(curve([(x - q, y - q * .7), (x - q * .2, y + q * .4), (x + q * .5, y + q), (x + q, y + q * .5), (x + q * .3, y - q * .1), (x + q * .2, y - q)], 3, False), step * .07, depth)
            else:
                s.ridge([(x - q * .8, y - q * .6), (x + q * .8, y - q * .6), (x + q * .8, y + q * .6), (x - q * .8, y + q * .6), (x - q * .8, y - q * .6)], step * .06, depth)


@kept
def king():
    """One king alone, cut free from the cliff."""
    s = Slab(-16, -1, 16, 74, 20)
    body(s)
    headdress(s)
    face_on(s)
    beard(s)
    signs(s, -12.6, .4, 12.6, 3.6, 2.4)
    return s.lit(low=.45, seed=2, lift=1.12)


@functools.lru_cache(None)
def king_h(ppf, small=True):
    s = Slab(-16, 0, 16, 73, ppf)
    body(s, small=small)
    headdress(s)
    face_on(s)
    beard(s)
    return s


def rock_noise(n, w, cells, seed, octaves=4):
    """Smooth noise, about -1 to 1. cells: how many bumps down and across."""
    r, out = np.random.default_rng(seed), np.zeros((n, w), np.float32)
    for k in range(octaves):
        a, b = max(2, int(cells[0] * 2 ** k)), max(2, int(cells[1] * 2 ** k))
        out += cv2.resize(r.normal(size=(a + 2, b + 2)).astype(np.float32), (w, n), interpolation=cv2.INTER_CUBIC) / 1.9 ** k
    return out / 1.6


SEATS = (-46., -17., 17., 46.)                                              # the four kings; the door is at 0


def front(s, broken=True, top=128., wild=True, kings=True):
    """The great front, cut into the cliff: four kings, the door, a frieze and a row of baboons."""
    ppf = s.ppf
    if wild:
        wide = (s.box[2] - s.box[0])
        gully = rock_noise(s.n, s.w, (max(2, (s.box[3] - s.box[1]) / 60), wide / 14), 4)
        steps = np.interp(s.y[:, 0], np.arange(-60, 400, 9), np.cumsum(np.random.default_rng(6).normal(size=52)) * .8)[:, None]
        edge = top + 4.5 * rock_noise(1, s.w, (1, max(3, wide / 60)), 8, 4)[0] - .0006 * (s.x[0] - 10) ** 2
        s.h = np.where(s.y < edge[None], 15 + 5.0 * gully + steps.astype(np.float32) - .07 * np.maximum(0, s.y - 60), -99).astype(np.float32)
        s.ridge([(s.box[0], 118 + 3), (s.box[2], 118 - 4)], .8, -1.6)
        s.ridge([(s.box[0], 74), (-66, 71)], .7, -1.4)
        s.ridge([(68, 66), (s.box[2], 60)], .7, -1.4)
    flat = [(-63.5, -4), (63.5, -4), (58, 104), (-58, 104)]
    m = s.mask(flat) > 0
    s.h = np.where(m, 0, s.h).astype(np.float32)
    s.puff([(-57.6, 97.5), (57.6, 97.5), (57.8, 104), (-57.8, 104)], 0, 5.5, 3.2)                      # cornice
    s.barrel([(-58.6, 94.4), (58.6, 94.4), (58.4, 96.6), (-58.4, 96.6)], 1, 1.2, 8)
    for n in range(23):                                                       # baboons greet the sunrise
        x = -53.5 + n * 4.86
        s.barrel([(x - 1.5, 103.6), (x + 1.5, 103.6), (x + 1.1, 107.2), (x - 1.1, 107.2)], 2, 3)
        s.ball(x, 108.2, 1.2, 1.4, 3, 2.4)
        for k in (-1, 1):
            s.ridge([(x + k * 1.2, 105.4), (x + k * 1.7, 107.6)], .35, 1.2)
    signs(s, -58, 87.0, 58, 94.0, 3.4, -.9, 5)
    s.puff([(-5.6, -1), (5.6, -1), (5.3, 27), (-5.3, 27)], 0, 2.2, .7)                                 # door frame
    door = s.mask([(-3.4, -4), (3.4, -4), (3.2, 23), (-3.2, 23)]) > 0
    s.h = np.where(door, -26, s.h)
    niche = s.mask([(-5.4, 46), (5.4, 46), (5.2, 70), (-5.2, 70)]) > 0           # the falcon-headed sun god above the door
    s.h = np.where(niche, -7, s.h)
    s.barrel([(-2.2, 46), (2.2, 46), (2.4, 58), (3.1, 62), (-3.1, 62), (-2.4, 58)], -6, 4.6)
    s.ball(0, 64.2, 1.7, 1.9, -5, 4.6)
    s.ball(0, 67.4, 2.0, 2.0, -5, 2.2)
    if kings:
        k = king_h(ppf)
        for n, cx in enumerate(SEATS):
            i, j = int(round((cx - 16 - s.box[0]) * ppf)), int(round((s.box[3] - 73) * ppf))
            h = k.h.copy()
            if broken and n == 1:
                line = 31.0 + 1.5 * np.sin(k.x * .34 + 1) + .5 * rock_noise(1, k.w, (1, 14), 9)
                h = np.where(k.y > line, -99, h)
                scar = np.clip(1.25 - (k.x / 11.) ** 2 - ((k.y - 44) / 17.) ** 2 + .35 * rock_noise(k.n, k.w, (7, 4), 7), 0, 1)
                h = np.where(scar > .02, np.maximum(h, 3.4 * np.sqrt(scar) + 1.1 * rock_noise(k.n, k.w, (12, 6), 3) * scar - 1.4), h).astype(np.float32)
            a, b = max(0, i), max(0, j)
            part = s.h[b:j + k.n, a:i + k.w]
            np.maximum(part, h[b - j:b - j + part.shape[0], a - i:a - i + part.shape[1]] + 1.5, out=part)
    if broken:                                                                # his head has lain at his feet for ages
        s.ball(-21, 1, 6.2, 5.4, 30, 7, 2.6)
        s.ball(-11.6, .4, 4.2, 3.6, 31, 5, 2.6)
        s.ridge([(-25, 2), (-18, 4.4)], .5, -.9)


@kept
def temple(broken=1, wild=1):
    s = Slab(-90, -4, 90, 140, 9)
    front(s, bool(broken), wild=bool(wild))
    return s.lit(sun=(-.36, .60, .72), low=.5, seed=5, grain=.09, reach=46, soft=1.3, lift=1.06)


@kept
def head():
    """The same face, close enough to climb on."""
    s = Slab(-12.5, 28, 12.5, 63, 46)
    body(s, small=False)
    headdress(s)
    face_on(s)
    beard(s)
    return s.lit(low=.5, seed=2, grain=.05, lift=1.12)


@kept
def side_king():
    """The king from the side, looking left at the river. His back touches the cliff at x = 0."""
    s = Slab(-31, -1, 2, 74, 16)
    s.puff([(-29.5, 0), (0, 0), (0, 4), (-29.5, 4)], 0, 12, .4)
    s.puff([(-3.4, 4), (1, 4), (1, 63), (-3.0, 63)], 0, 4, .5)
    s.puff([(-17, 4), (-1, 4), (-1, 25), (-17, 25)], 0, 8, .5)
    for n in range(3):
        s.ridge([(-15.6, 7 + 6 * n), (-4.5, 7 + 6 * n)], .16, -.4)
    s.barrel([(-24.6, 7), (-18.6, 7), (-17.6, 15), (-17.4, 23), (-25.0, 23), (-25.4, 15)], 4, 6.5)
    s.puff(curve([(-28.8, 4), (-28.9, 5.4), (-25.0, 8.2), (-19.0, 8.6), (-18.0, 4)], 6), 6, 4.6, 1.8)
    s.puff(curve([(-25.8, 21.0), (-26.0, 26.4), (-23.4, 28.4), (-14, 29.2), (-4, 29.4), (-3, 22), (-14, 20.6)], 8), 4, 7, 3.6)
    s.puff(curve([(-14.8, 41), (-13.6, 45.6), (-10, 48.2), (-5, 48.4), (-2.6, 45), (-2.4, 36), (-3, 27), (-12.4, 27), (-12.6, 33), (-14.0, 37.6)], 8), 2, 7, 4.2)
    s.barrel([(-11.2, 31), (-6.0, 31), (-5.4, 38), (-5.8, 46), (-11.0, 46), (-11.6, 38)], 6, 4.4)
    s.ball(-8.4, 45.2, 3.1, 2.9, 6, 4.6)
    s.puff(curve([(-10.6, 34.0), (-7.4, 31.2), (-8.6, 29.4), (-16, 28.8), (-24.4, 27.6), (-25.4, 29.0), (-20, 31.4)], 8), 7.5, 4.2, 1.9)
    face = curve([(-14.3, 58.6), (-14.7, 56.6), (-14.2, 55.2), (-15.2, 53.6), (-16.5, 52.2), (-15.2, 51.5), (-15.0, 51.1), (-15.8, 50.5), (-15.1, 50.0), (-15.6, 49.4), (-14.9, 48.9), (-15.2, 47.8), (-14.2, 46.8), (-11.8, 46.6), (-7.4, 48.6), (-6.6, 54), (-8, 59)], 5)
    s.puff(face, 2, 7.4, 3.6)
    s.puff(curve([(-14.6, 59.8), (-12.0, 60.6), (-6, 60.2), (-3.0, 56), (-1.6, 48.4), (-3.2, 45.8), (-7.4, 45.4), (-9.6, 47.4), (-9.2, 51), (-9.8, 54.6), (-11.4, 57.2), (-14.4, 57.8)], 6), 4, 6.4, 2.2)
    for n in range(9):
        s.ridge([(-9.4 + .3 * n, 58.6 - 1.4 * n), (-2.2, 57.0 - 1.35 * n)], .2, -.4)
    s.puff(curve([(-10.2, 54.8), (-8.4, 55.2), (-7.8, 53.6), (-8.6, 51.4), (-9.8, 51.6)], 6), 9, 1.8, .5)
    s.puff(curve([(-14.0, 55.0), (-12.8, 55.5), (-11.4, 54.9), (-12.6, 54.4)], 6), 8.6, .8, .4)
    s.ridge(curve([(-14.3, 56.4), (-12.8, 56.9), (-10.8, 56.2)], 6, False), .22, .4)
    s.ridge([(-15.4, 50.0), (-13.4, 50.2)], .12, -.6)
    s.barrel([(-15.0, 47.4), (-12.6, 47.0), (-13.6, 40.4), (-16.6, 40.8)], 5, 2.4)
    s.barrel(curve([(-13.6, 65), (-13.4, 69), (-11.6, 71.8), (-9.2, 72.6), (-6.8, 71.8), (-5.0, 69), (-4.8, 65)], 6), 2, 6)
    s.barrel([(-14.4, 59.6), (-3.8, 59.6), (-2.6, 66.8), (-15.4, 66.8)], 3, 7)
    s.barrel(curve([(-14.4, 60), (-16.6, 60.6), (-16.4, 63.4), (-15.6, 64.4), (-14.6, 63.0)], 5), 5, 2)
    return s.lit(sun=(-.62, .66, .42), low=.4, seed=9)


FLOOR = [(0., 10., 0., 22.), (10., 74., 0., 27.), (74., 82., 0., 15.), (82., 122., 1.2, 21.), (122., 130., 1.2, 13.), (130., 152., 2., 17.), (152., 160., 2., 12.), (160., 192., 2.6, 15.6)]


@kept
def rooms():
    """Two hundred feet of rooms behind the door, seen from the side. The near half is cut away."""
    s = Slab(-1, -5, 200, 34, 9)
    for x0, x1, y0, y1 in FLOOR:                                              # a shell of rock, three feet thick
        s.puff([(x0 - 3 if x0 else 0, y0 - 3), (x1 + 3, y0 - 3), (x1 + 3, y1 + 3), (x0 - 3 if x0 else 0, y1 + 3)], 5, .1, .05)
    for x0, x1, y0, y1 in FLOOR:
        m = s.mask([(x0, y0), (x1, y0), (x1, y1), (x0, y1)]) > 0
        s.h = np.where(m, -2, s.h).astype(np.float32)
    signs(s, 11, 17, 73, 25, 2.4, -.5, 3)
    signs(s, 84, 12, 120, 19.6, 2.2, -.5, 4)
    signs(s, 131, 9, 151, 15.6, 2.0, -.5, 5)
    for x in (18.5, 33.5, 48.5, 63.5):                                         # the king again, eight times, as a pillar
        s.puff([(x - 3.6, 0), (x + 3.6, 0), (x + 3.6, 27), (x - 3.6, 27)], -2, 3.4, .2)
        s.barrel([(x - 1.9, .8), (x + 1.9, .8), (x + 1.7, 10), (x + 2.7, 16.2), (x - 2.7, 16.2), (x - 1.7, 10)], 1.6, 2.6)
        s.puff([(x - 2.3, 0), (x + 2.3, 0), (x + 2.2, 1.6), (x - 2.2, 1.6)], 1.6, 4, .5)
        s.ridge([(x, 1.2), (x, 10)], .18, -.6)
        for k in (-1, 1):
            s.ridge([(x + k * 2.2, 11.6), (x - k * 1.2, 14.6)], .5, .7)
        s.barrel([(x - 2.2, 15.4), (x + 2.2, 15.4), (x + 1.7, 20.4), (x - 1.7, 20.4)], 1.4, 1.8)
        s.ball(x, 18.3, 1.35, 1.8, 2.2, 2.6)
        s.barrel([(x - .45, 14.2), (x + .45, 14.2), (x + .4, 16.8), (x - .4, 16.8)], 3.6, 1.2)
        s.barrel([(x - 1.6, 20.2), (x + 1.6, 20.2), (x + 1.9, 22.4), (x + 1.0, 25.2), (x - 1.0, 25.2), (x - 1.9, 22.4)], 1.2, 2.2)
    for x in (92.5, 111.5):
        s.puff([(x - 3, 1.2), (x + 3, 1.2), (x + 3, 21), (x - 3, 21)], -2, 3.4, .2)
        signs(s, x - 2.4, 5, x + 2.4, 18, 2.4, -.4, int(x))
    s.puff([(168, 2.6), (172, 2.6), (172, 6.2), (168, 6.2)], -1, 4, .4)         # altar
    return s.lit(sun=(-.25, .55, .80), stone='#e9ac66', low=.35, seed=12, grain=.05, reach=16, lift=.98)


def cliff_line(x):
    """Top of the old mountain above the temple, seen from the side."""
    return np.interp(x, [-2, 0, 4, 6, 18, 44, 92, 150, 235, 420], [104, 104, 104, 112, 134, 152, 166, 171, 163, 150])


@kept
def mountain(new=0):
    """The cliff cut open like a cake: layers of sandstone. The new one is loose rock on a hollow dome."""
    s = Slab(-1, -205, 300, 182, 4.6)
    n = rock_noise(s.n, s.w, (22, 16), 5, 4)
    if new:
        s.h = np.where(s.y < cliff_line(s.x) - 26 + 2.4 * n, 5 + 1.2 * n, -99).astype(np.float32)
        r = np.random.default_rng(4)
        for x, y, q in r.random((900, 3)):                                      # rock fill
            s.ball(300 * x, 160 * y, 1.5 + 3.4 * q, 1.2 + 2.4 * q, 3.4, 1.6 + 2 * q, 2.6)
        s.h = np.where(s.y < cliff_line(s.x) - 26 + 2.4 * n, s.h, -99)
        s.h = np.where(s.y < 0, 5 + .8 * n, s.h)
        s.h = np.where((((s.x - 96) / 104) ** 2 + (np.maximum(0, s.y) / 88) ** 2 < 1) & (s.y > -.5), -99, s.h).astype(np.float32)
        s.h = np.where((s.x < 5) & (s.y > 0), -99, s.h).astype(np.float32)
    else:
        s.h = np.where(s.y < cliff_line(s.x) + 1.4 * n, 5 + .9 * n, -99).astype(np.float32)
    beds = np.full((s.n, s.w), .94, np.float32)
    for k, y in enumerate((-178, -152, -131, -106, -86, -62, -40, -22, -7, 44, 58, 79, 97, 118, 139)):
        if new and y > 0:
            continue
        wave = lambda x: y + 2.6 * np.sin(x * .021 + k) + 1.1 * np.sin(x * .07 + 2 * k)
        s.ridge([(x, wave(x)) for x in range(-1, 301, 6)], .35 + .2 * (k % 3), -.9 if k % 2 else -.5)
        beds = np.where(s.y > wave(s.x), (1.10, .88, 1.0, .82, 1.06)[k % 5], beds)
    if new:
        beds = np.where((s.y > 0) | (s.x < 0), np.float32(1.0), beds)
    return s.lit(beds=cv2.GaussianBlur(beds.astype(np.float32), (0, 0), 1.2), sun=(-.5, .6, .62), stone='#d98f52', dark='#5a2c4a', seed=7, grain=.12, reach=8, bands=2.6, lift=.98, soft=1.2)


@kept
def dunes(k=0):
    """Hills of sand far away and near."""
    s = Slab(-130, -40, 130, 34, 6)
    r = np.random.default_rng(20 + k)
    for n in range(5):
        base, h = 20 - 13 * n, 9 - n
        crest = base + h * (.6 * np.sin(s.x[0] * (.021 + .008 * n) + r.random() * 6) + .4 * np.sin(s.x[0] * (.052 + .012 * n) + r.random() * 6))
        d = crest[None] - s.y
        side = 4 * np.sin(s.x * .05 + n * 2 + s.y * .04)
        s.h = np.where(d > 0, n * 7 + np.minimum(d, 26) * .55 + side * np.exp(-d / 14), s.h).astype(np.float32)
    s.h += .10 * np.sin(s.y * 2.6 + 2.2 * np.sin(s.x * .10) + 1.2 * np.sin(s.x * .31)) * (s.h > -50)          # ripples
    return s.lit(sun=(-.55, .55, .62), stone='#f3cc86', dark='#8a4f63', seed=21 + k, grain=.03, reach=16, bands=.4, lift=1.02, soft=1.4)


GODS = (-45., -15., 15., 45.)


@kept
def gods(lit=0):
    """The last room: Ptah, Amun, the king and the sun god, side by side."""
    s = Slab(-66, -4, 66, 84, 9)
    s.puff([(-66, -4), (66, -4), (66, 84), (-66, 84)], -3, .1, .05)
    s.puff([(-64, -4), (64, -4), (64, 3.8), (-64, 3.8)], 0, 28, .6)
    for n, cx in enumerate(GODS):
        body(s, cx, small=False)
        if n == 0:
            s.ball(cx, 53, 5.3, 7.2, 8.5, 6.6, 2.2)
            face_on(s, cx)
            beard(s, cx)
        elif n == 1:
            headdress(s, cx, crown=False)
            face_on(s, cx)
            beard(s, cx)
            s.barrel([(cx - 4.6, 60), (cx + 4.6, 60), (cx + 4.9, 65), (cx - 4.9, 65)], 7, 6)
            for k in (-1, 1):
                s.barrel(curve([(cx + k * .3, 64), (cx + k * 4.0, 64), (cx + k * 4.3, 74), (cx + k * 2.6, 81.5), (cx + k * .3, 79)], 6), 6, 4)
        elif n == 2:
            headdress(s, cx, crown=False)
            face_on(s, cx)
            beard(s, cx)
            s.puff(curve([(cx - 5.8, 59), (cx - 6.6, 63), (cx - 5.0, 68), (cx - 1.4, 71.4), (cx + 3.0, 70.6), (cx + 6.2, 66), (cx + 6.0, 59)], 8), 8, 6, 4)
            s.barrel([(cx - .8, 58.6), (cx + .8, 58.6), (cx + 1.0, 63.2), (cx - 1.0, 63.2)], 14, 2)
        else:                                                                 # falcon under the sun
            headdress(s, cx, crown=False)
            s.ball(cx, 53.4, 5.2, 6.2, 9, 7)
            for k in (-1, 1):
                s.ball(cx + k * 3.0, 54.6, 1.0, 1.0, 14, 1.4)
                s.ridge(curve([(cx + k * 2.2, 53.4), (cx + k * 3.0, 51), (cx + k * 3.6, 49)], 6, False), .35, -.6)
            s.puff(curve([(cx - 1.5, 54), (cx + 1.5, 54), (cx + .9, 50.4), (cx, 48.6), (cx - .9, 50.4)], 6), 15, 3, 1.2)
            s.ball(cx, 69, 8.0, 8.0, 5, 5)
            s.ridge([(cx, 60), (cx, 65)], .8, 1.4)
    worn = rock_noise(s.n, s.w, (22, 32), 31, 4)
    s.h += np.minimum(0, worn - .1) * 1.0
    return s.lit(sun=(-.16, .30, .94) if lit else (-.5, .7, .5), stone='#f0b264', low=.4, seed=14, grain=.11, reach=20, lift=1.12 if lit else .8)


@kept
def empty():
    """What stays behind: a hole in the cliff, cut in steps."""
    s = Slab(-90, -30, 90, 140, 6)
    front(s, kings=False, top=112)
    for n, cx in enumerate(SEATS):
        for y0, y1, z, w in ((-2, 9, 24, 13), (9, 24, 13, 12.4), (24, 38, 6, 11), (38, 52, 3, 9.6)):
            s.puff([(cx - w, y0), (cx + w, y0), (cx + w, y1), (cx - w, y1)], z - 1.5, 1.5, .5)
    for y in range(6, 104, 14):                                                # marks of the saws
        s.ridge([(-58, y), (58, y)], .3, -.9)
        for x in range(-52 + (y // 14 % 2) * 6, 58, 13):
            s.ridge([(x, y), (x, y + 14)], .26, -.8)
    s.h = np.where(s.y < 2 + 3 * rock_noise(1, s.w, (1, 12), 3), np.maximum(s.h, 26 + 3 * rock_noise(s.n, s.w, (24, 26), 4)), s.h).astype(np.float32)
    return s.lit(sun=(-.2, .8, .55), low=.4, seed=15, grain=.1, reach=40)


@kept
def torso():
    """The king without his head."""
    a = king().levels[0].copy()
    x = -16 + (np.arange(a.shape[1]) + .5) / 20
    y = 74 - (np.arange(a.shape[0]) + .5) / 20
    a[(y[:, None] > 46.6) & (np.abs(x)[None] < 10.7)] = 0
    return piece_of(a, king().box, 20)


@kept
def raw(k=0):
    """A sawn block from behind and beside the face: flat, with marks of the saw."""
    s = Slab(-11.2, -7.4, 11.2, 7.4, 24)
    s.puff([(-10.9, -7.1), (10.9, -7.1), (10.9, 7.1), (-10.9, 7.1)], 0, 1, .25)
    for n, y in enumerate(np.linspace(-6.6, 6.6, 34)):
        s.ridge([(-10.8, y), (10.8, y + .25 * math.sin(n))], .08, -.16)
    return s.lit(low=.3, seed=17, grain=.05, stone='#e2a55e')


@kept
def grains():
    """Sandstone from very near, in inches."""
    s = Slab(-6, -8, 12, 8, 60)
    n = rock_noise(s.n, s.w, (60, 68), 41, 3)
    s.h = (.10 * n + .16 * rock_noise(s.n, s.w, (6, 7), 42, 3)).astype(np.float32)
    return s.lit(sun=(-.6, .5, .62), stone='#eab36c', seed=43, grain=.012, reach=1.5, bands=1.4, soft=.7)


@kept
def rubble():
    """The wall against the river: tipped rock and sand, 82 feet high."""
    s = Slab(-90, -50, 90, 44, 6)
    s.puff([(-14, 37), (14, 37), (84, -50), (-84, -50)], 0, 3, 6)
    r = np.random.default_rng(8)
    for x, y, q in r.random((900, 3)):
        y = -50 + 88 * y
        half = 14 + (37 - y) * .80
        s.ball((2 * x - 1) * half, y, 1.0 + 2.2 * q, .8 + 1.7 * q, 1.5, 1.2 + 1.6 * q, 2.6)
    edge = 14 + (37 - s.y) * .82
    s.h = np.where((np.abs(s.x) < edge) & (s.y < 37.6), s.h, -99).astype(np.float32)
    return s.lit(sun=(-.5, .7, .5), stone='#c98c50', dark='#4a2a44', seed=9, grain=.10, reach=8, low=.3)


@kept
def sand():
    """A filled slope of sand, seen from the front."""
    s = Slab(-90, -100, 90, 10, 7)
    s.h = (.16 * np.sin(s.y * 1.7 + 2.0 * np.sin(s.x * .09) + 1.4 * np.sin(s.x * .23 + s.y * .1)) + 1.6 * rock_noise(s.n, s.w, (4, 6), 51, 3) + .05 * s.y).astype(np.float32)
    return s.lit(sun=(-.5, .55, .66), stone='#f4cf8c', dark='#8a4f63', seed=52, grain=.05, reach=6, bands=.3, lift=.96)


RIVER = curve([(66, 200), (64, 172), (60, 150), (62, 132), (52, 114), (55, 96), (43, 80), (40, 62), (33, 48), (24, 34), (20, 16), (8, 0), (4, -30)], 12, False)
DAM = (60.5, 149.)


@functools.lru_cache(None)
def land():
    """Heights of the desert around the Nile, half a mile to the unit. Low ground fills first."""
    s = Slab(-10, -30, 110, 200, 6)
    m = np.full((s.n, s.w), 255, np.uint8)
    cv2.polylines(m, [s._dots(RIVER)], False, 0, 1, cv2.LINE_8, 4)
    d = cv2.distanceTransform(m, cv2.DIST_L2, 5) / s.ppf
    n = rock_noise(s.n, s.w, (13, 7), 61, 5)
    s.h = (np.minimum(d, 26) * .40 + 5.2 * np.abs(n) * np.clip(d / 6, .15, 1) - 1.1 * np.exp(-d / 5) * np.abs(n)).astype(np.float32)
    return s


@kept
def desert():
    s = land()
    return s.lit(sun=(-.6, .45, .60), stone='#efc27c', dark='#7a3f58', seed=62, grain=.03, reach=10, bands=.5, soft=1.2)


# --- putting stone on the picture ------------------------------------------------------------------
def put(f, art, x=0., y=0., turn=0., scale=1., pivot=(0, 0), a=1., tone=None, under=None, span=None, flip=False):
    """Like f.art, but only the pixels it touches are worked on. under(x) hides what is higher, span=(x0, x1) what is outside."""
    if a <= 0:
        return
    z = f.z * scale
    level = 0
    while level < len(art.levels) - 1 and z <= art.ppf / 2 ** (level + 1):
        level += 1
    src, q = art.levels[level], art.ppf / 2 ** level
    r, (x0, _, _, y1), e = math.radians(turn), art.box, -1 if flip else 1

    def go(u, v):
        wx, wy = e * (x0 + u / q - pivot[0]) * scale, (y1 - v / q - pivot[1]) * scale
        return f.px(x + wx * math.cos(r) - wy * math.sin(r), y + wx * math.sin(r) + wy * math.cos(r))
    h, w = src.shape[:2]
    c = np.float32([go(0, 0), go(w, 0), go(0, h), go(w, h)])
    i0, j0 = np.maximum(0, np.floor(c.min(0)).astype(int))
    i1, j1 = int(min(W, math.ceil(c[:, 0].max()))), int(min(H, math.ceil(c[:, 1].max())))
    if i1 - i0 < 2 or j1 - j0 < 2:
        return
    m = cv2.getAffineTransform(np.float32([[0, 0], [w, 0], [0, h]]), c[:3] - np.float32([i0, j0]))
    layer = cv2.warpAffine(src, m, (i1 - i0, j1 - j0), flags=cv2.INTER_LINEAR)
    if tone:
        layer = cv2.multiply(layer, (tone[2], tone[1], tone[0], 1.))
        layer[:, :, :3] = np.minimum(layer[:, :, :3], layer[:, :, 3:])
    if under or span:
        wx = f.cx + (np.arange(i0, i1) - W / 2) / f.z
        k = np.ones(layer.shape[:2], np.float32)
        if under:
            row = f.mid - (np.asarray(under(wx), np.float32) - f.cy) * f.z - j0
            k *= np.clip(np.arange(j1 - j0, dtype=np.float32)[:, None] - row[None], 0, 1)
        if span:
            k *= np.clip((wx - span[0]) * f.z / 3, 0, 1)[None] * np.clip((span[1] - wx) * f.z / 3, 0, 1)[None]
        layer = cv2.multiply(layer, cv2.merge([k.astype(np.float32)] * 4), dtype=cv2.CV_8U)
    if a < 1:
        layer = cv2.convertScaleAbs(layer, alpha=a)
    f._bake()
    part = f.img[j0:j1, i0:i1]
    f.img[j0:j1, i0:i1] = cv2.add(cv2.multiply(part, cv2.merge([255 - layer[:, :, 3]] * 3), scale=1 / 255), layer[:, :, :3])


@functools.lru_cache(None)
def cutout(name, x0, y0, x1, y1):
    """One sawn piece of a prepared stone."""
    art = globals()[name]()
    p, (a, _, _, b) = art.ppf, art.box
    part = art.levels[0][int((b - y1) * p):int((b - y0) * p), int((x0 - a) * p):int((x1 - a) * p)]
    return piece_of(part.copy(), (x0, y0, x1, y1), p)


FACE = (-10.6, 46.6, 10.6, 60.3)


def face_block(f, x, y, turn=0., scale=1., tone=None, slab=1., cables=None):
    """His face as one nineteen-ton block; (x, y) is its middle."""
    r = math.radians(turn)
    here = lambda u, v: (x + scale * (u * math.cos(r) - v * math.sin(r)), y + scale * (u * math.sin(r) + v * math.cos(r)))
    if cables:
        with f.world() as p:
            tackle(p, here, cables, scale)
    with f.world() as p:                                                      # its thickness, in shadow
        p.poly([here(-10.9, -7.1), here(10.9, -7.1), here(12.0, -8.5), here(-9.6, -8.5)], '#4a2238', slab)
        p.poly([here(10.9, -7.1), here(10.9, 7.1), here(12.0, 5.8), here(12.0, -8.5)], '#6a3444', slab)
    put(f, raw(), x, y, turn, scale, a=slab, tone=tone)
    put(f, cutout('head', *FACE), x, y, turn, scale, pivot=(0, 53.45), tone=tone)


def tackle(p, here, top, s=1.):
    """Steel bars in the stone, a yoke, and the cable up to the crane."""
    for u in (-7.6, -2.6, 2.6, 7.6):
        p.line([here(u, 6.6), here(u, 9.9)], '#3a2a30', .42 * s)
    p.line([here(-9.4, 10.0), here(9.4, 10.0)], '#2c2026', 1.35 * s)
    p.line([here(-9.4, 10.25), here(9.4, 10.25)], '#e2b23c', .55 * s)
    a, hook = here(0, 15.5), here(0, 16.6)
    for u in (-8.8, 8.8):
        p.line([here(u, 10.2), a], '#2c2026', .30 * s)
    p.disc(*hook, 1.15 * s, '#e2b23c', edge='#2c2026', ew=.25 * s)
    for d in (-.42, .42):
        p.line([(hook[0] + d * s, hook[1]), (top[0] + d * s, top[1])], '#2c2026', .20 * s)


def lattice(p, a, b, w, n, tone='#b5301c', light='#e8703c'):
    """A boom of steel bars between two points."""
    (x0, y0), (x1, y1) = a, b
    k = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / k * w / 2, (x1 - x0) / k * w / 2
    side = lambda u, s: (mix(x0, x1, u) + s * nx, mix(y0, y1, u) + s * ny)
    for q in range(n):
        u, v = q / n, (q + 1) / n
        p.line([side(u, -1), side(v, 1)] if q % 2 else [side(u, 1), side(v, -1)], tone, w * .09)
        p.line([side(v, -1), side(v, 1)], tone, w * .07)
    for s, c in ((-1, tone), (1, light)):
        p.line([side(0, s), side(1, s)], c, w * .15)


TOPS = [('#f6ecd9', '#d9c9ae', '#fdf8ec', True), ('#3f7fa8', '#2b4a63', '#e8b83a', False), ('#d9b98a', '#6a4a35', '#f1e2c2', False), ('#e9d9bd', '#b9a68a', '#b5301c', True), ('#7aa0a8', '#4a3a40', '#fdf8ec', False)]


def man(p, x, y, n=0, face=1, step=0., arms=((-70, -60), (-100, -110)), h=5.8, lean=0., sit=False, a=1.):
    """One of the workers: robe or shirt, turban or helmet."""
    top, legs, hat, robe = TOPS[n % len(TOPS)]
    figure(p, x, y, h, top=top, legs=legs, skin=SKIN, hair=hat, face=face, lean=lean, step=step, arms=arms, coat=robe, sit=sit, a=a)


def pull(t, side=1):
    """Arms on a saw or a rope, going back and forth."""
    k = math.sin(t * 7)
    return ((-24 + 16 * k, 4 - 10 * k), (-34 + 16 * k, 0 - 10 * k)), 5 * k * side


def noon(f, ground=0., span=150., hi='#1f7fc4', mid='#5cb6e6', lo='#fdebc0'):
    f.sky([(ground, lo), (ground + span * .09, '#dcebdc'), (ground + span * .36, mid), (ground + span * 1.3, hi)])


def kites(p, t, x, y, s, n=4, tone='#5a2a2a'):
    """Birds of prey, turning in the hot air."""
    for k in range(n):
        u = t * .5 + k * 1.9
        a, b, w = x + s * 7 * math.cos(u) + k * s * 3, y + s * 2.4 * math.sin(u) + k * s * 1.6, .5 + .35 * math.sin(t * 5 + k)
        p.line(curve([(a - s * 1.5, b + s * w), (a - s * .6, b + s * .55), (a, b), (a + s * .6, b + s * .55), (a + s * 1.5, b + s * w)], 5, False), tone, s * .22)


def shimmer(f, y0, y1, amp=3.):
    """Hot air above the ground moves the picture a little, row by row."""
    f._bake()
    j0, j1 = int(cl(f.px(0, y1)[1], 0, H)), int(cl(f.px(0, y0)[1], 0, H))
    if j1 - j0 < 4:
        return
    rows = np.arange(j0, j1, dtype=np.float32)
    k = np.sin(np.pi * (rows - j0) / (j1 - j0))
    off = amp * k * (np.sin(rows * .11 + f.t * 6) + .6 * np.sin(rows * .27 - f.t * 9))
    mx = np.arange(W, dtype=np.float32)[None] + off[:, None]
    f.img[j0:j1] = cv2.remap(f.img[j0:j1].copy(), mx, np.repeat((rows - j0)[:, None], W, 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)


def tide(f, level, x0=None, x1=None, bottom=None, a=.72, top='#36bdb2', deep='#053945', depth=110., wave=.8, line=True):
    """Water in front of things or cut through: waves on top, darker below."""
    lo, hi = f.cx - W / 2 / f.z - 2, f.cx + W / 2 / f.z + 2
    x0, x1 = max(lo, x0 if x0 is not None else lo), min(hi, x1 if x1 is not None else hi)
    bottom = f.cy - (H - f.mid) / f.z - 2 if bottom is None else bottom
    if x1 <= x0 or level <= bottom:
        return
    xs = np.linspace(x0, x1, 46)
    ys = level + wave * (np.sin(xs * 1.9 / wave ** .3 * .12 + f.t * 2.1) + .5 * np.sin(xs * .31 / wave ** .3 - f.t * 2.9))
    with f.world() as p:
        p.poly(list(zip(xs, ys)) + [(x1, bottom), (x0, bottom)], p.shade(0, level, 0, level - depth, [(0, top, a), (.35, '#13847f', min(1, a + .08)), (1, deep, min(1, a + .2))]))
        if line:
            p.line(list(zip(xs, ys)), '#eafff5', max(.25, 3.2 / f.z), .95)
            p.line([(x, y - 5 / f.z) for x, y in zip(xs, ys)], '#8fe6d8', max(.2, 2.4 / f.z), .6)


def glints(f, level, bottom, n=26, seed=1, tone='#bff5e6', a=.35):
    """Sunlight that moves on the water."""
    r = np.random.default_rng(seed)
    lo, w = f.cx - W / 2 / f.z, W / f.z
    with f.world() as p:
        for u, v, q in r.random((n, 3)):
            y = level + (bottom - level) * v ** 1.2
            x = lo + ((u * w + f.t * (2 + 5 * q) * 6 / f.z) % (w * 1.1)) - w * .05
            k = (18 + 60 * q * (.4 + v)) / f.z
            p.line([(x - k, y), (x + k, y + .3 * k * .1)], tone, (2.5 + 3.5 * v) / f.z, a * (.5 + .5 * math.sin(f.t * 3 + 9 * u)))


@kept
def stamp(k=0):
    """A postage stamp for the rescue: the king on one flat colour."""
    ink = ('#b5301c', '#1a7f8f', '#d98a1c', '#4a3a78', '#2f7a4a', '#8a3a5a')[k]
    small = king().levels[1]
    def paint(p):
        p.box(-3.4, -4.4, 3.4, 4.4, '#fff8e8')
        p.box(-2.95, -3.95, 2.95, 3.95, ink)
        p.poly([(-2.95, -3.95), (2.95, -3.95), (2.95, -1.6), (.8, -2.5), (-1.4, -1.8), (-2.95, -2.6)], '#fff1d2', .55)
        for n in range(8):
            a = math.pi * n / 7
            p.line([(-1.5 + .9 * math.cos(a), 2.4 + .9 * math.sin(a)), (-1.5 + 1.5 * math.cos(a), 2.4 + 1.5 * math.sin(a))], '#fff1d2', .12)
        p.disc(-1.5, 2.4, .7, '#fff1d2')
        p.c.save()
        p.c.translate(1.9, 2.6)
        p.c.scale(1, -1)
        p.c.select_font_face('Alfa Slab One')
        p.c.set_font_size(1.5)
        p.c.move_to(-p.c.text_extents(('10', '25', '5', '15', '30', '8')[k])[4] / 2, .3)
        p.c.set_source_rgb(1, .95, .82)
        p.c.show_text(('10', '25', '5', '15', '30', '8')[k])
        p.c.restore()
    art = Art(-3.6, -4.6, 3.6, 4.6, 44, paint, grain=.02)
    a = art.levels[0].copy()
    e, hole = 44, .19 * 44                                                     # perforation
    for n in range(12):
        for q in ((.2 + n * .618, 0), (.2 + n * .618, 8.8)):
            cv2.circle(a, (int((q[0] + .2) * e), int((q[1] + .2) * e)), int(hole), (0, 0, 0, 0), -1)
    for n in range(15):
        for q in ((0, .1 + n * .614), (6.8, .1 + n * .614)):
            cv2.circle(a, (int((q[0] + .2) * e), int((q[1] + .2) * e)), int(hole), (0, 0, 0, 0), -1)
    h = int(6.1 * e)
    w = int(h * small.shape[1] / small.shape[0])
    s_ = cv2.resize(small, (w, h), interpolation=cv2.INTER_AREA)
    y0, x0 = int((4.6 + 3.3) * e) - h, int((3.6 - .55) * e) - w // 2
    grey = cv2.cvtColor(s_[:, :, :3], cv2.COLOR_BGR2GRAY)[..., None] / 255.
    dark = np.array(mix_hex(ink, '#1c0f14', .5)[::-1]) * 255
    lit = dark * (1 - grey) + np.array([210, 241, 255]) * grey
    al = s_[:, :, 3:] / 255.
    part = a[y0:y0 + h, x0:x0 + w]
    part[:, :, :3] = part[:, :, :3] * (1 - al) + lit * al
    return piece_of(a, art.box, 44)


@kept
def desk():
    def paint(p):
        r = np.random.default_rng(5)
        for n in range(9):
            v = .95 + .08 * r.random()
            y = -24 + n * 5.6
            p.box(-14, y, 14, y + 5.6, (.72 * v, .42 * v, .26 * v))
            for q in range(6):
                a = y + .5 + .9 * q
                p.line(curve([(-14, a), (-5, a + .3 * r.normal()), (5, a + .3 * r.normal()), (14, a)], 8, False), '#7a3f26', .06, .6)
            p.line([(-14, y), (14, y)], '#4a2018', .10)
        p.poly([(-14, 26), (4, 26), (14, 6), (14, -8), (-14, 14)], '#ffe2a0', .20)            # window light
    return Art(-14, -24, 14, 26, 40, paint, grain=.05)


KX, SY, CZ = .16, .46, .86


def P(x, y, z=0.):
    return x + KX * y, SY * y + CZ * z


@functools.lru_cache(None)
def pieces():
    """Which part of the temple lies where: (x, y, w, d, h, part of the king or None, number)."""
    r = np.random.default_rng(33)
    bits = [(-10.6, 46.6, 10.6, 60.3), (-8.6, 23, -1.6, 28.6), (1.6, 23, 8.6, 28.6), (-6.8, 59.5, 6.8, 67.5), (-13, 38, -5, 46.4), (5, 38, 13, 46.4), (-7.8, 4, -1.8, 9.5), (1.8, 4, 7.8, 9.5),
            (-5, 66.5, 5, 73), (-4.6, 38.6, 4.6, 46), (-13.6, 0, -3, 4), (-7, 28.5, 7, 36)]
    out, n = [], 0
    for row in range(43):
        for c in range(-8, 14):
            if c in (-5, 0, 5, 10):                                                    # lanes for the trucks
                continue
            w, h = 8.5 + 2.6 * r.random(), 6.0 + 3 * r.random()
            bit = bits[n % len(bits)] if r.random() < .42 else None
            if bit:
                k = min(10.6 / (bit[2] - bit[0]), 8.6 / (bit[3] - bit[1]))
                w, h = (bit[2] - bit[0]) * k, (bit[3] - bit[1]) * k
            out.append((c * 13.5 + 1.2 * r.random(), row * 15 + 1.5 * r.random(), w, 5.5, h, bit, f"{'ABCDEFGH'[n % 8]}{1 + n * 7 % 97}"))
            n += 1
    return out


def number(p, text, x, y, size, tone='#b5201a'):
    c = p.c
    c.save()
    c.translate(x, y)
    c.scale(1, -1)
    c.select_font_face('Alfa Slab One')
    c.set_font_size(size)
    c.move_to(-c.text_extents(text)[4] / 2, 0)
    c.set_source_rgba(*mix_hex(tone, tone, 0), .92)
    c.show_text(text)
    c.restore()


@kept
def yard():
    """The parking lot for a temple: every block has its number."""
    ppf = 7
    x0, y0, x1, y1 = -20, -14, 200, 300
    ground = sand().levels[0][:, :, :]
    w, h = int((x1 - x0) * ppf), int((y1 - y0) * ppf)
    base = np.tile(cv2.resize(ground, (w // 2 + 1, h // 4 + 1)), (4, 2, 1))[:h, :w].copy()
    base[:, :, 3] = 255
    surface = C.ImageSurface.create_for_data(memoryview(np.ascontiguousarray(base).reshape(-1)), C.FORMAT_ARGB32, w, h, w * 4)
    c = C.Context(surface)
    c.scale(ppf, -ppf)
    c.translate(-x0, -y1)
    from kit.cut import Pen
    p = Pen(c)
    for lane in (-5, 0, 5, 10):
        q = [P(lane * 13.5 - 1.5, -30), P(lane * 13.5 + 11, -30), P(lane * 13.5 + 11, 680), P(lane * 13.5 - 1.5, 680)]
        p.poly(q, '#cf9c62', .8)
        for d in (2.5, 7):
            p.line([P(lane * 13.5 + d, -30), P(lane * 13.5 + d, 680)], '#a87448', .8, .5)
    for x, y, a, d, z, bit, name in sorted(pieces(), key=lambda q: -q[1]):
        p.poly([P(x, y), P(x + a, y), P(x + a + 4.6, y - 2.6), P(x + 4.4, y - 3.2)], VIOLET, .55)
        p.poly([P(x + a, y), P(x + a, y + d), P(x + a + 3, y + d - 2), P(x + a + 4.6, y - 2.6)], VIOLET, .55)
        p.poly([P(x + a, y), P(x + a, y + d), P(x + a, y + d, z), P(x + a, y, z)], '#a8663e', edge='#5a2a30', ew=.12)
        p.poly([P(x, y, z), P(x + a, y, z), P(x + a, y + d, z), P(x, y + d, z)], '#ffdf9e', edge='#a86a40', ew=.12)
        m = P(x, y)
        p.box(m[0], m[1], m[0] + a, m[1] + CZ * z, p.shade(0, m[1] + CZ * z, 0, m[1], [(0, '#f3c27e'), (1, '#d99a58')]), edge='#7a4028', ew=.12)
        t = P(x + a * .5, y + d * .5, z)
        if m[0] > x1 or m[0] + a < x0 or m[1] > y1:
            continue
        if bit:
            surface.flush()
            art = cutout('king' if bit[1] != 46.6 else 'head', *bit)
            i0, i1 = int((m[0] - x0) * ppf), int((m[0] + a - x0) * ppf)
            j0, j1 = int((y1 - m[1] - CZ * z) * ppf), int((y1 - m[1]) * ppf)
            s_ = cv2.resize(art.levels[0], (i1 - i0, j1 - j0), interpolation=cv2.INTER_AREA)
            data = np.frombuffer(surface.get_data(), np.uint8).reshape(h, w, 4)
            a0, b0 = max(0, i0), max(0, j0)
            part = data[b0:min(h, j1), a0:min(w, i1)]
            s_ = s_[b0 - j0:b0 - j0 + part.shape[0], a0 - i0:a0 - i0 + part.shape[1]]
            part[:] = (part * (1 - s_[:, :, 3:] / 255.) + s_).clip(0, 255).astype(np.uint8)
            surface.mark_dirty()
            number(p, name, t[0], t[1] - 1.0, 2.7)
        else:
            number(p, name, m[0] + a / 2, m[1] + CZ * z * .5 - 1.3, 3.5)
    surface.flush()
    return piece_of(np.frombuffer(surface.get_data(), np.uint8).reshape(h, w, 4).copy(), (x0, y0, x1, y1), ppf)



# === the story
HEAD = dict(colour=RUST)


def big(f, i, text, y, size, delay=.05, until=None, sub=None, colour=RUST):
    f.big(i, text, y, size, colour, sub, delay, until)


def note(f, text, wx, wy, size=50, colour=(1, .945, .82), a=1., align='c', dx=0., dy=0.):
    """A small label at a place in the picture: light letters get a dark edge, dark letters a light one."""
    if f.clean or a <= 0:
        return
    sx, sy = f.px(wx, wy)
    f.s.text(text, sx + dx, sy + dy, size, colour, a, align=align, edge=(.20, .07, .08) if sum(colour) > 1.35 else (1, .945, .82), outline=.17, shadow=False)


def dust(f, x, y, n, wide, size, a=.35, seed=1, rise=-9, rate=.8, tone='#f3d59c'):
    f.puffs(x, y, n, rise, wide, size, tone, a, rate, seed=seed, grow=2.6)


def steps(x):
    """The cliff behind the king, already taken down in blocks."""
    return np.interp(np.floor((x + 60) / 11.5), np.arange(12), [51, 51, 46, 46, 39.5, 39.5, 39.5, 46, 46, 51, 57, 57])


# 0 ---------------------------------------------------------------------------------------------------
def sawn(f, u, cover=False):
    """The king in pieces. u runs from 0 up while the face climbs."""
    noon(f, 30, 130)
    with f.world() as p:
        p.lamp(-26, 104, 60, '#fffbe6', .9)
        kites(p, f.t, 17, 92, 1.0, 3)
    put(f, empty(), 0, -4, scale=.98, under=steps, tone=(1.0, .95, .92))
    f.puffs(0, 40, 12, 14, 90, 9, '#fbe3b4', .16, .14, seed=4)
    with f.world() as p:
        for x, y, n, fc in ((-20.5, 46, 0, 1), (20.6, 46, 1, -1)):
            man(p, x, y + .1, n, fc, arms=((70 + 8 * math.sin(f.t * 5 + n), 84), (100, 96)))
    put(f, torso(), 0, 0)
    with f.world() as p:                                                      # the fresh cut through his neck
        cut = curve([(-10.4, 46.7), (-9.6, 48.7), (-4, 49.4), (4, 49.4), (9.6, 48.7), (10.4, 46.7), (4, 45.9), (-4, 45.9)], 8)
        p.poly(cut, p.shade(-10, 0, 10, 0, [(0, '#ffe2a6'), (1, '#e9b571')]), edge='#7a4028', ew=.16)
        with p.clip(cut):
            for y in np.arange(46, 49.4, .42):
                p.line([(-10, y), (10, y + .1)], '#c98c4e', .08, .7)
        for y in (38.5, 31, 24.5, 18, 11):                                     # the next cuts are marked
            p.line([(-12.4, y), (12.4, y)], '#5a2018', .20, .85, dash=[1.1, .7])
        p.line([(0, 24.5), (0, 4)], '#5a2018', .20, .85, dash=[1.1, .7])
        lattice(p, (31, 28), (3.0, 112), 3.4, 22)
        p.line([(26.5, 30), (4.2, 111)], '#2c2026', .16)
    sway = 3.0 * math.sin(f.t * 1.7 + .4) * (1 if not cover else .6)
    fx, fy = 1.6 + 1.3 * math.sin(f.t * 1.7 + .1), 68.0 if cover else 66.5 + 5.2 * eo(u)
    face_block(f, fx, fy, sway, cables=(3.0, 112))
    dust(f, fx, fy - 8, 26, 19, 1.5, .5 * (1 - .4 * u), 3, -16, .9)
    f.rain(150, 24, .20, '#c98c4e', fy - 8, 47, fx - 9, fx + 9, .9, seed=2)
    with f.world() as p:
        for x, n, fc in ((-8.0, 2, 1), (9.2, 3, -1)):                          # on his shoulders, on his knees
            arms, lean = pull(f.t + n)
            man(p, x + .2, 48.6 if n == 2 else 48.4, n, fc, arms=((60, 74), (104, 92)), lean=-4)
            p.line([(x + fc * 1.4, 52.4), (fx + (-9 if fc > 0 else 9), fy - 6.6)], '#5a3a2a', .14)
        man(p, -5.4, 27.9, 0, 1, step=.2 * math.sin(f.t * 3), arms=((80, 92), (-80, -84)))
        man(p, 5.6, 27.9, 4, -1, arms=((40, 60), (-60, -50)))
        for x in (-15.4, 15.4):                                                # scaffold
            for d in (-1.8, 1.8):
                p.line([(x + d, 0), (x + d, 47)], '#7a6a62', .38)
            for y in range(4, 48, 6):
                p.line([(x - 2.4, y), (x + 2.4, y)], '#b88a4a', .55)
                p.line([(x - 1.8, y), (x + 1.8, y + 6)], '#7a6a62', .18)
        man(p, -15.6, 16.3, 1, 1, step=.5 * math.sin(f.t * 6))
        man(p, 15.6, 22.3, 0, -1, step=.5 * math.sin(f.t * 6 + 2))
        man(p, 15.2, 10.3, 2, -1, arms=((20 + 20 * math.sin(f.t * 9), 0), (-60, -50)))


def s0(f, i):
    u = cl(f.t / 3)
    f.view(0, 54.5 + 1.2 * u, 20.6 + 1.1 * u + 1.0 * eo(f.t / .4))
    sawn(f, cl(f.t / 2.6))
    big(f, 0, 'SAWN APART', 300, 150, delay=-.6)


# 1 ---------------------------------------------------------------------------------------------------
def tenement(p, x, t):
    """Six floors in New York, sixty-six feet of them."""
    p.poly([(x + 26, 0), (x + 26, 66), (x + 34, 60), (x + 34, 0)], '#6a2a30')
    p.box(x, 0, x + 26, 66, p.shade(x, 0, x + 26, 0, [(0, '#c65a3a'), (1, '#a8432e')]))
    for y in np.arange(.8, 66, .8):
        p.line([(x, y), (x + 26, y)], '#8a3324', .09, .5)
    p.box(x - 1.2, 63.6, x + 27.2, 66, '#e6c79a', edge='#7a4a30', ew=.2)
    for k in range(9):
        p.box(x + .6 + 2.9 * k, 62.4, x + 1.8 + 2.9 * k, 63.6, '#cfa878')
    for n in range(6):
        y = 1.2 + 10.4 * n
        for k in range(3):
            a = x + 2.6 + 7.6 * k
            if n == 0 and k == 1:
                p.box(a, 0, a + 5, 8.4, '#3a5a4a', edge='#e6c79a', ew=.5)
                p.box(a + 1, 4.4, a + 4, 7.6, '#ffe2a0')
                continue
            p.box(a, y + 1.4, a + 4.6, y + 8, '#2b3a55', edge='#f0dcb4', ew=.55)
            p.box(a + .3, y + 4.6 if (n + k) % 3 else y + 2.6, a + 4.3, y + 7.7, '#f7e3b5' if (n * k) % 2 else '#9fb7cf')
            p.line([(a, y + 4.6), (a + 4.6, y + 4.6)], '#f0dcb4', .3)
            p.box(a - .5, y + .7, a + 5.1, y + 1.4, '#e6c79a')
    for n in range(1, 6):                                                    # fire escape
        y = 1.6 + 10.4 * n
        p.line([(x + 9, y), (x + 25, y)], '#1d1a22', .5)
        p.line([(x + 9, y + 3), (x + 25, y + 3)], '#1d1a22', .25)
        for a in np.arange(x + 9, x + 25.1, 1.6):
            p.line([(a, y), (a, y + 3)], '#1d1a22', .16)
        if n < 5:
            s = (x + 11, x + 21) if n % 2 else (x + 21, x + 11)
            p.line([(s[0], y), (s[1], y + 10.4)], '#1d1a22', .55)


def camel(p, t):
    """It has seen both the king and the taxi, and is not impressed."""
    c, k = '#b9834a', .5 * math.sin(t * 5)
    for x, q in ((-3.2, k), (-2.4, -k), (2.6, -k), (3.4, k)):
        p.line([(x, 4.4), (x + .8 * q, 2.2), (x + 1.2 * q, .1)], '#9a6838', .55)
    p.poly(curve([(-4.4, 4.6), (-3.6, 6.2), (-1.4, 6.8), (0, 8.8), (1.5, 6.8), (3.8, 6.0), (4.2, 4.6), (0, 3.7)], 8), c, edge='#6a4020', ew=.14)
    p.line(curve([(3.6, 5.4), (5.2, 5.0), (5.9, 6.6), (6.2, 8.6)], 8, False), c, .85)
    p.poly(curve([(5.8, 8.4), (6.4, 9.3), (7.6, 8.8), (8.2, 8.2), (6.8, 8.0)], 6), c, edge='#6a4020', ew=.12)
    p.poly([(-1.5, 6.4), (1.6, 6.4), (1.3, 4.4), (-1.2, 4.4)], '#c22a12', edge='#5a1a14', ew=.12)
    man(p, 0, 7.2, 0, 1, sit=True, h=5.4)


def taxi(p, x, y, s=1.):
    with p.at(x, y, 0, s):
        p.poly(curve([(-8, 1), (-8.2, 3.2), (-4.6, 3.7), (-3.0, 5.6), (2.6, 5.6), (4.4, 3.8), (8.0, 3.3), (8.2, 1)], 6), '#f5b81c', edge='#7a4a10', ew=.2)
        p.poly([(-3.7, 3.8), (-2.5, 5.2), (-.4, 5.2), (-.4, 3.8)], '#cfe6ee')
        p.poly([(.2, 3.8), (.2, 5.2), (2.3, 5.2), (3.6, 3.8)], '#cfe6ee')
        p.box(-1, 5.6, 1, 6.4, '#fff1c0', edge='#7a4a10', ew=.12)
        for k in range(18):
            p.box(-7 + .8 * k, 2.5 + .3 * (k % 2), -6.2 + .8 * k, 2.8 + .3 * (k % 2), '#2a1c18')
        for w in (-5, 5):
            p.disc(w, 1.1, 1.35, '#241a1e')
            p.disc(w, 1.1, .6, '#d9d2c4')


def s1(f, i):
    k = eo(f.since(1, .55) / .8)
    f.view(mix(-15.5, .5, k), mix(33, 28.5, k), mix(22, 16.2, k))
    noon(f, 0, 110)
    with f.world() as p:
        kites(p, f.t, -4, 78, 1.4, 3)
    put(f, dunes(1), 0, -8, scale=.8, tone=(1, .97, .96))
    shimmer(f, -4, 16, 3)
    put(f, sand(), 0, -8)
    with f.world() as p:                                                      # shadows straight below
        p.poly([(-29, 0), (-4, 0), (3, -3.4), (-23, -3.4)], VIOLET, .55)
    put(f, king(), -16, 0, scale=.905)
    with f.world() as p:
        man(p, -31.2, -1.4, 0, 1, step=.5 * math.sin(f.t * 6))
        man(p, -2.0, -2.0, 2, -1, arms=((70, 84), (-80, -80)))
        x = mix(64, 7, k)
        p.poly([(x, 0), (x + 34, 0), (x + 38, -3), (x + 4, -3)], VIOLET, .5)
        tenement(p, x, f.t)
        p.poly([(-60, -3.4), (200, -3.4), (200, -60), (-60, -60)], p.shade(0, -3, 0, -40, [(0, '#7a7683', k), (1, '#5a5666', k)]))      # a piece of street
        for q in range(-3, 10):
            p.box(-36 + q * 10, -14.2, -30 + q * 10, -13.4, '#f6e7c0', k)
        taxi(p, mix(80, 10, eo(f.since(1, 1.0) / 1.5)) + 1.2 * f.since(1), -22.4, 1.75)
        with p.at(mix(-90, -22, eo(f.since(1, 1.2) / 1.6)), -14.6, 0, 1.15):
            camel(p, f.t)
        man(p, x + 3.0, -2.2, 4, 1, step=.5 * math.sin(f.t * 7))
        m = f.k(1, 1.15, .45)
        for q in (0, 66 * m):
            p.line([(-34, q), (36, q)], RUST, .35, .9 * m, dash=[1.6, 1.1])
        p.line([(-32.6, 0), (-32.6, 66 * m)], RUST, .7, m)
    big(f, 1, '66 FEET', 235, 165, delay=1.1)


# 2 ---------------------------------------------------------------------------------------------------
def felucca(p, x, y, s, t, face=1):
    with p.at(x, y + .4 * s * math.sin(t * 1.6), 2.0 * math.sin(t * 1.3), s, sx=s * face):
        p.poly(curve([(-13, 3.4), (-10, .2), (8, -.2), (15, 4.4), (8, 2.6), (-6, 2.2)], 8), '#f7ead0', edge='#6a3a2a', ew=.35)
        p.poly(curve([(-13, 3.4), (-10, .2), (8, -.2), (15, 4.4), (8, 1.4), (-8, .9)], 8), '#b5301c')
        p.line([(1, 2), (1.6, 17)], '#5a3422', .6)
        p.line([(-9, 6), (9, 34)], '#5a3422', .5)
        p.poly(curve([(-8.8, 6.4), (1.5, 21), (8.8, 33.6), (8.4, 18), (7.4, 5.0), (0, 4.6)], 8), p.shade(-8, 0, 9, 0, [(0, '#fffaf0'), (.7, '#f4dfb8'), (1, '#d9b382')]), edge='#b98c5e', ew=.2)
        man(p, -6.4, 2.2, 0, 1, sit=True)
        man(p, 3.6, 2.2, 1, 1, sit=True, arms=((20, 40), (-40, -30)))


def palm(p, x, y, h, t, seed=0):
    top = (x + .10 * h, y + h)
    p.line(curve([(x, y), (x + .02 * h, y + .5 * h), top], 8, False), '#7a4a2e', .045 * h)
    for k in range(9):
        a = math.radians(-20 + 27 * k) + .05 * math.sin(t * 1.6 + k + seed)
        q = [top, (top[0] + .24 * h * math.cos(a), top[1] + .20 * h * math.sin(a) + .05 * h), (top[0] + .44 * h * math.cos(a), top[1] + .26 * h * math.sin(a) - .10 * h)]
        p.line(curve(q, 6, False), '#2f7a4a' if k % 2 else '#4b9a55', .050 * h)


def bank(f, t):
    """Sand, palms and the Nile in front of the cliff."""
    put(f, sand(), 0, -2, scale=1.35)
    with f.world() as p:
        for x, y, h in ((-74, -9, 26), (-66, -11, 20), (70, -10, 28), (79, -12, 22), (61, -13, 17)):
            p.poly([(x, y), (x + h * .5, y - 2), (x + h * .55, y - 3), (x, y - 1)], VIOLET, .45)
            palm(p, x, y, h, t, h)
    tide(f, -20, a=.96, depth=90, wave=.5, top='#35b9ae')
    glints(f, -23, -110, 34, 5)


def s2(f, i):
    k = eo(f.since(2, -.1) / 2.6)
    f.view(mix(17, 1, k), mix(46, 27, k), mix(17, 6.9, k))
    noon(f, 90, 150)
    with f.world() as p:
        p.lamp(-52, 148, 70, '#fffbe6', .95)
        p.disc(-52, 148, 8, '#fffdf2')
        kites(p, f.t, 34, 150, 2.2, 5)
    put(f, temple(), 0, 0)
    bank(f, f.t)
    with f.world() as p:
        for n in range(9):
            man(p, -30 + 8.3 * n + 1.5 * math.sin(f.t + n), -8.5 - (n * 5 % 4), n, 1 if n % 2 else -1, step=.4 * math.sin(f.t * 6 + n))
        felucca(p, -34 + 4.4 * f.since(2), -66, 1.45, f.t)
        felucca(p, 62 - 3.0 * f.since(2), -36, .62, f.t + 2, -1)
    big(f, 2, '3,000 YEARS OLD', 215, 116, delay=.25)


# 3 ---------------------------------------------------------------------------------------------------
def s3(f, i):
    u = cl(f.since(3, 1.5) / 2.7)
    f.view(47, mix(118, 86, ss(f.since(3, .8) / 2.6)), mix(12.6, 10.4, ss(f.since(3, .8) / 2.6)))
    f.img[:] = (124, 194, 239)
    put(f, desert())
    s = land()
    level = mix(.55, 6.9, ss(u))
    y = s.y
    south = np.clip((DAM[1] + .8 - y) * 1.5, 0, 1)
    wet = np.clip((level - s.h) * 1.9, 0, 1) * south + np.clip((.75 - s.h) * 2.2, 0, 1) * (1 - south)
    wet = np.maximum(wet, np.clip((.55 - s.h) * 2.2, 0, 1))
    deep = np.clip((level - s.h) / 5, 0, 1)[..., None]
    tone = (1 - deep) * np.float32([186, 196, 62]) + deep * np.float32([118, 104, 12])
    rim = np.exp(-((level - s.h - .20) / .22) ** 2)[..., None] * south[..., None]
    tone = tone * (1 - .7 * rim) + 235 * .7 * rim
    layer = np.dstack([tone * wet[..., None], wet * 255]).astype(np.uint8)
    quick = object.__new__(Art)
    quick.box, quick.ppf, quick.levels = s.box, s.ppf, [np.ascontiguousarray(layer)]
    put(f, quick)
    with f.world() as p:
        k = eo(f.since(3, .55) / .35)
        x, yd = DAM
        for q, tone_ in ((2.2, '#5a2a3a'), (0, '#fff3dc')):                      # the dam drops into the valley
            p.poly([(x - 16 * k, yd - 2.8 - q), (x + 16 * k, yd - 2.8 - q), (x + 13 * k, yd + 2.8 - q), (x - 13 * k, yd + 2.8 - q)], tone_, k)
        for q in range(9):
            p.line([(x - 12.4 * k + 3.1 * q * k, yd - 2.1), (x - 11.2 * k + 2.8 * q * k, yd + 2.1)], '#b98c6a', .4, k)
        ax, ay = 38.6, 55.5
        ring = (f.t * .9) % 1
        p.disc(ax, ay, 1.6 + 4 * ring, None, 1 - ring, edge=RUST, ew=.7)
        p.disc(ax, ay, 1.7, RUST, edge=CREAM, ew=.6)
        for n in range(5):                                                      # villages leave the shore
            p.disc((49, 44, 58, 36, 66)[n], (100, 76, 122, 40, 134)[n], .9, '#fff3dc', edge='#5a2a3a', ew=.3)
        cloud = [(12 + (f.t * 1.3 + 40 * n) % 110 - 12, (150, 60, 24)[n]) for n in range(3)]
        for cx, cy in cloud:
            for dx, dy, r in ((-4, 0, 3), (0, 1, 4.2), (4, 0, 3.2)):
                p.disc(cx + dx + 3, cy + dy - 6, r, VIOLET, .16)
                p.disc(cx + dx, cy + dy, r, '#ffffff', .82)
    f.burst(DAM[0], DAM[1], f.q[3][0] + .85, 40, 16, '#fff3dc', .5, .8, gravity=10, up=False)
    note(f, 'ASWAN HIGH DAM', DAM[0] - 6, DAM[1] + 7.5, 74, CREAM_, f.k(3, .75, .2))
    note(f, 'ABU SIMBEL', 41.5, 55.5, 66, CREAM_, f.k(3, .1, .2), align='l', dx=6, dy=22)


CREAM_ = (1, .945, .82)


# 4 ---------------------------------------------------------------------------------------------------
def s4(f, i):
    u = cl(f.since(4, -.1) / 1.95)
    f.view(17, mix(43, 47, u), mix(12.6, 13.6, u))
    noon(f, 80, 100)
    put(f, temple(), 0, 0)
    put(f, king(), 17, 0)
    put(f, sand(), 0, -3)
    level = mix(4, 90, ss(u) * .55 + .45 * u)
    tide(f, level, a=.60, depth=95, wave=1.1)
    with f.world() as p:                                                      # light falls through the surface
        for n in range(7):
            x = -30 + 15 * n + 5 * math.sin(f.t * .8 + n)
            p.poly([(x, level), (x + 4, level), (x - 7, level - 80), (x - 17, level - 80)], p.shade(0, level, 0, level - 80, [(0, '#d9fff0', .22), (1, '#d9fff0', 0)]))
        r = np.random.default_rng(3)
        for a, b, c in r.random((46, 3)):
            v = (b + f.t * (.25 + .3 * c)) % 1
            y = -14 + (level + 12) * v
            if y < level - 1:
                p.disc(17 + 64 * (a - .5) + math.sin(f.t * 3 + 9 * a), y, .25 + .7 * c, '#d9fff0', .5, edge='#ffffff', ew=.1)
        if level > 30:                                                          # fish where the crowd used to stand
            for n in range(9):
                x, y = 60 - (f.since(4) * 9 + 17 * n) % 92 + 0, 14 + 5.5 * (n % 4) + 2 * math.sin(f.t * 2 + n)
                k = .5 * math.sin(f.t * 12 + n)
                p.poly(curve([(x - 2.4, y), (x, y + .9), (x + 1.8, y + .1), (x + 3.2, y + .9 + k), (x + 3.2, y - .8 + k), (x + 1.8, y - .1), (x, y - .8)], 5), '#ffe0a0' if n % 3 else '#ff9a5a', min(1, (level - 30) / 10))
        felucca(p, -4 + 3 * f.since(4), level - 1.5, .62, f.t)


# 5 ---------------------------------------------------------------------------------------------------
def s5(f, i):
    u = f.since(5)
    f.view(0, mix(1.5, -.4, cl(u / 4)), mix(60, 55, cl(u / 4)))
    put(f, desk())
    with f.world() as p:
        with p.at(-.4, 1.4, -4):                                               # one typed page
            p.box(-6.2, -9.2, 7.0, 8.4, '#3a1c18', .35)
            p.box(-6.8, -8.6, 6.4, 9.0, '#fffaf0', edge='#cdb48c', ew=.05)
            p.box(-5.6, 5.6, -5.3, 7.9, RUST)
            for n in range(17):
                y = 4.4 - .72 * n
                k = cl((u - .05 * n) / .25)
                if n in (4, 10):
                    continue
                r = np.random.default_rng(n)
                x, end = -5.6, (5.0 if n not in (3, 9, 16) else 1.2)
                while x < -5.6 + (end + 5.6) * k:
                    w = r.uniform(.35, 1.3)
                    p.box(x, y, min(end, x + w), y + .26, '#4a3a3a', .85)
                    x += w + .22
            p.line(curve([(1.2, -7.6), (1.9, -6.4), (2.3, -7.7), (3.0, -6.9), (3.6, -7.5), (4.9, -7.0)], 8, False), '#1f3f8a', .13)
        with p.at(4.6, 5.9, 7):                                                # a snapshot, clipped on
            p.box(-3.4, -3.0, 3.6, 2.6, '#3a1c18', .35)
            p.box(-3.6, -2.8, 3.4, 2.8, '#ffffff', edge='#cdb48c', ew=.04)
    put(f, temple(), 4.6, 6.0, 7, scale=.050, pivot=(0, 52), span=(1.8, 7.4))
    with f.world() as p:
        p.line([(2.6, 8.9), (2.6, 7.5), (3.1, 7.5), (3.1, 8.5)], '#8a93a0', .12)
    note(f, 'MEMO', -4.9, 7.0, 92, (.56, .14, .07), 1, 'l')
    n_ = 30
    r = np.random.default_rng(12)
    spots = sorted(((a, b, c, d) for a, b, c, d in r.random((n_, 4))), key=lambda q: q[2])
    for n, (a, b, c, d) in enumerate(spots):                                  # stamps rain on the desk
        t0 = 1.55 + 1.7 * n / n_
        k = (u - t0) / .38
        if k <= 0:
            continue
        e = 1 - eo(k)
        x, y = -8.6 + 17.2 * ((n * .381 + .2) % 1), (-3.0 - 13.4 * b) if n % 4 else (2 + 9 * b)
        turn = 50 * (d - .5) + 90 * e * (1 if n % 2 else -1)
        if k > .6:
            with f.world() as p, p.at(x + .22, y - .28, turn):
                p.box(-3.2, -4.2, 3.2, 4.2, '#2a1014', .30)
        put(f, stamp(n % 6), x + 3 * e, y + 11 * e, turn, 1.0 + .55 * e)
    c = int(np.interp(u, [1.6, 3.3], [0, 50]))
    if u > 1.5:
        f.big(5, f'{c} COUNTRIES', 330, 128, RUST, delay=1.55)


# 6 ---------------------------------------------------------------------------------------------------
def bed(x):
    return np.interp(x, [-400, -190, -120, -60, -30, 0], [-50, -48, -40, -14, -4, -4])


def side_view(f, top=None, new=False, tone=None, drain=None, fill=None):
    """River on the left, king in the middle, rooms in the rock on the right. drain: where the dry tunnel begins, fill: sand in front of him."""
    put(f, side_king(), 0, 0, tone=tone)
    if fill:
        put(f, sand(), -60, 52, under=fill)
        put(f, side_king(), 0, 0, a=.42)
    put(f, mountain(), 0, 0, flip=True, under=bed, tone=tone, span=(-400, 0))
    if new:
        put(f, mountain(1), 0, 0, under=top, tone=tone)
    else:
        put(f, mountain(), 0, 0, under=top, tone=tone)
    if drain is not None:                                                                 # a tunnel keeps the ground dry
        with f.world() as p:
            lo, hi = drain, 214
            p.box(lo, -76, hi, -62, '#2a1230', edge='#7a4038', ew=.8, r=2)
            for x in range(int(lo) + 8, 212, 24):
                p.lamp(x, -65, 15, '#ffd27a', .75)
                p.disc(x, -64, .9, '#fff3c4')
                p.box(x + 11, -76, x + 12.2, -62, '#7a5a4a')
            xs = np.linspace(lo + 1, hi - 1, 60)
            p.poly([(x, -73.2 + .35 * math.sin(x * .5 + f.t * 6)) for x in xs] + [(hi - 1, -75.6), (lo + 1, -75.6)], TEAL, .95)
            for n in range(5):
                man(p, 208 - (n * 46 + f.t * 7) % (202 - lo), -73.6, n, -1, step=.6 * math.sin(f.t * 7 + n), h=7.4, arms=((-30, 10), (-60, -30)))
            for n in range(26):                                                # drops find their way down
                v = (f.t * .5 + n * .381) % 1
                p.disc(lo + 6 + n * (200 - lo) / 26, -8 - 54 * v, .7, '#7fe0d4', .9 * math.sin(math.pi * v))
    put(f, rooms(), 0, 0, tone=tone)


def pump(p, x, y, t):
    p.box(x - 4, y, x + 4, y + 4, '#e2a51c', edge='#5a3a10', ew=.3, r=.6)
    p.disc(x - 1, y + 2, 1.5, '#5a3a10')
    a = t * 9
    p.line([(x - 1, y + 2), (x - 1 + 1.3 * math.cos(a), y + 2 + 1.3 * math.sin(a))], '#fff1d2', .4)
    p.box(x + 2, y + 4, x + 3, y + 6.4, '#5a3a3a')


def tipper(p, x, y, t, tip=0., s=1., face=1, tone='#c23a22'):
    """A dump truck, 24 feet long."""
    with p.at(x, y, 0, s, sx=s * face):
        p.box(-12, 2.4, 11, 3.8, '#3a2a30')
        with p.at(-11, 4, 42 * tip):
            p.poly([(0, 0), (14.5, 0), (15.5, 6), (-1.4, 6)], tone, edge='#5a1a14', ew=.25)
            for q in (3, 7, 11):
                p.line([(q, .3), (q, 5.8)], '#5a1a14', .3)
            if tip < .6:
                p.poly(curve([(0, 6), (4, 8.6), (8, 9.0), (12, 8.0), (14.6, 6)], 5), '#c98c50')
        p.poly([(4.6, 3.8), (4.6, 10.2), (9.4, 10.2), (11.2, 7.0), (11.6, 3.8)], '#f0e2c4', edge='#5a3a2a', ew=.25)
        p.poly([(6.6, 7.0), (6.6, 9.5), (9.0, 9.5), (10.2, 7.0)], '#8fc3d4')
        for w in (-8.5, -4.6, 8.0):
            p.disc(w, 2.0, 2.1, '#241a1e')
            p.disc(w, 2.0, .9, '#c9b89a')
            p.line([(w, 2), (w + 1.7 * math.cos(-t * 6), 2 + 1.7 * math.sin(-t * 6))], '#c9b89a', .3)


def s6(f, i):
    u = f.since(6)
    f.view(mix(-84, -68, cl(u / 3)), mix(40, 44, cl(u / 3)), mix(5.5, 5.2, cl(u / 3)))
    noon(f, 20, 190)
    with f.world() as p:
        p.lamp(-150, 150, 90, '#fffbe6', .9)
        kites(p, f.t, -60, 130, 2.6, 4)
    side_view(f, drain=-30)
    grow = ss(u / 1.5)
    wall = lambda x: -50 + 88 * grow + 3 * np.sin(x * .3) * (1 - grow)
    level = mix(-26, 24, ss(u / 2.6))
    if grow < 1:
        tide(f, min(level, -26 + 8 * u), x1=-31, bottom=-60, a=.9, depth=60)
    tide(f, level, x1=-92 if grow > .3 else -60, bottom=-60, a=.92, depth=80, wave=1.0)
    put(f, rubble(), -92, 0, under=wall)
    with f.world() as p:
        p.box(-93.4, -50, -90.6, -50 + 88 * grow, '#5a6a78', edge='#2c2a3a', ew=.3)                  # steel in its heart
        if grow > .9:
            y = 37.4
            tipper(p, -96 + 1.0 * math.sin(f.t), y, 0, .5 + .5 * math.sin(f.t * 1.7))
            man(p, -80, y, 1, -1, arms=((70, 80), (40, 60)), h=6.4)
        pump(p, -44, -6.0, f.t)                                                 # what seeps through is pumped back
        k = f.k(6, .9, .5)
        path = [(-41.5, .4), (-41.5, 12), (-66, 22), (-84, 40), (-110, 40), (-118, 32)]
        p.line(path, '#2c2026', 2.2, k)
        p.line(path, '#e8703c', 1.3, k)
        for n in range(3):
            man(p, (-34, -52, -22)[n], -4 if n else -4, n, -1 if n else 1, step=.4 * math.sin(f.t * 6 + n) if n else 0, arms=((-20, 20), (-60, -40)), h=6.2)
        for n in range(16):                                                    # drops in the sand under the wall
            v = (f.t * .35 + n * .137) % 1
            p.disc(-70 + 28 * v + 3 * math.sin(n * 3), -52 + (n % 5) * 6 + 30 * v, .8, '#5fd0c4', .9 * math.sin(math.pi * v))
    if grow > .8:
        f.rain(70, 40, .8, '#dffaf0', 34, level, -123, -115, .9, seed=5, slant=-.12)
    glints(f, level - 2, -44, 18, 7)
    note(f, 'RIVER', -138, level - 16, 70, CREAM_, f.k(6, .5, .3))
    big(f, 6, '1,200 FEET LONG', 230, 112, delay=.55)


# 7 ---------------------------------------------------------------------------------------------------
def boulder(p, x, y, r, turn, seed):
    q = np.random.default_rng(seed)
    pts = [(r * (.8 + .3 * q.random()) * math.cos(a), r * (.7 + .3 * q.random()) * math.sin(a)) for a in np.linspace(0, 6.28, 9)[:-1]]
    with p.at(x, y, turn):
        p.poly(pts, '#d99a58', edge='#5a2a3a', ew=.25)
        p.poly([(a * .72 - r * .12, b * .72 + r * .16) for a, b in pts], '#f3c27e', .8)


def dozer(p, x, y, t, s=1., face=1):
    with p.at(x, y, 0, s, sx=s * face):
        p.box(-8, 0, 7, 4.2, '#2c2026', r=2.1)
        for q in np.linspace(-6, 5, 5):
            p.disc(q, 2.1, 1.2, '#7a6a62')
        for q in range(9):
            a = -7 + (q * 1.7 + t * 4) % 14
            p.line([(a, 4.2), (a + .8, 4.2)], '#7a6a62', .5)
        p.box(-6, 4.2, 5.6, 8.0, '#f2b21c', edge='#7a4a10', ew=.25)
        p.box(-5.6, 8.0, .4, 13.2, '#f2b21c', edge='#7a4a10', ew=.25)
        p.box(-4.6, 8.8, -.6, 12.4, '#8fc3d4')
        p.box(-6.4, 13.2, 1.2, 14.0, '#c98a10')
        p.line([(2, 3), (9, 2.6)], '#7a4a10', 1.0)
        p.poly(curve([(9, 0), (10.4, 1.2), (9.9, 4), (10.6, 6.4), (9.2, 6.4), (8.6, 3)], 5), '#d9d2c4', edge='#5a4a40', ew=.25)


def s7(f, i):
    u = f.since(7)
    level = mix(-3, 49.5, ss(u / 2.2))
    f.view(12, mix(44, 60, ss(u / 2.4)), mix(11.5, 9.0, ss(u / 2.4)))
    noon(f, 100, 110)
    put(f, temple(), 0, 0)
    f.rain(420, 60, .55, '#ffe6ac', 112, level, 4, 30, .9, seed=2)
    f.rain(260, 60, .5, '#ffe6ac', 112, level, 36, 56, .9, seed=3)
    f.rain(260, 60, .5, '#ffe6ac', 112, level, -56, -34, .9, seed=4)
    top = lambda x: level + 3.2 * np.exp(-((x - 17) / 11) ** 2) + 2.4 * np.exp(-((x - 46) / 9) ** 2) + 2.4 * np.exp(-((x + 45) / 10) ** 2) + .5 * np.sin(x * .3) - .0005 * (x - 12) ** 2
    put(f, sand(), 0, level - 1, under=top)
    dust(f, 17, level + 4, 22, 60, 5, .35, 5, 12, .5)
    with f.world() as p:
        xs = np.linspace(-50, 74, 50)
        p.line([(x, float(top(x))) for x in xs], '#fff3cf', .5)
        for n in range(4):
            x, w = (-20, 2, 34, 58)[n], n
            y = float(top(x)) - .2
            if u > 1.2:
                man(p, x + math.sin(f.t + n), y - 5 * (n % 2) - 1.5, n, 1 if n % 2 else -1, step=.4 * math.sin(f.t * 6 + n), arms=((-30, 0), (-60, -40)))
        for n in range(3):                                                     # tracks and trucks on the ramp
            p.line([(-60, level - 24 - 19 * n), (80, level - 22 - 19 * n)], '#c99a58', .5, .6, dash=[3, 2])
        tipper(p, -26 + 7 * u, level - 23, f.t, 0, 1.0)
        tipper(p, 60 - 9 * u, level - 80, f.t, 0, 1.5, -1, '#1a7f8f')
        for n in range(9):                                                     # rock comes down, and the sand takes it
            t0 = 2.0 + .24 * n
            v = u - t0
            if v > 0:
                x0 = -8 + (n * 17) % 58
                fall = 128 - 60 * v * v
                rest = float(top(x0)) + 1.4
                boulder(p, x0 + 2 * v, max(rest, fall), 2.0 + 1.3 * (n % 3), -200 * min(v, 1.1) + 40 * n, n)
        dozer(p, 6 + 5 * math.sin(f.t * 1.4), 125.5, f.t, .95, -1 if math.cos(f.t * 1.4) < 0 else 1)
    big(f, 7, 'BURIED', 260, 170, delay=.45, colour=RUST)


# 8 ---------------------------------------------------------------------------------------------------
def s8(f, i):
    u = f.since(8)
    f.view(mix(66, 80, cl(u / 3)), mix(76, 64, cl(u / 3)), 5.1)
    noon(f, 60, 170)
    with f.world() as p:
        p.lamp(-20, 196, 90, '#fffbe6', .9)
    cuts = [168, 136, 104, 74, 46]
    v = cl((u - .05) / 1.6) * 4
    n, w = min(3, int(v)), v - min(3, int(v))
    lo = 34.
    roof = lambda x: np.interp(x, [-5, 6, 75, 78, 124, 127, 154, 157, 194, 200, 240], [30, 32, 32, 28, 28, 24, 24, 22, 22, 8, 6])
    front_ = 215 - 235 * ss(w)                                                  # one layer after the other goes, right to left
    top = lambda x: np.maximum(np.where(x > front_, cuts[n + 1], cuts[n]) + 1.6 * np.sin(x * .23) + .9 * np.sin(x * .71), roof(x)) if v < 4 else roof(x)
    if v >= 3:
        top = lambda x: np.where(x > front_, roof(x), np.maximum(cuts[3] + 1.6 * np.sin(x * .23), roof(x)))
    side_view(f, top, drain=8, fill=lambda x: np.where(x < .5, 50 + .62 * np.minimum(0, x + 14) + .5 * np.sin(x), -99))
    with f.world() as p:
        x = max(-6, front_)
        y = max(cuts[n + 1] if v < 3 else float(roof(x + 10)), float(roof(x + 10)))
        heap = [(x - 8, y), (x - 6, y + 9), (x - 1, y + 14), (x + 2, y + 4), (x + 2, y)]
        p.poly(curve(heap, 6), '#d99a58', edge='#5a2a3a', ew=.4)
        dozer(p, x + 14, y, f.t, 1.25, -1)
        dozer(p, min(212, x + 62), y + (0 if v < 3 else -1), f.t + 1, 1.05, -1)
        for q in range(12):
            t_ = (f.t * 1.1 + q / 12) % 1
            boulder(p, min(x, 2) - 6 - 26 * t_, y + 8 - 90 * t_ * t_ + (6 * math.sin(q)), 2.2 + (q % 3), 300 * t_, q) if y + 8 - 90 * t_ * t_ > 46 else None
        for q, x_ in enumerate((22, 41, 56, 100, 141)):                          # props inside while the weight changes
            fl = 0 if x_ < 74 else 1.2 if x_ < 124 else 2
            hh = 27 if x_ < 74 else 21 if x_ < 124 else 17
            p.line([(x_, fl), (x_, hh)], '#5a6a78', .8)
            p.line([(x_ - 2.4, hh - .4), (x_ + 2.4, hh - .4)], '#5a6a78', .8)
            man(p, x_ + 4, fl, q, 1 if q % 2 else -1, h=6.4, arms=((60, 80), (-60, -50)))
    f.puffs(front_, 90, 20, 20, 40, 14, '#f3d59c', .35, .6, seed=3)
    for x_, y_ in ((41, 22), (100, 16), (141, 13), (176, 11)):
        with f.world() as p:
            p.lamp(x_, y_, 20, '#ffd27a', .45)


# 9 ---------------------------------------------------------------------------------------------------
def s9(f, i):
    u = f.since(9)
    f.view(0, mix(50.6, 51.4, cl(u / 3)), mix(43.5, 46.5, eo(u / 3)))
    noon(f, 36, 60)
    put(f, empty(), 0, 0, tone=(.98, .94, .94))
    put(f, head())
    go = .9 * math.sin(f.t * 7)
    with f.world() as p:
        y = 46.45
        p.line([(-10.4, y), (10.4, y)], '#2a1014', .17)
        p.line([(-10.4, y - .13), (10.4, y - .13)], '#ffe9b8', .07)
        for x0, x1 in ((-14, -7.0), (7.0, 14)):                                   # planks on either side
            p.box(x0, 41.7, x1, 42.2, '#c98c4a', edge='#5a3422', ew=.08)
            p.box(x0, 41.5, x1, 41.72, '#7a4a2a')
            for x in np.linspace(x0 + .8, x1 - .8, 3):
                p.line([(x, 30), (x, 41.6)], '#8a7a70', .22)
            p.line([(x0, 41), (x1, 33)], '#8a7a70', .16)
        blade = [(-8.3 + go, y + .42), (8.3 + go, y + .42), (8.3 + go, y - .30)]
        teeth = [(8.3 + go - .28 * n, y - (.30 if n % 2 else -.02)) for n in range(60)]
        p.poly(blade + teeth + [(-8.3 + go, y - .30)], p.shade(0, y + .5, 0, y - .3, [(0, '#f4f7f7'), (1, '#8a98a2')]), edge='#3a3a48', ew=.05)
        for k in (-1, 1):
            p.line([(k * 8.5 + go, y - .3), (k * 8.7 + go, y + 1.0)], '#7a3a20', .34)
        k = math.sin(f.t * 7)
        man(p, -10.2 + .25 * go, 42.2, 0, 1, arms=((-14 + 10 * k, 8), (-26 + 10 * k, 12)), lean=5 * k + 4)
        man(p, 10.2 + .25 * go, 42.2, 1, -1, arms=((-14 - 10 * k, 8), (-26 - 10 * k, 12)), lean=-5 * k + 4)
        man(p, -12.8, 42.2, 2, 1, arms=((84, 92), (-80, -80)))
    f.rain(130, 11, .10, '#f7d08c', 46.2, 34, -8, 8, .95, seed=4)
    dust(f, 0, 46, 16, 15, .8, .35, 6, -7, .8)
    with f.world() as p:                                                       # a rope ladder up to his ear
        for x in (-7.0, -6.1):
            p.line([(x, 47), (x - .1, 62)], '#5a3a2a', .10)
        for q in np.arange(47.5, 62, .85):
            p.line([(-7.05, q), (-6.1, q)], '#8a5a34', .12)
        man(p, -6.5, 50.4 + .5 * math.sin(f.t * 2), 4, 1, step=.5, arms=((70 + 12 * math.sin(f.t * 4), 88), (96, 90)))
    big(f, 9, 'BY HAND', 255, 165, delay=.9)


# 10 --------------------------------------------------------------------------------------------------
def s10(f, i):
    """Inches now: how wide the saw may bite."""
    u = f.since(10)
    cx = mix(0, 4.6, ss((u - 1.75) / .7))
    f.view(cx, .4, mix(150, 158, cl(u / 3)))
    put(f, grains(), 0, 0)
    down = mix(1.5, -8.6, cl(u / 3.6))
    with f.world() as p:
        x0, x1 = -.16, .16                                                     # a third of an inch
        for a, b, y, tone in ((x0, x1, down, 1), (4.6 - .36, 4.6 + .36, -9, 0)):
            wob = [(.02 if tone else .09) * math.sin(q * (9 if tone else 5) + a) for q in range(40)]
            ys = np.linspace(9, y, 40)
            p.poly([(a + w, q) for w, q in zip(wob, ys)] + [(b - w * .7, q) for w, q in zip(wob[::-1], ys[::-1])], p.shade(a, 0, b, 0, [(0, '#2a1014'), (1, '#6a3038')]))
            p.line([(b - w * .7 + .03, q) for w, q in zip(wob, ys)], '#fff0c4', .05)
        go = 1.3 * math.sin(f.t * 8)
        teeth = [(.055 if q % 2 else .12, down + go * .0 + .26 * q) for q in range(44)]
        with p.at(0, .5 * math.sin(f.t * 9)):                                   # the thin hand saw
            p.poly([(-.075, 14)] + [(-.075, down)] + teeth, p.shade(-.1, 0, .12, 0, [(0, '#f8fafa'), (1, '#8a98a2')]), edge='#3a3a48', ew=.02)
        with p.at(4.6, 0):                                                       # the chain of a power saw
            for q in range(26):
                y = -9 + (q * .8 + f.t * 9) % 20
                p.box(-.14, y, .14, y + .55, '#4a4650', edge='#1c1418', ew=.03, r=.1)
                p.poly([(.14, y), (.34, y + .16), (.14, y + .42)] if q % 2 else [(-.14, y), (-.34, y + .16), (-.14, y + .42)], '#c9d0d4', edge='#1c1418', ew=.02)
        # a wooden ruler lies across
        p.box(-3.9, -3.55, 8.6, -2.35, '#3a1c18', .3)
        p.box(-4, -3.4, 8.5, -2.2, '#f0c46c', edge='#7a4a20', ew=.05)
        for q in range(0, 13 * 8):
            x = -4 + q / 8
            p.line([(x, -2.2), (x, -2.2 - (.50 if q % 8 == 0 else .34 if q % 4 == 0 else .2))], '#4a2414', .025)
        for a, b, col_ in ((x0, x1, TEAL), (4.6 - .36, 4.6 + .36, '#c22a12')):
            for q in (a, b):
                p.line([(q, 2.9), (q, 4.0)], col_, .07)
            p.line([(a - .9, 3.45), (a, 3.45)], col_, .09)
            p.line([(b, 3.45), (b + .9, 3.45)], col_, .09)
            for q, d in ((a, -1), (b, 1)):
                p.poly([(q, 3.45), (q + d * .26, 3.62), (q + d * .26, 3.28)], col_)
    f.rain(120, 9, .045, '#fbe0a4', down + 2, -9, -.5, .5, .95, seed=2, slant=.03)
    f.rain(200, 12, .06, '#fbe0a4', 9, -9, 3.6, 5.6, .95, seed=3, slant=.0)
    go_ = 1 - ss((u - 1.75) / .25)
    note(f, '1/3 INCH', 0, 4.7, 118, (.05, .40, .39), f.k(10, .35, .2) * go_)
    note(f, 'HAND SAW', 0, 2.05, 56, (.27, .09, .06), f.k(10, .55, .2) * go_)
    note(f, 'A SCAR', 4.6, 4.7, 122, (.76, .16, .07), f.k(10, 2.1, .2))
    note(f, 'POWER SAW', 4.6, 2.05, 56, (.27, .09, .06), f.k(10, 2.25, .2))


# 11 --------------------------------------------------------------------------------------------------
def loader(p, t, roll):
    """A low truck of the sixties; the deck is at 4.6, its middle at x = 0, it drives right."""
    p.box(-24, 3.4, 20, 4.6, '#3a4a5a', edge='#1c1a24', ew=.25)
    p.box(-24, 4.6, 13, 5.1, '#b98c50')
    p.poly([(15, 3.6), (15, 7.0), (21, 7.4), (21, 13.4), (28.6, 13.4), (30.6, 9.2), (33.4, 8.6), (33.8, 3.4)], '#1a7f8f', edge='#0d3a44', ew=.3)
    p.poly([(23.4, 9.4), (23.4, 12.5), (28.2, 12.5), (29.6, 9.4)], '#fbe9bf')
    p.disc(25.4, 10.6, 1.0, SKIN)
    p.box(24.4, 11.2, 26.4, 11.9, '#fdf8ec')
    p.box(33.0, 4.0, 34.4, 5.0, '#d9d2c4')
    p.disc(33.6, 6.8, .8, '#fff6c8', edge='#7a6a4a', ew=.2)
    for w in (-20, -15.4, -10.8, 17.4, 30):
        p.disc(w, 2.2, 2.35, '#241a1e')
        p.disc(w, 2.2, 1.1, '#c9b89a')
        for q in range(3):
            a = -roll / 2.2 + q * 2.1
            p.line([(w, 2.2), (w + 1.7 * math.cos(a), 2.2 + 1.7 * math.sin(a))], '#241a1e', .3)


def road_view(f, go, slope):
    """Desert beside the road; go is how far the truck has driven."""
    noon(f, -2, 100)
    with f.world() as p:
        p.lamp(-24, 76, 50, '#fffbe6', .9)
        kites(p, f.t, 14, 58, 1.3, 3)
    for k, (s, y, q) in enumerate(((1.0, 6, .25), (.8, -3, .55))):
        for n in (-1, 0, 1):
            put(f, dunes(k), ((-go * q) % (260 * s)) + 260 * s * n - 0, y, scale=s, tone=(1, .97, .97))
    shimmer(f, 2, 22, 3)
    for n in (-1, 0, 1):
        put(f, sand(), ((-go) % 180) + 180 * n, 1.5 + slope * 0, under=lambda x: 1.4 + slope * x)
    with f.world() as p:
        p.poly([(-60, -3.5 - 60 * slope), (60, -3.5 + 60 * slope), (60, .6 + 60 * slope), (-60, .6 - 60 * slope)], '#c08a5a', .75)
        for n in range(12):
            x = ((n * 13 - go) % 156) - 78
            p.line([(x, -1.5 + slope * x), (x + 5, -1.5 + slope * (x + 5))], '#e9c48a', .4)
            p.disc(((n * 23 - go) % 170) - 85, -9 - (n * 7 % 23) + slope * 10, .8 + .5 * (n % 3), '#a86a48', squash=.6)


def s11(f, i):
    u, t_land = f.since(11), 1.75
    d = cl((u - .1) / (t_land - .1))
    drop = mix(56, 12.3, ss(d))
    drive = max(0, u - t_land - .35)
    go = 7 * drive ** 1.8
    f.view(3.5, mix(28, 17, ss(u / 2.2)), mix(15.5, 17.0, ss(u / 2.6)))
    f.shake(6 * max(0, 1 - abs(u - t_land - .05) * 5))
    road_view(f, go, 0.)
    sag = -.5 * math.exp(-max(0, u - t_land) * 3) * math.cos(max(0, u - t_land) * 12) if u > t_land else 0
    with f.world() as p:
        p.poly([(-26, -.2), (36, -.2), (30, -2.2), (-22, -2.2)], VIOLET, .55)
        for n, (x, fc) in enumerate(((-29, 1), (18.5, -1))):
            arms, lean = pull(f.t + n)
            if u < t_land + .5:
                p.line([(x + fc * 1.6, 4.2), (-4 + (-9.5 if fc > 0 else 9.5), drop - 6)], '#5a3a2a', .16)
        with p.at(0, sag * .5):
            loader(p, f.t, go)
    lift = 0 if u > t_land + .5 else 1
    if u > t_land + .25:                                                       # the hook goes back up
        with f.world() as p:
            up = 60 * (u - t_land - .25) ** 1.5
            here = lambda a, b: (-4 + a, 12.3 + b + up)
            tackle(p, here, (-4, 160))
        face_block(f, -4, 12.3 + sag, .8 * math.sin(f.t * 9) * min(1, drive))
    else:
        face_block(f, -4, drop + sag, 2.2 * math.sin(f.t * 1.9) * (1 - d), cables=(-4, 160))
    with f.world() as p:
        for n, (x, fc) in enumerate(((-29, 1), (18.5, -1))):
            man(p, x - go * (1 if u > t_land else 0), -1.8, n, fc, step=.3 * math.sin(f.t * 5), arms=((70, 84), (50, 70)) if n else ((40, 60), (20, 50)))
        for x in (-13, 5):                                                      # chains across the load
            if drive > 0:
                p.line([(x, 5), (x + 2, 19.6)], '#2c2026', .3)
    if u > t_land:
        f.puffs(-4, 1, 26, 8, 56, 5, '#f3d59c', .6 * max(.25 * min(1, drive), 1 - (u - t_land) * 1.2), .8, seed=4)
        if drive > 0:
            f.puffs(-28, 2, 20, 9, 10, 4, '#f3d59c', .5, .9, drift=-26, seed=6)
    big(f, 11, '19 TONS', 250, 170, delay=t_land)


# 12 --------------------------------------------------------------------------------------------------
def small_truck(p, x, y, t, n):
    """Seen from above and in front, on its lane."""
    a, b = P(x, y)
    p.poly([(a, b), (a + 11, b), (a + 16, b - 2), (a + 5, b - 2.4)], VIOLET, .45)
    for q in (1.2, 8.6):
        p.box(a + q, b - .4, a + q + 1.8, b + 2.4, '#241a1e', r=.6)
    p.poly([(a, b + 1.6), (a + 11, b + 1.6), (a + 18, b + 11), (a + 7, b + 11)], '#8a6a4a', edge='#3a2a2a', ew=.2)
    m = (a + 5.6, b + 6)
    p.box(m[0], m[1], m[0] + 7.6, m[1] + 5.6, '#e9b06c', edge='#7a4028', ew=.15)
    p.poly([(m[0], m[1] + 5.6), (m[0] + 7.6, m[1] + 5.6), (m[0] + 9.2, m[1] + 7.6), (m[0] + 1.6, m[1] + 7.6)], '#ffdf9e', edge='#a86a40', ew=.15)
    number(p, 'CD'[n % 2] + str(12 + 9 * n), m[0] + 3.8, m[1] + 1.4, 3.0)
    p.box(a, b + .8, a + 11, b + 6.6, ('#1a7f8f', '#c23a22', '#e2a51c')[n % 3], edge='#2c2026', ew=.25, r=.8)
    p.box(a + 1.2, b + 3.4, a + 9.8, b + 6.0, '#fbe9bf')
    for q in (1.0, 8.8):
        p.disc(a + q + .6, b + 2.0, .7, '#fff6c8')


def s12(f, i):
    u = f.since(12)
    k = ss(u / 3.8)
    f.view(mix(72, 92, k), mix(108, 150, k), mix(12.0, 6.9, eo(u / 3.2)))
    f.img[:] = (124, 194, 239)
    put(f, yard())
    with f.world() as p:
        for n in range(14):
            lane = (0, 5, 10, -5)[n % 4]
            y = (n * 97 + (30 if lane in (0, 10) else -30) * f.t) % 560 + 10
            small_truck(p, lane * 13.5 - .6, y, f.t, n)
        for n in range(34):
            x, y = 13.5 * ((n * 5) % 18 - 4), 20 + (n * 53) % 540
            q = P(x + 10.8 + 1.5 * math.sin(f.t + n), y - 4)
            man(p, q[0], q[1], n, 1 if n % 2 else -1, step=.4 * math.sin(f.t * 6 + n), h=6, arms=((-20, 30), (-60, -40)))
        gx = 30 + 60 * ss(u / 3)                                                # gantry crane walks over the rows
        y = 300
        for a in (gx, gx + 34):
            for b in (0, 12):
                p.line([P(a, y + b), P(a, y + b, 26)], '#c23a22', 1.2)
        p.line([P(gx - 2, y + 6, 27), P(gx + 36, y + 6, 27)], '#c23a22', 2.6)
        p.line([P(gx - 2, y + 6, 27.8), P(gx + 36, y + 6, 27.8)], '#ff8a5c', .7)
        hx = gx + 17 + 9 * math.sin(f.t * .9)
        p.line([P(hx, y + 6, 26), P(hx, y + 6, 17)], '#2c2026', .5)
        m = P(hx - 4.5, y + 6, 9)
        p.box(m[0], m[1], m[0] + 9, m[1] + 6.4, '#f3c27e', edge='#7a4028', ew=.2)
        number(p, 'E44', m[0] + 4.5, m[1] + 1.8, 3.2)
    c = int(np.interp(u, [.1, 2.0], [0, 1000]) // 10 * 10)
    f.big(12, f'{c:,}' + ('+' if c >= 1000 else ''), 300, 230, RUST, delay=.02)


# 13 --------------------------------------------------------------------------------------------------
def s13(f, i):
    u = f.since(13)
    k = eo(u / 2.0)
    f.view(0, mix(56, 62, k), mix(10.5, 6.2, k))
    noon(f, -8, 170)
    with f.world() as p:
        p.lamp(70, 190, 90, '#fffbe6', .9)
        kites(p, f.t, -30, 150, 2.4, 4)
    put(f, dunes(1), -20, 2, scale=.9, tone=(1, .97, .97))
    shimmer(f, -2, 26, 3)
    with f.world() as p:
        g = f.k(13, 1.55, .7)                                                    # what is still missing
        hill = curve([(-150, -6), (-108, 48), (-80, 104), (-46, 132), (0, 146), (44, 136), (84, 104), (110, 50), (150, -6)], 14, False)
        p.poly(hill, '#c9762f', .22 * g)
        p.line(hill[:max(2, int(len(hill) * g))], RUST, 1.5, .95, dash=[5, 3.6])
        for a, b in ((-66, -92), (66, 92), (-40, -52), (40, 52)):                  # props, like a film set
            p.line([(a * .92, 78), (b, -4)], '#7a5a4a', 1.6)
            p.line([(a * .9, 42), (b * .92, -4)], '#7a5a4a', 1.2)
    put(f, temple(1, 0), 0, 0)
    put(f, sand(), 0, -4, scale=1.4)
    with f.world() as p:
        p.poly([(-64, -4), (64, -4), (76, -11), (-52, -11)], VIOLET, .45)
        for n in range(8):
            man(p, -44 + 13 * n + math.sin(f.t + n), -9.5 - (n * 7 % 6), n, 1 if n % 2 else -1, step=.3 * math.sin(f.t * 5 + n), h=6.2, arms=((80, 92), (-70, -70)) if n % 3 == 0 else ((-60, -40), (-80, -80)))
        x = mix(-120, -56, eo((u - 1.2) / 1.4))
        tipper(p, x, -34, f.t, ss((u - 2.4) / .7), 1.8)
        x = mix(130, 60, eo((u - 1.5) / 1.4))
        tipper(p, x, -52, f.t, ss((u - 2.7) / .7), 2.0, -1, '#1a7f8f')
        lattice(p, (92, -10), (52, 168), 5, 20)
        p.line([(52, 168), (52, 118)], '#2c2026', .8)
    big(f, 13, 'NO MOUNTAIN', 225, 135, delay=.35)


# 14 --------------------------------------------------------------------------------------------------
def s14(f, i):
    u = f.since(14)
    f.view(mix(80, 84, cl(u / 4)), mix(56, 70, ss(u / 3)), mix(5.5, 5.1, ss(u / 3)))
    noon(f, 0, 190)
    with f.world() as p:
        p.lamp(-10, 176, 80, '#fffbe6', .9)
        inside = ss((u - 1.0) / 1.2)
        hollow = [(96 + 100 * math.cos(a), 84 * math.sin(a)) for a in np.linspace(0, math.pi, 50)]
        p.poly(hollow, p.shade(0, 86, 0, 0, [(0, '#3a1c38', inside), (.6, '#5a2a3a', inside), (1, '#8a4a38', inside)]))
    fill = ss((u - 1.5) / 2.3)
    side_view(f, lambda x: np.where(x > 4, 1 + 162 * fill + 5 * np.sin(x * .12) * (1 - fill) + 18 * (1 - fill) * np.sin((x - 5) / 290 * 3.1), -1.5), new=True)
    with f.world() as p:
        k = ss((u - .15) / 1.5)                                                   # both arms of the dome grow and meet
        n = 26
        for q in range(n):
            a0, a1 = math.pi * q / n, math.pi * (q + 1) / n
            near = min(q, n - 1 - q) / (n / 2)
            if near < k:
                o = cl((k - near) * 9)
                ring = lambda a, rx, ry: (96 + rx * math.cos(a), ry * math.sin(a))
                p.poly([ring(a0, 100, 84), ring(a1, 100, 84), ring(a1, 107, 90.5), ring(a0, 107, 90.5)], '#e4dccb' if q % 2 else '#d3c9b6', o, edge='#6a5a5a', ew=.35)
        p.box(-1, -4, 5, 104 * k, '#d3c9b6', edge='#6a5a5a', ew=.3)                   # the wall behind the king
        for x_, h_ in ((20, 34), (176, 32)):
            p.lamp(x_, h_ + 6, 34, '#ffd27a', .55 * inside)
        p.lamp(96, 70, 62, '#ffd27a', .35 * inside)
        for x in range(14, 186, 9):                                               # a gallery along the roof of the rooms
            pass
        p.line([(8, 33.5), (188, 33.5)], '#8a93a0', .8, inside)
        for x in range(10, 188, 8):
            p.line([(x, 33.5), (x, 37)], '#8a93a0', .4, inside)
        p.line([(8, 37), (188, 37)], '#8a93a0', .5, inside)
        for q, x in enumerate((38, 92, 100, 150)):
            man(p, x + 3 * f.since(14) * (1 if q % 2 else -1), 33.8, q, 1 if q % 2 else -1, step=.6 * math.sin(f.t * 6 + q), h=6.6 * max(.01, inside))
        for q, x in enumerate((28, 57, 96, 142)):
            man(p, x, 0 if x < 74 else 1.2 if x < 124 else 2, q, -1, h=6)
        m = f.k(14, 2.4, .4)
        for d, q in ((-1, 0), (1, 1)):
            p.line([(96, 60), (96 + d * 97 * m, 60)], CREAM, 1.3, m)
            p.poly([(96 + d * 98 * m, 60), (96 + d * (98 * m - 5), 63), (96 + d * (98 * m - 5), 57)], CREAM, m)
        push = f.k(14, 2.2, .5)                                                    # where the weight goes: around the hollow, into the rock
        for side in (-1, 1):
            for q in range(9):
                v = (f.t * .35 + q / 9) % 1
                a = math.pi / 2 - side * (.12 + 1.45 * min(1, v / .72))
                x, y = 96 + 103.5 * math.cos(a), 87.5 * math.sin(a)
                an = math.degrees(math.atan2(-87.5 * math.cos(a), 103.5 * math.sin(a) * side)) if v < .72 else -90
                if v >= .72:
                    y = -8 - 64 * (v - .72) / .28
                with p.at(x, y, an):
                    p.poly([(3.6, 0), (-2.6, 3.4), (-1.0, 0), (-2.6, -3.4)], '#c22a12', push * math.sin(math.pi * v) ** .5, edge=CREAM, ew=.7)
        for q in range(3):
            tipper(p, (60, 118, 176)[q] + 4 * math.sin(f.t + q), 164 * fill - 4 + (0, 6, 4)[q], f.t, .5 + .5 * math.sin(f.t * 2 + q), .8, 1 if q % 2 else -1) if fill > .75 else None
    if .02 < fill < .98:
        f.rain(230, 90, 1.5, '#d99a58', 190, 40 + 100 * fill, 6, 215, .95, seed=6)
        f.puffs(100, 60 + 100 * fill, 22, 20, 200, 13, '#f3d59c', .35, .5, seed=7)
    note(f, '200 FEET', 96, 65.5, 104, CREAM_, f.k(14, 2.5, .25))
    note(f, '100,000 TONS OF ROCK', 96, -100, 68, CREAM_, f.k(14, 2.3, .3))
    big(f, 14, 'IT IS HOLLOW', 225, 135, delay=.1)


# 15 --------------------------------------------------------------------------------------------------
JOINTS = [[(-13.2, y), (13.2, y)] for y in (11, 18, 24.5, 31, 38.5, 46.6, 60.3, 67)] + [[(0, 4), (0, 24.5)], [(-4.5, 31), (-4.5, 46.6)], [(4.5, 31), (4.5, 46.6)], [(-10.6, 46.6), (-10.6, 60.3)], [(10.6, 46.6), (10.6, 60.3)]]


def s15(f, i):
    u = f.since(15)
    f.view(mix(-1.5, 0, cl(u / 4)), mix(50.5, 53.6, ss((u - 1.4) / 1.6)), mix(19.5, 27.5, ss((u - 1.2) / 2.6)))
    noon(f, 40, 90)
    put(f, empty(), 17, -4, scale=1.0, tone=(1.02, .97, .95))
    f.veil('#fbe7b8', .16)
    d = ss((u - .9) / 1.0)
    if d < 1:
        put(f, torso(), 0, 0)
        with f.world() as p:
            p.poly(curve([(-10.4, 46.7), (-9.6, 48.7), (-4, 49.4), (4, 49.4), (9.6, 48.7), (10.4, 46.7), (4, 45.9), (-4, 45.9)], 8), '#f3c27e', edge='#7a4028', ew=.16)
        face_block(f, 0, mix(76, 53.45, d), 1.6 * math.sin(f.t * 1.7) * (1 - d), cables=(0, 130), slab=1 - ss((d - .8) / .2))
        put(f, king(), 0, 0, under=None, a=ss((d - .86) / .14))
    else:
        put(f, king(), 0, 0)
    heal = u - 1.95
    with f.world() as p:
        for n, q in enumerate(JOINTS):                                            # the cuts close from below
            y = max(a[1] for a in q)
            if y > 47 and d < 1:
                continue
            k = 1 - ss((u - .5 - .035 * y) / .45) if y < 46 else 1 - ss((heal - .15 - .012 * (y - 46)) / .4)
            p.line(q, '#3a1c18', .24, k)
            p.line([(a, b - .16) for a, b in q], '#ffe9b8', .10, k)
        for x in (-17.4, 17.4):
            for e in (-2.0, 2.0):
                p.line([(x + e, 0), (x + e, 72)], '#7a6a62', .36)
            for y in range(4, 74, 6):
                p.line([(x - 2.6, y), (x + 2.6, y)], '#b88a4a', .5)
        for n, (x, y, fc) in enumerate(((-15.6, 46.3, 1), (15.6, 52.3, -1), (-15.6, 34.3, 1), (15.8, 40.3, -1), (-15.6, 58.3, 1))):
            w = math.sin(f.t * 8 + n)
            p.box(x - 3 if fc > 0 else x - 2.6, y - .5, x + 2.6 if fc > 0 else x + 3, y - .1, '#c98c4a')
            man(p, x + fc * 1.3, y, n, fc, arms=((10 + 24 * w, 14), (-50, -20)))
            hx = x + fc * 3.5
            p.poly([(hx, y + 4.6 + 1.0 * w), (hx + fc * 1.1, y + 4.9 + 1.0 * w), (hx + fc * 1.1, y + 4.3 + 1.0 * w)], '#d9dfe2', edge='#3a3a48', ew=.06)
    dust(f, 0, 47, 14, 20, 1.4, .3, 8, -10, .6)
    big(f, 15, 'NO SCARS', 250, 160, delay=2.2)


# 16, 17 ----------------------------------------------------------------------------------------------
DAWN = [(-60, '#ffcf8a'), (0, '#ffc27a'), (26, '#ff9a6a'), (70, '#d8707e'), (140, '#6a5490'), (260, '#2f3568')]


def beam_line(x):
    """The ray comes in low and goes slightly down."""
    return np.interp(x, [-400, 0, 192], [40, 11.5, 8.6])


def dawn_view(f, reach, rise):
    """The first light of the day, from the side. reach: how far it has come into the rock."""
    f.sky(DAWN)
    sx, sy = -186, mix(2, 46, rise)
    with f.world() as p:
        p.lamp(sx, sy, 190, '#fff0b8', .9)
        p.disc(sx, sy, 17, '#fffbe2')
        p.poly([(-420, -6), (-330, 18), (-280, 9), (-236, 15), (-190, 5), (-128, -6)], '#8a4a62', .9)      # far bank
        kites(p, f.t, -110, 92, 2.4, 5, '#3a2040')
    warm = (1.0, .82, .74)
    put(f, mountain(), 0, 0, flip=True, under=bed, tone=(.86, .66, .70), span=(-400, 0))
    tide(f, -7, x1=-42, bottom=-60, a=.96, top='#f0a06a', deep='#23425a', depth=52, wave=.7)
    with f.world() as p:
        for n in range(16):                                                      # the sun lies on the water
            w = (6 + 13 * ((n * 7) % 5) / 5) * (1 + .3 * math.sin(f.t * 4 + n))
            p.line([(sx + 20 + 6 * math.sin(n * 2.1) - w + n * 4, -8 - 1.7 * n), (sx + 20 + w + n * 4, -8 - 1.7 * n)], '#fff0b8', 1.0, .8)
        felucca(p, -106 + 1.5 * f.t % 40, -9.5, .8, f.t)
    put(f, mountain(), 0, 0, tone=(.60, .47, .58))
    put(f, rooms(), 0, 0, tone=(.36, .27, .36))
    put(f, side_king(), 0, 0, tone=warm)
    if reach > 0:                                                              # what the light touches
        y = lambda x: beam_line(x)
        half = 4.6
        x1 = min(reach, 188.6)
        put(f, rooms(), 0, 0, tone=(.98, .84, .66), span=(-1, x1), under=lambda x: beam_line(x) + half + .6, a=.92)
        put(f, rooms(), 0, 0, tone=(.42, .30, .36), span=(-1, x1), under=lambda x: beam_line(x) - half)
        put(f, mountain(), 0, 0, tone=(.60, .47, .58), span=(-1, x1), under=lambda x: np.interp(x, [0, 74, 82, 122, 130, 200], [-3, -3, -2, -2, -1, 0]))
        with f.world() as p:
            c = p.c
            c.save()
            c.set_operator(C.OPERATOR_ADD)
            pts = [(-260, y(-260) + 12), (0, y(0) + half), (x1, y(x1) + half * .95), (x1, y(x1) - half * .95), (0, y(0) - half), (-260, y(-260) - 12)]
            g = p.shade(-260, 0, 200, 0, [(0, '#ffdf9a', .05), (.55, '#ffc46a', .24), (1, '#ffc46a', .26)])
            p.poly(pts, g)
            p.lamp(x1, y(x1), 11, '#fff0b8', .42)
            c.restore()
            r = np.random.default_rng(5)
            for a, b, q in r.random((120, 3)):                                      # dust in the light
                x = (a * 200 + f.t * 2.4 * (q - .3)) % 200
                if x < x1:
                    p.disc(x, y(x) + (2 * b - 1) * half + .4 * math.sin(f.t * 2 + 9 * q), .10 + .16 * q, '#fff6d4', .9)


def small_gods(f, lit):
    """The four in the last room, side by side, seen from the door side."""
    with f.world() as p:
        p.lamp(182, 10, 16, '#ffd27a', .5 * lit)
    for n in range(4):
        tone = (1.05, .92, .74) if lit and n != 0 else (.40, .30, .36)
        put(f, side_king(), 190.4 - 3.1 * n * .55, 2.4 + .22 * n, scale=.135, tone=tuple(mix(a, b, 0 if n == 0 else lit) for a, b in zip((.42, .32, .38), tone)))


def s16(f, i):
    u = f.since(16)
    f.view(mix(-108, -100, ss(u / 3.0)), mix(40, 36, ss(u / 3)), mix(5.3, 5.5, ss(u / 3)))
    dawn_view(f, 0, ss((u + .3) / 2.2))
    f.bloom(.35, 215)
    big(f, 16, 'THE SUN', 270, 175, delay=1.35)


def s17(f, i):
    u = f.since(17)
    reach = mix(-2, 190, ss(u / 2.6))
    cx = max(8, min(172, reach - 14))
    f.view(mix(-60, cx, ss(u / .7)), mix(24, 11.5, ss(u / .9)), mix(6.6, 27, ss(u / 1.0)))
    dawn_view(f, reach, 1)
    small_gods(f, ss((reach - 180) / 9))
    with f.world() as p:
        for n, x in enumerate((26, 41, 88, 104, 139)):                              # a priest or two, for scale
            fl = 0 if x < 74 else 1.2 if x < 124 else 2
            man(p, x, fl, 0, 1, arms=((60, 80), (50, 74)) if n % 2 else ((-70, -60), (-90, -90)), h=5.6)
    f.bloom(.4, 210)
    big(f, 17, '200 FEET IN', 260, 145, delay=.4)
    if u > 1.9:
        note(f, 'THE LAST ROOM', 172, 21.5, 80, CREAM_, ss((u - 1.95) / .25))


# 18 --------------------------------------------------------------------------------------------------
PLAN = [(0, -16), (0, 16), (3, 16), (3, 4), (10, 4), (10, 27), (74, 27), (74, 4), (82, 4), (82, 18), (122, 18), (122, 4), (130, 4), (130, 14), (152, 14), (152, 4), (160, 4), (160, 9), (192, 9)]


def plan(p, x, y, turn, a=1., tone=CREAM, solid=True, s=1.):
    """The temple from above. The door looks along negative x, towards the sunrise."""
    pts = PLAN + [(u, -v) for u, v in PLAN[::-1]]
    with p.at(x, y, turn, s):
        if solid:
            with p.at(4, -6):
                p.poly(pts, VIOLET, .5 * a)
            p.poly(pts, tone, a, edge='#7a3a26', ew=2.4)
            for k in (-1, 1):
                for x_ in (18.5, 33.5, 48.5, 63.5):
                    p.box(x_ - 3, k * 8 - 3, x_ + 3, k * 8 + 3, '#c98c50', a)
                for x_ in (92.5, 111.5):
                    p.box(x_ - 3, k * 7 - 3, x_ + 3, k * 7 + 3, '#c98c50', a)
            for v in (-6, -2, 2, 6):
                p.disc(188, v, 1.7, RUST, a)
            for v in SEATS:
                p.box(-24, v - 10, 0, v + 10, '#e9b06c', a, edge='#7a3a26', ew=1.6)
        else:
            p.poly(pts, None, a, edge=tone, ew=2.6)
            for v in SEATS:
                p.box(-24, v - 10, 0, v + 10, None, a, edge=tone, ew=2.0)


def s18(f, i):
    u = f.since(18)
    cut = f.q[18][0] + (f.q[18][1] - f.q[18][0]) * .49
    if f.t < cut:                                                              # from the air: old place, new place, same direction
        f.view(0, 0, mix(1.08, 1.16, cl(u / 2.4)))
        f.img[:] = (124, 194, 239)
        put(f, desert(), -60, -640, scale=26, pivot=(52, 60), tone=(1.02, 1.0, 1.0))
        shore = lambda y: 60 + 70 * math.sin(y * .006 + 1) + 26 * math.sin(y * .021)
        with f.world() as p:
            ys = np.linspace(-1000, 900, 70)
            for d, tone, a in ((0, '#fff1d2', .9), (12, '#5fd0c4', 1), (60, '#1f9c97', 1), (150, '#0e6e73', 1)):
                p.poly([(shore(y) + d + 5 * math.sin(f.t * 1.4 + y * .03), y) for y in ys] + [(900, 900), (900, -1000)], tone, a)
        glints(f, 850, -880, 34, 9, a=.4)
        turn = 180 + 14
        k = ss((u - .35) / 1.3)
        old, new = (395, -205), (40, 330)
        x, y = mix(old[0], new[0], k), mix(old[1], new[1], k)
        with f.world() as p:
            plan(p, *old, turn, .9, '#bff5e6', False, 1.7)
            for q, a in ((old, 1), ((x, y), k)):                                    # the same ray, twice
                c_, s_ = math.cos(math.radians(turn)), math.sin(math.radians(turn))
                for w, al in ((26, .25), (10, .6)):
                    p.line([(q[0] - 26 * c_, q[1] - 26 * s_), (q[0] - 1500 * c_, q[1] - 1500 * s_)], '#ffe27a', w, al * a)
            lift = math.sin(math.pi * k)
            plan(p, x + 40 * lift, y - 60 * lift, turn, 0, s=1.7)
            with p.at(x + 34 * lift, y - 46 * lift, turn, 1.7):
                p.poly(PLAN + [(a, -b) for a, b in PLAN[::-1]], VIOLET, .35 * lift)
            plan(p, x, y, turn, 1, s=1.7 * (1 + .12 * lift))
        note(f, 'SAME DIRECTION', 0, 560, 92, CREAM_, f.k(18, .15, .2))
        f.arrow((330, -150), (60, 215), CREAM_, 14, f.k(18, 1.2, .3))
        note(f, '213 FT HIGHER', -440, -120, 60, CREAM_, f.k(18, 1.35, .2), align='l')
        note(f, '680 FT BACK', -440, -190, 60, CREAM_, f.k(18, 1.45, .2), align='l')
    else:                                                                      # opening day
        v = f.t - cut
        f.view(0, mix(40, 47, cl(v / 3)), mix(8.2, 7.4, eo(v / 2.4)))
        noon(f, 90, 150)
        with f.world() as p:
            p.lamp(-60, 150, 70, '#fffbe6', .95)
        put(f, temple(), 0, 0)
        put(f, sand(), 0, -3, scale=1.35)
        with f.world() as p:
            for n in range(22):                                                    # flags on a line, no country in particular
                x = -62 + 6 * n
                y = 118 + 5 * math.cos((n - 10.5) / 5.2) * -1
                w = .8 * math.sin(f.t * 7 + n)
                p.poly([(x, y), (x + 4.6, y - .4 + w * .4), (x + 4.4, y - 6 + w), (x + .2, y - 5.6)], ('#c22a12', '#fff1d2', '#1a7f8f', '#f2b21c')[n % 4], edge='#5a2a2a', ew=.15)
            p.line([(-64 + 3 * n, 118.3 - 5 * math.cos((n / 2 - 10.8) / 5.2)) for n in range(46)], '#5a2a2a', .3)
            r = np.random.default_rng(4)
            crowd = sorted(((x * 150 - 75, -9 - 46 * y ** 1.2, q) for x, y, q in r.random((170, 3))), key=lambda q: -q[1])
            for n, (x, y, q) in enumerate(crowd):
                hop = max(0, math.sin(f.t * 6 + 9 * q)) * .8
                s = 1 + (-9 - y) * .030
                man(p, x, y + hop, n, 1 if n % 2 else -1, h=5.8 * s, arms=((70 + 20 * math.sin(f.t * 8 + n), 88), (104, 92)) if q < .5 else ((-60, -40), (-80, -80)))
        for n in range(5):
            f.burst(-50 + 25 * n, 20 + 8 * (n % 2), cut + .1 + .22 * n, 46, 46, ('#c22a12', '#fff1d2', '#1a7f8f', '#f2b21c', '#fff1d2')[n], .7, 2.2, seed=n, gravity=26)
        big(f, 18, '1968', 260, 230, delay=cut - f.q[18][0] + .05)


# 19 --------------------------------------------------------------------------------------------------
def s19(f, i):
    u = f.since(19)
    k = ss((u - .1) / 1.6)
    f.view(0, mix(36, -86, k), mix(8.4, 7.2, k))
    noon(f, 0, 150)
    with f.world() as p:
        kites(p, f.t, 40, 108, 2, 4)
    put(f, temple(), 6, 14, scale=.62)
    with f.world() as p:
        p.poly([(-90, 0), (90, 0), (90, 13), (-90, 13)], '#e9c07c')
        for n in range(16):
            man(p, -52 + 7 * n, 8 - (n % 3), n, 1 if n % 2 else -1, h=3.8, step=.3 * math.sin(f.t * 5 + n))
        p.box(-90, -240, 90, 0, p.shade(0, 0, 0, -200, [(0, '#3cc2b4'), (.30, '#178f8b'), (.7, '#0a5560'), (1, '#04303c')]))
    put(f, empty(), 0, -186, scale=1.05, tone=(.34, .74, .74))
    with f.world() as p:
        p.box(-90, -240, 90, 0, p.shade(0, 0, 0, -200, [(0, '#3cc2b4', .55), (.4, '#0f7d7c', .42), (1, '#04303c', .62)]))
        for n in range(8):
            x = -70 + 21 * n + 7 * math.sin(f.t * .7 + n)
            p.poly([(x, 0), (x + 7, 0), (x - 16, -170), (x - 40, -170)], p.shade(0, 0, 0, -170, [(0, '#d9fff0', .26), (1, '#d9fff0', 0)]))
        for cx in SEATS:                                                        # where he sat for three thousand years
            a = .55 + .25 * math.sin(f.t * 2.4)
            seat = [(cx + x * 1.0, -186 + y * 1.0) for x, y in ((-13, 0), (13, 0), (13, 30), (12.6, 47), (9.5, 49), (9.6, 53), (6.4, 60), (6.6, 67), (0, 73), (-6.6, 67), (-6.4, 60), (-9.6, 53), (-9.5, 49), (-12.6, 47), (-13, 30))]
            p.line(curve(seat, 4) + [seat[0]], '#d9fff0', .9, a * k, dash=[3, 2.4])
        for n in range(26):                                                     # a school of Nile fish
            x = 80 - (u * 14 + 9 * n) % 170
            y = -96 - 26 * math.sin(n * 1.7) - 4 * math.sin(f.t * 1.4 + n * .6)
            w, s = .5 * math.sin(f.t * 11 + n), 1.0 + .7 * (n % 3)
            p.poly(curve([(x - 2.6 * s, y), (x, y + 1.1 * s), (x + 2 * s, y + .1), (x + 3.5 * s, y + (1.0 + w) * s), (x + 3.5 * s, y + (-.9 + w) * s), (x + 2 * s, y - .1), (x, y - 1.0 * s)], 5), '#ffd98a' if n % 4 else '#ff9a5a')
        for n in range(30):
            v = (f.t * .14 + n * .137) % 1
            p.disc(-70 + 140 * ((n * .381) % 1) + 2 * math.sin(f.t * 2 + n), -200 + 198 * v, .5 + .5 * (n % 3), '#d9fff0', .4)
        xs = np.linspace(-90, 90, 50)
        p.line([(x, .8 * math.sin(x * .2 + f.t * 2)) for x in xs], '#eafff5', 1.0)
        felucca(p, -30 + 4 * u, -1.4, .72, f.t)
        m = f.k(19, 1.0, .5)
        p.line([(66, 14), (66, mix(14, -186, m))], CREAM, 1.3, m)
        for y in (14, -186):
            p.line([(62, y), (70, y)], CREAM, 1.6, m)
    note(f, '213 FT', 60, -64, 84, CREAM_, f.k(19, 1.25, .3), align='r')


# 20, 21 ----------------------------------------------------------------------------------------------
def s20(f, i):
    u = f.since(20)
    last = i == 21
    v = f.since(21) if last else 0
    k = ss((u - .15) / 1.5)
    f.view(mix(0, 15, ss(v / .5)) if last else mix(-3, 1, cl(u / 3)), mix(33, 52.5, ss(v / .5)) if last else mix(31, 33, cl(u / 3)), mix(8.3, 25, ss(v / .5)) if last else mix(7.9, 8.3, cl(u / 3)))
    f.img[:] = (24, 14, 30)
    put(f, mountain(), -150, -8, tone=(.34, .22, .32))
    put(f, mountain(), -150, -260, tone=(.30, .20, .30))
    put(f, gods(), 0, 0, tone=(.46, .31, .42))
    lo = mix(66, -29.5, k)                                                       # the patch of light crosses the wall
    put(f, gods(1), 0, 0, span=(lo, 63), under=lambda x: np.full_like(x, 82.), tone=(.94, .82, .64), a=.98)
    with f.world() as p:
        c = p.c
        c.save()
        c.set_operator(C.OPERATOR_ADD)
        p.poly([(lo, 82), (63, 82), (63, -4), (lo, -4)], p.shade(lo, 0, 63, 0, [(0, '#ffb45a', .12), (.5, '#ffb45a', .03), (1, '#ffb45a', .08)]))
        p.poly([(lo, 0), (63, 0), (70, -130), (lo - 40, -130)], p.shade(0, 0, 0, -120, [(0, '#ffc46a', .55 * k), (1, '#ffc46a', .05 * k)]))
        c.restore()
        r = np.random.default_rng(6)
        for a, b, q in r.random((130, 3)):
            x, y = -40 + 110 * a + 3 * math.sin(f.t * .6 + 9 * q), -40 + 128 * ((b + f.t * .02 * (q - .3)) % 1)
            if x > lo:
                p.disc(x, y, .18 + .32 * q, '#fff3cc', .8)
        if not last:                                                             # people who got up very early
            for n, (x, h, fc) in enumerate(((-52, 36, 1), (-33, 32, 1), (-14, 38, -1), (12, 31, 1), (34, 37, -1), (55, 33, -1))):
                y = -82 - (n % 2) * 9
                p.person(x + .8 * math.sin(f.t * .9 + n), y, h * 1.25, '#1a0c18', arms=.95 if n in (1, 4) else .1, face=fc)
                if n in (1, 4):
                    hx, hy = x + fc * h * .20, y + h * 1.25 * 1.14
                    p.box(hx - 3, hy - 2, hx + 3, hy + 2, '#ffe7b0', edge='#1a0c18', ew=.7, r=.6)
    f.bloom(.22, 215)
    for n, name in enumerate(('PTAH', 'AMUN', 'RAMSES', 'SUN GOD')):
        if not last:
            note(f, name, GODS[n], -11.5, 44, CREAM_ if n else (.72, .60, .66), f.k(20, .25 + .1 * n, .25))
    if last:
        big(f, 21, '1 DAY LATE', 300, 150, delay=.02)
        a = f.k(21, .25, .2)
        note(f, 'OCT 21', 1.2, 70, 74, (.42, .24, .22), a)
        with f.world() as p:
            p.line([(-4.8, 71), (-4.8 + 12 * a, 71)], '#e0301a', .55, a)
        note(f, 'OCT 22', 28.6, 70, 82, (.05, .40, .39), a)


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s20]


def draw(f):
    SHOTS[f.i](f, f.i)


def cover(f):
    f.view(0, 58, 25)
    sawn(f, .9, True)
    f.s.text('SAWN', 540, 345, 215, (.56, .14, .07), outline=.075, fit=900)
    f.s.text('APART', 540, 1690, 270, (.56, .14, .07), outline=.075, fit=1000)


def saw(m, d, rate=7., seed=0):
    """A hand saw: breath out, breath in."""
    q = np.arange(int(d * 48000)) / 48000
    x = m.noise(d)
    from kit.sound import bp, ramp
    a, b = np.clip(np.sin(rate * q), 0, 1) ** .7, np.clip(-np.sin(rate * q), 0, 1) ** .7
    return ramp(bp(x, 1300, 4200) * a * 1.4 + bp(x, 800, 2600) * b * 1.2, .05, .08)


def sound(m):
    at = m.at
    m.score('desert', 0, at(3), .8)
    m.score('tide', at(3), at(5), .6)
    m.score('office', at(5), at(6), .7)
    m.score('desert', at(6), at(13), 1.)
    m.score('machine', at(13), at(16), .6)
    m.score('dream', at(16), at(18), .5)
    m.score('desert', at(18), at(19), .9)
    m.score('dream', at(19), m.seconds, .5)
    wind = lambda a, b, g: m.fx(m.rush(b - a, 220, 900), a, g)
    wind(0, at(3), .10)
    wind(at(11), at(15), .10)
    m.fx(saw(m, 1.5), .02, .42)                                                  # 0
    m.fx(m.groan(2.6, 90, 70), .1, .45)
    m.fx(m.crack(), .05, .35)
    m.fx(m.whoosh(.8), at(1) + .55, .5)
    m.fx(m.boom(1.4, 50), at(1) + 1.15, .6)
    for n in range(2):
        m.fx(m.horn(.64, 330), at(1) + 1.75 + .36 * n, .22, .5)
    m.fx(m.whoosh(1.8, 200, 2400, False), at(2), .35)
    m.fx(m.rush(at(3) - at(2), 500, 2400), at(2), .10)
    m.fx(m.ping(74, 1.8), at(2) + .3, .35)
    m.fx(m.explosion(2.2), at(3) + .80, .55)
    m.fx(m.rush(at(5) - at(3) - 1.4, 160, 1600), at(3) + 1.5, .42)
    m.fx(m.rumble(at(5) - at(4), 110), at(4), .8)
    m.fx(m.whoosh(1.2, 200, 1600, False), at(4) + 1.9, .5)
    for n in range(16):
        m.fx(m.tick(1500 + 170 * (n % 3)), at(5) + .06 + .083 * n, .26, -.3)
    for n in range(26):
        m.fx(m.knock(240 + 40 * (n % 4)), at(5) + 1.75 + 1.7 * n / 26, .20, (n * 5 % 9) / 4.5 - 1)
    m.fx(m.rumble(1.8, 160), at(6), 1.3)
    m.fx(m.rush(at(7) - at(6), 400, 2600), at(6), .16)
    m.fx(m.boom(1.6, 48), at(6) + 1.35, .7)
    m.fx(m.rush(2.4, 1500, 6000), at(7), .34)
    for n in range(9):
        m.fx(m.boom(.9, 60), at(7) + 2.0 + .24 * n + 1.12, .42, (n % 3 - 1) * .5)
    m.fx(m.rumble(at(9) - at(8), 120), at(8), 1.2)
    for n in range(4):
        m.fx(m.crack(), at(8) + .3 + .7 * n, .45, .5 - .3 * n)
    m.fx(saw(m, at(10) - at(9)), at(9), .75)
    m.fx(m.ping(79), at(9) + .95, .3)
    m.fx(saw(m, 1.9, 9), at(10), .55)
    m.fx(m.ping(83), at(10) + .4, .35)
    m.fx(m.alarm(1.2, 170) + .5 * m.rush(1.2, 600, 5000)[:len(m.alarm(1.2, 170))], at(10) + 2.0, .8)
    m.fx(m.groan(1.9, 80, 60), at(11), .6)
    m.fx(m.explosion(2.4), at(11) + 1.75, .7)
    m.fx(m.groan(1.2, 60, 46), at(11) + 1.8, .7)
    m.fx(m.rumble(1.6, 140), at(11) + 2.2, 1.2)
    for n in range(20):
        m.fx(m.tick(900 + 40 * n), at(12) + .1 + .095 * n, .30)
    m.fx(m.boom(1.6), at(12) + 2.05, .7)
    m.fx(m.horn(.9, 140), at(12) + 2.6, .25, -.5)
    m.fx(m.rush(1.6, 260, 800), at(13), .30)
    m.fx(m.rumble(1.4, 150), at(13) + 1.4, 1.0)
    m.fx(m.crack(), at(13) + 2.6, .5)
    m.fx(m.whoosh(1.5, 160, 1200), at(14) + .1, .6)
    m.fx(m.boom(1.8, 40), at(14) + 1.6, .8)
    m.fx(m.rumble(2.4, 170), at(14) + 1.6, 1.4)
    m.fx(m.groan(1.3, 76, 60), at(15) + 1.0, .5)
    m.fx(m.boom(1.8, 46), at(15) + 2.25, .9)
    for n in range(6):
        m.fx(m.rush(.22, 1400, 5200), at(15) + .4 + .3 * n, .30, .4 if n % 2 else -.4)
    m.fx(m.ping(76, 2), at(15) + 2.5, .4)
    for n, k in enumerate((62, 66, 69, 74)):
        m.fx(m.ping(k, 2.4), at(16) + .3 + .34 * n, .30)
    m.fx(m.whoosh(3.2, 300, 5200), at(17), .40)
    for n, k in enumerate((74, 78, 81)):
        m.fx(m.ping(k, 2.0), at(17) + 3.0 + .10 * n, .34)
    m.fx(m.whoosh(1.4), at(18) + .35, .45)
    half = at(18) + (m.q[18][1] - m.q[18][0]) * .49
    m.fx(m.crowd(at(19) - half), half, .8)
    m.fx(m.boom(1.6), half, .6)
    m.fx(m.whoosh(1.6, 200, 2600, False), at(19) + .2, .6)
    m.fx(m.rush(at(20) - at(19) - .6, 120, 600), at(19) + .6, .30)
    m.fx(m.whoosh(2.4, 400, 4200), at(20) + .3, .30)
    for n, k in enumerate((62, 69, 74, 78)):
        m.fx(m.ping(k, 2.4), at(20) + 1.6 + .16 * n, .32)
    m.fx(m.bell(2.4, 587), at(21) + .05, .6)
    m.fx(m.tick(1200), at(21) + .28, .6)
    m.fx(m.tick(1500), at(21) + .48, .6)
