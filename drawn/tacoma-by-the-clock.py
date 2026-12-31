"""The Tacoma Narrows Bridge, told as a newspaper whose pictures move. Ink, paper, one red plate; the bridge of 1950 brings a green one.

Every picture is drawn in greys and pure red or green, then printed: halftone() turns it into dots of ink. The bridge itself is a small 3D model in feet:
X across the road, Y along it, Z above the water.
"""
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, W, Pen, cl, cloud_plate, col, eo, mix, ss
from kit.mind import curve, figure

ID = 'tacoma-by-the-clock'
STRUCTURE = 'Tacoma Narrows Bridge'
WORLD = 'Evening Extra'
TELLING = 'By the clock'
KIND = 'bridge'
COUNTRY = 'USA'
OPENING = 'clock time'
ENDING_KIND = 'still there today'
TOPIC = 'The collapse of the first Tacoma Narrows Bridge on November 7, 1940'
TITLE = 'This Bridge Danced for Four Months. Then It Twisted.'
ABOUT = ('On November 7, 1940, the four-month-old Tacoma Narrows Bridge in Washington State began to twist at 10:03 in the morning. By 11:10 its center span was gone. '
         'It was not simple resonance: the moving road and the air around it fed each other, which engineers call flutter. '
         'The bridge that opened in 1950 has deep open frames and gratings in the road that let the wind through.')
TAGS = ['Tacoma Narrows Bridge', 'Galloping Gertie', 'Bridge Collapse', 'Engineering', 'History']
SOURCES = [
    ('Minute by minute: 42 mph at 9:30, last cars, the professor filming, 10:03, 10:07 with 28 feet and five seconds, the editor crawling, 600 feet falling 195 feet at 11:02, over at 11:10', 'https://wsdot.wa.gov/tnbhistory/collapse.htm'),
    ('Solid girders of 8 feet instead of a frame of 25 feet; the twist fed itself; models of bridges are tested in wind tunnels since', 'https://wsdot.wa.gov/TNBhistory/bridges-failure.htm'),
    ('Opened July 1, 1940; 11 million dollars with 25-foot frames, 8 million with 8-foot girders; not simple resonance; 33-foot frames and wind grates in the new bridge', 'https://www.aps.org/apsnews/2016/11/collapse-of-tacoma-narrows-bridge'),
    ('The new bridge: October 14, 1950, frames 33 feet deep, four lanes', 'https://wsdot.wa.gov/tnbhistory/tale-of-three-bridges-1950.htm'),
    ('Open grating in the deck of 1950 lets the wind pass', 'https://www.historylink.org/file/7113'),
    ('The dog was the only casualty', 'https://www.livescience.com/technology/engineering/science-history-the-tacoma-narrows-bridge-collapses-forcing-a-complete-rethink-in-structural-engineering-nov-7-1940'),
    ('Deck 39 feet wide, span 2,800 feet; wind grates between the lanes of 1950; both bridges painted Narrows Green', 'https://en.wikipedia.org/wiki/Tacoma_Narrows_Bridge_(1950)'),
]
LINES = [
    ('*10:03* in the morning.|The road starts to *twist.*', 'Ten oh three in the morning. The road starts to twist.', .26),
    ('The *Tacoma Narrows Bridge,*|Washington State. *Four months* old.', None, .22),
    ('It has *bounced* since it opened.|People call it *Galloping Gertie.*', None, .26),
    ('The first plan had a steel frame|*25 feet* deep. *$11 million.*', 'The first plan had a steel frame twenty-five feet deep. Eleven million dollars.', .20),
    ('The one they built has solid sides,|only *8 feet.* *$8 million.*', 'The one they built has solid sides, only eight feet. Eight million.', .20),
    ('Slim. Pretty.|And for the wind, a *wall.*', None, .30),
    ('*9:30.* The wind blows *42 miles* an hour.|The *last cars* get across.', 'Nine thirty. The wind blows forty-two miles an hour. The last cars get across.', .20),
    ('A *professor* who studies the bounce|starts *filming.*', None, .26),
    ('*10:07.* One edge of the road|is *28 feet* above the other.', 'Ten oh seven. One edge of the road is twenty-eight feet above the other.', .14),
    ('Then it flips. Over and back,|every *five seconds.*', None, .24),
    ('A newspaper *editor* leaves his car|and crawls off on *hands and knees.*', None, .26),
    ('Now the bridge is feeding *itself.*|It tilts, the air *grabs* it,', None, .06),
    ('and the next tilt is *bigger.*', None, .30),
    ('*11:02.* *600 feet* of road break off|and fall *195 feet.*', 'Eleven oh two. Six hundred feet of road break off, and fall a hundred ninety-five feet.', .60),
    ("*11:10.* It's *over.*", "Eleven ten. It's over.", .40),
    ("Every *person* got off.|The dog in the editor's car *did not.*", None, .40),
    ('Since then, models of big bridges|go into a *wind tunnel* first.', None, .24),
    ('The new bridge opened in *1950.*|Its frames are *33 feet* deep.', 'The new bridge opened in nineteen fifty. Its frames are thirty-three feet deep.', .20),
    ('And the road has *openings,*|to let the wind *through.*', None, .30),
]
PACE = 1.0
TYPE = dict(family='Abril Fatface', edge='#ddd8cb')
CAPTION = dict(family='Abril Fatface', colour='#fbf7ea', strong='#ff6a50', plate=('#141210', .96), outline=0, shadow=False, size=68, y=1420)

PAPER, INK, RED, GREEN = '#ddd8cb', '#1b1a18', '#c8321f', '#4d8a6c'
R_, G_ = '#ff1408', '#3ce678'                              # paint for the red and the green plate
g = lambda v: (v, v, v)


# --- printing ------------------------------------------------------------------------------
@functools.lru_cache(16)
def screen(cell, angle):
    a = math.radians(angle)
    y, x = np.mgrid[0:H, 0:W].astype(np.float32) * (2 * math.pi / cell)
    v = np.cos(x * math.cos(a) + y * math.sin(a)) + np.cos(y * math.cos(a) - x * math.sin(a))
    return ((v * .235 + .5) * 255).astype(np.uint8)


@functools.lru_cache(None)
def sheet():
    """Newsprint: warm grey, fibres, the type of the other side shining through."""
    r = np.random.default_rng(40)
    n = sum(cv2.resize(r.normal(size=(H // k, W // k)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * v for k, v in ((1, 3.), (3, 3.), (14, 2.4), (180, 4.)))
    c = col(PAPER)
    return np.dstack([np.clip(c[k] * 255 + n, 0, 255) for k in (2, 1, 0)]).astype(np.uint8)


def ramp(ink):
    c = col(ink)
    return [np.clip(255 - np.arange(256) * (1 - c[k]), 0, 255).astype(np.uint8) for k in (2, 1, 0)]


INKS = {'k': ramp(INK), 'r': ramp(RED), 'g': ramp(GREEN)}


def stamp_ink(base, dots, name):
    return cv2.merge([cv2.multiply(b, cv2.LUT(dots, t), scale=1 / 255) for b, t in zip(cv2.split(base), INKS[name])])


def halftone(img, cell=9):
    """Separate a picture into plates and print it with dots."""
    b, gr, r = cv2.split(cv2.blur(img, (3, 3)))
    k = cv2.subtract(255, cv2.max(cv2.max(b, gr), r))
    gain = max(2.2, cell * .42)
    dots = lambda plate, angle: cv2.addWeighted(plate, gain * 1.06, screen(cell, angle), -gain, 118)
    out = stamp_ink(sheet(), dots(k, 45), 'k')
    for name, plate, angle in (('r', cv2.subtract(r, cv2.max(b, gr)), 75), ('g', cv2.convertScaleAbs(cv2.subtract(gr, cv2.max(b, r)), alpha=2.1), 15)):
        if plate.max() > 24:
            plate = np.roll(plate, (-3, 5), (0, 1))                                     # never quite in register
            out = stamp_ink(out, dots(plate, angle), name)
    return out


TEXT = ('The bridge opened on July 1, 1940. The road was thirty-nine feet wide and the main span twenty-eight hundred feet long. It moved from the first day. '
        'People called it Galloping Gertie. The water of the Narrows lay one hundred ninety-five feet below. The wind was strong early on November 7. ').split()


@functools.lru_cache(None)
def columns():
    """A tile of set type, as large as two screens."""
    w, h = 1600, 2400
    a = np.full((h, w, 4), 255, np.uint8)
    s = C.ImageSurface.create_for_data(memoryview(a.reshape(-1)), C.FORMAT_ARGB32, w, h, w * 4)
    c = C.Context(s)
    c.set_source_rgb(0, 0, 0)
    n = 0
    for k in range(5):
        x0, y = 14 + k * 320, 30
        while y < h:
            if (n * 7 + k * 5) % 61 == 60:                                               # a small headline now and then
                c.select_font_face('Abril Fatface')
                c.set_font_size(38)
                y += 26
                c.move_to(x0, y)
                c.show_text(('WIND RISING', 'THE NARROWS', 'NEW BRIDGE')[(n + k) % 3])
                y += 34
                n += 1
                continue
            c.select_font_face('Special Elite')
            c.set_font_size(21)
            line = ''
            while c.text_extents(line + ' ' + TEXT[n % len(TEXT)])[4] < 290:
                line += (' ' if line else '') + TEXT[n % len(TEXT)]
                n += 1
            c.move_to(x0, y)
            c.show_text(line)
            y += 27
        c.rectangle(x0 + 302, 0, 1.6, h)
        c.fill()
    s.flush()
    ink = 255 - a[:, :, 0]
    return cv2.addWeighted(ink, .84, ink, 0, 0)


# --- type on the finished print -------------------------------------------------------------------
def type_(c, text, x, y, size, tone=INK, family='Abril Fatface', align=.5, fit=None, turn=0., a=1.):
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.select_font_face(family)
    c.set_font_size(size)
    w = c.text_extents(text)[4]
    if fit and w > fit:
        c.set_font_size(size * fit / w)
        w = fit
    c.move_to(-w * align, 0)
    c.set_source_rgba(*col(tone, a))
    c.show_text(text)
    c.restore()
    return w


def note(f, text, x, y, size=54, k=1., tone='#fbf7ea', back=INK, turn=0., align=.5):
    """A printed label: white type on an ink block, in screen pixels."""
    if k <= 0 or f.clean:
        return
    def go(c):
        c.save()
        c.translate(x, y)
        c.rotate(math.radians(turn))
        c.select_font_face('Abril Fatface')
        c.set_font_size(size)
        w = c.text_extents(text)[4]
        q = eo(k)
        c.rectangle(-w * align - size * .3, -size * .92, (w + size * .6) * q, size * 1.28)
        c.set_source_rgba(*col(back))
        c.fill_preserve()
        c.clip()
        c.move_to(-w * align, 0)
        c.set_source_rgba(*col(tone))
        c.show_text(text)
        c.restore()
    f.over.append(go)


def clock(f, i, text, x=250, y=440):
    """The red rubber stamp with the time."""
    u = f.since(i, .02) if i else 9.
    if u < 0 or f.clean and i:
        return
    k = 1 + 1.6 * (1 - eo(u / .14)) if i else 1.
    def go(c):
        c.push_group()
        c.save()
        c.translate(x, y)
        c.rotate(math.radians(-7))
        c.scale(k, k)
        for w, r in ((9, 0), (3, 15)):
            c.rectangle(-190 + r, -92 + r, 380 - 2 * r, 184 - 2 * r)
            c.set_line_width(w)
            c.set_source_rgba(*col(RED))
            c.stroke()
        c.rectangle(-184, -86, 368, 172)
        c.set_source_rgba(*col(PAPER, .90))
        c.fill()
        c.rectangle(-175, -77, 350, 154)
        c.set_line_width(3)
        c.set_source_rgba(*col(RED))
        c.stroke()
        type_(c, text, 0, 28, 124, RED, 'Anton', fit=320)
        type_(c, 'A.M.  NOV 7 1940', 0, 62, 28, RED, 'Special Elite', fit=310)
        r = np.random.default_rng(len(text) + i)                                    # dry spots of the rubber
        c.set_operator(C.OPERATOR_DEST_OUT)
        for a, b, d in r.random((90, 3)):
            c.new_path()
            c.arc(-190 + 380 * a, -92 + 184 * b, 1 + 3.2 * d * d, 0, 7)
            c.set_source_rgba(0, 0, 0, .75)
            c.fill()
        c.restore()
        c.pop_group_to_source()
        c.paint_with_alpha(min(1, u / .05 + .2))
    f.over.append(go)


# --- drawing on the picture (grey paint, screen pixels, y down) --------------------------------------
class Shot:
    """What a picture needs to know: where its box is on the screen."""


@functools.lru_cache(4)
def wide_clouds(seed):
    a = cloud_plate(seed, 5)
    return np.hstack([a, a[:, ::-1]])                                                       # its own mirror: no seam when it drifts


def air(f, low, high, clouds=.5, speed=26, seed=3):
    """A stormy sky, from grey `high` at the top to `low` at the horizon."""
    n = np.roll(wide_clouds(seed), int(f.t * speed) + 300, 1)[:, :W]
    y = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    v = high + (low - high) * np.clip(y * 1.7, 0, 1) + clouds * (n - .52)
    f._bake()
    f.img = cv2.cvtColor((np.clip(v, 0, 1) * 255).astype(np.uint8), cv2.COLOR_GRAY2BGR)


def pen(f):
    return Pen(f.s.c)


def standing(p, x, y, h, **more):
    """kit.mind.figure for pixel space."""
    with p.at(x, y, 0, -1, sx=1):
        figure(p, 0, 0, h, **more)


COAT = dict(top=g(.22), legs=g(.12), skin=g(.80), hair=g(.10), coat=True, hat=g(.10))


def sea(p, y0, y1, t, dark=.30, step=26, x0=-80, x1=W + 80, amp=1.):
    """Waves that get larger towards us."""
    p.box(x0, y0, x1, y1 + 60, p.shade(0, y0, 0, y1, [(0, g(dark + .22)), (1, g(dark))]))
    y, n = y0 + 6, 0
    while y < y1 + 40:
        q = (y - y0) / max(1, y1 - y0)
        l = 40 + 190 * q
        a = (2.5 + 15 * q) * amp
        s = (t * (30 + 90 * q) + n * 67) % l
        for x in np.arange(x0 - l + s, x1, l):
            p.poly(curve([(x, y), (x + l * .32, y - a), (x + l * .62, y - a * .3), (x + l * .9, y + a * .2), (x + l * .5, y + a * .30)], 4), g(dark - .12))
            p.line([(x + l * .12, y - a * .62), (x + l * .32, y - a * 1.05), (x + l * .5, y - a * .72)], g(.96), 1.6 + 5 * q)
        y += 9 + step * (.3 + 1.7 * q)
        n += 1


def hills(p, y, x0, x1, tone=.34, seed=1, h=60):
    pts = [(x, y - h * (.55 + .3 * math.sin(x * .006 + seed) + .15 * math.sin(x * .017 + seed * 2))) for x in np.arange(x0, x1 + 20, 20)]
    p.poly([(x0, y + 4)] + pts + [(x1, y + 4)], g(tone))
    for n, (a, b) in enumerate(pts):                                                    # firs
        q = h * (.24 + .16 * ((n * 7) % 5) / 5)
        p.poly([(a - q * .3, b + 6), (a, b - q), (a + q * .3, b + 6)], g(tone - .06))


class Cam:
    """A plain camera without tilt: lines that stand stay upright. hy: the horizon, in pixels below the middle of the box."""

    def __init__(self, f, x, y, z, yaw, F, hy=0., hx=0.):
        self.o, self.F, self.h = (x, y, z), F, (hx, hy)
        self.c, self.s, self.b = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), f.box
        self.roll = 0.

    def __call__(self, X, Y, Z):
        a, b = X - self.o[0], Y - self.o[1]
        d = max(2., b * self.c + a * self.s)
        u = a * self.c - b * self.s
        bx, by, q = self.b
        x, y = self.h[0] + self.F * u / d, self.h[1] - self.F * (Z - self.o[2]) / d
        if self.roll:
            r = math.radians(self.roll)
            x, y = x * math.cos(r) - y * math.sin(r), x * math.sin(r) + y * math.cos(r)
        return bx + q * x, by + q * y

    def far(self, X, Y):
        return (Y - self.o[1]) * self.c + (X - self.o[0]) * self.s

    def size(self, X, Y):
        """Pixels per foot there."""
        return self.F * self.b[2] / max(2., self.far(X, Y))


def deck(p, cam, ys, twist, lift, base=195., half=19.5, deep=8., above=3.2, truss=False, road=.74, tint=None, cut=False, holes=False, lamps=0, cap=None):
    """The road with its two sides, drawn from far to near. twist and lift are functions of Y (degrees, feet)."""
    ys = sorted(ys, key=lambda y: -cam.far(0, y))
    def pt(Y, w, v):
        a = math.radians(twist(Y))
        return cam(w * math.cos(a) - v * math.sin(a), Y, base + lift(Y) + w * math.sin(a) + v * math.cos(a))
    area = lambda q: sum(a[0] * b[1] - b[0] * a[1] for a, b in zip(q, q[1:] + q[:1]))
    body = lambda v: tuple(v * k for k in (.30, 1.02, .55)) if tint else g(v)
    for a, b in zip(ys, ys[1:]):
        top = [pt(a, -half, 0), pt(a, half, 0), pt(b, half, 0), pt(b, -half, 0)]
        s = math.sin(math.radians(twist((a + b) / 2)))
        left = cam.o[0] < 0
        order = (half, -half) if left else (-half, half)
        def side(w):
            q = [pt(a, w, above), pt(b, w, above), pt(b, w, above - deep), pt(a, w, above - deep)]
            if not truss:
                p.poly(q, g(cl(.34 + .30 * s * (1 if w < 0 else -1))), edge=g(.10), ew=1.2)
                p.line([q[0], q[1]], g(.88), 2.4)
            else:
                n = max(1.4, cam.size(w, b) * .95)
                m0, m1 = q[0], q[3]
                m = tuple((u + v) / 2 for u, v in zip(q[2], q[3]))
                for l in ((q[0], q[1]), (q[3], q[2]), (q[0], q[3]), (q[1], q[2]), (q[0], m), (m, q[1])):
                    p.line(l, g(.06), n + 2.4)
                    p.line(l, body(.86), n)
        side(order[0])
        if area(top) > 0:                                                              # we look at the road
            p.poly(top, g(cl(road + .34 * s)), edge=g(cl(road + .34 * s - .10)), ew=1.2)
            if not holes:
                p.line([pt(a, 0, 0), pt(b, 0, 0)], g(.12), max(1.5, cam.size(0, b) * .55))
                for w in (-half + 5, half - 5):
                    p.line([pt(a, w, 0), pt(b, w, 0)], g(.30), max(1.2, cam.size(w, b) * .30))
            else:
                for w in (-half + 1, -half / 2, 0, half / 2, half - 1):
                    e = 1.25
                    p.poly([pt(a, w - e, 0), pt(a, w + e, 0), pt(b, w + e, 0), pt(b, w - e, 0)], g(.10))
                    m = [mix(a, b, .5)]
                    for y in [b] + m:
                        p.line([pt(y, w - e, 0), pt(y, w + e, 0)], g(.62), max(1., cam.size(w, y) * .22))
        else:
            low = [pt(a, -half, above - deep + 1), pt(a, half, above - deep + 1), pt(b, half, above - deep + 1), pt(b, -half, above - deep + 1)]
            p.poly(low, g(.20), edge=g(.05), ew=2)
            p.line([low[0], low[2]], g(.42), 2)
        side(order[1])
    if lamps:
        for y in ys[::lamps]:
            a, b, c = pt(y, -half + 2.4, 0), pt(y, -half + 2.4, 19), pt(y, -half + 8, 20)
            n = max(2., cam.size(0, y) * .42)
            p.line([a, b, c], g(.08), n)
            p.disc(*c, n * 1.3, g(1.), edge=g(.08), ew=n * .4)
    if cut:                                                                             # the cut end shows what is under the road
        y = ys[-1]
        for v0, v1, tone in ((0, -.9, .92), ):
            p.poly([pt(y, -half, v0), pt(y, half, v0), pt(y, half, v1), pt(y, -half, v1)], g(tone), edge=g(.05), ew=3)
        n = cam.size(0, y)
        for w in np.linspace(-half + 5, half - 5, 5):
            for l in ((pt(y, w - .8, -1), pt(y, w + .8, -1)), (pt(y, w, -1), pt(y, w, -3.0)), (pt(y, w - .8, -3), pt(y, w + .8, -3))):
                p.line(l, g(.08), n * .30)
        for v in (-3.2, -5.0):
            p.line([pt(y, -half, v), pt(y, half, v)], g(.12), n * .42)
        if truss:
            for l in ((pt(y, -half, above - deep), pt(y, half, above - deep)), (pt(y, -half, above - deep), pt(y, 0, -3.4)), (pt(y, 0, -3.4), pt(y, half, above - deep))):
                p.line(l, g(.06), n * .8)
                p.line(l, g(.80), n * .5)
        for w in (-half, half):
            p.line([pt(y, w, above), pt(y, w, above - deep)], R_, n * .9)
    return pt


def tower(p, cam, Y, lean=0., high=425., half=21., tint=None, heavy=1.):
    """Two slim legs and their crossbars."""
    n = cam.size(0, Y) * 7.5 * heavy
    at = lambda w, z: cam(w * (1 + .16 * (1 - z / high)), Y + lean * (z / high) ** 2, z)
    ink = tuple(v * .52 for v in (.35, 1.1, .6)) if tint else g(.27)
    for w in (half, -half) if cam.o[0] < 0 else (-half, half):
        x, y = at(w, -4)
        p.box(x - n * 1.4, y - n * .9, x + n * 1.4, y + n * .4, g(.70), edge=g(.08), ew=2)
        pts = [at(w, z) for z in np.linspace(0, high, 9)]
        p.line(pts, g(.05), n + 4, round_=False)
        p.line(pts, ink, n, round_=False)
        p.line([(a - n * .26, b) for a, b in pts], g(.92) if not tint else (.62, .95, .75), n * .22, round_=False)
    for z, q in ((high - 8, 1.), (high - 105, .8), (high - 195, .8), (110, 1.), (55, .8)):
        p.line([at(-half, z), at(half, z)], g(.05), n * q + 4)
        p.line([at(-half, z), at(half, z)], ink, n * q)
    if heavy > 1.1:
        for z0, z1 in ((55, 110), (230, 320), (320, 417)):
            for s in (-1, 1):
                p.line([at(-half * s, z0), at(half * s, z1)], ink, n * .4)


def cables(p, cam, y0, y1, base, high=425., half=19.5, sag=None, deck_at=None, step=60, gap=None, slack=0., wide=1.1, t=0.):
    """Main cables and hangers between two towers."""
    m, r = (y0 + y1) / 2, (y1 - y0) / 2
    low = base + 12 if sag is None else sag
    z = lambda y: low + (high - low) * ((y - m) / r) ** 2 + slack * 26 * math.sin((y - y0) / (y1 - y0) * math.pi * 5 + t * 3)
    for w in (half, -half) if cam.o[0] < 0 else (-half, half):
        if deck_at:
            for y in np.arange(y0 + step / 2, y1, step):
                if cam.far(w, y) < 8 or gap and gap[0] < y < gap[1]:
                    continue
                p.line([cam(w, y, z(y)), deck_at(y, w)], g(.10), max(1.2, cam.size(w, y) * .42))
        for a, b in zip(np.linspace(y0, y1, 61), np.linspace(y0, y1, 61)[1:]):
            if min(cam.far(w, a), cam.far(w, b)) > 6:
                p.line([cam(w, a, z(a)), cam(w, b, z(b))], g(.05), max(2.6, cam.size(w, (a + b) / 2) * wide))
    return z


def coupe(p, x, y, s, turn=0., tone=R_, front=False):
    """A car of the 1930s from behind or, with lamps, from the front; s is pixels per foot."""
    with p.at(x, y, turn, -s, sx=s):
        p.disc(0, .1, 3.6, g(.10), .5, squash=.12)
        for w in (-1, 1):
            p.box(w * 2.4 - .5, 0, w * 2.4 + .5, 2, g(.04), r=.3)
        p.poly(curve([(-3.1, .9), (-3.1, 2.4), (-2.4, 3.2), (-1.9, 5.0), (-1.2, 5.6), (1.2, 5.6), (1.9, 5.0), (2.4, 3.2), (3.1, 2.4), (3.1, .9)], 7), tone, edge=g(.04), ew=.22)
        p.poly(curve([(-1.4, 3.7), (-1.1, 4.9), (1.1, 4.9), (1.4, 3.7)], 5), g(.10), edge=g(.9), ew=.12)
        p.line([(-1.2, 4.0), (-.5, 4.8)], g(.85), .14)
        for w in (-1, 1):
            p.poly(curve([(w * 3.2, .8), (w * 3.3, 2.0), (w * 2.6, 2.7), (w * 1.8, 2.0), (w * 1.7, .8)], 6), tone, edge=g(.04), ew=.18)
            p.disc(w * 2.4, 2.15, .52 if front else .24, g(1.), edge=g(.04), ew=.14)
        if front:
            for u in np.linspace(-.6, .6, 5):
                p.line([(u, 1.2), (u, 3.0)], g(.92), .12)
        else:
            p.box(-.7, 1.5, .7, 2.1, g(.95), edge=g(.05), ew=.1)
        p.line([(-3.0, .95), (3.0, .95)], g(.92), .34)


def spray(p, x, y, n, t, wide, high, seed=1, tone=1., size=5.):
    """Something thrown up again and again from a point: foam, dust, crumbs."""
    r = np.random.default_rng(seed)
    for a, b, d in r.random((n, 3)):
        u = (a + t * (.7 + .6 * b)) % 1
        p.disc(x + (d - .5) * 2 * wide * u, y - high * (.4 + .6 * b) * 4 * u * (1 - u), size * (.4 + d) * (1 - .5 * u), g(tone))


# --- the pictures ----------------------------------------------------------------------------------------
def on_the_road(f, amp, period=3.4, cars=True, phase=0., gallop=0., z=14., coming=(), crumbs=True, F=2600., tone=.72):
    """From the middle of the span, looking at a tower: here the road barely moves, further out it turns over."""
    t = f.t
    bx, by, q = f.box
    air(f, .92, .36, .62)
    p = pen(f)
    cam = Cam(f, 0, 0, 195 + z, 0, F, -70)
    hor = by - 70 * q
    hills(p, hor + 6, bx - 560 * q, bx + 560 * q, .42, h=64 * q)
    sea(p, hor + 4, by + 800 * q, t, .34)
    swing = math.cos(2 * math.pi * (t + phase) / period)
    tw = lambda y: amp * swing * (math.sin(math.pi * cl((y - 26) / 400)) if y < 426 else -.55 * math.sin(math.pi * cl((y - 426) / 470)))
    up = lambda y: gallop * math.sin(y * .032 - t * 3.2) * cl((y - 26) / 60)
    tower(p, cam, 900, high=426)
    ys = np.concatenate([np.geomspace(33, 900, 46)])
    edge = lambda y, w: cam(w * math.cos(math.radians(tw(y))), y, 195 + up(y) + 3.2 + w * math.sin(math.radians(tw(y))))
    cables(p, cam, -900, 900, 195, 426, deck_at=edge, step=42, wide=1.0, sag=214)
    deck(p, cam, ys, tw, up, road=tone, lamps=6)
    for w in (-1, 1):                                                                     # the edges in red
        pts = [edge(y, w * 19.5) for y in np.geomspace(60, 640, 40)]
        p.line(pts, R_, 7 * q)
    if cars:
        y = 118.
        s = cam.size(0, y) * 1.5
        p_ = cam(3.4, y, 195 + up(y) + 3.4 * math.sin(math.radians(tw(y))))
        coupe(p, *p_, s, -tw(y))
    for y, w in sorted(coming, reverse=True):
        coupe(p, *cam(w, y, 195 + up(y)), cam.size(w, y) * 1.25, 0, R_ if w < 0 else g(.35), front=True)
    if crumbs:
        for n, (y, w) in enumerate(((52, -9), (47, 5), (60, 12), (43, -3))):               # concrete is coming loose
            x, yy = cam(w, y, 195)
            p.line(curve([(x - 90 * q, yy + 12), (x - 30 * q, yy - 8), (x + 24 * q, yy + 14), (x + 96 * q, yy - 4)], 5, False), g(.10), 5 * q)
            spray(p, x, yy, 9, t * 1.4 + n * .3, 60 * q, 46 * q, n + 1, .16, 8 * q)
    return cam


def s_twist(f):
    on_the_road(f, 44, 3.4)
    if f.i == 0:
        clock(f, 0, '10:03', 262, 452)


def s_whole(f):
    """The bridge, four months old, from the beach."""
    t, u = f.t, f.since(1)
    bx, by, q = f.box
    air(f, .98, .62, .42, 14, 5)
    p = pen(f)
    cam = Cam(f, -330 + 8 * u, -480 + 10 * u, 34, 20, 1130, 235)
    hor = by + 235 * q
    hills(p, hor + 4, bx - 560 * q, bx + 560 * q, .46, 4, 74 * q)
    sea(p, hor + 2, by + 560 * q, t, .46, amp=.7)
    still, up = (lambda y: 0.), (lambda y: 2.2 * math.sin(y * .0112 - t * 2.4))
    tower(p, cam, 2800)
    edge = lambda y, w: cam(w, y, 198 + up(y))
    cables(p, cam, 0, 2800, 195, deck_at=edge, step=80, wide=2.0)
    deck(p, cam, np.concatenate([np.linspace(-420, 0, 8), np.geomspace(20, 2800, 40)]), still, up)
    for w in (19.5, -19.5):
        p.line([cam(w, 0, 425), cam(w, -430, 200)], g(.05), 7 * q)
    tower(p, cam, 0)
    for n in range(4):                                                                     # traffic
        y = (n * 640 + t * 150) % 2500 + 60
        x, yy = cam(-12, y, 199 + up(y))
        p.disc(x, yy - 2, max(2.4, cam.size(0, y) * 4), R_, edge=g(.05), ew=1.5, squash=.6)
    p.poly([(bx - 540 * q, by + 540 * q)] + [(bx + x * q, by + (530 + 22 * math.sin(x * .011)) * q) for x in range(-540, 541, 30)] + [(bx + 540 * q, by + 900 * q), (bx - 540 * q, by + 900 * q)], g(.80))
    r = np.random.default_rng(3)
    for a, b, d in r.random((60, 3)):
        p.disc(bx + (a - .5) * 1080 * q, by + (560 + 240 * b) * q, (3 + 9 * d) * q, g(.50 + .2 * d), squash=.5)
    standing(p, bx - 330 * q, by + 760 * q, 330 * q, **COAT, arms=((58, 40), (-98, -104)))
    standing(p, bx - 190 * q, by + 768 * q, 210 * q, top=R_, legs=g(.2), skin=g(.8), hair=g(.1), dress=True, arms=((66, 60 + 10 * math.sin(t * 5)), (-90, -90)))
    note(f, 'OPENED JULY 1, 1940', bx + 150 * q, by - 660 * q, 50, f.k(1, 1.5, .3))


def s_gallop(f):
    """Cars on a road that behaves like the sea."""
    t = f.t
    bx, by, q = f.box
    air(f, .90, .55, .5, 40, 7)
    p = pen(f)
    cam = Cam(f, -34, -34, 236, 7, 1250, -210)
    hills(p, by - 204 * q, bx - 560 * q, bx + 560 * q, .50, 2, 60 * q)
    sea(p, by - 206 * q, by + 800 * q, t, .30, amp=1.2)
    wave = lambda y: 11 * math.sin(y * .026 - t * 4.2) * cl((y + 10) / 60)
    still = lambda y: 0.
    tower(p, cam, 1150)
    edge = lambda y, w: cam(w, y, 198 + wave(y))
    cables(p, cam, -1200, 1150, 195, deck_at=edge, step=42, wide=1.4, sag=222)
    deck(p, cam, np.concatenate([np.linspace(6, 300, 34), np.geomspace(312, 1150, 24)]), still, wave, road=.86)
    for n in range(5):
        y = 620 - (t * 95 + (4 - n) * 118) % 590
        w = -8
        slope = 11 * .026 * math.cos(y * .026 - t * 4.2)
        s = cam.size(w, y) * 1.7
        x, yy = cam(w, y, 195 + wave(y))
        hop = max(0, -math.sin(y * .026 - t * 4.2)) * 1.2 * s
        coupe(p, x, yy - hop, s, slope * 60, R_ if n % 2 == 0 else g(.30), front=True)
        if y < 330:                                                                         # hats fly
            v = (t * 1.3 + n * .4) % 1
            p.poly(curve([(x + 40 * v * s * .2 + a * s, yy - hop - (7 + 9 * v) * s + b * s) for a, b in ((-1.4, 0), (-.7, -.2), (-.6, -1.1), (.6, -1.1), (.7, -.2), (1.4, 0), (0, .3))], 4), g(.08))


def section(f):
    """Lines 3 to 5: a slice of the bridge. First the plan, then what was built, then the wind."""
    i, t = f.i, f.t
    bx, by, q = f.box
    f._bake()
    f.img = np.full((H, W, 3), 246, np.uint8)
    p = pen(f)
    for y in np.arange(by - 800 * q, by + 820 * q, 15 * q):                                    # an engraver's sky: ruled lines that swell
        p.line([(x, y + 4 * math.sin(x * .012 + y * .02)) for x in np.arange(bx - 520 * q, bx + 560 * q, 40)], g(.62), (1.4 + 3.4 * cl((by - 60 * q - y) / (900 * q))) * q)
    k = ss((f.since(4) + .15) / .55) if i >= 4 else 0.
    turn = cl(f.since(3) / 7.) if i < 5 else 1.
    cam = Cam(f, mix(-70, -60, turn), -74, 240, 35, 1640, -690)
    zero = lambda y: 0.
    shake = (lambda y: .8 * math.sin(t * 16 + y * .05)) if i == 5 else zero
    sea(p, by + 420 * q, by + 820 * q, t, .40, amp=.8)
    deep = mix(25, 8, k)
    for w in (19.5, -19.5):
        for y in np.arange(14, 420, 26):
            p.line([cam(w, y, 196), cam(w, y, 420)], g(.12), max(3, cam.size(w, y) * .42))
    deck(p, cam, np.linspace(4, 150, 9), zero, shake, truss=k < .5, deep=deep, cut=True, road=.88)
    for y, w, tone in ((62, 8, R_), (108, -9, g(.3))):
        coupe(p, *cam(w, y, 195 + shake(y)), cam.size(w, y) * 1.1, 0, tone)
    for y, w in ((26, -12), (22, -8.6)):
        s = cam.size(w, y)
        standing(p, *cam(w, y, 195 + shake(y)), 6.2 * s, **COAT)
    # height of the side, as a red measure
    a, b = cam(-19.5, 3, 198.2 + shake(3)), cam(-19.5, 3, 198.2 - deep + shake(3))
    x = a[0] - 64 * q
    if i < 5:
        for u, v in (((x, a[1]), (x, b[1])), ((x - 22 * q, a[1]), (x + 22 * q, a[1])), ((x - 22 * q, b[1]), (x + 22 * q, b[1]))):
            p.line([u, v], R_, 9 * q)
        note(f, '25 FT' if k < .5 else '8 FT', x + 4, b[1] + 92 * q, 62, f.k(3, .5, .25) if k < .5 else 1, back=RED)
    if i == 5:                                                                                   # the air has nowhere to go
        for n in range(8):
            y0 = 5 + 9.5 * n
            u = (t * 1.25 + n * .37) % 1
            q1 = cam(-21, y0, 196.5 - 3.4 * (n % 2))
            z = cam.size(-20, y0) / 14
            x = q1[0] - (1 - min(1, u * 1.6)) * 420 * z
            p.line([(x - 230 * z, q1[1] + 20 * z), (x - 34 * z, q1[1])], R_, 20 * z)
            p.poly([(x, q1[1]), (x - 52 * z, q1[1] - 36 * z), (x - 46 * z, q1[1] + 40 * z)], R_)
            k = cl((u - .5) / .4)
            if k > 0:
                cx, cy, rad = q1[0] + 30 * z, q1[1] - 118 * z, 62 * z
                p.line([(cx + rad * (1 - m / 26) * math.cos(2.2 + m * .5 - t * 7), cy + rad * (1 - m / 26) * math.sin(2.2 + m * .5 - t * 7)) for m in range(int(25 * k))] or [(cx, cy)], R_, 12 * z)


def s_wind(f):
    """9:30. The wind gauge spins, the last cars come off."""
    t, u = f.t, f.since(6)
    bx, by, q = f.box
    on_the_road(f, 0, gallop=3.4, cars=False, z=15, crumbs=False,
                coming=[(max(26, 330 - 96 * u), -8.5), (max(26, 520 - 105 * u), -8.5), (max(30, 760 - 110 * u), -8.5)], tone=.80)
    p = pen(f)
    x, y = bx + 300 * q, by - 480 * q                                                             # cup gauge
    p.line([(x, y), (x, by - 200 * q), (x + 240 * q, by - 160 * q)], g(.05), 20 * q)
    p.line([(x, y), (x, by - 200 * q)], g(.75), 7 * q)
    for k in range(4):
        a = t * 13 + k * math.pi / 2
        c, s = math.cos(a), math.sin(a)
        ex, ey = x + 170 * c * q, y + 44 * s * q
        p.line([(x, y), (ex, ey)], g(.05), 11 * q)
        p.disc(ex, ey, (46 + 10 * s) * q, g(.08))
        p.disc(ex + 12 * s * q, ey, (35 + 8 * s) * q, R_ if k == 0 else g(.82))
    p.disc(x, y, 22 * q, g(.9), edge=g(.05), ew=7 * q)
    lean = 13 + 3 * math.sin(t * 6)
    standing(p, bx + 330 * q, by + 780 * q, 430 * q, **{**COAT, 'hat': None}, lean=lean, face=-1, arms=((70, 118), (-60, -40)))
    v = cl((u - 1.2) / 1.6)
    hx, hy = bx + (248 - 860 * v) * q, by + (352 - 360 * math.sin(v * 2.4)) * q
    with p.at(hx, hy, -300 * v, q * 90):
        p.poly(curve([(-.5, .5), (-.42, -.36), (0, -.24), (.42, -.36), (.5, .5)], 6), g(.10))
        p.line([(-.95, .5), (.95, .5)], g(.10), .2)
        p.line([(-.48, .3), (.48, .3)], R_, .16)
    clock(f, 6, '9:30', 262, 452)


def s_film(f):
    """The professor and his camera; the film runs through the page."""
    t = f.t
    bx, by, q = f.box
    f._bake()
    f.img = np.full((H, W, 3), 22, np.uint8)
    p = pen(f)
    step, run = 640 * q, (t * 330 * q) % (640 * q)
    x0, x1 = bx - 250 * q, bx + 430 * q
    for n in range(-2, 3):
        y0 = by - 340 * q + n * step + run
        frame = math.floor((t * 330) / 640) - n
        with p.clip([(x0, y0), (x1, y0), (x1, y0 + step - 34 * q), (x0, y0 + step - 34 * q)]):
            box = f.box
            f.box = ((x0 + x1) / 2, y0 + step * .52, q * .62)
            cam = Cam(f, 0, 0, 209, 0, 2600, -70)
            p.box(x0, y0, x1, y0 + step, p.shade(0, y0, 0, y0 + step, [(0, g(.55)), (.5, g(.95))]))
            hills(p, f.box[1] - 40 * q, x0, x1, .45, 1, 44 * q)
            p.box(x0, f.box[1] - 42 * q, x1, y0 + step, g(.42))
            a = 34 * math.cos(frame * 1.25)
            tw = lambda y: a * (math.sin(math.pi * cl((y - 26) / 400)) if y < 426 else 0)
            tower(p, cam, 900, high=426)
            edge = lambda y, w: cam(w * math.cos(math.radians(tw(y))), y, 198 + w * math.sin(math.radians(tw(y))))
            cables(p, cam, -900, 900, 195, 426, deck_at=edge, step=60, wide=1.0, sag=214)
            deck(p, cam, np.geomspace(33, 900, 24), tw, lambda y: 0., road=.78)
            f.box = box
        p.poly([(x0, y0), (x1, y0), (x1, y0 + step - 34 * q), (x0, y0 + step - 34 * q)], None, edge=g(1.), ew=4 * q)
    for x in (x0 - 62 * q, x1 + 22 * q):                                                            # sprocket holes
        for y in np.arange(by - 860 * q + (run % (92 * q)), by + 860 * q, 92 * q):
            p.box(x, y, x + 40 * q, y + 54 * q, g(.96), r=9 * q)
    # the man, his tripod, the turning reel
    mx, my = bx - 300 * q, by + 800 * q
    p.poly([(bx - 560 * q, by + 700 * q), (bx + 560 * q, by + 650 * q), (bx + 560 * q, by + 900 * q), (bx - 560 * q, by + 900 * q)], g(.86))
    for w in (14, 0):
        tone = g(1.) if w else g(.10)
        for dx in (-120, 20, 150):
            p.line([(mx + 300 * q, my - 520 * q), (mx + (300 + dx) * q, my + 10 * q)], tone, (17 + w) * q)
        p.box(mx + 200 * q - w * q / 2, my - 660 * q - w * q / 2, mx + 400 * q + w * q / 2, my - 510 * q + w * q / 2, tone, r=12 * q)
        p.box(mx + 390 * q, my - 630 * q - w * q / 2, mx + 480 * q + w * q / 2, my - 560 * q + w * q / 2, tone, r=6 * q)
        for cx, r in ((250, 74), (356, 60)):
            p.disc(mx + cx * q, my - 712 * q, (r + w / 2) * q, tone)
    for cx, r in ((250, 74), (356, 60)):
        for k in range(5):
            a = t * 5 + k * 1.2566
            p.disc(mx + cx * q + r * .56 * math.cos(a) * q, my - 712 * q + r * .56 * math.sin(a) * q, r * .20 * q, g(.9))
        p.disc(mx + cx * q, my - 712 * q, r * .14 * q, R_)
    p.box(mx + 470 * q, my - 640 * q, mx + 494 * q, my - 550 * q, R_)
    standing(p, mx, my + 24 * q, 760 * q, **{**COAT, 'top': g(.70), 'legs': g(.46), 'hat': g(.84), 'hair': g(.5)}, lean=5 + 1.5 * math.sin(t * 4), arms=((22 + 7 * math.sin(t * 7), 30 + 14 * math.cos(t * 7)), (-60, -10)))


def s_tilt(f):
    """10:07. The road cut across, seen along the bridge."""
    i, t = f.i, f.t
    bx, by, q = f.box
    air(f, .88, .40, .6, 60, 9)
    p = pen(f)
    u = f.since(8)
    sea(p, by + 520 * q, by + 820 * q, t, .28, amp=1.5)
    if i == 8:
        a = mix(8, 45, ss((u - .1) / 1.2)) + 1.4 * math.sin(t * 5)
    else:
        a = 45 * math.cos(2 * math.pi * cl(f.since(9, .05) / 2.6, 0, 1.2))
    cx, cy, s = bx, by - 80 * q, 20.5 * q
    r = math.radians(a)
    pt = lambda w, v: (cx + (w * math.cos(r) - v * math.sin(r)) * s, cy - (w * math.sin(r) + v * math.cos(r)) * s)
    for n in range(7, 0, -1):                                                                          # the road behind, turning less and less
        k, b = .92 ** (n * 2.2), r * (1 - n / 8.)
        q0 = [(cx + math.cos(b) * w * s * k, cy - 30 * q * n - math.sin(b) * w * s * k) for w in (-19.5, 19.5)]
        p.line(q0, g(.30 + .07 * n), 30 * k * q)
        for e, w in zip(q0, (-1, 1)):
            p.line([(e[0] - math.sin(b) * 3 * s * k, e[1] - math.cos(b) * 3 * s * k), (e[0] + math.sin(b) * 5 * s * k, e[1] + math.cos(b) * 5 * s * k)], g(.10), 11 * k * q)
            p.line([e, (cx + w * 19.5 * s * k, by - 860 * q)], g(.16), 3.4 * k * q)
    for w in (-19.5, 19.5):                                                                              # hangers at the cut
        x, y = pt(w, 3.2)
        loose = (w * math.sin(r) > 0)
        top_ = (cx + w * s, by - 860 * q)
        m = ((x + top_[0]) / 2 + (60 * math.sin(t * 9) * q if loose else 0), (y + top_[1]) / 2)
        p.line(curve([(x, y), m, top_], 8, False), g(.04), 9 * q)
    p.poly([pt(-19.5, 0), pt(19.5, 0), pt(19.5, -1.1), pt(-19.5, -1.1)], g(.95), edge=g(.04), ew=5 * q)      # concrete
    for w in np.linspace(-14, 14, 5):
        for a0, b0 in ((pt(w - .8, -1.3), pt(w + .8, -1.3)), (pt(w, -1.3), pt(w, -3.2)), (pt(w - .8, -3.2), pt(w + .8, -3.2))):
            p.line([a0, b0], g(.06), 9 * q)
    for v in (-3.6, -5.0):
        p.line([pt(-19.5, v), pt(19.5, v)], g(.06), 12 * q)
    for w in (-19.5, 19.5):
        p.line([pt(w, 3.2), pt(w, -4.8)], g(.04), 26 * q)
        for v in (3.2, -4.8):
            p.line([pt(w - 1, v), pt(w + 1, v)], g(.04), 12 * q)
    slide = -9 * math.sin(r)
    coupe(p, *pt(slide, 0), s * 1.12, -math.degrees(r))
    for w in (-13.5,):
        p.line([pt(w, 0), pt(w, 13.5), pt(w + 4, 14.5)], g(.05), 11 * q)
        p.disc(*pt(w + 4, 14.2), 17 * q, g(1.), edge=g(.05), ew=5 * q)
    spray(p, *pt(19.5 if r > 0 else -19.5, -2), 16, t * 1.1, 90 * q, -260 * q, 3, .10, 13 * q)
    if i == 8:                                                                                             # how much is 28 feet
        k = f.k(8, 1.1, .4)
        lo, hi = pt(-19.5, 0)[1], pt(19.5, 0)[1]
        x = bx - 455 * q
        for u0, v0 in (((x, lo), (x, mix(lo, hi, k))), ((x - 26 * q, lo), (x + 26 * q, lo)), ((x - 26 * q, mix(lo, hi, k)), (x + 26 * q, mix(lo, hi, k)))):
            p.line([u0, v0], R_, 11 * q)
        p.line([(x, mix(lo, hi, k)), (pt(19.5, 0)[0] - 40 * q, mix(lo, hi, k))], R_, 4 * q, .9 * k, dash=[16 * q, 12 * q])
        note(f, '28 FT', x + 126 * q, (lo + hi) / 2 - 130 * q, 82, f.k(8, 1.3, .25), back=RED)
        clock(f, 8, '10:07', 262, 452)
    else:
        n = f.since(9, .05) / 2.6                                                                           # a stopwatch: one round is five seconds
        wx, wy, wr = bx + 330 * q, by - 540 * q, 128 * q
        p.disc(wx, wy, wr * 1.16, g(.05))
        p.disc(wx, wy, wr, g(1.))
        p.box(wx - 20 * q, wy - wr * 1.45, wx + 20 * q, wy - wr * 1.1, g(.05))
        a1 = 2 * math.pi * cl(n)
        p.poly([(wx, wy)] + [(wx + wr * .86 * math.sin(v), wy - wr * .86 * math.cos(v)) for v in np.linspace(0, a1, 30)], R_)
        for k in range(5):
            v = 2 * math.pi * k / 5
            p.line([(wx + wr * .76 * math.sin(v), wy - wr * .76 * math.cos(v)), (wx + wr * .96 * math.sin(v), wy - wr * .96 * math.cos(v))], g(.05), 9 * q)
        p.line([(wx, wy), (wx + wr * .86 * math.sin(a1), wy - wr * .86 * math.cos(a1))], g(.05), 10 * q)
        note(f, '5 SECONDS', wx, wy + 206 * q, 50, 1)


def s_crawl(f):
    """The editor on hands and knees; the whole picture leans."""
    t, u = f.t, f.since(10)
    bx, by, q = f.box
    air(f, .86, .42, .6, 70, 11)
    p = pen(f)
    lean = 15 * math.cos(2 * math.pi * (t - f.q[10][0]) / 3.6)
    sea(p, by + 250 * q, by + 860 * q, t, .30, amp=1.4)
    hills(p, by + 254 * q, bx - 560 * q, bx + 560 * q, .5, 5, 50 * q)
    p.c.save()
    p.c.translate(bx, by - 20 * q)
    p.c.rotate(math.radians(-lean))
    p.c.scale(q, q)
    go = 70 * u
    for x in np.arange(-900 - (go * 1.0) % 210, 900, 210):                                             # hangers
        p.line([(x, 60), (x, -1300)], g(.08), 9)
    p.box(-900, -150, 900, 60, p.shade(0, -150, 0, 60, [(0, g(.60)), (1, g(.30))]), edge=g(.05), ew=5)       # far girder, inside
    for x in np.arange(-900 - go % 105, 900, 105):
        p.line([(x, -148), (x, 58)], g(.14), 5)
    p.line([(-900, -152), (900, -152)], g(.98), 9)
    p.poly([(-900, 60), (900, 60), (900, 250), (-900, 250)], p.shade(0, 60, 0, 250, [(0, g(.66)), (1, g(.92))]))   # road
    for x in np.arange(-900 - go % 300, 1000, 300):
        p.line([(x, 158), (x + 170, 158)], g(.15), 10)
        p.line(curve([(x + 210, 62), (x + 190, 110), (x + 236, 150), (x + 205, 248)], 5, False), g(.08), 6)
    p.box(-900, 250, 900, 520, g(.24), edge=g(.05), ew=6)                                                         # near girder
    for x in np.arange(-900 - go % 105, 900, 105):
        p.line([(x, 256), (x, 516)], g(.10), 6)
        for y in (268, 502):
            p.disc(x + 50, y, 5, g(.8))
    p.line([(-900, 250), (900, 250)], R_, 12)
    x = -420 - 60 * u + 70 * math.sin(math.radians(lean)) * 3                                                      # the car he left, door open
    with p.at(x, 132, 0, 1):
        p.disc(0, 6, 240, g(.10), .45, squash=.10)
        p.poly(curve([(-250, -30), (-240, -92), (-150, -112), (-96, -186), (50, -190), (112, -112), (214, -96), (240, -34), (150, -14), (-160, -14)], 7), R_, edge=g(.04), ew=8)
        p.poly(curve([(-82, -116), (-60, -168), (-8, -170), (-8, -116)], 5), g(.10))
        p.poly(curve([(14, -170), (44, -168), (84, -116), (14, -116)], 5), g(.10))
        p.poly([(14, -112), (90, -104), (120, -10), (20, -14)], g(.12))
        for w in (-158, 152):
            p.disc(w, -14, 46, g(.05))
            p.disc(w, -14, 19, g(.9))
    lamp = 560 - 260 * u                                                                                             # a lamp post snaps
    snap = 70 * ss((u - 1.1) / .5)
    with p.at(lamp, 60, snap):
        p.line([(0, 0), (0, -520), (-70, -556)], g(.05), 17)
        p.disc(-74, -548, 24, g(1.), edge=g(.05), ew=6)
    # the man: coat, tie, no hat
    s, k = 1.55, math.sin(t * 9)
    with p.at(130 + 26 * u, 176, 0, s):
        tone, dark = g(.16), g(.07)
        p.disc(10, 4, 130, g(.10), .4, squash=.12)
        for wide_, c in ((13, True), (0, False)):
            cc = lambda v: g(1.) if c else v
            p.line([(-70, -62), (-62 + 18 * k, -8), (-112 + 14 * k, -2)], cc(dark), 27 + wide_)                      # legs
            p.line([(-66, -62), (-50 - 18 * k, -8), (-104 - 14 * k, -2)], cc(g(.24)), 27 + wide_)
            p.line([(44, -80), (62 - 16 * k, -42), (76 - 20 * k, -2)], cc(dark), 19 + wide_)
            p.poly(curve([(-92, -52), (-84, -88), (-20, -104), (44, -104), (62, -84), (40, -62), (-40, -50)], 7), cc(tone), edge=cc(tone), ew=1 + wide_)
            p.line([(46, -82), (74 + 18 * k, -42), (92 + 20 * k, -2)], cc(g(.24)), 19 + wide_)
            p.disc(88, -112, 24 + wide_ / 2, cc(g(.82)))
        p.poly(curve([(66, -112), (72, -138), (98, -140), (108, -122), (90, -124), (76, -104)], 6), g(.06))
        p.poly([(62, -86), (74, -78), (66 + 6 * k, -38), (56 + 6 * k, -44)], R_)
        p.poly(curve([(-60, -96), (-120 - 10 * k, -120), (-150, -96 - 12 * k), (-90, -70)], 6), tone)
        for h in ((92 + 20 * k, -4), (76 - 20 * k, -4)):
            p.disc(*h, 10, g(.82))
    p.c.restore()
    spray(p, bx + 60 * q, by + 640 * q, 18, t, 420 * q, 190 * q, 5, 1., 10 * q)


def s_feeds(f):
    """Lines 11 and 12: a printed diagram. Tilt, vortex, more tilt."""
    i, t = f.i, f.t
    bx, by, q = f.box
    f._bake()
    f.img = np.full((H, W, 3), 250, np.uint8)
    p = pen(f)
    u = f.since(11)
    grow = mix(9, 24, cl(u / 3.2)) if i == 11 else mix(24, 47, ss(f.since(12) / 1.1))
    w0 = 2 * math.pi / 1.7
    a = grow * math.sin(w0 * u + .5)
    r = math.radians(a)
    cx, cy, s = bx + 10 * q, by - 90 * q, 19 * q
    for n in range(19):                                                                                     # air: ruled lines that bend around the road
        y0 = by + (-760 + 80 * n) * q
        d = (y0 - cy) / q
        pts = []
        for x in np.arange(-560, 561, 28):
            k = math.exp(-(x / 330) ** 2) * math.exp(-abs(d) / 260)
            wake = math.exp(-abs(d) / 230) * cl((x - 60) / 300) * 46 * math.sin(x * .021 - t * 9 + d * .01)
            pts.append((bx + x * q, y0 + (150 * k * (1 if d > 0 else -1) + wake) * q))
        p.line(curve(pts, 4, False), g(.55), 5 * q)
        v = (t * .5 + n * .29) % 1
        m = pts[int(v * (len(pts) - 1))]
        p.disc(*m, 9 * q, g(.15))
    pt = lambda w, v: (cx + (w * math.cos(r) - v * math.sin(r)) * s, cy - (w * math.sin(r) + v * math.cos(r)) * s)
    for n in range(4):                                                                                       # rolls of air, born at the edge, riding across
        v = (u / .85 + n * .5) / 2 % 1
        side = 1 if n % 2 else -1
        x, y = pt(-17 + 44 * v, side * (5 + 5.0 * v))
        rad = (30 + 74 * min(1, v * 1.6) * (.6 + grow / 50)) * q
        k = min(1, v * 6) * (1 - cl((v - .8) / .2))
        spin = side * t * 9
        p.disc(x, y, rad * 1.06, g(.99), .9 * k)
        p.line([(x + rad * (1 - m / 26) * math.cos(spin + side * m * .5), y + rad * (1 - m / 26) * math.sin(spin + side * m * .5)) for m in range(25)], R_, 10 * q, k)
    p.poly([pt(-19.5, 0), pt(19.5, 0), pt(19.5, -1.3), pt(-19.5, -1.3)], g(.80), edge=g(.04), ew=6 * q)
    p.line([pt(-19.5, -4.2), pt(19.5, -4.2)], g(.05), 13 * q)
    for w in np.linspace(-14, 14, 5):
        p.line([pt(w, -1.3), pt(w, -4.2)], g(.05), 9 * q)
    for w in (-19.5, 19.5):
        p.line([pt(w, 3.4), pt(w, -5)], g(.03), 28 * q)
    for s_ in (-1, 1):                                                                                       # which way it is pushed
        m = [(cx + 23.6 * s * s_ * math.cos(v), cy - 23.6 * s * math.sin(v) * s_) for v in np.linspace(r, r + math.radians(24 + grow * .4) * (1 if math.cos(w0 * u + .5) > 0 else -1), 12)]
        p.line(m, R_, 20 * q)
        (x0, y0), (x1, y1) = m[-3], m[-1]
        an = math.atan2(y1 - y0, x1 - x0)
        p.poly([(x1 + 46 * q * math.cos(an), y1 + 46 * q * math.sin(an))] + [(x1 + 36 * q * math.cos(an + e), y1 + 36 * q * math.sin(an + e)) for e in (1.9, -1.9)], R_)
    # lower part: the trace of the swing, larger every time
    base, x0, x1 = by + 640 * q, bx - 450 * q, bx + 450 * q
    p.box(bx - 480 * q, by + 505 * q, bx + 480 * q, by + 772 * q, g(1.), edge=g(.05), ew=6 * q)
    p.line([(x0, base), (x1, base)], g(.5), 3 * q)
    trace = [(mix(x0, x1, v / 5.2), base - 116 * q * (mix(9, 24, cl(v / 3.2)) if v < 3.3 else mix(24, 47, cl((v - 3.3) / 1.5))) / 47 * math.sin(w0 * v + .5)) for v in np.arange(0, min(5.2, max(.05, u)), .03)]
    if len(trace) > 1:
        p.line(trace, R_, 12 * q)
        p.disc(*trace[-1], 17 * q, g(.05))
    note(f, 'WIND', bx - 385 * q, by - 640 * q, 56, 1)


def falling(f, v):
    """600 feet of road, broken loose at v = 0. Returns height and turn."""
    return 195 - min(203., 125 * v * v), 150 * ss(v / 1.4)


CAM13 = dict(x=-300, y=330, z=30, yaw=32, F=1120, hy=170)


def broken(f, p, cam, gone, lean, t, span=(0, 2800)):
    """What is left of the bridge once a stretch of road is missing."""
    still, up = (lambda y: 0.), (lambda y: 1.2 * math.sin(y * .01 - t * 5))
    tower(p, cam, 2800, lean)
    if gone[1] < 2790:
        deck(p, cam, np.geomspace(gone[1], 2800, 14), still, up)
    edge = lambda y, w: cam(w, y, 198 + (0 if not gone[0] < y < gone[1] else 120 + 30 * math.sin(y + t * 4)))
    cables(p, cam, 0, 2800, 195, deck_at=edge, step=70, wide=2.0, slack=.5, t=t, sag=230)


def s_fall(f):
    """11:02."""
    t, u = f.t, f.since(13)
    bx, by, q = f.box
    air(f, .60, .20, .6, 80, 13)
    p = pen(f)
    v = u - 2.05                                                                                             # it hangs, then goes
    cam = Cam(f, **CAM13)
    hor = by + 170 * q
    hills(p, hor + 4, bx - 560 * q, bx + 560 * q, .44, 4, 70 * q)
    sea(p, hor + 2, by + 1000 * q, t, .26, amp=1.6)
    gone = (480, 1080)
    broken(f, p, cam, gone, 0, t)
    wob = 26 * math.sin(t * 6) * (v < 0)
    if v < 1.5:
        z, turn = falling(f, max(0, v))
        if z > -8:
            deck(p, cam, np.linspace(gone[0] + 6, gone[1] - 6, 10), lambda y: wob * math.sin((y - gone[0]) / 600 * math.pi) + turn, lambda y: 0., base=z)
    deck(p, cam, np.linspace(300, gone[0], 7), lambda y: wob * cl((y - 300) / 180) * .5, lambda y: 2 * math.sin(t * 9))
    hit = v - 1.22                                                                                              # splash
    if hit > 0:
        r = np.random.default_rng(8)
        rise = 26 * math.sin(math.pi * cl(hit / 2.2) ** .5)
        p.poly([cam(0, y, -4) for y in (gone[1], gone[0])] + [cam(0, y, rise * (.7 + .3 * math.sin(y * .05 + t * 6))) for y in np.linspace(gone[0], gone[1], 40)], g(1.))
        for a, b, d in r.random((360, 3)):
            y = mix(gone[0], gone[1], a)
            k = cl(hit * (.42 + .3 * b), 0, 1.25)
            z = 135 * (.25 + .75 * a ** .3 * d) * 3.0 * k * (1.25 - k)
            x_, y_ = cam((b - .5) * 150 * k + 6, y, max(-3, z))
            p.disc(x_, y_, cam.size(0, y) * (3 + 12 * d) * (1 - .45 * k), g(1. if d > .3 else .82), edge=g(.30) if d > .8 else None, ew=2)
    if v > -.1:                                                                                                    # crumbs of concrete
        r = np.random.default_rng(9)
        for a, b, d in r.random((60, 3)):
            z = 190 - 90 * max(0, v + b * .4) ** 2
            if z > 0:
                p.disc(*cam(-22 + 30 * (b - .5), mix(gone[0], gone[1], a), z), cam.size(0, 700) * (1 + 3 * d), g(.10))
    p.poly(curve([(bx + (330 + 40 * math.sin(t)) * q + a * q, by + 700 * q + b * q + 8 * math.sin(t * 3) * q) for a, b in ((-150, 0), (-120, 46), (120, 46), (160, -8))], 5), g(.95), edge=g(.05), ew=5 * q)      # the Coast Guard boat gets away
    p.box(bx + 270 * q, by + 640 * q, bx + 380 * q, by + 700 * q, g(1.), edge=g(.05), ew=5 * q)
    p.line([(bx + 330 * q, by + 640 * q), (bx + 330 * q, by + 540 * q)], g(.05), 7 * q)
    p.poly([(bx + 330 * q, by + 540 * q), (bx + 270 * q, by + 556 * q), (bx + 330 * q, by + 576 * q)], R_)
    clock(f, 13, '11:02', 270, 260)
    if f.k(13, .7, .2) > 0:
        note(f, '600 FEET', 760, 250, 100, f.k(13, .7, .25), back=RED, turn=-3)
    if f.k(13, 3.1, .2) > 0:
        note(f, '195 FT DOWN', 760, 370, 66, f.k(13, 3.1, .25), turn=-3)


def s_over(f):
    """11:10. Quiet water, two towers, nothing between them."""
    t, u = f.t, f.since(14)
    bx, by, q = f.box
    air(f, .96, .62, .4, 18, 15)
    p = pen(f)
    cam = Cam(f, -205 - 5 * u, 150, 30, 14, 1150, 170)
    hor = by + 170 * q
    hills(p, hor + 4, bx - 560 * q, bx + 560 * q, .56, 4, 70 * q)
    sea(p, hor + 2, by + 1000 * q, t, .46, amp=.6)
    broken(f, p, cam, (330, 2795), 60, t * .4)
    deck(p, cam, np.linspace(176, 340, 8), lambda y: 0., lambda y: -60 * cl((y - 200) / 140) ** 2)
    for n in range(4):                                                                                          # rings on the water
        k = (u * .5 + n / 4) % 1
        x, y = cam(0, 620, 0)
        p.disc(x, y + 30 * q, 330 * k * q, None, 1 - k, edge=g(1.), ew=6 * q, squash=.20)
    r = np.random.default_rng(5)
    for a, b, d in r.random((16, 3)):
        p.poly([(bx + (a - .5) * 900 * q + c * (20 + 34 * d) * q, by + (420 + 330 * b) * q + e * 9 * q + 6 * math.sin(t * 2 + a * 9)) for c, e in ((-1, 0), (.4, -1), (1, .5), (-.3, 1))], g(.14))
    clock(f, 14, '11:10', 262, 452)


def s_shore(f):
    """The ones who got off, from behind. One of them holds a lead."""
    t, u = f.t, f.since(15)
    bx, by, q = f.box
    air(f, 1.0, .72, .32, 12, 17)
    p = pen(f)
    cam = Cam(f, -240, -330, 150, 17, 1000, 120)
    hills(p, by + 124 * q, bx - 560 * q, bx + 560 * q, .66, 6, 60 * q)
    sea(p, by + 122 * q, by + 700 * q, t, .56, amp=.45)
    broken(f, p, cam, (120, 2795), 60, t * .3)
    deck(p, cam, np.linspace(-280, 110, 8), lambda y: 0., lambda y: -40 * cl(y / 110) ** 2)
    tower(p, cam, 0, lean=-26)
    p.box(bx - 560 * q, by + 560 * q, bx + 560 * q, by + 900 * q, g(.86))
    for x in np.arange(bx - 540 * q, bx + 560 * q, 180 * q):                                                       # railing
        p.line([(x, by + 610 * q), (x, by + 400 * q)], g(.10), 15 * q)
    p.line([(bx - 560 * q, by + 410 * q), (bx + 560 * q, by + 410 * q)], g(.10), 19 * q)
    p.line([(bx - 560 * q, by + 505 * q), (bx + 560 * q, by + 505 * q)], g(.10), 12 * q)
    s = 1 + .02 * u
    for x, h, tone, hat, dress in ((-400, 720, .30, .12, False), (-232, 650, .46, None, True), (436, 700, .26, .10, False)):
        standing(p, bx + x * q, by + 800 * q, h * q * s, top=g(tone), legs=g(.12), skin=g(.80), hair=g(.12), coat=not dress, dress=dress, hat=g(hat) if hat else None, face=-1 if x > 0 else 1, arms=((-84, -80), (-96, -100)))
    x = bx + 22 * q
    standing(p, x, by + 812 * q, 800 * q * s, **{**COAT, 'hat': None}, arms=((-74, -40), (-98, -104)))
    hx, hy = x + 213 * q, by + 398 * q                                                                               # the empty lead
    drop = [(hx, hy), (hx + 26 * q, hy + 150 * q), (hx + 8 * q + 6 * math.sin(t * 2) * q, hy + 290 * q)]
    p.line(curve(drop, 9, False), R_, 11 * q)
    p.disc(drop[-1][0], drop[-1][1] + 34 * q, 34 * q, None, edge=R_, ew=12 * q, squash=.72)
    p.disc(drop[-1][0], drop[-1][1] + 62 * q, 9 * q, g(1.), edge=g(.05), ew=4 * q)


def s_tunnel(f):
    """A wooden wind tunnel, opened on our side."""
    t = f.t
    bx, by, q = f.box
    f._bake()
    f.img = np.full((H, W, 3), 214, np.uint8)
    p = pen(f)
    for x in np.arange(bx - 560 * q, bx + 560 * q, 70 * q):                                                              # laboratory wall
        p.line([(x, by - 860 * q), (x, by + 460 * q)], g(.70), 4 * q)
    for x in (-330, 90):
        p.box(bx + x * q, by - 740 * q, bx + (x + 270) * q, by - 490 * q, g(1.), edge=g(.12), ew=12 * q)
        p.line([(bx + (x + 135) * q, by - 740 * q), (bx + (x + 135) * q, by - 490 * q)], g(.12), 8 * q)
        p.line([(bx + x * q, by - 615 * q), (bx + (x + 270) * q, by - 615 * q)], g(.12), 8 * q)
    p.box(bx - 560 * q, by + 460 * q, bx + 560 * q, by + 900 * q, p.shade(0, by + 460 * q, 0, by + 860 * q, [(0, g(.52)), (1, g(.78))]))
    Y = lambda v: by + v * q
    X = lambda v: bx + v * q
    p.poly([(X(-540), Y(-430)), (X(-300), Y(-330)), (X(560), Y(-330)), (X(560), Y(280)), (X(-300), Y(280)), (X(-540), Y(380))], g(.16), edge=g(.04), ew=10 * q)
    p.poly([(X(-540), Y(-390)), (X(-290), Y(-290)), (X(560), Y(-290)), (X(560), Y(240)), (X(-290), Y(240)), (X(-540), Y(340))], p.shade(X(-540), 0, X(560), 0, [(0, g(.40)), (.5, g(.97)), (1, g(.82))]))
    for x in np.arange(-270, 560, 118):                                                                                      # ribs of the tunnel
        for y0, y1 in ((-330, -290), (240, 280)):
            p.box(X(x), Y(y0), X(x + 26), Y(y1), g(.62), edge=g(.05), ew=4 * q)
    for k in range(6):                                                                                                        # propeller
        a = t * 17 + k * math.pi / 3
        w = 300 * math.sin(a)
        p.poly([(X(-436), Y(-25)), (X(-470 + 20 * math.cos(a)), Y(-25 + w)), (X(-405 + 20 * math.cos(a)), Y(-25 + w * .96))], g(.10 + .2 * (math.cos(a) > 0)))
    p.disc(X(-436), Y(-25), 46 * q, R_, edge=g(.04), ew=7 * q)
    twist = 7 * math.sin(t * 5)
    for n in range(9):                                                                                                         # smoke threads over the model
        y0 = -250 + 58 * n
        pts = []
        for x in np.arange(-300, 570, 30):
            k = math.exp(-((x - 120) / 190) ** 2)
            pts.append((X(x), Y(y0 + 74 * k * (1 if y0 > -25 else -1) * math.exp(-abs(y0 + 25) / 150) + 13 * cl((x - 240) / 200) * math.sin(x * .03 - t * 11 + n))))
        p.line(curve(pts, 4, False), g(.35), 5 * q)
        v = (t * .9 + n * .23) % 1
        m = int(v * 26)
        p.line(pts[m:m + 3], R_, 9 * q)
    with p.at(X(120), Y(-25), twist):                                                                                           # the model: road, open frame, springs
        for w in (-175, 175):
            zig = [(w + (13 if m % 2 else -13), -250 + 20 * m) for m in range(1, 12)]
            p.line([(w, -262)] + zig + [(w, -10)], g(.10), 6)
            p.line([(w, 60)] + [(a, -b + 30) for a, b in zig[::-1]] + [(w, 262)], g(.10), 6)
        p.box(-200, -28, 200, -8, g(.92), edge=g(.04), ew=6)
        for x in range(-180, 180, 60):
            p.line([(x, -8), (x + 30, 62), (x + 60, -8)], g(.06), 9)
        p.box(-200, 58, 200, 72, g(.30), edge=g(.04), ew=5)
    standing(p, X(-250), Y(790), 420 * q, **{**COAT, 'hat': None, 'top': g(.96)}, arms=((18, 40 + 5 * math.sin(t * 3)), (-70, -20)))
    standing(p, X(300), Y(796), 405 * q, **{**COAT, 'hat': None, 'top': g(.34)}, face=-1, arms=((34 + 6 * math.sin(t * 4), 60), (-96, -100)))
    p.poly([(X(-60), Y(470)), (X(40), Y(450)), (X(52), Y(560)), (X(-48), Y(580))], g(1.), edge=g(.05), ew=5 * q)
    for n in range(4):
        p.line([(X(-40 + 3 * n), Y(490 + 20 * n)), (X(24 + 3 * n), Y(478 + 20 * n))], g(.3), 4 * q)


def new_bridge(f):
    """1950, now with a second colour."""
    t, u = f.t, f.since(17)
    bx, by, q = f.box
    air(f, 1.02, .78, .34, 12, 19)
    p = pen(f)
    cam = Cam(f, -235 + 5 * u, -330 + 5 * u, 60, 19.5, 1000, 280)
    hor = by + 280 * q
    hills(p, hor + 4, bx - 560 * q, bx + 560 * q, .52, 4, 76 * q)
    sea(p, hor + 2, by + 1000 * q, t, .50, amp=.6)
    zero = lambda y: 0.
    tower(p, cam, 2800, high=467, tint=1, heavy=1.5, half=30)
    cables(p, cam, 0, 2800, 205, 467, half=30, deck_at=lambda y, w: cam(w, y, 204), step=80, wide=2.4)
    deck(p, cam, np.concatenate([np.linspace(-190, 0, 7), np.geomspace(24, 2800, 38)]), zero, zero, base=200, half=30, deep=33, above=2, truss=True, tint=1)
    for w in (30, -30):
        p.line([cam(w, 0, 467), cam(w, -200, 345)], g(.05), 9 * q)
    tower(p, cam, 0, high=467, tint=1, heavy=1.5, half=30)
    for n in range(4):
        y = (n * 420 + t * 120) % 1500 + 20
        x, yy = cam(-24, y, 204)
        p.disc(x, yy, max(3, cam.size(0, y) * 5), R_, edge=g(.05), ew=2, squash=.6)
    x = bx - 60 * q                                                                                                              # measure of the frame
    a, b = cam(-30, 40, 202), cam(-30, 40, 169)
    k = f.k(17, 1.7, .3)
    if k > 0:
        x = a[0] - 0
        p.line([(x, a[1]), (x, mix(a[1], b[1], k))], R_, 12 * q)
        note(f, '33 FT', x + 10 * q, b[1] + 110 * q, 76, k, back=RED)
    boat = bx + (-420 + 90 * u) * q
    p.poly(curve([(boat - 130 * q, by + 640 * q), (boat - 100 * q, by + 690 * q), (boat + 110 * q, by + 690 * q), (boat + 150 * q, by + 632 * q)], 5), g(1.), edge=g(.05), ew=5 * q)
    p.poly([(boat, by + 640 * q), (boat, by + 400 * q), (boat + 120 * q, by + 620 * q)], g(1.), edge=g(.05), ew=5 * q)
    p.poly([(boat - 12 * q, by + 636 * q), (boat - 12 * q, by + 440 * q), (boat - 100 * q, by + 620 * q)], R_, edge=g(.05), ew=5 * q)


def s_open(f):
    """The last picture: on the road of 1950, with the slots and the air that comes through."""
    t, u = f.t, f.since(18)
    bx, by, q = f.box
    air(f, 1.02, .74, .4, 16, 21)
    p = pen(f)
    cam = Cam(f, 0, 10 * u, 226, 0, 1500, -190)
    hor = by - 190 * q
    hills(p, hor + 6, bx - 560 * q, bx + 560 * q, .5, 1, 70 * q)
    sea(p, hor + 4, by + 900 * q, t, .50, amp=.8)
    zero = lambda y: 0.
    tower(p, cam, 620, high=467, tint=1, heavy=1.5, half=27)
    cables(p, cam, -700, 620, 205, 467, half=27, deck_at=lambda y, w: cam(w, y, 203), step=36, wide=1.0, sag=226)
    deck(p, cam, 10 * u + np.geomspace(24, 620, 40), zero, zero, base=200, half=24, deep=33, above=2.6, truss=True, tint=1, holes=True, road=.90)
    for n, (w, v, tone) in enumerate(((-6, 1, R_), (6, -1, g(.32)), (-18, 1, g(.5)), (18, -1, R_))):
        y = 10 * u + 46 + ((n * 83 + 40 + v * t * 62) % 330)
        coupe(p, *cam(w, y, 200), cam.size(w, y) * 1.05, 0, tone, front=v < 0)
    for n in range(13):                                                                                                            # the wind goes up through the slots
        w = (-12, 12, 0)[n % 3]
        y = 10 * u + 40 + (n * 31.7) % 170
        v = (t * .8 + n * .31) % 1
        z = cam.size(w, y)
        k = min(1, 4 * v, 4 * (1 - v))
        x, y0 = cam(w, y, 200 + 2 + 15 * v)
        l = 7.5 * z * k
        p.line([(x + .5 * z * math.sin(m * 1.3 + t * 5), y0 + l * m / 5) for m in range(6)], g(1.), 1.9 * z)
        p.poly([(x, y0 - 3.4 * z * k), (x - 2.5 * z * k, y0 + .7 * z), (x + 2.5 * z * k, y0 + .7 * z)], g(1.))
        p.line([(x + .5 * z * math.sin(m * 1.3 + t * 5), y0 + l * m / 5) for m in range(6)], R_, 1.1 * z)
        p.poly([(x, y0 - 2.7 * z * k), (x - 1.9 * z * k, y0 + .4 * z), (x + 1.9 * z * k, y0 + .4 * z)], R_)


# --- the page ------------------------------------------------------------------------------------------------------
# first line, picture, place on the page (columns, rows of one screen), headline, how the page gets there
SHOTS = [(0, s_twist, (0, 0), 'THE ROAD TWISTS', None), (1, s_whole, (1, 0), 'FOUR MONTHS OLD', 'slide'), (2, s_gallop, (1, 1), 'GALLOPING GERTIE', 'slide'),
         (3, section, (2, 1), '', 'slide'), (6, s_wind, (2, 0), 'WIND: 42 M.P.H.', 'slide'), (7, s_film, (3, 0), 'CAUGHT ON FILM', 'slide'), (8, s_tilt, (3, 1), '', 'slide'),
         (10, s_crawl, (4, 1), 'HE LEAVES THE CAR', 'slide'), (11, s_feeds, (4, 2), 'IT FEEDS ITSELF', 'slide'), (13, s_fall, (0, 0), None, 'turn'), (14, s_over, (1, 0), 'GONE', 'slide'),
         (15, s_shore, (1, 1), 'NOVEMBER 7, 1940', 'slide'), (16, s_tunnel, (2, 1), 'TEST IT FIRST', 'slide'), (17, new_bridge, (0, 0), 'THE NEW BRIDGE', 'turn'), (18, s_open, (0, 1), 'LET IT THROUGH', 'slide')]
MOVE = .34


def head(f, n):
    if SHOTS[n][1] is section:
        return '$11,000,000' if f.i < 4 or f.since(4) < .12 else '$8,000,000'
    if SHOTS[n][1] is s_tilt:
        return '45 DEGREES' if f.i < 9 else 'OVER AND BACK'
    return SHOTS[n][3]


def frame_of(n):
    """The picture box on its own screen: x, y, width, height."""
    return (0, 0, W, H) if SHOTS[n][3] is None else (36, 300, 1008, 1590)


def layout(f, shots, camera, cell=9):
    """One or two pictures on the page, seen from `camera` (page pixels of the upper left corner)."""
    ox, oy = camera
    tile = columns()
    th, tw = tile.shape
    rows, cols = (np.arange(H) + int(oy)) % th, (np.arange(W) + int(ox)) % tw
    page = stamp_ink(sheet(), tile[rows][:, cols], 'k')
    marks = []
    for n in shots:
        px, py = SHOTS[n][2]
        x, y, w, h = frame_of(n)
        x, y = x + px * 1116 - ox, y + py * 1980 - oy
        x0, y0, x1, y1 = (int(np.clip(v, 0, m)) for v, m in ((x, W), (y, H), (x + w, W), (y + h, H)))
        if x1 - x0 < 4 or y1 - y0 < 4:
            continue
        f.box, f.over, f.x = (x + w / 2, y + h / 2, 1.), [], None
        f.img = np.full((H, W, 3), 255, np.uint8)
        SHOTS[n][1](f)
        f._bake()
        page[y0:y1, x0:x1] = halftone(f.img, cell)[y0:y1, x0:x1]
        marks.append((n, x, y, w, h, f.over))
    f.img, f.x = page, None
    c = f.s.c
    for n, x, y, w, h, extra in marks:
        text = head(f, n)
        if text is not None:
            c.rectangle(x - 14, y - 268, w + 28, 256)                                           # clean paper for the headline
            c.set_source_rgba(*col(PAPER))
            c.fill()
            for d, lw in ((0, 9), (-15, 3)):
                c.rectangle(x - 6 + d / 2, y - 6 + d / 2, w + 12 - d, h + 12 - d)
                c.set_line_width(lw)
                c.set_source_rgba(*col(INK))
                c.stroke()
            strong = SHOTS[n][1] is section
            type_(c, text, x + w / 2 + 5, y - 47, 150, RED, fit=w - 20, a=.9)                         # the red plate, out of register
            type_(c, text, x + w / 2, y - 50, 150, RED if strong else INK, fit=w - 20)
            for yy, lw in ((y - 206, 8), (y - 194, 2.4), (y - 22, 2.4)):
                c.move_to(x, yy)
                c.line_to(x + w, yy)
                c.set_line_width(lw)
                c.set_source_rgba(*col(INK))
                c.stroke()
            type_(c, 'EVENING EXTRA' if n < 13 else 'EVENING EXTRA  1950', x, y - 222, 44, INK, align=0)
            type_(c, 'TACOMA, WASHINGTON', x + w, y - 222, 28, INK, 'Special Elite', align=1)
        if not f.clean:
            for go in extra:
                go(c)


def draw(f):
    n = max(k for k, s in enumerate(SHOTS) if s[0] <= f.i)
    here = lambda k: (SHOTS[k][2][0] * 1116, SHOTS[k][2][1] * 1980)
    u = f.since(SHOTS[n][0], -.04) / MOVE if n else 9.
    cell = 9
    if n == 0:                                                                                    # the dots of the first picture come into focus
        cell = 9 if f.t > .34 else 11 if f.t > .22 else 13 if f.t > .10 else 15
    if u >= 1:
        return layout(f, [n], here(n), cell)
    a, b, k = here(n - 1), here(n), ss(u)
    if SHOTS[n][4] == 'slide':
        layout(f, [n - 1, n], tuple(mix(p, q, k) for p, q in zip(a, b)))
        f._bake()
        blur = int(46 * math.sin(math.pi * cl(u))) | 1                                                 # the page rushes by
        if blur > 3:
            f.img = cv2.blur(f.img, (blur, 1) if a[0] != b[0] else (1, blur))
        return
    layout(f, [n], b)                                                                               # a page is turned
    f._bake()
    under = f.img
    layout(f, [n - 1], a)
    f._bake()
    w = int(W * math.cos(k * math.pi / 2))
    if w > 8:
        leaf = cv2.resize(f.img, (w, H), interpolation=cv2.INTER_AREA)
        shade = np.linspace(1, 1 - .55 * k, w, dtype=np.float32)[None, :, None]
        under = under.copy()
        dark = min(W - w, 150)
        if dark > 0:
            under[:, w:w + dark] = (under[:, w:w + dark] * np.linspace(.45, 1, dark, dtype=np.float32)[None, :, None]).astype(np.uint8)
        under[:, :w] = (leaf * shade).astype(np.uint8)
    f.img = under


def cover(f):
    f.t, f.i = 0., 0
    layout(f, [0], (0, 0), 9)


def sound(m):
    at = m.at
    m.score('clock', 0, at(6), .9)
    m.score('tension', at(6), at(13) + .1, .9)
    m.score('noir', at(14), at(16), .35)
    m.score('clock', at(16), m.seconds, .8)
    n = 0
    while n * 1.2 < m.seconds:                                                       # a teletype under everything
        if not at(13) < n * 1.2 < at(16):
            for k in range(int(3 + m.rng.integers(5))):
                m.fx(m.tick(2300 + 500 * (k % 2)), n * 1.2 + k * .075, .13, .6)
        n += 1
    def thud(t, g=1.):
        m.fx(m.boom(1., 62), t, .8 * g)
        m.fx(m.knock(130), t, .9 * g)
    def page(t):
        m.fx(m.whoosh(.42, 700, 7000), t - .10, .55)
        m.fx(m.knock(210), t + .27, .45)
    for line, _, _, _, how in SHOTS[1:]:
        page(at(line)) if how == 'slide' else m.fx(m.whoosh(.7, 300, 6000), at(line) - .1, .9)
    for line in (0, 6, 8, 13, 14):                                                    # the time stamp
        thud(at(line) + (.02 if line else 0), 1.1)
    storm = lambda a, b, g=.10: m.fx(m.rush(b - a, 180, 1300), a, g)
    storm(0, at(3), .10)
    storm(at(6), at(8), .14)
    storm(at(8), at(13), .16)
    storm(at(13), at(14), .24)
    storm(at(14), at(16), .05)
    m.fx(m.groan(2.8, 74, 48), .1, 1.1)
    m.fx(m.crack(), .9, .35, -.5)
    m.fx(m.crack(), 2.1, .3, .5)
    m.fx(m.horn(1.8, 147), at(1) + .6, .16, .5)
    m.fx(m.ping(81, 1.1), at(1) + 1.5, .35)
    for k in range(9):                                                                  # gallop
        for d in (0, .11, .24):
            m.fx(m.knock(330 - 60 * (d > .2)), at(2) + .4 + k * .36 + d, .34, .5 - k / 9)
    m.fx(m.clank(300), at(3) + .35, .6)
    m.fx(m.bell(1.2, 1568), at(3) + 3.2, .3)
    m.fx(m.whoosh(.5, 300, 4000, False), at(4) - .1, .5)
    m.fx(m.clank(190), at(4) + .3, .9)
    m.fx(m.bell(1.2, 1175), at(4) + 2.5, .3)
    for k in range(3):
        m.fx(m.whoosh(.8, 200, 2400), at(5) + .2 + k * .7, .5, -.6)
        m.fx(m.boom(.7, 80), at(5) + .75 + k * .7, .4)
    for k in range(4):
        m.fx(m.whoosh(.6, 250, 1800, k % 2 == 0), at(6) + .9 + k * .9, .30, .8 - k * .5)
    m.fx(m.horn(.5, 330), at(6) + 3.0, .16, -.4)
    for k in range(int((at(8) - at(7)) / .085)):                                         # the camera runs
        m.fx(m.tick(900 + 200 * (k % 2)), at(7) + .15 + k * .085, .30, -.3)
    m.fx(m.groan(2.6, 84, 46), at(8) + .1, 1.2)
    m.fx(m.ping(76, .8), at(8) + 1.3, .4)
    m.fx(m.groan(2.8, 60, 92), at(9) + .1, 1.2)
    for k in range(5):
        m.fx(m.tick(1500), at(9) + .05 + k * .52, .9, .5)
    m.fx(m.boom(1.6, 40), at(9) + 1.35, .8)
    for k in range(7):
        m.fx(m.knock(190 + 30 * (k % 2)), at(10) + .3 + k * .45, .5)
    m.fx(m.crack(), at(10) + 1.2, .6, .6)
    m.fx(m.clank(880), at(10) + 1.6, .5, .6)
    for k, g in enumerate((.35, .5, .7, .9, 1.1)):                                          # every swing louder
        m.fx(m.whoosh(.85, 160 + 40 * k, 1500 + 500 * k, k % 2 == 0), at(11) + k * .85, g, .7 if k % 2 else -.7)
        m.fx(m.groan(.8, 60 + 6 * k, 52 + 6 * k), at(11) + k * .85, g)
    m.fx(m.crack(), at(13) + 1.95, 1.)
    m.fx(m.explosion(2.4), at(13) + 2.0, .8)
    m.fx(m.whoosh(1.3, 200, 3000, False), at(13) + 2.1, .8)
    m.fx(m.explosion(3.2), at(13) + 3.27, 1.2)
    m.fx(m.rush(2.2, 300, 5000), at(13) + 3.27, .5)
    m.fx(m.rush(at(16) - at(14), 250, 900), at(14), .07)
    m.fx(m.bell(3., 220), at(14) + .1, .4)
    m.fx(m.ping(64, 2.2), at(15) + 1.7, .35)
    m.fx(m.rush(at(17) - at(16), 500, 2600), at(16), .16)
    m.fx(m.ping(79, 1.), at(16) + 1.8, .35)
    m.fx(m.boom(1.4, 55), at(17) + .35, .6)
    m.fx(m.bell(1.6, 784), at(17) + .5, .35)
    m.fx(m.clank(260), at(17) + 1.8, .5)
    for k in range(4):
        m.fx(m.whoosh(.7, 300, 4500), at(18) + .3 + k * .5, .4, (k % 2 - .5))
    m.fx(m.ping(83, 1.4), at(18) + 1.5, .35)
