"""The move of the Cape Hatteras Lighthouse, summer of 1999: a tower of 4,800 tons rolls half a mile away from the sea.

A real place in feet: the tower starts at (0, 0) and travels towards -x (southwest). North-west is +y, z is up. The sea lies to the east,
so the distance from the water is measured along (x - y) / 1.414. Light: the sun comes up over the sea and every line has its own hour.
"""
from contextlib import contextmanager
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, W, Art, Pen, cl, col, eo, mix, ss
from kit.mind import curve, figure, mix_hex

ID = 'hatteras-lighthouse-walks-inland'
TOPIC = 'Cape Hatteras Lighthouse'
STRUCTURE = 'Cape Hatteras Lighthouse'
WORLD = 'Crane at Dawn'
TELLING = 'Travel log'
KIND = 'lighthouse'
COUNTRY = 'USA'
OPENING = 'two rivals'
ENDING_KIND = 'quiet number'
TITLE = 'The Ocean Came for This Lighthouse. They Rolled It Away on Soap'
ABOUT = ('The Cape Hatteras Lighthouse in North Carolina is the tallest brick lighthouse in the United States, and the Atlantic had come within 120 feet of it. '
         'In the summer of 1999, crews lifted all 4,800 tons onto a hundred rollers and pushed it half a mile inland, five feet at a time, in 23 days. '
         'Seven weeks after it arrived, Hurricane Dennis hit. Drawings are simplified, and the tower is shown moving much faster than it did.')
TAGS = ['Cape Hatteras Lighthouse', 'Outer Banks', 'North Carolina', 'Engineering History', 'Lighthouse']
SOURCES = [
    ('The owner: 1,500 feet from the sea in 1870, 120 feet by 1970, pine timbers that rot in salt water, 2,900 feet from June 17 to July 9, 1999, three zones of jacks, pushes of 5 feet, about 1,600 feet from the sea now',
     'https://www.nps.gov/caha/learn/historyculture/movingthelighthouse.htm'),
    ('The Park Service engineer: timbers only six feet down in fresh water, three jack zones because three points determine a plane, the county goes to court',
     'https://npshistory.com/publications/caha/light_station.pdf'),
    ('Diamond cable saw, 100 jacks and 100 rollers, lifted 5.34 feet, start at 3:05 p.m. in a steady downpour, five push jacks, 355 feet on the best day, arrival on July 9',
     'https://islandfreepress.org/hatteras-island-features/remembering-the-move-how-the-lighthouse-was-moved/'),
    ('The daily log: 4 inches first on June 17, 355 feet on July 1, 4,800 tons, Ivory soap on the rails', 'https://www.lhdigest.com/Digest/StoryPage.cfm?StoryKey=480'),
    ('Ordinary Ivory soap as the lubricant, 100 jacks on roller dollies, yellow main beams, a big red oil tank', 'https://ibiblio.org/lighthouse/photos/AtlanticUS/HatterasMove/index.htm'),
    ('People feared it would crack, and no brick was lost', 'https://www.wral.com/story/18477267/'),
    ('Hurricane Dennis: 128 mph at the top of the tower, only superficial damage (Park Service morning report, September 2, 1999)', 'https://npshistory.com/morningreport/1999/09-02.htm'),
    ('The tallest brick lighthouse in the country, black and white bands that circle it one and a half times', 'https://www.asce.org/about-civil-engineering/history-and-heritage/historic-landmarks/cape-hatteras-lighthouse'),
    ('Sizes of the base, the column and the foundation of crossed pine timbers', 'https://www.nps.gov/caha/learn/historyculture/constructionandmaintenancefaqs.htm'),
]
LINES = [
    ('The *ocean* is coming|for this lighthouse.|So it has to *walk.*', None, .28),
    ('Cape Hatteras, 1870.|The sea is *1,500 feet* away.', 'Cape Hatteras, eighteen seventy. The sea is fifteen hundred feet away.', .26),
    ('A hundred years later:|*120.*', 'A hundred years later: one hundred twenty.', .32),
    ('And the tallest *brick* lighthouse|in America stands on|*two layers of logs.*', None, .26),
    ('Fresh water keeps them strong.|*Salt* water *rots* them.', None, .30),
    ('"Move it, and it *cracks,*" people say.|The county goes to *court.*', 'Move it, and it cracks, people say. The county goes to court.', .28),
    ('But in 1999, a cable|full of *diamonds*|saws it off the ground.', 'But in nineteen ninety-nine, a cable full of diamonds saws it off the ground.', .26),
    ('Out goes the stone. In goes *steel.*|*A hundred jacks*|push it up *five feet.*', None, .28),
    ('Now *4,800 tons* stand|on a hundred little *rollers.*', 'Now four thousand eight hundred tons stand on a hundred little rollers.', .26),
    ('One *bump,* and it leans.|So the jacks share their *oil,*|in *three* groups.', None, .24),
    ('Like a *three-legged stool.*|That never *wobbles.*', None, .30),
    ('June 17. Pouring rain.|Five jacks start to *push.*', 'June seventeenth. Pouring rain. Five jacks start to push.', .30),
    ('It moves…|*four inches.*', 'It moves, four inches.', .40),
    ('What makes the rails slippery?|*Soap.* Ordinary *bath soap.*', None, .28),
    ('Push five feet. *Let go.*|Crawl after it.|Push *again.*', None, .26),
    ('Two weeks in: *355 feet*|in a single day.|That\'s a *football field.*', "Two weeks in: three hundred fifty-five feet in a single day. That's a football field.", .28),
    ('Day 23. *Half a mile.*|Not one brick *lost.*', 'Day twenty-three. Half a mile. Not one brick lost.', .32),
    ('*Seven weeks* later,|a *hurricane* comes.', None, .24),
    ('At the top, the wind hits|*128 miles* an hour.', 'At the top, the wind hits one hundred twenty-eight miles an hour.', .30),
    ('It stands there,|*1,500 feet* from the sea.|Same as in *1870.*', 'It stands there, fifteen hundred feet from the sea. Same as in eighteen seventy.', .10),
]
ENDING = 1.0
PACE = 1.0
TYPE = dict(family='Anton', edge='#25304d')
CAPTION = dict(family='Fira Sans SemiBold', size=76, colour='#ffffff', strong='#ffd24a', edge='#1b2440', outline=.26, shadow=False, y=1424)
NAVY, GOLD, CORAL, PEACH, WHITE = '#25304d', '#f6b21b', '#f0675c', '#ffd7cf', (1, 1, 1)
UP = (0, 0, 1)


def aim(deg, high):
    """A direction: degrees from +x towards +y, and height above the horizon. East, over the sea, is -45."""
    a, h = math.radians(deg), math.radians(high)
    return np.array([math.cos(h) * math.cos(a), math.cos(h) * math.sin(a), math.sin(h)], np.float32)


DAWN = [(-1, '#1f2c4a'), (-.03, '#e58a72'), (.0, '#ffc79c'), (.07, '#ffd9bd'), (.20, '#f9b9a8'), (.42, '#a9b4dc'), (.72, '#6fa9e0'), (1, '#4a86cc')]
DAY = [(-1, '#6d6a5c'), (-.03, '#cfe0ea'), (.0, '#e9f2f6'), (.10, '#c5dff2'), (.35, '#86bdea'), (.7, '#4d94da'), (1, '#2f74c0')]
OLD = [(-1, '#8a6a4a'), (-.03, '#f4dcae'), (.0, '#fbe9c4'), (.12, '#f6dca8'), (.4, '#dcc9a0'), (1, '#a8ac94')]
DUSK = [(-1, '#2a1f3a'), (-.03, '#ff9a58'), (.0, '#ffb35e'), (.06, '#ff8a5a'), (.18, '#e8637a'), (.38, '#8a4f94'), (.7, '#3f3a78'), (1, '#262a5a')]
NIGHT = [(-1, '#070b1c'), (-.03, '#1d2850'), (.0, '#33406e'), (.10, '#253160'), (.4, '#131b40'), (1, '#0a0f28')]
WET = [(-1, '#3a4250'), (-.03, '#aab4bd'), (.0, '#b9c2c8'), (.12, '#98a4ae'), (.4, '#76838f'), (1, '#56636f')]
STORM = [(-1, '#0c1018'), (-.03, '#3c4650'), (.0, '#4c5860'), (.12, '#38434c'), (.4, '#232b36'), (1, '#131821')]
SUNNY = (('#ffb066', 6, .34), ('#ffd28a', 60, .5), ('#fff4d8', 900, 1.6))


class Light:
    """Where the sun stands, and the colour of light and shade at that hour (as factors)."""

    def __init__(self, sky, deg, high, hi, lo, sand, green, sea, haze, glow=SUNNY, far=5200., glint=1.5, key=None):
        self.sky, self.sun, self.hi, self.lo = sky, aim(deg, high), np.array(hi), np.array(lo)
        self.sand, self.green, self.sea, self.haze, self.glow, self.far, self.glint = sand, green, sea, haze, glow, far, glint
        self.key = self.sun if key is None else aim(*key)                 # where the light on things comes from, if not from the sun in the picture

    def __call__(self, tone, n, wide=.34):
        k = ss((float(np.dot(n, self.key)) + .10 + (wide - .34) * .4) / wide)
        return tuple(cl(v * m) for v, m in zip(col(tone)[:3], self.lo * (1 - k) + self.hi * k))


MORNING = Light(DAWN, -38, 9, (1.10, .95, .80), (.50, .52, .74), '#f0c79a', '#8a9a62', '#4f86a8', '#ffcfae')
REST_ = Light(DAWN, -38, 9, (1.12, .98, .84), (.56, .56, .74), '#f2cfa4', '#8fa566', '#4f86a8', '#ffcfae', key=(-140, 22), glint=.5)
NOON = Light(DAY, -100, 58, (1.04, 1.02, .98), (.62, .68, .84), '#f4e0b4', '#7fa35c', '#2f86b4', '#dcebf2', far=7000.)
SEPIA = Light(OLD, -150, 30, (1.02, .95, .80), (.60, .56, .52), '#ecd6a4', '#a8a070', '#9ab0a0', '#f6e4bc', far=6000.)
EVENING = Light(DUSK, 158, 7, (1.16, .82, .60), (.40, .34, .58), '#d99a78', '#6a6456', '#54508a', '#f0986a')
LAMPS = Light(NIGHT, -90, 30, (.95, .90, .80), (.20, .24, .42), '#5a5468', '#2c3a44', '#1a2648', '#2a3560', glow=(), glint=0)
RAINY = Light(WET, -60, 50, (.84, .88, .92), (.50, .55, .62), '#b0a68e', '#64766a', '#5f7680', '#b2bcc2', glow=(), far=1900., glint=0)
GALE = Light(STORM, -60, 40, (.58, .64, .70), (.28, .32, .40), '#5c5a54', '#36423c', '#2f4048', '#465058', glow=(), far=1500., glint=0)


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


# --- the coast ----------------------------------------------------------------------------------------
R2 = math.sqrt(.5)
ROAD = (-2990., 110.)                                         # from the new place to the old one


def noise(x, y, s, dx=0., dy=0.):
    return cv2.remap(waves_tex(), ((x * s + dx) % 512).astype(np.float32), ((y * s + dy) % 512).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_WRAP)


def soft(a, lo, hi):
    u = np.clip((a - lo) / (hi - lo), 0, 1)
    return u * u * (3 - 2 * u)


def coast(f, cam, L, shore=120., road=1., t=None, step=2, slab=0., hole=0., field=None, wild=1.):
    """Sand, dunes, green and the Atlantic, seen from anywhere. shore: how far the water is from the old place of the tower."""
    f._bake()
    t = f.t if t is None else t
    d = cam.rays(step)
    k = -cam.e[2] / np.minimum(d[..., 2], -1e-4)
    hit = np.clip(-d[..., 2] * cam.f / step * .7, 0, 1)
    x, y = (cam.e[0] + k * d[..., 0]).astype(np.float32), (cam.e[1] + k * d[..., 1]).astype(np.float32)
    s, w = R2 * (x - y), R2 * (x + y)
    bay = -600 * soft(-w, 300, 1900)
    wig = 22 * noise(w, s * 0, .16) + 9 * noise(w, s * 0, .9, t * 3)
    dry = shore + bay - s + wig                                            # feet from the edge of the water, positive on land
    surf = 13 * np.sin(t * 1.25 + noise(w, s * 0, .25) * 5)
    dry = dry + surf
    n1, n2 = noise(x, y, .35), noise(x, y, 2.1)
    near = np.clip(1 - k / 1500, 0, 1)
    rgb = lambda c: np.array(col(c)[2::-1], np.float32)
    sand, green = rgb(L.sand), rgb(L.green)
    img = sand * (1 + .10 * n1 + .12 * n2 * near)[..., None]
    img = img * (1 - .34 * (1 - soft(dry, 6, 46)))[..., None]              # the wet strip mirrors a little sky
    veg = soft(dry + 190 * n1, 250, 330) * .85 + soft(dry + 260 * n1, 900, 1000) * .15
    dark = soft(n1 * .7 + n2 * .5, -.05, .12)
    bush = green * (1.06 - .40 * dark[..., None] + .10 * n2[..., None])
    if road:
        side = np.abs(y) + 9 * n1
        on = soft(-side, -62, -50) * soft(x, ROAD[0] - 70, ROAD[0] - 40) * soft(-x, -ROAD[1] - 30, -ROAD[1])
        veg = veg * (1 - on * road)
        stone = sand * .90 + .04
        img = img * (1 - on * road)[..., None] + stone * ((1 + .10 * n2 * near - .07 * (np.abs(np.abs(y) - 22) < 4)) * on * road)[..., None]
    img = img * (1 - veg[..., None]) + bush * veg[..., None]
    if slab:
        on = (np.abs(x + 2900) < 30) & (np.abs(y) < 30)
        img[on] = rgb('#e6e2d8') * slab + img[on] * (1 - slab)
    if hole:
        r = np.hypot(x, y)
        img = img * (1 - .55 * hole * soft(-r, -24, -20))[..., None] + rgb('#f4efe2') * (hole * .8 * (np.abs(r - 25) < 2.2))[..., None]
    if field is not None:                                                  # a football field next to the road, for scale
        x0, a = field
        u, v = (x0 - x) / 360, (y - 70) / 160
        on = (u > 0) & (u < 1) & (v > 0) & (v < 1)
        stripe = (np.floor(u * 12) % 2) * .10
        lines = (np.abs((u * 12) % 1 - .5) > .47) | (np.abs(v - .5) > .485)
        turf = rgb('#4f9a4a') * (.95 + stripe)[..., None]
        turf[lines] = rgb('#f8f8f0')
        turf = turf * np.where(u < 1 / 12, 1, np.where(u > 11 / 12, 1, 0))[..., None] * 0 + turf
        ends = on & ((u < 1 / 12) | (u > 11 / 12))
        turf[ends & ~lines] = rgb('#f0675c')
        img = np.where(on[..., None], img * (1 - a) + turf * a, img)
    # the water
    sea = soft(-dry, 0, 5)
    q = lambda sc, sx, sy: noise(x, y, sc, t * sx, t * sy)
    far = np.clip(1 - k / 5200, 0, 1)
    r = q(3.2, 14, 9) * far + q(.8, 7, -5) * .8
    hs, cs = [v[0] for v in L.sky], np.array([col(v[1])[2::-1] for v in L.sky])
    e = np.clip(-d[..., 2] + r * .10, 0, 1)
    mirror = np.stack([np.interp(e, hs, cs[:, m]) for m in range(3)], -1)
    show = np.clip(1.0 - 1.15 * np.abs(d[..., 2:]), .16, .85)
    shallow = np.exp(np.minimum(dry, 0) / 90)[..., None]
    deep = rgb(L.sea) * (1 + .30 * r[..., None])
    wet = (deep * (1 - .45 * shallow) + sand * .9 * .45 * shallow) * (1 - show) + mirror * show
    if L.glint:
        nrm = np.stack([r * .17, q(2.6, -9, 12) * .17, np.ones_like(r)], -1)
        o = d - 2 * (d * nrm).sum(-1, keepdims=True) * nrm / (nrm * nrm).sum(-1, keepdims=True)
        g = np.clip((o @ L.sun) / np.linalg.norm(o, axis=-1), 0, 1) ** 60 * L.glint
        wet = wet + g[..., None] * rgb('#ffe2b0')
    for m in range(5):                                                     # breakers roll in, lace on the sand
        at = -((m * 62 - t * 15 * wild) % 310) - 4
        edge = dry - at + 12 * noise(w, s, .7, m * 90)
        crest = np.exp(-(edge / 5.) ** 2) + .55 * np.exp(-np.maximum(edge, 0) / 20) * (edge > 0) * soft(n2 + noise(x, y, 5.2, t * 4), -.25, .5)
        wet = wet + (rgb('#ffffff') * np.clip(L.hi[2::-1], 0, 1.05) - wet) * np.clip(crest * (1 - at / -330) * (.9 if wild < 1.5 else 1.1), 0, 1)[..., None]
    img = img * (1 - sea[..., None]) + wet * sea[..., None]
    lace = np.exp(-((dry - 5) / 4.) ** 2) * .8
    img = img + (np.clip(rgb('#ffffff') * L.hi[2::-1], 0, 1) - img) * lace[..., None]
    fog = (1 - np.exp(-np.maximum(k, 0) / L.far))[..., None]
    img = img * (1 - fog) + rgb(L.haze) * fog
    img = cv2.resize(np.clip(img, 0, 1).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    hit = cv2.resize(hit.astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)[..., None]
    f.img = np.clip(f.img * (1 - hit) + img * 255 * hit, 0, 255).astype(np.uint8)


def in_sky(cam, deg, high):
    """Where a direction lies in the picture, or None behind the camera."""
    q = cam.R @ aim(deg, high)
    return None if q[2] < .15 else (cam.mid[0] + cam.f * q[0] / q[2], cam.mid[1] - cam.f * q[1] / q[2])


def cloud(f, x, y, px, seed, light, dark, a=1., flat=.55):
    """One bank of cumulus in flat paint: a lit edge, a soft belly. Picture points, px is half its height."""
    r, c = np.random.default_rng(seed), f._open().c
    balls = []
    for k in range(17):
        u = -1 + 2 * (k + .5) / 17 + r.uniform(-.05, .05)
        q = px * (.26 + .62 * (1 - u * u) * r.uniform(.45, 1.))
        balls.append((x + u * px * 2.4, y - q * .62 - (1 - u * u) * px * flat * r.uniform(0, .7), q))
    c.push_group()
    c.rectangle(x - px * 4, y - px * 3, px * 8, px * 3 + px * .16)                # a flat underside
    c.clip()
    for dx, dy, tones in ((-.05, -.06, (light, light)), (.05, .07, (mix_hex(light, dark, .28), dark))):
        g = C.LinearGradient(0, y - px * 1.5, 0, y + px * .1)
        g.add_color_stop_rgba(0, *col(tones[0])[:3], 1)
        g.add_color_stop_rgba(1, *col(tones[1])[:3], 1)
        c.set_source(g)
        for bx, by, q in balls:
            c.new_path()
            c.arc(bx + dx * px, by + dy * px, q * (1. if dx < 0 else .97), 0, 7)
            c.fill()
    c.pop_group_to_source()
    c.paint_with_alpha(a)


def clouds(f, cam, light, dark, n=11, low=5, high=26, size=5.5, seed=3, drift=.5, a=.95, flat=.55):
    """Banks of cumulus around the horizon."""
    r = np.random.default_rng(seed)
    for k in range(n):
        deg, up, s = k * 360 / n + r.uniform(-12, 12) + f.t * drift, r.uniform(low, high), size * r.uniform(.6, 1.35)
        at, px = in_sky(cam, deg, up), cam.f * math.radians(s)
        if at is not None and -px * 3 < at[0] < W + px * 3 and px * 1.3 < at[1] < H + px * 2:
            cloud(f, *at, px, seed * 50 + k, light, dark, a, flat)


def place(f, cam, L, shore=120., sky=True, cloud=None, **more):
    """Sky, clouds, sea and land. Returns the bag for everything that stands up."""
    dome(f, cam, L.sky, L.sun if L.glow else None, L.glow)
    if cloud:
        clouds(f, cam, *cloud[:2], **(cloud[2] if len(cloud) > 2 else {}))
    coast(f, cam, L, shore, **more)
    return Bag(f, cam)


# --- the lighthouse -------------------------------------------------------------------------------------
def radius(z):
    """Of the painted column, from 24.5 to 170 feet."""
    u = (z - 24.5) / 145.5
    return 16.2 - 7.4 * u - .9 * math.sin(math.pi * u)


def lighthouse(bag, L, x=0., y=0., z=0., tilt=(0., 0.), lamp=0., turn=0., base=True, fine=1, top=True, body=None):
    """Brick octagon, black and white bands that climb once and a half around, iron gallery and lantern. tilt: lean per foot of height."""
    cam, (a, b) = bag.cam, tilt
    T = lambda px, py, pz: np.array([x + px + a * pz, y + py + b * pz, z + pz - a * px - b * py])
    eye = cam.e - np.array([x, y, z])

    def ring(z0, z1, r0, r1, n, tone, off=0., bias=0., skip=None):
        for k in range(n):
            t0, t1 = off + k * 2 * math.pi / n, off + (k + 1) * 2 * math.pi / n
            m = (t0 + t1) / 2
            nx, ny, nz = math.cos(m), math.sin(m), (r0 - r1) / max(.1, z1 - z0)
            if (eye[0] - r0 * nx) * nx + (eye[1] - r0 * ny) * ny + (eye[2] - z0) * nz <= 0:
                continue
            c = L(tone if not callable(tone) else tone(k), np.array([nx, ny, nz]))
            bag.face([T(r0 * math.cos(t0), r0 * math.sin(t0), z0), T(r0 * math.cos(t1), r0 * math.sin(t1), z0),
                      T(r1 * math.cos(t1), r1 * math.sin(t1), z1), T(r1 * math.cos(t0), r1 * math.sin(t0), z1)], c, bias=bias)

    def lid(h, r, n, tone, off=0., bias=0.):
        up = eye[2] > h
        bag.face([T(r * math.cos(off + k * 2 * math.pi / n), r * math.sin(off + k * 2 * math.pi / n), h) for k in range(n)], L(tone, np.array([0, 0, 1. if up else -1.])), bias=bias)

    o8 = math.pi / 8
    if base:
        ring(0, 4, 20.6, 20.2, 8, '#cfc6b8', o8)
        ring(4, 20, 18.6, 17.0, 8, '#a8432f', o8)
        ring(20, 22.4, 17.6, 18.8, 8, '#d8cfc0', o8, -1)
        ring(22.4, 24.5, 18.8, 17.0, 8, '#c8beb0', o8, -1)
        near = cam.scale((x, y, z)) > 1.4
        for k in range(8):                                                 # granite corners and a window or the door in every second wall
            t = o8 + k * math.pi / 4
            n = np.array([math.cos(t), math.sin(t), 0])
            if np.dot(eye - n * 18, n) > -3:
                for j in range(5 if near else 1):
                    z0, z1 = (4 + j * 3.2, 4 + j * 3.2 + 2.6) if near else (4, 20)
                    for s_ in (-1, 1):
                        m = t + s_ * math.pi / 8
                        if np.dot(eye - 17.5 * np.array([math.cos(m), math.sin(m), 0]), (math.cos(m), math.sin(m), 0)) <= 0:
                            continue
                        r0, r1 = 18.75 - 1.6 * (z0 - 4) / 16, 18.75 - 1.6 * (z1 - 4) / 16
                        wide = (.17 if j % 2 else .11)
                        p = lambda r, h, w_: T(r * math.cos(t) * (1 - w_) + r * math.cos(t + s_ * math.pi / 4) * w_, r * math.sin(t) * (1 - w_) + r * math.sin(t + s_ * math.pi / 4) * w_, h)
                        bag.face([p(r0, z0, 0), p(r0, z0, wide), p(r1, z1, wide), p(r1, z1, 0)], L('#d8cfc0', np.array([math.cos(m), math.sin(m), 0])), bias=-1.5)
            m = k * math.pi / 4
            n = np.array([math.cos(m), math.sin(m), 0])
            if near and k % 2 == 0 and np.dot(eye - n * 17.5, n) > 0:
                s, q = np.array([-n[1], n[0], 0]), 16.9
                at = lambda u, h, out=0.: T(*(n * (q - (h - 4) * .09 + out) + s * u)[:2], h)
                door = k == 6
                h0, h1 = (4, 14) if door else (9, 15)
                bag.face([at(-2.9, h0, .1), at(2.9, h0, .1), at(2.9, h1 + 1, .1), at(-2.9, h1 + 1, .1)], L('#e2dacb', n), bias=-2)
                bag.face([at(-3.6, h1 + 1, .2), at(3.6, h1 + 1, .2), at(0, h1 + 3.6, .2)], L('#e2dacb', n), bias=-2)
                bag.face([at(-1.8, h0, .3), at(1.8, h0, .3), at(1.8, h1, .3), at(-1.8, h1, .3)], L('#2a3140', n), bias=-3)
    rows, each, twist = (30, 13, 3 * math.pi) if fine else (18, 6, 3 * math.pi)
    for j in range(rows):
        z0, z1 = 24.5 + 145.5 * j / rows, 24.5 + 145.5 * (j + 1) / rows
        r0, r1 = radius(z0), radius(z1)
        o0, o1 = turn + twist * j / rows, turn + twist * (j + 1) / rows
        for k in range(4 * each):
            t0, t1 = k * math.pi / 2 / each, (k + 1) * math.pi / 2 / each
            m = (t0 + t1 + o0 + o1) / 2
            nx, ny = math.cos(m), math.sin(m)
            if (eye[0] - r0 * nx) * nx + (eye[1] - r0 * ny) * ny + (eye[2] - z0) * .05 <= -9 * cl(bag.cam.q((x, y, z + z0))[2] / 60 + .35):
                continue
            tone = ('#f6f1e6' if (k // each) % 2 else '#23262f') if body is None else body
            bag.face([T(r0 * math.cos(t0 + o0), r0 * math.sin(t0 + o0), z0), T(r0 * math.cos(t1 + o0), r0 * math.sin(t1 + o0), z0),
                      T(r1 * math.cos(t1 + o1), r1 * math.sin(t1 + o1), z1), T(r1 * math.cos(t0 + o1), r1 * math.sin(t0 + o1), z1)], L(tone, np.array([nx, ny, .05]), 1.0))
    for j, h in enumerate((44, 66, 88, 110, 132, 152)):                      # small windows
        m = -math.pi / 2 + (j % 2) * math.pi + .18
        for m in (m, m + math.pi / 2):
            n = np.array([math.cos(m), math.sin(m), 0])
            if np.dot(eye - n * 12, n) > 3:
                s, q = np.array([-n[1], n[0], 0]), radius(h) + .12
                bag.face([T(*(n * q + s * u)[:2], h + v) for u, v in ((-1.1, 0), (1.1, 0), (1., 5), (-1., 5))], L('#4a5064', n), bias=-2, edge=L('#cfc8ba', n), ew=max(.8, .4 * cam.scale((x, y, z + h))))
    if not top:
        return T
    iron = '#2c2f3a'
    ring(168, 175, 8.9, 12.8, 16, iron, bias=-2)
    for k in range(16):                                                     # brackets
        m = k * math.pi / 8
        n = np.array([math.cos(m), math.sin(m), 0])
        if np.dot(eye - n * 9, n) > 0:
            bag.line(T(*(n * 9.4)[:2], 165), T(*(n * 13.2)[:2], 175), .7, L('#4a4e5c', n), bias=-4)
    lid(175 if eye[2] < 175 else 176, 13.4, 24, '#3a3e4b', bias=-3 if eye[2] > 176 else -1)
    ring(175, 176, 13.4, 13.4, 24, '#474b59', bias=-4)
    ring(176, 183, 7.0, 6.8, 12, iron, bias=-1)
    ring(183, 184, 8.6, 8.6, 16, '#474b59', bias=-4)
    for r, h0, h1 in ((13.1, 176, 179.6), (8.4, 184, 187)):                     # railings
        pts = [(r * math.cos(k * math.pi / 10), r * math.sin(k * math.pi / 10)) for k in range(21)]
        for p, q in zip(pts, pts[1:]):
            front = -5 if np.dot(eye[:2] - p, p) > 0 else 6
            bag.line(T(*p, h0), T(*p, h1), .28, L('#3a3e4b', UP), bias=front)
            for h in (h1, (h0 + h1) / 2):
                bag.line(T(*p, h), T(*q, h), .24, L('#3a3e4b', UP), bias=front)
    glass = mix_hex('#7f97b4', '#fff0b4', cl(lamp * 1.2))
    for k in range(12):
        t0, t1 = k * math.pi / 6, (k + 1) * math.pi / 6
        m = (t0 + t1) / 2
        n = np.array([math.cos(m), math.sin(m), 0])
        if np.dot(eye - n * 6, n) > 0:
            p = [T(6.2 * math.cos(u), 6.2 * math.sin(u), h) for u, h in ((t0, 184), (t1, 184), (t1, 192.4), (t0, 192.4))]
            bag.face(p, glass if lamp else L(glass, n), bias=-2, edge=L(iron, n), ew=max(.9, .45 * cam.scale(p[0])))
    ring(192.4, 198, 7.2, 1.0, 12, iron, bias=-3)
    ring(198, 200, 1.0, .8, 8, '#474b59', bias=-4)
    bag.line(T(0, 0, 200), T(0, 0, 205), .35, '#474b59', bias=-4)
    if lamp:
        bag.call(T(0, 0, 188), lambda p: (p.lamp(0, 0, 60, '#ffe6a0', .55 * lamp), p.lamp(0, 0, 13, '#fffbe6', lamp)), bias=-14)
    return T


def shadow(bag, L, x=0., y=0., a=.34, top=196., tone='#2a2a4a', z=.3):
    """The long shadow of the tower on flat ground."""
    d = -L.key[:2] / max(.05, L.key[2])
    u = d / np.linalg.norm(d)
    n = np.array([-u[1], u[0]])
    o = np.array([x, y])
    prof = [(0, 19.), (22, 18.5), (26, 16.), (168, 9.), (172, 13.), (178, 13.), (180, 7.), (192, 7.), (198, 1.)]
    for (h0, r0), (h1, r1) in zip(prof, prof[1:]):
        for m in range(1 if h1 - h0 < 20 else 6):
            k = 1 if h1 - h0 < 20 else 6
            p0, p1 = mix(h0, h1, m / k), mix(h0, h1, (m + 1) / k)
            q0, q1 = mix(r0, r1, m / k), mix(r0, r1, (m + 1) / k)
            pts = [o + d * p0 + n * q0, o + d * p1 + n * q1, o + d * p1 - n * q1, o + d * p0 - n * q0]
            bag.face([(*p, z) for p in pts], tone, a=a, bias=40000, edge=(0, 0, 0, 0), ew=.01)


# --- what carries it ------------------------------------------------------------------------------------
YELLOW, REDDISH, STEEL = '#f4b41c', '#d2422e', '#8b94a4'


def carriage(bag, L, x=0., z=0., jack=1.5, push=0., track=(-150., 90.), fine=1, zones=None, men=True, mat=True, tank=True):
    """The steel under the tower: mat, seven rails, rollers and jacks, yellow beams along and across. Returns the height it carries the tower at.

    push: how far the five push jacks are stretched (0 to 5 feet). zones: three colours for the three groups of jacks.
    """
    sh = lambda t: (L(t, np.array([0, 0, 1.])), L(t, np.array([1. if bag.cam.e[0] > x else -1., 0, 0])), L(t, np.array([0, 1. if bag.cam.e[1] > 0 else -1., 0])))
    rails = [-18 + 6 * k for k in range(7)]
    t0, t1 = track
    bag.face([(t0 - 3, -32, .04), (t1 + 4, -32, .04), (t1 + 4, 32, .04), (t0 - 3, 32, .04)], '#2a2438', a=.30, bias=30000, edge=(0, 0, 0, 0), ew=.01)
    if mat:
        bag.box(t0, -27, z, t1, 27, z + .9, *sh('#7f7a78'), bias=90)
        if fine:
            for k in range(int(t0 // 12), int(t1 // 12) + 1):
                bag.line((k * 12, -27, z + .95), (k * 12, 27, z + .95), .25, L('#4d4a4e', UP), bias=80)
    for r in rails:
        bag.box(t0, r - .7, z + .9, t1, r + .7, z + 2.6, *sh('#aab2c0'), bias=30 if not fine else 12)
    top = z + 2.6
    along = np.linspace(-32, 32, 14 if fine else 7)
    for k, r in enumerate(rails):
        for a in along:
            zone = None if zones is None else zones[0 if a < -10 else (1 if r < 0 else 2)]
            px = x + a
            if fine:
                for w in (-.9, 0, .9):
                    bag.call((px + w, r, top + .42), lambda p: (p.disc(0, 0, .42, L('#3a3f4c', UP)), p.disc(0, 0, .18, L('#aab2c0', UP))))
                bag.box(px - 1.4, r - .8, top + .7, px + 1.4, r + .8, top + 1.1, *sh('#5a6070'))
            bag.box(px - .75, r - .7, top + 1.1, px + .75, r + .7, top + 2.5, *sh(zone or REDDISH))
            bag.box(px - .42, r - .4, top + 2.5, px + .42, r + .4, top + 2.5 + jack, *sh('#dfe4ea'))
    h = top + 2.5 + jack
    for r in rails:
        bag.box(x - 35, r - .9, h, x + 35, r + .9, h + 3.1, *sh(YELLOW), bias=-1)
    for a in np.linspace(-21, 21, 8):
        bag.box(x + a - .9, -24, h + 3.1, x + a + .9, 24, h + 5.3, *sh('#e7a512'), bias=-2)
    for r in rails[1:6]:                                                   # the five push jacks at the back, on the sea side
        c = x + 35 + 5.6 + push
        bag.box(x + 35, r + 1.1, h - 2.2, c - 2.5, r + 2.0, h - 1.3, *sh('#e8edf2'))
        bag.box(c - 3.2, r + .7, h - 2.7, c + 5, r + 2.4, h - .8, *sh(REDDISH))
        bag.box(c + 4, r - 1.0, z + 2.0, c + 6.6, r + 2.6, h - .5, *sh('#434a5a'))
    if tank:
        bag.box(x - 33, 20.5, h + 3.1, x - 15, 27, h + 9, *sh(REDDISH))
    return h + 5.3


def span(f, cam, a, b, text, k=1., size=96, colour='#ffffff', up=-26, dx=0, w=8, dot=14, edge='#25304d'):
    """A measured distance between two places, drawn on the picture."""
    if k <= 0 or f.clean:
        return
    (x0, y0), (x1, y1) = cam(a), cam(b)
    x1, y1 = mix(x0, x1, eo(k)), mix(y0, y1, eo(k))
    with paper(f) as p:
        for c_, q in ((edge, w + 8), (colour, w)):
            p.line([(x0, y0), (x1, y1)], c_, q)
            for x, y in ((x0, y0), (x1, y1)):
                p.disc(x, y, dot + (4 if c_ == edge else 0), c_)
    if text:
        f.s.text(text, (x0 + x1) / 2 + dx, (y0 + y1) / 2 + up, size, col(colour)[:3], cl(k * 2), outline=.10, fit=900)


def gull(p, flap, tone='#ffffff', dark='#5c6478'):
    """Seen from the side, wings beating; about four feet wide."""
    w = .9 * math.sin(flap)
    p.poly(curve([(-.9, .05), (-.1, .22), (.8, .12), (1.05, .02), (.7, -.10), (-.2, -.16), (-.9, -.05)], 6), tone)
    p.poly([(-.1, .1), (-.5, .1 + w * 1.0), (-1.3, .1 + w * 1.5 + .2), (-.6, .1 + w * .7), (.35, .1)], mix_hex(tone, dark, .25))
    p.poly([(-1.3, .1 + w * 1.5 + .2), (-1.0, .1 + w * 1.3 + .12), (-.95, .1 + w * 1.06)], dark)
    p.line([(1.02, .03), (1.25, -.02)], '#f0a03c', .07)


def gulls(bag, seed, n, x, y, z, spread=60., size=1.6, speed=14., tone='#ffffff'):
    r = np.random.default_rng(seed)
    t = bag.f.t
    for k in range(n):
        ph, rad, h = r.uniform(0, 6.3), r.uniform(.4, 1.) * spread, r.uniform(-.5, .5) * spread * .6
        q = ph + t * speed / rad
        s = size * r.uniform(.8, 1.3)
        bag.call((x + rad * math.cos(q), y + rad * math.sin(q), z + h), lambda p, s=s, k=k, q=q: _gull(p, s, t * 7 + k * 1.7, q, tone))


def _gull(p, s, flap, q, tone):
    with p.at(0, 0, 8 * math.sin(q * 2), s, sx=s * (1 if math.cos(q) > 0 else -1)):
        gull(p, flap, tone)


def grove(bag, L, seed, n, where, h=(8, 20), tones=('#5f7d44', '#4d6b3e', '#7a9150')):
    """Round shrubs and small trees. where(rng) gives a place."""
    r = np.random.default_rng(seed)
    for k in range(n):
        x, y = where(r)
        s, c = r.uniform(*h), tones[k % len(tones)]
        if bag.cam.q((x, y, 5))[2] < 12:
            continue
        lit, dim = L(c, np.array([0, 0, 1.])), L(c, np.array([-L.sun[0], -L.sun[1], -.2]))
        bag.call((x, y, 0), lambda p, s=s, lit=lit, dim=dim, k=k: _bush(p, s, lit, dim, k))


def _bush(p, s, lit, dim, k):
    r = np.random.default_rng(k)
    p.line([(0, 0), (0, s * .5)], dim, s * .09)
    b = [(r.uniform(-.42, .42) * s, s * r.uniform(.38, .74), s * r.uniform(.20, .32)) for _ in range(6)]
    for x, y, q in b:
        p.disc(x, y, q, dim)
    for x, y, q in b:
        p.disc(x - q * .18, y + q * .22, q * .72, lit)


def house(bag, L, x, y, s=1., wall='#f4efe4', roof='#a04a34'):
    """One of the keepers' houses."""
    a, b, h = 24 * s, 15 * s, 22 * s
    n = lambda *v: np.array(v, float)
    bag.box(x - a, y - b, 0, x + a, y + b, h, L(wall, n(0, 0, 1)), L(wall, n(1 if bag.cam.e[0] > x else -1, 0, 0)), L(wall, n(0, 1 if bag.cam.e[1] > y else -1, 0)))
    top = h + 12 * s
    for s_ in (-1, 1):
        bag.face([(x - a * 1.08, y + s_ * b * 1.15, h - 1), (x + a * 1.08, y + s_ * b * 1.15, h - 1), (x + a * 1.08, y, top), (x - a * 1.08, y, top)], L(roof, n(0, s_ * .6, .8)), bias=-1)
        bag.face([(x + s_ * a, y - b, h), (x + s_ * a, y + b, h), (x + s_ * a, y, top)], L(wall, n(s_, 0, 0)), bias=-1)
    for k in range(4):
        for z in (4, 13):
            u = x - a + (k + .5) * 2 * a / 4
            for s_ in (-1, 1):
                if (bag.cam.e[1] - y) * s_ > b:
                    bag.face([(u + q * s, y + s_ * (b + .2), (z + v) * s) for q, v in ((-1.6, 0), (1.6, 0), (1.6, 5), (-1.6, 5))], L('#3a4256', n(0, s_, 0)), bias=-2)


def breaker(f, y, high, seed=1, speed=1., light='#8fd6cf', mid='#2f7f9a', dark='#173a5a', foam='#ffffff', a=1., lean=.0):
    """A wave that stands up in front of the camera, sun through its back, lace running down. Picture points."""
    r, c, t = np.random.default_rng(seed), f._open().c, f.t * speed
    line = []
    for x in range(-40, W + 60, 18):
        q = .55 * math.sin(x / 250 + t * 1.4 + seed) + .28 * math.sin(x / 104 - t * 2.1 + seed * 2) + .12 * math.sin(x / 43 + t * 3.3)
        line.append((x, y - high * (.55 + .45 * q) + lean * (x - W / 2)))
    g = C.LinearGradient(0, y - high, 0, y + high * 1.5)
    for s, tone in ((0, light), (.28, mix_hex(light, mid, .6)), (.6, mid), (1, dark)):
        g.add_color_stop_rgba(s, *col(tone)[:3], a)
    c.new_path()
    c.move_to(-40, H + 50)
    for p in line:
        c.line_to(*p)
    c.line_to(W + 60, H + 50)
    c.close_path()
    c.set_source(g)
    c.fill()
    c.set_line_cap(C.LINE_CAP_ROUND)
    for p, q in zip(line, line[1:]):
        up = cl((y - p[1] + lean * (p[0] - W / 2)) / high)
        c.set_source_rgba(*mix_hex(mix_hex(light, mid, .3), foam, .45 + .55 * up), a)
        c.set_line_width(6 + 26 * up)
        c.move_to(*p)
        c.line_to(*q)
        c.stroke()
    for b, d, e in r.random((70, 3)):                                      # lace that slides down the back
        x = (b * (W + 200) + 30 * math.sin(t + d * 9)) % (W + 200) - 100
        i = int(cl((x + 40) / 18, 0, len(line) - 1))
        u = (d + t * (.10 + .12 * e)) % 1
        yy = line[i][1] + 12 + u * high * 1.3
        c.set_source_rgba(*col(foam)[:3], a * (1 - u) * .55)
        c.set_line_width(2 + 7 * e * (1 - u))
        n = 26 + 70 * e
        c.move_to(x - n, yy + 6)
        c.curve_to(x - n / 3, yy - 9, x + n / 3, yy + 13, x + n, yy)
        c.stroke()


def spray(f, x, y, t0, n=60, speed=1000, seed=1, size=8, life=1.2, tone='#ffffff'):
    """Water thrown up, in picture points."""
    u = f.t - t0
    if not 0 < u < life:
        return
    r, s = np.random.default_rng(seed), f._open()
    for b, d, e in r.random((n, 3)):
        an, v = math.pi * (.15 + .7 * b), speed * (.25 + .75 * d)
        s.dot(x + math.cos(an) * v * u * .6, y - math.sin(an) * v * u + 950 * u * u, size * (.4 + e), col(tone)[:3], (1 - u / life) * .9)


def downpour(f, n=190, a=.34, tone='#eaf2f6', slant=.16, speed=2700, seed=2):
    r, c = np.random.default_rng(seed), f._open().c
    for part, k in enumerate((.5, .8, 1.25)):
        for b, d, e in r.random((n // 3, 3)):
            y = (b * (H + 300) + f.t * speed * k * (.9 + .2 * e)) % (H + 300) - 150
            x = d * (W + 900) - 100 - slant * y
            c.move_to(x, y)
            c.line_to(x + slant * 90 * k, y - 90 * k)
        c.set_source_rgba(*col(tone)[:3], a * k)
        c.set_line_width(2. * k)
        c.stroke()


CREW = dict(top='#f0675c', legs='#33415f')


def worker(bag, x, y, face=1, helmet='#ffffff', top='#f58a3c', step=0., lean=0., arms=((-60, -20), (-95, -100)), h=5.9, sit=False, bias=-2., z=0.):
    bag.man(x, y, z, h, bias, top=top, legs='#33415f', face=face, helmet=helmet, step=step, lean=lean, arms=arms, sit=sit)


def crowd(f, n, y, size, seed=5, tone='#1a2036', up=.3, umbrellas=False, wave=1., helmets=False):
    """The backs of people in front of the camera, in picture points."""
    r = np.random.default_rng(seed)
    c = f._open().c
    for k in range(n):
        x = (k + .5) * W / n + r.uniform(-.3, .3) * W / n
        s, yy = size * r.uniform(.85, 1.15), y + r.uniform(-.1, .25) * size
        yy += 5 * math.sin(f.t * 3 + k * 2)
        t = mix_hex(tone, ['#f0675c', '#f6b21b', '#4f7fb8', '#ffd7cf', '#5a9a8a'][k % 5], .22)
        with paper(f) as p:
            p.disc(x, yy - s * .62, s * .27, mix_hex(t, '#000000', .25))
            p.poly(curve([(x - s * .52, yy + s * 1.9), (x - s * .5, yy), (x - s * .22, yy - s * .28), (x + s * .22, yy - s * .28), (x + s * .5, yy), (x + s * .52, yy + s * 1.9)], 6), t)
            if umbrellas and k % 2 == 0:
                u = ['#f0675c', '#f6b21b', '#f4f4f0', '#3f8fb8'][k // 2 % 4]
                p.line([(x + s * .3, yy), (x + s * .3, yy - s * 1.6)], '#2a3040', s * .05)
                p.poly(curve([(x - s * .8, yy - s * 1.15), (x - s * .45, yy - s * 1.72), (x + s * .3, yy - s * 2.0), (x + s * 1.05, yy - s * 1.72), (x + s * 1.4, yy - s * 1.15)], 8, False), mix_hex(u, '#8a96a4', .25))
                for q in (-.8, -.07, .67):
                    p.poly(curve([(x + s * q, yy - s * 1.15), (x + s * (q + .36), yy - s * 1.27), (x + s * (q + .73), yy - s * 1.15)], 5, False), mix_hex(u, '#2a3040', .45))
            elif helmets:
                h = ['#ffffff', '#f6b21b', '#f0675c'][k % 3]
                p.poly(curve([(x - s * .34, yy - s * .66), (x - s * .30, yy - s * .92), (x, yy - s * 1.05), (x + s * .30, yy - s * .92), (x + s * .34, yy - s * .66)], 8, False), h)
                p.line([(x - s * .38, yy - s * .66), (x + s * .38, yy - s * .66)], mix_hex(h, '#2a3040', .3), s * .07)
            elif r.random() < up:
                q = .18 * math.sin(f.t * 6 * wave + k)
                p.line([(x + s * .42, yy + s * .05), (x + s * (.62 + q * .4), yy - s * .6), (x + s * (.5 + q), yy - s * 1.15)], t, s * .17)


def schooner(p, s, t):
    """A sailing ship of the 1870s, s feet long."""
    with p.at(0, 0, 2.5 * math.sin(t * 1.4), s):
        p.poly(curve([(-.5, .10), (-.42, 0), (.38, 0), (.56, .13), (.2, .085), (-.3, .085)], 6), '#3a2a26')
        for x, h in ((-.2, .78), (.14, .86)):
            p.line([(x, .05), (x, h)], '#4a3628', .014)
            p.poly(curve([(x - .01, .14), (x - .27, .17), (x - .22, h * .78), (x - .01, h * .92)], 5), '#f6ecd4')
        p.poly([(.17, .8), (.17, .2), (.60, .17)], '#efe2c4')


# --- pictures ---------------------------------------------------------------------------------------------
def P(s, w, z=0.):
    """s: feet towards the sea from the old place, w: feet northwards along the beach."""
    return np.array([R2 * (s + w), R2 * (w - s), z])


def go(a, b, u):
    return np.array(a, float) * (1 - u) + np.array(b, float) * u


def jolt(f, k):
    return np.array([math.sin(f.t * 61), math.sin(f.t * 47 + 1), math.sin(f.t * 53 + 2)]) * k


def s0(f, i, front=False):
    t, u = f.t, wind(f, 0)
    x = -8 - 46 * ss(t / 4.2)
    cam = Cam(go((226, -190, 20), (204, -180, 25), u) + jolt(f, .10), go((4, 2, 78), (-26, 4, 74), u), 62)
    if front:
        cam = Cam((186, -176, 15), (-4, 0, 84), 62, roll=-5)
    bag = place(f, cam, MORNING, 46, cloud=('#fff0dc', '#c98a92', dict(seed=5, low=8, high=30, size=6)), wild=1.6)
    shadow(bag, MORNING, x, 0)
    h = carriage(bag, MORNING, x, fine=0, push=2.5, track=(x - 130, x + 64))
    lighthouse(bag, MORNING, x, 0, h, tilt=(-.05 if front else .004 * math.sin(t * 2.3), .003 * math.sin(t * 3.1)))
    for k, (dx, y) in enumerate(((60, -34), (30, -38), (-40, -36), (72, -12))):
        worker(bag, x + dx, y, -1, '#ffffff' if k % 2 else '#f6b21b', step=math.sin(t * 7 + k), lean=-6)
    gulls(bag, 3, 7, 40, -20, 128, 86, 3.4, 20)
    bag.draw()
    breaker(f, 1560, 330, 4, 1.15, lean=-.30, light='#9fe0d0', mid='#3c8fa6', dark='#1c4060')
    spray(f, 250, 1420, -.25, 90, 1300, 3, 10, 1.5)
    spray(f, 840, 1440, .85, 110, 1500, 5, 11, 1.5)
    spray(f, 420, 1430, 2.2, 90, 1300, 7, 10, 1.5)
    breaker(f, 1830, 210, 9, 1.3, lean=.08, light='#7cc8c6', mid='#2a6f8c', dark='#12304e')
    f.big(0, '4,800 TONS', 250, 170, GOLD, delay=-.3)


def s1(f, i):
    u = wind(f, i)
    cam = Cam(P(-390, -118, 330) + go((0, 0, 30), (0, 0, 0), u), P(620, 80, 0), 58)
    bag = place(f, cam, SEPIA, 1500, road=0., cloud=('#fff6e0', '#d2b488', dict(seed=2, low=5, high=14, size=5)))
    shadow(bag, SEPIA, a=.28, tone='#4a3a2a')
    house(bag, SEPIA, -150, 60)
    house(bag, SEPIA, -190, -40, .8)
    lighthouse(bag, SEPIA, lamp=0)
    for k, (s_, w_, q) in enumerate(((2050, 520, 210), (2700, 90, 190), (1800, -420, 170))):
        bag.call(P(s_, w_ + 9 * f.t, 0), lambda p, q=q, k=k: schooner(p, q, f.t + k))
    grove(bag, SEPIA, 4, 150, lambda r: P(r.uniform(-320, 1100), r.uniform(-700, 900))[:2], (8, 20), ('#8f8a58', '#a39a66', '#7c7a50'))
    gulls(bag, 8, 5, 120, -90, 120, 80, 3.4)
    bag.draw()
    sea = P(1480, -70)
    span(f, cam, (24, -18, 2), sea, '1,500 FEET', f.k(i, 1.4, .9), 130, '#ffffff', -120, 90)


def s2(f, i):
    u = wind(f, i)
    creep = ss((f.since(i) + .1) / (f.q[i][1] - f.q[i][0] - .3))
    shore = 1500 * (1 - creep) ** 1.5 + 120
    eye = go(P(115, 0, 1000), P(52, 0, 600), u)
    cam = Cam(eye, P(mix(175, 92, u), 0, 0), 58)
    bag = place(f, cam, NOON, shore, road=0., wild=2.4)
    shadow(bag, Light(DAWN, -45, 34, (1, 1, 1), (1, 1, 1), '#000000', '#000000', '#000000', '#000000'), a=.30)
    house(bag, NOON, -150, 60)
    house(bag, NOON, -190, -40, .8)
    lighthouse(bag, NOON)
    grove(bag, NOON, 4, 46, lambda r: P(r.uniform(-420, -90), r.uniform(-400, 400))[:2], (8, 18))
    gulls(bag, 8, 6, 60, -60, 420, 120, 5)
    bag.draw()
    k = ss((creep - .93) / .07)
    span(f, cam, P(24, 0, 1), P(118, 0, 1), None, k, 120, GOLD)
    if not f.clean:
        f.s.text(str(int(1870 + 100 * creep)), W / 2, 300, 210, WHITE, outline=.09)
    if k > 0:
        x, y = cam(P(70, 0, 1))
        f.s.text('120 FEET', x + 235, y + 30, 120, col(GOLD)[:3], k, outline=.10, fit=440)


# --- cut open ---------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def flat_tower(close=False):
    """The lighthouse from the side, for cuts and for play. close: only its foot, in fine detail."""
    def paint(p):
        p.poly([(-20.4, 0), (20.4, 0), (20, 4), (-20, 4)], '#cfc6b8')
        p.poly([(-18.4, 4), (18.4, 4), (16.8, 20), (-16.8, 20)], '#a8432f')
        for s in (-1, 1):
            p.poly([(s * 7.6, 4), (s * 18.4, 4), (s * 16.8, 20), (s * 7, 20)], '#8a3426')
            for j in range(5):
                h = 4 + j * 3.2
                w = 2.4 if j % 2 else 1.5
                for q, n in ((7.6 - .1 * j, 1), (18.5 - .1 * (h - 4), -1)):
                    p.box(min(s * q, s * (q + n * w)), h, max(s * q, s * (q + n * w)), h + 2.7, '#dcd3c4')
        p.box(-2.9, 4, 2.9, 15, '#e2dacb')
        p.poly([(-3.8, 15), (3.8, 15), (0, 18)], '#e2dacb')
        p.box(-1.8, 4, 1.8, 14, '#2a3140')
        p.poly([(-17.4, 20), (17.4, 20), (18.8, 22.4), (17, 24.5), (-17, 24.5), (-18.8, 22.4)], '#d8cfc0')
        rows = 150
        p.poly([(-radius(z), z) for z in np.linspace(24.5, 170, 40)] + [(radius(z), z) for z in np.linspace(170, 24.5, 40)], '#f6f1e6')
        for j in range(rows):
            z0, z1 = 24.5 + 145.5 * j / rows, 24.5 + 145.5 * (j + 1) / rows + .1
            r, r1 = radius(z0), radius(z1)
            o, o1 = 3 * math.pi * j / rows, 3 * math.pi * (j + 1) / rows
            side = lambda v: math.sin(cl(v, -math.pi / 2, math.pi / 2))
            for k in range(-12, 4):
                a, b = k * math.pi + .4, k * math.pi + math.pi / 2 + .4
                if b + o1 > -math.pi / 2 and a + o < math.pi / 2:
                    p.poly([(r * side(a + o), z0), (r * side(b + o), z0), (r1 * side(b + o1), z1 + .2), (r1 * side(a + o1), z1 + .2)], '#23262f')
        for j, h in enumerate((50, 78, 106, 134)):
            p.box(-1, h, 1, h + 5, '#4a5064', edge='#cfc8ba', ew=.4)
        edge = [(-radius(z), z) for z in np.linspace(24.5, 170, 30)] + [(radius(z), z) for z in np.linspace(170, 24.5, 30)]
        p.poly(edge, p.shade(-16, 0, 16, 0, ((0, '#1a2040', .0), (.45, '#1a2040', .0), (1, '#1a2040', .55))))
        p.poly([(-8.9, 168), (8.9, 168), (13, 175), (-13, 175)], '#2c2f3a')
        p.box(-13.4, 175, 13.4, 176.2, '#474b59')
        p.box(-7, 176, 7, 183, '#2c2f3a')
        p.box(-8.6, 183, 8.6, 184, '#474b59')
        p.box(-6.2, 184, 6.2, 192.4, '#8aa4c0')
        for k in range(7):
            p.line([(-6.2 + k * 2.07, 184), (-6.2 + k * 2.07, 192.4)], '#2c2f3a', .5)
        p.poly([(-7.4, 192.4), (7.4, 192.4), (1, 198), (-1, 198)], '#2c2f3a')
        p.disc(0, 199, 1.2, '#474b59')
        p.line([(0, 199), (0, 205)], '#474b59', .5)
        for r_, h0, h1 in ((13.1, 176, 179.8), (8.4, 184, 187)):
            for k in range(13):
                x = r_ * math.sin(-math.pi / 2 + k * math.pi / 12)
                p.line([(x, h0), (x, h1)], '#3a3e4b', .3)
            p.line([(-r_, h1), (r_, h1)], '#3a3e4b', .4)
    return Art(-24, 0, 24, 46, 40., paint, grain=.05) if close else Art(-24, 0, 24, 206, 8., paint, grain=.05)


@functools.lru_cache(None)
def dig():
    """The ground under the tower, cut open: granite, two layers of crossed timbers, wet sand."""
    def paint(p):
        r = np.random.default_rng(6)
        p.box(-40, -30, 40, 0, p.shade(0, 0, 0, -30, ((0, '#f2d49a'), (.16, '#dcb477'), (.3, '#b58a58'), (1, '#6e5240'))))
        for _ in range(900):
            x, y = r.uniform(-40, 40), -30 * r.random()
            p.disc(x, y, r.uniform(.03, .14), ['#fff0c4', '#8a6644', '#c99a62'][r.integers(3)], .6)
        for _ in range(26):
            y = -r.uniform(.4, 29)
            p.line(curve([(-40 + k * 10, y + r.uniform(-.25, .25)) for k in range(9)], 5, False), '#8a6644', .10, .35)
    return Art(-40, -30, 40, 0, 22., paint, grain=.10)


@functools.lru_cache(None)
def granite():
    def paint(p):
        r = np.random.default_rng(3)
        for row, (y, half) in enumerate(((-2, 20.8), (-4, 21.6), (-5.9, 22.4))):
            x = -half
            while x < half - .3:
                w = min(r.uniform(2.6, 4.6), half - x)
                if half - x - w < 1.2:
                    w = half - x
                t = r.uniform(.80, 1.04)
                p.box(x + .06, y + .06, x + w - .06, y + 1.94, tuple(cl(v * t) for v in col('#a9a6a8')[:3]), r=.25)
                p.line([(x + .3, y + 1.8), (x + w - .3, y + 1.8)], '#e4e0dc', .09, .7)
                x += w
    return Art(-23, -6, 23, .1, 26., paint, grain=.16)


def timbers(p, rot=lambda x: 0., sag=0., seed=5):
    """Two crossed layers of yellow pine, one seen from the side, one from the end."""
    r = np.random.default_rng(seed)
    for k in range(4):
        x0, x1 = -24 + k * 12, -24 + (k + 1) * 12 - .2
        q = rot((x0 + x1) / 2)
        tone = mix_hex('#e8a84a', '#3a2c26', q)
        y = -7 - sag * q * .8
        top = [(x, y + .98 - (.5 * q * (.5 + .5 * math.sin(x * 5.1 + k)))) for x in np.linspace(x0, x1, 22)]
        p.poly(top + [(x1, y), (x0, y)], tone, edge=mix_hex('#a86a24', '#1c1412', q), ew=.07)
        for j in range(3):
            p.line([(x0 + .3, y + .22 + j * .25), (x1 - .3, y + .24 + j * .25 + r.uniform(-.06, .06))], mix_hex('#b87a30', '#1c1412', q), .05, .7)
    for k in range(24):
        x = -24 + k * 2 + .5
        q = rot(x)
        tone = mix_hex('#f0b85c', '#3a2c26', q)
        y = -8.05 - sag * q
        s = .5 * (1 - .28 * q)
        p.box(x - s, y, x + s, y + 1. * (1 - .25 * q), tone, edge=mix_hex('#a86a24', '#1c1412', q), ew=.07, r=.10)
        for m in (.36, .24, .12):
            p.disc(x, y + .5, m, None, edge=mix_hex('#b87a30', '#1c1412', q), ew=.045)


def under(f, L=MORNING):
    """The sky above the cut."""
    f.sky([(0, '#ffd0a4'), (10, '#ffc2a4'), (34, '#a9c0e4'), (80, '#6fa9e0')])


def s3(f, i):
    u = ss(f.since(i) / max(.1, f.q[i][1] - f.q[i][0] - .5))
    z = 18 * (54 / 18) ** u
    f.view(mix(2, 0, u), mix(34, -4.2, u), z)
    under(f)
    f.art(dig())
    f.art(flat_tower(z > 36))
    with f.world() as p:
        p.box(-60, -30, 60, -4, '#1f9fe0', .36)
        p.line([(x, -4 + .07 * math.sin(x * 2 + f.t * 3)) for x in np.linspace(-40, 40, 120)], '#bfe8ff', .12, .9)
    f.art(granite())
    with f.world() as p:
        timbers(p)
        figure(p, 24.4, 0, 5.8, top='#5a6f9a', legs='#2c3350', hat='#3a2c28', face=-1)
        figure(p, -25, 0, 5.8, top='#8a5a4a', legs='#2c3350', hat='#3a2c28', arms=((-30, 10), (-95, -100)))
        r = np.random.default_rng(1)
        for b, d, e in r.random((40, 3)):
            a = (b + f.t * .12 * (.5 + e)) % 1
            p.disc(-14 + 28 * d, -14 + 9 * a, .05 + .07 * e, '#d8f4ff', .7 * (1 - a))
    k = f.k(i, .70 * (f.q[i][1] - f.q[i][0]), .4)
    f.label('LOGS', 0, -18.2, 230, GOLD, k)


def s4(f, i):
    u, s = wind(f, i), f.since(i)
    half = (f.q[i][1] - f.q[i][0]) * .47
    eat = lambda x: ss((s - half - .15 - (11 - x) * .075) / .7)
    sag = .55 * ss((s - half - 1.2) / 1.0)
    f.view(mix(-3.5, 2.5, ss((s - half + .5) / 1.2)), -6.2 + .2 * u, mix(74, 62, ss((s - half) / 1.4)))
    if s > half + 1.1:
        f.shake(5 * ss((s - half - 1.1) / .3))
    under(f)
    f.art(dig())
    f.art(flat_tower(True), turn=-1.1 * sag, pivot=(0, 0), y=-sag * .5)
    front = 13 - 24 * ss((s - half + .25) / 1.5)
    with f.world() as p:
        p.box(-60, -30, 60, -4, '#1f9fe8', .46)
        pts = [(front + .7 * math.sin(y * 1.7 + f.t * 2.2) + .5 * math.sin(y * 3.9 - f.t * 3), y) for y in np.linspace(-30, -3.9, 260)]
        p.poly(pts + [(60, -3.9), (60, -30)], '#4fa06a', .66)
        p.line(pts, '#d8ffe8', .16, .9)
    f.art(granite(), turn=-1.1 * sag, pivot=(0, 0), y=-sag * .5)
    with f.world() as p:
        timbers(p, eat, 1.4)
        r = np.random.default_rng(2)
        for b, d, e in r.random((130, 3)):                                  # grains of salt and bubbles of fresh water
            x = -16 + 34 * b
            y = -30 + 26 * ((d + f.t * .05 * (.4 + e)) % 1)
            if x > front + 1:
                with p.at(x + .2 * math.sin(f.t * 2 + b * 9), y, 45 + 40 * e, .16 + .16 * e):
                    p.box(-.5, -.5, .5, .5, '#ffffff', .85)
            else:
                p.disc(x, y, .05 + .09 * e, '#d8f4ff', .6)
        for b, d, e in r.random((50, 3)):                                   # rotten crumbs sink
            x = -11 + 23 * b
            q = eat(x)
            if q > .3:
                w = (d + f.t * .5 * (.5 + e)) % 1
                p.disc(x + .3 * math.sin(w * 7 + b), -8.2 - 4 * w, .08 + .14 * e, '#2a1e1a', q * (1 - w))
    if s < half + .1:
        f.label('FRESH', -3.5, -11.6, 150, '#bfe8ff', f.k(i, .1, .25) * (1 - ss((s - half + .1) / .2)))
    f.label('SALT', 3.2, -12.2, 190, '#e8fff0', ss((s - half - .3) / .3))


def s5(f, i):
    s = f.since(i)
    half = (f.q[i][1] - f.q[i][0]) * .60
    if s < half:
        u = cl(s / half)
        cam = Cam((118 - 10 * u, -196, 8), (-2, 0, 92), 62)
        bag = place(f, cam, EVENING, 120, cloud=('#ffc79a', '#7a4a78', dict(seed=12, low=6, high=34, size=6)))
        T = lighthouse(bag, EVENING)
        bag.draw()
        k = eo((s - .35) / .7)
        if k > 0:                                                          # what they are afraid of, in chalk
            a = math.radians(34 * ss((s - .7) / 1.1))
            hx, hy, hz = -radius(92), 0, 92
            view = cam.R[0]                                                # falls to the side as seen from here
            def fall(r, z):
                dx, dz = r - hx, z - hz
                q = hx + dx * math.cos(a) - dz * math.sin(a), hz + dx * math.sin(a) + dz * math.cos(a)
                return cam(T(view[0] * q[0], view[1] * q[0], q[1]))
            with paper(f) as p:
                jag = [(r, 92 + 5 * math.sin(r * 2.3) + 2 * math.sin(r * 5)) for r in np.linspace(-radius(92) - 1, radius(92) + 1, 14)]
                n = int(2 + 12 * k)
                p.line([cam(T(view[0] * r, view[1] * r, z)) for r, z in jag[:n]], '#2a1626', 17)
                p.line([cam(T(view[0] * r, view[1] * r, z)) for r, z in jag[:n]], '#ffffff', 9)
                out = [(-radius(z), z) for z in np.linspace(92, 170, 8)] + [(-13, 175), (-7, 177), (-6, 192), (0, 199), (6, 192), (7, 177), (13, 175)] + [(radius(z), z) for z in np.linspace(170, 92, 8)]
                g = ss((s - .6) / .3)
                p.poly([fall(*q) for q in out], '#ffffff', .16 * g)
                p.line([fall(*q) for q in out], '#ffffff', 7, g, dash=[26, 20])
                r = np.random.default_rng(4)
                for b, d, e in r.random((26, 3)):
                    w = s - .8 - .5 * d
                    if w > 0:
                        x, y = cam(T(view[0] * (-12 + 24 * b), view[1] * (-12 + 24 * b), 92 - 60 * w * w))
                        with p.at(x - 60 * w * (b - .3), y, 200 * w * e, 15 + 14 * e):
                            p.box(-.9, -.5, .9, .5, None, edge='#ffffff', ew=.25)
        crowd(f, 6, 1610, 200, 7, '#22162e', .55)
        with paper(f) as p:
            for x, word, q in ((205, 'LEAVE IT!', .0), (850, 'NO!', 1.3)):
                y = 1180 + 22 * math.sin(f.t * 4 + q)
                with p.at(x, y, 4 * math.sin(f.t * 3 + q)):
                    p.line([(0, 0), (0, 420)], '#4a3040', 18)
                    p.box(-170 if len(word) > 4 else -110, -100, 170 if len(word) > 4 else 110, 70, '#fff4dc', edge='#22162e', ew=8, r=10)
        for x, word, q in ((205, 'LEAVE IT!', .0), (850, 'NO!', 1.3)):
            f.s.text(word, x, 1180 + 22 * math.sin(f.t * 4 + q) + 20, 92, col('#c9382c')[:3], outline=0, shadow=False, fit=300)
        return
    s -= half                                                              # on the scales of the court
    f.view(0, 0, 1, mid=960)
    img = np.linspace(0, 1, H)[:, None, None] * np.float32(col('#e8637a')[2::-1]) + (1 - np.linspace(0, 1, H)[:, None, None]) * np.float32(col('#4a2f66')[2::-1])
    f.img = np.broadcast_to((img * 255).astype(np.uint8), (H, W, 3)).copy()
    swing = 9 * math.sin(s * 2.6) * math.exp(-s * .5) - 4
    with paper(f) as p:
        for k in range(6):                                                  # columns of a courthouse
            x = -40 + k * 232
            p.box(x - 58, 330, x + 58, 1560, p.shade(x - 58, 0, x + 58, 0, ((0, '#8a4f78'), (.35, '#c77a90'), (1, '#5a3460'))))
            for q in (-30, 0, 30):
                p.line([(x + q, 350), (x + q, 1540)], '#4a2a54', 8, .5)
            p.box(x - 84, 290, x + 84, 335, '#d98a98')
            p.box(x - 84, 1555, x + 84, 1610, '#b06a84')
        p.poly([(-40, 290), (W + 40, 290), (W + 40, 190), (W / 2, -60), (-40, 190)], '#b06a84')
        p.poly([(90, 250), (W - 90, 250), (W / 2, 20)], '#7a4470')
        for k in range(4):
            p.box(-40, 1610 + k * 80, W + 40, 1690 + k * 80, mix_hex('#c77a90', '#3a2048', .25 * k))
            p.line([(-40, 1612 + k * 80), (W + 40, 1612 + k * 80)], '#ffb8b0', 5, .6)
        c0 = (W / 2, 560)
        p.line([(W / 2, 520), (W / 2, 1500)], '#3a2410', 44)
        p.line([(W / 2, 520), (W / 2, 1500)], GOLD, 30)
        p.poly([(W / 2 - 190, 1560), (W / 2 + 190, 1560), (W / 2 + 120, 1490), (W / 2 - 120, 1490)], GOLD, edge='#3a2410', ew=8)
        r = math.radians(swing)
        ends = [(c0[0] + sg_ * 360 * math.cos(r), c0[1] + sg_ * 360 * math.sin(r)) for sg_ in (-1, 1)]
        p.line(ends, '#3a2410', 42)
        p.line(ends, GOLD, 28)
        p.disc(*c0, 40, GOLD, edge='#3a2410', ew=8)
        for x, y in ends:
            for q in (-170, 170):
                p.line([(x, y), (x + q, y + 560)], '#ffe3a0', 6)
            p.poly(curve([(x - 190, y + 555), (x + 190, y + 555), (x + 110, y + 625), (x - 110, y + 625)], 8), '#d9921a', edge='#3a2410', ew=7)
    (ax, ay), (bx, by) = ends
    f.view(0, 0, 2.55, mid=ay + 556)
    f.cx = -(ax - W / 2) / 2.55
    f.art(flat_tower())
    with paper(f) as p:
        t = f.t
        w = [(bx + 170 * math.cos(q), by + 560 - 90 - 60 * math.sin(q)) for q in np.linspace(math.pi, 0, 3)]
        sea_ = [(bx - 176, by + 556), (bx - 170, by + 470 + 10 * math.sin(t * 5)), (bx - 120, by + 380), (bx - 20, by + 290 + 12 * math.sin(t * 4)), (bx + 90, by + 300), (bx + 130, by + 370), (bx + 60, by + 372), (bx + 40, by + 430), (bx + 110, by + 480), (bx + 176, by + 556)]
        p.poly(curve(sea_, 8), '#2f8fb4', edge='#173a5a', ew=7)
        p.line(curve(sea_[1:8], 8, False), '#ffffff', 20)
        for k in range(4):
            p.line(curve([(bx - 130 + k * 26, by + 540), (bx - 100 + k * 36, by + 470 - k * 8), (bx - 20 + k * 30, by + 400 - k * 6)], 6, False), '#9fe0e0', 8, .8)


def s6(f, i):
    u, t = wind(f, i), f.t
    cam = Cam(go((74, -66, 8), (62, -60, 6.5), u) + jolt(f, .03), go((2, -4, 15), (6, -8, 10), u), 62)
    bag = place(f, cam, LAMPS, 120, road=0.)
    L = Light(NIGHT, -75, 22, (1.02, .93, .78), (.24, .27, .46), '#5a5468', '#2c3a44', '#1a2648', '#2a3560', glow=(), glint=0)
    bag.box(-27, -27, .05, 27, 27, 2.2, L('#a9a6a8', UP), L('#a9a6a8', np.array([1., 0, 0])), L('#a9a6a8', np.array([0, -1., 0])), bias=30)
    for k in range(9):
        bag.line((-27 + k * 6.6, -27.1, .1), (-27 + k * 6.6, -27.1, 2.2), .2, '#3a3c50', bias=10)
        bag.line((27.1, -27 + k * 6.6, .1), (27.1, -27 + k * 6.6, 2.2), .2, '#3a3c50', bias=10)
    lighthouse(bag, L, 0, 0, 2.5)
    wheel = np.array([26., -40., 3.6])
    loop = [(wheel[0] - 1, wheel[1] + 3, 2.6)] + [(21.3 * math.cos(a), 21.3 * math.sin(a), 2.45) for a in np.linspace(math.radians(-62), math.radians(-62) - 1.4, 9)][::1]
    other = [(wheel[0] + 2, wheel[1] + 3, 2.6)] + [(21.3 * math.cos(a), 21.3 * math.sin(a), 2.45) for a in np.linspace(math.radians(-30), math.radians(-30) + 1.0, 8)]
    for path, sgn in ((loop, 1), (other, -1)):
        for a, b in zip(path, path[1:]):
            bag.line(a, b, .28, '#e8f2ff', bias=-12, least=3)
        pts = np.array(path)
        seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
        cum = np.concatenate([[0], np.cumsum(seg)])
        for q in np.arange(0, cum[-1], 1.9):
            d = (q + sgn * t * 16) % cum[-1]
            at = [np.interp(d, cum, pts[:, m]) for m in range(3)]
            bag.call(at, lambda p, g=d: (p.disc(0, 0, .30, '#ffffff'), p.disc(0, 0, .16, '#9fd0ff')) if int(g * 3) % 3 else (p.disc(0, 0, .34, '#ffffff'), p.lamp(0, 0, 1.7, '#cfe8ff', .8)), bias=-14)
    bag.box(19, -41, 0, 28, -36, 5.4, L(REDDISH, UP), L(REDDISH, np.array([1., 0, 0])), L(REDDISH, np.array([0, -1., 0])), bias=-4)
    def drum(p):
        p.disc(0, 0, 2.9, '#3a4052', edge='#cfd8e4', ew=.35)
        for m in range(6):
            a = t * 9 + m * math.pi / 3
            p.line([(0, 0), (2.5 * math.cos(a), 2.5 * math.sin(a))], '#cfd8e4', .3)
        p.disc(0, 0, .7, GOLD)
    bag.call(wheel + (-2, -1.6, 0), drum, bias=-16)
    worker(bag, 35, -37, -1, '#ffffff', '#f58a3c', arms=((-25, 5), (-35, -5)), lean=-8)
    worker(bag, 10, -41, 1, '#f6b21b', '#e8d44a', arms=((-50, -10), (-95, -100)))
    bag.line((40, -8, 0), (40, -8, 20), .8, '#3a4052', bias=-3)                     # a work light on a mast
    bag.call((40, -8, 20), lambda p: (p.box(-2.4, -1, 2.4, 1.4, '#ffffff'), p.lamp(0, 0, 17, '#ffe9b0', .7)), bias=-8)
    bag.draw()
    for k, a in enumerate((-62, -46, -30)):                                                # water and stone dust fly from the cut
        x, y = cam((21.5 * math.cos(math.radians(a)), 21.5 * math.sin(math.radians(a)), 2.5))
        r, s_ = np.random.default_rng(k), f._open()
        for b, d, e in r.random((60, 3)):
            q = (b + t * (1.2 + d)) % 1
            s_.dot(x + (e - .35) * 330 * q, y - 190 * d * q + 420 * q * q, 3 + 7 * d, (.86, .92, 1), .8 * (1 - q))
    f.bloom(.35, 222)
    crowd(f, 3, 1800, 250, 4, '#0e1530', helmets=True)
    f.big(i, 'DIAMONDS', 330, 190, '#dff2ff', delay=.9)


def s7(f, i):
    s, n = f.since(i), f.q[i][1] - f.q[i][0]
    out, come = ss((s - .1) / (n * .25)), ss((s - n * .22) / (n * .22))
    up = ss((s - n * .52) / (n * .46))
    u = cl(s / n)
    cam = Cam(go((52, -112, 13), (64, -100, 12), u), go((0, 0, 30), (2, 0, 17), ss(s / n * 1.3)), 62)
    L = NOON
    bag = place(f, cam, L, 120, road=0., cloud=('#ffffff', '#b6cfe6', dict(seed=6, low=10, high=34, size=6)))
    x = 130 * (1 - come)
    jack = .35 + 5.3 * up
    low = .9 + 1.7 + 2.5 + .35 + 5.3
    if come > 0:
        carriage(bag, L, x, jack=jack, track=(-60 + x, 56 + x))
    r = np.random.default_rng(8)
    for row in range(3):                                                     # the granite leaves towards us
        for k in range(8):
            q = eo(out * 1.5 - .06 * (k % 4) - .1 * row)
            a, b = -21 + k * 5.3, row * 3.55
            y = -20 - (34 + 18 * r.random()) * q
            z = b * (1 - ss(q * 1.6)) + 6 * math.sin(math.pi * cl(q))
            a += 3.5 * (r.random() - .3) * (row - 1) * 4 * q
            if True:
                bag.box(a, y, z, a + 5.1, y + 7, z + 3.4, *[L('#b4b0b2', np.array(v)) for v in ((0, 0, 1.), (1., 0, 0), (0, -1., 0))], bias=-6 if q < .5 else 0, edge='#6e6a72', ew=1.5)
    for a in (-19, 19):                                                       # shoring posts
        for b in (-19, 19):
            k = ss((s - .15) / .3) * (1 - ss((come - .7) / .3))
            if k > 0:
                bag.box(a - 1.5, b - 1.5, 0, a + 1.5, b + 1.5, low * k, *[L('#f07a3a', np.array(v)) for v in ((0, 0, 1.), (1., 0, 0), (0, -1., 0))])
    shadow(bag, L, a=.25)
    lighthouse(bag, L, 0, 0, low + 5.3 * up, tilt=(.002 * math.sin(s * 9) * up * (1 - up) * 4, 0))
    worker(bag, 48, -33, -1, '#ffffff', '#f58a3c', arms=((60, 70), (-95, -100)))
    worker(bag, -36, -36, 1, '#f6b21b', '#e8d44a', arms=((-20, 30), (-60, -10)))
    bag.box(-48, -42, 0, -39, -39, 5.5, *[L(REDDISH, np.array(v)) for v in ((0, 0, 1.), (1., 0, 0), (0, -1., 0))])
    bag.draw()
    crowd(f, 4, 1830, 210, 9, '#2a3a5a', helmets=True)
    if up > .02 and not f.clean:                                                # how far it went up
        a, b = cam((33, -27, low - 5)), cam((33, -27, low - 5 + 5.3 * up))
        with paper(f) as p:
            for c_, w_ in ((NAVY, 24), (GOLD, 14)):
                p.line([a, b], c_, w_)
                for q in (a, b):
                    p.line([(q[0] - 46, q[1]), (q[0] + 46, q[1])], c_, w_)
    f.big(i, 'UP 5 FEET', 330, 180, GOLD, delay=n * .62)


def s8(f, i):
    u, t, s = wind(f, i), f.t, f.since(i)
    x = 16 - 7.5 * s
    cam = Cam(go((62, -38, 4.4), (50, -34, 3.4), u), go((6, -12, 12.5), (4, -12, 9), u), 60)
    L = MORNING
    bag = place(f, cam, L, 120, cloud=('#fff0dc', '#c98a92', dict(seed=9, low=10, high=40, size=6)))
    h = carriage(bag, L, x, jack=1.2, track=(-110, 84), push=2.5)
    shadow(bag, L, x)
    lighthouse(bag, L, x, 0, h)
    worker(bag, 21, -29.5, 1, '#ffffff', '#f58a3c', sit=True, arms=((-35, -5), (-60, -30)), z=.9)
    bag.draw()
    f.big(i, '100 ROLLERS', 330, 180, '#ffffff', delay=.9)


def s9(f, i):
    s, n = f.since(i), f.q[i][1] - f.q[i][0]
    h1 = n * .34
    fixed = s > h1
    t = s if not fixed else s - h1
    roll = 84 * t / h1 if not fixed else 30 + 150 * t / (n - h1)
    f.sky([(-30, '#f9b9a8'), (20, '#ffd9bd'), (110, '#a9b4dc'), (230, '#6fa9e0')])
    f.view(0, 0, 4.9, mid=1210)
    cloud(f, 170 - 12 * f.t % 400, 760, 90, 4, '#fff4e2', '#e0a0a4', .95)
    cloud(f, 930 - 12 * (f.t % 40), 430, 70, 9, '#fff4e2', '#b0a0cc', .95)
    hill = lambda q, a, w: a * math.exp(-(q / w) ** 2)
    ground = lambda x: (hill(x + roll - 74, 17, 17) if not fixed else hill(x + roll - 74, 13, 15) + hill(x + roll - 140, 9, 12) + hill(x + roll - 200, 12, 15))
    at = np.linspace(-34, 34, 9)
    g = [ground(a) for a in at]
    lean, base = (math.degrees(math.atan(np.polyfit(at, g, 1)[0])) * .8, np.mean(g)) if not fixed else (0., 9.)
    tones, r = ('#ff5a4a', '#ffc21a', '#2f9fe8'), math.radians(lean)
    deck = base + 15
    with f.world() as p:
        xs = np.linspace(-120, 120, 200)
        p.poly([(x, ground(x)) for x in xs] + [(120, -160), (-120, -160)], p.shade(0, 8, 0, -140, ((0, '#f0c79a'), (.25, '#c98f66'), (1, '#5a3a4a'))))
        q = np.random.default_rng(5)
        for b, d, e in q.random((70, 3)):
            x = (b * 260 - roll) % 260 - 130
            p.disc(x, ground(x) - 8 - 120 * d, .8 + 1.6 * e, '#a86f54' if e < .6 else '#e8b488', .6)
        p.line([(x, ground(x)) for x in xs], '#3a4256', 3.2)
        p.line([(x, ground(x)) for x in xs], '#aab4c4', 1.8)
    f.art(flat_tower(), 0, deck + 8, lean, pivot=(0, 0))
    with f.world() as p:
        with p.at(0, deck, lean):
            p.box(-40, 2.6, 40, 8, YELLOW, edge='#7a5208', ew=.6)
            for a in np.linspace(-34, 34, 9):
                p.box(a - 1.6, 0, a + 1.6, 2.8, '#e7a512', edge='#7a5208', ew=.5)
        for k, a in enumerate(at):
            top, y0 = deck + a * math.sin(r), g[k] + 3.6
            c_ = tones[k // 3] if fixed else '#d2422e'
            p.disc(a, g[k] + 1.9, 1.9, '#2f3442', edge='#dfe6ee', ew=.5)
            p.box(a - 1.7, y0 + 3.6, a + 1.7, max(y0 + 4., top), '#eef2f6', edge='#3a4256', ew=.5)
            p.box(a - 3.1, y0, a + 3.1, y0 + 5.4, c_, edge='#3a2030', ew=.6, r=.6)
        if fixed:
            k = ss(t / .3)
            for m in range(3):                                            # oil runs between the jacks of one colour
                xs_, y = at[m * 3:m * 3 + 3], -13.
                for w, c_ in ((3.8, '#2a2030'), (2.5, tones[m])):
                    for a, gg in zip(xs_, g[m * 3:m * 3 + 3]):
                        p.line([(a, gg + 4), (a, mix(gg + 4, y, k))], c_, w)
                    if k > .9:
                        p.line([(xs_[0], y), (xs_[2], y)], c_, w)
                for v in range(5):
                    w = (v / 5 + f.t * .9 * (1 if m % 2 else -1)) % 1
                    p.disc(mix(xs_[0], xs_[2], w), y, .8, '#ffffff', .9 * ss((k - .9) * 10))
        for x, q in ((-66, 0), (64, 1)):
            away = 0 if fixed else (-16 if q == 0 else 16) * ss((t - .5) / h1)
            xx = x + away
            figure(p, xx, ground(xx), 15, top='#f58a3c', legs='#33415f', step=0 if fixed else .9 * math.sin(f.t * 12 + q), face=(-1 if q == 0 else 1) * (1 if not fixed else -1),
                   arms=((70, 80), (110, 100)) if not fixed else ((-20, 30), (-100, -100)))
            hard_hat(p, xx, ground(xx), 15, '#ffffff', (-1 if q == 0 else 1) * (1 if not fixed else -1))
    if not fixed and not f.clean:
        f.s.text('BUMP', W / 2, 1690, 220, WHITE, ss((s - .15) / .2), outline=.09)
    elif not f.clean:
        for m, c_ in enumerate(tones):
            k = (t - .25 - .2 * m) / .25
            f.s.text(str(m + 1), f.px(at[m * 3 + 1], 0)[0], 1690, 260 * max(.02, eo(k)), col(c_)[:3], ss(k), outline=.10)


def s10(f, i):
    s = f.since(i)
    f.sky([(-60, '#ff9a58'), (30, '#ffb35e'), (70, '#f0786a'), (140, '#a0568e'), (260, '#3f3a78')])
    f.view(0, 92, 5.6, mid=850)
    with paper(f) as p:
        p.disc(790, 1010, 190, '#fff0c0')
        p.lamp(790, 1010, 620, '#ffd28a', .6)
    cloud(f, 250 + 9 * f.t, 800, 100, 3, '#ffc79a', '#8a4f94', .95)
    cloud(f, 880 - 9 * f.t, 470, 84, 8, '#ffb08a', '#7a4488', .95)
    roll = lambda x: 9 * math.sin(x * .034 + f.t * 2.0) + 4 * math.sin(x * .09 - f.t * 1.3)
    with f.world() as p:
        p.poly([(x, 4 + .5 * roll(x * 1.3 + 60)) for x in np.linspace(-110, 110, 50)] + [(110, -140), (-110, -140)], '#8a4f6a')
        feet = [(-27, roll(-27) - 4), (30, roll(30) - 4), (4, roll(4) - 15)]
        seat = 52
        for (x, y), top in zip(feet[:2], (-15, 17)):
            p.line([(top, seat), (x, y)], '#3a1f2a', 8.4)
            p.line([(top, seat), (x, y)], '#c9762f', 6.4)
            p.line([(top - 1.4, seat), (x - 1.4, y)], '#f0a860', 1.6)
        p.poly([(x, roll(x) - 4) for x in np.linspace(-110, 110, 70)] + [(110, -140), (-110, -140)], '#d98a5a')
        p.line([(x, roll(x) - 4) for x in np.linspace(-110, 110, 70)], '#ffc98a', 1.6)
        x, y = feet[2]
        p.line([(2, seat), (x, y)], '#3a1f2a', 8.8)
        p.line([(2, seat), (x, y)], '#d98a3c', 6.8)
        p.line([(.4, seat), (x - 1.6, y)], '#ffc07a', 1.8)
        p.disc(0, seat + 1, 31, '#3a1f2a', squash=.24)
        p.disc(0, seat + 2.5, 30, '#e09a4c', squash=.22)
        p.disc(-3, seat + 3.5, 23, '#f4b86a', squash=.18)
        p.poly([(x, roll(x) - 20 + 3 * math.sin(x * .2)) for x in np.linspace(-110, 110, 70)] + [(110, -140), (-110, -140)], '#a85f5a')
        cx = -61                                                            # and a chair with four legs
        a = 13 * math.sin(f.t * 7)
        g = roll(cx) - 4
        with p.at(cx + (4 if a > 0 else -4), g + 1, a, 1.45):
            o = -4 if a > 0 else 4
            for q in (-7, -4.5, 4.5, 7):
                p.line([(q + o, 0), (q * .9 + o, 15)], '#4a2a4a', 1.7)
            p.box(-9 + o, 14, 9 + o, 16.5, '#6a3f6a')
            p.line([(-8 + o, 15), (-9.5 + o, 33)], '#4a2a4a', 2.)
            figure(p, -1 + o, 10, 27, top='#2f8fb4', legs='#22284a', sit=True, arms=((60 + 40 * math.sin(f.t * 8), 80), (120, 100)))
    f.art(flat_tower(), 0, 54.5, .5 * math.sin(f.t * 2), pivot=(0, 0), scale=.80)
    r = np.random.default_rng(3)
    with f.world() as p:                                                    # beach grass in the wind
        for k in range(15):
            x0 = -100 + 200 * (k + .5) / 15 + r.uniform(-5, 5)
            y0, big = -92 - 12 * r.random(), r.uniform(.8, 1.5)
            for m in range(9):
                a = math.radians(90 + (m - 4) * 11 + 9 * math.sin(f.t * 2.2 + k + m * .2))
                n_ = big * r.uniform(20, 34)
                p.line(curve([(x0 + m * .7, y0), (x0 + m * .7 + .5 * n_ * math.cos(a), y0 + .62 * n_), (x0 + n_ * 1.15 * math.cos(a), y0 + n_ * math.sin(a))], 7, False), ['#6a3a50', '#552c46', '#7d4a56'][m % 3], 1.5)


def s11(f, i):
    s, n = f.since(i), f.q[i][1] - f.q[i][0]
    k = ss((s - n * .45) / (n * .6))
    x = 0 - .8 * k
    cam = Cam(go((118, -70, 9), (102, -62, 10), cl(s / n)) + jolt(f, .05 * k), (16, 0, 27), 64)
    L = RAINY
    bag = place(f, cam, L, 120, cloud=('#c6ced4', '#6a7682', dict(seed=14, low=10, high=50, size=8, a=.8)))
    h = carriage(bag, L, x, track=(-110, 60), push=.8 * k)
    lighthouse(bag, L, x, 0, h)
    for m, y in enumerate((-12.5, -6.5, -.5, 5.5)):
        worker(bag, 56 + 2 * (m % 2), y + 2.5, -1, '#ffffff' if m % 2 else '#f6b21b', '#f6d21b', arms=((-10, 20), (-95, -100)), lean=-5)
    worker(bag, 34, -32, -1, '#ffffff', '#f6d21b', arms=((80, 86), (-95, -100)))
    bag.draw()
    downpour(f)
    crowd(f, 5, 1860, 190, 11, '#232a36', 0, umbrellas=True)
    downpour(f, 70, .3, speed=3300, seed=8)
    f.big(i, 'JUNE 17, 1999', 300, 150, '#ffffff', sub='3:05 P.M.')


def s12(f, i):
    """Inches: the wheel, the rail and a folding rule."""
    s = f.since(i)
    go_ = 4 * ss((s - .55) / 1.0)
    f.view(mix(5.0, 4.6, wind(f, i)), 4.4, 70, mid=930)
    f.sky([(-20, '#76838f'), (8, '#98a4ae'), (20, '#b9c2c8')])
    with f.world() as p:
        r = np.random.default_rng(4)
        p.box(-20, 9.6, 24, 30, p.shade(0, 9.6, 0, 17, ((0, '#a8760c'), (.12, YELLOW), (.75, '#ffcf4a'), (1, '#d99a14'))))
        for k in range(7):
            x = -14 + k * 5.2 + go_ - 1
            p.disc(x, 15.2, .55, '#8a620c')
            p.disc(x - .12, 15.3, .4, '#ffe08a')
        p.box(-3.9 + go_, 6.3, 5.7 + go_, 9.9, p.shade(-3 + go_, 0, 5 + go_, 0, ((0, '#8a2418'), (.3, '#f0604a'), (1, '#a83020'))), r=.3)
        p.box(-20, -3.2, 24, 0, p.shade(0, 0, 0, -3.2, ((0, '#f4f8fc'), (.12, '#aab6c4'), (.8, '#6a7686'), (1, '#3a4454'))))
        p.box(-20, -9, 24, -3.2, '#4a5260')
        p.box(-20, -30, 24, -7.6, p.shade(0, -7.6, 0, -24, ((0, '#8a8478'), (1, '#4a4644'))))
        for _ in range(60):
            p.disc(r.uniform(-16, 20), r.uniform(-22, -8.4), r.uniform(.3, .9), ['#a09a8c', '#6e6a62', '#b8b2a4'][r.integers(3)], .8)
        for a in (-2.4, 4.2):                                               # two wheels
            x = a + go_
            turn = -go_ / 3.2
            p.disc(x, 3.2, 3.2, '#3a4252', edge='#1a2030', ew=.25)
            p.disc(x, 3.2, 2.5, p.shade(x - 2, 6, x + 2, 0, ((0, '#dfe8f0'), (1, '#6a7686'))))
            for m in range(6):
                q = turn + m * math.pi / 3
                p.disc(x + 1.65 * math.cos(q), 3.2 + 1.65 * math.sin(q), .34, '#2a3242')
            p.line([(x, 3.2), (x + 2.3 * math.cos(turn + 1.2), 3.2 + 2.3 * math.sin(turn + 1.2))], CORAL, .42)
            p.disc(x, 3.2, .7, '#2a3242')
        p.box(-20, -6.6, 24, -3.9, '#ffe14a', edge='#3a3010', ew=.12)           # the rule
        for k in range(-60, 100):
            x = 4.2 + k / 4
            p.line([(x, -3.9), (x, -3.9 - (1.2 if k % 4 == 0 else .75 if k % 2 == 0 else .45))], '#2a2410', .09 if k % 4 else .14, round_=False)
        p.line([(4.2, -3.6), (4.2 + go_, -3.6)], '#d2321e', .55)
        p.poly([(4.2 + go_ - .5, -2.6), (4.2 + go_ + .5, -2.6), (4.2 + go_, -3.9)], '#d2321e')
        for b, d, e in r.random((26, 3)):                                     # drops burst on the steel
            q = (b + f.t * (1.6 + d)) % 1
            x = -5 + 17 * e
            p.disc(x, 0, .9 * q, None, 1 - q, edge='#ffffff', ew=.1, squash=.25)
            p.line([(x + .2, 9 * (1 - q)), (x + .45, 9 * (1 - q) + 1.2)], '#ffffff', .07, .6)
    if not f.clean:
        for k in range(0, 9):
            x, y = f.px(4.2 + k, -5.9)
            f.s.text(str(k), x, y + 14, 50, col('#2a2410')[:3], outline=0, shadow=False)
    downpour(f, 60, .25)
    f.big(i, '4 INCHES', 400, 210, '#ffffff', delay=(f.q[i][1] - f.q[i][0]) * .45)


def suds(f, n, x, y, seed=1, size=34, rise=900, spread=700, a=.9):
    """Soap bubbles that drift up, in picture points."""
    r, c = np.random.default_rng(seed), f._open().c
    for b, d, e, g in r.random((n, 4)):
        u = (b + f.t * (.16 + .2 * d)) % 1
        q = size * (.25 + 1.1 * g * g) * min(1, u * 6)
        px = x + (e - .5) * spread * (.35 + u) + 26 * math.sin(f.t * 2 + b * 20)
        py = y - rise * u
        k = a * min(1, (1 - u) * 4)
        gr = C.RadialGradient(px - q * .3, py - q * .3, q * .1, px, py, q)
        for s_, t_, al in ((0, '#ffffff', .05), (.7, '#dff6ff', .12), (.86, '#ff9fd0', .42), (.94, '#9fe8ff', .62), (1, '#ffffff', .9)):
            gr.add_color_stop_rgba(s_, *col(t_)[:3], al * k)
        c.set_source(gr)
        c.new_path()
        c.arc(px, py, max(1, q), 0, 7)
        c.fill()
        c.set_source_rgba(1, 1, 1, .9 * k)
        c.new_path()
        c.arc(px - q * .42, py - q * .42, max(.6, q * .13), 0, 7)
        c.fill()


def s13(f, i):
    s, n, t = f.since(i), f.q[i][1] - f.q[i][0], f.t
    u = cl(s / n)
    cam = Cam(go((-98, -25, 11.5), (-90, -21, 9), u), go((-36, 1, 15), (-38, -2, 11), u), 62)
    L = NOON
    bag = place(f, cam, L, 120, cloud=('#ffffff', '#b6cfe6', dict(seed=21, low=10, high=40, size=6)))
    x = 32 - 5 * u
    h = carriage(bag, L, x, track=(-112, 90))
    lighthouse(bag, L, x, 0, h)
    for k, (r, ph, a0) in enumerate(((-12, 0, -62), (0, 1.5, -48), (12, .8, -58), (18, 2.2, -36))):
        a = a0 + 5 * math.sin(t * 4.4 + ph)
        worker(bag, a - 3.6, r - 1.6, 1, '#ffffff' if k % 2 else '#f6b21b', ['#f58a3c', '#4f9fd0', '#e8d44a', '#f0675c'][k], sit=True, lean=8, arms=((-42, -18), (-50, -25)))
        bag.box(a - .2, r - .55, 2.62, a + 1.5, r + .55, 3.5, '#ffffff', '#e4eef6', '#c9d8e6', bias=-4)
        for m in range(24):                                                       # foam where the bar went
            b = a0 - 12 + m * 1.35
            bag.call((b, r + .3 * math.sin(m * 2.1), 2.7), lambda p, m=m: p.disc(0, .12, .30 + .16 * (m % 3), '#ffffff', .92), bias=-1)
    bag.draw()
    big = 820 + 120 * math.sin(t * 4.4)                                             # a glove and a bar, close to us
    with paper(f) as p:
        p.poly([(-20, 1700), (W + 20, 1590), (W + 20, 1760), (-20, 1890)], p.shade(0, 1600, 60, 1860, ((0, '#f4f8fc'), (.3, '#c3ccd8'), (1, '#6a7686'))))
        p.poly([(-20, 1890), (W + 20, 1760), (W + 20, H + 20), (-20, H + 20)], '#4d5666')
        r = np.random.default_rng(3)
        for k in range(90):
            q = r.random()
            xx = mix(-20, big - 130, q)
            yy = mix(1700, 1590, (xx + 20) / (W + 40)) + 40 + 80 * r.random()
            p.disc(xx, yy, 12 + 30 * r.random(), '#ffffff', .88, edge='#cfe6f4', ew=2)
        with p.at(big, mix(1700, 1590, (big + 20) / (W + 40)) + 34, -6):
            p.box(-150, -96, 150, 40, '#ffffff', edge='#b9cbdc', ew=6, r=34)
            p.box(-128, -80, 128, -18, '#f4fafe', r=24)
            for q in range(4):
                p.box(-112 + q * 62, -182, -60 + q * 62, -58, '#f58a3c', edge='#a8501c', ew=6, r=24)
            p.poly(curve([(-120, -170), (-60, -250), (90, -255), (190, -330), (290, -270), (210, -150), (130, -130)], 8), '#f58a3c', edge='#a8501c', ew=6)
            p.line([(200, -300), (520, -560)], '#4f7fb8', 150)
    suds(f, 46, 430, 1700, 5, 58, 1300, 1100)
    if s > n * .42:
        f.big(i, 'SOAP', 430, 330, '#ffffff', delay=n * .46)


def s14(f, i):
    s, n = f.since(i), f.q[i][1] - f.q[i][0]
    c_ = cl(s / n * 1.02) * 3
    k = min(2, int(c_))
    q = c_ - k
    fwd, back = ss(q / .55), ss((q - .58) / .40)
    x = 10 - 5 * (k + fwd)
    push = 5 * (fwd - back)
    u = cl(s / n)
    cam = Cam(go((84, -46, 17), (70, -52, 13), u) + jolt(f, .05 * (1 if 0 < q < .55 else 0)), go((36, -2, 11), (24, 0, 12), u), 60)
    L = MORNING
    bag = place(f, cam, L, 120, cloud=('#fff0dc', '#c98a92', dict(seed=3, low=10, high=36, size=6)))
    shadow(bag, L, x)
    h = carriage(bag, L, x, track=(-110, 92), push=push)
    lighthouse(bag, L, x, 0, h)
    worker(bag, x + 47 + push, -24, -1, '#ffffff', '#f58a3c', arms=((30, 50), (-95, -100)) if fwd < 1 else ((-60, -30), (-50, -20)), step=.4 * math.sin(s * 9))
    worker(bag, x + 20, -30, -1, '#f6b21b', '#4f9fd0', step=.6 * math.sin(s * 8))
    for m in range(-4, 16):                                                             # every five feet a mark
        a = 10 + 35 - m * 5
        bag.face([(a - .3, -37, .1), (a + .3, -37, .1), (a + .3, -28, .1), (a - .3, -28, .1)], '#ffffff', bias=70)
    bag.draw()
    if not f.clean:
        a = 5 * (k + (1 if fwd > .9 else 0))
        pop = 1 + .2 * (1 - eo((q - .5) / .2)) if q > .5 else 1
        f.s.text(f'{a} FEET', W / 2, 340, 210 * pop, col(GOLD if q > .5 else '#ffffff')[:3], outline=.09, fit=900)


def s15(f, i):
    s, n = f.since(i), f.q[i][1] - f.q[i][0]
    g = ss(s / (n * .78))
    x = -1300 - 355 * g
    L = MORNING
    cam = Cam((x + mix(330, 470, cl(s / n)), mix(-330, -300, g), mix(190, 330, ss(s / n))), (x + mix(-40, 120, g), 46, mix(66, 20, g)), 60)
    a = ss((s - n * .62) / .5)
    bag = place(f, cam, L, 120, cloud=('#fff0dc', '#c98a92', dict(seed=30, low=6, high=20, size=5)), field=(-1300, a) if a > 0 else None)
    shadow(bag, L, x)
    h = carriage(bag, L, x, fine=0, track=(x - 110, x + 80), push=2.5)
    lighthouse(bag, L, x, 0, h)
    def spot(r):
        while True:
            a_, b = r.uniform(-2600, -700), r.uniform(-420, 620)
            if not -62 < b < 262:
                return a_, b
    grove(bag, L, 11, 190, spot, (9, 22))
    for k in range(5):
        worker(bag, x + 50 + 9 * k, -30 - 5 * (k % 3), -1, '#ffffff', step=math.sin(f.t * 9 + k))
    gulls(bag, 18, 7, x, 0, 210, 120, 4, 30)
    bag.draw()
    span(f, cam, (-1300, -44, 1), (-1300 - 355 * g, -44, 1), None, 1. if g > .02 else 0, 10, GOLD)
    if not f.clean:
        f.s.text(f'{int(355 * g)} FEET', W / 2, 330, 220, col(GOLD)[:3], outline=.09, fit=940)
        f.s.text('IN ONE DAY', W / 2, 420, 80, WHITE, ss((s - .4) / .4), outline=.12)


def s16(f, i):
    s, n = f.since(i), f.q[i][1] - f.q[i][0]
    u = cl(s / n)
    x = -2860 - 40 * ss(s / (n * .5))
    L = Light(DUSK, 150, 9, (1.2, .88, .66), (.56, .46, .66), '#e0a67e', '#6f6a58', '#54508a', '#ffae74')
    cam = Cam((-2716, -168 + 14 * u, 15 + 5 * u), (-2893, 4, 82), 62)
    bag = place(f, cam, L, 120, cloud=('#ffd0a0', '#8a4f88', dict(seed=33, low=5, high=36, size=6)), slab=1.)
    h = carriage(bag, L, x, fine=0, track=(-2960, -2790), push=2.5)
    lighthouse(bag, L, x, 0, h)
    r = np.random.default_rng(3)
    grove(bag, L, 15, 46, lambda r: (-2990 - r.uniform(20, 420), r.uniform(-220, 320)), (14, 30), ('#5a5a44', '#6a5f4a', '#4a5240'))
    for k in range(7):
        worker(bag, x + 42 + 7 * (k % 4), -34 - 4 * (k % 3), 1 if k % 2 else -1, '#ffffff', '#f58a3c', arms=((70 + 15 * math.sin(f.t * 7 + k), 84), (110, 96)))
    bag.draw()
    c = f._open().c                                                                # paper in the evening wind
    for b, d, e, g in r.random((110, 4)):
        t = s - n * .36 - .5 * g
        if t > 0:
            px, py = W * b + 60 * math.sin(t * 3 + d * 9), 1500 - 1500 * (.5 + .5 * e) * eo(t / .8) + 260 * t * t * .5 + 120 * t
            c.save()
            c.translate(px, py)
            c.rotate(t * 6 * (d - .5) + d * 9)
            c.scale(1, math.cos(t * 9 + e * 6) * .9 + .1)
            c.set_source_rgba(*col([GOLD, CORAL, '#ffffff', '#6fc3e8'][int(e * 3.99)])[:3], 1)
            c.rectangle(-13, -9, 26, 18)
            c.fill()
            c.restore()
    crowd(f, 6, 1620, 190, 21, '#2a1a34', .95, wave=1.6)
    if s > n * .5:
        f.big(i, '0 BRICKS LOST', 330, 170, '#ffffff', delay=n * .55)


@functools.lru_cache(None)
def polar():
    h, w = H // 2, W // 2
    y, x = np.mgrid[0:h, 0:w].astype(np.float32)
    return x, y


def s17(f, i):
    """From space: the coast, a small light and the storm."""
    s, n = f.since(i), f.q[i][1] - f.q[i][0]
    u = ss(s / n)
    x, y = polar()
    k = mix(1., 1.16, u)
    cx, cy = mix(430, 372, u), mix(660, 590, u)
    X, Y = (x - 270) / k + 270, (y - 480) / k + 480
    rgb = lambda c: np.array(col(c)[2::-1], np.float32)
    coastline = 205 + 30 * np.sin(Y / 90) - .36 * (Y - 420) * (Y < 420) - .62 * (Y - 420) * (Y >= 420) + 10 * noise(X, Y, 1.1)
    land_ = soft(coastline - X, 0, 3)
    sound_ = soft(coastline - 26 + 6 * noise(X, Y, 2.) - X, 0, 3)
    img = rgb('#123a68') * (1 + .18 * noise(X, Y, .5))[..., None]
    img = img + (rgb('#3f8fb0') - img) * (np.exp(-np.maximum(X - coastline, 0) / 22) * .7)[..., None]
    island = np.clip(land_ - sound_, 0, 1)
    img = img + (rgb('#f0d8a4') - img) * island[..., None]
    bay = soft(coastline - 62 + 16 * noise(X, Y, .9) - X, 0, 4)
    green = rgb('#4f7a4a') * (1 + .22 * noise(X, Y, 1.7))[..., None]
    img = img + (green - img) * bay[..., None]
    r = np.hypot(x - cx, (y - cy) * 1.06) / mix(1., 1.22, u)
    a = np.arctan2(y - cy, x - cx)
    sw = a - 2.35 * np.log(r / 40 + .22) + s * .8 * np.clip(120 / (r + 60), .2, 1.3)
    arm = .5 + .5 * np.cos(sw * 2)
    tex = .8 * noise(np.cos(sw) * 150 + 250, np.sin(sw) * 150 + 250 + r * .10, .8) + .55 * noise(np.cos(sw * 2) * 60 + r * .9, np.sin(sw * 2) * 60, 1.5)
    dens = np.clip(1.5 * np.exp(-(r / 120) ** 2) + arm ** 1.3 * np.exp(-(r / 330) ** 2) * 1.5 + .7 * tex * np.exp(-(r / 300) ** 2) - .22, 0, 1)
    dens = dens * soft(r, 15, 27)
    lit = .74 + .26 * np.clip(tex * 1.4 + .5 * np.cos(a + 2.3), -1, 1)
    sh = np.roll(np.roll(dens, 16, 0), 10, 1)
    img = img * (1 - .5 * sh)[..., None]
    img = img * (1 - dens[..., None]) + (rgb('#ffffff') * lit[..., None] + rgb('#9fb4dc') * (1 - lit[..., None])) * dens[..., None]
    f.img = np.clip(cv2.resize(np.clip(img, 0, 1).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR) * 255, 0, 255).astype(np.uint8)
    px = 270 + (205 + 30 * math.sin(470 / 90) - .62 * 50 - 270 - 10) * k
    py = 480 + (470 - 480) * k
    b = .55 + .45 * math.sin(f.t * 6)
    with paper(f) as p:
        p.lamp(px * 2, py * 2, 110, '#ffe6a0', .8 * b + .2)
        p.disc(px * 2, py * 2, 15, '#ffffff', edge='#d2422e', ew=7)
        p.disc(px * 2, py * 2, 30 + 60 * (f.t * .9 % 1), None, 1 - f.t * .9 % 1, edge='#ffffff', ew=6)
    f.big(i, '7 WEEKS LATER', 330, 170, '#ffffff')


def s18(f, i):
    s, n, t = f.since(i), f.q[i][1] - f.q[i][0], f.t
    u = cl(s / n)
    cam = Cam(go((30, -37, 194), (25, -33, 196), u) + jolt(f, .35), go((-1, 0, 184), (-2, 1, 185), u), 60, roll=3 * math.sin(t * 1.7) + 4)
    L = GALE
    bag = place(f, cam, L, -40, cloud=('#6a7680', '#1c242e', dict(seed=40, low=-4, high=46, size=10, n=22, drift=26, a=.9)), wild=3.)
    T = lighthouse(bag, L, lamp=0, base=False)
    off = max(0, s - n * .80)
    at = np.array([7.0, -8.6, 176.]) + np.array([-120, 50, 26]) * off * (1 + off)
    def station(p):
        with p.at(0, 0, -230 * off + 3 * math.sin(t * 40)):
            p.line([(0, 0), (0, 13)], '#dfe6ee', .5)
            p.box(-1.1, 4, 1.1, 7, '#f4f6f8', edge='#4a5462', ew=.2)
            for k in range(3):
                a = t * 34 + k * 2.094
                p.line([(0, 13), (2.5 * math.cos(a), 13 + .7 * math.sin(a))], '#dfe6ee', .25)
                p.disc(2.5 * math.cos(a), 13 + .7 * math.sin(a), .72, CORAL)
    bag.call(at, station, bias=-9)
    bag.draw()
    r, c = np.random.default_rng(6), f._open().c                                      # rain flies sideways
    for b, d, e in r.random((230, 3)):
        x = W + 200 - ((b * 1600 + t * (2600 + 1500 * e)) % 1600)
        y = d * (H + 300) - 100 + (W - x) * .10
        c.move_to(x, y)
        c.line_to(x + 90 + 90 * e, y - 12 - 9 * e)
        c.set_source_rgba(.88, .94, 1, .16 + .30 * e)
        c.set_line_width(1.5 + 3 * e)
        c.stroke()
    f.veil('#eaf4ff', .55 * max(0, 1 - abs(s - .45) / .09) + .4 * max(0, 1 - abs(s - n * .62) / .07))
    v = int(128 * eo((s - .1) / (n * .62)))
    if not f.clean:
        f.s.text(f'{v} MPH', W / 2 + 8 * math.sin(t * 50), 350, 250, WHITE if v < 128 else col(GOLD)[:3], outline=.09, fit=940)


def s19(f, i):
    s, n = f.since(i), f.q[i][1] - f.q[i][0]
    u = ss(s / (n + 1.))
    L = REST_
    o = np.array([-2900., 0, 0])
    cam = Cam(o + P(-390, -118, 0) + go((0, 0, 260), (0, 0, 330), u), o + P(600, 80, 0) + go((0, 0, 30), (0, 0, 0), u), 60)
    bag = place(f, cam, L, 120, road=.5, cloud=('#fff4e2', '#d890a0', dict(seed=5, low=5, high=18, size=5)), hole=1.)
    shadow(bag, L, *o[:2])
    house(bag, L, o[0] - 130, 70)
    house(bag, L, o[0] - 170, -36, .8)
    lighthouse(bag, L, *o, lamp=.55 + .45 * math.sin(f.t * 2.4))
    def spot(r):
        while True:
            a_, b = r.uniform(-3200, -1500), r.uniform(-900, 900)
            if abs(b) > 60 and P(0, 0) is not None and R2 * (a_ - b) < -560 and math.hypot(a_ + 2900, b) > 60:
                return a_, b
    grove(bag, L, 9, 210, spot, (9, 22))
    gulls(bag, 5, 7, o[0] + 160, -120, 130, 100, 3.6)
    bag.draw()
    w0 = R2 * -2900
    span(f, cam, o + (20, -22, 2), P(-490, w0 - 60, 1), '1,500 FEET', f.k(i, 1.2, .8), 130, '#ffffff', -120, 90)
    k = ss((f.t - f.total + .5) / .5)
    if k > 0:
        breaker(f, mix(2400, 1560, k), 250, 4, 1.1, light='#9fe0d0', mid='#3c8fa6', dark='#1c4060')


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]


def draw(f):
    SHOTS[f.i](f, f.i)


def cover(f):
    f.t = 1.35
    f.clean = True
    s0(f, 0, True)
    f.clean = False
    f.s.text('RUN!', W / 2, 1690, 430, WHITE, outline=.08, fit=980)


def sound(m):
    at_, end = m.at, lambda i: m.q[i][1]
    dur = lambda i, j=None: at_(i + 1 if j is None else j) - at_(i)
    m.score('earth', 0, at_(4), .8)
    m.score('tension', at_(4), at_(6), .7)
    m.score('machine', at_(6), at_(9), .65)
    m.score('carnival', at_(9), at_(11), .6)
    m.score('tension', at_(11), at_(13), .4)
    m.score('earth', at_(13), at_(17), 1.)
    m.score('tension', at_(17), at_(19), 1.)
    m.score('earth', at_(19), m.seconds, .5)
    m.fx(m.rush(at_(1), 180, 2200), 0, .55)
    m.fx(m.boom(2.2, 38), .02, 1.)
    m.fx(m.rush(1.2, 300, 5200), .55, .7, .4)
    m.fx(m.groan(2.4, 60, 52), .3, .7)
    m.fx(m.rush(1.1, 300, 4800), 2.0, .6, -.4)
    m.fx(m.bell(2.2, 523), at_(1) + .1, .3)
    m.fx(m.rush(dur(1), 300, 1300), at_(1), .18)
    m.fx(m.whoosh(.9, 300, 3000), at_(1) + 1.4, .5)
    m.fx(m.ping(76, 1.2), at_(1) + 2.2, .4)
    for n in range(16):
        m.fx(m.tick(1500 + 40 * n), at_(2) + .08 * n, .3)
    m.fx(m.rush(dur(2), 200, 3600), at_(2), .55)
    m.fx(m.boom(1.8, 42), at_(2) + dur(2) * .8, 1.)
    m.fx(m.whoosh(1.6, 180, 1600, False), at_(3) + .3, .6)
    for n in range(3):
        m.fx(m.knock(150 + 25 * n), at_(3) + dur(3) * .72 + .11 * n, .7)
    for n in range(5):
        m.fx(m.ping(84 + 3 * (n % 3), .5), at_(4) + .1 + .31 * n, .22)
    turn = at_(4) + (end(4) - at_(4)) * .47
    m.fx(m.rush(1.8, 1200, 7000), turn, .5)
    m.fx(m.groan(1.4, 80, 50), turn + 1.0, .9)
    m.fx(m.crack(), turn + 1.2, .6)
    m.fx(m.crowd(dur(5) * .6), at_(5), .5)
    m.fx(m.crack(), at_(5) + .38, .9)
    for n in range(6):
        m.fx(m.knock(110 + 13 * (n % 3)), at_(5) + .9 + .16 * n, .35)
    for n in range(2):
        m.fx(m.knock(95), at_(5) + (end(5) - at_(5)) * .62 + .30 * n, 1.1)
    m.fx(m.rush(dur(6), 2200, 8000), at_(6), .3)
    m.fx(m.groan(dur(6), 92, 100), at_(6), .6)
    for n in range(7):
        m.fx(m.ping(91 + 2 * (n % 4), .5), at_(6) + 1.0 + .17 * n, .25, -.5 + .16 * n)
    for n in range(6):
        m.fx(m.knock(70 + 9 * (n % 3)), at_(7) + .15 + .14 * n, .7)
    m.fx(m.clank(180), at_(7) + dur(7) * .40, 1.)
    m.fx(m.groan(dur(7) * .5, 50, 74), at_(7) + dur(7) * .48, 1.)
    m.fx(m.boom(1.6, 46), at_(8), .9)
    m.fx(m.rumble(dur(8), 120), at_(8), 1.)
    for n in range(7):
        m.fx(m.clank(300 + 30 * (n % 3)), at_(8) + .3 + .45 * n, .25, -.4 + .13 * n)
    m.fx(m.knock(60), at_(9) + .55, 1.2)
    m.fx(m.groan(1.0, 90, 54), at_(9) + .5, .9)
    for n in range(3):
        m.fx(m.ping(72 + 4 * n, .9), at_(9) + (end(9) - at_(9)) * .34 + .28 + .2 * n, .55, -.5 + .5 * n)
    m.fx(m.rush(1.4, 300, 1800), at_(9) + (end(9) - at_(9)) * .34, .4)
    for n in range(9):
        m.fx(m.knock(240 + 40 * (n % 2)), at_(10) + .1 + .225 * n, .35, -.6)
    m.fx(m.rush(at_(13) - at_(11), 900, 6500), at_(11), .28)
    m.fx(m.boom(2.2, 36), at_(11) + .05, 1.)
    m.fx(m.groan(1.9, 44, 58), at_(11) + dur(11) * .45, 1.)
    m.fx(m.groan(1.1, 62, 74), at_(12) + .5, .9)
    m.fx(m.clank(210), at_(12) + 1.5, .9)
    m.fx(m.ping(79, 1.4), at_(12) + 1.5, .4)
    for n in range(4):
        m.fx(m.rush(.34, 1600, 5200), at_(13) + .15 + .71 * n, .45, .4)
    for n in range(12):
        m.fx(m.ping(86 + 3 * (n % 5), .25), at_(13) + .3 + .27 * n, .16, -.7 + .12 * n)
    m.fx(m.boom(1.2, 60), at_(13) + (end(13) - at_(13)) * .46, .7)
    step = (end(14) - at_(14)) / 3.06
    for n in range(3):
        m.fx(m.groan(max(.65, step * .55), 58 + 5 * n, 70 + 5 * n), at_(14) + n * step, .9)
        m.fx(m.clank(190 + 20 * n), at_(14) + (n + .56) * step, .8)
        m.fx(m.rush(.4, 700, 3000), at_(14) + (n + .6) * step, .35)
    m.fx(m.rumble(dur(15), 110), at_(15), .8)
    m.fx(m.whoosh(2.4, 200, 2600), at_(15) + .1, .5)
    for n in range(18):
        m.fx(m.tick(1200 + 50 * n), at_(15) + .12 * n, .25)
    m.fx(m.ping(81, 1.3), at_(15) + (end(15) - at_(15)) * .78, .5)
    m.fx(m.horn(1.2, 131), at_(15) + (end(15) - at_(15)) * .80, .35)
    m.fx(m.clank(120), at_(16) + .9, .9)
    m.fx(m.crowd(dur(16) - .1), at_(16) + .1, .65)
    m.fx(m.bell(2.4, 659), at_(16) + 1.3, .4)
    m.fx(m.rush(dur(17), 120, 900), at_(17), .8)
    m.fx(m.boom(2.4, 32), at_(17) + .05, 1.1)
    m.fx(m.rumble(dur(17), 80), at_(17), .9)
    m.fx(m.rush(dur(18), 260, 5200), at_(18), .7)
    for n in range(3):
        m.fx(m.explosion(1.5), at_(18) + .35 + 1.15 * n, .5)
    for n in range(14):
        m.fx(m.tick(2300), at_(18) + .07 * n + .2, .3)
    m.fx(m.clank(260), at_(18) + (end(18) - at_(18)) * .80, 1.)
    m.fx(m.rush(m.seconds - at_(19), 250, 1100), at_(19), .22)
    m.fx(m.bell(3.0, 392), at_(19) + .1, .45)
    m.fx(m.ping(76, 1.4), at_(19) + 1.9, .4)
    m.fx(m.whoosh(.6, 200, 2400), m.seconds - .62, .5)
