"""Winchester Cathedral, 1905 to 1912: a diver works in black water under the walls, until they stand on concrete.

The whole story is a stained glass window: pieces of coloured glass between strips of lead, with the sun moving behind them.
Units are feet. y = 0 is the grass. Below it: old stones, beech logs, chalky clay, peat, gravel, chalk.
"""
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, MID, W, Art, cl, cloud_plate, col, eo, mix, ss
from kit.mind import curve, mix_hex

ID = 'winchester-diver-under-the-cathedral'
TOPIC = 'Winchester Cathedral'
STRUCTURE = 'Winchester Cathedral'
WORLD = 'Stained Glass'
TELLING = "One worker's shift"
KIND = 'cathedral'
COUNTRY = 'UK'
OPENING = 'person decides'
ENDING_KIND = 'fate'
TITLE = 'A Diver Went to Work Under This Cathedral for Five Years'
ABOUT = ('In 1905, Winchester Cathedral in England was cracking and sinking into a layer of peat, and the water under it could not be pumped out safely. '
         'So a diver, William Walker, worked in complete darkness under the walls, six hours a day, from 1906 to 1911, and laid bags of concrete by touch. '
         'He was part of a team of about 150 people, and masons built up the blocks and bricks on top of his work. Engineers still discuss how close the building really was to falling. '
         'Drawings are simplified.')
TAGS = ['Winchester Cathedral', 'William Walker', 'Diver', 'Engineering History', 'England']
SOURCES = [
    ('The cathedral: cracks wide enough for owls, six hours a day, up to 20 feet deep, total darkness, bare hands, lunch and pipe, 25,000 bags, 115,000 blocks, 900,000 bricks, team of 150',
     'https://www.winchester-cathedral.org.uk/our-heritage/famous-people/william-walker-the-diver-who-saved-the-cathedral/'),
    ('The diving company in 1911: beech trees of 1202, 8 1/2 feet of peat, why pumping was dangerous, pits, bags cut open, four layers, then masons',
     'https://tekniskkulturarv.dk/book/9b9b8ebc-e957-457a-960e-0ca858f21bd0?page=85'),
    ('Engineering Wonders of the World: how it sank, nearly 200 pounds of gear, the work step by step', 'https://tekniskkulturarv.dk/book/b6c06313-ea66-44ea-8a30-0744ab526135?page=334'),
    ('The Spectator, 20 July 1912: the King at Winchester, five and a half years, six hours a day', 'https://archive.spectator.co.uk/article/20th-july-1912/2/on-monday-the-king-and-queen-visited-winchester-an'),
    ('About 235 pits', 'https://ceramics.org/ceramic-tech-today/diver-saved-winchester-cathedral/'),
    ('The statue of 1964 with the wrong man, replaced in 2001', 'https://www.tes.com/news/statuesque-mistake'),
    ('The engineer Francis Fox and the statuette', 'https://www.winchesterheritageopendays.org/blog/2021/8/2/jfbhj9fla9s7ipe4fcunp3i89sc2j5'),
]
LINES = [
    ('This *cathedral* is sinking.|So they send for a *diver.*', None, .28),
    ('Winchester, England, 1905.|Some cracks|are wide enough for *owls.*', 'Winchester, England, nineteen oh five. Some cracks are wide enough for owls.', .28),
    ('Seven hundred years before,|builders laid *whole trees*|in wet ground, and built on top.', None, .26),
    ('Under the trees, there\'s *peat.*|It squeezes like a *sponge.*', None, .28),
    ('They dig down to fix it,|and water shoots *up.*', None, .26),
    ('Pump it out? The *sand* goes too,|and the walls come *down.*', None, .30),
    ('So the engineer|leaves the water *in,*|and calls *William Walker.*', None, .28),
    ('Every day, he puts on|*two hundred pounds*|of copper, lead, and rubber.', None, .26),
    ('He goes down a pit|under the wall, into|*twenty feet* of water.', None, .28),
    ("It's *black* down there.|No lamp helps. He works|with his *bare hands.*", None, .32),
    ('He digs out the peat,|down to hard *gravel.*', None, .26),
    ('He lays bags of *concrete,*|side by side, and cuts them open|with a *knife.*', None, .28),
    ('They set into *one stone.*|Now the pit can be pumped *dry,*|and bricklayers take over.', None, .30),
    ('Lunch.|He only takes off the *helmet,*|and lights a *pipe.*|To kill the germs, he thinks.', None, .28),
    ('*Six hours* a day.|More than *five years.*', None, .28),
    ('About *235* pits.|About *25,000* bags.', 'About two hundred thirty-five pits. About twenty-five thousand bags.', .30),
    ('In 1912, the *king* comes|to shake his hand.', 'In nineteen twelve, the king comes to shake his hand.', .28),
    ('Much later, he gets a *statue.*|With the *wrong man\'s* face.', None, .32),
    ("It's the *engineer.*", None, .40),
    ('They fixed that, too.|It took *37 years.*', 'They fixed that, too. It took thirty-seven years.', .10),
]
ENDING = 1.2
PACE = .99
TYPE = dict(family='Abril Fatface', edge='#0b0a10')
CAPTION = dict(family='Fira Sans SemiBold', size=70, colour='#fff8e2', strong='#ffcf4a', plate=('#0b0a10', .90), outline=0, shadow=False, y=1424)
LEAD, COBALT, NAVY, SKY, AQUA = '#0b0a10', '#1f56b8', '#142c70', '#5fa3e0', '#57b9c4'
RUBY, ROSE, AMBER, GOLD, CREAM = '#b8142e', '#e2647c', '#ee9a1c', '#ffd25a', '#f6efd6'
GREEN, MOSS, VIOLET, PLUM, BROWN = '#1f8f5c', '#7fa83a', '#6a3596', '#3a1a5c', '#7a4320'
COPPER, TAN, STEEL, SKIN, WHITE = '#dd7f34', '#c99a4e', '#8fa0b4', '#e9b88c', (1, 1, 1)


# --- glass and lead ------------------------------------------------------------------------------------
def at(f, i, u, span=.4):
    """0..1, eased, from the moment when the share u of line i has been spoken."""
    a, b = f.q[i]
    return ss((f.t - a - u * (b - a)) / span)


def wind(f, i):
    a, b = f.q[i]
    return cl((f.t - a) / (b - a + .2))


def title(f, i, text, y=330, size=210, colour=GOLD, delay=.05, until=None, sub=None):
    f.big(i, text, y=y, size=size, colour=colour, delay=delay, until=until, sub=sub)


TABLE = np.random.default_rng(11).random((4096, 3))


def die(i, j, seed):
    return TABLE[(i * 73 + j * 179 + seed * 331) % 4096]


def pane(p, pts, tone, cell=6., seed=1, lw=None, vary=.20, a=1., edge=True, tall=1.15):
    """A shape made of glass pieces. The pieces belong to the shape's own coordinates, so they travel with it."""
    xs, ys = [q[0] for q in pts], [q[1] for q in pts]
    lw = cell * .055 if lw is None else lw
    if cell:
        with p.clip(pts):
            i0, i1 = math.floor(min(xs) / cell) - 1, math.ceil(max(xs) / cell) + 1
            h = cell * tall
            j0, j1 = math.floor(min(ys) / h) - 1, math.ceil(max(ys) / h) + 1
            knot = {}
            for i in range(i0, i1 + 2):
                for j in range(j0, j1 + 2):
                    d = die(i, j, seed)
                    knot[i, j] = ((i + .62 * (d[0] - .5) + (.5 if j % 2 else 0)) * cell, (j + .62 * (d[1] - .5)) * h)
            for i in range(i0, i1 + 1):
                for j in range(j0, j1 + 1):
                    v = (die(i + 31, j + 17, seed)[2] - .5) * 2 * vary
                    c = mix_hex(tone, '#ffffff', v) if v > 0 else mix_hex(tone, '#000010', -v)
                    p.poly([knot[i, j], knot[i + 1, j], knot[i + 1, j + 1], knot[i, j + 1]], c, a, edge=LEAD, ew=lw)
    else:
        p.poly(pts, tone, a)
    if edge:
        p.line([*pts, pts[0]], LEAD, lw * 1.9, a)


def slab(p, x0, y0, x1, y1, tone, cell=6., seed=1, **more):
    pane(p, [(x0, y0), (x1, y0), (x1, y1), (x0, y1)], tone, cell, seed, **more)


def oval(x, y, rx, ry, n=36, a0=0., a1=2 * math.pi):
    return [(x + rx * math.cos(a), y + ry * math.sin(a)) for a in np.linspace(a0, a1, n, endpoint=a1 - a0 < 6.2)]


def halo(p, x, y, r, tones=(GOLD, AMBER, '#ffe9a0'), rays=18, turn=0., inner=.0):
    """Rays of glass around a head or a sun."""
    for k in range(rays):
        a, b = turn + 2 * math.pi * k / rays, turn + 2 * math.pi * (k + 1) / rays
        p.poly([(x + inner * math.cos(a), y + inner * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a)), (x + r * 1.02 * math.cos((a + b) / 2), y + r * 1.02 * math.sin((a + b) / 2)),
                (x + r * math.cos(b), y + r * math.sin(b)), (x + inner * math.cos(b), y + inner * math.sin(b))], tones[k % len(tones)], edge=LEAD, ew=r * .018)
    p.line(oval(x, y, r, r) + [(x + r, y)], LEAD, r * .045)


@functools.lru_cache(None)
def sheet_glass():
    """Hand-made glass: streaks, seeds and waves in the light that comes through."""
    r = np.random.default_rng(5)
    a = cv2.resize(r.normal(size=(H // 90, W // 9)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * .055
    a += cv2.resize(r.normal(size=(H // 40, W // 60)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * .05
    a += cv2.GaussianBlur(r.normal(size=(H, W)).astype(np.float32), (0, 0), 1.2) * .05
    for x, y, s in zip(r.integers(0, W, 340), r.integers(0, H, 340), r.uniform(1.5, 4, 340)):
        cv2.circle(a, (int(x), int(y)), int(s), .16, -1, cv2.LINE_AA)
        cv2.circle(a, (int(x), int(y)), int(s) + 1, -.12, 1, cv2.LINE_AA)
    return a


@functools.lru_cache(None)
def _far():
    y, x = np.mgrid[0:H:8, 0:W:8].astype(np.float32)
    return x, y


def shine(f, sx=560, sy=520, power=1.0, dark=.62, warm=.0, bloom=.5):
    """The sun behind the window."""
    f._bake()
    x, y = _far()
    sx, sy = sx + 60 * math.sin(f.t * .7), sy + 40 * math.cos(f.t * .5)
    d = np.hypot(x - sx, (y - sy) * .8)
    light = dark + (1.16 * power - dark) * np.exp(-(d / 880) ** 2)
    ray = .05 * np.sin(np.arctan2(y - sy, x - sx) * 9 + f.t * .8) * np.clip(d / 500, 0, 1)
    light = cv2.resize((light + ray).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR)
    k = light * (1 + sheet_glass())
    img = f.img.astype(np.float32)
    img *= k[..., None]
    if warm:
        img *= np.float32([1 - .25 * warm, 1, 1 + .12 * warm])
    f.img = np.clip(img, 0, 255).astype(np.uint8)
    f.bloom(bloom, 190)


def sky_glass(f, tones=(COBALT, '#2f6fcb', NAVY), cell=150, seed=3, drift=0.):
    """A full window of plain glass behind everything, in picture points."""
    c = f._open()
    from kit.cut import Pen
    p = Pen(c.c)
    for i in range(-1, W // cell + 2):
        for j in range(-1, int(H / cell / 1.1) + 2):
            q = []
            for a, b in ((0, 0), (1, 0), (1, 1), (0, 1)):
                d = die(i + a, j + b, seed)
                q.append(((i + a + .6 * (d[0] - .5) + (.5 if (j + b) % 2 else 0)) * cell, (j + b + .6 * (d[1] - .5)) * cell * 1.1))
            d = die(i + 9, j + 5, seed)
            tone = tones[int(d[2] * len(tones) * .999)] if not callable(tones) else tones((j + .5) * cell * 1.1 / H, d[2])
            p.poly(q, tone, edge=LEAD, ew=7)


def rows(stops):
    """Glass that changes its colour from top to bottom: (height 0..1, colour)."""
    hs, cs = [s[0] for s in stops], [col(s[1])[:3] for s in stops]
    def tone(y, d):
        y = y + (d - .5) * .10
        c = [float(np.interp(y, hs, [v[k] for v in cs])) for k in range(3)]
        v = (d * 7 % 1 - .5) * .22
        return tuple(cl(q + v * (.6 if v > 0 else .8) * q + (.05 * v if v > 0 else 0)) for q in c)
    return tone


# --- the ground ------------------------------------------------------------------------------------------
LAYERS = [(0, -2.2, '#4f8f3a', 5.), (-2.2, -11, '#8a5a30', 6.), (-11, -17, '#c4ae68', 6.), (-17, -25.5, '#3d2416', 5.), (-25.5, -31, '#c98a3c', 2.6), (-31, -90, '#c9c29a', 4.2)]


def earth(p, x0, x1, peat=0., hole=None, dim=1., below=True):
    """Layers under the cathedral. peat: how many feet the peat has been squeezed. hole = (x0, x1, depth) is a pit."""
    tone = lambda c: mix_hex('#08060c', c, dim)
    for n, (a, b, c, cell) in enumerate(LAYERS):
        a, b = (a - peat if a > -25 else a), (b - peat if b > -25 else b)
        if not below and n == 5:
            continue
        parts = [(x0, x1, a, b)]
        if hole:
            hx0, hx1, d = hole
            parts = [(x0, hx0, a, b), (hx1, x1, a, b)] + ([(hx0, hx1, min(a, d), b)] if b < d else [])
        for u0, u1, v0, v1 in parts:
            if u1 > u0 and v0 > v1:
                slab(p, u0, v1, u1, v0, tone(c), cell, 20 + n)
    finds(p, x0, x1, dim)


def finds(p, x0, x1, dim=1., seed=4):
    """Flints and old shells in the chalk."""
    r = np.random.default_rng(seed)
    for k in range(int((x1 - x0) / 3.2)):
        x, y, s = r.uniform(x0, x1), r.uniform(-48, -33), r.uniform(.5, 1.1)
        if k % 3:
            p.poly(curve([(x - s, y), (x - s * .4, y + s * .5), (x + s * .6, y + s * .4), (x + s, y - s * .1), (x + s * .2, y - s * .5), (x - s * .6, y - s * .4)], 5), mix_hex('#08060c', '#4f5a74', dim), edge=LEAD, ew=.13)
        else:
            p.disc(x, y, s, mix_hex('#08060c', '#d9a860', dim), edge=LEAD, ew=.13)
            p.line([(x + s * (1 - a / 15) * math.cos(a), y + s * (1 - a / 15) * math.sin(a)) for a in np.linspace(0, 14, 50)], LEAD, .10)


def logs(p, x0, x1, y=-10.2, r=1.05, dim=1.):
    for k, x in enumerate(np.arange(x0 + r, x1 - r * .2, 2 * r)):
        pane(p, oval(x, y, r, r, 14), mix_hex('#08060c', ['#b06a2c', '#96551f', '#c27a38'][k % 3], dim), 0, lw=.13)
        p.line(oval(x, y, r * .55, r * .55, 12) + [(x + r * .55, y)], LEAD, .07)
        p.disc(x, y, r * .2, '#e0a860')


def footing(p, x0, x1, top=0., base=-9.1, tone='#a9a7b8', seed=8, dim=1.):
    """Old stone under a wall."""
    slab(p, x0, base, x1, top, mix_hex('#08060c', tone, dim), 2.6, seed, tall=.62)


def wall(p, x0, x1, y0, y1, tone='#d8cfae', seed=9, cell=3.4, dim=1.):
    slab(p, x0, y0, x1, y1, mix_hex('#08060c', tone, dim), cell, seed, tall=.58)


def lancet(p, x, y, w, h, tones=(RUBY, COBALT, GOLD), frame='#cdbf98'):
    """A pointed window."""
    arch = lambda k: [(x - w / 2 * k, y)] + [(x - w / 2 * k + w * k * .5 * (1 - math.cos(a)), y + h * .62 + h * .38 * k * math.sin(a)) for a in np.linspace(0, math.pi / 2, 7)] + \
        [(x + w / 2 * k - w * k * .5 * (1 - math.cos(a)), y + h * .62 + h * .38 * k * math.sin(a)) for a in np.linspace(math.pi / 2, 0, 7)] + [(x + w / 2 * k, y)]
    p.poly(arch(1.22), frame, edge=LEAD, ew=w * .05)
    out = arch(1)
    with p.clip(out):
        for k in range(8):
            for s in (0, 1):
                p.box(x - w / 2 + w / 2 * s, y + h * k / 8, x + w / 2 * s, y + h * (k + 1) / 8, tones[(k + s) % len(tones)], edge=LEAD, ew=w * .05)
    p.line(out + [out[0]], LEAD, w * .08)


def cathedral(p, lean=0., crack=0., dim=1., buttress=False):
    """Winchester from the south: very long and low, a short square tower in the middle, no spire. 0 is the middle of the tower, 1 unit is a foot."""
    k = lambda c: mix_hex('#08060c', c, dim)
    with p.at(0, 0, lean):
        slab(p, -290, 0, -28, 75, k('#d8c48c'), 24, 31, tall=.8)                                   # nave
        slab(p, 28, 0, 210, 72, k('#cdb47a'), 22, 32, tall=.8)                                     # choir
        slab(p, 210, 0, 262, 46, k('#d8c48c'), 16, 33, tall=.8)                                    # the east end
        pane(p, [(-292, 75), (-28, 75), (-28, 108), (-286, 108)], k('#4f7f9c'), 26, 34, tall=.7)
        pane(p, [(28, 72), (212, 72), (206, 104), (28, 104)], k('#42708e'), 24, 35, tall=.7)
        pane(p, [(210, 46), (264, 46), (258, 62), (210, 62)], k('#4f7f9c'), 16, 36, tall=.7)
        for x in np.arange(-276, -40, 24):
            lancet(p, x, 40, 9, 28, frame=k('#b79f66'))
            lancet(p, x, 8, 9, 22, (GREEN, GOLD, COBALT), frame=k('#b79f66'))
        for x in np.arange(44, 206, 24):
            lancet(p, x, 38, 9, 28, (COBALT, RUBY, AQUA), frame=k('#b79f66'))
        for x in np.arange(-288, 215, 24):                                                         # flat buttresses and pinnacles
            if abs(x) > 34:
                top = 84 if x < 210 else 56
                p.box(x - 2.4, 0, x + 2.4, top, k('#a98d54'), edge=LEAD, ew=.9)
                p.poly([(x - 3, top), (x, top + 15), (x + 3, top)], k('#e6d6a2'), edge=LEAD, ew=.9)
        pane(p, [(-296, 0), (-284, 0), (-284, 104), (-290, 128), (-296, 104)], k('#e6d6a2'), 12, 37)
        slab(p, -46, 0, 46, 78, k('#e2cf98'), 18, 38, tall=.8)                                     # transept with its gable
        pane(p, [(-50, 78), (0, 114), (50, 78)], k('#c9b06f'), 18, 39)
        lancet(p, -18, 40, 12, 34, (RUBY, GOLD, VIOLET), frame=k('#b79f66'))
        lancet(p, 18, 40, 12, 34, (RUBY, GOLD, VIOLET), frame=k('#b79f66'))
        lancet(p, 0, 6, 16, 28, (COBALT, GOLD, GREEN), frame=k('#b79f66'))
        slab(p, -26, 104, 26, 150, k('#d8c48c'), 14, 40, tall=.8)                                  # the short tower
        for x in (-14, 0, 14):
            lancet(p, x, 114, 7, 26, (NAVY, PLUM), frame=k('#b79f66'))
        slab(p, -29, 150, 29, 156, k('#f0e4b8'), 10, 41)
        for x in (-27, 27):
            p.poly([(x - 3, 156), (x, 170), (x + 3, 156)], k('#e6d6a2'), edge=LEAD, ew=.9)
        if crack > 0:
            for pts in ([(-196, 0), (-190, 22), (-201, 44), (-188, 66), (-194, 84)], [(118, 0), (112, 24), (124, 46), (114, 74)], [(228, 0), (221, 18), (232, 36), (226, 50)]):
                n = max(2, int(len(pts) * crack + .99))
                p.line(pts[:n], LEAD, 5.5)
                p.line(pts[:n], '#4a1a24', 2.2)


# --- people ------------------------------------------------------------------------------------------------------
def ray(x, y, deg, n):
    return x + n * math.cos(math.radians(deg)), y + n * math.sin(math.radians(deg))


def limb(p, pts, w, tone, lw=.16):
    p.line(pts, LEAD, w + lw * 2)
    p.line(pts, tone, w)


def person(p, x, y, h=5.8, top=COBALT, legs=PLUM, skin=SKIN, hair='#3a2214', face=1, lean=0., arms=((-82, -76), (-98, -104)), step=0., hat=None, coat=False, beard=False, sit=False, moustache=False):
    """A figure of glass with lead around it. arms as in kit.mind.figure."""
    with p.at(x, y, lean * face, h / 6, sx=h / 6 * face):
        u = -1.35 if sit else 0
        sh = (0, 4.55 + u)
        def arm(pair, tone):
            e = ray(*sh, pair[0], 1.05)
            w = ray(*e, pair[1], 1.0)
            limb(p, [sh, e, w], .42, tone)
            p.disc(*ray(*w, pair[1], .16), .20, skin, edge=LEAD, ew=.10)
        arm(arms[1], mix_hex(top, '#000010', .30))
        for s in (-1, 1):
            tone = mix_hex(legs, '#000010', .25 if s < 0 else 0)
            if sit:
                limb(p, [(0, 1.62), (1.35, 1.66), (1.42, .2)], .52, tone)
                p.line([(1.35, .14), (1.9, .14)], LEAD, .34)
            else:
                k = s * (.24 + 1.0 * step)
                limb(p, [(s * .12, 2.9), (k * .55 + .08 * abs(step), 1.6), (k, .18)], .50, tone)
                p.line([(k - .05, .14), (k + .46, .14)], LEAD, .34)
        low = 1.7 if coat else 2.75
        body = [(-.58, 4.75 + u), (.58, 4.75 + u), (.66, 3.9 + u), (.56 + (.18 if coat else 0), low + u), (-.56 - (.18 if coat else 0), low + u), (-.66, 3.9 + u)]
        pane(p, curve(body, 5), top, 1.1, int(h * 7) % 9, lw=.11)
        p.box(-.14, 4.7 + u, .14, 5.0 + u, skin)
        p.disc(.02, 5.42 + u, .46, skin, edge=LEAD, ew=.13, squash=1.12)
        p.poly(curve([(-.50, 5.35 + u), (-.46, 5.75 + u), (0, 5.98 + u), (.42, 5.80 + u), (.40, 5.62 + u), (0, 5.66 + u), (-.28, 5.46 + u), (-.32, 5.12 + u)], 6), hair, edge=LEAD, ew=.08)
        p.disc(.24, 5.48 + u, .055, LEAD)
        if moustache:
            p.line(curve([(.08, 5.22 + u), (.28, 5.30 + u), (.50, 5.18 + u)], 6, False), '#3a2214', .13)
        if beard:
            p.poly(curve([(-.18, 5.25 + u), (.40, 5.28 + u), (.34, 4.85 + u), (.05, 4.72 + u)], 6), hair, edge=LEAD, ew=.08)
        if hat == 'top':
            p.box(-.40, 5.78 + u, .40, 6.75 + u, '#1c1a2c', edge=LEAD, ew=.1)
            p.box(-.40, 5.84 + u, .40, 6.02 + u, RUBY)
            p.line([(-.72, 5.78 + u), (.72, 5.78 + u)], '#1c1a2c', .18)
        elif hat == 'bowler':
            p.poly(curve([(-.48, 5.74 + u), (-.40, 6.15 + u), (0, 6.30 + u), (.40, 6.15 + u), (.48, 5.74 + u)], 6), '#3a2a1c', edge=LEAD, ew=.1)
            p.line([(-.70, 5.74 + u), (.70, 5.74 + u)], '#3a2a1c', .16)
        elif hat == 'cap':
            p.poly(curve([(-.54, 5.72 + u), (-.50, 6.0 + u), (0, 6.12 + u), (.44, 5.94 + u), (.52, 5.74 + u)], 6), BROWN, edge=LEAD, ew=.1)
            p.line([(.1, 5.73 + u), (.84, 5.66 + u)], BROWN, .15)
        elif hat == 'hood':
            p.poly(curve([(-.60, 5.0 + u), (-.60, 5.7 + u), (-.25, 6.12 + u), (.28, 6.02 + u), (.40, 5.72 + u), (.05, 5.72 + u), (-.20, 5.35 + u), (-.05, 4.9 + u)], 6), mix_hex(top, '#ffffff', .2), edge=LEAD, ew=.1)
        elif hat == 'crown':
            p.poly([(-.50, 5.72 + u), (-.58, 6.35 + u), (-.27, 6.02 + u), (0, 6.5 + u), (.27, 6.02 + u), (.58, 6.35 + u), (.50, 5.72 + u)], GOLD, edge=LEAD, ew=.1)
            p.disc(0, 5.9 + u, .1, RUBY)
        arm(arms[0], top)


def helmet(p, x, y, r, lit=0., face=True, turn=0.):
    """A copper diving helmet, seen from the front."""
    with p.at(x, y, turn, r):
        pane(p, curve([(-1.28, -1.02), (-1.02, -.72), (1.02, -.72), (1.28, -1.02), (1.05, -1.38), (0, -1.55), (-1.05, -1.38)], 6), '#c06a28', .9, 4, lw=.08)   # breastplate
        for k in range(5):
            a = mix(-.95, .95, k / 4)
            p.disc(a, -1.16 - .10 * (1 - abs(a)), .075, GOLD, edge=LEAD, ew=.03)
        pane(p, oval(0, 0, 1, 1, 40), COPPER, .62, 6, lw=.07, vary=.26)
        p.line(oval(0, 0, .86, .86, 20, 1.9, 2.9), '#ffe0b0', .07, .9)
        p.line([(-.78, -.74), (.78, -.74)], '#8a4a1c', .16)
        for s in (-1, 1):                                                                             # side windows
            pane(p, oval(s * .80, .04, .16, .30, 16), '#8a4a1c', 0, lw=.05)
            p.poly(oval(s * .80, .04, .09, .21, 12), mix_hex(AQUA, GOLD, lit))
        pane(p, oval(0, .06, .52, .52, 24), '#f0b04a', 0, lw=.06)
        p.poly(oval(0, .06, .41, .41, 24), mix_hex('#1d3d5c', '#ffe9a0', lit), edge=LEAD, ew=.05)
        if face:
            p.poly(oval(0, .0, .25, .30, 18), SKIN)
            p.poly(oval(0, .22, .26, .14, 14), '#3a2214')
            for s in (-1, 1):
                p.disc(s * .10, .04, .032, LEAD)
            p.line(curve([(-.15, -.14), (0, -.06), (.15, -.14)], 6, False), '#3a2214', .07)
        for k in range(8):
            a = math.pi * 2 * k / 8 + .39
            p.disc(.465 * math.cos(a), .06 + .465 * math.sin(a), .035, '#8a4a1c')
        for b in (-.14, .14):
            p.line([(-.40, .06 + b), (.40, .06 + b)], '#c98a2c', .035)
            p.line([(b, -.34), (b, .46)], '#c98a2c', .035)
        pane(p, oval(0, .82, .20, .16, 14), '#f0b04a', 0, lw=.05)                                     # top window
        p.disc(-.62, .62, .12, '#f0b04a', edge=LEAD, ew=.05)


def diver(p, x, y, h=6.6, arms=((-60, -95), (-120, -85)), legs=.0, lean=0., lit=0., bare=False, t=0., hose=None, pipe=False, face=1, sit=False, hands=True):
    """William Walker in his diving dress, seen from the front. bare: without the helmet."""
    with p.at(x, y, lean, h / 6.9):
        u = -1.7 if sit else 0.
        sh = 4.75 + u
        if hose:
            pts = curve([(.0, 6.6 + u), *hose], 10, False)
            p.line(pts, LEAD, .36)
            p.line(pts, RUBY, .20)
        for s in (-1, 1):
            if sit:
                limb(p, [(s * .42, 1.7), (s * .95, 1.5), (s * .95, .35)], .92, TAN)
            else:
                limb(p, [(s * .40, 2.7), (s * (.52 + .2 * legs * s), 1.6), (s * (.55 + .34 * legs * s), .6)], .95, TAN)
            bx = s * (.95 if sit else .55 + .34 * legs * s)
            pane(p, curve([(bx - .48, 0), (bx - .44, .52), (bx, .74), (bx + .44, .52), (bx + .48, 0)], 5), '#5f6f88', .6, 3, lw=.08)
            p.box(bx - .54, -.14, bx + .54, .10, '#2a2c3c', edge=LEAD, ew=.08)
            p.line([(bx - .42, .40), (bx + .42, .40)], GOLD, .10)
        body = [(-1.0, 4.9 + u), (1.0, 4.9 + u), (1.18, 4.0 + u), (1.0, 2.9 + u), (.84, 2.2 + u), (-.84, 2.2 + u), (-1.0, 2.9 + u), (-1.18, 4.0 + u)]
        pane(p, curve(body, 6), TAN, .95, 5, lw=.09)
        p.line([(-.98, 2.95 + u), (.98, 2.95 + u)], BROWN, .22)
        p.box(-.18, 2.78 + u, .18, 3.12 + u, GOLD, edge=LEAD, ew=.06)
        pane(p, curve([(-.44, 4.0 + u), (.44, 4.0 + u), (.40, 3.35 + u), (0, 3.12 + u), (-.40, 3.35 + u)], 5), STEEL, .5, 2, lw=.07)     # lead on the chest
        for s, pair in ((-1, arms[1]), (1, arms[0])):
            a0, a1 = (pair if s > 0 else (180 - pair[0], 180 - pair[1])) if False else pair
            e = ray(s * .92, sh, a0, 1.18)
            w = ray(*e, a1, 1.02)
            limb(p, [(s * .92, sh), e, w], .74, TAN)
            p.line([ray(*e, a1, .86), w], LEAD, .66)
            p.line([ray(*e, a1, .90), ray(*e, a1, .98)], RUBY, .56)
            if hands:
                q = ray(*w, a1, .30)
                p.disc(*q, .30, SKIN, edge=LEAD, ew=.09)
                for g in (-34, -12, 10, 32):
                    p.line([q, ray(*q, a1 + g, .48)], LEAD, .22)
                for g in (-34, -12, 10, 32):
                    p.line([q, ray(*q, a1 + g, .46)], SKIN, .13)
        if bare:
            pane(p, curve([(-.80, 4.98 + u), (-.62, 5.28 + u), (.62, 5.28 + u), (.80, 4.98 + u), (.64, 4.72 + u), (0, 4.58 + u), (-.64, 4.72 + u)], 6), '#c06a28', .6, 4, lw=.07)
            p.box(-.20, 5.2 + u, .20, 5.5 + u, SKIN)
            p.poly(oval(0, 6.0 + u, .56, .66, 26), SKIN, edge=LEAD, ew=.11)
            for s in (-1, 1):
                p.disc(s * .55, 5.98 + u, .11, SKIN, edge=LEAD, ew=.06)
                p.disc(s * .21, 6.06 + u, .062, LEAD)
                p.line([(s * .10, 6.24 + u), (s * .32, 6.27 + u)], '#3a2214', .07)
            p.poly(curve([(-.58, 6.20 + u), (-.52, 6.62 + u), (0, 6.84 + u), (.52, 6.62 + u), (.58, 6.20 + u), (0, 6.38 + u)], 6), RUBY, edge=LEAD, ew=.09)      # wool cap
            p.line(curve([(-.34, 5.68 + u), (-.14, 5.82 + u), (0, 5.78 + u), (.14, 5.82 + u), (.34, 5.68 + u)], 6, False), '#3a2214', .17)
            p.line([(0, 6.02 + u), (.07, 5.90 + u)], '#b9835a', .06)
            if pipe:
                p.line([(.12, 5.62 + u), (.62, 5.50 + u)], BROWN, .11)
                p.poly(curve([(.52, 5.46 + u), (.54, 5.78 + u), (.82, 5.80 + u), (.80, 5.44 + u)], 5), BROWN, edge=LEAD, ew=.06)
                p.disc(.68, 5.80 + u, .10, '#ffb04a')
        else:
            helmet(p, 0, 6.02 + u, .86, lit)


def bubbles(p, x, y, t, n=16, rise=14., spread=2., size=.5, seed=2, tone='#cfeaf0'):
    r = np.random.default_rng(seed)
    for a, b, c in r.random((n, 3)):
        q = (a + t * (.25 + .2 * c)) % 1
        s = size * (.3 + .9 * b) * (.5 + q)
        p.disc(x + spread * (c - .5) * (1 + q) + .4 * math.sin(t * 4 + 9 * b), y + rise * q, s, tone, .80, edge=LEAD, ew=s * .28)


def sack(p, x, y, s=1., open_=0., seed=1):
    """A jute bag of concrete; open_ lets the grey mass out."""
    with p.at(x, y, 0, s):
        pane(p, curve([(-1.5, .05), (-1.62, .55), (-1.3, 1.0), (0, 1.12), (1.3, 1.0), (1.62, .55), (1.5, .05), (0, -.04)], 5), '#c9a25a', .8, seed, lw=.07)
        if open_ > 0:
            p.poly(curve([(-1.1 * open_, .72), (-.5, .98), (.5, .98), (1.1 * open_, .72), (.5, .52), (-.5, .52)], 5), '#b9c2cc', edge=LEAD, ew=.05)


# === the story =================================================================================================
def s0(f, i=0):
    """The cathedral leans over its own flood, and the diver comes down."""
    t, u = f.t, wind(f, 0)
    sky_glass(f, rows([(0, '#16246a'), (.16, '#3566c8'), (.28, '#f0a040'), (.37, '#f7d070'), (.40, '#2b8fb0'), (.6, '#1d5fb0'), (1, '#101f5c')]))
    lean = -2.0 - 1.3 * ss(u) + .25 * math.sin(t * 5)
    f.view(0, mix(-74, -70, u), 1.92, mid=900)
    with f.world() as p:
        halo(p, 170, 118, 62, turn=t * .15)
        with p.at(16, -2 - 8 * u, lean):
            cathedral(p, 0, 1)
    f.view(0, mix(-1.9, -2.1, u), 74, mid=900)
    with f.world() as p:
        for s in (-1, 1):                                                                             # the torn banks
            for n, (y0, y1, w, tone) in enumerate(((-.9, .35, 3.3, '#4f8f3a'), (-3.0, -.9, 4.4, '#9a6232'), (-6.2, -3.0, 5.2, '#6a3c22'), (-9.4, -6.2, 6.1, '#c98a3c'))):
                slab(p, min(s * w, s * 9), y0, max(s * w, s * 9), y1, tone, 1.8, 21 + n)
        y = mix(-10.6, -11.6, u) + .18 * math.sin(t * 1.6)
        halo(p, 0, y + 7.05, 2.9, ('#ffe9a0', GOLD, '#f7b83a'), 20, -t * .2)
        bubbles(p, -2.9, y + 5, t, 18, 8, 2.0, .34, 3)
        bubbles(p, 3.0, y + 5, t, 14, 8, 1.8, .28, 4)
        sway = 10 * math.sin(t * 1.9)
        diver(p, .05, y, 8.4, arms=((-22 + sway, 34 + sway), (202 - sway, 146 - sway)), legs=.25 * math.sin(t * 1.7), lean=2.5 * math.sin(t * 1.1), lit=.35, hose=[(.9, 7.4), (1.6, 8.6), (2.9, 9.6)], t=t)
    shine(f, 540, 820, 1.08, .62)
    if i == 0:
        title(f, 0, 'SINKING', 290, 230, delay=-.6)


def owl(p, x, y, s, t, n=0):
    with p.at(x, y, 3 * math.sin(t * 2 + n), s):
        pane(p, curve([(-1, 0), (-1.15, 1.4), (-.9, 2.6), (-.95, 3.3), (-.4, 2.95), (.4, 2.95), (.95, 3.3), (.9, 2.6), (1.15, 1.4), (1, 0), (0, -.2)], 6), '#a8662c', .8, 4 + n, lw=.09)
        pane(p, curve([(-.6, .1), (-.62, 1.2), (0, 1.6), (.62, 1.2), (.6, .1)], 5), '#ecd09a', .45, 7, lw=.07)
        shut = (t * .7 + n * .37) % 1 > .93
        for k in (-1, 1):
            p.disc(k * .44, 2.3, .46, '#f7e6b8', edge=LEAD, ew=.09)
            if not shut:
                p.disc(k * .44 + .1 * math.sin(t * 1.3 + n), 2.3, .22, '#f0a01c', edge=LEAD, ew=.05)
                p.disc(k * .44 + .1 * math.sin(t * 1.3 + n), 2.3, .11, LEAD)
            else:
                p.line([(k * .44 - .3, 2.3), (k * .44 + .3, 2.3)], LEAD, .1)
        p.poly([(-.14, 2.05), (.14, 2.05), (0, 1.7)], AMBER, edge=LEAD, ew=.05)


def s1(f, i):
    """First the whole building, then one crack, from close by."""
    t, u = f.t, wind(f, i)
    z = at(f, i, .36, 1.0)
    sky_glass(f, rows([(0, '#2b55b4'), (.4, '#7fb4e6'), (.56, '#f0d890'), (.62, '#4f8f3a'), (1, '#24602c')]), seed=5)
    if z < .5:
        f.view(mix(-60, -150, z), 60, mix(1.9, 7, z * 2), mid=880)
        with f.world() as p:
            halo(p, 130, 230, 60, turn=t * .15)
            cathedral(p, -.6, at(f, i, .22, .9))
            for k, x in enumerate((-180, -60, 40, 150)):
                pane(p, curve([(x - 20, -16), (x - 26, 2), (x - 10, 22), (x + 10, 20), (x + 24, 2), (x + 18, -16)], 6), [GREEN, MOSS][k % 2], 12, 50 + k)
    else:
        f.view(0, mix(20, 23, u), mix(50, 56, u), mid=900)
        grow = at(f, i, .44, .9)
        with f.world() as p:
            wall(p, -12, 12, 0, 46, '#d8c48c', 60, 3.6)
            lancet(p, 7.6, 24, 4.2, 15)
            lancet(p, -8.6, 24, 4.2, 15, (GREEN, COBALT, GOLD))
            mid = [(-.4, 4), (.9, 9), (-1.0, 14), (.8, 18.5), (-.6, 24), (1.0, 29), (-.5, 34), (.6, 40)]
            wide = [.5, 1.2, 1.7, 2.5, 1.9, 1.3, .9, .3]
            left = [(x - w * grow, y) for (x, y), w in zip(mid, wide)]
            right = [(x + w * grow, y) for (x, y), w in zip(mid, wide)]
            p.poly(left + right[::-1], '#120a18', edge=LEAD, ew=.35)
            p.line(left, '#f6e6b0', .10)
            p.line(right, '#8a7440', .16)
            for n in range(6):
                q = (n * .17 + t * .5) % 1
                p.poly([(-.5 + .5 * n - 1 + .3 * math.cos(m + t), 26 - 26 * q + .3 * math.sin(m + t)) for m in (0, 2, 4)], '#d8c48c', edge=LEAD, ew=.08)
            k = at(f, i, .74, .35)
            owl(p, -.15, 17.2 - 2.2 * (1 - k), .88 * k + .001, t, 0)
            k = at(f, i, .84, .35)
            owl(p, .35, 23.4 - 2 * (1 - k), .66 * k + .001, t, 2)
    shine(f, 760, 420, 1.0, .66)
    f.big(i, '1905', y=330, size=300, colour=GOLD, delay=.2) if z < .4 else None
    title(f, i, 'CRACKS', 330, 250, delay=1.9 if z >= .4 else 99)


def s2(f, i):
    """1202: whole beech trees, side by side, in the wet."""
    t, u = f.t, wind(f, i)
    sky_glass(f, rows([(0, '#d06a2a'), (.3, '#f0b050'), (.52, '#f9e09a'), (1, '#f0c060')]), seed=7)
    f.view(mix(-3, 2, u), mix(-3.5, -1.5, u), mix(36, 33, u), mid=900)
    a = f.since(i)
    n = int(cl((a + .3) / 2.5) * 9)
    with f.world() as p:
        halo(p, 9, 17, 5.6, turn=t * .2)
        earth(p, -24, 26, hole=(-9.8, 9.8, -11.3))
        slab(p, -9.8, -11.3, 9.8, -8.6, '#2f7aa0', 3.4, 71)
        for k in range(9):
            x = -8.64 + 2.16 * k
            if k < n:
                logs(p, x - 1.05, x + 1.06, -10.2)
            elif k == n:
                q = ((a + .3) / 2.5 * 9) % 1
                logs(p, x - 1.05, x + 1.06, mix(4, -10.2, q * q))
        top = mix(-9, 13, at(f, i, .62, 1.4))
        if top > -8.8:
            footing(p, -8.2, 8.2, min(top, 0), -9.1)
            if top > 0:
                wall(p, -6.6, 6.6, 0, top, '#d8c48c', 61, 3.0)
        for k, (x, s) in enumerate(((-11.6, 1), (-14.2, 1), (11.8, -1), (14.4, -1))):
            person(p, x, 0, 5.6, [RUBY, GREEN, VIOLET, '#c0702a'][k], BROWN, face=s, hat='hood', arms=((20 + 24 * math.sin(t * 4 + k), 40), (-10 + 24 * math.sin(t * 4 + k), 20)), step=.2 * math.sin(t * 3 + k))
    shine(f, 800, 420, 1.0, .66, .3)
    title(f, i, '1202', 330, 300)


def s3(f, i):
    """The wall presses the peat flat."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .46, 1.3)
    k = k - .10 * k * math.sin(t * 7) * (1 - u)
    sky_glass(f, rows([(0, NAVY), (.3, COBALT), (.5, SKY), (1, COBALT)]), seed=8)
    f.view(0, mix(-12.5, -15.5, u), mix(37, 43, u), mid=900)
    sink = 3.4 * k
    with f.world() as p:
        x = np.linspace(-16, 16, 21)
        dip = lambda v, full: full - sink * math.exp(-(v / 9.) ** 2)
        band = lambda y0, y1, tone, cell, seed, a=1., b=1.: pane(p, [(v, y0 - sink * a * math.exp(-(v / 9.) ** 2)) for v in x] + [(v, y1 - sink * b * math.exp(-(v / 9.) ** 2)) for v in x[::-1]], tone, cell, seed)
        band(0, -2.2, '#4f8f3a', 4., 20)
        band(-2.2, -11, '#8a5a30', 5., 21)
        band(-11, -17, '#cfc08a', 5., 22)
        band(-17, -25.5, '#4a2a18', 3.6, 23, 1., 0.)
        band(-25.5, -31, '#c98a3c', 2.4, 24, 0., 0.)
        band(-31, -60, '#c9c29a', 4.2, 25, 0., 0.)
        finds(p, -16, 16)
        with p.at(0, -sink, -1.6 * k):
            wall(p, -6.4, 6.4, 0, 22, '#d8c48c', 62, 2.8)
            footing(p, -8.4, 8.4)
            logs(p, -9.5, 9.6)
            lancet(p, 0, 5, 4.4, 12)
        for n in range(26):                                                                       # water is pressed out of it
            a, b, c = die(n, 3, 5)
            q = (a + t * .9) % 1
            s = 1 if n % 2 else -1
            p.disc(s * (7 + 8 * q), -20.5 - 3 * b + 3.2 * q, .16 + .22 * c, AQUA, k * (1 - q), edge=LEAD, ew=.05)
    shine(f, 540, 1100, .95, .66)
    for s in (-1, 1):
        f.arrow((s * 4.6, -16 - sink), (s * 4.6, -21.5 - sink * .4), GOLD, 20, at(f, i, .42, .5))
    title(f, i, 'PEAT', 330, 300)


def pit(p, t, water, floor=-25.5, dim=1., x0=-4.2, x1=4.2, men=True, tone='#2f7aa0', above=True, rope=None):
    """A shaft beside and below the wall: the wall stands right, the pit goes down left of it and under it."""
    earth(p, -22, 24, hole=(x0, x1, floor), dim=dim)
    if water > floor:
        xs = np.linspace(x0, x1, 9)
        pane(p, [(x, water + .12 * math.sin(x * 2 + t * 4)) for x in xs] + [(x1, floor), (x0, floor)], mix_hex('#08060c', tone, dim), 2.6, 72)
    for y in np.arange(-2, floor + 1, -4.4):                                                        # timber
        for x in (x0 + .25, x1 - .25):
            p.box(x - .3, y - 3.9, x + .3, y, mix_hex('#08060c', '#c0803a', dim), edge=LEAD, ew=.12)
        if y > water - 1:
            p.box(x0, y - .45, x1, y, mix_hex('#08060c', '#a86a2c', dim), edge=LEAD, ew=.12) if False else None


def oldwall(p, x0=.2, x1=15, dim=1., gone=True):
    """The wall over the right half of the pit, with its footing and its logs."""
    wall(p, x0 + 1.4, x1 - 1.4, 0, 26, '#d8c48c', 63, 2.8, dim)
    lancet(p, (x0 + x1) / 2, 7, 4.2, 12) if dim > .5 else None
    footing(p, x0, x1, 0, -9.1, dim=dim)
    logs(p, x0 - .6, x1 + .6, dim=dim)


def s4(f, i):
    """The first try with spades: the water comes from below."""
    t, u = f.t, wind(f, i)
    dig = mix(-6, -22, ss(cl(f.since(i) / 1.5)))
    jet = at(f, i, .50, .25)
    water = mix(dig, -7.5, at(f, i, .58, 1.1))
    sky_glass(f, rows([(0, '#3a66c0'), (.35, '#9cc8ea'), (.5, '#f4e0a0'), (1, '#9cc8ea')]), seed=9)
    f.view(mix(1, 2, u), mix(-10, -7.5, u), mix(36, 33, u), mid=900)
    f.shake(3 * jet)
    with f.world() as p:
        pit(p, t, water if jet > .3 else dig - 1, floor=dig)
        oldwall(p)
        if jet > 0:
            r = np.random.default_rng(3)
            for a, b, c in r.random((70, 3)):
                q = (a + t * 1.5) % 1
                y = dig + (30 + 9 * b) * q * (1.35 - q) * 1.5 * jet
                p.disc(-2 + (c - .5) * (2 + 9 * q * q), y, .35 + .5 * b, [AQUA, '#bfe6ea', SKY][int(c * 2.9)], .95, edge=LEAD, ew=.10)
        for k, x in enumerate((-2.6, -.4)):
            if jet < .5:
                person(p, x, dig, 5.6, [RUBY, GREEN][k], BROWN, hat='cap', face=1 if k else -1, arms=((-30 + 40 * math.sin(t * 7 + k), -20), (-60, -10)), lean=-14)
            else:                                                                                     # they come up with it
                h = mix(dig, 3.5 + 2 * k, eo(cl((f.since(i) - .5 * (f.q[i][1] - f.q[i][0])) / .7)))
                person(p, x - 2.4 * k * (1 - k), h, 5.6, [RUBY, GREEN][k], BROWN, hat='cap', face=1 if k else -1, arms=((80 + 20 * math.sin(t * 11), 95), (110, 85)), lean=18 * math.sin(t * 5 + k), step=.5)
        person(p, -9, 0, 5.7, VIOLET, PLUM, hat='bowler', face=1, arms=((30 + 30 * jet, 50), (-60, -20 + 90 * jet)), coat=True)
    shine(f, 420, 860, 1.0, .66)
    title(f, i, 'WATER!', 330, 270, '#bfe6ea', delay=1.1)


def s5(f, i):
    """The steam pump pulls the sand out from under the wall."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .24, 1.8)
    fall = at(f, i, .62, .9)
    fall = fall * fall
    sky_glass(f, rows([(0, '#5a1420'), (.3, '#a8323a'), (.5, '#f0a060'), (1, '#a8323a')]), seed=10)
    f.view(3, mix(-9, -8, u), mix(34, 31, u), mid=900)
    f.shake(7 * fall * (1 - fall) * 4)
    with f.world() as p:
        pit(p, t, mix(-8, -21, k), floor=-22)
        for n, (x, s) in enumerate(((6, 2.4), (10, 3.2), (13.6, 2.2))):                              # hollows grow below
            pane(p, curve([(x - s * k, -19), (x - s * .6 * k, -17 + .8 * k), (x + s * .5 * k, -16.6 + .8 * k), (x + s * k, -19), (x + s * .4 * k, -22 - k), (x - s * .5 * k, -21.6 - k)], 6), '#120a18', 0, lw=.3) if k > .05 else None
        r = np.random.default_rng(6)
        for a, b, c in r.random((70, 3)):                                                             # sand on its way
            q = (a + t * .6) % 1
            p.disc(mix(13 - 5 * b, 1.4, q), -18.5 - 3.4 * c * (1 - q) - 2 * q, .16 + .2 * b, GOLD, k * .95, edge=LEAD, ew=.05)
        with p.at(1, -4.6 * fall, -13 * fall):
            oldwall(p)
            if fall > 0:
                p.line([(7, 0), (8.6, 7), (6.6, 14), (9, 26)], LEAD, 1.3 * fall)
        p.line([(-6.6, 3), (-2.2, 3), (-2.2, -20)], LEAD, 1.5)                                         # the pump
        p.line([(-6.6, 3), (-2.2, 3), (-2.2, -20)], '#5f6f88', 1.0)
        slab(p, -13, 0, -6, 5.4, '#3f6f5a', 2.2, 73)
        p.box(-11.9, 5.4, -10.3, 10.5, '#7a3020', edge=LEAD, ew=.25)
        a = t * 9
        p.disc(-9.3, 3, 2.1, RUBY, edge=LEAD, ew=.3)
        for m in range(6):
            p.line([(-9.3, 3), (-9.3 + 1.9 * math.cos(a + m * 1.047), 3 + 1.9 * math.sin(a + m * 1.047))], LEAD, .25)
        for n in range(7):
            q = (n / 7 + t * .6) % 1
            p.disc(-11.1 - 3 * q, 11 + 7 * q, .5 + 1.5 * q, CREAM, .9 * (1 - q), edge=LEAD, ew=.2)
        p.line(curve([(-13, 2.4), (-15.4, 2.2), (-16.6, -.4)], 8, False), '#b07a3a', 1.0)
    shine(f, 520, 900, 1.0, .62)
    title(f, i, 'SAND GOES TOO', 330, 170, delay=.8)


def s6(f, i):
    """Like a saint in a window, with a wool cap."""
    t, u = f.t, wind(f, i)
    k = at(f, i, .46, .5)
    sky_glass(f, rows([(0, '#14306f'), (.5, '#2f6fcb'), (1, '#142c70')]), cell=130, seed=12)
    f.view(0, mix(4.6, 5.0, u), mix(122, 130, u), mid=900)
    with f.world() as p:
        for s in (-1, 1):                                                                              # the stone frame of a window
            pane(p, [(s * 3.5, -6), (s * 5.5, -6), (s * 5.5, 14), (s * .2, 14), (s * .2, 12.2)] + [(s * 3.5 * math.cos(a), 7.4 + 4.9 * math.sin(a)) for a in np.linspace(1.5, 0, 9)], '#b9a874', .95, 74, tall=.7)
        halo(p, 0, 6.15, 2.5, (GOLD, AMBER, '#ffe9a0', '#f7c04a'), 24, t * .12)
        with p.at(mix(3.6, 0, 1), -7 * (1 - eo(k)), 0):
            diver(p, 0, -.2, 6.9, arms=((-52, -112), (-128, -68)), bare=True, t=t)
        q = at(f, i, 0, .3)
        person(p, -2.85, -.9, 5.0, '#4a3a78', '#22203a', hat='bowler', coat=True, face=1, arms=((mix(-60, 14, q), mix(-40, 20, q)), (-96, -84)))
        slab(p, -4, -6, 4, -1.0, AQUA, 1.2, 75)
        for n in range(6):
            y = -1.25 - .7 * n
            p.line([(x, y + .09 * math.sin(x * 3 + t * 3 + n)) for x in np.arange(-4, 4.1, .2)], CREAM, .07, .8)
    shine(f, 540, 480, 1.08, .58)
    f.big(i, 'WILLIAM WALKER', y=300, size=150, colour=GOLD, delay=1.6)


def s7(f, i):
    """Piece by piece: boots, lead, collar, helmet."""
    t, u = f.t, wind(f, i)
    a = f.since(i)
    d = f.q[i][1] - f.q[i][0]
    sky_glass(f, rows([(0, '#7a1c2c'), (.5, '#c8402e'), (1, '#6a1828')]), cell=140, seed=14)
    f.view(0, mix(3.7, 4.3, u), mix(128, 138, u), mid=900)
    drop = lambda u0: 1 - eo(cl((a - u0 * d) / .32))
    with f.world() as p:
        slab(p, -5, -3, 5, 0, '#8a5a30', 1.3, 76, tall=.5)
        halo(p, 0, 6.0, 2.3 * (1 - .0), ('#f0702a', AMBER, '#f7c04a'), 20, -t * .15)
        on = a > .74 * d
        diver(p, 0, 0, 6.9, arms=((-58 + 6 * math.sin(t * 3), -80), (-122 - 6 * math.sin(t * 3), -100)), bare=not on, lit=.25, t=t)
        hy = 9 * drop(.74) if a > .5 * d else 9
        if not on:
            helmet(p, 0, 6.02 + 4.2 * (1 - eo(cl((a - .48 * d) / (.26 * d)))) + .2, .86, 0, False)
        for s in (-1, 1):                                                                                # two helpers
            person(p, s * 2.95, 0, 5.6, GREEN if s < 0 else COBALT, '#2a2440', hat='cap', face=-s, arms=((mix(10, 52, cl(a / d * 1.3)) + 5 * math.sin(t * 5), 60), (mix(-20, 40, cl(a / d * 1.3)), 46)))
        for s in (-1, 1):                                                                                # sparks when the lead lands
            k = cl((a - .22 * d) / .4)
            if 0 < k < 1:
                for m in range(5):
                    g = m * .6 + .3
                    p.line([(s * (.6 + 1.0 * k) * math.cos(g), 3.6 + (.6 + 1.1 * k) * math.sin(g)), (s * (.8 + 1.2 * k) * math.cos(g), 3.6 + (.8 + 1.3 * k) * math.sin(g))], GOLD, .10 * (1 - k))
    shine(f, 540, 620, 1.05, .60)
    title(f, i, '200 POUNDS', 310, 190, delay=.35 * d)


def s8(f, i):
    """Down the ladder, out of the daylight."""
    t, u = f.t, wind(f, i)
    d = ss(u)
    y = mix(2.0, -25.2, d)
    sky_glass(f, rows([(0, '#3a66c0'), (.4, '#9cc8ea'), (1, '#9cc8ea')]), seed=15)
    f.view(mix(1.2, .4, u), mix(-3, -18, d), mix(38, 46, d), mid=900)
    dim = mix(1, .62, d)
    with f.world() as p:
        pit(p, t, -5.6, dim=dim)
        oldwall(p, dim=dim)
        for x in (-3.3, -1.9):
            p.line([(x, 3), (x, -25)], '#d9a24a', .22)
        for v in np.arange(-25, 3, 1.2):
            p.line([(-3.3, v), (-1.9, v)], '#d9a24a', .16)
        bubbles(p, -2.2, y + 7, t, 14, 12, 1.6, .34, 5) if y < -12 else None
        st = math.sin(t * 5)
        diver(p, -2.3, y, 6.6, arms=((62 + 14 * st, 92), (118 + 14 * st, 88)), legs=.35 * st, lit=.2, hose=[(.6, 9), (-.6, 14), (.4, 34)], t=t)
        for k, x in enumerate((-9.6, -6.6)):
            person(p, x, 0, 5.7, [RUBY, '#c0702a'][k], BROWN, hat='cap', face=1, arms=((10 + 12 * math.sin(t * 5 + k), 20), (-20 + 12 * math.sin(t * 5 + k), 10)))
        q = t * 5
        p.disc(-8.1, 3.4, 1.5, GREEN, edge=LEAD, ew=.22)                                                # the air pump
        for m in range(4):
            p.line([(-8.1, 3.4), (-8.1 + 1.4 * math.cos(q + m * 1.57), 3.4 + 1.4 * math.sin(q + m * 1.57))], LEAD, .2)
        slab(p, -9.2, 0, -7, 2.2, '#8a5a30', 1.1, 77)
    shine(f, 420, mix(420, 760, d), 1.0, mix(.66, .44, d))
    k = at(f, i, .55, .5)
    f.arrow((6.2, -5.8), (6.2, -25.2), GOLD, 18, k)
    f.label('20 FT', 6.2, -15.5, 170, GOLD, k, dx=-20, dy=50)


def palm(p, x, y, s, turn, flip=1, glow=1., t=0.):
    """A big open hand of glass."""
    with p.at(x, y, turn, s, sx=s * flip):
        tone = mix_hex('#0d0a14', SKIN, glow)
        dark = mix_hex('#0d0a14', '#c98a62', glow)
        for k, (a, n, w) in enumerate(((118, 1.15, .36), (100, 1.55, .36), (84, 1.65, .36), (68, 1.42, .33))):
            b = a + 4 * math.sin(t * 2.2 + k)
            x0, y0 = -.52 + .36 * k, .55
            m = ray(x0, y0, b, n * .55)
            e = ray(*m, b + 5, n * .45)
            p.line([(x0, y0), m, e], LEAD, w + .14)
            p.line([(x0, y0), m, e], tone, w)
            p.line([ray(*m, b + 90, w / 2), ray(*m, b - 90, w / 2)], LEAD, .06)
            p.line([ray(*e, b + 90, w * .3), ray(*e, b - 90, w * .3)], dark, .05)
        th = [(.45, -.2), (1.05, .25), (1.35, .75 + .05 * math.sin(t * 3))]
        p.line(th, LEAD, .56)
        p.line(th, tone, .42)
        pane(p, curve([(-.78, .55), (-.72, -.45), (-.42, -.95), (.42, -.95), (.72, -.4), (.72, .5), (0, .72)], 6), tone, .8, 6, lw=.08)
        p.box(-.55, -2.4, .55, -.88, mix_hex('#0d0a14', TAN, glow * .8), edge=LEAD, ew=.1)
        p.box(-.62, -1.25, .62, -.95, mix_hex('#0d0a14', RUBY, glow * .8), edge=LEAD, ew=.08)


def s9(f, i):
    """Nothing. Then two hands."""
    t, u = f.t, wind(f, i)
    sky_glass(f, rows([(0, '#120e1c'), (.5, '#181222'), (1, '#0c0a12')]), cell=170, seed=16)
    lamp = at(f, i, .26, .3) * (1 - at(f, i, .48, .4))
    k = at(f, i, .55, .9)
    f.view(0, 0, 190, mid=930)
    with f.world() as p:
        if lamp > 0:                                                                                    # a lamp is let down: brown fog, nothing else
            y = mix(4.5, 1.6, at(f, i, .26, .6))
            p.line([(.1, 8), (.1, y + .5)], LEAD, .08)
            for m in range(7):
                p.poly(oval(0, y, .5 + .32 * m, .45 + .30 * m, 24), '#7a4a1c', .20 * lamp)
            p.poly([(-.22, y - .3), (.28, y - .3), (.2, y + .4), (-.14, y + .4)], '#ffd98a', lamp, edge=LEAD, ew=.07)
        reach = .18 * math.sin(t * 1.5)
        palm(p, -1.35 + .25 * math.sin(t * .9), -1.2 + reach + .9 * k, 1.02 + .12 * k, 9 + 6 * math.sin(t * 1.1), 1, k, t)
        palm(p, 1.35 - .2 * math.sin(t * .8), -1.5 - reach + .9 * k, 1.02 + .12 * k, -9 - 6 * math.sin(t * 1.3), -1, k, t + 2)
    shine(f, 540, 1000, .30 + .95 * k + .3 * lamp, .22 + .05 * k)
    title(f, i, 'BLACK', 330, 280, '#8f86b0', delay=.05)


def under(f, t, u, floor, water=True, dim=.72, z=46, cy=-19, x=1.0, peat=True):
    """Down in the pit, below the logs."""
    sky_glass(f, rows([(0, '#142c50'), (1, '#0c1a38')]), seed=17)
    f.view(x, cy, z, mid=900)


def s10(f, i):
    """Peat comes out in blocks, bucket after bucket."""
    t, u = f.t, wind(f, i)
    under(f, t, u, 0, cy=mix(-19, -20.5, u), z=mix(50, 54, u), x=1.6)
    face_ = mix(-.5, 8.5, ss(u))
    with f.world() as p:
        earth(p, -16, 18, hole=(-4.2, 9.6, -25.5), dim=.86)
        slab(p, -4.2, -25.5, 9.6, -11.2, '#28688c', 2.6, 72)
        logs(p, -5, 16)
        footing(p, -.4, 15)
        if face_ < 9.6:
            pane(p, [(face_ + .5, -17), (9.7, -17), (9.7, -25.5), (face_, -25.5), (face_ + .5 * math.sin(t * 9), -21)], '#4a2a18', 2.0, 23)
        for a, b, c in np.random.default_rng(4).random((40, 3)):                                        # murk
            q = (a + t * .22) % 1
            p.disc(face_ - 5 * q + .4, -24.5 + 7 * b + 1.5 * q, .12 + .22 * c, '#7a4a24', .8 * (1 - q), edge=LEAD, ew=.04)
        hit = math.sin(t * 6)
        diver(p, face_ - 3.1, -25.4, 6.4, arms=((-8 + 22 * hit, 6 + 12 * hit), (-118, -60)), legs=.3, lean=-9 + 3 * hit, lit=.15, hose=[(-1.6, 7.6), (-2.6, 10), (-2.4, 20)], t=t)
        q = (f.since(i) * .55) % 1                                                                       # the bucket
        by = mix(-24.6, -11, ss(q))
        p.line([(-2.9, by + 1.4), (-2.9, 4)], '#d9a24a', .14)
        pane(p, [(-3.8, by + 1.3), (-2.0, by + 1.3), (-2.3, by), (-3.5, by)], '#8fa0b4', .9, 3, lw=.08)
        p.poly(curve([(-3.7, by + 1.3), (-3.2, by + 2), (-2.5, by + 1.9), (-2.1, by + 1.3)], 5), '#4a2a18', edge=LEAD, ew=.08)
        bubbles(p, face_ - 3.1, -18.6, t, 10, 7, 1.2, .26, 6)
    shine(f, 560, 1020, 1.05, .44)
    title(f, i, 'BY HAND', 300, 200, delay=.1)


def s11(f, i):
    """Bags, side by side, four layers; a knife; grey mass runs together."""
    t, u = f.t, wind(f, i)
    under(f, t, u, 0, cy=mix(-20.4, -21.4, u), z=mix(58, 66, u), x=2.2)
    a = f.since(i)
    d = f.q[i][1] - f.q[i][0]
    n = int(cl(a / (.62 * d)) * 15 + .5)
    cut = at(f, i, .66, 1.0)
    with f.world() as p:
        earth(p, -16, 18, hole=(-4.2, 9.6, -25.5), dim=.86)
        slab(p, -4.2, -25.5, 9.6, -11.2, '#28688c', 2.6, 72)
        logs(p, -5, 16)
        footing(p, -.4, 15)
        for k in range(min(n, 15)):
            row, place = divmod(k, 4)
            sack(p, 8.0 - 3.05 * place - (.0 if row % 2 else .5), -25.45 + 1.02 * row, .96, cl(cut * 15 - (14 - k)), k)
        if n < 15:
            q = (a / (.62 * d) * 15 + .5) % 1
            p.line([(-2.9, mix(-13, -20, q) + 1), (-2.9, 4)], '#d9a24a', .14)
            sack(p, -2.9, mix(-13, -20, q), .96, 0, 3)
        x = mix(1.5, -1.6, cl(a / (.6 * d)))
        y = -25.4 + (2.0 if n > 7 else 0)
        slash = math.sin(t * 8) * (cut > .02)
        diver(p, x, y, 6.4, arms=((-30 + 26 * slash, -12 + 20 * slash) if cut > .02 else (-28, -50), (-130, -60)), legs=.3, lean=-10, lit=.15, hose=[(-1.4, 7.6), (-1.6, 10), (-1.2, 20)], t=t)
        if cut > .02:                                                                                   # the knife
            e = ray(x + .85, y + 4.4, -30 + 26 * slash, 1.1)
            w = ray(*e, -12 + 20 * slash - 10, 1.5)
            p.line([w, ray(*w, -24 + 20 * slash, 1.5)], LEAD, .42)
            p.line([w, ray(*w, -24 + 20 * slash, 1.4)], '#eef3f7', .24)
        bubbles(p, x, y + 7, t, 10, 6, 1.2, .26, 7)
    shine(f, 560, 980, 1.05, .44)
    title(f, i, 'CUT OPEN', 320, 210, delay=1.9)


def s12(f, i):
    """Dry. Blocks and bricks climb up to the old wall."""
    t, u = f.t, wind(f, i)
    sky_glass(f, rows([(0, '#3a66c0'), (.3, '#f0d890'), (1, '#f0c060')]), seed=18)
    f.view(mix(2.4, 2.8, u), mix(-20, -16.5, u), mix(56, 44, u), mid=900)
    water = mix(-11.5, -21.6, at(f, i, .30, 1.1))
    up = at(f, i, .58, 1.5)
    with f.world() as p:
        earth(p, -18, 20, hole=(-4.2, 9.6, -25.5))
        slab(p, -4.2, -25.5, 9.6, -11.2, '#e0b45c', 3.0, 78)
        stone = at(f, i, 0, .5)
        for k in range(15):
            row, place = divmod(k, 4)
            sack(p, 8.0 - 3.05 * place - (.0 if row % 2 else .5), -25.45 + 1.02 * row, .96, 1, k)
        if stone > 0:
            slab(p, -4.2, -25.5, 9.6, -21.3, '#aab4c0', 4.6, 79, a=stone)
        if water > -21.2:
            slab(p, -4.2, -21.3, 9.6, water, '#3f8fb0', 2.6, 72, a=.86)
        rows_ = int(up * 9.99)
        for r_ in range(rows_):                                                                       # the new masonry
            y = -21.3 + 1.14 * r_
            for c in range(6):
                x = .0 + 1.62 * c - (.8 if r_ % 2 else 0)
                tone = '#c8ccd4' if r_ < 4 else ['#c8402e', '#b0321f', '#d8583a'][(r_ + c) % 3]
                p.box(max(-.6, x), y, min(9.6, x + 1.62), y + 1.14, tone, edge=LEAD, ew=.13)
        logs(p, -5, 16) if up < .9 else logs(p, 9.6, 16)
        footing(p, -.4, 15)
        wall(p, 1, 13.6, 0, 20, '#d8c48c', 63, 2.8)
        lancet(p, 7.4, 6, 4.2, 11)
        if water < -18:
            for k, x in enumerate((-3.3, -1.5)):
                person(p, x, -21.3, 5.6, [RUBY, GREEN][k], BROWN, hat='cap', face=1, arms=((10 + 30 * math.sin(t * 6 + k * 2), 30), (-30, 10)), lean=-6)
        person(p, -8, 0, 5.7, '#c0702a', BROWN, hat='cap', face=1, arms=((-20, 10), (-40, -10)))
        p.line([(-2.6, 3), (-2.6, mix(-20, 0, (f.since(i) * .7) % 1))], '#d9a24a', .16)
    shine(f, 620, 900, 1.0, .70)
    title(f, i, 'DRY', 320, 290, delay=1.5)


def s13(f, i):
    """He sits on the edge in his rubber suit and smokes."""
    t, u = f.t, wind(f, i)
    sky_glass(f, rows([(0, '#2b62c0'), (.45, '#8cc4ea'), (.66, '#f4e0a0'), (.7, '#4f8f3a'), (1, '#24602c')]), seed=19)
    f.view(mix(.6, .2, u), mix(3.0, 3.4, u), mix(112, 122, u), mid=930)
    smoke = at(f, i, .44, .3)
    with f.world() as p:
        halo(p, 2.9, 9.4, 1.5, turn=t * .2)
        with p.at(-1.4, 2.6, 0, .021):
            cathedral(p)
        slab(p, -5, -4, 5, 0, '#4f8f3a', 1.5, 80)
        slab(p, -1.5, 0, 1.5, 1.35, '#a86a2c', 1.1, 81)
        bite = math.sin(t * 2.2)
        diver(p, 0, 0, 6.9, arms=((-40, 70 + 12 * bite), (-128, -58)), bare=True, sit=True, pipe=smoke > .3, t=t)
        helmet(p, -2.75, 1.45, .95, .0, False, -8)
        if smoke < .3:                                                                                  # a sandwich
            with p.at(1.62, 3.42 + .1 * bite, 20):
                p.poly([(-.5, -.12), (.5, -.12), (.5, .06), (-.5, .06)], '#e6b868', edge=LEAD, ew=.06)
                p.poly([(-.5, .1), (.5, .1), (.46, .3), (-.46, .3)], '#f4dca0', edge=LEAD, ew=.06)
        for n in range(9):
            q = (n / 9 + t * .28) % 1
            x, y = .70 + .6 * q + .35 * math.sin(q * 7 + t), 4.25 + 4.2 * q
            p.disc(x, y, .12 + .45 * q, CREAM, smoke * (1 - q) * .95, edge=LEAD, ew=.05)
        g = at(f, i, .74, .3)
        for n in range(6):                                                                              # germs, and what becomes of them
            a = n * 1.05 + t * .6
            x, y = 1.9 + 1.2 * math.cos(a), 6.9 + 1.0 * math.sin(a * 1.3)
            k = g * (1 - at(f, i, .84 + .02 * n, .2))
            if k > 0:
                p.disc(x, y, .22 * k, MOSS, edge=LEAD, ew=.05)
                for m in range(7):
                    p.line([(x + .2 * k * math.cos(m * .9), y + .2 * k * math.sin(m * .9)), (x + .36 * k * math.cos(m * .9), y + .36 * k * math.sin(m * .9))], MOSS, .06)
                for s in (-1, 1):
                    p.disc(x + s * .07, y + .04, .03, LEAD)
    shine(f, 760, 560, 1.05, .66)
    title(f, i, 'LUNCH', 320, 260)


def s14(f, i):
    """A rose window: six petals of work, and the years go round."""
    t, u = f.t, wind(f, i)
    a = f.since(i)
    sky_glass(f, rows([(0, '#1a1440'), (.5, '#3a1a5c'), (1, '#1a1440')]), cell=160, seed=21)
    f.view(0, 0, mix(104, 112, u), mid=880)
    turn = a * .55
    with f.world() as p:
        p.poly(oval(0, 0, 4.75, 4.75, 60), '#b9a874', edge=LEAD, ew=.14)
        for ring_, (r0, r1, n, tones) in enumerate(((3.1, 4.4, 24, (RUBY, COBALT, GOLD, GREEN)), (1.75, 3.0, 12, (COBALT, VIOLET)))):
            for k in range(n):
                b0, b1 = turn * (1 if ring_ else -.7) + 2 * math.pi * k / n, turn * (1 if ring_ else -.7) + 2 * math.pi * (k + 1) / n
                q = [(r0 * math.cos(b), r0 * math.sin(b)) for b in np.linspace(b0, b1, 5)] + [(r1 * math.cos(b), r1 * math.sin(b)) for b in np.linspace(b1, b0, 5)]
                lit = (k < 6 * cl(a / .9) + .01) if ring_ else True
                tone = (GOLD if lit and k < 6 else tones[k % 2]) if ring_ else tones[k % len(tones)]
                p.poly(q, tone, edge=LEAD, ew=.09)
                m = (b0 + b1) / 2
                p.disc((r0 + r1) / 2 * math.cos(m), (r0 + r1) / 2 * math.sin(m), .20 if ring_ else .17, CREAM if (k + ring_) % 2 else AMBER, edge=LEAD, ew=.06)
        p.poly(oval(0, 0, 1.68, 1.68, 40), '#2f8fb0', edge=LEAD, ew=.14)
        with p.clip(oval(0, 0, 1.6, 1.6, 40)):
            slab(p, -2, -2, 2, 2, '#2f7ab0', .7, 82)
            bubbles(p, .1, -.6, t, 12, 2.6, 1.6, .11, 8)
            diver(p, 0, -1.55 + .25 * math.sin(t * 2.4), 2.75, arms=((-50 + 20 * math.sin(t * 5), -20), (-130 - 20 * math.sin(t * 5), -160)), legs=.2, lit=.3, hose=[(.4, 7.6), (.1, 10)], t=t)
    shine(f, 540, 880, 1.15, .5)
    k = at(f, i, .42, .3)
    f.big(i, '6 HOURS A DAY', y=300, size=150, colour=GOLD, delay=.05)
    if not f.clean and k > 0:
        year = 1906 + min(5, int(max(0, a - .42 * (f.q[i][1] - f.q[i][0])) / .22))
        f.s.text(str(year), W / 2, 1690, 250, col(GOLD)[:3], k, outline=.09)


def s15(f, i):
    """The long building in a cut, and its new feet light up one by one."""
    t, u = f.t, wind(f, i)
    k = cl((f.since(i) + .05) / 1.9)
    sky_glass(f, rows([(0, '#142c70'), (.3, '#3f78d0'), (.5, '#f0a040'), (1, '#142c70')]), seed=22)
    f.view(mix(-150, 90, ss(u)), 10, 3.5, mid=930)
    with f.world() as p:
        cathedral(p)
        for a, b, c, cell in ((0, -6, '#4f8f3a', 14), (-6, -30, '#8a5a30', 20), (-30, -52, '#cfc08a', 20), (-52, -84, '#3d2416', 18), (-84, -104, '#c98a3c', 12), (-104, -260, '#e6e0c4', 26)):
            slab(p, -520, b, 520, a, c, cell, int(-b), tall=.8)
        n = 46
        for m in range(n):
            x = mix(-292, 262, m / (n - 1))
            on = cl(k * (n + 4) - m)
            if on > 0:
                y = mix(-84, -30, on)
                p.box(x - 5, -84, x + 5, -70, '#dfe6ee', edge=LEAD, ew=1.2)
                p.box(x - 5, -70, x + 5, max(-69, y), ['#e2553a', '#c8402e'][m % 2], edge=LEAD, ew=1.2)
        p.box(-296, -30, 266, -20, '#a9a7b8', edge=LEAD, ew=1.4)
    shine(f, 540, 1100, 1.02, .62)
    if not f.clean:
        f.s.digits(f'{int(235 * eo(cl(k * 2.1))):,}', W / 2, 330, 250, col(GOLD)[:3], 1 - at(f, i, .48, .15))
        f.s.digits(f'{int(round(25000 * eo(cl(k * 2.1 - 1.0)), -2)):,}', W / 2, 330, 250, col(GOLD)[:3], at(f, i, .50, .15))


def s16(f, i):
    """15 July 1912."""
    t, u = f.t, wind(f, i)
    sky_glass(f, rows([(0, '#5b2a86'), (.5, '#a8325a'), (1, '#4a1c5c')]), cell=140, seed=23)
    come = eo(cl(f.since(i) / 1.3))
    f.view(0, mix(3.5, 3.9, u), mix(128, 136, u), mid=900)
    with f.world() as p:
        for x in (-3.1, 0, 3.1):
            lancet(p, x, 4.0, 1.9, 6.8, [(RUBY, GOLD, COBALT), (COBALT, GOLD, GREEN), (GREEN, RUBY, GOLD)][int(x / 3.1) + 1], '#cdbf98')
        slab(p, -5, -4, 5, 0, '#b8142e', 1.4, 83, tall=.6)
        for k in range(7):
            person(p, -4.2 + 1.4 * k, .5, 4.4, [NAVY, VIOLET, GREEN, BROWN][k % 4], '#22203a', hat=['top', 'bowler', None][k % 3], face=1 if k < 3 else -1)
        shake = 7 * math.sin(t * 9) * at(f, i, .45, .2)
        x = mix(-4.6, -1.32, come)
        person(p, x, 0, 6.5, '#a8122a', '#1c1a3a', hat='crown', face=1, beard=True, hair='#8a5a2c', coat=True, step=.5 * math.sin(t * 8) * (1 - come), arms=((-30 + shake, 4 + shake), (-84, -70)))
        p.line(curve([(x - .5, 4.6), (x, 4.2), (x + .5, 4.6)], 6, False), GOLD, .16)
        person(p, 1.32, 0, 6.2, '#26324a', '#1c1a2c', hat=None, face=-1, moustache=True, coat=True, arms=((-30 - shake, 4 - shake), (-84, -80)), lean=5)
        k = at(f, i, .55, .3)
        if k > 0:
            for m in range(12):
                g = m * .5236 + t
                p.line([(.55 * math.cos(g), 4.12 + .55 * math.sin(g)), ((.75 + .5 * k) * math.cos(g), 4.12 + (.75 + .5 * k) * math.sin(g))], GOLD, .09)
    shine(f, 540, 760, 1.08, .60)
    title(f, i, '1912', 320, 290)


def statue(p, x, y, h, who, glow=0., tone='#5f8f7c'):
    """A small bronze: a man in diving dress, his helmet under the arm. who: 'fox' clean-shaven and thin, 'walker' broad with a moustache."""
    with p.at(x, y, 0, h / 7, sx=h / 7 * (1.0 if who == 'walker' else .84)):
        c = mix_hex(tone, '#ffe9a0', glow)
        d = mix_hex(c, '#000010', .35)
        for s in (-1, 1):
            limb(p, [(s * .40, 2.7), (s * .52, 1.6), (s * .55, .55)], .9, c)
            p.poly(curve([(s * .55 - .5, 0), (s * .55 - .44, .55), (s * .55, .7), (s * .55 + .44, .55), (s * .55 + .5, 0)], 5), d, edge=LEAD, ew=.09)
        pane(p, curve([(-.95, 4.9), (.95, 4.9), (1.1, 4.0), (.95, 2.9), (.8, 2.2), (-.8, 2.2), (-.95, 2.9), (-1.1, 4.0)], 6), c, .95, 5, lw=.09)
        p.line([(-.9, 2.95), (.9, 2.95)], d, .2)
        limb(p, [(.9, 4.6), (1.5, 3.7), (1.15, 2.9)], .66, c)
        limb(p, [(-.9, 4.6), (-1.5, 3.7), (-1.2, 2.8)], .66, c)
        p.poly(curve([(-.78, 4.98), (-.6, 5.26), (.6, 5.26), (.78, 4.98), (0, 4.6)], 6), d, edge=LEAD, ew=.08)
        p.poly(oval(0, 6.0, .52 if who == 'walker' else .44, .64 if who == 'walker' else .68, 26), c, edge=LEAD, ew=.11)
        for s in (-1, 1):
            p.disc(s * .18, 6.08, .06, LEAD)
        p.line([(0, 6.02), (.08, 5.85)], d, .07)
        if who == 'walker':
            p.line(curve([(-.34, 5.66), (-.14, 5.80), (0, 5.76), (.14, 5.80), (.34, 5.66)], 6, False), LEAD, .17)
            p.poly(curve([(-.54, 6.22), (-.5, 6.6), (0, 6.82), (.5, 6.6), (.54, 6.22), (0, 6.36)], 6), d, edge=LEAD, ew=.09)
        else:
            p.line([(-.13, 5.66), (.13, 5.66)], LEAD, .07)
            p.poly(curve([(-.46, 6.2), (-.44, 6.55), (-.1, 6.74), (.36, 6.62), (.46, 6.25), (.1, 6.42)], 6), d, edge=LEAD, ew=.09)
    with p.at(x + h * .19, y + h * .43, 0, h * .125):
        p.poly(oval(0, 0, 1, 1, 26), mix_hex(tone, '#ffe9a0', glow), edge=LEAD, ew=.13)
        p.poly(oval(0, 0, .46, .46, 20), mix_hex(tone, '#000010', .5), edge=LEAD, ew=.13)
        p.line([(-.9, -.85), (.9, -.85)], mix_hex(tone, '#000010', .35), .3)


def plinth(p, y=0.):
    slab(p, -1.9, y - 1.0, 1.9, y, '#b9a8c8', 1.0, 84, tall=.7)
    slab(p, -1.5, y - 3.4, 1.5, y - 1.0, '#9f8cb8', 1.0, 85, tall=.7)
    slab(p, -2.3, y - 6, 2.3, y - 3.4, '#b9a8c8', 1.2, 86, tall=.7)


def s17(f, i):
    """1964: the cloth falls."""
    t, u = f.t, wind(f, i)
    sky_glass(f, rows([(0, '#14503c'), (.5, '#2f9a6a'), (1, '#14402c')]), cell=140, seed=24)
    z = at(f, i, .56, .8)
    f.view(mix(0, .05, z), mix(2.4, 5.2, z), mix(122, 232, z), mid=900)
    drop = at(f, i, .24, .6)
    with f.world() as p:
        halo(p, 0, 6.0, 2.6, ('#bfe88a', GOLD, '#8fd07a'), 20, t * .1)
        plinth(p)
        statue(p, 0, 0, 7, 'fox')
        if drop < 1:
            y = -7.5 * drop * drop
            pane(p, curve([(-1.9, -.6 + y), (-1.5, 4.5 + y), (-.7, 6.9 + y), (.6, 7.0 + y), (1.6, 4.6 + y), (2.1, -.5 + y), (1.0, -.1 + y), (0, -.6 + y), (-1, -.1 + y)], 6), RUBY, 1.0, 87)
        for s, tone in ((-1, NAVY), (1, VIOLET)):
            person(p, s * 3.0, -4.6, 5.6, tone, '#22203a', face=-s, hat='bowler' if s < 0 else None, arms=((40 + 14 * math.sin(t * 9), 80), (30 - 14 * math.sin(t * 9), 70)))
    shine(f, 540, 700, 1.05, .60)
    k = at(f, i, .70, .25)
    if not f.clean:
        for n in range(3):
            f.s.text('?', 250 + 290 * n, 420 - 60 * (n == 1) + 14 * math.sin(t * 4 + n), 300, col(GOLD)[:3], cl(k * 3 - n), outline=.09)


def s18(f, i):
    """Two men in an old photograph: the sculptor took the left one."""
    t, u = f.t, wind(f, i)
    sky_glass(f, rows([(0, '#6a3a14'), (.5, '#b87430'), (1, '#5a2e10')]), cell=150, seed=25)
    f.view(0, mix(3.6, 3.8, u), mix(118, 124, u), mid=900)
    k = at(f, i, .30, .3)
    with f.world() as p:
        with p.at(0, 0, -2):
            slab(p, -4.1, -.9, 4.1, 8.3, '#f4e6c0', 3.0, 88)
            slab(p, -3.7, -.1, 3.7, 7.9, '#8a6a42', 1.6, 89)
            halo(p, -1.75, 5.75, 1.45 * k + .001, (GOLD, '#ffe9a0', AMBER), 18, t * .3)
            statue(p, -1.75, .2, 6.5, 'fox', 0, '#d8b47c')
            statue(p, 1.75, .2, 6.5, 'walker', 0, '#c09a62')
        if k > 0:
            x = [(-1.75 + 1.75 * math.cos(a), 5.6 + 1.9 * math.sin(a)) for a in np.linspace(.6, .6 + 6.5 * k, 40)]
            p.line(x, LEAD, .34)
            p.line(x, RUBY, .22)
    shine(f, 400, 700, 1.05, .60)
    f.big(i, 'WRONG MAN', y=300, size=200, colour='#ff6a5a', delay=.35)
    f.label('ENGINEER', -1.75, 7.45, 84, WHITE, k, dy=18)
    f.label('DIVER', 1.75, 7.45, 84, WHITE, k, dy=10)


def s19(f, i):
    """The right man at last, under the window that tells all this."""
    t, u = f.t, wind(f, i)
    z = at(f, i, .34, 1.5)
    c = f._open().c
    c.set_source_rgb(*col('#141019')[:3])
    c.paint()
    f.view(0, mix(6.2, 9.6, z), mix(150, 62, z), mid=900)
    with f.world() as p:
        slab(p, -12, -8, 12, 26, '#3a3348', 2.6, 90, tall=.6)
        arch = [(-4.6, 7)] + [(-4.6 + 4.6 * (1 - math.cos(a)), 15.5 + 7 * math.sin(a)) for a in np.linspace(0, math.pi / 2, 12)] + [(4.6 - 4.6 * (1 - math.cos(a)), 15.5 + 7 * math.sin(a)) for a in np.linspace(math.pi / 2, 0, 12)] + [(4.6, 7)]
        p.line(arch + [arch[0]], '#8a7f9a', 1.1)
        with p.clip(arch):
            for k in range(14):
                for j in range(20):
                    d = die(k, j, 91)
                    y = 7 + .85 * j
                    tone = [COBALT, '#2f6fcb', NAVY][int(d[2] * 2.9)] if y < 13.4 else [AMBER, GOLD, '#f0a040'][int(d[2] * 2.9)] if y < 15 else [SKY, '#3f78d0'][int(d[2] * 1.9)]
                    p.box(-4.9 + .72 * k, y, -4.9 + .72 * (k + 1), y + .85, tone, edge=LEAD, ew=.09)
            with p.at(.3, 13.6, -2.4, .021):
                cathedral(p)
            halo(p, 0, 12.2, 1.35, turn=-t * .2)
            bubbles(p, 1.7, 8, t, 9, 5, 1.4, .18, 3)
            diver(p, 0, 7.5, 5.4, arms=((-22 + 8 * math.sin(t * 2), 34), (202 - 8 * math.sin(t * 2), 146)), lit=.4, hose=[(.9, 8.2), (.3, 10.5)], t=t)
        p.line(arch + [arch[0]], LEAD, .35)
        for x in (-8.2, 8.2):                                                                            # pillars
            slab(p, x - 1.3, -8, x + 1.3, 26, '#564c6a', 1.6, 92, tall=.7)
        slab(p, -12, -8, 12, -.9, '#4a3f5c', 2.0, 93, tall=.45)
        with p.at(0, 0):
            slab(p, -1.5, -3.0, 1.5, 0, '#b9a874', .9, 94, tall=.7)
            slab(p, -1.9, -3.6, 1.9, -3.0, '#d8c48c', .9, 95, tall=.7)
        statue(p, 0, 0, 5.2, 'walker', .18, '#c07a3a')
        for s, h, tone in ((-1, 5.2, RUBY), (-1.45, 3.4, GOLD), (1.15, 5.5, GREEN)):
            person(p, s * 4.0, -4.4, h, tone, '#22203a', face=-1 if s > 0 else 1, arms=((24, 44), (-70, -60)))
        for k in range(5):                                                                               # colour falls on the floor
            p.poly([(-4.4 + 1.8 * k, -4.9), (-2.8 + 1.8 * k, -4.9), (-3.6 + 2.5 * k, -8), (-6.0 + 2.5 * k, -8)], [COBALT, AMBER, RUBY, GOLD, GREEN][k], .30)
    shine(f, 540, mix(900, 560, z), 1.15, .55)
    f.big(i, '37 YEARS', y=300, size=220, colour=GOLD, delay=1.0)


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]


def draw(f):
    SHOTS[f.i](f, f.i)


def cover(f):
    f.t = 1.9
    s0(f, 1)
    f.s.text('THE DIVER', W / 2, 260, 200, col(GOLD)[:3], outline=.10, fit=980)
    f.s.text('BELOW', W / 2, 1740, 300, col(GOLD)[:3], outline=.09, fit=980)


def sound(m):
    at_, end = m.at, lambda i: m.q[i][1]
    m.score('dream', 0, at_(3), .8)
    m.score('night', at_(3), at_(6), .6)
    m.score('dream', at_(6), at_(9), .8)
    m.score('tide', at_(9), at_(12), .35)
    m.score('lounge', at_(12), at_(14), .7)
    m.score('dream', at_(14), at_(17), 1.)
    m.score('carnival', at_(17), at_(19), .7)
    m.score('dream', at_(19), m.seconds, .7)
    m.fx(m.bell(3.0, 196), .03, .8)
    m.fx(m.groan(2.4, 52, 44), .2, .8)
    bub = lambda t0, n, g=.16: [m.fx(m.ping(66 + (k * 7) % 19, .22), t0 + .17 * k, g, (k % 5) / 2.5 - 1) for k in range(n)]
    bub(.3, 14)
    m.fx(m.crack(), at_(1) + 1.5, .7)
    m.fx(m.groan(1.6, 90, 70), at_(1) + 1.9, .6)
    for k in range(2):                                                                                     # owls
        for n in range(2):
            m.fx(m.horn(.64, 330 - 40 * k), at_(1) + 2.9 + .5 * k + .40 * n, .35, .5 - k)
    for n in range(12):
        m.fx(m.boom(.5, 84), at_(2) + .05 + .21 * n, .5, (n % 5) / 2.5 - 1)
        m.fx(m.knock(150), at_(2) + .05 + .21 * n, .5, (n % 5) / 2.5 - 1)
    m.fx(m.groan(2.2, 58, 36), at_(3) + 1.0, 1.0)
    m.fx(m.rush(1.6, 200, 900), at_(3) + 1.2, .3)
    m.fx(m.rush(max(1.2, at_(5) - at_(4) - 1.0), 300, 4200), at_(4) + 1.0, 1.0)
    m.fx(m.boom(1.6, 46), at_(4) + 1.0, .8)
    for n in range(8):
        m.fx(m.rush(.24, 300, 1800) * 1.4, at_(5) + .1 + .34 * n, .5, -.5)
    m.fx(m.rumble(1.8, 110), at_(5) + 1.9, 1.8)
    m.fx(m.crack(), at_(5) + 2.2, .9)
    m.fx(m.boom(2.0, 34), at_(5) + 2.7, 1.1)
    m.fx(m.bell(2.8, 392), at_(6) + 1.7, .6)
    m.fx(m.bell(2.8, 523), at_(6) + 1.8, .4)
    for u, f0 in ((.7, 150), (1.0, 130), (2.3, 260)):
        m.fx(m.clank(f0), at_(7) + u, .8)
        m.fx(m.boom(.9, 60), at_(7) + u, .6)
    for n in range(9):
        m.fx(m.rush(.34, 500, 2400), at_(8) + .1 + .42 * n, .30)
    bub(at_(8) + 1.2, 12)
    m.fx(m.boom(2.4, 30), at_(9) + .05, .9)
    for n in range(7):
        m.fx(m.rush(.8, 260, 900), at_(9) + .2 + .62 * n, .24)
    bub(at_(9) + 1.5, 16, .10)
    for n in range(7):
        m.fx(m.knock(100 + 12 * (n % 3)), at_(10) + .15 + .36 * n, .6, .3)
    bub(at_(10) + .2, 12, .12)
    for n in range(8):
        m.fx(m.boom(.5, 70), at_(11) + .1 + .34 * n, .6, (n % 3) - 1)
    m.fx(m.whoosh(.35, 1800, 7000), at_(11) + 2.9, .6)
    m.fx(m.whoosh(.35, 1800, 7000), at_(11) + 3.3, .5)
    m.fx(m.rush(1.3, 200, 2200), at_(12) + 1.0, .6)
    for n in range(12):
        m.fx(m.clank(620 + 60 * (n % 3)), at_(12) + 2.3 + .17 * n, .22, (n % 5) / 2.5 - 1)
    m.fx(m.bell(2.2, 440), at_(13) + .05, .5)
    m.fx(m.rush(.9, 300, 900), at_(13) + 2.2, .3)
    for n in range(6):
        m.fx(m.ping(90 - n, .2), at_(13) + 4.0 + .1 * n, .2)
    for n in range(12):
        m.fx(m.tick(1300 + 60 * (n % 2)), at_(14) + .05 + .22 * n, .5)
    for n in range(20):
        m.fx(m.ping(60 + n, .4), at_(15) + .05 + .10 * n, .16, n / 10 - 1)
    m.fx(m.crowd(at_(17) - at_(16)), at_(16), .8)
    for k, n in enumerate((67, 71, 74, 79)):
        m.fx(m.bell(2.4, 440 * 2 ** ((n - 69) / 12)), at_(16) + .05 + .16 * k, .35)
    m.fx(m.whoosh(.7, 300, 2600, False), at_(17) + .7, .7)
    m.fx(m.crowd(1.6), at_(17) + .9, .5)
    m.fx(m.alarm(.5, 196), at_(18) + .25, .6)
    m.fx(m.boom(1.4, 50), at_(18) + .25, .7)
    for k, n in enumerate((67, 72, 76, 79, 84)):
        m.fx(m.bell(3.0, 440 * 2 ** ((n - 69) / 12)), at_(19) + .9 + .12 * k, .34, k / 2.5 - 1)
