"""Twelve wrong roofs, and the ball."""
from .props import *
from .part1 import snow
from .part2 import clockface, jackhammer, rain_, stacks, table


def pencil(p, x, y, turn, s=1., tone=GOLD):
    """A pencil with its point at x, y."""
    with p.at(x, y, turn, s):
        p.poly([(0, 0), (34, 11), (34, -11)], '#f0d2a8')
        p.poly([(0, 0), (12, 4), (12, -4)], PLUM)
        p.box(34, -11, 250, 11, tone)
        p.box(34, -3.5, 250, 3.5, mix_hex(tone, SNOW, .4))
        p.box(250, -11, 268, 11, GREY)
        p.box(268, -11, 292, 11, CORAL, r=4)


def ruler(f, i):
    """A plastic ruler bends, and the pencil follows it."""
    u = f.since(i)
    cam(f, (0, -30, 1.15), (30, 0, 1.0), u, 4)
    back(f, (0, '#1f7a6d'), (1, '#8fd6c4'))
    easel_sheet(f, 0, 0, 1650, 860, -2, SNOW, 22, False)
    b = ss((u - .6) / 1.1)
    arcx = np.linspace(0, 1, 40)
    line = lambda k: [(mix(-620, 560, v) - 90 * k * math.sin(math.pi * v), -210 + 210 * v * (1 - k) + 560 * k * math.sin(math.pi * v * .62) ** .9) for v in arcx]
    pts = line(b)
    k = cl((u - 1.9) / 1.4)
    with sheet(f, 0, dark=0, rim=0) as p:
        for n in range(3):
            q = line([.45, .7, 1.][n])
            p.line([(x + 30, y - 46) for x, y in q][:max(2, int(40 * cl(k * 3 - n)))] if k * 3 > n else [(0, -2000), (1, -2000)], '#2b2346', 7, .45 + .25 * n)
    with sheet(f, 18, 14) as p:
        p.line(pts, '#bfe8f2', 54, .88, round_=False)
        p.line([(x, y + 20) for x, y in pts], SNOW, 6, .8)
        for n in range(1, 39):
            (x0, y0), (x1, y1) = pts[n], pts[n + 1]
            d = math.hypot(x1 - x0, y1 - y0) or 1
            nx, ny = -(y1 - y0) / d, (x1 - x0) / d
            ln = 24 if n % 5 == 0 else 13
            p.line([(x0 - nx * 26, y0 - ny * 26), (x0 - nx * (26 - ln), y0 - ny * (26 - ln))], '#12404a', 3)
    with sheet(f, 20, 18) as p:
        x, y = pts[0]
        hand(p, x - 60, y - 6, 1.05, 14, '#33406b', pose='grip')
        x, y = pts[-1]
        hand(p, x + 62, y - 20 * b, 1.05, 180 - 60 * b, '#33406b', pose='grip', flip=1)
    if k > 0:
        x, y = [(a + 30, c - 46) for a, c in line(1.)][min(39, int(39 * cl(k * 3 - 2)))]
        with sheet(f, 20) as p:
            pencil(p, x, y, -52 + 5 * math.sin(f.t * 9), 1.15)
    lamps(f, '#c4cfcc', [(900, 420, 1000, '#fff6de', .4)])


def paper_plane(p, x, y, s, turn):
    with p.at(x, y, turn, s):
        p.poly([(90, 0), (-70, 52), (-44, 4)], SNOW)
        p.poly([(90, 0), (-44, 4), (-62, -34)], '#cdbfe0')
        p.poly([(90, 0), (-44, 4), (-50, -12)], '#a493c4')


def london(f, i):
    """The curve flies over the sea as a paper plane; rows of engineers start to count."""
    u = f.since(i)
    cam(f, (0, 30, 1.0), (0, -20, 1.1), u, 4)
    back(f, (0, '#3a4a78'), (.55, '#9a8fb0'), (1, '#e0b9a8'))
    with sheet(f, 8) as p:                                                             # the city in the window
        for x, w, h in ((-820, 120, 210), (-660, 150, 150), (-470, 90, 250), (-330, 190, 140), (120, 170, 160), (330, 80, 230), (450, 200, 130), (700, 160, 190)):
            p.box(x - w / 2, -100, x + w / 2, h, '#6d6790')
        p.box(-76, -100, -4, 330, '#5d5782')
        p.poly([(-84, 330), (4, 330), (-40, 430)], '#5d5782')
        p.disc(-40, 268, 29, BUTTER)
        p.line([(-40, 268), (-40, 288)], PLUM, 4)
        p.line([(-40, 268), (-26, 262)], PLUM, 4)
    with sheet(f, 12) as p:
        for n in range(5):
            p.box(-980 + 480 * n, -200, -950 + 480 * n, 600, '#4b2b4a')
        p.box(-1000, 470, 1000, 600, '#4b2b4a')
        p.box(-1000, -240, 1000, -90, '#4b2b4a')
    v = cl((u - .05) / 1.5)
    if v < 1:
        x, y = mix(-1050, 60, v), mix(380, 40, v) + 120 * math.sin(math.pi * v)
        with sheet(f, 22) as p:
            p.line([(x - 200 - 30 * n, y + 30 - 8 * n + 20 * math.sin(n)) for n in range(12)], SNOW, 4, .5, dash=[18, 14])
            paper_plane(p, x, y, 1.25, -14 + 10 * math.cos(math.pi * v))
    for row in range(2):
        y, s = (-150, 250) if row == 0 else (-330, 330)
        xs = (-620, -210, 210, 620) if row == 0 else (-800, -300, 200, 700)
        with sheet(f, 14) as p:
            for n, x in enumerate(xs):
                a = math.sin(f.t * (7 + n) + n)
                person(p, x - 40, y - 60, s, 1, (SNOW, '#dfe6ee', CREAM, '#cfd9ea')[n], '#3a3f63', hair=('#33202a', '#6b4327', '#8d8087', '#1f1620')[(n + row) % 4], sit=True, arms=((-35, -8 + 7 * a), (-55, -12 - 6 * a)))
                w = s * .55
                p.box(x - 10, y + s * .05, x + w * 1.35, y + s * .10, '#c98a4a')
                p.box(x + w * 1.1, y - s * .6, x + w * 1.2, y + s * .05, '#8a5536')
                p.box(x + w * .3, y + s * .10, x + w * 1.0, y + s * .14, SNOW)
                p.box(x + w * .45 + 10 * a, y + s * .14, x + w * .95 + 10 * a, y + s * .18, '#e6c36a', r=3)
                p.line([(x + w * 1.25, y + s * .10), (x + w * 1.35, y + s * .42), (x + w * 1.0, y + s * .50)], PLUM, 5)
                p.poly([(x + w * .9, y + s * .44), (x + w * 1.12, y + s * .56), (x + w * 1.15, y + s * .42)], (CORAL, TEAL, GOLD, VIOLET)[n])
    lamps(f, '#b7aecb', [(960, 640, 900, '#ffe6b4', .5)], .1)
    sign(f, 'LONDON', 1560, 130, 76, cl((u - .3) * 3), CREAM, WINE)


def egg(f, i):
    """An egg carries a stack of books; its shell is cut open so that we see how thin it is."""
    u = f.since(i)
    cam(f, (0, 0, 1.), (0, -20, 1.12), u, 3.5)
    back(f, (0, '#f29a5c'), (1, '#ffe3a1'))
    with sheet(f, 8, dark=.3) as p:
        p.disc(0, -40, 430, '#ffd08a')
    table(f, '#a8433f', -270)
    E = lambda s: curve([(0, 205 * s), (92 * s, 130 * s), (142 * s, 0), (118 * s, -120 * s), (0, -172 * s), (-118 * s, -120 * s), (-142 * s, 0), (-92 * s, 130 * s)], 10)
    with sheet(f, 18, 16) as p:
        with p.at(0, -98):
            p.poly(E(1), p.shade(-120, 120, 120, -120, [(0, SNOW), (.6, '#f6dfc4'), (1, '#c99f88')]))
            k = ss((u - 1.2) / .8)
            if k > 0:                                                                  # a window in the shell
                hole = [(a * .78 * k + 12, b * .74 * k) for a, b in curve([(0, 190), (60, 130), (110, 150), (125, 20), (150, -60), (70, -110), (20, -170), (-60, -120), (-140, -60), (-95, 30), (-120, 120), (-50, 130)], 2)]
                p.poly(hole, '#7a3c4a')
                with p.clip(hole):
                    p.disc(14, -50, 92, GOLD)
                    p.disc(-4, -28, 30, BUTTER)
                p.poly(hole, None, edge=SNOW, ew=9)
    drop = cl((u - .25) / .45)
    with sheet(f, 16) as p:
        y0 = 104 + 520 * (1 - drop * drop) + 4 * math.sin(f.t * 30) * math.exp(-5 * max(0, u - .7)) * (u > .7)
        for n in range(6):
            w = 190 - 12 * ((n * 7) % 4)
            p.box(-w, y0 + 42 * n, w, y0 + 42 * n + 38, (TEAL, VELVET, NAVY, VIOLET, EARTH, LAGOON)[n], r=5)
            p.box(-w + 12, y0 + 42 * n + 8, w, y0 + 42 * n + 30, CREAM) if n % 2 else p.line([(-w + 30, y0 + 42 * n + 19), (w - 40, y0 + 42 * n + 19)], GOLD, 4)
    with sheet(f, 10) as p:                                                            # the load runs down the shell
        for e in (-1, 1):
            for n in range(5):
                v = ((u * .6 + n / 5) % 1) if u > .9 else 0
                if v:
                    a = mix(.25, 2.75, v)
                    p.disc(e * 166 * math.sin(a) * (1 + .05 * math.cos(a)), -98 + 200 * math.cos(a), 11, VELVET, math.sin(math.pi * v))
    lamps(f, '#e6d2c6', [(960, 480, 800, '#fff3cc', .35)])


def shoe(p, x, y, s, face=1, tone=ROSE):
    """A ballet shoe on its point."""
    with p.at(x, y, 0, s, sx=s * face):
        p.poly(curve([(-15, 0), (15, 0), (24, 60), (30, 120), (-22, 120), (-24, 60)], 8), tone)
        p.poly([(-15, 0), (15, 0), (18, 16), (-18, 16)], mix_hex(tone, SNOW, .35))
        p.line([(-22, 118), (28, 150), (-20, 176), (24, 204)], mix_hex(tone, SNOW, .2), 9)
        p.line([(28, 118), (-20, 150), (24, 176), (-16, 204)], mix_hex(tone, SNOW, .2), 9)


def toes(f, i):
    """The sails on their points: three big shells sway on ballet shoes."""
    u = f.since(i)
    cam(f, (0, 30, .96), (0, -10, 1.06), u, 4)
    back(f, (0, '#2c1746'), (1, '#b2487a'))
    floor(f, -300, '#5a1f4a', 8)
    for n, (x, s, ph) in enumerate(((-560, .78, 0.), (30, 1.12, 1.3), (600, .74, 2.2))):
        sw = 5.5 * math.sin(f.t * 1.7 + ph) * (.5 + .7 * ss((u - 1.5) / 1.))
        with sheet(f, 20, 18) as p:
            with p.at(x, -300, sw):
                shoe(p, -70 * s, 0, .78 * s, -1)
                shoe(p, 76 * s, 0, .78 * s, 1)
                y0 = 150 * s
                outer = curve([(-92, y0 / s), (-170, 190), (-180, 330), (-90, 500), (60, 610), (210, 640)], 12, False)
                inner = curve([(210, 640), (190, 520), (150, 400), (108, 280), (96, y0 / s)], 10, False)
                pts = [(a * s, b * s) for a, b in outer + inner]
                p.poly(pts, mix_hex(SNOW, LILAC, .08 * n))
                for v in np.linspace(.08, .92, 9):
                    q = pts[int(v * len(outer))]
                    p.line([(0, y0), q], '#cdb6d8', 4 * s, .8)
                p.poly([(a * s, b * s) for a, b in inner] + [(70 * s, y0), (60 * s, 300 * s), (110 * s, 470 * s)], '#a98fbe')
        with sheet(f, 0, dark=0, rim=0) as p:
            for e in (-70, 76):
                p.disc(x + e * s, -302, 30 * s * (1 + .3 * math.sin(f.t * 5 + n)), GOLD, .55, squash=.3)
    lamps(f, '#8f77a8', [('cone', 960, -140, 1000, 860, 620, '#ffe7c0', .75), ('cone', 200, -100, 420, 860, 360, '#ffb0c8', .5), ('cone', 1720, -100, 1560, 860, 360, '#b0c4ff', .5)], .1)
    dust(f, 36)


def bend(f, i):
    """One wall, cut like a slice: the load wants to fold it in the middle."""
    u = f.since(i)
    cam(f, (-60, 0, 1.04), (40, 0, 1.12), u, 3.4)
    back(f, (0, '#14506a'), (1, '#4fb0b4'))
    b = ss((u - 1.3) / 1.2)
    sh = 3 * math.sin(f.t * 40) * b
    spine = [(mix(-260, 330, v ** 1.25) - 170 * b * math.sin(math.pi * v) + sh * math.sin(math.pi * v), -300 + 760 * v - 120 * b * v) for v in np.linspace(0, 1, 40)]
    with sheet(f, 22, 20) as p:
        L, Rr = [], []
        for n, (x, y) in enumerate(spine):
            a, c = spine[max(0, n - 1)], spine[min(39, n + 1)]
            d = math.hypot(c[0] - a[0], c[1] - a[1])
            nx, ny = -(c[1] - a[1]) / d, (c[0] - a[0]) / d
            w = mix(62, 34, n / 39)
            L.append((x + nx * w, y + ny * w))
            Rr.append((x - nx * w, y - ny * w))
        p.poly(L + Rr[::-1], CONC)
        with p.clip(L + Rr[::-1]):
            r = np.random.default_rng(5)
            for a, c_, e in r.random((170, 3)):
                n = int(a * 39)
                x, y = mix(L[n][0], Rr[n][0], c_), mix(L[n][1], Rr[n][1], c_)
                p.disc(x, y, 3 + 8 * e, (CONC2, '#d8cfc6', '#7d736e')[int(e * 9) % 3])
            for s_ in (.22, .78):
                p.line([(mix(a[0], c_[0], s_), mix(a[1], c_[1], s_)) for a, c_ in zip(L, Rr)], '#a8553a', 8)
        if b > .1:                                                                     # cracks open on the stretched side
            for n in (15, 18, 21, 24):
                x, y = Rr[n]
                p.poly([(x + 6, y + 13 * b), (x + 6, y - 13 * b), (x - 64 * b, y + 5)], PLUM)
        p.box(-400, -360, -110, -292, GRAN)
    with sheet(f, 14) as p:
        for n in range(6):
            v = 6 + 6 * n
            x, y = spine[v]
            q = 16 * math.sin(f.t * 6 + n)
            x += 40
            p.line([(x + 30, y + 190 + q), (x + 30, y + 100 + q)], GOLD, 20, round_=False)
            p.poly([(x - 2, y + 108 + q), (x + 62, y + 108 + q), (x + 30, y + 58 + q)], GOLD)
    with sheet(f, 14) as p:
        person(p, -700, -330, 210, 1, AMBER, '#2b3a66', helmet=CREAM, arms=((38 + 30 * b, 80), (-98 + 120 * b, -104 + 170 * b)), lean=-9 * b)
        person(p, 640, -330, 210, -1, CORAL, '#2b3a66', helmet=CREAM, arms=((50, 75), (-98, -104)))
    floor(f, -330, '#2b4a5a', 8, boards=False)
    lamps(f, '#c3cdd0', [(960, 420, 900, '#fff6de', .4)])


def roofline(kind, w=880, h=420):
    """Side views of roofs that failed. Returns a list of outlines."""
    out = []
    for n, (x0, x1, hh) in enumerate(((0, .28, .55), (.20, .60, 1.), (.50, .82, .78), (.74, 1., .55))):
        a, b = x0 * w - w / 2, x1 * w - w / 2
        v = np.linspace(0, 1, 30)
        if kind == 'parabola':
            y = 4 * v * (1 - v)
            x = a + (b - a) * v
        elif kind == 'ellipse':
            y = np.sqrt(np.clip(1 - (2 * v - 1) ** 2, 0, 1))
            x = a + (b - a) * v
        else:
            y = np.sin(math.pi * v) ** .8
            x = a + (b - a) * (v + .2 * y)
        out.append([(p, q * hh * h) for p, q in zip(x, y)])
    return out


def stamp(f, text, x, y, size, k, turn=-9, tone=VELVET):
    if k <= 0 or f.clean:
        return
    e = 1 + 1.6 * (1 - eo(k))
    w = f.s.width(text, size, 'Alfa Slab One') + size * .8
    with sheet(f, 14, screen=True, a=min(1, k * 3)) as p:
        with p.at(x, y, turn, e):
            p.box(-w / 2, -size * .72, w / 2, size * .72, tone, r=12)
            p.box(-w / 2 + 12, -size * .72 + 12, w / 2 - 12, size * .72 - 12, None, edge=CREAM, ew=6, r=8)
            c = p.c
            c.select_font_face('Alfa Slab One')
            c.set_font_size(size)
            c.move_to(-c.text_extents(text)[4] / 2, size * .36)
            c.set_source_rgba(*col(CREAM))
            c.show_text(text)


def shapes(f, i):
    """Parabolas on the table, swept off; ellipses, swept off."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (0, 0, 1.06), u, 3.5)
    half = (f.q[i][1] - f.q[i][0]) * .5
    first_ = u < half
    back(f, *(((0, '#c7523f'), (1, '#f7b56c')) if first_ else ((0, '#5b3a8c'), (1, '#c98fd0'))))
    v = u if first_ else u - half
    kind = 'parabola' if first_ else 'ellipse'
    with sheet(f, 8, dark=.25) as p:
        for n in range(-9, 10):
            p.line([(n * 110, -600), (n * 110, 600)], SNOW, 2.5, .22)
            p.line([(-1000, n * 110), (1000, n * 110)], SNOW, 2.5, .22)
    off = ss((v - half + .22) / .2) if first_ else 0
    with sheet(f, 20, 18) as p:
        with p.at(-1700 * off, -170, -8 * off):
            p.box(-560, -76, 560, 0, GRAN)
            for n, o in enumerate(roofline(kind, 1000, 480)):
                g = grow(v, .05 + .08 * n, .4)
                pts = [(a, b * g) for a, b in o]
                p.poly(pts, mix_hex(SNOW, LILAC if not first_ else CORAL, .06 + .10 * (n % 2)))
                m = sum(a for a, _ in pts) / len(pts)
                for q in range(3, 28, 4):
                    p.line([(m, 0), pts[q]], '#cdb0b8', 4, .7)
    stamp(f, 'NO', *f.px(330, 130), 150, cl((v - half * .56) / .18))
    lamps(f, '#dccbd0', [(960, 440, 900, '#fff6de', .35)])
    sign(f, 'PARABOLAS' if first_ else 'ELLIPSES', 420, 130, 76, cl(v * 4), CREAM, WINE)


def steel(f, i):
    """The skin is cut away: a steel skeleton inside. He shakes his head."""
    u = f.since(i)
    cam(f, (-70, 0, 1.0), (60, 0, 1.06), u, 4)
    back(f, (0, '#1b2452'), (1, '#4f5fa8'))
    outer = curve([(-420, -300), (-470, -100), (-380, 130), (-160, 320), (160, 430), (430, 455)], 14, False)
    inner = curve([(430, 455), (330, 300), (230, 120), (150, -80), (120, -300)], 12, False)
    shape_ = outer + inner
    cut = .60 * ss((u - .35) / 1.2)
    with sheet(f, 20, 20) as p:
        p.poly(shape_, '#2a2444')
        with p.clip(shape_):                                                           # bones
            foot = (-150, -300)
            ribs = [outer[int(v)] for v in np.linspace(4, len(outer) - 3, 9)]
            for n, q in enumerate(ribs):
                truss(p, foot, q, 16, 30, 11, '#e0653a', 6)
            for v in (.34, .58, .82):
                p.line([(mix(foot[0], a, v), mix(foot[1], b, v)) for a, b in ribs], GOLD, 9)
        edge = mix(-620, 640, cut)
        keep = [(a, b) for a, b in shape_]
        with p.clip([(edge + 70 * math.sin(b * .02), b) for b in np.linspace(-700, 700, 50)] + [(1500, 700), (1500, -700)]):
            p.poly(keep, CONC)
            for v in np.linspace(.1, .95, 9):
                p.line([foot, outer[int(v * (len(outer) - 1))]], CONC2, 7, .8)
        pts = [(edge + 70 * math.sin(b * .02), b) for b in np.linspace(-420, 500, 40)]
        with p.clip(shape_):
            p.line(pts, SNOW, 16)
    with sheet(f, 20, 18) as p:
        sh = 9 * math.sin(f.t * 9) * ss((u - 2.4) / .3)
        person(p, 720, -400, 600, -1, '#33406b', '#1e2546', hair='#2a1a20', lean=sh * .25, arms=((15 + 8 * math.sin(f.t * 8) * (u > 2.4), 78), (-98, -104)))
    floor(f, -370, '#1a1f45', 6, boards=False)
    lamps(f, '#b6b6d6', [(760, 440, 860, '#ffeccc', .55)], .1)
    sign(f, 'STEEL INSIDE', 420, 150, 76, cl((u - 1.0) * 3), CREAM, WINE)


def molds(f, i):
    """A store full of moulds; every one has another shape, and the shelf never ends."""
    u = f.since(i)
    f.view(mix(-200, 420, ss(u / 4.2)), 0, 1.04)
    back(f, (0, '#8a5536'), (1, '#c98a4a'))
    r = np.random.default_rng(11)
    with sheet(f, 12) as p:
        for q in range(3):
            y = -330 + 290 * q
            p.box(-1700, y - 22, 1900, y, '#5c3528')
        for n in range(9):
            p.box(-1500 + 420 * n - 14, -600, -1500 + 420 * n + 14, 600, '#5c3528')
    tones = (MINT, CORAL, GOLD, SKYB, LILAC, CREAM, ROSE, LAGOON)
    for q in range(3):
        y = -330 + 290 * q
        with sheet(f, 14, 12) as p:
            for n in range(16):
                a, b, c_, d = r.random(4)
                x = -1480 + 210 * n + (20 if n % 2 else -5)
                if abs(x - f.cx) > 1100:
                    continue
                w, h = 74 + 12 * a, 110 + 90 * b
                pop = grow(u, .05 + .04 * ((n * 5 + q * 7) % 20), .35)
                o = [(x - w, y), (x - w, y + h * pop)] + [(x - w + 2 * w * v, y + pop * (h - (30 + 90 * c_) * math.sin(math.pi * v ** (.5 + 1.4 * d)))) for v in np.linspace(.08, .92, 16)] + [(x + w, y + h * pop * (.6 + .5 * a)), (x + w, y)]
                p.poly(o, tones[(n * 3 + q) % 8])
                for v in (.3, .7):
                    p.box(x - w, y + h * .3 * v, x + w, y + h * .3 * v + 7, mix_hex(tones[(n * 3 + q) % 8], PLUM, .35))
    with sheet(f, 22, 18) as p:
        x = f.cx - 560
        st = math.sin(f.t * 7)
        person(p, x, -470, 430, 1, AMBER, '#2b3a66', helmet=CREAM, step=.5 * st, arms=((30, 66), (20, 60)))
        o = [(x + 60, -190), (x + 60, -90)] + [(x + 60 + 150 * v, -90 - 50 * math.sin(math.pi * v ** .7)) for v in np.linspace(.08, .92, 12)] + [(x + 210, -110), (x + 210, -190)]
        p.poly(o, CORAL)
    lamps(f, '#d6c2b6', [(960, 420, 900, '#fff0cc', .4)])
    sign(f, 'NO TWO THE SAME', 960, 130, 84, cl((u - 1.6) * 3), CREAM, WINE)


def tape(p, pts, t, tone=CREAM, w=34):
    """A punched paper tape along a line."""
    p.line(pts, tone, w, round_=False)
    c = curve(pts, 4, False) if len(pts) < 20 else pts
    for n, (x, y) in enumerate(c[::2]):
        for e in (-1, 0, 1):
            if (n * 7 + e * 3 + int(t * 9)) % 3:
                p.disc(x, y + e * w * .28, w * .09, PLUM)


def machine(p, x, y, s, t, doors=5, tone='#b9c9c4', on=1.):
    """A computer of the nineteen-fifties: a row of cabinets, lamps, a console."""
    with p.at(x, y, 0, s):
        for n in range(doors):
            a = n * 150
            p.box(a, 0, a + 146, 360, mix_hex(tone, PLUM, .05 * (n % 2)))
            p.box(a + 12, 250, a + 134, 340, '#2a2f45', r=6)
            for q in range(5):
                for e in range(3):
                    lit = math.sin(t * (3 + q + n) + 5 * e + 2.3 * q * n) > .1
                    p.disc(a + 28 + 22 * q, 272 + 24 * e, 7, (GOLD, CORAL, MINT)[(q + e) % 3] if lit and on else '#4a5068')
            for q in range(4):
                p.box(a + 20, 30 + 48 * q, a + 126, 62 + 48 * q, mix_hex(tone, PLUM, .22), r=4)
        p.box(-6, 356, doors * 150 + 2, 372, mix_hex(tone, PLUM, .4))


def rent(f, i):
    """A rented machine behind glass, with a parking meter in front of it."""
    u = f.since(i)
    cam(f, (-40, 0, 1.06), (40, 10, 1.0), u, 3.5)
    back(f, (0, '#3f7a86'), (1, '#a8d4c8'))
    with sheet(f, 10) as p:
        for n in range(20):
            p.box(-1000 + 104 * n, -330, -996 + 104 * n, 600, '#35707c')
    with sheet(f, 18, 18) as p:
        machine(p, -700, -260, 1.28, f.t, 6)
    floor(f, -260, '#7a4a35', 8, '#c08a5c')
    with sheet(f, 18, 16) as p:
        person(p, -560, -380, 430, 1, '#4a5f8c', '#2b2f4a', hair='#6b4327', arms=((28 + 10 * math.sin(f.t * 7), 40), (-20, 10 + 9 * math.sin(f.t * 6))))
        person(p, -210, -370, 420, -1, SNOW, '#3a3f63', hair='#33202a', arms=((-15, 20), (-70, -40)))
    with sheet(f, 24, 20) as p:                                                        # the meter
        x = 560
        p.box(x - 17, -520, x + 17, -60, GREY)
        p.poly(curve([(x - 150, -70), (x - 160, 110), (x - 120, 250), (x, 300), (x + 120, 250), (x + 160, 110), (x + 150, -70)], 8), '#c2385a')
        p.disc(x, 140, 112, CREAM)
        p.box(x - 42, -40, x + 42, -26, PLUM, r=6)
    k = cl((u - .9) / .6)
    left = 1 - .8 * ss((u - 1.5) / 2.)
    with sheet(f, 8) as p:
        x = 560
        a = math.pi * mix(0, 1, left)
        p.poly([(x, 128)] + [(x + 92 * math.cos(q), 128 + 92 * math.sin(q)) for q in np.linspace(0, a, 20)], MINT)
        p.line([(x, 128), (x + 96 * math.cos(a), 128 + 96 * math.sin(a))], VELVET, 10)
        p.disc(x, 128, 13, PLUM)
        if k < 1:
            p.disc(x - 190 * (1 - k), 20 - 54 * k + 90 * math.sin(math.pi * k), 42 * (1 - .3 * k), GOLD, squash=1)
    lamps(f, '#c9cfcc', [(*f.px(-260, 60), 800, '#fff6dc', .4), (*f.px(560, 100), 420, '#ffe6c8', .4)])
    sign(f, 'RENTED BY THE HOUR', 560, 120, 72, cl((u - 1.5) * 3), CREAM, WINE)


def run(f, i):
    """Twelve hours on the left, ten years on the right."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#173a55'), (1, '#2f7a86'))
    k = ss((u - 1.5) / .5)
    with sheet(f, 0, dark=0, rim=0) as p:
        pass
    with sheet(f, 14) as p:
        machine(p, -900, -230, .95, f.t, 5)
    h = 12 * cl(u / 2.1)
    clockface(f, -560, 320, 130, h, (h * 60) % 60)
    with sheet(f, 12) as p:
        pts = [(-900 + 90 * n, -260 + 26 * math.sin(n * 1.2 - f.t * 3)) for n in range(11)]
        tape(p, pts, f.t)
    edge = mix(1100, 40, k)
    with sheet(f, 30, 30, .6) as p:                                                    # the right half slides in
        p.poly([(edge, 700), (1200, 700), (1200, -700), (edge - 120, -700)], '#e08c5a')
    if k > .02:
        with sheet(f, 16) as p:
            x = 560 + edge - 40
            y = -330
            person(p, x - 60, y - 60, 400, 1, SNOW, '#3a3f63', hair='#d8d0d4', sit=True, lean=6, arms=((-38, -10 + 8 * math.sin(f.t * 11)), (-60, -16)))
            g = ss((u - 2.3) / 1.6)
            p.poly(curve([(x - 52 + 40, y + 222), (x + 20, y + 200 - 150 * g), (x + 48, y + 196 - 20 * g), (x + 44, y + 232)], 6), '#e6dee2')     # his beard grows
            p.box(x + 20, y + 20, x + 330, y + 42, '#8a5536')
            p.box(x + 290, y - 300, x + 314, y + 20, '#5c3528')
            for n in range(int(3 + 22 * g)):
                e = 7 * math.sin(n * 2.1)
                p.box(x + 190 + e, y + 42 + 15 * n, x + 330 + e, y + 54 + 15 * n, (SNOW, CREAM)[n % 2])
            p.box(x + 40, y + 42, x + 160, y + 48, SNOW)
            pencil(p, x + 92, y + 50, 60 + 8 * math.sin(f.t * 11), .5)
    lamps(f, '#c6c6c8', [(560, 400, 800, '#e6fbff', .35), (1500, 500, 700, '#fff0cc', .4 * k)])
    sign(f, '12 HOURS', 850, 200, 82, cl((u - .6) * 3) * (1 - k), CREAM, WINE)
    sign(f, '+ 10 YEARS', 1340, 190, 96, cl((u - 2.4) * 3), GOLD, WINE, 'BY HAND')


def other(f, i):
    """An official letter as high as a house; behind it a queue of other engineers."""
    u = f.since(i)
    cam(f, (0, 0, 1.), (-30, 0, 1.07), u, 4.4)
    back(f, (0, '#6d6790'), (1, '#d8b6b0'))
    with sheet(f, 12) as p:                                                            # government building
        p.poly([(-1000, 250), (-120, 250), (-560, 430)], '#e9d3b0')
        p.box(-1000, 200, -120, 250, '#d9bb92')
        for n in range(6):
            p.box(-960 + 150 * n, -330, -900 + 150 * n, 200, '#f6e7c8')
        p.box(-1000, -370, -120, -330, '#d9bb92')
        p.box(-650, -330, -470, 40, '#5a3226')
    for n in range(6):
        x = 830 - 108 * n + 500 * (1 - ss((u - 1.25 - .1 * n) / .6))
        with sheet(f, 9) as p:
            person(p, x + 130, -340, 320, -1, ('#4a5f4f', '#6b4a6a', '#7a5a3c', '#33406b', '#8a3a44', '#3a5f6c')[n], hair=('#8d8087', '#33202a', '#b98a4a')[n % 3], hat='#3a3340' if n % 2 else None, arms=((-25, 30), (-98, -100)))
            p.box(x + 62, -182, x + 92, -96, SNOW)
    with sheet(f, 12) as p:
        person(p, -120, -360, 400, -1, '#33406b', '#1e2546', hair='#2a1a20', arms=((-40, 55), (-60, 40)))
    w = ss(u / .7)
    with sheet(f, 22, 20) as p:
        with p.at(-470, 90 - 700 * (1 - w), -4):
            p.box(-250, -210, 250, 230, SNOW)
            p.disc(0, 168, 34, VELVET)
            p.disc(0, 168, 20, GOLD)
            for n in range(6):
                p.line([(-200, 100 - 42 * n), (200 - 70 * ((n * 3) % 3), 100 - 42 * n)], GREY, 8)
            p.disc(150, -150, 40, '#c2385a')
    lamps(f, '#cfc5d2', [(900, 420, 900, '#fff0d0', .35)])
    sign(f, 'DIFFERENT ENGINEERS?', 1270, 160, 74, cl((u - 1.9) * 3), CREAM, WINE)


def no(f, i):
    """He tears the letter; behind him stands the base without a roof, in the rain."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#22304f'), (.6, '#56709a'), (1, '#8fa0b4'))
    c = orbit(-16 + 3 * u, 12, mix(880, 1020, ss(u / 4)), (-40, 0, 62), 36, (W / 2, H / 2 + 40))
    water(f, c, '#274a66', '#7f9ab0')
    m = Model(c)
    podium(m, '#a78a80')
    with sheet(f, 10, screen=True) as p:
        m.paint(p)
    m = Model(c)
    for h in ('major', 'minor'):
        for a in range(-130, 190, 46):
            for s in (-1, 1):
                x, y, _ = put(np.array((a, s * 66., 0.)), h)
                m.box(x - 8, y - 8, x + 8, y + 8, DECK, DECK + 30, CONC)
    with sheet(f, 8, screen=True) as p:
        m.paint(p)
    rain_(f, 120, .5)
    k = ss((u - .35) / .5)
    with sheet(f, 30, 30, .6) as p:                                                    # big in front, from the chest up
        x, y = -560, -700
        p.poly(curve([(x - 300, y - 40), (x - 280, y + 420), (x - 170, y + 560), (x - 50, y + 610), (x + 70, y + 605), (x + 190, y + 550), (x + 290, y + 410), (x + 310, y - 40)], 8, False), '#2f3a66')
        p.poly(curve([(x - 62, y + 575), (x - 55, y + 680), (x + 60, y + 680), (x + 66, y + 575)], 5), mix_hex(SKIN, EARTH, .15))
        p.poly([(x - 76, y + 612), (x + 10, y + 540), (x + 88, y + 606), (x + 50, y + 640), (x - 40, y + 642)], SNOW)
        p.poly([(x - 6, y + 590), (x + 24, y + 590), (x + 30, y + 400), (x + 8, y + 370), (x - 12, y + 400)], VELVET)
        p.disc(x + 8, y + 765, 112, SKIN, squash=1.16)
        p.poly(curve([(x - 112, y + 760), (x - 106, y + 850), (x - 40, y + 905), (x + 60, y + 900), (x + 118, y + 840), (x + 112, y + 800), (x + 40, y + 838), (x - 50, y + 826), (x - 88, y + 740)], 8), '#33202a')
        p.disc(x - 106, y + 760, 20, SKIN, squash=1.5)
    for e in (-1, 1):
        with sheet(f, 22, 18) as p:
            with p.at(-30 + e * (70 + 150 * k), -60 - 40 * k, e * -16 * k):
                p.poly([(0, -170), (e * 150, -170), (e * 150, 180), (0, 180)] if k < .02 else [(0, 180), (e * 10, 110), (e * -9, 60), (e * 12, 0), (e * -7, -60), (e * 9, -120), (0, -170), (e * 150, -170), (e * 150, 180)], SNOW)
                for n in range(5):
                    p.line([(e * 26, 110 - 46 * n), (e * 126, 110 - 46 * n)], GREY, 7)
            hand(p, -30 + e * (150 + 150 * k), -210 - 40 * k, 1.0, -e * 74, '#2f3a66', pose='grip', flip=-e)
    scraps(f, *f.px(-30, 0), f.q[i][0] + .5, 30, 700, (SNOW, CREAM), 18, 2.2, 4, 700, (20, 160))
    lamps(f, '#b6bdd2', [(760, 560, 620, '#ffeccc', .4)])
    sign(f, 'STILL NO ROOF', 1420, 170, 84, cl((u - 1.5) * 3), CREAM, WINE)


# --- the ball --------------------------------------------------------------------------------------------
def alone(f, i):
    """One window is lit in the whole dark wood."""
    u = f.since(i)
    f.view(mix(0, 60, ss(u / 3.5)), mix(20, -40, ss(u / 3.5)), mix(1., 1.75, ss(u / 3.8)))
    back(f, (0, '#0d1638'), (.6, '#2a2f6e'), (1, '#4b3f86'))
    with sheet(f, 5, dark=.2) as p:
        r = np.random.default_rng(3)
        for a, b, c_ in r.random((60, 3)):
            p.disc(mix(-1000, 1000, a), 80 + 500 * b, 1.5 + 3 * c_, BUTTER, .4 + .6 * math.sin(f.t * (1 + c_) + 9 * a) ** 2)
        p.disc(-560, 330, 66, BUTTER)
        p.disc(-532, 346, 60, '#1a2150')
    for q, (y, tone, h) in enumerate(((-60, '#1d2458', 250), (-170, '#151a44', 330))):
        with sheet(f, 12, par=(.7, .85)[q]) as p:
            p.box(-1600, -900, 1600, y, tone)
            r = np.random.default_rng(7 + q)
            for n in range(24):
                x = -1500 + 130 * n + 50 * r.random()
                if q == 1 and -330 < x < 420:
                    continue
                hh = h * (.7 + .6 * r.random())
                for e in range(3):
                    p.poly([(x - 62 * (1 - .22 * e), y - 20 + hh * .27 * e), (x + 62 * (1 - .22 * e), y - 20 + hh * .27 * e), (x, y - 20 + hh * (.27 * e + .46))], mix_hex(tone, SNOW, .03 * e))
    with sheet(f, 16) as p:
        p.box(-230, -260, 330, 0, '#2b2450')
        p.poly([(-280, -6), (380, -6), (300, 96), (-200, 96)], '#201a40')
        p.box(-120, -210, 210, -46, '#ffce7a')
    with sheet(f, 6) as p:
        p.box(-120, -96, 210, -90, '#2b2450')
        p.box(42, -210, 48, -46, '#2b2450')
        person(p, -46, -232, 128, 1, '#33406b', '#1e2546', hair='#2a1a20', arms=((-25, 10 + 6 * math.sin(f.t * 2)), (-60, -10)))
        p.box(0, -172, 180, -164, '#8a5536')
        flat_sails(p, 20, -158, 140, SNOW, base='#c98a4a')
    with sheet(f, 0, dark=0, rim=0) as p:
        p.poly([(-120, -260), (210, -260), (420, -420), (-330, -420)], '#ffce7a', .22)
    lamps(f, '#8f93c8', [(*f.px(45, -130), 520, '#ffd894', .75)], .35)
    sign(f, '1961', *f.px(-480, 120), 92, cl((u - .3) * 3) * (1 - ss((u - 2.0) / .4)), CREAM, WINE)


def profile(s=1.):
    """One shell of the model from the side, standing on its foot at 0, 0."""
    o = curve([(-150, 0), (-205, 130), (-150, 280), (0, 390), (150, 430)], 10, False)
    n = curve([(150, 430), (120, 300), (110, 160), (130, 0)], 8, False)
    return [(a * s, b * s) for a, b in o + n], len(o)


def shell2(p, x, y, s, turn=0., tone=SNOW, seed=0):
    pts, n = profile(s)
    with p.at(x, y, turn):
        p.poly(pts, tone)
        for v in np.linspace(.1, .95, 8):
            p.line([(-10 * s, 0), pts[int(v * (n - 1))]], mix_hex(tone, '#a98fbe', .5), 3.5 * s, .8)


def stack(f, i):
    """Hands lift the shells off the model and put them one into the other."""
    u = f.since(i)
    cam(f, (0, -20, 1.0), (0, -20, 1.1), u, 3)
    back(f, (0, '#3a1f45'), (1, '#8a4a5c'))
    table(f, '#a8683a', -290)
    spots = ((-640, .62), (-330, 1.0), (20, .85), (290, .68))
    order = (1, 2, 3, 0)
    dur = .46
    for rank, n in enumerate(order):
        x0, s = spots[n]
        v = ss((u - .25 - dur * rank) / (dur * 1.15))
        x, y = mix(x0, 560 - 26 * rank, v), -290 + 330 * math.sin(math.pi * v) * .8 + 9 * rank * v
        with sheet(f, 14 + 26 * math.sin(math.pi * v), 16) as p:
            shell2(p, x, y, mix(s, 1.0 - .085 * rank, v), 8 * math.sin(math.pi * v), mix_hex(SNOW, (LILAC, MINT, CORAL, GOLD)[rank], .16))
        if 0 < v < 1:
            with sheet(f, 24, 18) as p:
                hand(p, x - 80, y + 330 * mix(s, 1, v), 1.0, -20, '#33406b', pose='grip')
    lamps(f, '#bba6b4', [(1000, 420, 900, '#ffe7b8', .6)], .1)


def fit(f, i):
    """Closer: four edges that almost cover one another."""
    u = f.since(i)
    f.view(mix(520, 500, ss(u / 2)), mix(40, 90, ss(u / 2)), mix(1.5, 2.05, ss(u / 1.9)))
    back(f, (0, '#3a1f45'), (1, '#8a4a5c'))
    for rank in range(4):
        e = mix(1, .25, ss((u - .5) / .8))
        with sheet(f, 9, 10) as p:
            shell2(p, 560 - 26 * rank * e, -290 + 9 * rank * e, 1.0 - .085 * rank * e, 0, mix_hex(SNOW, (LILAC, MINT, CORAL, GOLD)[rank], .22))
    k = cl((u - .9) / .7)
    if k > 0:
        pts, n = profile(1.)
        with sheet(f, 0, dark=0, rim=0) as p:
            p.line([(560 - 20 + a, -290 + b) for a, b in pts[:max(2, int(n * k))]], GOLD, 9)
    lamps(f, '#b9a0b0', [(900, 420, 760, '#fff0c6', .6)], .2)


def paperball(p, x, y, r, t, tone=SNOW, lines='#c9b4cf', lon=0., tilt=.35, n=18):
    """The sphere with its meridians."""
    p.disc(x, y, r, p.shade(x - r * .6, y + r * .7, x + r * .6, y - r * .8, [(0, tone), (.55, mix_hex(tone, LILAC, .25)), (1, mix_hex(tone, VIOLET, .55))]))
    def line(fn):
        seg = []
        for q in np.linspace(0, 2 * math.pi, 50):
            a, b, c = fn(q)
            yy, zz = b * math.cos(tilt) - c * math.sin(tilt), b * math.sin(tilt) + c * math.cos(tilt)
            if zz > 0:
                seg.append((x + r * a, y + r * yy))
            else:
                if len(seg) > 1:
                    p.line(seg, lines, r * .007, .9)
                seg = []
        if len(seg) > 1:
            p.line(seg, lines, r * .007, .9)
    for k in range(n // 2):
        o = math.pi * k / (n // 2) + lon
        line(lambda q: (math.sin(q) * math.sin(o), math.cos(q), math.sin(q) * math.cos(o)))
    for la in (-50, -25, 0, 25, 50):
        b = math.radians(la)
        line(lambda q: (math.cos(b) * math.sin(q), math.sin(b), math.cos(b) * math.cos(q)))


def ball(f, i):
    """The outline closes to a circle, the circle swells into a ball."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#1b1038'), (1, '#5b2a6e'))
    k = ss((u - .15) / 1.0)
    g = ss((u - 1.1) / .8)
    R_ = 400
    with sheet(f, 20, 24) as p:
        if g > 0:
            with p.clip([(R_ * 1.02 * g * math.cos(a), 30 + R_ * 1.02 * g * math.sin(a)) for a in np.linspace(0, 6.28, 60)]):
                paperball(p, 0, 30, R_, f.t, lon=.35 * f.t)
    with sheet(f, 14) as p:
        for n, (a0, a1, tone) in enumerate(((118, 205, LILAC), (40, 120, MINT), (-50, 38, CORAL), (206, 308, GOLD))):    # the shells find their places on it
            away = (1 - ss((u + .1 - .10 * n) / .7)) * 300
            m = math.radians((a0 + a1) / 2)
            arc_ = [(R_ * math.cos(math.radians(a)) + away * math.cos(m), 30 + R_ * math.sin(math.radians(a)) + away * math.sin(m)) for a in np.linspace(a0, a1, 24)]
            p.line(arc_, tone, 26, round_=False)
    if k > 0:
        with sheet(f, 0, dark=0, rim=0) as p:
            p.line([(440 * math.cos(a), 30 + 440 * math.sin(a)) for a in np.linspace(math.pi / 2, math.pi / 2 + 2 * math.pi * k, 80)], GOLD, 7, dash=[26, 16])
    lamps(f, '#9a86b8', [(960, 530, 760, '#fff0cc', .7)], .25)
    dust(f, 40)


def cut(f, i):
    """The great movement of the story: the sails fly out of one ball and land on the harbour."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#2f6fb0'), (.35, '#7fc0e0'), (.6, '#fbe3b6'), (1, CREAM))
    k = ss((u - 1.5) / 2.2)
    c = orbit(mix(14, 24, ss(u / 4.5)), mix(8, 13, k), mix(1330, 1060, k), (mix(0, -20, k), 0, mix(170, 72, k)), 36)
    water(f, c, LAGOON, '#c9e9dc')
    m = Model(c)
    podium(m)
    with sheet(f, 12, screen=True) as p:
        m.paint(p)
    C0 = np.array((-20., 20., 285.))
    x, y = c(C0)
    r = R * c.scale(C0)
    fade = ss((u - 2.5) / 1.3)
    if fade < 1:                                                                       # the ball itself, turning
        with sheet(f, 30, 34, .5, screen=True, a=1 - fade) as p:
            with p.at(x, y, 0, 1):
                p.c.scale(1, -1)
                paperball(p, 0, 0, r, f.t, lon=.3 * f.t, lines='#b79ac0')
    items = [(h, n, s) for h in ('minor', 'major', 'rest') for n in range(4 if h != 'rest' else 2) for s in (-1, 1)]
    m = Model(c)
    for q, (h, n, s) in enumerate(items):
        v = ss((u - 1.25 - .07 * ((q * 7) % len(items))) / 1.35)
        _, cen = sail(h, n, s)
        # on the ball every half sail shares its centre; scale of the small hall is carried by its own radius
        shift = (C0 - cen) * (1 - v) + np.array((0, 0, 90 * math.sin(math.pi * v)))
        show = cl((u - .35 - .03 * q) / .3)
        if show > 0:
            m.half(h, n, s, 1, shift=shift, raw=None if v >= 1 else mix_hex((CORAL, MINT, GOLD, LILAC)[n % 4], SNOW, .35 + .65 * v), a=show)
    if u > 3.5:
        for h in ('minor', 'major', 'rest'):
            for n in range(4 if h != 'rest' else 2):
                m.glass(h, n)
            m.side(h)
    with sheet(f, 20, 20, screen=True) as p:
        m.paint(p)
    lamps(f, '#e0dbe2', [(760, 380, 1100, '#fff8e2', .3)])
    v = ss((u - .5) / .7) * (1 - ss((u - 2.4) / .3))
    if v > 0:
        with sheet(f, 10, screen=True) as p:
            yy = y - r - 34
            p.line([(x - r * v, yy), (x + r * v, yy)], VELVET, 9)
            for e in (-1, 1):
                p.poly([(x + e * r * v, yy), (x + e * (r * v - 34), yy - 20), (x + e * (r * v - 34), yy + 20)], VELVET)
    sign(f, 'ALMOST 500 FEET', 1580, 250, 72, cl((u - .7) * 3) * (1 - ss((u - 3.2) / .3)), GOLD, WINE)


def same(f, i):
    """One mould, and out of it come equal curved pieces, one after another."""
    u = f.since(i)
    cam(f, (-20, 0, 1.06), (20, 10, 1.0), u, 4)
    back(f, (0, '#e0693f'), (1, '#f9c27a'))
    piece = lambda s: [(s * 230 * math.cos(a) * 1.0, s * (230 * math.sin(a) * 1.35 - 150)) for a in np.linspace(.42, math.pi - .42, 24)] + [(s * 170 * math.cos(a), s * (170 * math.sin(a) * 1.42 - 150)) for a in np.linspace(math.pi - .42, .42, 24)]
    floor(f, -300, '#8a3a2f', 8, boards=False)
    with sheet(f, 10) as p:                                                            # conveyor
        p.box(-1200, -250, 1200, -205, '#4b2b3a')
        for n in range(30):
            x = (n * 84 + f.t * 150) % 2520 - 1260
            p.disc(x, -227, 17, GREY)
    for n in range(8):
        x = -330 + (n * 330 + f.t * 150) % 2640
        if x > -250 and x < 1250:
            with sheet(f, 12, 10) as p:
                with p.at(x, -88):
                    p.poly(piece(.78), SNOW)
                    p.line([(q[0] * .9, q[1] * .9 - 8) for q in piece(.78)[2:22]], '#d9c2c6', 5)
    with sheet(f, 24, 22) as p:                                                        # the mould: a block with the curve cut out
        q = .5 + .5 * math.sin(f.t * 150 / 330 * 2 * math.pi)
        up = 60 * q
        p.box(-760, -205, -250, -130, TEAL)
        block = [(-780, 150 + up), (-230, 150 + up), (-230, -90 + up)] + [(-505 + 190 * math.cos(a), -90 + up + 205 * math.sin(a)) for a in np.linspace(0, math.pi, 24)] + [(-780, -90 + up)]
        p.poly(block, LAGOON)
        for e in (-690, -320):
            p.box(e - 22, 150 + up, e + 22, 620, GREY)
        for n in range(5):
            p.disc(-740 + 118 * n, 118 + up, 11, GOLD)
    with sheet(f, 14) as p:
        person(p, 690, -420, 330, -1, AMBER, '#2b3a66', helmet=CREAM, arms=((60, 90), (-20, 30)))
    lamps(f, '#dccac6', [(960, 420, 950, '#fff3cc', .4)])
    sign(f, 'ONE CURVE', 1330, 170, 110, cl((u - .6) * 3), CREAM, WINE)


ORANGE_ = '#f58a1f'


def orange(f, i):
    """A hand peels an orange; the peel curls down in one strip."""
    u = f.since(i)
    cam(f, (0, 0, 1.), (0, 20, 1.14), u, 3)
    back(f, (0, '#1f7a6d'), (1, '#a8dcc0'))
    table(f, '#e0a45c', -290)
    k = cl((u - .2) / 2.2)
    with sheet(f, 20, 22) as p:
        p.disc(0, 30, 300, ORANGE_)
        p.disc(-90, 130, 120, '#ffa84a', .5)
        r = np.random.default_rng(4)
        for a, b in r.random((120, 2)):
            d, e = 285 * math.sqrt(a), 6.28 * b
            p.disc(d * math.cos(e), 30 + d * math.sin(e), 3.5, '#d9701a', .7)
        p.poly(curve([(-20, 318), (10, 340), (80, 352), (30, 316)], 5), MOSS)
    with sheet(f, 9) as p:                                                             # what is already bare
        lim = 330 - 560 * k
        with p.clip([(-400, 700), (400, 700), (400, lim + 30), (-400, lim - 30)]):
            p.disc(0, 30, 286, '#ffd9a0')
            for n in range(9):
                a = -1.25 + n * .31
                p.line(curve([(0, 314), (230 * math.sin(a), 60), (0, -250)], 8, False), '#f7b05a', 6)
    with sheet(f, 16) as p:                                                            # the strip
        pts = []
        for v in np.linspace(0, k, 46):
            a = v * 15
            pts.append((330 + 110 * math.cos(a) * (1 - .3 * v) + 150 * v, mix(40, -330, v) + 34 * math.sin(a) + 120 * (1 - k)))
        if len(pts) > 2 and k > .03:
            p.line(pts, '#ffd9a0', 66)
            p.line([(x + 5, y + 5) for x, y in pts], ORANGE_, 54)
    with sheet(f, 24, 20) as p:
        hand(p, -330, -40, 1.25, 10, '#33406b', pose='grip')
        hand(p, 330, mix(250, -150, k), 1.15, 190, '#33406b', pose='grip', flip=1)
    lamps(f, '#cfd2c8', [(960, 440, 860, '#fff6dc', .4)])


def myth(f, i):
    """Slices on a plate, standing like the sails."""
    u = f.since(i)
    cam(f, (0, -30, 1.16), (0, 0, 1.0), u, 3.8)
    back(f, (0, '#8a2f5a'), (1, '#f0946a'))
    table(f, '#5a2a48', -270)
    with sheet(f, 18, 18) as p:
        p.disc(0, -262, 640, '#e9eef4', squash=.15)
        p.disc(0, -254, 560, SNOW, squash=.13)
    for n, (x, s, t) in enumerate(((-400, .62, -1), (-190, 1.0, 1), (70, .82, 1), (290, .62, 1))):
        v = grow(u, .25 + .22 * n, .5)
        with sheet(f, 16, 14) as p:
            with p.at(x, -256, 0, max(.01, v)):
                arc_ = [(t * (330 * s * math.sin(a) * .62), 620 * s * (1 - math.cos(a)) * .74) for a in np.linspace(0, 1.72, 26)]
                back_ = [(x1 - t * 215 * s * math.sin(math.pi * q / 25) - t * 60 * s * (1 - q / 25), y1 * (.92 if q < 25 else 1)) for q, (x1, y1) in enumerate(arc_)]
                p.poly(arc_ + back_[::-1], ORANGE_)
                mid_ = [(mix(a[0], b[0], .14), mix(a[1], b[1], .14)) for a, b in zip(arc_, back_)]
                inn = [(mix(a[0], b[0], .88), mix(a[1], b[1], .88)) for a, b in zip(arc_, back_)]
                p.poly(mid_ + inn[::-1], '#ffc266')
                for q in range(4, 24, 3):
                    p.line([mid_[2], inn[q]], '#ffe3a1', 7, .9)
    stamp(f, 'MYTH', 1480, 240, 150, cl((u - 1.55) / .18), 8)
    with sheet(f, 14) as p:
        for e in (-1, 1):
            p.box(e * 800 - 12, -300, e * 800 + 12, 20, '#cfd6e0', r=8)
            p.box(e * 800 - 30, 10, e * 800 + 30, 170, '#cfd6e0', r=26)
    lamps(f, '#d2b6c4', [(900, 560, 800, '#fff0cc', .45)])


def shipyard(f, i):
    """In the yard, next to a ship, carpenters plank a piece of the ball."""
    u = f.since(i)
    cam(f, (80, 0, 1.0), (-40, -10, 1.08), u, 4)
    back(f, (0, '#8fb6d4'), (.55, '#f0d9c0'), (1, CREAM))
    with sheet(f, 12) as p:                                                            # hull on the slip
        p.poly(curve([(300, 460), (330, 120), (480, -230), (1300, -230), (1300, 460)], 6, False), '#8a2f3c')
        p.poly(curve([(296, 460), (310, 300), (1300, 260), (1300, 460)], 4, False), '#2b3a55')
        p.box(300, 445, 1300, 462, CREAM)
        for n in range(6):
            p.line([(620 + 120 * n, 460), (560 + 130 * n, -230)], '#73242f', 4)
    with sheet(f, 12) as p:
        tower_crane(p, -820, -300, 620, 760, .2, '#4f7d8c', 9, 12, (.55 + .1 * math.sin(f.t * .8), 210), 1, 54)
    floor(f, -290, '#8a5536', 8, '#c98a4a')
    with sheet(f, 22, 20) as p:                                                        # the cap of a sphere, half planked
        cx, cy, rr = -190, -690, 860
        k = ss((u + .1) / 2.8)
        a0, a1 = math.radians(56), math.radians(124)
        for n in range(13):
            a = mix(a0, a1, n / 12)
            p.line([(cx + rr * math.cos(a) * .94, -290), (cx + rr * math.cos(a), cy + rr * math.sin(a))], '#a8683a', 15, round_=False)
        rows = 11
        for q in range(rows):
            if q / rows > k:
                break
            lv = mix(.47, 1., (q + 1) / rows)
            pts = [(cx + rr * math.cos(a) * lv ** .25, max(-288, -290 + (cy + rr * math.sin(a) + 290) * (q + 1) / rows)) for a in np.linspace(a0, a1, 30)]
            low = [(cx + rr * math.cos(a) * lv ** .25, max(-290, -290 + (cy + rr * math.sin(a) + 290) * q / rows + 3)) for a in np.linspace(a0, a1, 30)]
            p.poly(pts + low[::-1], ('#e6b276', '#d99f5e', '#efc48e')[q % 3])
    with sheet(f, 16) as p:
        for n, (x, face) in enumerate(((-760, 1), (420, -1), (-420, 1))):
            a = 30 + 55 * abs(math.sin(f.t * 6 + n))
            y = -330 if n < 2 else -385
            person(p, x, y, 330, face, (CORAL, TEAL, GOLD)[n], '#33406b', hat=None, helmet=('#3a3f63', CREAM, CORAL)[n], arms=((a, a + 50), (-20, 20)))
            with p.at(x + face * 330 * .28 * math.cos(math.radians(a)), y + 330 * (.79 + .28 * math.sin(math.radians(a))), face * (a + 30), 1, sx=face):
                p.box(0, -5, 74, 5, '#8a5536')
                p.box(60, -22, 92, 22, SLATE)
    lamps(f, '#dfd6d4', [(820, 420, 950, '#fff6dc', .35)])
    sign(f, 'SHIPYARD, DENMARK', 1400, 150, 68, cl((u - 1.0) * 3), CREAM, WINE)


def solved(f, i):
    """Curtain up: the finished roof, for the first time."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#241045'), (.55, '#8a3f7a'), (1, '#f0946a'))
    c = orbit(mix(38, 16, ss(u / 4)), 10, mix(1150, 940, ss(u / 4)), (-20, 0, 82), 36, (W / 2, H / 2 - 10))
    water(f, c, '#4a2a6e', '#e08c7a', tone=BUTTER)
    whole(f, c, lit=.5, lift=12, shade='#a890c4')
    lamps(f, '#b6a2c4', [('cone', 200, -60, 880, 520, 420, '#fff0cc', .5), ('cone', 1720, -60, 1040, 520, 420, '#ffe0c8', .5)], .15)
    scraps(f, 300, 1000, f.q[i][0] + .9, 46, 1500, (GOLD, CORAL, MINT, SNOW), 17, 3.2, 4, 900, (40, 90))
    scraps(f, 1620, 1000, f.q[i][0] + 1.1, 46, 1500, (GOLD, CORAL, LILAC, SNOW), 17, 3.2, 5, 900, (90, 140))
    curtain(f, 1 - ss((u - .1) / 1.2))
    arch(f, 1)


SHOTS = [('ruler', ruler), ('london', london), ('egg', egg), ('toes', toes), ('bend', bend), ('shapes', shapes), ('steel', steel), ('molds', molds), ('rent', rent), ('run', run),
         ('other', other), ('no', no), ('alone', alone), ('stack', stack), ('fit', fit), ('ball', ball), ('cut', cut), ('same', same), ('orange', orange), ('myth', myth), ('shipyard', shipyard), ('solved', solved)]
