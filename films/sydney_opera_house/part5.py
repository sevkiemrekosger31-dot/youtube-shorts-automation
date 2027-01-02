"""Snow and ice, and fifteen minutes."""
from .props import *
from .part1 import harbor_back, snow
from .part2 import rain_, table
from .part3 import paper_plane, pencil, stamp


# --- snow and ice --------------------------------------------------------------------------------------------
def gray(f, i):
    """Raw concrete under a grey sky, and a broad brush that leaves a white stripe."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#6d7684'), (.5, '#a7adb5'), (1, '#c9c6c2'))
    c = orbit(4 + 2 * u, 8, 840, (-10, 0, 88), 36)
    water(f, c, '#5d7480', '#b3bcc0')
    whole(f, c, raw='#9a938f', glass=False, lift=12)
    k = ss((u - 1.3) / 1.3)
    if k > 0:                                                                          # the same picture again, white, behind a wiped edge
        keep = f._bake() or f.img.copy()
        f.img = keep.copy()
        back(f, (0, '#4f9fd6'), (.5, '#bfe2ea'), (1, CREAM))
        water(f, c, LAGOON, '#c9e9dc')
        whole(f, c, lift=12)
        f._bake()
        new = f.img
        x = int(mix(-260, W + 260, k))
        yy, xx = np.mgrid[0:H:4, 0:W:4].astype(np.float32)
        m = np.clip((x - xx + 60 * np.sin(yy / 90) + 22 * np.sin(yy / 17)) / 14, 0, 1)
        m = cv2.resize((m * 255).astype(np.uint8), (W, H))
        m = cv2.merge([m] * 3)
        f.img = cv2.add(cv2.multiply(new, m, scale=1 / 255), cv2.multiply(keep, cv2.bitwise_not(m), scale=1 / 255))
        with sheet(f, 26, 24, screen=True) as p:
            with p.at(x - 60, 470 + 60 * math.sin(k * 5), 12):
                for n in range(18):
                    p.box(-90 - 30 * ((n * 7) % 3), -330 + 37 * n, 40 + 24 * ((n * 5) % 3), -298 + 37 * n, SNOW)
                p.box(30, -340, 110, 340, '#c98a4a', r=10)
                p.box(100, -60, 420, 60, '#8a5536', r=40)
    lamps(f, '#dcd9dc', [(960, 400, 1000, '#fff8e8', .25)])


def bowl(f, i):
    """A bowl of rice; light runs along its glaze."""
    u = f.since(i)
    cam(f, (0, 10, 1.02), (0, -10, 1.14), u, 3.4)
    back(f, (0, '#8a1f3a'), (1, '#d9694f'))
    with sheet(f, 8, dark=.3) as p:
        p.disc(0, 120, 400, '#e98a5a')
    table(f, '#3a1a2a', -290)
    with sheet(f, 24, 24) as p:
        rim_ = [(430 * math.cos(a), 120 + 92 * math.sin(a)) for a in np.linspace(0, 2 * math.pi, 50)]
        p.poly(curve([(-430, 120), (-395, -60), (-270, -210), (-140, -262), (140, -262), (270, -210), (395, -60), (430, 120)], 8, False), p.shade(-430, 0, 430, 0, [(0, '#e9dfe4'), (.25, SNOW), (.7, '#eee2e2'), (1, '#b59aa6')]))
        p.poly([(-150, -262), (150, -262), (136, -300), (-136, -300)], '#d9c9d0')
        p.poly(rim_, '#cdbcc4')
        r = np.random.default_rng(3)
        for a, b, c_ in r.random((170, 3)):
            d = math.sqrt(a)
            x, y = 380 * d * math.cos(6.28 * b), 134 + 74 * d * math.sin(6.28 * b) + 90 * (1 - d * d)
            with p.at(x, y, 180 * c_):
                p.disc(0, 0, 19, mix_hex(SNOW, CREAM, c_), squash=.5)
    v = (u * .45) % 1.4
    with sheet(f, 0, dark=0, rim=0) as p:                                              # the shine travels
        x = mix(-420, 420, v)
        body = curve([(-420, 100), (-385, -60), (-262, -204), (-140, -254), (140, -254), (262, -204), (385, -60), (420, 100)], 8, False)
        with p.clip(body):
            for w, a in ((150, .14), (90, .22), (36, .5)):
                p.line(curve([(x - 20, 130), (x * .94, -60), (x * .62, -280)], 8, False), SNOW, w, a, round_=False)
    with sheet(f, 20, 16) as p:
        for e in (0, 34):
            p.line([(130 + e, 190), (760 + e * .6, 470)], '#3a1a2a', 17)
            p.line([(640 + e * .7, 417), (760 + e * .6, 470)], GOLD, 17)
    with sheet(f, 0, dark=0, rim=0) as p:
        for n in range(3):
            pts = [(-160 + 150 * n + 30 * math.sin(q * 5 - f.t * 2 + n), 250 + 260 * q) for q in np.linspace(0, 1, 20)]
            p.line(pts, SNOW, 15, .20)
    lamps(f, '#d2b6b8', [(760, 340, 820, '#fff4dc', .45)])


def sweden(f, i):
    """A kiln hall in the snow with its roof lifted off; the years go by on the door."""
    u = f.since(i)
    cam(f, (-20, 10, .98), (20, 0, 1.08), u, 3.4)
    back(f, (0, '#5f7fb4'), (.55, '#c6d0e4'), (1, SNOW))
    for q in range(2):
        with sheet(f, 10) as p:
            for n in range(13):
                x = -1000 + 165 * n + 70 * q
                h = 300 - 60 * q
                for e in range(3):
                    p.poly([(x - 84 * (1 - .22 * e), -60 - 50 * q + h * .26 * e), (x + 84 * (1 - .22 * e), -60 - 50 * q + h * .26 * e), (x, -60 - 50 * q + h * (.26 * e + .46))], mix_hex(('#4f7f8a', '#2f6158')[q], SNOW, .16 * e))
    with sheet(f, 14) as p:
        p.box(-1300, -900, 1300, -150, SNOW)
    lift = 190 * ss((u - .25) / .9)
    with sheet(f, 20, 20) as p:
        p.box(-620, -330, 560, 60, '#a8433f')
        p.box(-590, -310, 530, 60, '#f0c07c')
        p.box(-590, -330, 530, -306, '#8a5536')
        for n in range(3):                                                             # kilns
            x = -470 + 330 * n
            p.poly([(x - 120, -306), (x - 120, -110)] + [(x + 120 * math.cos(a), -110 + 90 * math.sin(a)) for a in np.linspace(math.pi, 0, 16)] + [(x + 120, -306)], '#8a3a35')
            g = .8 + .2 * math.sin(f.t * 9 + n)
            p.poly([(x - 72, -306), (x - 72, -150)] + [(x + 72 * math.cos(a), -150 + 56 * math.sin(a)) for a in np.linspace(math.pi, 0, 16)] + [(x + 72, -306)], mix_hex('#ff8a2a', '#ffd04a', g))
            for a in range(3):
                for b in range(3):
                    p.box(x - 54 + 38 * a, -296 + 38 * b, x - 24 + 38 * a, -266 + 38 * b, SNOW, .95)
    with sheet(f, 20 + lift * .15, 24) as p:
        p.poly([(-680, 50 + lift), (620, 50 + lift), (470, 210 + lift), (-530, 210 + lift)], SNOW)
        p.poly([(-680, 50 + lift), (620, 50 + lift), (606, 66 + lift), (-664, 66 + lift)], '#c9d3e6')
        p.box(250, 160 + lift, 340, 330 + lift, '#a8433f')
    f.puffs(295, 330 + lift, 14, 260, 50, 46, '#dfe6f2', .5, .35, 60, 4)
    with sheet(f, 12) as p:
        person(p, -300, -310, 190, 1, '#4a5f8c', '#2b2f4a', hair='#d9b26a', arms=((10 + 20 * math.sin(f.t * 4), 30), (-60, -10)))
        person(p, 30, -310, 185, -1, TEAL, '#2b2f4a', hair='#b5652f', arms=((-20, 30 + 20 * math.sin(f.t * 3)), (-60, -10)))
    snow(f, 110, 5, 8)
    lamps(f, '#cfd6e8', [(*f.px(-30, -180), 620, '#ffd89a', .45)], .1)
    n = min(3, 1 + int(max(0, u - .7) / .75))
    sign(f, f'YEAR {n}', 1570, 640, 96, cl((u - .4) * 3), CREAM, WINE)
    sign(f, 'SWEDEN', 1570, 800, 60, cl((u - .2) * 3), WINE, CREAM)


def million(f, i):
    """A waterfall of tiles."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#16616e'), (1, '#4fb5a8'))
    r = np.random.default_rng(6)
    for q in range(3):
        with sheet(f, 8 + 8 * q, 8 + 6 * q) as p:
            for n in range((70, 60, 34)[q]):
                a, b, c_, d = r.random(4)
                s = (19, 30, 50)[q] * (.85 + .3 * d)
                v = (330, 560, 900)[q]
                y = 660 - (b * 1400 + f.t * v * (.85 + .3 * c_)) % 1400
                x = mix(-1000, 1000, a)
                ph = f.t * (1.2 + 2 * d) + 6 * a
                sx = .25 + .75 * abs(math.cos(ph))
                with p.at(x, y, 60 * math.sin(ph * .6), 1, sx=sx):
                    p.box(-s, -s, s, s, mix_hex(SNOW, '#e3d6c8', .7 * (n % 2)), r=s * .1)
                    if n % 2 == 0:
                        p.poly([(-s * .7, s * .2), (-s * .2, s * .7), (s * .1, s * .7), (-s * .7, -s * .1)], '#ffffff')
    with sheet(f, 20) as p:
        xs = np.linspace(-1000, 1000, 50)
        p.poly([(x, -470 + 190 * ss(u / 2.6) + 40 * math.sin(x * .012 + 1) + 14 * math.sin(x * .05)) for x in xs] + [(1000, -900), (-1000, -900)], '#e9dccf')
        for n in range(120):
            a, b = r.random(2)
            x = mix(-980, 980, a)
            y = -480 + 190 * ss(u / 2.6) + 40 * math.sin(x * .012 + 1) - 190 * b
            with p.at(x, y, 90 * (b - .5) * 2):
                p.box(-36, -36, 36, 36, mix_hex(SNOW, '#cdbcae', .6 * ((n * 3) % 4) / 3), r=4)
    lamps(f, '#c9d6d4', [(960, 440, 950, '#fff8e6', .4)])
    k = ss((u - .2) / 2.3)
    n = int(1056006 * k)
    letters(f, f'{n:,}', 960, 520, 250, (GOLD,), 3, lift=26)
    sign(f, 'TILES', 960, 640, 76, cl((u - .6) * 3), WINE, CREAM)


def two(f, i):
    """Two tiles, side by side: one mirrors the sun, the other swallows it."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (0, 0, 1.08), u, 3)
    half = (f.q[i][1] - f.q[i][0]) * .5
    back(f, (0, '#2f6fb0'), (1, '#9fd6e6'))
    g = [grow(u, .05, .45), grow(u, half - .05, .45)]
    for n, (x, tone) in enumerate(((-440, '#f4fbff'), (440, '#f6ecdf'))):
        if g[n] <= .02:
            continue
        with sheet(f, 26, 24) as p:
            with p.at(x, 20, (-5, 4)[n], g[n]):
                p.box(-310, -310, 310, 310, tone, r=18)
                sq = [(-310, -310), (310, -310), (310, 310), (-310, 310)]
                with p.clip(sq):
                    if n == 0:                                                         # ice: sky, cloud and a running flash
                        p.box(-310, -40, 310, 310, '#a8dcf2')
                        p.disc(120, 150, 74, '#fff7d6')
                        for a, b, c_ in ((-170, 90, 62), (-110, 110, 78), (-40, 90, 56)):
                            p.disc(a, b, c_, SNOW)
                        p.poly([(-310, -310), (310, -310), (310, -40), (120, -10), (-60, -70), (-310, -30)], '#5fb0c9')
                        x0 = mix(-700, 700, (u * .5) % 1)
                        p.poly([(x0, -320), (x0 + 120, -320), (x0 + 330, 320), (x0 + 210, 320)], SNOW, .55)
                        p.poly([(x0 + 160, -320), (x0 + 190, -320), (x0 + 400, 320), (x0 + 370, 320)], SNOW, .45)
                    else:                                                              # snow: soft grains
                        r = np.random.default_rng(5)
                        for a, b, c_ in r.random((420, 3)):
                            p.disc(mix(-310, 310, a), mix(-310, 310, b), 3 + 8 * c_, mix_hex(SNOW, '#d9c9bb', c_), .8)
                p.box(-310, -310, 310, 310, None, edge=mix_hex(tone, GREY, .35), ew=6, r=18)
    lamps(f, '#dfe3ea', [(520, 420, 620, '#ffffff', .25), (1400, 420, 620, '#fff0dc', .2)])
    sign(f, 'ICE', *f.px(-440, -345), 96, cl((u - .3) * 3), SNOW, '#1b5a7a')
    sign(f, 'SNOW', *f.px(440, -345), 96, cl((u - half - .15) * 3), SNOW, '#7a4a35')


def facedown(f, i):
    """A tray, cut through: the tiles lie on their faces, and the concrete runs over their backs."""
    u = f.since(i)
    cam(f, (-40, -10, 1.0), (40, -20, 1.08), u, 4)
    back(f, (0, '#c9844a'), (1, '#f7dca6'))
    with sheet(f, 12) as p:
        p.box(-1200, 330, 1200, 352, SLATE)
        for n in range(5):
            p.box(-950 + 470 * n, 352, -930 + 470 * n, 600, SLATE)
    with sheet(f, 20, 20) as p:
        p.poly([(-860, -330), (860, -330), (860, -40), (780, -40), (780, -260), (-780, -260), (-780, -40), (-860, -40)], '#7a5a6a')
    k = ss((u - 1.7) / 1.9)
    with sheet(f, 8, dark=.3) as p:
        if k > 0:
            xs = np.linspace(-780, 780, 60)
            front = mix(-780, 900, k)
            top = [(x, -214 + 130 * ss((front - x) / 330) + 6 * math.sin(x * .03 + f.t * 3)) for x in xs if x < front]
            if len(top) > 1:
                p.poly(top + [(top[-1][0], -214), (-780, -214)], CONC)
                for n in range(3):
                    p.line([(-780, -190 + 36 * n), (top[-1][0] - 130, -190 + 36 * n)], '#a8553a', 6) if front > -500 else None
    with sheet(f, 8) as p:
        for n in range(13):
            x = -720 + 120 * n
            v = cl((u - .1 - .09 * n) / .3)
            if v > 0:
                y = mix(260, -258, v * v)
                with p.at(x, y, 180 * (1 - v)):
                    p.box(-54, 0, 54, 40, '#cdb6a2', r=3)
                    p.box(-54, 0, 54, 10, SNOW)
    if k > 0:
        x = mix(-700, 700, k)
        with sheet(f, 22, 18) as p:                                                    # bucket
            p.box(x - 10, 250, x + 10, 352, SLATE)
            p.poly([(x - 120, 250), (x + 120, 250), (x + 46, 60), (x - 46, 60)], '#f2602f')
            p.box(x - 130, 240, x + 130, 262, mix_hex('#f2602f', PLUM, .3))
        with sheet(f, 8, dark=.2) as p:
            p.poly([(x - 34, 62), (x + 34, 62), (x + 20 + 8 * math.sin(f.t * 20), -130), (x - 22 + 8 * math.sin(f.t * 17), -130)], CONC)
    with sheet(f, 16) as p:
        person(p, -820, -40, 250, 1, TEAL, '#2b3a66', helmet=CREAM, arms=((-30, -10 + 10 * math.sin(f.t * 5)), (-60, -40)))
    lamps(f, '#e0d2c6', [(960, 560, 950, '#fff6dc', .35)])
    sign(f, 'FACES DOWN', 1440, 190, 76, cl((u - 1.0) * 3) * (1 - ss((u - 2.1) / .3)), CREAM, WINE)


def lids(f, i):
    """A chevron-shaped lid turns over, flies to the roof, and the grey sails go white."""
    u = f.since(i)
    f.view(0, 0, 1)
    dur = f.q[i + 1][0] - f.q[i][0] if i + 1 < len(f.q) else 4
    back(f, (0, '#2f7fc4'), (.5, '#a8dcee'), (1, CREAM))
    k = ss((u - 1.4) / 2.2)
    c = orbit(mix(6, 22, ss(u / dur)), 8, mix(560, 900, ss((u - 1.1) / 2.4)), (mix(10, -10, k), mix(40, 0, k), 96), 38)
    water(f, c, LAGOON, '#c9e9dc')
    m = Model(c)
    podium(m)
    with sheet(f, 12, screen=True) as p:
        m.paint(p)
    for h in ('minor', 'major', 'rest') if c.e[1] < 0 else ('rest', 'major', 'minor'):
        m = Model(c)
        for n in range(4 if h != 'rest' else 2):
            w = cl(k * 1.9 - .16 * n - (.25 if h == 'minor' else .1 if h == 'major' else .4))
            for s in (-1, 1):
                if w < 1:
                    m.half(h, n, s, 1, raw='#9a938f', part=1)
                if w > 0:                                                              # the white lids advance along the fan
                    g, cen = sail(h, n, s)
                    q = len(g) - 1
                    for e in range(q):
                        if e / q < w:
                            A, B = g[e], g[e + 1]
                            md = (A[6] + B[6]) / 2
                            nr = (md - cen) / np.linalg.norm(md - cen)
                            if np.dot(nr, c.e - md) > 0:
                                m.add(np.concatenate([A + nr * 1.5, (B + nr * 1.5)[::-1]]), mix_hex(m.tone(nr), PLUM if e % 2 else SNOW, .07), bias=-3, lines=(A + nr * 1.5, B + nr * 1.5, .8))
            m.glass(h, n) if k > .8 else None
        m.side(h, None if k > .7 else '#9a938f')
        with sheet(f, 18, screen=True) as p:
            m.paint(p)
    v = ss((u - .1) / 1.5)
    if v < 1:                                                                          # the lid itself, large in front
        with sheet(f, 30, 28, .55, screen=True) as p:
            x, y, s = mix(960, 1040, v), mix(620, 420, v), mix(1, .12, v ** 1.5)
            turn = math.cos(math.pi * (1 - cl(u / .8)))
            p.c.save()
            p.c.translate(x, y)
            p.c.scale(s, s * (turn if abs(turn) > .06 else .06))
            o = [(-420, 250), (0, 30), (420, 250), (420, -60), (0, -280), (-420, -60)]
            p.poly(o, SNOW if turn > 0 else CONC)
            if turn > 0:
                with p.clip(o):
                    for a in range(-9, 10):
                        for e in (-1, 1):
                            p.line([(0, a * 62), (e * 430, a * 62 + 225)], '#d6c6bb', 4)
                    for a in range(1, 7):
                        for e in (-1, 1):
                            p.line([(e * a * 70, -400 + a * 36), (e * a * 70, 500)], '#d6c6bb', 4)
                    p.line(o[:3], '#eadcc9', 46)
                    p.line([o[3], o[4], o[5]], '#eadcc9', 46)
            p.c.restore()
    lamps(f, '#e2dfe2', [(900, 380, 1000, '#fff8e0', .35)], .1 * k)
    sign(f, '4,000+ LIDS', 1560, 150, 84, cl((u - 1.5) * 3), GOLD, WINE)


# --- fifteen minutes --------------------------------------------------------------------------------------------
def bill(f, i):
    """A bill that rolls down the great steps."""
    u = f.since(i)
    f.view(mix(-60, 40, ss(u / 3.6)), mix(70, -20, ss(u / 3.6)), 1.02)
    back(f, (0, '#3a1f52'), (.6, '#a8446a'), (1, '#f0845a'))
    with sheet(f, 16) as p:
        for n in range(9):
            y = 260 - 92 * n
            x = -460 + 150 * n
            p.box(x, -900, 1400, y, mix_hex(GRAN, (CREAM, PLUM)[n % 2], .10))
        for n in range(9):
            y = 260 - 92 * n
            x = -460 + 150 * n
            p.box(x, y - 12, 1400, y, mix_hex(GRAN, CREAM, .5)) if n == 0 else p.box(x - 150, y - 12, x + 2, y, mix_hex(GRAN, CREAM, .5))
    # the steps fall to the left: mirror so the paper runs down and towards us
    k = ss((u - .1) / 2.6)
    path_ = [(1000, 300), (-420, 300)]
    for n in range(8):
        y = 260 - 92 * n
        x = -460 + 150 * n
    steps = [(-520, 274)]
    with sheet(f, 20, 18) as p:
        a = mix(560, -760, k)
        xs = np.linspace(900, a, 50)
        fall = lambda x: 292 if x > -440 else 292 - 1.35 * (-440 - x) - 30 * math.sin((x + 440) * .03)
        top = [(x, fall(x) + 250 * 0) for x in xs]
        p.poly([(x + 40, y + 74) for x, y in top] + [(x - 40, y - 74) for x, y in top[::-1]], SNOW)
        for n, (x, y) in enumerate(top[2:-1:3]):
            p.line([(x + 26, y + 46), (x + 2, y)], GREY, 7)
            p.line([(x - 8, y - 22), (x - 24, y - 52)], CORAL, 8)
        x, y = top[-1]
        p.disc(x - 6, y + 6, 92, SNOW)
        p.disc(x - 6, y + 6, 70, '#e6d8d2')
        p.disc(x - 6, y + 6, 46, SNOW)
        p.disc(x - 6, y + 6, 22, '#cdb6ae')
    with sheet(f, 14) as p:
        person(p, 620, 258, 240, -1, '#33406b', '#1e2546', hair='#2a1a20', arms=((60, 95), (40, 80)))
        person(p, 800, 258, 235, -1, '#6b4a6a', '#3a2f45', hat='#3a2f45', arms=((10, 60), (-60, 20)))
    lamps(f, '#cdb0bf', [(900, 360, 900, '#fff0cc', .45)])
    sign(f, 'FIRST GUESS', 1380, 640, 60, cl((u - .6) * 3), CREAM, WINE)
    if u > 1.5:
        letters(f, '5X', 1390, 850, 230, (GOLD,), (u - 1.5) * 2.2, lift=22)


def coins(p, x, y, n, r=34, tone=GOLD):
    for q in range(n):
        p.box(x - r, y + q * r * .42, x + r, y + (q + 1) * r * .42 - 2, tone if q % 2 else AMBER, r=r * .18)


def hughes(f, i):
    """A new man sits on the safe and turns the key."""
    u = f.since(i)
    cam(f, (30, 0, 1.0), (-20, 0, 1.1), u, 3.8)
    back(f, (0, '#1f3f3a'), (1, '#5a8a6a'))
    with sheet(f, 10) as p:
        for n in range(7):
            p.box(-1000 + 330 * n, -330, -760 + 330 * n, 470, '#2a524a')
    floor(f, -330, '#3a2c2a', 8)
    op = ss((u - .2) / .5) * (1 - ss((u - 1.7) / .35))
    with sheet(f, 24, 24) as p:
        p.box(-330, -330, 330, 190, SLATE, r=16)
        p.box(-290, -290, 290, 150, '#2a2433')
        for q in range(2):
            p.box(-290, -80 + 120 * q - 8, 290, -80 + 120 * q, GREY)
        for n in range(6):
            coins(p, -230 + 92 * n, -288, 4 + (n * 3) % 5, 38)
            coins(p, -230 + 92 * n, -78, 2 + (n * 5) % 4, 34)
        for n in range(4):
            p.box(-250 + 130 * n, 42, -140 + 130 * n, 84, '#8fc08a')
            p.disc(-195 + 130 * n, 63, 13, CREAM)
    with sheet(f, 22, 18) as p:                                                        # the door swings shut
        w = 580 * (1 - .84 * op)
        p.poly([(290, -290), (290, 150), (290 - w, 150 + 46 * op), (290 - w, -290 - 46 * op)], '#7d7488')
        if op < .5:
            cx = 290 - w * .5
            p.disc(cx, -70, 86, GREY)
            a = f.t * 4 * (u > 2.0)
            for n in range(3):
                q = a + math.pi * n / 3
                p.line([(cx - 100 * math.cos(q), -70 - 100 * math.sin(q)), (cx + 100 * math.cos(q), -70 + 100 * math.sin(q))], CREAM, 15)
            p.disc(cx, -70, 24, VELVET)
    with sheet(f, 20, 18) as p:
        person(p, 660, -400, 640, -1, '#33363f', '#26282f', hair='#8d8087', arms=((-25 + 8 * math.sin(f.t * 5), 5), (-98, -104)))
        p.poly([(648, 92), (676, 92), (682, -40), (662, -70), (644, -40)], CORAL)
        p.disc(486, -70, 27, None, edge=GOLD, ew=10)
        p.line([(460, -76), (400, -92)], GOLD, 11)
    lamps(f, '#b6c0b4', [(900, 480, 850, '#fff0cc', .45)])
    sign(f, 'DAVIS HUGHES', 430, 170, 80, cl((u - 1.5) * 3), CREAM, WINE, 'MINISTER FOR PUBLIC WORKS')


def owed(f, i):
    """He turns his pocket inside out; the unpaid bill is bigger than he is."""
    u = f.since(i)
    cam(f, (-30, 0, 1.06), (30, 0, 1.0), u, 3.8)
    back(f, (0, '#c2662f'), (1, '#f6c98a'))
    floor(f, -330, '#7a3a2a', 8)
    with sheet(f, 24, 24) as p:
        with p.at(330, 80, 3 + 1.2 * math.sin(f.t * 1.6)):
            p.box(-330, -380, 330, 400, SNOW)
            p.box(-330, 300, 330, 400, '#33406b')
            for n in range(5):
                y = 230 - 78 * n
                p.line([(-280, y), (60 - 50 * (n % 2), y)], GREY, 12)
                p.line([(170, y), (270, y)], GREY, 12)
            p.line([(-280, -170), (280, -170)], PLUM, 7)
    with sheet(f, 20, 18) as p:
        x = -470
        person(p, x, -400, 640, 1, '#33406b', '#1e2546', hair='#2a1a20', arms=((-62, -96), (-118, -84)))
        for e in (-1, 1):                                                              # empty pockets
            sw = 5 * math.sin(f.t * 3 + e)
            p.poly(curve([(x + e * 44, -82), (x + e * 74, -86), (x + e * 92 + sw, -150), (x + e * 64 + sw, -176), (x + e * 44 + sw, -140)], 5), CREAM)
    with sheet(f, 8) as p:                                                             # a moth
        a = f.t * 2
        x, y = -330 + 90 * math.sin(a), -40 + 70 * math.sin(a * 1.7) + 60 * ss(u / 3)
        w = 20 * abs(math.sin(f.t * 22)) + 5
        p.poly([(x, y), (x - w, y + 20), (x - w, y - 10)], '#8a7a6a')
        p.poly([(x, y), (x + w, y + 20), (x + w, y - 10)], '#8a7a6a')
    lamps(f, '#dcc6b6', [(960, 420, 950, '#fff3d6', .35)])
    k = (u - 1.3) / .18
    if k > 0:
        sign(f, '$100,000', *f.px(330, -170 - 90), 104, cl((u - 1.5) * 3), GOLD, WINE)
        stamp(f, 'UNPAID', *f.px(360, 150), 110, cl(k), -12)


def noon(f, i):
    """A very long corridor, a small man, and a clock that shows twelve."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#2b2540'), (1, '#4a3f5f'))
    vx, vy = 960, 420
    k = ss(u / 4.)
    with sheet(f, 0, dark=0, screen=True, rim=0) as p:
        far = 130
        p.poly([(0, 0), (W, 0), (vx + far, vy - far), (vx - far, vy - far)], '#cdb89c')
        p.poly([(0, H), (W, H), (vx + far, vy + far), (vx - far, vy + far)], '#6b3040')
        p.poly([(0, 0), (0, H), (vx - far, vy + far), (vx - far, vy - far)], '#8a6f7f')
        p.poly([(W, 0), (W, H), (vx + far, vy + far), (vx + far, vy - far)], '#9c8290')
        p.box(vx - far, vy - far, vx + far, vy + far, '#e9d3b0')
    z = lambda q: 130 + 830 * q ** 2.
    with sheet(f, 8, screen=True) as p:
        move = (f.t * .10) % .2
        for n in range(6):
            q0 = (n * .2 + move)
            if q0 > 1.1:
                continue
            a, b = z(q0), z(q0 + .09)
            for e in (-1, 1):                                                          # doors
                p.poly([(vx + e * a, vy + a * .60), (vx + e * a, vy - a * .42), (vx + e * b, vy - b * .42), (vx + e * b, vy + b * .60)], '#5a3a45')
        for n in range(8):
            q0 = (n * .14 + move * .7) % 1.1
            a, b = z(q0), z(q0 + .05)
            p.poly([(vx - a * .28, vy - a), (vx + a * .28, vy - a), (vx + b * .28, vy - b), (vx - b * .28, vy - b)], '#fff3d0')
        p.poly([(vx - 48, vy + 130), (vx + 48, vy + 130), (vx + 330, H), (vx - 330, H)], VELVET)
    with sheet(f, 10, screen=True) as p:
        p.box(vx - 52, vy - 40, vx + 52, vy + 130, '#7a2c38')
        p.disc(vx + 34, vy + 52, 6, GOLD)
    with sheet(f, 14) as p:
        s = mix(560, 250, k)
        y = mix(-430, -60, k ** .8) - 30
        st = math.sin(f.t * 7.5)
        person(p, 0, y, s, 1, '#33406b', '#1e2546', hair='#2a1a20', step=.16 * st, arms=((-80 + 6 * st, -84), (-100 - 6 * st, -96)))
        p.box(s * .15, y + s * .22, s * .33, y + s * .36, '#8a5536', r=4)
    clockface(f, 560, 330, 132, 11 + cl(u / 1.5), mix(40, 60, cl(u / 1.5)) % 60, lift=18)
    lamps(f, '#b9aabd', [(960, 440, 620, '#ffe9bc', .55)], .1)
    sign(f, 'FEB 28, 1966', 340, 170, 78, cl((u - .1) * 3), CREAM, WINE)


def duel(f, u, tension=0., split=0.):
    """Two heads in profile over one table."""
    for e, tone, hair, skin in ((-1, '#33406b', '#2a1a20', SKIN), (1, '#3a3d46', '#8d8087', mix_hex(SKIN, CORAL, .12))):
        with sheet(f, 24, 24) as p:
            with p.at(e * (560 + 260 * split), -560, e * -2 * tension, 1, sx=-e):
                p.poly(curve([(-420, -60), (-400, 330), (-280, 500), (-90, 560), (60, 540), (190, 420), (250, 200), (260, -60)], 8, False), tone)
                p.poly(curve([(-80, 500), (-70, 640), (70, 640), (80, 520)], 6), mix_hex(skin, EARTH, .18))
                p.poly([(-20, 560), (90, 600), (120, 520), (60, 470)], SNOW)
                head = curve([(-150, 760), (-140, 900), (-40, 975), (90, 950), (140, 870), (146, 800), (182, 742), (146, 722), (150, 690), (128, 672), (132, 640), (70, 610), (-20, 620), (-90, 660)], 8)
                p.poly(head, skin)
                p.poly(curve([(-160, 730), (-172, 880), (-90, 1000), (60, 1004), (150, 920), (140, 880), (40, 900), (-30, 870), (-50, 790), (-96, 730)], 8), hair)
                p.disc(-46, 770, 30, mix_hex(skin, EARTH, .15), squash=1.3)


def quit_(f, i):
    """Nose to nose over the desk. Two threads of speech pull against each other."""
    u = f.since(i)
    cam(f, (0, 30, .96), (0, 20, 1.1), u, 4)
    half = .46 * (f.q[i][1] - f.q[i][0])
    back(f, (0, '#4a1230'), (.5, '#b2363f'), (1, '#4a1230'))
    with sheet(f, 8, dark=.3) as p:
        p.poly([(0, 900), (1400, 900), (1400, -900), (0, -900)], '#8a2438')
    duel(f, u, ss(u / 3.))
    with sheet(f, 20, 18) as p:
        p.box(-1300, -900, 1300, -350, '#5c3528')
        p.box(-1300, -362, 1300, -344, '#c98a4a')
    talk = u < half
    with sheet(f, 12, dark=.35) as p:                                                  # words as paper arrows
        for e, on in ((-1, talk), (1, not talk)):
            if on:
                v0 = u if talk else u - half
                for n in range(6):
                    v = cl((v0 - .10 * n) / .35)
                    if v > 0:
                        y = 210 - 46 * n + 12 * math.sin(f.t * 8 + n)
                        ln = (190, 250, 210, 260, 160, 220)[n] * v
                        x0 = e * 250
                        p.line([(x0, y * .5 + 70), (x0 - e * ln, y)], CREAM if e < 0 else GOLD, 19)
    lamps(f, '#b38f9f', [(600 if talk else 1320, 420, 700, '#fff0cc', .6)])
    sign(f, 'I MIGHT QUIT.', 560, 130, 84, cl((u - .3) * 3) * (1 - ss((u - half) / .2)), CREAM, WINE)
    sign(f, '"ALWAYS THREATENING TO QUIT"', 1180, 130, 74, cl((u - half - .5) * 3), GOLD, WINE)


def fifteen(f, i):
    """Quarter past twelve. The door stands open, and he is a shadow in it."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (40, 20, 1.14), u, 3.6)
    back(f, (0, '#1d1230'), (1, '#3f2346'))
    floor(f, -260, '#2a1838', 6)
    with sheet(f, 12) as p:
        p.box(150, -260, 650, 440, '#120a1e')
        p.box(180, -260, 620, 410, '#ffe2a0')
        p.poly([(180, -260), (620, -260), (760, -520), (-60, -520)], '#ffe2a0', .5)
    with sheet(f, 18) as p:
        p.poly([(620, -260), (620, 410), (850, 470), (850, -330)], '#7a2c38')
        p.disc(820, 50, 13, GOLD)
    k = ss((u - .5) / 2.4)
    st = math.sin(f.t * 7)
    s = mix(620, 430, k)
    with sheet(f, 20, 20) as p:
        x, y = mix(-120, 400, k), mix(-420, -262, k)
        person(p, x, y, s, 1, '#2a2f52', '#191c36', skin=mix_hex(SKIN, EARTH, .3), hair='#1f1420', step=.45 * st, arms=((-80 + 25 * st, -60 + 20 * st), (-100 - 25 * st, -95)))
    with sheet(f, 16) as p:                                                            # papers left behind
        for n in range(8):
            v = cl((u - .3 - .1 * n) / 1.4)
            with p.at(-820 + 92 * n + 30 * v, mix(160, -380 + 20 * (n % 3), v ** 1.4), 30 * n + 160 * v):
                p.box(-58, -40, 58, 40, mix_hex(SNOW, LILAC, .3))
    clockface(f, -520, 250, 190, 12.25, mix(0, 15, ss(u / 1.1)), lift=20)
    lamps(f, '#8f7aa0', [(*f.px(400, 60), 620, '#ffeab4', .6), (*f.px(-520, 250), 380, '#fff0d6', .45)], .15)
    sign(f, '15 MINUTES', *f.px(-520, 20), 84, cl((u - .5) * 3), GOLD, WINE)


def march(f, i):
    """Hats, boards, one sentence on all of them."""
    u = f.since(i)
    cam(f, (-60, 10, 1.05), (60, 0, 1.0), u, 3)
    back(f, (0, '#5fa8d4'), (.5, '#cfe6ea'), (1, CREAM))
    with sheet(f, 10) as p:                                                            # parliament with its veranda
        p.box(-900, -100, 900, 260, '#e6c996')
        p.box(-940, 250, 940, 284, '#c9a274')
        for n in range(15):
            p.box(-880 + 124 * n, -100, -862 + 124 * n, 250, SNOW)
        p.box(-900, 70, 900, 86, SNOW)
    for q in range(3):
        y = -130 - 105 * q
        with sheet(f, 12, 12) as p:
            n_ = 9 - q
            for n in range(n_):
                x = -1000 + 2060 * (n + .5 * (q % 2)) / n_ + ((f.t * 46 * (1 + .2 * q)) % (2060 / n_))
                bob = 9 * abs(math.sin(f.t * 5 + n + q))
                s = 250 + 46 * q
                tone = (TEAL, CORAL, '#3a3f63', AMBER, VIOLET, VELVET)[(n * 2 + q) % 6]
                lady = (n + q) % 3 == 0
                person(p, x, y - 210 + bob, s, 1, tone, hair=('#33202a', '#b5652f', '#8d8087', '#1f1620')[(n + 2 * q) % 4], dress=lady, long_hair=lady, hat=None if lady else ('#3a2f45' if n % 2 else None), step=.45 * math.sin(f.t * 5 + n), arms=((72, 88), (-96, -90)))
                if (n + q) % 2 == 0:
                    bx, by = x + s * .07, y - 210 + bob + s * 1.06
                    p.line([(bx, by - s * .1), (bx, by + 60)], '#8a5536', 9)
                    with p.at(bx, by + 92, 4 * math.sin(f.t * 3 + n)):
                        p.box(-118, -56, 118, 56, (SNOW, GOLD, CREAM)[(n + q) % 3], r=5)
                        if not f.clean:
                            c = p.c
                            c.select_font_face('Bebas Neue')
                            c.set_source_rgba(*col(WINE))
                            for line, yy in (('BRING', 8), ('UTZON BACK', 42)):
                                c.set_font_size(50 if yy > 20 else 44)
                                c.move_to(-c.text_extents(line)[4] / 2, yy - 2)
                                c.save()
                                c.translate(0, 0)
                                c.restore()
                            for line, yy, sz in (('BRING', 6, 46), ('UTZON BACK', -44, 50)):
                                c.save()
                                c.translate(0, yy)
                                c.scale(1, -1)
                                c.set_font_size(sz)
                                c.move_to(-c.text_extents(line)[4] / 2, 0)
                                c.show_text(line)
                                c.restore()
    lamps(f, '#e6dfdc', [(960, 420, 1000, '#fff8e0', .3)])


def arup(f, i):
    """Two friends at one drawing table; the sheet tears, and the halves drift apart."""
    u = f.since(i)
    cam(f, (0, 0, 1.06), (0, 0, 1.0), u, 4)
    back(f, (0, '#22304f'), (1, '#5f7aa0'))
    k = ss((u - 1.7) / 1.5)
    gap = 250 * k
    if k > 0:
        with sheet(f, 0, dark=0, rim=0) as p:
            p.box(-gap, -700, gap, 700, '#120c22')
    jag = [(0, 700)] + [(22 * (1 if n % 2 else -1), 620 - 84 * n) for n in range(16)] + [(0, -700)]
    for e in (-1, 1):
        with sheet(f, 30 if k else 0, 26, .6) as p:
            p.poly([(x + e * gap, y) for x, y in jag] + [(e * 1500, -700), (e * 1500, 700)], ('#3a4f78', '#4a5f78')[e > 0])
        with sheet(f, 14) as p:
            with p.clip([(x + e * gap, y) for x, y in jag] + [(e * 1500, -700), (e * 1500, 700)]):
                x0 = e * gap
                p.box(-520 + x0, -60, 520 + x0, -34, '#c98a4a')
                for a in (-460, 450):
                    p.box(a + x0, -420, a + 18 + x0, -50, '#8a5536')
                with p.at(x0, 0):
                    p.poly([(-330, -34), (330, -34), (300, -22), (-300, -22)], SNOW)
                    flat_sails(p, -230, 30, 460, SNOW, base='#c98a4a')
    with sheet(f, 20, 18) as p:
        person(p, -560 - gap * 1.1, -400, 590, 1 if k < .5 else -1, '#33406b', '#1e2546', hair='#2a1a20', arms=((-35 + 20 * k, 0), (-98, -104)))
    with sheet(f, 20, 18) as p:
        x = 560 + gap * 1.1
        person(p, x, -400, 580, -1, '#8a6a4a', '#4a3a33', hair='#d8d0d4', arms=((-35, 0), (-98, -104)))
    floor(f, -410, '#1a2038', 4, boards=False)
    lamps(f, '#b9c0d6', [(440, 440, 620, '#dfe9ff', .35), (1480, 440, 620, '#fff0cc', .35)])
    sign(f, 'JØRN UTZON', 400 - gap * .4, 150, 62, cl((u - .2) * 3), CREAM, WINE)
    sign(f, 'OVE ARUP', 1520 + gap * .4, 150, 62, cl((u - .2) * 3), CREAM, WINE)


def jet66(p, x, y, s, turn=0., door=1.):
    """An airliner of the sixties from the side, cut so that we look through its windows."""
    with p.at(x, y, turn, s):
        p.poly([(-250, 24), (-330, 150), (-286, 150), (-170, 40)], CORAL)
        p.poly(curve([(-330, 40), (-250, 50), (150, 50), (250, 36), (310, 2), (250, -26), (150, -36), (-180, -34)], 8), SNOW)
        p.box(-270, 2, 252, 12, CORAL)
        for n in range(15):
            p.box(-190 + 25 * n, 16, -178 + 25 * n, 32, NAVY, r=3)
        p.poly([(262, 16), (292, 8), (276, 24), (250, 30)], NAVY)
        p.poly([(40, -10), (-120, -84), (-170, -84), (-60, -10)], '#cfd6e6')
        for a in (-70, -20):
            p.poly(curve([(a - 30, -52), (a + 30, -50), (a + 34, -66), (a + 24, -78), (a - 30, -76)], 5), GREY)
        p.poly([(-300, 40), (-370, 62), (-380, 54), (-290, 26)], '#cfd6e6')
        p.box(176, -24, 204, 36, '#2b2f4a', r=4)
        p.box(176 - 30 * door, -24, 204 - 30 * door, 36, '#e6edf4', r=4)


def plane(f, i):
    """The stairs are already moving. A family runs."""
    u = f.since(i)
    cam(f, (-50, 0, 1.02), (60, 10, 1.1), u, 3.4)
    back(f, (0, '#31366e'), (.5, '#b2608a'), (.75, '#f6a46a'), (1, BUTTER))
    with sheet(f, 8) as p:
        p.box(-1100, -190, 1100, -110, '#6b4a78')
        p.box(-760, -110, -600, 60, '#6b4a78')
        p.poly([(-800, 60), (-560, 60), (-590, 130), (-770, 130)], '#5a3c68')
        for n in range(20):
            p.box(-1050 + 110 * n, -160, -990 + 110 * n, -136, BUTTER, .8)
    with sheet(f, 14) as p:
        p.box(-1300, -900, 1300, -190, '#4f4660')
        for n in range(8):
            p.box(-1200 + 320 * n, -330, -1060 + 320 * n, -318, BUTTER)
    with sheet(f, 22, 22) as p:
        jet66(p, 330, 60, 2.15, 0, 1 - .55 * ss(u / 3.5))
    with sheet(f, 16) as p:                                                            # stairs
        x0 = 690 + 10 * math.sin(f.t * 9) * (u > 2.4)
        n_ = 11
        pts = []
        for n in range(n_):
            a, b = x0 - 330 + 35 * n, -330 + 31 * n
            pts += [(a, b), (a, b + 31)]
        p.poly(pts + [(x0 + 90, 8), (x0 + 90, -24), (x0 - 290, -330)], '#e6edf4')
        for n in range(0, n_ + 1, 2):
            a, b = x0 - 330 + 35 * n, -330 + 31 * n
            p.line([(a, b + 20), (a, b + 110)], SLATE, 5)
        p.line([(x0 - 330, -220), (x0 + 40, 108)], SLATE, 8)
    with sheet(f, 16) as p:
        k = ss(u / 3.3)
        for n, (dx, h, tone, dress) in enumerate(((0, 210, '#33406b', False), (-120, 196, VIOLET, True), (-215, 150, CORAL, False), (-290, 128, GOLD, True))):
            x = mix(-700, 330, k) + dx
            y = -345 + 26 * max(0, (x - 360) / 35)
            st = math.sin(f.t * 12 + n)
            person(p, x, y + 5 * abs(st), h, 1, tone, hair='#33202a', dress=dress, long_hair=dress, lean=10, step=.8 * st, arms=((-30 + 50 * st, 20), (-130 - 40 * st, -60)))
            if n == 0:
                p.box(x + 30, y + 46, x + 96, y + 92, '#8a5536', r=5)
    lamps(f, '#c3aec4', [(1300, 420, 800, '#ffe6b4', .45)])
    sign(f, 'APRIL 28, 1966', 430, 170, 72, cl((u - .2) * 3), CREAM, WINE)


def years(f, i):
    """Through the window of the plane: the grey sails get small."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#4f7fc4'), (.5, '#f0b0a0'), (1, BUTTER))
    k = ss(u / 3.6)
    c = orbit(mix(34, 60, k), mix(24, 36, k), mix(1250, 3000, k), (0, 0, 40), 36, (W / 2, mix(560, 620, k)))
    water(f, c, '#2f6f8f', '#f0c0a8')
    with sheet(f, 6, screen=True) as p:                                                # the city shore behind
        p.poly(c.poly([(-420, -900, 0), (-420, 700, 0), (-2600, 1400, 0), (-2600, -1500, 0)]), '#7d9a6a')
        m = Model(c)
        r = np.random.default_rng(3)
        for a, b, h in r.random((46, 3)):
            x, y = -520 - 1300 * a, -700 + 1300 * b
            m.box(x, y, x + 90, y + 90, 0, 60 + 260 * h * h, ('#c98a7c', '#d9a98a', '#a8708a')[int(h * 9) % 3])
        m.paint(p)
    whole(f, c, raw='#a89f9a', glass=False, lift=7)
    for n in range(3):
        cloud(f, (300 + 700 * n + f.t * 60) % 2300 - 200, 250 + 170 * ((n * 2) % 3), 190, SNOW, 18, n + 3, a=.9)
    with sheet(f, 30, 34, .6, screen=True) as p:                                       # the cabin wall with its round window
        c_ = p.c
        from kit.cut import C as cairo
        c_.new_path()
        for q in [(-10, -10), (W + 10, -10), (W + 10, H + 10), (-10, H + 10)]:
            c_.line_to(*q)
        c_.close_path()
        c_.new_sub_path()
        for q in curve([(380, 110), (960, 60), (1540, 110), (1640, 460), (1540, 810), (960, 860), (380, 810), (280, 460)], 10):
            c_.line_to(*q)
        c_.close_path()
        c_.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c_.set_source_rgba(*col('#d9c6b8'))
        c_.fill_preserve()
        c_.set_source_rgba(*col('#a8968f'))
        c_.set_line_width(26)
        c_.stroke()
        c_.set_fill_rule(cairo.FILL_RULE_WINDING)
    with sheet(f, 28, 26, .6) as p:                                                    # his head, from behind, at the edge
        x, y = -790, -560
        p.poly(curve([(x - 330, y - 40), (x - 300, y + 300), (x - 130, y + 430), (x + 120, y + 420), (x + 260, y + 270), (x + 290, y - 40)], 8, False), '#2f3a66')
        p.disc(x + 10, y + 590, 150, SKIN, squash=1.15)
        p.poly(curve([(x - 160, y + 540), (x - 150, y + 690), (x - 30, y + 770), (x + 100, y + 740), (x + 158, y + 640), (x + 120, y + 590), (x + 90, y + 500), (x - 90, y + 480)], 8), '#2a1a20')
        p.disc(x + 130, y + 580, 30, mix_hex(SKIN, EARTH, .1), squash=1.4)
    lamps(f, '#d2c2c8', [(960, 440, 900, '#fff3d6', .35)])
    sign(f, '"TWO YEARS"', 1480, 190, 76, cl((u - 1.7) * 3), CREAM, WINE)


def never(f, i):
    """Dusk. His table, his lamp, his pencil. The chair stays pushed in."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (-60, -50, 1.2), u, 3.4)
    back(f, (0, '#1a1848'), (.5, '#6b3f86'), (1, '#e0806a'))
    with sheet(f, 8) as p:                                                             # the sails through the big window
        flat_sails(p, -560, -60, 1120, '#8f86a8', '#6d6490', base='#5a4a78')
        for x, h, r_ in ((-420, 470, 300), (360, 430, -330)):
            truss(p, (x, -60), (x, h), 22, 22, 14, '#4a3f6e', 4)
            truss(p, (x - r_ * .3, h), (x + r_, h), 16, 12, 12, '#4a3f6e', 4)
    swell(f, -70, 6, 190, '#4a3a7a', .8, 0, 8)
    with sheet(f, 20, 20) as p:
        for x in (-700, 0, 700):
            p.box(x - 12, -250, x + 12, 600, '#1d1230')
        p.box(-1200, 440, 1200, 600, '#1d1230')
        p.box(-1200, -900, 1200, -230, '#1d1230')
    with sheet(f, 22, 20) as p:
        p.box(-420, -236, 520, -206, '#8a5536')
        for e in (-380, 470):
            p.box(e, -620, e + 20, -230, '#5c3528')
        p.poly([(-160, -206), (260, -206), (230, -192), (-130, -192)], SNOW)
        p.line([(380, -206), (420, -70), (300, 10)], GREY, 10)
        p.poly([(240, -20), (330, 42), (352, -14)], VELVET)
        pencil(p, 40, -190, 4, .8)
        for e in (-70, 60):
            p.box(40 + e, -520, 54 + e, -130, '#a8683a')
        p.box(-40, -180, 120, -130, '#a8683a', r=8)
    off = ss((u - 1.3) / .6)
    lamps(f, '#8f86b4', [(*f.px(150, -170), 420, '#ffe2a0', .95 * (1 - off)), (960, 380, 800, '#ffb8a0', .25)], .2)


SHOTS = [('gray', gray), ('bowl', bowl), ('sweden', sweden), ('million', million), ('two', two), ('facedown', facedown), ('lids', lids), ('bill', bill), ('hughes', hughes), ('owed', owed),
         ('noon', noon), ('quit', quit_), ('fifteen', fifteen), ('march', march), ('arup', arup), ('plane', plane), ('years', years), ('never', never)]
