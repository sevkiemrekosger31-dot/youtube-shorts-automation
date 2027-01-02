"""Glen Canyon Dam, summer 1983: a lake comes up to the top of the gates, plywood buys time, and the spillway eats itself.

A screen-printed park poster that moves: flat inks, no outlines, rings of light around the sun, a little paper in everything.
Units are feet. In the cuts x runs from the lake (left) to the river (right) and y = 0 is the top of the dam, in the views from the front y = 0 is the river.
"""
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, MID, W, Art, cl, col, eo, mix, ss
from kit.mind import curve, figure, mix_hex

ID = 'glen-canyon-saved-by-plywood'
TOPIC = 'Glen Canyon Dam'
STRUCTURE = 'Glen Canyon Dam'
WORLD = 'Park Poster'
TELLING = 'Countdown'
KIND = 'dam'
COUNTRY = 'USA'
OPENING = 'action'
ENDING_KIND = 'still there today'
TITLE = 'They Fought a Rising Lake With Plywood. It Bought Them Time.'
ABOUT = ('In June 1983, Lake Powell rose to the top of the spillway gates of Glen Canyon Dam in Arizona, while the spillway tunnel that should have drained it was tearing itself apart. '
         'Engineers raised the gates with four feet of plywood, then with eight feet of steel, and the lake stopped less than seven feet below the top of the dam. '
         'The plywood stood on the gates, not on the dam itself, and officials later disagreed about how close it was. Drawings are simplified and not to scale.')
TAGS = ['Glen Canyon Dam', 'Lake Powell', 'Colorado River', 'Engineering History', 'Arizona']
SOURCES = [
    ('The engineers who were there: 20,000 cubic feet a second, holes on 6 June, plywood on the four gates, 32,000 on 28 June, amber water, 3,708.34 feet, hole of 35 x 134 x 50 feet, a deposit a quarter inch high',
     'https://damfailures.org/sites/default/files/wp-pdf/PAP-0714.pdf'),
    ('Reclamation: rumbling on 6 June, six inches of room with the gates shut, holes at the elbow, the slot for air', 'https://www.usbr.gov/tsc/techreferences/hydraulics_lab/pubs/PAP/PAP-0525.pdf'),
    ('The case: four-foot plywood, eight-foot steel in early July, the lake 6.6 feet below the top of the dam', 'https://damfailures.org/case-study/glen-canyon-dam-arizona-1983'),
    ('1983 report: the cart lowered into the tunnel, red water, chunks of sandstone', 'https://damfailures.org/sites/default/files/wp-pdf/1983_12_12_how_lake_powell.pdf'),
    ('How the bubbles dig, and the five holes', 'https://www.popsci.com/scitech/article/2003-03/water-vapor-almost-busts-dam'),
    ('Dam 710 feet high, lake 186 miles long', 'https://home.nps.gov/glca/faqs.htm'),
    ('The snow and the sudden heat of 1983', 'https://coyotegulch.blog/2019/07/19/for-a-while-in-1983-sheets-of-plywood-were-all-that-kept-the-mighty-glen-canyon-dam-from-overflowing-arizona-central/'),
    ('Air slots at Glen Canyon, Hoover and Blue Mesa', 'https://www.usbr.gov/tsc/techreferences/hydraulics_lab/pubs/PAP/PAP-0526.pdf'),
]
LINES = [
    ("They're nailing *plywood*|to the gates of a *giant dam.*", None, .26),
    ('Because the *lake* behind it|is still *rising.*', None, .30),
    ('Glen Canyon Dam, *Arizona.*|*710 feet* of concrete.|*186 miles* of lake.', 'Glen Canyon Dam, Arizona. Seven hundred ten feet of concrete. A hundred and eighty-six miles of lake.', .28),
    ('June 1983. Too much *snow*|in the Rockies|melts too *fast.*', 'June, nineteen eighty-three. Too much snow in the Rockies melts too fast.', .26),
    ('So they open the *spillway:*|a tunnel through the rock,|*41 feet* wide.', 'So they open the spillway: a tunnel through the rock, forty-one feet wide.', .28),
    ('June sixth.|The canyon starts to *rumble.*', None, .30),
    ('They shut the water off,|and ride a *cart* down the hole.', None, .28),
    ('The floor is full of *craters.*|The water is *eating* the concrete.', None, .28),
    ('It began with a bump|just a *quarter inch* high.', None, .26),
    ('At that speed, water *tears.*|Tiny bubbles form, and *collapse*|like hammers.', None, .28),
    ('And every hole|digs the next one *bigger.*', None, .30),
    ('But close the tunnel,|and the lake comes|*over the gates.*', None, .26),
    ('So: *plywood.* Four feet of it,|to buy *time.*', None, .28),
    ('June 28. They need|the tunnel again.|The water comes out *red.*', 'June twenty-eighth. They need the tunnel again. The water comes out red.', .28),
    ("That's not concrete anymore.|That's *the canyon.*", None, .32),
    ('In July, *steel* boards|replace the wood.|*Eight feet* high.', None, .26),
    ('And the lake *stops.*|Less than *seven feet*|from the top of the dam.', None, .32),
    ('In the dry tunnel, they find|a hole *35 feet deep.*|You could drop a *house* in it.', 'In the dry tunnel, they find a hole thirty-five feet deep. You could drop a house in it.', .28),
    ('The fix? A slot|that lets in *air.*|Air is a *cushion.*', None, .28),
    ('*Hoover Dam*|has one, too.', None, .10),
]
ENDING = 1.1
PACE = 1.0
TYPE = dict(family='Limelight', edge='#3a1526')
CAPTION = dict(family='Bebas Neue', size=92, colour='#4a1a28', strong='#c8401f', plate=('#f8e9c4', .98), outline=0, shadow=False, y=1424)
CREAM, SAND, ORANGE, RUST, WINE, PLUM = '#f8e9c4', '#f0c680', '#e8873a', '#bf4a28', '#7c2634', '#3a1526'
TEAL, AQUA, DEEP, STONE, SHADE, WHITE = '#1f7f86', '#7cc4b8', '#12505c', '#ecdcb8', '#bda47e', (1, 1, 1)
PLY, PLY2 = '#dba85c', '#b67c38'


# --- printing -------------------------------------------------------------------------------------------
def at(f, i, u, span=.4):
    """0..1, eased, from the moment when the share u of line i has been spoken."""
    a, b = f.q[i]
    return ss((f.t - a - u * (b - a)) / span)


def wind(f, i):
    a, b = f.q[i]
    return cl((f.t - a) / (b - a + .2))


def title(f, i, text, y=340, size=210, colour=CREAM, delay=.05, until=None, sub=None):
    f.big(i, text, y=y, size=size, colour=colour, delay=delay, until=until, sub=sub)


@functools.lru_cache(None)
def paper():
    """Ink on rough paper: small specks where the colour did not take."""
    r = np.random.default_rng(3)
    a = r.normal(size=(H, W)).astype(np.float32)
    fine = cv2.GaussianBlur(a, (0, 0), 1.1)
    wide = cv2.resize(r.normal(size=(H // 60, W // 60)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC)
    k = 1 - np.clip(fine / fine.std() - 1.7, 0, 1) * .16 - np.clip(-fine / fine.std() - 1.9, 0, 1) * .12 + wide * .012
    return cv2.merge([np.clip(k * 236, 0, 255).astype(np.uint8)] * 3)


def pressed(f):
    f._bake()
    f.img = cv2.multiply(f.img, paper(), scale=1 / 236)


def rings(f, x, y, tones, first=150, step=170, grow=8, squash=1.):
    """The sky: rings of flat ink around the sun, widest last in `tones`."""
    c = f._open().c
    c.set_source_rgba(*col(tones[-1]))
    c.paint()
    for n in range(len(tones) - 2, -1, -1):
        r = first + step * n * (1 + .09 * n) + grow * math.sin(f.t * .9 + n * .7)
        c.save()
        c.translate(x, y)
        c.scale(1, squash)
        c.new_path()
        c.arc(0, 0, r, 0, 7)
        c.restore()
        c.set_source_rgba(*col(tones[n]))
        c.fill()


DAY = [CREAM, '#f7dca0', '#f3c678', '#eeb05c', '#e99a4c', '#e28a48', '#d97a46']
DUSK = ['#ffe9b0', '#f6b860', '#ea8a44', '#d4603c', '#a83e40', '#74283e', '#4a1c38']
COOL = [CREAM, '#e6e2bc', '#c3d9b8', '#98cab6', '#6db6ae', '#4a9ea2', '#34878f']


def layer(p, pts, tone, low=-4000):
    p.poly([*pts, (pts[-1][0], low), (pts[0][0], low)], tone)


def mesas(p, y, tone, seed=1, high=60, x0=-900, x1=900, step=90, shade=None):
    """Flat-topped rocks on the horizon."""
    r, x, pts = np.random.default_rng(seed), x0, [(x0, y)]
    tops = []
    while x < x1:
        w, h = r.uniform(.6, 1.9) * step, r.uniform(.25, 1.) * high
        g = r.uniform(.1, .5) * step
        pts += [(x + g * .3, y), (x + g * .5, y + h * .45), (x + g * .62, y + h * .5), (x + g * .7, y + h), (x + g * .7 + w, y + h), (x + g * .8 + w, y + h * .5), (x + g * .95 + w, y + h * .42), (x + g * 1.2 + w, y)]
        tops.append((x + g * .7, w, h))
        x += w + g * 1.4
    layer(p, pts, tone, y - 400)
    if shade:
        for a, w, h in tops:
            p.poly([(a + w * .62, y + h), (a + w, y + h), (a + w * 1.02, y), (a + w * .70, y)], shade)


def strata(p, pts, tones, y0, y1, seed=1, slope=.0, facet=None):
    """A rock wall: bands of ink, and darker facets that run down it."""
    r = np.random.default_rng(seed)
    xs = [q[0] for q in pts]
    a, b = min(xs), max(xs)
    with p.clip(pts):
        p.box(a, y0, b, y1, tones[0])
        y, k = y1, 0
        while y > y0:
            h = (y1 - y0) * r.uniform(.05, .13)
            line = [(x, y - h + (x - a) * slope + (y1 - y0) * .012 * math.sin(x * 7 / (b - a) * 3 + k) + (y1 - y0) * .006 * r.normal()) for x in np.linspace(a, b, 14)]
            p.poly([(a, y + (y1 - y0)), (b, y + (y1 - y0))][:0] + line + [(b, y0 - 9), (a, y0 - 9)], tones[k % len(tones)])
            y -= h
            k += 1
        if facet:
            for n in range(9):
                x = a + (b - a) * (n + r.random()) / 9
                w = (b - a) * r.uniform(.02, .07)
                p.poly([(x, y1 + 9), (x + w, y1 + 9), (x + w * 1.7, y0 - 9), (x + w * .5, y0 - 9)], facet, .42)


def ripple(p, x0, x1, y, tone, w, t, n=5, gap=3., a=.8, seed=1, move=6.):
    """Short strokes of light on water."""
    r = np.random.default_rng(seed)
    for k in range(n):
        for m in range(6):
            q = r.random(3)
            x = x0 + ((q[0] * (x1 - x0) + t * move * (1 if k % 2 else -1)) % (x1 - x0))
            l = (x1 - x0) * (.03 + .09 * q[1])
            p.line([(x, y - gap * k - gap * .5 * q[2]), (min(x1, x + l), y - gap * k - gap * .5 * q[2])], tone, w * (1 + .12 * k), a * (1 - k / (n + 2)))


def helmet(p, x, y, h, tone, face=1, lean=0., up=0.):
    with p.at(x, y, lean * face, h, sx=h * face):
        p.poly(curve([(-.090, .925 + up), (-.082, .985 + up), (-.02, 1.035 + up), (.05, 1.015 + up), (.084, .965 + up), (.088, .925 + up)], 6), tone)
        p.line([(-.02, .930 + up), (.128, .924 + up)], mix_hex(tone, PLUM, .25), .024)


def man(p, x, y, h=5.9, n=0, face=1, arms=((-60, -20), (-80, -50)), step=0., lean=0., hat='#f8e9c4', sit=False, dark=None):
    tops = [RUST, '#2f7a80', '#d9923c', '#5d6a4a', WINE]
    figure(p, x, y, h, top=dark or tops[n % 5], legs=dark or '#2b2440', skin=dark or ['#c98a5e', '#9a5f3e', '#dba880'][n % 3], hair=dark or '#3a1a1c', face=face, arms=arms, step=step, lean=lean, sit=sit)
    if hat:
        helmet(p, x, y, h, dark or hat, face, lean, -.20 if sit else 0.)


# --- the dam from the front ---------------------------------------------------------------------------------
def dam(p, t, jet=0., red=0., lights=0., jets=(1,), tones=(STONE, '#dcc79c', SHADE, '#a38a68')):
    """Seen from down the river: y = 0 is the water, the crest is at 590."""
    top = lambda x: 590 + 16 * math.cos(x / 560 * 1.5)
    edge = lambda y: 250 + 430 * (y / 590) ** .8
    left, right = [(-edge(y), y) for y in range(0, 591, 30)], [(edge(y), y) for y in range(0, 591, 30)]
    face = left + [(x, top(x)) for x in np.linspace(-edge(590), edge(590), 30)] + right[::-1]
    with p.clip(face):
        p.box(-900, -20, 900, 700, tones[0])
        for x0, x1, tone in ((-900, -330, tones[2]), (-330, -150, tones[1]), (230, 420, tones[1]), (420, 900, tones[2])):       # the curve, in flat steps
            p.poly([(x0, 700), (x1, 700), (x1 * .72, -20), (x0 * .72, -20)], tone)
        for x in np.arange(-640, 641, 64):
            p.line([(x, 700), (x * .72, -20)], tones[3], 1.6, .45)
        for y in range(60, 590, 66):
            p.line([(-900, y), (900, y)], tones[3], 1.0, .30)
    p.line([(x, top(x)) for x in np.linspace(-edge(590) - 30, edge(590) + 30, 30)], CREAM, 9)
    p.line([(x, top(x) - 9) for x in np.linspace(-edge(590) - 30, edge(590) + 30, 30)], tones[3], 6)
    for x in (-180, 0, 180):                                                                # elevator towers on the crest
        p.box(x - 15, top(x), x + 15, top(x) + 34, tones[0])
        p.box(x + 4, top(x), x + 15, top(x) + 34, tones[2])
    p.box(-262, -6, 262, 74, '#e0cda4')                                                     # the powerhouse
    p.box(-262, 62, 262, 78, CREAM)
    p.box(-262, -6, 262, 10, tones[3])
    for k in range(8):
        x = -236 + 62 * k
        p.box(x, 18, x + 40, 54, mix_hex('#2f5f66', '#ffe08a', lights))
        p.box(x + 18, 18, x + 21, 54, '#e0cda4')
    for s in jets:
        spout(p, s * 430, 46, t, jet, red, -s)


def spout(p, x, y, t, k, red=0., d=1, size=1.):
    """Water that leaves the spillway tunnel and flies into the river."""
    p.poly(curve([(x - 34 * size, y - 26 * size), (x - 34 * size, y + 14 * size), (x, y + 38 * size), (x + 34 * size, y + 14 * size), (x + 34 * size, y - 26 * size)], 8), PLUM)
    if k <= 0:
        return
    water = [mix_hex(a, b, red) for a, b in ((CREAM, '#e2643a'), ('#cfe6d4', '#c04426'), (AQUA, '#8c2a22'))]
    for n, tone in enumerate(water[::-1]):
        w = (44 - 11 * n) * size * k
        reach, high = (250 + 20 * n) * size * k, (96 - 8 * n) * size * k
        up = [(x + d * reach * u, y + high * 4 * u * (1 - u) - (y + 10) * u + (w * (.5 + u) + 4 * math.sin(t * 17 + u * 30 + n * 2)) ) for u in np.linspace(0, 1, 16)]
        lo = [(x + d * reach * u, y + high * 4 * u * (1 - u) - (y + 10) * u - (w * (.35 + .7 * u) + 4 * math.sin(t * 15 + u * 26 + n)) ) for u in np.linspace(0, 1, 16)]
        p.poly(up + lo[::-1], tone)
    r = np.random.default_rng(5)
    for a, b, c in r.random((26, 3)):
        q = (a + t * 1.5) % 1
        p.disc(x + d * (reach * (.75 + .5 * b)), -6 + 90 * size * k * 4 * q * (1 - q) * c, (5 + 10 * c) * size * (1 - .5 * q), water[int(b * 2.9)])


def gorge(f, cx=0, cy=330, z=1.1, mid=900, sky=DAY, t=None, sun=(760, 300), dark=0., **how):
    """The whole poster: sky, far mesas, canyon walls, dam, river."""
    t = f.t
    rings(f, *sun, sky)
    f.view(cx, cy, z, mid=mid)
    k = lambda a, b: mix_hex(a, b, dark)
    with f.world() as p:
        mesas(p, 640, k('#d98a50', '#5a2440'), 3, 120, -1300, 1300, 170, k('#c8703e', '#4a1c38'))
        mesas(p, 610, k(RUST, '#451a34'), 7, 90, -1300, 1300, 240, k('#a63c26', '#381530'))
        p.box(-1400, 560, 1400, 622, k(TEAL, DEEP))                                          # a strip of the lake
        dam(p, t, **how)
        wallL = [(-1500, 700), (-690, 690), (-676, 640), (-640, 600), (-600, 470), (-520, 330), (-470, 190), (-400, 90), (-372, -30), (-380, -900), (-1500, -900)]
        for s in (-1, 1):
            pts = [(s * -x if s > 0 else x, y) for x, y in wallL]
            strata(p, pts, [k(c, PLUM) for c in ((RUST, '#a93f26', '#c95a30', '#933322', '#b84a28') if s < 0 else ('#8d3026', '#7c2634', '#9c3a2a', '#6c2030', '#86302a'))], -900, 720, 5 + s, .0, k('#7c2634', PLUM) if s < 0 else k('#561a2c', PLUM))
        for s in how.get('jets', (1,)):
            spout(p, s * 430, 46, t, how.get('jet', 0.), how.get('red', 0.), -s)
        river = k(mix_hex('#2b8a8c', '#a83c28', how.get('red', 0.) * .8), DEEP)
        p.poly([(-1500, -14 + 4 * math.sin(t * 2))] + [(x, -8 + 5 * math.sin(x * .03 + t * 3)) for x in np.arange(-400, 401, 20)] + [(1500, -14), (1500, -1500), (-1500, -1500)], river)
        ripple(p, -420, 420, -30, k(AQUA, TEAL), 5, t, 9, 42, .85, 3, 60)
        for s in (-1, 1):
            strata(p, [(s * 372, -30), (s * 400, 60), (s * 1500, 60), (s * 1500, -1500), (s * 700, -1500), (s * 470, -500), (s * 410, -260)], [k(c, PLUM) for c in (('#7c2634', '#8d3026', '#6c2030') if s < 0 else ('#561a2c', '#6c2030', '#4a162a'))], -1500, 60, 9 + s)


# --- cut through the rock --------------------------------------------------------------------------------------
def tube():
    """The spillway: centre line from the gate to the river."""
    pts = [(-70, -42), (-10, -44), (34, -58)]
    a, b = np.array([34., -58.]), np.array([390., -566.])
    pts += [tuple(a + (b - a) * u) for u in np.linspace(.04, .93, 20)]
    pts += curve([tuple(a + (b - a) * .93), (398, -572), (438, -594), (496, -600)], 10, False)
    pts += [(x, -600) for x in range(510, 900, 30)] + [(915, -598), (934, -590)]
    return np.array(pts, float)


PIPE = tube()
_d = np.gradient(PIPE, axis=0)
NORMAL = np.stack([-_d[:, 1], _d[:, 0]], 1) / np.hypot(_d[:, 0], _d[:, 1])[:, None]                 # towards the roof
LONG = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(PIPE, axis=0).T))])


def pipe(s, h=0.):
    """A point s feet along the tunnel, h feet above its centre line."""
    x, y = [np.interp(s, LONG, PIPE[:, k]) for k in (0, 1)]
    nx, ny = [np.interp(s, LONG, NORMAL[:, k]) for k in (0, 1)]
    return x + nx * h, y + ny * h


ELBOW = float(np.interp(400, PIPE[:, 0], LONG))
HOLES = [(ELBOW - 118, 2.2, 5), (ELBOW - 92, 3.6, 8), (ELBOW - 62, 5.5, 11), (ELBOW - 28, 8.5, 15), (ELBOW + 14, 13, 21)]


def ground(p, dark=0., seed=2):
    k = lambda c: mix_hex(c, PLUM, dark)
    pts = [(-900, -230), (-420, -180), (-150, -130), (-66, -96), (-66, 30), (60, 34), (240, 22), (520, 30), (820, 10), (880, -70), (905, -240), (930, -420), (950, -586), (1500, -640), (1500, -1500), (-900, -1500)]
    strata(p, pts, [k(c) for c in ('#c0532c', '#a93f26', '#cc6434', '#933322', '#b84a28', '#a23a26')], -1500, 60, seed, -.02)


def bore(p, lining=1., tone=SHADE, inside='#2b1224'):
    """The empty tunnel with its skin of concrete."""
    line = [tuple(q) for q in PIPE]
    p.line(line, tone, 49)
    p.line(line, inside, 41)


def flow(p, t, k=1., depth=.55, red=0., s0=70., s1=None):
    """Water that races down the tunnel, in flat stripes."""
    s1 = LONG[-1] if s1 is None else s1
    ss_ = np.arange(s0, s1, 9.)
    if len(ss_) < 2 or k <= 0:
        return
    half = 20.5
    floor = [pipe(s, -half) for s in ss_]
    lid = [pipe(s, -half + 41 * depth * k * (1 - .28 * cl((s - 90) / 300)) + 1.2 * math.sin(s * .09 - t * 20)) for s in ss_]
    p.poly(floor + lid[::-1], mix_hex(AQUA, '#c04426', red))
    for n, (h, tone) in enumerate(((.16, TEAL), (.42, CREAM), (.70, '#cfe6d4'))):
        for m in range(26):
            s = s0 + ((m * 53 + n * 19 + t * 640) % max(1, (s1 - s0)))
            e = min(s1, s + 34)
            p.line([pipe(q, -half + 41 * depth * k * h * (1 - .28 * cl((q - 90) / 300))) for q in np.linspace(s, e, 5)], mix_hex(tone, '#e2643a', red * .8), 2.6)


def radial(p, x=-22., top=-15., tone='#e0cda4', lift=0., board=0., wood=True):
    """One of the gates: a slice of a drum on a pivot, and what stands on its edge."""
    low = top - 52.5 + lift
    up = top + lift
    R = 56.
    cx, cy = x + 50, (low + up) / 2 - 4
    arc = lambda r: [(cx - math.sqrt(max(0, r * r - (y - cy) ** 2)), y) for y in np.linspace(low, up, 20)]
    for y in np.linspace(low + 6, up - 6, 4):
        q = cx - math.sqrt(R * R - (y - cy) ** 2)
        p.line([(q, y), (cx, cy)], RUST, 1.5)
    p.disc(cx, cy, 3.2, WINE)
    p.poly(arc(R) + arc(R - 2.6)[::-1], tone)
    p.line(arc(R), CREAM, .6)
    if board > 0:
        q = arc(R)[-1][0]
        p.box(q - .1, up, q + (1.0 if wood else .9), up + board, PLY if wood else '#9fb6b4')
        p.line([(q + .9, up + board * .7), (q + 5.5, up - 2.4)], PLY2 if wood else '#6d8584', .7)
    return arc(R)[-1]


# === the story ===========================================================================================
def swing(t, rate=2.3, n=0.):
    """A hammer: slow up, fast down. 0 is the blow, 1 is over the shoulder."""
    u = (t * rate + n) % 1
    return eo(u / .62) if u < .62 else 1 - ((u - .62) / .38) ** 2.4


def carpenter(p, x, y, t, n, face=1, rate=2.3, h=5.9):
    """A man who nails; the head of his hammer lands at the right height."""
    k = swing(t, rate, n * .37)
    a = mix(4, 118, k)
    man(p, x, y, h, n, face, arms=((mix(-16, 52, k), a), (-30, 18)), lean=mix(9, -3, k))
    with p.at(x, y, mix(9, -3, k) * face, h, sx=h * face):                                       # the tool sits in the front hand
        ex, ey = .165 * math.cos(math.radians(mix(-16, 52, k))), .775 + .165 * math.sin(math.radians(mix(-16, 52, k)))
        wx, wy = ex + .175 * math.cos(math.radians(a)), ey + .175 * math.sin(math.radians(a))
        q = math.radians(a + 62)
        p.line([(wx - .04 * math.cos(q), wy - .04 * math.sin(q)), (wx + .17 * math.cos(q), wy + .17 * math.sin(q))], '#8a5228', .030)
        hx, hy = wx + .17 * math.cos(q), wy + .17 * math.sin(q)
        r = q - math.pi / 2
        p.line([(hx - .035 * math.cos(r), hy - .035 * math.sin(r)), (hx + .06 * math.cos(r), hy + .06 * math.sin(r))], '#3a3a4a', .055)
    return k


def board(p, x0, x1, tall, wood=True, seed=1, a=1.):
    r = np.random.default_rng(seed)
    if wood:
        p.box(x0, 0, x1, tall, PLY, a)
        for k in range(7):
            y = tall * (k + .5 + .3 * r.normal()) / 7
            p.line(curve([(x0, y), (x0 + (x1 - x0) * .3, y + .10 * r.normal()), (x0 + (x1 - x0) * .65, y + .14 * r.normal()), (x1, y)], 8, False), PLY2, .05, .8 * a)
        p.disc(x0 + (x1 - x0) * r.uniform(.25, .75), tall * r.uniform(.3, .7), .17, PLY2, a, squash=.6)
        p.box(x1 - .12, 0, x1, tall, PLY2, a)
        for x in (x0 + .25, x1 - .4):
            p.box(x, 0, x + .18, tall, '#c08a44', a)
            for y in np.arange(.4, tall, .8):
                p.disc(x + .09, y, .05, '#4a3a3a', a)
    else:
        p.box(x0, 0, x1, tall, '#8fb0b0', a)
        p.box(x0, 0, x0 + .5, tall, '#c6dad2', a)
        p.box(x1 - .2, 0, x1, tall, '#4f7476', a)
        for y in np.arange(1.2, tall, 2.1):
            p.box(x0, y, x1, y + .28, '#5f8688', a)
            p.box(x0, y + .28, x1, y + .36, '#c6dad2', a)


def fence(f, level=-.4, count=9., tall=4., wood=True, wave=.3, men=(), sky=DAY, sun=(800, 250), old=False, leak=1.):
    """On the walkway behind the gates: steel below, boards on its edge, and the lake right behind them. y = 0 is the edge of the gate."""
    t = f.t
    rings(f, *sun, sky)
    with f.world() as p:
        mesas(p, 5.1, '#d98a50', 4, 2.4, -16, 16, 3.2, '#c8703e')
        mesas(p, 5.1, RUST, 9, 1.5, -16, 16, 4.4, '#a63c26')
        top = [(x, level + wave * (.6 * math.sin(x * 1.1 + t * 2.4) + .4 * math.sin(x * 2.3 - t * 3.3))) for x in np.arange(-16, 16.1, .5)]
        p.box(-16, -12, 16, 5.1, TEAL)
        for k in range(9):                                                                     # the lake, in bands that grow towards us
            y = 5.1 - .10 * 1.62 ** k
            if y > level:
                ripple(p, -12, 12, y, AQUA if k % 2 else '#4fa6a2', .03 + .018 * k, t, 2, .05 + .03 * k, .9, k, .4 + .2 * k)
        p.poly(top + [(16, -14), (-16, -14)], '#2b9094')
        p.line(top, CREAM, .13)
        p.line([(x, y - .32) for x, y in top], AQUA, .07)
        for n in range(-4, 5):                                                                 # boards, one after the other
            k = cl(count - (n + 4))
            if k > 0:
                with p.at(0, (1 - eo(k)) * 6, 0):
                    board(p, n * 4 - 2, n * 4 + 1.94, tall, wood, n + 20)
        p.poly([(-16, 0), (16, 0), (16, -60), (-16, -60)], '#d9c296')                          # the gate itself: a drum of steel
        for y0, y1, tone in ((0, -.5, CREAM), (-.5, -1.1, '#a98d66'), (-7, -14, '#cdb488'), (-14, -60, '#b89c72')):
            p.box(-16, y1, 16, y0, tone)
        for x in np.arange(-15, 16, 2.5):
            p.box(x, -60, x + .32, -1.1, '#a98d66')
            for y in np.arange(-1.8, -22, -1.0):
                p.disc(x + .16, y, .09, '#7f6648')
        for y in (-9.4, -17.5):
            p.box(-16, y - .5, 16, y, '#8f7452')
            p.box(-16, y, 16, y + .12, CREAM)
        r = np.random.default_rng(6)
        for a, b, c in r.random((int(16 * leak), 3)):                                            # leaks
            x = -9 + 18 * a
            p.line([(x, -.2), (x + .05, -3 - 12 * b)], AQUA, .07 + .1 * c, .75)
            y = -((t * (7 + 5 * b) + 20 * c) % 16)
            p.disc(x + .05, y, .13, CREAM, .9)
        p.box(-16, -3.9, 16, -3.5, WINE)                                                       # the walkway
        for x in np.arange(-15, 16, 1.0):
            p.box(x, -3.9, x + .12, -3.5, PLUM)
        for x in np.arange(-14, 16, 5):
            p.poly([(x, -3.9), (x + .5, -3.9), (x + 2.2, -6.9), (x + 1.8, -6.9)], WINE)
        for fn in men:
            fn(p)


def tag(f, text, x, y, size, a, colour=CREAM, dx=0., dy=0.):
    """A measure or a name at a place in the picture."""
    if a > 0 and not f.clean:
        sx, sy = f.px(x, y)
        f.s.text(text, sx + dx, sy + dy, size, col(colour)[:3], a, family='Bebas Neue', outline=.12)


def s0(f, i=0):
    """Hammers, plywood, and a lake that looks over the edge."""
    t, u = f.t, wind(f, 0)
    f.view(mix(.6, 0, u), mix(-.9, -.3, u), mix(68, 62, u), mid=1000)
    def more(p):
        carpenter(p, -5.0, -3.5, t, 0, 1, 2.1, 7.2)
        carpenter(p, .3, -3.5, t, 1, 1, 1.9, 7.0)
        k = 1 - .5 * math.sin(t * 2)
        with p.at(8.6, 1.9 + .2 * math.sin(t * 3), 9 + 3 * math.sin(t * 2.2)):                 # the next sheet arrives
            board(p, -1.6, 2.4, 4, True, 33)
    fence(f, level=.55 + .25 * math.sin(t * 1.6), count=5.0, wave=.42, men=[more])
    with f.world() as p:                                                                        # waves come over where no board stands yet
        r = np.random.default_rng(3)
        for a, b, c in r.random((70, 3)):
            q = (a + t * .9) % 1
            x = 2.4 + 6.4 * b
            p.disc(x + (q - .2) * 1.2 * (c - .5), .6 + 2.1 * q * (1.2 - q) * (1 + c) - 5.5 * q * q * q, .06 + .15 * c, [CREAM, AQUA, '#cfe6d4'][int(a * 2.9)], .95)
        p.poly([(2.2, .45)] + [(x, .55 + .28 * math.sin(x * 2 + t * 5)) for x in np.arange(2.2, 9.2, .3)] + [(9.2, -1.6 - .5 * math.sin(t * 4)), (7, -3.0), (4.6, -2.2), (2.2, -.8)], '#cfe6d4', .55)
        for n, x in enumerate((-5.0, .3)):                                                      # the blow
            k = swing(t, (2.1, 1.9)[n], n * .37)
            if k < .2:
                s = 1.15
                for a in np.linspace(.4, 2.6, 5):
                    p.line([(x + s * 2.3 + .45 * math.cos(a), .9 + .45 * math.sin(a)), (x + s * 2.3 + .95 * math.cos(a), .9 + .95 * math.sin(a))], CREAM, .12)
    pressed(f)
    if i == 0:
        title(f, 0, 'PLYWOOD', 330, 250, delay=-.6)


def s1(f, i):
    """Up the lake: the water climbs over the pale ring on the rocks."""
    t, u = f.t, wind(f, i)
    rise = ss(cl((f.since(i) - .2) / 2.6))
    rings(f, 300, 420, DAY, 130, 150)
    f.view(0, mix(20, 60, u), mix(1.06, 1.12, u), mid=900)
    with f.world() as p:
        mesas(p, 330, '#d98a50', 2, 90, -700, 700, 120, '#c8703e')
        rows = [(310, 26, .35, RUST, '#a63c26', 11), (215, 54, .55, '#a93f26', '#8d3026', 12), (60, 120, .8, '#8d3026', WINE, 13), (-230, 260, 1.25, WINE, '#561a2c', 14)]
        for n, (y, s, k, a, b, seed) in enumerate(rows):
            r = np.random.default_rng(seed)
            base = y + 52 * k * rise
            for side in (-1, 1):
                x0 = side * (70 + 120 * n * .8 + 40 * r.random())
                pts = [(x0, y - 40), (x0 + side * s * .25, y + s * .9), (x0 + side * s * .5, y + s * 1.0), (x0 + side * s * .7, y + s * 2.0), (x0 + side * s * 1.6, y + s * 2.1), (x0 + side * s * 1.8, y + s * 2.9), (side * 900, y + s * 3.1), (side * 900, y - 40)]
                strata(p, pts, [a, b, mix_hex(a, ORANGE, .35), b], y - 40, y + s * 3.1, seed + side, 0, None)
                with p.clip(pts):
                    p.box(-900, y - 50, 900, y + 50 * k, '#f0d9ae')                             # the pale ring
                    p.box(-900, y + 50 * k - 6 * k, 900, y + 50 * k, '#d9b884')
            tone = mix_hex('#4fa6a2', TEAL, n / 3)
            p.box(-900, -1200, 900, base, tone)
            p.line([(x, base + 2.4 * k * math.sin(x * .05 / k + t * 3)) for x in range(-900, 901, 12)], CREAM, 3.5 * k)
            ripple(p, -700, 700, base - 12 * k, AQUA, 3.4 * k, t, [4, 5, 8, 26][n], 17 * k, .9, seed, 26)
        y = -230 + 52 * 1.25 * rise + 5 * math.sin(t * 2)                                      # a houseboat goes up with it
        with p.at(mix(-120, 60, u), y - 190, 2 * math.sin(t * 1.7), 1.5):
            p.poly([(-110, 0), (118, 0), (96, -24), (-92, -24)], CREAM)
            p.box(-84, 0, 62, 46, '#f0c680')
            p.box(-94, 46, 76, 54, RUST)
            for x in (-70, -34, 2, 36):
                p.box(x, 14, x + 20, 36, DEEP)
            man(p, 88, 0, 40, 0, 1, arms=((60 + 20 * math.sin(t * 3), 80), (-70, -60)), hat=None)
    pressed(f)
    for n, x in enumerate((180, 900)):
        k = at(f, i, .45 + .1 * n, .4)
        y = f.px(0, 20)[1]
        q = lambda a, b: ((a - W / 2) / f.z + f.cx, f.cy - (b - f.mid) / f.z)
        f.arrow(q(x, y + 120), q(x, y - 170), CREAM, 24, k)
    title(f, i, 'RISING', 330, 250)


def s2(f, i):
    """The dam in full, then over its crest and up the long lake."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .62, 1.5)
    gorge(f, 0, mix(mix(200, 320, u), 560, k), mix(mix(1.02, 1.1, u), 1.5, k), 980, DAY, sun=(240, 330))
    with f.world() as p:
        for n in range(3):
            man(p, -120 + 96 * n, 606, 40, n, 1 if n else -1, hat=None)                       # somebody on the crest, drawn large
        if k > 0:                                                                                # the lake behind, seen over the top
            pts = [(-640, 622), (-420, 700), (-500, 750), (-180, 800), (-260, 836), (20, 872), (-40, 892), (130, 918), (170, 918), (90, 890), (230, 868), (60, 832), (260, 796), (-20, 742), (330, 694), (640, 622)]
            m = [(x, 622 + (y - 622) * k) for x, y in pts]
            p.poly([(-1400, 600), (-1400, 622 + 190 * k), (1400, 622 + 190 * k), (1400, 600)], '#a93f26', k) if False else None
    if k > .01:
        with f.world() as p:
            land = [(-1400, 620), (-1400, 622 + 318 * k), (-500, 622 + 322 * k), (0, 622 + 306 * k), (500, 622 + 322 * k), (1400, 622 + 318 * k), (1400, 620)]
            strata(p, land, [RUST, '#a93f26', '#c95a30', '#933322'], 560, 622 + 330 * k, 21, 0, None)
            p.poly(m, TEAL)
            p.line(m, '#f0d9ae', 6)
            with p.clip(m):
                ripple(p, -600, 600, 622 + 280 * k, AQUA, 3, t, 12, 23 * k, .9, 4, 20)
            dam(p, t, jet=0)
            for s in (-1, 1):
                wall = [(s * 1500, 700), (s * 690, 690), (s * 676, 640), (s * 640, 600), (s * 600, 470), (s * 520, 330), (s * 470, 190), (s * 1500, 100)]
                strata(p, wall, [RUST, '#a93f26', '#c95a30', '#933322'] if s < 0 else ['#8d3026', WINE, '#9c3a2a', '#6c2030'], 100, 720, 5 + s, 0, None)
            for n in range(3):
                man(p, -120 + 96 * n, 606, 40, n, 1 if n else -1, hat=None)
    pressed(f)
    f.big(i, '710 FEET' if k < .3 else '186 MILES', y=330, size=220, colour=CREAM, delay=1.0 if k < .3 else -2)


def s3(f, i):
    """Snow peaks under a hot sun; every gully becomes a river."""
    t, u = f.t, wind(f, i)
    melt = ss(cl((f.since(i) - .8) / 3.0))
    rings(f, 760, mix(560, 430, u), [CREAM, '#ffe2a0', '#f9cf86', '#f3bf7c', '#e6c9a0', '#bcd4c0', '#8cc3bd'], mix(120, 170, u), 160, 14)
    f.view(0, mix(240, 190, u), 1.0, mid=930)
    with f.world() as p:
        for n, (base, high, tone, shade, seed) in enumerate(((420, 420, '#4f8f92', '#3a767e', 3), (250, 400, '#2f6f78', '#205660', 5), (60, 330, '#1f5560', '#153f4c', 8))):
            r = np.random.default_rng(seed)
            xs = np.array([-700, -430 + 60 * n, -210, 30 - 50 * n, 260, 480 - 40 * n, 740])
            hs = high * r.uniform(.55, 1., 7)
            for x, h in zip(xs, hs):
                w = h * .95
                p.poly([(x - w, base - 60), (x, base + h), (x + w, base - 60)], tone)
                p.poly([(x + w * .10, base - 60), (x, base + h), (x + w, base - 60)], shade)
                s = mix(.72, .20, melt) * h                                                      # the snow line goes up
                zig = [(x - w * s / (h + 60), base + h - s)] + [(x - w * s / (h + 60) + 2 * w * s / (h + 60) * q / 8, base + h - s + (26 if q % 2 else -26) * (s / h + .2)) for q in range(1, 8)] + [(x + w * s / (h + 60), base + h - s)]
                p.poly([(x, base + h)] + zig, CREAM)
                p.poly([(x, base + h)] + [q for q in zig if q[0] >= x + w * .05], '#cfe0d0')
                if melt > 0:                                                                     # streams
                    a, b = (x - w * .1, base + h - s), (x - w * .28 + 18 * math.sin(h), base - 70)
                    p.line(curve([a, ((a[0] + b[0]) / 2 + 16, (a[1] + b[1]) / 2), b], 8, False), CREAM, 7 * melt)
        y = -10
        p.box(-900, -1200, 900, y, '#2c6a4f')
        w = mix(40, 420, melt)                                                                    # the river in front swells
        bank = lambda s: [(s * (w * .22) + 60, y), (s * (w * .5) - 50, -160), (s * (w * .8) + 20, -340), (s * (w * 1.3), -700), (s * (w * 1.6), -1100)]
        p.poly(curve(bank(-1), 8, False) + curve(bank(1), 8, False)[::-1], TEAL)
        for n in range(16):
            q = ((n / 16) + t * .5) % 1
            yy = -10 - 1000 * q * q
            p.line([(-w * (.1 + q) * .6 + 40 * math.sin(n * 3), yy), (w * (.1 + q) * .5 + 40 * math.sin(n * 3), yy - 12 * q)], CREAM if n % 3 else AQUA, 4 + 14 * q)
        r = np.random.default_rng(4)
        for k in range(26):                                                                       # firs
            s = 1 if k % 2 else -1
            d = r.random()
            x, yy, h = s * (mix(190, 560, r.random()) + 120 * melt * d), -60 - 420 * d, 90 + 170 * d
            for m in range(4):
                p.poly([(x - h * .24 * (1 - m * .2), yy + h * .22 * m), (x, yy + h * (.42 + .22 * m)), (x + h * .24 * (1 - m * .2), yy + h * .22 * m)], '#1d4a3c' if d < .6 else '#133629')
            p.box(x - h * .03, yy - h * .1, x + h * .03, yy, PLUM)
    pressed(f)
    title(f, i, 'JUNE 1983', 320, 210)


def cut(f, cx, cy, z, mid=900, sky=DAY, sun=(880, 200), level=-15., turn=0.):
    rings(f, *sun, sky)
    f.view(cx, cy, z, mid=mid, turn=turn)


def lake_cut(p, t, level, x1=-20., far=True):
    """The lake left of the gate, in a cut."""
    if far:
        mesas(p, 22, '#d98a50', 5, 120, -900, 1000, 130, '#c8703e')
    xs = np.arange(-900, x1 + 1, 7.)
    top = [(x, level + .7 * math.sin(x * .06 + t * 2.4) + .4 * math.sin(x * .13 - t * 3.1)) for x in xs]
    p.poly(top + [(x1, -70), (-66, -96), (-150, -130), (-420, -180), (-900, -230)], TEAL)
    p.line(top, CREAM, 2.2)
    ripple(p, -880, x1 - 10, level - 12, '#4fa6a2', 2.2, t, 8, 17, .9, 2, 16)


def lorry(p, x, y, s=1., tone=RUST, face=1):
    """A heavy truck, 24 feet long, for scale."""
    with p.at(x, y, 0, s, sx=s * face):
        p.box(-12, 3, 6, 11, tone)
        p.box(6.6, 3, 12, 9.6, CREAM)
        p.box(8.6, 6, 12, 9, DEEP)
        for q in (-9, -5, 9):
            p.disc(q, 2.2, 2.2, PLUM)
            p.disc(q, 2.2, .9, CREAM)


def s4(f, i):
    """The mountain cut open: a tunnel goes around the dam, down and out to the river."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .18, 1.9)
    near = at(f, i, .70, .8)
    cut(f, mix(356, 690, near), mix(-320, -560, near), mix(1.34, 4.6, near), 950)
    with f.world() as p:
        lake_cut(p, t, -11)
        ground(p)
        p.box(-60, 30, 640, 36, CREAM)
        p.poly([(905, -586), (1500, -586), (1500, -1000), (905, -1000)], TEAL)
        bore(p)
        radial(p, lift=20 * k)
        flow(p, t, 1, .46, 0, 62, 62 + (LONG[-1] - 62) * k)
        if k > .96:
            with p.clip([(930, -586), (1500, -586), (1500, 0), (930, 0)]):
                spout(p, 925, -598, t, .55, 0, 1, 1.)
        for n, x in enumerate((640, 760, 880)):                                                  # a street of trucks on the lining of the floor
            if near > 0:
                lorry(p, 690 + (n - 1) * 62 + 14 * math.sin(t) * 0, -620.5, 1.4, [RUST, '#d9923c', WINE][n], 1)
        if near > 0:
            man(p, 742, -620.5, 6, 1, -1)
    pressed(f)
    if near > .5 and not f.clean:
        a, b = f.px(720, -620.5), f.px(720, -579.5)
        q = lambda s: ((s[0] - W / 2) / f.z + f.cx, f.cy - (s[1] - f.mid) / f.z)
        f.arrow(q(((a[0]), (a[1] + b[1]) / 2)), q(b), CREAM, 14, near)
        f.arrow(q(((a[0]), (a[1] + b[1]) / 2)), q(a), CREAM, 14, near)
        f.s.text('41 FT', a[0] + 34, (a[1] + b[1]) / 2 + 48, 150, col(CREAM)[:3], near, align='l', outline=.12, family='Bebas Neue')
    title(f, i, 'SPILLWAY', 330, 220)


def s5(f, i):
    """The ground shakes. Birds leave, stones fall, the jet coughs."""
    t, u = f.t, wind(f, i)
    shake = at(f, i, .36, .3)
    cough = 1 - .55 * shake * max(0, math.sin(t * 9)) ** 2
    gorge(f, mix(120, 190, u) + 7 * shake * math.sin(t * 73), mix(300, 240, u) + 6 * shake * math.sin(t * 61), mix(1.05, 1.35, u), 940, DUSK, sun=(300, 430), jet=.95 * cough, red=.0, dark=.18)
    with f.world() as p:
        r = np.random.default_rng(7)
        for a, b, c in r.random((34, 3)):                                                        # stones
            q = (a + t * .7) % 1
            x = 560 - 150 * q * b
            p.poly([(x + (9 + 12 * c) * math.cos(m + t * 5 * (b - .5)), 620 - 760 * q * q * (.6 + .5 * b) + (9 + 12 * c) * math.sin(m + t * 5 * (b - .5))) for m in (0, 1.3, 2.4, 3.9, 5.1)], ['#561a2c', WINE, RUST][int(c * 2.9)], shake)
        for n in range(3):                                                                       # the sound in the rock
            q = (t * 1.3 + n / 3) % 1
            p.line([(430 + (60 + 300 * q) * math.cos(a), 170 + (60 + 300 * q) * math.sin(a)) for a in np.linspace(-.5, 2.2, 20)], CREAM, 13 * (1 - q), shake * (1 - q))
        for n in range(11):
            x, y = -330 + 60 * n + 150 * f.since(i), 690 + 34 * math.sin(n * 2.1) + 90 * f.since(i) * (.5 + .1 * (n % 4))
            w = 22 * math.sin(t * 13 + n)
            p.line([(x - 26, y + w), (x, y), (x + 26, y + w)], PLUM, 7, shake)
    pressed(f)
    f.big(i, 'RUMBLE', y=340 + 9 * math.sin(t * 50) * shake, size=260, colour=CREAM, delay=1.1)


def lampcone(p, x, y, a, n, spread=.34, tone='#ffe2a0', k=.5):
    for m in range(5):
        q = spread * (1 - m * .17)
        p.poly([(x, y), (x + n * math.cos(a - q), y + n * math.sin(a - q)), (x + n * math.cos(a + q), y + n * math.sin(a + q))], tone, k / 5)


def s6(f, i):
    """A cart on a steel rope, three men, and a very long slope."""
    t, u = f.t, wind(f, i)
    s = mix(150, 320, ss(u))
    x, y = pipe(s, -20.5)
    z = mix(14.5, 17, u)
    cut(f, x + 5, y + 7, z, 960, DUSK)
    with f.world() as p:
        ground(p, .45)
        bore(p, inside='#1c0b1a')
        for q in np.arange(90, LONG[-1], 20):                                                     # joints in the lining
            p.line([pipe(q, -20.5), pipe(q, 20.5)], '#4a2338', .5)
        p.line([pipe(q, -20.3) for q in np.arange(60, ELBOW + 60, 8)], '#5a8f92', .8)
        p.line([pipe(60, -11), pipe(s - 6, -14)], '#c9b48e', .35)
        a = math.atan2(-PIPE[20][1] + PIPE[12][1], PIPE[20][0] - PIPE[12][0])
        with p.at(x, y, -math.degrees(a) + 1.5 * math.sin(t * 7)):
            p.box(-8, 1.6, 8, 2.6, '#d9923c')
            p.line([(-8, 2.4), (-8, 6.4), (8, 6.4), (8, 2.4)], '#d9923c', .5)
            for q in (-5.6, 5.6):
                p.disc(q, 1.1, 1.1, PLUM)
                p.disc(q, 1.1, .45, CREAM)
        for n, q in enumerate((-4.6, 0, 4.6)):
            X, Y = pipe(s + q, -17.9)
            man(p, X, Y, 6.2, n, 1, arms=((-22 - 8 * math.sin(t * 2 + n), -14), (-50, -10)), lean=14, hat=CREAM)
            lampcone(p, X + 1.6, Y + 5.6, -.96 + .05 * math.sin(t * 1.7 + n), 70, .22, k=.30)
            p.disc(X + 1.2, Y + 5.7, .5, '#fff6d8')
    pressed(f)
    title(f, i, 'GOING DOWN', 320, 180)


def craters(p, size, grow=None, rock=True, seed=3):
    """Holes that the water dug in the floor, small ones above, big ones below."""
    r = np.random.default_rng(seed)
    for n, (s, d, w) in enumerate(HOLES):
        k = size if grow is None else size * grow[n]
        if k <= 0:
            continue
        pts = []
        for j, v in enumerate(np.linspace(-1, 1, 15)):
            deep = (1 - v * v) ** .6 * (1 + .18 * r.normal())
            pts.append(pipe(s + v * w * k * .9, -20.5 - 3.2 * 0 - d * k * deep))
        rim = [pipe(s + w * k * .92, -18.2), pipe(s - w * k * .92, -18.2)]
        p.poly(pts + rim, '#1c0b1a')
        p.line(pts, CREAM if k * d < 3.4 else ORANGE, .8)


def s7(f, i):
    """Light falls on the floor: a chain of holes."""
    t, u = f.t, wind(f, i)
    x, y = pipe(ELBOW - 66, -12)
    cut(f, mix(x - 16, x + 12, u), mix(y + 26, y - 8, u), mix(10.5, 9.6, u), 940, DUSK)
    with f.world() as p:
        ground(p, .45)
        bore(p, inside='#1c0b1a')
        for q in np.arange(90, LONG[-1], 20):
            p.line([pipe(q, -20.5), pipe(q, 20.5)], '#4a2338', .5)
        craters(p, .55, [eo(cl((f.since(i) - .15 - .30 * n) / .3)) for n in range(5)])
        for n, s in enumerate((ELBOW - 138, ELBOW - 76, ELBOW + 42)):
            X, Y = pipe(s, -20.3)
            X2, Y2 = pipe([HOLES[0][0], HOLES[2][0], HOLES[4][0]][n], -22)
            man(p, X, Y, 6.4, n, 1 if n < 2 else -1, arms=((-20, -24), (-60, -30)), lean=10 if n < 2 else 4, hat=CREAM)
            lampcone(p, X + (1.4 if n < 2 else -1.4), Y + 5.2, math.atan2(Y2 - Y - 5, X2 - X), 46, .24, k=.42)
            p.disc(X + (1.2 if n < 2 else -1.2), Y + 5.6, .5, '#fff6d8')
    pressed(f)
    title(f, i, 'FIVE HOLES', 320, 200, delay=1.3)


def stream(p, t, x0, x1, y0, y1, speed, bump=None, tone=(TEAL, '#2b9094', AQUA, CREAM), n=60, seed=2, w=.02):
    """Fast water over a floor, in straight flat strokes that climb over a bump (x, height, width)."""
    p.box(x0, y0, x1, y1, tone[0])
    r = np.random.default_rng(seed)
    over = lambda x, h: y0 + h * (y1 - y0) + (bump[1] * 1.15 * math.exp(-((x - bump[0]) / bump[2]) ** 2) * (1 - h) ** 1.4 if bump else 0)
    for a, b, c in r.random((n, 3)):
        h = b ** 1.5
        x = x0 + ((a * (x1 - x0) + t * speed * (.7 + .5 * h)) % (x1 - x0))
        l = (x1 - x0) * (.08 + .16 * c)
        p.line([(q, over(q, h)) for q in np.linspace(x, x + l, 9)], tone[1 + int(c * 2.99)], w * (.5 + 1.2 * c) * (1 + h))


def pencil(p, x, y, r):
    """A yellow pencil, seen on its end."""
    hexa = [(x + r * math.cos(a), y + r * math.sin(a)) for a in np.arange(0, 6.2, math.pi / 3)]
    p.poly(hexa, '#e8a82a')
    p.poly(hexa[:3] + [(x, y)], '#f6cf62')
    p.disc(x, y, r * .74, '#e2b47a')
    p.disc(x, y, r * .28, PLUM)


def s8(f, i):
    """Inches: a crust of lime on the floor of the tunnel, as high as a pencil is thick."""
    t, u = f.t, wind(f, i)
    f.view(mix(.10, .02, u), mix(.34, .22, u), mix(640, 820, u), mid=960)
    with f.world() as p:
        p.box(-3, -3, 3, 3, TEAL)
        stream(p, t, -2, 2, 0, 1.5, 7, (0, .25, .22), n=70)
        p.poly([(-3, 0), (3, 0), (3, -3), (-3, -3)], STONE)
        p.box(-3, -.05, 3, 0, CREAM)
        r = np.random.default_rng(5)
        for a, b, c in r.random((120, 3)):
            p.disc(-1.2 + 2.4 * a, -.08 - 1.2 * b, .008 + .03 * c, [SHADE, '#a38a68', '#d2bc90'][int(c * 2.9)], squash=.7)
        p.poly(curve([(-.30, 0), (-.20, .10), (-.08, .22), (.04, .25), (.14, .20), (.20, .08), (.26, 0), (0, -.03)], 8), CREAM)
        p.poly(curve([(.02, .24), (.14, .20), (.20, .08), (.26, 0), (.08, .0), (.06, .12)], 8), SHADE)
        k = eo(at(f, i, .48, .5))
        pencil(p, mix(1.2, .50, k), .139, .139 / math.cos(math.pi / 6))
        q = at(f, i, .62, .3)
        for y in (0, .25):
            p.line([(-.62, y), (.78, y)], RUST, .012, q, dash=[.05, .035])
    pressed(f)
    tag(f, '¼ INCH', .08, .40, 170, at(f, i, .62, .3))
    title(f, i, 'ONE BUMP', 330, 220)


def s9(f, i):
    """Behind the bump the water tears; the holes in it fall together and hit the floor."""
    t, u = f.t, wind(f, i)
    f.view(mix(.25, .45, u), mix(.24, .16, u), mix(700, 760, u), mid=940)
    hit = at(f, i, .55, .3)
    f.shake(5 * hit * (1 if math.sin(t * 40) > 0 else .2))
    with f.world() as p:
        p.box(-3, -3, 3, 3, TEAL)
        stream(p, t, -2, 2.4, 0, 1.5, 10, (0, .25, .22), n=80)
        pits = [(0.45, .07), (.66, .10), (.90, .13), (1.14, .10)]
        floor = []
        for x in np.arange(-3, 3.02, .02):
            d = sum(h * hit * math.exp(-((x - c) / .075) ** 2) * (1 + .25 * math.sin(x * 90)) for c, h in pits)
            floor.append((x, -d))
        p.poly(floor + [(3, -3), (-3, -3)], STONE)
        p.line(floor, CREAM, .03)
        r = np.random.default_rng(5)
        for a, b, c in r.random((120, 3)):
            p.disc(-.8 + 2.6 * a, -.2 - 1.2 * b, .008 + .03 * c, [SHADE, '#a38a68', '#d2bc90'][int(c * 2.9)], squash=.7)
        p.poly(curve([(-.30, 0), (-.20, .10), (-.08, .22), (.04, .25), (.14, .20), (.20, .08), (.26, 0), (0, -.03)], 8), CREAM)
        for n in range(22):                                                                       # bubbles: born, carried, crushed
            a = (n * .618 + t * 1.15) % 1
            x = mix(.16, 1.30, a) + .03 * math.sin(n * 7)
            y = mix(.20, .05, a) + .05 * math.sin(n * 3.1) * (1 - a)
            size = .085 * math.sin(math.pi * min(1, a * 1.35)) ** .7 * (1 + .3 * math.sin(n * 5)) if a < .74 else 0
            if size > 0:
                flat = 1 - .55 * cl((a - .5) / .22)
                p.disc(x, y, size, '#0f3f48', edge=CREAM, ew=.014, squash=flat)
                p.disc(x - size * .3, y + size * .32, size * .22, CREAM)
            elif a < .86:
                q = (a - .74) / .12
                for m in range(7):
                    g = m * .9 + n
                    p.line([(x + .02 * math.cos(g), y + .02 * math.sin(g)), (x + (.04 + .12 * q) * math.cos(g), y + (.04 + .12 * q) * math.sin(g))], '#ffd27a' if m % 2 else CREAM, .016 * (1 - q) + .004)
                p.poly([(x - .02, y + .03), (x + .02, y + .03), (x, -.06 * hit)], CREAM)
        for a, b, c in r.random((40, 3)):                                                         # chips
            q = (a + t * 1.6) % 1
            x = .5 + .7 * b + q * .8
            p.poly([(x + .03 * (.4 + c) * math.cos(m + t * 9), .02 + .5 * q * (1.1 - q) * (.4 + c) + .03 * (.4 + c) * math.sin(m + t * 9)) for m in (0, 2, 4)], STONE, hit)
    pressed(f)
    title(f, i, 'TINY HAMMERS', 330, 180, delay=1.9)


def s10(f, i):
    """One hole throws the water at the next piece of floor."""
    t, u = f.t, wind(f, i)
    s = mix(ELBOW - 108, ELBOW - 6, ss(u))
    x, y = pipe(s, -14)
    cut(f, x, y, mix(10.5, 6.6, u), 930, DUSK)
    f.shake(3)
    grow = [mix(.35, 1, eo(cl((f.since(i) + .2 - .34 * n) / .6))) for n in range(5)]
    with f.world() as p:
        ground(p, .35)
        bore(p)
        flow(p, t, 1, .62, 0)
        craters(p, .9, grow)
        for n, (h, d, w) in enumerate(HOLES):                                                     # whirls
            if grow[n] > .4:
                X, Y = pipe(h, -20.5 - d * .30 * grow[n])
                for m in range(3):
                    R = w * .55 * grow[n] * (1 - .28 * m)
                    p.line([(X + R * math.cos(a), Y + R * .62 * math.sin(a)) for a in np.linspace(t * 13 + m, t * 13 + m + 4.4, 16)], [CREAM, AQUA, '#4fa6a2'][m], 1.0)
        r = np.random.default_rng(4)
        for a, b, c in r.random((60, 3)):
            q = (a + t * 1.3) % 1
            h = HOLES[int(b * 4.99)]
            X, Y = pipe(h[0] + 70 * q, -18 + 26 * q * (1.2 - q) * (.4 + c))
            p.poly([(X + (.6 + 1.6 * c) * math.cos(m + t * 7), Y + (.6 + 1.6 * c) * math.sin(m + t * 7)) for m in (0, 2, 4)], STONE if c < .6 else ORANGE)
    pressed(f)


def rim(f, level, boards=0., wood=True, tunnel=0., car=False, wave=1., people=()):
    """Cut through a gate at the very top: lake, gate, what stands on it, and the road on the dam behind."""
    t = f.t
    with f.world() as p:
        mesas(p, 12, '#d98a50', 5, 30, -120, 160, 30, '#c8703e')
        mesas(p, 6, RUST, 8, 20, -120, 160, 42, '#a63c26')
        p.box(-120, -200, 160, 0, '#d9c296')                                                      # the dam, behind the cut
        p.box(-120, -2.4, 160, 0, CREAM)
        p.box(-120, -4.4, 160, -2.4, SHADE)
        for x in np.arange(-118, 160, 9):
            p.box(x, 0, x + .6, 3.2, CREAM)
        p.box(-120, 2.8, 160, 3.4, CREAM)
        for x in np.arange(-116, 160, 17):
            p.line([(x, -4.4), (x, -200)], SHADE, .5)
        if car:
            x = -60 + 22 * f.since(f.i)
            p.box(x - 8, 1.6, x + 8, 4.6, WINE, r=.6)
            p.box(x - 4, 4.4, x + 5, 7.2, WINE, r=.8)
            p.box(x - 3, 4.8, x + 4, 6.6, '#f7dca0', r=.3)
            for q in (-5, 5):
                p.disc(x + q, 1.5, 1.5, PLUM)
        top = [(x, level + wave * (.45 * math.sin(x * .35 + t * 2.6) + .25 * math.sin(x * .8 - t * 3.7))) for x in np.arange(-120, -20, 1.)]
        p.poly(top + [(-20, -200), (-120, -200)], TEAL)
        p.line(top, CREAM, .7)
        ripple(p, -118, -24, level - 4, '#4fa6a2', .7, t, 8, 4.6, .9, 2, 7)
        p.poly([(-34, -70), (-20, -67.5), (40, -67.5), (160, -150), (160, -300), (-120, -300), (-120, -130), (-60, -84)], '#a93f26')
        strata(p, [(-34, -72), (-20, -69.5), (40, -69.5), (160, -150), (160, -300), (-120, -300), (-120, -130), (-60, -84)], [RUST, '#a93f26', '#933322'], -300, -66, 3)
        p.poly([(-34, -72), (-20, -67.5), (40, -67.5), (40, -72)], STONE)
        x, y = radial(p, lift=tunnel, board=boards, wood=wood)
        for fn in people:
            fn(p, x, y)
    return x, y


def s11(f, i):
    """With the gate shut, half a foot is left."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .05, .6)
    z = at(f, i, .48, .7)
    rings(f, 860, 240, DAY)
    f.view(mix(-18, -24, z), mix(-34, -14, z), math.exp(mix(math.log(13), math.log(46), z)), mid=900)
    rim(f, mix(-18.5, -15.5, at(f, i, .1, 1.6)), tunnel=12 * (1 - k), wave=mix(1, .55, z))
    with f.world() as p:
        if z > .5:
            for n in range(20):                                                                    # the first slop over the edge
                q = (n / 20 + t * .8) % 1
                p.disc(-22 + 5.5 * q, -14.8 + 2.0 * q * (1 - q) * 2 - 6 * q * q, .16 + .1 * (n % 3), CREAM, .9)
    pressed(f)
    tag(f, '6 INCHES', -24, -11.0, 230, at(f, i, .58, .3))


def s12(f, i):
    """The boards go up, one sheet after the other."""
    t, u = f.t, wind(f, i)
    f.view(mix(-1.5, 1.2, u), mix(-.9, -.4, u), mix(50, 56, u), mid=1000)
    n = mix(1.6, 9, ss(cl(f.since(i) / 2.1)))
    def crew(p):
        carpenter(p, -5.2, -3.5, t, 0, 1, 2.4)
        carpenter(p, .8, -3.5, t, 2, 1, 2.0, 6.2)
        man(p, 7.6, -3.5, 5.9, 3, -1, arms=((30, 50), (10, 40)))
    fence(f, level=-.35, count=n, wave=.35, men=[crew], sky=DUSK, sun=(250, 330))
    pressed(f)
    title(f, i, '4 FEET', 320, 250)


def s13(f, i):
    """The mouth of the tunnel: white water, then amber, then red."""
    t, u = f.t, wind(f, i)
    red = at(f, i, .58, 1.1)
    gorge(f, mix(300, 285, u), mix(190, 150, u), mix(2.1, 2.5, u), 900, DAY, sun=(200, 200), jet=mix(.6, 1.45, at(f, i, .1, 1.)), red=red)
    with f.world() as p:
        for n, x in enumerate((205, 232)):
            man(p, x, 74, 34, n, 1, arms=((20 + 20 * red, 50), (-70, -50)), hat=CREAM)
    pressed(f)
    f.big(i, 'JUNE 28' if red < .3 else 'RED', y=330, size=230 if red < .3 else 330, colour=CREAM if red < .3 else '#ff8a5a', delay=.05 if red < .3 else -3)


def s14(f, i):
    """Under the lining there is only red sandstone, and it is going down the river."""
    t, u = f.t, wind(f, i)
    x, y = pipe(ELBOW - 20, -20)
    cut(f, mix(x - 6, x + 22, u), mix(y - 8, y - 12, u), mix(7.4, 6.4, u), 900, DUSK)
    f.shake(6)
    k = ss(u)
    with f.world() as p:
        ground(p, .62)
        bore(p, tone='#d8c39a')
        flow(p, t, 1, .72, 1.)
        hole(p, mix(.45, .95, k), t, .85)
        r = np.random.default_rng(8)
        for a, b, c in r.random((40, 3)):                                                         # blocks of sandstone
            q = (a + t * .9) % 1
            X, Y = pipe(ELBOW - 30 + 190 * q, -24 + 40 * q * (1.1 - q) * (.3 + b))
            R = 1.5 + 5.5 * c ** 2
            p.poly([(X + R * (1 + .25 * math.sin(m * 9)) * math.cos(m + t * 6 * (b - .5)), Y + R * math.sin(m + t * 6 * (b - .5))) for m in np.arange(0, 6.2, .9)], ['#933322', '#cc6434', '#7c2634'][int(b * 2.9)])
    pressed(f)
    tag(f, 'CONCRETE', *pipe(ELBOW - 96, 30), 110, at(f, i, .05, .3))
    tag(f, 'CANYON', *pipe(ELBOW + 2, -64), 170, at(f, i, .52, .3), '#ffb27a')


def hole(p, k, t=0., red=0., wet=True):
    """The big one: 35 feet deep and 134 feet long when it was measured."""
    r = np.random.default_rng(3)
    pts = []
    for v in np.linspace(-1, 1, 23):
        deep = (1 - abs(v) ** 2.3) * (1 + .09 * r.normal())
        pts.append(pipe(ELBOW - 6 + v * 67 * k, -20.5 - 35 * k * deep))
    lip = [pipe(ELBOW - 6 + v * 67 * k, -19) for v in np.linspace(1, -1, 20)]
    p.poly(pts + lip, mix_hex('#1c0b1a', '#c04426', red * .9) if wet else '#1c0b1a')
    p.line(pts, ORANGE, 1.1)
    if wet:
        for m in range(4):
            X, Y = pipe(ELBOW - 6, -30 * k)
            R = 30 * k * (1 - .2 * m)
            p.line([(X + R * 1.5 * math.cos(a), Y + R * .55 * math.sin(a)) for a in np.linspace(t * 9 + m, t * 9 + m + 4, 18)], ['#f0a06a', '#e2643a', '#8c2a22', CREAM][m], 1.6)


def s15(f, i):
    """Steel takes the place of wood, twice as high."""
    t, u = f.t, wind(f, i)
    f.view(mix(-.6, .6, u), mix(.6, 2.2, u), mix(50, 43, u), mid=1000)
    k = at(f, i, .16, 1.6)
    def crane(p):
        for n in range(-4, 5):
            q = cl(k * 10.5 - (n + 4))
            if q > 0:
                with p.at(0, (1 - eo(q)) * 9):
                    board(p, n * 4 - 2, n * 4 + 1.94, 8, False, n + 20)
                    if 0 < q < 1:
                        p.line([(n * 4, 8), (n * 4, 30)], PLUM, .14)
        for a, x in ((0, -6.4), (1, 3.4)):
            kx = (t * 3 + a * .5) % 1
            man(p, x, -3.5, 6.1, a + 1, 1 if a else -1, arms=((12, 26), (-10, 16)))
            sx = x + (2.3 if a else -2.3)
            for m in range(7):
                g = m * .9 + t * 20
                p.line([(sx, .5), (sx + .7 * math.cos(g), .5 + .7 * math.sin(g))], '#ffe08a' if m % 2 else CREAM, .08)
    fence(f, level=mix(.6, 4.6, ss(u)), count=9, wave=.3, men=[crane], sun=(800, 300))
    pressed(f)
    title(f, i, '8 FEET OF STEEL', 320, 150, delay=1.5)


def s16(f, i):
    """The lake stands still, under the road."""
    t, u = f.t, wind(f, i)
    rings(f, 250, 300, DUSK)
    f.view(mix(-34, -30, u), mix(-11, -8, u), mix(21, 25, u), mid=940)
    lv = mix(-9.5, -6.66, eo(cl(f.since(i) / 1.4)))
    def guard(p, x, y):
        man(p, x + 8, 3.4 - 3.4, 6, 2, -1, arms=((-20, 30), (-80, -60)))
        man(p, x + 15, 0, 6, 0, -1, arms=((-60, -40), (-80, -60)))
    rim(f, lv, 8, False, car=True, wave=mix(1, .25, u), people=[guard])
    pressed(f)
    k = at(f, i, .46, .35)
    with f.world() as p:
        for w, tone in ((.75, PLUM), (.36, CREAM)):
            p.line([(-46, lv), (-46, mix(lv, 0, k))], tone, w, k)
            for y in (lv, mix(lv, 0, k)):
                p.line([(-47.3, y), (-44.7, y)], tone, w, k)
    tag(f, '6.6 FT', -37, -3.3, 160, k, dy=52)
    title(f, i, 'IT STOPS', 330, 250)


def house(p, x, y, s=1., turn=0.):
    """A family house of two floors, 36 feet wide."""
    with p.at(x, y, turn, s):
        p.box(-18, 0, 18, 17, CREAM)
        for h in np.arange(1.5, 17, 1.5):
            p.line([(-18, h), (18, h)], '#dcc79c', .25)
        p.poly([(-21, 16.4), (-12, 27), (12, 27), (21, 16.4)], WINE)
        p.poly([(-7, 16.4), (0, 24), (7, 16.4)], CREAM)
        p.box(9, 22, 13, 32, '#a93f26')
        p.box(-2.2, 0, 2.2, 7.4, RUST)
        for a in (-12, 12):
            for h in (2.4, 10.2):
                p.box(a - 3, h, a + 3, h + 5, '#f6c95c')
                p.box(a - .2, h, a + .2, h + 5, WINE)
                p.box(a - 4.2, h, a - 3.1, h + 5, '#2f7a80')
                p.box(a + 3.1, h, a + 4.2, h + 5, '#2f7a80')
        p.box(-2, 11, 2, 15.4, '#f6c95c')


def s17(f, i):
    """Dry again. The men are very small."""
    t, u = f.t, wind(f, i)
    x, y = pipe(ELBOW - 6, -36)
    cut(f, mix(x + 4, x + 8, u), mix(y + 24, y + 14, u), mix(6.6, 7.0, u), 930, DUSK)
    drop = cl((f.since(i) - .60 * (f.q[i][1] - f.q[i][0])) / .7)
    with f.world() as p:
        ground(p, .25)
        bore(p, inside='#2b1224')
        hole(p, 1., wet=False)
        bottom = pipe(ELBOW - 6, -54)
        if drop > 0:
            house(p, bottom[0] + 2, bottom[1] + 74 * (1 - drop * drop), 1.0, 9 * (1 - drop) * math.sin(t * 5) + 2)
        for n, s in enumerate((ELBOW - 92, ELBOW + 78, ELBOW + 90)):
            X, Y = pipe(s, -20.3)
            man(p, X, Y, 6.2, n, 1 if n == 0 else -1, arms=((-10 + 50 * (drop > 0), -14 + 60 * (drop > 0)), (-60, -30)), hat=CREAM)
            if drop <= 0:
                lampcone(p, X + (1.4 if n == 0 else -1.4), Y + 5.2, -1.15 if n == 0 else math.pi + .25, 60, .3, k=.4)
    pressed(f)
    k = at(f, i, .34, .4) * (1 - at(f, i, .58, .2))
    a, b = pipe(ELBOW - 6, -21), pipe(ELBOW - 6, -54)
    f.arrow(a, b, CREAM, 16, k)
    tag(f, '35 FT', a[0] + 12, (a[1] + b[1]) / 2, 190, k, dy=50, dx=150)
    title(f, i, 'THE HOLE', 320, 230, until=i)


def s18(f, i):
    """A ring cut into the tunnel: air is drawn in under the water."""
    t, u = f.t, wind(f, i)
    rings(f, 900, 100, COOL)
    k = at(f, i, .36, .7)
    f.view(mix(3, 6, u), mix(3.0, 2.0, u), mix(46, 52, u), mid=880, turn=0)
    with f.world() as p:
        p.c.rotate(math.radians(-24))
        p.box(-60, -60, 60, 60, '#a93f26')
        strata(p, [(-60, -60), (60, -60), (60, 0), (-60, 0)], [RUST, '#a93f26', '#933322', '#c95a30'], -60, -3, 4)
        p.box(-60, 0, 60, 14, '#2b1224')
        p.box(-60, -3, 60, 0, STONE)
        p.box(-60, -.25, 60, 0, CREAM)
        lift = lambda x: 0 if x < 0 else 2.4 * k * (1 - math.exp(-x / 2.)) * math.exp(-max(0, x - 7) / 7)
        xs = np.arange(-30, 40, .6)
        top = [(x, 7.0 + lift(x) * .5 + .25 * math.sin(x * .8 - t * 18)) for x in xs]
        p.poly([(x, lift(x) + .02) for x in xs] + top[::-1], TEAL)
        r = np.random.default_rng(4)
        for a, b, c in r.random((46, 3)):
            x = -30 + ((a * 70 + t * 46) % 70)
            h = .5 + 6 * b
            p.line([(q, lift(q) * (1 - b * .5) + h) for q in np.linspace(x, x + 4 + 5 * c, 7)], [AQUA, '#4fa6a2', CREAM][int(c * 2.9)], .16 + .16 * c)
        p.poly([(-2.6, 0), (0, .55), (0, 0)], CREAM)                                              # the small ramp
        p.box(0, -4, 4, 0, '#2b1224')
        p.line([(0, 0), (0, -4), (4, -4), (4, 0)], CREAM, .22)
        for n in range(44):                                                                        # air
            q = (n * .618 + t * .9) % 1
            if q < .35:
                x, y = 2 + .8 * math.sin(n * 3 + t * 4), -3.6 + 4 * q / .35
            else:
                v = (q - .35) / .65
                x, y = 2.4 + 20 * v, .3 + lift(2 + 20 * v) * .55 + 2.6 * v * (math.sin(n * 2.3) * .5 + .5)
            p.disc(x, y, .20 + .16 * (n % 3), '#eaf6ea', .95 * k, edge='#7cc4b8', ew=.07)
        for n in range(3):
            q = (t * 1.1 + n / 3) % 1
            p.line([(-9 + 9 * q + m, 11.6 - 0 * q) for m in (0, 1.6)], '#eaf6ea', .4, 0)
    pressed(f)
    if not f.clean:
        f.s.text('AIR', *f.px(3.6, -5.4), 220, col(CREAM)[:3], k, outline=.12, family='Bebas Neue')
    title(f, i, 'ONE SLOT', 320, 230)


def s19(f, i):
    """Hoover Dam at dusk."""
    t, u = f.t, wind(f, i)
    rings(f, 540, 560, DUSK, 170, 190)
    f.view(0, mix(330, 380, u), mix(1.16, 1.3, u), mid=1000)
    top = 560
    with f.world() as p:
        mesas(p, 560, '#5a2440', 6, 130, -900, 900, 150, '#4a1c38')
        for x in (-250, -110, 110, 250):                                                          # the four towers in the lake
            y = 530 if abs(x) < 200 else 550
            p.box(x - 24, y, x + 24, y + 150, '#f0c680')
            p.box(x + 6, y, x + 24, y + 150, '#bf7a48')
            p.box(x - 30, y + 150, x + 30, y + 162, CREAM)
            p.box(x - 16, y + 162, x + 16, y + 178, '#ffd98a')
            for q in (-14, -2, 10):
                p.box(x + q, y + 20, x + q + 4, y + 140, '#a3582e')
        edge = lambda y: 128 + 300 * (y / top) ** 1.25
        face = [(-edge(y), y) for y in range(0, top + 1, 28)] + [(x, top + 10 * math.cos(x / 300)) for x in np.linspace(-edge(top), edge(top), 20)] + [(edge(y), y) for y in range(top, -1, -28)]
        with p.clip(face):
            p.box(-700, -10, 700, 700, '#f3d9a8')
            for x0, x1, tone in ((-700, -250, '#b9814e'), (-250, -110, '#d9ab72'), (150, 290, '#d9ab72'), (290, 700, '#a3623c')):
                p.poly([(x0, 700), (x1, 700), (x1 * .36, -10), (x0 * .36, -10)], tone)
            for y in range(50, 560, 50):
                p.line([(-700, y + 12), (0, y), (700, y + 12)], '#8a5236', 1.1, .35)
        p.box(-edge(top) - 20, top - 4, edge(top) + 20, top + 13, CREAM)
        for x in (-150, 0, 150):                                                                   # towers on the crest
            p.box(x - 17, top + 6, x + 17, top + 56, CREAM)
            p.box(x + 4, top + 6, x + 17, top + 56, '#bf7a48')
        for s in (-1, 1):                                                                           # two power houses along the river
            p.poly([(s * 128, -10), (s * 128, 66), (s * 330, 40), (s * 420, -190), (s * 300, -190)], '#e0b27a' if s < 0 else '#b9814e')
            p.poly([(s * 128, 66), (s * 330, 40), (s * 340, 52), (s * 128, 80)], CREAM)
            for k in range(6):
                p.box(min(s * (146 + 27 * k), s * (160 + 27 * k)), 4 - 7 * k, max(s * (146 + 27 * k), s * (160 + 27 * k)), 46 - 5 * k, '#ffd98a')
        for s in (-1, 1):
            wall = [(s * 1300, 800), (s * 540, 790), (s * 520, 640), (s * 432, 585), (s * 400, 420), (s * 330, 250), (s * 285, 90), (s * 330, 20), (s * 420, -200), (s * 460, -700), (s * 1300, -700)]
            strata(p, wall, ['#561a2c', '#4a162a', '#6c2030', '#3a1226'] if s < 0 else ['#3a1226', '#4a162a', '#2e0e20', '#561a2c'], -700, 800, 15 + s, 0, '#2a0c1c')
        p.poly([(-128, -6), (128, -6), (300, -190), (420, -700), (-420, -700), (-300, -190)], TEAL)
        ripple(p, -250, 250, -60, '#f0c680', 5, t, 11, 46, .8, 3, 50)
        for s in (-1, 1):
            p.lamp(s * 210, 30, 150, '#ffd98a', .3)
    k = at(f, i, .25, .5)
    with f.world() as p:                                                                            # a look inside
        x, y, R = 255, -120, 150 * k
        if k > 0:
            p.disc(x, y, R + 12, CREAM)
            ring_ = [(x + R * math.cos(a), y + R * math.sin(a)) for a in np.linspace(0, 6.28, 40)]
            with p.clip(ring_):
                p.box(x - 200, y - 200, x + 200, y + 200, '#933322')
                with p.at(x, y, -24):
                    p.box(-300, 0, 300, 90, '#2b1224')
                    p.box(-300, -26, 300, 0, STONE)
                    p.poly([(-300, 4), (-4, 4), (40, 24), (120, 14), (300, 4), (300, 58), (-300, 58)], TEAL)
                    p.box(0, -36, 34, 0, '#2b1224')
                    for n in range(26):
                        q = (n * .618 + t * .9) % 1
                        p.disc(17 + 190 * max(0, q - .25), -30 + 120 * min(q, .25) + 20 * math.sin(n) * q, 5 + 2 * (n % 3), '#eaf6ea')
                    for n in range(9):
                        q = (n / 9 + t * .8) % 1
                        p.line([(-200 + 420 * q, 36 + 9 * math.sin(n * 2)), (-150 + 420 * q, 36 + 9 * math.sin(n * 2))], AQUA, 5)
    pressed(f)
    title(f, i, 'HOOVER DAM', 330, 200, delay=.0)


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]


def draw(f):
    SHOTS[f.i](f, f.i)


def cover(f):
    f.t = .30
    s0(f, 1)
    f.s.text('PLYWOOD', W / 2, 340, 300, col(CREAM)[:3], outline=.09, fit=1000)
    f.s.text('VS. A LAKE', W / 2, 1700, 260, col('#ff8a4a')[:3], outline=.10, fit=1000)


def sound(m):
    at_, end = m.at, lambda i: m.q[i][1]
    m.score('time', 0, at_(5), .9)
    m.score('tension', at_(5), at_(8), .8)
    m.score('clock', at_(8), at_(11), .9)
    m.score('time', at_(11), at_(13), 1.)
    m.score('fire', at_(13), at_(15), 1.)
    m.score('time', at_(15), at_(17), .9)
    m.score('tension', at_(17), at_(18), .5)
    m.score('dream', at_(18), m.seconds, .7)
    for n in range(7):                                                                            # hammers
        m.fx(m.knock(230), .30 + .476 * n, .8, -.4)
        m.fx(m.knock(290), .42 + .526 * n, .6, .5)
    m.fx(m.rush(at_(2), 200, 1300), 0, .4)
    m.fx(m.boom(1.6, 46), .02, .7)
    m.fx(m.groan(2.0, 54, 62), at_(1) + .3, .6)
    m.fx(m.whoosh(1.6, 200, 2400), at_(2) + 2.6, .5)
    m.fx(m.bell(2.0, 392), at_(2) + .1, .3)
    for n in range(12):
        m.fx(m.ping(88 + 2 * (n * 5 % 7), .4), at_(3) + .9 + .2 * n, .16, (n % 5) / 2.5 - 1)
    m.fx(m.rush(max(1., at_(4) - at_(3) - 1.2), 400, 3800), at_(3) + 1.2, .5)
    m.fx(m.groan(1.4, 70, 84), at_(4) + .4, .6)
    m.fx(m.rush(at_(5) - at_(4) - .8, 250, 3200), at_(4) + .8, .8)
    m.fx(m.rumble(at_(6) - at_(5) + .2, 95), at_(5), 2.2)
    for n in range(9):
        m.fx(m.boom(.9, 40), at_(5) + .9 + .17 * n, .7, (n % 3) - 1)
    m.fx(m.groan(2.4, 62, 48), at_(6) + .2, .5)
    for n in range(10):
        m.fx(m.clank(520), at_(6) + .3 + .26 * n, .14, .3)
    for n in range(5):
        m.fx(m.ping(64 - 2 * n, 1.2), at_(7) + .2 + .30 * n, .35)
        m.fx(m.boom(.9, 60 - 5 * n), at_(7) + .2 + .30 * n, .5)
    m.fx(m.rush(at_(10) - at_(8), 700, 5200), at_(8), .45)
    m.fx(m.tick(1500), at_(8) + 1.4, .8)
    for n in range(34):
        m.fx(m.knock(700 + 130 * (n * 7 % 5)), at_(9) + 1.3 + .085 * n, .34, (n * 5 % 9) / 4.5 - 1)
    for n in range(5):
        m.fx(m.crack(), at_(10) + .1 + .34 * n, .4 + .1 * n, (n % 3) / 2 - .5)
    m.fx(m.rush(at_(11) - at_(10), 200, 2400), at_(10), .9)
    m.fx(m.clank(130), at_(11) + .5, .9)
    m.fx(m.boom(1.6, 42), at_(11) + .5, .8)
    m.fx(m.alarm(.5, 440), at_(11) + 1.9, .4)
    for n in range(9):
        m.fx(m.knock(250 + 40 * (n % 2)), at_(12) + .1 + .25 * n, .8, (n % 3) / 2 - .5)
    m.fx(m.rush(at_(15) - at_(13), 120, 2600), at_(13), 1.1)
    m.fx(m.rumble(at_(15) - at_(13), 100), at_(13), 1.4)
    m.fx(m.explosion(2.0), at_(13) + 2.3, .7)
    for n in range(7):
        m.fx(m.crack(), at_(14) + .1 + .36 * n, .5, (n % 3) - 1)
    for n in range(8):
        m.fx(m.clank(260 + 30 * (n % 3)), at_(15) + .5 + .17 * n, .45, (n % 5) / 2.5 - 1)
    m.fx(m.bell(2.6, 330), at_(16) + 1.1, .5)
    m.fx(m.rush(1.5, 200, 900), at_(16), .3)
    m.fx(m.ping(55, 2.4), at_(17) + .2, .5)
    m.fx(m.whoosh(.8, 300, 2000, False), at_(17) + 2.2, .6)
    m.fx(m.boom(2.0, 38), at_(17) + 3.0, 1.2)
    m.fx(m.crack(), at_(17) + 3.0, .7)
    m.fx(m.rush(at_(19) - at_(18), 900, 6000), at_(18), .6)
    for n in range(9):
        m.fx(m.ping(79 + 3 * (n % 4), .5), at_(18) + 1.0 + .15 * n, .2)
    m.fx(m.bell(2.4, 523), at_(19) + .1, .5)
    m.fx(m.bell(2.4, 784), at_(19) + .3, .3)
