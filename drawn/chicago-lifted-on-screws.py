"""Chicago, 1860: six hundred men turn six thousand screws and lift a row of open stores out of the mud. You are one of them.

A toy city seen from one fixed corner: P(x, y, z) folds feet into the picture, x runs down to the right, y down to the left, z up.
Every box has three flat tones: top, left side, right side. The camera never tilts, it only slides and zooms.
"""
import functools
import math

import numpy as np

from kit.cut import C, H, W, Art, cl, col, eo, mix, ss
from kit.mind import curve, figure, mix_hex

ID = 'chicago-lifted-on-screws'
STRUCTURE = 'The Raising of Chicago'
WORLD = 'Iso Block'
TELLING = "One worker's shift"
KIND = 'city'
COUNTRY = 'USA'
OPENING = 'you are there'
ENDING_KIND = 'last action'
TOPIC = 'Raising of Chicago'
TITLE = 'They Lifted a Whole Chicago Block While the Stores Stayed Open'
ABOUT = ('In 1860, six hundred men with six thousand jackscrews raised a 320-foot row of stores on Lake Street in Chicago by 4 feet 8 inches, in five days, while people kept shopping inside. '
         'The city was lifting itself out of a swamp to make room for sewers. The worker is imagined; ten screws a man and eleven inches a day are our own arithmetic from those numbers.')
TAGS = ['Raising of Chicago', 'Chicago History', 'George Pullman', 'Engineering', 'City']
SOURCES = [
    ('Lake Street 1860: 320 feet, 600 men, 6,000 jackscrews, 4 feet 8 inches in five days, open for business, thousands walked underneath; Tremont House, six stories, guests stayed, steps steeper every day; cholera, six percent; Pullman took part', 'https://en.wikipedia.org/wiki/Raising_of_Chicago'),
    ('13 stores, about 35,000 tons, one quarter turn at a time to the foreman\'s call, patrons kept coming in, no pane of glass broken, 1,424 cholera deaths in 1854, sewers', 'https://www.popsci.com/technology/raising-chicago-build-sewer-1800s/'),
    ('The whistle, and every laborer giving his screws a quarter turn at the same moment (Tremont House)', 'https://cornellpress.manifoldapp.org/read/2a1a7d96-22aa-43bc-8cbb-49f1e5152e96/section/e60f3f7f-bf98-47dc-8250-0108ba088292'),
    ('600 men, 6,000 screws, five days, 35,000 tons, people shopped as if nothing was happening', 'https://drloihjournal.blogspot.com/2017/08/raising-chicago-streets-out-of-mud-in.html'),
    ('Sewer pipes were laid on top of the old streets and covered with fill; every jack turned by the same amount at the same time', 'https://industrialscenery.blogspot.com/2015/11/raising-chicagos-street-level-to-add.html'),
    ('Cholera of 1854: about 1 in 20 people', 'https://www.enjoyillinois.com/plan-your-trip/travel-inspiration/raising-chicago/'),
    ('Pullman made his early fortune raising buildings, then built sleeping cars from 1864', 'https://www.nps.gov/pull/learn/historyculture/a-brief-overview-of-the-pullman-story.htm'),
]
TYPE = dict(family='Alfa Slab One', edge='#2e2a4f')
CAPTION = dict(family='Fira Sans SemiBold', size=74, colour='#2e2a4f', strong='#d8432b', edge='#fff3e8', outline=0, shadow=False, plate=('#fff3e8', .97))
PACE = 1.0
LINES = [
    ('You have *ten screws,*|and a *city block* to lift.', None, .28),
    ('Chicago, 1860.|Above you: *thirteen* stores,|full of *shoppers.*', 'Chicago, eighteen sixty. Above you: thirteen stores, full of shoppers.', .28),
    ('Six hundred *men.*|Six thousand *screws.*|Thirty-five thousand *tons.*', None, .30),
    ('Why? The city sits in a *swamp.*|Dirty water has nowhere to *go.*', None, .28),
    ('In 1854, *cholera* killed|about one in *twenty* people.', 'In eighteen fifty-four, cholera killed about one in twenty people.', .36),
    ('So the new *sewers* go right|on *top* of the old streets.', None, .22),
    ('And the streets rise|to *cover* them.', None, .28),
    ('But now every front door|is down in a *hole.*', None, .30),
    ('So the stores have to come *up.*|And that\'s *your* job.', None, .28),
    ('The *whistle* blows.|A *quarter* turn. All together.', None, .30),
    ('If one corner goes too *fast,*|the walls *crack.*', None, .28),
    ('Upstairs, nobody *closes.*|Somebody is trying on a *hat.*', None, .28),
    ('By evening, you\'ve lifted them|about *eleven inches.*', None, .28),
    ('Day *five.*|Four feet, *eight inches.*', None, .28),
    ('*Thousands* come|to walk *underneath.*', None, .28),
    ('Next year, it\'s a *hotel.*|Six stories. The guests stay *in.*', None, .26),
    ('One of them swears the front steps|get *steeper* every day.', None, .28),
    ('One of your bosses|is George *Pullman.*|Later, he builds *sleeping cars.*', None, .30),
    ('And your block?|Not one *window* is broken.', None, .28),
    ('Last *whistle.* You drop your bar,|climb out, and buy a *hat.*', None, .20),
]
PEACH, CORAL, BLUE, MINT, INK, CREAM = '#f7d9c4', '#ff8c69', '#6c8ef5', '#3dbe8b', '#2e2a4f', '#fff3e8'
MUD, SOIL, WOOD, STREET, BRICK, SUN = '#8a5a4a', '#6e4540', '#e0a066', '#c9bfe0', '#d8604a', '#ffc94d'
D, SW, ST, N = 40., 17., 12., 13                                             # depth of the row, width of a store, height of a story, stores
FLOORS = [4, 5, 4, 4, 5, 5, 4, 5, 4, 4, 5, 4, 5]
WALLS = ['#ff8c69', '#fff3e8', '#6c8ef5', '#ffc94d', '#d8604a', '#f7d9c4', '#3dbe8b', '#fff3e8', '#ff8c69', '#a9b9fb', '#d8604a', '#ffc94d', '#6c8ef5']
SIGNS = ['TEA', 'HATS', 'BOOTS', 'MUSIC', 'BANK', 'TOYS', 'BOOKS', 'SILK', 'HATS', 'CLOCKS', 'DRUGS', 'HATS', 'SHOES']


def P(x, y, z=0.):
    return (x - y) * .866, z - (x + y) * .5


def shade(c, k):
    """k < 1 leans to violet, k > 1 to white: shadows here are never grey."""
    return mix_hex('#3a2f6b', c, k) if k <= 1 else mix_hex(c, '#ffffff', k - 1)


def top(p, x0, y0, x1, y1, z, c, a=1.):
    p.poly([P(x0, y0, z), P(x1, y0, z), P(x1, y1, z), P(x0, y1, z)], c, a)


def fy(p, x0, x1, z0, z1, y, c, a=1.):
    """A wall that looks down to the left."""
    p.poly([P(x0, y, z0), P(x1, y, z0), P(x1, y, z1), P(x0, y, z1)], c, a)


def fx(p, y0, y1, z0, z1, x, c, a=1.):
    """A wall that looks down to the right."""
    p.poly([P(x, y0, z0), P(x, y1, z0), P(x, y1, z1), P(x, y0, z1)], c, a)


def box(p, x, y, z, dx, dy, dz, c, a=1.):
    top(p, x, y, x + dx, y + dy, z + dz, shade(c, 1.28), a)
    fy(p, x, x + dx, z, z + dz, y + dy, shade(c, 1.), a)
    fx(p, y, y + dy, z, z + dz, x + dx, shade(c, .74), a)


def write(p, text, x, y, z, size, tone, on='y', align=.5, family='Alfa Slab One'):
    """Letters painted on a wall ('y' or 'x') or on the ground ('z')."""
    c = p.c
    c.save()
    c.translate(*P(x, y, z))
    c.transform(C.Matrix(*{'y': (.866, -.5, 0, -1), 'x': (.866, .5, 0, -1), 'z': (.866, -.5, -.866, -.5)}[on], 0, 0))
    c.select_font_face(family)
    c.set_font_size(size)
    c.move_to(-c.text_extents(text)[4] * align, 0)
    c.set_source_rgba(*(col(tone)))
    c.show_text(text)
    c.restore()


# --- toy people ---------------------------------------------------------------------------------------
SHIRTS = ['#fff3e8', '#ff8c69', '#6c8ef5', '#3dbe8b', '#ffc94d', '#d8604a', '#a9b9fb']


def guy(p, x, y, z=0., h=7., shirt='#fff3e8', legs='#2e2a4f', hat='#6e4540', skin='#e8b08c', step=0., face=1, arm=None, skirt=False, shadow=True, a=1.):
    """A little figure; arm is a point in feet (across, up) that both hands hold."""
    sx, sy = P(x, y, z)
    if shadow:
        p.disc(sx + .10 * h, sy - .01 * h, .20 * h, INK, .28 * a, squash=.5)
    with p.at(sx, sy, 0, h, sx=h * face):
        if skirt:
            p.poly([(-.08, .55), (.08, .55), (.22, .02), (-.22, .02)], legs, a)
        else:
            for s in (-1, 1):
                p.line([(.04 * s, .44), (.07 * s + .13 * step * s, .03)], legs, .11, a)
        p.poly([(-.13, .42), (.13, .42), (.14, .72), (.08, .78), (-.08, .78), (-.14, .72)], shirt, a)
        if arm:
            for s in (0, .04):
                p.line([(-.02 + s, .69 - s), (arm[0] / h * .5 + .03, arm[1] / h * .5 + .33 - s), (arm[0] / h, arm[1] / h)], shade(shirt if not isinstance(shirt, tuple) else '#fff3e8', .86), .075, a)
            p.disc(arm[0] / h, arm[1] / h, .05, skin, a)
        else:
            for s in (-1, 1):
                p.line([(.13 * s, .70), (.18 * s - .08 * step * s, .46)], shade(shirt, .86), .07, a)
        p.disc(.01, .89, .105, skin, a)
        if hat == 'bonnet':
            p.poly(curve([(-.13, .84), (-.13, 1.0), (.02, 1.05), (.12, .98), (.05, .92), (-.02, .80)], 6), '#fff3e8', a)
        elif hat == 'top':
            p.box(-.09, .95, .10, 1.18, INK, a)
            p.line([(-.17, .96), (.18, .96)], INK, .035, a)
        elif hat:
            p.poly([(-.11, .93), (.11, .93), (.10, 1.01), (-.10, 1.01)], hat, a)
            p.line([(-.02, .94), (.19, .94)], hat, .035, a)


# --- screws ----------------------------------------------------------------------------------------------
def jack(p, x, y, z, reach, turn=0., s=1., bar=True, hot=False):
    """A jackscrew standing at (x, y, z), its head at z + reach. turn in degrees."""
    r = 1.0 * s
    bx, by = P(x, y, z)
    hx, hy = P(x, y, z + reach)
    p.disc(bx + .8 * s, by - .2 * s, 2.0 * s, INK, .25, squash=.5)
    p.poly([(bx - 1.9 * s, by), (bx + 1.9 * s, by), (bx + 1.0 * s, by + 3.0 * s), (bx - 1.0 * s, by + 3.0 * s)], '#4a4580')
    p.poly([(bx + .2 * s, by - .3 * s), (bx + 1.9 * s, by), (bx + 1.0 * s, by + 3.0 * s), (bx + .2 * s, by + 3.0 * s)], '#2e2a4f')
    p.disc(bx, by, 1.9 * s, '#4a4580', squash=.42)
    p.line([(bx, by + 2.6 * s), (hx, hy - .4 * s)], '#6a4a2a', 1.5 * r, round_=False)
    p.line([(bx, by + 2.6 * s), (hx, hy - .4 * s)], '#ffb84d' if not hot else '#ff5a3a', 1.2 * r, round_=False)
    k = by + 2.9 * s + (turn / 90 * .45 * s) % (.75 * s)
    while k < hy - .5 * s:
        p.line([(hx - .60 * r, k), (hx + .60 * r, k + .34 * s)], '#a8641c', .17 * s)
        k += .75 * s
    p.box(hx - 1.3 * s, hy - .8 * s, hx + 1.3 * s, hy, '#4a4580')
    p.box(hx + .2 * s, hy - .8 * s, hx + 1.3 * s, hy, '#2e2a4f')
    if bar:
        a = math.radians(turn)
        m = by + 3.3 * s
        dx, dy = 4.6 * s * math.cos(a), 2.3 * s * math.sin(a)
        p.line([(bx - .25 * dx, m - .25 * dy), (bx + dx, m + dy)], INK, .62 * s)
        p.line([(bx - .25 * dx, m - .25 * dy + .08 * s), (bx + dx, m + dy + .08 * s)], '#fff3e8', .24 * s)
        return bx + dx, m + dy


def beats(f, i, per=.95, first=.25):
    """Quarter turns done since line i began: they come in steps, all together."""
    u = max(0., (f.since(i) - first) / per)
    return math.floor(u) + ss((u % 1) / .42)


# --- the row of stores ----------------------------------------------------------------------------------------
def window(p, x, y, z, w, h, frame='#fff3e8', glass='#8fb4ff', lit=False):
    fy(p, x - .5, x + w + .5, z - .5, z + h + .7, y, frame)
    fy(p, x, x + w, z, z + h, y, SUN if lit else glass)
    p.poly([P(x, y, z + h * .35), P(x + w * .55, y, z + h), P(x + w * .25, y, z + h), P(x, y, z + h * .7)], '#ffffff', .45)
    fy(p, x + w / 2 - .14, x + w / 2 + .14, z, z + h, y, frame)
    fy(p, x, x + w, z + h / 2 - .12, z + h / 2 + .12, y, frame)
    box(p, x - .8, y, z - 1.0, w + 1.6, .7, .5, frame)


def front(p, n, lit=0):
    """The street side of store n."""
    x, c, k = n * SW, WALLS[n], FLOORS[n]
    r = np.random.default_rng(n)
    fy(p, x, x + SW, 0, k * ST, D, shade(c, 1.))
    trim = '#fff3e8' if c != '#fff3e8' else '#6c8ef5'
    for q in range(1, k):
        for m in range(3):
            window(p, x + 1.9 + m * 4.9, D, q * ST + 2.6, 3.0, 6.0, trim, lit=r.random() < lit)
    fy(p, x + 1.0, x + 10.2, 1.2, 8.2, D, INK)                                  # display window
    fy(p, x + 1.5, x + 9.7, 1.7, 7.8, D, '#ffe3a0')
    for m in range(3):
        a = x + 2.3 + m * 2.6
        fy(p, a, a + 1.7, 1.7, 3.2 + 1.6 * r.random(), D, SHIRTS[int(r.integers(7))])
    p.poly([P(x + 1.5, D, 4), P(x + 5, D, 7.8), P(x + 3, D, 7.8), P(x + 1.5, D, 6)], '#ffffff', .5)
    fy(p, x + 11.6, x + 15.4, 0, 8.4, D, INK)                                   # door
    fy(p, x + 12.1, x + 14.9, .4, 7.9, D, shade(trim, .8))
    fy(p, x + 12.6, x + 14.4, 3.6, 7.2, D, '#8fb4ff')
    for m in range(6):                                                          # awning
        a, b = x + .6 + m * 1.66, x + .6 + (m + 1) * 1.66
        p.poly([P(a, D, 10.2), P(b, D, 10.2), P(b, D + 4.4, 7.6), P(a, D + 4.4, 7.6)], '#ffffff' if m % 2 else shade(c if c != '#fff3e8' else CORAL, 1.))
        p.poly([P(a, D + 4.4, 7.6), P(b, D + 4.4, 7.6), P(b, D + 4.4, 6.8), P(a, D + 4.4, 6.8)], shade('#ffffff' if m % 2 else c if c != '#fff3e8' else CORAL, .85))
    box(p, x + .5, D, 10.3, SW - 1., .7, 2.5, INK)
    write(p, SIGNS[n], x + SW / 2, D + .75, 10.75, 1.95 if len(SIGNS[n]) < 6 else 1.6, '#fff3e8')
    box(p, x - .2, D, k * ST - 1.6, SW + .4, 1.6, 1.8, trim)


def shell_(p, n):
    """Roof and right side of store n, and what stands on the roof."""
    x, c, k = n * SW, WALLS[n], FLOORS[n]
    r = np.random.default_rng(50 + n)
    fx(p, 0, D, 0, k * ST, x + SW, shade(c, .74))
    if n == N - 1 or FLOORS[n + 1] < k:
        for q in range(k if n == N - 1 else 1):
            for m in range(4):
                a, z = 5 + m * 8.6, (q if n == N - 1 else k - 1) * ST + 3
                fx(p, a, a + 3.6, z, z + 6, x + SW, '#fff3e8')
                fx(p, a + .4, a + 3.2, z + .4, z + 5.6, x + SW, '#5f7fe0')
    top(p, x, 0, x + SW, D, k * ST, shade(c, 1.30))
    top(p, x + 1.2, 1.2, x + SW - 1.2, D - 1.2, k * ST, mix_hex(shade(c, 1.1), '#5a5296', .30))
    z = k * ST
    for m in range(2):
        a, b = x + 2.5 + 7 * r.random(), 5 + 14 * m + 6 * r.random()
        box(p, a, b, z, 2.6, 2.6, 5 + 3 * r.random(), BRICK)
    if n % 3 == 1:
        box(p, x + 5, 22, z, 6, 7, 3.4, '#a9b9fb')
    if n % 4 == 2:                                                               # a water tank
        q = P(x + 8, 24, z)
        p.box(q[0] - 3, q[1] + 2, q[0] + 3, q[1] + 8, p.shade(q[0] - 3, 0, q[0] + 3, 0, [(0, '#e0a066'), (.5, '#e0a066'), (.51, '#a86a3a'), (1, '#a86a3a')]))
        p.disc(q[0], q[1] + 8, 3, '#f3c48c', squash=.5)
        p.disc(q[0], q[1] + 2, 3, '#a86a3a', squash=.5)


@functools.lru_cache(None)
def body():
    def paint(p):
        for n in range(N):
            shell_(p, n)
    return Art(-40, -140, 198, 66, 10, paint)


@functools.lru_cache(None)
def fronts(lit=0):
    def paint(p):
        for n in range(N):
            front(p, n, lit)
    return Art(-40, -140, 198, 66, 10, paint)


def shop(p, x, z, w, tone, seed, deep=17., goods=True):
    """A room without its front: back wall, left wall, floor, shelves, a counter."""
    r = np.random.default_rng(seed)
    y0 = D - deep
    top(p, x, y0, x + w, D, z, shade('#f0c090', 1.05))
    for a in np.arange(x + 2, x + w, 2.6):
        p.line([P(a, y0, z), P(a, D, z)], '#d9a070', .16)
    fy(p, x, x + w, z, z + ST - .8, y0, shade(tone, 1.25))
    fx(p, y0, D, z, z + ST - .8, x, shade(tone, .92))
    if goods:
        for q in range(3):
            zz = z + 2 + q * 2.7
            fy(p, x + 1, x + w - 1, zz - .35, zz, y0 + .1, '#a86a3a')
            a = x + 1.4
            while a < x + w - 2.4:
                b = r.uniform(.8, 1.9)
                fy(p, a, a + b, zz, zz + r.uniform(1., 2.), y0 + .1, SHIRTS[int(r.integers(7))])
                a += b + .35
        box(p, x + 2, y0 + 5.5, z, w - 7, 2.6, 3.4, '#c97a4a')
        for a in np.arange(x + 2.6, x + w - 6, 2.4):
            box(p, a, y0 + 6.2, z + 3.4, 1.2, 1.1, .7 + r.random(), SHIRTS[int(r.integers(7))])
    else:
        box(p, x + 1.5, y0 + 2, z, 6.5, 4, 1.8, '#a9b9fb')
        box(p, x + 1.5, y0 + 2, z + 1.8, 2, 4, .8, '#ffffff')
        box(p, x + w - 4.6, y0 + 1.4, z, 3, 2.4, 6, '#c97a4a')
    q = P(x + w / 2, D - 6, z + ST - 2.6)
    p.line([(q[0], q[1] + 1.8), q], INK, .2)
    p.lamp(*q, 6, '#fff0b0', .75)
    p.disc(*q, .8, '#fff6d0')


@functools.lru_cache(None)
def opened():
    def paint(p):
        for n in range(N):
            shell_(p, n)
            x, k = n * SW, FLOORS[n]
            fy(p, x, x + SW, 0, k * ST, D, shade(WALLS[n], .9))
            for q in range(k):
                shop(p, x + .7, q * ST + .6, SW - 1.4, ['#ffd9b8', '#c9d6ff', '#ffe9b0', '#c4eed8', '#ffd0c4'][(n * 2 + q) % 5], n * 9 + q, goods=q < 2)
            box(p, x - .2, D, k * ST - 1.6, SW + .4, 1.0, 1.8, '#fff3e8')
    return Art(-40, -140, 198, 66, 10, paint)


def shoppers(p, t, floors=(0, 1), rise=0., only=None):
    for n in range(N) if only is None else only:
        r = np.random.default_rng(70 + n)
        for q in floors:
            for m in range(2):
                a, b, d = r.random(3)
                x = n * SW + 4 + 6 * m + 2 * a + 1.6 * math.sin(t * (.8 + b) + 6 * d)
                guy(p, x, D - 2.6 - 3 * m * a, q * ST + .6 + rise, 6.4, SHIRTS[int(d * 7)], INK if b < .5 else SHIRTS[int(a * 7)], 'bonnet' if b >= .5 else 'top' if a > .5 else '#6e4540', skirt=b >= .5,
                    face=1 if math.cos(t * (.8 + b) + 6 * d) > 0 else -1, step=.5 * math.sin(t * 7 + m) if b < .5 else 0)


# --- the ground -----------------------------------------------------------------------------------------------
PIT = -13.


def field(f, a, b=None):
    """The table on which the toy city stands: a plain colour that turns slowly into another."""
    f.sky([(f.cy - 1000 / f.z, b or shade(a, .9)), (f.cy + 1000 / f.z, a)])


def strata(p, x0, x1, y0, y1, z0, z1):
    """The cut edge of the ground: soil in layers."""
    for q, (u, v, c) in enumerate(((0, .14, '#c98a62'), (.14, .5, MUD), (.5, 1, SOIL))):
        a, b = mix(z1, z0, u), mix(z1, z0, v)
        fy(p, x0, x1, b, a, y1, c)
        fx(p, y0, y1, b, a, x1, shade(c, .72))
    r = np.random.default_rng(3)
    for a, b, d in r.random((int((x1 - x0) * .35), 3)):
        x, z = mix(x0, x1, a), mix(z0, z1 - 2, b)
        q = P(x, y1, z)
        p.disc(*q, .5 + .7 * d, ['#a87058', '#54364a', '#c98a62'][int(d * 3)], squash=.6)


def cobbles(p, x0, y0, x1, y1, z, tone=STREET, seed=1):
    top(p, x0, y0, x1, y1, z, tone)
    r = np.random.default_rng(seed)
    for a, b, d in r.random((int((x1 - x0) * (y1 - y0) / 26), 3)):
        x, y = mix(x0, x1 - 2, a), mix(y0, y1 - 2, b)
        top(p, x, y, x + 1.8, y + 1.1, z, shade(tone, .88 if d < .5 else 1.12))


@functools.lru_cache(None)
def pit():
    """The cellar under the row, open to the front, with the old street around it."""
    def paint(p):
        cobbles(p, -70, -70, 300, 0, 0)
        cobbles(p, -70, 0, -6, 112, 0, seed=2)
        fx(p, 0, 112, PIT, 0, -6, shade(MUD, .8))
        fy(p, -6, N * SW + 10, PIT, 0, -2, MUD)
        top(p, -6, -2, N * SW + 10, 112, PIT, '#b0795e')
        r = np.random.default_rng(9)
        for a, b, d in r.random((190, 3)):                                          # puddles and boards in the mud
            x, y = mix(-4, N * SW + 4, a), mix(0, 110, b)
            if d < .45:
                p.disc(*P(x, y, PIT), 1.6 + 4 * d, '#7a93e0' if d < .22 else '#8a5a4a', .7, squash=.5)
            else:
                top(p, x, y, x + 4 + 5 * d, y + 1.3, PIT + .1, shade(WOOD, .8 + .4 * d))
        cobbles(p, N * SW + 10, -70, 300, 112, 0, seed=4)
        strata(p, -70, 300, -70, 112, PIT - 26, PIT)
        fy(p, -70, -6, PIT, 0, 112, MUD)
        fy(p, N * SW + 10, 300, PIT, 0, 112, MUD)
    return Art(-160, -260, 330, 62, 5, paint)


def beams(p, lift, z=0.):
    """What carries the stores: long timbers under the walls."""
    zz = lift + z
    top(p, 0, 0, N * SW, D, zz, INK)
    for y in (D - 16, D - 1.8):
        box(p, -1.5, y, zz - 2.6, N * SW + 3, 1.9, 2.6, WOOD)
    for x in np.arange(1, N * SW, SW / 2):
        fy(p, x, x + 1.8, zz - 4.4, zz - 2.6, D + .3, shade(WOOD, .86))
        fx(p, D - 16, D + .3, zz - 4.4, zz - 2.6, x + 1.8, shade(WOOD, .6))
        fy(p, x - .1, x + 1.9, zz - 4.5, zz - 4.2, D + .3, INK)


def gang(p, f, lift, turns, x0=0., x1=N * SW, rows=(D - 15, D - 1), men=True, every=SW / 2):
    """Screws and the men who turn them, under the front of the row."""
    t = f.t
    for y in rows:
        n = 0
        for x in np.arange(max(1.9, x0 - x0 % every + 1.9), x1, every):
            n += 1
            deg = 30 + 90 * turns + 0 * n
            reach = lift - 4.4 - PIT
            tip = jack(p, x, y, PIT, reach, deg % 360, 1.0)
            if men and n % 2 == 0:
                bx, by = P(x + 1.0, y + 5.2, PIT)
                face = 1 if tip[0] > bx else -1
                guy(p, x + 1.0, y + 5.2, PIT, 7.4, SHIRTS[int(x * 3 + y) % 7], ['#2e2a4f', '#4a4580'][int(x) % 2], [None, '#6e4540', '#2e2a4f', '#d8604a'][int(x) % 4],
                    arm=(abs(tip[0] - bx), max(2.2, min(6.2, tip[1] - by))), face=face, step=.5 * math.sin(turns * math.pi))


def base(f, lift, turns, x0=0., x1=N * SW, open_=0., lit=0, tone=None, men=True, show=1.):
    f.art(pit(), tone=tone)
    with f.world() as p:
        p.poly([P(4, D + 3, PIT), P(N * SW + 6, D + 3, PIT), P(N * SW + 6, D + 10, PIT), P(4, D + 10, PIT)], INK, .16)
        beams(p, lift)
        gang(p, f, lift, turns, x0, x1, men=men)
    q = P(0, 0, lift)
    f.art(opened() if open_ > 0 else body(), q[0], q[1], tone=tone)
    if open_ > 0:
        with f.world() as p:
            shoppers(p, f.t, (0, 1, 2), lift)
    if open_ < 1:
        d = P(0, 34 * eo(open_), lift - 5 * open_)
        f.art(fronts(lit), d[0], d[1], a=1 - ss((open_ - .45) / .5), tone=tone)


def flags(p, t, lift):
    for n in (0, 4, 7, 11):
        q = P(n * SW + 8, D - 2, FLOORS[n] * ST + lift)
        p.line([q, (q[0], q[1] + 14)], INK, .5)
        w = [(q[0] + 9 * u, q[1] + 13.4 - .8 * u + .9 * math.sin(t * 7 - u * 5 + n) * u) for u in np.linspace(0, 1, 7)]
        p.poly(w + [(a, b - 5) for a, b in w[::-1]], [CORAL, '#ffffff', SUN, BLUE][n % 4])


def dust(f, x, y, z, k, spread=60, size=6., tone='#ffffff', seed=1):
    q = P(x, y, z)
    if k > 0:
        f.puffs(q[0], q[1], 16, 10, spread, size, tone, .5 * k, 1.0, 0, seed)


def cue(i, n, q):
    w = [len(v.replace('*', '')) + 3 for v in LINES[i][0].split('|')]
    return (q[i][1] - q[i][0]) * sum(w[:n]) / sum(w)


def wagon(p, x, y, z, t, tone=CORAL, run=1):
    """A horse and an open wagon, going down to the right."""
    for a in (2.4, 8.4):
        q = P(x + a, y + 5.2, z + 2)
        p.disc(*q, 2.1, INK, squash=1.1)
        p.disc(*q, 1.6, '#e0a066', squash=1.1)
        for k in range(4):
            u = t * 5 * run + k * math.pi / 4
            p.line([(q[0] - 1.5 * math.cos(u), q[1] - 1.6 * math.sin(u)), (q[0] + 1.5 * math.cos(u), q[1] + 1.6 * math.sin(u))], INK, .3)
    box(p, x, y, z + 2.6, 11, 5, 2.6, tone)
    for k in range(3):
        box(p, x + 1 + 3.2 * k, y + 1, z + 5.2, 2.6, 2.6, 2.2, [WOOD, SUN, MINT][k])
    guy(p, x + 10, y + 3, z + 4.6, 5.6, '#fff3e8', INK, 'top', shadow=False)
    hx = x + 15
    for a, s in ((0, 1), (5.6, -1)):
        for b in (0, 1.6):
            q = P(hx + a, y + 1.6 + b, z)
            p.line([(q[0], q[1] + 4), (q[0] + 1.1 * math.sin(t * 9 * run + a + b * 2) * s, q[1])], '#5a342c', .8)
    box(p, hx - .8, y + 1.2, z + 3.6, 7.4, 2.6, 3.4, '#8a5038')
    q = P(hx + 7, y + 2.4, z + 6)
    p.line([(q[0] - .6, q[1]), (q[0] + 1.6, q[1] + 3.6)], '#8a5038', 2.0)
    p.line([(q[0] + 1.4, q[1] + 3.8), (q[0] + 3.4, q[1] + 2.7)], '#8a5038', 1.5)
    p.line([(q[0] - .9, q[1] + .8), (q[0] + .9, q[1] + 4.6)], INK, .6)


# --- the shots -----------------------------------------------------------------------------------------------------
def s0(f, i=0):
    t = f.since(i)
    turns = beats(f, i, .9, .02)
    lift = 2.6 + .8 * turns if i == 0 else 5.
    q = P(112, D, lift)
    f.view(q[0] + .6 * t, q[1] + 10, 10.4 + .2 * t, 960)
    field(f, '#86a2ff', '#5d7cf0')
    base(f, lift, turns, 20, 210)
    with f.world() as p:
        flags(p, f.t, lift)
        for x, y in ((84, 62), (150, 66), (113, 100)):
            for k in range(3):
                box(p, x, y + k * 2.2, PIT, 15, 1.8, 1.8, WOOD)
            box(p, x, y + 1, PIT + 1.8, 15, 1.8, 1.8, WOOD)
        wagon(p, 96 + 7 * t, 78, PIT, f.t, BLUE)
        for n, (x, y) in enumerate(((78, 74), (118, 66), (142, 82), (150, 92), (104, 97), (134, 64), (92, 90))):
            walk = n % 3 == 0
            guy(p, x + (3.4 * t if walk else 0), y, PIT, 8.4, SHIRTS[(n + 1) % 7], INK if n % 2 == 0 else SHIRTS[(n + 4) % 7], ['top', 'bonnet', '#6e4540', 'bonnet'][n % 4], skirt=n % 2 == 1, face=[1, -1, 1][n % 3],
                step=.7 * math.sin(f.t * 7 + n) if walk else 0, arm=(2, 9) if n == 2 else None)
    jolt = max(0, 1 - ((t - .02) % .9) / .3)
    dust(f, 60, D + 6, PIT, jolt, 90, 5, '#f3dccb', 1)
    dust(f, 150, D + 6, PIT, jolt, 90, 5, '#f3dccb', 2)


def s1(f):
    t, c1 = f.since(1), cue(1, 1, f.q)
    k = ss((t - c1 + .15) / 1.0)
    q = P(mix(150, 118, k), D, 24)
    f.view(q[0], q[1] + mix(6, 2, k), mix(8.2, 11.6, k), 900)
    field(f, '#ffd9c0', '#ff9f80')
    base(f, 4.6, beats(f, 1), 40, 215, open_=k)
    if t < c1 - .05:
        f.big(1, 'CHICAGO', 268, 170, INK_, delay=0)
        f.big(1, '1860', 420, 150, CORAL_, delay=.1)
    else:
        f.big(1, '13 STORES', 268, 160, INK_, delay=c1)


INK_, CORAL_, WHITE_ = '#fff3e8', '#ff8c69', '#ffffff'                       # headlines always light on a violet edge


def s2(f):
    """From your ten screws to all of them."""
    t, c1, c2 = f.since(2), cue(2, 1, f.q), cue(2, 2, f.q)
    u = ss(t / (c2 + .2))
    f.view(0, mix(-1, -4, u), math.exp(mix(math.log(34), math.log(8.4), u)), 900)
    field(f, '#c98a6c', '#8a5a4a')
    turns = beats(f, 2, .7, .05)
    span = 14 if u < .5 else 22
    with f.world() as p:
        r = np.random.default_rng(6)
        for a, b, d in r.random((90, 3)):
            x, y = (a - .5) * 300, (b - .5) * 300
            p.disc(*P(x, y), 3 + 6 * d, '#7a93e0' if d < .3 else '#a86f56', .55, squash=.5)
        half_w, half_h = W / 2 / f.z + 12, H / 2 / f.z + 14
        spots = []
        for a in range(-span, span + 1):
            for b in range(-span, span + 1):
                x, y = a * 11., b * 13.
                sx, sy = P(x, y)
                if abs(sx) < half_w and abs(sy - f.cy) < half_h + 10:
                    spots.append((x + y, x, y, a, b))
        for _, x, y, a, b in sorted(spots):
            mine = a == 0 and b == 0
            tip = jack(p, x, y, 0, 9, (30 + 90 * turns) % 360, 1.0)
            bx, by = P(x + 1, y + 5.4)
            guy(p, x + 1, y + 5.4, 0, 7.8, CORAL if mine else SHIRTS[(a * 3 + b * 5) % 7], INK, SUN if mine else [None, '#6e4540', INK][(a + b * 2) % 3], arm=(abs(tip[0] - bx), max(2.2, min(6.4, tip[1] - by))), face=1 if tip[0] > bx else -1,
                step=.5 * math.sin(turns * math.pi))
            if mine and u < .8:
                p.disc(*P(x + 1, y + 5.4), 4.4, None, 1 - u, edge='#ffffff', ew=.5, squash=.5)
    z = f.k(2, c2 - .1, .35)
    if z > 0:                                                                       # and then the weight comes down on them
        f.veil(INK, .10 * z)
        q = P(-40 + 0, -40, 0)
        g = (1 - eo(z)) * 120
        f.art(body(), P(-120, -30)[0], f.cy + 118 + g, a=1)
        f.art(fronts(), P(-120, -30)[0], f.cy + 118 + g, a=1)
    n = '600 MEN' if t < c1 else '6,000 SCREWS' if t < c2 else '35,000 TONS'
    f.big(2, n, 1700 if t >= c2 else 280, 165, WHITE_, delay=0 if t < c1 else c1 if t < c2 else c2)


def tree(p, x, y, z=0., s=1., tone=MINT):
    q = P(x, y, z)
    p.disc(q[0] + 2 * s, q[1], 4 * s, INK, .22, squash=.5)
    p.line([q, (q[0], q[1] + 5 * s)], '#6e4540', 1.3 * s)
    p.disc(q[0], q[1] + 8.4 * s, 4.4 * s, tone)
    p.disc(q[0] - 1.2 * s, q[1] + 9.6 * s, 2.8 * s, shade(tone, 1.25))


def house(p, x, y, z=0., w=16., d=16., k=2, tone=PEACH, roof=BRICK, dark=0., door=True):
    """A small wooden house with a gable."""
    m = lambda c: mix_hex(c, '#3a3560', dark)
    top(p, x + w, y + 3, x + w + 7, y + d + 3, z + .05, INK, .16)
    fy(p, x, x + w, z, z + 9 * k, y + d, m(shade(tone, 1.)))
    fx(p, y, y + d, z, z + 9 * k, x + w, m(shade(tone, .76)))
    zt = z + 9 * k
    p.poly([P(x + w, y, zt), P(x + w, y + d, zt), P(x + w, y + d / 2, zt + 7)], m(shade(tone, .76)))
    p.poly([P(x - 1, y + d + 1, zt - .6), P(x + w + 1, y + d + 1, zt - .6), P(x + w + 1, y + d / 2, zt + 7.4), P(x - 1, y + d / 2, zt + 7.4)], m(shade(roof, 1.1)))
    glass = '#4a4580' if dark > .5 else '#8fb4ff'
    for q in range(k):
        for a in ((x + 2.4, x + w - 5.4) if q or not door else (x + 2.4,)):
            fy(p, a - .4, a + 3.4, z + q * 9 + 2.2, z + q * 9 + 7, y + d, m('#fff3e8'))
            fy(p, a, a + 3, z + q * 9 + 2.6, z + q * 9 + 6.6, y + d, glass)
        for b in (y + 2.6, y + d - 6):
            fx(p, b, b + 3, z + q * 9 + 2.6, z + q * 9 + 6.6, x + w, glass)
    if door:
        fy(p, x + w - 6, x + w - 2.6, z, z + 6.8, y + d, m(INK))
        fy(p, x + w - 5.5, x + w - 3.1, z, z + 6.3, y + d, m(BLUE))


def s3(f):
    """Flat land beside a flat lake: nothing runs off."""
    t, c1 = f.since(3), cue(3, 1, f.q)
    f.view(mix(-2, 8, cl(t / 4)), -13, 10.2 + .3 * t, 900)
    field(f, '#bfeedd', '#7ad8b4')
    with f.world() as p:
        top(p, -110, -110, 44, 84, 0, '#9ad6a0')
        top(p, -110, 4, 44, 26, .05, '#c98a62')                                      # the mud street
        top(p, -34, -110, -14, 84, .05, '#c98a62')
        strata(p, -110, 44, -110, 84, -46, 0)
        z = -2.6                                                                    # the lake
        fx(p, -110, 84, z, 0, 44, shade('#c98a62', .72))
        top(p, 44, -110, 190, 84, z, '#5f86f2')
        fy(p, 44, 190, -46, z, 84, '#3f62c9')
        for n in range(34):
            a, b = 48 + (n * 23) % 80, -80 + (n * 37) % 158
            v = 1.4 * math.sin(t * 2 + n)
            p.line([P(a + v, b, z), P(a + v, b + 7, z)], '#a9c0ff', .5, .8)
        for n in range(9):
            q = P(50 + n * 11, 84, z - 6 - 5 * (n % 4))
            p.line([q, (q[0] + 5, q[1] - 2.9)], '#6c8ef5', .8)
        q = P(74 + 3 * t, 58, z + .4 * math.sin(t * 3))                                 # a little boat
        p.poly([(q[0] - 6, q[1] + 2), (q[0] + 6, q[1] + 1), (q[0] + 4, q[1] - 2), (q[0] - 4, q[1] - 2)], BRICK)
        p.line([(q[0], q[1] + 1), (q[0], q[1] + 13)], INK, .5)
        p.poly([(q[0] + .6, q[1] + 12.6), (q[0] + 7, q[1] + 3), (q[0] + .6, q[1] + 3)], '#ffffff')
        rise = ss((t - .3) / 1.6)
        for n, (x, y, r) in enumerate(((-24, 14, 13), (12, 15, 11), (-62, 15, 12), (-24, 44, 10), (30, 40, 8), (-24, -20, 10), (-70, 42, 7), (4, -8, 6))):
            q = P(x, y, .1)
            p.disc(*q, r * (.45 + .75 * rise), '#6b5a3a', squash=.48)
            p.disc(q[0], q[1] + .1, r * (.38 + .70 * rise), '#8a8a4a', squash=.48)
            for k in range(3):
                v = (t * .5 + k / 3 + n * .21) % 1
                p.disc(*q, r * (.3 + .6 * v), None, .5 * (1 - v), edge='#d9d08a', ew=.4, squash=.48)
        for n, (x, y, tone, roof) in enumerate(((-92, -26, PEACH, BRICK), (-60, -30, '#a9b9fb', INK), (-6, -40, CORAL, INK), (20, -38, '#fff3e8', BRICK), (-84, 32, '#ffc94d', BRICK), (-8, 32, '#fff3e8', INK), (18, 36, CORAL, BRICK))):
            house(p, x, y, 0, tone=tone, roof=roof)
        for n, (x, y) in enumerate(((-40, 20), (8, 20), (-6, 22))):                  # people stuck in it
            guy(p, x + .8 * t * (n - 1), y, .8, 7.6, SHIRTS[n], '#6b5a3a', ['top', 'bonnet', '#6e4540'][n], skirt=n == 1, step=.7 * math.sin(t * 4 + n), face=1 if n else -1)
        k = ss((t - c1) / .4)
        if k > 0:                                                                     # water that turns back at the shore
            for n, y in enumerate((-60, -20, 15, 44)):
                v = (t * .7 + n * .3) % 1
                x = 10 + 28 * math.sin(math.pi * v)
                a, b = P(x, y, 1), P(x + 1, y, 1)
                s = 1 if v < .5 else -1
                p.poly([P(x + 6 * s, y, 1), P(x, y - 4.5, 1), P(x, y + 4.5, 1)], '#ffffff', k)
                p.line([P(x - 10 * s, y, 1), P(x, y, 1)], '#ffffff', 2.4, k)
        for x, y in ((-46, -44), (36, 64), (-46, 70), (38, -60)):
            tree(p, x, y)
    f.big(3, 'A SWAMP', 280, 190, INK_, delay=.35)


def s4(f):
    """Twenty houses. One goes dark. Nothing else moves."""
    t, c1 = f.since(4), cue(4, 1, f.q)
    k = ss((t - c1 - .1) / .9)
    f.view(-3, 1, 9.3 + .12 * t, 930)
    field(f, mix_hex('#a9b9fb', '#5d5a9a', k), mix_hex('#7d92e8', '#3a3560', k))
    with f.world() as p:
        n = 0
        g = lambda c: mix_hex(c, '#3a3560', .55 * k)
        top(p, -64, -66, 66, 64, 0, g('#8fdcc0'))
        fy(p, -64, 66, -9, 0, 64, g(MUD))
        fx(p, -66, 64, -9, 0, 66, g(SOIL))
        fy(p, -64, 66, -60, -9, 64, g(SOIL))
        fx(p, -66, 64, -60, -9, 66, g(shade(SOIL, .7)))
        for a, b, d in np.random.default_rng(3).random((30, 3)):
            p.disc(*P(-62 + 126 * a, 64, -11 - 34 * b), .6 + .9 * d, g('#a87058'), squash=.6)
        for a in range(5):
            for b in range(4):
                x, y = (a - 2) * 25 - 8, (b - 1.5) * 26 - 8
                dark = k if (a, b) == (2, 2) else 0
                top(p, x - 4, y - 4, x + 20, y + 21, 0, mix_hex('#c4eed8', '#6a68a8', .35 * k))
                house(p, x, y, 0, tone=['#fff3e8', PEACH, '#ffd9a0', '#c9d6ff'][(a + b * 2) % 4], roof=[BRICK, INK, CORAL][(a * 2 + b) % 3], dark=dark * .94)
                if dark == 0:
                    q = P(x + 4, y + 16, 3 + 9)
                    p.lamp(q[0] + 1, q[1] + 1.6, 6, '#ffd890', .75 * k)
                n += 1
        x, y = -8 + 0, .5 * 26 - 8
        q = P(x + 11.7, y + 16.2, 4)
        if k > .5:
            p.disc(q[0], q[1] + 1.4, 1.1, None, (k - .5) * 2, edge='#ffffff', ew=.35)           # a ribbon on the door
            p.line([(q[0] - .2, q[1] + .4), (q[0] - .9, q[1] - 1.4)], '#ffffff', .4, (k - .5) * 2)
            p.line([(q[0] + .2, q[1] + .4), (q[0] + .9, q[1] - 1.4)], '#ffffff', .4, (k - .5) * 2)
        guy(p, x + 24, y + 23, 0, 7.4, INK, INK, 'top')
        guy(p, x + 20, y + 26, 0, 7.0, INK, INK, None, skirt=True)
    f.big(4, '1 IN 20', 290, 200, WHITE_, delay=c1)


def pipe(p, x0, x1, y, z, r=4.2, tone=BRICK):
    """A brick sewer lying along x; its near end is open."""
    a, b = P(x0, y, z), P(x1, y, z)
    n = 11
    for k in range(n):
        u = -r + 2 * r * k / (n - 1)
        c = mix_hex(shade(tone, .62), shade(tone, 1.35), ss((k + .5) / n))
        ux, uy = u * .42, u
        p.line([(a[0] + ux * .2, a[1] + uy), (b[0] + ux * .2, b[1] + uy)], c, 2 * r / (n - 1) * 1.35, round_=False)
    for x in np.arange(x0 + 2, x1, 2.4):
        q = P(x, y, z)
        p.line([(q[0] + .5 * r * math.cos(u), q[1] + r * math.sin(u)) for u in np.linspace(-1.5, 1.5, 9)], shade(tone, .55), .14, .6)
    c = p.c
    for s, tone_ in ((1., shade(tone, 1.2)), (.74, '#2a2140')):
        p.poly([(b[0] + .52 * r * s * math.cos(u), b[1] + r * s * math.sin(u) - .25 * r * s * math.cos(u)) for u in np.linspace(0, 6.28, 26)], tone_)


def s5(f, fill=0., i=5):
    t = f.since(i)
    f.view(mix(-2, 8, cl(t / 3)) if i == 5 else mix(8, 19, ss(t / 1.6)), -8 if i == 5 else mix(-8, -12, cl(t / 2)), 10.9, 930)
    field(f, '#ffe3b0', '#ffc070') if i == 5 else field(f, '#ffd0b8', '#ff9f80')
    x1 = 62
    with f.world() as p:
        top(p, -110, -90, x1, 62, 0, '#c4eed8')
        cobbles(p, -110, -18, x1, 26, .05, '#b98a78', 7)
        strata(p, -110, x1, -90, 62, -40, 0)
        for n, (x, tone, roof) in enumerate(((-100, CORAL, INK), (-74, '#fff3e8', BRICK), (-48, '#a9b9fb', INK), (-22, '#ffc94d', BRICK), (4, PEACH, INK), (30, CORAL, BRICK))):
            house(p, x, -44, 0, 20, 18, 2, tone, roof)
        h = 11.5 * fill
        sections = 7
        for n in range(sections):
            k = 1 if i == 6 else cl((t - .1 - n * .24) / .38)
            if k <= 0:
                continue
            a = -108 + n * (x1 + 108) / sections
            drop = 46 * (1 - k) ** 2
            if drop > .5:
                q = P(a + 12, 4, 9 + drop)
                p.line([q, (q[0], q[1] + 90)], INK, .4)
                p.disc(*P(a + 12, 4, .2), 9 * k, INK, .25, squash=.5)
            pipe(p, a, a + (x1 + 108) / sections - .4, 4, 4.6 + drop)
        if fill > 0:                                                                  # earth pours in from both sides
            q = [P(x1, -18, 0), P(x1, 26, 0), P(x1, 26, h), P(x1, -18, h)]
            top(p, -110, -18, x1, 26, h, '#c98a62')
            fy(p, -110, x1, 0, h, 26, MUD)
            cc = p.c                                                                  # the section shows the pipe inside the fill
            fx(p, -18, 26, 0, h, x1, shade(MUD, .72))
            for m in range(20):
                u, v = (m * .618) % 1, (m * .37) % 1
                p.disc(*P(x1, -17 + 42 * u, h * v), .5 + .4 * (m % 3), '#54364a', squash=.7)
            b = P(x1, 4, 4.6)
            if h > 5:
                for s, tone_ in ((1., shade(BRICK, 1.15)), (.74, '#2a2140')):
                    p.poly([(b[0] + .60 * 4.2 * s * math.cos(u), b[1] + 4.2 * s * math.sin(u) + .30 * 4.2 * s * math.cos(u)) for u in np.linspace(0, 6.28, 26)], tone_)
                v = (t * 1.4) % 1
                p.poly([(b[0] - 1.6, b[1] - 2.2), (b[0] + 1.6, b[1] - .8), (b[0] + 1.6, b[1] - 14), (b[0] - .4, b[1] - 15)], '#8fb4ff', .9)
                for m in range(4):
                    p.line([(b[0] - .9 + .7 * m, b[1] - 3 - 10 * ((v + m * .3) % 1)), (b[0] - .9 + .7 * m, b[1] - 5 - 10 * ((v + m * .3) % 1))], '#ffffff', .3, .9)
            pave = ss((fill - .75) / .25)
            if pave > 0:
                cobbles(p, -110, -18, mix(-110, x1, pave), 26, h + .05, STREET, 8)
                wagon(p, mix(-86, -20, cl((t - .8) / 1.6)), 4, h, f.t)
        else:
            for n, (x, y) in enumerate(((-30, 20), (-8, 21), (26, 20))):
                guy(p, x, y, 0, 7.6, SHIRTS[n + 1], INK, '#6e4540', arm=(2.6, 5.6), face=1 if n % 2 else -1)
        for n in range(3):
            guy(p, -44 + n * 30 + 3 * t, 40 + 5 * n, 0, 7.4, SHIRTS[n + 3], INK, ['top', 'bonnet', '#6e4540'][n], skirt=n == 1, step=.6 * math.sin(f.t * 7 + n))
        for x in (-84, -30, 34):
            tree(p, x, 54, s=.8)
    if i == 5:
        f.big(5, 'SEWERS ON TOP', 280, 150, INK_, delay=.2)
    else:
        f.big(6, 'STREETS UP', 280, 170, INK_, delay=.15)


def s6(f):
    s5(f, ss(f.since(6) / 1.15), 6)


def s7(f):
    """The new street ends at half the height of the door."""
    t = f.since(7)
    f.view(1 + .5 * t, 10, 19.5 + .5 * t, 1000)
    field(f, '#a9b9fb', '#6c8ef5')
    h = 5.4
    with f.world() as p:
        top(p, -60, -60, 60, 14, 0, '#b98a78')
        x = -34
        for n in (1, 2, 3, 4):
            p.c.save()
            p.c.translate(*P(x + (n - 1) * SW - n * SW, -D, 0))
            shell_(p, n)
            front(p, n)
            p.c.restore()
            q = P(x + (n - 1) * SW, 0)
            top(p, x + (n - 1) * SW, 0, x + n * SW, 11, .06, INK, .22)
        top(p, -80, 0, -34, 11, 0, '#8a5a4a')
        fx(p, 11, 60, -10, h, 60, shade(MUD, .7))
        top(p, -80, 11, 60, 60, h, STREET)
        r = np.random.default_rng(2)
        for a, b, d in r.random((150, 3)):
            u, v = -78 + 136 * a, 11.6 + 46 * b
            top(p, u, v, u + 2.2, v + 1.3, h, shade(STREET, .88 if d < .5 else 1.12))
        box(p, -80, 11, h, 140, 1.2, .5, '#fff3e8')
        # someone steps down with a ladder, someone looks
        lx = -8
        for s in (0, 2.2):
            p.line([P(lx + s, 3, 0), P(lx + s, 10.6, h + 4)], '#6e4540', .8)
            p.line([P(lx + s, 3, 0), P(lx + s, 10.6, h + 4)], WOOD, .5)
        for k in range(6):
            u = (k + .5) / 6
            p.line([P(lx, mix(3, 10.6, u), mix(0, h + 4, u)), P(lx + 2.2, mix(3, 10.6, u), mix(0, h + 4, u))], WOOD, .5)
        u = .5 + .32 * math.sin(t * 1.6)
        guy(p, lx + 1.1, mix(3.4, 9.6, u), mix(0, h + 2.6, u), 7.2, CORAL, INK, 'top', step=.8 * math.sin(t * 6), shadow=False)
        guy(p, 12, 15.5, h, 7.6, MINT, BLUE, 'bonnet', skirt=True, face=-1, arm=(3, 6.4))
        guy(p, -26, 16, h, 7.6, SUN, INK, '#6e4540', face=1)
        guy(p, 20, 4.5, 0, 7.2, '#fff3e8', INK, None, face=-1, arm=(2.4, 7.4 + .4 * math.sin(t * 8)))
        q, r_ = P(27, 11, 0), P(27, 11, h)
        k = f.k(7, .5, .3)
        for a, b in ((q, r_),):
            p.line([a, (a[0], mix(a[1], b[1], k))], '#ffffff', .8, k)
            for c_ in (a, (a[0], mix(a[1], b[1], k))):
                p.line([(c_[0] - 1.6, c_[1]), (c_[0] + 1.6, c_[1])], '#ffffff', .8, k)
        wagon(p, mix(-60, -24, cl(t / 3)), 34, h, f.t, BLUE)
    f.big(7, 'IN A HOLE', 280, 190, WHITE_, delay=cue(7, 1, f.q) - .1)


@functools.lru_cache(None)
def under():
    """Close, under the timbers."""
    def paint(p):
        top(p, -60, -40, 60, 60, 0, '#b0795e')
        fy(p, -60, 60, 0, 40, -40, '#54364a')
        r = np.random.default_rng(4)
        for a, b, d in r.random((60, 3)):
            x, y = -50 + 100 * a, -34 + 84 * b
            p.disc(*P(x, y), 1.5 + 4 * d, '#7a93e0' if d < .4 else '#8a5a4a', .75, squash=.5)
        for a, b, d in r.random((16, 3)):
            x, y = -40 + 80 * a, -20 + 70 * b
            top(p, x, y, x + 10, y + 1.6, .15, shade(WOOD, .75 + .4 * d))
    return Art(-90, -64, 90, 90, 18, paint)


@functools.lru_cache(None)
def near_fronts():
    def paint(p):
        for n in range(2, 9):
            front(p, n)
    return Art(-10, -115, 104, 46, 22, paint)


MINE = [(-29 + 6.2 * k, 12.5) for k in range(10)]                              # yours, in one line
YOU = 5


def cellar(f, turns, lift=0., who=True, bars=True, tip_=None):
    """Your ten screws, seen from close by."""
    f.art(under())
    zt = 12.5 + lift
    with f.world() as p:
        top(p, -60, -40, 50, 16, zt + 2.4, INK)
    with f.world() as p:
        for n, (x, y) in enumerate(MINE):
            tip = jack(p, x, y, 0, zt - 2.4, (30 + 90 * turns) % 360, bar=bars or n != YOU)
            if who and n == YOU:
                bx, by = P(x + 2.2, y + 5.4)
                p.disc(bx, by, 4.2, None, .9, edge='#ffffff', ew=.35, squash=.5)
                guy(p, x + 2.2, y + 5.4, 0, 8.6, CORAL, INK, SUN, arm=(max(1.4, abs(tip[0] - bx)), max(2.4, min(6.8, tip[1] - by))), face=1 if tip[0] > bx else -1, step=.6 * math.sin(turns * math.pi))
        box(p, -60, 11.3, zt - 2.4, 110, 2.4, 2.6, WOOD)                                # the load
        for x in np.arange(-60, 50, 9):
            box(p, x, -40, zt + .2, 2.4, 56, 2.2, shade(WOOD, .9))
    f.art(near_fronts(), *P(-60 - 2 * SW, 16.2 - D, zt + 2.2))
    with f.world() as p:
        for x, y in ((14, 42), (42, 26)):                                                # the yard: timber, tools, a lunch, a dog
            for k in range(4):
                box(p, x, y + k * 2.1, 0, 13, 1.8, 1.7, shade(WOOD, .92 + .05 * k))
            for k in range(3):
                box(p, x + .5, y + 1 + k * 2.1, 1.7, 13, 1.8, 1.7, shade(WOOD, 1. + .05 * k))
        box(p, 28, 30, 0, 5, 3, 2.6, '#d8604a')
        q = P(30.5, 32, 3.4)
        p.line([(q[0] - 1.3, q[1] - .4), (q[0] - 1.0, q[1] + 1.2), (q[0] + 1.2, q[1] + .8), (q[0] + 1.3, q[1] - .8)], INK, .35)
        q = P(43, 44)
        w = math.sin(f.t * 14)
        p.disc(q[0] + .6, q[1] - .1, 2.6, INK, .25, squash=.4)
        for u in (-1.5, -1.0, 1.0, 1.5):
            p.line([(q[0] + u, q[1] + 1.6), (q[0] + u, q[1])], '#8a5038', .5)
        p.line([(q[0] - 1.4, q[1] + 2.0), (q[0] + 1.4, q[1] + 2.0)], '#c97a4a', 1.5)
        p.line([(q[0] - 2.0, q[1] + 2.3), (q[0] - 3.1, q[1] + 3.6 + .3 * w)], '#c97a4a', .45)
        p.disc(q[0] + 2.3, q[1] + 3.3, 1.05, '#c97a4a')
        p.disc(q[0] + 3.2, q[1] + 3.0, .55, '#c97a4a')
        p.disc(q[0] + 3.6, q[1] + 3.2, .22, INK)
        p.line([(q[0] + 1.8, q[1] + 3.9), (q[0] + 1.4, q[1] + 2.7)], '#8a5038', .6)
        guy(p, 36, 50, 0, 8.4, MINT, INK, '#6e4540', face=1)
        guy(p, 40, 21, 0, 8.4, BLUE, INK, None, face=-1, arm=(1.8, 5))
        q = P(-22, 15, zt - 1)                                                         # a lantern
        a = .12 * math.sin(f.t * 2.4)
        e = (q[0] + 7 * math.sin(a), q[1] - 7)
        p.line([q, e], INK, .3)
        p.lamp(*e, 15, '#ffe08a', .6)
        p.box(e[0] - 1, e[1] - 2.6, e[0] + 1, e[1], SUN, edge=INK, ew=.35, r=.3)
    return zt


def s8(f):
    t, c1 = f.since(8), cue(8, 1, f.q)
    if t < c1 - .05:                                                                   # the whole row wants out
        q = P(120, D, 20)
        f.view(q[0], q[1] + 6, 7.6 + .5 * t, 960)
        field(f, '#c4eed8', '#6fd3ab')
        lift = 1 + 2.2 * ss((t - .3) / 1.1)
        base(f, lift, beats(f, 8, .6, .1), 20, 220)
        with f.world() as p:
            flags(p, f.t, lift)
            k = f.k(8, .35, .4)
            for x in (62, 118, 174):
                a, b = P(x, D + 14, 6), P(x, D + 14, 6 + 34 * k + 2 * math.sin(f.t * 6))
                for w, c_ in ((5.4, INK), (3.6, '#ffffff')):
                    p.line([a, b], c_, w)
                    p.poly([(b[0] - 5 - w * .3, b[1] - .6), (b[0] + 5 + w * .3, b[1] - .6), (b[0], b[1] + 7.5 + w * .3)], c_)
        f.big(8, 'UP', 300, 260, WHITE_, delay=.1)
        return
    u = t - c1
    f.view(1, 0, mix(15, 20, eo(u / .9)), 900)
    field(f, '#54364a', '#8a5a4a')
    cellar(f, 0)
    f.big(8, 'YOUR 10 SCREWS', 280, 150, WHITE_, delay=c1)


def s9(f):
    t, c1 = f.since(9), cue(9, 1, f.q)
    if t < c1 - .08:                                                                   # the foreman
        f.view(-1.5, 7.4, 82 + 5 * t, 960)
        field(f, '#ffd36a', '#ffab4a')
        with f.world() as p:
            top(p, -30, -30, 30, 30, 0, '#c98a62')
            for n, y in enumerate((-14, -9)):
                for x in (-9, -3, 3, 9):
                    jack(p, x + n * 2, y, 0, 16, 30)
            box(p, -30, -16, 16, 60, 5, 4, WOOD)
            blow = ss((t - .18) / .16) * (1 - ss((t - .95) / .2))
            puff = 1 + .03 * math.sin(f.t * 60) * blow
            x, y = P(1.6, 2.2)
            with p.at(x, y, -2 * blow, 11.5 * puff):
                p.disc(.1, 0, .26, INK, .28, squash=.4)
                for s in (-1, 1):
                    p.line([(.06 * s, .42), (.08 * s, .03)], INK, .12)
                p.poly(curve([(-.17, .40), (.17, .40), (.19, .66), (.10, .80), (-.10, .80), (-.19, .66)], 8), BLUE)
                p.line([(0, .42), (0, .78)], shade(BLUE, .7), .02)
                for q in (.50, .60, .70):
                    p.disc(.035, q, .014, SUN)
                p.line([(-.15, .72), (-.26, .56), (-.18, .46)], shade(BLUE, .8), .085)
                p.disc(.01, .90, .115, '#e8b08c')
                p.disc(.075, .885, .05 + .02 * blow, '#f3bc9a')
                p.poly(curve([(-.02, .855), (.05, .875), (.12, .855), (.10, .835), (.0, .835)], 6), '#6e4540')        # moustache
                p.box(-.10, .985, .11, 1.20, INK, r=.01)
                p.box(-.10, .985, .11, 1.03, CORAL)
                p.line([(-.18, .985), (.19, .985)], INK, .035)
                p.line([(.15, .73), (.30, .74), (.17, .85)], shade(BLUE, .9), .085)
                p.disc(.17, .853, .038, '#e8b08c')
                p.line([(.12, .862), (.24, .872)], '#fff3e8', .035)
                p.disc(.235, .885, .032, '#fff3e8')
            q = (x + .24 * 11.5, y + .885 * 11.5)
            for k in range(3):
                v = (t * 2.2 + k / 3) % 1
                for a in (-.5, .1, .7):
                    p.line([(q[0] + (1 + 5 * v) * math.cos(a + d), q[1] + (1 + 5 * v) * math.sin(a + d)) for d in np.linspace(-.22, .22, 7)], '#ffffff', .42, blow * (1 - v))
        f.big(9, 'TWEEEET!', 330, 190, WHITE_, delay=.16)
        return
    u = t - c1
    per = .62
    turns = math.floor(max(0, u - .1) / per) + ss(((max(0, u - .1)) % per) / .34)
    f.view(1, -3, 21.5, 900)
    f.cy += .12 * max(0, 1 - ((max(0, u - .1)) % per) / .2)
    field(f, '#54364a', '#8a5a4a')
    cellar(f, turns, .12 * turns)
    with f.world() as p:                                                               # a quarter of a circle
        x, y = MINE[YOU]
        c_ = P(x, y, 3.3)
        a0 = 30 + 90 * math.floor(turns)
        pts = [(c_[0] + 6.3 * math.cos(math.radians(a)), c_[1] + 3.15 * math.sin(math.radians(a))) for a in np.linspace(a0, a0 + 90 * max(.05, turns % 1 or 1), 16)]
        p.line(pts, INK, 1.5, .9)
        p.line(pts, SUN, .9)
    f.big(9, '1/4 TURN', 290, 200, WHITE_, delay=c1)


def s10(f):
    """What must not happen: one corner runs ahead."""
    t, c1 = f.since(10), cue(10, 1, f.q)
    k = ss((t - .35) / (c1 + .1)) ** 1.3
    crack = ss((t - c1 + .05) / .45)
    f.view(-24, 14, 12.4 + .4 * t, 990)
    f.shake(3.2 * crack * max(0, 1 - (t - c1) / 1.2))
    field(f, '#ff8a78', '#d8432b')
    n0 = 4
    with f.world() as p:
        top(p, -90, -70, 90, 70, -9, '#b0795e')
        for a, b, d in np.random.default_rng(4).random((40, 3)):
            p.disc(*P(-70 + 140 * a, -50 + 110 * b, -9), 2 + 4 * d, '#8a5a4a', .7, squash=.5)
        for y in (4, 32):
            for m, x in enumerate(np.arange(-24, 30, 9.6)):
                fast = cl((x + 24) / 48) * 13 * k
                jack(p, x, y, -9, 9 + fast - 2.6, 30 + (90 * t * 3 * k if m == 5 else 0), hot=m >= 4 and k > .5)
        cc = p.c
        cc.save()                                                                       # shear: the right end is higher
        s = 13 * k / 51
        for half in (0, 1):
            cc.save()
            edge = [(0, -2), (-1.6, 6), (1.8, 13), (-1.2, 20), (2.2, 27), (-1.0, 35), (1.4, 43), (-.6, 52), (1., 64)]
            gap = 5.5 * crack
            clipped = [P(a + (0 if half else 0), D, z) for a, z in edge]
            big_ = [(-200, clipped[-1][1] + 60), (clipped[-1][0], 200)] if half == 0 else [(clipped[-1][0], 200), (300, 200)]
            path = [(-300, -200)] + [(clipped[0][0], -200)] + clipped + [(clipped[-1][0], 200), (-300, 200)] if half == 0 else [(300, -200), (clipped[0][0], -200)] + clipped + [(clipped[-1][0], 200), (300, 200)]
            m = 1 if half else -1
            cc.transform(C.Matrix(1, s / .866, 0, 1, m * gap * .5, 5.5 * k + (gap * .5 if half else 0) * .6))
            p.path(path)
            cc.clip()
            cc.translate(*P(-(n0 + 1.5) * SW, 0))
            for n in (n0, n0 + 1, n0 + 2):
                shell_(p, n)
                front(p, n)
            box(p, n0 * SW - 1, D - 2, -2.6, 3 * SW + 2, 2.6, 2.6, WOOD)
            cc.restore()
        cc.restore()
        if crack > 0:
            pts = [P(a, D + .3, z + 5.5 * k) for a, z in ((0, -2), (-1.6, 6), (1.8, 13), (-1.2, 20), (2.2, 27), (-1.0, 35), (1.4, 43), (-.6, 52), (1., 62))]
            p.line(pts[:2 + int(7 * crack)], '#2e2a4f', 1.4 * (1 - crack) + .3)
            r = np.random.default_rng(8)
            for a, b, d in r.random((38, 3)):
                u = t - c1 - .5 * a
                if u > 0:
                    z = 58 * b - 60 * u * u
                    if z > -9:
                        q = P(4 * (d - .5) + 16 * (d - .5) * u, D + 3 + 9 * a * u, z)
                        p.poly([(q[0] + 1.2 * math.cos(v + 9 * u + d * 6), q[1] + .9 * math.sin(v + 9 * u + d * 6)) for v in (0, 1.6, 3.1, 4.7)], [BRICK, '#fff3e8', '#8fb4ff'][int(d * 3)])
        for n, (x, y) in enumerate(((-16, 58), (6, 60), (22, 56))):
            run = cl((t - c1) / 1.2) * 16
            guy(p, x - run * (1 if n < 2 else -1), y + run * .4, -9, 8, SHIRTS[n + 1], INK, ['#6e4540', None, SUN][n], step=math.sin(f.t * 12 + n) * (run > 0), face=-1 if n < 2 else 1, arm=(1.6, 9))
    f.big(10, 'TOO FAST' if t < c1 else 'CRACK', 290, 200, WHITE_, delay=.1 if t < c1 else c1)


def hat_(p, x, y, s, tone=CORAL, band=INK, plume=SUN):
    p.disc(x, y, 1.5 * s, tone, squash=.38)
    p.poly(curve([(x - .85 * s, y + .05 * s), (x - .7 * s, y + 1.0 * s), (x, y + 1.25 * s), (x + .7 * s, y + 1.0 * s), (x + .85 * s, y + .05 * s)], 6), tone)
    p.line([(x - .82 * s, y + .22 * s), (x + .82 * s, y + .22 * s)], band, .26 * s)
    p.line(curve([(x + .5 * s, y + .3 * s), (x + 1.3 * s, y + 1.3 * s), (x + 2.0 * s, y + .9 * s)], 6, False), plume, .34 * s)


def hat_shop(p, t, z=0.):
    """A hat shop, two walls and a floor."""
    top(p, -16, -14, 16, 18, z, '#f3c896')
    for a in np.arange(-13, 16, 3.2):
        p.line([P(a, -14, z), P(a, 18, z)], '#d9a070', .14)
    top(p, -7, -3, 9, 13, z + .05, '#6c8ef5')
    top(p, -5.5, -1.5, 7.5, 11.5, z + .06, '#a9b9fb')
    fy(p, -16, 16, z, z + 19, -14, '#c4eed8')
    fx(p, -14, 18, z, z + 19, -16, '#8fdcc0')
    for a in np.arange(-15, 16, 2.4):
        fy(p, a, a + .5, z, z + 19, -13.95, '#ffffff', .35)
    fy(p, -16, 16, z, z + 1.2, -13.9, '#fff3e8')
    fx(p, -14, 18, z, z + 1.2, -15.9, '#e9dcd0')
    for q in range(2):                                                                  # shelves with hats
        zz = z + 6.6 + q * 5.2
        box(p, -4, -13.8, zz - .5, 19, 2.6, .5, '#c97a4a')
        for m in range(4):
            hat_(p, *P(-1.6 + m * 4.6, -12.4, zz), 1.25, [CORAL, SUN, BLUE, '#ffffff', INK, MINT, BRICK, '#a9b9fb'][(m + q * 3) % 8], [INK, BRICK, SUN][(m + q) % 3], ['#ffffff', CORAL, SUN][m % 3])
    fx(p, -9, 9, z + 5, z + 16.5, -15.8, '#fff3e8')                                       # a window on the left wall: the street sinks away
    fx(p, -8, 8, z + 6, z + 15.5, -15.7, '#8fb4ff')


def s11(f):
    t, c1 = f.since(11), cue(11, 1, f.q)
    turns = beats(f, 11, .95, .2)
    f.view(0, 4.5, 26.5 + .7 * t, 1010)
    field(f, '#ffc7a8', '#ff9f80')
    with f.world() as p:
        jolt = .22 * max(0, 1 - ((t - .2) % .95) / .25) * math.sin(t * 40)
        zz = .2 * turns + jolt
        for x in np.arange(-13, 16, 5.6):                                                # below the floor they keep turning
            jack(p, x, 14, -14, 12 + zz, (30 + 90 * turns) % 360)
        top(p, -40, -40, 40, 40, -14, '#b0795e') if False else None
        for n, x in enumerate((-9, 2.4, 13)):
            guy(p, x, 20, -14, 7.8, SHIRTS[n + 1], INK, ['#6e4540', SUN, None][n], arm=(2.6, 5.4), face=1 if n % 2 else -1, step=.5 * math.sin(turns * math.pi))
        box(p, -17, -15, -2.4 + zz, 34, 34, 2.4, WOOD)
        hat_shop(p, t, zz)
        p.c.save()
        p.path([P(-15.7, -8, zz + 6), P(-15.7, 8, zz + 6), P(-15.7, 8, zz + 15.5), P(-15.7, -8, zz + 15.5)])
        p.c.clip()
        for m in range(4):                                                               # houses across the street, going down
            fx(p, -9 + m * 4.6, -5 + m * 4.6, zz - 6, 13 - .9 * turns + (m % 2) * 2.4, -15.6, [CORAL, '#fff3e8', SUN, BRICK][m])
        p.c.restore()
        fx(p, -.25, .25, zz + 6, zz + 15.5, -15.55, '#fff3e8')
        box(p, 6.5, -6, zz, 8, 3, 5, '#c97a4a')                                          # the counter
        hat_(p, *P(9, -4.6, zz + 5), 1.2, BLUE, SUN, CORAL)
        guy(p, 11.8, -8.2, zz + 0, 8.6, '#fff3e8', INK, None, shadow=False)
        # mirror
        q = P(-9, 2, zz)
        p.line([q, (q[0], q[1] + 3)], '#6e4540', .7)
        p.disc(q[0], q[1] + 7.2, 2.7, '#6e4540', squash=1.6)
        p.disc(q[0], q[1] + 7.2, 2.25, '#d6e4ff', squash=1.65)
        p.line([(q[0] - 1, q[1] + 6), (q[0] + 1, q[1] + 9.5)], '#ffffff', .5, .8)
        # the customer
        x, y = P(0, 4.5, zz)
        nod = 4 * math.sin(t * 3)
        guy(p, 0, 4.5, zz, 10.5, BLUE, CORAL, None, skirt=True, face=-1, arm=(1.9, 9.4 if t > c1 else 5))
        p.disc(x - .1, y + 9.5, 1.32, '#6e4540')
        p.disc(x - .45, y + 9.2, 1.02, '#e8b08c')
        k = eo((t - c1 + .1) / .45)
        with p.at(x - .2, y + mix(17, 10.0, k), nod * k):
            hat_(p, 0, 0, 1.55, CORAL, INK, SUN)
        guy(p, 9, 10, zz, 9.0, MINT, INK, 'top', face=-1, step=0)
        q = P(5, -2, zz + 17)
        sw = .10 * math.sin(t * 3.2)
        e = (q[0] + 4 * math.sin(sw), q[1] - 4)
        p.line([(q[0], q[1] + 9), q, e], INK, .25)
        p.lamp(*e, 9, '#fff0b0', .5)
        p.disc(*e, .9, '#fff6d0')
    f.big(11, 'OPEN', 270, 200, CORAL_, delay=.1)


def rule(p, x, y, z0, inches, k, z_scale, total=60):
    """A tall ruler in the ground."""
    for m in range(0, total + 1):
        z = z0 + m / 12 * z_scale
        w = 2.6 if m % 12 == 0 else 1.7 if m % 6 == 0 else 1.0
        p.line([P(x, y, z), P(x + w, y, z)], INK, .22)


def s12(f):
    """Sundown. Eleven inches of old wall have come out of the ground."""
    t, c1 = f.since(12), cue(12, 1, f.q)
    k = ss(t / 1.9)
    f.view(0, 3.2, 74 + 2.5 * t, 960)
    field(f, mix_hex('#ffb36a', '#b7578a', k), mix_hex('#ff8c69', '#5a3a7a', k))
    up = 11 / 12 * 2.2 * ss((t - .1) / 1.7)                                           # drawn twice as large
    with f.world() as p:
        sun = P(-8, -8, mix(12, 5.2, k))
        p.lamp(*sun, 9, '#ffe08a', .55)
        p.disc(*sun, 2.1, '#fff0b8')
        top(p, -20, -20, 20, 20, 0, mix_hex(STREET, '#8a5a8a', .4 * k))
        for a, b, d in np.random.default_rng(3).random((90, 3)):
            x, y = -16 + 32 * a, 3 + 14 * b
            top(p, x, y, x + 1.3, y + .8, .0, shade(mix_hex(STREET, '#8a5a8a', .4 * k), .88 if d < .5 else 1.1))
        x0, y0 = -9., -1.
        top(p, -20, y0 + .2, 20, y0 + 1.2, .02, INK, .5)                                 # the gap in the pavement
        fy(p, x0, 9, -1, up, y0 + .4, '#b98a68')                                      # old dirty wall that was below the street
        for m in range(8):
            for s in range(3):
                z = up - .72 - s * .72
                if z > -.1:
                    fy(p, x0 + m * 2.3 + (s % 2), x0 + m * 2.3 + 2.0 + (s % 2), max(0, z), z + .58, y0 + .42, '#8a5a4a')
        fy(p, x0, 9, up, up + 14, y0 + .4, mix_hex(CORAL, '#b7578a', .25 * k))
        fx(p, -14, y0 + .4, -1, up, 9, '#8a5a4a')
        fx(p, -14, y0 + .4, up, up + 14, 9, shade(CORAL, .7))
        box(p, x0, y0 + .4, up, 18, .5, .7, '#fff3e8')
        fy(p, 1.6, 7.4, up + .7, up + 9, y0 + .45, INK)
        fy(p, 2.0, 7.0, up + .7, up + 8.6, y0 + .5, BLUE)
        fy(p, 2.6, 6.4, up + 4, up + 8, y0 + .55, SUN)
        fy(p, -7.4, -.6, up + 2.6, up + 8.8, y0 + .45, INK)
        fy(p, -7.0, -1.0, up + 3.0, up + 8.4, y0 + .5, '#ffe08a')
        p.lamp(*P(-4, y0 + 1, up + 5.6), 6, '#ffe08a', .55 * k)
        guy(p, -4.6, y0 + .6, up + 2.6, 4.6, MINT, INK, 'top', shadow=False)
        # the measure
        mx, my = .7, 1.9
        q = P(mx, my, 0)
        p.box(q[0], q[1], q[0] + 1.5, q[1] + 6.4, '#ffd36a', edge=INK, ew=.10, r=.1)
        for m in range(0, 34):
            z = m / 12 * 2.2
            if z < 6.3:
                p.line([(q[0], q[1] + z), (q[0] + (.9 if m % 12 == 0 else .6 if m % 3 == 0 else .35), q[1] + z)], INK, .07)
        p.box(q[0], q[1], q[0] + 1.5, q[1] + up, CORAL, .75, r=.1)
        a, b = P(0, y0 + .5, up), None
        p.line([(q[0] - 1.2, q[1] + up), (q[0] + 2.7, q[1] + up)], '#ffffff', .16, dash=[.4, .3])
        # you, done for today
        guy(p, 7.2, 7.6, 0, 6.6, CORAL, INK, SUN, face=1, arm=(1.1, 3.0))
        q = P(7.2, 7.6, 0)
        p.line([(q[0] + 1.2, q[1] + .2), (q[0] + 1.2, q[1] + 5.6)], INK, .24)
        guy(p, 1.2 + .9 * t, 8.6, 0, 6.4, '#a9b9fb', BLUE, 'bonnet', skirt=True)
    f.big(12, '+11 INCHES', 280, 180, WHITE_, delay=c1 + .05)


def s13(f):
    t, c1 = f.since(13), cue(13, 1, f.q)
    day = 1 + min(4, int(max(0, t) / max(.05, c1 / 4.4)))
    up = (56 / 12) * 1.7 * ss(t / (c1 + .35))
    q = P(196, D, 18)
    f.view(q[0] - 4, q[1] - 2, 13.4 + .4 * t, 930)
    night = .5 + .5 * math.cos(2 * math.pi * cl(t / c1) * 4) if t < c1 else 1
    field(f, mix_hex('#3a3560', '#a9e0ff', night), mix_hex('#54509a', '#6cb4f5', night))
    tone = tuple(mix(a, 1, night) for a in (.55, .52, .80))
    base(f, up - 0, t * 4, 110, 222, tone=tone)
    with f.world() as p:
        x, y = N * SW + 5, D + 9                                                             # the measure at the corner
        a = P(x, y, 0)
        p.box(a[0], a[1], a[0] + 5, a[1] + 14, '#ffd36a', edge=INK, ew=.5, r=.4)
        for m in range(0, 97, 4):
            z = m / 12 * 1.7
            p.line([(a[0], a[1] + z), (a[0] + (3.4 if m % 12 == 0 else 1.6), a[1] + z)], INK, .3)
        p.box(a[0], a[1], a[0] + 5, a[1] + up, CORAL, .75, r=.4)
        p.poly([(a[0] - .4, a[1] + up), (a[0] - 3, a[1] + up + 1.6), (a[0] - 3, a[1] + up - 1.6)], '#ffffff')
        for n, (x, y) in enumerate(((236, 34), (242, 52), (250, 40))):
            guy(p, x, y, 0, 8, SHIRTS[n], INK, ['top', 'bonnet', '#6e4540'][n], skirt=n == 1, face=-1, arm=(2, 8.6) if n == 2 else None)
        guy(p, 186, D + 34, PIT, 8.4, CORAL, INK, SUN, arm=(2, 9 + .5 * math.sin(t * 9)))
        for n in range(4):
            guy(p, 128 + 13 * n, D + 28 + 5 * (n % 2), PIT, 8, SHIRTS[n + 2], INK, '#6e4540', arm=(2, 9 + .5 * math.sin(t * 9 + n)), step=.3)
    if t < c1:
        f.big(13, f'DAY {day}', 280, 210, WHITE_, delay=0)
    else:
        f.big(13, '4 FT 8 IN', 280, 210, INK_, delay=c1)


def s14(f):
    """The last day: the public between the screws."""
    t = f.since(14)
    lift = 7.9
    q = P(104 + 9 * t, D, 0)
    f.view(q[0] - 6, q[1] - 5, 13.2, 760)
    field(f, '#ffe3b0', '#ffc070')
    base(f, lift, 0, 40, 220, men=False)
    with f.world() as p:
        r = np.random.default_rng(12)
        crowd = []
        for a, b, d, e in r.random((150, 4)):
            y = [D - 9, D - 4.5, D + 5, D + 10, D + 16, D + 23, D + 30, D + 38][int(b * 8)]
            s = 1 if d < .55 else -1
            x = (a * 260 + s * t * (5 + 3 * e)) % 260 - 10
            crowd.append((x + y, x, y, s, d, e))
        for _, x, y, s, d, e in sorted(crowd):
            if x > N * SW + 6 or x < -4:
                continue
            lady = e > .5
            tone = SHIRTS[int(d * 997) % 7]
            guy(p, x, y, PIT, 7.8, tone, INK if not lady else SHIRTS[int(e * 991) % 7], 'bonnet' if lady else 'top' if d < .7 else '#6e4540', skirt=lady, face=s, step=.7 * math.sin(f.t * 7 + d * 30) if not lady else 0,
                arm=(1.8, 8.8) if e > .93 else None)
            if e > .80:                                                                        # a parasol
                h = P(x, y, PIT)
                p.line([(h[0] + 1.4 * s, h[1] + 4), (h[0] + 1.4 * s, h[1] + 10.4)], INK, .25)
                p.poly([(h[0] + 1.4 * s + 3.6 * math.cos(u), h[1] + 9.6 + 2.4 * math.sin(u)) for u in np.linspace(0, math.pi, 12)], tone)
                p.poly([(h[0] + 1.4 * s + 1.2 * math.cos(u), h[1] + 9.6 + 2.4 * math.sin(u)) for u in np.linspace(0, math.pi, 12)], '#ffffff', .6)
    f.big(14, 'WALK UNDER IT', 290, 160, INK_, delay=.25)


# --- the hotel ---------------------------------------------------------------------------------------------------------
HW, HD = 84., 52.


@functools.lru_cache(None)
def hotel():
    """Six stories of brick, the front rooms open."""
    def paint(p):
        z1 = 6 * ST
        fx(p, 0, HD, 0, z1, HW, shade(BRICK, .74))
        for q in range(6):
            for m in range(5):
                a, z = 4 + m * 9.6, q * ST + 3
                fx(p, a, a + 4, z, z + 6.2, HW, '#fff3e8')
                fx(p, a + .5, a + 3.5, z + .5, z + 5.7, HW, SUN if (q * 3 + m) % 4 == 0 else '#5f7fe0')
        fy(p, 0, HW, 0, z1, HD, shade(BRICK, 1.))
        global D
        keep, D_ = D, HD
        globals()['D'] = HD
        for q in range(1, 6):
            for m in range(6):
                shop(p, 1 + m * 13.9, q * ST + .6, 12.7, ['#ffd9b8', '#c9d6ff', '#ffe9b0', '#c4eed8', '#ffd0c4'][(m * 2 + q) % 5], q * 7 + m, 14., goods=False)
        for m in range(6):                                                                     # lobby with arches
            x = 1.6 + m * 13.9
            pts = [P(x, HD, 0), P(x + 11.4, HD, 0)] + [P(x + 5.7 + 5.7 * math.cos(u), HD, 6 + 4 * math.sin(u)) for u in np.linspace(0, math.pi, 12)]
            p.poly(pts, '#fff3e8')
            pts = [P(x + .8, HD, 0), P(x + 10.6, HD, 0)] + [P(x + 5.7 + 4.9 * math.cos(u), HD, 6 + 3.2 * math.sin(u)) for u in np.linspace(0, math.pi, 12)]
            p.poly(pts, '#ffe08a' if m != 3 else INK)
        globals()['D'] = keep
        top(p, 0, 0, HW, HD, z1, shade(BRICK, 1.3))
        top(p, 2, 2, HW - 2, HD - 2, z1, '#8a7ac0')
        box(p, -1, HD - .5, z1 - 1.8, HW + 2, 2, 2.4, '#fff3e8')
        for m in range(4):
            box(p, 10 + 18 * m, 14, z1, 4, 4, 8, shade(BRICK, .95))
        box(p, 22, HD - 5, z1, 40, 1.6, 8.6, INK)
        write(p, 'HOTEL', 42, HD - 3.3, z1 + 1.6, 7.0, '#ffc94d')
    return Art(-50, -72, 80, 94, 12, paint)


def guests(p, t, lift, rows=range(1, 6)):
    for q in rows:
        for m in range(6):
            r = np.random.default_rng(q * 11 + m)
            a, b, d = r.random(3)
            x, z = 1 + m * 13.9, q * ST + .6 + lift
            if d < .30:                                                                          # asleep
                h = P(x + 3.4, HD - 9, z + 2.6)
                p.disc(h[0], h[1] + .9, .8, '#e8b08c')
                v = (t * .6 + a) % 1
                write(p, 'z', x + 5 + 2 * v, HD - 9, z + 4.5 + 3 * v, 2.2, INK)
            elif d < .62:
                guy(p, x + 6 + 2.2 * math.sin(t * .9 + a * 6), HD - 3.5, z, 6.6, SHIRTS[int(a * 7)], INK if b < .5 else SHIRTS[int(b * 7)], None if b < .5 else 'bonnet', skirt=b >= .5, face=1 if math.cos(t * .9 + a * 6) > 0 else -1,
                    step=.5 * math.sin(t * 6), shadow=False)
            elif d < .86:                                                                         # breakfast
                box(p, x + 5.4, HD - 5, z, 3.4, 2.4, 2.7, '#fff3e8')
                guy(p, x + 3.6, HD - 3, z, 6.2, SHIRTS[int(b * 7)], INK, None, arm=(2.2, 4.2 + .8 * math.sin(t * 5 + a * 6)), shadow=False)


def hotel_scene(f, lift, turns, jacks=True):
    with f.world() as p:
        top(p, -120, -100, 160, -2, 0, STREET)
        top(p, -120, -100, -8, 140, 0, STREET)
        fx(p, -2, 140, -12, 0, -8, shade(MUD, .8))
        top(p, -8, -2, 160, 140, -12, '#b0795e')
        for a, b, d in np.random.default_rng(9).random((80, 3)):
            p.disc(*P(-4 + 150 * a, HD + 80 * b, -12), 1.5 + 3 * d, '#7a93e0' if d < .3 else '#8a5a4a', .7, squash=.5)
        top(p, 0, 0, HW, HD, lift - 2, INK)
        if jacks:
            for y in (HD - 12, HD - 1.5):
                for n, x in enumerate(np.arange(2, HW, 8.2)):
                    tip = jack(p, x, y, -12, lift + 12 - 2.6, (30 + 90 * turns) % 360)
                    if n % 2:
                        bx, by = P(x + 1, y + 5, -12)
                        guy(p, x + 1, y + 5, -12, 7.4, SHIRTS[int(x + y) % 7], INK, [None, '#6e4540', SUN][n % 3], arm=(abs(tip[0] - bx), max(2.2, min(6, tip[1] - by))), face=1 if tip[0] > bx else -1)
        box(p, -1.5, HD - 2, lift - 2.6, HW + 3, 2.4, 2.6, WOOD)
    q = P(0, 0, lift)
    f.art(hotel(), *q)
    with f.world() as p:
        guests(p, f.t, lift)


def s15(f):
    t, c1 = f.since(15), cue(15, 1, f.q)
    turns = beats(f, 15, .8, .1)
    q = P(40, HD, 30)
    k = ss((t - c1 + .1) / 1.2)
    f.view(q[0] + mix(4, -2, k), q[1] + mix(8, 10, k), mix(8.4, 11.4, k), 960)
    field(f, '#b6c4ff', '#86a2ff')
    hotel_scene(f, .6 + .55 * turns, turns)
    f.big(15, 'NOW A HOTEL' if t < c1 else 'GUESTS STAY IN', 268, 150, INK_, delay=.1 if t < c1 else c1)


def s16(f):
    """The same front door, one day after the other."""
    t = f.since(16)
    end = f.q[16][1] - f.q[16][0]
    d = cl(t / (end * .80)) * 4
    day = 1 + min(4, int(d + .02))
    rise = 2.2 + 2.0 * (math.floor(d) + ss((d % 1) / .35)) if d < 4 else 10.2
    f.view(1.2, 9.5, 37 - .5 * t, 1120)
    field(f, '#ffd9a0', '#ffab6a')
    with f.world() as p:
        top(p, -40, -40, 40, 40, 0, STREET)
        for a, b, d_ in np.random.default_rng(3).random((120, 3)):
            x, y = -26 + 52 * a, 6 + 30 * b
            top(p, x, y, x + 2, y + 1.2, 0, shade(STREET, .88 if d_ < .5 else 1.12))
        fy(p, -24, 24, 0, rise, 0, '#b98a68')                                                      # what was below the street
        for m in range(22):
            for s in range(int(rise / 1.1) + 1):
                z = rise - 1.0 - s * 1.1
                if z > -1:
                    fy(p, -24 + m * 2.2 + (s % 2), -22.2 + m * 2.2 + (s % 2), max(0, z), z + .9, .04, '#8a5a4a')
        fy(p, -24, 24, rise, rise + 34, 0, BRICK)
        for m in (-20, -13, 9, 16):
            window(p, m, 0, rise + 3, 4.4, 8.4, lit=m == 9)
            window(p, m, 0, rise + 17, 4.4, 8.4)
        box(p, -24, 0, rise, 48, .8, 1.0, '#fff3e8')
        fy(p, -4.4, 4.4, rise, rise + 11.6, .05, '#fff3e8')
        fy(p, -3.6, 3.6, rise, rise + 10.8, .1, INK)
        fy(p, -3.2, -.15, rise + .2, rise + 10.4, .15, MINT)
        fy(p, .15, 3.2, rise + .2, rise + 10.4, .15, MINT)
        for s in (-2.4, .9):
            fy(p, s, s + 1.5, rise + 4.4, rise + 9.4, .2, '#ffe08a')
        box(p, -6.6, 0, rise + 12.6, 13.4, 4.4, 1.6, INK)                                            # canopy with the name
        write(p, 'HOTEL', 0, 4.45, rise + 12.95, 1.5, SUN)
        n = 6                                                                                         # the same steps, more height each day
        run = 9.5
        for m in range(n):
            y, z = run * (1 - m / n), rise * (m + 1) / n
            if m == n - 1:
                y = run / n
        for m in range(n - 1, -1, -1):
            y0, z = run * (n - 1 - m) / n, rise * (m + 1) / n
            fy(p, -4.4, 4.4, 0, z, y0 + run / n, shade('#fff3e8', .92 if m % 2 else 1.))
            fx(p, y0, y0 + run / n, 0, z, 4.4, shade('#c9b8d8', .9))
            top(p, -4.4, y0, 4.4, y0 + run / n, z, '#ffffff')
        u = .42 + .05 * math.sin(t * 2)
        y, z = run * (1 - u), rise * math.floor(u * n + 1) / n
        guy(p, -1.0, run + 6.4, 0, 8.4, BLUE, INK, 'top', face=1, arm=(1.6, 8.6) if day > 2 else None, step=0)
        q = P(-1.0, run + 6.4, 0)
        box(p, -5.4, run + 7.6, 0, 3.4, 1.8, 2.8, '#c97a4a')                                            # his suitcase
        if day > 1:
            with p.at(q[0] + 3.6, q[1] + 10.6, 8 * math.sin(t * 5)):
                c = p.c
                c.save()
                c.scale(1, -1)
                c.select_font_face('Alfa Slab One')
                c.set_font_size(4.2)
                c.move_to(-1.2, 0)
                c.set_source_rgba(*col(CORAL_))
                c.show_text('?')
                c.restore()
        guy(p, 7.6, run - 1.0, 0, 8.2, CORAL, INK, SUN, face=-1, arm=(2.2, 5.4))
    f.big(16, f'DAY {day}', 280, 210, WHITE_, delay=0)


# --- the boss ----------------------------------------------------------------------------------------------------------------
def s17(f):
    t, c2 = f.since(17), cue(17, 2, f.q)
    if t < c2 - .05:
        f.view(-1, 7.6, 66 + 4 * t, 990)
        field(f, '#8fdcc0', '#3dbe8b')
        with f.world() as p:
            top(p, -30, -30, 30, 30, 0, '#c98a62')
            for x in (-12, -5, 2, 9):
                jack(p, x, -10, 0, 15, (30 + 90 * beats(f, 17, .8)) % 360)
                guy(p, x + 1, -5, 0, 7.6, SHIRTS[(x + 12) % 7], INK, [None, SUN][x % 2], arm=(2.6, 4.8), face=1)
            box(p, -30, -12, 15, 60, 5, 4, WOOD)
            x, y = P(.4, 2.6)                                                                            # a man with a beard, a coat and a plan
            with p.at(x, y, 1.2 * math.sin(t * 2), 11.6):
                p.disc(.1, 0, .30, INK, .28, squash=.4)
                for s in (-1, 1):
                    p.line([(.06 * s, .40), (.07 * s, .03)], '#4a4580', .13)
                p.poly(curve([(-.21, .22), (.21, .22), (.20, .60), (.13, .80), (-.13, .80), (-.20, .60)], 8), INK)
                p.poly([(-.05, .79), (.05, .79), (.02, .58), (-.02, .58)], '#fff3e8')
                p.poly([(-.025, .77), (.025, .77), (.01, .64)], CORAL)
                p.disc(0, .905, .118, '#e8b08c')
                p.poly(curve([(-.118, .92), (-.10, .80), (0, .735), (.10, .80), (.118, .92), (.05, .865), (-.05, .865)], 8), '#6e4540')
                p.box(-.105, .99, .105, 1.23, INK, r=.01)
                p.box(-.105, .99, .105, 1.04, SUN)
                p.line([(-.19, .99), (.19, .99)], INK, .036)
                for s in (-1, 1):
                    p.line([(.17 * s, .73), (.30 * s, .56), (.20 * s, .47)], '#454070', .09)
                p.poly([(-.30, .36), (.30, .36), (.30, .60), (-.30, .60)], '#fff3e8', edge=INK, ew=.012)      # the plan
                for k in range(4):
                    p.line([(-.24, .41 + k * .045), (.24 - .08 * (k % 2), .41 + k * .045)], BLUE, .012)
                p.poly([(-.12, .50), (.0, .50), (.0, .57), (-.12, .57)], CORAL)
                for s in (-1, 1):
                    p.disc(.20 * s, .46, .04, '#e8b08c')
        f.big(17, 'YOUR BOSS', 280, 180, INK_, delay=.05)
        return
    u = t - c2
    f.view(mix(-6, 4, cl(u / 2.4)), 3, 13.6 + .5 * u, 960)
    field(f, '#54509a', '#2e2a4f')
    with f.world() as p:
        r = np.random.default_rng(5)
        for a, b, d in r.random((60, 3)):
            q = (-60 + 130 * a, 26 + 60 * b)
            p.disc(*q, .25 + .3 * d, '#ffffff', .5 + .5 * math.sin(f.t * 3 + d * 20) * .5)
        p.disc(-22, 62, 6.5, '#fff0b8')
        p.lamp(-22, 62, 20, '#fff0b8', .4)
        top(p, -90, -80, 120, 90, -5, '#4f8a86')
        for n in range(16):                                                                                 # trees run past
            x = 110 - (n * 14 + u * 44) % 210
            tree(p, x, -34 - 6 * (n % 2), -5, 1.5, '#3a9a7a')
        top(p, -90, -6, 120, 16, -4.6, '#8a7ac0')
        for n in range(44):
            x = 110 - (n * 5 + u * 44) % 210
            top(p, x, -4, x + 1.8, 14, -4.4, '#6e4540')
        for y in (0, 9):
            box(p, -90, y, -4.4, 210, 1, 1, '#ffc94d')
        j = .18 * abs(math.sin(u * 13))
        L, x0 = 74, -38                                                                                      # the sleeping car, cut open
        for x in (x0 + 7, x0 + 13, x0 + L - 14, x0 + L - 8):
            q = P(x, 11, -1.4)
            p.disc(*q, 2.4, INK)
            p.disc(*q, 1.5, '#a9b9fb')
            for k in range(3):
                a = -u * 14 + k * 1.05
                p.line([(q[0] - 1.4 * math.cos(a), q[1] - 1.4 * math.sin(a)), (q[0] + 1.4 * math.cos(a), q[1] + 1.4 * math.sin(a))], INK, .3)
        box(p, x0, -1, .4 + j, L, 13, 1.8, INK)
        z = 2.2 + j
        top(p, x0, -1, x0 + L, 12, z, '#c0392b')
        fy(p, x0, x0 + L, z, z + 13, -1, '#e0a066')
        fx(p, -1, 12, z, z + 13, x0, '#b0703f')
        for m in range(6):                                                                                    # beds in two decks
            x = x0 + 3 + m * 11.8
            fy(p, x + 2, x + 7, z + 7.4, z + 11.4, -.9, INK)
            fy(p, x + 2.4, x + 6.6, z + 7.8, z + 11, -.85, '#6c8ef5')
            for k, zz in enumerate((z + .6, z + 6.2)):
                box(p, x, 0, zz, 10, 5.4, 1.0, '#8a5038')
                box(p, x + .3, .3, zz + 1, 9.4, 4.8, .9, '#fff3e8')
                box(p, x + 3.4, .1, zz + 1.4, 6.4, 5.2, .9 + .12 * math.sin(f.t * 2 + m + k), [CORAL, BLUE, MINT, SUN][(m + k) % 4])
                q = P(x + 1.9, 2.8, zz + 2.5)
                p.disc(q[0], q[1] + .5, 1.05, '#e8b08c')
                p.poly(curve([(q[0] - 1.1, q[1] + .5), (q[0] - .6, q[1] + 1.6), (q[0] + .7, q[1] + 1.55), (q[0] + 1.0, q[1] + .7), (q[0], q[1] + 1.0)], 5), ['#6e4540', INK, '#ffc94d'][(m + k) % 3])
            fy(p, x - .5, x, z, z + 12, 5.6, '#8a5038')
            fy(p, x - .1, x + 1.0, z + .6, z + 12, 5.7, '#3dbe8b', .95)
        for k in range(3):
            v = (u * .5 + k / 3) % 1
            write(p, 'z', x0 + 30 + 14 * k + 5 * v, 6, z + 9 + 12 * v, 5 * (1 - .4 * v), '#ffffff')
        guy(p, x0 + 40 + 5 * u, 9.2, z, 8, INK, INK, '#d8432b', step=.7 * math.sin(f.t * 6))
        box(p, x0 + L, 3, z, 4, 6, 1, INK)
        fx(p, -1, 12, z, z + 13, x0 + L, '#c98a5a', .35)
        fy(p, x0, x0 + L, z + 12.4, z + 14.4, 12, '#3a9a7a')
        write(p, 'SLEEPING CAR', x0 + L / 2, 12.1, z + 12.7, 1.7, '#ffc94d')
        top(p, x0 - 1, -2, x0 + L + 1, 1.5, z + 14.4, '#7ad8b4')
        for m in range(3):
            q = P(x0 + 12 + m * 24, 6, z + 11.6)
            p.lamp(*q, 9, '#ffe08a', .55)
            p.disc(*q, .9, '#fff0b8')
        for n in range(12):                                                                                    # the fence in front
            x = 110 - (n * 17 + u * 70) % 210
            box(p, x, 38, -5, 1.4, 1.4, 7, '#fff3e8')
        box(p, -90, 38.4, -1, 210, .7, 1, '#fff3e8')
    f.big(17, 'SLEEPING CARS', 280, 160, SUN, delay=c2)


def s18(f):
    """Window after window, and not a crack."""
    t, c1 = f.since(18), cue(18, 1, f.q)
    x = mix(196, 60, ss(t / 2.3))
    q = P(x, D, 34 + 5)
    f.view(q[0], q[1] + 2, 16.5, 930)
    field(f, '#a9e0ff', '#6cb4f5')
    base(f, 7.9, 0, x - 60, x + 60, men=False)
    with f.world() as p:
        for n in range(N):
            for k in range(1, FLOORS[n]):
                for m in range(3):
                    q = P(n * SW + 3.4 + m * 4.9, D + .4, k * ST + 6.5 + 7.9)
                    s = cl(1 - abs(t - .25 - (12 - n) * .13 - k * .05) / .16)
                    if s > 0:
                        for a in range(4):
                            u = a * math.pi / 4
                            w = (3.8 if a % 2 == 0 else 2.0) * s
                            p.line([(q[0] - w * math.cos(u), q[1] - w * math.sin(u)), (q[0] + w * math.cos(u), q[1] + w * math.sin(u))], '#ffffff', .55, s)
        for n, m, k, tone in ((3, 1, 2, CORAL), (5, 0, 3, BLUE), (7, 2, 2, SUN), (9, 1, 3, MINT), (6, 1, 1, '#fff3e8')):          # people lean out and wave
            q = P(n * SW + 3.4 + m * 4.9, D + 1.2, k * ST + 3.0 + 7.9)
            p.poly([(q[0] - 1.3, q[1] - .5), (q[0] + 1.3, q[1] - .5), (q[0] + 1.0, q[1] + 2.2), (q[0] - 1.0, q[1] + 2.2)], tone)
            p.disc(q[0], q[1] + 3.2, 1.05, '#e8b08c')
            a = 1.1 + .5 * math.sin(f.t * 9 + n)
            p.line([(q[0] + .8, q[1] + 1.8), (q[0] + .8 + 2.6 * math.cos(a), q[1] + 1.8 + 2.6 * math.sin(a))], tone, .7)
            p.disc(q[0] + .8 + 2.9 * math.cos(a), q[1] + 1.8 + 2.9 * math.sin(a), .5, '#e8b08c')
    f.big(18, '0 BROKEN', 280, 200, INK_, delay=c1 + .05)


def s19(f):
    """The bar falls, you climb the ladder, you buy the hat."""
    t, c1 = f.since(19), cue(19, 1, f.q)
    end = f.q[19][1] - f.q[19][0]
    half = c1 + (end - c1) * .46
    if t < c1 - .05:
        f.view(1, -3, 21 + 1.5 * t, 900)
        field(f, '#54364a', '#8a5a4a')
        drop = cl((t - .75) / .30) ** 2
        cellar(f, 0, .8, who=False, bars=False)
        with f.world() as p:
            x, y = MINE[YOU]
            bx, by = P(x + 2.2, y + 5.4)
            guy(p, x + 2.2, y + 5.4, 0, 8.6, CORAL, INK, SUN, arm=(1.6, 5.2) if drop == 0 else (1.9, 9.4), face=1)
            with p.at(bx + 3.2, by + mix(5.2, .5, drop) + 1.4 * abs(math.sin(math.pi * cl((t - 1.05) / .25))) * (t > 1.05), mix(8, -14, drop)):
                p.line([(-3.4, 0), (3.4, 0)], INK, .7)
                p.line([(-3.4, .08), (3.4, .08)], '#fff3e8', .28)
        f.big(19, 'SHIFT OVER', 290, 180, WHITE_, delay=.05)
        return
    if t < half:                                                                                                  # up the ladder, into the light
        u = (t - c1) / (half - c1)
        f.view(-1, 3 + 5 * u, 30, 1000)
        field(f, '#a9e0ff', '#ffe3b0')
        with f.world() as p:
            top(p, -40, 2, 40, 40, -14, '#b0795e')
            fy(p, -40, 40, -14, 0, 2, MUD)
            for a, b, d in np.random.default_rng(6).random((50, 3)):
                p.disc(*P(-30 + 60 * a, 2, -13 + 11 * b), .5 + .8 * d, ['#a87058', '#54364a'][int(d * 2)], squash=.7)
            fy(p, -40, 40, -1.4, 0, 2.05, '#c98a62')
            top(p, -40, -40, 40, 2, 0, STREET)
            for a, b, d in np.random.default_rng(3).random((90, 3)):
                x, y = -28 + 56 * a, -26 + 26 * b
                top(p, x, y, x + 2, y + 1.2, 0, shade(STREET, .88 if d < .5 else 1.12))
            for n in range(4):
                p.c.save()
                p.c.translate(*P(-34 - 1 * SW + 0, -26 - D, 0))
                shell_(p, n + 1) if n == 3 else None
                front(p, n + 1)
                p.c.restore()
            for s in (0, 3):
                p.line([P(-1.5 + s, 7, -14), P(-1.5 + s, 1.6, 4)], INK, 1.0)
                p.line([P(-1.5 + s, 7, -14), P(-1.5 + s, 1.6, 4)], WOOD, .65)
            for k in range(9):
                v = (k + .5) / 9
                p.line([P(-1.5, mix(7, 1.6, v), mix(-14, 4, v)), P(1.5, mix(7, 1.6, v), mix(-14, 4, v))], WOOD, .6)
            v = .10 + .66 * eo(u)
            guy(p, 0, mix(7.4, 2.2, v), mix(-14, 4, v), 8.8, CORAL, INK, SUN, step=math.sin(t * 16), arm=(1.2, 7.4), shadow=False)
            guy(p, 12, -7, 0, 8, MINT, BLUE, 'bonnet', skirt=True, face=-1)
        return
    u = t - half
    f.view(-1, 5.2, 36 + 3 * u, 1040)
    field(f, '#ffc7a8', '#ff9f80')
    with f.world() as p:
        box(p, -17, -15, -2.4, 34, 34, 2.4, WOOD)
        fy(p, -17, 17, -16, -2.4, 18.9, INK)
        for x in np.arange(-13, 16, 5.6):
            jack(p, x, 21, -16, 13, 30)
        hat_shop(p, t)
        fx(p, -.25, .25, 6, 15.5, -15.55, '#fff3e8')
        for m in range(3):
            fx(p, -7.6 + m * 5.4, -3.6 + m * 5.4, 6, 9 + (m % 2) * 2, -15.6, [CORAL, '#fff3e8', SUN][m])
        box(p, 6.5, -6, 0, 8, 3, 5, '#c97a4a')
        guy(p, 11.8, -8.2, 0, 8.6, '#fff3e8', INK, None, shadow=False, arm=(1.6, 8.8))
        q = P(9, -4, 5)
        for m in range(3):
            p.disc(q[0] - 1 + m * 1.1, q[1] + .5, .5, SUN, edge='#a8641c', ew=.1, squash=.7)
        x, y = P(0, 5, 0)
        guy(p, 0, 5, 0, 11.4, CORAL, INK, None, face=1, arm=(2.2, 10.8))
        p.poly(curve([(x - 1.25, y + 10.1), (x - 1.0, y + 11.3), (x + .3, y + 11.7), (x + 1.3, y + 11.0), (x + 1.2, y + 10.4), (x, y + 10.9)], 6), '#6e4540')
        k = eo(u / .28)
        with p.at(x + .1, y + mix(17, 10.9, k), 6 * math.sin(t * 5) * k):
            p.box(-1.15, 0, 1.15, 3.0, INK, r=.1)
            p.box(-1.15, .1, 1.15, .7, CORAL)
            p.line([(-2.0, 0), (2.0, 0)], INK, .42)
        for m in range(8):
            a = m * math.pi / 4 + t
            w = 1 - cl((u - .25) / .5)
            if u > .22:
                p.line([(x + 3.4 * math.cos(a), y + 12.4 + 3.4 * math.sin(a)), (x + 4.6 * math.cos(a), y + 12.4 + 4.6 * math.sin(a))], '#ffffff', .4, w)


def draw(f):
    SHOTS[f.i](f)
    if f.i == 0:
        f.big(0, '10 SCREWS', 300, 200, WHITE_, delay=-.3)
        f.big(0, '1 CITY BLOCK', 470, 160, SUN, delay=-.3)


SHOTS = [s0, s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12, s13, s14, s15, s16, s17, s18, s19]


def cover(f):
    """The whole block in the air, and the men who hold it there."""
    lift = 10.
    q = P(112, D, lift)
    f.view(q[0], q[1] + 9, 12.2, 1080)
    field(f, '#86a2ff', '#5d7cf0')
    base(f, lift, .35, 40, 190)
    with f.world() as p:
        flags(p, f.t, lift)
        for x in (84, 137):
            a, b = P(x, D + 13, PIT + 4), P(x, D + 13, PIT + 26)
            for w, c in ((7.0, INK), (4.8, '#ffffff')):
                p.line([a, b], c, w)
                p.poly([(b[0] - 6 - w * .3, b[1] - .6), (b[0] + 6 + w * .3, b[1] - .6), (b[0], b[1] + 8.5 + w * .3)], c)
        for x, y in ((86, 66), (122, 80), (142, 66)):
            for k in range(3):
                box(p, x, y + k * 2.2, PIT, 15, 1.8, 1.8, WOOD)
        for n, (x, y) in enumerate(((104, 66), (116, 72), (132, 70), (103, 82))):
            guy(p, x, y, PIT, 9, SHIRTS[(n * 2 + 1) % 7], INK if n % 2 == 0 else BLUE, ['top', 'bonnet', '#6e4540', 'bonnet'][n], skirt=n % 2 == 1, face=[1, -1][n % 2], arm=(2, 9.6) if n == 2 else None)
    f.s.text('10 SCREWS', 540, 360, 230, (1, 1, 1), outline=.10, fit=1000)
    f.s.text('1 CITY BLOCK', 540, 540, 200, col(SUN)[:3], outline=.10, fit=1000)


def sound(m):
    c = lambda i, n: m.at(i) + cue(i, n, m.q)
    end = lambda i: m.q[i][1]
    m.score('office', 0, m.at(3), .9)
    m.score('lounge', m.at(3) - .05, m.at(4), .7)
    m.score('dream', m.at(4) - .05, m.at(5), 0.)
    m.score('office', m.at(5) - .05, m.at(10), .9)
    m.score('tension', m.at(10) - .05, m.at(11), .8)
    m.score('lounge', m.at(11) - .05, m.at(13), .8)
    m.score('office', m.at(13) - .05, m.seconds, 1.)
    def creak(t, k=.6):                                                             # a quarter turn: iron, then timber
        m.fx(m.clank(230), t, .30 * k, -.3)
        m.fx(m.clank(270), t + .05, .26 * k, .3)
        m.fx(m.groan(.55, 150, 120), t, 1.1 * k)
        m.fx(m.knock(110), t + .30, .5 * k)
    def whistle(t, d=.75, k=.5):
        q = np.arange(int(d * 48000)) / 48000
        x = np.sin(2 * np.pi * (2350 * q + 9 * np.sin(2 * np.pi * 24 * q))) + .5 * np.sin(2 * np.pi * (2480 * q + 9 * np.sin(2 * np.pi * 24 * q)))
        m.fx(x * np.minimum(1, q / .03) * np.clip((d - q) / .12, 0, 1) * .4, t, k, .2)
    street = lambda i, j, k=.22: m.fx(m.crowd(end(j) - m.at(i) + .3), max(0, m.at(i) - .1), k)
    street(0, 1)
    for n in range(3):
        creak(.04 + .9 * n, 1.1)
    for n in range(4):
        creak(m.at(1) + .25 + .95 * n, .5)
    m.fx(m.whoosh(.9, 300, 3500), c(1, 1) - .1, .6)
    for n in range(3):
        m.fx(m.bell(.7, 1568), c(1, 1) + .7 + n * .35, .20, n - 1)
    for n in range(5):
        creak(m.at(2) + .05 + .7 * n, .45 + .12 * n)
    m.fx(m.whoosh(2.4, 200, 2200), m.at(2), .4)
    m.fx(m.boom(2.2, 38), c(2, 2) + .15, 1.0)
    m.fx(m.rush(end(3) - m.at(3), 300, 1400), m.at(3), .30)
    for n in range(9):
        m.fx(m.ping(60 + (n * 5) % 9, .25), m.at(3) + .2 + n * .42, .25, (-1) ** n * .5)
    m.fx(m.bell(3.2, 392), c(4, 1), .55)
    for n in range(7):
        m.fx(m.knock(130 + 8 * n), m.at(5) + .44 + n * .24, .7, n / 4 - .8)
        m.fx(m.clank(180 + 12 * n), m.at(5) + .44 + n * .24, .25, n / 4 - .8)
    m.fx(m.rumble(1.5, 160), m.at(6), .9)
    m.fx(m.rush(1.3, 500, 4000), m.at(6), .5)
    trot = lambda a, d, k=.4: [m.fx(m.knock(520 if n % 2 else 440), a + n * .15, k * (.6 if n % 4 > 1 else 1), .3) for n in range(int(d / .15))]
    trot(m.at(6) + .9, 1.0)
    trot(m.at(7), end(7) - m.at(7), .25)
    m.fx(m.whoosh(.5, 200, 1500, False), c(7, 1), .5)
    for n in range(3):
        creak(m.at(8) + .1 + .6 * n, .8)
    m.fx(m.whoosh(.6, 200, 1600, False), c(8, 1) - .1, .6)
    whistle(m.at(9) + .18)
    u = c(9, 1) + .1
    while u < end(9) + .1:
        creak(u, 1.2)
        u += .62
    m.fx(m.groan(2.0, 80, 120), m.at(10) + .1, 1.1)
    m.fx(m.crack(), c(10, 1) - .02, 1.1)
    m.fx(m.explosion(1.8), c(10, 1) + .15, .6)
    for n in range(5):
        m.fx(m.ping(88 + n * 2, .4), c(10, 1) + .2 + n * .09, .25, n / 2 - 1)
    street(11, 11, .16)
    m.fx(m.bell(.9, 1568), m.at(11) + .1, .35, -.4)
    m.fx(m.whoosh(.4, 800, 4000, False), c(11, 1), .4)
    m.fx(m.ping(83, .9), c(11, 1) + .35, .35)
    for n in range(2):
        creak(m.at(11) + .2 + .95 * n, .35)
    m.fx(m.groan(1.7, 100, 130), m.at(12) + .1, .5)
    for n in range(11):
        m.fx(m.tick(1200 + 60 * n), m.at(12) + .25 + n * .13, .35)
    m.fx(m.bell(2.4, 523), c(12, 1) + .1, .35)
    step = cue(13, 1, m.q) / 4.4
    for n in range(5):
        m.fx(m.bell(.7, 660 + 60 * n), m.at(13) + n * step, .30)
        creak(m.at(13) + n * step, .6)
    m.fx(m.boom(1.8, 44), c(13, 1), .9)
    street(14, 14, .75)
    for n in range(4):
        creak(m.at(15) + .1 + .8 * n, .6)
    m.fx(m.whoosh(.8), c(15, 1) - .1, .35)
    d = (end(16) - m.at(16)) * .80 / 4
    for n in range(4):
        m.fx(m.knock(150 + 25 * n), m.at(16) + .05 + n * d, .8)
        m.fx(m.ping(67 + 3 * n, .6), m.at(16) + .1 + n * d, .30)
    creak(m.at(17) + .1, .5)
    creak(m.at(17) + .9, .5)
    m.fx(m.horn(1.0, 330), c(17, 2) - .05, .35, .4)
    a = c(17, 2)
    while a < end(17):
        m.fx(m.knock(100), a, .45, -.2)
        m.fx(m.knock(96), a + .12, .38, .2)
        a += .46
    for n in range(12):
        m.fx(m.ping(79 + (n * 7) % 12, .5), m.at(18) + .25 + n * .13, .20, .9 - n * .15)
    street(18, 18, .25)
    whistle(m.at(19) + .05, .6)
    m.fx(m.clank(300), m.at(19) + 1.05, .9)
    m.fx(m.clank(340), m.at(19) + 1.28, .45)
    h = (end(19) - m.at(19) - cue(19, 1, m.q)) * .46
    for n in range(5):
        m.fx(m.knock(240 + 30 * n), c(19, 1) + n * h / 5, .5)
    m.fx(m.bell(1.4, 1568), c(19, 1) + h, .45)
    m.fx(m.ping(83, 1.4), c(19, 1) + h + .28, .40)
