"""Too heavy, the spy with a pencil, and glue."""
from .props import *
from .part1 import harbor_back, honks, traffic
from .part2 import rain_, table
from .part3 import machine, pencil, tape


# --- too heavy -------------------------------------------------------------------------------------------
def weight(f, i):
    """The model goes onto a giant scale; the needle runs round."""
    u = f.since(i)
    cam(f, (0, 30, 1.0), (0, -10, 1.1), u, 2.6)
    back(f, (0, '#31476e'), (1, '#8fa9c4'))
    k = ss((u - .25) / .45)
    press = 46 * ss((u - .68) / .25) + 5 * math.sin(f.t * 24) * math.exp(-4 * max(0, u - .7)) * (u > .7)
    with sheet(f, 22, 20) as p:
        p.poly(curve([(-330, -370), (-300, -60), (-190, 40), (190, 40), (300, -60), (330, -370)], 8, False), '#c2385a')
        p.disc(0, -170, 176, GOLD)
        p.disc(0, -170, 158, SNOW)
        for n in range(24):
            a = 2 * math.pi * n / 24
            p.line([(138 * math.sin(a), -170 + 138 * math.cos(a)), ((120 if n % 2 else 108) * math.sin(a), -170 + (120 if n % 2 else 108) * math.cos(a))], PLUM, 5)
    with sheet(f, 8) as p:
        a = 2.35 * 2 * math.pi * ss((u - .68) / 1.3)
        p.line([(-26 * math.sin(a), -170 - 26 * math.cos(a)), (126 * math.sin(a), -170 + 126 * math.cos(a))], VELVET, 13)
        p.disc(0, -170, 19, PLUM)
    with sheet(f, 20, 18) as p:
        p.box(-34, 30 - press, 34, 96 - press, GREY)
        p.box(-480, 92 - press, 480, 124 - press, '#e6edf4', r=12)
        y = mix(620, 124 - press, k * k)
        flat_sails(p, -400, y + 62, 800, SNOW)
    floor(f, -370, '#2a3550', 8, boards=False)
    lamps(f, '#c3c8d8', [(960, 420, 900, '#fff6de', .4)])


def tons(f, i):
    """The number lands like a weight, and the ground cracks."""
    u = f.since(i)
    f.view(0, 0, 1)
    f.shake(18 * math.exp(-5 * max(0, u - .28)) * (u > .28))
    back(f, (0, '#8a1f3a'), (1, '#e0693f'))
    with sheet(f, 12) as p:
        for n in range(14):
            a = math.pi * 2 * n / 14
            p.poly([(0, 120), (1700 * math.cos(a), 120 + 1700 * math.sin(a)), (1700 * math.cos(a + .2), 120 + 1700 * math.sin(a + .2))], '#a32c42')
    k = cl(u / .28)
    y = mix(-500, 560, k * k)
    with sheet(f, 16) as p:
        p.box(-1200, -900, 1200, -250, '#4a1834')
        v = ss((u - .28) / .5)
        r = np.random.default_rng(5)
        for s_ in range(9):
            pts, x, yy = [], -800 + 200 * s_, -250
            for q in range(6):
                pts.append((x, yy))
                x += 70 * (r.random() - .5)
                yy -= 60
            p.line(pts[:1 + int(5 * v)] if v > .1 else [pts[0], pts[0]], '#1d0a24', 12 * v)
    letters(f, '27,000', 960, y, 430, (SNOW,), 3, lift=30)
    letters(f, 'TONS', 960, y + 215, 190, (GOLD,), 3 if k >= 1 else 0, lift=22)
    for e in (-1, 1):
        scraps(f, 960 + e * 760, 790, f.q[i][0] + .28, 26, 800, ('#a8553a', '#7a2c38', AMBER), 22, 1.6, 6 + e, 1300)
    lamps(f, '#d6bcc4', [(960, 440, 900, '#fff0cc', .45)])


def xray(f, c, hot=1., zmax=DECK):
    """The base as glass, with the columns in it. 32 of them: 16 under every hall."""
    m = Model(c)
    spots = []
    for h in ('major', 'minor'):
        for a in np.linspace(-150, 185, 8):
            for s in (-1, 1):
                w = 74 if a < 90 else 54
                x, y, _ = put(np.array((a, s * w, 0.)), h)
                spots.append((x, y))
                m.box(x - 8, y - 8, x + 8, y + 8, 0, zmax, mix_hex('#e9ded4', '#ff8a4a', hot))
    return m, spots


def thirty2(f, i):
    """The sails glow; their weight runs down into thirty-two thin legs."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#170f33'), (.6, '#33205a'), (1, '#57306e'))
    c = orbit(16 - 5 * u, 6, mix(800, 700, ss(u / 4)), (5, 0, 74), 38, (W / 2, H / 2 - 10))
    with sheet(f, 0, dark=0, rim=0, screen=True) as p:
        p.poly(c.poly([(-420, -260, 0), (330, -260, 0), (330, 270, 0), (-420, 270, 0)]), '#241745')
    hot = ss((u - .6) / 1.2)
    m, spots = xray(f, c, hot)
    with sheet(f, 10, screen=True) as p:
        m.paint(p)
    with sheet(f, 8, dark=.3, screen=True) as p:
        for z in (0, DECK):
            q = c.poly([(x, y, z) for x, y in PODIUM])
            p.poly(q, GRAN, .16 if z else .05, edge=GRAN, ew=4)
        for x, y in PODIUM:
            p.line([c((x, y, 0)), c((x, y, DECK))], GRAN, 3, .8)
    whole(f, c, base=False, lit=.35, shade='#a98ad0', lift=12, halls=('minor', 'major'))
    with sheet(f, 6, dark=.2, screen=True) as p:
        for n, (x, y) in enumerate(spots):
            v = (f.t * 1.1 + n * .29) % 1
            a, b = c((x, y, DECK * (1 - v)))
            p.disc(a, b, 11, BUTTER, math.sin(math.pi * v) * hot)
    lamps(f, '#b9a8d0', [(960, 520, 900, '#ffe9c8', .45)], .25)
    sign(f, '32 COLUMNS', 400, 170, 90, cl((u - 1.8) * 3), GOLD, WINE)


def already(f, i):
    """Down in the base: the columns have been standing for a long time, cobwebs and all."""
    u = f.since(i)
    cam(f, (-90, 0, 1.0), (80, 0, 1.08), u, 4.2)
    back(f, (0, '#33405c'), (1, '#7a7f94'))
    with sheet(f, 14) as p:
        p.box(-1200, 330, 1200, 700, GRAN)
        for n in range(16):
            p.box(-1150 + 150 * n, 318, -1040 + 150 * n, 342, mix_hex(GRAN, PLUM, .35))
    for q, (y0, w, dark, off) in enumerate(((-180, 54, .35, 60), (-330, 96, 0, 0))):
        with sheet(f, 14, 14) as p:
            for n in range(9 if q == 0 else 6):
                x = (-980 + 250 * n if q == 0 else -920 + 372 * n) + off
                column(p, x, y0, 340, w, mix_hex(CONC, PLUM, dark))
    with sheet(f, 5, dark=.2, rim=0) as p:                                             # cobwebs
        for x, y, s in ((-500, 330, 150), (244, 330, 130)):
            for a in np.linspace(-.05, -1.5, 6):
                p.line([(x, y), (x + s * math.cos(a), y + s * math.sin(a))], SNOW, 2, .7)
            for d in (.35, .6, .85):
                p.line([(x + s * d * math.cos(a), y + s * d * math.sin(a) + 7 * (k % 2)) for k, a in enumerate(np.linspace(-.05, -1.5, 11))], SNOW, 2, .7)
    with sheet(f, 16) as p:
        a = 12 * math.sin(f.t * 5)
        person(p, -140, -400, 360, 1, CORAL, '#2b3a66', helmet=CREAM, arms=((20 + a, 60 + a), (-98, -104)))
        person(p, 420, -400, 370, -1, '#33406b', '#1e2546', helmet=GOLD, arms=((-40, 50), (-60, 30)))
        p.box(300, -200, 372, -96, SNOW)
    floor(f, -350, '#4a4658', 6, boards=False)
    lamps(f, '#b9bccc', [('cone', -60, 200, 1100, 760, 560, '#ffe9bc', .55)], .1)
    k = ss((u - 2.0) / .5)
    sign(f, 'WEIGHT OF THE ROOF: ?', 960, 205, 88, cl((u - 1.6) * 3), CREAM, WINE, turn=-2)


def weak(f, i):
    """One column, close. It cracks."""
    u = f.since(i)
    f.view(0, mix(60, 20, ss(u / 1.6)), mix(1.25, 1.5, ss(u / 1.6)))
    f.shake(4 * ss((u - .5) / .3))
    back(f, (0, '#2a1030'), (1, '#8a2f3c'))
    k = ss((u - .35) / 1.0)
    with sheet(f, 24, 24) as p:
        p.box(-1200, 260 - 26 * k, 1200, 900, GRAN)
    with sheet(f, 22, 20) as p:
        column(p, 0, -420, 260 - 26 * k, 170, CONC, True, max(.02, k))
    r = np.random.default_rng(4)
    with sheet(f, 10) as p:
        for a, b, c_, d in r.random((30, 4)):
            v = (u - .6 - .6 * a)
            if v > 0:
                x, y = 84 * (1 if b > .5 else -1) + (b - .5) * 300 * v, 200 - 300 * c_ - 500 * v * v
                chunk(p, x, y, 7 + 16 * d, 200 * v, CONC, int(a * 50))
    lamps(f, '#9a7f92', [(960, 430, 620, '#ffdcae', .65)], .1)


def blast_(f, i):
    """Charges on the columns, a wire, a box with a handle."""
    u = f.since(i)
    cam(f, (80, 0, 1.0), (-40, -10, 1.12), u, 3)
    back(f, (0, '#1f5a66'), (1, '#8fc0b0'))
    with sheet(f, 14) as p:
        p.box(-1200, 290, 1200, 700, GRAN)
    with sheet(f, 16) as p:
        for n in range(4):
            column(p, 20 + 290 * n, -260, 296, 84)
    with sheet(f, 12) as p:
        for n in range(4):
            x = 20 + 290 * n
            for q in range(4):
                p.box(x - 52 + 27 * q, -60, x - 30 + 27 * q, 40, '#d8432b', r=5)
            p.box(x - 58, -22, x + 60, 0, '#3a2233')
            p.line(curve([(x + 2, 40), (x + 20, 90), (x + 150, 100), (x + 270, 70), (x + 300, 40)], 6, False), '#f2c84a', 6)
        p.line(curve([(20, 40), (-60, 90), (-160, -40), (-260, -230), (-420, -260)], 8, False), '#f2c84a', 7)
    d = 92 * ss((u - 1.9) / .16)
    with sheet(f, 20, 18) as p:
        x = -520
        p.box(x - 120, -400, x + 120, -250, '#8a5536', r=8)
        p.box(x - 96, -372, x + 96, -290, '#a8683a', r=6)
        p.box(x - 9, -250, x + 9, -90 - d, GREY)
        p.box(x - 90, -98 - d, x + 90, -70 - d, VELVET, r=10)
    with sheet(f, 22, 18) as p:
        for e in (-1, 1):
            hand(p, x + e * 46, -74 - d + 26, .78, 180 + 78 if e > 0 else -78, CORAL, pose='grip', flip=1)
    floor(f, -400, '#2f4a4a', 6, boards=False)
    lamps(f, '#c3cdc8', [(760, 520, 900, '#fff0cc', .4)])
    f.veil('#fff3cf', .8 * ss((u - 2.02) / .06) * (1 - ss((u - 2.1) / .5)))
    sign(f, '1963', 1000, 130, 100, cl((u - .15) * 3), CREAM, WINE)


def rush2(f, i):
    """From behind the wheel: the bang is only a puff in the mirror."""
    u = f.since(i)
    f.view(0, 0, 1)
    sway = 5 * math.sin(f.t * 2.3)
    back(f, (0, '#f2865e'), (.5, '#f9c68a'), (1, BUTTER))
    skyline(f, 120, '#d98a7c', 3, (80, 260), (110, 190), -1000, 1000)
    floor(f, 60, '#5d5470', 0, '#7d7290', False)
    with sheet(f, 14) as p:                                                            # the queue ahead, from behind
        for n, (x, y, s, tone) in enumerate(((-250, 62, .62, MINT), (240, 62, .62, VELVET), (-60, 20, 1.15, GOLD), (520, 10, 1.15, SKYB), (-620, 10, 1.15, CORAL))):
            b = 2 * math.sin(f.t * 15 + n)
            p.box(x - 130 * s, y + b, x + 130 * s, y + 96 * s + b, tone, r=18 * s)
            p.box(x - 98 * s, y + 84 * s + b, x + 98 * s, y + 160 * s + b, mix_hex(tone, SNOW, .3), r=22 * s)
            p.box(x - 80 * s, y + 96 * s + b, x + 80 * s, y + 146 * s + b, NAVY, r=12 * s)
            lit = .5 + .5 * (math.sin(f.t * 4 + n * 2) > 0)
            for e in (-1, 1):
                p.disc(x + e * 104 * s, y + 58 * s + b, 17 * s, mix_hex(VELVET, '#ff5a3a', lit))
                p.box(x + e * 92 * s - 20 * s, y - 20 * s, x + e * 92 * s + 20 * s, y + 6 * s, PLUM, r=5)
    honks(f, [(-60, 190, 120, 1), (460, 180, 110, -1), (-540, 180, 110, 1)], SNOW)
    with sheet(f, 30, 30, .6) as p:                                                    # the inside of the car
        c = p.c
        c.new_path()
        for q in [(-1200, 900), (1200, 900), (1200, -900), (-1200, -900)]:
            c.line_to(*q)
        c.close_path()
        c.new_sub_path()
        for q in curve([(-800, 400), (0, 440), (800, 400), (930, -120), (0, -90), (-930, -120)], 8):
            c.line_to(*q)
        c.close_path()
        from kit.cut import C as cairo
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.set_source_rgba(*col('#3b2440'))
        c.fill()
        c.set_fill_rule(cairo.FILL_RULE_WINDING)
    with sheet(f, 20) as p:
        p.poly(curve([(-1200, -150), (0, -110), (1200, -150), (1200, -900), (-1200, -900)], 6), '#5a3550')
        for n, x in enumerate((120, 330)):
            p.disc(x, -250, 82, CREAM)
            a = 2.2 - .5 * n + .05 * math.sin(f.t * 9)
            p.line([(x, -250), (x + 66 * math.cos(a), -250 + 66 * math.sin(a))], VELVET, 8)
        p.box(520, -310, 880, -180, '#3b2440', r=12)
        for n in range(7):
            p.box(545 + 46 * n, -290, 573 + 46 * n, -200, AMBER, r=4)
    with sheet(f, 24, 20) as p:                                                        # wheel and hands
        x, y = -430 + sway, -330
        p.disc(x, y, 262, None, edge='#e9ded4', ew=38)
        for a in (.5, 2.6, 4.71):
            p.line([(x, y), (x + 250 * math.cos(a), y + 250 * math.sin(a))], '#e9ded4', 24)
        p.disc(x, y, 58, VELVET)
        for e in (-1, 1):
            hand(p, x + e * 226, y + 138, .8, 90 - e * 20 if e < 0 else -70, TEAL, pose='grip', flip=1 if e < 0 else -1)
    with sheet(f, 22, 18) as p:                                                        # the mirror
        p.box(250, 430, 282, 600, '#3b2440')
        p.box(20, 236, 520, 452, '#2a1730', r=46)
        p.box(40, 254, 500, 434, '#f9c68a', r=36)
    v = u - 1.75
    with sheet(f, 0, dark=0, rim=0) as p:
        mirror = [(44, 300), (80, 258), (460, 258), (496, 300), (496, 390), (460, 430), (80, 430), (44, 390)]
        with p.clip(mirror):
            p.box(0, 200, 540, 300, '#7d7290')
            p.box(150, 300, 420, 322, GRAN)
            for n in range(6):
                p.box(160 + 46 * n, 276, 172 + 46 * n, 302, CONC)
            if v > 0:
                g = eo(v / .25)
                for n, (q, tone) in enumerate(((110, VELVET), (86, '#f2602f'), (60, AMBER), (32, SNOW))):
                    star(p, 300, 318, q * g, 11, tone, .5, .2 * n, n + 2)
                for n in range(6):
                    p.disc(240 + 26 * n, 330 + 60 * eo(v / 1.2) + 14 * math.sin(n * 2), 26 * eo(v / .8), ('#a07a92', '#e0b6a6')[n % 2], .9)
    lamps(f, '#d6c4cb', [(*f.px(280, 340), 420, '#fff3d0', .4)])


def ferry2(f, i):
    """On deck: newspapers, and a guest of concrete."""
    u = f.since(i)
    cam(f, (0, 10, 1.1), (30, -20, 1.0), u, 3)
    t0 = .55
    f.shake(14 * math.exp(-4 * max(0, u - t0)) * (u > t0))
    tilt = -3.5 * ss((u - t0) / .2) * math.exp(-.6 * max(0, u - t0)) + 1.2 * math.sin(f.t * 1.6)
    back(f, (0, '#59b0cf'), (.5, '#c6e8e0'), (1, CREAM))
    bridge(f, -420, 60, 420, '#9cc3cf')
    swell(f, 40, 10, 220, LAGOON, 1.2, 0, 10)
    with sheet(f, 16) as p:
        with p.at(0, 0, tilt):
            p.box(-1300, 330, 1300, 700, '#f3dfae')                                    # roof of the deck
            p.box(-1300, 318, 1300, 342, '#1f6b4a')
            hole = ss((u - t0) / .05)
            for n in range(6):
                x = -930 + 380 * n
                p.box(x - 12, -260, x + 12, 330, '#1f6b4a')
            p.box(-1300, -70, 1300, -46, '#1f6b4a')
            for n in range(40):
                p.box(-1290 + 66 * n, -260, -1280 + 66 * n, -60, '#f3dfae')
            p.box(-1300, -900, 1300, -250, '#b5763f')
            for n in range(12):
                p.line([(-1250 + 230 * n, -250), (-1500 + 280 * n, -600)], '#8a5536', 4)
            if hole:
                p.poly([(150, 345), (190, 400), (260, 380), (330, 420), (390, 345), (350, 318), (190, 318)], '#8fd0dc')
    with sheet(f, 16) as p:
        with p.at(0, 0, tilt):
            p.box(-820, -186, -60, -160, '#8a5536')
            p.box(-800, -330, -770, -170, '#5c3528')
            p.box(-110, -330, -80, -170, '#5c3528')
            for n, (x, tone) in enumerate(((-680, '#3a3f63'), (-430, VIOLET), (-190, AMBER))):
                jump = 46 * math.sin(math.pi * cl((u - t0 - .04 * n) / .4)) if u > t0 else 0
                person(p, x, -300 + jump, 400, 1, tone, hat=('#2a2d45', None, '#5a4636')[n], hair=('#33202a', '#b5652f', '#8d8087')[n], sit=True, long_hair=n == 1, arms=((-20, 40), (-40, 20)) if u < t0 or n != 2 else ((60, 90), (30, 80)))
                p.poly([(x + 74, -160 + jump), (x + 150, -148 + jump), (x + 150, -20 + jump), (x + 74, -32 + jump)], SNOW)
                for q in range(4):
                    p.line([(x + 84, -52 - 26 * q + jump), (x + 140, -44 - 26 * q + jump)], GREY, 5)
    with sheet(f, 24, 20) as p:
        with p.at(0, 0, tilt):
            if u < t0:
                q = u / t0
                chunk(p, 420 - 150 * (1 - q), mix(800, -170, q * q), 150, -160 + 160 * q)
            else:
                chunk(p, 420, -170, 150, 0)
    if u > t0:
        scraps(f, *f.px(420, -240), f.q[i][0] + t0, 34, 900, ('#b5763f', '#8a5536', CONC, CREAM), 20, 2., 6, 1500)
        f.puffs(420, -250, 16, 260, 260, 46, '#cfc4bc', .5 * math.exp(-.9 * (u - t0)), .5, 0, 3)
    lamps(f, '#dcdad8', [(1380, 620, 700, '#fff0cc', .35)])


def months(f, i):
    """Thin columns go up and out, thick ones come down, four times."""
    u = f.since(i)
    cam(f, (0, 0, 1.05), (0, 0, .98), u, 4)
    back(f, (0, '#f0b45a'), (1, '#fbe3b6'))
    with sheet(f, 14) as p:
        p.box(-1200, -700, 1200, -290, mix_hex(GRAN, PLUM, .25))
    span = 3.0
    for n in range(4):
        x = -660 + 440 * n
        t0 = .25 + n * span / 4.6
        out, in_ = ss((u - t0) / .4), ss((u - t0 - .35) / .4)
        if out < 1:
            with sheet(f, 14) as p:
                with p.at(x, -290 + 1000 * out ** 1.5, 9 * out):
                    column(p, 0, 0, 470, 74, CONC2, True, .8)
        if in_ > 0:
            with sheet(f, 20, 18) as p:
                column(p, x, -290 + 900 * (1 - in_ ** 1.5), 180 + 900 * (1 - in_ ** 1.5), 170, mix_hex(CONC, SNOW, .25))
                for q in range(3):
                    y = -210 + 130 * q + 900 * (1 - in_ ** 1.5)
                    p.box(x - 86, y, x + 86, y + 14, '#a8553a')
        if 0 < u - t0 - .72 < .5:
            f.puffs(x, -290, 8, 90, 260, 40, '#d9c0a0', .5, .8, 0, n + 1)
    with sheet(f, 16) as p:
        for n in range(3):
            person(p, -440 + 440 * n, -400, 250, 1 if n % 2 else -1, (TEAL, CORAL, '#3a5f8c')[n], '#2b3a66', helmet=(CREAM, GOLD, SNOW)[n], arms=((50 + 20 * math.sin(f.t * 5 + n), 90), (-20, 40)))
    floor(f, -400, '#7a4a35', 6, boards=False)
    lamps(f, '#e0d2c6', [(960, 420, 950, '#fff6dc', .3)])
    for n in range(4):
        sign(f, ('MONTH 1', 'MONTH 2', 'MONTH 3', 'MONTH 4')[n], 300 + 440 * n, 110, 56, cl((u - .25 - n * span / 4.6) * 4), (CREAM, BUTTER, CREAM, GOLD)[n], WINE)


# --- the spy with a pencil -----------------------------------------------------------------------------------
def riblet(s=1., n=8, lean=1.):
    """A rib that leans out: list of (centre, turn, width) for its pieces, foot at 0, 0."""
    out = []
    x, y, a = 0., 0., math.radians(100)
    for k in range(n):
        ln = 100 * s
        x2, y2 = x + ln * math.cos(a), y + ln * math.sin(a)
        out.append(((x + x2) / 2, (y + y2) / 2, math.degrees(a) - 90, mix(64, 40, k / n) * s, ln))
        x, y = x2, y2
        a -= math.radians(11.5 * lean)
    return out


def rib_piece(p, cx, cy, turn, w, ln, tone=CONC, gap=2.):
    """One segment: a Y-shaped concrete box seen from the side."""
    with p.at(cx, cy, turn):
        p.poly([(-w / 2, -ln / 2 + gap), (w / 2, -ln / 2 + gap), (w / 2, ln / 2 - gap), (-w / 2, ln / 2 - gap)], p.shade(-w / 2, 0, w / 2, 0, [(0, mix_hex(tone, SNOW, .4)), (.5, tone), (1, mix_hex(tone, PLUM, .32))]))
        p.poly([(-w * .22, -ln / 2 + 14), (w * .22, -ln / 2 + 14), (w * .22, ln / 2 - 14), (-w * .22, ln / 2 - 14)], mix_hex(tone, PLUM, .22))


def lean(f, i):
    """A rib grows out over nothing, and tips."""
    u = f.since(i)
    cam(f, (-40, 0, 1.0), (60, 10, 1.06), u, 4)
    back(f, (0, '#3f8fc4'), (.6, '#bfe2ea'), (1, CREAM))
    cloud(f, 1500, 200, 210, SNOW, 12, 2)
    cloud(f, 250, 330, 160, SNOW, 12, 4)
    with sheet(f, 14) as p:
        p.box(-1200, -700, 1200, -300, GRAN)
        p.box(-1200, -312, 1200, -300, mix_hex(GRAN, CREAM, .5))
    up = cl((u - .1) / 1.9) * 8
    tip = ss((u - 2.55) / 1.0)
    with sheet(f, 22, 20) as p:
        p.poly([(-330, -300), (-60, -300), (-110, -240), (-290, -240)], CONC2)
        with p.at(-200, -240, -46 * tip * tip):
            for n, (x, y, t, w, ln) in enumerate(riblet(1.06)):
                v = cl(up - n)
                if v > 0:
                    rib_piece(p, x, y + 60 * (1 - ss(v)), t, w * 1.3, ln)
    with sheet(f, 16) as p:
        run_ = 200 * ss((u - 2.5) / .9)
        for n, (x, face) in enumerate(((560, 1), (690, 1), (-560, 1))):
            st = math.sin(f.t * 11 + n) * (u > 2.5) * (n < 2)
            person(p, x + run_ * (n < 2), -300, 190, face if u > 2.5 else -face, (AMBER, CORAL, TEAL)[n], '#2b3a66', helmet=(CREAM, GOLD, SNOW)[n], step=.8 * st, arms=((80, 110), (70, 100)) if u > 2.5 else ((50, 80), (-98, -104)))
    with sheet(f, 8, dark=.25) as p:
        if u > .8:
            for n in range(5):
                x = 20 + 110 * n
                v = .5 + .5 * math.sin(f.t * 4 + n)
                p.line([(x, -270 + 12 * v), (x, -150 + 70 * n * .6 + 12 * v)], VELVET, 6, .8, dash=[16, 14])
    lamps(f, '#e0dcdc', [(900, 400, 950, '#fff8e0', .3)])
    sign(f, 'NOTHING HERE', *f.px(240, -215), 56, cl((u - 1.5) * 3) * (1 - ss((u - 2.6) / .2)), CREAM, VELVET)


def forest(f, i):
    """Poles, planks, poles: the whole base disappears in scaffolding."""
    u = f.since(i)
    cam(f, (0, 0, 1.3), (0, 0, 1.0), u, 3)
    back(f, (0, '#a8553a'), (1, '#f2b07a'))
    with sheet(f, 12) as p:
        flat_sails(p, -560, -210, 1120, mix_hex(SNOW, CORAL, .2), podium_=True)
    r = np.random.default_rng(8)
    for q in range(3):
        with sheet(f, 9, 9) as p:
            tone = ('#8a5536', '#a8683a', '#c98a4a')[q]
            for n in range(22):
                x = -1010 + 96 * n + 32 * q
                v = ss((u - .05 - .5 * q - .9 * r.random()) / .5)
                if v > 0:
                    p.box(x - 7, -420, x + 7, -420 + 960 * v, tone)
            for n in range(8):
                y = -330 + 118 * n + 30 * q
                v = ss((u - .3 - .45 * q - .10 * n) / .6)
                if v > 0:
                    a = -1040 if (n + q) % 2 else 1040
                    p.box(min(a, a + (-2 * a) * v), y - 5, max(a, a + (-2 * a) * v), y + 5, tone)
            for n in range(13):
                x = -1000 + 192 * n
                if u > .8 + .4 * q:
                    y = -330 + 118 * ((n * 3) % 7) + 30 * q
                    p.line([(x, y), (x + 96, y + 118)], tone, 8)
    with sheet(f, 12) as p:
        for n in range(6):
            x, y = -800 + 300 * n, -330 + 118 * ((n * 2) % 5) + 64
            if u > 1.2:
                person(p, x, y, 104, (-1) ** n, (TEAL, CORAL, GOLD, VIOLET, MINT, SNOW)[n], '#2b3a66', helmet=CREAM, arms=((60, 90), (-60, 10)))
    lamps(f, '#d8c0b4', [(960, 420, 950, '#fff0cc', .4)])


def steelarch(p, pts, t=0., tone='#f2602f', depth=70, lw=9):
    """The travelling arch: a curved lattice along a list of points."""
    out = []
    for n, (x, y) in enumerate(pts):
        a, b = pts[max(0, n - 1)], pts[min(len(pts) - 1, n + 1)]
        d = math.hypot(b[0] - a[0], b[1] - a[1]) or 1
        out.append((x + (b[1] - a[1]) / d * depth, y - (b[0] - a[0]) / d * depth))
    p.line(pts, tone, lw)
    p.line(out, tone, lw)
    zig = []
    for n in range(len(pts)):
        zig.append(pts[n] if n % 2 == 0 else out[n])
        p.line([pts[n], out[n]], tone, lw * .5)
    p.line(zig, tone, lw * .6)


def ribline(s=1., n=8, lean=1., x0=0, y0=0):
    a = riblet(s, n, lean)
    pts = [(x0, y0)]
    for cx, cy, t, w, ln in a:
        q = math.radians(t + 90)
        pts.append((x0 + cx + ln / 2 * math.cos(q), y0 + cy + ln / 2 * math.sin(q)))
    return pts


def gore(f, i):
    """An orange steel arch rolls in from the side on its own wheels and stops under the rib."""
    u = f.since(i)
    cam(f, (60, 0, 1.02), (-40, 10, 1.08), u, 4.4)
    back(f, (0, '#274b8a'), (.6, '#8fb6dc'), (1, '#fbe3c0'))
    bridge(f, -540, -150, 420, '#9db4d0')
    with sheet(f, 14) as p:
        p.box(-1200, -700, 1200, -310, GRAN)
        p.box(-1200, -322, 1200, -310, mix_hex(GRAN, CREAM, .5))
        p.box(-1200, -310, 1200, -296, SLATE)
    x = mix(1150, 40, ss((u - .5) / 2.2))
    with sheet(f, 20, 18) as p:
        base = ribline(1.12, 8, 1., x - 250, -250)
        steelarch(p, base, f.t, '#f2602f', 84, 11)
        p.box(x - 330, -276, x + 60, -240, '#f2602f')
        for e in range(4):
            p.disc(x - 290 + 104 * e, -282, 19, PLUM)
            a = -x * .05 + e
            p.line([(x - 290 + 104 * e, -282), (x - 290 + 104 * e + 15 * math.cos(a), -282 + 15 * math.sin(a))], CREAM, 5)
    with sheet(f, 16) as p:
        px_ = -650
        person(p, px_, -310, 400, 1, '#5a4636', '#33363f', hair='#8d8087', hat='#3a2c33', arms=((16 + 6 * math.sin(f.t * 4), 18), (-98, -104)))
        person(p, 780, -310, 210, -1, AMBER, '#2b3a66', helmet=CREAM, arms=((70, 95), (60, 100)))
    lamps(f, '#d2cfdc', [(1000, 420, 900, '#fff3d6', .4)])
    sign(f, 'CORBET GORE', 420, 150, 74, cl((u - .6) * 3), CREAM, WINE, 'BUILDER')


def tele(f, i):
    """In space: the arch grows with the fan of ribs, and steps from one to the next."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#f0785a'), (.5, '#f9c27a'), (1, CREAM))
    c = orbit(33 - 4 * u, 10, 400, (4, 92, 122), 42, (W / 2, H / 2 + 10))
    water(f, c, '#8a4a6e', '#f9c9a0', tone=BUTTER)
    m = Model(c)
    podium(m)
    with sheet(f, 12, screen=True) as p:
        m.paint(p)
    k = .25 + .62 * cl(u / 4.0)
    step_ = k * 15
    done = int(step_)
    m = Model(c)
    for s in (-1, 1):
        m.half('major', 1, s, done / 15, raw=CONC)
    with sheet(f, 16, screen=True) as p:
        m.paint(p)
    fr = step_ - done
    idx = 15 - done - (ss((fr - .55) / .45))                                           # the arch waits, then slides on
    for s in (1, -1):
        g, cen = sail('major', 1, s)
        a, b = int(max(0, math.floor(idx))), int(min(15, math.floor(idx) + 1))
        v = idx - math.floor(idx)
        line = mix(g[a], g[b], v)
        inner = cen + (line - cen) * .945
        q0, q1 = [c(x) for x in line], [c(x) for x in inner]
        with sheet(f, 14, screen=True) as p:
            p.line(q0, '#f2602f', 9)
            p.line(q1, '#f2602f', 9)
            p.line([(q0 if n % 2 == 0 else q1)[n] for n in range(len(q0))], '#f2602f', 6)
            for n in range(len(q0)):
                p.line([q0[n], q1[n]], '#f2602f', 5)
            up = cl(fr / .5)                                                           # new pieces climb along it
            for n in range(int(up * 11)):
                p.poly([q0[n], q0[n + 1], tuple(np.array(c(g[b][n + 1]))), tuple(np.array(c(g[b][n])))], mix_hex(CONC, SNOW, .3))
    with sheet(f, 16, screen=True) as p:
        a, b = c((-130, 92, DECK))
        for x0, y0 in ((-130, 10), (190, 190)):
            x1, y1 = c((x0, y0, DECK))
            s = c.scale((x0, y0, DECK))
            with p.at(x1, y1, 180, 1, sx=-1):
                tower_crane(p, 0, 0, 250 * s, 190 * s, .3, AMBER, 2.4 * s * .6, 14, (.55 + .2 * math.sin(f.t + x0), 70 * s), 1 if x0 < 0 else -1, 9 * s)
    lamps(f, '#dccbd0', [(1000, 430, 900, '#fff3d6', .4)])


def joe(f, i):
    """A man walks into the light with a roll of paper."""
    u = f.since(i)
    cam(f, (0, 10, 1.0), (0, -10, 1.14), u, 3.6)
    back(f, (0, '#0f2f3f'), (1, '#1f5a66'))
    with sheet(f, 10) as p:
        for n in range(5):
            p.box(-980 + 420 * n, -250, -700 + 420 * n, 420, '#17485a')
            p.box(-960 + 420 * n, -230, -720 + 420 * n, 400, '#1f6070')
        pts = ribline(.82, 8, 1., 250, -190)
        p.line(pts, SNOW, 5, .8)
        p.line([(a + 40, b - 20) for a, b in pts], SNOW, 5, .5)
        for n in range(9):
            p.line([pts[n], (pts[n][0] + 40, pts[n][1] - 20)], SNOW, 3, .6)
        p.line([(-540, -150), (-540, 250), (-130, 250)], SNOW, 4, .5)
        p.line([(-540 + 9 * n, -150 + 380 * (n / 40) ** 2) for n in range(41)], CORAL, 6, .9)
    floor(f, -250, '#123a48', 8)
    k = ss(u / 1.5)
    st = math.sin(f.t * 7) * (1 - ss((u - 1.3) / .3))
    with sheet(f, 22, 22) as p:
        x = mix(-760, -60, k)
        person(p, x, -390, 660, 1, SNOW, '#4a4438', hair='#2a1a20', step=.55 * st, arms=((-40 + 20 * st, 20), (-95 - 20 * st, -80)))
        p.poly([(x - 16, 110), (x + 16, 110), (x + 20, -20), (x, -50), (x - 16, -20)], VELVET)
        with p.at(x + 150, 50 + 6 * st, 24):
            p.box(-120, -20, 120, 20, CREAM, r=18)
            p.box(-14, -21, 8, 21, CORAL)
    lamps(f, '#6f8a9a', [('cone', 960, -100, 900, 900, 520, '#ffeec2', .85)], .15)
    dust(f, 36)
    sign(f, 'JOE BERTONY', 1440, 300, 88, cl((u - 1.7) * 3), CREAM, WINE, 'ENGINEER')


def spy(f, i):
    """Searchlights, a wall, and twice the bars come down."""
    u = f.since(i)
    cam(f, (-40, 0, 1.0), (30, 0, 1.06), u, 3.6)
    back(f, (0, '#0c1020'), (1, '#27304a'))
    with sheet(f, 10) as p:
        r = np.random.default_rng(2)
        for n in range(9):
            x, h = -1000 + 240 * n, 120 + 160 * r.random()
            p.box(x, -400, x + 220, h, '#171c30')
            p.poly([(x - 10, h), (x + 230, h), (x + 190, h + 70), (x + 30, h + 70)], '#11162a')
            p.box(x + 150, h + 40, x + 176, h + 110, '#11162a')
            if n in (2, 6):
                p.box(x + 70, h - 90, x + 110, h - 30, '#d9a94a')
    floor(f, -330, '#1a2034', 8, boards=False)
    with sheet(f, 20, 20) as p:
        x = mix(-620, 0, ss(u / 1.4))
        st = math.sin(f.t * 8) * (1 - ss((u - 1.3) / .2))
        person(p, x, -360, 560, 1, '#6b5a48', '#2b2f40', hair='#2a1a20', coat=True, hat='#3a3f50', step=.5 * st, lean=7, arms=((-70, -40), (-98, -90)))
    caught = (1.75, 2.45)
    hit = sum(u > t for t in caught)
    for n, t0 in enumerate(caught):                                                    # bars fall twice
        v = cl((u - t0) / .12)
        gone = ss((u - t0 - .40) / .2) if n == 0 else 0
        if v > 0 and gone < 1:
            with sheet(f, 24, 18) as p:
                y = mix(900, 0, v * v) + 1100 * gone
                for q in range(9):
                    p.box(-330 + 82 * q - 10, y - 420, -330 + 82 * q + 10, y + 460, SLATE)
                p.box(-370, y + 300, 370, y + 336, SLATE)
                p.box(-370, y - 260, 370, y - 224, SLATE)
            f.shake(8 * math.exp(-9 * (u - t0)))
    a = .35 * math.sin(f.t * 1.1)
    lamps(f, '#838dab', [('cone', 200, 980, 960 + 900 * a, 100, 300, '#e6f0ff', .55), ('cone', 1750, 980, 960 - 800 * a, 60, 300, '#e6f0ff', .5), (960, 560, 520 if hit else 380, '#fff0c6', .35 + .25 * (hit > 0))], .1)
    if hit:
        letters(f, '2X' if hit > 1 else '1X', 1610, 420, 260, (CORAL,), (u - caught[0]) * 4, lift=18)


def escaped(f, i):
    """A train in the snow. He jumps and runs."""
    u = f.since(i)
    f.view(0, 0, 1.04)
    back(f, (0, '#1b2a52'), (.6, '#5a6f9e'), (1, '#b9c6dc'))
    with sheet(f, 8, dark=.3) as p:
        for n in range(20):
            x = -1000 + 106 * n
            p.poly([(x - 60, -60), (x + 60, -60), (x, 120 + 50 * (n % 3))], '#33487a')
    with sheet(f, 14) as p:
        p.poly(curve([(-1100, -60), (-300, -30), (400, -70), (1100, -40), (1100, -900), (-1100, -900)], 6, False), SNOW)
    run_ = f.t * 620
    with sheet(f, 16) as p:
        p.box(-1200, -76, 1200, -66, PLUM)
        for n in range(6):
            x = 1500 - (run_ + 430 * n) % 2600 - 200
            p.box(x, -50, x + 400, 130, ('#4a3a3a', '#5a4636')[n % 2])
            p.box(x - 6, 124, x + 406, 142, '#2b2233')
            for q in range(8):
                p.line([(x + 50 * q + 20, -46), (x + 50 * q + 20, 124)], '#2b2233', 3)
            p.box(x + 150, -44, x + 250, 110, '#211a2a' if n == 2 else '#6b5040')
            for e in (70, 330):
                p.disc(x + e, -56, 24, PLUM)
    v = cl((u - .15) / .5)
    x, y = mix(-260, 40, v) + 330 * cl((u - .65) / 1.2), mix(-60, -330, v * v) + 130 * math.sin(math.pi * v)
    with sheet(f, 20, 16) as p:
        for n in range(7):                                                             # footprints
            if x > 60 + 50 * n and u > .65:
                p.disc(40 + 50 * n, -338 - 8 * (n % 2), 14, '#a9b6d0', squash=.4)
        st = math.sin(f.t * 12)
        person(p, x, y, 330, 1, '#6b5a48', '#2b2f40', hair='#2a1a20', step=.9 * st if v >= 1 else .9, lean=12, arms=((20 + 40 * st, 60), (-140 - 30 * st, -100)))
    from .part1 import snow
    snow(f, 110, 6, 7, SNOW, 190)
    a = .5 * math.sin(f.t * 1.6)
    lamps(f, '#8f9cc4', [('cone', 1700, -80, 900 + 500 * a, 820, 320, '#fff6d6', .55)], .1)


def pencil_(f, i):
    """An endless sheet of sums; the counter runs to thirty thousand."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#7a3f2a'), (1, '#c9844a'))
    with sheet(f, 20, 20) as p:
        with p.at(-120, 0, -5):
            p.box(-620, -900, 620, 900, SNOW)
            for n in range(40):
                y = -860 + 50 * n
                p.line([(-600, y), (600, y)], '#bcd3e0', 2.5)
            p.line([(-500, -900), (-500, 900)], CORAL, 3)
    roll = f.t * 46
    r = np.random.default_rng(3)
    digits = ''.join(str(int(v)) for v in r.integers(0, 10, 900))
    if not f.clean:
        c = f.s.c
        c.save()
        c.translate(W / 2 - 120, 560)
        c.rotate(math.radians(5))
        c.select_font_face('Patrick Hand')
        c.set_font_size(46)
        c.set_source_rgba(*col('#2b3a66'))
        wt = cl((u + .4) / 1.2)
        for row in range(24):
            y = -560 + (row * 50 - roll) % 1200
            k = int(row * 50 - roll) // 1200
            s0 = (row * 31 + 7 * k) % 800
            line = f'{digits[s0:s0 + 3]}.{digits[s0 + 3:s0 + 5]} x {digits[s0 + 5:s0 + 7]}.{digits[s0 + 7:s0 + 10]} = {digits[s0 + 10:s0 + 14]}.{digits[s0 + 14:s0 + 17]}'
            if y < 120:
                c.move_to(-470, y)
                c.show_text(line)
                c.move_to(130, y)
                c.show_text(f'{digits[s0 + 20:s0 + 23]}.{digits[s0 + 23:s0 + 25]} : {digits[s0 + 26:s0 + 28]}')
        c.restore()
    with sheet(f, 26, 22) as p:
        x, y = -330 + 420 * ((f.t * .9) % 1), -190 + 12 * math.sin(f.t * 17)
        hand(p, x + 176, y - 100, 1.3, 148, SNOW, pose='grip', flip=1)
        pencil(p, x, y, -28, 1.3)
    lamps(f, '#d6c2b2', [(760, 420, 950, '#fff3d0', .45)])
    n = int(30000 * ss((u - .9) / 2.0)) // 100 * 100
    sign(f, f'{n:,}', 1560, 330, 130, cl((u - .6) * 3), GOLD, WINE, 'CALCULATIONS')
    sign(f, 'NO COMPUTER', 1560, 560, 60, cl((u - 2.4) * 3), CREAM, WINE)


def half(f, i):
    """Two fingers, half an inch apart; calendar pages behind them."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (0, 0, 1.1), u, 4)
    back(f, (0, '#1b6f7a'), (1, '#7fc9b8'))
    for n in range(6):
        v = cl((u - .15 - .22 * n) / .5)
        if v > 0:
            with sheet(f, 12) as p:
                with p.at(-770 + 308 * n, mix(700, 290, eo(v)), -6 + 4 * ((n * 5) % 4)):
                    p.box(-106, -96, 106, 96, SNOW)
                    p.box(-106, 56, 106, 96, VELVET)
                    for a in range(6):
                        for b in range(4):
                            p.box(-88 + 31 * a, -78 + 31 * b, -68 + 31 * a, -60 + 31 * b, '#c9b4cf' if (a + b * 6) > 21 - 3 * n else CORAL)
    g = mix(190, 62, ss((u - 2.0) / .8))
    with sheet(f, 24, 20) as p:                                                        # thumb and finger from the right
        y = -140
        p.poly([(1200, -420), (560, -330), (560, 40), (1200, 160)], SNOW)
        p.poly(curve([(620, -310), (420, -280), (330, -200), (340, -60), (440, 30), (620, 30)], 8, False), SKIN)
        p.line([(450, 0), (230, y + g / 2 + 96), (30, y + g / 2 + 44)], SKIN, 88)
        p.line([(450, -250), (230, y - g / 2 - 86), (30, y - g / 2 - 46)], mix_hex(SKIN, EARTH, .08), 96)
    with sheet(f, 14) as p:
        x = -40
        for e in (-1, 1):
            p.line([(x - 300, -140 + e * g / 2), (x + 60, -140 + e * g / 2)], GOLD, 7)
        p.line([(x - 200, -140 - g / 2), (x - 200, -140 + g / 2)], GOLD, 9)
        p.disc(x - 420, -140, 0.01, GOLD)
    with sheet(f, 16) as p:                                                            # a ruler for size
        p.box(-900, -400, 20, -300, '#f2d48a')
        for n in range(29):
            a = -880 + 31 * n
            p.line([(a, -300), (a, -300 - (52 if n % 8 == 0 else 34 if n % 4 == 0 else 20))], PLUM, 4)
    lamps(f, '#c9d0cc', [(900, 620, 850, '#fff6dc', .4)])
    sign(f, 'HALF AN INCH', 420, 530, 84, cl((u - 2.3) * 3), GOLD, WINE)
    sign(f, '6 MONTHS', 420, 530, 84, cl((u - 1.0) * 3) * (1 - ss((u - 2.0) / .3)), CREAM, WINE)


def rocket(f, i):
    """Night over the desert: a rocket climbs, and in a cut-open hut the lamps of a computer blink."""
    u = f.since(i)
    cam(f, (-40, 20, 1.0), (40, -10, 1.08), u, 3.6)
    back(f, (0, '#120c30'), (.6, '#4a2a5e'), (1, '#c95a4a'))
    with sheet(f, 4, dark=.2) as p:
        r = np.random.default_rng(9)
        for a, b, c_ in r.random((70, 3)):
            p.disc(mix(-1000, 1000, a), 40 + 540 * b, 1.5 + 3 * c_, SNOW, .8)
    with sheet(f, 12) as p:
        p.poly(curve([(-1200, -130), (-500, -90), (100, -140), (700, -96), (1200, -140), (1200, -900), (-1200, -900)], 6, False), '#8a3a35')
    v = max(0, u - .35)
    y = -110 + 34 * v * v + 24 * v
    with sheet(f, 14) as p:
        for e in (-1, 1):
            p.line([(-610 + e * 74, -120), (-610 + e * 40, 150)], SLATE, 9)
        truss(p, (-500, -130), (-500, 230), 50, 40, 8, SLATE, 6)
    f.puffs(-610, y - 10, 30, -130 - 60 * v, 150 + 130 * v, 52, '#f2d9c8', .55, .8, 0, 3)
    with sheet(f, 16) as p:
        for q, (w, tone) in enumerate(((52, '#f2602f'), (36, AMBER), (18, SNOW))):
            p.poly([(-610 - w, y), (-610 + w, y), (-610, y - (210 - 50 * q) * (.8 + .2 * math.sin(f.t * 30 + q)))], tone)
        p.poly(curve([(-650, y), (-652, y + 160), (-610, y + 270), (-568, y + 160), (-570, y)], 8, False), SNOW)
        p.box(-651, y + 80, -569, y + 104, VELVET)
        for e in (-1, 1):
            p.poly([(-610 + e * 38, y + 60), (-610 + e * 84, y - 20), (-610 + e * 38, y)], VELVET)
    with sheet(f, 20, 20) as p:                                                        # the hut, its front taken off
        p.box(-60, -330, 900, 40, '#3a2f55')
        p.box(-30, -300, 870, 10, '#f0c88a')
        p.poly([(-110, 36), (950, 36), (900, 100), (-60, 100)], '#5a4a78')
        machine(p, 20, -300, .68, f.t, 6, '#c9d6d2')
    with sheet(f, 12) as p:
        person(p, 690, -300, 230, -1, SNOW, '#3a3f63', hair='#6b4327', arms=((20, 40 + 20 * math.sin(f.t * 6)), (-40, 10)))
        tape(p, [(640 - 60 * n, -250 + 12 * math.sin(n * 1.4 + f.t * 3)) for n in range(9)], f.t, CREAM, 24)
    lamps(f, '#93839f', [(*f.px(-610, y - 40), 560, '#ffb46a', .7), (*f.px(400, -120), 620, '#ffe6b4', .45)], .3)
    sign(f, 'ROCKET RANGE, AUSTRALIA', 1330, 160, 62, cl((u - 1.3) * 3), CREAM, WINE)


def zero(f, i):
    """The tape runs out of the machine, check after check, and on the board stands a zero."""
    u = f.since(i)
    cam(f, (0, 20, 1.08), (0, 0, 1.0), u, 3.6)
    back(f, (0, '#173f4a'), (1, '#3f8f86'))
    with sheet(f, 12) as p:
        machine(p, -1000, -100, 1.5, f.t, 9, '#a9c4bc')
    for q in range(3):
        y = -150 - 70 * q
        with sheet(f, 10) as p:
            pts = [(-1050 + 110 * n, y + 22 * math.sin(n * .9 + q * 2 - f.t * 2)) for n in range(20)]
            tape(p, pts, 0, (SNOW, CREAM, BUTTER)[q], 52)
            for n in range(11):
                x = -1050 + (n * 190 + f.t * 240 + 70 * q) % 2200
                yy = y + 22 * math.sin((x + 1050) / 110 * .9 + q * 2 - f.t * 2)
                p.line([(x - 15, yy), (x - 4, yy - 13), (x + 18, yy + 17)], '#2f9a5f', 8)
    k = cl((u - 1.7) / .3)
    if k > 0:
        with sheet(f, 30, 30, .6) as p:
            e = eo(k) * (1 + .1 * math.sin(math.pi * k))
            with p.at(0, 120, 0, max(.01, e)):
                p.disc(0, 0, 330, GOLD)
                p.disc(0, 0, 296, WINE)
        letters(f, '0', 960, 580, 430, (GOLD,), 3, lift=18) if k >= 1 else None
        sign(f, 'MISTAKES', 960, 655, 64, cl((u - 2.1) * 3), CREAM, WINE)
        scraps(f, 960, 440, f.q[i][0] + 2.0, 50, 1000, (GOLD, SNOW, CORAL, MINT), 17, 2.4, 3, 900, (0, 180))
    lamps(f, '#b4c4c4', [(960, 440, 700, '#fff3cc', .2 + .35 * k)], .15)


# --- glue --------------------------------------------------------------------------------------------------
def factory(f, i):
    """The yard beside the base: open sheds, ribs in rows, and one crane that never rests."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#5fb4e0'), (.4, '#d4ecf2'), (1, CREAM))
    c = Cam((-760 + 30 * u, -520, 300 - 14 * u), (-540, -40, 30), 46)
    water(f, c, LAGOON, '#c9e9dc')
    m = Model(c)
    podium(m)
    m.box(-1100, -330, -415, 420, 0, 8, '#c9a07c')
    with sheet(f, 12, screen=True) as p:
        m.paint(p)
    m = Model(c)
    for q in range(4):                                                                 # ribs lying in rows
        for n in range(9):
            x, y = -1000 + 62 * n, -250 + 92 * q
            if n / 9 * 2.2 + .15 * q > u + .6:
                continue
            m.box(x, y, x + 15, y + 62, 8, 24, mix_hex(CONC, SNOW, .3))
    with sheet(f, 8, screen=True) as p:
        m.paint(p)
    m = Model(c)
    for n in range(3):                                                                 # the sheds with their roofs half off
        x0, y0 = -1040 + 200 * n, 170
        for e in range(5):
            m.box(x0 + 42 * e, y0, x0 + 42 * e + 6, y0 + 8, 8, 66, SLATE)
            m.box(x0 + 42 * e, y0 + 130, x0 + 42 * e + 6, y0 + 138, 8, 66, SLATE)
        m.add([(x0 - 6, y0 - 6, 62), (x0 + 182, y0 - 6, 62), (x0 + 182, y0 + 66, 92), (x0 - 6, y0 + 66, 92)], (CORAL, GOLD, MINT)[n])
        m.add([(x0 - 6, y0 + 144, 62), (x0 + 182, y0 + 144, 62), (x0 + 182, y0 + 66, 92), (x0 - 6, y0 + 66, 92)], mix_hex((CORAL, GOLD, MINT)[n], PLUM, .3))
        m.box(x0 + 30, y0 + 30, x0 + 150, y0 + 100, 8, 22, LAGOON)
    with sheet(f, 14, screen=True) as p:
        m.paint(p)
    gx = -900 + 300 * (.5 + .5 * math.sin(f.t * .9))                                    # a gantry over the yard
    m = Model(c)
    for y in (-300, 130):
        m.box(gx, y, gx + 12, y + 12, 8, 100, '#f2602f')
    m.box(gx - 2, -300, gx + 14, 142, 100, 114, '#f2602f')
    hy = -80 + 150 * math.sin(f.t * .7)
    m.box(gx - 10, hy - 30, gx + 6, hy + 32, 48, 64, mix_hex(CONC, SNOW, .3))
    with sheet(f, 16, screen=True) as p:
        m.paint(p)
        for e in (-24, 26):
            p.line([c((gx + 2, hy + e, 64)), c((gx + 2, hy, 102))], PLUM, 4)
    with sheet(f, 6, screen=True) as p:
        r = np.random.default_rng(3)
        for n in range(24):
            a, b = r.random(2)
            x, y = -1040 + 560 * a + 12 * math.sin(f.t + n), -290 + 400 * b
            s = c.scale((x, y, 8)) * 1.25
            q = c((x, y, 8))
            p.box(q[0] - 1.4 * s, q[1] - 4.8 * s, q[0] + 1.4 * s, q[1], (AMBER, CORAL, TEAL, '#3a5f8c')[n % 4], r=s)
            p.disc(q[0], q[1] - 6 * s, 1.6 * s, CREAM)
    lamps(f, '#e6e0dc', [(900, 500, 1000, '#fff8e0', .25)])


def pieces(f, i):
    """A rib comes apart into its pieces; one of them next to a man."""
    u = f.since(i)
    cam(f, (-60, 0, .98), (40, 0, 1.04), u, 4)
    back(f, (0, '#e08c5a'), (1, '#fbe3b6'))
    with sheet(f, 10, dark=.3) as p:
        p.disc(330, 130, 430, '#f2b07a')
    g = ss((u - .5) / 1.1)
    parts = riblet(1.0)
    with sheet(f, 22, 20) as p:
        for n, (x, y, t, w, ln) in enumerate(parts):
            mx, my = 40, 330
            dx, dy = (x - mx) * .34 * g, y * .16 * g
            big_ = n == 1
            rib_piece(p, -560 + x + dx - 60, -300 + y * .92 + dy, t + 3 * g * math.sin(f.t * 1.4 + n), w * 1.5, ln, mix_hex(CONC, GOLD, .35 * big_ * g))
    k = ss((u - .9) / .7)
    if k > 0:
        with sheet(f, 24, 22) as p:
            y = mix(700, -60, k)
            rib_piece(p, 560, y, 2 * math.sin(f.t * 1.6), 250, 470, mix_hex(CONC, GOLD, .25))
            p.line([(470, y + 236), (560, y + 420), (650, y + 236)], PLUM, 7)
            p.line([(560, y + 420), (560, 900)], PLUM, 7)
        with sheet(f, 14) as p:
            person(p, 250, -330, 195, 1, TEAL, '#2b3a66', helmet=CREAM, arms=((60, 85), (-98, -104)))
    floor(f, -330, '#7a3f2a', 8, boards=False)
    lamps(f, '#e0d0c4', [(1100, 420, 950, '#fff6dc', .35)])
    sign(f, '11 TONS', 1610, 830, 96, cl((u - 2.1) * 3), GOLD, WINE)


def crane(f, i):
    """Three yellow cranes unfold over the harbour."""
    u = f.since(i)
    cam(f, (0, -60, 1.1), (0, 20, .98), u, 3.6)
    back(f, (0, '#2f6fb0'), (.55, '#9fd0e6'), (1, '#fbe9c6'))
    with sheet(f, 8, dark=.25) as p:
        p.disc(-620, 330, 84, SNOW)
    bridge(f, -560, -190, 420, '#7fa9c6')
    swell(f, -190, 8, 210, LAGOON, 1., 0, 8)
    with sheet(f, 14) as p:
        p.box(-820, -330, 1200, -240, GRAN)
        p.box(-820, -250, 1200, -238, mix_hex(GRAN, CREAM, .5))
        for n in range(6):
            pts = ribline(.34, 8, 1., -500 + 250 * n, -240)
            p.line(pts, mix_hex(CONC, SNOW, .3), 24)
    for n, (x, h, face, tone) in enumerate(((-520, 560, 1, AMBER), (160, 660, -1, GOLD), (700, 400, -1, '#f2602f'))):
        v = grow(u, .1 + .28 * n, .7)
        if v > .02:
            with sheet(f, 16, 14) as p:
                hk = tower_crane(p, x, -240, h * min(1, v) * (1 if v <= 1 else v), 620 * ss((u - .5 - .28 * n) / .8) + 30, .32, tone, 9, 13, (.55 + .22 * math.sin(f.t * .7 + n), 190 + 50 * math.sin(f.t * .9 + 2 * n)), face, 58)
                if hk and u > 1.3:
                    with p.at(hk[0], hk[1] - 46, 30 * face):
                        p.box(-26, -46, 26, 46, mix_hex(CONC, SNOW, .3))
    with sheet(f, 10) as p:
        for n in range(8):
            person(p, -740 + 240 * n, -240, 62, (-1) ** n, (CORAL, TEAL, GOLD, VIOLET)[n % 4], '#2b3a66', helmet=CREAM)
    lamps(f, '#e0dce0', [(960, 380, 1000, '#fff8e0', .3)])
    with sheet(f, 12, screen=True) as p:                                               # where they come from
        k = cl((u - 1.5) * 3)
        if k > 0 and not f.clean:
            for q, tone in enumerate(('#2b4a9a', SNOW, '#c2385a')):
                p.box(1480 + 84 * q * eo(k), 70, 1480 + 84 * (q + 1) * eo(k), 226, tone)
            p.box(1466, 58, 1480, 330, '#8a5536')


def tilt(f, i):
    """Hanging over the harbour: one piece, two slings, and a man who turns it with one finger."""
    u = f.since(i)
    cam(f, (0, 20, 1.0), (20, -20, 1.12), u, 3)
    back(f, (0, '#1b87a8'), (.6, '#8fd6d8'), (1, CREAM))
    with sheet(f, 8, par=.5) as p:                                                     # the harbour far below
        for n in range(16):
            x = -1100 + 150 * n
            p.box(x, -700, x + 130, -250 + 60 * ((n * 7) % 5) / 4, '#4f8f9a')
    a = mix(4, 38, ss((u - .5) / 1.3)) + 2 * math.sin(f.t * 2)
    sw = 10 * math.sin(f.t * 1.3)
    with sheet(f, 24, 24) as p:
        cx, cy = 90 + sw, 20
        q = math.radians(a)
        e0, e1 = [(cx + lx * math.cos(q) + ly * math.sin(q), cy - lx * math.sin(q) + ly * math.cos(q)) for lx, ly in ((-112, 130), (112, 60))]
        for e in (e0, e1):
            p.line([(cx, 430), e], PLUM, 9)
        p.line([(cx, 900), (cx, 430)], PLUM, 11)
        p.poly([(cx - 34, 430), (cx + 34, 430), (cx + 22, 486), (cx - 22, 486)], AMBER)
        rib_piece(p, cx, cy, -a, 230, 440, mix_hex(CONC, SNOW, .15))
        with p.at(cx, cy, -a):                                                         # the open box at its end
            p.poly([(-115, 218), (115, 218), (74, 268), (-74, 268)], mix_hex(CONC, SNOW, .5))
            p.poly([(-70, 226), (70, 226), (46, 258), (-46, 258)], '#4a3a4a')
    with sheet(f, 20, 18) as p:
        x = -560
        p.box(-1200, -470, -330, -330, GRAN)
        for n in range(6):
            p.box(-1180 + 160 * n, -330, -1168 + 160 * n, -180, '#f2602f')
        p.box(-1200, -190, -330, -176, '#f2602f')
        person(p, x, -330, 430, 1, GOLD, '#2b3a66', helmet=CREAM, lean=8, arms=((14, 16 + 4 * math.sin(f.t * 3)), (-50, 10)))
    with sheet(f, 10) as p:                                                            # arrow of the turn
        pts = [(90 + sw + 330 * math.cos(v), 20 + 330 * math.sin(v)) for v in np.linspace(math.radians(70), math.radians(70 - 70 * ss((u - .5) / 1.3) - 2), 20)]
        p.line(pts, GOLD, 15)
        x1, y1 = pts[-1]
        d = math.radians(70 - 70 * ss((u - .5) / 1.3) - 92)
        p.poly([(x1 + 52 * math.cos(d), y1 + 52 * math.sin(d)), (x1 - 30 * math.sin(d), y1 + 30 * math.cos(d)), (x1 + 30 * math.sin(d), y1 - 30 * math.cos(d))], GOLD)
    lamps(f, '#dce2e0', [(1000, 400, 900, '#fff8e0', .3)])


def glue(f, i):
    """A wide scraper pulls honey-coloured glue over the end of a rib."""
    u = f.since(i)
    cam(f, (0, 0, 1.05), (20, 0, 1.14), u, 2.2)
    back(f, (0, '#33406b'), (1, '#8a7fb0'))
    with sheet(f, 22, 22) as p:
        p.poly([(-720, -900), (720, -900), (560, -60), (-560, -60)], CONC)
        p.poly([(-560, -60), (560, -60), (430, 210), (-430, 210)], mix_hex(CONC, SNOW, .45))
        p.poly([(-300, 4), (300, 4), (236, 150), (-236, 150)], '#4a3a4a')
        r = np.random.default_rng(4)
        for a, b in r.random((70, 2)):
            p.disc(mix(-640, 640, a), mix(-500, -90, b), 7, CONC2)
    k = cl((u - .1) / 1.3)
    x = mix(-560, 560, k)
    with sheet(f, 6, dark=.3) as p:
        face = [(-545, -50), (545, -50), (425, 200), (-425, 200)]
        hole = [(-315, -6), (315, -6), (248, 160), (-248, 160)]
        with p.clip([(-700, -200), (x, -200), (x + 20 * math.sin(f.t * 9), 300), (-700, 300)]):
            c = p.c
            c.new_path()
            for q in face:
                c.line_to(*q)
            c.close_path()
            c.new_sub_path()
            for q in hole:
                c.line_to(*q)
            c.close_path()
            from kit.cut import C as cairo
            c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
            c.set_source_rgba(*col('#f5a524'))
            c.fill()
            c.set_fill_rule(cairo.FILL_RULE_WINDING)
        for n in range(6):
            p.line([(-545, -40 + 9 * n), (min(x, 530) - 10, -40 + 9 * n)], BUTTER, 3, .5) if x > -520 else None
    drip = ss((u - .8) / 1.)
    with sheet(f, 6, dark=.3) as p:
        for n, (a, l) in enumerate(((-430, 60), (-250, 110), (40, 76), (290, 130))):
            if a < x:
                p.line([(a, -60), (a, -60 - l * drip)], '#f5a524', 22)
                p.disc(a, -60 - l * drip, 14, '#f5a524')
    with sheet(f, 24, 20) as p:
        with p.at(x, 66, -8):
            p.poly([(-26, -150), (30, -150), (16, 160), (-12, 160)], '#cfd6e0')
            p.box(-20, 150, 24, 220, '#8a5536', r=8)
        hand(p, x + 30, 262, 1.2, 205, GOLD, pose='grip', flip=1)
    lamps(f, '#c6c3d8', [(960, 420, 850, '#fff0c6', .5)], .1)


def pennies(f, i):
    """The joint, cut open and enlarged, with two pennies next to it."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (30, 0, 1.12), u, 3)
    back(f, (0, '#5a2a48'), (1, '#c26a5a'))
    with sheet(f, 20, 20) as p:
        for e in (-1, 1):
            y0, y1 = (34, 900) if e > 0 else (-900, -34)
            p.box(-1200, y0, 90, y1, CONC)
        r = np.random.default_rng(5)
        for a, b, c_ in r.random((150, 3)):
            y = mix(-500, 560, b)
            if abs(y) > 74:
                p.disc(mix(-980, 40, a), y, 9 + 26 * c_, (CONC2, '#d8cfc6', '#7d736e')[int(c_ * 9) % 3], squash=.8)
    with sheet(f, 6) as p:
        p.box(-1200, -34, 90, 34, '#f5a524')
        for n in range(12):
            p.disc(-960 + 92 * n, -6 + 12 * (n % 2), 7, BUTTER, .8)
    k = [grow(u, .55 + .35 * n, .4) for n in range(2)]
    with sheet(f, 22, 18) as p:                                                        # coins from the side, and one from the front
        for n in range(2):
            x = 200 + 700 * (1 - min(1, k[n]))
            y = -34 + 34 * n
            p.box(x, y + 1, x + 640, y + 33, ('#b5652f', '#c97a3f')[n], r=8)
            for q in range(26):
                p.line([(x + 14 + 24 * q, y + 4), (x + 14 + 24 * q, y + 30)], '#8a4a24', 3, .5)
    with sheet(f, 20, 18) as p:
        x, y, rr = 560, -250, 150 * grow(u, 1.2, .4)
        if rr > 4:
            p.disc(x, y, rr, '#c97a3f')
            p.disc(x, y, rr * .88, '#d98f52')
    if u > 1.5 and not f.clean:
        x, y = f.px(560, -250)
        f.s.text('1¢', x, y + 50 * f.z, 150 * f.z, rgb('#8a4a24'), 1, 'Abril Fatface', outline=0, shadow=False)
    with sheet(f, 8, dark=.3) as p:
        v = ss((u - 1.3) / .5)
        for y in (-34, 34):
            p.line([(90, y), (90 + 760 * v, y)], SNOW, 5, .9, dash=[22, 14])
    lamps(f, '#cbb6c0', [(900, 480, 950, '#fff0cc', .45)])
    sign(f, 'CONCRETE', *f.px(-560, 270), 60, cl((u - .1) * 3), CREAM, WINE)
    sign(f, 'GLUE', *f.px(-740, 0), 50, cl((u - .3) * 3), GOLD, WINE)
    sign(f, '2 PENNIES', *f.px(540, 140), 84, cl((u - 1.5) * 3), GOLD, WINE)


def cable(f, i):
    """An X-ray strip crosses the rib: inside, the cables are pulled tight by a jack."""
    u = f.since(i)
    cam(f, (-20, 0, 1.0), (30, 10, 1.07), u, 3.8)
    back(f, (0, '#0f2440'), (1, '#2f5a86'))
    parts = riblet(1.0)
    squeeze = 1 - .03 * ss((u - 1.9) / .3)
    strip = mix(-760, -230, ss((u - .2) / 1.3))
    def body(p, tone, ghost):
        for n, (x, y, t, w, ln) in enumerate(parts):
            rib_piece(p, x * squeeze, y * squeeze, t, w * 1.75, ln * 1.0, tone, 3.5 * (1 - ss((u - 1.9) / .3)) + .4)
    with sheet(f, 22, 20) as p:
        with p.at(-470, -250):
            body(p, CONC, 0)
    with sheet(f, 8, dark=.3) as p:                                                    # what the strip shows
        a = [(strip - 210, -700), (strip + 190, -700), (strip + 290, 700), (strip - 110, 700)]
        with p.clip(a):
            p.box(-1200, -700, 1200, 700, '#173a66')
            with p.at(-470, -250):
                body(p, '#2f6a9a', 1)
                for o in (-30, 0, 30):
                    pts = []
                    for x, y, t, w, ln in parts:
                        q = math.radians(t)
                        pts += [(x * squeeze + o * w / 60 * math.cos(q), y * squeeze + o * w / 60 * math.sin(q))]
                    p.line([(o, 0)] + pts, GOLD, 9)
        p.line([a[0], a[3]], '#8fe0ff', 7)
        p.line([a[1], a[2]], '#8fe0ff', 7)
    with sheet(f, 20, 18) as p:                                                        # the jack at the foot
        x, y = -470, -250
        ext = 46 * ss((u - 1.3) / .7)
        p.box(x - 110, y - 40, x + 110, y, SLATE)
        p.box(x - 60, y - 96 - ext, x + 60, y - 40 - ext, '#f2602f')
        for o in (-30, 0, 30):
            p.line([(x + o, y - 40), (x + o, y - 150 - ext)], GOLD, 9)
        person(p, x - 270, -400, 260, 1, CORAL, '#2b3a66', helmet=CREAM, arms=((-10, 10), (-40, 0)))
    with sheet(f, 12) as p:                                                            # arrows squeeze
        v = ss((u - 1.9) / .3)
        if v > 0:
            (x0, y0), (x1, y1) = (-470, -250), (parts[-1][0] - 470 + 60, parts[-1][1] - 250 - 10)
            for (x, y), d in (((x1 + 130, y1 - 10), 184), ((-640, -150), -30)):
                q = math.radians(d)
                b = 18 * math.sin(f.t * 7)
                x, y = x + b * math.cos(q), y + b * math.sin(q)
                p.line([(x, y), (x + 90 * math.cos(q), y + 90 * math.sin(q))], GOLD, 24, v, round_=False)
                p.poly([(x + 140 * math.cos(q), y + 140 * math.sin(q)), (x + 84 * math.cos(q) - 40 * math.sin(q), y + 84 * math.sin(q) + 40 * math.cos(q)), (x + 84 * math.cos(q) + 40 * math.sin(q), y + 84 * math.sin(q) - 40 * math.cos(q))], GOLD, v)
    lamps(f, '#b9c6dc', [(*f.px(strip, 0), 620, '#d6f2ff', .5)], .15)
    sign(f, '217 MILES OF CABLE', 1420, 750, 70, cl((u - 2.1) * 3), GOLD, WINE, 'IN THE WHOLE ROOF')


def eighth(f, i):
    """A hair's turn at the foot; far up the rib swings out."""
    u = f.since(i)
    f.view(mix(-60, 40, ss((u - 2.0) / .9)), mix(-60, 60, ss((u - 2.0) / .9)), 1.0)
    back(f, (0, '#f2a25c'), (1, '#fbe6c0'))
    parts = riblet(1.02)
    k = ss((u - .9) / .8) + .05 * math.sin(f.t * 3) * (u > 1.8)
    with sheet(f, 14) as p:
        p.box(-1400, -900, 1400, -330, GRAN)
    with sheet(f, 8, dark=.25) as p:                                                   # where it ought to be
        with p.at(-420, -330):
            for x, y, t, w, ln in parts:
                with p.at(x, y, t):
                    p.box(-w * .65, -ln / 2, w * .65, ln / 2, SNOW, .55)
    with sheet(f, 22, 20) as p:
        with p.at(-420, -330, -11.5 * k):
            for x, y, t, w, ln in parts:
                rib_piece(p, x, y, t, w * 1.35, ln)
    with sheet(f, 12) as p:                                                            # lens on the foot
        x, y = -650, -140
        p.disc(x, y, 158, GOLD)
        p.disc(x, y, 142, CREAM)
        ring = [(x + 142 * math.cos(a), y + 142 * math.sin(a)) for a in np.linspace(0, 6.28, 40)]
        with p.clip(ring):
            p.box(x - 200, y - 200, x + 200, y - 60, GRAN)
            p.box(x - 70, y - 60, x + 74, y + 200, SNOW)
            with p.at(x - 70, y - 60, -3.4 * k):
                p.box(0, 0, 140, 300, CONC)
        p.line([(x + 120, y - 90), (-440, -310)], GOLD, 8)
    tipx, tipy = parts[-1][0], parts[-1][1]
    rot = lambda a: (-420 + tipx * math.cos(a) - tipy * math.sin(a), -330 + tipx * math.sin(a) + tipy * math.cos(a))
    a, b = rot(0), rot(math.radians(-11.5 * ss((u - .9) / .8)))
    with sheet(f, 12) as p:
        if u > 2.2:
            v = ss((u - 2.2) / .4)
            a2, b2 = (a[0] + 70, a[1] + 30), (b[0] + 70, b[1] + 30)
            p.line([a2, (mix(a2[0], b2[0], v), mix(a2[1], b2[1], v))], VELVET, 12)
            for q in (a2, (mix(a2[0], b2[0], v), mix(a2[1], b2[1], v))):
                p.disc(*q, 17, VELVET)
        person(p, 130, -330, 180, -1, TEAL, '#2b3a66', helmet=CREAM, arms=((70, 95), (60, 100)), lean=-6)
    lamps(f, '#e2d4c6', [(960, 420, 950, '#fff6dc', .3)])
    sign(f, '1/8 INCH', *f.px(-650, 90), 72, cl((u - .9) * 3), CREAM, WINE)
    sign(f, '3 INCHES', *f.px(b[0] + 420, b[1] + 30), 92, cl((u - 2.4) * 3), VELVET, CREAM)


def snap(f, i):
    """It kicks, and it breaks."""
    u = f.since(i)
    t0 = .95
    f.view(0, 20, 1.03)
    f.shake(5 * ss(u / .8) * (u < t0) + 20 * math.exp(-4 * max(0, u - t0)) * (u > t0))
    back(f, (0, '#4a1230'), (1, '#c2385a'))
    with sheet(f, 14) as p:
        p.box(-1400, -900, 1400, -360, mix_hex(GRAN, PLUM, .2))
    parts = riblet(1.02)
    k = ss(u / t0)
    with sheet(f, 22, 20) as p:
        for n, (x, y, t, w, ln) in enumerate(parts):
            if u < t0 or n < 4:
                b = 26 * k * math.sin(math.pi * n / 7) * (u < t0)
                rib_piece(p, -420 + x + b, -360 + y, t, w * 1.45, ln, mix_hex(CONC, CORAL, .25 * k))
            else:
                v = u - t0
                m = n - 4
                rib_piece(p, -420 + x + (150 + 90 * m) * v, -360 + y + (160 - 40 * m) * v - 620 * v * v, t - (130 + 50 * m) * v, w * 1.45, ln, CONC)
    if u > t0:
        x, y = -420 + parts[3][0], -360 + parts[3][1] + 50
        with sheet(f, 14, a=1 - ss((u - t0 - .25) / .25)) as p:
            for n, (r, tone) in enumerate(((250, GOLD), (150, SNOW))):
                star(p, x, y, r * eo((u - t0) / .1), 12, tone, .42, .2 * n, n + 3)
        scraps(f, *f.px(x, y), f.q[i][0] + t0, 46, 1100, (CONC, SNOW, CONC2, GOLD), 24, 2.2, 7, 1500, (0, 180))
    lamps(f, '#cda9b8', [(900, 420, 850, '#fff0cc', .45)])


def taxi(f, i):
    """Evening. A surveyor by the water, and a cab with a roll of numbers on the back seat."""
    u = f.since(i)
    cam(f, (-60, 0, 1.0), (40, 0, 1.06), u, 4)
    back(f, (0, '#2b1f57'), (.5, '#a8508a'), (.75, '#f2946a'), (1, BUTTER))
    with sheet(f, 8) as p:                                                             # unfinished sails across the cove
        p.box(-900, 20, -120, 66, '#6b3f6e')
        for n, (x, s) in enumerate(((-760, .42), (-560, .62), (-340, .5))):
            for q in range(6 - n):
                with p.at(x + 26 * q, 66, -5 * q):
                    p.line(ribline(s, 8, 1.), '#7a4a7a', 15 * s)
        truss(p, (-240, 66), (-240, 420), 24, 24, 12, '#6b3f6e', 4)
        truss(p, (-330, 420), (30, 420), 18, 14, 12, '#6b3f6e', 4)
    swell(f, 10, 7, 190, '#6b3f7e', .9, 0, 10)
    with sheet(f, 14) as p:
        p.poly(curve([(-1200, -150), (-500, -110), (200, -160), (1200, -120), (1200, -900), (-1200, -900)], 6, False), '#3a2a50')
        for n in range(5):                                                             # garden palms
            x = -980 + 120 * n if n < 2 else 420 + 190 * (n - 2)
            p.line(curve([(x, -140), (x + 14, 40), (x + 6, 190 + 30 * (n % 3))], 6, False), '#2a1d40', 17)
            for q in range(7):
                a = math.pi * (q + .5) / 7 + .06 * math.sin(f.t * 2 + n)
                p.line(curve([(x + 6, 190 + 30 * (n % 3)), (x + 6 + 70 * math.cos(a), 230 + 30 * (n % 3) + 40 * math.sin(a)), (x + 6 + 120 * math.cos(a), 170 + 30 * (n % 3) + 40 * math.sin(a))], 5, False), '#2a1d40', 13)
    with sheet(f, 18) as p:                                                            # surveyor with theodolite
        x = -520
        for e in (-70, 0, 70):
            p.line([(x + 130, 20), (x + 130 + e, -270)], '#c98a4a', 10)
        p.box(x + 96, 16, x + 170, 62, GOLD, r=8)
        p.disc(x + 92, 40, 19, PLUM)
        person(p, x - 20, -290, 370, 1, '#5f8fb0', '#2b2f4a', hair='#6b4327', lean=12, arms=((-4, 20), (-60, -10)))
    with sheet(f, 0, dark=0, rim=0) as p:
        v = .5 + .5 * math.sin(f.t * 5)
        p.line([(x + 80, 42), (-560 + 60, 330)], CORAL, 4, .5 + .4 * v, dash=[20, 12])
    floor(f, -290, '#2b2040', 8, '#46335e', False)
    k = ss((u - .8) / .9)
    out = ss((u - 3.2) / 1.7)
    with sheet(f, 20, 18) as p:
        x = mix(1500, 360, k) - 60 * 0 + 1400 * out
        s = 29
        car(p, x, -356 + 2 * math.sin(f.t * 22), s, '#f5b52e', 1 if out > 0 or u > 3.1 else -1, f.t)
        p.box(x - 60, -356 + 5.4 * s, x + 60, -356 + 7.4 * s, CREAM, r=8)
        for n in range(6):
            p.box(x - 150 + 50 * n, -356 + 2.1 * s, x - 125 + 50 * n, -356 + 2.8 * s, PLUM if n % 2 else CREAM)
    if not f.clean:
        a, b = f.px(x, -356 + 6.4 * s)
        f.s.text('TAXI', a, b + 14, 42 * f.z, rgb(WINE), 1, 'Bebas Neue', outline=0, shadow=False)
    lamps(f, '#b9a0c4', [(*f.px(x + (230 if out or u > 3.1 else -230), -300), 360, '#ffe9a8', .6), (1300, 560, 700, '#ffc89a', .3)], .15)


def morning(f, i):
    """Sunrise; two men push the top of a rib by half an inch."""
    u = f.since(i)
    cam(f, (0, 0, 1.0), (30, 10, 1.1), u, 3)
    back(f, (0, '#5f86c4'), (.4, '#f6c6a8'), (.7, '#ffe3a1'), (1, CREAM))
    with sheet(f, 6, dark=.2) as p:
        p.disc(-480, mix(-160, 60, ss(u / 2.6)), 150, SNOW)
    bridge(f, -480, -120, 420, '#d9a08a')
    swell(f, -130, 8, 200, '#e08c6a', 1., 0, 8)
    d = 46 * (1 - ss((u - 1.1) / .8))
    with sheet(f, 22, 20) as p:                                                        # rib and arch, near the top
        pts = [(-900 + 170 * n, -420 + 640 * math.sin(.16 * n + .1) + d * n / 9) for n in range(10)]
        for n in range(9):
            (x0, y0), (x1, y1) = pts[n], pts[n + 1]
            t = math.degrees(math.atan2(y1 - y0, x1 - x0)) - 90
            rib_piece(p, (x0 + x1) / 2, (y0 + y1) / 2, t, 120, math.hypot(x1 - x0, y1 - y0))
    with sheet(f, 16) as p:
        base = [(-900 + 170 * n, -520 + 640 * math.sin(.16 * n + .1)) for n in range(10)]
        steelarch(p, base, f.t, '#f2602f', 80, 10)
    with sheet(f, 8, dark=.2) as p:
        p.line([(a, b + 68) for a, b in [(-900 + 170 * n, -420 + 640 * math.sin(.16 * n + .1)) for n in range(10)]], '#2f9a5f', 6, .9, dash=[24, 14])
    with sheet(f, 16) as p:
        push = 6 * math.sin(f.t * 9) * (1.1 < u < 1.9)
        y1 = -420 + 640 * math.sin(.16 * 5.2 + .1) + d * .55 + 62
        person(p, -40 + push, y1, 210, 1, CORAL, '#2b3a66', helmet=CREAM, lean=12, arms=((-20, -10), (-34, -20)))
        y2 = -420 + 640 * math.sin(.16 * 7.6 + .1) + d * .8 + 62
        person(p, 390 + push, y2, 210, -1, GOLD, '#2b3a66', helmet=CREAM, lean=10, arms=((-22, -12), (-34, -20)))
        p.box(470, y2 + 86, 560, y2 + 160, SNOW)
        for n in range(3):
            p.line([(482, y2 + 142 - 20 * n), (546, y2 + 142 - 20 * n)], GREY, 5)
    lamps(f, '#e2d2cc', [(480, 480, 900, '#fff3cc', .4)], .1)
    sign(f, 'ON THE LINE', 420, 190, 84, cl((u - 1.8) * 3), '#dff2dc', '#1f6b4a')


def open_(f, i):
    """Rib by rib, over three years in a few seconds, with day and night going over it."""
    u = f.since(i)
    f.view(0, 0, 1)
    dur = (f.q[i + 1][0] - f.q[i][0]) if i + 1 < len(f.q) else 4
    k = cl(u / (dur - .5))
    day = .5 + .5 * math.cos(u * 4.2)
    back(f, (0, mix_hex('#1a1848', '#2f7fc4', day)), (.45, mix_hex('#7a3f7a', '#aee0ee', day)), (.6, mix_hex('#f2946a', '#fbe9c6', day)), (1, CREAM))
    c = orbit(mix(-34, 46, ss(u / dur)), mix(9, 15, k), mix(900, 1020, k), (-10, 0, 84), 36)
    water(f, c, mix_hex('#2b2560', LAGOON, day), mix_hex('#e08c8a', '#c9e9dc', day))
    order = [('major', 0), ('minor', 0), ('major', 1), ('minor', 1), ('major', 2), ('minor', 2), ('major', 3), ('minor', 3), ('rest', 0), ('rest', 1)]
    def ribs(h, n):
        q = order.index((h, n))
        return cl((k * 1.16 - q * .085) / .30)
    def arches(m, h):
        for n in range(4 if h != 'rest' else 2):
            v = ribs(h, n)
            if 0 < v < 1:
                for s in (-1, 1):
                    g, cen = sail(h, n, s)
                    idx = (len(g) - 1) * (1 - v)
                    a = int(idx)
                    line = mix(g[a], g[min(a + 1, len(g) - 1)], idx - a)
                    inn = cen + (line - cen) * .95
                    for q in range(len(line) - 1):
                        m.add([line[q], line[q + 1], inn[q + 1], inn[q]], '#f2602f' if q % 2 else '#c9431f', bias=-4)
    whole(f, c, ribs=ribs, raw=CONC, glass=False, lift=12, extra=arches)
    with sheet(f, 14, screen=True) as p:
        for x0, y0, fc in ((-120, 0, 1), (120, 10, 1), (-60, -190, -1)):
            g = cl(1 - (k - .90) / .08) if k > .90 else 1
            if g < .06:
                continue
            x1, y1 = c((x0, y0, DECK))
            s = c.scale((x0, y0, DECK))
            with p.at(x1, y1, 180, 1, sx=-1):
                tower_crane(p, 0, 0, 262 * s * g, 170 * s * g + 1, .3, AMBER, 1.5 * s, 14, (.5 + .3 * math.sin(f.t * 3 + x0), 60 * s), fc if math.sin(f.t * .9 + x0) > -.4 else -fc, 8 * s)
    lamps(f, mix_hex('#9a8fc4', '#ece6e6', day), [(960, 420, 1000, '#fff3d6', .35)], .1)
    yr = 1963 + min(3, int(k * 4))
    sign(f, str(yr), 1660, 170, 110, 1, GOLD, WINE)


SHOTS = [('weight', weight), ('tons', tons), ('thirty2', thirty2), ('already', already), ('weak', weak), ('blast', blast_), ('rush2', rush2), ('ferry2', ferry2), ('months', months),
         ('lean', lean), ('forest', forest), ('gore', gore), ('tele', tele), ('joe', joe), ('spy', spy), ('escaped', escaped), ('pencil', pencil_), ('half', half), ('rocket', rocket), ('zero', zero),
         ('factory', factory), ('pieces', pieces), ('crane', crane), ('tilt', tilt), ('glue', glue), ('pennies', pennies), ('cable', cable), ('eighth', eighth), ('snap', snap), ('taxi', taxi), ('morning', morning), ('open', open_)]
