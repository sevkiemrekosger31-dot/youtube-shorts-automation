"""Rush hour, and number 218."""
from .props import *


def harbor_back(f, sky=((0, '#f2865e'), (.30, '#f9b87a'), (.52, BUTTER), (1, CREAM)), far='#c98a8a', sun=(430, 230, 92), br=(-560, 60, 330), seed=2):
    back(f, *sky)
    if sun:
        with sheet(f, 8, dark=.25) as p:
            p.disc(sun[0], sun[1], sun[2], SNOW)
    if br:
        bridge(f, *br, mix_hex(far, VIOLET, .25))
    skyline(f, 70, far, seed, (30, 120), (40, 90), 120, 1000)


def site_row(f, xs, y0, y1, k=1., w=46, slab=True, lift=12, tone=CONC):
    """The unfinished base: a slab on columns, seen from the side."""
    with sheet(f, lift) as p:
        p.box(-760, y0 - 60, 800, y0, mix_hex(GRAN, PLUM, .2))
        for n, x in enumerate(xs):
            column(p, x, y0, y1, w, tone)
        if slab:
            p.box(-800, y1, 830, y1 + 34, GRAN)
            p.box(-800, y1 + 26, 830, y1 + 34, mix_hex(GRAN, CREAM, .5))


def traffic(f, y, s, speed, n=7, seed=1, lift=12, gap=250, face=1, jam=True):
    """A queue of cars that crawls and bumps along."""
    r = np.random.default_rng(seed)
    tones = (CORAL, MINT, AMBER, SKYB, CREAM, VELVET, LAGOON, ROSE)
    span = n * gap
    with sheet(f, lift) as p:
        for k in range(n):
            go = f.t * speed + 14 * math.sin(f.t * 2.2 + k) * jam
            x = (k * gap + go * face) % span - span / 2
            car(p, x, y + 1.5 * abs(math.sin(f.t * 17 + 2 * k)), s * (1 + .06 * r.random()), tones[int(r.random() * 8)], face, f.t, van=r.random() > .78)


def honks(f, pts, tone=GOLD):
    """Sound as paper arcs."""
    with sheet(f, 8, dark=.3) as p:
        for n, (x, y, s, face) in enumerate(pts):
            v = (f.t * 1.5 + n * .37) % 1
            for q in range(3):
                e = v - .16 * q
                if 0 < e < .8:
                    rr = s * (.4 + 1.5 * e)
                    p.line([(x + face * rr * math.cos(a), y + rr * math.sin(a)) for a in np.linspace(-.6, .9, 10)], tone, s * .13 * (1 - e), 1 - e)


def hook(f, i):
    u = f.since(i)
    v = u + .30                                                                       # it has already gone off in the first picture
    f.view(0, 20, 1.04 - .02 * ss(u / 3))
    f.shake(13 * math.exp(-2.2 * v) + 8 * math.exp(-3 * max(0, u - 1.35)) * (u > 1.35))
    harbor_back(f)
    swell(f, -20, 9, 190, LAGOON, 1.1, 0, 10)
    xs = [-700 + 118 * n for n in range(13)]
    hit = {3: 0., 8: 1.35, 6: 2.3}
    with sheet(f, 14) as p:                                                           # the sails are only scenery on cords
        sw = 9 * math.sin(f.t * 5) * math.exp(-.5 * v)
        for a in (-420, -60, 260, 520):
            cord(p, a + sw, 200)
        with p.at(sw, 46 + 5 * math.sin(f.t * 9) * math.exp(-v), .8 * math.sin(f.t * 6) * math.exp(-.6 * v)):
            flat_sails(p, -690, 0, 1400, podium_=False, shade='#e3b8b0')
    blast(f, 150, -60, 330, v, 4)
    site_row(f, [x for n, x in enumerate(xs) if n not in hit or v - .30 < hit[n] - .05], -230, 6)
    for n, t0 in hit.items():
        blast(f, xs[n], -150, (250, 290, 220)[list(hit).index(n)], v - t0 if t0 else v, 7 + n)
        scraps(f, *f.px(xs[n], -120), f.q[i][0] + t0 - (0 if t0 else .30), 46, 1150, (CONC, CONC2, GRAN, '#f2602f', GOLD), 24, 2.4, 3 + n, 1300)
    floor(f, -300, '#4f4660', 12, '#6a5d78', False)
    traffic(f, -345, 17, 95, 8, 5, 14, 330)
    lamps(f, '#d9c3cf', [(*f.px(-340, -120), 900, '#ff9a52', .75 * math.exp(-.8 * v)), (*f.px(250, -120), 800, '#ffb060', .7 * math.exp(-1.2 * max(0, u - 1.35)) * (u > 1.35)), (400, 330, 1100, '#fff0c0', .35)], .35)


def noise(f, i):
    """Down in the street, the traffic is the cover."""
    u = f.since(i)
    cam(f, (-40, 0, 1.), (40, -10, 1.07), u, 4)
    back(f, (0, '#f4a06c'), (.5, BUTTER), (1, CREAM))
    skyline(f, 150, '#d48f84', 5, (80, 330), (90, 170), -1000, 1000, 8)
    blast(f, 330, 40, 130, (u - 1.9) if u > 1.9 else -1, 9)
    with sheet(f, 10) as p:
        p.box(140, -60, 560, 20, GRAN)
        for n in range(6):
            column(p, 170 + 70 * n, -60, 0, 22, CONC)
    skyline(f, 10, '#a8607a', 8, (150, 420), (150, 260), -1100, -120, 12)
    skyline(f, 10, '#a8607a', 9, (100, 320), (150, 240), 640, 1200, 12)
    with sheet(f, 14) as p:
        p.box(-330, -260, -312, 250, PLUM)
    m = 12 + u * 1.2
    clockface(f, -321, 285, 96, 8, m, lift=14)
    floor(f, -130, '#5a4d68', 8, '#77688a', False)
    traffic(f, -190, 21, 30, 6, 3, 12, 420, -1)
    traffic(f, -345, 31, 46, 6, 11, 16, 590)
    honks(f, [(-250, -90, 90, 1), (430, -240, 130, 1), (-700, -230, 120, 1), (120, -120, 80, -1)])
    lamps(f, '#e6cfc6', [(*f.px(330, 60), 620, '#ffb060', .7 * math.exp(-1.1 * max(0, u - 1.9)) * (u > 1.9)), (300, 200, 1100, '#fff2c8', .3)], .25)


def ferry_hit(f, i):
    """A piece of the Opera House crosses the harbour and arrives."""
    u = f.since(i)
    t0 = 1.18
    cam(f, (-90, 40, 1.0), (60, -30, 1.22), u, 2.2)
    if u > t0:
        f.shake(22 * math.exp(-4 * (u - t0)))
    back(f, (0, '#4fa3c4'), (.45, MINT), (.62, CREAM), (1, CREAM))
    bridge(f, 380, 40, 420, '#8fb4b8')
    with sheet(f, 10) as p:
        p.box(-1000, -10, -380, 60, GRAN)
        for n in range(6):
            column(p, -950 + 104 * n, -40, 30, 26)
    blast(f, -760, 40, 210, u + .5, 3)
    swell(f, -30, 10, 210, LAGOON, 1.0, 1)
    hit = cl((u - t0) / .25) * math.exp(-1.6 * max(0, u - t0 - .2))
    with sheet(f, 16) as p:
        ferry(p, 210, -120 + 8 * math.sin(f.t * 2) - 30 * hit, 5.0, f.t * (1 + 3 * (u > t0)), -1, 3 * math.sin(f.t * 1.7) - 9 * hit)
    if u < t0:
        q = cl(u / t0)
        x, y = mix(-700, 330, q), mix(60, 92, q) + 1250 * q * (1 - q) * .42
        with sheet(f, 22) as p:
            chunk(p, x, y, 84, -420 * q)
    else:
        with sheet(f, 12) as p:
            chunk(p, 330, 78 - 30 * hit, 84, -420 - 9 * (1 - hit))
        scraps(f, *f.px(330, 90), f.q[i][0] + t0, 44, 950, ('#f3dfae', CREAM, '#1f6b4a', GOLD), 20, 2.2, 8, 1400)
    swell(f, -190, 14, 260, TEAL, 1.5, 2, 16)
    for k, (x, s) in enumerate(((-330, 1.), (720, .8))):
        v = cl((u - t0 - .05) / 1.1)
        if 0 < v < 1:
            with sheet(f, 10) as p:
                for n in range(9):
                    a = mix(-.5, .5, n / 8)
                    h = 210 * s * math.sin(math.pi * v) * (1 - 1.1 * abs(a))
                    p.poly([(x + a * 300 * s - 20, -260), (x + a * 420 * s, -260 + h), (x + a * 300 * s + 20, -260)], SNOW)
    swell(f, -330, 16, 330, '#0b4a5a', 1.9, 4, 18)
    lamps(f, '#e9dcd8', [(*f.px(-760, 60), 620, '#ffae5e', .6 * math.exp(-u)), (1300, 200, 1000, '#fff6d8', .3)], .2)


def roofless(f, i):
    """The sails were only scenery: the cords pull them up, and a bare base is left."""
    u = f.since(i)
    back(f, (0, '#3b6ea8'), (.3, SKYB), (.55, '#f5d9b8'), (1, CREAM))
    c = orbit(28 - 5 * u, 24, mix(1000, 860, ss(u / 3)), (-50, 5, 30 + 20 * ss(u / 2)), 36)
    water(f, c, LAGOON, '#bfe3d4')
    m = Model(c)
    podium(m, '#c79a86')
    with sheet(f, 12, screen=True) as p:
        m.paint(p)
    m = Model(c)                                                                       # column stumps and holes where the halls should be
    for h in ('major', 'minor'):
        for a in range(-130, 190, 46):
            for s in (-1, 1):
                x, y, _ = put(np.array((a, s * 66., 0.)), h)
                m.box(x - 9, y - 9, x + 9, y + 9, DECK, DECK + 26, CONC)
    with sheet(f, 8, screen=True) as p:
        m.paint(p)
    v = ss((u - 1.15) / 1.5)
    if v < 1:
        up = 560 * v ** 1.6
        for h in ('minor', 'major', 'rest'):
            m = Model(c)
            for n in range(4 if h != 'rest' else 2):
                for s in (-1, 1):
                    m.half(h, n, s, shift=(0, 0, up), a=.93)
            with sheet(f, 26 + 30 * v, screen=True) as p:
                for q in ((-60, 40), (60, -40), (150, 0)):
                    w = put(np.array((q[0], q[1], 120.)), h) + (0, 0, up)
                    a, b = c(w), c(w + (0, 0, 900))
                    p.line([a, b], BUTTER, 4, .9)
                m.paint(p)
    lamps(f, '#dccfe0', [(1100, 420, 1000, '#fff0cc', .45)])
    sign(f, '1959', 250, 205, 92, cl((u - .1) * 3), WINE, GOLD, turn=-4)
    sign(f, '1963', 560, 205, 92, cl((u - .9) * 3), GOLD, WINE, turn=3)


def nobody(f, i):
    """Where the roof should be, a question mark comes down from the loft."""
    u = f.since(i)
    cam(f, (0, 20, 1.08), (0, 0, 1.), u, 3)
    back(f, (0, '#231238'), (.55, '#5b2a5e'), (1, '#8d3f63'))
    y = mix(700, 60, grow(u, .15, .9))
    tilt = 5 * math.sin(f.t * 1.6)
    with sheet(f, 34, 30, .6) as p:
        for e in (-70, 90):
            p.line([(e, y + 250), (e, 900)], BUTTER, 5)
        with p.at(0, y, tilt):
            pts = curve([(-190, 150), (-150, 285), (10, 345), (180, 270), (205, 110), (95, -10), (48, -80), (40, -150)], 10, False)
            p.line(pts, SNOW, 104)
            p.disc(38, -262, 62, SNOW)
            p.line(pts, '#d9c7e0', 5, .8)
    with sheet(f, 14) as p:
        p.box(-820, -300, 820, -210, GRAN)
        p.box(-820, -222, 820, -210, CREAM)
        for n in range(11):
            p.box(-780 + 146 * n, -285, -690 + 146 * n, -245, mix_hex(GRAN, PLUM, .6))
    with sheet(f, 12) as p:
        person(p, -420, -210, 170, 1, '#33406b', '#1e2546', hair='#2a1a20', arms=((20 + 6 * math.sin(f.t * 2), 75), (-98, -104)))
        person(p, 430, -210, 160, -1, '#7a5a3c', '#3a2c2a', hair='#9a928e', arms=((-60, 60), (-100, -60)))
        person(p, 560, -210, 158, -1, AMBER, '#3b3a55', helmet=CREAM, arms=((-98, -95), (-82, -76)))
        person(p, -570, -210, 158, 1, CORAL, '#3b3a55', helmet=GOLD, arms=((60, 110), (-98, -104)))
    floor(f, -300, '#3a1740', 12, boards=False)
    lamps(f, '#77649a', [('cone', 960, -60, 960, 820, 560, '#ffe9b0', .95), (*f.px(0, -220), 620, '#ffb37a', .3, .4)], .3)
    dust(f)


def twelve(f, i):
    """Twelve paper roofs on cords. One after the other, the cord is cut."""
    u = f.since(i)
    cam(f, (0, 10, 1.), (0, 0, 1.05), u, 3)
    back(f, (0, TEAL), (.6, LAGOON), (1, MINT))
    r = np.random.default_rng(4)
    left = 12 - sum(u > .95 + .17 * n for n in range(12))
    if not f.clean:
        letters(f, str(left), 960, 600, 560, (mix_hex(LAGOON, MINT, .55),), 2, lift=10)
    with sheet(f, 20, 22) as p:
        for n in range(12):
            col_, row_ = n % 6, n // 6
            x, y = -775 + 310 * col_, (205 if row_ == 0 else -130)
            t0 = .95 + .17 * n
            v = max(0, u - t0)
            fall = 1100 * v * v
            sw = 7 * math.sin(f.t * 2.4 + n)
            if y - fall < -760:
                continue
            p.line([(x, 900), (x + (0 if v else sw * .4), y + 120 + (0 if not v else 60 + 300 * min(1, v * 4)))], BUTTER, 3)
            with p.at(x + sw, y - fall, sw * .6 + 160 * v * (r.random() - .5)):
                tone = (SNOW, CREAM, '#f6e1c4')[n % 3]
                p.box(-112, -62, 112, -42, GRAN)
                kind = n % 6
                for q in range(3):
                    a, w, h = -96 + 62 * q, 74, (70, 118, 88)[q]
                    top = [(a, -42)] + [(a + w * (.5 - .5 * math.cos(math.pi * e)) + h * (.05 + .07 * kind) * math.sin(math.pi * e / 2), -42 + h * (math.sin(math.pi * e) ** (.5 + .22 * kind))) for e in np.linspace(.04, .96, 14)] + [(a + w, -42)]
                    p.poly(top, mix_hex(tone, LILAC, .10 * q))
            if 0 < v < .3:
                p.line([(x - 22, y + 200), (x + 22, y + 160)], CORAL, 8)
                p.line([(x - 22, y + 160), (x + 22, y + 200)], CORAL, 8)
    with sheet(f, 16) as p:                                                            # the heap on the floor
        for n in range(26):
            a, b, c_ = r.random(3)
            v = cl((u - 1.3 - .07 * n) / .25)
            if v > 0:
                x = -880 + 1760 * a
                e = 1 + 1.3 * (1 - abs(a - .5) * 2)
                p.poly(curve([(x - 90 * e, -330 + 40 * b), (x - 30, -330 + 110 * e * (b * .5 + .5) * v), (x + 40, -330 + 90 * e * v), (x + 90 * e, -320 + 40 * b), (x + 20, -345)], 2), (SNOW, CREAM, '#f6e1c4', '#d9c7e0')[n % 4])
    floor(f, -345, '#0b4a5a', 10, boards=False)
    lamps(f, '#b9c8cc', [(960, 300, 1100, '#fff4d6', .5)])


def price(f, i):
    """Seven coins against a hundred and two."""
    u = f.since(i)
    k = ss((u - 1.7) / 1.5)
    f.view(6 * u, mix(0, 250, k), mix(1.06, .60, k) * (1 + .012 * u))
    back(f, (0, INDIGO), (.5, VIOLET), (1, '#c65b86'))
    def pile(p, x, n, w, hh, seed):
        r = np.random.default_rng(seed)
        for q in range(n):
            e = 8 * (r.random() - .5)
            y = -300 + q * hh
            p.box(x - w + e, y, x + w + e, y + hh * .86, GOLD if q % 2 else AMBER, r=hh * .4)
            p.box(x - w + e + 8, y + hh * .5, x + w + e - 8, y + hh * .62, BUTTER, .8)
    floor(f, -300, WINE, 8)
    with sheet(f, 18, 18) as p:
        n = int(7 * cl((u - .15) / .8))
        pile(p, -560, n, 130, 17, 2)
    with sheet(f, 18, 18) as p:
        n = int(102 * ss((u - 1.5) / 1.7))
        pile(p, 620, n, 130, 11.6, 3)
        if n:
            person(p, 860, -300, 150, -1, '#7a5a3c', arms=((80, 95), (70, 100)), lean=-6)
    with sheet(f, 12) as p:
        person(p, -330, -300, 150, -1, '#33406b', arms=((-60, 10), (-98, -104)))
    lamps(f, '#a48fc0', [(560, 620, 620, '#fff0c0', .5), (1330, 520, 900, '#ffd68a', .75)], .3)
    x, y = f.px(-560, -20)
    sign(f, '$7 MILLION', x, y, 76, cl((u - .7) * 3), CREAM, WINE)
    letters(f, '$102 MILLION', 640, 330, 148, (GOLD, BUTTER), (u - 2.2) * 1.3, step=.03)
    sign(f, 'AUSTRALIAN DOLLARS', 640, 410, 40, cl((u - 2.9) * 3), WINE, CREAM)


def man(f, i):
    """The architect at his table, and the light goes out on him."""
    u = f.since(i)
    cam(f, (60, -40, 1.25), (120, -20, 1.0), u, 4)
    back(f, (0, '#120820'), (1, '#3b1640'))
    k = cl(u / 2.0)
    easel_sheet(f, 330, 110, 820, 470, -2, SNOW, 26)
    with sheet(f, 0, dark=0, rim=0) as p:
        with p.at(330, 110, -2):
            sketch(p, -330, -150, 660, 330, k, '#3a2b52', 8)
    with sheet(f, 18) as p:                                                            # from behind, half in the dark
        x, y, h = -270, -560, 900
        p.poly(curve([(x - 235, y - 60), (x - 225, y + 360), (x - 150, y + 495), (x - 50, y + 540), (x + 60, y + 535), (x + 160, y + 480), (x + 220, y + 350), (x + 235, y - 60)], 8, False), '#2f3a66')
        p.poly(curve([(x - 60, y + 505), (x - 55, y + 590), (x + 55, y + 590), (x + 62, y + 505)], 5), mix_hex(SKIN, EARTH, .2))
        p.disc(x, y + 665, 98, SKIN, squash=1.12)
        p.poly(curve([(x - 104, y + 620), (x - 112, y + 710), (x - 50, y + 790), (x + 55, y + 788), (x + 112, y + 705), (x + 102, y + 625), (x + 60, y + 590), (x - 55, y + 590)], 8), '#33202a')
        for e in (-1, 1):
            p.disc(x + e * 104, y + 660, 18, SKIN, squash=1.5)
    hx = 330 - 330 + 660 * (.1 + .8 * k)
    hy = 110 - 150 + 330 * (.35 + .35 * math.sin(k * 19))
    with sheet(f, 16) as p:
        p.line([(-120, -130), (60, -260), (hx - 60, hy - 70)], '#2f3a66', 92)
        p.disc(hx - 34, hy - 44, 42, SKIN)
        p.line([(hx - 52, hy - 74), (hx, hy)], GOLD, 15)
        p.line([(hx - 8, hy - 11), (hx, hy)], PLUM, 10)
    dim = ss((u - 1.7) / 1.5)
    lamps(f, (.50 - .42 * dim, .42 - .36 * dim, .60 - .46 * dim), [(*f.px(330, 110), mix(900, 420, dim), '#fff0c4', .95 - .25 * dim)], .25)
    dust(f, 30)


# --- number 218 ----------------------------------------------------------------------------------------
def snow(f, n=90, seed=4, size=7, tone=SNOW, speed=70, lift=6):
    r = np.random.default_rng(seed)
    with sheet(f, lift, dark=.25, screen=True) as p:
        for b, d, e in r.random((n, 3)):
            x = (b * W + 40 * math.sin(f.t * .8 + 9 * e) + f.t * 20) % W
            y = (d * H + f.t * speed * (.6 + .8 * e)) % H
            s = size * (.5 + .9 * e)
            for q in range(3):
                a = math.pi * q / 3 + f.t * .5 + b
                p.line([(x - s * math.cos(a), y - s * math.sin(a)), (x + s * math.cos(a), y + s * math.sin(a))], tone, 2.2)


def denmark(f, i):
    """A small office by the sea; its wall folds down like the front of a doll's house."""
    u = f.since(i)
    cam(f, (30, 10, 1.), (-10, -40, 1.34), u - .5, 3.4)
    back(f, (0, '#28407a'), (.45, '#6f8fc4'), (.62, '#e7c7c9'), (1, CREAM))
    with sheet(f, 8) as p:                                                             # the castle across the water
        for x, h, w in ((-760, 120, 70), (-610, 90, 200), (-430, 150, 50), (-360, 70, 60)):
            p.box(x - w / 2, -60, x + w / 2, h, '#8f86b0')
            p.poly([(x - w / 2 - 6, h), (x + w / 2 + 6, h), (x, h + w * .9 if w < 100 else h + 46)], '#4f7f78')
    swell(f, -40, 7, 170, '#5a86b4', .8, 0, 8)
    with sheet(f, 14) as p:
        p.poly(curve([(-1100, -200), (-600, -110), (0, -170), (600, -90), (1100, -190), (1100, -900), (-1100, -900)], 8, False), SNOW)
    with sheet(f, 16) as p:                                                            # the inside of the house
        p.box(-290, -230, 290, 120, '#f0c07c')
        p.box(-290, -230, 290, -205, '#8a5536')
        p.box(-250, 0, -120, 90, '#31487e')
        p.box(-188, 0, -182, 90, CREAM)
        for n in range(3):
            p.box(120, 90 - 60 * n, 270, 98 - 60 * n, '#8a5536')
            for q in range(5):
                p.box(126 + q * 27, 98 - 60 * n, 146 + q * 27, 98 - 60 * n + 34, (CORAL, TEAL, CREAM, VIOLET, AMBER)[(q + n) % 5])
        p.box(-110, -130, 110, -118, '#8a5536')
        for e in (-96, 92):
            p.box(e, -205, e + 8, -130, '#8a5536')
        p.line([(74, -118), (88, -60), (50, -36)], PLUM, 5)
        p.poly([(30, -46), (66, -22), (74, -46)], CORAL)
    with sheet(f, 9) as p:
        person(p, -30, -205, 150, 1, '#33406b', '#1e2546', sit=True, arms=((-38, -4 + 6 * math.sin(f.t * 8)), (-60, -10)))
        p.poly([(0, -117), (80, -117), (70, -104), (10, -104)], SNOW)
    k = ss((u - .35) / .9)
    with sheet(f, 14 + 20 * k) as p:                                                   # the front wall falls open
        p.poly([(-330, 112), (330, 112), (200, 250), (-200, 250)], '#a33b3b')
        p.box(150, 190, 200, 290, '#8a5536')
        if k < 1:
            hh = 350 * math.cos(k * math.pi * .52)
            y0 = -230
            sh = 90 * math.sin(k * math.pi * .5)
            at = lambda a, b: (a * (1 + .3 * sh / 90 * b), y0 + hh * b)
            p.poly([at(-290, 0), at(290, 0), at(290, 1), at(-290, 1)], '#e9ded4')
            for a in (-200, -40, 130):
                p.poly([at(a, .48), at(a + 90, .48), at(a + 90, .85), at(a, .85)], GOLD)
            p.poly([at(-60, 0), at(20, 0), at(20, .40), at(-60, .40)], '#7a2c38')
        else:
            p.poly([(-290, -230), (290, -230), (330, -292), (-330, -292)], '#e9ded4')
    with sheet(f, 12) as p:
        for x, s in ((-560, 1.3), (-430, .9), (520, 1.5), (700, 1.1)):
            for q in range(3):
                p.poly([(x - 76 * s * (1 - .2 * q), -250 + 74 * s * q), (x + 76 * s * (1 - .2 * q), -250 + 74 * s * q), (x, -250 + 74 * s * q + 126 * s)], mix_hex('#2f6158', SNOW, .18 * q))
    snow(f)
    lamps(f, '#a9b0d8', [(*f.px(0, -60), 560, '#ffd28a', .25 + .65 * k)], .3)
    sign(f, 'JØRN UTZON', 1610, 190, 68, cl((u - 1.9) * 2.5), CREAM, WINE, 'ARCHITECT, DENMARK')


def young(f, i):
    """The whole world, and all of his houses stand on one tiny spot."""
    u = f.since(i)
    k = ss((u - 1.0) / 2.0)
    back(f, (0, '#0f4f66'), (1, '#1b8793'))
    f.view(0, 0, 1)
    at = worldmap(f, mix(12, 82, k), mix(54, 17, k), mix(46, 250, k), '#ecd09a')
    x, y = at(11, 56)
    with sheet(f, 10, screen=True) as p:
        for n in range(7):
            s = mix(30, 7, k)
            a, b = x + s * 3.0 * math.cos(n * 2.4) * (.3 + .1 * n), y + s * 2.0 * math.sin(n * 2.4) * (.3 + .1 * n)
            v = grow(u, .1 + .12 * n, .4)
            p.box(a - s * v, b - s * v, a + s * v, b, (SNOW, CORAL, CREAM)[n % 3])
            p.poly([(a - s * 1.2 * v, b - s * v), (a + s * 1.2 * v, b - s * v), (a, b - s * 2 * v)], VELVET)
    sx, sy = at(151.2, -33.9)
    if k > .5:
        v = ss((u - 2.2) / .9)
        pts = [(mix(x, sx, q), mix(y, sy, q) - 260 * math.sin(math.pi * q)) for q in np.linspace(0, v, 30)]
        with sheet(f, 14, screen=True) as p:
            if len(pts) > 1:
                p.line(pts, CORAL, 7, dash=[20, 16])
        pin(f, sx, sy, 'SYDNEY', GOLD, cl((u - 2.5) * 2.4))
    lamps(f, '#c9c3d6', [(x, y, mix(900, 500, k), '#fff0c8', .55)])
    sign(f, 'DENMARK', x, y + mix(150, 70, k), mix(70, 46, k), cl((u - .2) * 3), WINE, CREAM)


def contest(f, i):
    """Rolls of drawings from everywhere fly into a hall and pile up."""
    u = f.since(i)
    cam(f, (0, 0, 1.06), (0, 20, .98), u, 4)
    back(f, (0, '#f7c98a'), (.5, '#f3a877'), (1, '#c96a63'))
    with sheet(f, 14) as p:                                                            # the hall with round windows
        for n in range(7):
            x = -900 + 300 * n
            p.poly([(x - 60, -120)] + [(x + 60 * math.cos(a), 250 + 60 * math.sin(a)) for a in np.linspace(math.pi, 0, 14)] + [(x + 60, -120)], '#fbe3b6')
            p.box(x - 4, -120, x + 4, 310, '#c96a63')
            p.box(x + 110, -200, x + 190, 600, '#b2504f')
            p.box(x + 100, 400, x + 200, 430, GOLD)
    r = np.random.default_rng(7)
    tones = (SNOW, CREAM, '#f5e2c0', '#ffe9d6')
    with sheet(f, 12, 12) as p:
        for n in range(150):
            a, b, c_, d, e = r.random(5)
            t0 = -.6 + 3.0 * n / 150
            v = cl((u - t0) / .75)
            if v <= 0:
                continue
            lay_ = n / 150
            x1 = (a - .5) * 2 * mix(980, 430, lay_)
            y1 = -380 + 420 * lay_ * (1 - abs(a - .5) * 1.1) + 20 * b
            x0, y0 = (1300 if c_ > .5 else -1300), 200 + 500 * d
            q = eo(v)
            x, y = mix(x0, x1, q), mix(y0, y1, q) + 240 * math.sin(math.pi * q)
            with p.at(x, y, 360 * (1 - q) * (c_ - .5) * 3 + (e - .5) * 60):
                p.box(-92, -17, 92, 17, tones[n % 4], r=16)
                p.disc(92, 0, 17, mix_hex(tones[n % 4], GREY, .5), squash=1.)
                p.box(-12, -18, 2, 18, (CORAL, TEAL, VIOLET)[n % 3])
    with sheet(f, 14) as p:
        for x, face, tone in ((-700, 1, '#33406b'), (690, -1, '#7a4a35')):
            person(p, x, -360, 330, face, tone, arms=((75 + 10 * math.sin(f.t * 6), 100), (60, 110 + 10 * math.sin(f.t * 5))), lean=-5)
    lamps(f, '#e3c6c4', [(960, 200, 1100, '#fff0c6', .45)])
    sign(f, 'MORE THAN 200 DESIGNS', 960, 190, 92, cl((u - 1.5) * 3), CREAM, WINE)


def sails(f, i):
    """Twelve sheets in a fan; on the first one the sails draw themselves and turn white."""
    u = f.since(i)
    cam(f, (0, -20, 1.02), (0, 10, 1.14), u, 4)
    back(f, (0, '#123f5a'), (1, '#1d7f8f'))
    for n in range(11, 0, -1):
        v = grow(u, .03 * n, .5)
        a = (n - 5.5) * 7.2 * v
        with sheet(f, 9, 9) as p:
            with p.at(0, -900, -a):
                p.box(-330, 640, 330, 1310, mix_hex(CREAM, '#d9b98a', .07 * (n % 4)))
                p.line([(-250, 1220), (-60, 1220)], GREY, 5)
                p.line([(-250, 1195), (-120, 1195)], GREY, 5)
    easel_sheet(f, 0, 20, 1180, 620, 1, SNOW, 22)
    k = cl((u - .9) / 1.7)
    with sheet(f, 0, dark=0, rim=0) as p:
        with p.at(0, 20, 1):
            w = ss((u - 2.2) / .8)
            p.box(-560, -270, 560, -150, mix_hex(SNOW, '#5aa9b4', w))
            if w > 0:
                p.box(-560, -150, 560, 280, '#9fd0dc', w)
                flat_sails(p, -470, -150, 940, SNOW, '#d8cfe0', base=mix_hex(SNOW, GRAN, w))
            sketch(p, -470, -192, 940, 413, k, '#2b2346', 9)
    lamps(f, '#b7b6cf', [(960, 480, 1000, '#fff3d4', .6)])


def noeng(f, i):
    """Next to the drawing, an empty chair."""
    u = f.since(i)
    cam(f, (-60, 0, 1.), (0, -40, 1.1), u, 3.4)
    back(f, (0, '#2a1640'), (1, '#6b2f5d'))
    floor(f, -230, '#4b1c46', 8)
    with sheet(f, 20) as p:                                                            # easel
        for e in (-250, 250):
            p.line([(-430, 420), (-430 + e, -330)], '#8a5536', 20)
        p.box(-760, -130, -100, -108, '#8a5536')
    easel_sheet(f, -430, 120, 680, 440, 0, SNOW, 16)
    with sheet(f, 0, dark=0, rim=0) as p:
        sketch(p, -690, -30, 520, 260, 1, '#2b2346', 7)
    with sheet(f, 22, 20) as p:                                                        # chair
        x = 420
        for e in (-120, 100):
            p.line([(x + e, -40), (x + e * 1.12, -330)], '#c98a4a', 22)
        p.box(x - 150, -62, x + 130, -30, '#e0a45c', r=10)
        p.box(x - 150, -40, x - 122, 270, '#c98a4a', r=8)
        p.box(x + 102, -40, x + 130, 270, '#c98a4a', r=8)
        for n in range(3):
            p.box(x - 126, 60 + 72 * n, x + 106, 92 + 72 * n, '#e0a45c')
        p.poly(curve([(x - 88, -32), (x - 72, 40), (x, 72), (x + 72, 40), (x + 88, -32)], 8), GOLD)
        p.box(x - 112, -34, x + 112, -18, GOLD, r=8)
        p.line([(x, -18), (x, 68)], AMBER, 9)
    with sheet(f, 8) as p:                                                             # a spider has moved in
        a = 10 * math.sin(f.t * 1.4)
        y = 170 - 90 * ss((u - 1.2) / 1.5)
        p.line([(560, 262), (560 + a, y)], SNOW, 2, .7)
        p.disc(560 + a, y, 11, PLUM)
        for n in range(4):
            for e in (-1, 1):
                p.line([(560 + a, y), (560 + a + e * 16, y + 9 - 6 * n), (560 + a + e * 24, y - 2 - 7 * n)], PLUM, 2.5)
    lamps(f, '#7d6a9c', [('cone', *f.px(420, 760), *f.px(420, -260), 420, '#ffe2a0', .9), (*f.px(-430, 120), 560, '#cfd6ff', .35)], .25)
    sign(f, 'ENGINEER', *f.px(420, 340), 62, cl((u - .6) * 3), CREAM, WINE)


def pile(f, i):
    """Three judges, and number 218 sails onto the heap of the rejected."""
    u = f.since(i)
    cam(f, (0, 30, 1.08), (-60, -50, 1.2), u - .5, 2.2)
    back(f, (0, '#5a1f35'), (1, '#a83e4c'))
    with sheet(f, 10) as p:
        for n in range(9):
            p.box(-980 + 230 * n, -600, -860 + 230 * n, 600, '#8f3044')
    with sheet(f, 16) as p:
        for n, (x, tone, hair, a) in enumerate(((190, '#3a3f63', '#8d8087', -30), (440, '#4a5f4f', '#33202a', -60), (690, '#6b4a6a', '#d8d0d4', -80))):
            person(p, x, -230, 400, -1, tone, hair=hair, sit=True, arms=((a + 60 * ss((u - .8) / .25) * (1 - ss((u - 1.2) / .3)) if n == 0 else a + 6 * math.sin(f.t * 3 + n), 10 if n == 0 else -10), (-60, -10)))
    with sheet(f, 22) as p:
        p.box(0, -130, 1100, -98, '#c98a4a')
        p.box(0, -520, 1100, -130, '#8a5536')
        for n in range(4):
            p.box(350 + 120 * n, -98, 430 + 120 * n, -92 + 8 * (n % 3), SNOW)
    r = np.random.default_rng(3)
    with sheet(f, 12) as p:                                                            # the heap
        for n in range(44):
            a, b, c_ = r.random(3)
            x = -520 + (a - .5) * 760 * (1 - n / 60)
            y = -400 + 250 * (n / 44) * (1 - abs(a - .5))
            with p.at(x, y, (b - .5) * 50):
                p.box(-95, -64, 95, 64, mix_hex(CREAM, '#c9a98a', .5 * c_))
                p.line([(-70, 30), (40, 30)], GREY, 5)
                p.line([(-70, 8), (62, 8)], GREY, 5)
    v = cl((u - .85) / .95)
    x, y = mix(60, -500, v), mix(20, -140, v) + 420 * v * (1 - v)
    if u < .85:
        x, y = 60, 10
    with sheet(f, 24) as p:
        with p.at(x, y, 8 + 372 * eo(v)):
            p.box(-150, -100, 150, 100, SNOW)
            sketch(p, -120, -66, 180, 90, 1, '#2b2346', 4)
            p.disc(106, 62, 38, VELVET)
    lamps(f, '#cdb0bc', [(1250, 300, 800, '#ffe3b4', .5), (*f.px(-500, -150), 620, '#ffcf9a', .4)])
    sign(f, 'NO. 218', *f.px(-500, 40), 84, cl((u - 1.9) * 3), VELVET, CREAM, turn=-5)


def late(f, i):
    """The door opens, and a traveller's shadow falls into the room."""
    u = f.since(i)
    cam(f, (0, 0, 1.), (30, 20, 1.13), u, 4)
    back(f, (0, '#3a1230'), (1, '#6e2340'))
    k = ss((u - .1) / .7)
    with sheet(f, 10) as p:
        p.box(-330, -300, 330, 470, '#2a0d24')
        p.box(-300, -300, 300, 440, '#ffdf9c')
    with sheet(f, 10) as p:                                                            # outside: an airliner on its apron
        p.box(-300, -300, 300, -190, '#d98f6a')
        p.poly(curve([(-260, -60), (-120, -6), (200, -8), (270, 60), (262, -50), (120, -74), (-200, -84)], 6), SNOW)
        p.poly([(-30, -40), (70, -40), (-70, -150), (-120, -150)], SKYB)
        for n in range(8):
            p.disc(-130 + 38 * n, -36, 7, NAVY)
        p.poly([(190, -12), (270, 90), (286, 88), (262, -20)], CORAL)
    with sheet(f, 16) as p:
        for e in (-1, 1):
            w = 300 * (1 - .82 * k)
            p.poly([(e * 300, -300), (e * (300 - w), -300 - 40 * k), (e * (300 - w), 440 + 40 * k), (e * 300, 440)], '#8f3044')
    floor(f, -300, '#4a1834', 6, '#7a2f48')
    with sheet(f, 20, 20) as p:
        x = mix(0, -20, k)
        y = mix(-300, -345, k)
        person(p, x, y, 620, 1, '#8a6a4a', '#3a2c33', hair='#5a3a22', coat=True, hat='#5a4636', step=.5 * math.sin(f.t * 7) * (1 - ss((u - 1.3) / .5)), arms=((-95, -88), (-85, -92)))
        p.box(x + 60, y + 60, x + 220, y + 190, '#b5652f', r=16)
        p.box(x + 110, y + 186, x + 170, y + 206, '#7a3f1e', r=6)
        for q in (86, 190):
            p.box(x + q, y + 60, x + q + 12, y + 190, '#7a3f1e')
    for n in range(4):                                                                 # the calendar gives up four days
        v = cl((u - .5 - .38 * n) / .8)
        with sheet(f, 12) as p:
            with p.at(-640 - 160 * v, 180 - 620 * v * v, 70 * v * (1 if n % 2 else -1)):
                p.box(-110, -130, 110, 130, SNOW)
                p.box(-110, 86, 110, 130, VELVET)
        if v < .35:
            x, y = f.px(-640 - 160 * v, 180 - 620 * v * v)
            f.s.text(str(n + 1), x, y + 62, 150, rgb(WINE), 1, 'Limelight', outline=0, shadow=False)
            break
    lamps(f, '#8b6f92', [(960, 470, 700, '#ffe0a0', .3 + .6 * k), (*f.px(-640, 150), 360, '#ffe8c8', .5)], .3)
    sign(f, 'EERO SAARINEN', 1560, 300, 70, cl((u - 1.9) * 3), CREAM, WINE, 'THE FOURTH JUDGE')


def winner(f, i):
    """A hand pulls one sheet out of the heap, and the picture stands up from the paper."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#a8433f'), (1, '#5a1a36'))
    k = ss((u - .35) / 1.2)
    r = np.random.default_rng(8)
    with sheet(f, 12) as p:
        for n in range(60):
            a, b, c_ = r.random(3)
            with p.at((a - .5) * 2100, -520 + 320 * b, (c_ - .5) * 80):
                p.box(-130, -84, 130, 84, mix_hex(CREAM, '#c08f78', .2 + .5 * c_))
                p.line([(-100, 40), (50, 40)], GREY, 6)
                p.line([(-100, 14), (80, 14)], GREY, 6)
    c = orbit(-6 + 9 * u, 27, mix(1900, 1010, k), (-50, 0, mix(160, 40, k)), 34, (W / 2, H / 2 + 20))
    m = Model(c)
    m.add([(-440, -290, 0), (350, -290, 0), (350, 290, 0), (-440, 290, 0)], '#f3dcc0')
    with sheet(f, 34, 30, .6, screen=True) as p:
        m.paint(p)
    g = eo((u - 1.35) / 1.1)
    if g > 0:                                                                          # the pop-up picture
        for h in ('minor', 'major', 'rest'):
            m = Model(c)
            for n in range(4 if h != 'rest' else 2):
                for s in (-1, 1):
                    m.half(h, n, s)
                m.glass(h, n)
            m.side(h)
            for q in range(len(m.faces)):
                d, pts, *rest = m.faces[q]
                m.faces[q] = (d, (pts - (0, 0, DECK)) * (1, 1, g), *rest)
            with sheet(f, 20, screen=True) as p:
                m.paint(p)
    x, y = c((-440, 30, 0))
    with sheet(f, 20, screen=True) as p:
        hand(p, x + 44, y + 10, 1.0, 12 + 4 * math.sin(f.t * 2), '#8a6a4a', pose='grip')
    lamps(f, '#a98ba6', [(960, 480, 900, '#fff0c4', .30 + .1 * g)], .15 * g)
    scraps(f, 960, 420, f.q[i][0] + 1.55, 50, 900, (GOLD, BUTTER, CORAL), 15, 2.4, 4, 700, (10, 170))


def stand(f, i):
    """Applause, and then the pop-up sails start to sag."""
    u = f.since(i)
    f.view(0, 0, 1)
    back(f, (0, '#2c1746'), (.7, '#7a3468'), (1, '#a84c68'))
    c = orbit(6 - 2.2 * u, 13, 960 - 14 * u, (-30, 0, 78), 36, (W / 2, H / 2 - 10))
    with sheet(f, 20, screen=True) as p:
        m = Model(c)
        m.add([(-560, -330, 0), (470, -330, 0), (470, 330, 0), (-560, 330, 0)], mix_hex('#c98a4a', PLUM, .2))
        m.paint(p)
    sag = ss((u - 1.25) / 1.3)
    wob = math.sin(f.t * 13) * 7 * ss((u - .8) / .3) * (1 - .6 * sag)
    for h in ('minor', 'major', 'rest'):
        m = Model(c)
        for n in range(4 if h != 'rest' else 2):
            for s in (-1, 1):
                m.half(h, n, s)
        for q in range(len(m.faces)):                                                  # everything above the deck leans over and sinks
            d, pts, *rest = m.faces[q]
            z = pts[:, 2] - DECK
            pts = pts.copy()
            e = np.clip(z / 150, 0, 2)
            pts[:, 0] += (wob * .6 + 62 * sag) * e ** 1.6
            pts[:, 2] = DECK + z * (1 - .30 * sag * e)
            m.faces[q] = (d, pts, *rest)
        with sheet(f, 16, screen=True) as p:
            m.paint(p)
    f.view(0, 0, 1)
    with sheet(f, 20) as p:
        for e, tone in ((-1, '#33406b'), (1, '#8a6a4a')):                              # hands want to catch it
            hand(p, e * mix(1100, 760, ss((u - 1.5) / .5)), -60 + 40 * sag, 1.15, e * -14, tone, pose='flat', flip=-e)
    crowd(f, -430, 12, 170, 5, rows=1, hats=.5)
    lamps(f, '#7f6a9a', [('cone', 300, -80, 960, 560, 520, '#ffe6ae', .55), ('cone', 1620, -80, 960, 560, 520, '#ffc9a0', .55)], .2)
    sign(f, 'WILL IT STAND UP?', 960, 130, 70, cl((u - 1.5) * 3), CREAM, WINE)


SHOTS = [('hook', hook), ('noise', noise), ('ferry', ferry_hit), ('roofless', roofless), ('nobody', nobody), ('twelve', twelve), ('price', price), ('man', man),
         ('denmark', denmark), ('young', young), ('contest', contest), ('sails', sails), ('noeng', noeng), ('pile', pile), ('late', late), ('winner', winner), ('stand', stand)]
