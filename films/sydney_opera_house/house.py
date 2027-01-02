"""The Opera House as a model in space, in feet: x north (towards the harbour), y west, z up. Water is at z = 0, the sails stand at z = 42.

Every sail is cut from a sphere of 246 feet radius, as in the real building: its ribs are great circles that fan out from the foot.
"""
import functools
import math

import numpy as np

from kit.cut import C, H, W, cl, mix, ss
from kit.mind import mix_hex, rgb

from .stage import *

R = 246.
DECK = 42.


class Cam:
    def __init__(self, eye, to, fov=40., mid=(W / 2, H / 2), roll=0.):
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
        return (np.asarray(p, float) - self.e) @ self.R.T

    def __call__(self, p):
        x, y, z = self.q(p)
        z = max(z, .5)
        return self.mid[0] + self.f * x / z, self.mid[1] - self.f * y / z

    def scale(self, p):
        return self.f / max(.5, self.q(p)[2])

    def poly(self, pts, near=3.):
        q = self.q(np.asarray(pts, float))
        if (q[:, 2] >= near).all():
            return [(self.mid[0] + self.f * x / z, self.mid[1] - self.f * y / z) for x, y, z in q]
        out = []
        for a, b in zip(q, np.roll(q, -1, 0)):
            if a[2] >= near:
                out.append(a)
            if (a[2] >= near) != (b[2] >= near):
                k = (near - a[2]) / (b[2] - a[2])
                out.append(a + (b - a) * k)
        return [(self.mid[0] + self.f * x / z, self.mid[1] - self.f * y / z) for x, y, z in out]

    @property
    def horizon(self):
        d = self.R[2].copy()
        d[2] = 0
        n = np.linalg.norm(d)
        return self(self.e + d / max(n, 1e-6) * 1e6)[1]


def orbit(az, el, dist, to=(0, 20, 70), fov=36., mid=(W / 2, H / 2), roll=0.):
    """A camera on a circle around the building. az 0 looks from the east (north is on the right), 90 from the north, -90 from the city."""
    a, e = math.radians(az), math.radians(el)
    eye = (to[0] + dist * math.cos(e) * math.sin(a), to[1] - dist * math.cos(e) * math.cos(a), to[2] + dist * math.sin(e))
    return Cam(eye, to, fov, mid, roll)


# --- the sails ---------------------------------------------------------------------------------------------
#        name  foot x  half width  tip x  tip h  back x  back h  ribs
HALL = [('A1', -142, 62, -196, 98, -62, 66, 9),
        ('A2', -8, 90, 58, 179, -76, 62, 15),
        ('A3', 92, 72, 146, 136, 22, 66, 12),
        ('A4', 168, 52, 218, 92, 104, 58, 9)]
REST = [('R1', -18, 40, -62, 66, 22, 44, 7), ('R2', 36, 40, 84, 74, 22, 44, 7)]


def _centre(p, a, b, r):
    """Centre of the sphere of radius r through three points, on the inner and lower side."""
    p, a, b = (np.array(v, float) for v in (p, a, b))
    u, v = a - p, b - p
    n = np.cross(u, v)
    n2 = n @ n
    cc = p + ((v @ v) * np.cross(np.cross(u, v), u) + (u @ u) * np.cross(v, np.cross(u, v))) / (2 * n2)
    h = math.sqrt(max(0., r * r - (cc - p) @ (cc - p)))
    k = n / math.sqrt(n2)
    return min((cc + h * k, cc - h * k), key=lambda q: q[1] + .6 * q[2])


@functools.lru_cache(None)
def _half(spec, steps=13):
    """Ribs of the half sail on the side of positive y: array (rib, point, xyz), foot first. Foot at z = 0."""
    _, px, w, ax, ah, bx, bh, n = spec
    p, a, b = np.array((px, w, 0.)), np.array((ax, 0., ah)), np.array((bx, 0., bh))
    c = _centre(p, a, b, R)
    u = (p - c) / R
    tang = lambda q: (lambda d: d / np.linalg.norm(d))((q - c) / R - u * (((q - c) / R) @ u))
    ta, tb = tang(a), tang(b)
    ang = math.acos(cl(ta @ tb, -1, 1))
    ribs = []
    for k in np.linspace(0, 1, n + 1):
        d = (math.sin((1 - k) * ang) * ta + math.sin(k * ang) * tb) / math.sin(ang)
        A, B, D = R * u[1], R * d[1], -c[1]
        m, ph = math.hypot(A, B), math.atan2(B, A)
        th = [t for t in (ph + math.acos(cl(D / m, -1, 1)), ph - math.acos(cl(D / m, -1, 1))) if t > 1e-3]
        t1 = min(th)
        ts = np.linspace(0, t1, steps)
        ribs.append(c + R * (np.outer(np.cos(ts), u) + np.outer(np.sin(ts), d)))
    return np.array(ribs), c


HALLS = {'major': ((0, 92), 1., 2.), 'minor': ((-6, -96), .82, -3.), 'rest': ((-236, 150), 1., 10.)}


def put(pts, hall):
    """From the axis of one hall to the site."""
    (ox, oy), s, turn = HALLS[hall]
    t = math.radians(turn)
    q = np.asarray(pts, float) * s
    x, y = q[..., 0] * math.cos(t) - q[..., 1] * math.sin(t), q[..., 0] * math.sin(t) + q[..., 1] * math.cos(t)
    return np.stack([x + ox, y + oy, q[..., 2] + DECK], -1)


@functools.lru_cache(None)
def sail(hall, n, side, steps=13):
    spec = (HALL if hall != 'rest' else REST)[n]
    ribs, c = _half(spec, steps)
    flip = np.array((1, side, 1.))
    return put(ribs * flip, hall), put(c * flip, hall)


SUN = np.array((.35, -.62, .70))
SUN /= np.linalg.norm(SUN)


class Model:
    """Collects faces, then paints them from back to front on sheets of paper."""

    def __init__(self, cam, light=SUN, white=SNOW, shade='#b9a9c9', inside='#a58a86', warm=None):
        self.cam, self.light, self.white, self.shade, self.inside, self.warm = cam, np.array(light) / np.linalg.norm(light), white, shade, inside, warm
        self.faces = []

    def add(self, pts, colour, bias=0., edge=None, w=1.5, lines=None, a=1.):
        pts = np.asarray(pts, float)
        d = np.linalg.norm(pts.mean(0) - self.cam.e) + bias
        self.faces.append((d, pts, colour, edge, w, lines, a))

    def tone(self, normal, colour=None, dark=None):
        k = .5 + .5 * float(np.dot(normal, self.light))
        return mix_hex(dark or self.shade, colour or self.white, cl(k * 1.34 - .24) ** .9)

    def half(self, hall, n, side, ribs=1., tile=0., raw=None, lift=0., pleat=.10, a=1., shift=(0, 0, 0), part=1.):
        """One half sail. ribs: how much of the fan stands (counted from the back), part: how far up the newest rib has come. raw: colour of bare concrete."""
        g, c = sail(hall, n, side)
        g, c = g + np.array(shift), c + np.array(shift)
        m = len(g) - 1
        upto = ribs * m
        for i in range(m):
            k = m - 1 - i                                             # from the back to the front
            v = cl(upto - i)
            if v <= 0:
                break
            rows = len(g[0])
            top = max(2, int(round(rows * (v if v < 1 else 1))))
            A, B = g[k][:top], g[k + 1][:top]
            mid = (A[top // 2] + B[top // 2]) / 2
            nrm = (mid - c) / np.linalg.norm(mid - c)
            out = np.dot(nrm, self.cam.e - mid) > 0
            if out:
                t = self.tone(nrm, raw or self.white, None if not raw else mix_hex(raw, PLUM, .5))
                t = mix_hex(t, PLUM if i % 2 else SNOW, pleat * (1 if i % 2 else .6))
            else:
                t = mix_hex(self.inside, self.warm or PLUM, .10 + .35 * (i % 2) + (.25 if self.warm else 0))
            lines = None
            if tile and out:
                lines = (A, B, tile)
            self.add(np.concatenate([A, B[::-1]]), t, lines=lines, a=a)

    def glass(self, hall, n, tone='#4a3b46', lit=0., k=1.):
        """The wall of glass in the mouth of a sail, a little behind its front rib."""
        l, c = sail(hall, n, 1)
        r, _ = sail(hall, n, -1)
        spec = (HALL if hall != 'rest' else REST)[n]
        d = np.array((-10. if spec[3] > spec[1] else 10., 0, -3.)) * HALLS[hall][1]
        a, b = l[1] + d, r[1] + d
        foot = (a[0] + b[0]) / 2
        foot[2] = DECK
        if lit:
            tone = mix_hex(tone, '#ffc46a', lit)
        m = len(a)
        for j in range(m - 1):                                        # strips between the two ribs, so that depth sorting works
            self.add([a[j], a[j + 1], b[j + 1], b[j]], mix_hex(tone, NAVY if not lit else AMBER, .10 + .25 * (j % 2)), bias=3.)
        for q in np.linspace(-.8, .8, 7):
            top = a[-1] if abs(q) < .01 else (a if q > 0 else b)[int((1 - abs(q)) * (m - 1))]
            bot = mix(foot, (a if q > 0 else b)[0], abs(q))
            self.add([bot, top, top + (0, 1.2, 0), bot + (0, 1.2, 0)], mix_hex(tone, SNOW, .45), bias=1.)

    def side(self, hall, colour=None):
        """Side shells: they close the gaps between the big sails."""
        for s in (-1, 1):
            for i, j in ((0, 1), (1, 2), (2, 3)) if hall != 'rest' else ((0, 1),):
                a, ca = sail(hall, i, s)
                b, cb = sail(hall, j, s)
                if i == 0:                                             # the low saddle between the first two sails
                    pts = [a[-1][0], a[-1][6], a[-1][-1], b[-1][-1], b[-1][6], b[-1][0]]
                else:
                    pts = [a[1][0], a[2][3], a[3][5], b[-1][5], b[-1][3], b[-1][0]]
                nrm = np.array((0, s * .8, .6))
                self.add(pts, self.tone(nrm, mix_hex(colour or self.white, GREY, .18)), bias=6.)

    def box(self, x0, y0, x1, y1, z0, z1, tone=GRAN, top=None, bias=0., a=1.):
        ex, ey, ez = self.cam.e
        d = mix_hex(tone, PLUM, .34)
        if ex < x0:
            self.add([(x0, y0, z0), (x0, y1, z0), (x0, y1, z1), (x0, y0, z1)], d, bias, a=a)
        if ex > x1:
            self.add([(x1, y0, z0), (x1, y1, z0), (x1, y1, z1), (x1, y0, z1)], mix_hex(tone, PLUM, .20), bias, a=a)
        if ey < y0:
            self.add([(x0, y0, z0), (x1, y0, z0), (x1, y0, z1), (x0, y0, z1)], tone, bias, a=a)
        if ey > y1:
            self.add([(x0, y1, z0), (x1, y1, z0), (x1, y1, z1), (x0, y1, z1)], mix_hex(tone, PLUM, .26), bias, a=a)
        if ez > z1:
            self.add([(x0, y0, z1), (x1, y0, z1), (x1, y1, z1), (x0, y1, z1)], top or mix_hex(tone, CREAM, .42), bias, a=a)

    def paint(self, p, p2=None):
        """Draw everything collected, farthest first, with the pen of a screen sheet."""
        for _, pts, colour, edge, w, lines, a in sorted(self.faces, key=lambda q: -q[0]):
            q = self.cam.poly(pts)
            if len(q) < 3:
                continue
            p.poly(q, colour, a, edge=colour if a == 1 else None, ew=.8)        # closes the hair gaps between neighbours
            if lines:
                A, B, k = lines
                n = len(A)
                for j in range(1, n * 2 - 2):                                    # the chevrons of the tile lids
                    u = j / 2
                    i, v = int(u), u % 1
                    l, r = mix(A[i], A[min(i + 1, n - 1)], v), mix(B[i], B[min(i + 1, n - 1)], v)
                    low = max(0, u - .55)
                    i2, v2 = int(low), low % 1
                    m = (mix(A[i2], A[min(i2 + 1, n - 1)], v2) + mix(B[i2], B[min(i2 + 1, n - 1)], v2)) / 2
                    p.line([self.cam(l), self.cam(m), self.cam(r)], mix_hex(colour, '#b08a8a', .5), 1.3 * k, .55)
                p.line([self.cam(v) for v in A], mix_hex(colour, '#b08a8a', .55), 1.6 * k, .6)
        self.faces = []


PODIUM = [(-330, -196), (-330, 206), (-120, 206), (210, 190), (262, 150), (262, 34), (214, 8), (214, -20), (232, -60), (232, -140), (196, -182), (-120, -196)]


def podium(m, tone=GRAN, steps=True, z=DECK):
    """The granite base with the great steps towards the city."""
    pts = PODIUM
    c = np.mean(pts, 0)
    for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1]):
        nrm = np.array((y1 - y0, -(x1 - x0), 0.))
        if nrm[:2] @ (np.array(((x0 + x1) / 2, (y0 + y1) / 2)) - c) < 0:
            nrm = -nrm
        nrm /= np.linalg.norm(nrm)
        if nrm @ (m.cam.e - np.array((x0, y0, 20.))) <= 0:
            continue
        if steps and x0 == x1 == -330:
            n = 12
            for k in range(n):
                a, b = k / n, (k + 1) / n
                xa, xb = -330 - 84 * (1 - a), -330 - 84 * (1 - b)
                m.add([(xa, -196, z * a), (xa, 206, z * a), (xa, 206, z * b), (xa, -196, z * b)], mix_hex(tone, PLUM, .24), bias=900 - k)
                m.add([(xa, -196, z * b), (xa, 206, z * b), (xb, 206, z * b), (xb, -196, z * b)], mix_hex(tone, CREAM, .40), bias=899.5 - k)
            for y in (-196, 206):
                if (m.cam.e[1] - y) * (1 if y > 0 else -1) > 0:
                    m.add([(-330, y, 0), (-330, y, z), (-414, y, 0)], m.tone(np.array((0, 1. if y > 0 else -1., 0)), mix_hex(tone, CREAM, .12), mix_hex(tone, PLUM, .42)), bias=880)
            continue
        m.add([(x0, y0, 0), (x1, y1, 0), (x1, y1, z), (x0, y0, z)], m.tone(nrm, mix_hex(tone, CREAM, .12), mix_hex(tone, PLUM, .42)), bias=900)
        if abs(nrm[1]) > .5 or abs(nrm[0]) > .5:                                  # a long dark slot of windows
            m.add([(mix(x0, x1, .06), mix(y0, y1, .06), z * .50), (mix(x0, x1, .94), mix(y0, y1, .94), z * .50), (mix(x0, x1, .94), mix(y0, y1, .94), z * .72), (mix(x0, x1, .06), mix(y0, y1, .06), z * .72)],
                  mix_hex(tone, PLUM, .62), bias=898)
    if m.cam.e[2] > z:
        m.add([(x, y, z) for x, y in pts], mix_hex(tone, CREAM, .38), bias=897)


def whole(f, cam, k=1., tile=0., raw=None, glass=True, lit=0., lift=10, light=SUN, shade='#b9a9c9', halls=('minor', 'major', 'rest'), white=SNOW, base=True, ribs=None, extra=None, a=1., warm=None, soft=None):
    """The finished house (or k of every fan) on two sheets: base and sails. extra(model) may add faces."""
    if base:
        m = Model(cam, light, white, shade)
        podium(m)
        with sheet(f, lift, screen=True, dark=.4, a=a) as p:
            m.paint(p)
    order = sorted(halls, key=lambda h: -np.linalg.norm(np.array((*HALLS[h][0], 60.)) - cam.e))
    for h in order:
        m = Model(cam, light, white, shade, warm=warm)
        for n in range(4 if h != 'rest' else 2):
            v = ribs(h, n) if ribs else k
            for s in (-1, 1):
                if v > 0:
                    m.half(h, n, s, v, tile, raw)
            if glass and v >= 1:
                m.glass(h, n, lit=lit)
        if (ribs is None and k >= 1) or (ribs and ribs(h, 1) >= 1):
            m.side(h, raw)
        if extra:
            extra(m, h)
        with sheet(f, lift * 1.6, soft, screen=True, dark=.42, a=a) as p:
            m.paint(p)


def water(f, cam, near=TEAL, far=MINT, seed=3, n=90, tone=SNOW, a=.6, size=1.):
    """The harbour in perspective: flat paper with cut glints, from the horizon down."""
    y = cam.horizon
    if y > H:
        return
    y = max(-5, y)
    r = np.random.default_rng(seed)
    with sheet(f, 0, dark=0, screen=True, rim=0) as p:
        p.box(-5, y, W + 5, H + 5, p.shade(0, y, 0, H, [(0, far), (.18, mix_hex(far, near, .55)), (.6, near), (1, mix_hex(near, PLUM, .35))]))
        for b, d, e in r.random((n, 3)):
            v = d ** 1.8
            sy = mix(y + 5, H + 10, v)
            s = 150 * size * (.10 + .9 * v) * (.4 + e)
            x = (b * (W + 2 * s) + f.t * s * .16) % (W + 2 * s) - s
            q = .5 + .5 * math.sin(f.t * .9 + b * 20)
            p.poly([(x - s, sy), (x - s * .2, sy - s * .035 * (1 + q)), (x + s, sy), (x + s * .1, sy + s * .035 * (1 + q))], tone, a * (.25 + .6 * q))
