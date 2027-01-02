"""Without him."""
from .props import *
from .part1 import harbor_back
from .part2 import table
from .part3 import pencil
from .part4 import rib_piece


def last(f, i):
    """The crown of the highest sail, and the last gap in it."""
    u = f.since(i)
    dur = f.q[i][1] - f.q[i][0]
    cam(f, (0, 60, 1.16), (0, -10, 1.0), u, 5.5)
    back(f, (0, '#3f8fd0'), (.6, '#bfe2ea'), (1, '#fbe9c6'))
    cloud(f, 340, 270, 190, SNOW, 12, 3)
    bridge(f, -480, -420, 520, '#8fbad0')
    k = ss((u - 1.0) / (dur - 1.9))
    with sheet(f, 22, 20) as p:                                                        # two rising rows of ribs meet at the top
        for e in (-1, 1):
            for n in range(8):
                x, y = e * (96 + 128 * n), 150 - 9 * n * n - 26 * n
                rib_piece(p, x, y - 420, e * (7 + 4.4 * n), 122, 900, mix_hex(CONC, SNOW, .18 + .05 * (n % 2)))
    y = mix(560, 128, k)
    sw = 16 * math.sin(f.t * 1.6) * (1 - k)
    with sheet(f, 26, 24) as p:
        p.line([(sw, 1000), (sw, y + 250)], PLUM, 9)
        for e in (-1, 1):
            p.line([(sw, y + 250), (sw + e * 52, y + 92)], PLUM, 7)
        p.poly([(sw - 62, y + 96), (sw + 62, y + 96), (sw + 54, y - 120), (sw - 54, y - 120)], p.shade(-60, 0, 60, 0, [(0, SNOW), (.5, '#f0d9a8'), (1, '#b9956a')]))
        p.box(sw - 30, y - 90, sw + 30, y + 66, '#c9a36a')
    with sheet(f, 16) as p:
        for e, tone in ((-1, CORAL), (1, TEAL)):
            p.box(min(e * 250, e * 560), 96, max(e * 250, e * 560), 110, '#8a5536')
            for q in (290, 520):
                p.box(e * q - 5, 110, e * q + 5, 210, '#f2602f')
            p.box(min(e * 250, e * 560), 200, max(e * 250, e * 560), 208, '#f2602f')
            person(p, e * 330, 110, 250, -e, tone, '#2b3a66', helmet=CREAM, arms=((20 + 10 * math.sin(f.t * 3 + e), 36), (-10, 20)))
    lamps(f, '#dcdde2', [(960, 380, 900, '#fff6dc', .35)])
    sign(f, 'NO. 2,194', 1610, 500, 88, cl((u - 1.6) * 3), GOLD, WINE, 'JANUARY 1967')


def deaths(f, i):
    """A row of helmets in the evening light. At the end hangs one alone."""
    u = f.since(i)
    half = .5 * (f.q[i][1] - f.q[i][0])
    f.view(mix(-170, 240, ss((u - half + .3) / 1.6)), 0, 1.06)
    back(f, (0, '#5f4a7a'), (.6, '#e08c6a'), (1, '#f9c98a'))
    with sheet(f, 8, par=.5) as p:
        flat_sails(p, -560, -190, 1000, '#b98a94', '#9a6f86', base='#8a5a6a')
    with sheet(f, 16) as p:
        p.box(-1500, 210, 1500, 262, '#8a5536')
        p.box(-1500, 250, 1500, 262, '#b5763f')
    tones = (CREAM, GOLD, CORAL, SNOW, TEAL, AMBER, CREAM, VELVET)
    for n in range(8):
        x = -880 + 168 * n if n < 7 else 900
        sw = 2.5 * math.sin(f.t * 1.2 + n)
        with sheet(f, 16, 14) as p:
            p.line([(x, 236), (x, 190)], PLUM, 9)
            with p.at(x, 190, sw):
                p.poly(curve([(-74, -96), (-70, -36), (0, 4), (70, -36), (74, -96)], 8, False), tones[n])
                p.box(-92, -110, 92, -92, mix_hex(tones[n], PLUM, .14), r=8)
                p.line([(0, -92), (0, 2)], mix_hex(tones[n], SNOW, .4), 9)
    floor(f, -360, '#3a2440', 6, boards=False)
    v = ss((u - half) / .8)
    lamps(f, (.86 - .34 * v, .78 - .32 * v, .84 - .26 * v), [(*f.px(900, 100), 420, '#ffe6c0', .75 * v), (700, 400, 700, '#fff0d0', .3 * (1 - v))])


def hall_(f, i):
    """A wall of drawers. He pulls one after another: empty, empty, empty."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (-40, 0, 1.1), u, 4)
    back(f, (0, '#1f4f4a'), (1, '#4f8f7a'))
    with sheet(f, 16) as p:
        p.box(-820, -330, 420, 460, '#8a5536')
    r = np.random.default_rng(3)
    for q in range(6):
        for n in range(4):
            x, y = -800 + 304 * n, 330 - 126 * q
            v = ss((u - 1.5 - .07 * ((n * 5 + q * 3) % 13)) / .3)
            with sheet(f, 6 + 26 * v, 6 + 20 * v) as p:
                d = 40 * v
                if v > .05:
                    p.poly([(x + 8, y + 104), (x + 282, y + 104), (x + 282 + d * .4, y + 104 - d), (x + 8 - d * .4, y + 104 - d)], '#2a1a20')
                p.box(x - d * .3, y - d, x + 290 + d * .3, y + 104 - d, '#c98a4a')
                p.box(x + 92, y + 30 - d, x + 198, y + 64 - d, CREAM)
                p.box(x + 118, y + 10 - d, x + 172, y + 20 - d, '#5c3528', r=4)
    with sheet(f, 22, 20) as p:
        x = 640
        a = 20 * math.sin(f.t * 3)
        person(p, x, -410, 640, -1, '#5f6f8c', '#33364a', hair='#4a3326', arms=((-4 + a * .5, 8), (-60, -20 + a)))
        p.poly([(x - 14, 84), (x + 14, 84), (x + 18, -40), (x, -66), (x - 16, -40)], GOLD)
    floor(f, -360, '#4a2c2a', 6, boards=False)
    lamps(f, '#c3ccc4', [(1100, 440, 900, '#fff0cc', .4)])
    sign(f, 'PETER HALL', 1650, 140, 66, cl((u - .4) * 3), CREAM, WINE, 'ARCHITECT')


def sketches(f, i):
    """A snow of loose sheets with quick lines on them."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#5b3a8c'), (1, '#e0849a'))
    r = np.random.default_rng(12)
    for q in range(3):
        with sheet(f, 10 + 8 * q, 10 + 6 * q) as p:
            for n in range((16, 12, 7)[q]):
                a, b, c_, d = r.random(4)
                s = (.55, .85, 1.35)[q]
                x = mix(-1000, 1000, a) + 60 * math.sin(f.t * .9 + 7 * b)
                y = 680 - (b * 1400 + f.t * (120 + 70 * q)) % 1400
                with p.at(x, y, 24 * math.sin(f.t * 1.1 + 9 * c_) + 50 * (d - .5), s, sx=s * (.7 + .3 * math.cos(f.t * 1.3 + 5 * a))):
                    p.box(-140, -96, 140, 96, (SNOW, CREAM, '#f2e6f2')[n % 3])
                    kind = (n + q) % 4
                    if kind == 0:
                        sketch(p, -110, -50, 220, 110, 1, '#2b2346', 4)
                    elif kind == 1:
                        for e in range(5):
                            p.line([(-100 + 22 * e, -60), (-60 + 30 * e, 60)], '#2b2346', 4)
                        p.line([(-110, 20), (110, 34)], CORAL, 4)
                    elif kind == 2:
                        for e in range(4):
                            p.disc(-10, 0, 20 + 17 * e, None, edge='#2b2346', ew=3.5, squash=.8)
                    else:
                        p.line([(110 * math.cos(v) * v / 9, 70 * math.sin(v) * v / 9) for v in np.linspace(0, 9, 40)], '#2b2346', 4)
    lamps(f, '#d8cbe0', [(960, 440, 950, '#fff3d6', .35)])
    half_ = .5 * (f.q[i][1] - f.q[i][0])
    sign(f, 'SKETCHES: YES', 960, 360, 110, cl((u - .2) * 3), CREAM, WINE)
    sign(f, 'WORKING PLANS: 0', 960, 560, 110, cl((u - half_) * 3), VELVET, CREAM)


def glass(f, i):
    """Evening. Sheets of glass sink into the mouths of the sails, and the light goes on behind them."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#1b2260'), (.5, '#8a4a90'), (.7, '#f28a6a'), (1, BUTTER))
    c = orbit(64 - 6 * u, 6, mix(640, 540, ss(u / 4)), (90, 0, 92), 40, (W / 2, H / 2 + 10))
    water(f, c, '#2f2a70', '#e8908a', tone=BUTTER)
    m = Model(c, white='#f2e6ee')
    podium(m, '#b98a86')
    with sheet(f, 12, screen=True) as p:
        m.paint(p)
    for h in sorted(HALLS, key=lambda h: -np.linalg.norm(np.array((*HALLS[h][0], 60.)) - c.e)):
        m = Model(c, white='#fbf0ee', shade='#8a7ab4', warm='#ffb45a')
        n_ = 4 if h != 'rest' else 2
        for n in range(n_):
            for s in (-1, 1):
                m.half(h, n, s)
            v = ss((u - .35 - .28 * n - (.2 if h == 'minor' else 0)) / .8)
            if v > 0:
                before = len(m.faces)
                m.glass(h, n, lit=.15 + .75 * ss((u - 1.9) / .8))
                for q in range(before, len(m.faces)):
                    d, pts, tone, edge, w, lines, a = m.faces[q]
                    m.faces[q] = (d, pts + (0, 0, 150 * (1 - v)), tone, edge, w, lines, .35 + .6 * v)
        m.side(h)
        with sheet(f, 20, screen=True) as p:
            m.paint(p)
    lamps(f, '#b9aed0', [(960, 520, 620, '#ffd9a0', .2 + .4 * ss((u - 1.9) / .8))], .15 + .2 * ss((u - 1.9) / .8))
    sign(f, '1.5 ACRES OF GLASS', 430, 170, 74, cl((u - 1.7) * 3), CREAM, WINE)


def inside(f, i):
    """The long cut: under the concrete sails hangs a second, wooden building."""
    u = f.since(i)
    cam(f, (-60, 10, 1.0), (20, -20, 1.1), u, 4.4)
    back(f, (0, '#14204a'), (.7, '#4f3f86'), (1, '#c96a7a'))
    k = ss((u - .15) / 1.1)
    # the sails, cut along their length
    a2 = curve([(-330, -190), (-360, 40), (-250, 260), (-40, 420), (210, 500)], 12, False)
    a1 = curve([(-330, -190), (-520, -90), (-640, 60), (-720, 250)], 10, False)
    a3 = curve([(150, -190), (150, 20), (260, 210), (430, 320), (590, 360)], 12, False)
    a4 = curve([(500, -190), (530, -20), (640, 110), (820, 170)], 10, False)
    with sheet(f, 14) as p:                                                            # dark space below
        p.poly(a1[::-1] + a2[1:] + [(330, 400), (300, 230)] + a3[24:] + [(640, 250), (620, 110)] + a4[20:] + [(860, -190), (-720, -190)], '#22183f')
    with sheet(f, 20, 18) as p:
        for cv in (a1, a2, a3, a4):
            p.line(cv, SNOW, 34)
            p.line(cv, '#cdb9c6', 9)
            for n in range(0, len(cv), 3):
                p.disc(*cv[n], 5, '#a8553a')
    with sheet(f, 16) as p:
        p.box(-1000, -430, 1000, -190, GRAN)
        p.box(-1000, -202, 1000, -190, mix_hex(GRAN, CREAM, .5))
        for n in range(7):
            p.box(-860 + 270 * n, -400, -700 + 270 * n, -240, '#8a5f5a')
            p.box(-860 + 270 * n, -400, -700 + 270 * n, -388, '#5c3528')
    if k > 0:                                                                          # the hall slides in, all wood and light
        dy = 60 * (1 - k)
        hallshape = curve([(-430, -184), (-440, -60), (-330, 90), (-150, 210), (60, 240), (250, 190), (370, 60), (420, -80), (430, -184)], 10, False)
        with sheet(f, 18, 18, a=k) as p:
            p.poly([(x, y - dy) for x, y in hallshape], '#d99a4f')
            inner = [(x * .93, -184 + (y + 184) * .93 - dy) for x, y in hallshape]
            p.poly(inner, '#f4c983')
            with p.clip(inner):
                for n in range(13):                                                    # ceiling ribs
                    x = -380 + 64 * n
                    p.poly([(x, 300 - dy), (x + 40, 300 - dy), (x * .55 + 30, 100 - dy), (x * .55 + 8, 100 - dy)], '#e0a45c')
                p.box(268, -130 - dy, 400, 90 - dy, '#b5763f')                          # organ
                for n in range(11):
                    p.box(274 + 11 * n, -110 - dy, 282 + 11 * n, 20 + 56 * math.sin(math.pi * (n + .5) / 11) - dy, '#e6edf4', r=3)
                p.poly([(120, -184 - dy), (120, -140 - dy), (420, -140 - dy), (420, -184 - dy)], '#8a5536')
                rows = 13                                                              # raked seats with people
                for n in range(rows):
                    x = 96 - 38 * n
                    y = -176 + 1.1 * n * n - dy
                    p.poly([(x - 40, -190 - dy), (x - 40, y), (x, y), (x, -190 - dy)], mix_hex('#9c3f5a', PLUM, .06 * (n % 2)))
                    p.disc(x - 18, y + 26, 9, SKIN)
                    p.box(x - 27, y, x - 9, y + 20, (TEAL, CORAL, VIOLET, GOLD, NAVY)[n % 5], r=5)
                for n in range(8):
                    x = 142 + 17 * n
                    b = 5 * math.sin(f.t * 7 + n)
                    p.box(x - 6, -140 - dy, x + 6, -114 - dy, PLUM, r=4)
                    p.disc(x, -106 - dy, 6, SKIN)
                    p.line([(x - 10, -122 + b - dy), (x + 12, -118 - b - dy)], '#7a3c2a', 3)
            p.poly(inner, None, edge=SNOW, ew=5)
        with sheet(f, 0, dark=0, rim=0) as p:
            for n in range(4):
                v = (f.t * .5 + n / 4) % 1
                p.disc(200, -110 - dy, 50 + 330 * v, None, .6 * (1 - v) * k, edge=SNOW, ew=4)
    lamps(f, '#a9a3c8', [(*f.px(0, -40), 620, '#ffe2ae', .25 + .55 * k)], .15 * k)
    sign(f, '2,700 SEATS', 1540, 170, 84, cl((u - 1.9) * 3), CREAM, WINE)


def queen(f, i):
    """From behind: a blue coat, a hat, a lectern; in front of her, flags, boats and balloons."""
    u = f.since(i)
    cam(f, (-40, -10, 1.1), (40, 10, 1.0), u, 4)
    back(f, (0, '#3f97dc'), (.6, '#c9e9f2'), (1, CREAM))
    bridge(f, -520, 40, 420, '#8fbcd6')
    swell(f, 30, 8, 200, LAGOON, 1.1, 0, 8)
    with sheet(f, 12) as p:
        for n in range(7):
            x = -900 + 290 * n + 20 * math.sin(f.t * .7 + n)
            p.poly([(x - 56, 10), (x + 56, 10), (x + 38, -24), (x - 38, -24)], (VELVET, NAVY, CREAM)[n % 3])
            p.poly([(x - 4, 18), (x - 4, 170), (x - 62, 24)], SNOW)
            p.poly([(x + 6, 18), (x + 6, 150), (x + 62, 24)], (CORAL, GOLD, MINT)[n % 3])
    r = np.random.default_rng(2)
    with sheet(f, 12) as p:
        for n in range(44):
            a, b, c_ = r.random(3)
            y = -260 + (b * 1100 + max(0, u - .3) * 260 * (.7 + .6 * c_)) % 1100 if u > .3 else -900
            x = mix(-960, 960, a) + 24 * math.sin(f.t * 1.4 + 9 * c_)
            p.line([(x, y - 30), (x + 6 * math.sin(f.t * 3 + n), y - 86)], SNOW, 2, .7)
            p.disc(x, y, 27, (CORAL, GOLD, TEAL, VELVET, VIOLET, SNOW)[n % 6], squash=1.15)
            p.disc(x - 8, y + 10, 7, SNOW, .6)
    for e in (-1, 1):
        with sheet(f, 14) as p:
            for n in range(3):
                x = e * (420 + 230 * n)
                p.line([(x, -420), (x, 360)], GREY, 9)
                w = [(x + 7 + 24 * q, 350 - 8 * math.sin(f.t * 5 - q * .9 + n)) for q in range(8)]
                p.poly(w + [(a, b - 104) for a, b in w[::-1]], (NAVY, VELVET, GOLD)[n])
                p.line([(a, b - 52) for a, b in w], SNOW, 13)
    crowd(f, -190, 17, 120, 5, rows=2, hats=.5)
    with sheet(f, 18) as p:
        p.box(-1200, -900, 1200, -352, GRAN)
        p.box(-1200, -366, 1200, -350, mix_hex(GRAN, CREAM, .5))
        p.box(-300, -900, 300, -350, VELVET)
    with sheet(f, 24, 22) as p:
        x = 0
        p.poly([(-130, -352), (130, -352), (110, -90), (-110, -90)], '#8a5536')
        p.box(-140, -96, 140, -72, '#c98a4a')
    with sheet(f, 22, 20) as p:
        y = -400
        p.poly(curve([(-96, y), (-108, y + 190), (-76, y + 350), (-40, y + 392), (40, y + 392), (76, y + 350), (108, y + 190), (96, y)], 7, False), '#4f9fd6')
        p.disc(0, y + 440, 48, '#5a3a2a', squash=1.05)
        p.poly(curve([(-62, y + 462), (-50, y + 506), (0, y + 522), (50, y + 506), (62, y + 462)], 7), '#3a86c0')
        p.disc(0, y + 462, 78, '#4f9fd6', squash=.2)
        p.disc(44, y + 500, 16, SNOW)
    lamps(f, '#e6e4e4', [(960, 420, 950, '#fff8e0', .25)])
    sign(f, 'OCTOBER 20, 1973', 430, 150, 70, cl((u - .1) * 3), CREAM, WINE)
    sign(f, '10 YEARS LATE', 1500, 150, 76, cl((u - 2.6) * 3), VELVET, CREAM)


def party(f, i):
    """From the air: the finished house, the water white with boats, paper fire in the sky."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#1b1f5c'), (.35, '#6b3f96'), (.6, '#f08a7a'), (1, BUTTER))
    c = orbit(mix(-26, -6, ss(u / 3.2)), mix(21, 16, ss(u / 3)), mix(1020, 1180, ss(u / 3)), (-10, 0, 70), 38, (W / 2, H / 2 + 20))
    water(f, c, '#253a86', '#e89a9a', tone=BUTTER)
    for n in range(7):                                                                 # fireworks: paper rosettes
        t0 = .15 + .38 * n
        v = (u - t0) % 2.6
        if u > t0 and v < 1.1:
            x, y = (250, 1720, 190, 1500, 430, 1790, 1600)[n], (340, 200, 130, 340, 270, 400, 120)[n]
            with sheet(f, 10, dark=.3, screen=True, a=1 - ss((v - .6) / .5)) as p:
                for q in range(16):
                    a = 2 * math.pi * q / 16
                    d = 150 * eo(v / .5)
                    p.line([(x + d * .45 * math.cos(a), y + d * .45 * math.sin(a) + 40 * v * v), (x + d * math.cos(a), y + d * math.sin(a) + 60 * v * v)], (GOLD, CORAL, MINT, SNOW)[(n + q % 2) % 4], 11 * (1 - .6 * v))
    r = np.random.default_rng(8)
    boats = sorted([(mix(-900, 1100, a), mix(-900, 900, b), c_, d) for a, b, c_, d in r.random((150, 4))], key=lambda q: -np.hypot(q[0] - c.e[0], q[1] - c.e[1]))
    def fleet(front):
        with sheet(f, 6, dark=.35, screen=True) as p:
            for x, y, c_, d in boats:
                if -470 < x < 320 and -250 < y < 270 or x < -430 and abs(y) < 500:
                    continue
                near = np.hypot(x - c.e[0], y - c.e[1]) < np.hypot(c.e[0], c.e[1])
                if near != front:
                    continue
                q = c.q((x, y, 0))
                if q[2] < 120:
                    continue
                x += 10 * math.sin(f.t * .8 + 9 * d)
                a, b = c((x, y, 0))
                s = c.scale((x, y, 0)) * (13 + 14 * d)
                p.poly([(a - s, b - s * .2), (a + s, b - s * .2), (a + s * .7, b + s * .22), (a - s * .7, b + s * .22)], (SNOW, CORAL, GOLD, '#1f6b4a')[int(c_ * 4)])
                if c_ > .35:
                    p.poly([(a, b - s * .25), (a, b - s * 2.3), (a + s * .95, b - s * .3)], SNOW)
                    p.poly([(a - s * .1, b - s * .3), (a - s * .1, b - s * 1.9), (a - s * .8, b - s * .3)], (CORAL, CREAM, MINT, GOLD)[int(d * 4)])
                else:
                    p.box(a - s * .5, b - s * .75, a + s * .5, b - s * .2, CREAM)
    fleet(False)
    whole(f, c, lit=.8, lift=12, shade='#a88fc8', warm='#ffb45a')
    fleet(True)
    lamps(f, '#c3b4d2', [(960, 560, 820, '#ffe6bc', .45)], .2)
    letters(f, '300,000', 960, 215, 190, (GOLD,), (u - .6) * 1.5, lift=20)


def name(f, i):
    """A microphone, a pool of light, and nobody in it."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (0, -20, 1.12), u, 3)
    f.sun = (0, .9)
    back(f, (0, '#3a0d24'), (1, '#7a1f38'))
    with sheet(f, 18, 24) as p:
        for n in range(15):
            x = -1050 + 150 * n
            p.poly(curve([(x - 75, 700), (x + 75, 700), (x + 70 + 8 * math.sin(f.t + n), -260), (x - 70 + 8 * math.sin(f.t + n), -260)], 5), p.shade(x - 75, 0, x + 75, 0, [(0, '#4a1028'), (.45, '#a8283f'), (1, '#4a1028')]))
    floor(f, -260, '#4a2030', 8)
    with sheet(f, 20, 18) as p:
        p.disc(0, -352, 82, PLUM, squash=.24)
        p.line([(0, -350), (0, 70)], GREY, 13)
        p.line([(0, 70), (46, 112)], GREY, 11)
        with p.at(60, 128, -42):
            p.box(-22, -16, 22, 66, SLATE, r=20)
            for n in range(4):
                p.line([(-20, 4 + 14 * n), (20, 4 + 14 * n)], GREY, 4)
    with sheet(f, 18, 16) as p:                                                        # an empty chair with a name on it
        x = 430
        for e in (-96, 84):
            p.line([(x + e, -110), (x + e * 1.12, -370)], '#c98a4a', 17)
        p.box(x - 116, -126, x + 104, -100, '#e0a45c', r=8)
        p.box(x - 116, -108, x - 96, 150, '#c98a4a', r=6)
        p.box(x + 84, -108, x + 104, 150, '#c98a4a', r=6)
        p.box(x - 100, 60, x + 90, 140, CREAM)
    if not f.clean:
        a, b = f.px(425, 82)
        f.s.text('UTZON', a, b, 54 * f.z, rgb(WINE), cl((u - .6) * 2), 'Limelight', outline=0, shadow=False)
    lamps(f, '#5f4a68', [('cone', 960, -160, 960, 830, 330, '#fff0c6', .95), (*f.px(430, -40), 380, '#ffd9b0', .6)], .1)
    dust(f, 40)


def gamblers(f, i):
    """Lottery tickets come flying and put the sails together."""
    u = f.since(i)
    f.view(0, 0, mix(1.0, 1.05, ss(u / 4)))
    back(f, (0, '#0f5a5f'), (1, '#4fb59a'))
    r = np.random.default_rng(15)
    with sheet(f, 14) as p:
        p.box(-760, -330, 790, -250, GRAN)
        p.box(-700, -302, 730, -282, mix_hex(GRAN, PLUM, .5))
    shapes_ = []
    for q in SKETCH:
        cv = curve(q, 10, False)
        shapes_.append([(-690 + a * 1420, -250 + (b - .10) * 1420 * .46) for a, b in cv])
    import cv2 as cv_
    items = []
    for s, pts in enumerate(shapes_):
        P = np.array(pts, np.float32)
        (x0, y0), (x1, y1) = P.min(0), P.max(0)
        for a in np.arange(x0, x1, 47):
            for b in np.arange(y0, y1, 30):
                if cv_.pointPolygonTest(P.reshape(-1, 1, 2), (float(a + 20), float(b + 13)), False) >= 0:
                    items.append((a + 20, b + 13, s))
    order_ = r.permutation(len(items))
    for lay_ in range(3):
        with sheet(f, 8, 7) as p:
            for j in order_[lay_::3]:
                x1, y1, s = items[j]
                a, b, c_, d = np.random.default_rng(1000 + int(j)).random(4)
                v = ss((u - .05 - 2.2 * (j % 97) / 97) / .8)
                x0, y0 = (-1200 if a < .5 else 1200), mix(-300, 800, b)
                x, y = mix(x0, x1, v), mix(y0, y1, v) + 200 * math.sin(math.pi * v) * (c_ - .3)
                if abs(x) > 1060:
                    continue
                with p.at(x, y, 540 * (1 - v) * (c_ - .5) + (d - .5) * 14):
                    p.box(-28, -18, 28, 18, (SNOW, CREAM, BUTTER, '#ffe0d0')[int(d * 4)], r=3)
                    p.box(-23, -11, -7, 11, (VELVET, TEAL, VIOLET, AMBER)[s], r=2)
                    p.line([(0, 5), (21, 5)], GREY, 3.5)
                    p.line([(0, -5), (15, -5)], GREY, 3.5)
    lamps(f, '#c9d6cf', [(960, 480, 950, '#fff3d0', .4)])
    sign(f, '496 LOTTERIES', 1500, 170, 92, cl((u - 2.2) * 3), GOLD, WINE)


def ropes(f, i):
    """A white slope as big as a hill, and three people on ropes."""
    u = f.since(i)
    f.view(mix(-20, 30, ss(u / 4)), mix(40, -30, ss(u / 4)), 1.06)
    back(f, (0, '#2f86d0'), (.6, '#a8dcf0'), (1, '#fbe9c6'))
    swell(f, -250, 8, 200, LAGOON, 1., 0, 6)
    bridge(f, 690, -210, 260, '#8fbcd6')
    cx, cy = -1050, -1180
    rr = 1720
    with sheet(f, 26, 26) as p:
        edge = [(cx + rr * math.cos(a), cy + rr * math.sin(a)) for a in np.linspace(1.32, .18, 60)]
        p.poly(edge + [(900, -900), (-1400, -900), (-1400, 700)], p.shade(300, 300, -700, -300, [(0, SNOW), (1, '#d9cfe0')]))
        with p.clip(edge + [(900, -900), (-1400, -900), (-1400, 700)]):
            for n in range(22):                                                        # ribs fan, with chevron tiles between
                a = .20 + .056 * n
                q0, q1 = (cx + 500 * math.cos(a), cy + 500 * math.sin(a)), (cx + rr * math.cos(a), cy + rr * math.sin(a))
                p.line([q0, q1], '#c9b7c6', 7)
                for e in range(24):
                    d = 800 + 40 * e
                    m = a + .028
                    p.line([(cx + d * math.cos(a), cy + d * math.sin(a)), (cx + (d - 34) * math.cos(m), cy + (d - 34) * math.sin(m)), (cx + d * math.cos(a + .056), cy + d * math.sin(a + .056))], '#dccfd8', 3)
    with sheet(f, 16, 14) as p:
        for n, (a, d0, tone) in enumerate(((.96, 200, CORAL), (.79, 330, GOLD), (.62, 180, TEAL))):
            d = d0 + 34 * u + 9 * math.sin(f.t * 2 + n)
            top = (cx + rr * math.cos(a), cy + rr * math.sin(a))
            x, y = cx + (rr - d) * math.cos(a), cy + (rr - d) * math.sin(a)
            p.line([top, (x + 30 * math.cos(a), y + 30 * math.sin(a))], VELVET, 6)
            nx, ny = math.cos(a), math.sin(a)
            t = math.degrees(a) - 90
            with p.at(x, y, t * .2):
                st = .5 + .1 * math.sin(f.t * 3 + n)
                person(p, 0, -60, 170, -1, tone, '#2b3a66', helmet=CREAM, lean=-16, step=st, arms=((60, 88), (-20 + 30 * abs(math.sin(f.t * 5 + n)), 0)))
    lamps(f, '#e4e2e6', [(1100, 300, 1000, '#fff8e0', .3)])
    sign(f, 'EVERY 5 YEARS', 420, 170, 76, cl((u - .8) * 3), CREAM, WINE)


def tap(f, i):
    """Close: the hammer, the tile, the ring of sound, and an ear."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (30, 0, 1.1), u, 3)
    back(f, (0, '#d9cfd6'), (1, '#f6ece6'))
    beat = .62
    ph = (u % beat) / beat
    n_ = int(u / beat)
    hit = 1 - ss(ph / .22) if ph < .22 else ss((ph - .55) / .45)
    with sheet(f, 7, 6) as p:                                                          # the wall of tiles
        for a in range(-5, 6):
            for b in range(-3, 5):
                x, y = a * 226 + (b % 2) * 0, b * 226 - 90
                on = (a, b) == (0, 0) and ph < .35
                p.box(x - 108, y - 108, x + 108, y + 108, mix_hex(SNOW if (a + b) % 3 else '#f4ead9', GOLD, .45 * (1 - ph / .35) if on else 0), r=8)
                p.poly([(x - 96, y + 20), (x - 96, y + 96), (x + 10, y + 96)], '#ffffff', .7)
    with sheet(f, 8, dark=.25) as p:
        for q in range(3):
            v = ph * 1.25 - .14 * q
            if 0 < v < 1:
                p.disc(0, -90, 60 + 470 * v, None, 1 - v, edge=(TEAL, LAGOON, MINT)[q], ew=12 * (1 - v) + 2)
    with sheet(f, 26, 22) as p:
        with p.at(470, -330, 34 - 34 * (1 - hit) - 8):
            pass
        an = 26 * hit
        with p.at(620, -250, an):
            p.line([(0, 0), (-560, 190)], '#c98a4a', 27)
            with p.at(-568, 192, -18):
                p.box(-38, -96, 38, 70, SLATE, r=10)
                p.box(-30, -112, 30, -90, GREY, r=6)
        hand(p, 540, -190 + 0.4 * an, 1.1, 156 + an, CORAL, pose='grip', flip=1)
    with sheet(f, 24, 22) as p:                                                        # listening
        x, y = -790, 60
        p.poly(curve([(x - 300, y - 400), (x - 300, y + 420), (x + 60, y + 430), (x + 170, y + 250), (x + 190, y + 40), (x + 226, y - 30), (x + 176, y - 70), (x + 168, y - 190), (x + 60, y - 260), (x + 30, y - 400)], 7), SKIN)
        p.poly(curve([(x - 320, y + 180), (x - 320, y + 470), (x + 80, y + 470), (x + 190, y + 262), (x + 40, y + 250), (x - 60, y + 190)], 7), CREAM)
        p.poly(curve([(x - 90, y + 110), (x - 20, y + 130), (x + 20, y + 60), (x - 6, y - 20), (x - 50, y - 70), (x - 92, y - 40)], 8), mix_hex(SKIN, CORAL, .25))
        p.line(curve([(x - 70, y + 84), (x - 26, y + 90), (x - 8, y + 48), (x - 40, y + 10)], 7, False), mix_hex(SKIN, EARTH, .45), 9)
        p.line(curve([(x + 120, y + 96), (x + 142, y + 84), (x + 166, y + 92)], 5, False), PLUM, 9)
    lamps(f, '#e2dce0', [(960, 560, 900, '#fff6dc', .3)])


def help_(f, i):
    """An old hand writes one word."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (0, -10, 1.1), u, 4)
    back(f, (0, '#5c3528'), (1, '#a8683a'))
    half_ = .55 * (f.q[i][1] - f.q[i][0])
    with sheet(f, 14) as p:                                                            # the letter with the harbour stamp
        with p.at(-420, 130, 7):
            p.box(-330, -230, 330, 230, CREAM)
            for n in range(6):
                q = mix_hex(CORAL, NAVY, n % 2)
                p.poly([(-330 + 110 * n, 230), (-280 + 110 * n, 230), (-300 + 110 * n, 208), (-350 + 110 * n, 208)], q)
            p.box(170, 60, 300, 196, SKYB)
            flat_sails(p, 178, 90, 114, SNOW)
            for n in range(3):
                p.disc(130 - 10 * n, 130, 44, None, .6, edge=PLUM, ew=4)
    easel_sheet(f, 180, -110, 1040, 560, -3, SNOW, 22, False)
    w = cl((u - half_) / .9)
    strokes = [[(0, 1), (.5, .5), (1, 1)], [(.5, .5), (.5, 0)], [(2.1, 1), (1.4, 1), (1.4, 0), (2.1, 0)], [(1.4, .52), (1.95, .52)],
               [(3.3, .88), (3.0, 1.0), (2.65, .9), (2.62, .68), (3.0, .5), (3.32, .32), (3.25, .08), (2.9, 0), (2.55, .14)]]
    tip = (-170, -240)
    with sheet(f, 0, dark=0, rim=0) as p:
        with p.at(180, -110, -3):
            for n, s in enumerate(strokes):
                v = cl(w * 5 - n)
                if v > 0:
                    cv = curve(s, 8, False) if n == 4 else [tuple(np.array(a) * (1 - t) + np.array(b) * t) for a, b in zip(s, s[1:]) for t in np.linspace(0, 1, 10)]
                    cv = cv[:max(2, int(len(cv) * v))]
                    pts = [(-330 + a * 200, -130 + b * 270) for a, b in cv]
                    p.line(pts, '#26306b', 22)
                    tip = pts[-1]
    tx, ty = 180 + tip[0] * .9986 + tip[1] * .052, -110 - tip[0] * .052 + tip[1] * .9986
    with sheet(f, 26, 22) as p:
        pencil(p, tx, ty, -34 + 3 * math.sin(f.t * 8) * (0 < w < 1), 1.25, NAVY)
        hand(p, tx + 190, ty - 128, 1.25, 146, '#8a8f9a', skin=mix_hex(SKIN, SNOW, .25), pose='grip', flip=1)
    lamps(f, '#cdb9ac', [(1040, 560, 850, '#fff0cc', .5)])
    sign(f, '1999', 320, 800, 110, cl((u - .1) * 3), CREAM, WINE)


TAPESTRY = (CORAL, GOLD, AMBER, TEAL, LAGOON, VELVET, CREAM, VIOLET, '#f2602f', MINT, NAVY, ROSE)


def room(f, i):
    """One room of the house is lifted out: a wall of wool grows, thread by thread."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#13406a'), (1, '#5fa8b8'))
    c = Cam((-26 + 5 * u, -74, 20), (0, 20, 9.5), 44)
    m = Model(c)
    def quad(pts, tone, bias=0.):
        m.add(pts, tone, bias)
    quad([(-34, -24, 0), (34, -24, 0), (34, 24, 0), (-34, 24, 0)], '#d9a566', 100)
    for n in range(17):
        quad([(-34 + 4 * n, -24, .02), (-33.8 + 4 * n, -24, .02), (-33.8 + 4 * n, 24, .02), (-34 + 4 * n, 24, .02)], '#b57f45', 99)
    quad([(-34, 24, 0), (34, 24, 0), (34, 24, 17), (-34, 24, 17)], '#e9dfd6', 90)
    quad([(34, -24, 0), (34, 24, 0), (34, 24, 17), (34, -24, 17)], '#cfe9ee', 85)
    for n in range(6):                                                                 # window wall on the harbour side
        y = -24 + 9.4 * n
        quad([(34, y, 0), (34, y + .7, 0), (34, y + .7, 17), (34, y, 17)], '#8a5536', 80)
    quad([(33.9, -24, 0), (33.9, 24, 0), (33.9, 24, 5), (33.9, -24, 5)], LAGOON, 83)
    with sheet(f, 22, 24, screen=True) as p:
        m.paint(p)
    with sheet(f, 10, screen=True) as p:                                               # the tapestry
        k = ss((u - .35) / 1.9)
        r = np.random.default_rng(4)
        n_ = 46
        for n in range(n_):
            if n / n_ > k:
                break
            x0, x1 = -23 + 46 * n / n_, -23 + 46 * (n + 1) / n_
            z = 2.2
            while z < 11.6:
                h = .6 + 2.6 * r.random()
                tone = TAPESTRY[int(r.random() * 12)]
                p.poly(c.poly([(x0, 23.8, z), (x1, 23.8, z), (x1, 23.8, min(11.6, z + h)), (x0, 23.8, min(11.6, z + h))]), tone, edge=tone, ew=.8)
                z += h
    m = Model(c)                                                                       # folded beams overhead
    for n in range(12):
        x0, x1 = -34 + 68 * n / 12, -34 + 68 * (n + 1) / 12
        xm = (x0 + x1) / 2
        m.add([(x0, -24, 17), (xm, -24, 14.6), (xm, 24, 14.6), (x0, 24, 17)], '#cdbdb2')
        m.add([(xm, -24, 14.6), (x1, -24, 17), (x1, 24, 17), (xm, 24, 14.6)], '#a8958f')
    with sheet(f, 14, screen=True) as p:
        m.paint(p)
    with sheet(f, 10, screen=True) as p:
        for x, y, h, tone, face in ((-14, -2, 5.6, CORAL, 1), (-11, -4, 5.3, TEAL, 1), (12, 4, 5.7, '#3a3f63', -1)):
            a, b = c((x, y, 0))
            s = c.scale((x, y, 0)) * h
            with p.at(a, b, 180, 1, sx=-1):
                person(p, 0, 0, s, face, tone, arms=((30, 60), (-98, -104)))
    lamps(f, '#cfd2d8', [(960, 520, 820, '#fff0cc', .4)])
    v = ss((u - .2) / 1.2)
    with sheet(f, 14, screen=True) as p:                                               # the thread that leads there, from far away
        gx, gy = c((-23, 23.8, 8))
        pts = [(mix(-20, gx, q), mix(90, gy, q * q) - 120 * math.sin(math.pi * q) * .6 + 26 * (1 - q) * math.sin(q * 9 + f.t)) for q in np.linspace(0, v, 40)]
        if len(pts) > 2 and v > .05:
            p.line(pts, CORAL, 7)
    sign(f, 'THE UTZON ROOM', 1530, 130, 70, cl((u - 1.0) * 3), CREAM, WINE, '2004')


def dies(f, i):
    """A bench by the sea. The sun goes down, and then there is only the bench."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (0, 10, 1.08), u, 4.4)
    k = ss(u / 3.8)
    back(f, (0, mix_hex('#4a4a8c', '#171640', k)), (.45, mix_hex('#e08c8a', '#5f3f7a', k)), (.62, mix_hex('#ffd08a', '#c9708a', k)), (1, '#c9708a'))
    with sheet(f, 6, dark=.2) as p:
        p.disc(0, mix(170, -70, k), 140, mix_hex(SNOW, '#ffb07a', k))
    for n in range(3):
        swell(f, -10 - 76 * n, 6 + 3 * n, 190 + 50 * n, mix_hex(('#b0708a', '#7a5a8c', '#4a4678')[n], '#1d1a48', .55 * k), .7 + .2 * n, n, 10)
    with sheet(f, 16) as p:
        p.poly(curve([(-1200, -250), (-400, -226), (300, -250), (1200, -216), (1200, -900), (-1200, -900)], 6, False), mix_hex('#4f4a5a', '#1a1630', k))
        for n in range(26):
            x = -1000 + 80 * n
            p.line([(x, -240), (x + 9 * math.sin(f.t * 1.4 + n), -196 + 14 * (n % 3))], mix_hex('#6b6a5a', '#1f1a38', k), 6)
    with sheet(f, 14) as p:
        y = -250
        for e in (-190, 190):
            p.box(e - 10, y - 30, e + 10, y + 70, '#2b1f38')
            p.box(e - 9, y + 60, e + 9, y + 200, '#2b1f38')
        p.box(-250, y + 58, 250, y + 78, '#7a4a3a')
        p.box(-250, y + 118, 250, y + 142, '#7a4a3a')
        p.box(-250, y + 164, 250, y + 188, '#7a4a3a')
    gone = ss((u - 1.3) / 1.3)
    if gone < 1:
        with sheet(f, 12, a=1 - gone) as p:                                            # an old man from behind
            y = -190
            p.poly(curve([(-82, y), (-86, y + 140), (-50, y + 210), (50, y + 210), (86, y + 140), (82, y)], 7, False), '#3a4a6a')
            p.disc(0, y + 262, 48, '#e6e0e4', squash=1.1)
            p.box(-20, y + 200, 20, y + 226, mix_hex(SKIN, EARTH, .2))
    with sheet(f, 8) as p:
        p.line([(110, -186), (190, -180)], GOLD, 9)
        p.line([(104, -187), (112, -186)], PLUM, 6)
    lamps(f, (.92 - .22 * k, .88 - .24 * k, .94 - .10 * k), [(960, 560, 700, '#ffd0a0', .3 * (1 - k))])


def son(f, i):
    """Two heads from behind, the young one turned to the old one."""
    u = f.since(i)
    cam(f, (0, 0, 1.06), (0, 0, 1.12), u, 2)
    back(f, (0, '#f2b07a'), (.6, '#ffe0a8'), (1, CREAM))
    with sheet(f, 8, dark=.25) as p:
        p.disc(0, 130, 330, '#fff0c8')
    with sheet(f, 24, 24) as p:
        for x, tone, hair, s in ((-300, '#3a4a6a', '#e6e0e4', 1.0), (310, '#8a5a4a', '#5a3a2a', 1.06)):
            y = -560
            p.poly(curve([(x - 300 * s, y - 60), (x - 280 * s, y + 260), (x - 150 * s, y + 390), (x - 50, y + 430), (x + 50, y + 430), (x + 150 * s, y + 390), (x + 280 * s, y + 260), (x + 300 * s, y - 60)], 8, False), tone)
            p.box(x - 52, y + 400, x + 52, y + 500, mix_hex(SKIN, EARTH, .15))
            t = 0 if x < 0 else -46
            p.disc(x + t * .5, y + 590 * s, 122, SKIN, squash=1.16)
            if x > 0:
                p.poly(curve([(x - 150, y + 640), (x - 176, y + 604), (x - 146, y + 590), (x - 140, y + 556), (x - 90, y + 520), (x - 60, y + 660)], 7), SKIN)
            p.poly(curve([(x - 128 + t * -.4, y + 560 * s), (x - 130 - t * -.2, y + 680 * s), (x - 40, y + 748 * s), (x + 60, y + 742 * s), (x + 132, y + 660 * s), (x + 122, y + 540 * s), (x + 60, y + 480 * s), (x - 60 - t, y + 488 * s)], 8), hair)
    lamps(f, '#e6d2c4', [(960, 380, 850, '#fff3d0', .35)])


def end(f, i):
    """An eye closes. In the dark behind it, the sails light up, rib by rib."""
    u = f.since(i)
    f.view(0, 0, 1)
    shut = ss((u - .35) / 1.15)
    if shut < 1:
        back(f, (0, '#e8b795'), (1, '#d99f80'))
        with sheet(f, 14) as p:
            eye = curve([(-620, 0), (-360, 210), (0, 270), (360, 210), (620, 10), (360, -170), (0, -220), (-360, -170)], 12)
            p.poly(eye, SNOW)
            with p.clip(eye):
                p.disc(0, 30, 226, '#2f6f8f')
                for n in range(36):
                    a = 2 * math.pi * n / 36
                    p.line([(100 * math.cos(a), 30 + 100 * math.sin(a)), (214 * math.cos(a), 30 + 214 * math.sin(a))], ('#5fb0c0', '#1f4f6f')[n % 2], 9)
                p.disc(0, 30, 108, '#0d0818')
                flat_sails(p, -82, -6, 164, SNOW, podium_=False)
                p.disc(84, 116, 26, SNOW, .9)
        for e in (-1, 1):                                                              # lids: two sheets of skin with lashes
            lo = mix(0, 1, shut)
            arc_ = [(x, (mix(270 if e > 0 else -220, -70, lo)) * math.cos(x / 640 * math.pi / 2) + (0 if e > 0 else -6) + 4) for x in np.linspace(-640, 640, 50)]
            with sheet(f, 22, 20) as p:
                if e > 0:
                    for n in range(13):
                        q = arc_[4 + int(n * 3.4)]
                        t = (n - 6) / 6
                        p.line(curve([q, (q[0] + 26 * t, q[1] + mix(50, -40, lo)), (q[0] + 62 * t, q[1] + mix(112, -66, lo))], 5, False), PLUM, 13)
                p.poly(arc_ + [(1100, 120 if e > 0 else -40), (1100, e * 800), (-1100, e * 800), (-1100, 120 if e > 0 else -40)], (mix_hex(SKIN, EARTH, .12), mix_hex(SKIN, EARTH, .04))[e < 0])
                p.line(arc_, mix_hex(SKIN, EARTH, .55), 11)
        lamps(f, '#dcc3bc', [(960, 480, 900, '#fff0d6', .35)])
        f.veil('#0a0614', ss((u - 1.05) / .6))
    if u > 1.35:
        v = ss((u - 1.35) / .4)
        keep = None
        if shut < 1:
            f._bake()
            keep = f.img.copy()
        back(f, (0, '#07040f'), (1, '#120a24'))
        r = np.random.default_rng(3)
        with sheet(f, 0, dark=0, rim=0, grain=False) as p:
            for a, b, c_ in r.random((90, 3)):
                p.disc(mix(-960, 960, a), mix(-80, 560, b), 1.5 + 2.5 * c_, BUTTER, .55 * v * (.4 + .6 * math.sin(f.t * (1 + c_) + 9 * a) ** 2))
        w = u - 1.35
        c = orbit(14 - 1.6 * w, 6.5, 900 - 14 * w, (-15, 0, 76), 36, (W / 2, H / 2 - 20))
        fan = lambda h, n: ss((w + .1 - .16 * n - (.22 if h == 'minor' else .35 if h == 'rest' else 0)) / 1.25)
        with sheet(f, 0, dark=0, rim=0, grain=False, screen=True) as p:                # the reflection on black water
            g = ss((w - .8) / 1.6)
            for n in range(26):
                y = c((0, -180, 0))[1] + 12 + 13 * n
                x = 960 + 60 * math.sin(n * 1.7)
                s = (420 - 11 * n) * (.7 + .3 * math.sin(f.t * 1.2 + n * 2.1))
                if s > 0:
                    p.line([(x - s, y), (x + s, y)], '#ffd9a0', 4, .22 * g * (1 - n / 26))
        whole(f, c, base=True, ribs=fan, glass=True, lit=.9, lift=0, white='#fff3df', shade='#7a5f9a', warm='#ffb45a')
        lamps(f, (.30, .25, .42), [(960, 480, 760, '#ffe9c4', .95 * ss(w / 1.4), .7)], .30)
        if keep is not None:
            f._bake()
            f.img = cv2.addWeighted(f.img, v, keep, 1 - v, 0)


SHOTS = [('last', last), ('deaths', deaths), ('hall', hall_), ('sketches', sketches), ('glass', glass), ('inside', inside), ('queen', queen), ('crowd', party), ('name', name),
         ('gamblers', gamblers), ('ropes', ropes), ('tap', tap), ('help', help_), ('room', room), ('dies', dies), ('son', son), ('end', end)]
