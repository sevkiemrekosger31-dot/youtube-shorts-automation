"""Citicorp Center, summer 1978: a skyscraper is welded back to safety at night, and nobody is told.

A real little city in feet: x to the east, y to the north, z up. The tower stands on x, y = -78..78. Cam folds it into the picture.
Light comes only from arcs, windows and red lamps, and the wet street mirrors it.
"""
from contextlib import contextmanager
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, W, Art, Pen, cl, cloud_plate, col, eo, mix, over, ss
from kit.mind import curve, figure, mix_hex

ID = 'citicorp-secret-welders'
STRUCTURE = 'Citicorp Center'
WORLD = "Welders' Night"
TELLING = 'Countdown'
KIND = 'skyscraper'
COUNTRY = 'USA'
OPENING = 'person decides'
ENDING_KIND = 'still there today'
TOPIC = 'Citicorp Center'
TITLE = 'They Secretly Fixed This Skyscraper While New York Slept'
ABOUT = ('In the summer of 1978, an engineer checked the numbers of his own New York skyscraper, Citicorp Center, and found that its bolted joints might not hold in a strong storm. '
         'For weeks, welders worked at night while the public was told almost nothing, and then a hurricane headed for the city. '
         'A later study by US government engineers suggests that the danger was smaller than he feared.')
TAGS = ['Citicorp Center', 'Skyscraper', 'New York', 'Structural Engineering', 'Welding']
SOURCES = [
    ('59 stories, nine-story legs in the middle of each side, church on the corner, 410 tons of concrete that need power, 160 percent on the bolts, 16 and 55 years, two-inch plates over more than 200 joints, 8 p.m. to 4 a.m., clean before the secretaries came, evacuation plan, strike, September 1, October, he weighed keeping silent (The New Yorker, 1995, copy at Duke University)', 'https://people.duke.edu/~hpgavin/cee421/citicorp1.htm'),
    ('Bolts instead of welds to save money, 40 and 160 percent, 1 in 16 a year without power, evacuation plan, newspapers on strike, October 1978, public in 1995', 'https://en.wikipedia.org/wiki/Citicorp_Center_engineering_crisis'),
    ('Government engineers tested the building again: corner winds were not the greater danger, and the repair may not have been needed; September 1, 1978', 'https://www.nist.gov/blogs/taking-measure/blown-away-revisiting-famous-engineering-case'),
    ('Eight-story V braces, 400-ton damper, 16 years without power, Red Cross on standby, newspapers on strike', 'https://99percentinvisible.org/episode/structural-integrity/'),
    ('Legs of 114 feet, bolts were cheaper than welds, joints loaded 160 percent more', 'https://www.engr.psu.edu/ae/thesis/failures/MKP/failures/failures.wikispaces.com/Citicorp_Center.html'),
    ('Height, silver aluminum and glass, slanted roof, shape of the church, 400-ton damper', 'https://en.wikipedia.org/wiki/Citigroup_Center'),
    ('Hurricane Ella: off North Carolina on September 1, then turned northeast and out to sea', 'https://en.wikipedia.org/wiki/1978_Atlantic_hurricane_season'),
]
TYPE = dict(family='Bebas Neue', edge='#0b0710')
CAPTION = dict(family='Bebas Neue', size=96, colour='#ffffff', strong='#ff8a2a', edge='#0b0710', outline=.16)
LINES = [
    ('An engineer checked|his own *skyscraper.*|It *failed.*', None, .30),
    ('The *wrong storm*|could bring it down.|And it\'s full of *people.*', None, .28),
    ('New York, 1978. Fifty-nine floors,|standing on *four legs.*', 'New York, nineteen seventy-eight. Fifty-nine floors, standing on four legs.', .24),
    ('But none of them is at a *corner.*|One corner belongs to a *church.*', None, .26),
    ('So giant steel *V\'s* inside the walls|carry the wind down to the *legs.*', 'So giant steel V\'s inside the walls carry the wind down to the legs.', .26),
    ('He had planned to *weld* the joints.|The builder used *bolts.*|They were *cheaper.*', None, .26),
    ('Now he tries a wind|from the *corner.*|The load on the bolts jumps|a hundred and sixty *percent.*', None, .32),
    ('On the roof, *four hundred tons*|of concrete fight the *sway.*', None, .22),
    ('But that takes *electricity.*|And storms *cut* electricity.', None, .28),
    ('Without it, a storm|that could *topple* the tower|comes about once in *sixteen years.*', None, .32),
    ('It\'s *August.*|*Hurricane season.*', None, .28),
    ('He could keep *quiet.*|He tells the *owners.*', None, .30),
    ('Eight at night, the *welders* start:|steel plates, *two inches* thick.', None, .24),
    ('Four in the morning, they *stop.*|By breakfast, it looks *normal.*', None, .26),
    ('The city plans to empty|the *neighborhood.*|The newspapers? On *strike.*', None, .28),
    ('*September first.*|Hurricane *Ella* is heading|for *New York.*', None, .24),
    ('The *worst* joints are done.|The rest are *not.*', None, .30),
    ('Then Ella *turns,*|out to *sea.*', None, .30),
    ('In *October,*|the last plate goes on.', None, .26),
    ('The public finds out|*seventeen years* later,|from a *magazine.*', None, .28),
    ('Government engineers later|ran the numbers *again.*|The danger may have been|*smaller* than he feared.', None, .30),
    ('The plates are still up there,|behind the office *walls.*', None, .16),
]
NIGHT, PLUM, MAUVE, ARC, ORANGE, RED, SILVER = '#0b0710', '#3a1530', '#4a2e4c', '#eaf7ff', '#ff7a1a', '#ff2e4d', '#b9b0c4'
HALF, LEG, FLOOR, LOW, HIGH = 78., 114., 12.9, 755., 912.                    # half the width, top of the legs, one floor, eaves, peak


# --- a camera in the real city --------------------------------------------------------------
class Cam:
    def __init__(self, eye, to, fov=60., roll=0., mid=(W / 2, H / 2)):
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

    def poly(self, pts, near=1.5):
        """A flat shape, cut at the near plane, as picture points."""
        q = [self.q(p) for p in pts]
        out = []
        for a, b in zip(q, q[1:] + q[:1]):
            if a[2] >= near:
                out.append(a)
            if (a[2] >= near) != (b[2] >= near):
                k = (near - a[2]) / (b[2] - a[2])
                out.append(a + (b - a) * k)
        return [(self.mid[0] + self.f * x / z, self.mid[1] - self.f * y / z) for x, y, z in out]

    def seg(self, a, b, near=1.5):
        a, b = self.q(a), self.q(b)
        if a[2] < near and b[2] < near:
            return None
        if a[2] < near:
            a = a + (b - a) * (near - a[2]) / (b[2] - a[2])
        if b[2] < near:
            b = b + (a - b) * (near - b[2]) / (a[2] - b[2])
        return [(self.mid[0] + self.f * p[0] / p[2], self.mid[1] - self.f * p[1] / p[2]) for p in (a, b)]

    def tip(self, pivot, deg):
        """The same camera, seen from a thing that has turned `deg` about the north-south line through `pivot` (falls to the east)."""
        a, o, twin = math.radians(deg), np.array(pivot, float), object.__new__(Cam)
        Y = np.array([[math.cos(a), 0, math.sin(a)], [0, 1, 0], [-math.sin(a), 0, math.cos(a)]])
        twin.e, twin.R, twin.f, twin.mid = o + Y.T @ (self.e - o), self.R @ Y, self.f, self.mid
        return twin

    @property
    def horizon(self):
        d = self.R[2] * 1.
        d[2] = 0
        return self((self.e + d / np.linalg.norm(d) * 1e6))[1]


def pen(f):
    """Draw straight in picture points, y down."""
    return Pen(f._open().c)


@contextmanager
def stand(f, cam, x, y, z=0.):
    """A place in the city where one unit is one foot, y up, facing the camera."""
    c, (sx, sy), s = f._open().c, cam((x, y, z)), cam.scale((x, y, z))
    c.save()
    c.translate(sx, sy)
    c.scale(s, -s)
    yield Pen(c)
    c.restore()


def wall(f, cam, art, a, b, z0, z1, bands=6, tone=None, a_=1.):
    """Prepared art stretched over an upright wall that runs from ground point a (left) to b (right)."""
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
        tall, wide = max(side(0, 3), side(1, 2)), max(side(0, 1), side(3, 2))
        need = max((hi - lo) * h0 / max(1, tall), .55 * w0 / max(1, wide))
        level = int(cl(round(math.log2(max(1, need))), 0, len(art.levels) - 1))
        src = art.levels[level]
        h, w = src.shape[:2]
        r0, r1 = max(0, int(lo * h) - 2), min(h, int(math.ceil(hi * h)) + 2)
        S = np.float32([(0, lo * h - r0), (w, lo * h - r0), (w, hi * h - r0), (0, hi * h - r0)])
        M = cv2.getPerspectiveTransform(S, P - np.float32([x0, y0]))
        layer = cv2.warpPerspective(src[r0:r1], M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR)
        if tone:
            layer = cv2.multiply(layer, (tone[2], tone[1], tone[0], 1.))
        f.img[y0:y1, x0:x1] = over(f.img[y0:y1, x0:x1], layer, a_)


# --- light -------------------------------------------------------------------------------------
def flick(t, seed=0.):
    """The nervous light of a welding arc, 0..1."""
    v = .62 + .22 * math.sin(t * 61 + seed) + .16 * math.sin(t * 97 + seed * 3) + .14 * math.sin(t * 23 + seed * 5)
    return cl(v) if math.sin(t * 3.1 + seed * 2) > -.86 else .06


def glow(f, x, y, r, colour, a):
    f.s.glow(x, y, r, col(colour)[:3], a)


def sparks(f, x, y, n, speed, size, seed=1, life=.9, gravity=900., colour=ORANGE, spread=math.pi, a0=0., floor=None, rate=1.):
    """Glowing drops that fly, fall and cool. All in picture points."""
    r, c = np.random.default_rng(seed), f._open().c
    c.set_line_cap(C.LINE_CAP_ROUND)
    for b, d, e, g in r.random((n, 4)):
        u = (b + f.t * rate / life * (.7 + .6 * e)) % 1
        s = u * life
        an, v = a0 + spread * (d - .5), speed * (.25 + .75 * g)
        at = lambda s: (x + math.cos(an) * v * s, y - math.sin(an) * v * s + gravity * s * s / 2)
        p, q = at(s), at(max(0, s - .028))
        if floor and p[1] > floor:
            k = (p[1] - floor)
            p, q = (p[0], floor - .25 * k % 40), (q[0], floor - .25 * k % 40 + 3)
        tone = mix_hex('#fff6dc', colour, cl(u * 1.8))
        c.set_source_rgba(*tone, (1 - u) ** .6)
        c.set_line_width(max(1., size * (.5 + .8 * e) * (1 - .5 * u)))
        c.move_to(*q)
        c.line_to(*p)
        c.stroke()


def rain(f, n=150, slant=.22, speed=2300, length=70, a=.26, tone='#d9cfe6', seed=1, wide=1.8, top=0, low=H):
    r, c = np.random.default_rng(seed), f._open().c
    c.set_line_cap(C.LINE_CAP_BUTT)
    for part in range(3):                                                       # three depths, one stroke each
        k = (.5, .75, 1.15)[part]
        for b, d, e in r.random((n // 3, 3)):
            y = (b * (low - top + 300) + f.t * speed * k * (.9 + .2 * e)) % (low - top + 300) - 150 + top
            x = (d * (W + 500) - 250 - slant * (y - 900)) 
            c.move_to(x, y)
            c.line_to(x + slant * length * k, y - length * k)
        c.set_source_rgba(*col(tone)[:3], a * k)
        c.set_line_width(wide * k)
        c.stroke()


@functools.lru_cache(None)
def clouds():
    n = cloud_plate(8, 3)
    n = np.hstack([n, n[:, ::-1]])
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    k = np.clip((n - .28) * 1.7, 0, 1)
    lo, hi = np.float32(col('#120a1a')[2::-1]) * 255, np.float32(col('#6a2c4c')[2::-1]) * 255
    return (lo + (hi - lo) * (k * (.30 + .70 * y))[..., None]).astype(np.uint8)


def heaven(f, bright=1., drift=14, up=0.):
    """Low rain clouds over a big city, lit from below."""
    s = int(f.t * drift + 200) % W
    img = clouds()[:, s:s + W]
    if up:
        img = np.roll(img, int(up), 0)
    f.img = cv2.convertScaleAbs(img, alpha=bright) if bright != 1 else img.copy()


# --- the tower ------------------------------------------------------------------------------------
@functools.lru_cache(None)
def facade(kind):
    """Silver aluminium and ribbons of glass. kind: 'west' slopes down to the right, 'east' to the left, 'south' is low, 'north' is high."""
    top = LOW if kind == 'south' else HIGH
    def paint(p):
        r = np.random.default_rng(dict(west=3, east=4, south=5, north=6)[kind])
        w = 2 * HALF
        out = {'south': [(0, LEG), (w, LEG), (w, LOW), (0, LOW)], 'north': [(0, LEG), (w, LEG), (w, HIGH), (0, HIGH)],
               'west': [(0, LEG), (w, LEG), (w, LOW), (0, HIGH)], 'east': [(0, LEG), (w, LEG), (w, HIGH), (0, LOW)]}[kind]
        with p.clip(out):
            p.box(0, LEG, w, top, p.shade(0, LEG, 0, top, [(0, '#d3bccb'), (.22, '#a99bb2'), (.7, '#887e9c'), (1, '#a79fba')]))
            for k in range(49):
                z = LEG + 6 + k * FLOOR
                p.box(0, z, w, z + 6.5, p.shade(0, z, 0, z + 6.5, [(0, '#1b1022'), (1, '#2c1a34')]))
                x = 0.
                while x < w:                                                   # an office: a few panes that are lit or not
                    n = 5.23 * r.integers(1, 6)
                    v = r.random()
                    if v < .20:
                        tone = ['#ffd9a0', '#ffc070', '#fff0cf', '#ff9a4a'][r.integers(4)]
                        p.box(x, z, min(w, x + n), z + 6.5, tone, .50 + .45 * r.random())
                        p.box(x, z, min(w, x + n), z + 2.2, '#5a2c1c', .45)
                    elif v < .55:
                        p.box(x, z, min(w, x + n), z + 6.5, '#5d3a5c', .35 * r.random())
                    x += n
                p.line([(0, z + 6.5), (w, z + 6.5)], '#efe6f3', .35, .55)
                p.line([(0, z), (w, z)], '#5b4d68', .5, .8)
            for x in np.arange(0, w + 1, 5.23):
                p.line([(x, LEG), (x, LOW)], '#6e6280', .30, .8)
            if kind != 'south':
                for z in np.arange(LOW - 1, HIGH, 12.9):
                    p.line([(0, z), (w, z)], '#6b6080', .55, .8)
                for x in np.arange(0, w + 1, 10.46):
                    p.line([(x, LOW - 6), (x, HIGH)], '#6b6080', .4, .7)
            p.box(0, LEG, w, LEG + 5, '#e7d6e2')
            p.box(0, LEG, 1.6, top, '#ffffff', .35)
            p.box(w - 1.6, LEG, w, top, '#2a1c34', .35)
    return Art(0, LEG, 2 * HALF, top, 6, paint, grain=.03)


@functools.lru_cache(None)
def slope():
    """The big slanted roof, facing south."""
    def paint(p):
        p.box(0, 0, 156, 222, p.shade(0, 0, 0, 222, [(0, '#8d82a2'), (1, '#c3bad0')]))
        for x in np.arange(0, 157, 10.4):
            p.line([(x, 0), (x, 222)], '#655a78', .6)
        for y in np.arange(0, 223, 9.2):
            p.line([(0, y), (156, y)], '#655a78', .6)
    return Art(0, 0, 156, 222, 3, paint)


@functools.lru_cache(None)
def leg_art(dark):
    def paint(p):
        a, b = ('#a897ac', '#e2d2de') if not dark else ('#54445f', '#8a7890')
        p.box(0, 0, 24, LEG, p.shade(0, 0, 0, LEG, [(0, a), (.35, b), (1, a)]))
        for z in np.arange(0, LEG, 12.7):
            p.line([(0, z), (24, z)], '#4b3c58', .35)
        for x in (0, 8, 16, 24):
            p.line([(x, 0), (x, LEG)], '#4b3c58', .35)
        p.box(0, 0, 24, 6, '#2a1c34', .5)
        p.box(0, 0, 1, LEG, '#ffffff', .3)
    return Art(0, 0, 24, LEG, 10, paint, grain=.05)


@functools.lru_cache(None)
def core_art():
    def paint(p):
        p.box(0, 0, 60, LEG, '#21142b')
        for x in np.arange(2, 60, 7):
            p.box(x, 1, x + 5.6, 24, '#ffcf8c', .85)
            p.box(x, 1, x + 5.6, 7, '#7a3c22', .5)
            for z in np.arange(30, LEG, 12.7):
                p.box(x, z, x + 5.6, z + 6, '#4a2e4c' if (x * 7 + z) % 3 > 1 else '#35203f')
    return Art(0, 0, 60, LEG, 6, paint)


LEGS = [((0, HALF), 'n'), ((HALF, 0), 'e'), ((-HALF, 0), 'w'), ((0, -HALF), 's')]
FACES = {'west': ((-HALF, HALF), (-HALF, -HALF), (-1, 0)), 'south': ((-HALF, -HALF), (HALF, -HALF), (0, -1)),
         'east': ((HALF, -HALF), (HALF, HALF), (1, 0)), 'north': ((HALF, HALF), (-HALF, HALF), (0, 1))}


def prism(f, cam, x0, y0, x1, y1, z0, z1, art, dark=None, tone=None, bands=3):
    """An upright box: only the walls that face the camera."""
    ex, ey, _ = cam.e
    sides = []
    if ex < x0:
        sides.append(((x0, y1), (x0, y0), art))
    if ex > x1:
        sides.append(((x1, y0), (x1, y1), art))
    if ey < y0:
        sides.append(((x0, y0), (x1, y0), dark or art))
    if ey > y1:
        sides.append(((x1, y1), (x0, y1), dark or art))
    for a, b, skin in sides:
        wall(f, cam, skin, a, b, z0, z1, bands, tone)


def legs(f, cam, tone=None):
    def one(kind):
        x, y = dict(n=(0, HALF - 12), e=(HALF - 12, 0), w=(-HALF + 12, 0), s=(0, -HALF + 12))[kind]
        prism(f, cam, x - 12, y - 12, x + 12, y + 12, 0, LEG, leg_art(0), leg_art(1), tone, 4)
    order = sorted('news', key=lambda k: -math.dist(cam.e[:2], dict(n=(0, 66), e=(66, 0), w=(-66, 0), s=(0, -66))[k]))
    for k in order[:2]:
        one(k)
    prism(f, cam, -30, -30, 30, 30, 0, LEG, core_art(), None, tone)
    for k in order[2:]:
        one(k)


def belly(f, cam, light=0.):
    """The underside, nine stories up, with its lamps."""
    if cam.e[2] > LEG:
        return
    p = pen(f)
    q = cam.poly([(-HALF, -HALF, LEG), (HALF, -HALF, LEG), (HALF, HALF, LEG), (-HALF, HALF, LEG)])
    if len(q) < 3:
        return
    p.poly(q, mix_hex('#2c1b36', '#6d6488', light))
    for k in range(-7, 8):
        for s in (cam.seg((-HALF, k * 10.4, LEG), (HALF, k * 10.4, LEG)), cam.seg((k * 10.4, -HALF, LEG), (k * 10.4, HALF, LEG))):
            if s:
                p.line(s, '#4d3a5c', 1.6, .8)
    for a in range(-3, 4):
        for b in range(-3, 4):
            if max(abs(a), abs(b)) == 3 or (a + b) % 2 == 0:
                x, y = cam((a * 22, b * 22, LEG))
                s = cam.scale((a * 22, b * 22, LEG))
                p.lamp(x, y, 7 * s, '#ffcf8c', .35)
                p.disc(x, y, max(1., 1.0 * s), '#fff0cf')


def tower(f, cam, tone=None, feet=True, light=0., bands=8):
    low = cam.e[2] < LEG
    if feet and not low:
        legs(f, cam, tone)
    belly(f, cam, light)
    if feet and low:
        legs(f, cam, tone)
    seen = [k for k, (a, b, n) in FACES.items() if (cam.e[0] - a[0]) * n[0] + (cam.e[1] - a[1]) * n[1] > 0]
    if cam.e[2] > LOW + (cam.e[1] + HALF):                                    # the slanted roof
        q = [(-HALF, HALF, HIGH), (HALF, HALF, HIGH), (HALF, -HALF, LOW), (-HALF, -HALF, LOW)]
        P = np.float32([cam(v) for v in q])
        art = slope()
        need = art.levels[0].shape[1] / max(1, np.hypot(*(P[1] - P[0])))
        src = art.levels[int(cl(round(math.log2(max(1, need))), 0, len(art.levels) - 1))]
        h, w = src.shape[:2]
        f._bake()
        layer = cv2.warpPerspective(src, cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), P), (W, H))
        if tone:
            layer = cv2.multiply(layer, (tone[2], tone[1], tone[0], 1.))
        f.img = over(f.img, layer)
    for k in sorted(seen, key=lambda k: -math.dist(cam.e[:2], np.mean(FACES[k][:2], 0))):
        a, b, _ = FACES[k]
        shade = .80 if k in ('south', 'north') else 1.
        t = tuple(v * shade for v in (tone or (1, 1, 1)))
        wall(f, cam, facade(k), a, b, LEG, LOW if k == 'south' else HIGH, bands, t)


# --- the city around it ------------------------------------------------------------------------------
@functools.lru_cache(None)
def old_block(n):
    """A dark New York wall with a few lit windows."""
    def paint(p):
        r = np.random.default_rng(40 + n)
        a, b = [('#2b1830', '#4a2638'), ('#231426', '#3a2036'), ('#331a2c', '#56303a'), ('#1c1122', '#2f1c36')][n % 4]
        p.box(0, 0, 100, 300, p.shade(0, 0, 0, 300, [(0, b), (.4, a), (1, a)]))
        step, hi = (7.1, 10.) if n % 2 else (8.3, 12.)
        for z in np.arange(14, 296, hi):
            for x in np.arange(2.4, 97, step):
                v = r.random()
                p.box(x, z, x + step * .52, z + hi * .55, ['#ffd08a', '#ffb45c', '#ffe8c0'][r.integers(3)] if v < .22 else '#120a18', .9 if v < .22 else .75)
            if n % 2 == 0:
                p.line([(0, z - 2.4), (100, z - 2.4)], '#0e0814', .7, .6)
        for z in (12, 298):
            p.box(0, z - 2, 100, z, '#6d4654', .6)
        for x in np.arange(3, 97, 16):                                       # shops
            p.box(x, .5, x + 13, 9, ['#ff9a4a', '#ff5a5a', '#ffe0a8', '#7a3a4c'][r.integers(4)], .85)
    return Art(0, 0, 100, 300, 4, paint, grain=.05, seed=n)


BLOCKS = [  # x0, y0, x1, y1, height, skin
    (-300, 150, -180, 300, 330, 0), (-300, -100, -180, 90, 210, 1), (-320, -360, -180, -190, 420, 2), (-90, 180, 90, 300, 260, 3), (140, 150, 300, 320, 520, 1),
    (170, -110, 330, 110, 300, 2), (150, -360, 320, -190, 380, 0), (-100, -380, 90, -200, 240, 3), (-560, 100, -400, 320, 560, 3), (-560, -200, -400, 40, 300, 0),
    (400, -60, 560, 200, 430, 3), (380, 260, 560, 460, 340, 0), (-120, 380, 100, 560, 470, 1), (-420, 400, -220, 600, 400, 2), (200, 420, 340, 600, 620, 3), (380, -420, 560, -200, 260, 1)]


def city(f, cam, blocks=BLOCKS, tone=(1, 1, 1), skip=()):
    p = None
    for n, (x0, y0, x1, y1, h, skin) in sorted(enumerate(blocks), key=lambda b: -math.dist(cam.e[:2], ((b[1][0] + b[1][2]) / 2, (b[1][1] + b[1][3]) / 2))):
        if n in skip or x0 < cam.e[0] < x1 and y0 < cam.e[1] < y1:
            continue
        d = math.dist(cam.e[:2], ((x0 + x1) / 2, (y0 + y1) / 2))
        k = cl(1.05 - d / 1500, .35, 1)
        if cam.e[2] > h:
            q = cam.poly([(x0, y0, h), (x1, y0, h), (x1, y1, h), (x0, y1, h)])
            if len(q) > 2:
                pen(f).poly(q, mix_hex('#20122a', '#45263f', k))
        prism(f, cam, x0, y0, x1, y1, 0, h, old_block(skin), None, tuple(v * k for v in tone), 3)


# --- the wet street --------------------------------------------------------------------------------------
@functools.lru_cache(None)
def ripple():
    """Dark and bright streaks on wet asphalt, finer towards the horizon."""
    r, out = np.random.default_rng(21), np.zeros((H, W), np.float32)
    for rows, cols, k in ((26, 3, .5), (70, 6, .35), (190, 14, .25)):
        out += cv2.resize(r.random((rows, cols)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * k
    return np.clip((out - .30) * 1.5 + .35, .28, 1).astype(np.float32)


def ground(f, cam):
    """Asphalt, sidewalks and lane marks around the block."""
    p = pen(f)
    q = cam.poly([(-3000, -3000, 0), (3000, -3000, 0), (3000, 3000, 0), (-3000, 3000, 0)])
    if len(q) < 3:
        return
    p.poly(q, '#1b1020')
    walk = cam.poly([(-118, -118, 0), (150, -118, 0), (150, 118, 0), (-118, 118, 0)])
    if len(walk) > 2:
        p.poly(walk, '#33202f')
    for x in (-150, -149):
        for y in range(-900, 900, 30):
            s = cam.poly([(x - .4, y, 0), (x + .4, y, 0), (x + .4, y + 14, 0), (x - .4, y + 14, 0)])
            if len(s) > 2:
                p.poly(s, '#c9a24a', .55)
    for y in range(-900, 900, 30):
        s = cam.poly([(y, -153.4, 0), (y, -152.4, 0), (y + 14, -152.4, 0), (y + 14, -153.4, 0)])
        if len(s) > 2:
            p.poly(s, '#e9dfe9', .5)
    for k in range(9):                                                       # crosswalk
        s = cam.poly([(-176 + k * 6.4, -128, 0), (-172.6 + k * 6.4, -128, 0), (-172.6 + k * 6.4, -116, 0), (-176 + k * 6.4, -116, 0)])
        if len(s) > 2:
            p.poly(s, '#d9cbd9', .5)


def mirror(f, cam, k=.75, t=None):
    """The picture above the horizon falls back out of the wet ground."""
    f._bake()
    y = int(cl(cam.horizon + 1, 0, H))
    if y >= H - 4:
        return
    K = np.array([[cam.f, 0, cam.mid[0]], [0, -cam.f, cam.mid[1]], [0, 0, 1.]])
    M = K @ cam.R @ np.diag([1, 1, -1.]) @ cam.R.T @ np.linalg.inv(K)
    s = np.diag([.5, .5, 1.])
    small = cv2.resize(f.img, (W // 2, H // 2), interpolation=cv2.INTER_AREA)
    low = cv2.warpPerspective(small, s @ M @ np.linalg.inv(s) , (W // 2, H // 2), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
    low = cv2.GaussianBlur(low, (0, 0), sigmaX=1.6, sigmaY=11)
    n = np.roll(ripple(), int(f.t * 26), 0)
    out = cv2.resize(low, (W, H)).astype(np.float32) * (n * k)[..., None]
    f.img[y:] = np.clip(f.img[y:].astype(np.float32) * (.55 + .45 * (1 - k)) + out[y:], 0, 255).astype(np.uint8)


def drops(f, cam, n=60, reach=160, seed=5):
    """Rings where the rain hits the street."""
    r, c = np.random.default_rng(seed), f._open().c
    d = cam.R[2] * 1.
    d[2] = 0
    d /= np.linalg.norm(d)
    side = np.cross(d, (0, 0, 1.))
    for a, b, e in r.random((n, 3)):
        u = (e + f.t * 2.2 * (.7 + .6 * a)) % 1
        cyc = math.floor(e + f.t * 2.2 * (.7 + .6 * a))
        b2 = (b + cyc * .377) % 1
        p = cam.e + d * (6 + reach * b2 ** 1.6) + side * ((a + cyc * .618) % 1 - .5) * (8 + reach * b2 ** 1.6) * 1.0
        sx, sy = cam((p[0], p[1], 0))
        s = cam.scale((p[0], p[1], 0))
        if 0 < sx < W and 0 < sy < H + 40:
            c.save()
            c.translate(sx, sy)
            c.scale(1, .30)
            c.new_path()
            c.arc(0, 0, max(1, 1.1 * u * s), 0, 7)
            c.restore()
            c.set_source_rgba(1, .92, .96, .5 * (1 - u))
            c.set_line_width(max(1., .05 * s))
            c.stroke()


# --- time inside a line ---------------------------------------------------------------------------------------
def cue(i, n, q):
    """Seconds from the start of line i until its n-th caption."""
    w = [len(v.replace('*', '')) + 3 for v in LINES[i][0].split('|')]
    return (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def flat(f):
    """World units are now picture points, y up from the bottom edge."""
    f.view(W / 2, H / 2, 1, H / 2)


def steam(f, sx, sy, n=16, rise=420, spread=90, size=70, a=.20, tone='#b98aa4', drift=60, seed=2, rate=.32):
    flat(f)
    f.puffs(sx, H - sy, n, rise, spread, size, tone, a, rate, drift, seed)


# --- people, cars and small things ---------------------------------------------------------------------------
def umbrella(p, x, y, r=2.3, tone='#1a1020', rim='#c9a6bc', blown=0.):
    """Handle at (x, y)."""
    p.line([(x, y), (x, y + 2.5)], '#2a1c34', .12)
    top = y + 2.6
    if blown < .5:
        pts = [(x + r * math.cos(u), top - .15 + r * .72 * math.sin(u)) for u in np.linspace(math.pi, 0, 18)]
        low = [(x + r * v, top - .15 + .22 * abs(math.sin((v + 1) * math.pi * 2))) for v in np.linspace(1, -1, 17)]
    else:
        pts = [(x + r * v, top + 1.6 * v * v + .1) for v in np.linspace(-1, 1, 18)]
        low = [(x + r * v * .96, top + 1.6 * v * v - .5 * (1 - v * v) - .1) for v in np.linspace(1, -1, 17)]
    p.poly(pts + low, tone)
    p.line(pts, rim, .10, .8)
    for v in (-.5, 0, .5):
        p.line([(x, top + (r * .55 if blown < .5 else 0)), (x + r * v, top + (.1 if blown < .5 else 1.6 * v * v))], '#4a2e4c', .06, .8)


def walker(f, cam, x, y, t, h=5.8, coat='#4a3350', legs='#1a1020', shade='#1a1020', face=1, speed=0., tall=1., prop='umbrella', blown=0., hair='#1c1020', skin='#d9b0a0', lean=0., echo=True):
    """Someone in the street, with a reflection."""
    x = x + speed * t * face * .7071 if speed else x
    step = math.sin(t * 7 + x) if speed else .12
    for up in ((-1, .22), (1, 1.)) if echo else ((1, 1.),):
        with stand(f, cam, x, y) as p:
            p.c.scale(1, up[0])
            if up[0] < 0:
                p.c.push_group()
            arms = ((30, 86), (-98, -84)) if prop == 'umbrella' else ((-60, -20), (-98, -84))
            figure(p, 0, 0, h, top=coat, legs=legs, hair=hair, skin=skin, face=face, step=step * .8 if speed else .1, arms=arms, coat=True, lean=lean)
            if prop == 'umbrella':
                umbrella(p, .21 * h * face * .82 + lean * .02, h * .90, 2.5, shade, blown=blown)
            if up[0] < 0:
                p.c.pop_group_to_source()
                p.c.paint_with_alpha(up[1])


def cab(p, x, face=1, tone='#f2a51e', t=0., lights=1.):
    """A big old New York taxi from the side, 17 feet long, wheels at y = 0."""
    with p.at(x, 0, 0, 1, sx=face):
        body = curve([(-8.3, 1.3), (-8.4, 2.6), (-7.8, 3.2), (-4.9, 3.35), (-3.6, 5.1), (-1.5, 5.5), (1.4, 5.45), (2.9, 4.9), (4.0, 3.4), (7.6, 3.05), (8.4, 2.3), (8.4, 1.3)], 7, False)
        p.poly(body + [(8.2, .9), (-8.2, .9)], p.shade(0, 5.5, 0, .9, [(0, mix_hex(tone, '#ffffff', .35)), (.45, tone), (1, mix_hex(tone, '#2a1020', .55))]), edge='#4a200c', ew=.07)
        p.poly([(-4.1, 3.5), (-3.2, 4.85), (-.5, 5.1), (-.5, 3.5)], '#23142c')
        p.poly([(-.1, 3.5), (-.1, 5.1), (1.5, 5.05), (2.6, 4.65), (3.4, 3.5)], '#23142c')
        p.poly([(.6, 3.5), (1.5, 5.0), (2.0, 4.9), (1.2, 3.5)], '#8a6a90', .5)
        p.box(-1.3, 5.45, 1.1, 6.1, '#fff0c8', r=.2)
        p.lamp(0, 5.8, 2.4, '#ffd48a', .5 * lights)
        for k in range(-13, 14):                                              # checkered band
            if k % 2:
                p.box(k * .55, 2.55, k * .55 + .55, 2.8, '#1a1020')
            else:
                p.box(k * .55, 2.30, k * .55 + .55, 2.55, '#1a1020')
        p.line([(-.3, 1.2), (-.3, 3.4)], '#7a3a10', .06)
        p.box(-8.7, 1.1, -7.9, 1.6, '#cfc4d6')
        p.box(7.9, 1.1, 8.8, 1.6, '#cfc4d6')
        p.disc(8.25, 2.35, .38, '#fff6dc')
        p.box(-8.5, 2.1, -8.2, 2.8, '#ff2e4d')
        for w in (-5.2, 5.1):
            p.disc(w, 1.15, 1.35, '#0b0710')
            p.disc(w, 1.15, .62, '#a99bb2')
            for q in range(5):
                an = t * 9 + q * 1.2566
                p.line([(w, 1.15), (w + .55 * math.cos(an), 1.15 + .55 * math.sin(an))], '#4a3a55', .10)
        if lights:
            p.lamp(8.5, 2.35, 5, '#ffe6b0', .8 * lights)
            p.lamp(-8.4, 2.4, 3, '#ff2e4d', .7 * lights)


def church(f, cam):
    """Saint Peter's: a rock of brown granite, split from corner to corner by a line of glass."""
    p = pen(f)
    A, B, D, C_ = (-118, 118), (-40, 118), (-118, 40), (-40, 40)
    B2, D2 = (-35.5, 113.5), (-113.5, 35.5)
    def face(pts, tone, a=1.):
        q = cam.poly(pts)
        if len(q) > 2:
            p.poly(q, tone, a)
        return q
    def blocks(a, b, za, zb, n, m):
        for k in range(1, m):
            s = cam.seg((*a, za * k / m), (*b, zb * k / m))
            if s:
                p.line(s, '#3a2226', 1.4, .6)
        for k in range(1, n):
            u = k / n
            x, y = mix(a[0], b[0], u), mix(a[1], b[1], u)
            s = cam.seg((x, y, 0), (x, y, mix(za, zb, u)))
            if s:
                p.line(s, '#3a2226', 1.2, .4)
    face([(*D2, 0), (*C_, 0), (*C_, 44), (*D2, 58)], '#4a2c30')
    face([(*C_, 0), (*B2, 0), (*B2, 58), (*C_, 44)], '#4a2c30')
    face([(*D2, 58), (*C_, 44), (*B2, 58)], '#6b464a')
    for q in ([(*D, 0), (*D2, 0), (*D2, 58), (*D, 56)], [(*B2, 0), (*B, 0), (*B, 56), (*B2, 58)], [(*D, 56), (*B, 56), (*B2, 58), (*D2, 58)]):
        face(q, '#ffd890')
    for k in range(1, 14):
        s = cam.seg((mix(D[0], B[0], k / 14), mix(D[1], B[1], k / 14), 56), (mix(D2[0], B2[0], k / 14), mix(D2[1], B2[1], k / 14), 58))
        if s:
            p.line(s, '#8a5a3a', 2)
    q = face([(*D, 0), (*A, 0), (*A, 31), (*D, 56)], '#8a5f5c')
    face([(*A, 0), (*B, 0), (*B, 56), (*A, 31)], '#6b464a')
    face([(*A, 31), (*B, 56), (*D, 56)], '#a47c78')
    blocks(D, A, 56, 31, 8, 6)
    blocks(A, B, 31, 56, 8, 6)
    for a, b in (((-118.4, 84, 11), (-118.4, 84, 27)), ((-118.4, 79, 21.5), (-118.4, 89, 21.5))):    # a plain cross
        s = cam.seg(a, b)
        if s:
            p.line(s, '#fff0c8', 1.5 * cam.scale(a))
    x, y = cam((-118, 84, 21))
    p.lamp(x, y, 22 * cam.scale((-118, 84, 21)), '#ffd890', .5)
    face([(-118.3, 101, 0), (-118.3, 109, 0), (-118.3, 109, 11), (-118.3, 101, 11)], '#ffcf8c')
    for a in (D, B):
        x, y = cam((*a, 28))
        p.lamp(x, y, 40 * cam.scale((*a, 28)), '#ffb860', .34)


# --- the city from the air ---------------------------------------------------------------------------------------
@functools.lru_cache(None)
def grid():
    r, out = np.random.default_rng(6), []
    for a in range(-6, 7):
        for b in range(-7, 8):
            if a == 0 and b == 0:
                continue
            x0, y0 = -118 + a * 370, -118 + b * 300
            for x, w in ((x0, 125), (x0 + 137, 131)):
                near = max(abs(a), abs(b))
                h = float(r.choice([90, 140, 190, 260, 340, 460, 600], p=[.12, .2, .22, .2, .14, .08, .04]))
                h = min(h, 250) if near <= 1 else h
                if a == 0 and b < 0:                                         # the way in stays open
                    h = 46 if b == -1 else min(h, 210)
                d = r.uniform(0, 40)
                out.append((x, y0 + d, x + w, y0 + 236, h * r.uniform(.85, 1.15), int(r.integers(4))))
    return out


def air(f, cam, dark=None, tone=(1, 1, 1)):
    """Midtown from above. dark(x, y) gives 0..1: how much of the light has gone out there."""
    p = pen(f)
    q = cam.poly([(-9000, -9000, 0), (9000, -9000, 0), (9000, 9000, 0), (-9000, 9000, 0)])
    if len(q) > 2:
        p.poly(q, '#180d1e')
    for a in range(-7, 8) if cam.e[2] > 60 else ():                             # avenues and streets full of headlights
        for s, w in ((cam.seg((-175 + a * 370, -2400, 0), (-175 + a * 370, 2400, 0)), 60), (cam.seg((-2400, -150 + a * 300, 0), (2400, -150 + a * 300, 0)), 26)):
            if s:
                m = cam.scale((0, 0, 0))
                m2 = cl((cam.e[2] - 60) / 240)
                p.line(s, '#ff9a4a', max(1.5, w * m * .5), .20 * m2)
                p.line(s, '#ffd9a0', max(1., w * m * .12), .35 * m2, dash=[10, 26])
    todo = [((x0 + x1) / 2, (y0 + y1) / 2, b) for b in grid() for x0, y0, x1, y1, h, k in (b,)]
    todo.append((0, 0, None))
    for x, y, b in sorted(todo, key=lambda v: -math.dist(cam.e[:2], v[:2])):
        if b is None:
            yield
            continue
        x0, y0, x1, y1, h, skin = b
        if cam.q((x, y, h))[2] < 40:
            continue
        d = math.dist(cam.e[:2], (x, y))
        sx, sy = cam((x, y, h / 2))
        s = cam.scale((x, y, h / 2)) * 200
        if not (-s < sx < W + s and -s - 200 < sy < H + s):
            continue
        k = cl(1.15 - d / 3000, .30, 1)
        out = dark(x, y) if dark else 0.
        k2 = tuple(v * k * mix(1, m, out) for v, m in zip(tone, (.30, .28, .38)))
        if cam.e[2] > h:
            q = cam.poly([(x0, y0, h), (x1, y0, h), (x1, y1, h), (x0, y1, h)])
            if len(q) > 2:
                f._bake()                                                      # straight into the picture: hundreds of roofs a frame
                spots = [np.int32(np.round(np.clip(np.array(q), -9000, 9000) * 16))]
                bgr = lambda c: tuple(255 * v for v in c[2::-1])
                cv2.fillPoly(f.img, spots, bgr(tuple(v * mix(1, .5, out) for v in mix_hex('#1c1024', '#4a2a44', k))), cv2.LINE_AA, 4)
                if d < 1200:
                    cv2.polylines(f.img, spots, True, bgr(col('#6d4654')), 1, cv2.LINE_AA, 4)
                if out < .5 and int(x0) % 3 == 0:
                    c = cam(((x0 + x1) / 2, (y0 + y1) / 2, h + 8))
                    if 0 < c[0] < W and 0 < c[1] < H:
                        cv2.circle(f.img, (int(c[0] * 16), int(c[1] * 16)), int(16 * max(1.5, 3 * cam.scale((x, y, h)))), bgr(col(RED)), -1, cv2.LINE_AA, 4)
        prism(f, cam, x0, y0, x1, y1, 0, h, old_block(skin), None, k2, 1 if d > 700 else 2)


# --- the shots ----------------------------------------------------------------------------------------------------
STREET = dict(eye=(-352, -168, 5.2), to=(-14, -10, 214), fov=88, roll=-3.5, mid=(560, 1120))


def arc_on(f, cam, spots, power=1.):
    """Welding behind single windows of the west face: (y, z, seed)."""
    f._bake()
    for y, z, seed in spots:
        k = flick(f.t, seed) * power
        x_, z_ = -HALF - .3, z
        s = cam.scale((x_, y, z_))
        q = cam.poly([(x_, y + 8, z_), (x_, y - 8, z_), (x_, y - 8, z_ + 6.5), (x_, y + 8, z_ + 6.5)])
        if len(q) > 2:
            pen(f).poly(q, mix_hex('#7d8cb8', ARC, k))
        cx, cy = cam((x_, y, z_ + 3))
        glow(f, cx, cy, 60 * s + 120, ARC, .9 * k)
        glow(f, cx, cy, 170 * s + 200, '#9aa8ff', .40 * k)
        sparks(f, cx, cy + 3 * s, 34, 150, max(2.2, 1.1 * s), seed=int(seed * 7) + 3, life=1.1, gravity=620, a0=-math.pi / 2, spread=2.4)


def s0(f, i=0, dry=0.):
    t, fail = f.since(0), f.since(0, cue(0, 2, f.q)) if i == 0 else -1
    push = eo(cl(fail / .5)) if fail > 0 else 0
    v = STREET
    cam = Cam((v['eye'][0] + 1.6 * math.sin(t * .9) + 2 * t, v['eye'][1] + 1.2 * math.sin(t * 1.3), 5.2 + .25 * math.sin(t * 1.7)),
              (v['to'][0], v['to'][1], v['to'][2] + 4 * math.sin(t * .8) - 6 * push), v['fov'] - 5 * push, v['roll'] - 1.2 * push + .4 * math.sin(t), v['mid'])
    heaven(f, 1.15)
    city(f, cam, skip=(1, 7, 2, 9, 8))
    tower(f, cam)
    arc_on(f, cam, [(18, LEG + 6 + 19 * FLOOR, 1.), (-40, LEG + 6 + 30 * FLOOR, 2.3)], 1.)
    if fail > 0:                                                               # the braces he checked, red behind the glass
        vees(f, cam, ('west',), k=cl(fail / .25), tone=RED, wide=4.5, a=.9)
    ground(f, cam)
    mirror(f, cam, .85)
    drops(f, cam)
    steam(f, 905, 1790)
    e = cam.e
    with stand(f, cam, e[0] + 38, e[1] + 6.5) as p:
        p.c.save()
        p.c.scale(1, -1)
        cab(p, 1.6, -1, '#4a2410', t, 0)
        p.c.restore()
        cab(p, 1.6, -1, t=0, lights=1)
    walker(f, cam, e[0] + 26, e[1] + 18.6, t, prop='umbrella', coat='#6a5068')
    rain(f, 190, .30)
    f.bloom(.75, 165)
    if fail > 0:
        f.veil(RED, .16 * (1 - cl(fail / .4)))


def vees(f, cam, faces, k=1., tone='#ffb070', wide=5., a=1., joints=None, tiers=6):
    """The eight-story V's on the faces, seen through the wall. joints(face, tier, n) gives a colour or None."""
    c = pen(f)
    for name in faces:
        (ax, ay), (bx, by), (nx, ny) = FACES[name]
        P = lambda u, z: (mix(ax, bx, u) + nx * .5, mix(ay, by, u) + ny * .5, z)
        for n in range(tiers):
            on = cl(k * tiers - n)
            if on <= 0:
                continue
            z0, z1 = LEG + 8 * FLOOR * n, LEG + 8 * FLOOR * (n + 1)
            z1 = min(z1, LOW - 2)
            for u in (0, 1):
                s = cam.seg(P(u, z1), P(mix(u, .5, on), mix(z1, z0, on)))
                if s:
                    w = wide * cam.scale(P(.5, (z0 + z1) / 2))
                    c.line(s, '#0b0710', w * 1.7, .5 * a)
                    c.line(s, tone, w, a)
            for q in ((P(0, z1), P(1, z1)), (P(.5, z0), P(.5, z1))):
                s = cam.seg(*q)
                if s:
                    c.line(s, tone, wide * .6 * cam.scale(P(.5, z1)), .8 * a * on)
            if joints:
                for m, (u, z) in enumerate(((.5, z0), (.25, (z0 + z1) / 2), (.75, (z0 + z1) / 2), (0, z1), (1, z1))):
                    j = joints(name, n, m)
                    if j:
                        x, y = cam(P(u, z))
                        r = 5.2 * cam.scale(P(u, z)) * j[1]
                        c.disc(x, y, r * 1.45, '#0b0710', .8)
                        c.disc(x, y, r, j[0])


def s1(f):
    """What he sees in his head: it falls. Then the people behind the glass."""
    i, t, c2 = 1, f.since(1), cue(1, 2, f.q)
    if t < c2:
        u = cl(t / c2)
        lean = 17 * ss(u / .92) ** 1.5
        cam = Cam((-150, -520, 6), (26, 0, 232), 86, 2.5 * math.sin(t * 2), (540, 985))
        heaven(f, .9, 60)
        f.veil('#3a0412', .38)
        city(f, cam, skip=(2, 7, 6, 9, 15))
        turned = cam.tip((66, 0, 0), lean)
        tower(f, turned, tone=(1.10, .58, .62))
        vees(f, turned, ('west', 'south'), 1., RED, 3.4, .55)
        ground(f, cam)
        mirror(f, cam, .8)
        flat(f)
        for n in range(3):                                                    # what comes loose at the feet
            x, y = cam(((-66, 0), (0, -66), (0, 66))[n] + (0,))
            f.puffs(x, H - y, 12, 240, 120, 60, '#c98aa0', .30 * cl(lean / 6), .6, 30, seed=n + 3)
        r = np.random.default_rng(3)
        p = pen(f)
        for a, b, d, e in r.random((70, 4)):                                  # glass
            s = max(0., t - .45 - .5 * d)
            if s:
                q = turned((mix(-HALF, HALF, a), -HALF, mix(LEG, LOW, b)))
                p.poly([(q[0] + (e - .3) * 260 * s + 9 * math.cos(s * 9 + v + a * 6), q[1] + 700 * s * s + 9 * math.sin(s * 7 + v)) for v in (0, 2.2, 4)], '#ffe0e8', .8)
        rain(f, 220, .5, 2700, 90, .30, '#ffc0cc')
        f.shake(0)
        f.bloom(.6, 170)
        return
    u = t - c2
    f.view(4 + 2.2 * u, 25.2, mix(41, 45, cl(u / 1.4)))
    windows(f)


SUITS = [('#5a4458', '#2b2030'), ('#8a4a3c', '#3a2028'), ('#c9b8a0', '#4a3a48'), ('#3f3454', '#1f1630'), ('#b86a3c', '#3a2028'), ('#d9c4c0', '#5a3a4c')]


@functools.lru_cache(None)
def office_wall():
    """Five floors of the real skin: bright aluminium, and holes where the glass will be."""
    def paint(p):
        for k in range(-1, 6):
            z = k * FLOOR
            p.box(-30, z + 10.4, 40, z + FLOOR + 1.7, p.shade(0, z + 10.4, 0, z + FLOOR + 1.7, [(0, '#8d80a0'), (.12, '#e9e0ee'), (.5, '#b9aec6'), (.88, '#9d90b0'), (1, '#54465f')]))
            for x in np.arange(-30, 41, 5.23):
                p.line([(x, z + 10.4), (x, z + FLOOR + 1.7)], '#6a5c78', .10)
        for x in np.arange(-30, 41, 5.23):
            p.box(x - .14, -20, x + .14, 90, '#6a5c78')
            p.line([(x - .1, -20), (x - .1, 90)], '#e9e0ee', .05, .8)
    return Art(-30, -20, 40, 84, 30, paint, grain=.02)


def windows(f):
    t = f.t
    f.sky([(-60, '#2a1626'), (100, '#2a1626')])
    r = np.random.default_rng(9)
    with f.world() as p:
        for k in range(-1, 6):
            z = k * FLOOR
            warm = [(1, .86, .62), (1, .80, .50), (1, .92, .78)][k % 3]
            p.box(-30, z + 1.6, 40, z + 10.6, p.shade(0, z + 10, 0, z + 1.6, [(0, mix_hex(warm, '#ffffff', .2)), (.5, mix_hex(warm, '#a0503a', .30)), (1, mix_hex(warm, '#5a2430', .55))]))
            for x in np.arange(-28, 40, 8.):
                p.box(x, z + 9.6, x + 4.5, z + 10.2, '#fffaf0')
                p.lamp(x + 2.2, z + 9.7, 5, '#fff0cf', .5)
            for x in np.arange(-26, 40, 11.):                                  # cabinets, plants, desks with lamps
                v = r.integers(4)
                if v == 0:
                    p.box(x, z, x + 4, z + 6.2, '#8a5a4c')
                elif v == 1:
                    p.box(x, z, x + 4.4, z + 7.4, '#7a4a44')
                    for q in range(3):
                        p.box(x + .3, z + .6 + 2.3 * q, x + 4.1, z + 2.5 + 2.3 * q, '#4a2a34')
                        for w in range(6):
                            p.box(x + .4 + .6 * w, z + .6 + 2.3 * q, x + .85 + .6 * w, z + 2.1 + 2.3 * q, ['#c9705a', '#e9c0a0', '#8a7c98'][(w + q) % 3])
                else:
                    p.box(x, z + 2.4, x + 5, z + 3.0, '#5a3a40')
                    p.line([(x + 1, z + 3), (x + 1.4, z + 4.4), (x + 2.4, z + 4.8)], '#3a2030', .16)
                    p.lamp(x + 2.6, z + 4.2, 2.4, '#fff0c0', .7)
            for n in range(9):                                                  # and people everywhere
                a, b, d = r.random(3)
                go = (n + k) % 3 == 0
                x = -24 + 6.6 * n + 3 * a + (3.4 * math.sin(t * .7 + b * 6) if go else 0)
                face = 1 if (math.cos(t * .7 + b * 6) > 0 if go else b > .5) else -1
                top, leg = SUITS[int(d * 6)]
                arms = ((-60, 20), (-98, -88)) if go else [((-30, 25), (-40, 10)), ((60, 120), (-95, -80)), ((-70, -10), (-95, -84))][int(b * 3)]
                figure(p, x, z + .2, 5.9, top=top, legs=leg, face=face, step=.7 * math.sin(t * 6 + n) if go else 0, arms=arms, hair=['#1c1020', '#6a3a24', '#c9a070'][int(a * 3)], long_hair=d > .6)
    f.art(office_wall())
    with f.world() as p:                                                      # the sky slides over the glass
        for k in range(-1, 6):
            z = k * FLOOR
            for n in range(3):
                x = -20 + 22 * n + (t * 3) % 22
                p.poly([(x, z + 2.7), (x + 3.5, z + 2.7), (x + 7.4, z + 9.2), (x + 3.9, z + 9.2)], '#ffffff', .10)
    r = np.random.default_rng(2)
    p = pen(f)
    for a, b, d in r.random((60, 3)):                                          # drops run down the wall
        y = ((b + t * (.10 + .22 * d)) % 1.1) * H
        p.line([(a * W, y - 30 - 60 * d), (a * W + 3, y)], '#ffffff', 3.4, .24)
        p.disc(a * W + 3, y, 4, '#ffffff', .5)
    f.bloom(.35, 205)


def s2(f):
    """Down out of the clouds, along Lexington Avenue, to the feet of the tower."""
    t, u = f.since(2), ss(f.since(2) / 3.5)
    cam = Cam((mix(-60, -186, ss(u * 1.6)), mix(-1900, -372, eo(u * .93) / eo(.93)), logmix_(1180, 6.5, u ** 1.15)), (mix(0, -14, u), 0, mix(330, 196, u)), mix(56, 86, u), mix(-7, 2, u), (540, mix(960, 1040, u)))
    heaven(f, 1.25, 30, up=200 * (1 - u))
    for _ in air(f, cam):
        tower(f, cam, tone=(1.14, 1.10, 1.12))
    if cam.e[2] < 30:
        mirror(f, cam, .85 * cl((30 - cam.e[2]) / 20))
        drops(f, cam)
    if u > .9:
        walker(f, cam, -160, -336, t, coat='#6a5068', shade='#c0392b')
    rain(f, 160, .25)
    f.bloom(.7, 170)
    flat(f)
    c1 = cue(2, 1, f.q)
    if t < c1 + .1:
        f.hud('NEW YORK, 1978', str(int(59 * eo(cl(t / 1.4)))), 'FLOORS', '#ffffff')
    f.big(2, '4 LEGS', 300, 200, ORANGE, '9 STORIES HIGH', delay=c1 + .4)


def logmix_(a, b, u):
    return math.exp(mix(math.log(a), math.log(b), u))


def s3(f):
    t, c2 = f.since(3), cue(3, 1, f.q)
    u = ss((t - c2 + .25) / .75)
    cam = Cam((mix(-262, -246, u) - 40 * math.sin(math.pi * u), mix(-205, 116, u), mix(8, 9, u)), (mix(-70, -84, u), mix(-66, 70, u), mix(74, 74, u) + 1.5 * math.sin(t)), mix(80, 78, u), 3 * math.sin(math.pi * u), (540, 960))
    heaven(f, 1.15)
    city(f, cam, skip=(0, 1, 7, 2, 9, 8, 13))
    tower(f, cam)
    church(f, cam)
    ground(f, cam)
    mirror(f, cam, .8)
    drops(f, cam)
    x_ = f.k(3, .15, .3) * (1 - u)
    if x_ > 0:                                                                 # where everybody expects a leg
        p = pen(f)
        for a, b in ((-HALF, -HALF), (HALF - 24, -HALF)):
            for q in (((a, b, 0), (a, b, LEG)), ((a + 24, b, 0), (a + 24, b, LEG)), ((a, b + 24, 0), (a, b + 24, LEG)), ((a, b, 0), (a + 24, b, 0)), ((a, b, 0), (a, b + 24, 0)),
                      ((a, b, 40), (a + 24, b, 40)), ((a, b, 40), (a, b + 24, 40)), ((a, b, 80), (a + 24, b, 80)), ((a, b, 80), (a, b + 24, 80))):
                s = cam.seg(*q)
                if s:
                    p.line(s, RED, 7, x_, dash=[26, 18])
        k = f.k(3, .55, .18)
        if k > 0:
            c = cam((-HALF + 8, -HALF + 8, 62))
            r = 105 * (1.5 - .5 * k)
            for q in (1, -1):
                p.line([(c[0] - r, c[1] - r * q), (c[0] + r, c[1] + r * q)], '#0b0710', 62, k * x_)
            for q in (1, -1):
                p.line([(c[0] - r, c[1] - r * q), (c[0] + r, c[1] + r * q)], RED, 40, k * x_)
    e = cam.e
    if u > .5:
        for n, (x, y, s) in enumerate(((-196, 116, 1), (-178, 66, 1), (-150, 128, -1))):
            walker(f, cam, x + 3 * t, y - 3 * t * s * .4, t, coat=SUITS[n][0], speed=.01, face=1, shade=['#c0392b', '#1a1020', '#4a2e4c'][n])
    else:
        walker(f, cam, -196, -178, t, coat='#5a4458')
    rain(f, 170, .24)
    f.bloom(.7, 168)
    if t < c2 - .1:
        f.big(3, 'NO LEG HERE', 330, 170, RED, delay=.45, until=3)


@functools.lru_cache(None)
def frame_art():
    """One face without its skin: floors full of offices, and the steel that carries them."""
    def paint(p):
        r = np.random.default_rng(14)
        p.box(-HALF, LEG, HALF, LOW, '#1d1024')
        for k in range(50):
            z = LEG + k * FLOOR
            if z > LOW - 6:
                break
            x = -HALF
            while x < HALF - .1:
                w = min(HALF - x, float(r.choice([13, 19.5, 26])))
                lit = r.random() < .62
                tone = ['#c98a5a', '#b87850', '#d9a06a', '#a8684a'][r.integers(4)] if lit else '#3a2238'
                p.box(x + .3, z + 1.2, x + w - .3, z + FLOOR - .6, p.shade(0, z + FLOOR, 0, z, [(0, mix_hex(tone, '#ffffff', .22 if lit else .05)), (1, mix_hex(tone, '#2a1020', .35))]))
                if lit:
                    p.box(x + w * .3, z + FLOOR - 1.6, x + w * .7, z + FLOOR - 1.0, '#fff6dc')
                    p.lamp(x + w / 2, z + FLOOR - 2, 8, '#ffe0a8', .5)
                v = r.integers(4)
                for q in np.arange(x + 2, x + w - 5, 7.):
                    p.box(q, z + 1.2, q + .5, z + 3.6, '#3a2030')
                    p.box(q + 3.8, z + 1.2, q + 4.3, z + 3.6, '#3a2030')
                    p.box(q - .3, z + 3.6, q + 4.6, z + 4.1, '#6a4038')
                    if lit and r.random() < .75:
                        a, b = SUITS[r.integers(6)]
                        figure(p, q + 5.0 + r.random(), z + 1.2, 5.7, top=a, legs=b, face=1 if r.random() < .5 else -1, arms=((-35, 15), (-60, 0)) if r.random() < .5 else ((-82, -76), (-98, -104)))
                p.box(x - .2, z + 1.2, x + .3, z + FLOOR, '#5a3a48')
                x += w
            p.box(-HALF, z, HALF, z + 1.2, '#8f7f98')
            p.box(-HALF, z, HALF, z + .35, '#4a3a55')
        for x in (-HALF, HALF - 2.4):
            p.box(x, LEG, x + 2.4, LOW, '#8f7f98')
    return Art(-HALF - 2, LEG - 4, HALF + 2, LOW, 8, paint, grain=.02)


def beam(p, a, b, w, hot=0., bright=1.):
    """A steel box beam between two points, with light on its upper edge."""
    n = math.hypot(b[0] - a[0], b[1] - a[1])
    with p.at(*a, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0]))):
        lo, hi = mix_hex('#4a3c58', '#8a2410', hot), mix_hex('#e6dcec', '#ffd890', hot)
        p.box(0, -w / 2 - .6, n, w / 2 - .6, '#0b0710', .45)
        p.box(0, -w / 2, n, w / 2, p.shade(0, -w / 2, 0, w / 2, [(0, lo), (.35, mix_hex(lo, hi, .55)), (.8, hi), (1, mix_hex(lo, hi, .4))]))
        p.line([(0, w * .22), (n, w * .22)], mix_hex('#ffffff', '#fff6dc', hot), w * .06, .7)
        p.line([(0, -w * .28), (n, -w * .28)], '#2a1c34', w * .05, .6)


def plate(p, x, y, w, h, turn=0., bolts=(4, 3), hot=0., done=False):
    """A joint: the plate that ties the pieces together."""
    with p.at(x, y, turn):
        p.box(-w / 2 + .4, -h / 2 - .5, w / 2 + .4, h / 2 - .5, '#0b0710', .5, r=.5)
        p.box(-w / 2, -h / 2, w / 2, h / 2, p.shade(0, -h / 2, 0, h / 2, [(0, mix_hex('#5a4a68', '#c0301a', hot)), (1, mix_hex('#c9bcd4', '#ffb070', hot))]), edge='#2a1c34', ew=.25, r=.5)
        if done:
            p.box(-w / 2, -h / 2, w / 2, h / 2, None, edge=ORANGE, ew=.8, r=.5)
        for a in np.linspace(-.36, .36, bolts[0]):
            for b in np.linspace(-.32, .32, bolts[1]):
                p.disc(a * w, b * h, min(w, h) * .055, '#2a1c34')
                p.disc(a * w - .08, b * h + .08, min(w, h) * .038, '#efe6f3')


def s4(f):
    t = f.since(4)
    u = ss((t - .55) / 2.5)
    cy = mix(590, 118, u)
    f.view(0, cy, mix(6.5, 6.2, u), 900)
    f.sky([(-60, '#1a0d20'), (120, '#3a1530'), (900, '#1a0d20')])
    with f.world() as p:
        r = np.random.default_rng(4)
        for k in range(16):                                                    # other towers behind
            x = -170 + k * 22
            h = 200 + 500 * r.random()
            p.box(x, 0, x + 20, h, '#24142c')
            for z in np.arange(20, h, 14):
                p.box(x + 3, z, x + 17, z + 5, '#7a4a44', .35 if r.random() < .4 else .08)
        p.box(-200, -80, 200, 0, p.shade(0, 0, 0, -80, [(0, '#4a2a3c'), (.2, '#24142c'), (1, '#0b0710')]))
        p.box(-30, 0, 30, LEG, '#21142b')
        for x in np.arange(-29, 29, 7.3):
            p.box(x, 1, x + 5.8, 20, '#ffcf8c', .9)
    f.art(leg_art(0), -12, 0)
    f.art(frame_art())
    with f.world() as p:
        for n in range(6):
            z0 = LEG + 8 * FLOOR * n
            z1 = min(z0 + 8 * FLOOR, LOW - 1)
            hot = cl(1 - abs(t * 1.0 - .75 - (5 - n) * .33) / .45)
            for s in (-1, 1):
                beam(p, (s * (HALF - 1), z1), (0, z0 + 1), 5.6, hot)
            beam(p, (-HALF, z1), (HALF, z1), 3.2, hot * .6)
        for n in range(6):
            z0 = LEG + 8 * FLOOR * n
            hot = cl(1 - abs(t - .95 - (5 - n) * .33) / .45)
            beam(p, (0, z0 + 8 * FLOOR), (0, z0), 6.4, hot)
        for n in range(6):
            z0 = LEG + 8 * FLOOR * n
            hot = cl(1 - abs(t - .95 - (5 - n) * .33) / .45)
            plate(p, 0, z0 + 3, 17, 12, 0, (5, 3), hot * .8)
            for s in (-1, 1):
                a = math.degrees(math.atan2(8 * FLOOR, HALF)) * s
                plate(p, s * HALF / 2, z0 + 4 * FLOOR, 13, 9, a, (4, 3), hot * .5)
        if t > .3:                                                              # the load runs down
            for n in range(70):
                v = (n * .618 + t * .62) % 1
                z = LOW - v * (LOW - 0)
                tier = (z - LEG) / (8 * FLOOR)
                if z > LEG:
                    s, k = (-1 if n % 2 else 1), tier % 1
                    x = s * (HALF - 2) * k
                    if n % 3 == 0:
                        x = 0
                else:
                    x = -7 + (n * 5) % 15
                p.lamp(x, z, 7, '#ffb060', .8)
                p.disc(x, z, 1.25, '#fff6dc')
        glowk = cl((t - 2.6) / .4)
        if glowk:
            p.lamp(0, 50, 75, ORANGE, .5 * glowk)
        for n, x in enumerate((-62, -40, 33, 58)):
            figure(p, x + (4 * t if n % 2 else -3 * t), 0, 5.8, top=SUITS[n][0], legs='#1a1020', face=1 if n % 2 else -1, step=math.sin(t * 7 + n), coat=True)
            umbrella(p, x + (4 * t + .8 if n % 2 else -3 * t - .8), 5.0, 2.4, ['#c0392b', '#1a1020', '#4a2e4c', '#1a1020'][n])
    skin = ss((t - .05) / .55)
    if skin < 1:                                                                # the wall opens like a curtain
        f.art(facade('south'), -HALF - skin * 95, 0, keep=(None, HALF))
        f.art(facade('south'), -HALF + skin * 95, 0, keep=(HALF, None))
    c = f._open().c
    p = pen(f)
    r = np.random.default_rng(8)
    for a, b, d in r.random((34, 3)):                                          # wind from the left
        v = (a + t * (1.3 + .5 * d)) % 1
        y = b * H
        x = -300 + v * 760
        p.line([(x, y), (x + 170 + 90 * d, y + 8 * math.sin(v * 7))], '#efe6f3', 5, .42 * math.sin(math.pi * v))
    f.bloom(.55, 178)


# --- 1976: how the joints were made ------------------------------------------------------------------------
@functools.lru_cache(None)
def dusk():
    """A summer evening over an unfinished frame."""
    def paint(p):
        p.box(-20, -30, 20, 30, p.shade(0, -22, 0, 26, [(0, '#ffb45a'), (.28, '#ff7a3a'), (.55, '#b8405a'), (.85, '#5a2450'), (1, '#3a1840')]))
        p.lamp(-5, -9, 19, '#ffe0a0', .75)
        p.disc(-5, -9, 2.1, '#fff2cc')
        r = np.random.default_rng(12)
        for k in range(26):                                                    # low bars of cloud
            x, y, w = r.uniform(-18, 14), r.uniform(-9, 24), r.uniform(4, 13)
            p.poly(curve([(x, y), (x + w * .4, y + .5), (x + w, y + .05), (x + w * .5, y - .3)], 8), '#ffd0a0' if y < 4 else '#ff9a7a', .28)
        for row, (tone, y, k) in enumerate((('#a04050', -13, 3.4), ('#6a2a48', -15.5, 4.2), ('#3a1838', -18.5, 4.6))):
            x = -20.
            while x < 20:
                w, h = r.uniform(1.1, 2.8), r.uniform(.3, 1.) * k
                p.box(x, -30, x + w, y + h, tone)
                if row and r.random() < .4:
                    p.line([(x + w / 2, y + h), (x + w / 2, y + h + 1.2)], tone, .12)
                for q in range(int(h * w * 1.4)):
                    p.box(*(lambda a, b: (a, b, a + .16, b + .22))(x + .2 + r.random() * (w - .5), y - 2 + r.random() * h), '#ffd890', .8 if row else .4)
                x += w + .05
        p.poly([(-20, -30), (20, -30), (20, -26.4), (-20, -25.6)], '#2a1230')
    return Art(-20, -30, 20, 30, 40, paint, grain=.02)


def worker(p, x, y, h=5.9, face=1, arms=((-40, 10), (-60, -5)), top='#c0562a', hat='#ffd24a', step=0., lean=0., sit=False):
    figure(p, x, y, h, top=top, legs='#2f3a5a' if False else '#3a2a4a', face=face, arms=arms, step=step, lean=lean, sit=sit, hair='#2a1a20', skin='#c98a70')
    with p.at(x, y, lean * face, h, sx=h * face):
        up = -.20 if sit else 0
        p.poly(curve([(-.088, .945 + up), (-.075, 1.01 + up), (0, 1.045 + up), (.078, 1.01 + up), (.09, .945 + up)], 6, False), hat, edge='#7a4a10', ew=.008)
        p.line([(-.10, .945 + up), (.135, .945 + up)], hat, .022)


def s5(f):
    t, c1, c2 = f.since(5), cue(5, 1, f.q), cue(5, 2, f.q)
    f.view(0, 0, 41 + 1.6 * cl(t / 4), 920)
    f.art(dusk(), .5 * math.sin(t * .4), 0)
    bolt = ss((t - c1 - .1) / .35)
    r2 = 1 / math.sqrt(2)
    with f.world() as p:
        for x in (-11.3, 9.8):                                                 # the open frame around it
            p.box(x, -30, x + 1.5, 30, p.shade(x, 0, x + 1.5, 0, [(0, '#5a2a48'), (.3, '#c9705a'), (1, '#4a2040')]))
        for y in (-12.6, 12.4):
            p.box(-20, y, 20, y + 1.3, p.shade(0, y, 0, y + 1.3, [(0, '#4a2040'), (.8, '#d9826a'), (1, '#ffc090')]))
        for s, a, b in ((1, (-15, 15), (-.35, .35)), (1, (.35, -.35), (15, -15))):
            n = math.hypot(b[0] - a[0], b[1] - a[1])
            with p.at(*a, -45):
                p.box(0, -2.3, n, 2.3, p.shade(0, -2.3, 0, 2.3, [(0, '#4a2244'), (.12, '#7a3a56'), (.14, '#5a2a4c'), (.84, '#b06a78'), (.86, '#e8a890'), (1, '#ffe0c0')]), edge='#2a1230', ew=.12)
                p.line([(0, 1.6), (n, 1.6)], '#3a1838', .12, .7)
                p.line([(0, -1.6), (n, -1.6)], '#2a1230', .12, .7)
        weld = cl((t - .35) / max(.2, c1 - .75)) * (1 - bolt)
        if weld > 0:                                                            # as he drew it: one glowing seam
            a, b = (-1.75, -1.75), (1.75, 1.75)
            e = (mix(a[0], b[0], weld), mix(a[1], b[1], weld))
            p.line([a, e], '#8a2a10', .95, 1 - bolt)
            p.line([a, e], '#ff8a2a', .62, 1 - bolt)
            p.line([a, e], '#fff2cc', .22, 1 - bolt)
            p.lamp(*e, 5.5 * flick(t), ARC, .95 * (1 - bolt))
            tip = f.px(*e)
        if bolt > 0:                                                            # as it was built: a plate and bolts
            with p.at(mix(5, 0, eo(bolt)), mix(9, 0, eo(bolt)), -45 + 26 * (1 - bolt)):
                p.box(-4.2 + .25, -1.75 - .3, 4.2 + .25, 1.75 - .3, '#2a1230', .5, r=.2)
                p.box(-4.2, -1.75, 4.2, 1.75, p.shade(0, -1.75, 0, 1.75, [(0, '#7a4a60'), (.6, '#d9a090'), (1, '#ffe6cc')]), edge='#3a1838', ew=.12, r=.2)
                for n in range(8):
                    x, y = (-3.3, -1.5, 1.5, 3.3)[n % 4], (.85, -.85)[n // 4]
                    k = cl((t - c1 - .55 - n * .11) / .12)
                    p.disc(x, y, .34, '#2a1230')
                    if k > 0:
                        q = 1 + 1.6 * (1 - k)
                        p.poly([(x + .55 * q * math.cos(v + 2.2 * (1 - k)), y + .55 * q * math.sin(v + 2.2 * (1 - k))) for v in np.arange(0, 6.2, math.pi / 3)], '#e9dce6', edge='#4a2a4c', ew=.09)
                        p.disc(x, y, .26 * q, '#a890ac')
                    if 0 < k < 1:
                        p.lamp(x, y, 1.6, '#fff6dc', .8)
            chain = 1 - ss((t - c1 - .8) / .4)
            if chain > 0:
                p.line([(mix(5, 0, eo(bolt)), mix(10, 1.8, eo(bolt))), (6, 30)], '#3a1838', .22, chain)
        # men at work
        shake = .05 * math.sin(t * 60) if bolt >= 1 and t < c1 + 1.5 else 0
        worker(p, -4.3, 7.45, 6.2, 1, ((-62, -50), (-70, -58)), top='#c0562a', hat='#ffd24a')
        p.line([(-3.1, 9.6), (-1.7 + shake, 4.0)], '#3a1838', .55)              # torch, then wrench
        p.line([(-3.1, 9.6), (-1.7 + shake, 4.0)], '#e9c0b0', .25)
        worker(p, 6.2 + .25 * math.sin(t), -11.3, 6.2, -1, ((150, 95), (-100, -80)), top='#4a5a8a' if False else '#7a3a5c', hat='#ff8a3a')
        p.box(1.0, -11.3, 2.6, -10.3, '#c0392b', edge='#5a1420', ew=.1, r=.15)
        p.line([(1.4, -10.3), (1.5, -9.9), (2.1, -9.9), (2.2, -10.3)], '#5a1420', .12)
        for n in range(6):                                                      # gulls below
            q = .8 + .5 * (n % 3)
            x, y, w = -15 + (t * 2.6 * q + n * 5.3) % 30, -16.6 - 1.3 * (n % 3) + .8 * math.sin(n * 2 + t * .9), .55 * q * math.sin(t * 8 + n)
            p.line(curve([(x - 1.3 * q, y + w), (x - .6 * q, y + .35 * q + .4 * w), (x, y), (x + .6 * q, y + .35 * q + .4 * w), (x + 1.3 * q, y + w)], 6, False), '#ffe6cc', .13 * q, .95)
    if weld > 0 and weld < 1:
        sparks(f, *tip, 60, 700, 6, seed=4, life=.8, gravity=1500, a0=-math.pi / 2, spread=4.2)
    f.bloom(.45, 190)
    if t < c1:
        f.big(5, 'PLANNED: WELDED', 250, 150, '#ffffff', delay=.25)
    elif t < c2:
        f.big(5, 'BUILT: BOLTED', 250, 165, ORANGE, delay=c1 + .1)
    else:
        f.big(5, 'CHEAPER', 250, 220, '#ffffff', delay=c2)


# --- the wind he had not tried ---------------------------------------------------------------------------------
def s6(f):
    t, c2 = f.since(6), cue(6, 2, f.q)
    if t < c2 - .05:
        turn = ss((t - cue(6, 1, f.q) + .15) / .55)
        cam = Cam((mix(14, -30, turn), -24, 1660 - 60 * t), (0, 0, 0), 47, 9 * math.sin(t * .7) + mix(0, -8, turn), (mix(610, 580, turn), 860))
        f.sky([(-3000, '#180d1e'), (3000, '#180d1e')])
        for _ in air(f, cam, tone=(.95, .9, .95)):
            tower(f, cam, tone=(1.15, 1.1, 1.15))
        p = pen(f)
        for a, b, k in (((-HALF, HALF), (-HALF, -HALF), 1.), ((-HALF, -HALF), (HALF, -HALF), turn)):   # the walls that take the push
            z = lambda q: LOW + (q[1] + HALF)
            q = cam.poly([(*a, z(a)), (*b, z(b)), (*b, 300), (*a, 300)])
            if len(q) > 2 and k > 0:
                p.poly(q, RED if turn > .5 else ORANGE, (.30 + .20 * math.sin(t * 9)) * k)
                p.line([cam((*a, z(a))), cam((*b, z(b)))], RED if turn > .5 else ORANGE, 13, k)
        c = f._open().c
        cx, cy = cam((0, 0, 800))
        an = math.radians(mix(0, 45, turn))                                     # from the west, then from the southwest corner
        c.save()
        c.translate(cx, cy)
        c.rotate(-an + math.radians(9 * math.sin(t * .7) + mix(0, -8, turn)))
        q = Pen(c)
        for n in range(5):
            y = (n - 2) * 118
            v = (t * 2.1 + n * .37) % 1
            stop = -275 + abs(y) * (.95 if turn > .5 else 0) * turn + (40 if turn > .5 else 0)
            x = stop - 330 * (1 - v)
            k = math.sin(math.pi * min(1, v * 1.15)) ** .6 if v < .87 else max(0, (1 - v) / .13) * .6
            shape = [(x - 190, y - 15), (x - 62, y - 15), (x - 62, y - 46), (x, y), (x - 62, y + 46), (x - 62, y + 15), (x - 190, y + 15)]
            q.poly([(a + 5, b + 8) for a, b in shape], '#0b0710', .55 * k)
            q.poly(shape, '#ffffff', k, edge='#0b0710', ew=5)
        for a, b, d in np.random.default_rng(3).random((60, 3)):                # streaks of rain driven by the same wind
            v = (a + t * (1.5 + d)) % 1
            q.line([(-900 + 1900 * v, -1000 + 2000 * b), (-900 + 1900 * v + 90 + 120 * d, -1000 + 2000 * b)], '#e9dff0', 3, .32)
        c.restore()
        f.bloom(.5, 180)
        if turn < .5:
            f.big(6, 'FLAT ON: FINE', 270, 160, '#ffffff', delay=.1)
        else:
            f.big(6, 'CORNER: TWO WALLS', 270, 160, RED, delay=cue(6, 1, f.q) + .15)
        return
    u = t - c2
    pull = ss(u / 2.1)
    f.view(0, 0, 70 + 4 * pull, 860)
    f.shake(9 * pull * (1 - cl((u - 2.2) / .5)))
    f.sky([(-20, '#0b0710'), (-2, '#2a1026'), (4, '#3a1530'), (18, '#120a18')])
    hot = lambda x, y, r, a: None
    with f.world() as p:
        r = np.random.default_rng(6)
        for n in range(9):                                                      # girders far behind
            x = -10 + n * 2.6
            p.line([(x, -18), (x + 7, 18)], '#241430', .7, .8)
        p.box(-9, -20, 9, -8.6, p.shade(0, -8.6, 0, -14, [(0, '#7a4a48'), (.1, '#3a2030'), (1, '#120a18')]))      # the floor under it
        p.lamp(0, -8.8, 7 * pull + .1, '#ff5a2a', .5 * pull)
        for n in range(26):
            x = -7.6 + (n * 4.13) % 15.2
            k = cl(u * 1.4 - (n % 9) * .2)
            if k > 0:
                q, y = .10 + .10 * (n % 3), -8.9 - (n * 1.7) % 3.4
                p.poly([(x + q * math.cos(v + n), y + q * .7 * math.sin(v + n)) for v in (0, 1.7, 3.3, 4.8)], ['#c96a4a', '#efe6f3', '#8a4a3a'][n % 3], k)
        g = .95 * pull
        for side, y0, y1, dx in ((0, 1.35, 4.3, -g), (1, -4.3, -1.35, -g), (2, -1.25, 1.25, g)):
            col_ = [(0, '#54465f'), (.1, '#b9aec6'), (.5, '#8a7c98'), (.9, '#6a5c78'), (1, '#2a1c34')]
            a, b = (-14, 5.6) if side < 2 else (-5.6, 14)
            p.box(a + dx, y0, b + dx, y1, p.shade(0, y1, 0, y0, col_), edge='#1a1020', ew=.12)
            with p.clip([(a + dx, y0), (b + dx, y0), (b + dx, y1), (a + dx, y1)]):          # cut steel is hatched
                for q in np.arange(-20, 20, .62):
                    p.line([(q + dx, y0), (q + dx + 1.7, y1)], '#efe6f3', .05, .25)
            for x in (-3.6, 0, 3.6):                                            # the holes
                p.box(x - .78 + dx, y0, x + .78 + dx, y1, '#120a18')
        for n, x in enumerate((-3.6, 0, 3.6)):                                 # bolts, bent by plates that want to slide
            hx = pull
            tone = lambda k: mix_hex('#c9bcd4', '#ff3a1a', cl(k))
            pop = n == 2 and u > 1.75
            path = []
            for y in np.linspace(-5.0, 5.0, 41):
                inside = 1 / (1 + math.exp(-(1.3 - abs(y)) * 7))
                path.append((x - g + 2 * g * inside, y))
            for k in range(len(path) - 1):
                y = path[k][1]
                heat = pull * math.exp(-((abs(y) - 1.3) / .55) ** 2) * 1.4 + .12 * pull
                if pop and y > 1.3:
                    continue
                p.line([path[k], path[k + 1]], '#2a1c34', 1.62, round_=False)
            for k in range(len(path) - 1):
                y = path[k][1]
                heat = pull * math.exp(-((abs(y) - 1.3) / .55) ** 2) * 1.4 + .12 * pull
                if pop and y > 1.3:
                    continue
                p.line([path[k], path[k + 1]], tone(heat), 1.36)
                if k % 2 == 0 and abs(y) > 2.2:
                    p.line([(path[k][0] - .6, y - .08), (path[k][0] + .6, y + .08)], '#7a6a88', .07, .8)
            for s in (-1, 1):
                if pop and s > 0:
                    k = u - 1.75
                    with p.at(x - g + 3 * k, 5 + 17 * k - 20 * k * k, -400 * k):
                        p.box(-1.35, -3.6, 1.35, -2.6, '#c9bcd4', edge='#2a1c34', ew=.1, r=.15)
                        p.line([(0, -2.6), (0, .4)], '#ff6a2a', 1.3)
                    continue
                p.box(x - g - 1.35, 4.35 if s > 0 else -5.4, x - g + 1.35, 5.4 if s > 0 else -4.35, p.shade(x - g - 1.3, 0, x - g + 1.3, 0, [(0, '#efe6f3'), (.33, '#c9bcd4'), (.34, '#a294b0'), (.67, '#8a7c98'), (.68, '#6a5c78'), (1, '#54465f')]), edge='#1a1020', ew=.1, r=.12)
            for y in (-1.3, 1.3):
                p.lamp(x - g * .1, y, 2.6 * pull, '#ff5a2a', .75 * pull)
        for s, x, y in ((-1, -7.4, 6.6), (-1, -7.4, -6.6), (1, 7.4, 0)):          # which way each plate is pulled
            pass
        for n in range(46):                                                     # rust and paint come off
            v = (n * .618 + u * (.8 + .5 * ((n * 7) % 5) / 5)) % 1
            x = -8 + (n * 3.77) % 16
            p.disc(x + .3 * math.sin(v * 9 + n), -4.6 - 5.5 * v * v, .05 + .09 * ((n * 5) % 4) / 4, ['#c96a4a', '#efe6f3', '#8a4a3a'][n % 3], pull * (1 - v))
    p = pen(f)
    for x, y, d in ((150, 700, -1), (150, 1060, -1), (930, 880, 1)):
        k = 34 * pull + 10 * math.sin(t * 16)
        x0 = x + d * k - d * 60
        shape = [(x0, y - 24), (x0 + d * 95, y - 24), (x0 + d * 95, y - 62), (x0 + d * 178, y), (x0 + d * 95, y + 62), (x0 + d * 95, y + 24), (x0, y + 24)]
        p.poly(shape, RED, 1, edge='#0b0710', ew=8)
    f.bloom(.6, 175)
    n = int(160 * eo(cl(u / 1.9)))
    f.s.text(f'+{n}%', 540, 330 + 0, 270 * (1 + .04 * math.sin(t * 30) * (n < 160)), col(RED)[:3] if n > 60 else (1, 1, 1), sg_(u, .25), outline=.08)
    f.s.text('LOAD ON THE BOLTS', 540, 420, 76, (1, 1, 1), sg_(u, .25), outline=.13)


def sg_(u, d):
    return ss(u / d)


# --- the block under the roof -------------------------------------------------------------------------------------
@functools.lru_cache(None)
def crown_art():
    """The top of the tower, sliced open, seen from Lexington Avenue."""
    def paint(p):
        out = [(-HALF, 600), (HALF, 600), (HALF, LOW), (-HALF, HIGH)]
        p.poly(out, '#1a0f22')
        with p.clip(out):
            r = np.random.default_rng(5)
            for k in range(10):                                                # normal offices below
                z = 600 + k * FLOOR
                x = -HALF
                while x < HALF:
                    w = float(r.choice([13, 19.5, 26]))
                    lit = r.random() < .55
                    tone = ['#c98a5a', '#b87850', '#d9a06a'][r.integers(3)] if lit else '#33203a'
                    p.box(x + .3, z + 1.2, x + w - .3, z + FLOOR, p.shade(0, z + FLOOR, 0, z, [(0, mix_hex(tone, '#ffffff', .2 if lit else .04)), (1, mix_hex(tone, '#2a1020', .4))]))
                    if lit:
                        figure(p, x + 5 + 4 * r.random(), z + 1.2, 5.8, top=SUITS[r.integers(6)][0], legs='#2a1c30', face=1 if r.random() < .5 else -1, arms=((-35, 15), (-60, 0)))
                        p.box(x + 1.5, z + 3.8, x + 6, z + 4.3, '#5a3a40')
                    x += w
                p.box(-HALF, z, HALF, z + 1.2, '#8f7f98')
            z = 600 + 10 * FLOOR                                                # the hall of the damper
            p.poly([(-HALF, z), (HALF, z), (HALF, LOW), (-HALF, HIGH)], p.shade(0, z, 0, HIGH, [(0, '#7a4a48'), (.35, '#54304a'), (1, '#24142c')]))
            for x in np.arange(-HALF + 6, HALF, 18):                          # roof truss
                h = HIGH - (x + HALF)
                p.line([(x, z), (x, h)], '#3a2440', 1.4)
                p.line([(x, h - 10), (x + 18, h - 26)], '#6a4a68', 1.2)
                p.line([(x, h - 4), (x + 18, h - 34)], '#6a4a68', .8)
                p.line([(x + 18, h - 20), (x, h - 36)], '#6a4a68', .8)
            for x in (-56, -28, 28, 50):
                h = min(z + 52, HIGH - (x + HALF) - 14)
                p.line([(x, h), (x, h + 30)], '#1a0f22', .5)
                p.poly([(x - 3, h), (x + 3, h), (x + 1.4, h + 2.4), (x - 1.4, h + 2.4)], '#c9bcd4')
                p.lamp(x, h - 2, 34, '#ffdca0', .55)
            p.box(-HALF, z - .2, HALF, z + 2.6, p.shade(0, z, 0, z + 2.6, [(0, '#54465f'), (1, '#e2d6e6')]))
            for x in (-70, 62):                                                 # pumps and tanks
                p.box(x, z + 2.6, x + 9, z + 16, '#8a4a3c', r=1.4)
                p.box(x + 2, z + 16, x + 7, z + 19, '#5a2a2c')
        p.line([(-HALF, 600), (-HALF, HIGH)], '#e2d6e6', 3.4)
        p.line([(HALF, 600), (HALF, LOW)], '#e2d6e6', 3.4)
        p.line([(-HALF, HIGH), (HALF, LOW)], '#f4ecf6', 4.4)
        p.line([(-HALF, HIGH - 3.4), (HALF, LOW - 3.4)], '#6a5c78', 1.2)
    return Art(-HALF - 4, 600, HALF + 4, HIGH + 4, 9, paint, grain=.03)


def s7(f):
    t = f.since(7)
    w = 1.9
    sway, slide = 5.5 * math.sin(t * w + .4), -17 * math.sin(t * w - .25)
    f.view(-4, 778 + 4 * cl(t / 3), 8.3 + .7 * cl(t / 3), 770)
    heaven(f, 1.2, 160)
    p = pen(f)
    for n in range(14):                                                         # the city, very far down
        pass
    f.art(crown_art(), sway, 600, -sway * .32, pivot=(0, 600))
    z = 600 + 10 * FLOOR + 2.6
    r = -sway * .32
    with f.world() as p:
        with p.at(sway, 600, r):
            y = z - 600
            p.box(-46, y, 46, y + .7, '#ffb45a', .95)                             # a film of oil
            p.lamp(0, y + .5, 44, '#ff9a4a', .25)
            for s in (-1, 1):                                                   # springs and pistons
                a, b = s * 58, slide + s * 21
                p.box(s * 58 - 3, y, s * 58 + 3, y + 15, '#54465f', edge='#1a1020', ew=.5)
                n = 11
                p.line([(mix(a, b, k / n), y + 8.6 + (2.6 if k % 2 else -2.6) * (0 < k < n)) for k in range(n + 1)], '#1a1020', 1.9)
                p.line([(mix(a, b, k / n), y + 8.6 + (2.6 if k % 2 else -2.6) * (0 < k < n)) for k in range(n + 1)], '#ffcf8c', 1.1)
            p.box(slide - 21 + 1.2, y + .2, slide + 21 + 1.2, y + 15.5, '#0b0710', .5, r=1)
            p.box(slide - 21, y + .8, slide + 21, y + 17, p.shade(0, y, 0, y + 17, [(0, '#8a7c90'), (.7, '#cfc4d2'), (1, '#f2eaf2')]), edge='#2a1c34', ew=.8, r=1)
            for k in range(5):
                p.line([(slide - 18 + 9 * k, y + 1.5), (slide - 18 + 9 * k, y + 16)], '#a294a8', .5, .8)
            c = p.c
            c.save()
            c.translate(slide, y + 5.2)
            c.scale(1, -1)
            c.select_font_face('Bebas Neue')
            c.set_font_size(10.5)
            c.move_to(-c.text_extents('400 TONS')[4] / 2, 0)
            c.set_source_rgba(*col('#3a1530'))
            c.show_text('400 TONS')
            c.restore()
            worker(p, 46.5, y, 5.9, -1, ((20, 60), (-60, -40)), hat='#ffd24a')
            worker(p, -49, y, 5.9, 1, ((-30, 10), (-60, -40)), hat='#ff8a3a')
            tip = (-HALF, HIGH - 600 + 3)
            p.line([(tip[0], tip[1]), (tip[0], tip[1] + 12)], '#c9bcd4', 1)
            on = math.sin(t * 6) > 0
            p.disc(tip[0], tip[1] + 12, 1.6, RED if on else '#5a1420')
            if on:
                p.lamp(tip[0], tip[1] + 12, 26, RED, .7)
    p = pen(f)
    for s, y, tone, v in ((1, 250, '#ffffff', math.cos(t * w + .4)), (-1, 520, ORANGE, -math.cos(t * w - .25))):       # building one way, block the other
        d = 1 if v > 0 else -1
        k = min(1, abs(v) * 1.6)
        x = 470 if s < 0 else 700
        shape = [(x - d * 95, y - 13), (x + d * 45, y - 13), (x + d * 45, y - 42), (x + d * 110, y), (x + d * 45, y + 42), (x + d * 45, y + 13), (x - d * 95, y + 13)]
        p.poly(shape, tone, .95 * k, edge='#0b0710', ew=7)
    rain(f, 220, .62, 2700, 95, .30)
    f.bloom(.5, 180)


# --- the lights go out ----------------------------------------------------------------------------------------------
def s8(f):
    t, c1 = f.since(8), cue(8, 1, f.q)
    if t < c1 - .05:                                                            # the pump that has to run
        f.view(0, 0, 100, 900)
        f.sky([(-12, '#0b0710'), (-3, '#3a1a24'), (3, '#54283a'), (12, '#1a0d20')])
        with f.world() as p:
            for x in np.arange(-6, 7, 1.5):
                p.line([(x, -10), (x, 10)], '#24142c', .12)
            p.box(-6, -4.4, 6, -3.7, p.shade(0, -4.4, 0, -3.7, [(0, '#2a1c34'), (1, '#c9bcd4')]))
            p.box(-6, -10, 6, -4.4, '#1a1020')
            for n in range(4):                                                  # pipes with oil
                y = -5.2 - n * 1.15
                p.line([(-6, y), (6, y)], '#0b0710', .72)
                p.line([(-6, y), (6, y)], ['#a85a3c', '#8a7c98', '#c9783c', '#7a4a5c'][n], .56)
                p.line([(-6, y + .14), (6, y + .14)], '#ffe0c0', .06, .6)
                for m in range(5):
                    x = -6 + (m * 2.7 + t * (3 + n)) % 12
                    p.line([(x, y), (x + .7, y)], '#fff0d0', .10, .7)
            j = .025 * math.sin(t * 90)
            p.box(-2.9, -3.7 + j, 2.0, .3 + j, p.shade(0, -3.7, 0, .3, [(0, '#5a1c10'), (.5, '#d9582a'), (.8, '#ff9a5a'), (1, '#a83a1c')]), edge='#2a0e10', ew=.08, r=.5)   # motor
            for x in np.arange(-2.5, 1.8, .42):
                p.line([(x, -3.4 + j), (x, .05 + j)], '#7a2a14', .10)
            p.box(-1.4, .2 + j, .5, 1.1 + j, '#8a7c98', edge='#1a1020', ew=.07, r=.12)
            p.box(2.0, -2.2 + j, 3.0, -1.2 + j, '#c9bcd4', edge='#1a1020', ew=.06)
            for k in range(6):                                                  # flywheel
                a = t * 17 + k * math.pi / 3
                p.line([(3.55, -1.7), (3.55 + .5 * math.cos(a), -1.7 + 1.7 * math.sin(a))], '#efe6f3', .16)
            p.disc(3.55, -1.7, 1.9, None, edge='#efe6f3', ew=.3)
            cable = curve([(-.5, 1.1), (-.6, 2.6), (.9, 3.5), (.4, 5.2), (-1.2, 6.4), (-.8, 10)], 12, False)
            p.line(cable, '#0b0710', .62)
            p.line(cable, '#3a2440', .44)
            for n in range(5):
                k = int(((n / 5 + t * .9) % 1) * (len(cable) - 1))
                q = cable[len(cable) - 1 - k]
                p.lamp(*q, 1.1, '#ffd890', .9)
                p.disc(*q, .13, '#fffaf0')
            p.disc(-3.3, 3.1, 1.35, '#efe6f3', edge='#1a1020', ew=.14)          # pressure
            for k in range(9):
                a = math.radians(220 - k * 32.5)
                p.line([(-3.3 + 1.05 * math.cos(a), 3.1 + 1.05 * math.sin(a)), (-3.3 + 1.24 * math.cos(a), 3.1 + 1.24 * math.sin(a))], RED if k > 6 else '#2a1c34', .09)
            a = math.radians(60 + 5 * math.sin(t * 13))
            p.line([(-3.3, 3.1), (-3.3 + .95 * math.cos(a), 3.1 + .95 * math.sin(a))], RED, .12)
            p.disc(-3.3, 3.1, .14, '#2a1c34')
            p.box(2.4, 2.0, 4.5, 4.7, '#54465f', edge='#1a1020', ew=.1, r=.2)    # switch box
            p.disc(3.45, 4.0, .3, '#ffb060')
            p.lamp(3.45, 4.0, 1.7, '#ffb060', .9)
            p.box(3.2, 2.4, 3.7, 3.4, '#1a1020', r=.1)
            p.box(3.27, 2.9, 3.63, 3.35, '#ff7a1a', r=.08)
        f.bloom(.6, 180)
        f.big(8, 'NEEDS POWER', 280, 185, '#ffffff', delay=.05)
        return
    u = t - c1
    f.shake(0)
    hit = .18
    cam = Cam((-1250 + 60 * u, -1050, 760), (120, 60, 330), 60, -2, (540, 960))
    flash = max(0, 1 - abs(u - hit) / .10) + .7 * max(0, 1 - abs(u - hit - .22) / .07)
    heaven(f, 1.1 + 1.6 * flash, 60, 60)
    front = max(0, u - hit - .1) * 1900
    dark = lambda x, y: ss((front - math.dist((x, y), (900, 500))) / 260)
    for _ in air(f, cam, dark, tuple(1 + .9 * flash * v for v in (.9, .9, 1.))):
        k = dark(0, 0)
        tower(f, cam, tone=tuple(mix(1.15, v, k) * (1 + flash) for v in (.34, .30, .42)))
    p = pen(f)
    if u > hit - .04 and u < hit + .42:                                           # the bolt
        r = np.random.default_rng(int(u * 14) + 2)
        x0, y0 = cam((900, 500, 420))
        pts = [(x0 + 60, -20)] + [(x0 + 60 - 60 * k / 9 + r.normal() * 34, y0 * k / 9) for k in range(1, 9)] + [(x0, y0)]
        a = 1 - cl((u - hit - .2) / .2)
        p.line(pts, '#b8a8ff', 26, .35 * a)
        p.line(pts, '#ffffff', 9, a)
        for m in (3, 5, 6):
            q = [pts[m], (pts[m][0] - 60 - 40 * r.random(), pts[m][1] + 70), (pts[m][0] - 90 - 60 * r.random(), pts[m][1] + 170)]
            p.line(q, '#ffffff', 4, .8 * a)
        glow(f, x0, y0, 420, '#c8b8ff', .9 * a)
    rain(f, 240, .42, 2700, 90, .28)
    f.bloom(.7, 168)
    if u > hit + .35:
        f.big(8, 'BLACKOUT', 280, 230, RED, delay=c1 + hit + .35)


# --- one year in sixteen ------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def small_tower(kind):
    def paint(p):
        a, b = ('#d9cfe2', '#2a1a34') if kind == 0 else ('#ff5a6a', '#4a0a18')
        for x in (-7, -78 + 2, 54):
            p.box(x if x != -7 else -12, 0, (x + 24) if x != -7 else 12, 116, a)
        p.box(-30, 0, 30, 116, b, .6)
        p.poly([(-78, 114), (78, 114), (78, LOW), (-78, HIGH)], a)
        for k in range(24):
            z = 122 + k * 26
            p.box(-78, z, 78, z + 12, b)
        r = np.random.default_rng(3)
        for q in r.random((26, 2)):
            p.box(-74 + 130 * q[0], 122 + 26 * int(q[1] * 24), -74 + 130 * q[0] + 22, 134 + 26 * int(q[1] * 24), '#ffc070')
    return Art(-90, 0, 90, HIGH + 5, 1.4, paint)


def s9(f):
    t, c1, c2 = f.since(9), cue(9, 1, f.q), cue(9, 2, f.q)
    heaven(f, .95, 90)
    f.veil('#1a0a1c', .35)
    flat(f)
    step = (c2 - .1) / 15.2
    fall = ss((t - c2 - .45) / 1.0) ** 1.6
    scale, spot = .545, lambda n: (82 + (n % 8) * 131, 806 + (n // 8) * 508)
    p = pen(f)
    for n in range(16):
        x, base = spot(n)
        k = cl((t - .05 - n * step) / .16)
        hot = n == 15 and t > c2 - .1
        p.box(x - 61, base - 500, x + 61, base + 4, '#2a1830', .85, r=8)
        if k > 0:
            p.box(x - 61, base - 500, x + 61, base + 4, '#5a2440' if not hot else '#8a1024', .9 * k, r=8)
            if k < 1 or hot:
                p.box(x - 61, base - 500, x + 61, base + 4, None, edge=RED if hot else '#ffffff', ew=7, r=8)
    for n in range(16):
        x, base = spot(n)
        k = cl((t - .05 - n * step) / .16)
        if k <= 0:
            continue
        hot = n == 15 and t > c2 - .1
        jolt = 6 * math.sin(t * 50) * (hot and fall < .05)
        f.art(small_tower(1 if hot else 0), x + jolt - (.0 if not hot or fall <= 0 else 78 * scale), H - base, 66 * fall if hot else 0, scale * (1.15 - .15 * k), pivot=(-78 if hot and fall > 0 else 0, 0))
    p = pen(f)
    if t > c2 - .1:                                                              # that year's storm
        x, base = spot(15)
        for m in range(26):
            v = (m * .618 + t * 1.8) % 1
            p.line([(x + 80 - 190 * v, base - 490 + (m * 41) % 480), (x + 40 - 190 * v, base - 476 + (m * 41) % 480)], '#ffffff', 4, .7 * math.sin(math.pi * v))
    if fall > .85:
        k = (fall - .85) / .15
        flat(f)
        f.puffs(700, H - 1310, 18, 150, 620, 60, '#c98aa0', .4 * k, .8, 20, seed=8)
    y = 1326                                                                     # wet ground under the wall of years
    f._bake()
    part = cv2.GaussianBlur(cv2.flip(f.img[y - 594:y], 0), (0, 0), sigmaX=2, sigmaY=9)
    n_ = np.roll(ripple(), int(f.t * 26), 0)[y:]
    f.img[y:] = np.clip(part[:H - y].astype(np.float32) * (n_ * .62)[..., None], 0, 255).astype(np.uint8)
    rain(f, 160, .35, a=.2)
    f.bloom(.5, 180)
    if t < c2 - .1:
        f.s.text(f'YEAR {min(16, 1 + int(max(0, t - .05) / step))}', 540, 250, 170, (1, 1, 1), 1, outline=.09)
    else:
        f.s.text('1 IN 16', 540, 256, 220 * (1.15 - .15 * eo((t - c2 + .1) / .2)), col(RED)[:3], 1, outline=.08)


# --- August ---------------------------------------------------------------------------------------------------------------------
def s10(f):
    t = f.since(10)
    cam = Cam((-196 + 2 * math.sin(t * 5), -330, 5.4), (-128, 0, 122 + 2 * math.sin(t * 7)), 78, 3.5 * math.sin(t * 2.3), (540, 1010))
    heaven(f, 1.2, 420)
    city(f, cam, skip=(1, 7, 2, 6, 9, 8))
    tower(f, cam)
    ground(f, cam)
    mirror(f, cam, .85)
    drops(f, cam, 110)
    e = cam.e
    for n, (dx, dy, sp) in enumerate(((60, 158, 0), (26, 74, 0), (44, 120, 0))):
        walker(f, cam, e[0] + dx + 2.2 * t * (1 if n else -1), e[1] + dy, t * 1.4, coat=SUITS[(1, 0, 4)[n]][0], face=1 if n else -1, speed=.01, lean=[16, 14, -16][n], blown=1. if n != 1 else 0, shade=['#c0392b', '#1a1020', '#ffb45a'][n])
    x = e[0] - 17 + 19 * t                                                       # a cab ploughs through the puddle
    with stand(f, cam, x, e[1] + 21) as p:
        p.c.save()
        p.c.scale(1, -1)
        p.c.push_group()
        cab(p, 0, 1, t=t, lights=.4)
        p.c.pop_group_to_source()
        p.c.paint_with_alpha(.35)
        p.c.restore()
        cab(p, 0, 1, t=t, lights=1)
        r = np.random.default_rng(3)
        for a, b, d in r.random((90, 3)):
            v = (a + t * 2.4) % 1
            for w in (-5.2, 5.1):
                p.disc(w - 1 - 9 * v * b, .3 + 9 * v * (1 - v) * (.5 + d), .05 + .16 * d, '#f4e6f0', .75 * (1 - v))
    p = pen(f)
    r = np.random.default_rng(5)
    for a, b, d, g in r.random((16, 4)):                                         # litter in the wind
        v = (a + t * (.8 + .5 * d)) % 1
        x, y = -100 + 1300 * v, 700 + 900 * b + 120 * math.sin(v * 8 + g * 6)
        w, q = 20 + 26 * d, v * 14 + g * 6
        p.poly([(x + w * math.cos(q + s) * (1 if n % 2 else .7), y + w * .6 * math.sin(q * 1.3 + s)) for n, s in enumerate((0, 1.3, 3.1, 4.5))], '#e9dfe0', .75)
    rain(f, 330, .85, 3000, 120, .32)
    f.bloom(.7, 170)
    f.hud('HURRICANE SEASON', 'AUGUST', '1978', ORANGE)


# --- the decision -------------------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def night_view():
    """The city seen through an office window high up."""
    def paint(p):
        p.box(-12, -10, 40, 22, p.shade(0, -8, 0, 20, [(0, '#8a3a4c'), (.3, '#54204a'), (1, '#1a0d20')]))
        r = np.random.default_rng(31)
        for tone, lo, hi in (('#3f1c3c', 2, 13), ('#2a1430', -1, 10), ('#170c1c', -5, 5)):
            x = -12.
            while x < 40:
                w, h = r.uniform(1.4, 3.4), r.uniform(lo, hi)
                p.box(x, -10, x + w, h, tone)
                for a in np.arange(x + .25, x + w - .3, .42):
                    for b in np.arange(-6, h - .3, .62):
                        if r.random() < .30:
                            p.box(a, b, a + .2, b + .32, ['#ffd08a', '#ffb45c', '#fff0cf'][r.integers(3)], .9)
                x += w + r.uniform(0, .5)
    return Art(-12, -10, 40, 22, 60, paint)


def s11(f):
    t, c1 = f.since(11), cue(11, 1, f.q)
    u = ss((t - c1 + .22) / .5)
    f.view(mix(.2, 17.3, u), 4.0, mix(128, 134, cl(t / 2)), 1110)
    f.img[:] = 12
    f.art(night_view(), .06 * f.cx, 2)
    p = pen(f)
    r = np.random.default_rng(12)
    for a, b, d in r.random((90, 3)):                                            # rain on the glass
        y = ((b + t * (.10 + .3 * d)) % 1) * 1500 - 60
        p.line([(a * W, y - 20 - 90 * d), (a * W + 3, y)], '#ffe6e0', 3, .30)
        p.disc(a * W + 3, y, 4.4, '#fff4ee', .6)
    with f.world() as p:
        for x in np.arange(-11.2, 34, 5.6):                                      # window frames
            p.box(x - .16, -6, x + .16, 20, '#120a18')
        p.box(-14, 10.9, 40, 20, '#120a18')
        for x in np.arange(-10, 36, 5.6):
            p.box(x, 11.3, x + 3.2, 11.55, '#ffdca0', .0)
        p.box(-14, -14, 40, .9, p.shade(0, .9, 0, -9, [(0, '#3a2030'), (.12, '#24121f'), (1, '#0b0710')]))
        for x in np.arange(-12, 36, 3.1):                                        # a glossy floor
            p.poly([(x, .0), (x + 1.2, .0), (x + .3, -9), (x - 1.8, -9)], '#8a3a4c', .10)
        # his desk
        p.box(-3.6, 2.35, 3.6, 2.62, '#7a4a40', edge='#1a0d14', ew=.05)
        p.box(-3.3, 0, -3.0, 2.35, '#2a1620')
        p.box(3.0, 0, 3.3, 2.35, '#2a1620')
        p.poly([(-2.9, 2.63), (.9, 2.63), (1.1, 2.70), (-2.7, 2.70)], '#fff4e2')
        p.line([(2.5, 2.62), (2.7, 4.0), (1.7, 4.7)], '#c9a050', .12)
        p.poly([(1.1, 4.45), (2.2, 4.95), (1.95, 5.25), (1.3, 5.0)], '#c0392b')
        p.lamp(1.2, 3.9, 4.6, '#ffdc9a', .85)
        p.poly([(1.2, 4.5), (2.0, 4.8), (3.0, 2.65), (-2.4, 2.65)], '#ffe6b0', .16)
        p.box(-3.4, 2.62, -2.2, 2.95, '#c0392b', r=.1)                           # the telephone
        ring = .10 * math.sin(t * 40) * (math.sin(t * 5) > .2)
        p.line([(-3.5, 3.12 + ring), (-2.1, 3.12 - ring)], '#a02030', .24)
        figure(p, -1.0, 0, 6.3, top='#e2d6d4', legs='#2a1c30', hair='#6a5a5c', skin='#e0b09a', face=1, lean=7, arms=((-62, -28), (-68, -38)))
        p.poly([(-.92, 4.85), (-.72, 4.85), (-.55, 3.7), (-.75, 3.55), (-.95, 3.7)], '#c0392b')
        # the owners' table
        p.box(12.4, 2.5, 24.6, 2.85, p.shade(0, 2.5, 0, 2.85, [(0, '#3a1c1c'), (1, '#c0785a')]), edge='#1a0d14', ew=.05)
        p.box(13.4, 0, 13.8, 2.5, '#1a0d14')
        p.box(23.2, 0, 23.6, 2.5, '#1a0d14')
        for x in (16.0, 19.0, 22.0):
            p.line([(x, 20), (x, 9.4)], '#120a18', .06)
            p.poly([(x - .75, 9.0), (x + .75, 9.0), (x + .3, 9.6), (x - .3, 9.6)], '#c9a050')
            p.lamp(x, 8.7, 4.4, '#ffdc9a', .5)
        slide = eo((t - c1 - .3) / .7)
        figure(p, 14.3, 0, 6.3, top='#e2d6d4', legs='#2a1c30', hair='#6a5a5c', skin='#e0b09a', face=1, lean=10 * slide, arms=((mix(-70, -24, slide), mix(-60, -16, slide)), (-86, -80)))
        for x, tone, lean in ((20.35, '#2a1c3a', -4), (23.6, '#4a2438', 3)):
            figure(p, x, .1, 6.2, top=tone, legs='#1a1020', hair=['#1c1020', '#c9c0c4'][x > 22], skin='#d9a890', face=-1, lean=lean, arms=((-50, 5), (-95, -85)))
            p.poly([(x - .22, 5.0), (x - .02, 5.0), (x - .1, 3.9), (x - .22, 3.7), (x - .34, 3.9)], '#ff7a1a')
        x = mix(15.6, 17.9, slide)                                               # the drawing crosses the table
        p.poly([(x - 1.4, 2.88), (x + 1.4, 2.88), (x + 1.75, 3.9), (x - 1.0, 3.9)], '#fff4e2', edge='#8a5a4c', ew=.04)
        for m in range(3):
            y0 = 2.98 + m * .29
            dx = .10 * m
            p.line([(x - .8 + dx, y0 + .26), (x + .1 + dx, y0), (x + 1.0 + dx, y0 + .26)], RED, .085)
    p = pen(f)
    f.bloom(.5, 182)
    if t < c1 - .05:
        f.big(11, 'SAY NOTHING?', 270, 190, '#ffffff', delay=0)


# --- the night shift ----------------------------------------------------------------------------------------------------
def torn(p, pts, tone='#b9a3a8', back='#e9d6d2', seed=3):
    """A ragged edge of drywall: paper in front, chalk inside."""
    r = np.random.default_rng(seed)
    a = [(x + r.normal() * .10, y + r.normal() * .10) for x, y in pts]
    p.poly([(x * 1.0 + .10, y - .12) for x, y in a], '#0b0710', .5)
    p.poly(a, back)
    cx, cy = np.mean(a, 0)
    p.poly([(cx + (x - cx) * 1.0 + (.14 if x < 0 else -.14) * -1, y) for x, y in a], tone)


def steel(p, a, b, w, light=(0, 0), k=0.):
    """A heavy brace close up, lit by an arc at `light`."""
    n = math.hypot(b[0] - a[0], b[1] - a[1])
    an = math.atan2(b[1] - a[1], b[0] - a[0])
    with p.at(*a, math.degrees(an)):
        p.box(0, -w / 2, n, w / 2, p.shade(0, -w / 2, 0, w / 2, [(0, '#2a1a34'), (.10, '#6a5570'), (.12, '#3f2c48'), (.88, '#6a5570'), (.90, '#a08aa4'), (1, '#d9c6d6')]), edge='#120a18', ew=.05)
        dx, dy = light[0] - a[0], light[1] - a[1]
        u, v = dx * math.cos(an) + dy * math.sin(an), -dx * math.sin(an) + dy * math.cos(an)
        with p.clip([(0, -w / 2), (n, -w / 2), (n, w / 2), (0, w / 2)]):
            p.lamp(u, v, 3.6, '#dfe8ff', .85 * k)


def bead(p, pts, hot, w=.16):
    """A weld: scales of metal along a line, still glowing at its young end. hot is 0..1 per point."""
    for n, (x, y) in enumerate(pts):
        h = hot(n / max(1, len(pts) - 1))
        p.disc(x, y, w, mix_hex('#8a7c90', '#ff6a1a', cl(h * 1.6)), edge='#3a2a3c', ew=.02)
        p.disc(x - .02, y + .02, w * .62, mix_hex('#c9bcd4', '#ffe9a0', cl(h * 1.3)))
        if h > .3 and n % 3 == 0:
            p.lamp(x, y, w * 4, '#ff7a2a', .35 * h)


def along(a, b, step=.10):
    n = max(2, int(math.dist(a, b) / step))
    return [(mix(a[0], b[0], k / n), mix(a[1], b[1], k / n)) for k in range(n + 1)]


def welder(p, k, tone='#1d1226', coat='#3a2230'):
    """Kneeling, facing right, the rod ends at (.9, 3.12). k is the light of the arc."""
    lit = '#dfe8ff'
    p.line([(-2.2, 1.7), (-2.4, .35), (-3.7, .28)], tone, .95)                    # back leg
    p.line([(-3.7, .22), (-4.1, .35)], '#120a18', .5)
    p.line([(-2.0, 1.75), (-.75, 1.55), (-.95, .25)], '#2a1a2c', .98)
    p.line([(-.95, .2), (-.35, .2)], '#120a18', .46)
    p.line([(-.45, 1.5), (-.50, .5)], lit, .07, .6 * k)
    body = curve([(-2.75, 1.4), (-3.05, 2.9), (-2.7, 4.35), (-1.9, 4.95), (-1.15, 4.6), (-.92, 3.6), (-1.05, 2.2), (-1.25, 1.35)], 10)
    p.poly(body, p.shade(-3.2, 0, -.8, 0, [(0, '#1d1226'), (.6, coat), (1, mix_hex(coat, '#e9c0a0', .30 * k))]))
    with p.clip(body):
        for n in range(8):
            p.line([(-1.0 - .05 * n, 5), (-1.05 - .05 * n, 1)], lit, .05 + .05 * n, .08 * k)
        p.line([(-2.9, 2.35), (-1.0, 2.2)], '#120a18', .13)
    p.line(curve([(-1.9, 4.3), (-1.35, 3.25), (-.15, 3.42)], 10, False), '#120a18', .92)      # arm
    p.line(curve([(-1.9, 4.3), (-1.35, 3.25), (-.15, 3.42)], 10, False), '#5a3038', .78)
    p.line(curve([(-1.6, 3.75), (-1.2, 3.42), (-.2, 3.62)], 10, False), lit, .10, .75 * k)
    p.line([(-.35, 3.42), (.02, 3.44)], '#c9783c', .92)                             # glove
    p.disc(.12, 3.42, .38, '#d98a48', edge='#5a2c14', ew=.05)
    for q in (-.2, 0, .2):
        p.line([(.12, 3.42 + q), (.46, 3.40 + q * .8)], '#e9a05a', .17)
    p.line([(.42, 3.42), (.90, 3.12)], '#e9e0ee', .07)
    p.line([(-.1, 3.2), (-.9, 2.5), (-1.6, .9), (-2.4, .05), (-5, -.1)], '#0b0710', .16)     # cable
    p.disc(-1.5, 5.45, .62, '#2a1c34')                                              # head and mask
    p.poly(curve([(-2.05, 5.75), (-1.55, 6.2), (-.95, 6.08), (-.55, 5.55), (-.52, 4.95), (-.85, 4.55), (-1.25, 4.62), (-1.6, 5.2)], 10), p.shade(-1.9, 0, -.5, 0, [(0, '#3a2440'), (.7, '#8a4a34'), (1, mix_hex('#c9683a', '#fff0e0', .5 * k))]), edge='#120a18', ew=.06)
    p.poly([(-.86, 5.50), (-.60, 5.44), (-.60, 5.06), (-.86, 5.10)], mix_hex('#1a1020', '#eaf7ff', k), edge='#120a18', ew=.05)
    p.lamp(-.7, 5.28, .8, ARC, .8 * k)
    p.line([(-1.95, 5.5), (-1.25, 5.42)], '#1a1020', .12)


@functools.lru_cache(None)
def shaft():
    """What is behind the office wall: the skin of the tower from inside, a ribbon of window, floor slabs."""
    def paint(p):
        p.box(-9, -8, 9, 18, p.shade(0, -4, 0, 16, [(0, '#24121f'), (.5, '#33203a'), (1, '#1a0f22')]))
        p.box(-9, 5.6, 9, 11.2, '#54204a')
        r = np.random.default_rng(8)
        x = -9.
        while x < 9:                                                              # the city through the glass
            w, h = r.uniform(.8, 2), r.uniform(6.2, 10)
            p.box(x, 5.6, x + w, h, '#2a1430')
            for a in np.arange(x + .1, x + w - .1, .28):
                for b in np.arange(5.7, h - .2, .40):
                    if r.random() < .3:
                        p.box(a, b, a + .14, b + .2, '#ffc070', .9)
            x += w
        for x in np.arange(-9, 9.1, 2.6):
            p.box(x - .09, 5.6, x + .09, 11.2, '#120a18')
        for y in (5.45, 11.1):
            p.box(-9, y, 9, y + .3, '#6a5570')
        for x in np.arange(-9, 9, .9):
            p.line([(x, -.2), (x, 5.4)], '#1a0f22', .06)
        p.box(-9, -.5, 9, 0, p.shade(0, -.5, 0, 0, [(0, '#3a2430'), (1, '#8a6a70')]))
        p.box(-9, -8, 9, -.5, '#1a0f1c')
    return Art(-9, -8, 9, 18, 60, paint, grain=.05)


def s12(f):
    t, c1 = f.since(12), cue(12, 1, f.q)
    k = flick(t, .7)
    u = ss((t - c1 + .1) / .7)
    f.view(mix(-.35, 1.35, u) + .03 * math.sin(t * 3), mix(3.35, 3.0, u), mix(142, 205, u), mix(960, 900, u))
    f.img[:] = 10
    f.art(shaft(), -.1 * u, 0, tone=tuple(.55 + .75 * k * v for v in (.9, .95, 1.1)))
    arc = (.9, 3.12)
    with f.world() as p:
        steel(p, (7.4, 12.4), (.8, -.2), 2.5, arc, k)
        steel(p, (-5.8, 12.4), (.8, -.2), 1.2, arc, k * .6)
        with p.at(2.55, 3.2, 62):                                                  # the plate, two inches thick
            p.box(-2.15 + .22, -1.45 - .22, 2.15 + .22, 1.45 - .22, '#0b0710', .5)
            p.box(-2.15 - .0, -1.45 - .17, 2.15, -1.40, '#f4ecf6', edge='#120a18', ew=.03)
            p.box(-2.15, -1.45, 2.15, 1.45, p.shade(-2, 1.5, 1, -1.5, [(0, '#cfc4d6'), (.5, '#9a8aa2'), (1, '#6a5a74')]), edge='#120a18', ew=.05)
            p.lamp(-1.2, .9, 2.6, '#eef3ff', .75 * k)
            c = p.c
        weld = [q for a, b in (((1.05, 5.35), (.05, 3.5)),) for q in along(a, b)]
        w = along((.42, 4.1), arc)
        bead(p, along((1.05, 5.55), (.42, 4.1)) + w, lambda v: cl((v - .45) * 1.9))
    # the opening in the office wall
    with f.world() as p:
        r = np.random.default_rng(5)
        for side, x0 in ((-1, -3.55), (1, 5.2)):
            edge = [(x0 + side * .0 + r.normal() * .16, y) for y in np.arange(-.2, 14, .55)]
            far = side * 9 + x0
            p.poly([(x + side * .30, y) for x, y in edge] + [(far, 14), (far, -.2)], '#8a5a54')
            p.poly([(x + side * .16, y) for x, y in edge] + [(far, 14), (far, -.2)], '#f0dcd0')
            p.poly([(x + side * .34 + .05 * math.sin(y * 9), y) for x, y in edge] + [(far, 14), (far, -.2)], p.shade(0, 0, 0, 10, [(0, '#8a5550'), (.4, '#b0787a'), (1, '#6a3f50')]))
        welder(p, k)
        for x, h, tone in ((4.75, 4.6, '#c0392b'), (5.35, 4.3, '#8a7c98')):           # gas bottles
            p.box(x - .32, 0, x + .32, h - .5, p.shade(x - .3, 0, x + .3, 0, [(0, mix_hex(tone, '#ffffff', .35 * k + .1)), (1, mix_hex(tone, '#0b0710', .6))]), r=.25)
            p.box(x - .1, h - .55, x + .1, h, '#c9bcd4')
        p.poly([(-4.6, 0), (6.5, 0), (7.5, -5), (-5.6, -5)], p.shade(0, 0, 0, -5, [(0, '#6a4048'), (1, '#1a0f1c')]))
        for n in range(9):                                                          # planks and dust on the floor
            x = -4.4 + n * 1.35
            p.line([(x, 0), (x - .25 + .06 * n, -5)], '#24121f', .05, .7)
        p.lamp(.9, -.9, 3.4, '#cfdcff', .55 * k)
        for x, y, w, d in ((-2.6, -1.3, 1.5, 12), (2.2, -1.9, 1.2, -20), (3.6, -.9, .9, 35), (-.4, -2.5, 1.0, -8), (-3.4, -2.6, .8, 40)):       # torn drywall
            with p.at(x, y, d):
                p.poly([(-w / 2, -.12), (w / 2, -.2), (w / 2 * .8, .22), (-w / 2 * .7, .26)], '#e9d6d2', edge='#8a5a54', ew=.03)
        p.box(3.2, -1.65, 4.3, -.65, '#c0392b', edge='#3a0e14', ew=.05, r=.08)
    ax, ay = f.px(*arc)
    glow(f, ax, ay, 330 * f.z / 142, ARC, .95 * k)
    glow(f, ax, ay, 900, '#8a9cff', .30 * k)
    floor = f.px(0, -.9)[1]
    sparks(f, ax, ay, 90, 760, 7, seed=6, life=1.0, gravity=1900, a0=-.5, spread=5.0, floor=floor, rate=1.2)
    flat(f)
    f.puffs(ax, H - ay, 14, 760, 60, 110, '#b8a8c8', .16, .35, -60, seed=5)
    f.bloom(.65, 178)
    if t < c1 + .1:
        f.hud('EVERY NIGHT', '8:00 PM', 'WELDERS IN', ORANGE)
    else:
        f.s.text('2 INCHES OF STEEL', 540, 290, 165, (1, 1, 1), ss((t - c1 - .1) / .2), outline=.09, fit=980)


# --- by breakfast -------------------------------------------------------------------------------------------------------------
def room_shell(p, day):
    wall = [(0, '#b0686a'), (.6, '#d99a86'), (1, '#e9b89a')] if day else [(0, '#33203a'), (.6, '#4a2c48'), (1, '#2a1830')]
    p.box(-14, 0, 14, 16, p.shade(0, 0, 0, 14, wall))
    p.box(-14, -12, 14, 0, p.shade(0, 0, 0, -10, [(0, '#8a4a4c' if day else '#33202f'), (1, '#4a2434' if day else '#120a18')]))
    for n in range(9):
        p.poly([(-14 + n * 3.4, 0), (-12.3 + n * 3.4, 0), (-13.4 + n * 4.1, -12), (-16.4 + n * 4.1, -12)], '#ffffff' if day else '#6a3a50', .06)
    p.box(-14, 13.2, 14, 26, p.shade(0, 13.2, 0, 24, [(0, '#e9d0c0'), (1, '#c08a86')]) if day else '#1a0f22')
    for x in (-8, -1.5, 5):
        p.box(x, 12.9, x + 4, 13.3, '#fffaf0' if day else '#54465f')
        if day:
            p.lamp(x + 2, 12.8, 6, '#fff0cf', .4)
    # the window on the left
    p.box(-10.4, 3.4, -5.2, 10.6, p.shade(0, 3.4, 0, 10.6, [(0, '#ffd9a0'), (.6, '#ff9a7a'), (1, '#b86a90')] if day else [(0, '#8a3a4c'), (1, '#24102c')]), edge='#f0dcd0' if day else '#6a5570', ew=.22)
    r = np.random.default_rng(5)
    x = -10.2
    while x < -5.5:
        w, h = r.uniform(.4, .8), r.uniform(4.2, 8.2)
        p.box(x, 3.6, min(-5.4, x + w), h, '#c0707a' if day else '#170c1c')
        if not day:
            for q in range(5):
                p.box(x + .1, 3.9 + q * .8, x + .25, 4.1 + q * .8, '#ffc070', .8)
        x += w
    p.box(-7.9, 3.4, -7.7, 10.6, '#f0dcd0' if day else '#6a5570')


def dial(p, x, y, r, hour, day):
    p.disc(x, y, r, '#fff6ec' if day else '#c9bcd4', edge='#3a2030', ew=.14)
    for k in range(12):
        a = k * math.pi / 6
        p.line([(x + r * .78 * math.cos(a), y + r * .78 * math.sin(a)), (x + r * .90 * math.cos(a), y + r * .90 * math.sin(a))], '#3a2030', .09)
    for turn, n, w in ((hour / 12, .52, .15), (hour % 1, .78, .10)):
        a = math.pi / 2 - turn * 2 * math.pi
        p.line([(x, y), (x + r * n * math.cos(a), y + r * n * math.sin(a))], '#3a2030', w)


def desk(p, x, w=5.2):
    p.box(x, 2.35, x + w, 2.65, '#c07a52', edge='#5a2c24', ew=.05)
    p.box(x + .2, 0, x + 1.7, 2.35, '#9a5a44', edge='#5a2c24', ew=.05)
    for y in (.75, 1.5):
        p.line([(x + .3, y), (x + 1.6, y)], '#5a2c24', .06)
        p.disc(x + .95, y + .35, .09, '#ffd9a0')
    p.box(x + w - .4, 0, x + w - .15, 2.35, '#5a2c24')


def typewriter(p, x, y, t):
    p.poly([(x - .75, y), (x + .75, y), (x + .6, y + .5), (x - .5, y + .55)], '#c0392b', edge='#5a1420', ew=.05)
    p.box(x - .75 + .12 * math.sin(t * 9), y + .55, x + .7 + .12 * math.sin(t * 9), y + .75, '#2a1c34')
    p.box(x - .4, y + .6, x + .35, y + 1.35, '#fffaf0')


def s13(f):
    t, c1 = f.since(13), cue(13, 1, f.q)
    end = f.q[13][1] - f.q[13][0]
    f.view(0, 4.8, 58, 950)
    edge = mix(-12, 13, cl((t - .5) / (c1 + .55)))
    with f.world() as p:
        # night: the open wall, smoke, men packing up
        room_shell(p, 0)
        hole = [(-3.2, .4), (-3.6, 3), (-3.1, 6), (-3.5, 9), (-2.9, 11.6), (1, 11.9), (5, 11.5), (8.3, 11.8), (8.8, 8), (8.2, 5), (8.7, 2), (8.3, .3), (3, .5)]
        p.poly([(x * 1.03 - .05, y * 1.01) for x, y in hole], '#e9d6d2')
        p.poly(hole, '#170c1c')
        with p.clip(hole):
            steel(p, (10.6, 12.5), (2.8, 0), 1.9)
            steel(p, (-5.0, 12.5), (2.8, 0), 1.9)
            for x, y, a in ((6.6, 6.1, 58), (-1.0, 6.1, -58)):
                with p.at(x, y, a):
                    p.box(-1.7, -1.25, 1.7, 1.25, '#a898b0', edge='#120a18', ew=.08)
                    p.box(-1.7, -1.25, 1.7, 1.25, None, edge='#ff8a3a' if t < 1.4 else '#a85a3a', ew=.16)
                    p.lamp(0, 0, 3, '#ff7a2a', .4 * cl(1.3 - t))
        dial(p, -.4 + 2.8, 12.35 - .2, .01, 4, 0)
        p.box(9.4, 0, 9.7, 8.6, '#c98a5a')                                          # ladder
        p.box(11.0, 0, 11.3, 8.6, '#c98a5a')
        for y in np.arange(1, 8.5, 1.2):
            p.box(9.5, y, 11.2, y + .22, '#e9b07a')
        r = np.random.default_rng(3)
        for a, b, d in r.random((40, 3)):
            x, y = -4 + 14 * a, -.4 - 5.6 * b
            p.poly([(x + (.2 + .4 * d) * math.cos(v + d * 6), y + (.12 + .2 * d) * math.sin(v + d * 6)) for v in (0, 1.6, 3.0, 4.7)], '#e9d6d2', .9)
        for n, x in enumerate((3.6, 6.8)):
            with p.at(x + 1.6 * t, -1.2 - n):
                worker(p, 0, 0, 6.1, 1, ((-80, -70), (-95, -90)), top=['#7a3a30', '#4a3350'][n], hat=['#ff8a3a', '#ffd24a'][n], step=math.sin(t * 7 + n * 2) * .8)
                p.box(.3, 1.4, 1.7, 2.3, '#c0392b', edge='#3a0e14', ew=.05, r=.1)
        # morning, left of the broom
        with p.clip([(-14, -14), (edge, -14), (edge + 1.15, 26), (-14, 26)]):
            room_shell(p, 1)
            for x in np.arange(-3.4, 14, 4.2):
                p.line([(x, 0), (x, 13.2)], '#b0686a', .07, .8)
            p.box(-14, 0, 14, .55, '#8a4a4c')
            p.box(4.2, 5.6, 7.6, 9.8, '#fff6ec', edge='#8a4a3c', ew=.22)              # a picture where the hole was
            p.poly([(4.5, 6), (7.3, 6), (7.3, 7.6), (6.3, 8.9), (5.4, 7.4), (4.9, 8.0), (4.5, 7.2)], '#ff9a5a')
            p.disc(6.8, 9.1, .3, '#c0392b')
            dial(p, .4, 10.4, 1.25, 8.5, 1)
            desk(p, -2.6)
            typewriter(p, .6, 2.65, t)
            p.box(-1.9, 0, -1.7, 1.7, '#3a2030')
            figure(p, -1.5, -.15, 6.1, top='#c0392b', legs='#54304a', hair='#5a2c1c', skin='#e9b9a0', face=1, sit=True, long_hair=True, arms=((-30 + 5 * math.sin(t * 21), 8), (-38 - 5 * math.sin(t * 21), 4)))
            desk(p, 5.0)
            p.box(6.4, 2.65, 7.6, 2.95, '#fff6ec')
            figure(p, 3.6, -.1, 6.2, top='#e9d9c4', legs='#3a2a4a', hair='#1c1020', skin='#a8705a', face=1, arms=((-20, 40), (-95, -88)))
            p.box(5.35, 4.65, 5.75, 5.15, '#fffaf0', edge='#8a4a3c', ew=.05)
            for k in range(3):
                p.poly([(-10.6 + 3.6 * k, -9), (-8.4 + 3.6 * k, -9), (-5.0 + 2.6 * k, -.6), (-6.6 + 2.6 * k, -.6)], '#ffe0b0', .22)
            p.poly([(9.4, 0), (11.4, 0), (11, 2), (9.8, 2)], '#8a4a3c')
            for k in range(7):
                a = math.radians(35 + 18 * k)
                p.line(curve([(10.4, 2), (10.4 + 1.2 * math.cos(a), 3.4 + math.sin(a)), (10.4 + 2.4 * math.cos(a), 3.4 + 1.2 * math.sin(a))], 6, False), '#7a5a3c', .34)
        # the man with the broom
        x = edge
        figure(p, x - 1.4, -1.6, 6.2, top='#5a4a78', legs='#2a1c34', hair='#8a7c80', skin='#c98a70', face=1, step=.8 * math.sin(t * 8), lean=10, arms=((-42, -18), (-70, -45)))
        p.line([(x - .7, 3.0), (x + 1.5, -1.5)], '#e9b07a', .16)
        p.poly([(x + 1.0, -1.35), (x + 1.7, -1.05), (x + 2.5, -2.2), (x + .9, -2.3)], '#c9783c')
        for n in range(12):
            v = (n * .618 + t * 2) % 1
            p.disc(x + 2.2 + 2.2 * v, -2.0 + 1.0 * math.sin(math.pi * v) + (n % 3) * .2, .10 + .22 * v, '#f0dcd0', .5 * (1 - v))
        if edge < 11.4:
            p.line([(edge, -14), (edge + 1.15, 26)], '#fff0d0', .10, .6)
    f.bloom(.35, 200)
    late = t > c1 - .1
    f.hud('CLEANUP' if not late else 'OFFICE HOURS', '4:00 AM' if t < .9 else ('8:30 AM' if late else f'{4 + int(4.4 * (t - .9) / (c1 - 1.0))}:{int(((t - .9) * 40) % 6)}{int((t * 90) % 10)} AM'), '', '#ffffff' if late else ORANGE)


# --- the quiet plan --------------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def street_map():
    """Midtown on paper, spread over a table."""
    def paint(p):
        p.box(-14, -22, 14, 22, p.shade(-10, 10, 10, -12, [(0, '#4a2430'), (1, '#1d0f1a')]))
        for x in np.arange(-14, 14, 2.4):
            p.line([(x, -22), (x + .5, 22)], '#170c14', .08, .7)
        with p.at(0, 0, -7):
            p.box(-9.6, -15.4, 10.4, 14.6, '#0b0710', .45)
            p.box(-10, -15, 10, 15, '#e9cfae', edge='#a8744a', ew=.08)
            r = np.random.default_rng(7)
            for a in range(-5, 6):
                for b in range(-9, 10):
                    x, y = a * 1.95, b * 1.62
                    if abs(x) > 9 or abs(y) > 14:
                        continue
                    v = r.random()
                    p.box(x - .78, y - .58, x + .78, y + .58, '#d9a878' if v < .8 else '#c98a6a' if v < .95 else '#c0a0a0', edge='#a8744a', ew=.03)
                    if v < .5:
                        p.line([(x, y - .58), (x, y + .58)], '#a8744a', .03)
            for q in (-5, 0, 5):                                                    # folds
                p.line([(-10, q * 1.0 * 1.9), (10, q * 1.9)], '#fff0d8', .10, .6)
                p.line([(-10, q * 1.9 - .1), (10, q * 1.9 - .1)], '#a8744a', .06, .5)
            for q in (-3.3, 3.3):
                p.line([(q, -15), (q, 15)], '#fff0d8', .10, .6)
    return Art(-14, -22, 14, 22, 42, paint, grain=.05)


def paper_hand(p, x, y, turn, tone='#d9a088', sleeve='#2a1c3a'):
    """A hand with a red marker, seen from above; the tip is at (x, y)."""
    with p.at(x, y, turn):
        p.line([(3.2, 2.4), (9, 8.2)], '#0b0710', 3.4, .35)
        p.line([(3.0, 3.0), (9, 9)], sleeve, 3.2)
        p.line([(2.7, 2.7), (3.4, 3.4)], '#fff6ec', 2.6)
        p.line([(0, 0), (.45, .5)], RED, .30)
        p.line([(.45, .5), (3.6, 4.0)], '#f4ecf6', .55)
        p.line([(2.2, 2.5), (3.6, 4.0)], RED, .57)
        p.poly(curve([(1.0, 1.7), (1.9, 1.0), (3.4, 1.7), (3.9, 3.0), (3.0, 3.9), (1.7, 3.4)], 8), tone, edge='#8a4a3c', ew=.05)
        for a, b in (((1.0, 1.75), (2.4, 2.7)), ((1.5, 1.15), (2.8, 2.2))):
            p.line([a, b], mix_hex(tone, '#ffffff', .15), .52)


def s14(f):
    t, c2 = f.since(14), cue(14, 2, f.q)
    if t < c2 - .06:
        f.view(0, 1.0, mix(56, 62, cl(t / 2.5)), 900)
        f.art(street_map(), 0, 0)
        k = eo(cl((t - .15) / 1.15))
        rad = 6.6
        with f.world() as p:
            p.lamp(0, 3, 17, '#ffd9a0', .30)
            with p.at(0, 0, -7):
                p.box(-.78, -.58, .78, .58, RED, edge='#5a0a18', ew=.06)
                for s in (-1, 1):
                    p.disc(0, 0, 1.4 + 5 * ((t * .8 + .5 * (s > 0)) % 1), None, .5 * (1 - (t * .8 + .5 * (s > 0)) % 1), edge=RED, ew=.12)
                r = np.random.default_rng(4)
                for a, b, d in r.random((120, 3)):                                  # everybody has to get out
                    an, q = a * 2 * math.pi, 1.2 + 4.8 * b
                    out = ss((t - .9 - .5 * d) / 1.2) * 5.4
                    if q + out > 9.6:
                        continue
                    x, y = (q + out) * math.cos(an), (q + out) * math.sin(an)
                    p.disc(x + .06, y - .08, .19, '#5a2c24', .6)
                    p.disc(x, y, .17, '#ffffff' if n_(a) else '#3a1530', edge='#3a1530', ew=.04)
                pts = [(rad * (1 + .015 * math.sin(5 * v)) * math.cos(v + 1.9), rad * (1 + .015 * math.sin(5 * v)) * math.sin(v + 1.9)) for v in np.linspace(0, 2 * math.pi * k, 90)]
                if k > .01:
                    p.line(pts, RED, .34, .92)
                paper_hand(p, *pts[-1], 12 * math.sin(3 * k))
            p.box(6.8, -15, 12.4, -9.4, '#c0392b', edge='#4a0e14', ew=.1, r=.5)          # a telephone
            p.disc(9.6, -12.4, 1.9, '#f4ecf6')
            for q in range(10):
                a = q * .55 + .5
                p.disc(9.6 + 1.35 * math.cos(a), -12.4 + 1.35 * math.sin(a), .27, '#4a0e14')
            j = .12 * math.sin(t * 45) * (math.sin(t * 6) > 0)
            p.line([(6.4, -9.7 + j), (12.8, -9.7 - j)], '#8a1a20', 1.35)
            p.disc(-8.4, -13.4, 2.0, '#fff6ec', edge='#8a5a4c', ew=.12)                 # coffee
            p.disc(-8.4, -13.4, 1.65, '#4a2014')
        f.bloom(.4, 205)
        f.big(14, 'EVACUATION PLAN', 262, 160, '#ffffff', delay=.15)
        return
    u = t - c2
    f.view(.4 * math.sin(t), 5.6, mix(82, 88, cl(u / 1.4)), 1000)
    heaven(f, 1.1, 60, 100)
    with f.world() as p:
        r = np.random.default_rng(2)
        for x, w, h in ((-9, 4.5, 15), (-4.8, 4, 12), (4.0, 3.6, 16), (7.4, 4, 13)):
            p.box(x, 0, x + w, h, '#24142c')
            for q in range(22):
                a, b = x + .3 + r.random() * (w - .8), 1 + r.random() * (h - 2)
                p.box(a, b, a + .4, b + .6, '#ffb45c', .7)
        p.box(-9, -12, 9, 0, p.shade(0, 0, 0, -9, [(0, '#5a3040'), (.1, '#2a1628'), (1, '#120a18')]))
        # the stand
        p.box(-4.6, 0, 4.6, 8.6, '#3a1a28', edge='#120a18', ew=.1)
        p.box(-4.2, 3.0, 4.2, 8.2, p.shade(0, 3, 0, 8.2, [(0, '#8a4a34'), (1, '#c97a4a')]))
        p.lamp(0, 7.9, 6, '#ffdca0', .8)
        p.disc(0, 7.8, .32, '#fff6dc')
        for y in (3.6, 5.2, 6.8):                                                    # empty racks
            p.box(-4.1, y, 4.1, y + .14, '#5a2c24')
            for x in np.arange(-3.9, 4, 1.0):
                p.line([(x, y + .1), (x, y + .75)], '#e9b07a', .05)
        p.box(-5.0, 0, 5.0, 2.9, p.shade(0, 0, 0, 2.9, [(0, '#5a2434'), (1, '#8a3a44')]), edge='#120a18', ew=.1)
        p.box(-5.2, 2.8, 5.2, 3.15, '#c98a5a')
        for n in range(11):                                                          # awning
            x = -5.6 + n * 1.02
            p.poly([(x, 9.4), (x + 1.02, 9.4), (x + 1.12, 8.1), (x - .04, 8.1)], '#f4ecf6' if n % 2 else '#ff7a1a')
            p.disc(x + .53, 8.1, .54, '#f4ecf6' if n % 2 else '#ff7a1a', squash=.6)
        c = p.c
        def words(text, x, y, size, tone, turn=0):
            c.save()
            c.translate(x, y)
            c.rotate(math.radians(turn))
            c.scale(1, -1)
            c.select_font_face('Permanent Marker')
            c.set_font_size(size)
            c.move_to(-c.text_extents(text)[4] / 2, 0)
            c.set_source_rgba(*col(tone))
            c.show_text(text)
            c.restore()
        k = eo(cl((u - .15) / .35))
        a = 5 * math.sin(t * 2.6) + 14 * (1 - k)
        with p.at(-1.0, 8.0, a):                                                     # the sign
            for s in (-1, 1):
                p.line([(s * 1.9, 0), (s * 1.9, -1.0)], '#e9b07a', .07)
            p.box(-2.7, -4.0, 2.7, -.9, '#e9cfa4', edge='#8a5a3c', ew=.10)
            words('ON', 0, -2.15, 1.25, '#3a1530')
            words('STRIKE', 0, -3.6, 1.55, '#c0152c')
        for x, tone, face in ((4.9, '#c9b8a0', -1), (-5.6, '#4a3350', 1)):
            figure(p, x, -1.5, 6.4, top=tone, legs='#1a1020', hair='#1c1020', skin='#d9a890', face=face, coat=True, arms=((35, 80) if face > 0 else (-20, 100), (-98, -88)))
            if face > 0:
                umbrella(p, x + 1.05, 4.3, 2.6, '#c0392b')
        p.poly([(5.2, 4.9), (6.2, 4.9), (6.1, 5.2), (5.0, 5.2)], '#3a2030') if False else None
        for n in range(5):                                                           # reflections of the lamp
            p.box(-4 + n * .1, -2.4 - n * 1.1, 4 - n * .1, -2.0 - n * 1.1, '#ffb060', .16 - .02 * n)
    rain(f, 210, .28)
    f.bloom(.55, 185)


def n_(a):
    return int(a * 997) % 5 > 0


# --- Ella -------------------------------------------------------------------------------------------------------------------------
LL = lambda lat, lon: ((lon + 74) * .8, lat)
COAST = [LL(*v) for v in ((24.0, -82.5), (25.2, -80.4), (26.8, -80.0), (28.5, -80.5), (30.3, -81.4), (31.5, -81.1), (32.1, -80.8), (32.8, -79.9), (33.8, -78.6), (33.9, -78.0), (34.6, -76.6), (35.2, -75.5), (36.0, -75.7),
         (36.9, -76.0), (37.2, -76.3), (38.4, -76.4), (39.2, -76.4), (38.3, -76.0), (37.2, -75.9), (37.9, -75.3), (38.8, -75.1), (39.5, -75.5), (38.95, -74.9), (39.4, -74.4), (40.0, -74.05), (40.5, -74.0), (40.75, -73.9), (41.1, -73.3), (41.3, -72.3),
         (41.4, -71.5), (41.8, -71.3), (41.5, -70.8), (41.6, -70.0), (42.05, -70.0), (42.0, -70.3), (41.8, -70.5), (42.3, -71.0), (42.9, -70.8), (43.6, -70.2), (44.2, -68.9), (44.6, -67.3), (45.2, -66.0), (45.8, -64.6), (45.3, -64.3),
         (44.7, -65.7), (43.8, -66.1), (43.5, -65.5), (44.5, -63.6), (45.2, -61.3), (46.0, -60.0), (47.0, -60.5), (46.2, -61.8), (46.0, -63.5), (47.2, -65.0), (49.0, -65.0), (52, -66), (52, -95), (24, -95))]
ISLAND = [LL(*v) for v in ((40.58, -74.0), (40.6, -73.4), (40.85, -72.5), (41.05, -71.9), (41.0, -72.3), (40.95, -73.0), (40.85, -73.7))]
TOWNS = [(40.72, -74.0, 1.), (42.35, -71.1, .6), (39.95, -75.2, .7), (39.3, -76.6, .5), (38.9, -77.05, .6), (36.9, -76.25, .4), (37.5, -77.45, .3), (35.8, -78.7, .3), (35.2, -80.8, .35), (33.75, -84.4, .5), (32.8, -79.95, .25), (30.3, -81.6, .35),
         (25.8, -80.2, .6), (28.5, -81.4, .35), (41.8, -71.4, .35), (41.76, -72.7, .3), (42.9, -78.85, .4), (43.05, -76.15, .25), (42.65, -73.75, .3), (40.45, -80.0, .45), (41.5, -81.7, .45), (44.65, -63.6, .25), (45.5, -73.6, .5), (43.65, -79.4, .5), (39.95, -83, .35)]


@functools.lru_cache(None)
def chart():
    def paint(p):
        p.box(-12, 22, 18, 52, p.shade(0, 24, 0, 50, [(0, '#2a1638'), (1, '#170d22')]))
        r = np.random.default_rng(3)
        for k in range(60):                                                          # swell
            x, y = r.uniform(-6, 17), r.uniform(23, 50)
            p.line(curve([(x, y), (x + .5, y + .08), (x + 1.1, y - .02), (x + 1.7, y + .05)], 5, False), '#5a3a68', .035, .6)
        for w, a in ((.9, .10), (.5, .16), (.22, .3)):
            p.line(COAST[:-4], '#c98a90', w, a)
        for q in (COAST, ISLAND):
            p.poly(q, '#54304a', edge='#e9a890', ew=.06)
        with p.clip(COAST):
            for k in range(240):
                x, y = r.uniform(-12, 11), r.uniform(24, 50)
                p.disc(x, y, r.uniform(.2, .8), '#3f2238', .20, squash=.6)
            for k in range(900):
                x, y = r.uniform(-12, 11), r.uniform(24, 50)
                p.disc(x, y, .018 + .02 * r.random(), '#ffb45c', .55)
        for lat, lon, k in TOWNS:
            x, y = LL(lat, lon)
            p.lamp(x, y, 1.1 * k + .2, '#ffb060', .8)
            for q in range(int(90 * k)):
                p.disc(x + r.normal() * .20 * k, y + r.normal() * .20 * k, .022, '#ffe9c0', .9)
    return Art(-12, 22, 18, 52, 52, paint, grain=.05)


@functools.lru_cache(None)
def cyclone():
    """A hurricane from above: arms of cloud wound around a clear eye."""
    n = 1000
    y, x = np.mgrid[1:-1:n * 1j, -1:1:n * 1j].astype(np.float32)
    r, a = np.hypot(x, y) + 1e-4, np.arctan2(y, x)
    noise = cloud_plate(33, 9)
    wind = a + 2.6 * np.log(r + .04)
    u = (np.cos(wind) * r * .5 + .5) * (W - 1)
    v = (np.sin(wind) * r * .5 + .5) * (H - 1)
    soft = cv2.remap(noise, u.astype(np.float32), v.astype(np.float32), cv2.INTER_LINEAR)
    arms = .5 + .5 * np.cos(2 * a + 7.5 * np.log(r + .03) + 2.2 * (soft - .5))
    body = np.exp(-(r / .40) ** 2) * 1.25 + arms * np.exp(-(r / .62) ** 2.4) * 1.05
    d = np.clip((body + .9 * (soft - .55)) * 1.25 - .12, 0, 1) * np.clip((1 - r) / .22, 0, 1)
    d *= np.clip((r - .030) / .025, 0, 1)
    gy, gx = np.gradient(cv2.GaussianBlur(d, (0, 0), 3))
    lit = np.clip(.72 + (gy * 26 - gx * 26) + .18 * arms, .32, 1.05)
    rgb_ = np.stack([np.clip(lit * c, 0, 1) for c in (.99, .93, 1.0)], -1)
    out = np.dstack([rgb_ * d[..., None], d])
    art = object.__new__(Art)
    art.box, art.ppf = (-1, -1, 1, 1), n / 2
    art.levels = Art._pyramid((np.clip(out, 0, 1) * 255).astype(np.uint8))
    return art


NYC = LL(40.72, -74.0)
AIM = [LL(33.0, -73.0), LL(35.5, -73.9), LL(38, -74.2), NYC]
AWAY = [LL(35.6, -73.6), LL(36.6, -73.0), LL(38.4, -70.0), LL(41.0, -64.5), LL(43.5, -58)]


def ella(f, x, y, size=4.4):
    r = np.random.default_rng(int(f.t * 9))
    f.art(cyclone(), x + .22, y - .30, f.t * 46, size * 1.03, .55, tone=(.05, .02, .08))
    f.art(cyclone(), x, y, f.t * 46, size)
    if int(f.t * 11) % 7 < 2:                                                         # lightning inside
        a, d = r.random() * 6.28, r.uniform(.6, 2.2)
        with f.world() as p:
            p.lamp(x + d * math.cos(a), y + d * math.sin(a), 1.5, '#ffffff', .8)


def s15(f):
    t, c1 = f.since(15), cue(15, 1, f.q)
    go = ss((t - .1) / 3.2)
    path = curve(AIM, 20, False)
    x, y = path[int(go * .42 * (len(path) - 1))]
    f.view(mix(1.6, .9, go), mix(35.2, 37.6, go), mix(78, 92, go), 900)
    f.art(chart())
    ella(f, x, y)
    k = ss((t - c1 - .1) / .8)
    with f.world() as p:
        done = path[int(go * .42 * (len(path) - 1)):]
        m = int(k * (len(done) - 1)) + 1
        if k > 0:
            p.line(done[:m], '#0b0710', .34, .6)
            p.line(done[:m], RED, .20, 1, dash=[.42, .32])
        for q in range(3):
            v = (t * .9 + q / 3) % 1
            p.disc(*NYC, .2 + 1.5 * v, None, 1 - v, edge='#ffffff', ew=.07)
        p.disc(*NYC, .17, '#ffffff')
    f.bloom(.35, 200)
    f.label('NEW YORK', *NYC, 76, '#ffffff', 1, 'r', dx=-46, dy=10)
    f.label('ELLA', x, y, 118, RED, ss((t - c1) / .25), dy=218)
    f.hud('HURRICANE WATCH', 'SEPT 1', '1978', '#ffffff')


JOINT = np.random.default_rng(19).random((2, 6, 5))


def s16(f):
    """The clock at its lowest: half a skeleton glows, half still waits."""
    t, c1 = f.since(16), cue(16, 1, f.q)
    a = math.radians(-148 + 7 * t)
    cam = Cam((760 * math.cos(a), 760 * math.sin(a), 330 + 20 * t), (0, 0, 432 - 6 * t), 66, 4 + 1.6 * math.sin(t * 2.6), (540, 900))
    heaven(f, 1.0, 260, 120)
    for _ in air(f, cam, None, (.62, .56, .66)):
        tower(f, cam, tone=(.42, .36, .50))
    done = lambda name, n, m: JOINT[int(name == 'south'), n, m] < .55
    late = ss((t - c1) / .3)
    beat = .5 + .5 * math.sin(t * 13)
    def joints(name, n, m):
        if done(name, n, m):
            return ('#fff0d0', .8 + .5 * (1 - late) * cl(t * 6 - n))
        return (mix_hex('#ff1f3f', '#8a0a1c', (1 - beat) * late), .75 + late * (.7 + .4 * beat))
    vees(f, cam, ('west', 'south'), cl(t / .5), '#ff9a4a', 4.6, .92, joints)
    f._bake()
    for name in ('west', 'south'):                                                    # welders still at it
        (ax, ay), (bx, by), _ = FACES[name]
        for n in range(6):
            for m in range(5):
                if not done(name, n, m) and JOINT[int(name == 'south'), n, m] > .80:
                    u, z = ((.5, 0), (.25, .5), (.75, .5), (0, 1), (1, 1))[m]
                    x, y = cam((mix(ax, bx, u), mix(ay, by, u), LEG + 8 * FLOOR * (n + z)))
                    k = flick(t, n * 3 + m)
                    glow(f, x, y, 150, ARC, .95 * k)
                    sparks(f, x, y, 16, 190, 4, seed=n * 7 + m, life=.9, gravity=700, a0=-math.pi / 2, spread=3)
    r = np.random.default_rng(4)
    p = pen(f)
    for q, b, d in r.random((46, 3)):
        v = (q + t * (1.5 + .6 * d)) % 1
        x, y = -350 + 1750 * v, b * H + 190 * v
        p.line([(x, y), (x + 200 + 130 * d, y + 24 + 14 * d)], '#efe6f3', 4.5, .34 * math.sin(math.pi * v))
    rain(f, 330, 1.0, 3000, 120, .30)
    if int(t * 10) % 11 == 3:
        f.veil('#d9c8ff', .22)
    f.bloom(.75, 160)
    flat(f)
    if t < c1:
        f.big(16, 'WORST: FIXED', 262, 185, '#ffe0a8', delay=.1)
    else:
        f.big(16, 'REST: NOT YET', 262, 185, RED, delay=c1)


def s17(f):
    t, c1 = f.since(17), cue(17, 1, f.q)
    go = ss((t + .1) / 1.95)
    path = curve(AWAY, 20, False)
    n = int(go * (len(path) - 1) * .86)
    x, y = path[n]
    f.view(mix(.9, 2.7, go), mix(37.6, 38.2, go), mix(92, 74, go), 900)
    f.art(chart())
    with f.world() as p:
        old = curve(AIM, 20, False)[25:]
        p.line(old, RED, .16, .6 * (1 - go), dash=[.3, .3])
        p.line(path[:n + 1], '#0b0710', .40, .5)
        p.line(path[:n + 1], '#ffffff', .22, 1)
    ella(f, x, y, mix(4.4, 4.9, go))
    with f.world() as p:
        v = cl(t / 1.2)
        p.lamp(*NYC, 2.4 + 1.2 * v, '#ffc070', .55 + .3 * v)
        p.disc(*NYC, .20, '#ffffff')
    f.bloom(.4, 195)
    f.label('NEW YORK', *NYC, 76, '#ffffff', 1, 'r', dx=-46, dy=10)
    f.big(17, 'IT TURNS', 270, 220, '#ffffff', delay=0)


# --- October ------------------------------------------------------------------------------------------------------------------------
def s18(f):
    t = f.since(18)
    off = 1.12                                                                        # the arc goes out here
    f.view(-.05 + .05 * math.sin(t * 2), 0, 166 - 10 * cl(t / 2), 850)
    f.img[:] = 14
    k = flick(t, 2.) * (t < off)
    cool = cl((t - off) / .75)
    with f.world() as p:
        p.box(-6, -8, 6, 8, p.shade(0, -6, 0, 6, [(0, '#170c1a'), (.5, '#3a2030'), (1, '#1d1226')]))
        steel(p, (-6, 5.4), (6, -5.4), 4.6, (1.9, -.2), k)
        with p.at(0, 0, -42):
            p.box(-2.25 + .15, -1.6 - .22, 2.25 + .15, 1.6 - .22, '#0b0710', .6)
            p.box(-2.25, -1.6 - .17, 2.25, -1.5, '#f0e6f2', edge='#120a18', ew=.03)
            p.box(-2.25, -1.6, 2.25, 1.6, p.shade(-2, 1.6, 2, -1.6, [(0, '#e2d8e8'), (.45, '#ab9cb4'), (1, '#6f5f7a')]), edge='#120a18', ew=.04)
            p.c.save()
            p.c.translate(0, -.62)
            p.c.scale(1, -1)
            p.c.select_font_face('Permanent Marker')
            p.c.set_font_size(1.25)
            p.c.move_to(-p.c.text_extents('LAST ONE')[4] / 2, .18)
            p.c.set_source_rgba(*col('#c0152c', .95))
            p.c.show_text('LAST ONE') if False else None
            p.c.restore()
            ring = along((1.2, -1.66), (2.31, -1.66), .11) + along((2.31, -1.66), (2.31, 1.66), .11) + along((2.31, 1.66), (-2.31, 1.66), .11) + along((-2.31, 1.66), (-2.31, -1.66), .11) + along((-2.31, -1.66), (1.2, -1.66), .11)
            u = mix(.72, 1., cl(t / off))
            m = max(2, int(u * len(ring)))
            bead(p, ring[:m], lambda v: cl(1 - (1 - v) * u * 7) * (1 - .92 * cool) + .05 * (1 - cool), .15)
            tip = ring[m - 1]
        a = math.radians(-42)
        arc = (tip[0] * math.cos(a) - tip[1] * math.sin(a), tip[0] * math.sin(a) + tip[1] * math.cos(a))
        lift = eo(cool)
        gx, gy = arc[0] + .55 + 1.9 * lift, arc[1] - .62 - 1.6 * lift
        if t < off + .05:
            p.line([arc, (gx, gy)], '#efe6f3', .08)
        else:
            p.line([(gx - .5, gy + .55), (gx, gy)], '#ff9a5a', .08)
        p.line([(gx + .3, gy - .3), (gx + 8, gy - 9.2)], '#120a18', 1.9)
        p.line([(gx + .3, gy - .3), (gx + 8, gy - 9.2)], '#5a3038', 1.65)
        p.disc(gx + .22, gy - .22, .70, '#d98a48', edge='#5a2c14', ew=.06)
        for q in (-.34, -.05, .24):
            p.line([(gx + .2 + q, gy - .1 + q * .9), (gx - .25 + q, gy + .22 + q * .9)], '#e9a05a', .27)
        p.line([(gx + .75, gy - .95), (gx + 1.3, gy - .35)], '#8a4a24', .16)
    ax, ay = f.px(*arc)
    if k > 0:
        glow(f, ax, ay, 330, ARC, .95 * k)
        glow(f, ax, ay, 1000, '#8a9cff', .30 * k)
        sparks(f, ax, ay, 90, 820, 8, seed=9, life=.9, gravity=1900, a0=-1.2, spread=5.2)
    flat(f)
    f.puffs(ax, H - ay, 10, 700, 50, 80, '#c9b8d0', .16 * (1 - .3 * cool), .4, 40, seed=5)
    f.bloom(.6, 180)
    f.hud('THE LAST PLATE', 'OCTOBER', '1978', '#ffffff')


# --- 1995 ---------------------------------------------------------------------------------------------------------------------------
def rider(p, x, s, tone, legs, hair, skin, face=0, read=False, nod=0., long_=False):
    """Someone on a subway bench, seen from the front. Seat at y = 1.7."""
    with p.at(x, 0, 0, s):
        for q in (-1, 1):
            p.line([(.38 * q, 1.75), (.46 * q, 1.35), (.42 * q, .15)], legs, .62)
            p.line([(.42 * q, .1), (.55 * q, .1)], '#120a18', .34)
        p.poly(curve([(-.85, 1.6), (-.92, 2.9), (-.62, 3.75), (0, 3.92), (.62, 3.75), (.92, 2.9), (.85, 1.6)], 8), tone)
        p.box(-.17, 3.75, .17, 4.15, skin)
        with p.at(0, 4.1, nod):
            if long_:
                p.poly(curve([(-.52, -.3), (-.55, .75), (0, 1.12), (.55, .75), (.52, -.3)], 8), hair)
            p.disc(0, .42, .42, skin, squash=1.15)
            p.poly(curve([(-.46, .42), (-.44, .85), (0, 1.03), (.44, .85), (.46, .42), (.28, .66), (-.25, .68)], 8), hair)
        for q in (-1, 1):
            hand = (.62 * q, 2.95) if read else (.30 * q, 2.0)
            p.line([(.72 * q, 3.45), (.98 * q, 2.55), hand], mix_hex('#0b0710', tone, .75), .40)
            p.disc(*hand, .17, skin)


def s19(f):
    t, c1, c2 = f.since(19), cue(19, 1, f.q), cue(19, 2, f.q)
    u = ss((t - c1 - .1) / 1.2)
    f.view(mix(0, .0, u) + .02 * math.sin(t * 19), mix(4.5, 3.75, u) + .02 * math.sin(t * 23), mix(98, 205, u), mix(1000, 900, u))
    f.img[:] = 16
    with f.world() as p:
        p.box(-9, -10, 9, 16, p.shade(0, 0, 0, 11, [(0, '#8a5a4c'), (.5, '#d9a888'), (1, '#f0cfae')]))
        for x in (-6.2, -.0 - 2.2, 1.9 + 2.0):
            pass
        for x in (-7.0, -2.35, 2.35):                                                 # windows with the tunnel rushing by
            p.box(x, 5.2, x + 4.2, 9.0, '#120a18', edge='#6a4a50', ew=.22, r=.4)
            with p.clip([(x + .1, 5.3), (x + 4.1, 5.3), (x + 4.1, 8.9), (x + .1, 8.9)]):
                for n in range(5):
                    v = ((n / 5 + t * 1.7) % 1) * 24 - 12
                    p.box(v, 5.2, v + 1.1, 9.0, '#4a2438', .8)
                    p.box(v + 2.2, 7.6, v + 2.9, 8.1, '#ffe0a0')
                    p.lamp(v + 2.5, 7.8, 1.6, '#ffc070', .8)
        p.box(-9, 9.6, 9, 16, '#e9c4a0')
        for n in range(6):                                                            # blank coloured ad cards
            x = -7.6 + n * 2.6
            p.box(x, 10.0, x + 2.3, 11.3, ['#ff8a4a', '#c0392b', '#f4ecf6', '#8a4a78'][n % 4], edge='#6a4a50', ew=.06)
            p.disc(x + .7, 10.65, .36, '#ffffff', .6)
            p.line([(x + 1.2, 10.85), (x + 2.0, 10.85)], '#ffffff', .12, .7)
            p.line([(x + 1.2, 10.45), (x + 1.8, 10.45)], '#ffffff', .12, .7)
        p.box(-9, 12.0, 9, 12.5, '#fffaf0')
        p.lamp(0, 12, 9, '#fff0cf', .35)
        p.box(-9, 1.0, 9, 1.95, p.shade(0, 1, 0, 1.95, [(0, '#a8481c'), (1, '#ff9a4a')]), edge='#5a2410', ew=.06)
        p.box(-9, 1.95, 9, 4.6, p.shade(0, 1.95, 0, 4.6, [(0, '#c9602a'), (1, '#ff9a4a')]), edge='#5a2410', ew=.06)
        for x in np.arange(-9, 9, 2.0):
            p.line([(x, 1.0), (x, 4.6)], '#8a3a18', .06)
        p.box(-9, -10, 9, 1.0, p.shade(0, 1, 0, -6, [(0, '#3a2030'), (.25, '#8a6a68'), (1, '#4a3038')]))
        for n in range(24):
            p.disc(-7 + (n * 3.7) % 14, -.6 - (n * 1.9) % 6, .05, '#e9c4a0', .7)
        rider(p, -3.3, 1.0, '#5a4a78', '#2a1c34', '#1c1020', '#8a5a48', nod=9 + 5 * math.sin(t * 2.2))
        rider(p, 3.4, .98, '#c0392b', '#3a2a4a', '#c98a4a', '#e9b9a0', nod=-6 + 3 * math.sin(t * 2.6), long_=True)
        rider(p, 0, 1.06, '#3f3454', '#24142c', '#6a5a5c', '#d9a890', read=True, nod=2 * math.sin(t * 1.5))
        # the magazine
        x, y, w, h = 0, 3.15, .86, 1.10
        for s in (-1, 1):
            p.poly([(0, y - h), (s * w, y - h + .10), (s * w, y + h + .10), (0, y + h)], p.shade(0, 0, s * w, 0, [(0, '#c9bcc4'), (.2, '#fffaf4'), (1, '#f0e2dc')]), edge='#6a4a50', ew=.03)
        p.poly([(.07, y - h + .10), (w - .06, y - h + .19), (w - .06, y + h + .01), (.07, y + h - .08)], '#3a1530')      # its cover: a slash-topped tower
        with p.clip([(.07, y - h + .10), (w - .06, y - h + .19), (w - .06, y + h + .01), (.07, y + h - .08)]):
            p.lamp(.43, y - .3, 1.0, '#ff7a3a', .8)
            x0, x1 = .26, .60
            for q in (x0, .40, x1 - .06):
                p.box(q, y - .95, q + .06, y - .62, '#e9e0ee')
            p.poly([(x0, y - .64), (x1, y - .64), (x1, y + .34), (x0, y + .66)], '#e9e0ee')
            for q in range(9):
                p.box(x0, y - .58 + q * .10, x1, y - .54 + q * .10, '#3a1530')
        for q in range(9):                                                            # and columns of type on the back
            p.line([(-w + .10, y + h - .16 - q * .21 + .06), (-.12 - .2 * (q % 3 == 2), y + h - .20 - q * .21)], '#8a7c84', .05)
        for q in (-1, 1):
            p.disc(q * .82, y - .32, .19, '#d9a890', edge='#8a5a4c', ew=.03)
            for m in range(3):
                p.line([(q * .84, y - .18 - .13 * m), (q * .62, y - .18 - .13 * m)], '#d9a890', .11)
        for x in (-5.4, -1.72, 1.72, 5.4):                                             # poles and straps
            p.box(x - .10, 1.0, x + .10, 12, p.shade(x - .1, 0, x + .1, 0, [(0, '#fffaf4'), (.5, '#c9b0a8'), (1, '#6a4a50')])) if abs(x) > 3 or u < .3 else None
    f.bloom(.35, 205)
    flat(f)
    if t > c1 - .1:
        f.hud('IN PRINT', '1995' if t > c1 + .7 else str(1978 + int(17 * cl((t - c1) / .7))), '17 YEARS LATER', ORANGE)
    else:
        f.hud('STILL SECRET', '1978', '', '#ffffff')


# --- the second opinion ----------------------------------------------------------------------------------------------------------------
def s20(f):
    t, c1, c2, c3 = f.since(20), cue(20, 1, f.q), cue(20, 2, f.q), cue(20, 3, f.q)
    turn = 45 * ss((t - c1 - .1) / 1.1)
    f.view(0, 4.6, mix(92, 98, cl(t / 5)), 960)
    f.img[:] = 14
    with f.world() as p:
        p.box(-9, -9, 9, 18, p.shade(0, 0, 0, 14, [(0, '#3a2440'), (.5, '#54385a'), (1, '#24142c')]))
        for k in range(7, 0, -1):                                                      # the tunnel narrows away from us
            q = .62 ** (k * .55)
            tone = mix_hex('#1a0f22', '#4a2f56', 1 - k / 8)
            p.box(-7.4 * q, 6 - 8.4 * q, 7.4 * q, 6 + 8.4 * q, tone, edge='#c9a8c4', ew=.05)
        for a in range(-3, 4):                                                          # and ends in a fan
            pass
        p.poly([(-7.4, -2.4), (7.4, -2.4), (9, -9), (-9, -9)], p.shade(0, -2.4, 0, -9, [(0, '#6a4a68'), (1, '#1a0f22')]))
        p.disc(0, -1.5, 3.5, '#120a18', .6, squash=.24)
        p.disc(0, -1.2, 3.3, '#8a6a88', edge='#efe0ea', ew=.08, squash=.24)              # turntable
        for k in range(24):
            a = math.radians(turn) + k * math.pi / 12
            p.line([(3.0 * math.cos(a), -1.2 + .72 * math.sin(a)), (3.25 * math.cos(a), -1.2 + .78 * math.sin(a))], '#3a1530', .07)
    s = 12.4 / 912                                                                      # a model of the tower, ten feet high
    px0, py0 = f.px(0, -1.2)
    a = math.radians(-90 - 22 + turn)
    d = 1500
    cam = Cam((d * math.cos(a), d * math.sin(a), 420), (0, 0, 420), 60, 0, (540, 0))
    cam.f = f.z * s * d
    cam.mid = (540, py0 - 420 * s * f.z)
    hit = ss((t - c2) / .3)
    def flow(front):
        """Smoke that comes at the model and slides around it."""
        p = pen(f)
        r = np.random.default_rng(3)
        half = f.z * s * 78 * (abs(math.cos(a)) + abs(math.sin(a)))
        for n in range(15):
            y = 330 + n * 62
            up = y < 330 + 15 * 62 and y > py0 - 912 * s * f.z
            pts = []
            for k in range(60):
                x = -60 + k * 21
                bend = math.exp(-((x - 540) / 210) ** 2) * (1 if up else .2)
                wake = cl((x - 620) / 400)
                pts.append((x, y - (44 + 8 * (n % 3)) * bend * (1 if n % 2 else -.7) + 26 * wake * math.sin(x / 46 - t * 13 + n * 1.3)))
            if (n % 2 == 0) == front:
                for k in range(0, 59, 1):
                    v = .5 + .5 * math.sin(k * .42 - t * 11 + n * 2.1)
                    p.line([pts[k], pts[k + 1]], '#fff4ee', 9 if front else 6, (.80 if front else .45) * (.35 + .65 * v), round_=False)
    flow(False)
    tower(f, cam, tone=(1.12, 1.05, 1.10), bands=3)
    f._bake()
    p = pen(f)
    for n in range(9):                                                                  # sensors
        for m in (-.55, 0, .55):
            pass
    flow(True)
    with f.world() as p:                                                                # someone reads the needles
        p.box(3.0, -6.2, 6.2, -2.7, p.shade(0, -6.2, 0, -2.7, [(0, '#54304a'), (1, '#a86a7a')]), edge='#1a1020', ew=.08, r=.15)
        for n, x in enumerate((3.75, 5.3)):
            p.disc(x, -3.75, .62, '#fff6ec', edge='#1a1020', ew=.08)
            an = math.radians(mix(150, 60, .5 + .5 * math.sin(t * 3 + n)) - 0)
            level = mix(.86, .42, ss((t - c2 - .2) / .9))
            an = math.radians(200 - 220 * (level + .04 * math.sin(t * 17 + n)))
            p.line([(x, -3.75), (x + .5 * math.cos(an), -3.75 + .5 * math.sin(an))], '#c0152c', .09)
        for n in range(6):
            p.disc(3.5 + .45 * n, -5.3, .13, '#ffb060' if (n + int(t * 5)) % 3 else '#ff2e4d')
        figure(p, 2.0, -8.0, 6.2, top='#f0e2dc', legs='#3a2a4a', hair='#3a2a2c', skin='#c98a70', face=1, coat=True, arms=((-10, 20), (-80, -40)))
        figure(p, -3.3, -7.6, 6.2, top='#8a4a5c', legs='#2a1c34', hair='#1c1020', skin='#e0b09a', face=1, arms=((-40, 60), (-85, -70)))
    f.bloom(.45, 195)
    flat(f)
    if t < c2:
        f.big(20, 'CHECKED AGAIN', 230, 160, '#ffffff', delay=.1)
    else:
        f.big(20, 'MAYBE SAFER', 230, 170, ORANGE, delay=c2 + .1)


def s21(f):
    """The rain is over. For a moment the wall lets us see the plates."""
    t = f.since(21)
    v = STREET
    u = cl(t / 2.8)
    cam = Cam((v['eye'][0] + 2 * math.sin(t * .6), v['eye'][1], 5.2), (v['to'][0], v['to'][1], v['to'][2] - 26 * (1 - u)), mix(80, v['fov'], ss(u)), mix(0, v['roll'], ss(u)), v['mid'])
    heaven(f, 1.35, 8)
    city(f, cam, skip=(1, 7, 2, 9, 8), tone=(1.1, 1.05, 1.05))
    tower(f, cam)
    k = ss((t - .35) / .6) * (1 - ss((t - 2.3) / .5))
    if k > 0:
        vees(f, cam, ('west', 'south'), 1, '#ffb070', 4., .75 * k, lambda *_: ('#fff6dc', .95 * k))
    ground(f, cam)
    mirror(f, cam, .95)
    e = cam.e
    for n, (dx, dy, face, sp) in enumerate(((26, 18.6, 1, 0), (44, 4, -1, 2.2), (60, 26, 1, 2.0), (84, 12, -1, 2.4))):
        walker(f, cam, e[0] + dx, e[1] + dy + (sp * t * face), t, coat=['#6a5068', '#c0562a', '#8a4a5c', '#c9b8a0'][n], face=face, speed=.01 if sp else 0, prop=None)
    f.bloom(.7, 165)


def draw(f):
    flat(f)
    SHOTS[f.i](f)
    flat(f)
    if f.i == 0:
        f.big(0, 'FIXED IN SECRET', 262, 205, '#ffffff', delay=-.3)


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19, s20, s21]


def cover(f):
    """The foot of the giant, the arc high up, and the sparks that nobody may see."""
    flat(f)
    cam = Cam((-352, -168, 5.2), (-14, -10, 214), 80, -5, (590, 1315))
    heaven(f, 1.35)
    city(f, cam, skip=(1, 7, 2, 9, 8))
    tower(f, cam, tone=(1.12, 1.08, 1.1))
    vees(f, cam, ('west',), 1, RED, 4., .9)
    arc_on(f, cam, [(4, LEG + 6 + 16.4 * FLOOR, 1.)], 1.)
    x, y = cam((-HALF, 4, LEG + 8 + 16.4 * FLOOR))
    sparks(f, x, y, 150, 420, 8, seed=5, life=1.3, gravity=700, a0=-1.5, spread=4.4)
    ground(f, cam)
    mirror(f, cam, .85)
    rain(f, 170, .3)
    f.bloom(.75, 168)
    f.s.text('FIXED IN SECRET', 540, 350, 215, (1, 1, 1), outline=.09, fit=1010)


def sound(m):
    end = lambda i: m.q[i][1]
    c = lambda i, n: m.at(i) + cue(i, n, m.q)
    m.score('noir', 0, m.at(4), .7)
    m.score('tension', m.at(4) - .05, m.at(10), .8)
    m.score('noir', m.at(10) - .05, m.at(15), 1.)
    m.score('tension', m.at(15) - .05, m.at(17), 1.)
    m.score('noir', m.at(17) - .05, m.seconds, .55)
    def arc(a, d, k=.5):                                                            # the crackle and hum of a welder
        x = m.flames(d) * 1.2 + ramp_(np.sign(np.sin(2 * np.pi * 120 * np.arange(int(d * 48000)) / 48000)) * .10 * (m.rng.random(int(d * 48000)) > .25), d)
        m.fx(x, a, k)
    wet = lambda i, j, k=.16: m.fx(m.rush(end(j) - m.at(i) + .3, 900, 7000), max(0, m.at(i) - .1), k)
    wet(0, 3, .15)
    arc(0, m.at(1) - .1, .55)
    m.fx(m.boom(2.2, 38), c(0, 2), 1.0)
    m.fx(m.groan(2.6, 62, 38), m.at(1) + .1, 1.1)
    m.fx(m.crack(), c(1, 1) + .3, .7)
    m.fx(m.crowd(1.3), c(1, 2) - .1, .6)
    m.fx(m.ping(76, .8), c(1, 2) + .1, .3)
    m.fx(m.whoosh(3.0, 200, 3000, False), m.at(2), .5)
    m.fx(m.boom(1.8, 46), c(2, 1) + .45, .8)
    m.fx(m.knock(120), m.at(3) + .55, .9)
    m.fx(m.whoosh(.8, 300, 4000), c(3, 1) - .3, .5)
    m.fx(m.bell(2.4, 523), c(3, 1) + .5, .45)
    m.fx(m.clank(300), m.at(4) + .05, .5)
    m.fx(m.whoosh(2.4, 160, 1500, False), m.at(4) + .5, .5)
    for n in range(6):
        m.fx(m.clank(190 + 20 * n), m.at(4) + .95 + n * .33, .28, n / 5 - .5)
    arc(m.at(5) + .3, max(.5, cue(5, 1, m.q) - .4), .5)
    m.fx(m.clank(160), c(5, 1) + .42, .9)
    for n in range(8):
        m.fx(m.knock(360), c(5, 1) + .56 + n * .11, .40, (-1) ** n * .4)
    m.fx(m.ping(83, .9), c(5, 2), .4)
    m.fx(m.rush(cue(6, 2, m.q), 250, 1800), m.at(6), .5)
    m.fx(m.whoosh(.7, 300, 3500), c(6, 1) - .15, .5)
    m.fx(m.groan(2.6, 90, 52), c(6, 2), 1.2)
    m.fx(m.crack(), c(6, 2) + 1.75, 1.0)
    m.fx(m.clank(520), c(6, 2) + 1.8, .8)
    m.fx(m.rumble(end(7) - m.at(7), 70), m.at(7), .6)
    for n in range(2):
        m.fx(m.groan(1.5, 70, 84), m.at(7) + 1.4 * n, .5, .5 - n)
    m.fx(m.alarm(cue(8, 1, m.q), 60) * 2, m.at(8), .4)
    m.fx(m.explosion(2.6), c(8, 1) + .16, 1.0)
    m.fx(m.whoosh(1.0, 100, 1600, False), c(8, 1) + .4, .7)
    step = (cue(9, 2, m.q) - .1) / 15.2
    for n in range(16):
        m.fx(m.tick(1100 + 45 * n), m.at(9) + .05 + n * step, .55, n / 8 - 1)
    m.fx(m.boom(2.2, 34), c(9, 2) - .05, .9)
    m.fx(m.explosion(2.2), c(9, 2) + 1.3, .8)
    m.fx(m.rush(end(10) - m.at(10) + .2, 250, 2500), m.at(10), .5)
    m.fx(m.whoosh(.9, 500, 5000), m.at(10) + .3, .5, -.4)
    for n in range(4):
        m.fx(m.bell(.35, 1050 if n % 2 else 1250), m.at(11) + .1 + n * .12, .28, -.4)
    m.fx(m.whoosh(.6, 700, 4000), c(11, 1) + .25, .4)
    m.fx(m.boom(1.6, 42), c(11, 1) + .1, .6)
    arc(m.at(12), end(12) - m.at(12) + .2, .75)
    m.fx(m.clank(150), c(12, 1), .7)
    for n in range(7):                                                              # the broom
        m.fx(m.whoosh(.28, 1500, 6000), m.at(13) + .3 + n * .27, .25, n / 4 - .9)
    for n in range(12):                                                             # the typewriter
        m.fx(m.tick(2300), c(13, 1) + .3 + n * .115, .3, .4)
    m.fx(m.bell(.8, 1760), c(13, 1) + 1.6, .22, .4)
    m.fx(m.whoosh(1.2, 1200, 5000), m.at(14) + .1, .4)
    for n in range(3):
        m.fx(m.bell(.3, 1150 if n % 2 else 980), m.at(14) + 1.35 + n * .1, .25, .5)
    m.fx(m.knock(140), c(14, 2) + .3, .8)
    wet(14, 14, .10)
    m.fx(m.rush(end(16) - m.at(15), 180, 1500), m.at(15), .75)
    m.fx(m.boom(2.2, 34), c(15, 1) + .05, .8)
    for n in range(5):
        m.fx(m.ping(81, .5), m.at(15) + .3 + n * .6, .25)
    arc(m.at(16), end(16) - m.at(16), .5)
    for n in range(4):
        m.fx(m.heart(), m.at(16) + n * .62, .6)
    m.fx(m.whoosh(1.7, 200, 2600, False), m.at(17), .8)
    m.fx(m.ping(79, 2.0), m.at(17) + .9, .35)
    arc(m.at(18), 1.1, .7)
    m.fx(m.rush(.8, 4000, 11000), m.at(18) + 1.15, .3)
    m.fx(m.clank(620), m.at(18) + 1.4, .3)
    m.fx(m.rumble(end(19) - m.at(19), 110), m.at(19), .8)
    for n in range(6):
        m.fx(m.knock(95), m.at(19) + .15 + n * .5, .5, -.3)
        m.fx(m.knock(95), m.at(19) + .27 + n * .5, .4, -.3)
    m.fx(m.whoosh(.5, 1500, 6000), c(19, 2), .4)
    m.fx(m.rush(end(20) - m.at(20), 400, 2400), m.at(20), .5)
    m.fx(m.groan(1.2, 120, 100), c(20, 1), .4)
    m.fx(m.ping(76, 1.4), c(20, 2) + .15, .4)
    m.fx(m.bell(2.6, 523), m.at(21) + .4, .35)
    m.fx(m.ping(71, 1.8), m.at(21) + .5, .3)


def ramp_(x, d):
    n = len(x)
    k = min(n // 4, 2400)
    x[:k] *= np.linspace(0, 1, k)
    x[-k:] *= np.linspace(1, 0, k)
    return x
