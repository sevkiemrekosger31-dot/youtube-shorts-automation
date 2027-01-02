"""Start before you're ready."""
from .props import *
from .part1 import harbor_back, traffic


def hourglass(p, x, y, s, k, frame='#8a5536'):
    """k: how much sand has run."""
    with p.at(x, y, 0, s):
        for e in (-1, 1):
            p.box(-86, e * 130 - 13, 86, e * 130 + 13, frame, r=8)
        glass = curve([(-62, 117), (-60, 70), (-10, 8), (-10, -8), (-60, -70), (-62, -117)], 8, False)
        p.poly(glass + [(-a, b) for a, b in glass[::-1]], '#cfe3ea')
        lv = 1 - k
        if lv > .02:
            p.poly([(-54 * lv - 6, 100 * lv), (54 * lv + 6, 100 * lv), (8, 6), (-8, 6)], AMBER)
        p.box(-3.5, -112, 3.5, 6, AMBER)
        p.poly(curve([(-56, -115), (0, -115 + 78 * k), (56, -115)], 8, False), AMBER)


def cahill(f, i):
    """A man with a hat, a wall full of clocks, and sand that runs out."""
    u = f.since(i)
    cam(f, (20, 0, 1.), (-30, 20, 1.12), u, 4)
    back(f, (0, '#2f6a5c'), (1, '#8fb98a'))
    with sheet(f, 10) as p:
        p.box(-1100, -600, 1100, -170, '#7a4a35')
        p.box(-1100, -186, 1100, -166, '#c98a4a')
        for n in range(12):
            p.box(-1000 + 180 * n, -600, -992 + 180 * n, -186, '#5a3226')
    for n, (x, y, r) in enumerate(((-700, 290, 105), (-430, 380, 66), (-470, 170, 84), (590, 400, 104), (840, 380, 66), (350, 430, 56))):
        m = f.t * (40 + 26 * n)
        clockface(f, x, y, r, (m / 60) % 12, m % 60, (CREAM, BUTTER, SNOW)[n % 3], (VELVET, TEAL, GOLD)[n % 3], 14)
    with sheet(f, 20, 20) as p:
        st = math.sin(f.t * 8)
        person(p, -60, -330, 560, 1, '#4a4f58', '#33363f', hair='#c9c2c2', hat='#33363f', lean=5, step=.55 * st, arms=((-90 + 42 * st, -50 + 30 * st), (-90 - 42 * st, -60 - 30 * st)))
    with sheet(f, 22, 20) as p:
        p.box(330, -300, 900, -268, '#c98a4a')
        p.box(350, -520, 880, -300, '#8a5536')
        hourglass(p, 520, -130, .95, cl(u / 4.2))
        for n in range(7):
            p.box(660 + 4 * (n % 3), -268 + 15 * n, 850 - 5 * (n % 2), -255 + 15 * n, (SNOW, CREAM)[n % 2])
    floor(f, -345, '#4a2c2a', 6, boards=False)
    lamps(f, '#c6c0b8', [(*f.px(-60, 60), 800, '#fff0cc', .45)])
    sign(f, 'JOE CAHILL', 1500, 410, 66, cl((u - .9) * 3), CREAM, WINE, 'PREMIER OF NEW SOUTH WALES')


def courage(f, i):
    """He speaks from a balcony, over a square full of hats."""
    u = f.since(i)
    cam(f, (0, 10, 1.06), (0, 30, .98), u, 3.4)
    back(f, (0, '#f0785a'), (.45, '#f7b06c'), (1, BUTTER))
    with sheet(f, 10, dark=.25) as p:                                                  # rays
        for n in range(12):
            a = math.pi * (n + .15 * math.sin(f.t * .5)) / 12
            p.poly([(0, 60), (1700 * math.cos(a), 60 + 1700 * math.sin(a)), (1700 * math.cos(a + .13), 60 + 1700 * math.sin(a + .13))], '#f9c783')
    skyline(f, -40, '#d9705f', 6, (40, 160), (70, 130))
    with sheet(f, 18, 18) as p:
        p.box(-330, -700, 330, 130, '#e9d3b0')
        p.box(-360, 110, 360, 140, '#c9a274')
        for e in (-1, 1):
            p.box(e * 250 - 34, -700, e * 250 + 34, 110, '#f6e7c8')
        p.box(-120, -700, 120, 20, '#8a3a44')
    with sheet(f, 14) as p:
        a = 55 + 22 * math.sin(f.t * 4)
        person(p, 0, 138, 300, 1, '#4a4f58', '#33363f', hair='#c9c2c2', arms=((a, a + 14), (165 - .3 * a, 150)))
    with sheet(f, 14) as p:
        for n in range(17):
            p.box(-330 + 40 * n, 140, -318 + 40 * n, 212, '#c9a274')
        p.box(-350, 206, 350, 226, '#8a5536')
        for e in (-34, 0, 34):
            p.line([(e, 226), (e * .5, 274)], PLUM, 5)
            p.disc(e * .5, 282, 11, PLUM)
        for e in (-1, 1):                                                              # bunting
            pts = [(e * mix(350, 1000, v), 226 - 130 * math.sin(math.pi * v) + 110 * v) for v in np.linspace(0, 1, 12)]
            p.line(pts, CREAM, 4)
            for n, (x, y) in enumerate(pts[:-1]):
                p.poly([(x - 20, y), (x + 20, y - 4), (x + 4 * math.sin(f.t * 4 + n), y - 54)], (VELVET, NAVY, GOLD)[n % 3])
    crowd(f, -230, 15, 190, 3, rows=3, hats=.7, bounce=.02, arms=False)
    lamps(f, '#dcc4c8', [(*f.px(0, 300), 760, '#fff3c8', .4)])


def lottery(f, i):
    """A drum with numbered balls, and tickets that come down like rain."""
    u = f.since(i)
    cam(f, (-40, 0, 1.04), (30, -10, 1.12), u, 4)
    back(f, (0, '#c2385a'), (1, '#f0785a'))
    with sheet(f, 10, dark=.3) as p:
        for n in range(16):
            a = math.pi * 2 * n / 16 + f.t * .12
            p.poly([(-200, 40), (-200 + 1900 * math.cos(a), 40 + 1900 * math.sin(a)), (-200 + 1900 * math.cos(a + .19), 40 + 1900 * math.sin(a + .19))], '#d8495f')
    r = np.random.default_rng(5)
    with sheet(f, 12) as p:
        for n in range(46):
            a, b, c_, d = r.random(4)
            y = 700 - ((b * 1400 + f.t * (190 + 120 * c_)) % 1400)
            x = mix(-1000, 1000, a) + 40 * math.sin(f.t * 1.8 + 9 * d)
            with p.at(x, y, 40 * math.sin(f.t * 2 + 8 * d), 1, sx=.35 + .65 * abs(math.sin(f.t * 1.6 + 7 * c_))):
                p.box(-62, -30, 62, 30, (CREAM, BUTTER, MINT)[n % 3], r=6)
                p.box(-50, -18, -14, 18, (VELVET, TEAL, VIOLET)[n % 3], r=3)
                p.line([(2, 8), (48, 8)], GREY, 5)
                p.line([(2, -8), (36, -8)], GREY, 5)
    with sheet(f, 22, 20) as p:                                                        # the drum
        for e in (-1, 1):
            p.line([(-200 + e * 300, -340), (-200 + e * 30, 40)], '#8a5536', 30)
        p.disc(-200, 40, 292, GOLD)
        p.disc(-200, 40, 266, '#f7e0d0')
    with sheet(f, 8) as p:
        an = f.t * 3.1
        for n in range(34):
            a, b, c_ = np.random.default_rng(40 + n).random(3)
            ph = an * (.6 + .5 * a) + 6.28 * b
            rr = 205 * (.45 + .55 * c_)
            x = -200 + rr * math.cos(-ph) * (.9 + .1 * a)
            y = 40 + rr * math.sin(-ph) * .95 - 26
            p.disc(x, y, 31, (SNOW, CORAL, TEAL, GOLD, VIOLET)[n % 5])
            p.disc(x - 2, y + 2, 16, SNOW)
    with sheet(f, 12) as p:
        for n in range(6):
            a = an * .5 + math.pi * n / 3
            p.line([(-200, 40), (-200 + 280 * math.cos(-a), 40 + 280 * math.sin(-a))], AMBER, 9)
        p.disc(-200, 40, 30, VELVET)
        p.line([(-200, 40), (-200 + 360 * math.cos(-an * .5), 40 + 360 * math.sin(-an * .5) * .5)], '#8a5536', 16)
    floor(f, -340, '#5a1a3a', 8, boards=False)
    lamps(f, '#d0b6c6', [(*f.px(-200, 60), 760, '#fff0c6', .45)])
    sign(f, '5 POUNDS', 1450, 360, 96, cl((u - 1.2) * 3), CREAM, WINE, 'A TICKET', turn=-4)
    sign(f, '100,000 POUNDS', 1450, 600, 88, cl((u - 2.0) * 3), GOLD, WINE, 'FIRST PRIZE', turn=3)


def jackhammer(p, x, y, s, t, tone=GOLD):
    k = 5 * math.sin(t * 70)
    person(p, x, y, 300 * s, 1, tone, '#2b3a66', helmet=CREAM, lean=8, arms=((-52, -22), (-60, -30)))
    with p.at(x + 92 * s, y + k, -4, s):
        p.box(-12, 40, 12, 200, '#5d5668', r=5)
        p.line([(-44, 190), (44, 190)], PLUM, 15)
        p.poly([(-9, 42), (9, 42), (3, -22), (-3, -22)], '#8f857f')


def rain_(f, n=130, a=.55, tone='#dfe8ff', seed=2, slant=.18, speed=1500, w=3):
    r, s = np.random.default_rng(seed), f.s.c
    for b, d, e in r.random((n, 3)):
        ln = 50 + 70 * e
        y = (b * (H + 200) + f.t * speed * (.8 + .4 * e)) % (H + 200) - 100
        x = (d * (W + 300) - slant * y) % (W + 300) - 100
        s.move_to(x, y)
        s.line_to(x - slant * ln, y + ln)
    s.set_source_rgba(*rgb(tone), a)
    s.set_line_width(w)
    s.stroke()


def rain(f, i):
    """Umbrellas, a bronze plate, and the hammers that do not wait."""
    u = f.since(i)
    cam(f, (-30, -30, 1.16), (20, 10, 1.), u, 3.6)
    f.shake(2.5)
    back(f, (0, '#3a4560'), (.5, '#7686a0'), (1, '#b9bcc4'))
    bridge(f, 430, 60, 520, '#62708c')
    swell(f, 0, 7, 190, '#4f6a86', .9, 0, 8, bottom=-400)
    with sheet(f, 14) as p:                                                            # umbrellas at the back
        r = np.random.default_rng(6)
        for n in range(15):
            x = -930 + 132 * n
            y = -60 + 26 * (n % 2) + 5 * math.sin(f.t * 2 + n)
            tone = (VELVET, PLUM, TEAL, '#3a3f63', AMBER, VIOLET)[n % 6]
            p.poly(curve([(x - 46, -300), (x - 42, y - 70), (x, y - 50), (x + 42, y - 70), (x + 46, -300)], 4, False), mix_hex('#3a3f63', GREY, .2 * (n % 3)))
            p.disc(x, y - 28, 21, SKIN)
            dome = [(x + 100 * math.cos(a), y + 74 * math.sin(a)) for a in np.linspace(math.pi, 0, 16)]
            p.poly(dome + [(x + 66, y + 12), (x + 33, y - 4), (x, y + 12), (x - 33, y - 4), (x - 66, y + 12)], tone)
            p.line([(x, y - 60), (x, y + 84)], CREAM, 4)
    with sheet(f, 16) as p:
        p.poly(curve([(-1200, -220), (-500, -196), (200, -226), (1200, -190), (1200, -900), (-1200, -900)], 6, False), '#8a6652')
    for n, (x, s) in enumerate(((-620, 1.15), (-40, 1.3), (520, 1.15))):
        with sheet(f, 18) as p:
            jackhammer(p, x, -330 - 30 * (n % 2), s, f.t + n * .3, (GOLD, CORAL, AMBER)[n])
        v = (f.t * 2.3 + n * .4) % 1
        with sheet(f, 8) as p:
            for q in range(8):
                a = math.radians(mix(150, 30, q / 7))
                d = 40 + 130 * v
                p.disc(x + 92 * s + d * math.cos(a), -350 - 30 * (n % 2) + d * math.sin(a) - 120 * v * v, 15 * (1 - v) + 3, ('#a98268', '#c9a48a')[q % 2])
    rain_(f)
    lamps(f, '#c3c8dc', [(500, 250, 900, '#f4f0ff', .25)])
    sign(f, 'MARCH 2, 1959', 1400, 190, 78, cl((u - .1) * 3), CREAM, WINE)


def strata(p, x0, x1, tops, tones, t=0., seed=1, wave=14):
    for n, (y, tone) in enumerate(zip(tops, tones)):
        xs = np.linspace(x0, x1, 40)
        p.poly([(x, y + wave * math.sin(x * .006 + n * 1.9 + seed)) for x in xs] + [(x1, -1500), (x0, -1500)], tone)


def rock(f, i):
    """What they believe: a clean block of sandstone under the house."""
    u = f.since(i)
    f.view(0, -20, 1.02 + .05 * ss(u / 3))
    back(f, (0, SKYB), (.4, '#d4ecf2'), (1, CREAM))
    cloud(f, 420, 190, 190, SNOW, 12, 3)
    cloud(f, 1500, 150, 230, SNOW, 12, 5)
    with sheet(f, 20, 20) as p:
        strata(p, -1100, 1100, (40, -70, -160, -240, -320, -410), ('#e8b06a', '#d99a56', '#e6b878', '#cf8a4a', '#dfa766', '#c67f43'))
    with sheet(f, 14) as p:
        flat_sails(p, -420, 130, 840, SNOW)
    with sheet(f, 0, dark=0, rim=0) as p:
        for n in range(26):
            x = -1000 + 80 * n
            p.line([(x, -100 - 60 * (n % 4)), (x + 46, -102 - 60 * (n % 4))], '#b06a36', 4, .5)
    k = math.sin(math.pi * cl((u % .8) / .25)) if u < 1.7 else 0
    with sheet(f, 18) as p:                                                            # a knuckle on the rock
        hand(p, 640, -30 + 46 * k, 1.1, 196, '#3a3f63', pose='grip', flip=1)
    lamps(f, '#e6dcd6', [(960, 300, 1100, '#fff6d8', .3)])
    sign(f, 'SANDSTONE', *f.px(0, -250), 110, cl((u - .5) * 3), '#fbe3b6', '#7a3d1c')


def mud(f, i):
    """The painted rock is only a cloth. It drops, and behind it there is mud and water."""
    u = f.since(i)
    f.view(0, -20, 1.07)
    k = cl((u - .15) / .75)
    back(f, (0, SKYB), (.4, '#d4ecf2'), (1, CREAM))
    sink = 26 * ss((u - 1.2) / 1.6)
    with sheet(f, 20) as p:
        strata(p, -1100, 1100, (40, -130, -330), ('#6b5a4a', '#5a5148', '#47483f'), wave=34)
    swell(f, -40, 10, 200, '#2f8392', 1.3, 0, 10, bottom=-900)
    r = np.random.default_rng(9)
    with sheet(f, 9) as p:                                                             # loose lumps in sea water
        for n in range(120):
            a, b, c_, d = r.random(4)
            x, y = mix(-1050, 1050, a) + 7 * math.sin(f.t * 1.3 + 9 * b), -70 - 420 * b + 8 * math.sin(f.t * 1.1 + 7 * a)
            p.poly([(x + (16 + 34 * c_) * (.7 + .4 * math.sin(q * 2.1 + d * 9)) * math.cos(q), y + (12 + 26 * c_) * math.sin(q)) for q in np.linspace(0, 6.28, 8)[:-1]], ('#8a6a4f', '#6f5a48', '#a5835f', '#5b5048')[n % 4])
        for n in range(26):
            a, b = r.random(2)
            p.disc(mix(-1000, 1000, a), -500 + (b * 420 + f.t * 60) % 420, 5 + 6 * b, '#bfe3e6', .8)
    with sheet(f, 14) as p:
        with p.at(0, 130 - sink, 2.6 * ss((u - 1.2) / 1.4) + .6 * math.sin(f.t * 3)):
            flat_sails(p, -420, 0, 840, SNOW)
    if k < 1:
        with sheet(f, 30, 26, .6) as p:                                                # the cloth falls
            d = 1100 * k * k
            p.line([(-1100, 46 - d * .1), (1100, 46 - d * .1)], '#8a5536', 14) if k < .1 else None
            strata(p, -1100, 1100, [v - d + 40 * math.sin(f.t * 9) * k for v in (40, -70, -160, -240, -320, -410)], ('#e8b06a', '#d99a56', '#e6b878', '#cf8a4a', '#dfa766', '#c67f43'), wave=14 + 50 * k)
    lamps(f, '#d2d0d4', [(960, 300, 1100, '#eef8ff', .3)])
    sign(f, 'LOOSE DIRT + SEA WATER', *f.px(0, -250), 78, cl((u - 1.1) * 3), '#cfeef0', '#12404a')


def shafts(f, i):
    """Hundreds of steel tubes go down through the mud until they find rock."""
    u = f.since(i)
    k = ss((u - .2) / 2.6)
    f.view(7 * u, mix(20, -60, k), mix(1.12, 1., k) * (1 + .010 * u))
    back(f, (0, '#f0b27a'), (.4, CREAM), (1, CREAM))
    bridge(f, -560, 150, 380, '#d99a7a')
    swell(f, 150, 7, 170, '#2f8392', 1.1, 0, 8)
    with sheet(f, 16) as p:
        strata(p, -1100, 1100, (190, 20, -140), ('#7a5f4c', '#66564a', '#524f47'), wave=20)
    with sheet(f, 12) as p:
        strata(p, -1100, 1100, (-300, -400), ('#e0a862', '#cf8f4c'), wave=26, seed=4)
    with sheet(f, 12, 9) as p:
        for n in range(23):
            x = -968 + 88 * n
            v = ss((u - .15 - .055 * ((n * 7) % 23)) / 1.5)
            y = mix(200, -330 + 20 * math.sin(n), v)
            p.box(x - 17, y, x + 17, 232, p.shade(x - 17, 0, x + 17, 0, [(0, '#f1ece6'), (.5, '#b9afa6'), (1, '#6d6470')]))
            p.box(x - 20, 214, x + 20, 236, '#6d6470')
            if 0 < v < 1:
                for q in (-1, 1):
                    p.disc(x + q * 24, 236 + 14 * math.sin(f.t * 20 + n), 7, '#a5835f')
    with sheet(f, 14) as p:                                                            # one is cut open: a man inspects the rock
        x = 0
        p.box(x - 74, -350, x + 74, 300, '#8f857f')
        p.box(x - 60, -336, x + 60, 300, '#2c2233')
        y = mix(260, -330, ss((u - .5) / 2.1))
        p.line([(x, 600), (x, y + 150)], BUTTER, 4)
        p.box(x - 44, y, x + 44, y + 12, '#c98a4a')
        for e in (-1, 1):
            p.line([(x + e * 42, y + 8), (x, y + 156)], BUTTER, 3)
        person(p, x, y + 10, 112, 1, AMBER, '#2b3a66', helmet=CREAM, arms=((30, 60), (-98, -104)))
        p.lamp(x + 20, y + 90, 110, (1, .85, .5), .55)
    lamps(f, '#dacfcf', [(960, 250, 1100, '#fff3d6', .3)])
    v = ss((u - 1.5) / .8)
    if v > 0:
        with sheet(f, 8) as p:
            p.line([(480, 155), (480, mix(155, -300, v))], GOLD, 9)
            p.poly([(456, mix(155, -300, v) + 34), (504, mix(155, -300, v) + 34), (480, mix(155, -300, v) - 8)], GOLD)
    sign(f, '70+ FEET', *f.px(700, -60), 82, cl((u - 2.0) * 3), GOLD, WINE, 'BELOW THE SEA')


def died(f, i):
    """An empty chair, a hat, rain on the window."""
    u = f.since(i)
    cam(f, (0, 0, 1.), (60, -40, 1.16), u, 4.4)
    back(f, (0, '#1d2b3f'), (1, '#33475c'))
    with sheet(f, 12) as p:                                                            # window
        p.box(-760, -130, -180, 470, '#22303f')
        p.box(-730, -100, -210, 440, '#8fa6bb')
    with sheet(f, 6) as p:
        for n in range(6):
            p.box(-730 + 90 * n, -100, -660 + 90 * n, -10 + 50 * ((n * 5) % 4), '#6b829a')
        r = np.random.default_rng(3)
        for a, b, c_ in r.random((26, 3)):
            y = 440 - ((b * 540 + f.t * (40 + 60 * c_)) % 540)
            p.line([(mix(-725, -215, a), y), (mix(-725, -215, a) + 2, max(-98, y - 26 - 30 * c_))], '#dfeaf4', 4, .8)
    with sheet(f, 8) as p:
        for a in (-474, ):
            p.box(a - 8, -100, a + 8, 440, '#22303f')
        p.box(-730, 166, -210, 182, '#22303f')
        for e in (-1, 1):                                                              # curtains
            x = -470 + e * 330
            p.poly(curve([(x - 70, 500), (x + 70, 500), (x + 50, 100), (x + 74, -180), (x - 74, -180), (x - 50, 100)], 6), '#4a2f45')
    floor(f, -250, '#2b2335', 8)
    with sheet(f, 22, 20) as p:                                                        # chair and desk
        p.poly(curve([(300, -60), (290, 190), (330, 250), (470, 250), (510, 190), (500, -60)], 6), '#6e2f3c')
        for n in range(3):
            p.disc(340 + 60 * n, 130, 7, GOLD)
    with sheet(f, 20, 20) as p:
        p.box(90, -100, 820, -66, '#8a5536')
        p.box(120, -360, 790, -100, '#5c3528')
        p.box(160, -66, 330, -58, SNOW)
        p.box(168, -58, 322, -51, CREAM)
    with sheet(f, 12) as p:                                                            # his hat
        p.disc(600, -58, 104, '#2f333d', squash=.16)
        p.poly(curve([(534, -58), (540, 20), (572, 46), (600, 34), (630, 46), (662, 20), (668, -58)], 6), '#3f444f')
        p.box(535, -56, 667, -34, PLUM)
    lamps(f, '#77809a', [('cone', 200, -60, *f.px(520, -60), 380, '#cfe0f4', .55), (*f.px(600, -20), 380, '#ffdca0', .35)], .1)


def cars(f, i):
    """Cut open: the front steps are a roof, and the cars drive in below."""
    u = f.since(i)
    cam(f, (-120, 10, 1.05), (70, -20, 1.0), u, 4)
    back(f, (0, '#5fb4e0'), (.5, '#cfe9ef'), (1, CREAM))
    cloud(f, 340, 170, 170, SNOW, 12, 2)
    with sheet(f, 14) as p:
        p.box(430, 250, 1200, 330, GRAN)
        p.box(430, 316, 1200, 330, mix_hex(GRAN, CREAM, .5))
    k = ss((u - 1.3) / 1.0)
    with sheet(f, 10) as p:                                                            # the dark room under the steps
        p.poly([(-760, -250), (1200, -250), (1200, 290), (430, 290)], '#3a2a4a')
        p.poly([(-500, -250), (1200, -250), (1200, 250), (480, 250)], '#553a63')
        for n in range(6):
            x = 40 + 200 * n
            y = min(230, -250 + (x + 760) * .46 - 50)
            p.disc(x, y, 14, BUTTER)
            p.lamp(x, y, 130, (1, .84, .5), .5)
    with sheet(f, 22, 18) as p:                                                        # the steps, cut through
        n = 22
        pts = []
        for q in range(n):
            x0, x1 = mix(-820, 440, q / n), mix(-820, 440, (q + 1) / n)
            y = mix(-250, 330, (q + 1) / n)
            pts += [(x0, y), (x1, y)]
        p.poly(pts + [(1200, 330), (1200, 290), (470, 290), (-720, -258), (-820, -250)], GRAN)
        for q in range(0, len(pts), 2):
            p.line([pts[q], pts[q + 1]], mix_hex(GRAN, CREAM, .6), 5)
    with sheet(f, 10) as p:
        for n in range(7):
            q = 3 + 2.7 * n
            x, y = mix(-820, 440, (q + .5) / 22), mix(-250, 330, (int(q) + 1) / 22)
            person(p, x, y, 92, 1, (CORAL, TEAL, VIOLET, AMBER, '#3a3f63')[n % 5], step=.5 * math.sin(f.t * 6 + n), arms=((-60, -40), (-110, -100)), dress=n % 3 == 1, long_hair=n % 3 == 1)
    floor(f, -250, '#4f4660', 8, '#74688a', False)
    with sheet(f, 14) as p:
        for n in range(4):
            x = 1250 - ((f.t - f.q[i][0]) * 260 + 330 * n + 200) % 1320
            if x > -90:
                car(p, x, -272 - 14 * (n % 2), 15, (CORAL, MINT, GOLD, SKYB)[n], -1, f.t)
    with sheet(f, 16) as p:                                                            # the entrance wall hides where they stop
        p.box(-215, -330, 20, -60, '#e6cdb8')
        p.box(-180, -330, -100, -130, '#553a63')
        p.box(-70, -330, -10, -130, '#553a63')
        p.box(-230, -66, 34, -46, GOLD)
    floor(f, -350, '#3a3350', 6, boards=False)
    lamps(f, '#dcd2dc', [(*f.px(500, -60), 620, '#ffd890', .4), (300, 200, 900, '#fff8e0', .25)])


def columns(f, i):
    """A row of columns stands up, and is wiped away again."""
    u = f.since(i)
    f.view(0, 0, 1)
    c = Cam((0, -560 + 30 * u, 120), (0, 300, 92), 52)
    back(f, (0, '#31204a'), (1, '#7a5488'))
    m = Model(c)
    for n in range(7):                                                                 # floor and ceiling strips to the back
        y0, y1 = -520 + 170 * n, -520 + 170 * (n + 1)
        m.add([(-620, y0, 0), (620, y0, 0), (620, y1, 0), (-620, y1, 0)], mix_hex('#8d7a9a', '#5b4a70', n / 7), bias=300)
        m.add([(-620, y0, 250), (620, y0, 250), (620, y1, 250), (-620, y1, 250)], mix_hex('#cf9f86', '#7a5a70', n / 7), bias=300)
        for e in (-1, 1):
            m.add([(e * 620, y0, 0), (e * 620, y1, 0), (e * 620, y1, 250), (e * 620, y0, 250)], mix_hex('#a77c86', '#5b4a70', n / 7), bias=300)
    m.add([(-620, 670, 0), (620, 670, 0), (620, 670, 250), (-620, 670, 250)], '#f7c98a', bias=400)
    with sheet(f, 0, dark=0, screen=True) as p:
        m.paint(p)
    gone = [cl((u - 2.05 - .10 * n) / .35) for n in range(6)]
    for q in range(5, -1, -1):                                                         # far rows first
        for x in (-330, -110, 110, 330):
            y = -360 + 190 * q
            v = grow(u, .15 + .10 * q, .45) * (1 - gone[q] ** 2)
            if v <= .02:
                continue
            m = Model(c)
            m.box(x - 24, y - 24, x + 24, y + 24, 0, 250 * min(1, v), mix_hex(CONC, SNOW, .3))
            with sheet(f, 9, screen=True) as p:
                m.paint(p)
    with sheet(f, 12, screen=True) as p:
        for n in range(3):
            y = 560 - ((f.t * 260 + 380 * n) % 1000)
            a, b = c((-200 + 400 * (n % 2), y, 0))
            k = c.scale((0, y, 0))
            p.box(a - 34 * k, b - 46 * k, a + 34 * k, b - 6 * k, (CORAL, MINT, GOLD)[n], r=9 * k)
            p.box(a - 26 * k, b - 66 * k, a + 26 * k, b - 42 * k, NAVY, r=8 * k)
            for e in (-1, 1):
                p.disc(a + e * 24 * k, b - 25 * k, 6 * k, BUTTER)
                p.box(a + e * 26 * k - 6 * k, b - 9 * k, a + e * 26 * k + 6 * k, b, PLUM)
    lamps(f, '#bca9c6', [(960, 470, 560, '#ffe2a8', .6)], .1)
    sign(f, 'GONE', 960, 250, 130, cl((u - 2.5) * 3), GOLD, WINE, turn=-4)


def table(f, tone='#c98a4a', y=-250):
    with sheet(f, 16) as p:
        p.box(-1200, -900, 1200, y, p.shade(0, y, 0, -520, [(0, tone), (1, mix_hex(tone, PLUM, .45))]))
        p.box(-1200, y - 12, 1200, y, mix_hex(tone, SNOW, .35))


def stacks(p, tones=(VELVET, TEAL)):
    """Two piles of books, the piers of the little bridge."""
    for e, t in zip((-1, 1), tones):
        for n in range(4):
            w = 128 - 9 * ((n * 5) % 3)
            p.box(e * 430 - w, -250 + 56 * n, e * 430 + w, -250 + 56 * n + 50, mix_hex(t, (PLUM, SNOW, AMBER, PLUM)[n], .18), r=6)
            p.box(e * 430 - w + 14, -250 + 56 * n + 10, e * 430 + w - (0 if e < 0 else 14), -250 + 56 * n + 40, CREAM) if n % 2 else None


def flat(f, i):
    """A flat sheet between two piles of books: the toy car goes through."""
    u = f.since(i)
    cam(f, (0, -40, 1.1), (0, -20, 1.2), u, 3)
    back(f, (0, '#0f5f6e'), (1, '#58b5a8'))
    table(f)
    with sheet(f, 16) as p:
        stacks(p)
    d = 210 * ss((u - 1.25) / .35)
    wob = 14 * math.sin(f.t * 15) * math.exp(-3 * max(0, u - 1.6)) * (u > 1.6)
    drop = cl((u - .55) / .6)
    with sheet(f, 14) as p:
        pts = [(x, -22 - (d + wob) * (1 - (x / 420) ** 2) * (abs(x) < 420)) for x in np.linspace(-520, 520, 40)]
        p.poly(pts + [(x, y - 7) for x, y in pts[::-1]], SNOW)
        p.line(pts, GREY, 3)
    with sheet(f, 14) as p:
        y = mix(300, -14, drop * drop) if u < 1.25 else -14 - d
        car(p, 0, y, 13, CORAL, 1)
    if u < 1.0:
        with sheet(f, 18) as p:
            hand(p, 110, mix(330, 40, drop) + 60, .9, 168, '#33406b', pose='grip', flip=1)
    lamps(f, '#c3cccb', [(960, 380, 900, '#fff3d4', .5)])
    sign(f, 'FLAT', *f.px(0, 240), 120, cl((u - 1.5) * 3), CREAM, WINE)


def fold(f, i):
    """The same sheet, pleated. Now it carries three cars."""
    u = f.since(i)
    cam(f, (0, -30, 1.3), (0, -20, 1.2), u, 2.4)
    back(f, (0, '#a8433f'), (1, '#f2a26a'))
    table(f, '#8a5536')
    with sheet(f, 16) as p:
        stacks(p, (NAVY, VIOLET))
    k = ss(u / .55)
    with sheet(f, 18) as p:
        n = 20
        pts = [(mix(-520, 520, q / n), -18 + (52 * k if q % 2 else 0)) for q in range(n + 1)]
        for q in range(n):
            (a, b), (c_, d) = pts[q], pts[q + 1]
            p.poly([(a, b), (c_, d), (c_ + 26, d + 34), (a + 26, b + 34)], mix_hex(SNOW, LILAC, .55 if q % 2 else .05))
            p.line([(a, b), (c_, d)], GREY, 6)
    for n, (x, t0) in enumerate(((-210, .30), (30, .50), (260, .70))):
        v = cl((u - t0) / .25)
        if v > 0:
            with sheet(f, 14) as p:
                car(p, x, mix(400, 74, v * v), 12, (CORAL, MINT, GOLD)[n], 1)
    f.shake(6 * math.exp(-6 * (u - .95)) * (u > .95))
    lamps(f, '#cdbfc2', [(960, 380, 900, '#fff3d4', .5)])
    sign(f, 'FOLDED', *f.px(0, 290), 120, cl((u - .5) * 3), GOLD, WINE)


def beams(f, i):
    """The real thing, seen from the driveway: a folded ceiling from wall to wall, and nothing below it."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#1b2a4f'), (1, '#4f6fa0'))
    x0 = 10 - 4.5 * u
    c = Cam((x0, -74, 6.2), (x0 * .3, 90, 13.5), 62)
    with sheet(f, 0, dark=0, screen=True) as p:
        q = c.poly([(-130, -72, 0), (130, -72, 0), (130, 90, 0), (-130, 90, 0)])
        p.poly(q, p.shade(0, c((0, 90, 0))[1], 0, H, [(0, '#a891ac'), (1, '#4c4264')]))
        p.poly(c.poly([(-130, 90, 0), (130, 90, 0), (130, 90, 17), (-130, 90, 17)]), '#f7dba0')
        for n in range(11):                                                            # daylight between the far piers
            a = -125 + 25 * n
            p.poly(c.poly([(a, 90, 0), (a + 4, 90, 0), (a + 4, 90, 17), (a, 90, 17)]), '#a98a98')
        for n in range(8):
            a = -60 + 22 * n
            p.poly(c.poly([(-2, a, 0), (2, a, 0), (2, a + 11, 0), (-2, a + 11, 0)]), CREAM, .75)
    k = ss((u - .2) / 1.5)
    w, n = 8., 33
    with sheet(f, 14, screen=True) as p:                                               # the pleats run out from the far wall towards us
        near = mix(88, -71, k)
        for q in range(n):
            a = -130 + w * q
            for s_, tone in ((0, '#fbeedd'), (1, '#7c6880')):
                xa, xb = a + s_ * w / 2, a + (s_ + 1) * w / 2
                za, zb = (17, 17.5) if s_ == 0 else (17.5, 17)
                far, close = mix_hex(tone, '#7b6a92', .35), mix_hex(tone, '#4b3f66', .30)
                pts = c.poly([(xa, 90, za), (xb, 90, zb), (xb, near, zb), (xa, near, za)])
                if len(pts) > 2:
                    y1 = c(((xa + xb) / 2, 90, 20))[1]
                    p.poly(pts, p.shade(0, y1, 0, -200, [(0, far), (.45, tone), (1, close)]), edge=close, ew=.8)
        for q in range(n):                                                             # the folded edge over the far wall
            a = -130 + w * q
            p.poly(c.poly([(a, 89, 17), (a + w, 89, 17), (a + w / 2, 89, 12.6)]), '#8a7590')
    with sheet(f, 10, screen=True) as p:
        t = f.t - f.q[i][0]
        for m, (x, y, tone) in enumerate(((-16, 74 - 11 * t, MINT), (15, 8 + 9 * t, CORAL), (-15, 30 - 9 * t, GOLD))):
            a, b = c((x, y, 0))
            s = c.scale((x, y, 0))
            p.box(a - 3.2 * s, b - 3.1 * s, a + 3.2 * s, b - .7 * s, tone, r=.7 * s)
            p.box(a - 2.5 * s, b - 4.9 * s, a + 2.5 * s, b - 2.9 * s, NAVY, r=.6 * s)
            for e in (-1, 1):
                p.disc(a + e * 2.4 * s, b - 2.1 * s, .5 * s, BUTTER if m != 1 else VELVET)
                p.box(a + e * 2.5 * s - .5 * s, b - .9 * s, a + e * 2.5 * s + .5 * s, b, PLUM)
        for x, y, tone in ((-33, 62, TEAL), (-36, 64, VELVET), (34, 52, '#3a3f63'), (-27, -18, AMBER), (29, -6, VIOLET), (32, -5, CORAL)):
            a, b = c((x, y, 0))
            s = c.scale((x, y, 0)) * 5.8
            with p.at(a, b, 180, 1, sx=-1):
                person(p, 0, 0, s, 1 if x < 0 else -1, tone, arms=((70, 95), (-98, -104)))
    lamps(f, '#cbc2d2', [(960, 560, 620, '#ffe3ae', .5)], .1)
    sign(f, '160 FEET, NO COLUMNS', 960, 470, 74, cl((u - 2.3) * 3), GOLD, WINE)
    sign(f, 'OVE ARUP, ENGINEER', 960, 110, 60, cl((u - .6) * 3) * (1 - ss((u - 2.2) / .3)), CREAM, WINE)


def robeson(f, i):
    """He sings, they sit on the bare concrete and eat their sandwiches."""
    u = f.since(i)
    cam(f, (120, 10, 1.12), (-40, 0, 1.0), u, 4)
    back(f, (0, '#4fa3d4'), (.5, '#bfe2ea'), (1, '#fbe9c6'))
    bridge(f, 560, 30, 430, '#9cc3cf')
    with sheet(f, 12) as p:                                                            # bars and forms
        for n in range(16):
            x = -960 + 130 * n
            p.line([(x, -120), (x, 130 + 60 * (n % 3))], '#a8553a', 7)
            p.line([(x + 26, -120), (x + 26, 100 + 50 * ((n + 1) % 3))], '#a8553a', 7)
        p.box(-1000, -200, 1000, -90, CONC)
    with sheet(f, 16) as p:
        for q in range(3):                                                             # three tiers of men at lunch
            y = -250 + 92 * q
            p.box(60 + 90 * q, -420, 1100, y, mix_hex(CONC, PLUM, .10 + .10 * (2 - q)))
    r = np.random.default_rng(4)
    for q in (2, 1, 0):
        with sheet(f, 9) as p:
            y = -250 + 92 * q
            for n in range(6 - q):
                x = 190 + 90 * q + 150 * n
                tone = (AMBER, CORAL, TEAL, '#3a5f8c', CREAM, VELVET)[(n + 2 * q) % 6]
                nod = 3 * math.sin(f.t * 1.9 + n + q)
                person(p, x, y - 62 + 0 * nod, 190, -1, tone, '#2b3a66', helmet=(CREAM, GOLD, SNOW)[(n + q) % 3], sit=True, lean=nod * .7, arms=((-20, 70) if (n + q) % 3 == 0 else (-50, 10), (-70, -20)))
                if (n + q) % 3 == 0:
                    p.box(x - 78, y + 64, x - 50, y + 84, '#e6bd7c', r=5)
    with sheet(f, 20, 18) as p:                                                        # the singer
        x = -520
        sw = 2.2 * math.sin(f.t * 1.5)
        person(p, x, -330, 560, 1, '#33303f', '#26232f', skin='#7a4a33', hair='#1c1418', lean=sw, arms=((10 + 8 * math.sin(f.t * 1.5), 42), (-84, -70)))
        p.line([(x + 190, -330), (x + 190, 120)], PLUM, 9)
        p.disc(x + 186, 132, 19, PLUM)
        p.box(x + 140, -338, x + 240, -322, PLUM, r=6)
    with sheet(f, 10) as p:                                                            # the song as ribbons
        for n in range(4):
            v = (f.t * .36 + n * .25) % 1
            pts = [(-300 + 1100 * v * q + 60 * q, 200 + 60 * n * .6 + 110 * v * math.sin(3 * q + n) + 40 * math.sin(8 * q - f.t * 4 + n)) for q in np.linspace(0, 1, 30)]
            p.line(pts, (GOLD, CORAL, BUTTER, ROSE)[n], 11 * (1 - .5 * v), math.sin(math.pi * v))
    floor(f, -330, '#8f857f', 8, boards=False)
    lamps(f, '#dcd3d3', [(*f.px(-520, 60), 620, '#fff0c6', .4)])
    sign(f, 'PAUL ROBESON', 470, 120, 76, cl((u - 1.0) * 3), CREAM, WINE, 'SINGER, UNITED STATES')


def first(f, i):
    """From above: the smallest concert hall in the world, open on every side."""
    u = f.since(i)
    f.view(0, 0, 1)
    k = ss(u / 3.6)
    back(f, (0, LAGOON), (1, TEAL))
    c = orbit(mix(-30, -12, k), mix(30, 42, k), mix(520, 900, k), (mix(-60, -40, k), 0, 40), 36)
    water(f, c, '#137283', '#8fd6c4')
    m = Model(c)
    podium(m, '#c9b3a2', z=DECK)
    with sheet(f, 14, screen=True) as p:
        m.paint(p)
    m = Model(c)
    r = np.random.default_rng(12)
    for n in range(20):
        a, b = r.random(2)
        x, y = mix(-120, 170, a), (-1 if b > .5 else 1) * mix(120, 165, r.random())
        m.box(x - 7, y - 7, x + 7, y + 7, DECK, DECK + 24, CONC)
    for x, y, w, h in ((-250, -120, 46, 24), (110, 20, 30, 30), (-20, 130, 60, 16)):
        m.box(x, y, x + w, y + h, DECK, DECK + 16, '#c98a4a')
    with sheet(f, 8, screen=True) as p:
        m.paint(p)
    with sheet(f, 6, screen=True) as p:                                                # people as little paper pegs around one
        def peg(x, y, tone, hat=None, s_=1.):
            a, b = c((x, y, DECK))
            s = c.scale((x, y, DECK)) * 1.35 * s_
            p.box(a - 1.5 * s, b - 5.0 * s, a + 1.5 * s, b, tone, r=1.2 * s)
            p.disc(a, b - 6.2 * s, 1.55 * s, SKIN if s_ == 1 else '#7a4a33')
            if hat:
                p.disc(a, b - 7.0 * s, 1.75 * s, hat, squash=.7)
        rows = sorted([(-60 + d * math.cos(a), d * math.sin(a), n) for n, (d, a) in enumerate((rr, an) for rr in (48, 64, 80, 96) for an in np.linspace(-2.2, 2.2, 15))], key=lambda q: -np.hypot(q[0] - c.e[0], q[1] - c.e[1]))
        for x, y, n in rows:
            peg(x, y, (AMBER, CORAL, TEAL, '#3a5f8c', VELVET)[n % 5], (CREAM, GOLD)[n % 2])
        peg(-60, 0, '#2c2836', s_=1.5)
    a, b = c((-60, 0, DECK))
    with sheet(f, 8, dark=.3, screen=True) as p:
        for n in range(3):
            v = (f.t * .45 + n / 3) % 1
            p.disc(a, b, c.scale((-60, 0, DECK)) * (14 + 150 * v), None, 1 - v, edge=GOLD, ew=5, squash=.55)
    lamps(f, '#c9cfd6', [(a, b, 620, '#fff0c6', .5)])


SHOTS = [('cahill', cahill), ('courage', courage), ('lottery', lottery), ('rain', rain), ('rock', rock), ('mud', mud), ('shafts', shafts), ('died', died), ('cars', cars),
         ('columns', columns), ('flat', flat), ('fold', fold), ('beams', beams), ('robeson', robeson), ('first', first)]
