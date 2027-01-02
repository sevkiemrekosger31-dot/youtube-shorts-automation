"""The Thames Tunnel: dug by lantern light under a river that kept coming in. Units are feet.

From the side: the tunnel floor is y = 0, its crown y = 20, the riverbed about y = 34; x runs from the shaft at Rotherhithe to Wapping.
"""
import functools
import hashlib
import math
import os
from pathlib import Path
import tempfile

import cv2
import numpy as np

from kit.cut import C, H, W, Art, cl, eo, mix, ss
from kit.mind import curve, figure, mix_hex

ID = 'thames-tunnel-the-river-came-in'
TOPIC = 'Thames Tunnel'
STRUCTURE = 'Thames Tunnel'
WORLD = 'Lantern Rock'
TELLING = 'Mistake and repair'
KIND = 'tunnel'
COUNTRY = 'UK'
OPENING = 'number'
ENDING_KIND = 'price'
TITLE = 'This Tunnel Under the Thames Flooded Again and Again'
ABOUT = ('In 1825 Marc Brunel started to dig a tunnel under the Thames, with 36 men in 36 iron cells and a river right above them. '
         'The river came in, was pumped out, and came in again. It took eighteen years. The tunnel opened in 1843, and trains still run through it today.')
TAGS = ['Thames Tunnel', 'London History', 'Isambard Kingdom Brunel', 'Tunnel', 'Engineering History']
SOURCES = [
    ('Iron ring 50 feet wide, tower stuck and got 50,000 bricks on top, 36 cells, floods of 1827, 1828, 1837, 1838 and 1840, diving bell and clay bags, banquet, 634,000 pounds, trains since 1869', 'https://en.wikipedia.org/wiki/Thames_Tunnel'),
    ('36 cells, one board at a time, four inches of ground, seven years closed, 18 years of work, ramps for wagons too expensive', 'https://www.pbs.org/wgbh/buildingbig/wonder/structure/thames.html'),
    ('Transport for London: six men killed and Isambard badly hurt in 1828, bricked up, Treasury loan, 634,000 pounds, one penny, a million people by July 1843', 'https://tfl.gov.uk/cdn/static/cms/documents/research-guide-the-thames-tunnel.pdf'),
    ('The idea came from a sea worm in the keel of a ship; 12 frames, 36 cells, bricklayers right behind', 'https://www.rmg.co.uk/discover/behind-the-scenes/blog/brunels-inspiration-thames-tunnel'),
    ('Earlier crew stopped by quicksand, 36 workmen in 12 sections, 50-foot shafts, built for vehicles', 'https://www.asce.org/about-civil-engineering/history-and-heritage/historic-landmarks/thames-tunnel'),
    ('May 1827: flooded within 12 minutes, all workers escaped; January 1828: the lamps went out, six men died; trains today', 'https://londonist.com/london/history/200-years-on-a-close-look-at-the-brunels-thames-tunnel'),
    ('Clay sacks, government loan, over 630,000 pounds or about 75 million dollars today, toll of one penny', 'https://www.worldhistory.org/Thames_Tunnel/.md'),
    ('A million visitors in about ten weeks; six people drowned in 1828; part of the Overground today', 'https://www.londonmuseum.org.uk/collections/london-stories/thames-tunnel-marc-brunels-engineering-marvel/'),
]
LINES = [
    ('*Thirty-six* men. *Thirty-six* cages.|And a *river* above them.', None, .30),
    ('London, 1825. The last crew|that tried this hit *quicksand,*|and quit.', 'London, eighteen twenty-five. The last crew that tried this hit quicksand, and quit.', .26),
    ('Marc Brunel starts with a *tower,*|fifty feet wide. His men dig|*under its edge.*', None, .22),
    ('It sinks by *itself.* Until it *sticks.*|So they pile on *50,000 bricks.*', 'It sinks by itself. Until it sticks. So they pile on fifty thousand bricks.', .28),
    ('His next idea comes from a *worm*|that eats *ships.*', None, .28),
    ('It digs inside a *shell.*|Now his men do, too.', None, .26),
    ('Each man takes out *one board,*|digs *four inches,*|and puts it back.', None, .28),
    ('Then the iron creeps *forward,*|and bricklayers close|the tunnel *behind* it.', None, .30),
    ('May 1827. The river *breaks in.*|Everybody gets *out.*', 'May, eighteen twenty-seven. The river breaks in. Everybody gets out.', .30),
    ('His son *Isambard* goes down|in a *diving bell,* and finds the hole.', None, .24),
    ('They plug it with bags of *clay,*|pump the tunnel dry...', 'They plug it with bags of clay, pump the tunnel dry,', .16),
    ('and hold a *banquet* in it.', None, .36),
    ('January 1828.|The river comes *back.*', 'January, eighteen twenty-eight. The river comes back.', .50),
    ('*Six men* die.|Isambard is badly hurt.', None, .50),
    ('The money is gone.|They brick it up for *seven years.*', None, .28),
    ('Then the government *lends* a fortune,|and a *new* shield goes in.', None, .26),
    ('The river breaks in *again.*|And *again.* They keep digging.', None, .30),
    ("*1843.* After *eighteen years,*|it's open.", "Eighteen forty-three. After eighteen years, it's open.", .30),
    ("It was built for *wagons.*|But there's no money left|for the *ramps.*", None, .26),
    ('So people *walk.*|A *million* of them by summer.', 'So people walk. A million of them, by summer.', .28),
    ('Today, *trains* run through it.', None, .30),
    ('The tunnel cost|over *600,000 pounds.*', 'The tunnel cost over six hundred thousand pounds.', .26),
    ('The ticket? *One penny.*', None, .10),
]
ENDING = 1.1
TYPE = dict(family='Special Elite', edge='#120904')
CAPTION = dict(family='Fira Sans SemiBold', colour='#f3e6c4', strong='#ffc04a', edge='#120904', outline=.24, shadow=False, size=68, y=1424)
LAMP, CREAM, GREEN, IRON, BRICK, DARK = '#ffc25a', (.99, .92, .76), '#2f8f78', '#3b4148', '#a4553a', '#120904'
GOLD_ = (1, .77, .33)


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


def rock_noise(n, w, cells, seed, octaves=4):
    """Smooth noise, about -1 to 1. cells: how many bumps down and across."""
    r, out = np.random.default_rng(seed), np.zeros((n, w), np.float32)
    for k in range(octaves):
        a, b = max(2, int(cells[0] * 2 ** k)), max(2, int(cells[1] * 2 ** k))
        out += cv2.resize(r.normal(size=(a + 2, b + 2)).astype(np.float32), (w, n), interpolation=cv2.INTER_CUBIC) / 1.9 ** k
    return out / 1.6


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


def note(f, text, wx, wy, size=50, colour=(1, .945, .82), a=1., align='c', dx=0., dy=0.):
    """A small label at a place in the picture: light letters get a dark edge, dark letters a light one."""
    if f.clean or a <= 0:
        return
    sx, sy = f.px(wx, wy)
    f.s.text(text, sx + dx, sy + dy, size, colour, a, align=align, edge=(.07, .03, .015) if sum(colour) > 1.35 else (1, .945, .82), outline=.17, shadow=False)



@kept
def earth():
    """London clay with stones, shells and wet seams."""
    s = Slab(-130, -110, 130, 40, 7)
    n = rock_noise(s.n, s.w, (16, 26), 5, 5)
    s.h = (4 + .8 * n).astype(np.float32)
    r = np.random.default_rng(3)
    for x, y, q in r.random((420, 3)):
        s.ball(-130 + 260 * x, -110 + 150 * y, .5 + 1.5 * q * q, .35 + 1.0 * q * q, 3.7, .7 + q, 2.4)
    beds = np.full((s.n, s.w), 1.0, np.float32)
    for k, y in enumerate((-92, -70, -51, -34, -17, 2, 23, 31)):
        wave = lambda x: y + 1.8 * np.sin(x * .05 + k) + .8 * np.sin(x * .17 + 2 * k)
        s.ridge([(x, float(wave(x))) for x in range(-130, 131, 4)], .4, -.8)
        beds = np.where(s.y > wave(s.x), (.86, 1.12, .94, 1.2)[k % 4], beds)
    return s.lit(sun=(-.4, .75, .5), stone='#c08758', dark='#4a281a', seed=6, grain=.12, reach=7, beds=cv2.GaussianBlur(beds, (0, 0), 1.5), bands=2.)


@kept
def bricks(k=0):
    """A wall of brick, 60 by 30 feet."""
    s = Slab(-30, -15, 30, 15, 14)
    s.h = np.zeros((s.n, s.w), np.float32)
    r = np.random.default_rng(9)
    tone = np.ones((s.n, s.w), np.float32)
    row = np.floor((s.y + 15) / .62).astype(int)
    col_ = np.floor((s.x + 30) / 1.9 + .5 * (row % 2)).astype(int)
    tone = (r.random((60, 40)).astype(np.float32) * .42 + .76)[row % 60, col_ % 40]
    fy, fx = ((s.y + 15) / .62) % 1, ((s.x + 30) / 1.9 + .5 * (row % 2)) % 1
    joint = np.minimum(np.minimum(fy, 1 - fy) * .62, np.minimum(fx, 1 - fx) * 1.9)
    s.h = (.30 * np.clip(joint / .09, 0, 1) + .05 * rock_noise(s.n, s.w, (30, 60), 4, 3)).astype(np.float32)
    tone = np.where(joint < .06, 1.15, tone).astype(np.float32)
    return s.lit(sun=(-.4, .7, .6), stone='#b8613f', dark='#3a1810', seed=10, grain=.03, reach=1.2, beds=tone, bands=.6, soft=.8)


# --- light, water, people ----------------------------------------------------------------------------
def glim(f, lamps, amb=.12, day=None, tint=(1.0, .80, .52), cool=(.62, .90, .86), dayk=.95):
    """Only the lanterns show the picture. lamps: (x, y, reach, strength) in feet; day(x) is a line above which there is daylight."""
    f._bake()
    h, w = H // 4, W // 4
    ys, xs = np.mgrid[0:h, 0:w].astype(np.float32)
    wx, wy = f.cx + (xs * 4 + 2 - W / 2) / f.z, f.cy - (ys * 4 + 2 - f.mid) / f.z
    warm = np.zeros((h, w), np.float32)
    for x, y, reach, k in lamps:
        if k > 0:
            warm += k * np.exp(-((wx - x) ** 2 + (wy - y) ** 2) / reach ** 2)
    warm = 1.35 * (1 - np.exp(-warm * 1.1))
    light = np.stack([amb * cool[2 - q] + warm * tint[2 - q] for q in range(3)], 2)
    if day is not None:
        k = np.clip((wy - day(wx)) * f.z / 60 + .5, 0, 1)[..., None]
        light = light * (1 - k) + np.maximum(light, dayk) * k
    light = cv2.resize(light, (W, H), interpolation=cv2.INTER_LINEAR)
    f.img = np.clip(f.img * light, 0, 255).astype(np.uint8)


def flick(t, n=0):
    return 1 + .10 * math.sin(t * 11 + n * 2.3) + .07 * math.sin(t * 23 + n)


def lamp(p, x, y, s=1., a=1., t=0.):
    """A tin lantern on a hook."""
    if a > 0:
        p.lamp(x, y, 4.2 * s, LAMP, .55 * a * flick(t, x))
    p.line([(x, y + .55 * s), (x, y + 1.0 * s)], '#0c0704', .09 * s)
    p.poly([(x - .34 * s, y - .5 * s), (x + .34 * s, y - .5 * s), (x + .28 * s, y + .4 * s), (x, y + .72 * s), (x - .28 * s, y + .4 * s)], '#fff0bc' if a > 0 else '#3a2a1c', edge='#0c0704', ew=.11 * s)
    if a > 0:
        p.disc(x, y - .1 * s, .17 * s, '#ffffff')


COATS = [('#e8dcc0', '#4a3a30', '#5a3a26'), ('#a8482c', '#2e2a30', '#2a1a14'), ('#d8a04a', '#4a3428', '#3a2418'), ('#5f7f8a', '#33302e', '#4a2e1e'), ('#c9b48c', '#5a4030', '#1c120e')]


def lad(p, x, y, n=0, face=1, step=0., arms=((-70, -60), (-100, -110)), h=5.6, lean=0., **more):
    top, legs, hair = COATS[n % len(COATS)]
    figure(p, x, y, h, top=top, legs=legs, skin='#e0b088', hair=hair, face=face, lean=lean, step=step, arms=arms, **more)


def guest(p, x, y, n, t, h=5.7, face=1, step=0.):
    """Visitors of the 1840s: bonnets and tall hats."""
    if n % 2:
        figure(p, x, y, h * .95, top=('#8a3a52', '#3f6f7a', '#c98a3a', '#6a5a9a')[n // 2 % 4], legs='#2a1a1a', skin='#e8bc98', hair='#f0dcb0', face=face, step=step * .4, dress=True, arms=((-60, -20), (-95, -95)))
    else:
        figure(p, x, y, h, top=('#2a2630', '#4a3228', '#2f4450')[n // 2 % 3], legs='#b8a078' if n % 4 else '#3a3238', skin='#e8bc98', hair='#2a1a14', face=face, step=step, coat=True, hat='#17121a', arms=((-70, -40), (-100, -100)))


def river(f, bed, top=70., murk=1.):
    """Green water from the bed up to the surface; everything is lit by a grey day."""
    lo, hi = f.cx - W / 2 / f.z - 1, f.cx + W / 2 / f.z + 1
    xs = np.linspace(lo, hi, 50)
    with f.world() as p:
        p.poly([(x, top + .5 * math.sin(x * .5 + f.t * 2) + .3 * math.sin(x * 1.3 - f.t * 3)) for x in xs] + [(x, float(bed(x))) for x in xs[::-1]],
               p.shade(0, top, 0, top - 38, [(0, '#8fd0a8'), (.35, '#2f9a80'), (1, '#0d4f4a')]))
        for n in range(9):
            x = lo + (n * 13.7 + f.t * 1.4) % (hi - lo)
            p.poly([(x, top), (x + 2.4, top), (x - 5, top - 36), (x - 11, top - 36)], p.shade(0, top, 0, top - 36, [(0, '#e6ffd8', .20), (1, '#e6ffd8', 0)]))
        r = np.random.default_rng(2)
        for a, b, c in r.random((46, 3)):
            x, y = lo + ((a * (hi - lo) + f.t * (1 + 2 * c)) % (hi - lo)), top - 37 * b
            if y > float(bed(x)) + .5:
                p.disc(x, y, .10 + .20 * c, '#d8f4d0', .45)
        for n in range(24):                                                    # weed on the bed
            x = lo + (n * 5.3) % (hi - lo)
            y = float(bed(x))
            p.line(curve([(x, y - .3), (x + .5 * math.sin(f.t * 1.5 + n), y + 1.4), (x + 1.0 * math.sin(f.t * 1.5 + n + .6), y + 2.8)], 5, False), '#1d5a3a', .28)


def hull(p, x, y, t, s=1.):
    """A Thames barge from below: tarred planks, rust-red sails."""
    with p.at(x, y + .3 * math.sin(t * 1.4), .8 * math.sin(t * 1.1), s):
        p.line([(-4, 6), (-4, 40)], '#3a2416', 1.0)
        p.poly(curve([(-3.4, 38), (10, 33), (17, 26), (16, 12), (15, 8.5), (-3.4, 9)], 8), '#a03a26', edge='#4a1a10', ew=.3)
        p.poly(curve([(-4.6, 36), (-12, 18), (-17, 8.6), (-4.6, 9)], 8), '#c05a38', edge='#4a1a10', ew=.3)
        body = [(-22, 6.6), (22, 7.6), (20.5, 1.0), (15, -3.4), (-15, -3.4), (-20.5, .8)]
        p.poly(body, p.shade(0, 7, 0, -4, [(0, '#5a3a22'), (.5, '#3a2416'), (1, '#1f130c')]), edge='#160c07', ew=.4)
        for k in range(1, 5):
            p.line([(-21.5 + k * .9, 6.6 - 2 * k), (21.6 - k * .9, 7.2 - 2 * k)], '#160c07', .16)
        p.line([(-22, 6.6), (22, 7.6)], '#d8a04a', .6)


bed_ = lambda x: 33.5 + 1.1 * np.sin(np.asarray(x) * .11) + .6 * np.sin(np.asarray(x) * .31 + 1)


# --- the shield --------------------------------------------------------------------------------------
def cell_man(p, x, y, n, t):
    """One of the 36, seen from behind, at his boards."""
    k = math.sin(t * (4.2 + .3 * (n % 5)) + n * 1.7)
    fc = 1 if n % 2 else -1
    if n % 3 == 0:
        arms = ((44 + 26 * k, 62 + 22 * k), (30 + 26 * k, 50 + 22 * k))
    elif n % 3 == 1:
        arms = ((10 + 14 * k, 34), (-6 + 14 * k, 18))
    else:
        arms = ((78, 90 + 8 * k), (60, 84 + 8 * k))
    lad(p, x - .25 * fc, y + .1, n, fc, arms=arms, lean=4 * k, h=5.3)


def grid(f, t, dim=1., lit=36, push=0.):
    """The front of the tunnel: twelve iron frames, three floors, thirty-six men."""
    w, h = 3.06, 7.0
    with f.world() as p:
        p.box(-19.6, -1.2, 19.6, 22.2, '#0d0805')
        for c in range(12):
            for r_ in range(3):
                x, y, n = -18.36 + c * w, r_ * h, c * 3 + r_
                on = n * 7 % 36 < lit
                g = C.RadialGradient(x + w / 2, y + 4.8, .2, x + w / 2, y + 4.2, 5.2)
                k = flick(t, n) * dim * (1 if on else .08)
                for stop, tone in ((0, (1, .86, .50)), (.35, (.93, .60, .25)), (1, (.36, .17, .07))):
                    g.add_color_stop_rgba(stop, *[min(1, v * k) for v in tone], 1)
                p.box(x, y, x + w, y + h, g)
                for q in range(12):                                            # boards against the ground
                    yy = y + .35 + q * .55
                    p.line([(x + .2, yy), (x + w - .2, yy)], '#4a2410', .07, .75)
                gone = int(t * .9 + n * 5) % 12
                p.box(x + .25, y + .35 + gone * .55, x + w - .25, y + .9 + gone * .55, '#24110a')
                if on:
                    cell_man(p, x + w / 2, y + .25, n, t)
                    lamp(p, x + (.5 if n % 2 else w - .5), y + 5.6, .62, dim, t + n)
        for c in range(13):                                                    # cast iron in front
            x = -18.36 + c * w
            p.box(x - .26, -1.2, x + .26, 22.2, p.shade(x - .26, 0, x + .26, 0, [(0, '#5a5248'), (.4, '#8a7a62'), (1, '#1a1512')]))
            for y in range(0, 22, 2):
                p.disc(x, y + .6, .10, '#c9a870', .8)
        for y in (-.6, 7, 14, 21.4):
            p.box(-19.6, y - .3, 19.6, y + .3, p.shade(0, y + .3, 0, y - .3, [(0, '#a8926c'), (.4, '#5a4c3c'), (1, '#1a1210')]))


def barrow(p, x, y, t, n, face=1, h=6.):
    with p.at(x, y, 0, 1, sx=face):
        p.disc(4.4, .8, .8, '#2a1a10', edge='#0c0704', ew=.2)
        p.poly([(1.4, 1.3), (4.6, 1.5), (5.3, 3.3), (1.0, 3.2)], '#7a4a2a', edge='#1c0f08', ew=.15)
        p.poly(curve([(1.0, 3.2), (2.2, 4.2), (3.6, 4.4), (5.3, 3.3)], 5), '#8a6a4a')
        p.line([(-.6, 2.7), (3.6, 1.7)], '#7a4a2a', .25)
        lad(p, -1.6, 0, n, 1, step=.7 * math.sin(t * 6), arms=((-52, -30), (-60, -36)), h=h, lean=8)


def brick_wall(f, x0, x1, y0, y1, seed=0, tone=None):
    """Brickwork between two places, cut from the prepared wall."""
    if x1 - x0 > .05:
        f_ = (y0 + y1) / 2
        n = int(math.floor((x0 + 30) / 60))
        for k in range(n, int(math.floor((x1 + 30) / 60)) + 1):
            put(f, bricks(), 60 * k, y0 + 15, under=lambda x: np.full_like(x, y1), span=(x0, x1), tone=tone)


def frame_side(p, x, t, dig=0., gone=None, men=True, floors=3):
    """One frame of the shield from the side: x is the back, the boards stand at x + 6.6."""
    for k in range(floors):
        y = 7 * k
        if men:
            u = math.sin(t * 4 + k * 2)
            lad(p, x + 3.6, y + .35, k, 1, arms=((30 + 26 * u, 46 + 20 * u), (14 + 26 * u, 34 + 20 * u)), lean=3 * u, h=5.4)
        lamp(p, x + 1.4, y + 5.6, .75, 1, t + k)
    for q in range(38):
        y = .1 + q * .55
        if gone == q:
            p.box(x + 6.7, y, x + 6.7 + .36 * max(.01, dig), y + .52, '#1c0f08')
            continue
        p.box(x + 6.1, y, x + 6.6, y + .50, '#c98f52' if q % 2 else '#b87c42', edge='#3a1e0e', ew=.05)
    for xx in (x, x + 5.3):
        p.box(xx - .28, -.6, xx + .28, 21.4, p.shade(xx - .3, 0, xx + .3, 0, [(0, '#7a746a'), (.5, '#4a4844'), (1, '#1f1c1a')]), edge='#0c0704', ew=.06)
    for y in (0, 7, 14, 21):
        p.box(x - .6, y - .28, x + 6.0, y + .28, p.shade(0, y + .3, 0, y - .3, [(0, '#9a8a70'), (1, '#2a2420')]), edge='#0c0704', ew=.06)
    p.poly([(x - 2.4, 21.3), (x + 7.2, 21.3), (x + 7.4, 21.9), (x - 2.4, 21.9)], '#6a645a', edge='#0c0704', ew=.08)
    p.poly([(x - 1.6, -1.2), (x + 6.8, -1.2), (x + 7.4, -.6), (x - 1.6, -.4)], '#6a645a', edge='#0c0704', ew=.08)
    for y in (1.2, 20.2):                                                       # the screws push against the new bricks
        p.line([(x - 3.6, y), (x - .2, y)], '#c9b48c', .34)
        for q in range(9):
            a = x - 3.4 + (q * .36 + t * .3) % 3.1
            p.line([(a, y - .2), (a + .12, y + .2)], '#4a3a2a', .07)
        p.box(x - 4.0, y - .5, x - 3.5, y + .5, '#4a4844')


def tunnel_side(f, face, top=70., water=0., ship=0., men=True, crew=True, dig=0., gone=None):
    """River, clay, finished brick tunnel and the shield. face is where the boards stand; water fills the tunnel from the floor."""
    f.sky([(top - 1, '#6f8f86'), (top, '#9fb0a0'), (top + 14, '#c9b48c'), (top + 40, '#6a5a52')])
    river(f, bed_, top)
    with f.world() as p:
        hull(p, ship, top + 1, f.t, .62)
    for k in (-1, 0, 1):
        x = 240 * (math.floor(f.cx / 240) + k)
        put(f, earth(), x, 0, under=bed_, span=(x - 120, x + 120.2))
    back = face - 10.4
    with f.world() as p:
        p.box(-14, 0, face - .2, 20, '#1c0f08')
    brick_wall(f, max(-14, f.cx - 80), back + .3, 0, 20, tone=(.80, .74, .70))
    brick_wall(f, max(-14, f.cx - 80), back + .3, -2.6, 0)
    brick_wall(f, max(-14, f.cx - 80), back + .3, 20, 22.6)
    with f.world() as p:
        n0 = int((f.cx - 40) // 18)
        for n in range(n0, n0 + 6):                                             # arches to the second road
            x = 18 * n + 5
            if x + 5 < back and x > -10:
                p.poly([(x - 4, 0), (x + 4, 0), (x + 4, 8.6)] + [(x + 4 * math.cos(a), 8.6 + 4 * math.sin(a)) for a in np.linspace(0, math.pi, 12)], p.shade(0, 12, 0, 0, [(0, '#2a140a'), (1, '#7a4420')]), edge='#d08a5a', ew=.5)
                lamp(p, x + 9, 11.5, 1.1, 1 if water < 9 else 0, f.t + n)
        p.box(-14, .0, back, .5, '#7a5434')
        frame_side(p, face - 6.6, f.t, dig, gone, men)


def wet(f, top=-15.):
    """Under the clay lies sand full of water. It glimmers and presses upwards."""
    lo, hi = f.cx - W / 2 / f.z - 1, f.cx + W / 2 / f.z + 1
    line = lambda x: top + .9 * math.sin(x * .16) + .5 * math.sin(x * .41 + 2)
    xs = np.linspace(lo, hi, 50)
    with f.world() as p:
        p.poly([(x, line(x)) for x in xs] + [(hi, top - 60), (lo, top - 60)], p.shade(0, top, 0, top - 26, [(0, '#2a7a68', .62), (.5, '#134a42', .75), (1, '#08211e', .85)]))
        p.line([(x, line(x)) for x in xs], '#8fe0c4', .16, .8)
        r = np.random.default_rng(12)
        for a, b, c in r.random((90, 3)):
            x, v = lo + ((a * 97) % (hi - lo)), (b + f.t * (.08 + .16 * c)) % 1
            y = top - 24 * (1 - v)
            p.disc(x + .5 * math.sin(f.t * 2 + 9 * a), y, .10 + .24 * c, '#a8f0d8', .75 * math.sin(math.pi * v))
        for n in range(16):
            x = lo + (n * 7.7 + f.t * .6) % (hi - lo)
            y = top - 3 - (n * 5 % 17)
            p.line(curve([(x - 2.4, y), (x - .8, y + .3), (x + .8, y - .2), (x + 2.4, y + .1)], 5, False), '#5fc4a8', .14, .30 + .25 * math.sin(f.t * 2 + n))


def tunnel_lamps(f, face, water=0., k=1.):
    n0 = int((f.cx - 40) // 18)
    out = [(18 * n + 14, 11, 9, .85 * k) for n in range(n0, n0 + 6) if 18 * n + 14 < face - 9]
    return out + [(face - 5, 5 + 7 * q, 7.5, .95 * k * flick(f.t, q)) for q in range(3)]


# --- walking down the tunnel ---------------------------------------------------------------------------
FOCAL, VX, VY = 430., 540, 870


@functools.lru_cache(None)
def bore():
    """For every pixel of a small picture: direction, distance to the wall, place on the wall."""
    ys, xs = np.mgrid[0:H // 2, 0:W // 2].astype(np.float32)
    x, y = xs + .5 - VX / 2, VY / 2 - ys - .5
    r, a = np.maximum(np.hypot(x, y), 1.), np.arctan2(y, x)
    c, s = np.cos(a), np.sin(a)
    wall = 7 / np.maximum(abs(c), 1e-4)
    high = wall * s > 4
    arc = 4 * s + np.sqrt(np.maximum(0, 16 * s * s + 33))
    R = np.where(high, arc, wall)
    floor = (s < 0) & (6 / np.maximum(-s, 1e-4) < R)
    R = np.where(floor, 6 / np.maximum(-s, 1e-4), R)
    wy = R * s
    up = np.where(high, 10 + 7 * np.abs(np.arctan2(wy - 4, np.abs(R * c))), wy + 6)
    return FOCAL * R / r, np.where(c > 0, up, -up - 1), wy, R * c, floor, high


HASH = np.random.default_rng(4).random((256, 256)).astype(np.float32)


def arcade(f, cam, light=1., rails=False, wet=0., glow=(.42, .74, 1.0), end=0.):
    """The finished tunnel with its row of side arches. cam: how far we have walked."""
    d, up, wy, wx, floor, high = bore()
    z = d + cam
    near = np.clip(1.25 - d / 85, 0, 1)
    row = np.floor(up / .30).astype(np.int32)
    col_ = np.floor(z / .9 + .5 * (row % 2)).astype(np.int32)
    tone = .72 + .50 * HASH[row % 256, col_ % 256]
    fy, fx = (up / .30) % 1, (z / .9 + .5 * (row % 2)) % 1
    joint = ((np.minimum(fy, 1 - fy) < .10) | (np.minimum(fx, 1 - fx) < .05)) * np.clip(1.1 - d / 26, 0, 1)
    img = np.stack([(70, 92, 164)[q] / 255 * tone for q in range(3)], 2).astype(np.float32)
    img = img * (1 - .45 * joint[..., None])
    span = 18.
    zz = (z % span) - span / 2
    pier = np.exp(-(np.minimum(np.abs(zz + span / 2), np.abs(zz - span / 2)) / 3.6) ** 2)          # lamps hang between the arches
    lamp_ = .16 + 1.25 * pier * np.exp(-((wy - 2.5) / 6.5) ** 2) + .25 * pier
    img *= (lamp_ * light * near * 1.15)[..., None] * np.float32([.64, .90, 1.12])
    arch = ~floor & (np.abs(zz) < 4.6) & (wy < 1.2 + 4.0 * np.sqrt(np.clip(1 - (zz / 4.6) ** 2, 0, 1)))
    rim = ~floor & ~arch & (np.abs(zz) < 5.5) & (wy < 1.4 + 4.9 * np.sqrt(np.clip(1 - (zz / 5.5) ** 2, 0, 1)))
    img = np.where(rim[..., None], img * 1.7 + np.float32([.02, .05, .09]) * (near * light)[..., None], img)
    deep = (.55 + .45 * np.clip((wy + 6) / 9, 0, 1)) * near * light
    img = np.where(arch[..., None], np.float32([.10, .30, .62]) * deep[..., None] * (.75 + .5 * HASH[(np.floor(z / span)).astype(int) % 256, 3])[..., None], img)
    slab = ((np.abs((z / 3) % 1) < .04) | (np.abs((wx / 2.2) % 1) < .05)) * np.clip(1 - d / 24, 0, 1)
    ground = np.float32([.20, .30, .44]) * ((.30 + .9 * pier) * near * light * (1 - .5 * slab) * (.85 + .3 * HASH[np.floor(z / 3).astype(int) % 256, np.floor(wx / 2.2).astype(int) % 256]))[..., None]
    if rails:
        ground *= .55
        for x in (-2.5, 2.5):
            ground = np.where((np.abs(wx - x) < .16)[..., None], np.float32([.62, .72, .80]) * (near + .2)[..., None], ground)
        ground = np.where(((z / 2.4 % 1) < .35)[..., None] & (np.abs(wx) < 3.6)[..., None] & (np.abs(np.abs(wx) - 2.5) > .16)[..., None], ground * 1.6, ground)
    img = np.where(floor[..., None], ground, img)
    if end:
        img += np.exp(-((1 / np.maximum(d, 1)) / .012) ** 2)[..., None] * end * np.float32([.55, .85, 1.0])
    f.img = cv2.resize((np.clip(img, 0, 1) * 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_LINEAR)
    f.view(0, 0, 1, VY)


def spot(x, y, d):
    """A place in the tunnel on the screen of the arcade: x and y in feet from the eye, d away."""
    k = 2 * FOCAL / max(d, .6)
    return x * k, y * k, k


def in_tunnel(f, cam, step, n0=0, x=0., paint=None, near=5., far=80.):
    """Things that stand every `step` feet, far ones first."""
    first = math.floor((cam + far) / step)
    for n in range(first, math.floor((cam + near) / step), -1):
        d = n * step - cam
        yield n, d


def lamps_in(f, cam, lit=1.):
    with f.world() as p:
        for n in range(int((cam + 90) // 18), int(cam // 18) - 1, -1):
            d = 18 * n - cam
            if d > 3:
                for side in (-1, 1):
                    x, y, k = spot(6.5 * side, 3.4, d)
                    p.lamp(x, y, 2.6 * k, LAMP, .55 * lit * min(1, 60 / d) * flick(f.t, n + side))
                    p.line([(x, y - .2 * k), (x + .5 * side * k, y - .5 * k)], '#1c0f08', .12 * k)
                    p.poly([(x - .22 * k, y - .3 * k), (x + .22 * k, y - .3 * k), (x + .3 * k, y + .35 * k), (x - .3 * k, y + .35 * k)], '#fff2c4' if lit > .1 else '#2a1a10', edge='#1c0f08', ew=.06 * k)


# === the story
def big(f, i, text, y=250, size=190, colour=GOLD_, delay=.05, until=None):
    f.big(i, text, y, size, colour, None, delay, until)


# 0 -----------------------------------------------------------------------------------------------------
def cages(f, cover=False):
    bed = lambda x: 29.6 + .5 * np.sin(np.asarray(x) * .5) + .3 * np.sin(np.asarray(x) * 1.3)
    f.sky([(56, '#6f8f86'), (80, '#c9b48c')])
    river(f, bed, 58)
    with f.world() as p:
        hull(p, -5 + 1.2 * f.t, 47.5, f.t, .80)
    put(f, earth(), 0, -2, under=bed)
    grid(f, f.t)
    with f.world() as p:                                                        # floor boards towards us
        for k in range(9):
            y0, y1 = -1.2 - 2.0 * k ** 1.25, -1.2 - 2.0 * (k + 1) ** 1.25
            p.poly([(-20 - 2 * k, y0), (20 + 2 * k, y0), (22 + 2 * k, y1), (-22 - 2 * k, y1)], '#6a4426' if k % 2 else '#5a381e', edge='#1c0f08', ew=.12)
        for n, x in enumerate((-13, -4, 5, 13.5)):                               # drops through the clay
            v = (f.t * .7 + n * .31) % 1
            p.line([(x, 29), (x + .3, 22.4)], '#5fc4a4', .16, .8)
            p.disc(x + .3, 22.2 - 24 * v * v, .22, '#9fe8cc', .9)
    lamps = [(-18.36 + 3.06 * (c + .5), 3.5 + 7 * r_, 4.6, .52) for c in range(12) for r_ in range(3)]
    glim(f, lamps + [(-9, -8, 9, .5), (9, -9, 9, .5)], .20, bed)
    with f.world() as p:
        barrow(p, -11 + 1.6 * f.t, -19.5, f.t, 1, 1, 11.5)
        barrow(p, 12 - 1.4 * f.t, -14.5, f.t + 1, 3, -1, 9.5)
        lamp(p, 1.5, -13, 2.0, 1, f.t)
    f.bloom(.55, 165)


def s0(f, i):
    k = eo(f.t / .5)
    f.view(0, mix(17.5, 16.4, k), mix(25.5, 27.6, k) + .5 * f.t)
    cages(f)
    big(f, 0, '36 CAGES', 215, 200, delay=-.6)


# 1 -----------------------------------------------------------------------------------------------------
def skyline(p, y, t, tone='#4a3a3c'):
    r = np.random.default_rng(4)
    for n in range(40):
        x = -90 + 4.6 * n
        h = 5 + 6 * r.random()
        p.box(x, y - 2, x + 4.8, y + h, tone)
        p.box(x + 3, y + h, x + 3.9, y + h + 2, tone)
        if r.random() < .55:
            p.box(x + 1.2, y + h * .5, x + 2.0, y + h * .5 + 1.2, '#ffc25a')
    p.box(6, y, 26, y + 13, tone)                                              # the great dome
    p.poly(curve([(8, y + 13), (9, y + 20), (12, y + 24), (16, y + 26), (20, y + 24), (23, y + 20), (24, y + 13)], 8), tone)
    p.box(14.6, y + 26, 17.4, y + 31, tone)
    p.line([(16, y + 30), (16, y + 36)], tone, .7)
    for x in (-34, -21, -7, 33):                                               # masts in the harbour
        p.line([(x, y - 2), (x, y + 24)], '#2e2226', .7)
        p.line([(x - 6, y + 13), (x + 6, y + 13)], '#2e2226', .5)
        p.line([(x - 4, y + 19), (x + 4, y + 19)], '#2e2226', .4)
        p.line([(x - 8, y), (x, y + 24), (x + 8, y)], '#2e2226', .16)


def s1(f, i):
    u = f.since(1)
    k = ss((u - .9) / 1.1)
    f.view(0, mix(58, 20, k), mix(11.5, 14, k))
    top = 62
    f.sky([(top, '#e8a860'), (top + 12, '#c97a52'), (top + 34, '#7a4a52'), (top + 70, '#33263a')])
    with f.world() as p:
        p.lamp(-20, top + 14, 40, '#ffd98a', .8)
        skyline(p, top + .5, f.t)
    river(f, bed_, top)
    with f.world() as p:
        hull(p, -14 + 3 * u, top + 1, f.t, .5)
        hull(p, 24 - 2 * u, top + 1, f.t + 1, .36)
    put(f, earth(), 0, 0, under=bed_)
    fill = ss((u - 1.7) / 1.6)
    with f.world() as p:                                                        # an old, narrow heading: quicksand comes in
        p.poly([(-60, 4), (24, 4), (24, 12), (-60, 12)], '#1c0f08')
        for x in range(-56, 24, 5):
            p.box(x, 4, x + .7, 12, '#7a5030')
            p.box(x - .6, 11.4, x + 1.3, 12.2, '#8a5c38')
        front = mix(26, -30, fill)
        for n in range(4):
            lad(p, min(16 - 7 * n, front - 6 - 7 * n) - (0 if fill == 0 else 0), 4.1, n, 1 if u < 1.7 else -1, step=.9 * math.sin(f.t * 13 + n) if u > 1.7 else 0, arms=((20, 40), (120, 140)) if u > 1.7 else ((20 + 20 * math.sin(f.t * 8), 40), (0, 20)), h=5.6)
            lamp(p, -9 - 14 * n, 10, 1.1, 1, f.t + n)
        sand = [(24.2, 4), (24.2, 12)] + [(x, 4 + 8 * cl((x - front) / 9) ** .6 * (.94 + .06 * math.sin(x * 2 + f.t * 9))) for x in np.linspace(24, front, 40)]
        p.poly(sand, p.shade(0, 12, 0, 4, [(0, '#d8b070'), (1, '#a87c46')]))
        hole = 2.6 + 5 * fill
        p.poly(curve([(24 - hole, 12), (22 - hole * 1.4, 20), (24 - hole * 2.2, bed_(20) + .5), (24 + hole * 1.6, bed_(26) + .5), (25 + hole * .8, 20), (24.2, 11)], 8), '#c79a5a', ss((u - 1.4) / .4))
    f.rain(int(170 * ss((u - 1.4) / .4)), 40, .32, '#f0d49a', 34, 4, 15, 26, .9, seed=3, slant=-.12)
    lamps = [(-9 - 14 * n, 9, 9, .9) for n in range(4)] + [(20, 9, 9, .8)]
    glim(f, lamps, .40, bed_)
    wet(f, -12)
    f.bloom(.4, 180)
    big(f, 1, 'QUICKSAND', 250, 185, delay=1.9)


# 2, 3 --------------------------------------------------------------------------------------------------
GROUND = 0.


def tower(f, sink, load, dig=1.):
    """A brick ring, 50 feet wide and 42 high, on an iron shoe; earth in front of it is cut away."""
    y0 = -sink
    f.sky([(-2, '#f0b468'), (14, '#d98a56'), (44, '#8a5652'), (90, '#3a2a3c')])
    with f.world() as p:
        p.lamp(-34, 20, 46, '#ffe0a0', .7)
        skyline(p, 0, f.t, '#6a4a48')
    put(f, earth(), 0, -31, under=lambda x: np.full_like(x, 0.))
    with f.world() as p:
        p.box(-25.4, y0 - 3.4, 25.4, 0, '#2a170c')                               # the hole inside
        g = p.shade(0, 0, 0, y0 - 3, [(0, '#5a3820'), (1, '#8a5a30')])
        p.box(-22, y0 - 1.6, 22, min(0, y0 + 10), g)
        heap = [(-22, y0 - 1.6)] + [(x, y0 - 1.4 + 1.3 * abs(math.sin(x * .7)) + .5 * math.sin(x * 2.1)) for x in np.linspace(-22, 22, 40)] + [(22, y0 - 1.6)]
        p.poly([(-22, y0 - 4)] + heap + [(22, y0 - 4)], '#7a5030', edge='#d8a060', ew=.2)
    for a, b in ((-25, -22), (22, 25)):
        put(f, bricks(), (a + b) / 2, y0 + 15, span=(a, b))
        put(f, bricks(), (a + b) / 2, y0 + 45, span=(a, b), under=lambda x: np.full_like(x, y0 + 42.))
    put(f, bricks(), 0, y0 + 45, span=(-22, 22), under=lambda x: np.full_like(x, y0 + 42.), tone=(.46, .42, .42))
    put(f, bricks(), 0, y0 + 15, span=(-22, 22), under=lambda x: np.full_like(x, y0 + 42.), tone=(.46, .42, .42))
    with f.world() as p:
        p.box(-22, y0 - 1.6, 22, y0 + 7, '#2a170c', .92)
        p.poly([(-22, y0 - 4)] + heap + [(22, y0 - 4)], '#7a5030', edge='#d8a060', ew=.2)
        for x in (-25, 22):                                                    # iron shoe
            p.poly([(x - .3, y0), (x + 3.3, y0), (x + (2.0 if x < 0 else 1.0), y0 - 2.6)], IRON, edge='#0c0704', ew=.2)
        p.box(-26, y0 + 41.4, 26, y0 + 42.6, '#6a4a30', edge='#1c0f08', ew=.2)
        for n in range(7):                                                      # diggers under the edge
            x = (-19.6, -17, -9, 0, 8, 17, 19.6)[n]
            u = math.sin(f.t * 6 + n)
            lad(p, x, y0 - .9, n, -1 if x < 0 else 1, arms=((-10 + 34 * u * dig, 10 + 30 * u * dig), (-24 + 34 * u * dig, -4 + 30 * u * dig)), lean=6 + 5 * u, h=5.4)
        for x in (-13, 4, 13):
            lamp(p, x, y0 + 5.4, 1.3, 1, f.t + x)
        w = (f.t * 5) % 30                                                      # a bucket goes up
        p.line([(4, y0 + 46), (4, y0 + 2 + w)], '#1c0f08', .25)
        p.poly([(2.6, y0 + 2 + w), (5.4, y0 + 2 + w), (5.0, y0 - .4 + w), (3.0, y0 - .4 + w)], '#7a4a2a', edge='#1c0f08', ew=.2)
        p.line([(-3, y0 + 42), (4, y0 + 47), (11, y0 + 42)], '#4a3020', .8)
        n = int(load)
        for q in range(n):                                                      # bricks on top, 50,000 of them
            c, r_ = q % 24, q // 24
            x = -25 + c * 2.08 + (r_ % 2) * .5
            p.box(x, y0 + 42.6 + r_ * 1.15, x + 1.98, y0 + 43.7 + r_ * 1.15, ('#c2683f', '#a84c30', '#d07c50')[(q * 7) % 3], edge='#3a1810', ew=.12)
        for k in range(5):
            x = -20 + 10 * k + 1.5 * math.sin(f.t * 2 + k)
            y = y0 + 42.6 + (n // 24) * 1.15
            lad(p, x, y, k + 1, 1 if k % 2 else -1, arms=((-20, 30), (-30, 20)), step=.4 * math.sin(f.t * 7 + k))
        for k in range(4):
            guest(p, (-38, -33, 31, 36)[k], 0, k, f.t, face=1 if k < 2 else -1)
    lamps = [(x, y0 + 4, 9, .8) for x in (-13, 4, 13)]
    glim(f, lamps + [(-36, -6, 16, .25), (36, -6, 16, .25)], .44, lambda x: np.where(np.abs(x) < 22, y0 + 10., 0.))
    wet(f, -39)


def s2(f, i):
    u = f.since(2)
    f.view(mix(0, -4, ss((u - 1.9) / .8)), mix(20, 4, ss((u - 1.7) / 1.0)), mix(15.6, 20, ss((u - 1.7) / 1.0)))
    tower(f, .4 * u, 0)
    f.bloom(.4, 180)
    big(f, 2, '50 FEET WIDE', 235, 150, delay=.8, until=2) if u < 2.4 else None


def s3(f, i):
    u = f.since(3)
    a, b = mix(2, 17, ss(u / 1.35)), 17
    jolt = 13 * ss((u - 3.7) / .55)
    load = 24 * 9 * cl((u - 2.0) / 1.6)
    f.view(0, mix(6, 15, ss((u - 1.4) / .9)) - .5 * jolt, mix(17, 15.6, ss((u - 1.4) / .8)))
    f.shake(5 * (u < 1.35) * ss(u / .3) + 9 * max(0, 1 - abs(u - 4.1) * 2.2))
    tower(f, a + jolt, load, 1 if u < 1.4 or u > 3.7 else .3)
    if u < 1.5 or u > 3.7:
        f.puffs(-25, -1, 14, 7, 8, 3.4, '#c9945a', .5, .9, seed=2)
        f.puffs(25, -1, 14, 7, 8, 3.4, '#c9945a', .5, .9, seed=3)
    f.bloom(.4, 180)
    if u < 1.45:
        big(f, 3, 'IT SINKS', 235, 190, delay=.05)
    elif u < 2.3:
        big(f, 3, 'STUCK', 235, 220, (1, .42, .26), delay=1.45)
    else:
        big(f, 3, '50,000 BRICKS', 235, 145, delay=2.3)


# 4, 5 --------------------------------------------------------------------------------------------------
@kept
def oak():
    """Ship timber from very near, in inches."""
    s = Slab(-8, -13, 8, 13, 46)
    n = rock_noise(s.n, s.w, (6, 40), 21, 3)
    s.h = (.10 * np.sin(s.x * 5 + 2.4 * np.sin(s.y * .22) + 1.5 * n) + .10 * n).astype(np.float32)
    for x, y, r_ in ((-5.6, 7.5, 1.0), (5.9, 5.6, .8), (-5.9, -6.6, .9), (6.2, -8.2, 1.1), (3.8, 10.4, .7)):
        s.puff([(x + r_ * math.cos(a), y + r_ * math.sin(a)) for a in np.linspace(0, 6.28, 24)], -3, .1, .1)
        d = np.hypot(s.x - x, s.y - y)
        s.h = np.where(d < r_, -1.6 + .5 * (d / r_) ** 2, s.h).astype(np.float32)
        s.h += .28 * np.exp(-((d - r_ - .06) / .10) ** 2)
    return s.lit(sun=(-.5, .6, .6), stone='#a86a36', dark='#2a140a', seed=22, grain=.03, reach=2.2, bands=.8, soft=1.)


def worm(f, u, shell=0.):
    """It rasps forward with a shell on its head and plasters the wall behind itself."""
    put(f, oak(), 0, 0)
    y = lambda x: .6 * math.sin(x * .55) + .10 * x
    head = mix(-2.2, 2.3, cl(u / 4.6))
    xs = np.linspace(-9, head, 60)
    with f.world() as p:
        mid = [(x, y(x)) for x in xs]
        p.line(mid, '#1c0c05', 4.5)
        p.line(mid, '#efe2c4', 4.0)                                            # its white lining
        p.line(mid, '#2a130a', 3.5)
        p.disc(head + .3, y(head), 2.25, '#1c0c05')
        body = [(x, y(x) + .10 * math.sin(x * 5 - f.t * 7)) for x in np.linspace(-9, head - .7, 60)]
        for w, tone in ((2.7, '#b98a86'), (2.2, '#e2b8a8'), (1.1, '#f6dcc8')):
            p.line([(a, b + (.0 if w > 2 else .28)) for a, b in body], tone, w)
        for q in range(36):
            x = -9 + q * .33 + (f.t * .4) % .33
            if x < head - .9:
                p.line([(x, y(x) - 1.1), (x + .12, y(x) + 1.1)], '#a87470', .06, .6)
        a = 24 * math.sin(f.t * 13)
        with p.at(head + .35, y(head), a):                                      # two halves of a shell, used as a drill
            for s_ in (-1, 1):
                p.poly(curve([(-1.2, .12 * s_), (-.8, 1.35 * s_), (.5, 1.75 * s_), (1.45, .95 * s_), (1.55, .10 * s_)], 8), p.shade(-1, 0, 1.6, 0, [(0, '#fff6de'), (1, '#c9a878')]), edge='#5a3418', ew=.08)
                for q in range(5):
                    p.line(curve([(-.5 + .4 * q, .22 * s_), (-.1 + .36 * q, .9 * s_), (.2 + .26 * q, 1.4 * s_)], 5, False), '#8a6038', .07)
    f.burst(head + 1.8, y(head), f.t - (f.t * 2.2 % 1) / 2.2, 16, 5, '#e8b878', .16, .5, seed=int(f.t * 2.2), gravity=6, up=False)
    glim(f, [(head, y(head) + .5, 6.4, 1.1), (-5, y(-5), 5, .55)], .30)
    f.bloom(.3, 200)


def s4(f, i):
    u = f.since(4)
    f.view(mix(-1, 0, cl(u / 3)), .2, mix(84, 98, cl(u / 3)))
    worm(f, u)
    big(f, 4, 'SHIPWORM', 260, 200, delay=1.0)


def s5(f, i):
    """The worm's shell becomes an iron one."""
    u = f.since(5)
    k = ss((u - 1.15) / .35)
    if k < 1:
        f.view(0, .2, mix(98, 150, ss((u - .9) / .6)))
        worm(f, 2.6 + u)
        big(f, 5, 'A SHELL', 260, 200, delay=.35) if u < 1.15 else None
    if k > 0:
        old = None if k >= 1 else (f._bake(), f.img.copy())[1]
        f.view(mix(36, 34, cl((u - 1.1) / 2)), mix(12, 14.5, k), mix(36, 30, eo((u - 1.1) / 1.2)))
        tunnel_side(f, 40, ship=20)
        glim(f, tunnel_lamps(f, 40), .30, bed_)
        wet(f, -9)
        f.bloom(.5, 170)
        if old is not None:
            f._bake()
            f.img = cv2.addWeighted(f.img, k, old, 1 - k, 0)
        big(f, 5, 'THE SHIELD', 235, 180, delay=1.4)


# 6 -----------------------------------------------------------------------------------------------------
def s6(f, i):
    """One man, one board, four inches."""
    u = f.since(6)
    f.view(mix(37.6, 38.6, ss(u / 1.6)), 16.9, mix(86, 104, ss(u / 1.6)))
    n = 32                                                                        # which board
    out, digging, back = ss(u / .8), cl((u - 1.0) / 1.3), ss((u - 2.7) / .55)
    f.img[:] = (12, 20, 34)
    put(f, earth(), 0, 0)
    with f.world() as p:
        p.box(20, -10, 40, 21.6, '#4a2a16')
        p.box(30, -10, 39.6, 21.2, p.shade(33, 0, 40, 0, [(0, '#5a3218'), (1, '#a86a34')]))
        x = 33.4
        deep = .36 * digging * 1.0
        for q in range(0, 38):
            y = .1 + q * .55
            if q == n:
                p.box(x + 6.6, y, x + 6.6 + deep + .02, y + .52, '#140a05')
                off = out * (1 - back)
                with p.at(x + 6.35 - 3.0 * off, y + .26 - 1.9 * off, -70 * off):
                    p.box(-.26, -.25, .26, .25, '#e0a45c', edge='#3a1e0e', ew=.03)
                    p.box(-.10, -.9, .16, .9, '#e0a45c', off, edge='#3a1e0e', ew=.03)
                continue
            p.box(x + 6.1, y, x + 6.6, y + .50, '#c98f52' if q % 2 else '#b87c42', edge='#3a1e0e', ew=.03)
            p.line([(x + 5.6, y + .25), (x + 6.1, y + .25)], '#8a8274', .10)              # little screws hold the boards
            p.disc(x + 5.62, y + .25, .10, '#c9b48c')
        for xx in (x + .6, x + 5.3):
            p.box(xx - .24, -3, xx + .24, 21.6, p.shade(xx - .24, 0, xx + .24, 0, [(0, '#8a8274'), (.5, '#4a4844'), (1, '#1f1c1a')]), edge='#0c0704', ew=.04)
        for y in (7, 14, 21):
            p.box(x - .4, y - .24, x + 6.0, y + .24, p.shade(0, y + .3, 0, y - .3, [(0, '#a8987c'), (1, '#2a2420')]), edge='#0c0704', ew=.04)
        w = math.sin(f.t * 9) * (1 if .9 < u < 2.5 else .15)
        ax, ay = x + 6.4 + .2 * w, .1 + n * .55 + .25
        lad(p, x + 3.4, 14.2, 1, 1, arms=((22 + 5 * w, 14 + 3 * w), (14 + 5 * w, 8 + 3 * w)), lean=3 + 3 * w, h=5.9)
        p.line([(x + 5.1 + .22 * w, ay - .02), (ax + deep * .8, ay)], '#7a4a2a', .10)
        p.poly([(ax - .1 + deep * .7, ay + .16), (ax + .26 + deep * .7, ay), (ax - .1 + deep * .7, ay - .16)], '#c9d0d4', edge='#0c0704', ew=.03)
        lamp(p, x + 1.6, 19.6, .8, 1, f.t)
        v = math.sin(f.t * 5 + 1)                                                # the man below him
        lad(p, x + 3.2, 7.2, 3, 1, arms=((30 + 20 * v, 44 + 12 * v), (12 + 20 * v, 30 + 12 * v)), lean=3 * v, h=5.9)
        lamp(p, x + 1.6, 12.5, .8, 1, f.t + 2)
        for q in range(12):                                                       # wet clay falls
            v = (f.t * 1.2 + q * .083 * 2) % 1
            if .9 < u < 2.6:
                p.disc(x + 6.0 - .8 * v * (q % 3), ay - 4.4 * v * v, .07 + .05 * (q % 3), '#8a5a34')
    glim(f, [(x + 1.9, 19.0, 3.8, 1.2), (x + 5.6, 17.6, 3.2, .85), (x + 2.2, 11.4, 3.4, .95), (x + 5.8, 10.6, 2.8, .55)], .30)
    with f.world() as p:
        if digging > .05:
            m = cl((u - 1.5) / .3)
            for a in (x + 6.6, x + 6.6 + .36):
                p.line([(a, ay + .5), (a, ay + 1.5)], LAMP, .045, m)
            p.line([(x + 5.7, ay + 1.0), (x + 6.6, ay + 1.0)], LAMP, .06, m)
            p.line([(x + 6.96, ay + 1.0), (x + 7.8, ay + 1.0)], LAMP, .06, m)
    f.bloom(.4, 185)
    big(f, 6, '4 INCHES', 255, 205, delay=1.55)


# 7 -----------------------------------------------------------------------------------------------------
def s7(f, i):
    u = f.since(7)
    face = 62 + 5.2 * ss(u / 1.4) + .8 * u
    f.view(mix(58, 44, ss((u - 1.3) / 1.5)), mix(13.5, 14.5, cl(u / 3)), mix(27, 21.5, ss((u - 1.2) / 1.4)))
    tunnel_side(f, face, ship=40 + 2 * u)
    with f.world() as p:
        b = face - 10.4
        p.line([(b, 0), (b, 22.6)], '#ffb878', .3)
        for k, (y, n) in enumerate(((0, 2), (7.4, 0), (14.2, 4))):                  # bricklayers on a rolling stage
            p.box(b - 7.4, y - .4, b - 1.2, y, '#8a5c38', edge='#1c0f08', ew=.12) if y else None
            w = math.sin(f.t * 6 + k)
            lad(p, b - 3.6, y + (.5 if y == 0 else 0), n, 1, arms=((10 + 24 * w, 24), (-20, 10)), h=5.4)
            p.box(b - 1.4 + .3 * w, y + 3.6 + .6 * w, b - .5 + .3 * w, y + 4.1 + .6 * w, '#d07c50', edge='#3a1810', ew=.08)
        for x in (b - 7.2, b - 1.6):
            p.line([(x, .5), (x, 18)], '#6a4a30', .3)
        barrow(p, b - 14 - 5 * u, .5, f.t, 1, -1, 5.6)
        barrow(p, b - 36 + 5 * u, .5, f.t, 3, 1, 5.6)
    glim(f, tunnel_lamps(f, face) + [(face - 14, 9, 8, .6)], .30, bed_)
    wet(f, -10)
    f.bloom(.5, 170)
    f.arrow((face + 1, 10.5), (face + 7.5, 10.5), GOLD_, 16, f.k(7, .3, .3) * (1 - f.k(7, 1.6, .3)))


# 8 -----------------------------------------------------------------------------------------------------
def torrent(f, x, y0, y1, k, spread=3.4, seed=1):
    """The river falls through a hole."""
    if k <= 0:
        return
    with f.world() as p:
        for n in range(17):
            a = (n / 16 - .5) * 2
            wob = .5 * math.sin(f.t * 13 + n * 2)
            p.line(curve([(x + a * spread * .8, y1), (x + a * spread * .55 + wob, (y0 + y1) / 2), (x + a * spread * (1.0 + .5 * k) + wob, y0)], 6, False), ('#2f9a80', '#8fe0c4', '#d8fff0', '#4fb89c')[n % 4], 1.1 * k, .92)
    f.puffs(x, y0 + 1, 26, 7, spread * 4, 2.6, '#c8f4e2', .5 * k, 1.5, seed=seed)


def s8(f, i):
    u = f.since(8)
    face = 74
    t0 = 1.05
    k = ss((u - t0) / .35)
    fill = 17.5 * ss((u - t0 - .2) / 2.4)
    f.view(mix(66, 52, ss((u - 1.5) / 1.6)), mix(18, 13.5, ss((u - 1.2) / 1.0)), mix(25, 22, ss((u - 1.3) / 1.4)))
    f.shake(8 * max(0, 1 - abs(u - t0 - .1) * 1.6))
    tunnel_side(f, face, water=fill, ship=60, men=u < t0 + .25)
    with f.world() as p:
        if k > 0:
            p.poly(curve([(66 - 3 * k, 21), (65 - 5 * k, 28), (63 - 8 * k, float(bed_(60)) + 1), (72 + 7 * k, float(bed_(76)) + 1), (70 + 4 * k, 28), (69 + 2 * k, 21)], 8), '#1d7f6c')
    if fill > .2:                                                                 # water runs along the tunnel
        run = mix(66, -12, cl((u - t0) / 1.7))
        with f.world() as p:
            xs = np.linspace(run, face - .3, 60)
            lvl = lambda x: fill * cl((x - run) / 14) ** .5 + .5 * math.sin(x * .9 + f.t * 9) * min(1, fill / 4)
            p.poly([(x, max(.2, lvl(x))) for x in xs] + [(face - .3, 0), (run, 0)], p.shade(0, 18, 0, 0, [(0, '#4fc0a0', .93), (1, '#0d5a50', .96)]))
            p.line([(x, max(.2, lvl(x))) for x in xs], '#dcfff0', .5, .95)
    torrent(f, 67, max(1, fill), 30, k)
    with f.world() as p:
        for n in range(7):                                                         # everybody runs, and everybody makes it
            x = 60 - 5.4 * n - 17 * max(0, u - t0)
            if u > t0 - .1:
                lad(p, x, .6, n, -1, step=.95 * math.sin(f.t * 15 + n), arms=((30, 70), (150, 110)), lean=10, h=5.6)
                if n % 3 == 0:
                    lamp(p, x - 2.6, 3.6, .9, 1, f.t + n)
    lamps = [(a, b, c, d * (1 if a < 66 - 24 * max(0, u - t0) or u < t0 else .15)) for a, b, c, d in tunnel_lamps(f, face)]
    lamps += [(60 - 5.4 * n - 17 * max(0, u - t0), 4, 7, .7) for n in (0, 3, 6)] if u > t0 else []
    if k > 0:
        lamps.append((67, 24, 10, .55 * k))
    glim(f, lamps, .33, bed_)
    wet(f, -10)
    f.bloom(.45, 175)
    big(f, 8, 'THE RIVER', 230, 180, (.62, 1, .86), delay=1.05)


# 9, 10 -------------------------------------------------------------------------------------------------
def under(f, hole=1.):
    """On the riverbed: green gloom, the hole, and the tunnel below it."""
    f.sky([(-20, '#0a3a36'), (0, '#0f5a52'), (26, '#2a9a82'), (44, '#8fd0a8')])
    b = lambda x: 1.0 * np.sin(np.asarray(x) * .23) - 5.5 * hole * np.exp(-((np.asarray(x) - 3) / 4.4) ** 2)
    with f.world() as p:
        for n in range(7):
            x = -30 + 9 * n + 2 * math.sin(f.t * .7 + n)
            p.poly([(x, 44), (x + 4, 44), (x - 6, -4), (x - 15, -4)], p.shade(0, 44, 0, -2, [(0, '#e6ffd8', .28), (1, '#e6ffd8', 0)]))
        hull(p, -3, 41.5, f.t, .8)
    put(f, earth(), 30, -34, under=b)
    with f.world() as p:
        for n in range(16):
            x = -26 + 3.6 * n
            if abs(x - 3) > 7:
                p.line(curve([(x, float(b(x)) - .3), (x + .6 * math.sin(f.t * 1.5 + n), 2), (x + 1.2 * math.sin(f.t * 1.5 + n + .6), 4.4)], 5, False), '#2a7a4a', .4)
        for n in range(5):                                                       # fish have a look
            x = 26 - (f.t * 3 + 12 * n) % 56
            y = 10 + 5 * (n % 3) + math.sin(f.t + n)
            w = .4 * math.sin(f.t * 12 + n)
            p.poly(curve([(x - 1.4, y), (x, y + .6), (x + 1.2, y + .1), (x + 2.0, y + .6 + w), (x + 2.0, y - .5 + w), (x + 1.2, y - .1), (x, y - .5)], 5), '#d8e8b0', .9)
    return b


def bell(p, x, y, t):
    """A cast-iron diving bell with a bench, a lamp and air for two."""
    for s in (-1, 1):
        p.line([(x + s * 2.6, y + 11), (x + s * .4, y + 32)], '#1c1410', .3)
    p.line([(x + 1, y + 10.6), (x + 2.6, y + 32)], '#c98a4a', .45)
    body = curve([(x - 4.6, y), (x - 4.3, y + 6.4), (x - 3.2, y + 10.2), (x, y + 11.2), (x + 3.2, y + 10.2), (x + 4.3, y + 6.4), (x + 4.6, y)], 8, False)
    p.poly(body, p.shade(x - 4.6, 0, x + 4.6, 0, [(0, '#8a5a34'), (.3, '#c98f52'), (.7, '#7a4a2a'), (1, '#3a2010')]), edge='#160b06', ew=.35)
    inner = curve([(x - 3.7, y), (x - 3.5, y + 6), (x - 2.5, y + 9.2), (x, y + 10.0), (x + 2.5, y + 9.2), (x + 3.5, y + 6), (x + 3.7, y)], 8, False)
    p.poly(inner, p.shade(0, y + 10, 0, y, [(0, '#ffe09a'), (.6, '#e2923e'), (1, '#8a4a20')]))
    p.box(x - 3.6, y + 2.9, x - 1.4, y + 3.3, '#5a3418')
    p.box(x + 1.4, y + 2.9, x + 3.6, y + 3.3, '#5a3418')


def bag(p, x, y, turn=0., s=1.):
    with p.at(x, y, turn, s):
        p.poly(curve([(-1.3, -.7), (-1.4, .4), (-.6, .85), (.7, .8), (1.4, .3), (1.25, -.7), (0, -.85)], 6), '#c9a468', edge='#4a2e14', ew=.12)
        p.line([(-1.0, .1), (1.0, .2)], '#8a6434', .10)


def s9(f, i):
    u = f.since(9)
    d = ss(u / 2.4)
    f.view(mix(-2, 1, d), mix(17, 8.5, d), mix(18.5, 27, d))
    b = under(f)
    x, y = 2.6 + .5 * math.sin(f.t * .9), mix(22, 1.6, d) + .2 * math.sin(f.t * 1.4)
    f.puffs(x + 5, y, 14, 16, 2, .7, '#e6fff0', .7, .5, seed=4, grow=1.6)
    with f.world() as p:
        bell(p, x, y, f.t)
        lad(p, x - 2.4, y + 3.2, 0, 1, sit=True, arms=((-60, -20), (-70, -40)), h=5.0)
        figure(p, x + 2.3, y + 3.0, 5.2, top='#2f3f58', legs='#d8c49a', skin='#f0c8a0', hair='#2a1810', face=-1, sit=True, hat='#1a1418', arms=((-40, -60), (-70, -70)))
        lamp(p, x - .1, y + 7.6, 1.1, 1, f.t)
        k = f.k(9, 2.4, .4)
        p.line([(x + .3, y + 4.4), (3.0, mix(y + 4, -4.6, k))], '#fff0c4', .16, k)
        p.poly([(x - 1.6, y), (x + 1.6, y), (6.4, -5.8), (-.6, -5.8)], p.shade(0, y, 0, -6, [(0, '#ffd98a', .5 * k), (1, '#ffd98a', .12 * k)]))
    glim(f, [(x, y + 5, 7, 1.0), (3, -4, 5, .5 * d)], .50, None, cool=(.80, 1.0, .94))
    f.bloom(.5, 175)
    note(f, 'THE HOLE', 3.1, -15.5, 104, (1, .77, .33), f.k(9, 2.5, .25))
    big(f, 9, 'ISAMBARD', 235, 185, delay=.35)


def s10(f, i):
    u = f.since(10)
    f.view(1, mix(7, 4, cl(u / 3)), mix(27, 25, cl(u / 3)))
    fill = cl(u / 1.5)
    under(f, 1)
    with f.world() as p:
        spots = [(3 + 1.9 * (q % 4 - 1.5) + .9 * ((q // 4) % 2), -5.6 + 1.25 * (q // 4)) for q in range(20)]
        for q, (x, y) in enumerate(spots):
            v = (u - q * .075) / .55
            if v > 0:
                bag(p, x + 1.5 * (1 - min(1, v)), mix(24, y, min(1, v) ** 1.5), 160 * (1 - min(1, v)) + 14 * math.sin(q * 5), 1.05)
        x, y = -13.5, 1.2
        bell(p, x, y + 1.5 + 4 * ss(u / 3), f.t)
        lamp(p, x, y + 9 + 4 * ss(u / 3), 1.1, 1, f.t)
        p.box(-40, -34, 40, -14, '#2a170c')
    brick_wall(f, -26, 26, -36.4, -14, tone=(.8, .74, .7))
    level = mix(-14.5, -33, ss((u - 1.2) / 1.6))
    with f.world() as p:
        for n in range(3):
            x = -16 + 16 * n
            p.poly([(x - 4.4, -34), (x + 4.4, -34), (x + 4.4, -24)] + [(x + 4.4 * math.cos(a), -24 + 4.4 * math.sin(a)) for a in np.linspace(0, math.pi, 12)], '#3a1c0c', edge='#d08a5a', ew=.5)
        xs = np.linspace(-30, 30, 50)
        p.poly([(x, level + .35 * math.sin(x * .8 + f.t * 5)) for x in xs] + [(30, -36), (-30, -36)], p.shade(0, level, 0, -36, [(0, '#5fd0b0', .85), (1, '#0d5a50', .92)]))
        p.line([(x, level + .35 * math.sin(x * .8 + f.t * 5)) for x in xs], '#e6fff0', .4)
        p.line([(-9, -33), (-9, -15.5), (-30, -15.5)], '#5a4a3a', 1.5)            # pump pipe
        p.line([(-9, -33), (-9, -15.5), (-30, -15.5)], '#c98f52', .7)
        for n in range(3):
            lamp(p, -8 + 16 * n, -19, 1.4, ss((u - 1.3) / .8), f.t + n)
    glim(f, [(-13.5, 12, 8, .9), (3, -2, 8, .5)] + [(-8 + 16 * n, -21, 10, .8 * ss((u - 1.2) / .8)) for n in range(3)], .46, None, cool=(.80, 1.0, .94))
    f.bloom(.45, 180)
    big(f, 10, 'CLAY', 235, 215, delay=.2)


# 11 ----------------------------------------------------------------------------------------------------
def s11(f, i):
    u = f.since(11)
    arcade(f, 4 + 1.6 * u, 1.05)
    lamps_in(f, 4 + 1.6 * u)
    with f.world() as p:
        for n in range(9, -1, -1):                                               # one long table, both sides full
            d = 7.0 + 3.4 * n - 1.2 * u
            if d < 4:
                continue
            x0, y0, k = spot(0, -3.4, d)
            x1, y1, k1 = spot(0, -3.4, d + 3.4)
            for side in (-1, 1):
                gx, gy, gk = spot(2.7 * side, -6, d + 1.6)
                guest(p, gx, gy + .9 * gk, 2 * n + (0 if side < 0 else 1), f.t, 5.3 * gk, -side)
                if side < 0:
                    a = 60 + 24 * math.sin(f.t * 5 + n)
                    p.line([(gx + .5 * gk, gy + 4.5 * gk), (gx + 1.3 * gk, gy + (5.0 + .3 * math.sin(f.t * 5 + n)) * gk)], '#2a2630', .3 * gk)
                    p.poly([(gx + 1.2 * gk, gy + 5.0 * gk), (gx + 1.5 * gk, gy + 5.0 * gk), (gx + 1.6 * gk, gy + 5.6 * gk), (gx + 1.1 * gk, gy + 5.6 * gk)], '#ffe9a8')
            p.poly([(x0 - 2.0 * k, y0), (x0 + 2.0 * k, y0), (x1 + 2.0 * k1, y1), (x1 - 2.0 * k1, y1)], '#fff6e0', edge='#c9a878', ew=.03 * k)
            p.poly([(x0 - 2.0 * k, y0), (x0 + 2.0 * k, y0), (x0 + 2.0 * k, y0 - 1.6 * k), (x0 - 2.0 * k, y0 - 1.6 * k)], '#d8c4a0')
            m = (x0, y0 + .1 * k)
            p.line([m, (m[0], m[1] + 1.5 * k)], '#e2b23c', .14 * k)                  # candlesticks
            for q in (-.6, 0, .6):
                p.line([(m[0], m[1] + 1.0 * k), (m[0] + q * k, m[1] + 1.5 * k)], '#e2b23c', .09 * k)
                p.line([(m[0] + q * k, m[1] + 1.5 * k), (m[0] + q * k, m[1] + 2.1 * k)], '#fffaf0', .13 * k)
                p.lamp(m[0] + q * k, m[1] + 2.4 * k, 1.5 * k, LAMP, .5 * flick(f.t, n + q))
                p.disc(m[0] + q * k, m[1] + 2.3 * k, .10 * k, '#ffffff', squash=1.8)
            for q in (-1.4, 1.4):
                p.disc(m[0] + q * k, m[1] + .02 * k, .42 * k, '#ffffff', edge='#c9a878', ew=.04 * k, squash=.4)
    f.bloom(.5, 185)
    big(f, 11, 'A BANQUET', 215, 185, delay=.1)


# 12, 13 ------------------------------------------------------------------------------------------------
def horseshoe(k, x0=0., y0=0., grow=1., n=26):
    """The cross-section of the tunnel at k pixels a foot."""
    pts = [(-7, -6), (7, -6), (7, 4)] + [(7 * math.cos(a), 4 + 7 * math.sin(a)) for a in np.linspace(0, math.pi, n)] + [(-7, 4)]
    return [(x0 + x * k * grow, y0 + y * k * grow) for x, y in pts]


def s12(f, i):
    u = f.since(12)
    t0 = 1.0
    d = mix(75, 6.0, cl((u - t0) / 1.55) ** .75) if u > t0 else 75
    arcade(f, 60 + 2 * u, 1.0 if u < t0 else mix(1.0, .55, cl((u - t0) / 1.4)))
    lamps_in(f, 60 + 2 * u, 1 if u < t0 + .9 else .0)
    f.shake(7 * ss((u - t0) / .8))
    if u > t0:
        x, y, k = spot(0, 0, d)
        with f.world() as p:
            wall = horseshoe(k)
            p.poly(wall, p.shade(0, 11 * k, 0, -6 * k, [(0, '#0d4a44'), (.4, '#1d8a74'), (.75, '#4fc0a0'), (1, '#0d4a44')]))
            with p.clip(wall):
                r = np.random.default_rng(7)
                for a, b, c in r.random((70, 3)):
                    q = ((b + f.t * (.7 + c)) % 1)
                    yy = mix(11, -6, q)
                    xx = -7 + 14 * a + math.sin(f.t * 5 + 9 * a)
                    p.line(curve([(xx * k, yy * k), ((xx + .5) * k, (yy - 1.0) * k), ((xx - .2) * k, (yy - 2.2) * k)], 5, False), '#bff5e0', (.14 + .3 * c) * k, .75)
                for n in range(15):
                    a = -7 + n
                    yy = -4.4 + 1.6 * abs(math.sin(f.t * 7 + n * 1.7))
                    for q in range(4):
                        p.disc((a + .5 * math.cos(q * 2 + n)) * k, (yy + .5 * math.sin(q * 2.3 + n) - .5 * q) * k, (.62 - .10 * q) * k, ('#6fc8ae', '#a8e8d2', '#d8fff0', '#8fdcc4')[q], .9)
        fd = max(6.5, d * .62)                                                        # men in front of it
        with f.world() as p:
            for n in range(5):
                x, y, k = spot(-4 + 2.0 * n, -6, fd + 1.6 * (n % 3))
                if d > 6.2:
                    figure(p, x, y, 5.6 * k, top=COATS[n][0], legs=COATS[n][1], skin='#e0b088', hair=COATS[n][2], face=1 if n % 2 else -1, step=.95 * math.sin(f.t * 15 + n), arms=((70, 110), (130, 100)), lean=5)
                    if n == 2:
                        lamp(p, x + 1.8 * k, y + 5.8 * k, .95 * k, 1, f.t)
        f.veil((.04, .22, .19), .78 * ss((u - 2.6) / .5))
    f.bloom(.25, 205)
    big(f, 12, 'IT IS BACK', 230, 185, (.62, 1, .86), delay=1.35)


def s13(f, i):
    """Six lamps on black water. One after the other goes out."""
    u = f.since(13)
    f.view(0, 0, 40 + .8 * u)
    f.sky([(-24, '#04100e'), (-1.2, '#0a2622'), (-1, '#0d0906'), (24, '#080504')])
    put(f, bricks(), 0, 13.4, under=lambda x: np.full_like(x, 24.), tone=(.50, .42, .36))
    with f.world() as p:
        p.poly(horseshoe(1.35, 0, 4.6), '#050302', .72)
        p.poly([(-20, -1), (20, -1), (20, -30), (-20, -30)], p.shade(0, -1, 0, -24, [(0, '#12403a'), (1, '#030d0c')]))
        for n in range(26):
            y = -1.6 - .8 * n
            w = 2 + (n * 7 % 5)
            x = -11 + (n * 5.3) % 22 + .5 * math.sin(f.t + n)
            p.line([(x - w, y), (x + w, y)], '#2f7a6a', .10, .5)
        lamps = []
        for n in range(6):
            x = -10 + 4 * n
            on = 1 - ss((u - .25 - .16 * n) / .28)
            y = .35 + .16 * math.sin(f.t * 1.5 + n)
            p.poly([(x - 1.0, y - 1.3), (x + 1.0, y - 1.3), (x + .8, y - 1.8), (x - .8, y - 1.8)], '#5a3a20', edge='#160b06', ew=.08)
            lamp(p, x, y, 1.5, on, f.t + n)
            if on > 0:
                p.poly([(x - .4, -2.0), (x + .4, -2.0), (x + 1.1, -11), (x - 1.1, -11)], p.shade(0, -2, 0, -11, [(0, '#ffc25a', .55 * on), (1, '#ffc25a', 0)]))
            lamps.append((x, y, 4.4, .95 * on))
            v = u - .4 - .16 * n
            if 0 < v < 1.6:
                p.disc(x + .2 * math.sin(v * 4), y + 1 + 2.4 * v, .3 + .4 * v, '#b8a890', .30 * (1 - v / 1.6))
        k = ss((u - 1.15) / .7)                                                      # one survivor is carried out
        x = mix(17, 5.5, k)
        if k > 0:
            p.box(x - 5.5, 2.3 - 1.2, x + 5.5, 1.5, '#5a3a20', edge='#160b06', ew=.08)
            figure(p, x - 3.4, 1.5, 5.6, top=COATS[0][0], legs=COATS[0][1], skin='#e0b088', hair=COATS[0][2], face=-1, arms=((-40, -10), (-60, -30)))
            figure(p, x + 3.6, 1.5, 5.6, top=COATS[2][0], legs=COATS[2][1], skin='#e0b088', hair=COATS[2][2], face=-1, arms=((-40, -190), (-60, -170)))
            with p.at(x - 2.4, 4.4, -90):
                figure(p, 0, 0, 5.0, top='#2f3f58', legs='#d8c49a', skin='#f0c8a0', hair='#2a1810', arms=((-80, -84), (-88, -88)))
            lamp(p, x - 5.4, 5.0, 1.3, 1, f.t)
            p.poly([(x - 5.8, -2.0), (x - 5.0, -2.0), (x - 4.0, -14), (x - 6.8, -14)], p.shade(0, -2, 0, -14, [(0, '#ffc25a', .6 * k), (1, '#ffc25a', 0)]))
            lamps.append((x - 3, 4.4, 7.5, 1.25 * k))
    glim(f, lamps, .62)
    f.bloom(.45, 180)


# 14 ----------------------------------------------------------------------------------------------------
def s14(f, i):
    """The arch is closed, brick by brick, and the years go by."""
    u = f.since(14)
    f.view(0, 0, 62)
    arcade(f, 30, .75)
    lamps_in(f, 30, .5)
    f.view(0, 0, 62, VY)
    done = cl((u - .1) / 1.7) * 1.02
    rows, wide = 40, 16
    with f.world() as p:
        shape = horseshoe(1.0)
        c = p.c
        for r_ in range(rows):
            y = -6 + r_ * .44
            for q in range(wide):
                n = r_ * wide + q
                if n > done * rows * wide:
                    break
                x = -7.6 + q * 1.0 - (r_ % 2) * .5
                if y > 4 and math.hypot(max(abs(x), abs(x + .95)), y + .4 - 4) > 7.4:
                    continue
                k = cl((done * rows * wide - n) / 26)
                p.box(x, y + 1.6 * (1 - k), x + .94, y + .39 + 1.6 * (1 - k), mix_hex('#8a4a30', '#c87048', HASH[r_, q]), k, edge='#2a120a', ew=.05)
    # the arch in front of the new wall
    with f.world() as p:
        a_, b_ = horseshoe(1.0), horseshoe(1.0, grow=1.16)
        b_ = [(x, max(y, -6)) for x, y in b_]
        for q in np.linspace(0, math.pi, 30):
            p.poly([(7 * math.cos(q), 4 + 7 * math.sin(q)), (8.6 * math.cos(q), 4 + 8.6 * math.sin(q)), (8.6 * math.cos(q + .092), 4 + 8.6 * math.sin(q + .092)), (7 * math.cos(q + .092), 4 + 7 * math.sin(q + .092))], '#b8613f', edge='#2a120a', ew=.06)
    put(f, bricks(), 0, 0, span=(-12, -7), tone=(.9, .85, .8))
    put(f, bricks(), 0, 0, span=(7, 12), tone=(.9, .85, .8))
    with f.world() as p:
        p.box(-12, -20, 12, -6, '#5a4030')
        for x in range(-12, 13, 3):
            p.line([(x, -6), (x * 1.9, -20)], '#2a1a10', .12)
        for y in (-7.4, -9.6, -13):
            p.line([(-14, y), (14, y)], '#2a1a10', .12)
        for n in range(3):
            w = math.sin(f.t * 7 + n)
            go = 1.6 * max(0, u - 2.0) * (n - 1.2)
            lad(p, (-5.4, 0, 5.2)[n] + go, -6.9 - .4 * (n % 2), n, 1 if n % 2 else -1, arms=((40 + 30 * w, 60), (20, 40)) if u < 2 else ((-70, -60), (-100, -100)), step=.6 * math.sin(f.t * 7) if u > 2 else 0)
        lamp(p, -8.2, 1.6, 1.4, 1, f.t)
        lamp(p, 8.2, 1.6, 1.4, 1, f.t + 1)
        for n in range(3):
            v = (f.t * .6 + n * .3) % 1
            p.disc((-6, 3, 7)[n], 9 - 14 * v * v, .10, '#9fe8cc')
    glim(f, [(-8, 1, 7, 1.0), (8, 1, 7, 1.0), (0, -8, 8, .45)], .26)
    f.bloom(.4, 185)
    y = int(np.interp(u, [1.35, 2.5], [1828, 1835]))
    big(f, 14, str(y), 250, 230, delay=1.3) if u > 1.3 else None


# 15 ----------------------------------------------------------------------------------------------------
@kept
def pound():
    """A gold coin of no real kind: a crown and a ring of dots."""
    s = Slab(-1.1, -1.1, 1.1, 1.1, 110)
    ring = lambda r_: [(r_ * math.cos(a), r_ * math.sin(a)) for a in np.linspace(0, 6.283, 60)[:-1]]
    s.puff(ring(1.0), 0, .10, .08)
    s.puff(ring(.86), .02, .02, .02)
    d = np.hypot(s.x, s.y)
    s.h = np.where(d < .86, .05, s.h).astype(np.float32)
    for a in np.linspace(0, 6.283, 41)[:-1]:
        s.ball(.78 * math.cos(a), .78 * math.sin(a), .03, .03, .05, .05)
    s.puff([(-.5, -.34), (.5, -.34), (.58, .30), (.26, .02), (0, .48), (-.26, .02), (-.58, .30)], .05, .07, .10)
    for x, y in ((-.58, .34), (0, .54), (.58, .34)):
        s.ball(x, y, .08, .08, .06, .08)
    return s.lit(sun=(-.5, .6, .62), stone='#f2b83a', dark='#5a2a0c', seed=3, grain=.004, reach=.5, bands=0, lift=1.1, soft=1.)


def s15(f, i):
    u = f.since(15)
    f.view(0, mix(16, 8, ss((u - 1.2) / 1.6)), mix(19, 20.5, cl(u / 3)))
    f.img[:] = (10, 16, 26)
    for y in (-15, 15, 45, 75):
        put(f, bricks(), 0, y, tone=(.62, .54, .48))
    with f.world() as p:                                                        # down the round shaft
        for n in range(14):
            y = -14 + 6 * n
            p.line(curve([(-30, y + 3), (0, y), (30, y + 3)], 10, False), '#2a120a', .35, .8)
            p.line([(-26 + (n * 9) % 52, y + 1), (-20 + (n * 9) % 52, y + 6.5)], '#7a5030', .8, .0)
        p.poly([(-24, 70), (24, 70), (15, -14), (-15, -14)], p.shade(0, 70, 0, -14, [(0, '#ffe9b8', .42), (1, '#ffe9b8', .05)]))
        p.box(-30, -40, 30, -12, '#4a3020')
        p.poly(horseshoe(1.0, 0, -7.2, 1.0), '#140a05', edge='#c87048', ew=.8)
        lower = mix(46, 4, ss((u - 1.1) / 2.0))
        for x in (-9, 9):
            p.line([(x, lower + 22), (x, 80)], '#1c120c', .5)
    for n in range(46):                                                         # the loan comes first
        q = HASH[n, 7]
        v = (u - .1 - 1.7 * n / 46) / 1.0
        if 0 < v < 1.4:
            x = -20 + 40 * q
            y = 62 - 60 * v ** 1.6
            if y > -11:
                put(f, pound(), x, y, 300 * v * (1 if n % 2 else -1), 1.9 + .9 * HASH[n, 8])
    with f.world() as p:
        with p.at(0, lower, 1.2 * math.sin(f.t * 1.4), 1.35):                              # three frames of the new shield
            for k in range(5):
                x = -8 + 4 * k
                p.box(x - .4, 0, x + .4, 20, p.shade(x - .4, 0, x + .4, 0, [(0, '#c9d0cc'), (.5, '#6a7478'), (1, '#23282c')]), edge='#0c0704', ew=.1)
            for y in (0, 6.6, 13.3, 20):
                p.box(-9, y - .4, 9, y + .4, '#8a9290', edge='#0c0704', ew=.1)
        for k in range(4):
            lad(p, (-17, -11, 12, 17)[k], -13.2, k, 1 if k < 2 else -1, arms=((70, 84), (100, 96)), h=6)
        grown = ss((u - .5) / 1.6)                                                  # a heap of gold in front of us
        coins = sorted(((-28 + 56 * HASH[q, 11], HASH[q, 12], HASH[q, 13]) for q in range(250)), key=lambda c: -c[1])
        for a, b, c in coins:
            top = -20 + 7 * math.exp(-(a / 13) ** 2)
            y = mix(-44, top - 24 * (1 - b) , grown)
            p.disc(a, y, 2.0, '#8a4a12', squash=.5)
            p.disc(a, y + .45, 1.95, '#e2a52c', edge='#6a3a0c', ew=.16, squash=.5)
            p.disc(a, y + .5, 1.35, ('#ffd668', '#ffe08a', '#f2bc42')[int(c * 3)], squash=.5)
        lamp(p, -13.5, -4, 1.7, 1, f.t)
        lamp(p, 13.5, -4, 1.7, 1, f.t + 1)
    glim(f, [(-13, -6, 12, .9), (13, -6, 12, .9), (0, 60, 30, .8), (0, lower + 14, 17, .75), (0, -26, 20, .75 * ss(u))], .34)
    f.bloom(.45, 185)
    big(f, 15, 'A LOAN', 235, 215, delay=.4) if u < 1.9 else big(f, 15, 'A NEW SHIELD', 235, 150, delay=1.9)


# 16 ----------------------------------------------------------------------------------------------------
def s16(f, i):
    """Along the river: three more floods, and the iron does not stop."""
    u = f.since(16)
    face = 150 + 62 * cl(u / 3.4)
    hits = ((.25, '1837'), (1.2, '1838'), (2.1, '1840'))
    f.view(face - 14, 15.5, 21.5)
    shake = sum(max(0, 1 - abs(u - t0 - .15) * 3) for t0, _ in hits)
    f.shake(6 * shake)
    tunnel_side(f, face, ship=face - 8, dig=.5)
    fill = 0.
    for n, (t0, year) in enumerate(hits):
        x = 150 + 62 * cl((t0 + .1) / 3.4) - 12
        k = ss((u - t0) / .2) * (1 - ss((u - t0 - .62) / .3))
        fill = max(fill, 6.5 * ss((u - t0) / .35) * (1 - ss((u - t0 - .45) / .5)))
        if u > t0:
            with f.world() as p:
                p.poly(curve([(x - 2, 21), (x - 4, 28), (x - 5, float(bed_(x)) + .8), (x + 5, float(bed_(x)) + .8), (x + 4, 28), (x + 2, 21)], 6), '#1d7f6c' if k > .3 else '#b8905a')
                if k <= .3:
                    for q in range(7):
                        bag(p, x - 2.6 + 1.7 * (q % 4), 24 + 3.0 * (q // 4) + 3, 20 * math.sin(q * 3), 1.1)
            torrent(f, x, max(1, fill), 29, k, 2.4, n)
            note(f, year, x, 42, 140, (1, .77, .33), ss((u - t0) / .15) * (1 - ss((u - t0 - .75) / .15) if n < 2 else 1))
    if fill > .3:
        with f.world() as p:
            xs = np.linspace(face - 60, face - .3, 50)
            p.poly([(x, fill * .8 + .45 * math.sin(x * .8 + f.t * 8)) for x in xs] + [(face - .3, 0), (face - 60, 0)], p.shade(0, 7, 0, 0, [(0, '#4fc0a0', .9), (1, '#0d5a50', .95)]))
            p.line([(x, fill * .8 + .45 * math.sin(x * .8 + f.t * 8)) for x in xs], '#dcfff0', .4)
    glim(f, tunnel_lamps(f, face) + [(face - 20, 24, 12, .3)], .33, bed_)
    wet(f, -9)
    f.bloom(.45, 178)


# 17 ----------------------------------------------------------------------------------------------------
def crowd_in(f, cam, n_, speed, seed=2, far=70., h=5.6):
    """People strolling both ways."""
    r = np.random.default_rng(seed)
    everyone = []
    for n, (a, b, c) in enumerate(r.random((n_, 3))):
        way = 1 if n % 2 else -1
        d = 5.5 + (b * far + way * speed * (.7 + .6 * c) * f.t - cam * 0) % far
        everyone.append((d, n, way, a))
    with f.world() as p:
        for d, n, way, a in sorted(everyone, reverse=True):
            x, y, k = spot((-5.2 + 4.2 * a) if way > 0 else (1.0 + 4.2 * a), -6, d)
            p.disc(x, y, 1.0 * k, '#0c0704', .45, squash=.22)
            guest(p, x, y, n, f.t, h * k * (.92 + .1 * a), 1 if (n // 2) % 2 else -1, .5 * math.sin(f.t * 6 + n))


def s17(f, i):
    u = f.since(17)
    k = eo(u / 1.8)
    arcade(f, 10 + 5 * k + 1.5 * u, 1.25, end=1.0 * k)
    lamps_in(f, 10 + 5 * k + 1.5 * u)
    crowd_in(f, 0, 26, 2.2, 5)
    with f.world() as p:                                                          # bunting, and hats in the air
        for m in range(3, 0, -1):
            d = 8 * m
            for n in range(9):
                a = math.pi * (n + .5) / 9
                x, y, q = spot(6.4 * math.cos(a), 3.6 + 5.4 * math.sin(a) + .2 * math.sin(f.t * 5 + n), d)
                p.poly([(x - .55 * q, y + .5 * q), (x + .55 * q, y + .5 * q), (x, y - .7 * q)], ('#c0482c', '#f3e0b0', '#3f7f8a')[n % 3], edge='#2a120a', ew=.05 * q)
        for n in range(6):
            v = (u * .9 + n * .17) % 1
            x, y, q = spot(-5 + 2 * n, -.4 + 7 * v * (1 - v) * 2, 12 + 2 * (n % 3))
            with p.at(x, y, 260 * v):
                p.box(-.5 * q, -.1 * q, .5 * q, .02 * q, '#17121a')
                p.box(-.32 * q, 0, .32 * q, .7 * q, '#17121a')
    f.bloom(.5, 185)
    big(f, 17, '1843', 240, 250, delay=.05)


# 18 ----------------------------------------------------------------------------------------------------
def horse(p, x, y, t, s=1.):
    with p.at(x, y, 0, s):
        c = '#7a4a2c'
        for a, w in ((-3.0, 1), (-2.2, -1), (2.4, -1), (3.1, 1)):
            q = .25 * math.sin(t * 5) * w
            p.line([(a, 4.0), (a + q, 2.0), (a + 1.5 * q, .1)], '#5a341e', .62)
        p.poly(curve([(-3.9, 4.6), (-3.6, 6.3), (-1, 6.0), (2.2, 6.3), (3.9, 6.0), (3.8, 4.2), (0, 3.5), (-3.2, 3.6)], 8), c, edge='#2a140a', ew=.12)
        p.poly(curve([(2.6, 6.0), (4.6, 8.8), (5.4, 9.2), (6.6, 7.6), (6.2, 7.0), (5.2, 7.5), (4.4, 5.2)], 8), c, edge='#2a140a', ew=.12)
        p.line(curve([(2.4, 6.4), (3.6, 7.9), (4.6, 9.0)], 6, False), '#2a140a', .5)
        p.line(curve([(-3.8, 6.0), (-4.7, 4.8), (-4.5, 3.0)], 6, False), '#2a140a', .5)


def s18(f, i):
    """A wagon stands at the edge of a fifty-foot hole with nothing but stairs."""
    u = f.since(18)
    f.view(mix(-9, 0, ss((u - 1.3) / 1.4)), mix(6, -12, ss((u - 1.3) / 1.5)), mix(24, 16.5, ss((u - 1.2) / 1.6)))
    f.sky([(-2, '#f0b468'), (16, '#d98a56'), (44, '#8a5652'), (90, '#3a2a3c')])
    with f.world() as p:
        p.lamp(20, 20, 40, '#ffe0a0', .7)
        skyline(p, 0, f.t, '#6a4a48')
    put(f, earth(), 0, -36, under=lambda x: np.where((np.abs(x - 7) < 18), -99., 0.))
    for y in (-15, -45, -75):
        put(f, bricks(), 7, y, span=(-14, 28), tone=(.62, .55, .52), under=lambda x: np.full_like(x, 0.))
        put(f, bricks(), 7, y, span=(-14, -11), under=lambda x: np.full_like(x, 1.2))
        put(f, bricks(), 7, y, span=(25, 28), under=lambda x: np.full_like(x, 1.2))
    with f.world() as p:
        p.box(-14, -80, 28, -58, '#8a6040')
        for q in range(8):
            p.line([(-14, -59 - 2.4 * q), (28, -59 - 2.4 * q)], '#3a2414', .2)
        for q in range(6):
            guest(p, -9 + 6.6 * q + math.sin(f.t + q), -61.5 - 2 * (q % 2), q, f.t, 6, 1 if q % 2 else -1, .4 * math.sin(f.t * 6 + q))
        p.poly(horseshoe(1.0, 7, -52), '#140a05', edge='#c87048', ew=.9)
        p.lamp(7, -50, 9, LAMP, .8)
        for n in range(5):                                                        # stairs all the way down
            y0, y1 = -11.6 * n, -11.6 * (n + 1)
            a, b = (-10, 21) if n % 2 == 0 else (21, -10)
            for q in range(12):
                x = mix(a, b, q / 11)
                y = mix(y0, y1, q / 11)
                p.box(x - 1.5, y - .9, x + 1.5, y, '#c98f52', edge='#3a1e0e', ew=.12)
            p.line([(a, y0 + 3), (b, y1 + 3)], '#e0b070', .35)
            for q in range(4):
                v = (q / 4 + f.t * .05) % 1
                guest(p, mix(a, b, v), mix(y0, y1, v) + .1, n * 3 + q, f.t, 5.0, 1 if b > a else -1, .5 * math.sin(f.t * 6 + q))
            lamp(p, 24 if n % 2 == 0 else -10, y1 + 6, 1.4, 1, f.t + n)
        # the wagon does not fit
        x = -28 + 1.0 * min(u, 1.2)
        horse(p, x + 8, 0, f.t if u < 1.2 else 0, 1.0)
        p.line([(x + 1, 3.2), (x + 5, 4.2)], '#3a2414', .4)
        p.poly([(x - 12, 3.2), (x + 1, 3.2), (x + 1.6, 7.4), (x - 12.6, 7.4)], '#8a5c34', edge='#2a140a', ew=.25)
        for q in range(6):
            p.disc(x - 10.6 + 2.0 * q, 8.2 + .5 * (q % 2), 1.2, '#c9a468', edge='#4a2e14', ew=.15)
        for w in (x - 9, x - 1.4):
            p.disc(w, 2.1, 2.1, None, edge='#3a2010', ew=.5)
            for q in range(6):
                a = q * math.pi / 3 - .5 * min(u, 1.2)
                p.line([(w, 2.1), (w + 1.9 * math.cos(a), 2.1 + 1.9 * math.sin(a))], '#3a2010', .22)
        lad(p, x + 13.6, 0, 4, 1, arms=((60 + 10 * math.sin(f.t * 5), 110), (-60, -40)), h=5.8)
        k = f.k(18, 1.8, .5)                                                       # the ramp that never came
        ramp = [(-33 + 3 * q, -1.2 * q) for q in range(8)]
    lamps = [(24 if n % 2 == 0 else -10, -11.6 * (n + 1) + 6, 12, .75) for n in range(5)] + [(7, -52, 15, 1.1)]
    glim(f, lamps, .42, lambda x: np.where(np.abs(x - 7) < 18, -5., 0.))
    f.bloom(.4, 180)
    big(f, 18, 'NO RAMPS', 235, 200, (1, .50, .30), delay=1.6)


# 19, 20 ------------------------------------------------------------------------------------------------
def s19(f, i):
    u = f.since(19)
    cam = 40 + 3.4 * u
    arcade(f, cam, 1.2, end=.5)
    lamps_in(f, cam)
    with f.world() as p:                                                           # stalls under the arches
        for m in range(4, 0, -1):
            for side in (-1, 1):
                d = 18 * m - 9 - (cam % 18) + 18 * 0
                if d < 5:
                    continue
                x, y, k = spot(6.2 * side, -6, d)
                p.poly([(x - 1.5 * k, y), (x + 1.5 * k, y), (x + 1.5 * k, y + 3 * k), (x - 1.5 * k, y + 3 * k)], '#6a3a20', edge='#1c0f08', ew=.08 * k)
                for q in range(4):
                    p.poly([(x + (-1.8 + .9 * q) * k, y + 6.4 * k), (x + (-.9 + .9 * q) * k, y + 6.4 * k), (x + (-.9 + .9 * q) * k, y + 7.6 * k), (x + (-1.8 + .9 * q) * k, y + 7.6 * k)], '#c0482c' if q % 2 else '#f3e0b0')
                for q in range(4):
                    p.disc(x + (-1.1 + .7 * q) * k, y + 3.3 * k, .26 * k, ('#ffd668', '#8fe0c4', '#e88a6a', '#fff2c4')[q])
    crowd_in(f, 0, 64, 2.4, 3, 60)
    f.bloom(.45, 185)
    c = int(np.interp(u, [.8, 2.4], [0, 1000000]) // 1000 * 1000)
    big(f, 19, f'{c:,}', 235, 215, delay=.75) if u > .75 else None


def s20(f, i):
    u = f.since(20)
    d = mix(120, 3.4, cl(u / 1.62) ** .6)
    arcade(f, 20 + 2 * u, .8, rails=True)
    f.shake(5 * ss((u - .6) / 1.0))
    x, y, k = spot(0, 0, max(d, 3.4))
    with f.world() as p:
        for r_, a in ((26, .30), (11, .5)):
            p.lamp(0, -2 * k, min(1500, r_ * k), '#fff0c4', a)
        s_ = curve([(-4.3, -5.2), (-4.5, 0), (-4.1, 4.0), (-2.8, 5.4), (2.8, 5.4), (4.1, 4.0), (4.5, 0), (4.3, -5.2)], 6, False)
        p.poly([(a * k, b * k) for a, b in s_], p.shade(0, 5 * k, 0, -5 * k, [(0, '#f4f4ee'), (.55, '#dfe2dc'), (1, '#9aa09c')]), edge='#1c1a1a', ew=.10 * k)
        p.poly([(a * k, b * k) for a, b in ((-3.7, .2), (3.7, .2), (3.4, 3.7), (2.4, 4.6), (-2.4, 4.6), (-3.4, 3.7))], '#1a2430')
        p.poly([(a * k, b * k) for a, b in ((-3.3, .6), (-.7, .6), (-1.6, 4.0), (-3.0, 3.4))], '#5a7a8a', .6)
        p.box(-4.4 * k, -3.6 * k, 4.4 * k, -.4 * k, '#ee7a22')
        for a in (-3.2, 3.2):
            p.lamp(a * k, -2.3 * k, 2.4 * k, '#ffffff', .8)
            p.disc(a * k, -2.3 * k, .55 * k, '#ffffff')
        p.disc(1.6 * k, 1.9 * k, .55 * k, '#d8a888')
        p.poly([(a * k, b * k) for a, b in ((.7, .3), (2.6, .3), (2.2, 1.6), (1.1, 1.6))], '#2f4a6a')
    f.bloom(.5, 195)
    big(f, 20, 'TODAY', 235, 230, delay=.05)


# 21, 22 ------------------------------------------------------------------------------------------------
@kept
def penny():
    """One old copper penny, with nothing on it but its price."""
    s = Slab(-1.1, -1.1, 1.1, 1.1, 300)
    ring = lambda r_: [(r_ * math.cos(a), r_ * math.sin(a)) for a in np.linspace(0, 6.283, 90)[:-1]]
    s.puff(ring(1.0), 0, .10, .06)
    d = np.hypot(s.x, s.y)
    s.h = np.where(d < .90, .055, s.h).astype(np.float32)
    for a in np.linspace(0, 6.283, 73)[:-1]:
        s.ball(.86 * math.cos(a), .86 * math.sin(a), .018, .018, .05, .03)
    m = np.zeros((s.n, s.w), np.uint8)
    surface = C.ImageSurface(C.FORMAT_ARGB32, s.w, s.n)
    c = C.Context(surface)
    c.select_font_face('Special Elite')
    for text, size, y in (('ONE', .46, .16), ('PENNY', .46, -.26), ('1843', .27, -.60)):
        c.set_font_size(size * 300)
        c.move_to(s.w / 2 - c.text_extents(text)[4] / 2, (1.1 - y) * 300)
        c.set_source_rgba(1, 1, 1, 1)
        c.show_text(text)
    surface.flush()
    m = np.frombuffer(surface.get_data(), np.uint8).reshape(s.n, s.w, 4)[:, :, 3]
    k = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 3.0)
    s.h += .055 * k
    for q in (-1, 1):                                                           # a laurel above
        pts = curve([(q * .10, .56), (q * .34, .60), (q * .56, .48), (q * .68, .28)], 8, False)
        s.ridge(pts, .02, .04)
        for x, y in pts[::4]:
            s.ball(x, y + .05, .055, .035, .055, .05)
            s.ball(x + q * .03, y - .05, .05, .03, .055, .05)
    s.h += .004 * rock_noise(s.n, s.w, (9, 9), 8, 4)
    return s.lit(sun=(-.5, .6, .62), stone='#d9824a', dark='#4a1c10', seed=4, grain=.003, reach=.5, bands=0, lift=1.15, soft=1.4)


def counter(f, z=100):
    """The desk at the head of the stairs, seen from above."""
    f.view(0, 0, z)
    f.img[:] = (18, 34, 58)
    with f.world() as p:
        for n in range(12):
            y = -12 + 2.1 * n
            v = .86 + .2 * HASH[n, 5]
            p.box(-7, y, 7, y + 2.1, (.42 * v, .24 * v, .13 * v))
            for q in range(5):
                p.line(curve([(-7, y + .3 + .36 * q), (-2, y + .36 + .36 * q + .1 * HASH[n, q]), (3, y + .3 + .36 * q), (7, y + .34 + .36 * q)], 6, False), '#2a140a', .025, .7)
            p.line([(-7, y), (7, y)], '#160a05', .06)


def s21(f, i):
    u = f.since(21)
    counter(f, 92)
    with f.world() as p:                                                            # the books of the company
        with p.at(0, .6, -3):
            p.box(-4.9, -5.9, 5.3, 6.3, '#0c0603', .5)
            p.box(-5.1, -5.6, 5.0, 6.6, '#5a2418', edge='#1c0a06', ew=.08)
            p.box(-4.8, -5.3, 4.7, 6.4, '#f0dcae', edge='#a87c46', ew=.04)
            for n in range(15):
                y = 5.4 - .66 * n
                p.line([(-4.5, y), (4.4, y)], '#b8945a', .025)
            for x in (-3.4, 1.4, 3.3):
                p.line([(x, 6.3), (x, -5.2)], '#c0683c', .03)
            r = np.random.default_rng(2)
            for n in range(9):
                k = cl((u - .06 * n) / .3)
                y = 5.5 - .66 * n
                x, end = -3.2, -3.2 + (2.6 + 1.6 * HASH[n, 2]) * k
                while x < end:
                    w = r.uniform(.12, .3)
                    p.line(curve([(x, y), (x + w * .4, y + .22), (x + w, y + .02)], 4, False), '#3a2414', .05)
                    x += w
                if k > .5:
                    for q in range(4):
                        p.line([(1.7 + .34 * q, y), (1.8 + .34 * q, y + .28)], '#3a2414', .05)
    for n in range(40):                                                            # and all of it in gold
        t0 = .5 + 1.5 * n / 40
        v = cl((u - t0) / .30)
        if v > 0:
            c, r_ = n % 8, n // 8
            x, y = -4.6 + 1.32 * c + .3 * HASH[n, 1], -2.6 - 1.15 * r_ + .3 * HASH[n, 2]
            with f.world() as p:
                p.disc(x + .10, y - .12, .62, '#0c0603', .5 * v)
            put(f, pound(), x, y + 7 * (1 - v) ** 2, 360 * HASH[n, 3] + 200 * (1 - v), .62)
    glim(f, [(-3, 4.6, 5.5, 1.0 * flick(f.t)), (2, -2, 6.5, .8)], .24)
    f.bloom(.4, 190)
    big(f, 21, '£634,000', 290, 215, delay=.9)


def s22(f, i, cover=False):
    u = f.since(22) if not cover else 2.
    counter(f, 100 + 4 * u)
    k = eo(u / .45)
    turn = 540 * (1 - k)
    tip = abs(math.cos(math.radians(260 * (1 - k)))) if k < 1 else 1
    with f.world() as p:
        p.poly([(-7, -9.6), (7, -9.6), (7, -12), (-7, -12)], '#160a05', .6)
        for n in range(3):                                                         # paper tickets
            with p.at(-3.6 + 3.4 * n, -6.3 + .5 * (n % 2), -9 + 8 * n):
                p.box(-1.35, -.95, 1.55, .85, '#0c0603', .45)
                p.box(-1.5, -.8, 1.4, 1.0, '#f0dcae', edge='#8a6434', ew=.04)
                p.box(-1.3, -.6, 1.2, .8, None, edge='#8a3a22', ew=.05)
                for q in range(3):
                    p.line([(-.9, .4 - .35 * q), (.8, .4 - .35 * q)], '#8a3a22', .08)
        p.disc(.35, -.1 - .45, 3.55, '#0c0603', .55)
    put(f, penny(), 0, .2 + 5 * (1 - k), turn, 3.45 * (.35 + .65 * k))
    glim(f, [(-2.4, 3.2, 5.0, 1.15 * flick(f.t)), (0, 0, 4.4, .75), (0, -6.4, 4, .5)], .20)
    f.bloom(.4, 190)


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21, s22]


def draw(f):
    SHOTS[f.i](f, f.i)


def cover(f):
    f.t = 1.1
    f.view(0, 15.2, 28)
    cages(f, True)
    f.s.text('36 CAGES', 540, 330, 250, GOLD_, outline=.10, fit=1000)
    f.s.text('UNDER A RIVER', 540, 1660, 200, (.72, 1, .90), outline=.12, fit=1000)


def sound(m):
    at, end = m.at, lambda i: m.q[i][1]
    m.score('tension', 0, at(4), .8)
    m.score('clock', at(4), at(8), .7)
    m.score('tension', at(8), at(9), 1.)
    m.score('tide', at(9), at(11), .6)
    m.score('lounge', at(11), at(12), .6)
    m.score('tension', at(12), at(13), 1.)
    m.score('night', at(13), at(15), .0)
    m.score('clock', at(15), at(17), .9)
    m.score('earth', at(17), at(21), .6)
    m.score('clock', at(21), m.seconds, .5)
    for n in range(14):                                                             # picks and drips
        m.fx(m.knock(210 + 30 * (n % 4)), .05 + .23 * n, .32, (n * 5 % 9) / 4.5 - 1)
    for n in range(4):
        m.fx(m.ping(88 - n, .4), .3 + .8 * n, .10, .6 - .4 * n)
    m.fx(m.boom(1.6), .02, .6)
    m.fx(m.rush(at(1), 120, 500), 0, .25)
    m.fx(m.bell(2.2, 392), at(1) + .1, .4)
    m.fx(m.rush(1.9, 700, 4200), at(1) + 1.5, .5)
    m.fx(m.rumble(2.0, 130), at(1) + 1.5, 1.2)
    for n in range(12):
        m.fx(m.knock(180 + 25 * (n % 3)), at(2) + .1 + .28 * n, .26, (n % 5) / 2.5 - 1)
    m.fx(m.groan(1.7, 60, 44), at(3), .9)
    m.fx(m.rumble(1.5, 110), at(3), 1.4)
    m.fx(m.boom(1.6, 40), at(3) + 1.4, 1.0)
    for n in range(16):
        m.fx(m.knock(300 + 40 * (n % 4)), at(3) + 2.0 + .1 * n, .24, (n * 5 % 9) / 4.5 - 1)
    m.fx(m.rumble(1.0, 120), at(3) + 3.6, 1.6)
    m.fx(m.boom(2, 36), at(3) + 4.1, 1.0)
    for i in (4, 5):
        for n in range(6 if i == 4 else 3):
            m.fx(m.rush(.62, 1800, 5200) * .8, at(i) + .1 + .42 * n, .26)
    m.fx(m.whoosh(.7), at(5) + .9, .5)
    m.fx(m.clank(300), at(5) + 1.3, .7)
    m.fx(m.knock(260), at(6) + .3, .6)
    for n in range(6):
        m.fx(m.knock(150 + 20 * (n % 2)), at(6) + 1.0 + .24 * n, .42)
    m.fx(m.clank(520), at(6) + 1.55, .35)
    m.fx(m.knock(280), at(6) + 3.0, .7)
    m.fx(m.groan(1.5, 90, 80), at(7), .8)
    for n in range(8):
        m.fx(m.clank(360 + 20 * (n % 3)), at(7) + .1 + .2 * n, .16, .4)
    for n in range(6):
        m.fx(m.knock(340), at(7) + 1.7 + .26 * n, .28, -.3)
    m.fx(m.crack(), at(8) + 1.0, .9)
    m.fx(m.explosion(2.4), at(8) + 1.05, .7)
    m.fx(m.rush(max(1.5, at(9) - at(8) - 1.0), 200, 3400), at(8) + 1.05, .95)
    m.fx(m.rush(at(11) - at(9), 90, 420), at(9), .40)
    for n in range(5):
        m.fx(m.ping(70 + 3 * (n % 3), .4), at(9) + .3 + .5 * n, .14, .3)
    m.fx(m.clank(220), at(9) + 2.4, .5)
    for n in range(12):
        m.fx(m.boom(.7, 70), at(10) + .5 + .12 * n, .22, (n % 5) / 2.5 - 1)
    m.fx(m.whoosh(1.4, 200, 2400, False), at(10) + 1.3, .4)
    m.fx(m.crowd(end(11) - at(11) + .6), at(11), .8)
    for n in range(4):
        m.fx(m.ping(90 + 2 * (n % 2), .5), at(11) + .2 + .33 * n, .2, .4 - .3 * n)
    m.fx(m.rumble(at(13) - at(12) - .9, 150), at(12) + .9, 1.9)
    m.fx(m.rush(at(13) - at(12) - 1.0, 180, 4200), at(12) + 1.0, 1.1)
    m.fx(m.boom(2.2, 34), at(12) + 2.4, 1.0)
    for n in range(6):
        m.fx(m.ping(64 - 2 * n, 1.8), at(13) + .4 + .22 * n, .20)
    m.fx(m.rush(at(14) - at(13), 90, 300), at(13), .22)
    for n in range(17):
        m.fx(m.knock(320 + 30 * (n % 3)), at(14) + .1 + .1 * n, .26, (n * 5 % 9) / 4.5 - 1)
    for n in range(8):
        m.fx(m.tick(900), at(14) + 1.5 + .19 * n, .4)
    for n in range(24):
        m.fx(m.ping(86 + n * 5 % 9, .5), at(15) + .3 + .07 * n, .15, (n * 5 % 9) / 4.5 - 1)
    m.fx(m.groan(1.7, 84, 60), at(15) + 1.4, .7)
    m.fx(m.clank(200), at(15) + 3.1, .8)
    for t0 in (.25, 1.2, 2.1):
        m.fx(m.explosion(1.4), at(16) + t0, .55)
        m.fx(m.rush(.95, 240, 3600), at(16) + t0, .9)
    m.fx(m.crowd(at(18) - at(17)), at(17), 1.0)
    m.fx(m.bell(2.4, 523), at(17) + .05, .5)
    m.fx(m.bell(2.0, 659), at(17) + .5, .35)
    for n in range(6):
        m.fx(m.knock(420 + 60 * (n % 2)), at(18) + .1 + .2 * n, .3)
    m.fx(m.whoosh(1.3, 200, 1800, False), at(18) + 1.4, .4)
    m.fx(m.crowd(at(20) - at(19)), at(19), .9)
    for n in range(16):
        m.fx(m.tick(1100 + 50 * n), at(19) + .8 + .1 * n, .24)
    m.fx(m.rumble(at(21) - at(20), 200), at(20), 1.6)
    m.fx(m.rush(at(21) - at(20), 400, 2600), at(20), .55)
    m.fx(m.horn(1.0, 233), at(20) + .5, .35)
    for n in range(20):
        m.fx(m.ping(84 + n * 7 % 11, .5), at(21) + .55 + .075 * n, .17, (n * 5 % 9) / 4.5 - 1)
    m.fx(m.boom(1.6), at(21) + .9, .6)
    m.fx(m.ping(93, 1.6), at(22) + .42, .7)
    m.fx(m.ping(98, 1.2), at(22) + .55, .4)
    m.fx(m.knock(500), at(22) + .42, .6)
