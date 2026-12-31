"""Big Ben and its pennies, told with a cardboard model on a yellow table. The model is squat on purpose: a toy, not a scale drawing.

Units are inches of the model: the street is y = 0, the dial's centre y = 104, the pendulum hangs from y = 76. Everything handmade moves twelve times a second.
"""
import functools
import math

import cv2
import numpy as np

from kit.cut import C, H, W, Art, cl, col, eo, mix, over, ss
from kit.mind import curve, mix_hex

ID = 'big-ben-runs-on-pennies'
STRUCTURE = 'Big Ben'
WORLD = 'Cardboard Model'
TELLING = 'Three wrong answers'
KIND = 'clock tower'
COUNTRY = 'Britain'
OPENING = 'question'
ENDING_KIND = 'instruction'
TOPIC = 'The old pennies on the pendulum of the Great Clock in London'
TITLE = 'A Pile of Old Pennies Keeps Big Ben on Time'
ABOUT = ('The Great Clock of Westminster weighs about five tonnes, and it is corrected with pocket change. One pre-decimal penny on the pendulum makes it gain two-fifths of a second a day. '
         'This Short tries three wrong answers first, then shows why the coin works and what the clock mechanics did in August 2015. '
         'The model is squat and simplified; the pendulum is drawn larger than it is compared with the tower.')
TAGS = ['Big Ben', 'London', 'Clockwork', 'Engineering', 'How It Works']
SOURCES = [
    ('One penny makes the clock gain two-fifths of a second in 24 hours; pendulum 4.4 m and 310 kg, bob of steel and zinc tubes; minute hand 4.2 m; mechanism 5 tonnes; dials 7 m', 'https://webtest.parliament.uk/about/living-heritage/building/palace/big-ben/facts-figures/great-clock-facts'),
    ('August 2015: late by about 6 seconds, brought back, checked every day instead of three times a week; each penny 0.4 seconds a day', 'https://webtest.parliament.uk/business/news/news-by-year/2015/august/great-clock-adjustments'),
    ('2015: BBC radio staff noticed the error, the bongs are broadcast live; Big Ben is really the name of the bell', 'https://www.cbsnews.com/news/british-admit-big-bens-bongs-not-quite-on-time'),
    ('Pennies lie on a shelf on the pendulum rod; Big Ben is the Great Bell, 13.7 tonnes', 'https://webtest.parliament.uk/globalassets/documents/commons-information-office/big-ben.pdf'),
    ('A penny raises the centre of mass, which shortens the effective length of the pendulum', 'https://en.wikipedia.org/wiki/Big_Ben'),
    ('The Astronomer Royal, George Airy, asked for a clock that is right to within one second when it strikes the hour', 'https://webtest.parliament.uk/about/living-heritage/building/palace/big-ben/building-clock-tower/constructing-the-most-accurate-clock-in-the-world'),
    ('More than 1,000 parts, pennies added at the top of the pendulum, a logbook of the accuracy', 'https://virtualtours-assets.parliament.uk/elizabeth-tower/index.html'),
    ('A typical hair is about 75 thousandths of a millimetre; the cut worked out from the 4-second swing is about 37', 'https://en.wikipedia.org/wiki/Hair%27s_breadth'),
]
# Worked out here: 4.4 m = 14.4 ft, 310 kg = 683 lb, 4.2 m = 13.8 ft, 5 t = 5.5 US tons. One tooth of 100 = 1% of a day = 14.4 minutes.
# 30 days x 0.4 s = 12 s. 0.4 s in 86,400 s needs a pendulum shorter by 2 x 0.4 / 86,400 of its 3.97 m = 0.037 mm.
LINES = [
    ('How do you make *Big Ben*|run a little *faster?*', None, .22),
    ('Say it loses|*two-fifths of a second* a day.', None, .30),
    ('In a month,|that\'s *twelve seconds.*', None, .20),
    ('But the Astronomer Royal|had set a rule: *one second.*', None, .34),
    ('Wrong answer *one:*|push the *hands.*', None, .16),
    ('The long one is almost *14 feet.*|Push it, and today it\'s *right.*', 'The long one is almost fourteen feet. Push it, and today it\'s right.', .14),
    ('Tomorrow, it\'s *late again.*', None, .60),
    ('Wrong answer *two:*|change the *gears.*', None, .16),
    ('That\'s *five and a half tons*|of clockwork.', None, .16),
    ('Lose *one tooth* in a hundred,|and you\'re off *14 minutes* a day.', 'Lose one tooth in a hundred, and you\'re off fourteen minutes a day.', .30),
    ('Wrong answer *three:*|cut the *pendulum* shorter.', None, .16),
    ('Close! *Shorter*|really does swing *faster.*', None, .16),
    ('But you\'d have to shave off|*half the width of a hair.*', None, .16),
    ('From *683 pounds.*|And you can\'t put it *back.*', 'From six hundred eighty-three pounds. And you can\'t put it back.', .34),
    ('The right answer|fits in your *pocket.*', None, .16),
    ('One *old penny,*|on a shelf on the pendulum.', None, .26),
    ('It\'s like a *swing.*|Stand up, and you swing *faster.*', None, .20),
    ('Your weight sits *higher,*|so the swing acts *shorter.*', None, .24),
    ('One penny:|*two-fifths of a second* a day.', None, .28),
    ('August 2015. The *BBC* notices|the bongs are *six seconds* off.', 'August twenty fifteen. The BBC notices the bongs are six seconds off.', .20),
    ('The clock mechanics climb up,|move some *coins,*', None, .10),
    ('and check it *every single day.*', None, .28),
    ('By the way, *Big Ben*|is only the *bell.*', None, .30),
    ('And if the clock runs *too fast?*', None, .16),
    ('Take a penny *off.*', None, .30),
]
PACE = 1.0
TYPE = dict(family='Alfa Slab One', edge='#6b3a14')
CAPTION = dict(family='Permanent Marker', colour='#1d46b4', strong='#d42f1c', plate=('#fdf5dc', .97), outline=0, shadow=False, size=70, y=1420)

KRAFT, KDARK, DEEP, FLUTE = '#d8a86b', '#a9713c', '#7a4e28', '#84552a'
YEL, BLUE, RED, CREAM, WHITE_ = '#ffc83d', '#2f6fde', '#e8503a', '#f3e6b8', '#fffaf0'
STONE, STONE2, SLATE, PRUSS, GOLD_ = '#efd9a6', '#d3b173', '#46587c', '#1a3a86', '#f4b324'
DIAL, PIVOT, COIN = 104., 76., 1.62
BOB = 34.                                                 # from the pivot to the middle of the bob


def beat(t, fps=12):
    return math.floor(t * fps + 1e-6) / fps


# --- cardboard and paper -----------------------------------------------------------------
def slab(p, pts, face, off=(1.0, -.8), step=.9, edge='#6b4320', ew=.14, ribs=.10, gap=.7, a=1.):
    """A flat piece of corrugated board. Its cut edge, with the wave inside, shows on the side `off`."""
    pts = [tuple(q) for q in pts]
    if sum(x0 * y1 - x1 * y0 for (x0, y0), (x1, y1) in zip(pts, pts[1:] + pts[:1])) < 0:
        pts = pts[::-1]
    for q, r in zip(pts, pts[1:] + pts[:1]):
        dx, dy = r[0] - q[0], r[1] - q[1]
        if dy * off[0] - dx * off[1] > 1e-6:
            q2, r2 = (q[0] + off[0], q[1] + off[1]), (r[0] + off[0], r[1] + off[1])
            p.poly([q, r, r2, q2], '#f0cf9d', a, edge=FLUTE, ew=ew * .7)
            n = max(1, int(math.hypot(dx, dy) / step))
            wave = []
            for k in range(2 * n + 1):
                u, v = k / (2 * n), .2 if k % 2 else .8
                wave.append((q[0] + dx * u + off[0] * v, q[1] + dy * u + off[1] * v))
            p.line(wave, FLUTE, ew * .8, a)
    p.poly(pts, face, a, edge=edge, ew=ew)
    if ribs:
        x0, x1 = min(q[0] for q in pts), max(q[0] for q in pts)
        y0, y1 = min(q[1] for q in pts), max(q[1] for q in pts)
        with p.clip(pts):
            for x in np.arange(x0, x1, gap):
                p.line([(x, y0), (x, y1)], '#5a3414', gap * .16, ribs)
            p.line(pts + pts[:1], '#fff3d0', ew * 2.4, .45)
            p.line(pts + pts[:1], edge, ew, .8)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def paper(p, pts, tone, w=.5, a=1., border=WHITE_):
    """A piece cut from coloured paper, with the white edge that is left around it."""
    p.poly(pts, border, a, edge=border, ew=2 * w)
    p.poly(pts, tone, a)


def words(p, text, x, y, size, tone=PRUSS, align=.5, turn=0., family='Alfa Slab One', a=1., wide=1.):
    """Lettering that belongs to the model."""
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    c.scale(size / 100 * wide, -size / 100)
    c.select_font_face(family, C.FONT_SLANT_NORMAL, C.FONT_WEIGHT_NORMAL)
    c.set_font_size(100)
    c.move_to(-c.text_extents(text)[4] * align, 0)
    c.set_source_rgba(*col(tone, a))
    c.show_text(text)
    c.restore()


def tape(p, x, y, w, h, turn=0., tone='#fdf0b8', a=.86):
    """A strip of masking tape with torn ends."""
    with p.at(x, y, turn):
        n = 5
        right = [(w / 2 + (.10 * h if k % 2 else -.06 * h), -h / 2 + h * k / n) for k in range(n + 1)]
        left = [(-w / 2 + (.10 * h if k % 2 else -.06 * h), h / 2 - h * k / n) for k in range(n + 1)]
        p.poly([(q[0] + .12 * h, q[1] - .14 * h) for q in right + left], '#3a1c08', .20 * a)
        p.poly(right + left, tone, a)
        p.line([(-w / 2, h * .22), (w / 2, h * .22)], '#fffdf0', h * .08, .5 * a)


def pin(p, x, y, r=1.):
    """A brass paper fastener."""
    p.disc(x + r * .18, y - r * .25, r * 1.05, '#3a1c08', .35)
    p.disc(x, y, r, p.shade(x - r, y + r, x + r, y - r, [(0, '#fff0a8'), (.4, '#e9b13a'), (1, '#8f5e12')]), edge='#7a4a0c', ew=r * .10)
    p.disc(x - r * .3, y + r * .34, r * .26, '#fffbe0', .9)


def soft(art, blur, tone='#3a1a08'):
    """The blurred shadow of a prepared piece."""
    src = art.levels[min(1, len(art.levels) - 1)]
    k = art.levels[0].shape[1] / src.shape[1]
    ppf = art.ppf / k
    m = int(3 * blur * ppf) + 2
    s = cv2.GaussianBlur(cv2.copyMakeBorder(src[:, :, 3], m, m, m, m, cv2.BORDER_CONSTANT, value=0), (0, 0), max(.6, blur * ppf))
    c = col(tone)
    twin = object.__new__(Art)
    x0, y0, x1, y1 = art.box
    twin.box, twin.ppf = (x0 - m / ppf, y0 - m / ppf, x1 + m / ppf, y1 + m / ppf), ppf
    twin.levels = Art._pyramid(np.dstack([(s * v).astype(np.uint8) for v in (c[2], c[1], c[0])] + [s]))
    return twin


def lay(f, art, shadow, x=0., y=0., turn=0., scale=1., drop=(2., -2.4), dark=.36, a=1., **more):
    if dark:
        f.art(shadow, x + drop[0], y + drop[1], turn, scale, dark * a, **{k: v for k, v in more.items() if k == 'pivot'})
    f.art(art, x, y, turn, scale, a, **more)


def quad(f, art, corners, a=1., light=1.):
    """Prepared art on four world corners (top left, top right, bottom right, bottom left)."""
    q = np.float32([f.px(*c) for c in corners])
    if a <= 0 or abs(cv2.contourArea(q)) < 60:
        return
    size, level = max(abs(q[1] - q[0]).max(), abs(q[3] - q[0]).max()), 0
    while level < len(art.levels) - 1 and max(art.levels[level + 1].shape[:2]) >= size:
        level += 1
    src = art.levels[level]
    h, w = src.shape[:2]
    m = cv2.getPerspectiveTransform(np.float32([(0, 0), (w, 0), (w, h), (0, h)]), q)
    layer = cv2.warpPerspective(src, m, (W, H), flags=cv2.INTER_LINEAR)
    if light != 1:
        layer = cv2.multiply(layer, (light, light, light, 1.))
    f._bake()
    f.img = over(f.img, layer, a)


# --- the dial --------------------------------------------------------------------------------
R = 20.
ROMAN = ['XII', 'I', 'II', 'III', 'IV', 'V', 'VI', 'VII', 'VIII', 'IX', 'X', 'XI']


def polar(r, a, x=0., y=0.):
    """a in clock degrees: 0 is twelve, clockwise."""
    t = math.radians(90 - a)
    return x + r * math.cos(t), y + r * math.sin(t)


def dial_paint(p):
    p.poly(rect(-24, -24, 24, 24), p.shade(-24, 24, 24, -24, [(0, '#ffd768'), (.5, '#f0ab22'), (1, '#d98d12')]), edge='#8a5208', ew=.3)
    p.poly(rect(-22.6, -22.6, 22.6, 22.6), None, edge='#8a5208', ew=.22)
    for sx in (-1, 1):                                                              # corners: leaves pressed into gold paper
        for sy in (-1, 1):
            for r, w in ((4.2, .5), (2.7, .4), (1.2, .4)):
                p.disc(sx * 18.4, sy * 18.4, r, None, edge='#a5660c', ew=w)
            for k in range(8):
                x, y = polar(3.4, k * 45 + 22, sx * 18.4, sy * 18.4)
                p.disc(x, y, .72, '#fff0a8', edge='#a5660c', ew=.14)
    p.disc(.5, -.7, R + 1.5, '#6b3a08', .5)
    p.disc(0, 0, R + 1.4, PRUSS, edge='#0f2258', ew=.25)
    p.disc(0, 0, R + .5, None, edge=GOLD_, ew=.42)
    g = C.RadialGradient(-6, 7, 2, 0, 0, R)
    g.add_color_stop_rgb(0, 1, 1, .98)
    g.add_color_stop_rgb(1, .955, .935, .865)
    p.disc(0, 0, R - .1, g)
    line = lambda pts, w, a=1.: p.line(pts, PRUSS, w, a)
    for r, w in ((19.2, .26), (17.1, .26), (12.0, .34), (10.6, .2), (4.6, .3), (2.2, .3)):
        p.disc(0, 0, r, None, edge=PRUSS, ew=w)
    for k in range(60):                                                             # minutes
        x, y = polar(18.15, k * 6)
        with p.at(x, y, -k * 6):
            if k % 5:
                p.poly([(0, .62), (.5, 0), (0, -.62), (-.5, 0)], PRUSS)
            else:
                p.poly(rect(-.62, -.86, .62, .86), PRUSS)
                p.poly([(0, .6), (.36, 0), (0, -.6), (-.36, 0)], GOLD_)
    for k in range(12):
        a = k * 30
        line([polar(10.6, a + 15), polar(17.1, a + 15)], .24)
        line([polar(4.6, a), polar(10.6, a)], .30)
        for s in (-1, 1):                                                           # pointed arches of the window
            line(curve([polar(4.6, a), polar(7.2, a + s * 6), polar(9.0, a + s * 11.5), polar(10.6, a + s * 15)], 8, False), .24)
            line(curve([polar(10.6, a + s * 3), polar(8.7, a + s * 5.4), polar(7.4, a)], 8, False), .16)
        p.disc(*polar(9.7, a + 15), .42, GOLD_, edge=PRUSS, ew=.14)
        line(curve([polar(2.2, a), polar(3.5, a + 9), polar(4.6, a + 15)], 6, False), .2)
        line(curve([polar(2.2, a), polar(3.5, a - 9), polar(4.6, a - 15)], 6, False), .2)
        x, y = polar(14.5, a)
        n = ROMAN[k]
        with p.at(x, y, -a):
            words(p, n, 0, -1.65, 4.7, PRUSS, family='Abril Fatface', wide=.92 if len(n) < 4 else .72)
    p.poly(rect(-24, -24, 24, 24), None, edge='#8a5208', ew=.3)


@functools.lru_cache(None)
def dial():
    return Art(-24.4, -24.4, 24.4, 24.4, 25, dial_paint, grain=.02, seed=3)


def hand_long(p, a, shadow=True, tone=PRUSS):
    """The minute hand: a long hollow blade of copper sheet with its counterweight."""
    out = [(-.95, -5.6), (.95, -5.6), (.75, -2), (.95, 0), (.62, 9), (.16, 18.7), (-.16, 18.7), (-.62, 9), (-.95, 0), (-.75, -2)]
    if shadow:
        with p.at(.6, -.8, -a):
            p.poly(out, '#3a2a18', .30)
    with p.at(0, 0, -a):
        p.poly(out, tone, edge=WHITE_, ew=.22)
        p.poly(out, tone)
        p.line([(0, 2.4), (0, 16)], '#5f86d8', .22, .8)


def hand_short(p, a):
    out = curve([(-.7, -4), (.7, -4), (.9, 0), (.8, 5), (2.0, 7.4), (.9, 9.2), (0, 12.6), (-.9, 9.2), (-2.0, 7.4), (-.8, 5), (-.9, 0)], 6)
    with p.at(.4, -.5, -a):
        p.poly(out, '#3a2a18', .28)
    with p.at(0, 0, -a):
        p.poly(out, PRUSS, edge=WHITE_, ew=.2)
        p.poly(out, PRUSS)
        p.disc(0, 7.3, .62, '#f7f2dc')


def hands(p, minutes, x=0., y=DIAL, s=1.):
    """minutes after twelve o'clock"""
    with p.at(x, y, 0, s):
        hand_short(p, minutes / 2)
        hand_long(p, minutes * 6)
        pin(p, 0, 0, 1.15)


# --- the tower ----------------------------------------------------------------------------------
def pointed(x0, x1, y0, y1, n=7):
    """A gothic window."""
    m, w = (x0 + x1) / 2, x1 - x0
    up = lambda u: (y1 - w * .9) + w * .9 * math.sin(u * math.pi / 2)
    return [(x0, y0), (x1, y0)] + [(x1 - (m - x0) * (1 - math.cos(u * math.pi / 2)), up(u)) for u in np.linspace(0, 1, n)] + [(x0 + (m - x0) * (1 - math.cos(u * math.pi / 2)), up(u)) for u in np.linspace(1, 0, n)]


def top_paint(p):
    """Everything from the clock stage up."""
    cream = p.shade(-30, 0, 30, 0, [(0, '#f8e6b8'), (.55, STONE), (1, '#dcbc80')])
    # clock stage
    slab(p, rect(-30, 78, 30, 129), cream, step=1.0)
    for x in (-27.6, 27.6):
        p.poly(rect(x - 1.7, 78, x + 1.7, 129), STONE2, .75, edge='#9a7436', ew=.14)
        for y in np.arange(80, 127, 6.):
            p.poly(pointed(x - .9, x + .9, y, y + 4.6), '#8a6428', .8)
    p.box(-26, 78.3, 26, 80.6, '#c39a56', edge='#8a6428', ew=.14)
    for x in np.arange(-24.5, 25, 3.5):
        p.disc(x, 79.45, .68, GOLD_, edge='#8a5208', ew=.12)
    # belfry
    slab(p, rect(-28.4, 129, 28.4, 143), cream, step=1.0)
    p.box(-29.6, 128.2, 30.2, 130.4, STONE2, edge='#8a6428', ew=.16)
    for k in range(7):
        x = -22.8 + 7.6 * k
        p.poly(pointed(x - 2.9, x + 2.9, 131.2, 141.6), '#4a2c12', edge='#8a6428', ew=.2)
        p.line([(x, 131.2), (x, 139.6)], STONE, .5)
        for y in (133.4, 135.8):
            p.line([(x - 2.7, y), (x + 2.7, y)], '#a9713c', .42)
    for k in range(6):
        x = -19 + 7.6 * k
        p.line([(x, 131), (x, 141.8)], STONE2, .7)
    p.box(-29.8, 142, 30.4, 144.4, STONE2, edge='#8a6428', ew=.16)
    for x in np.arange(-28, 29.5, 2.8):                                           # small battlements in gold
        p.poly([(x - .8, 144.4), (x + .8, 144.4), (x, 146.2)], GOLD_, edge='#8a5208', ew=.1)
    # lower roof
    iron = p.shade(-26, 0, 26, 0, [(0, '#6d82ad'), (.5, SLATE), (1, '#2c3a58')])
    slab(p, [(-26.5, 144.4), (26.5, 144.4), (15.4, 160), (-15.4, 160)], iron, edge='#22304c', ribs=.16)
    for row, (y, n, w) in enumerate(((146.6, 5, 9.4), (152.8, 3, 9.0))):
        for k in range(n):
            x = (k - (n - 1) / 2) * w
            p.poly([(x - 1.7, y), (x + 1.7, y), (x + 1.7, y + 2.6), (x, y + 5), (x - 1.7, y + 2.6)], GOLD_, edge='#8a5208', ew=.16)
            p.poly(pointed(x - .85, x + .85, y + .4, y + 3.2), '#1d2740')
    # lantern
    slab(p, rect(-14, 160, 14, 167), p.shade(-14, 0, 14, 0, [(0, '#ffd768'), (1, '#dc9416')]), edge='#8a5208', step=.9)
    for k in range(6):
        x = -11 + 4.4 * k
        p.poly(pointed(x - 1.5, x + 1.5, 160.8, 166.2), '#fff6c8', edge='#8a5208', ew=.16)
    p.box(-15.2, 166.4, 15.6, 168, GOLD_, edge='#8a5208', ew=.14)
    # spire
    slab(p, [(-13.6, 168), (13.6, 168), (.7, 189), (-.7, 189)], iron, edge='#22304c', ribs=.16)
    for y, n in ((169.6, 3), (175.6, 1)):
        for k in range(n):
            x = (k - (n - 1) / 2) * 6.6
            p.poly([(x - 1.4, y), (x + 1.4, y), (x + 1.4, y + 2.2), (x, y + 4.2), (x - 1.4, y + 2.2)], GOLD_, edge='#8a5208', ew=.14)
    for s in (-1, 1):
        p.line([(s * 13.4, 168.2), (s * .7, 189)], GOLD_, .5)
    p.disc(0, 190.2, 1.5, GOLD_, edge='#8a5208', ew=.16)
    p.line([(0, 191), (0, 197)], GOLD_, .7)
    p.line([(-1.9, 194.6), (1.9, 194.6)], GOLD_, .6)
    for s in (-1, 1):                                                              # corner pinnacles
        x = s * 28.4
        slab(p, [(x - 1.7, 144), (x + 1.7, 144), (x + 1.5, 150), (x, 156), (x - 1.5, 150)], STONE, off=(.5, -.4), ribs=0, step=.7)
        p.disc(x, 156.6, .7, GOLD_)
    # red crosses above the dial
    for k in range(5):
        x = -20.8 + 10.4 * k
        p.poly([(x - 1.2, 128), (x + 1.2, 128), (x + 1.2, 126.4), (x, 125.1), (x - 1.2, 126.4)], '#fff', edge='#8a5208', ew=.12)
        p.line([(x, 125.4), (x, 128)], '#d42f1c', .44)
        p.line([(x - 1.1, 127), (x + 1.1, 127)], '#d42f1c', .44)
    tape(p, -23, 128.8, 10, 3.0, 4)


@functools.lru_cache(None)
def top():
    return Art(-34, 74, 34, 200, 13, top_paint, grain=.05, seed=4)


def shaft_paint(p):
    """The open lower part, a doll's house room: back wall, side walls, floor."""
    p.poly(rect(-29, -1, 29, 81), '#5f3a1a')
    back = rect(-20, 7, 20, 77)
    p.poly(rect(-26, 0, 26, 81), '#7a4e28')
    p.poly([(-26, 0), (-20, 7), (-20, 77), (-26, 81)], p.shade(-26, 0, -20, 0, [(0, '#c48f50'), (1, '#9a6632')]))      # left wall
    p.poly([(26, 0), (20, 7), (20, 77), (26, 81)], p.shade(20, 0, 26, 0, [(0, '#6e4320'), (1, '#8f5e2e')]))
    p.poly([(-26, 0), (26, 0), (20, 7), (-20, 7)], p.shade(0, 0, 0, 7, [(0, '#d5a263'), (1, '#a5713a')]))
    p.poly([(-26, 81), (26, 81), (20, 77), (-20, 77)], '#5a3516')
    p.poly(back, p.shade(0, 77, 0, 7, [(0, '#8d5a2a'), (.45, '#b67f45'), (1, '#94622f')]))
    with p.clip(back):
        for x in np.arange(-20, 20, .8):
            p.line([(x, 7), (x, 77)], '#4a2a10', .13, .30)
        for n, y in enumerate(np.arange(9, 77, 4.)):                               # bricks in pencil
            p.line([(-20, y), (20, y)], '#5a3516', .16, .55)
            for x in np.arange(-20 + (n % 2) * 4, 20, 8):
                p.line([(x, y), (x, y + 4)], '#5a3516', .16, .45)
        p.lamp(0, 40, 42, '#ffd98a', .42)
    for a, b in (((-20, 7), (-20, 77)), ((20, 7), (20, 77)), ((-20, 7), (20, 7))):
        p.line([a, b], '#4a2a10', .3, .7)
    # a door for people, and a ladder on the back wall
    p.poly(pointed(-17, -10, 7, 20), '#3b2110', edge='#e2b877', ew=.4)
    p.poly(pointed(-16.4, -13.2, 7, 17.6), RED, .95)
    for x in (13.6, 17.4):
        p.line([(x, 7), (x, 60)], '#ecc48d', .55)
    for y in np.arange(9, 60, 2.6):
        p.line([(13.6, y), (17.4, y)], '#ecc48d', .42)
    # front edges of the box
    slab(p, rect(-30, -1, -26, 81), STONE, step=1.)
    slab(p, rect(26, -1, 30, 81), STONE2, step=1.)
    for x in (-28, 28):
        for y in np.arange(3, 78, 9.):
            p.poly(pointed(x - 1.0, x + 1.0, y, y + 7), '#9a7436', .8)
    slab(p, rect(-31, -4, 31, 0), STONE2, step=1.)


@functools.lru_cache(None)
def shaft():
    return Art(-33, -6, 33, 82, 14, shaft_paint, grain=.05, seed=5)


def panel_paint(p, inside=True):
    """The front of the shaft, seen from inside or outside. 0..26 wide."""
    slab(p, rect(0, 0, 26, 80), p.shade(0, 0, 26, 0, [(0, '#c89352'), (1, '#e2b577')]) if inside else STONE, off=(-.9, -.7), step=1.)
    if inside:
        tape(p, 24, 70, 6, 3.4, 0)
        tape(p, 24, 12, 6, 3.4, 0)
        words(p, 'THIS SIDE IN', 12.5, 42, 3.0, '#7a4e28', turn=90, family='Patrick Hand')
    else:
        panels(p, 0, 26, 0, 80)


def panels(p, x0, x1, y0, y1):
    """Gothic stone panels in marker."""
    n = max(1, round((x1 - x0) / 5.2))
    w = (x1 - x0) / n
    for k in range(n):
        for y in np.arange(y0 + 1.5, y1 - 8, 13.):
            p.poly(pointed(x0 + k * w + .8, x0 + (k + 1) * w - .8, y, y + 11.4), '#dcbb7e', edge='#9a7436', ew=.18)
            p.poly(pointed(x0 + k * w + 1.8, x0 + (k + 1) * w - 1.8, y + 1.2, y + 9.4), '#8a6428', .55)
        p.line([(x0 + k * w, y0), (x0 + k * w, y1)], '#a9803e', .3)


@functools.lru_cache(None)
def door():
    return Art(-1.5, -1.5, 27, 81, 10, panel_paint, grain=.05, seed=6)


# --- pendulum and coins -------------------------------------------------------------------------
SHELF = -9.0


def pendulum_paint(p):
    """Pivot at 0,0. A steel rod, the shelf for the coins, and a bob made from a paper roll."""
    p.box(-1.7, -2.6, 1.7, .8, '#8a93a8', edge='#4a5468', ew=.16, r=.4)
    p.box(-.62, -BOB - 9, .62, -1, p.shade(-.62, 0, .62, 0, [(0, '#d6deea'), (.4, '#aab6c8'), (1, '#5c6880')]), edge='#3d4860', ew=.12)
    p.poly([(-5.6, SHELF), (5.6, SHELF), (5.0, SHELF - 1.1), (-5.0, SHELF - 1.1)], GOLD_, edge='#8a5208', ew=.16)       # shelf
    p.disc(0, SHELF, 5.6, '#ffd768', edge='#8a5208', ew=.16, squash=.16)
    p.poly([(-3.0, SHELF - 1.1), (3.0, SHELF - 1.1), (.8, SHELF - 4), (-.8, SHELF - 4)], '#d99a1c', edge='#8a5208', ew=.14)
    x, a, b = 6.4, -BOB + 7.6, -BOB - 7.6
    g = p.shade(-x, 0, x, 0, [(0, '#b5452c'), (.22, '#f5876a'), (.5, RED), (.8, '#b03522'), (1, '#74200f')])
    low = [(x * math.cos(u), b + x * .24 * math.sin(u)) for u in np.linspace(math.pi, 2 * math.pi, 26)]
    p.poly(low + [(x, a), (-x, a)], g, edge='#5a1608', ew=.18)
    for y in (a - 2.2, b + 2.2):
        q = [(x * math.cos(u), y + x * .24 * math.sin(u)) for u in np.linspace(math.pi, 2 * math.pi, 26)]
        p.line(q, YEL, 1.0)
    p.disc(0, a, x, '#f7a189', edge='#5a1608', ew=.18, squash=.24)
    p.disc(0, a, x * .72, '#8f2a18', squash=.24)
    p.disc(0, a, 1.1, '#5c6880', squash=.3)
    p.box(-1.3, b - 3.6, 1.3, b - 1.3, GOLD_, edge='#8a5208', ew=.14, r=.3)


@functools.lru_cache(None)
def pendulum():
    return Art(-8, -48, 8, 2, 26, pendulum_paint, grain=.03, seed=8)


COPPER = ['#f6bd8c', '#d8834c', '#a8552a', '#6d3014']


def stack(p, x, y, n, r=2.5, tilt=.24, thick=.62, turn=0., seed=2):
    """Old pennies lying on top of each other."""
    q = np.random.default_rng(seed)
    with p.at(x, y, turn):
        for k in range(n):
            dx = (q.random() - .5) * .5
            y0 = k * thick
            side = [(dx + r * math.cos(u), y0 + r * tilt * math.sin(u)) for u in np.linspace(math.pi, 2 * math.pi, 18)]
            tone = COPPER[1] if k % 3 else '#c87038'
            p.poly(side + [(a, b + thick) for a, b in side[::-1]], p.shade(-r, 0, r, 0, [(0, COPPER[2]), (.3, COPPER[0]), (.6, tone), (1, COPPER[3])]), edge='#4a1e08', ew=.10)
            p.disc(dx, y0 + thick, r, p.shade(-r, y0 + r, r, y0 - r, [(0, COPPER[0]), (1, tone)]), edge='#4a1e08', ew=.10, squash=tilt)
            p.disc(dx, y0 + thick, r * .78, None, edge=COPPER[2], ew=.12, squash=tilt)


def penny_paint(p):
    """The back of a pre-decimal penny: a seated figure with a trident, simplified. Radius 10."""
    for k in range(14):
        p.disc(.02 * k, -.02 * k, 10 - k * .05, mix_hex('#7a3816', '#c8733a', k / 13))
    g = p.shade(-8, 8, 8, -8, [(0, '#f3b27c'), (.35, '#d9834a'), (.7, '#b8602c'), (1, '#8c4119')])
    p.disc(0, 0, 9.3, g, edge='#6d3014', ew=.12)
    for k in range(96):
        p.disc(*polar(9.0, k * 3.75), .15, '#f8c696')
    p.disc(0, 0, 8.6, None, edge='#8c4119', ew=.10)
    text = 'ONE PENNY'
    for k, ch in enumerate(text):
        a = -66 + 132 * k / (len(text) - 1)
        for d, tone in ((.10, '#6d3014'), (0, '#f7c08e')):
            x, y = polar(6.95, a)
            with p.at(x + d, y - d, -a):
                words(p, ch, 0, 0, 2.0, tone, family='Abril Fatface')
    p.line([(-6.9, -4.9), (6.9, -4.9)], '#6d3014', .28)
    p.line([(-6.9, -4.75), (6.9, -4.75)], '#f7c08e', .16)
    words(p, '1862', 0, -7.6, 1.9, '#5a2408', family='Abril Fatface')
    for d, tone, light in ((.20, '#6d3014', None), (0, '#cf7a40', '#f9cda2')):             # relief: shadow first, then the figure
        with p.at(d, -d):
            p.disc(3.2, -2.1, 2.5, tone, edge=light, ew=.18)                               # shield
            if light:
                p.line([(3.2, -4.5), (3.2, .3)], '#8c4119', .4)
                p.line([(.8, -2.1), (5.6, -2.1)], '#8c4119', .4)
            p.poly(curve([(-1.5, 2.2), (.6, 2.3), (1.5, .2), (1.2, -1.6), (2.0, -4.6), (-4.0, -4.6), (-3.2, -2.4), (-1.6, -1.2)], 8), tone, edge=light, ew=.16)
            p.disc(-.3, 3.5, 1.05, tone, edge=light, ew=.14)
            p.poly(curve([(-1.5, 3.8), (-.6, 5.3), (1.3, 5.0), (.9, 3.9), (-.2, 4.3)], 6), tone, edge=light, ew=.12)       # helmet
            p.line([(-1.1, 1.6), (-3.0, .8), (-4.3, 1.7)], tone, .75)
            p.line([(-4.4, -4.6), (-4.4, 4.0)], tone if not light else light, .34)
            for s in (-1, 0, 1):
                p.line([(-4.4 + .8 * s, 4.0 + .3 * (s == 0)), (-4.4 + .8 * s, 5.4 + .4 * (s == 0))], tone if not light else light, .3)
            p.line([(-5.2, 4.0), (-3.6, 4.0)], tone if not light else light, .3)
            p.line([(1.0, 1.6), (2.4, .8)], tone, .75)
    p.poly(curve([(-8.4, 2.8), (-6.2, 6.4), (-2.4, 8.4), (-5.6, 5.2)], 8), '#fff', .20)


@functools.lru_cache(None)
def penny():
    return Art(-10.4, -10.4, 10.4, 10.4, 38, penny_paint, grain=.05, seed=9)


SKIN, SKIN2, SLEEVE = '#a8663d', '#7c4526', BLUE


def hand_paint(pose):
    """A child's hand cut from paper, the arm to the right. pinch: fingertips meet at 0,0. point: the finger ends at 0,0. grip: closed around something at 0,0."""
    if pose == 'pinch':
        bones = [([(17, -1), (12, 5.4), (4.6, 4.0), (.4, .8)], 4.4), ([(17, -4), (10.5, -4.6), (4.4, -3.4), (.6, -1.0)], 4.6),
                 ([(19, 1), (14.6, 8.6), (8.2, 9.4), (5.6, 7.6)], 4.2), ([(21, 1), (18, 10.4), (12.4, 12.2), (9.8, 10.8)], 4.0), ([(24, 0), (22, 10.8), (18, 12.6)], 3.8)]
        palm = curve([(12, -6), (20, -7.6), (30, -6), (31, 6), (24, 9), (15, 6)], 8)
    elif pose == 'point':
        bones = [([(20, 2), (11, 2.2), (0.9, 0)], 4.6), ([(19, -3), (12.6, -5.8), (9.4, -2.8)], 4.6), ([(22, -4), (14.6, -6.2), (13.6, -1.6)], 4.4), ([(24, 5), (17, 8.4), (11.5, 6.6)], 4.6), ([(26, -5), (20, -7.6), (17.6, -3)], 4.0)]
        palm = curve([(13, -4.6), (20, -7), (30, -6), (31, 6), (24, 7), (15, 5)], 8)
    else:
        bones = [([(12, 6), (3, 7.4), (-4.4, 5.4), (-4.6, 2.6)], 4.4), ([(12, 2), (3, 3.2), (-5.2, 1.4), (-5.2, -1.2)], 4.4), ([(12, -2), (3, -1.0), (-4.8, -2.8), (-4.4, -5.2)], 4.4),
                 ([(12, -5), (4, -5.0), (-3.4, -6.6), (-2.6, -8.6)], 4.2), ([(16, 6), (8, 10.2), (1.4, 10.0)], 4.6)]
        palm = curve([(4, -8), (18, -8.4), (30, -6), (31, 6), (22, 9.6), (6, 9)], 8)

    def paint(p):
        arm = [(28, -6.4), (62, -8.4), (62, 9.4), (28, 6.4)]
        sleeve = [(36, -8.6), (64, -11), (64, 12), (36, 8.8)]
        for shapes in (0, 1):
            tone = WHITE_ if not shapes else SKIN
            grow = 1.7 if not shapes else 0
            p.poly(arm, tone, edge=tone, ew=max(.1, grow))
            p.poly(palm, tone, edge=tone, ew=max(.1, grow))
            for q, w in bones:
                p.line(curve(q, 8, False), tone, w + grow)
        for q, w in bones[:-1] if pose != 'point' else bones[1:-1]:                      # creases
            r = curve(q, 8, False)
            p.line([(a + .1, b - w * .5) for a, b in r[4:]], SKIN2, .30, .8)
        for q, w in bones[:2]:
            a, b = q[-1]
            p.disc(a + .2, b + .3, w * .26, '#e3b08c', .9)
        p.poly(sleeve, WHITE_, edge=WHITE_, ew=1.6)
        p.poly(sleeve, SLEEVE)
        with p.clip(sleeve):
            for x in np.arange(40, 66, 5.2):
                p.line([(x, -14), (x + .6, 14)], WHITE_, 1.5)
        p.poly([(35.4, -9.2), (39, -9.6), (39, 9.8), (35.4, 9.4)], YEL, edge='#c78a10', ew=.16)
    return paint


@functools.lru_cache(None)
def hand(pose):
    return Art(-9, -14, 63, 16, 17, hand_paint(pose), grain=.04, seed=12)


@functools.lru_cache(None)
def dark(kind, pose=None):
    return soft({'top': top, 'shaft': shaft, 'pendulum': pendulum, 'penny': penny, 'dial': dial}[kind]() if pose is None else hand(pose), 1.1 if kind != 'penny' else .8)


# --- the room -------------------------------------------------------------------------------------
@functools.lru_cache(None)
def room():
    """A sheet of yellow paper that rolls down the wall and over the table, with sun from a window."""
    def paint(p):
        p.box(-130, -90, 130, 260, p.shade(0, 220, 0, -80, [(0, '#ffd95e'), (.42, '#ffc93e'), (.60, '#ffbe2a'), (.66, '#fdb21c'), (.75, '#ffc63a'), (1, '#ffd35a')]))
        for x in (-104, -52, 18, 70):                                                     # window light on the wall
            for y in (60, 122):
                p.poly([(x, y), (x + 40, y + 13), (x + 40, y + 66), (x, y + 53)], '#fff3b8', .50)
        for x in (-120, -58, 4, 66):
            p.poly([(x, -60), (x + 44, -60), (x + 74, -14), (x + 30, -14)], '#fff3b8', .42)
    a = Art(-130, -90, 130, 260, 5, paint, grain=.012, seed=1)
    a.levels = Art._pyramid(cv2.GaussianBlur(a.levels[0], (0, 0), 4))
    return a


@functools.lru_cache(None)
def far():
    """Tools behind the model, out of focus."""
    def paint(p):
        for x, h, tone in ((-66, 40, BLUE), (62, 46, RED)):                               # jars with brushes
            for k, (dx, l, t2) in enumerate(((-7, 34, '#e8503a'), (-2, 42, '#3a8f5c'), (3, 30, '#2f6fde'), (8, 38, '#7a4e28'))):
                p.line([(x + dx * .7, h * .6), (x + dx * 1.5, h * .6 + l)], '#c98d4a', 2.2)
                p.line([(x + dx * 1.5, h * .6 + l), (x + dx * 1.62, h * .6 + l + 7)], t2, 3.6)
            p.box(x - 13, -2, x + 13, h, p.shade(x - 13, 0, x + 13, 0, [(0, mix_hex(tone, '#ffffff', .4)), (.5, tone), (1, mix_hex(tone, '#000000', .35))]), r=2)
        for k in range(8):
            p.disc(-40, 4 + k * .8, 17, mix_hex('#7a4e28', '#e9c48d', k / 7), squash=.34)
        p.disc(-40, 10, 8, '#6b4320', squash=.34)
    a = Art(-90, -8, 90, 100, 5, paint)
    a.levels = Art._pyramid(cv2.GaussianBlur(a.levels[0], (0, 0), 9))
    return a


def palace_paint(p):
    """The long building next to the tower, one strip of card on each side."""
    r = np.random.default_rng(3)
    for s in (-1, 1):
        x0, x1 = (-86, -30) if s < 0 else (30, 86)
        slab(p, rect(x0, 0, x1, 26), p.shade(0, 26, 0, 0, [(0, '#f3dba6'), (1, '#d8b06a')]), step=1.)
        for x in np.arange(x0 + 3, x1 - 2, 6.2):
            for y in (3, 14):
                p.poly(pointed(x - 1.5, x + 1.5, y, y + 8.6), '#8d6630', edge='#b98f4c', ew=.3)
            p.box(x + 2.6, 0, x + 3.6, 28, '#c79c58', edge='#9a7436', ew=.1)
            p.poly([(x + 2.4, 28), (x + 3.8, 28), (x + 3.1, 32)], '#e9c98e', edge='#9a7436', ew=.1)
        for k in range(3):
            x = x0 + 12 + 17 * k
            slab(p, rect(x - 3, 26, x + 3, 36 + 3 * r.random()), STONE, off=(.6, -.5), step=.9)
            p.poly([(x - 3.6, 36), (x + 3.6, 36), (x, 45)], SLATE, edge='#22304c', ew=.16)


@functools.lru_cache(None)
def palace():
    return Art(-90, -3, 90, 48, 10, palace_paint, grain=.05, seed=13)


def bus_paint(p):
    """A red double-decker, 26 long."""
    body = [(0, 1.8), (26.2, 1.8), (26.2, 12.6)] + [(24.2 + 2 * math.cos(u), 13.4 + 2 * math.sin(u)) for u in np.linspace(0, math.pi / 2, 6)] + [(1.6 + 1.6 * math.cos(u), 13.8 + 1.6 * math.sin(u)) for u in np.linspace(math.pi / 2, math.pi, 6)]
    paper(p, body, p.shade(0, 15, 0, 1, [(0, '#f4614a'), (1, '#cf3520')]), .55)
    for y0, y1 in ((9.3, 13.4), (3.9, 7.7)):
        for k in range(6):
            p.box(1.6 + k * 3.7, y0, 4.7 + k * 3.7, y1, '#cfeaf6', edge='#7a1a0c', ew=.14, r=.4)
            p.poly([(2.0 + k * 3.7, y0 + .2), (3.0 + k * 3.7, y0 + .2), (4.1 + k * 3.7, y1 - .2), (3.1 + k * 3.7, y1 - .2)], '#fff', .55)
    p.box(.2, 8.0, 26, 8.9, CREAM)
    p.box(23.6, 2.2, 25.8, 7.7, '#cfeaf6', edge='#7a1a0c', ew=.14, r=.3)
    for x in (5.2, 20.4):
        p.disc(x, 1.7, 2.2, WHITE_)
        p.disc(x, 1.7, 1.8, '#2b2320')
        pin(p, x, 1.7, .66)


@functools.lru_cache(None)
def bus():
    return Art(-1.5, -1.4, 28, 17, 18, bus_paint, grain=.03, seed=14)


def street(f, front=True):
    """Road, people and river in front of the tower: always something going on down there."""
    t = beat(f.t)
    with f.world() as p:
        p.poly(rect(-140, -16, 140, -3), p.shade(0, -3, 0, -16, [(0, '#8a93a8'), (1, '#6f7890')]))
        p.line([(-140, -3), (140, -3)], '#f7ecc8', .7)
        for x in np.arange(-136, 140, 9):
            p.line([(x, -9.4), (x + 4.6, -9.4)], '#fff', .7)
    with f.world() as p:
        for n, (x0, v, tone, legs) in enumerate(((-44, 5, BLUE, '#22304c'), (44, -4.4, '#3a8f5c', '#5a3516'), (-20, -3.6, '#f4b324', '#22304c'), (66, -5.4, '#b05a9c', '#2b2320'))):
            person(p, (x0 + v * t * .8 + 75) % 150 - 75, -3.4, 10.5, tone, legs, t * 7 + n * 2, face=1 if v > 0 else -1)
    x = -86 + (t * 17 + 57) % 190
    f.art(soft_bus(), x + 1.4, -14.2, dark_turn(t), a=.40)
    f.art(bus(), x, -13.4 + .25 * (int(t * 12) % 2), dark_turn(t))
    with f.world() as p:
        p.poly(rect(-140, -19.4, 140, -16), '#e9c48d', edge='#9a6a34', ew=.2)                  # the embankment
        for x in np.arange(-138, 140, 1.9):
            p.line([(x, -19.2), (x + .95, -16.2)], FLUTE, .2, .8)
        for row, tone in enumerate(('#2b62c8', '#3d7ce6', '#5f9bf2', '#8fbcf8')):               # paper waves
            y = -21.4 - 7.2 * row
            shift = (1 if row % 2 else -1) * (.9 * math.sin(t * 2.2 + row)) + row * 3
            pts = [(-140, -90)] + [(x + shift, y + 1.5 * abs(math.sin(x * .28))) for x in np.arange(-140, 141, 1.4)] + [(140, -90)]
            p.poly([(a, b - .9) for a, b in pts], '#143a80', .35)
            p.poly(pts, tone)
            p.line(pts[1:-1], '#e6f1ff', .5)
            if row == 1:
                boat(p, 60 - (t * 5) % 150, y - 1 + .5 * math.sin(t * 3), 2.4 * math.sin(t * 2.4))


@functools.lru_cache(None)
def soft_bus():
    return soft(bus(), .5)


def dark_turn(t):
    return .5 * math.sin(t * 9)


def boat(p, x, y, turn):
    with p.at(x, y, turn):
        paper(p, [(-9, 0), (9, 0), (12, 4.2), (-11, 4.2)], RED, .45)
        paper(p, rect(-6, 4.6, 4.6, 8.4), CREAM, .35)
        for k in range(3):
            p.box(-5 + k * 3.2, 5.6, -3 + k * 3.2, 7.4, PRUSS, r=.3)
        p.line([(6.6, 4.6), (6.6, 12)], '#7a4e28', .5)
        p.poly([(6.8, 12), (6.8, 9.2), (11.4, 10.6)], YEL)


def person(p, x, y, h, top_='#2f6fde', legs='#22304c', phase=0., face=1, lean=0., arms=None, walk=1., skin='#c98a5e', cap=None, border=.045):
    """A jointed paper doll. arms: (near, far) in degrees, 0 forward, -90 down."""
    s = math.sin(phase) * walk
    arms = arms or (-90 + 34 * s, -90 - 34 * s)
    with p.at(x, y, lean, h, sx=h * face):
        hip, neck = (0, .46), (0, .78)
        ray = lambda q, deg, n: (q[0] + n * math.cos(math.radians(deg)), q[1] + n * math.sin(math.radians(deg)))
        limbs = []
        for sign, dim in ((-1, .72), (1, 1.)):
            foot = (.15 * s * sign + .02, .02 + .05 * max(0, s * sign * .6))
            limbs.append(([hip, foot], .115, legs, dim))
        def arm(deg, dim):
            q = ray((0, .73), deg, .17)
            return ([(0, .73), q, ray(q, deg + 14, .16)], .078, top_, dim)
        body = [(-.115, .46), (.115, .46), (.10, .78), (-.10, .78)]
        for border_ in (1, 0):
            g = 2 * border * border_
            tone = lambda c, dim: WHITE_ if border_ else mix_hex('#000000', c, dim)
            for q, w, c, dim in [arm(arms[1], .74)] + limbs:
                p.line(q, tone(c, dim), w + g)
            p.poly(body, tone(top_, 1), edge=tone(top_, 1), ew=max(.02, g))
            p.disc(0, .895, .098 + g / 2, tone(skin, 1))
            if not border_:
                p.poly(curve([(-.10, .90), (-.06, .99), (.05, .995), (.098, .93), (0, .945)], 5), cap or '#3a2010')
                if cap:
                    p.line([(.02, .935), (.16, .93)], cap, .035)
            q, w, c, dim = arm(arms[0], 1.)
            p.line(q, tone(c, dim), w + g)
            if not border_:
                p.disc(*q[-1], .042, skin)
                p.disc(0, .73, .022, GOLD_)
                p.disc(0, .47, .022, GOLD_)


# --- clockwork in the shaft ------------------------------------------------------------------------
def gear_pts(r, n, turn, tooth=None, missing=()):
    d = tooth or 2.2 * r / n * 1.5
    out = []
    for k in range(n):
        a = 2 * math.pi * (k + turn) / n
        w = 2 * math.pi / n
        if k in missing:
            out += [((r - d * .5) * math.cos(a + w * q), (r - d * .5) * math.sin(a + w * q)) for q in (-.5, -.2, .2, .5)]
            continue
        for q, rr in ((-.5, r - d * .5), (-.27, r - d * .5), (-.15, r + d * .5), (.15, r + d * .5), (.27, r - d * .5)):
            out.append((rr * math.cos(a + w * q), rr * math.sin(a + w * q)))
    return out


def gear(p, x, y, r, n, turn, tone=GOLD_, spokes=5, missing=(), edge='#8a5208'):
    """A wheel cut from card and covered in foil paper."""
    pts = gear_pts(r, n, turn, missing=missing)
    ew = max(.10, r * .022)
    p.poly([(x + a + r * .07, y + b - r * .10) for a, b in pts], '#3a1a08', .35)
    p.poly([(x + a + r * .03, y + b - r * .045) for a, b in pts], mix_hex(tone, '#3a1a08', .45))
    p.poly([(x + a, y + b) for a, b in pts], p.shade(x - r, y + r, x + r, y - r, [(0, mix_hex(tone, '#ffffff', .45)), (.5, tone), (1, mix_hex(tone, '#5a2a08', .35))]), edge=edge, ew=ew)
    p.disc(x, y, r * .80, None, edge=edge, ew=ew * .8, a=.7)
    base = 2 * math.pi * turn / n
    for k in range(spokes):                                                                       # holes between the spokes
        a0, a1 = base + 2 * math.pi * (k + .13) / spokes, base + 2 * math.pi * (k + .87) / spokes
        q = [(x + r * .70 * math.cos(a), y + r * .70 * math.sin(a)) for a in np.linspace(a0, a1, 9)] + [(x + r * .26 * math.cos(a), y + r * .26 * math.sin(a)) for a in np.linspace(a1 - .12, a0 + .12, 5)]
        p.poly(q, '#5a3516', .92, edge=edge, ew=ew)
    p.disc(x, y, r * .20, mix_hex(tone, '#ffffff', .2), edge=edge, ew=ew)
    pin(p, x, y, r * .12)


def swing(t, wide=9., period=4., at=0.):
    """The pendulum's angle; the steps of the hand-moved model are kept small."""
    return wide * math.cos(2 * math.pi * (beat(t, 24) - at) / period)


def works(p, t):
    """The clockwork between dial and pendulum, small."""
    p.box(-15, 73.4, 15, 75.6, '#3a8f5c', edge='#1d5534', ew=.2)
    p.box(-15, 65.0, -13, 75, '#3a8f5c', edge='#1d5534', ew=.2)
    p.box(13, 65.0, 15, 75, '#3a8f5c', edge='#1d5534', ew=.2)


def model(f, coins=5, ang=None, minutes=596., open_=1., lit=0.):
    """The whole tower on its table."""
    t = f.t
    ang = swing(t) if ang is None else ang
    lay(f, shaft(), dark('shaft'), drop=(4, -1.5), dark=.40)
    with f.world() as p:
        tt = beat(t)
        works(p, tt)
        gear(p, -8.2, 70.5, 5.2, 18, tt * 1.2, GOLD_)
        gear(p, 1.6, 71.6, 4.4, 15, -tt * 1.2 + .1, '#e9a03a')
        gear(p, 9.2, 70.6, 3.4, 12, tt * 1.2, GOLD_)
    f.art(dark('pendulum'), 1.8, PIVOT - 8 - 1.6, ang, a=.45)
    f.art(pendulum(), 0, PIVOT - 8, ang)
    r = math.radians(ang)
    sx, sy = -(SHELF + .1) * math.sin(r), PIVOT - 8 + (SHELF + .1) * math.cos(r)
    with f.world() as p:
        stack(p, sx - 2.4 * math.cos(r), sy - 2.4 * math.sin(r), coins, 2.3, turn=ang)
    lay(f, top(), dark('top'), drop=(4.5, -3), dark=.38)
    f.art(dial(), 0, DIAL)
    with f.world() as p:
        hands(p, minutes)


def hero(f, z=8., cy=PIVOT, cx=0.):
    f.view(cx, cy, z)
    f.art(room(), cx * .55, (cy - PIVOT) * .5)
    f.art(far(), cx * .3, 0, a=.9)
    lay(f, palace(), palace_dark(), 0, -2, drop=(3, -1))


@functools.lru_cache(None)
def palace_dark():
    return soft(palace(), 1.4)


def door_open(f):
    """The front of the shaft, swung out to the left on tape hinges."""
    with f.world() as p:
        p.poly([(-30, 0), (-52, -6), (-58, -3), (-34, 4)], '#8a5208', .28)
    quad(f, door(), [(-48.5, 86), (-29.6, 80.6), (-29.6, -.6), (-48.5, -6)])


def hang(f, text, x, y, size, tone, k=1., n=0):
    """Letters cut from paper, on threads. Screen pixels."""
    s, t = f.s, beat(f.t)
    c = s.c
    s.font(size, 'Alfa Slab One')
    widths = [c.text_extents(ch)[4] for ch in text]
    left = x - sum(widths) / 2
    for i, (ch, w) in enumerate(zip(text, widths)):
        turn = 3.4 * math.sin(t * 2.3 + i * 1.7 + n) + (-2, 3, -1, 2)[i % 4]
        cx, cy = left + w / 2, y + (0, 9, -6, 5)[i % 4] - (1 - k) * 700
        s.dashed(cx, -20, cx, cy - size * .6, .8, 2.4, (1, 0), (1, 1, .94))
        c.save()
        c.translate(cx, cy - size * .7)
        c.rotate(math.radians(turn))
        for dx, dy, grow, tone_, a in ((9, 13, .16, '#7a4a08', .38), (0, 0, .17, WHITE_, 1), (0, 0, 0, tone, 1)):
            c.move_to(-w / 2 + dx, size * .7 + dy)
            c.text_path(ch)
            c.set_source_rgba(*col(tone_, a))
            c.set_line_join(C.LINE_JOIN_ROUND)
            if grow:
                c.set_line_width(size * grow)
                c.stroke_preserve()
            c.fill()
        c.restore()
        left += w


def pinch(f, x, y, turn=0., scale=1., coin=True, coin_turn=0., coin_scale=1.):
    """The hand that holds the penny by its edge; x, y is the coin's centre."""
    r = 10 * coin_scale
    if coin:
        f.art(dark('penny'), x + 2.6, y - 3.2, coin_turn, coin_scale, .40)
    f.art(dark('hand', 'pinch'), x + r * .86 + 2.6, y - 3, turn, scale, .34)
    if coin:
        f.art(penny(), x, y, coin_turn, coin_scale)
    f.art(hand('pinch'), x + r * .86, y, turn, scale)


def opening(f, k=0., coins=5, away=0.):
    """First and last picture: the hand holds a penny next to the open clock. away: 1 = still on the shelf."""
    t = beat(f.t)
    hero(f, 8. * (1 + .035 * k), PIVOT + 1.5 * k)
    model(f, coins)
    door_open(f)
    street(f)
    x, y = 41.5 + 1.0 * math.sin(t * 1.9), 61 + 1.2 * math.sin(t * 2.6)
    pinch(f, mix(x, 4, away), mix(y, 63, away), -9 + 1.5 * math.sin(t * 2.1), .92, coin_turn=6 * math.sin(t * 1.4), coin_scale=mix(COIN, .5, away))


def slogan(f, k=1.):
    hang(f, 'BIG', 192, 250, 150, RED, k)
    hang(f, 'BEN', 872, 250, 146, RED, k, n=2)
    hang(f, 'IS', 150, 420, 138, PRUSS, k, n=1)
    hang(f, 'LATE', 908, 408, 90, PRUSS, k, n=3)


# --- signs --------------------------------------------------------------------------------------------
def label(f, text, x, y, size=58, turn=-2., k=1., tone='#1d46b4', back='#fdf5dc'):
    """Marker on a strip of tape, in screen pixels."""
    if f.clean or k <= 0:
        return
    s = f.s
    c = s.c
    s.font(size, 'Permanent Marker')
    w = c.text_extents(text)[4]
    c.save()
    c.translate(x, y)
    c.rotate(math.radians(turn))
    q = .7 + .3 * eo(k)
    c.scale(q, q)
    a, b, h = -w / 2 - size * .4, w / 2 + size * .4, size * 1.34
    n = 6
    edge = [(b + (6 if j % 2 else -4), -h * .72 + h * j / n) for j in range(n + 1)] + [(a + (6 if j % 2 else -4), h * .28 - h * j / n) for j in range(n + 1)]
    for d, tone_, al in ((7, '#4a2408', .30), (0, back, .97)):
        c.new_path()
        for u, v in edge:
            c.line_to(u + d * .7, v + d)
        c.close_path()
        c.set_source_rgba(*col(tone_, al * min(1, k * 2)))
        c.fill()
    c.move_to(-w / 2, size * .02)
    c.set_source_rgba(*col(tone, min(1, k * 2)))
    c.show_text(text)
    c.restore()


def brush(c, pts, w, tone, k=1., a=.95):
    """A stroke of thick red paint, drawn from one end to the other."""
    (x0, y0), (x1, y1) = pts
    for n, (d, u) in enumerate(((-.36, .97), (-.18, 1.), (0, .99), (.18, 1.), (.36, .95))):
        nx, ny = -(y1 - y0), x1 - x0
        q = math.hypot(nx, ny)
        nx, ny = nx / q * d * w, ny / q * d * w
        c.move_to(x0 + nx, y0 + ny)
        c.line_to(mix(x0, x1, k * u) + nx, mix(y0, y1, k * u) + ny)
        c.set_line_cap(C.LINE_CAP_ROUND)
        c.set_line_width(w * .30)
        c.set_source_rgba(*col(mix_hex(tone, '#ffffff', .12 if n == 1 else 0), a))
        c.stroke()


def answer(f, i, n, wrong=None, x=205, y=300, right=False):
    """The sign that swings down with every answer, and the red cross over it."""
    if f.clean:
        return
    k, t = f.k(i, -.05, .45), beat(f.t)
    if k <= 0:
        return
    c = f.s.c
    c.save()
    c.translate(x, -60 - (1 - k) * 420)
    c.rotate(math.radians(3.2 * math.sin(t * 3.1) + 14 * (1 - k) - 2))
    top_ = y - 60
    for dx in (-92, 92):
        c.move_to(dx * .3, -80)
        c.line_to(dx, top_ - 78)
        c.set_source_rgba(*col('#8a5208'))
        c.set_line_width(5)
        c.stroke()
    for d, tone, a in ((13, '#5a3008', .34), (0, KDARK, 1), (-7, KRAFT, 1)):
        c.rectangle(-150 + d * .7, top_ - 80 + d, 300, 260)
        c.set_source_rgba(*col(tone, a))
        c.fill()
    c.rectangle(-134, top_ - 64, 268, 214)
    c.set_source_rgba(*col('#fffaf0'))
    c.fill()
    for text, size, yy, tone in (('ANSWER', 50, top_ - 14, PRUSS), (str(n), 168, top_ + 130, RED if not right else '#2f8f4e')):
        c.select_font_face('Alfa Slab One')
        c.set_font_size(size)
        c.move_to(-c.text_extents(text)[4] / 2, yy)
        c.set_source_rgba(*col(tone))
        c.show_text(text)
    if wrong is not None:
        u = f.since(*wrong)
        if u > 0:
            if right:
                brush(c, ((-96, top_ + 60), (-30, top_ + 126)), 44, '#2f8f4e', cl(u / .10))
                if u > .1:
                    brush(c, ((-30, top_ + 126), (118, top_ - 60)), 44, '#2f8f4e', cl((u - .1) / .14))
            else:
                brush(c, ((-122, top_ - 66), (122, top_ + 158)), 46, '#d42f1c', cl(u / .13))
                if u > .16:
                    brush(c, ((122, top_ - 66), (-122, top_ + 158)), 46, '#d42f1c', cl((u - .16) / .13))
    c.restore()


# --- skies and sheets ----------------------------------------------------------------------------------------
@functools.lru_cache(None)
def sheet_of(a, b, light='#ffffff', k=.16, seed=1):
    """Coloured craft paper filling the screen, with sun from the upper left and fine fibres."""
    y, x = np.mgrid[0:1:H * 1j, 0:1:W * 1j].astype(np.float32)
    u, v = np.array(col(a)[:3], np.float32), np.array(col(b)[:3], np.float32)
    img = u + (v - u) * y[..., None]
    r = np.random.default_rng(seed)
    n = sum(cv2.resize(r.normal(size=(H // q, W // q)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * g for q, g in ((2, .012), (6, .010), (60, .012)))
    beam = np.clip(1 - abs((x - .25 + y * .32) / .42), 0, 1) * np.clip(1.1 - y, 0, 1)
    img = (img + n[..., None]) * (1 - .22 * np.clip(np.hypot(x - .4, y - .4) - .35, 0, 1))[..., None]
    img = img + np.array(col(light)[:3], np.float32) * (beam * k)[..., None]
    return (np.clip(img, 0, 1) * 255).astype(np.uint8)[:, :, ::-1].copy()


def plate(f, *args, **more):
    f._bake()
    f.img = sheet_of(*args, **more).copy()


def paper_cloud(p, x, y, s, tone='#ffffff', string=60):
    q = curve([(-10, 0), (-9, 4), (-5, 4.4), (-3.4, 8), (2, 8.4), (4, 5.6), (8, 5.4), (10, 2), (9, 0)], 7)
    p.line([(x, y + 6 * s), (x, y + string)], '#ffffff', .22, .7)
    with p.at(x + 1.3, y - 1.6, 0, s):
        p.poly(q, '#123a7a', .20)
    with p.at(x, y, 0, s):
        p.poly(q, tone)
        p.line(q[2:34], '#ffffff', .3)
        for k in range(3):
            p.line([(-6 + k * 3.4, 1.4 + k * .5), (-1 + k * 3.2, 1.4 + k * .5)], '#c9dcf0', .28)


@functools.lru_cache(None)
def front():
    """The closed front below the dial."""
    def paint(p):
        slab(p, rect(-30, -14, 30, 80.4), p.shade(-30, 0, 30, 0, [(0, '#f8e6b8'), (.55, STONE), (1, '#dcbc80')]), step=1.)
        panels(p, -24.5, 24.5, -4, 76)
        p.box(-26, 75.6, 26, 78.4, STONE2, edge='#8a6428', ew=.16)
        for x in np.arange(-24.5, 25, 3.5):
            p.poly([(x - .9, 75.8), (x + .9, 75.8), (x, 78)], GOLD_, edge='#8a5208', ew=.1)
        for x in (-28, 28):
            p.poly(rect(x - 1.7, -14, x + 1.7, 80), STONE2, .75, edge='#9a7436', ew=.14)
            for y in np.arange(-14, 78, 6.):
                p.poly(pointed(x - .9, x + .9, y, y + 4.6), '#8a6428', .8)
    return Art(-33, -16, 33, 82, 20, paint, grain=.05, seed=15)


@functools.lru_cache(None)
def top_fine():
    return Art(-34, 76, 34, 146, 24, top_paint, grain=.05, seed=4)


@functools.lru_cache(None)
def mirror(pose, shadow=False):
    a = dark('hand', pose) if shadow else hand(pose)
    twin = object.__new__(Art)
    twin.box, twin.ppf = (-a.box[2], a.box[1], -a.box[0], a.box[3]), a.ppf
    twin.levels = [v[:, ::-1].copy() for v in a.levels]
    return twin


def face(f, minutes, red=None, night=0., orbit=None):
    """The dial close up on its tower, under a paper sky."""
    t = beat(f.t)
    if True:
        plate(f, '#7cc4f4', '#bfe4fa', k=.25)
        if night > 0:
            f.veil('#141c4a', .86 * night)
        with f.world() as p:
            for n, (x, y, s_) in enumerate(((-46, 120, 1.3), (44, 98, 1.5), (-50, 74, 1.1), (48, 140, 1.))):
                paper_cloud(p, x + 1.4 * math.sin(t * .8 + n), y, s_, mix_hex('#ffffff', '#6f7fb8', night))
            if night > .2:
                for n in range(26):
                    x, y = (n * 37) % 110 - 55, 60 + (n * 23) % 96
                    star(p, x, y, .9 + .3 * math.sin(t * 5 + n), '#fff0a8', night)
            if orbit is not None:
                orbits(p, orbit, t)
    dim = tuple(mix(1, v, night) for v in (.46, .50, .80)) if night > .01 else None
    lay(f, front(), front_dark(), drop=(3.4, -1.6), tone=dim)
    lay(f, top_fine(), top_dark(), drop=(3.4, -1.6), tone=dim)
    f.art(dial(), 0, DIAL, tone=tuple(mix(1, v, night) for v in (1., .93, .66)) if dim else None)
    with f.world() as p:
        if red is not None:
            thread(p, red)
        hands(p, minutes)


def orbits(p, a, tt):
    """Sun and moon on their threads. a in degrees."""
    for n, (tone, rad) in enumerate((('#ffd23f', 0), ('#e9ecf8', 180))):
        q0 = math.radians(a + rad + 62)
        x, y = 37 * math.cos(q0), 112 + 44 * math.sin(q0)
        if n == 0:
            for m in range(12):
                q = math.radians(m * 30 + tt * 30)
                p.line([(x + 7.4 * math.cos(q), y + 7.4 * math.sin(q)), (x + 9.8 * math.cos(q), y + 9.8 * math.sin(q))], '#f4a024', 1.1)
        p.disc(x + .9, y - 1.1, 6.2, '#123a7a', .25)
        p.disc(x, y, 6, tone, edge=WHITE_, ew=.7)
        if n:
            p.disc(x - 1.8, y + 1.6, 1.2, '#c4cbe4')
            p.disc(x + 1.8, y - 1.4, 1.7, '#c4cbe4')


def thread(p, minutes):
    """Where the hand should be: a red thread with a small flag."""
    x, y = polar(19.8, minutes * 6, 0, DIAL)
    p.line([(.5, DIAL - .6), (x + .4, y - .6)], '#3a1a08', .5, .3)
    p.line([(0, DIAL), (x, y)], '#e02a18', .62)
    x2, y2 = polar(23.4, minutes * 6, 0, DIAL)
    p.line([(x, y), (x2, y2)], '#e02a18', .62)
    p.disc(x2, y2, 1.25, '#e02a18', edge=WHITE_, ew=.35)


@functools.lru_cache(None)
def front_dark():
    return soft(front(), 1.4)


@functools.lru_cache(None)
def top_dark():
    return soft(top_fine(), 1.4)


def star(p, x, y, r, tone, a=1.):
    p.poly([(x + r * (1 if k % 2 == 0 else .42) * math.sin(k * math.pi / 5), y + r * (1 if k % 2 == 0 else .42) * math.cos(k * math.pi / 5)) for k in range(10)], tone, a)


def climber(p, x, y, t, h=10.):
    """One of the people who clean the dials, on two ropes."""
    y += .5 * math.sin(t * 2)
    for d in (-.7, .7):
        p.line([(x + d * .5, 130), (x + d, y + h * .5)], '#fff', .28)
        p.line([(x + d * .5, 130), (x + d, y + h * .5)], '#7a4e28', .10)
    person(p, x, y, h, '#f07a22', '#22304c', 1.2 * math.sin(t * 3), arms=(52 + 24 * math.sin(t * 8), 80), walk=.6, cap=YEL)
    p.poly([(x - 3.0, y + 2.6), (x - 1.0, y + 2.6), (x - 1.2, y + .6), (x - 2.8, y + .6)], BLUE, edge=WHITE_, ew=.2)
    p.line([(x - 3, y + 2.6), (x - .6, y + 4.8)], WHITE_, .16)


def pigeons(p, t, y, xs):
    for n, x in enumerate(xs):
        nod = .3 * math.sin(t * 6 + n * 2)
        with p.at(x, y, 0, 1.15, sx=1.15 * (1 if n % 2 else -1)):
            paper(p, curve([(-2.6, 1.6), (-.6, 2.4), (1.2, 2.6), (1.7, 1.4), (.6, .4), (-1.2, .5)], 6), '#8f9cb4', .16)
            paper(p, curve([(1.0, 2.2), (1.3 + nod * .3, 3.6), (2.0 + nod * .3, 3.7), (2.1 + nod * .3, 3.0), (1.7, 1.8)], 6), '#6f7ea0', .16)
            p.disc(1.75 + nod * .3, 3.35, .15, '#1a1a1a')
            p.poly([(2.1 + nod * .3, 3.4), (2.8 + nod * .3, 3.15), (2.1 + nod * .3, 3.0)], '#f4a024')
            p.line([(-.1, .5), (-.1, -.2)], '#e0662a', .2)
            p.line([(.5, .5), (.5, -.2)], '#e0662a', .2)


def late(f):
    """Lines 1 to 4: it loses time, the hands are pushed, and tomorrow it is late again."""
    i, t = f.i, f.t
    cx, cy, z = f.track([(1, (0, 92, 12.4)), ((1, .4), (0, 93.5, 14.6)), (2, (0, 89, 11.4)), (4, (-6.5, 107.5, 33)), (5, (0, 96.5, 20.6)), (6, (0, 88, 10.4))], .9 if i != 1 else 2.6)
    f.view(cx, cy, z)
    slow = 7.5 * cl(f.since(1, .2) / 2.6) + (4.5 * ss(f.since(2, .1) / 1.2) * (i < 4) if i >= 2 else 0)
    push = f.k(5, 1.15, .55)
    fix = slow * (1 - push)
    red, blue, night = 0., -fix, 0.
    if i == 2:                                                                      # a month goes by
        night = math.sin(3 * math.pi * cl(f.since(2, .05) / 1.3)) ** 2 * .75
    if i == 6:
        u = cl(f.since(6, .05) / .95)
        turn = beat(eo(u) * 1.0, 40)
        red, blue = 720 * turn, 720 * turn - 7.5 * turn
        night = math.sin(math.pi * cl(f.since(6, .02) / .95)) ** .7
    face(f, blue, red if i < 6 or f.since(6) > .95 else None, night, 180 * cl(f.since(6) / 1.0) if i == 6 else 180 + 540 * cl(f.since(2, .05) / 1.3) if i == 2 else 180)
    tt = beat(t)
    with f.world() as p:
        if i < 6:
            pigeons(p, tt, 78.4, (-19.5, -14.2, 16.4))
        climber(p, 17.5 if i < 5 else 19.5, 58.5 if i < 6 else 55, tt)
    if i in (4, 5):
        tip = polar(16.4, -(fix) * 6 - 5.2, 0, DIAL)
        go = f.k(4, .45, .5) if i == 4 else 1 - f.k(5, 2.2, .4)
        x, y = mix(-40, tip[0], go), mix(DIAL + 26, tip[1], go)
        f.art(mirror('point', True), x + 1.6, y - 2.0, -28, .74, .34)
        f.art(mirror('point'), x, y, -28, .74)
    if i == 1:
        k = f.k(1, 1.0, .3)
        x, y = f.px(0, DIAL + 25.4)
        label(f, 'WHERE IT SHOULD BE', x + 30, y - 46, 50, 2, f.k(1, .25, .3), '#d42f1c')
        label(f, '0.4 SEC LATE', x - 270, y + 74, 62, -4, k)
    if i == 2:
        x, y = f.px(0, DIAL + 25.4)
        label(f, f'{.4 * max(1, round(30 * ss(f.since(2, .1) / 1.2))):.1f} SEC LATE'.replace('.0 ', ' '), x, y - 70, 84, -3, 1, '#d42f1c')
    if i == 5:
        k = f.k(5, .15, .3)
        a = -(fix) * 6
        with f.world() as p:
            for s_ in (-1, 1):
                q0, q1 = polar(6.8, a + 14, 0, DIAL), polar(18.7 if s_ > 0 else -5.6, a, 0, DIAL)
            off = polar(2.1, a + 90)
            u, v = polar(-5.6 * k, a, off[0], DIAL + off[1]), polar(18.7 * k, a, off[0], DIAL + off[1])
            p.line([u, v], '#d42f1c', .5)
            for e in (u, v):
                w = polar(1.2, a + 90)
                p.line([(e[0] - w[0], e[1] - w[1]), (e[0] + w[0], e[1] + w[1])], '#d42f1c', .5)
        x, y = f.px(off[0] + 5.6, DIAL + 6)
        label(f, '13.8 FT', x + 70, y, 62, 3, k, '#d42f1c')
        if push > .9:
            x, y = f.px(0, DIAL - 26)
            label(f, 'ON TIME', x, y, 74, -3, f.k(5, 1.7, .2), '#2f8f4e')
    if i == 6:
        label(f, 'NEXT DAY', 270, 330, 64, -3, f.k(6, .1, .25))
        label(f, 'LATE AGAIN', 290, 440, 64, 2, f.k(6, .9, .15), '#d42f1c')
    if i >= 4:
        answer(f, 4, 1, (6, 1.12), x=870)


def astronomer(f):
    """Line 3: a paper theatre of the 1840s. The man with the telescope sets the rule."""
    t, tt = f.t, beat(f.t)
    u = f.since(3)
    f.view(0, 0, 10 + .3 * u)
    plate(f, '#16204e', '#4a3a86', '#8fa8ff', k=.12, seed=14)
    with f.world() as p:
        for n in range(46):
            x, y = (n * 41) % 116 - 58, (n * 29) % 92 - 2
            star(p, x, y, 1.0 + .7 * ((n * 7) % 5) / 5 + .35 * math.sin(tt * 4 + n), '#ffe9a0')
        p.disc(31, 66, 12.6, WHITE_)                                                       # moon on a thread
        p.line([(31, 79), (31, 110)], WHITE_, .3)
        p.disc(31, 66, 11.6, '#f4e6b0')
        for x, y, r in ((27, 69, 2.4), (35, 62, 3.2), (33, 71, 1.5)):
            p.disc(x, y, r, '#dcc888')
        # hills and the observatory with its dome
        pts = [(x, -26 + 9 * math.cos((x + 18) * .035)) for x in np.arange(-62, 63, 2)]
        slab(p, [(-62, -110)] + pts + [(62, -110)], '#2f6b4a', off=(.6, 1.0), step=1.4, edge='#17402a', ribs=.06)
        slab(p, rect(-48, -20, -6, 8), '#c9583c', off=(1.2, -1), step=1.2)
        for x in (-41, -29, -17):
            p.poly(pointed(x - 3, x + 3, -14, 2), '#ffd98a', edge='#6b1a0c', ew=.4)
            p.line([(x, -14), (x, 1)], '#6b1a0c', .4)
        p.poly([(-27 + 19 * math.cos(q), 9 + 19 * math.sin(q)) for q in np.linspace(0, math.pi, 30)], '#b8c5d2', edge=WHITE_, ew=1.2)
        for q in np.linspace(.35, 2.8, 6):
            p.line([(-27, 9), (-27 + 19 * math.cos(q), 9 + 19 * math.sin(q))], '#7f90a8', .5)
        with p.at(-27, 14, 47 + 3 * math.sin(tt * 1.1)):                                        # telescope in the slit
            p.poly([(-6, -5), (13.4, -5), (13.4, 5), (-6, 5)], '#1c2746')
            p.box(-2, -3.0, 24, 3.0, p.shade(0, 3, 0, -3, [(0, '#ffe08a'), (.5, GOLD_), (1, '#a8640c')]), edge=WHITE_, ew=.7)
            p.box(15, -3.6, 17, 3.6, '#a8640c')
            p.box(23, -4.2, 33, 4.2, p.shade(0, 4, 0, -4, [(0, '#ffe08a'), (.5, '#e9a03a'), (1, '#8a5208')]), edge=WHITE_, ew=.7)
            p.disc(33, 0, 4.0, '#bfe4fa', edge=WHITE_, ew=.5)
        p.box(-49, 6, -5, 10, KRAFT, edge=FLUTE, ew=.3)
        # the astronomer
        person(p, 22, -84, 84, '#5a2c5e', '#2b2430', .3, face=-1, arms=(2 + 5 * math.sin(tt * 5), -60), walk=.35, skin='#e3b08c', border=.026)
        hx, hy = 22, -84 + .895 * 84
        for g, tone in ((2.2, WHITE_), (0, '#1c1230')):                                          # top hat, coat tails, side whiskers
            p.poly([(hx - 7.4, hy + 6), (hx + 7.4, hy + 6), (hx + 8.4, hy + 24), (hx - 8.4, hy + 24)], tone, edge=tone, ew=.2 + g)
            p.line([(hx - 12.4, hy + 5.4), (hx + 12.4, hy + 5.4)], tone, 2.6 + g)
        p.box(hx - 7.5, hy + 7, hx + 7.5, hy + 10, RED)
        p.poly(curve([(hx + 7.6, hy + 4), (hx + 2.4, hy + 3), (hx + 3.0, hy - 2.4), (hx - 1.0, hy - 4.6), (hx - 2.4, hy - 8.4), (hx + 4.6, hy - 7.4), (hx + 8.2, hy - 2)], 6), '#8a5a3a')
        p.disc(hx - 4.2, hy + .6, .9, '#1c1230')
        p.poly([(13, -46), (22, -40), (22, -62), (14, -66)], '#5a2c5e')
        # the rule on a sheet of card
        k = eo(cl((u - .25) / .4))
        with p.at(-17, -71 - 50 * (1 - k), -3 + 1.6 * math.sin(tt * 2.2)):
            slab(p, rect(-23, -17, 23, 17), '#fff6dc', off=(1.4, -1.2), step=1.2, ribs=.04)
            p.poly(rect(-21, -15, 21, 15), None, edge=RED, ew=.8)
            words(p, 'THE RULE', 0, 5.4, 6.2, PRUSS)
            words(p, '1 SECOND', 0, -8.4, 7.0, RED)
        for n in range(16):                                                                         # footlights of the toy theatre
            x = -56 + 7.6 * n
            p.disc(x, -91, 3.4, '#8a5208')
            p.disc(x, -90.4, 2.6, mix_hex('#ffb43c', '#fff6c8', .5 + .5 * math.sin(tt * 5 + n)))
        for s_ in (-1, 1):                                                                          # curtains
            for m in range(3, -1, -1):
                q = 61 - 5.0 * m + .8 * math.sin(tt * 1.4 + m)
                p.poly(curve([(s_ * 64, 100), (s_ * (q - 6), 100), (s_ * (q - 1), 40), (s_ * (q - 3), -20), (s_ * q, -96), (s_ * 64, -96)], 6), mix_hex('#8a1c14', '#e8503a', .95 - .27 * m), edge='#5a0f08', ew=.3)
    label(f, '1846', 230, 250, 88, -4, f.k(3, .1, .25))


# --- answer two: the gears -----------------------------------------------------------------------------------
def scissors(p, x, y, turn, s, open_):
    with p.at(x + 1.4, y - 1.8, turn, s):
        for q in (1, -1):
            with p.at(0, 0, q * open_):
                p.poly([(-26, .6 * q), (0, 2.6 * q), (2, -1.6 * q), (-25, -.8 * q)], '#5a0f08', .3)
    with p.at(x, y, turn, s):
        for q in (-1, 1):
            with p.at(0, 0, q * open_):
                p.poly([(-27, .2 * q), (-20, 2.0 * q), (0, 3.0 * q), (3, -1.8 * q), (-26, -.6 * q)], p.shade(0, 3, 0, -3, [(0, '#f6fafd'), (.5, '#c4d0da'), (1, '#8d9db0')]), edge='#5c6b80', ew=.22)
                p.line([(1, .4 * q), (10, -3.2 * q)], BLUE, 3.6)
                p.disc(17, -6.8 * q, 7.2, None, edge=WHITE_, ew=5.0, squash=.78)
                p.disc(17, -6.8 * q, 7.2, None, edge=BLUE, ew=3.6, squash=.78)
        pin(p, 0, 0, 1.5)


def train(p, t, lift=0., missing=(), r=np.random.default_rng(1)):
    """Four wheels of going train on red paper. t in steps of the clock."""
    v = beat(t) * 3.0
    gear(p, 26, 34, 19, 50, -v * 2 * .5, '#e9a03a', 6)
    gear(p, -14, -4, 38, 100, v, GOLD_, 8, missing=missing)
    if lift < 1:
        with p.at(35 * lift, 30 * lift, 24 * lift, 1 + .35 * lift):
            gear(p, 26, 34, 7.2, 18, -v * .5, '#7fb8e8', 4, edge='#22406e')
    gear(p, 30, -33, 11.5, 30, -v + .5, '#e9a03a', 5)
    gear(p, -34, 48, 14.5, 38, -v + .5, '#8fd0a0', 5, edge='#1d5534')
    gear(p, 14, -66, 24, 63, v, '#7fb8e8', 6, edge='#22406e')
    gear(p, -34, -74, 21, 55, -v + .5, GOLD_, 5)


@functools.lru_cache(None)
def crumbs():
    """Off-cuts on the table."""
    def paint(p):
        r = np.random.default_rng(6)
        for _ in range(46):
            x, y, u = r.uniform(-58, 58), r.uniform(-108, 100), r.uniform(0, 6)
            q = [(x + r.uniform(1, 2.6) * math.cos(u + k * 1.4), y + r.uniform(.8, 2.0) * math.sin(u + k * 1.4)) for k in range(4)]
            p.poly([(a + .5, b - .7) for a, b in q], '#4a0c04', .30)
            p.poly(q, (KRAFT, YEL, CREAM, GOLD_)[int(r.integers(4))], edge=FLUTE, ew=.12)
        for x, y, turn, tone in ((-34, -76, 14, YEL), (22, -88, -9, BLUE)):                         # pencils
            with p.at(x, y - 14, turn):
                p.box(-17.4, -3.2, 17, .6, '#4a0c04', .28)
                p.box(-18, -1.8, 12, 1.8, tone)
                p.box(-18, .5, 12, 1.8, mix_hex(tone, '#ffffff', .4))
                p.box(-22, -1.8, -18, 1.8, '#f0a0a0', r=.8)
                p.poly([(12, -1.8), (18, 0), (12, 1.8)], '#ecc48d')
                p.poly([(16, -.6), (18, 0), (16, .6)], '#2b2320')
    return Art(-60, -110, 60, 102, 9, paint, grain=.03)


def small_clock(p, x, y, r, minutes, tone=PRUSS):
    p.disc(x + r * .08, y - r * .1, r * 1.1, '#4a0c04', .35)
    p.disc(x, y, r * 1.12, WHITE_)
    p.disc(x, y, r * 1.02, GOLD_, edge='#8a5208', ew=.2)
    p.disc(x, y, r * .9, '#fffdf4', edge=tone, ew=r * .05)
    for k in range(12):
        p.line([polar(r * .70, k * 30, x, y), polar(r * .82, k * 30, x, y)], tone, r * .06)
    p.line([(x, y), polar(r * .46, minutes / 2, x, y)], tone, r * .12)
    p.line([(x, y), polar(r * .74, minutes * 6, x, y)], tone, r * .08)
    pin(p, x, y, r * .09)


def gears(f):
    i, tt = f.i, beat(f.t)
    if i == 8:
        return heavy(f)
    f.view(*((0, 4, 10.2) if i == 7 else (15 + 1.0 * f.since(9), 9, 11.6)))
    plate(f, '#f0604a', '#c93a28', '#ffe0b0', k=.24, seed=3)
    f.art(crumbs(), 0, 0)
    cut = f.since(9, 1.0)
    missing = (int(-beat(f.q[9][0] + 1.0) * 3.0) % 100,) if i == 9 and cut > 0 else ()
    with f.world() as p:
        train(p, min(f.t, f.q[9][0] + .7) if i == 9 and cut < .25 else f.t, f.k(7, .75, .7) if i == 7 else 1., missing=())
        if i == 9:
            # the notch: paper-coloured gap where the tooth was
            if cut > 0:
                a = notch(f)
                x, y = -14 + 38.2 * math.cos(a), -4 + 38.2 * math.sin(a)
                p.disc(x, y, 1.7, '#a02c1c')
                u = cl(cut / .7)
                with p.at(26 + 22 * u, -4 + 30 * u - 60 * u * u, 300 * u, 2.2):
                    slab(p, [(-1, -.8), (1, -.8), (.6, .9), (-.6, .9)], GOLD_, off=(.3, -.3), ribs=0)
    if i == 7:
        k = f.k(7, .75, .7)
        j = f.k(7, .25, .45)
        x, y = 26 + 35 * k, 34 + 30 * k
        x, y = mix(80, x + 6, j), mix(50, y, j)
        f.art(dark('hand', 'pinch'), x + 2, y - 3, 12, 1.0, .34)
        f.art(hand('pinch'), x, y, 12, 1.0)
    if i == 9:
        snip = f.k(9, .55, .4)
        away = f.k(9, 1.45, .5)
        with f.world() as p:
            scissors(p, mix(84, 46, snip) + 44 * away, -2 - 8 * away, -4, .82, mix(17, 2.5, f.k(9, .9, .10)))
            k = f.k(9, 1.2, .3)
            if k > 0:
                small_clock(p, 36, 60, 17 * k, 14.4 * f.k(9, 1.5, 1.3))
                if f.k(9, 1.5, 1.3) > .02:
                    m = 14.4 * f.k(9, 1.5, 1.3)
                    p.line([polar(14, a, 36, 60) for a in np.linspace(0, m * 6, 16)], '#d42f1c', 1.3)
        label(f, '+14 MIN A DAY', 720, 600, 66, -3, f.k(9, 1.9, .25), '#d42f1c')
    answer(f, 7, 2, (9, 2.5) if i == 9 else None)


def notch(f):
    """Angle of the missing tooth on the large wheel, turning with it."""
    v0, v = beat(f.q[9][0] + .7) * 3.0, beat(f.t if f.since(9, 1.0) >= .25 else f.q[9][0] + .7) * 3.0
    return 2 * math.pi * (v - v0) / 100


def heavy(f):
    """The whole movement on a kitchen scale, with a clock mechanic for size."""
    tt = beat(f.t)
    drop = f.k(8, -.05, .35)
    f.view(0, 17, mix(10.8, 10.2, cl(f.since(8) / 3)))
    plate(f, '#ffd95e', '#ffb92a', k=.3, seed=4)
    y0 = 16 + 60 * (1 - drop) ** 2 - 2.6 * math.exp(-max(0, f.since(8, .3)) * 6) * math.sin(max(0, f.since(8, .3)) * 26)
    with f.world() as p:
        p.poly(rect(-80, -90, 80, -14), p.shade(0, -14, 0, -80, [(0, '#e59a12'), (1, '#ffc63a')]))
        for x in np.arange(-78, 80, 13):
            p.line([(x, -14), (x * 1.5, -90)], '#c98209', .4, .7)
        # the scale
        p.poly([(-34, -20), (40, -20), (34, -26), (-40, -26)], '#7a4008', .25)
        slab(p, [(-36, -21), (36, -21), (30, 6), (-30, 6)], p.shade(0, 6, 0, -21, [(0, '#5d92f0'), (1, BLUE)]), off=(1.4, -1.2), ribs=.14)
        p.box(-40, 10 + (y0 - 16) * (drop > .9), 40, 13 + (y0 - 16) * (drop > .9), '#e9eef4', edge='#5c6b80', ew=.3, r=1.2)
        p.box(-3, 6, 3, 11, '#aab6c8', edge='#5c6b80', ew=.2)
        p.disc(0, -8, 12.4, WHITE_, edge='#22406e', ew=.6)
        w = 5.5 * eo(cl(f.since(8, .3) / .7)) + .35 * math.exp(-max(0, f.since(8, .9)) * 4) * math.sin(f.t * 26) * (f.since(8, .9) > 0)
        for k in range(11):
            a = -140 + 28 * k
            p.line([polar(9.6, a, 0, -8), polar(11.6, a, 0, -8)], PRUSS, .5)
            words(p, str(k), *[v - (1.0 if n else 0) for n, v in enumerate(polar(7.8, a, 0, -8))], 2.6, PRUSS, family='Alfa Slab One')
        p.line([polar(-2, -140 + 28 * w, 0, -8), polar(9, -140 + 28 * w, 0, -8)], '#d42f1c', .9)
        p.disc(0, -8, 1.3, '#d42f1c')
        words(p, 'TONS', 0, -5.6, 2.0, '#7a4e28')
        # the movement
        with p.at(0, y0 - 1, 0, .92):
            for x in (-38, -13, 12, 35):
                slab(p, rect(x, 0, x + 3, 27), '#3a8f5c', off=(.7, -.6), edge='#1d5534', ribs=0)
            slab(p, rect(-40, 24, 40, 28.4), '#3f9c64', off=(.8, -.7), edge='#1d5534', ribs=.10)
            slab(p, rect(-40, 0, 40, 4), '#3f9c64', off=(.8, -.7), edge='#1d5534', ribs=.10)
            for x, s in ((-25, 1), (0, -1), (24, 1)):
                p.box(x - 9, 6, x + 9, 13, '#c98d4a', edge='#7a4e28', ew=.2, r=1)
                for u in np.arange(x - 8.2, x + 8.6, 1.5):
                    p.line([(u, 6.2), (u + .7, 12.8)], '#f0d8a0', .8)
                gear(p, x + 1, 20, 9.6, 36, s * tt * 2.2, GOLD_, 6)
                gear(p, x + 8.6, 28.6, 4.6, 16, -s * tt * 4.9, '#e9a03a', 4)
                gear(p, x - 7.6, 28.2, 3.4, 12, -s * tt * 6.6, '#7fb8e8', 4, edge='#22406e')
                p.line([(x - 7.6, 31), (x - 7.6, 38)], '#5c6b80', .7)
                q = 7 * abs(math.cos(tt * 4 + x))
                p.line([(x - 7.6 - q, 38), (x - 7.6 + q, 38)], RED, 2.6)
        shock = 4 * math.sin(math.pi * cl(f.since(8, .3) / .4))
        for x, s_ in ((30, 1), (-36, 1)):
            p.disc(x + 3, -72, 12, '#7a4008', .28, squash=.16)
        person(p, 30, -72 + shock, 36, BLUE, '#22304c', .5 + shock * .2, face=-1, arms=(52 + 12 * math.sin(tt * 7), -70), walk=.5, cap='#22304c')
        person(p, -36, -74 + shock * .8, 36, '#3a8f5c', '#22304c', .4 + shock * .2, face=1, arms=(64, 30 + 10 * math.sin(tt * 5)), walk=.4, cap='#22304c')
    f.burst(0, 14, f.q[8][0] + .32, 60, 46, '#fff3c4', .7, .7)
    label(f, '5 1/2 TONS', 720, 330, 88, 3, f.k(8, .45, .25), '#d42f1c')
    answer(f, 7, 2)


# --- answer three: the pendulum ---------------------------------------------------------------------------------
def half_pendulum(upper):
    def paint(p):
        with p.clip(rect(-9, -17.5, 9, 3) if upper else rect(-9, -50, 9, -17.5)):
            pendulum_paint(p)
    return Art(-8, -48, 8, 2, 26, paint, grain=.03, seed=8)


@functools.lru_cache(None)
def halves():
    a, b = half_pendulum(True), half_pendulum(False)
    return a, b, soft(b, 1.0)


def saw(p, x, y, turn, s):
    with p.at(x, y, turn, s):
        blade = [(-26, -1.2)] + [(-26 + 1.3 * k + (.65 if m else 0), -1.2 - (1.1 if m else 0)) for k in range(26) for m in (0, 1)] + [(8, -1.2), (8, 6.4), (-26, 2.4)]
        p.poly([(a + 1, b - 1.6) for a, b in blade], '#2a1204', .35)
        p.poly(blade, p.shade(0, 6, 0, -3, [(0, '#f2f6fa'), (.6, '#bcc9d6'), (1, '#8d9db0')]), edge='#5c6b80', ew=.18)
        grip = curve([(7, -3), (9, 8.6), (16, 9.4), (19, 4), (18, -4), (12, -5.4)], 8)
        paper(p, grip, '#c9702c', .4)
        p.poly(curve([(11, -1.4), (12, 5.6), (15.4, 5.8), (15.6, -1.4)], 8), '#5f3a1a')


def inside(f, z, cx, cy):
    f.view(cx, cy, z)
    plate(f, '#8d5a2a', '#5f3a1a', '#ffd98a', k=.10, seed=7)
    f.art(shaft())


def cutting(f):
    """Lines 8 and 11: a saw on the rod, and what falls."""
    i, tt = f.i, beat(f.t)
    first = i == 10
    if first:
        u = f.k(10, 0, 1.2)
        inside(f, mix(21, 22.5, u), 0, mix(41, 39.5, u))
        fall = 0
    else:
        inside(f, 21.5, 0, 38 + 1.0 * math.sin(f.t * .7))
        fall = max(0., f.since(13, 1.15))
    hit = .36
    if not first and fall > hit:
        f.shake(16 * math.exp(-(fall - hit) * 7))
    with f.world() as p:
        works(p, tt)
        gear(p, -8.2, 70.5, 5.2, 18, tt * 1.2 if not fall else 9, GOLD_)
        gear(p, 1.6, 71.6, 4.4, 15, -tt * 1.2 + .1 if not fall else 9, '#e9a03a')
        gear(p, 9.2, 70.6, 3.4, 12, tt * 1.2 if not fall else 9, GOLD_)
    if fall:
        a, b, c = halves()
        y = PIVOT - 8 - min(fall, hit) ** 2 * 100
        lean = -13 * ss((fall - hit) / .5) if fall > hit else 0
        f.art(c, 2.2, y - 2, 0, a=.4, pivot=(0, 0))
        f.art(a, 0, PIVOT - 8, 2.5 * math.sin(fall * 9) * math.exp(-fall))
        f.art(b, 0, y - 48 + 48, lean * .0)
    else:
        f.art(dark('pendulum'), 2.0, PIVOT - 9.6, .3 * math.sin(tt * 30) * (not first), a=.45)
        f.art(pendulum(), 0, PIVOT - 8, .3 * math.sin(tt * 30) * (not first))
        with f.world() as p:
            stack(p, 0, PIVOT - 8 + SHELF, 0, 2.3)
    y_cut = PIVOT - 8 - 17.5
    go = f.k(10, .9, .5) if first else 1 - f.k(13, 1.35, .4)
    stroke = 5 * math.sin(tt * 11) if (not first and not fall) or (first and go >= 1) else 0
    x = mix(46, 11, go) + stroke
    with f.world() as p:
        saw(p, x, y_cut + 1.4 - .3 * (not first), -3, .86)
    f.art(dark('hand', 'grip'), x + 13.6, y_cut + .8, -3, .62, .30)
    f.art(hand('grip'), x + 12.6, y_cut + 2.8, -3, .62)
    if go >= 1 and not fall:
        with f.world() as p:                                                         # filings
            r = np.random.default_rng(5)
            for b, d, e in r.random((26, 3)):
                u = (b + f.t * 1.3) % 1
                p.disc((d - .5) * 9 * u + 1.5, y_cut - 22 * u * u, .16 + .16 * e, '#eaf2fa', 1 - u)
    jump = 3.2 * math.sin(math.pi * cl((fall - hit) / .45)) if fall > hit else 0
    with f.world() as p:
        # two people next to it, for size: the real pendulum is 14.4 feet long
        person(p, -15.5, -8.6 + jump, 17.5, BLUE, '#22304c', .5 + jump, arms=((70, 40) if fall else (28 + 9 * math.sin(tt * 6), -60)), walk=.5, cap='#22304c')
        person(p, 16.4, -9.4 + jump * .8, 17.5, '#3a8f5c', '#22304c', .3 + jump, face=-1, arms=((80, 60) if fall else (-20, -70 + 8 * math.sin(tt * 5))), walk=.5, cap='#22304c')
        p.box(-4, -8, 6, -2.6, RED, edge=WHITE_, ew=.4, r=.5)                                    # tool box
        p.line([(-1.6, -2.4), (-1.6, -.8), (3.6, -.8), (3.6, -2.4)], '#5c6b80', .7)
        p.box(-4, -5, 6, -4.4, '#8a1c14')
    if fall > hit:
        f.puffs(0, 7, 34, 8, 30, 3.0, '#ecd0a0', .8 * math.exp(-(fall - hit) * 1.2), .8, seed=4)
        f.burst(0, 8, f.q[13][0] + 1.15 + hit, 50, 38, '#f3dba6', .5, .8)
    if not first:
        x, y = f.px(0, PIVOT - 8 - BOB - (min(fall, hit) ** 2 * 100))
        label(f, '683 LB', x, y + 26, 74, -4, f.k(13, .05, .25), '#d42f1c')
    else:
        with f.world() as p:
            k = f.k(10, .25, .4)
            p.line([(-9, 68), (-9, mix(68, 24, k))], YEL, .5)
            for y in (68, mix(68, 24, k)):
                p.line([(-10.2, y), (-7.8, y)], YEL, .5)
        x, y = f.px(-9, 55)
        label(f, '14.4 FT', x - 60, y, 62, -90, f.k(10, .45, .25))
    answer(f, 10, 3, None if first else (13, 1.7))


def two_threads(f):
    """Line 9: a long and a short pendulum, two buttons on threads, and a cat that cannot keep up."""
    t, tt = f.t, beat(f.t, 24)
    f.view(0, 0, 10.)
    plate(f, '#8fdcc0', '#4db391', k=.25, seed=5)
    u = f.since(11)
    with f.world() as p:
        for x0 in np.arange(-54, 60, 9):                                                    # wallpaper of paper dots
            for y0 in np.arange(-20, 96, 9):
                p.disc(x0 + (4.5 if int(y0 / 9) % 2 else 0), y0, .9, '#ffffff', .30)
        p.poly(rect(-60, -100, 60, -44), p.shade(0, -44, 0, -96, [(0, '#e8b26a'), (1, '#c98d4a')]))
        for y0 in np.arange(-96, -44, 6.4):
            p.line([(-60, y0), (60, y0)], '#a9713c', .3, .6)
        p.line([(-60, -44), (60, -44)], '#7a4e28', .6)
        p.poly([(-44, -60), (52, -60), (46, -68), (-52, -68)], '#5a3008', .25)
        for x0 in (-46, 46):
            slab(p, [(x0 - 3, -60), (x0 + 3, -60), (x0 + 2, 66), (x0 - 2, 66)], KRAFT, step=1.4, off=(1.4, -1))
            slab(p, rect(x0 - 9, -64, x0 + 9, -59), KDARK, step=1.4, off=(1.4, -1))
        slab(p, rect(-51, 64, 51, 71), KRAFT, step=1.4, off=(1.4, -1.2))
        for x0, l, tone, period, w in ((-24, 88, BLUE, 1.66, 13), (22, 40, RED, 1.12, 17)):
            a = math.radians(w * math.cos(2 * math.pi * (tt - f.q[11][0] + .1) / period))
            x, y = x0 + l * math.sin(a), 66 - l * math.cos(a)
            p.line([(x0 + 2, 64), (x + 2.4, y - 2)], '#0f5a42', .5, .30)
            p.disc(x + 2.6, y - 3, 8.4, '#0f5a42', .30)
            p.line([(x0, 66), (x, y)], WHITE_, .7)
            pin(p, x0, 67.4, 1.7)
            p.disc(x, y, 8.4, WHITE_)
            p.disc(x, y, 7.6, p.shade(x - 8, y + 8, x + 8, y - 8, [(0, mix_hex(tone, '#ffffff', .4)), (1, tone)]), edge=mix_hex(tone, '#000000', .4), ew=.3)
            p.disc(x, y, 5.6, None, edge=mix_hex(tone, '#000000', .3), ew=.5)
            for dx, dy in ((-1.6, -1.6), (1.6, -1.6), (-1.6, 1.6), (1.6, 1.6)):
                p.disc(x + dx, y + dy, .8, mix_hex(tone, '#000000', .6))
            n = int(max(0, u + .1) / period)
            with p.at(x0 + (0 if x0 < 0 else 2), 82):
                slab(p, rect(-10, -8, 10, 9), WHITE_, off=(1, -.8), ribs=0)
                words(p, str(n), 0, -5.4, 15, tone)
        cat(p, -4, -93, tt, 22 + 40 * math.sin(math.radians(17 * math.cos(2 * math.pi * (tt - f.q[11][0] - .1) / 1.12))))
    label(f, 'LONG', *f.px(-24, 58), 52, -3, f.k(11, .1, .2))
    label(f, 'SHORT', *f.px(24, 58), 52, 3, f.k(11, .25, .2), '#d42f1c')


def cat(p, x, y, t, look):
    """A black paper cat from behind, following the quick button."""
    q = cl((look - 22) / 14, -1, 1)
    wag = 9 * math.sin(t * 5)
    p.line(curve([(x - 8, y + 3), (x - 20, y + 2), (x - 26, y + 9 + wag * .4), (x - 22, y + 17 + wag)], 8, False), WHITE_, 5.2)
    p.line(curve([(x - 8, y + 3), (x - 20, y + 2), (x - 26, y + 9 + wag * .4), (x - 22, y + 17 + wag)], 8, False), '#2b2430', 3.6)
    paper(p, curve([(x - 11, y), (x - 10, y + 12), (x - 5, y + 24), (x + 5, y + 24), (x + 10, y + 12), (x + 11, y)], 8), '#2b2430', .8)
    with p.at(x + 2.6 * q, y + 28, -13 * q):
        paper(p, [(-8.4, 4), (-7.6, 13), (-2, 7.4), (2, 7.4), (7.6, 13), (8.4, 4)], '#2b2430', .8)
        p.disc(0, 1, 9.4, WHITE_, squash=.86)
        p.disc(0, 1, 8.6, '#2b2430', squash=.86)
        p.poly([(-6.6, 6), (-6.6, 10.4), (-3.6, 7.6)], '#e58a9a')
        p.poly([(6.6, 6), (6.6, 10.4), (3.6, 7.6)], '#e58a9a')


def loupe(f):
    """Line 10: how little would have to go."""
    t, tt = f.t, beat(f.t)
    k = f.k(12, -.05, .5)
    f.view(0, 0, 10)
    plate(f, '#f8a9b4', '#e8707f', k=.28, seed=8)
    with f.world() as p:
        r = np.random.default_rng(2)
        for n in range(9):                                                             # ruled paper underneath
            p.line([(-60, 84 - 22 * n), (60, 88 - 22 * n)], '#ffffff', .5, .5)
        cx, cy, q = -2 + 1.4 * math.sin(tt), 16 + 1.2 * math.sin(tt * 1.3), 43 * (.7 + .3 * k)
        hx, hy = cx + q * .72, cy - q * .72
        with p.at(hx, hy, -45):
            p.box(1, -7.4, 62, 3.4, '#8a2434', .30, r=3)
            p.box(0, -3, 10, 3, '#c9d2de', edge='#5c6b80', ew=.3)
            p.box(8, -5, 62, 5, p.shade(0, 5, 0, -5, [(0, '#e9a860'), (.5, '#b06a2c'), (1, '#7a4014')]), edge='#5a2a08', ew=.3, r=3)
        p.disc(cx + 3, cy - 4, q + 3, '#8a2434', .30)
        p.disc(cx, cy, q + 3.4, p.shade(cx - q, cy + q, cx + q, cy - q, [(0, '#fff0a8'), (.5, GOLD_), (1, '#9a5a08')]), edge='#6b3a08', ew=.4)
        ring = [(cx + q * math.cos(u), cy + q * math.sin(u)) for u in np.linspace(0, 2 * math.pi, 60)]
        p.poly(ring, '#fff7e8')
        with p.clip(ring):
            # the end of the rod, brushed steel, enormously enlarged
            y1 = cy - 4
            p.poly(rect(cx - 60, y1, cx + 60, cy + 60), p.shade(0, cy + 44, 0, y1, [(0, '#8fa2b8'), (1, '#c8d6e4')]))
            for n in range(120):
                x, y, l = cx + r.uniform(-60, 50), y1 + r.uniform(1, 50), r.uniform(5, 26)
                p.line([(x, y), (x + l, y + .2)], ('#ffffff', '#6f8298')[n % 2], .35, .5)
            gone = f.k(12, 1.7, .45)
            slip = 26 * gone ** 2
            with p.at(cx + 3 * gone, y1 - slip, -5 * gone):
                p.poly(rect(-60, -6.5, 60, 0), '#e02a18')
                for x in np.arange(-60, 60, 4.2):
                    p.line([(x, -6.5), (x + 3.4, 0)], '#ff8a70', .6)
            # a hair is lying under it: twice as thick as the slice
            y2 = y1 - 21
            hair = [(cx - 60 + 6 * n, y2 + 1.4 * math.sin(n * .5 + 1)) for n in range(21)]
            p.line(hair, '#3a1c0c', 13)
            p.line([(a, b + 2.6) for a, b in hair], '#8a5430', 3.4, .8)
            for a, b in hair[::1]:
                p.line([(a, b - 6), (a + 2.4, b), (a, b + 6)], '#1c0c04', .4, .7)
        p.poly([(cx + q * .93 * math.cos(u), cy + q * .93 * math.sin(u)) for u in np.linspace(1.75, 2.75, 16)] + [(cx + q * .80 * math.cos(u), cy + q * .80 * math.sin(u)) for u in np.linspace(2.75, 1.75, 16)], '#fff', .55)
        person(p, -40, -104, 50, '#f4b324', '#22304c', .3, arms=(78, 60 + 8 * math.sin(tt * 6)), walk=.4, cap='#22304c')
        person(p, -14, -106, 46, '#3a8f5c', '#22304c', .3, arms=(70 + 8 * math.sin(tt * 7), 20), walk=.4)
    f.art(dark('hand', 'grip'), hx + 25, hy - 27, -46, 1.0, .30)
    f.art(hand('grip'), hx + 23, hy - 24, -46, 1.0)
    x, y = f.px(cx, cy + 18)
    label(f, 'END OF THE ROD', x, y, 46, -2, f.k(12, .25, .2))
    x, y = f.px(cx - 6, cy - 5.6)
    label(f, 'CUT THIS MUCH', x, y - 26, 50, 0, f.k(12, .6, .2) * (1 - f.k(12, 1.7, .1)), '#d42f1c')
    x, y = f.px(cx + 4, cy - 26.6)
    label(f, 'ONE HAIR', x, y + 22, 50, 0, f.k(12, 1.05, .2), '#fff7e8', '#3a1c0c')


# --- the right answer --------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def denim():
    def paint(p):
        p.box(-60, -110, 60, 110, p.shade(0, 110, 0, -110, [(0, '#3f6fc0'), (1, '#24488c')]))
        for k in np.arange(-230, 230, 1.5):
            p.line([(k, -110), (k + 110, 110)], '#6f9ae0', .34, .42)
            p.line([(k + .75, -110), (k + 110.75, 110)], '#142c60', .30, .45)
        for x in np.arange(-60, 60, .9):
            p.line([(x, -110), (x, 110)], '#0f2450', .14, .30)
        p.line([(-60, 74), (60, 74)], '#142c60', 1.2, .8)
        for y in (70.6, 77.4):
            p.line([(-60, y), (60, y)], '#f4a83c', .9, dash=[3.2, 1.8])
        for x in (-36, 34):                                                             # belt loops
            p.box(x - 4.6, 62, x + 4.6, 108, '#2f5aa8', edge='#142c60', ew=.4)
            for d in (-3.2, 3.2):
                p.line([(x + d, 63), (x + d, 108)], '#f4a83c', .7, dash=[3, 1.7])
    return Art(-60, -110, 60, 110, 10, paint, grain=.10, seed=2)


@functools.lru_cache(None)
def pocket():
    def paint(p):
        q = [(-35, 30), (35, 30), (35, -42), (0, -58), (-35, -42)]
        p.poly(q, p.shade(0, 30, 0, -56, [(0, '#4a7cd0'), (1, '#2c559e')]), edge='#142c60', ew=.6)
        with p.clip(q):
            for k in np.arange(-150, 150, 1.5):
                p.line([(k, -60), (k + 46, 32)], '#7fa8ea', .34, .45)
                p.line([(k + .75, -60), (k + 46.75, 32)], '#142c60', .30, .45)
        for g in (.945, .87):
            p.line([(x * g, (y + 10) * g - 10) for x, y in q[2:] + q[:1]] if g < 0 else [(x * g, (y + 6) * g - 6) for x, y in (q[1], q[2], q[3], q[4], q[0])], '#f4a83c', .9, dash=[3.2, 1.8])
        for y in (26.4, 22.6):
            p.line([(-34, y), (34, y)], '#f4a83c', .9, dash=[3.2, 1.8])
        for x in (-32, 32):
            p.disc(x, 26.6, 2.2, '#c8733a', edge='#6d3014', ew=.4)
            p.disc(x - .4, 27.1, .8, '#f6bd8c')
    return Art(-37, -60, 37, 32, 13, paint, grain=.10, seed=3)


@functools.lru_cache(None)
def pocket_dark():
    return soft(pocket(), 1.6, '#0a1838')


def pocket_shot(f):
    t, tt = f.t, beat(f.t)
    u = f.since(14)
    f.view(0, 8, 10.4 + .25 * u)
    f.art(denim())
    out = eo(cl((u - .55) / .75))
    # inside of the pocket
    with f.world() as p:
        p.poly([(-34, 29), (34, 29), (30, 34.4), (-30, 34.4)], '#0f2450')
        p.line([(-31, 34.6), (31, 34.6)], '#7fa8ea', .8)
    y = mix(-6, 49, out) + 1.0 * math.sin(tt * 3)
    px_ = 9 * out
    turn = 88
    shine = 6 * math.sin(tt * 2.4)
    f.art(dark('penny'), px_ + 2.6, y - 3.4, shine, 1.65, .45)
    f.art(penny(), px_, y, shine, 1.65)
    f.art(dark('hand', 'pinch'), px_ + 13, y + 13, 48, 1.12, .34) if out > .02 else None
    f.art(hand('pinch'), px_ + 10.6, y + 12, 48, 1.12)
    lay(f, pocket(), pocket_dark(), 0, 0, drop=(2.4, -3), dark=.5)
    with f.world() as p:
        # a paper mouse looks out of the pocket corner
        m = f.k(14, .2, .4)
        with p.at(-22, 25 + 7 * m, 6 * math.sin(tt * 4)):
            for s_ in (-1, 1):
                p.disc(s_ * 3.4, 6.2, 2.8, WHITE_)
                p.disc(s_ * 3.4, 6.2, 2.2, '#b8a8a0')
                p.disc(s_ * 3.4, 6.0, 1.3, '#f0b0b0')
            paper(p, curve([(-4, 4), (0, 6.6), (4, 4), (2.6, -1), (0, -2.6), (-2.6, -1)], 8), '#b8a8a0', .4)
            for s_ in (-1, 1):
                p.disc(s_ * 1.7, 2.6, .62, '#1a1a1a')
                p.disc(s_ * 1.7 + .2, 2.9, .2, '#fff')
            p.disc(0, -1.6, .8, '#e58a9a')
    lay(f, pocket(), pocket_dark(), 0, 0, drop=(0, 0), dark=0)
    if u > 1.2:
        glint(f, px_ - 9, y + 8, u - 1.2)
    answer(f, 14, 4, (14, 1.35), right=True)


def glint(f, x, y, u, r=5.):
    k = math.sin(math.pi * cl(u / .5))
    if k > 0:
        with f.world() as p:
            for a in (0, 90):
                with p.at(x, y, a + 20):
                    p.poly([(-r * k, 0), (0, .5 * k), (r * k, 0), (0, -.5 * k)], '#fffdf0')


def on_the_shelf(f):
    """Line 13: the coin lands on the pile."""
    t, tt = f.t, beat(f.t)
    u = f.since(15)
    zoom = f.k(15, .9, 1.0)
    f.view(mix(1.5, 0, zoom), mix(56, 54.5, zoom), mix(27, 32, zoom))
    plate(f, '#8d5a2a', '#5f3a1a', '#ffd98a', k=.12, seed=7)
    f.art(shaft())
    land = .95
    ang = 2.0 * math.sin(tt * 1.6) * .6
    with f.world() as p:
        p.lamp(-14, 74, 40, '#ffe2a0', .45)
        works(p, tt)
        gear(p, -8.2, 70.5, 5.2, 18, tt * 1.2, GOLD_)
        gear(p, 1.6, 71.6, 4.4, 15, -tt * 1.2 + .1, '#e9a03a')
        gear(p, 9.2, 70.6, 3.4, 12, tt * 1.2, GOLD_)
    f.art(dark('pendulum'), 1.8, PIVOT - 9.6, ang, a=.45)
    with f.world() as p:
        with p.at(0, PIVOT - 8, ang):
            pendulum_paint(p)
            stack(p, -2.6, SHELF + .1, 5, 2.3, seed=2)
            if u > land:
                b = .5 * abs(math.sin((u - land) * 22)) * math.exp(-(u - land) * 9)
                stack(p, -2.5, SHELF + .1 + 5 * .62 + b, 1, 2.3, seed=8)
        person(p, 12.6, 40.5, 18, BLUE, '#22304c', .4, face=-1, arms=(38 + 6 * math.sin(tt * 6), 62), walk=.6, cap='#22304c')
        for x in (10.0, 16.4):                                                              # his ladder
            p.line([(x, 0), (x, 52)], '#ecc48d', .9)
        for y in np.arange(20, 52, 4.2):
            p.line([(10, y), (16.4, y)], '#ecc48d', .7)
    if u <= land:                                                                           # the coin tips flat while it falls
        k = cl((u - .45) / (land - .45)) ** 1.6
        x, y = mix(-9, -2.5, k), mix(74, PIVOT - 8 + SHELF + 3.6, k)
        flat = mix(1, .24, cl(k * 1.4))
        s_ = mix(4.6, 2.3, cl(k * 1.3))
        quad(f, penny(), [(x - s_, y + s_ * flat), (x + s_, y + s_ * flat), (x + s_, y - s_ * flat), (x - s_, y - s_ * flat)])
    away = f.k(15, .4, .5)
    f.art(mirror('pinch', True), -13.6 - 24 * away + 1.4, 74.6 + 6 * away, 8, .5, .34)
    f.art(mirror('pinch'), -13.6 - 24 * away, 76 + 6 * away, 8, .5)
    if u > land:
        f.burst(-2.4, PIVOT - 8 + SHELF + 4, f.q[15][0] + land, 26, 18, '#ffe9a0', .22, .5)
        x, y = f.px(-2.4, PIVOT - 8 + SHELF + 3.6)
        label(f, 'OLD PENNY', x - 270, y + 130, 58, -5, f.k(15, land + .15, .25), '#d42f1c')
        f.arrow((-10.4, 60.4), (-5.6, 61.6), '#d42f1c', 9, f.k(15, land + .3, .25))
    answer(f, 14, 4, (14, 1.35), right=True, x=875)


# --- the swings ---------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def park():
    def paint(p):
        for x, y, r in ((-46, 22, 15), (-30, 30, 12), (44, 26, 16), (58, 20, 14), (4, 24, 9)):                       # trees
            p.line([(x, 0), (x, y)], '#8a5a2e', 3)
            q = curve([(x + (r + 1.8 * (k % 2)) * math.cos(k * math.pi / 6), y + 8 + (r + 1.8 * (k % 2)) * math.sin(k * math.pi / 6)) for k in range(12)], 5)
            p.poly([(a + 1.4, b - 1.8) for a, b in q], '#0f4a2a', .30)
            paper(p, q, ('#3a9f5c', '#5cb85c', '#2f8f4e')[int(abs(x)) % 3], .7)
            p.line(curve([(x - r * .5, y + 10), (x - r * .2, y + 15), (x + r * .3, y + 14)], 6, False), '#a8e0a0', .8, .7)
        for y0, tone, seed in ((8, '#8fd46a', 1), (0, '#6cc24a', 2), (-12, '#4fae3c', 3)):                       # hills cut from green card
            pts = [(x, y0 + 5 * math.sin(x * .045 + seed * 2) + 1.2 * math.sin(x * .16 + seed)) for x in np.arange(-70, 71, 2)]
            p.poly([(-70, -110)] + [(a, b - 1.6) for a, b in pts] + [(70, -110)], '#1d5a1a', .30)
            slab(p, [(-70, -110)] + pts + [(70, -110)], tone, off=(.8, .9), step=1.4, edge='#2f7a2a', ribs=.05)
    return Art(-70, -110, 70, 60, 9, paint, grain=.04, seed=6)


def kid(p, x0, y0, l, a, stand, tone, hair='#3a2010', skin='#c98a5e'):
    """A child on a swing that hangs at x0, y0 with chains of length l."""
    with p.at(x0, y0, math.degrees(a)):
        for d in (-6.4, 6.4):
            p.line([(d * .9, 0), (d, -l)], '#5c6b80', 1.0)
            p.line([(d * .9, 0), (d, -l)], '#e9eef4', .5, dash=[1.4, .9])
        p.box(-9, -l - 2, 9, -l, YEL, edge='#8a5208', ew=.3, r=.6)
        q = -l
        for g, on in ((2.2, True), (0, False)):
            c = lambda t_: WHITE_ if on else t_
            if stand:
                for s_ in (-1, 1):
                    p.line([(s_ * 2, q + 1), (s_ * 1.6, q + 14)], c('#22304c'), 4 + g)
                p.line([(0, q + 14), (0, q + 25)], c(tone), 8.6 + g)
                for s_ in (-1, 1):
                    p.line([(s_ * 2, q + 25), (s_ * 5.6, q + 21), (s_ * 6.2, q + 26)], c(tone), 2.8 + g)
                h = q + 33.5
            else:
                p.line([(0, q + 2.6), (11, q + 3.6), (13, q - 7)], c('#22304c'), 4.2 + g)
                p.line([(0, q + 3.4), (-1.4, q + 14)], c(tone), 8.6 + g)
                for s_ in (-1, 1):
                    p.line([(-1.2, q + 14), (s_ * 5.2, q + 9.6), (s_ * 6.2, q + 14.6)], c(tone), 2.8 + g)
                h = q + 22.5
            p.disc(-1 if not stand else 0, h, 5.6 + g / 2, c(skin))
        hx = -1 if not stand else 0
        p.poly(curve([(hx - 5.8, h), (hx - 4.6, h + 5.2), (hx + 1, h + 6.6), (hx + 5.4, h + 3.6), (hx + 3, h + 1.6), (hx - 2, h + 2)], 7), hair)
        p.disc(hx + 2.6, h - .2, .7, '#1a1a1a')
        p.line(curve([(hx + 1.6, h - 2.6), (hx + 3.0, h - 3.2), (hx + 4.2, h - 2.4)], 5, False), '#7c2a1a', .6)
        return q + (18.6 if stand else 9.0)


def swings(f):
    """Lines 14 and 15: the same swing, once sitting, once standing."""
    i, tt = f.i, beat(f.t, 24)
    cy, z = f.track([(16, (14, 10.)), (17, (20, 11.2))], .8)
    f.view(0, cy, z)
    plate(f, '#58b4f0', '#c8ecfa', k=.28, seed=9)
    t = beat(f.t)
    with f.world() as p:
        x, y = -34, 96                                                                            # the sun
        for m in range(14):
            q = math.radians(m * 360 / 14 + t * 22)
            p.poly([(x + 13 * math.cos(q - .13), y + 13 * math.sin(q - .13)), (x + 19 * math.cos(q), y + 19 * math.sin(q)), (x + 13 * math.cos(q + .13), y + 13 * math.sin(q + .13))], '#ff9a2e')
        p.disc(x + 1.4, y - 1.8, 11.6, '#1f6aa8', .25)
        p.disc(x, y, 11.4, '#ffd23f', edge=WHITE_, ew=1.2)
        paper_cloud(p, 6 + 2 * math.sin(t * .6), 96, 1.3)
        paper_cloud(p, 44, 84 + math.sin(t), 1.1)
    f.art(park(), 0, -16)
    top_, l, t0 = 78, 74, f.q[16][0]
    with f.world() as p:
        for x0, x1 in ((-50, -44), (50, 44)):                                                          # the frame
            for d in (-7, 7):
                p.line([(x0 + d + 1.6, -30), (x1 + 1.4, top_ - 1)], '#1d5a1a', 3.0, .25)
                p.line([(x0 + d, -28), (x1, top_ + 1)], WHITE_, 4.4)
                p.line([(x0 + d, -28), (x1, top_ + 1)], RED, 3.2)
        p.line([(-49, top_ + 1.5), (49, top_ + 1.5)], WHITE_, 5.4)
        p.line([(-48, top_ + 1.5), (48, top_ + 1.5)], RED, 4.0)
        spots = []
        for x0, stand, period, tone, hair, skin in ((-22, False, 1.75, BLUE, '#3a2010', '#e3b08c'), (24, True, 1.47, YEL, '#1c1230', '#8a5230')):
            a = math.radians(15 * math.cos(2 * math.pi * (tt - t0 + .05) / period))
            up = kid(p, x0, top_, l, a, stand, tone, hair, skin)
            spots.append((x0, up, a, period))
        if i == 17:
            k = f.k(17, .25, .35)
            for (x0, up, a, _), tone in zip(spots, ('#1d46b4', '#d42f1c')):
                x, y = x0 - up * -math.sin(a) * -1, top_ + up * math.cos(a)
                x = x0 + (-up) * math.sin(a)
                p.disc(x, y, 3.6 * k, WHITE_)
                p.disc(x, y, 2.8 * k, '#d42f1c')
                p.line([(x0, top_), (mix(x0, x, k), mix(top_, y, k))], tone, 1.4)
                pin(p, x0, top_ + 1.5, 2.2)
        r = np.random.default_rng(3)
        for n in range(16):                                                                          # paper flowers in front
            x, y = -56 + 7.4 * n + 2 * r.random(), -66 - 16 * r.random()
            s_ = .9 + .5 * r.random()
            lean = 8 * math.sin(t * 2 + n)
            with p.at(x, y, lean, s_):
                p.line([(0, -14), (0, 0)], '#2f7a2a', .8)
                for m in range(6):
                    q = m * math.pi / 3
                    p.disc(3.0 * math.cos(q), 3.0 * math.sin(q), 2.1, (WHITE_, '#ff9ab0', '#ffd23f')[n % 3])
                p.disc(0, 0, 1.9, '#f4a024' if n % 3 != 2 else RED)
    dog(f, t)
    if i == 16:
        label(f, 'SITTING', f.px(-22, 0)[0], f.px(0, 91)[1], 52, -2, f.k(16, .2, .2))
        label(f, 'STANDING', f.px(24, 0)[0], f.px(0, 91)[1], 52, 2, f.k(16, .5, .2), '#d42f1c')
    else:
        x, y = f.px(-22, 86)
        label(f, 'LONG', x, y, 62, -4, f.k(17, .5, .2))
        x, y = f.px(24, 86)
        label(f, 'SHORT', x, y, 62, 4, f.k(17, .9, .2), '#d42f1c')


def dog(f, t):
    """Somebody is always walking a dog down there."""
    with f.world() as p:
        x = -62 + (t * 13 + 20) % 124
        hop = 1.2 * abs(math.sin(t * 9))
        with p.at(x, -53 + hop):
            for s_ in (-1, 1):
                p.line([(-6, 5), (-6 + 3 * s_ * math.sin(t * 12), -1)], WHITE_, 3.6)
                p.line([(6, 5), (6 - 3 * s_ * math.sin(t * 12), -1)], WHITE_, 3.6)
            body = curve([(-9, 5), (-8, 10), (4, 10.6), (8, 9), (8, 4), (-6, 3.4)], 7)
            head_ = curve([(6, 9), (7, 15), (11, 16.4), (17, 12.6), (16.4, 10.4), (10, 8)], 7)
            paper(p, body, '#c9702c', .8)
            for s_ in (-1, 1):
                p.line([(-6, 5), (-6 + 3 * s_ * math.sin(t * 12), -1)], '#c9702c', 2.4)
                p.line([(6, 5), (6 - 3 * s_ * math.sin(t * 12), -1)], '#c9702c', 2.4)
            paper(p, head_, '#c9702c', .8)
            p.poly(curve([(7, 15), (5, 10), (8, 8.6), (9.6, 13)], 6), '#7a3e14')
            p.disc(12, 13.2, .7, '#1a1a1a')
            p.disc(16.8, 11.8, 1.0, '#1a1a1a')
            p.line([(-8, 9), (-13, 14 + 2 * math.sin(t * 16))], '#c9702c', 2.0)


# --- one penny, in time --------------------------------------------------------------------------------------------------
def caught_up(f):
    """Line 16: cause and effect in one picture. The coin lands below, the hand catches up above."""
    t, tt = f.t, beat(f.t)
    u = f.since(18)
    f.view(0, 82, 14.4 + .5 * cl(u / 3))
    f.art(room(), 0, 10)
    land = .55
    k = ss((u - land - .2) / 1.5)
    ang = swing(t, 7, mix(2.3, 1.9, k))
    model(f, 0, ang, -7.5 * (1 - k))
    r = math.radians(ang)
    sx, sy = -(SHELF + .1) * math.sin(r), PIVOT - 8 + (SHELF + .1) * math.cos(r)
    with f.world() as p:
        thread(p, 0)
        hands(p, -7.5 * (1 - k))
        stack(p, sx - 2.4 * math.cos(r), sy, 5 + (u > land), 2.3, turn=ang)
        if 0 < u <= land:
            y = mix(100, sy + 3.4, (u / land) ** 2)
            stack(p, sx - 2.4, y, 1, 2.3, turn=30 * math.sin(u * 30))
        for n, (x, face_) in enumerate(((-15.5, 1), (15.5, -1))):
            person(p, x, 30, 13, (BLUE, '#3a8f5c')[n], '#22304c', .3, face=face_, arms=(60 + 20 * math.sin(tt * 9 + n) * (k > .9), 30), walk=.4, cap='#22304c')
        slab(p, rect(-20, 28.4, -10, 30.2), KRAFT, step=.8)
        slab(p, rect(10, 28.4, 20, 30.2), KRAFT, step=.8)
    label(f, '+0.4 SEC A DAY', 540, 220, 88, -2, f.k(18, land + .1, .2), '#2f8f4e')
    if u > land:
        f.burst(sx - 2, sy + 4, f.q[18][0] + land, 26, 20, '#ffe9a0', .3, .5)


# --- August 2015 --------------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def studio_wall():
    def paint(p):
        p.box(-60, -100, 60, 110, p.shade(0, 110, 0, -60, [(0, '#2a2160'), (1, '#4a2f7a')]))
        for x in np.arange(-60, 60, 12):                                                      # foam tiles
            for y in np.arange(-24, 110, 12):
                p.poly([(x, y), (x + 12, y), (x + 6, y + 6)], '#231a52')
                p.poly([(x, y + 12), (x + 12, y + 12), (x + 6, y + 6)], '#4d3a92')
                p.poly([(x, y), (x, y + 12), (x + 6, y + 6)], '#3a2b78')
                p.poly([(x + 12, y), (x + 12, y + 12), (x + 6, y + 6)], '#30236a')
    return Art(-60, -100, 60, 110, 8, paint, grain=.05)


def radio(f):
    """Line 17: a live radio studio hears the bells come at the wrong second."""
    t, tt = f.t, beat(f.t)
    u = f.since(19)
    f.view(1.2 * math.sin(t * .8), 0, 10.2 + .25 * u)
    f.art(studio_wall())
    with f.world() as p:
        # window with the tower at dusk
        slab(p, rect(-50, 22, 2, 84), KRAFT, step=1.2, off=(1.2, -1))
        win = rect(-46, 26, -2, 80)
        p.poly(win, p.shade(0, 80, 0, 26, [(0, '#26407e'), (.55, '#e8709a'), (1, '#ffb45c')]))
        with p.clip(win):
            for n in range(5):                                                                      # the bell reaches us as rings
                q = ((t * .55 + n / 5) % 1)
                p.disc(-24, 60, 4 + 44 * q, None, 1 - q, edge='#fff3c4', ew=1.3)
            with p.at(-24, 6, 0, .35):
                p.c.save()
                top_paint_small(p)
                p.c.restore()
            for n, x in enumerate(np.arange(-46, 0, 5.5)):
                p.box(x, 24, x + 5, 29 + 3 * ((n * 7) % 3), '#3a2458')
        p.poly(win, None, edge='#7a4e28', ew=.5)
        # wall clock
        slab(p, rect(12, 46, 48, 82), '#3a2b78', step=1.2, off=(1.2, -1), ribs=.05)
        p.disc(30, 64, 16, WHITE_, edge='#d42f1c', ew=1.2)
        for k in range(60):
            p.line([polar(14.6 if k % 5 else 13, k * 6, 30, 64), polar(15.2, k * 6, 30, 64)], '#1c1230', .7 if k % 5 == 0 else .3)
        off = 6 * cl((u - .9) / 2.2)
        p.poly([(30, 64)] + [polar(14, a, 30, 64) for a in np.linspace(0, 6 * off, 10)], '#d42f1c', .45)
        p.line([(30, 64), polar(9, 180, 30, 64)], '#1c1230', 1.6)
        p.line([(30, 64), polar(13, 0, 30, 64)], '#1c1230', 1.1)
        p.line([polar(-3, 6 * off, 30, 64), polar(14.4, 6 * off, 30, 64)], '#d42f1c', .7)
        p.disc(30, 64, 1.2, '#d42f1c')
        # red light
        blink = .75 + .25 * math.sin(t * 6)
        p.lamp(30, 94, 26, '#ff3a2a', .5 * blink)
        slab(p, rect(16, 89, 44, 99), '#5a1410', step=1.2, off=(1, -.8), ribs=0)
        p.box(17.6, 90.4, 42.4, 97.6, mix_hex('#8a1c14', '#ff5a44', blink), r=.8)
        words(p, 'LIVE', 30, 91.5, 6.4, '#fff6e0')
        # desk
        p.poly([(-60, -30), (60, -30), (60, -110), (-60, -110)], p.shade(0, -30, 0, -90, [(0, '#c98d4a'), (1, '#8a5a2e')]))
        slab(p, rect(-61, -33, 61, -28), KRAFT, step=1.3, off=(0, -1.2))
    with f.world() as p:
        # presenter from behind
        x, y = -20, -34
        for g, on in ((2.4, True), (0, False)):
            c = lambda q: WHITE_ if on else q
            p.poly(curve([(x - 18, y), (x - 16, y + 17), (x - 6, y + 23), (x + 6, y + 23), (x + 16, y + 17), (x + 18, y)], 8), c('#f07a22'), edge=c('#f07a22'), ew=.1 + g)
            p.line([(x, y + 20), (x, y + 28)], c('#8a5230'), 7 + g)
            p.disc(x, y + 36, 11 + g / 2, c('#8a5230'))
            p.line([(x + 14, y + 14), (x + 26, y + 6 + 1.5 * math.sin(tt * 7)), (x + 19, y + 30)], c('#f07a22'), 5.6 + g)
        p.poly(curve([(x - 11.4, y + 34), (x - 10, y + 45), (x, y + 49), (x + 10, y + 45), (x + 11.4, y + 34), (x + 7, y + 27), (x - 7, y + 27)], 8), '#1c1230')
        p.line([polar(12.6, a, x, y + 36) for a in np.linspace(-86, 86, 20)], '#e9eef4', 1.8)
        for s_ in (-1, 1):
            p.box(x + s_ * 12 - 2.6, y + 30, x + s_ * 12 + 2.6, y + 41, RED, edge='#5a1410', ew=.3, r=2)
        p.disc(x + 19, y + 31, 2.6, '#8a5230')
        # microphone
        mx, my = 26, -14
        p.line([(mx + 26, -32), (mx + 24, my + 14), (mx + 6, my + 8)], '#5c6b80', 2.6)
        p.line([(mx + 26, -32), (mx + 24, my + 14), (mx + 6, my + 8)], '#c4d0da', 1.2)
        with p.at(mx - 2, my + 4, 24):
            paper(p, curve([(-8, -13), (-9, 6), (-5, 14), (5, 14), (9, 6), (8, -13)], 8), p.shade(-9, 0, 9, 0, [(0, '#f6fafd'), (.5, '#b8c5d2'), (1, '#6d7d92')]), .8)
            for q in np.arange(-10, 13, 2.8):
                p.line([(-7.6, q), (7.6, q)], '#4a5a70', .9)
            p.box(-9.4, -2.4, 9.4, 1.4, GOLD_, edge='#8a5208', ew=.3)
        # mixing desk with moving faders
        slab(p, [(-56, -88), (56, -88), (50, -44), (-50, -44)], '#2c3a58', step=1.3, off=(0, -2))
        for k in range(12):
            x = -42 + 7.6 * k
            p.line([(x, -80), (x * .97, -58)], '#121a30', 1.2)
            v = .5 + .42 * math.sin(tt * (2 + k % 4) + k * 1.7)
            p.box(x - 2.2, mix(-79, -61, v), x + 2.2, mix(-79, -61, v) + 3.4, (RED, YEL, '#7fd0a0', '#7fb8e8')[k % 4], edge='#121a30', ew=.2, r=.5)
            p.disc(x * .96, -51, 2.0, '#fffaf0' if (int(tt * 5) + k) % 3 else '#7ff0a2')
    label(f, 'AUGUST 2015', 290, 160, 60, -3, f.k(19, .05, .25))
    label(f, '6 SEC OFF', *f.px(30, 40), 66, 3, f.k(19, 2.2, .25), '#d42f1c')


def top_paint_small(p):
    """The tower far away, in a few shapes."""
    p.box(-28, 60, 28, 150, '#5a3a5c')
    p.box(-30, 82, 30, 132, '#6b4560')
    p.disc(0, 106, 20, '#fff2b8')
    p.disc(0, 106, 20, None, edge='#1c1230', ew=2)
    p.line([(0, 106), (0, 122)], '#1c1230', 2.4)
    p.line([(0, 106), (0, 95)], '#1c1230', 3.4)
    p.poly([(-27, 150), (27, 150), (14, 166), (-14, 166)], '#3a2458')
    p.box(-13, 166, 13, 173, '#ffcf6a')
    p.poly([(-13, 173), (13, 173), (0, 196)], '#3a2458')


# --- up the tower -----------------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def stairs():
    """The tower cut from top to bottom, with a folded paper staircase."""
    def paint(p):
        p.poly(rect(-29, -1, 29, 121), '#6b4320')
        p.poly(rect(-24, 0, 24, 120), p.shade(0, 120, 0, 0, [(0, '#c08a4c'), (1, '#9a6632')]))
        for n, y in enumerate(np.arange(0, 120, 4.)):
            p.line([(-24, y), (24, y)], '#5a3516', .16, .5)
            for x in np.arange(-24 + (n % 2) * 4, 24, 8):
                p.line([(x, y), (x, y + 4)], '#5a3516', .16, .4)
        for k in range(6):
            y0, s = 18 * k, 1 if k % 2 == 0 else -1
            p.box(s * 18 - 4 if s > 0 else -24, y0 + 17, 24 if s > 0 else -14, y0 + 18.2, KRAFT, edge=FLUTE, ew=.16)
            p.poly(pointed(-3.2, 3.2, y0 + 6, y0 + 15), '#bfe4fa', edge='#7a4e28', ew=.5)
            p.line([(0, y0 + 6), (0, y0 + 14.4)], '#7a4e28', .4)
            for n in range(9):                                                                 # steps, folded like an accordion
                x = s * (-14 + 3.4 * n)
                y = y0 + 2 * n
                p.poly([(x, y - 1.2), (x + s * 3.4, y - 1.2 + 2), (x + s * 3.4, y + 2), (x, y + 2)], '#8a5a2e')
                p.box(min(x, x + s * 3.4), y, max(x, x + s * 3.4), y + 2, '#f3dba6' if n % 2 else '#e9c48d', edge=FLUTE, ew=.14)
            p.line([(-s * 14, y0 + 11), (s * 16.6, y0 + 28.4)], RED, .7)
            for n in range(0, 10, 3):
                x = s * (-14 + 3.4 * n)
                p.line([(x, y0 + 2 * n), (x, y0 + 2 * n + 10.4)], RED, .4)
        slab(p, rect(-30, -1, -24, 121), STONE, step=1.)
        slab(p, rect(24, -1, 30, 121), STONE2, step=1.)
        for x in (-27, 27):
            for y in np.arange(3, 116, 9.):
                p.poly(pointed(x - 1.4, x + 1.4, y, y + 7), '#9a7436', .8)
    return Art(-33, -2, 33, 122, 17, paint, grain=.05, seed=21)


def climb_at(d):
    """Point on the staircase after d of 6 flights."""
    k = min(5, int(d))
    u, s = d - k, 1 if k % 2 == 0 else -1
    return s * (-14 + 30.6 * min(1, u * 1.08)), 18 * k + 18 * min(1, u * 1.08) + .2, s


def climbing(f):
    """Lines 18 and 19: up with the clock mechanics, then the coins, then the log."""
    i, t, tt = f.i, f.t, beat(f.t)
    u = f.since(20)
    if i == 20 and u > .60 * (f.q[20][1] - f.q[20][0]):
        return handover(f, u - .60 * (f.q[20][1] - f.q[20][0]))
    if i == 20:
        d = 1.75 + 1.4 * u
        x, y, s = climb_at(min(5.9, d))
        f.view(0, y + 6, 17.)
        plate(f, '#ff9a5c', '#ffd98a', '#fff3c4', k=.35, seed=11)
        with f.world() as p:
            for n, (cx, cy, s_) in enumerate(((-29, 60, 1.), (31, 96, 1.2), (-31, 118, .9), (30, 40, 1.))):
                paper_cloud(p, cx, cy + math.sin(tt + n), s_, '#fff3e0', 30)
        lay(f, stairs(), stairs_dark(), drop=(3, -1))
        with f.world() as p:
            for n, (back, tone) in enumerate(((0, BLUE), (.30, '#3a8f5c'), (.62, '#f07a22'))):
                x, y, s = climb_at(min(5.9, d) - back)
                person(p, x, y, 11.6, tone, '#22304c', tt * 13 + n * 2, face=s, lean=6 * s, arms=(-30, -110 + 30 * math.sin(tt * 13)), cap='#22304c')
                if n == 0:                                                                        # a box of coins
                    p.box(x + s * 2.0 - 2, y + 5.4, x + s * 2.0 + 3.2, y + 8.4, KRAFT, edge=FLUTE, ew=.2)
                    for m in range(3):
                        p.disc(x + s * 2.0 - .8 + 1.4 * m, y + 8.6, .8, COPPER[1], edge='#4a1e08', ew=.1)
                if n == 1:
                    p.box(x + s * 2.2 - 1.2, y + 3.6, x + s * 2.2 + 2.6, y + 8.2, RED, edge=WHITE_, ew=.25)       # the logbook
        label(f, 'CLOCK MECHANICS', 540, 300, 62, -2, f.k(20, .15, .25))
        return
    # line 19: the shelf again, a calendar, a tick for every day
    u = f.since(21)
    f.view(0, 0, 10.)
    plate(f, '#9fd6f4', '#e8c48a', '#fff6d8', k=.35, seed=12)
    with f.world() as p:
        p.poly(rect(-60, -110, 60, -40), p.shade(0, -40, 0, -96, [(0, '#d8a86b'), (1, '#a9713c')]))
        slab(p, rect(-61, -43, 61, -38), KRAFT, step=1.4, off=(0, -1.4))
        slab(p, rect(-34, -22, 34, 66), RED, step=1.4, off=(1.4, -1.2), ribs=.05)
        for x in (-20, 0, 20):
            p.disc(x, 66, 2.6, None, edge='#5c6b80', ew=1.2)
        day = int(max(0, u - .1) / .24)
        for n in range(3, -1, -1):
            p.poly(rect(-30 + n * .6, -18 - n * .6, 30 + n * .6, 48 - n * .6), WHITE_, edge='#c9b48a', ew=.3)
        words(p, 'AUG 2015', 0, 53, 8, WHITE_)
        words(p, str(min(31, 16 + day)), 0, -4, 46, PRUSS)
        k = cl(((u - .1) % .24) / .10) if u > .1 else 0
        a, b, c = (4, -8), (12, -15), (28, 8)
        p.line([a, (mix(a[0], b[0], cl(k * 2.4)), mix(a[1], b[1], cl(k * 2.4)))], '#2f8f4e', 4.6)
        if k > .42:
            q = cl((k - .42) / .58)
            p.line([b, (mix(b[0], c[0], q), mix(b[1], c[1], q))], '#2f8f4e', 4.6)
        for n in range(max(0, day - 4), day):                                                         # torn-off pages flutter down
            v = u - .1 - .24 * (n + 1)
            if 0 < v < 1.6:
                x, y = (22 if n % 2 else -22) * v * 1.5, 14 - 70 * v * v - 10 * v
                with p.at(x, max(y, -84 + n % 3), 60 * v * (1 if n % 2 else -1), .9 - .3 * cl(v)):
                    p.poly(rect(-29, -32, 31, 30), '#7a4e28', .25)
                    p.poly(rect(-30, -30, 30, 32), WHITE_, edge='#c9b48a', ew=.4)
                    words(p, str(16 + n), 0, -14, 40, '#8fa4d8')
        person(p, 42, -74, 50, BLUE, '#22304c', .3, face=-1, arms=(34 + 14 * math.sin(tt * 13), -40), walk=.4, cap='#22304c')
        p.line([(25.6, -34.4), (22.4, -24)], '#2f8f4e', 1.8)
        person(p, -44, -78, 50, '#3a8f5c', '#22304c', .3, face=1, arms=(10, -20), walk=.4, cap='#22304c')
        with p.at(-26, -48, 8):
            slab(p, rect(-9, -6, 9, 7), '#f4b324', off=(.8, -.8), ribs=0)
            p.poly(rect(-7.6, -4.6, 7.6, 5.8), WHITE_)
            for m in range(4):
                p.line([(-6, 3.6 - 2.3 * m), (-6 + 11 * cl(u * 1.4 - .3 * m), 3.6 - 2.3 * m)], '#1d46b4', .7)


def handover(f, u):
    """Second half of line 18: one coin comes off, another goes on."""
    tt = beat(f.t)
    f.view(0, 55.5, 29 + 1.4 * u)
    plate(f, '#8d5a2a', '#5f3a1a', '#ffd98a', k=.12, seed=7)
    f.art(shaft())
    ang = 1.6 * math.sin(tt * 2)
    with f.world() as p:
        p.lamp(10, 76, 40, '#ffe2a0', .5)
        works(p, tt)
        gear(p, -8.2, 70.5, 5.2, 18, tt * 1.2, GOLD_)
        gear(p, 1.6, 71.6, 4.4, 15, -tt * 1.2 + .1, '#e9a03a')
        gear(p, 9.2, 70.6, 3.4, 12, tt * 1.2, GOLD_)
    f.art(dark('pendulum'), 1.8, PIVOT - 9.6, ang, a=.45)
    k, j = ss((u - .05) / .45), ss((u - .55) / .4)
    with f.world() as p:
        for s_ in (-1, 1):                                                             # planks
            slab(p, rect(s_ * 14 - 7, 42.4, s_ * 14 + 7, 44.6), KRAFT, step=.7)
            p.line([(s_ * 19, 42), (s_ * 19, 20)], '#ecc48d', 1.0)
        with p.at(0, PIVOT - 8, ang):
            pendulum_paint(p)
            stack(p, -2.6, SHELF + .1, 5 if k <= 0 else 4, 2.3, seed=2)
            if j >= 1:
                stack(p, 2.7, SHELF + .1, 1, 2.3, seed=8)
        a = (mix(-2.6, -9.6, k), 62 + 5 * math.sin(math.pi * k) - 3 * k)
        b = (mix(10, 2.7, j), 60 + 5 * math.sin(math.pi * j) - 1 * j)
        if k > 0:
            stack(p, *a, 1, 2.3, turn=14 * math.sin(k * 6))
        if j < 1:
            stack(p, *b, 1, 2.3, turn=-14 * math.sin(j * 6))
        person(p, -13.6, 44.6, 17.5, BLUE, '#22304c', .4, face=1, arms=(18 + 16 * (1 - k), 2), walk=.4, cap='#22304c')
        person(p, 14.6, 44.6, 17.5, '#3a8f5c', '#22304c', .4, face=-1, arms=(8 + 18 * j, -8), walk=.4, cap='#22304c')
        slab(p, rect(-16.4, 44.6, -7.6, 48.4), RED, off=(.6, -.6), ribs=0)
        words(p, 'COINS', -12.0, 45.6, 1.8, WHITE_)
    label(f, 'ONE OFF, ONE ON', 540, 250, 62, -2, cl(u / .2))


@functools.lru_cache(None)
def stairs_dark():
    return soft(stairs(), 1.4)


# --- the bell ------------------------------------------------------------------------------------------------------------------------
@functools.lru_cache(None)
def lid():
    def paint(p):
        with p.clip(rect(-34, 144.2, 34, 199)):
            top_paint(p)
    return Art(-34, 143, 34, 199, 17, paint, grain=.05, seed=4)


@functools.lru_cache(None)
def lid_dark():
    return soft(lid(), 1.2)


@functools.lru_cache(None)
def bell_art():
    def paint(p):
        out = [(-15, 0), (15, 0), (14.4, 2.4), (11.6, 6), (10.2, 12), (9.0, 18), (7.2, 21.6), (3.4, 23.4), (-3.4, 23.4), (-7.2, 21.6), (-9.0, 18), (-10.2, 12), (-11.6, 6), (-14.4, 2.4)]
        out = curve(out[1:], 7, False) + [(-15, 0)]
        p.poly(out, p.shade(-15, 0, 15, 0, [(0, '#8a6a2c'), (.22, '#f0cf7c'), (.45, '#c49a44'), (.75, '#8a6526'), (1, '#4f360f')]), edge='#3a260a', ew=.3)
        with p.clip(out):
            for y in (2.8, 4.0, 15.6, 17.4, 18.4):
                p.line([(-16, y), (16, y)], '#4f360f', .4, .8)
                p.line([(-16, y + .4), (16, y + .4)], '#ffe9b0', .22, .8)
            p.poly(curve([(-9, 5), (-8, 16), (-5.6, 20), (-6.6, 12)], 8), '#fff6d0', .35)
        p.disc(0, 0, 15, '#2f1f08', squash=.10)
        p.box(-4, 23, 4, 26, '#8a6526', edge='#3a260a', ew=.3, r=.6)
    return Art(-16, -2.4, 16, 27, 28, paint, grain=.04, seed=5)


def bell(f):
    """Line 20: the roof comes off like a lid."""
    t, tt = f.t, beat(f.t)
    u = f.since(22)
    lift = eo(cl((u + .05) / .8))
    strikes = (1.25, 2.6)
    hit = max([math.exp(-(u - s_) * 3.2) for s_ in strikes if u >= s_] or [0])
    f.view(1.6 * hit * math.sin(t * 70) * .15, 147 + 4 * lift, mix(14.5, 15.5, lift))
    plate(f, '#a48ae8', '#ffc4a0', '#fff', k=.22, seed=13)
    with f.world() as p:
        for n, (x, y, s_) in enumerate(((-28, 176, .9), (29, 160, 1.), (-30, 140, .8))):
            paper_cloud(p, x, y + .6 * math.sin(tt + n), s_, '#fff3f0', 40)
        # the open bell room
        p.poly(rect(-28, 128, 28, 146), '#5f3a1a')
        for s_ in (-1, 1):
            slab(p, rect(s_ * 25 - 2, 128, s_ * 25 + 2, 168), KRAFT, step=.9, off=(.7, -.6))
        slab(p, rect(-27.4, 166, 27.4, 171), '#3a8f5c', step=.9, off=(.8, -.8), edge='#1d5534', ribs=.08)
        p.line([(0, 167), (0, 161)], '#5c6b80', 2.2)
        for n in range(4):
            q = u - strikes[0] - .10 * n if u < strikes[1] else u - strikes[1] - .10 * n
            if 0 < q < 1.1:
                p.disc(0, 146, 14 + 34 * q, None, .9 * (1 - q / 1.1), edge=('#fff6d0', YEL)[n % 2], ew=1.0)
    f.art(bell_art(), 0, 159, 1.6 * hit * math.sin(t * 40), pivot=(0, 25))
    with f.world() as p:
        # hammer
        nearest = min((abs(u - s_), u - s_) for s_ in strikes)[1]
        a = 34 * (ss((-nearest) / .30) if nearest < 0 else 1 - math.exp(-nearest * 5))
        with p.at(24, 151, a * 1.0):
            p.line([(0, 0), (-5, -14)], '#5c6b80', 1.5)
            p.box(-9.2, -17.4, -3.2, -12, '#3d4a63', edge=WHITE_, ew=.3, r=1)
            pin(p, 0, 0, 1.2)
        # the wall of arches in front, and people for size (the real bell is 7.2 feet high)
        slab(p, rect(-29, 122, 29, 131), STONE, step=1., off=(1, -.8))
        for x in np.arange(-26, 27, 5.2):
            p.poly(pointed(x - 1.8, x + 1.8, 123, 129.6), '#9a7436', .8)
        for x in np.arange(-28, 29.5, 2.8):
            p.poly([(x - .8, 131), (x + .8, 131), (x, 132.8)], GOLD_, edge='#8a5208', ew=.1)
        person(p, -20.4, 131, 18, BLUE, '#22304c', .3, face=1, arms=((80, 76) if hit > .15 else (-60, -110)), walk=.5, cap='#22304c')
        slab(p, rect(-31, 80, 31, 122), STONE, step=1., off=(1, -.8))
    f.art(dial(), 0, 100)
    with f.world() as p:
        hands(p, 0, 0, 100)
    y = 27 * lift + .5 * math.sin(tt * 3)
    lay(f, lid(), lid_dark(), 1.5 * lift, 144 + y, turn=-5 * lift, pivot=(0, 144), drop=(3, -2), dark=.3)
    x, yy = f.px(0, 146)
    label(f, 'BIG BEN', x, yy + 10, 74, -3, f.k(22, .75, .25), '#d42f1c')


# --- the end ---------------------------------------------------------------------------------------------------------------------------
def too_fast(f):
    """Lines 21 and 22: the clock races, a coin comes off, and the hand is back where the film began."""
    i, t = f.i, f.t
    u, v = f.since(23), f.since(24)
    k = f.k(24, .55, .6)
    f.view(0, PIVOT, 8)
    hero(f, 8., PIVOT)
    if i == 23:
        p_ = 2 * math.pi * u / mix(4, .9, cl(u / 1.0))
        ang, minutes = 9 * math.cos(beat(p_, 6)), 596 + 260 * cl(u / 1.8) ** 1.6
        f.shake(3 * cl(u))
    else:
        ang = 9 * math.cos(2 * math.pi * (beat(t, 24)) / 4.) if v > .5 else 9 * math.cos(2 * math.pi * beat(v, 24) / 1.2)
        minutes = mix(856, 1316, ss(v / .9))
    shown = f.k(24, .30, .02)
    model(f, 6 if shown < 1 else 5, ang, minutes)
    door_open(f)
    street(f)
    reach = f.k(24, 0, .28) if i == 24 else f.k(23, .9, .5) * .0
    tt = beat(t)
    hx, hy = 41.5 + 1.0 * math.sin(tt * 1.9), 61 + 1.2 * math.sin(tt * 2.6)
    if i == 24 and v < .30:
        x, y = mix(72, 1, ss(v / .28)), mix(66, 62, ss(v / .28))
        pinch(f, x, y, -9, .92, coin=False, coin_scale=.45)
    elif i == 24:
        pinch(f, mix(1, hx, k), mix(62, hy, k), -9 + 1.5 * math.sin(tt * 2.1), .92, coin_turn=6 * math.sin(tt * 1.4), coin_scale=mix(.45, COIN, k))
    if i == 23:
        label(f, 'TOO FAST', 540, 300, 100, -3, f.k(23, .5, .25), '#d42f1c')
    slogan(f, f.k(24, .75, .5)) if i == 24 else None


SHOTS = [(0, lambda f: (opening(f, cl(f.t / 3)), slogan(f, 1 - f.k(0, 1.5, .5)))), (1, late), (3, astronomer), (4, late), (7, gears), (10, cutting), (11, two_threads), (12, loupe),
         (13, cutting), (14, pocket_shot), (15, on_the_shelf), (16, swings), (18, caught_up), (19, radio), (20, climbing), (22, bell), (23, too_fast)]


def draw(f):
    [fn for first, fn in SHOTS if first <= f.i][-1](f)


def cover(f):
    f.t = 0.
    opening(f, 0)
    slogan(f)


def sound(m):
    at = m.at
    m.score('carnival', 0, at(3), .9)
    m.score('dream', at(3), at(4), .5)
    m.score('carnival', at(4), at(13) + 1.1, 1.)
    m.score('lounge', at(14), at(19), .9)
    m.score('office', at(19), at(22), .7)
    m.score('carnival', at(22), m.seconds, .8)
    snip = lambda f0=5200: (m.tick(f0) + .8 * np.pad(m.tick(f0 * .72), (900, 0))[:len(m.tick(f0))]) * .9
    paper_ = lambda d=.35, lo=900, hi=7000: m.whoosh(d, lo, hi)
    k = 0
    while k * 1. < m.seconds:                                                          # the clock never stops for long
        if not at(3) < k < at(4) and not at(13) + 1.0 < k < at(14):
            m.fx(m.knock(620 if k % 2 else 470), k, .16, .5 if k % 2 else -.5)
        k += 1
    m.fx(m.bell(2.2, 392), 0, .5)
    m.fx(paper_(.5), .1, .3)
    m.fx(m.rush(2.2, 300, 1500), .1, .05)
    m.fx(m.groan(1.2, 90, 80), at(1) + .4, .2)
    m.fx(m.ping(84, .7), at(1) + .3, .3)
    m.fx(m.ping(79, .7), at(1) + 1.0, .3)
    for n in range(9):
        m.fx(m.tick(1500 + 90 * n), at(2) + .1 + n * .13, .45, n / 5 - .8)
    m.fx(m.whoosh(1.2, 300, 3000), at(2), .35)
    m.fx(m.boom(1.2, 60), at(2) + 1.25, .5)
    m.fx(paper_(.6, 500, 5000), at(3) - .05, .5)
    m.fx(m.crowd(2.2), at(3) + .1, .10)
    m.fx(m.knock(150), at(3) + .62, .7)
    m.fx(m.ping(91, 1.4), at(3) + 1.9, .35)
    for line in (4, 7, 10, 14):                                                         # a sign swings down
        m.fx(paper_(.4, 500, 6000), at(line) - .05, .45)
        m.fx(m.knock(240), at(line) + .34, .6)
    m.fx(m.whoosh(.5, 200, 2500), at(4) + .4, .4)
    m.fx(m.groan(.9, 120, 160), at(5) + 1.15, .5)
    m.fx(m.clank(520), at(5) + 1.65, .4)
    m.fx(m.ping(88, 1.), at(5) + 1.7, .4)
    m.fx(m.whoosh(1.3, 250, 4000), at(6), .5)
    for line, d in ((6, 1.12), (9, 2.5), (13, 1.7)):                                     # red paint
        m.fx(paper_(.18, 700, 6000), at(line) + d, .8, -.4)
        m.fx(paper_(.18, 700, 6000), at(line) + d + .16, .8, .4)
        m.fx(m.boom(.8, 70), at(line) + d + .16, .5)
    for n in range(14):
        m.fx(m.clank(900 + 60 * (n % 3)), at(7) + .1 + n * .13, .06, (n % 5 - 2) * .3)
    m.fx(m.whoosh(.35, 300, 2000, False), at(8) - .02, .5)
    m.fx(m.boom(1.6, 46), at(8) + .3, 1.)
    m.fx(m.clank(210), at(8) + .3, .7)
    m.fx(m.groan(1.2, 70, 60), at(8) + .4, .5)
    m.fx(snip(), at(9) + .92, 1.3)
    m.fx(m.clank(1500), at(9) + 1.0, .4, .4)
    for n in range(10):
        m.fx(m.tick(1200 + 120 * n), at(9) + 1.5 + n * .11, .5)
    sawing = lambda d: m.rush(d, 1400, 6000) * (.35 + .65 * abs(np.sin(2 * np.pi * 1.75 * np.arange(int(d * 48000)) / 48000)))
    m.fx(sawing(.8), at(10) + 1.4, .30)
    m.fx(sawing(1.1), at(13), .34)
    m.fx(m.crack(), at(13) + 1.13, .4)
    m.fx(m.whoosh(.36, 200, 1800, False), at(13) + 1.15, .5)
    m.fx(m.boom(2.2, 38), at(13) + 1.51, 1.2)
    m.fx(m.clank(160), at(13) + 1.51, .9)
    m.fx(m.rush(1.0, 300, 2200), at(13) + 1.55, .12)
    for n in range(4):
        m.fx(m.knock(700), at(11) + .3 + n * .56, .5, .6)
        if n < 3:
            m.fx(m.knock(420), at(11) + .4 + n * .83, .5, -.6)
    m.fx(m.whoosh(.5, 500, 5000), at(12), .4)
    m.fx(m.ping(96, 1.), at(12) + .55, .3)
    m.fx(m.whoosh(.4, 1500, 7000, False), at(12) + 1.7, .4)
    m.fx(m.rush(.7, 900, 4000), at(14) + .5, .10)
    m.fx(m.ping(91, 1.6), at(14) + 1.25, .5)
    m.fx(m.ping(95, 1.2), at(14) + 1.36, .4)
    coin = lambda t, g=.5, v=0.: (m.fx(m.clank(2300), t, .55 * g, v), m.fx(m.ping(98, .8), t, .6 * g, v), m.fx(m.clank(2100), t + .07, .25 * g, v))
    coin(at(15) + .95, .9)
    for n in range(4):
        m.fx(m.groan(.5, 300, 260), at(16) + .2 + n * 1.02, .10, -.5)
        m.fx(m.groan(.45, 380, 330), at(16) + .1 + n * .86, .10, .5)
    m.fx(m.crowd(2.6), at(16), .08)
    m.fx(m.ping(76, .9), at(17) + .5, .4, -.4)
    m.fx(m.ping(83, .9), at(17) + .9, .4, .4)
    coin(at(18) + .55, .9)
    m.fx(m.whoosh(1.4, 400, 5000), at(18) + .7, .3)
    m.fx(m.ping(88, 1.4), at(18) + 2.0, .45)
    m.fx(m.bell(2.4, 311), at(19) + .05, .5, -.5)
    m.fx(m.bell(2.4, 311), at(19) + 2.0, .4, -.5)
    for n in range(6):
        m.fx(m.ping(91, .16), at(19) + .9 + n * .37, .4, .5)
    m.fx(m.alarm(.5, 520), at(19) + 3.3, .4)
    for n in range(9):
        m.fx(m.knock(260 + 30 * (n % 2)), at(20) + n * .16, .4, (n % 3 - 1) * .4)
    coin(at(20) + 1.75, .5, -.4)
    coin(at(20) + 2.3, .5, .4)
    for n in range(6):
        m.fx(paper_(.2, 900, 7000), at(21) + .18 + n * .24, .5, (n % 2 - .5))
    m.fx(m.whoosh(.8, 200, 3000), at(22) - .05, .4)
    for d, g in ((1.25, 1.3), (2.6, .6)):
        if at(22) + d < m.seconds:
            m.fx(m.bell(3.2, 165), at(22) + d, g)
            m.fx(m.boom(1.4, 60), at(22) + d, .5 * g)
    for n in range(16):
        m.fx(m.tick(1300 + 40 * n), at(23) + .2 + 1.4 * (n / 16) ** .7, .5)
    coin(at(24) + .30, .8)
    m.fx(paper_(.5), at(24) + .6, .4)
