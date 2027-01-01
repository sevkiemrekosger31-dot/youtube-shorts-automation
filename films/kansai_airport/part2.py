"""Clay that is wetter than you are, and a million straws."""
from .things import *
from .isle import *
from .press import *

FLOOR, CLAYBED = -60., -125.


def rays(p, x0, x1, top, bottom, t, a=.10, n=8):
    for k in range(n):
        x = mix(x0, x1, (k + .5) / n) + (x1 - x0) * .012 * math.sin(t * .5 + k * 2)
        w = (x1 - x0) / n * .32
        p.poly([(x, top), (x + w, top), (x + w * .2, bottom), (x - w * 1.9, bottom)], ICE, a)


def water(f, top=0.):
    """Sea in section: surface row in world feet with light inside."""
    wash(f, 'under')


def diver(p, x, y, h, t, face=1, arm=0.):
    """A helmet diver. h is the height."""
    with p.at(x, y, 2 * math.sin(t * 1.2), h, sx=h * face):
        w = max(.010, p.unit * 3 / h)
        for d in (-.10, .10):
            p.poly(curve([(d - .07, .46), (d + .07, .46), (d + .075, .06), (d - .075, .06)], 4), '#b58a4a', edge=INK, ew=w)
            p.poly(curve([(d - .09, .09), (d + .06, .09), (d + .12, .03), (d + .10, 0), (d - .09, 0)], 4), BARK, edge=INK, ew=w)
        p.poly(curve([(-.17, .76), (.17, .76), (.19, .56), (.15, .42), (-.15, .42), (-.19, .56)], 5), '#c9a05c', edge=INK, ew=w)
        p.box(-.09, .54, .09, .66, BARK, edge=INK, ew=w)
        for d, a in ((-1, -.9), (1, -.35 + arm)):
            e = (d * .17 + d * .13 * math.cos(a), .71 + .13 * math.sin(a))
            g = (e[0] + d * .15 * math.cos(a + .3), e[1] + .15 * math.sin(a + .3))
            p.line([(d * .15, .71), e, g], INK, .13)
            p.line([(d * .15, .71), e, g], '#c9a05c', .10)
            p.disc(*g, .05, SKIN, edge=INK, ew=w)
        p.disc(0, .88, .135, GOLD, edge=INK, ew=w)
        p.box(-.15, .74, .15, .79, GOLD, edge=INK, ew=w, r=.02)
        p.disc(.045, .89, .075, DEEP, edge=INK, ew=w)
        p.disc(.02, .915, .018, CREAM)


def sixty(f, i):
    u = f.since(i)
    k = ss((u - .35) / 2.4)
    wash(f, [(0, PALE), (.16, ICE), (.30, PAPER), (.5, CREAM), (1, CREAM)])
    f.view(0, mix(4, -30, k), mix(13.0, 9.9, k))
    with f.world() as p:
        sun(p, 46, 20, 9)
        for q, x in enumerate((-60, 10, 70)):
            bars(p, x + f.t, 30 - 6 * q, 40, CREAM, q + 2, 3, 2.4, .9)
        p.poly([(-110, 0), (110, 0), (110, -140), (-110, -140)], p.shade(0, 0, 0, -64, [(0, '#4f93ae'), (.4, BLUE), (1, PRUS)]))
        rays(p, -100, 110, 0, -62, f.t, .12)
        for q in range(26):                                                       # a school of fish
            a = f.t * .5 + q * .24
            fish(p, -18 + 20 * math.cos(a) + (q % 5) * 2.4, -30 + 6 * math.sin(a * 1.3) - (q % 4) * 2.1, 1.25, -1 if math.sin(a) > 0 else 1, (OCHRE, CREAM)[q % 2], f.t + q)
        row(p, -110, 110, 0, -.01, f.t, BLUE, 1.5, 24, 1.3, stripes=0)
        x, y = 8, .6 + .5 * math.sin(f.t * 1.3)
        with p.at(x, y, 2 * math.sin(f.t * 1.1)):                                  # a fishing boat
            p.poly(curve([(-15, 5), (-12, -1.6), (10, -1.6), (18, 6.4)], 5, False), WOOD, edge=INK, ew=.34)
            p.line([(-15, 5), (18, 6.4)], INK, .5)
            p.line([(-2, 3), (-2, 19)], BARK, .7)
            p.poly([(-1.4, 18), (11, 9), (-1.4, 5.4)], CREAM, edge=INK, ew=.3)
            man(p, -9, 3, 5.8, 0, -1, arms=((10, 30), (-98, -104)), hat=OCHRE)
            p.line([(-13, 7.6), (-22, 11), (-24, -38)], INK, .16)
        band(p, -110, 110, lambda x: FLOOR + .8 * math.sin(x * .12) + .4 * math.sin(x * .4), -140, CLAY, 'clay', 4, n=150, size=1.2)
        for q in range(16):
            x = -100 + q * 13.4
            h = 3 + 2.4 * (q * 7 % 5) / 5
            for e in range(3):
                p.line([(x + e * .9, FLOOR), (x + e * .9 + .8 * math.sin(f.t * 1.3 + q + e), FLOOR + h * (1 - .2 * e))], PINE, .7)
        staff(p, 62, 0, FLOOR, 0, 1, 5)
        g = mix(0, FLOOR, ss((u - .5) / 2.0))
        p.poly([(58, g), (52, g + 2.6), (52, g + 1), (44, g + 1), (44, g - 1), (52, g - 1), (52, g - 2.6)], RED, edge=CREAM, ew=.35)
    x, y = f.px(43, g)
    note(f, f'{-g:.0f} FEET', x - 20, cl(y, 190, 860), 76, ss(u / .3), CREAM, RED, 'r')


def floor(f, i):
    """A diver stands on ground that looks like ground."""
    u = f.since(i)
    wash(f, [(0, PRUS), (.6, DEEP), (1, NIGHT)])
    f.view(0, 1.2, mix(112, 128, ss(u / 3)))
    with f.world() as p:
        rays(p, -9, 9, 8, -3, f.t, .07)
        p.lamp(1.5, 1.6, 7.5, '#f6d892', .55)
        for q in range(4):
            fish(p, -7 + ((q * 3.7 + f.t * .8) % 15), 3.2 + .5 * q, .34 + .05 * q, 1, (RED, CREAM, OCHRE)[q % 3], f.t + q)
        band(p, -10, 10, lambda x: -1.55 + .07 * math.sin(x * 1.7), -9, CLAY2, 'clay', 9, n=130, size=1.5)
        for q in range(9):
            x = -8.6 + q * 2.1
            p.poly(curve([(x - .3, -1.6), (x - .2, -1.36), (x + .1, -1.3), (x + .34, -1.6)], 4), STONE, edge=INK, ew=.03)
        knock = max(0, math.sin(f.t * 5)) * .22
        diver(p, 0, -1.55, 5.3, f.t, 1, -.2)
        p.line([(1.9, 1.35), (2.25, -1.55 + knock)], INK, .16)
        p.line([(1.9, 1.35), (2.25, -1.55 + knock)], WOOD, .09)
        p.line([(0, 4), (-.6, 6), (-1.2, 9)], INK, .08)
        bubbles(p, .2, 3.9, 9, 4, .6, .12, f.t)
        for q in range(3):                                                        # knock, knock
            v = (f.t * 5 / 6.283 + .25) % 1
            r = .3 + .9 * v + .3 * q
            p.line([(2.25 + r * math.cos(a), -1.5 + .5 * r * math.sin(a)) for a in np.linspace(.2, 2.9, 14)], CREAM, .05, .8 * (1 - v))


def slab(f, lift, u, give=0., poke=0.):
    """A piece of the bay, cut out like cake: water, sand, clay. Oblique picture, feet."""
    dx, dy = 62, 40
    with f.world() as p:
        y0 = lift
        front = lambda a, b: [(-95, y0 + a), (95, y0 + a), (95, y0 + b), (-95, y0 + b)]
        side = lambda a, b: [(95, y0 + a), (95 + dx, y0 + a + dy), (95 + dx, y0 + b + dy), (95, y0 + b)]
        p.poly([(-95, y0), (95, y0), (95 + dx, y0 + dy), (-95 + dx, y0 + dy)], BLUE, edge=INK, ew=1.1)
        ripples(p, -60, 130, y0 + 3, y0 + dy - 3, f.t, 22, FOAM, 3, .8, 20, 3)
        for a, b, tone, kind, n in ((0, FLOOR, PRUS, None, 0), (FLOOR, CLAYBED, CLAY, 'clay', 90), (CLAYBED, CLAYBED - 22, SAND, 'sand', 70)):
            p.poly(side(a, b), mix_hex(tone, INK, .28), edge=INK, ew=1.1)
            if kind:
                with p.clip(front(a, b)):
                    band(p, -95, 95, y0 + a, y0 + b, tone, kind, 6, n=n, size=1.15, line=False)
                p.poly(front(a, b), None, edge=INK, ew=1.1)
            else:
                p.poly(front(a, b), tone, .96, edge=INK, ew=1.1)
                with p.clip(front(a, b)):
                    rays(p, -95, 95, y0, y0 + b, f.t, .10)
                    for q in range(9):
                        fish(p, -90 + ((q * 23 + f.t * 9) % 180), y0 - 12 - (q * 17 % 38), 2.6, 1, (OCHRE, CREAM, RED)[q % 3], f.t + q)
        return y0


def clay(f, i):
    u = f.since(i)
    wash(f, 'dawn', -.06)
    f.view(mix(30, 24, ss(u / 4)), -52, mix(4.3, 5.0, ss(u / 4.2)))
    lift = mix(-190, 0, eo(u / 1.1))
    with f.world() as p:
        sun(p, -150, 10, 34)
    mist(f, [(300, 300, 600, 3, 30, 3), (1600, 210, 600, 4, 30, 5)], CREAM, .85, 15)
    y0 = slab(f, lift, u)
    with f.world() as p:
        for q in range(26):                                                       # it drips
            v = (f.t * .9 + q * .37) % 1
            p.disc(-95 + 190 * ((q * 29 % 26) / 26), y0 - 147 - 60 * v * v, 1.5 * (1 - .5 * v), BLUE, 1 - v, edge=INK, ew=.5)
        k = ss((u - 1.2) / 2.0)
        x, y = -30, y0 + FLOOR - 26 * k                                            # the diver goes in to the chest
        diver(p, x, y, 27, f.t, 1, .5 * math.sin(f.t * 6) * k)
        with p.clip([(-95, y0 + FLOOR), (95, y0 + FLOOR), (95, y0 + CLAYBED), (-95, y0 + CLAYBED)]):
            p.box(x - 12, y0 + CLAYBED, x + 12, y0 + FLOOR, CLAY, .62)
            for q in range(7):
                p.line([(x - 11, y0 + FLOOR - 3 - q * 4), (x - 3, y0 + FLOOR - 4 - q * 4), (x + 4, y0 + FLOOR - 2.6 - q * 4), (x + 11, y0 + FLOOR - 3.6 - q * 4)], mix_hex(CLAY, INK, .3), .5)
        p.line(curve([(x - 16, y0 + FLOOR), (x - 9, y0 + FLOOR + 3.5 * k), (x, y0 + FLOOR + .6), (x + 9, y0 + FLOOR + 3.5 * k), (x + 16, y0 + FLOOR)], 5, False), INK, 1.1)
        k2 = f.k(i, 1.1, .4)
        for e, d in ((FLOOR - 2, 1), (CLAYBED + 2, -1)):
            p.line([(30, y0 + (FLOOR + CLAYBED) / 2), (30, y0 + e)], CREAM, 1.6, k2)
            p.poly([(30, y0 + e), (26, y0 + e - d * 7), (34, y0 + e - d * 7)], CREAM, k2)
    a, b = f.px(56, y0 + (FLOOR + CLAYBED) / 2)
    note(f, '65 FEET', a + 30, b, 84, k2, CREAM, RED)
    a, b = f.px(-64, y0 - 16)
    note(f, 'WATER', a, b, 46, k2)


def jar(p, x, y, w, h, mixk, t, level=.94):
    """A glass jar: clay that separates. mixk 0 mixed, 1 clear water above, clay below."""
    out = [(x - w / 2, y), (x + w / 2, y), (x + w / 2, y + h), (x - w / 2, y + h)]
    with p.clip(out):
        p.box(x - w / 2, y, x + w / 2, y + h * level, mix_hex(CLAY, BLUE, .75 * mixk))
        cl_ = y + h * level * mix(1, .30, mixk)
        xs = np.linspace(x - w / 2, x + w / 2, 30)
        top = [(v, cl_ + h * .012 * math.sin(v * .05 + t * 2) * (1 - .7 * mixk)) for v in xs]
        p.poly([(x - w / 2, y), *top, (x + w / 2, y)], CLAY, edge=INK, ew=p.unit * 4)
        r = np.random.default_rng(3)
        for a, b, e in r.random((70, 3)):
            yy = y + (cl_ - y) * b
            p.line([(x - w / 2 + a * w - 14, yy), (x - w / 2 + a * w, yy + 3), (x - w / 2 + a * w + 16, yy - 2)], mix_hex(CLAY, INK if e < .6 else CREAM, .35), p.unit * 3.4)
        for a, b, e in r.random((60, 3)):                                          # grains that settle
            v = (b + t * .3) % 1
            p.disc(x - w / 2 + a * w, mix(y + h * level, cl_, v), 3 + 3 * e, CLAY2, (1 - v) * (1 - mixk) + .05)
        row(p, x - w / 2, x + w / 2, y + h * level, y + h * level - 1, t, BLUE, h * .008, w * .6, 2, stripes=0, caps=False)
    p.box(x - w / 2, y - 8, x + w / 2, y + h, None, edge=INK, ew=p.unit * 9)
    p.box(x - w / 2, y - 8, x + w / 2, y + h, None, edge=ICE, ew=p.unit * 3.5)
    p.box(x - w / 2 - 14, y + h, x + w / 2 + 14, y + h + 34, WOOD, edge=INK, ew=p.unit * 4, r=6)
    p.line([(x - w * .38, y + h * .15), (x - w * .38, y + h * .86)], FOAM, p.unit * 12, .55)


def wet(f, i):
    u = f.since(i)
    wash(f, 'room')
    k = ss((u - .55) / 1.35)
    f.view(0, 0, mix(1.0, 1.08, ss(u / 3)))
    with f.world() as p:
        for x in (-760, -520, 620, 800):                                          # shelf with other jars
            p.box(x - 70, 60, x + 70, 260, (STONE, SAND, CLAY2, ROSE)[int(abs(x)) % 4], .9, edge=INK, ew=5, r=10)
            p.box(x - 78, 258, x + 78, 286, WOOD, edge=INK, ew=5, r=5)
        p.box(-1000, 36, -360, 60, BROWN, edge=INK, ew=5)
        p.box(470, 36, 1000, 60, BROWN, edge=INK, ew=5)
        p.box(-1100, -700, 1100, -330, BROWN, edge=INK, ew=6)
        p.box(-1100, -352, 1100, -330, WOOD, edge=INK, ew=5)
        sh = 16 * math.sin(f.t * 30) * (1 - ss((u - .25) / .4))
        with p.at(sh, 0, sh * .2):
            jar(p, 0, -330, 470, 700, k, f.t)
        for q in range(11):
            y = -330 + 700 * .94 * q / 10
            p.line([(250, y), (284 if q % 5 else 304, y)], INK, 6)
        y0, y1 = -330 + 700 * .94 * .30, -330 + 700 * .94
        p.line([(340, y0), (340, mix(y0, y1, k))], RED, 12)
        p.line([(318, y0), (362, y0)], RED, 12)
        p.line([(318, mix(y0, y1, k)), (362, mix(y0, y1, k))], RED, 12)
    a, b = f.px(372, 110)
    note(f, f'{70 * k:.0f}% WATER', a, b, 72, f.k(i, .8, .3), CREAM, RED, 'l')


def you(f, i):
    """A person and a block of clay, each filled as far as it is water."""
    u = f.since(i)
    wash(f, 'noon')
    f.view(0, 0, 1)
    a, b = ss((u - .02) / .6), ss((u - .2) / .75)
    with f.world() as p:
        p.box(-1100, -700, 1100, -350, LEAF, edge=INK, ew=6)
        h = 760
        x0, y0 = -420, -400
        man(p, x0, y0, h, 0, 1, arms=((-40 + 10 * math.sin(f.t * 2), 20), (-120, -60)), top=CREAM, legs=STONE)
        lv = y0 + h * .60 * a
        pts = [(x, lv + 9 * math.sin(x * .04 + f.t * 3)) for x in np.linspace(x0 - 300, x0 + 300, 40)]
        with p.clip([(x0 - 300, y0 - 20), *pts, (x0 + 300, y0 - 20)]):
            man(p, x0, y0, h, 0, 1, arms=((-40 + 10 * math.sin(f.t * 2), 20), (-120, -60)), top=BLUE, legs=PRUS)
        x1, s = 400, 250
        q = [(x1 - s, y0), (x1 + s, y0), (x1 + s, y0 + 560), (x1 - s, y0 + 560)]
        with p.clip(q):
            band(p, x1 - s, x1 + s, y0 + 560, y0, CLAY, 'clay', 7, n=60, size=1.5, line=False)
            lv = y0 + 560 * .70 * b
            p.poly([(x1 - s, y0)] + [(x, lv + 9 * math.sin(x * .04 + f.t * 3)) for x in np.linspace(x1 - s, x1 + s, 40)] + [(x1 + s, y0)], BLUE, .86, edge=INK, ew=5)
            bubbles(p, x1, y0, 16, 380 * b + 1, 460, 9, f.t)
        p.poly(q, None, edge=INK, ew=8)
        p.poly([(x1 - s, y0 + 560), (x1 + s, y0 + 560), (x1 + s + 90, y0 + 640), (x1 - s + 90, y0 + 640)], CLAY2, edge=INK, ew=6)
        p.poly([(x1 + s, y0), (x1 + s + 90, y0 + 80), (x1 + s + 90, y0 + 640), (x1 + s, y0 + 560)], mix_hex(CLAY, INK, .3), edge=INK, ew=6)
    note(f, 'YOU: ABOUT 60%', 540, 120, 62, f.k(i, .15, .3))
    note(f, 'THE CLAY: ABOUT 70%', 1380, 120, 62, f.k(i, .35, .25), CREAM, RED)


def sponge(f, i):
    u = f.since(i)
    wash(f, [(0, '#2f5b50'), (.5, PINE), (1, '#244a42')])
    f.view(0, 0, mix(1, 1.07, ss(u / 3)))
    k = ss((u - .7) / 1.0)
    k = k * (.93 + .07 * math.sin(f.t * 5))
    with f.world() as p:
        for gx in range(-6, 7):                                                   # tiles
            for gy in range(-2, 5):
                p.box(gx * 190 - 92, gy * 190 - 92 - 20, gx * 190 + 92, gy * 190 + 92 - 20, mix_hex(PALE, CREAM, .2 + .1 * ((gx * 3 + gy) % 3)), edge=INK, ew=4, r=6)
        p.box(-1100, -720, 1100, -250, STONE, edge=INK, ew=6)
        p.box(-1100, -292, 1100, -250, CREAM, edge=INK, ew=6)
        wq = 520 + 420 * k
        p.poly(curve([(-wq, -262), (-wq * .8, -238), (0, -232), (wq * .8, -238), (wq, -262), (wq * .7, -300), (0, -312), (-wq * .7, -300)], 7), BLUE, edge=INK, ew=5)
        h = mix(330, 130, k)
        sx = 430 + 40 * k
        body = curve([(-sx, -246), (-sx - 26 * k, -246 + h * .5), (-sx + 6, -246 + h * .96), (-120, -246 + h * (1 - .10 * k)), (120, -246 + h * (1 - .10 * k)), (sx - 6, -246 + h * .96), (sx + 26 * k, -246 + h * .5), (sx, -246), (0, -250)], 7)
        p.poly(body, GOLD, edge=INK, ew=7)
        r = np.random.default_rng(9)
        for a, b, e in r.random((58, 3)):
            p.disc(-sx * .93 + 1.86 * sx * a, -236 + h * (.06 + .84 * b), 9 + 19 * e, mix_hex(GOLD, BROWN, .55), squash=max(.16, h / 330), edge=INK, ew=3)
        top = -246 + h
        hand = lambda d: [(x * 1.0, top + y + d) for x, y in ((-250, 26), (-262, -6), (-190, -14), (60, -16), (230, -10), (262, 22), (200, 66), (120, 120), (130, 320), (150, 700), (-130, 700), (-120, 330), (-150, 140), (-220, 74))]
        p.poly(curve(hand(0), 7), SKIN, edge=INK, ew=7)
        for q, (x, r_) in enumerate(((-214, 50), (-118, 41), (-34, 38), (44, 35), (114, 31))):      # toes
            p.disc(x, top + r_ * .62 - 14, r_, SKIN, edge=INK, ew=6, squash=.86)
            p.poly(curve([(x - r_ * .5, top + r_ * .9), (x, top + r_ * 1.16), (x + r_ * .5, top + r_ * .9), (x, top + r_ * .74)], 4), CREAM, edge=INK, ew=3)
        p.poly([(-136, top + 300), (146, top + 300), (170, top + 800), (-150, top + 800)], PRUS, edge=INK, ew=7)
        p.box(-142, top + 290, 152, top + 342, CREAM, edge=INK, ew=6)
        for q in range(34):                                                       # water runs out
            v = (f.t * 1.5 + q * .29) % 1
            d = 1 if q % 2 else -1
            p.disc(d * (sx + 10 + 150 * v + 30 * (q % 3)), -246 + h * (.2 + .5 * ((q * 7 % 11) / 11)) + 60 * v - 210 * v * v, 9 + 7 * (q % 3), PALE, k, edge=INK, ew=3)
        for q in range(9):
            x = -880 + q * 220
            v = (f.t * .8 + q * .31) % 1
            p.disc(x, -310 - 330 * v * v, 12, BLUE, k * (1 - v), edge=INK, ew=3)


def shrink(f, i):
    """A heavy island on clay, in section, with everything going down."""
    u = f.since(i)
    wash(f, 'day', .05)
    k = ss((u - .5) / 3.4)
    d = 40 * k
    f.view(0, -46, mix(5.2, 5.9, ss(u / 5)))
    half = 96
    press_ = lambda x: -d * (1 / (1 + math.exp((abs(x) - half - 6) / 9)))
    with f.world() as p:
        mid = lambda x: FLOOR + press_(x)
        band(p, -190, 190, lambda x: CLAYBED, -170, SAND, 'sand', 8, n=100)
        band(p, -190, 190, mid, CLAYBED, CLAY, 'clay', 6, n=90)
        row(p, -190, 190, 0, FLOOR - 45, f.t, BLUE, 2.2, 30, 1.2)
        band(p, -190, 190, mid, CLAYBED, CLAY, 'clay', 6, n=90)
        top = lambda x: 16 + press_(x * .8)
        body = [(-half - 26, FLOOR + press_(-half - 26)), (-half, top(-half))] + [(x, top(x)) for x in np.linspace(-half, half, 20)] + [(half, top(half)), (half + 26, FLOOR + press_(half + 26))] + [(x, mid(x)) for x in np.linspace(half + 20, -half - 20, 26)]
        p.poly(body, STONE, edge=INK, ew=.9)
        with p.clip(body):
            band(p, -125, 125, top(0), FLOOR - d - 3, mix_hex(BROWN, STONE, .4), 'rock', 5, n=110, size=1.3, line=False)
            p.line([(x, top(x) - 1) for x in np.linspace(-half, half, 20)], PINE, 5)
        p.poly(body, None, edge=INK, ew=.9)
        y = top(0)
        for q, (x, h, n) in enumerate(((-68, 22, 1), (-42, 34, 0), (40, 28, 2), (66, 20, 3))):
            p.box(x - 10, y, x + 10, y + h, (ROSE, CREAM, SAND, PALE)[n], edge=INK, ew=.7)
            for v in range(int(h // 7)):
                for e in (-6, 0, 6):
                    p.box(x + e - 1.8, y + 3 + v * 7, x + e + 1.8, y + 7 + v * 7, PRUS, edge=INK, ew=.4)
        man(p, 0, y, 24, 1, 1, arms=((120, 150), (60, 30)) if k > .15 else ((-82, -76), (-98, -104)))
        for q in range(40):                                                       # water leaves the clay
            v = (f.t * .55 + q * .197) % 1
            x0 = -92 + 184 * ((q * 17 % 40) / 40)
            side = 1 if x0 > 0 else -1
            x = mix(x0, side * (half + 30 + 24 * (q % 3)), ss(v * 1.1))
            yy = mix(-78 - d * .4 - 34 * ((q * 7 % 10) / 10), -40, ss((v - .45) / .55))
            p.disc(x, yy, 1.9, ICE, math.sin(math.pi * v), edge=INK, ew=.5)
        for x in (-66, 66):
            a = 30 + 8 * math.sin(f.t * 5)
            p.poly([(x - 5, -4 - d), (x + 5, -4 - d), (x + 5, -4 - d - a * .55), (x + 12, -4 - d - a * .55), (x, -4 - d - a), (x - 12, -4 - d - a * .55), (x - 5, -4 - d - a * .55)], RED, edge=CREAM, ew=1)
        p.box(138, FLOOR, 142, 44, BARK, edge=INK, ew=.7)                           # a post that stays
        p.line([(140, 16), (104, 16)], RED, 1.2, dash=[4, 3])
        p.line([(140, 16 - d), (104, 16 - d)], RED, 1.6)


def slow(f, i):
    """Inside the clay: a maze of tiny plates."""
    u = f.since(i)
    f.img[:] = bgr('#3c5565')
    f.view(0, 0, mix(1.12, 1.0, ss(u / 4)))
    r = np.random.default_rng(21)
    path = curve([(-900, 180), (-700, 60), (-560, 210), (-420, -20), (-300, 130), (-180, -130), (-30, 60), (110, -90), (230, 150), (380, 10), (520, 190), (660, -60), (820, 90), (980, 0)], 12, False)
    with f.world() as p:
        for a, b, c, e in r.random((330, 4)):
            x, y = -1000 + 2000 * a, -600 + 1200 * b
            near = min(math.hypot(x - q[0], y - q[1]) for q in path[::5])
            if near < 64:
                continue
            with p.at(x + 2 * math.sin(f.t + 9 * e), y, -34 + 68 * c, 1):
                s = 50 + 46 * e
                p.poly([(-s, -12), (s * .8, -15), (s, 5), (-s * .8, 13)], (CLAY, CLAY2, '#66777f', '#8d9ea0')[int(4 * c)], edge=INK, ew=5)
                p.line([(-s * .7, 3), (s * .7, -3)], CREAM, 2.5, .5)
        p.line(path, PALE, 9, .35, dash=[4, 26])
        for q in range(5):
            v = cl(.10 + .14 * u / 4 * 1.6 + q * .19 + .012 * math.sin(f.t * 2 + q))
            x, y = path[int(v * (len(path) - 1))]
            y += 9 * math.sin(f.t * 3 + q)
            p.poly(curve([(x - 44, y), (x - 20, y + 30), (x + 22, y + 32), (x + 48, y), (x + 20, y - 30), (x - 22, y - 30)], 6), BLUE, edge=INK, ew=6)
            p.line(curve([(x - 22, y + 10), (x - 6, y + 18), (x + 10, y + 18)], 5, False), FOAM, 7)
        p.poly([(-1000, -600), (1000, -600), (1000, 600), (-1000, 600)], p.shade(-960, 0, 960, 0, [(0, NIGHT, .55), (.3, NIGHT, 0), (.7, NIGHT, 0), (1, NIGHT, .55)]))
    y = [1, 5, 10, 20, 30, 40, 50][min(6, int(max(0, u - .5) / .42))]
    big(f, i, f'YEAR {y}', 210, 160, CREAM, delay=.45)


def deep_fall(f, i):
    """A fall through the old layers."""
    u = f.since(i)
    k = ss((u - .1) / 5.0) * .55 + .45 * cl((u - .1) / 5.0)
    cy = mix(-70, -1305, k)
    wash(f, 'under')
    f.view(0, cy, 4.1)
    with f.world() as p:
        if cy > -400:
            row(p, -300, 300, 0, FLOOR - 4, f.t, BLUE, 2, 40)
            band(p, -300, 300, FLOOR, CLAYBED - 6, CLAY2, 'clay', 6, n=80, size=1.1)
        deep(p, -300, 300, low=max(-1400, cy - 220) - 200, size=1.3, n=70)
        p.box(-300, -1362, 300, -1800, '#3a3a4a')
        for a, b, c in np.random.default_rng(5).random((44, 3)):                   # shells from old seas
            x, y = -220 + 440 * a, -150 - 1180 * b
            if abs(y - cy) < 150:
                with p.at(x, y, 360 * c):
                    s = 4 + 5 * c
                    p.poly(curve([(0, -s), (s, 0), (s * .7, s), (0, s * 1.15), (-s * .7, s), (-s, 0)], 4), CREAM, edge=INK, ew=.6)
                    for q in (-.5, 0, .5):
                        p.line([(0, -s * .9), (q * s, s * .9)], INK, .5)
        staff(p, 168, 0, -1310, 0, 10, 16)
    d = int(-cy + 0) // 10 * 10
    note(f, f'{max(0, min(1300, d)):,} FEET DOWN', 1250, 300, 78, 1, CREAM, RED)
    here = [kind for a, b, kind in DEEP_LAYERS if a >= cy > b]
    if here:
        note(f, here[0].upper(), 560, 560, 120, 1, CREAM if here[0] == 'clay' else INK, PRUS if here[0] == 'clay' else SAND)


def empire(f, i):
    """A skyscraper as a measure, standing in the ground."""
    u = f.since(i)
    wash(f, 'day', .14)
    f.view(mix(-60, 0, ss(u / 3.5)), -610, mix(.58, .63, ss(u / 3.5)))
    with f.world() as p:
        row(p, -1800, 1800, 0, FLOOR - 10, f.t, BLUE, 9, 190, stripes=1)
        band(p, -1800, 1800, FLOOR, CLAYBED - 6, CLAY2, 'clay', 6, n=70, size=.8)
        deep(p, -1800, 1800, size=.9, n=46)
        p.box(-1800, -1362, 1800, -1900, '#3a3a4a', edge=INK, ew=5)
        barge(p, -900, 4, 1.1, t=f.t)
        tanker(p, 950, 6, 1.0)
        g = ss((u - .2) / 1.1)
        base = -1352
        steps = [(190, 0, 60), (150, 60, 250), (118, 250, 330), (92, 330, 1010), (70, 1010, 1060), (52, 1060, 1180), (30, 1180, 1225), (18, 1225, 1250)]
        with p.clip([(-400, base), (400, base), (400, base + 1260 * g), (-400, base + 1260 * g)]):
            for w, a, b in steps:
                p.box(-w, base + a, w, base + b, CREAM, edge=INK, ew=6)
                for x in np.arange(-w + 14, w - 8, 22):
                    p.line([(x, base + a + 6), (x, base + b - 6)], PRUS, 7, .75)
                for y in np.arange(base + a + 18, base + b - 4, 20):
                    p.line([(-w + 5, y), (w - 5, y)], CREAM, 4)
            p.line([(0, base + 1235), (0, base + 1258)], INK, 9)
        x = 300
        for e, d in ((-62, 1), (base, -1)):
            p.line([(x, (base - 62) / 2), (x, e)], RED, 13)
            p.poly([(x, e), (x - 24, e - d * 46), (x + 24, e - d * 46)], RED, edge=CREAM, ew=4)
    a, b = f.px(300, -700)
    note(f, '1,300 FEET', a + 40, b, 88, f.k(i, .4, .3), CREAM, RED, 'l')


def choice(f, i):
    """Two drawings, side by side."""
    u = f.since(i)
    wash(f, 'paper')
    f.view(0, 0, 1)
    second = f.k(i, 1.75, .5)
    with f.world() as p:
        for x, on in ((-480, 1), (480, second)):
            p.box(x - 430, -420, x + 430, 470, mix_hex(ICE if x < 0 else PEACH, CREAM, 1 - on * .9), edge=INK, ew=7)
        # left: build on it
        tilt = 9 * ss((u - .6) / 1.3) + .8 * math.sin(f.t * 3)
        with p.clip([(-906, -416), (-54, -416), (-54, 466), (-906, 466)]):
            p.disc(-760, 340, 52, RED)
            p.box(-920, -420, -40, -240, STONE, edge=INK, ew=5)
            h = lambda x: -60 - 110 * ss((u - .5) / 1.3) * math.exp(-((x + 420) / 170) ** 2)
            xs = np.linspace(-790, -170, 40)
            p.poly([(-790, -240)] + [(x, h(x)) for x in xs] + [(-170, -240)], GOLD, edge=INK, ew=7)
            for a, b, e in np.random.default_rng(5).random((34, 3)):
                x = -770 + 580 * a
                p.disc(x, -232 + (h(x) + 225) * b * .95, 9 + 12 * e, mix_hex(GOLD, BROWN, .55), squash=.7, edge=INK, ew=3)
            with p.at(-430, h(-420) + 4, tilt):
                p.box(-150, 0, 150, 30, STONE, edge=INK, ew=5)
                far_terminal(p, -210, 210, 30, 120, 1)
                p.box(60, 30, 92, 260, CREAM, edge=INK, ew=5)
                p.poly([(44, 260), (108, 260), (120, 306), (32, 306)], RED, edge=INK, ew=5)
            for q in range(4):
                v = (f.t * .9 + q / 4) % 1
                p.poly([(-200 + 20 * q, 60 - 260 * v), (-180 + 20 * q, 70 - 260 * v), (-186 + 20 * q, 48 - 260 * v)], INK, 1 - v)
        # right: squeeze first
        with p.clip([(54, -416), (906, -416), (906, 466), (54, 466)]):
            s = ss((u - 2.1) / 1.2)
            p.box(40, -420, 920, -240, STONE, edge=INK, ew=5)
            hh = mix(190, 70, s)
            p.box(190 - 30 * s, -240, 770 + 30 * s, -240 + hh, GOLD, edge=INK, ew=7, r=14)
            for a, b, e in np.random.default_rng(6).random((34, 3)):
                p.disc(205 + 550 * a, -232 + (hh - 16) * b, 9 + 12 * e, mix_hex(GOLD, BROWN, .55), squash=mix(.8, .3, s), edge=INK, ew=3)
            y = -240 + hh
            p.box(170, y, 790, y + 64, GREY, edge=INK, ew=6)
            p.box(450, y + 64, 510, 380, PALE, edge=INK, ew=6)
            for v in range(7):
                p.line([(450, y + 90 + v * 44), (510, y + 112 + v * 44)], INK, 5)
            p.box(150, 380, 810, 440, RED, edge=INK, ew=6)
            for x in (170, 760):
                p.box(x, -240, x + 30, 380, RED, edge=INK, ew=6)
            a = f.t * 2.4 if s < 1 else 0
            p.line([(480 - 190 * math.cos(a), y + 330), (480 + 190 * math.cos(a), y + 330)], INK, 22)
            p.line([(480 - 190 * math.cos(a), y + 330), (480 + 190 * math.cos(a), y + 330)], WOOD, 13)
            for q in range(26):
                v = (f.t * 1.2 + q * .23) % 1
                d = 1 if q % 2 else -1
                p.disc(480 + d * (320 + 130 * v), -200 + 50 * v - 150 * v * v + (q % 4) * 12, 9, BLUE, math.sin(math.pi * v) * ss((u - 2.2) / .4), edge=INK, ew=3)
    if f.t:
        note(f, 'BUILD ON IT?', 480, 130, 66, f.k(i, .2, .3))
        note(f, 'SQUEEZE IT FIRST', 1440, 130, 66, second, CREAM, RED)


from .part1 import far_terminal                                                   # noqa: E402


# --- a million straws ------------------------------------------------------------------------------
def blanket(f, i):
    """Sand rains on the mud from the ships above."""
    u = f.since(i)
    wash(f, 'dawn', -.1)
    f.view(0, -18, 8.6)
    x = mix(-70, 60, cl(u / 3.8))
    with f.world() as p:
        sun(p, 70, 26, 11)
        p.poly([(-120, 0), (120, 0), (120, -130), (-120, -130)], p.shade(0, 0, 0, -64, [(0, '#4f93ae'), (.5, BLUE), (1, PRUS)]))
        rays(p, -112, 112, 0, -60, f.t, .10)
        band(p, -120, 120, FLOOR, -130, CLAY, 'clay', 6, n=120, size=1.2)
        xs = np.linspace(-120, 120, 90)
        th = lambda v: 5 * ss((x + 14 - v) / 34) * (1 + .07 * math.sin(v * .8))
        p.poly([(v, FLOOR + th(v)) for v in xs] + [(120, FLOOR), (-120, FLOOR)], SAND, edge=INK, ew=.34)
        r = np.random.default_rng(4)
        for a, b, c in r.random((300, 3)):                                        # the falling curtain
            v = (b + f.t * .62 * (.8 + .4 * c)) % 1
            xx = x - 22 + 50 * a + 7 * v * (a - .5) + 1.4 * math.sin(v * 9 + a * 30)
            p.disc(xx, mix(-3, FLOOR + 2, v), .30 + .34 * c, mix_hex(SAND, (BROWN, CREAM)[int(c * 2)], .3), .95)
        for a, b, c in r.random((26, 3)):
            p.disc(x - 30 + 66 * a, FLOOR + 3 + 7 * b * math.sin(f.t + 6 * c) ** 2, 2 + 3 * c, SAND, .30)
        for q in range(7):
            fish(p, -100 + ((q * 31 + f.t * 12) % 210), -20 - q * 4.5, 1.7, 1, (OCHRE, CREAM, RED)[q % 3], f.t + q)
        row(p, -120, 120, 0, -2, f.t, BLUE, 1.3, 24, 1.3, stripes=0)
        barge(p, x, .6, .30, load=SAND, full=1 - .6 * cl(u / 4), t=f.t, tone=WOOD)
        for d in (-20, 0, 20):
            p.poly([(x + d - 2.4, -2), (x + d + 2.4, -2), (x + d + 1.4, -6), (x + d - 1.4, -6)], GREY, edge=INK, ew=.3)
        k = f.k(i, 1.3, .3)
        gx = -88
        man(p, gx - 9, FLOOR + 5, 5.8, 1, helmet=GOLD) if k > .5 else None
        p.line([(gx, FLOOR), (gx, FLOOR + 5)], RED, .9, k)
        for y in (FLOOR, FLOOR + 5):
            p.line([(gx - 2, y), (gx + 2, y)], RED, .9, k)
    a, b = f.px(-84, FLOOR + 2.5)
    note(f, '5 FEET', a + 18, b - 40, 66, k, CREAM, RED, 'l')


def towers(f, i):
    """The drain ships come out of the morning."""
    u = f.since(i)
    wash(f, 'dawn', .08)
    f.view(0, 0, 1)
    p = screen(f)
    sun(p, 1330, 600, 190)
    mist(f, [(420, 300, 760, 4, 34, 2), (1500, 260, 700, 3, 32, 6)], CREAM, .9, 16)
    with f.world() as p:
        row(p, -1000, 1000, -96, -600, f.t, '#c77a5c', 5, 180, 1., stripes=2)
        for q, (x, y, s) in enumerate(((-700, -92, .9), (760, -92, .9), (180, -96, .75))):
            drain_ship(p, x + 26 * u * (1 if x < 0 else -1), y, s, f.t + q, 5, 190, face=1 if x < 0 else -1)
        row(p, -1000, 1000, -128, -600, f.t, '#4d6f94', 8, 220, 1.3)
        drain_ship(p, mix(-560, -330, ss(u / 4)), -150, 2.05, f.t, 7, 250)
        row(p, -1000, 1000, -196, -600, f.t, BLUE, 13, 270, 1.5)
        drain_ship(p, mix(880, 560, ss(u / 4)), -226, 2.7, f.t + 2, 5, 232, face=-1)
        row(p, -1000, 1000, -290, -600, f.t, PRUS, 17, 300, 1.8)
        x, y = -420 + 16 * u, -322 + 9 * math.sin(f.t * 1.4)                          # two fishermen stare
        with p.at(x, y, 3 * math.sin(f.t * 1.2)):
            p.poly(curve([(-170, 40), (-130, -36), (120, -36), (190, 56)], 6, False), WOOD, edge=INK, ew=6)
            p.line([(-170, 40), (190, 56)], INK, 7)
            man(p, -60, 0, 170, 0, 1, arms=((20, 40), (-98, -104)), hat=OCHRE)
            man(p, 60, 6, 160, 2, 1, arms=((-120, -30), (-60, -120)), hat=OCHRE)
        row(p, -1000, 1000, -372, -700, f.t, DEEP, 15, 260, 2.1)


def bed(p, x0, x1, t, sand=5., low=-175.):
    """Water, sand blanket, clay, old sand: the set of this chapter."""
    p.poly([(x0, 0), (x1, 0), (x1, FLOOR), (x0, FLOOR)], p.shade(0, 0, 0, -64, [(0, '#4f93ae'), (.5, BLUE), (1, PRUS)]))
    band(p, x0, x1, FLOOR, CLAYBED, CLAY, 'clay', 6, n=130, size=1.1)
    band(p, x0, x1, FLOOR + sand, FLOOR, SAND, 'sand', 8, n=130)
    band(p, x0, x1, CLAYBED, low, mix_hex(SAND, BROWN, .25), 'sand', 9, n=110)


def pipe(f, i):
    u = f.since(i)
    wash(f, 'noon', .1)
    k = lambda q: cl((u - .25 - .16 * q) / 2.5)
    f.view(8, mix(-28, -66, ss(u / 2.6)), mix(5.0, 6.6, ss(u / 3)))
    f.shake(2.2)
    with f.world() as p:
        bed(p, -210, 220, f.t)
        rays(p, -200, 210, 0, FLOOR, f.t, .08)
        drain_ship(p, 4, 1, 1.0, f.t, 6, 150, down=k)
        row(p, -210, 220, 0, -4, f.t, BLUE, 2.2, 34, 1.5, stripes=0)
        for q in range(6):
            x = 4 - 72 + q * 38
            y = mix(-10, CLAYBED + 1, k(q))
            p.box(x - 2.6, y, x + 2.6, 8, GREY, edge=INK, ew=.7)
            p.line([(x - 1.1, y + 1), (x - 1.1, 7)], CREAM, .8, .8)
            p.poly([(x - 2.6, y), (x + 2.6, y), (x, y - 4)], INK)
            if 0 < k(q) < 1 and y < FLOOR + 6:
                for e in range(3):
                    v = (f.t * 2.4 + e / 3) % 1
                    for d in (-1, 1):
                        p.line([(x + d * (5 + 9 * v), y - 3 + 9 * v), (x + d * (8 + 10 * v), y + 4 + 9 * v)], CREAM, 1, 1 - v)
            p.disc(x, FLOOR + 5, 5, SAND, .6 if y < FLOOR else 0, squash=.5, edge=INK, ew=.5)
        g = f.k(i, 1.5, .4)
        p.line([(-108, FLOOR), (-108, CLAYBED)], CREAM, 1.5, g)
        for e, d in ((FLOOR, 1), (CLAYBED, -1)):
            p.poly([(-108, e), (-112, e - d * 7), (-104, e - d * 7)], CREAM, g)
    a, b = f.px(-108, -92)
    note(f, '65 FEET', a, b, 70, g, CREAM, RED)


def fill(f, i):
    """Close to one pipe: sand goes in, the pipe goes out."""
    u = f.since(i)
    f.img[:] = bgr(CLAY)
    full, out = ss((u - .05) / 1.1), ss((u - 1.25) / 1.5)
    f.view(-3.2, 0, 42)
    with f.world() as p:
        band(p, -40, 40, 24, -40, CLAY, 'clay', 12, n=170, size=1.5, line=False)
        for q in range(-3, 4):
            if q == 0:
                continue
            x = q * 11.
            p.box(x - 1.9, -19, x + 1.9, 24, mix_hex(SAND, CLAY, .35), edge=INK, ew=.16)
            for a, b, c in np.random.default_rng(20 + q).random((60, 3)):
                p.disc(x - 1.7 + 3.4 * a, -18.6 + 42 * b, .10 + .12 * c, mix_hex(SAND, BROWN, .5 * c))
        y0 = -9.6 + 30 * out                                                         # lower end of the pipe
        top = mix(-9.6, 30, full)
        p.box(-1.9, -30, 1.9, y0 + .1, SAND if out > 0 else CLAY, edge=INK if out > 0 else None, ew=.16)
        r = np.random.default_rng(7)
        for a, b, c in r.random((90, 3)):
            y = -18.7 + 43 * b
            if y < (y0 if out > 0 else -99):
                p.disc(-1.7 + 3.4 * a, y, .10 + .12 * c, mix_hex(SAND, BROWN, .5 * c))
        p.box(-2.9, y0, 2.9, 40, GREY, edge=INK, ew=.2)
        p.box(-2.1, y0, 2.1, 40, '#3c4a58', edge=INK, ew=.12)
        if top > y0:
            p.box(-2.1, y0, 2.1, top, SAND, edge=INK, ew=.12)
        for a, b, c in r.random((110, 3)):                                          # falling sand in the pipe
            v = (b + f.t * 1.5 * (.8 + .4 * c)) % 1
            y = mix(24, min(top, 24), v) if full < 1 else mix(y0 + 20, y0, v)
            if y > y0:
                p.disc(-1.8 + 3.6 * a, y, .12 + .12 * c, mix_hex(SAND, (CREAM, BROWN)[int(2 * c)], .4))
        p.line([(-2.5, y0 + .4), (-2.5, 40)], CREAM, .22, .8)
        if out > 0 and out < 1:
            for d in (-1, 1):
                for e in range(4):
                    v = (f.t * 1.3 + e / 4) % 1
                    x, y = d * 5.2, y0 + 6 + 10 * v
                    p.poly([(x, y + 1.8), (x - 1.1, y), (x + 1.1, y)], CREAM, math.sin(math.pi * v), edge=INK, ew=.12)
    with f.world() as p:                                                            # the first water finds the sand
        w = ss((u - 1.9) / .5)
        for n, (ra, rb) in enumerate(np.random.default_rng(31).random((34, 2))):
            v = (f.t * .55 + ra) % 1
            d = 1 if n % 2 else -1
            p.disc(d * mix(7.2, 1.2, v), -11 + 22 * rb + .2 * math.sin(f.t * 3 + n), .30, BLUE, w * math.sin(math.pi * v) ** .6, edge=INK, ew=.07)
    big(f, i, 'SAND IN' if u < 1.3 else 'PIPE OUT', 250, 150, CREAM)


def pizza(f, i):
    """The hole from above, and what fits in it."""
    u = f.since(i)
    f.img[:] = bgr(SAND)
    f.view(0, 0, mix(1.0, 1.08, ss(u / 3)), mid=H / 2)
    with f.world() as p:
        r = np.random.default_rng(2)
        for a, b, c in r.random((420, 3)):
            p.disc(-1000 + 2000 * a, -600 + 1200 * b, 2 + 4 * c, mix_hex(SAND, (BROWN, CREAM)[int(2 * c)], .35))
        x, y, R = -250, 10, 270
        p.disc(x, y, R + 34, CLAY, edge=INK, ew=7)
        p.disc(x, y, R, mix_hex(SAND, OCHRE, .5), edge=INK, ew=7)
        for a, b, c in r.random((240, 3)):
            d, t = R * .96 * math.sqrt(a), 6.283 * b
            p.disc(x + d * math.cos(t), y + d * math.sin(t), 3 + 5 * c, mix_hex(SAND, BROWN, .2 + .5 * c))
        for e in (-1, 1):                                                         # two inch rulers
            p.line([(x, y + R + 84), (x + e * R, y + R + 84)], RED, 10)
            p.poly([(x + e * R, y + R + 84), (x + e * (R - 36), y + R + 64), (x + e * (R - 36), y + R + 104)], RED)
            p.line([(x + e * R, y + R + 120), (x + e * R, y + 40)], RED, 5, dash=[14, 12])
        k = eo((u - 1.35) / .6)
        px, py = mix(1300, x, k), mix(420, y, k)
        if k > 0:
            p.disc(px + 20, py - 26, R + 10, INK, .3 * (1 - .6 * k))
            with p.at(px, py, 200 * (1 - k) + 8):
                p.disc(0, 0, R, '#c98a45', edge=INK, ew=7)
                p.disc(0, 0, R * .88, '#d9542f', edge=INK, ew=4)
                p.poly(curve([(R * .80 * (1 + .05 * (n % 2)) * math.cos(v), R * .80 * (1 + .05 * (n % 2)) * math.sin(v)) for n, v in enumerate(np.linspace(0, 6.0, 17))], 4), GOLD, edge=INK, ew=3)
                for n in range(11):
                    a, d = n * 2.4, R * (.16 + .6 * ((n * 7 % 11) / 11))
                    p.disc(d * math.cos(a), d * math.sin(a), 31, RED, edge=INK, ew=4)
                    p.disc(d * math.cos(a) - 7, d * math.sin(a) + 8, 7, ROSE)
                for n in range(7):
                    a, d = n * 1.9 + 1, R * (.25 + .5 * ((n * 5 % 7) / 7))
                    p.poly(curve([(d * math.cos(a) - 18, d * math.sin(a)), (d * math.cos(a), d * math.sin(a) + 13), (d * math.cos(a) + 20, d * math.sin(a)), (d * math.cos(a), d * math.sin(a) - 11)], 4), PINE, edge=INK, ew=3)
                for n in range(4):
                    a = n * math.pi / 4
                    p.line([(-R * math.cos(a), -R * math.sin(a)), (R * math.cos(a), R * math.sin(a))], INK, 4, .8)
            if k < 1:
                p.poly(curve([(px + 180, py + 40), (px + 260, py + 120), (px + 900, py + 380), (px + 900, py + 120), (px + 320, py - 40), (px + 200, py - 30)], 6), SKIN, edge=INK, ew=6)
    note(f, '16 INCHES', 1270, 880 - 700, 100, f.k(i, .15, .3), CREAM, RED)


def race(f, i):
    """Two glass tubes, two buckets."""
    u = f.since(i)
    wash(f, 'noon')
    f.view(0, 0, 1)
    with f.world() as p:
        p.box(-1100, -700, 1100, -330, WOOD, edge=INK, ew=6)
        p.box(-760, 380, 760, 416, BROWN, edge=INK, ew=6)
        for x in (-740, 700):
            p.box(x, -330, x + 40, 400, BROWN, edge=INK, ew=6)
        for q, (x, tone, kind) in enumerate(((-360, CLAY, 'clay'), (360, SAND, 'sand'))):
            fast = q == 1
            v = ss((u - (1.35 if fast else .1)) / (.7 if fast else 14))
            p.box(x - 130, -60, x + 130, 380, ICE, .6)
            lev = 330 - (110 * v if fast else 14 * v)
            p.poly([(x - 130, 230), (x - 130, lev + 24)] + [(a, lev + 24 + 4 * math.sin(a * .06 + f.t * 4)) for a in np.linspace(x - 130, x + 130, 20)] + [(x + 130, 230)], BLUE)
            with p.clip([(x - 130, -60), (x + 130, -60), (x + 130, 230), (x - 130, 230)]):
                band(p, x - 130, x + 130, 230, -60, tone, kind, 3, n=90 if fast else 46, size=1.6)
                wetk = 290 * v
                p.box(x - 130, 230 - wetk, x + 130, 230, BLUE, .42)
                if fast:
                    for n, (ra, rb) in enumerate(np.random.default_rng(8).random((40, 2))):
                        e = (f.t * 1.6 + rb) % 1
                        if 290 * e < wetk + 4:
                            p.disc(x - 116 + 232 * ra + 8 * math.sin(9 * e + n), 226 - 284 * e, 8, ICE, edge=INK, ew=2.6)
                else:
                    for n in range(3):
                        p.disc(x - 70 + n * 70, 214 - 20 * v + 3 * math.sin(f.t * 2 + n), 8, ICE, edge=INK, ew=2.6)
            p.poly([(x - 130, -60), (x + 130, -60), (x + 30, -120), (x - 30, -120)], PALE, edge=INK, ew=6)
            p.box(x - 130, -60, x + 130, 378, None, edge=INK, ew=8)
            p.line([(x - 108, -20), (x - 108, 350)], FOAM, 9, .7)
            p.box(x - 22, -150, x + 22, -118, GREY, edge=INK, ew=5)
            bucket = [(x - 112, -140 - 50), (x + 112, -190), (x + 88, -328), (x - 88, -328)]
            p.poly(bucket, RED if fast else STONE, edge=INK, ew=7)
            p.disc(x, -190, 111, INK, squash=.16)
            got = ss((u - 1.9) / 1.6) if fast else 0
            p.disc(x, -196 - 40 * (1 - got), 104 * (.86 + .14 * got), BLUE if fast else '#3c4a58', squash=.15, edge=INK, ew=3)
            if fast and u > 1.85:
                p.box(x - 13, -200, x + 13, -148, BLUE, edge=INK, ew=4)
                for n in range(8):
                    e = (f.t * 2 + n / 8) % 1
                    p.disc(x + (n - 3.5) * 15 * e, -192 + 60 * e - 90 * e * e, 7, ICE, 1 - e, edge=INK, ew=2)
            elif not fast:
                e = (f.t * .45) % 1
                p.disc(x, -150 - 46 * e * e, 4 + 6 * min(1, e * 2), BLUE, edge=INK, ew=3)
    note(f, 'CLAY', *f.px(-360, 470), 70, f.k(i, .1, .3))
    note(f, 'SAND', *f.px(360, 470), 70, f.k(i, 1.2, .3), CREAM, RED)


def straw(f, i):
    """The island as a plate pressed on a drink full of straws."""
    u = f.since(i)
    wash(f, 'dawn', .0)
    k = ss((u - 1.5) / 1.6)
    f.view(0, 0, 1)
    with f.world() as p:
        sun(p, 640, 210, 130)
        p.box(-1100, -700, 1100, -360, '#a5643c', edge=INK, ew=6)
        top = mix(150, 20, k)
        x0, x1 = -470, 470
        glass = [(x0 - 60, 330), (x1 + 60, 330), (x1, -366), (x0, -366)]
        p.poly(glass, ICE, .5)
        lev = lambda x: top
        with p.clip(glass):
            band(p, x0 - 70, x1 + 70, top, -380, CLAY, 'clay', 5, n=110, size=1.7)
            for q in range(7):
                x = -390 + q * 130
                p.box(x - 21, -350, x + 21, top + 6, SAND, edge=INK, ew=5)
                for a, b, c in np.random.default_rng(q).random((40, 3)):
                    p.disc(x - 17 + 34 * a, -346 + (top + 340) * b, 2 + 2 * c, mix_hex(SAND, BROWN, .5))
                for n in range(6):                                                # water climbs
                    v = (f.t * .9 + n / 6 + q * .1) % 1
                    p.disc(x, mix(-340, top, v), 11, BLUE, .25 + .75 * ss((u - .4) / .5), edge=INK, ew=3)
                for n in range(8):                                                # and walks in from the clay
                    v = (f.t * .5 + n / 8) % 1
                    d = 1 if n % 2 else -1
                    p.disc(x + d * mix(62, 22, v), -320 + (top + 290) * ((n * 3 % 8) / 8), 6, ICE, math.sin(math.pi * v) * ss((u - .4) / .5))
        y = top + 8
        for q in range(7):                                                        # it shoots out under the plate
            x = -390 + q * 130
            for n in range(7):
                v = (f.t * 1.3 + n / 7 + q * .13) % 1
                d = (1 if q > 3 else -1) if q != 3 else (1 if n % 2 else -1)
                p.disc(x + d * 120 * v, y + 30 + 130 * v * (1 - v) * (1 + k), 9 * (1 - .4 * v), BLUE, k * (1 - v), edge=INK, ew=3)
        yy = top + 52 + 120 * (1 - ss((u - .9) / .7))
        p.box(-500, yy, 500, yy + 76, STONE, edge=INK, ew=7)
        p.box(-500, yy + 62, 500, yy + 84, PINE, edge=INK, ew=5)
        far_terminal(p, -330, 250, yy + 84, 110, .3, PRUS)
        jet(p, 370, yy + 84, 1.0, -1, t=f.t, tail=RED)
        p.poly(glass, None, edge=INK, ew=11)
        p.poly(glass, None, edge=ICE, ew=4)
        for x in (-250, 250):
            a = 12 * math.sin(f.t * 5)
            p.poly([(x - 24, yy + 330 + a), (x + 24, yy + 330 + a), (x + 24, yy + 262 + a), (x + 52, yy + 262 + a), (x, yy + 206 + a), (x - 52, yy + 262 + a), (x - 24, yy + 262 + a)], RED, ss((u - 1.3) / .3), edge=CREAM, ew=6)


def grid(f, i):
    """The sea floor from a diver's height: dots to the horizon."""
    u = f.since(i)
    wash(f, [(0, NIGHT), (.35, DEEP), (.52, PRUS), (1, PRUS)])
    go = mix(0, 11, cl(u / 4))
    cam = Cam((10 - 3 * u, -34 + go, 13 + 1.6 * u), (-4, 60 + go, -4), 52, (W / 2, 470))
    st = Stage(f, cam)
    st.poly([(-900, -60, 0), (900, -60, 0), (900, 1400, 0), (-900, 1400, 0)], mix_hex(SAND, PRUS, .25), w=3)
    p = st.p
    for yy in range(30, -4, -1):                                                 # far rows first
        y = yy * 8.2
        when = .05 + .075 * yy + .0
        for xx in range(-16, 17):
            x = xx * 8.2
            t0 = .1 + .05 * abs(xx) + .07 * abs(yy - 1)
            k = eo((u - t0) / .25)
            if k <= 0:
                continue
            q = cam.q((x, y, 0))
            if q[2] < 4:
                continue
            sx, sy = cam((x, y, 0))
            s = cam.scale((x, y, 0))
            if not -80 < sx < W + 80:
                continue
            p.disc(sx, sy, .95 * s * k, '#f7e7b4', edge=INK, ew=max(1, .09 * s), squash=.36)
            p.disc(sx, sy, .62 * s * k, mix_hex(SAND, BROWN, .35), squash=.36)
            if u - t0 < .7:
                p.disc(sx, sy, .95 * s * (1 + 2.5 * (u - t0)), None, 1 - (u - t0) / .7, edge=CREAM, ew=3, squash=.36)
    for q in range(8):
        v = (f.t * .05 + q * .13) % 1
        x, y = cam((-60 + 120 * v, 40 + q * 9, 14 + 3 * (q % 3)))
        with p.at(x, y, 0, 1):
            p.c.scale(1, -1)
            fish(p, 0, 0, 30 - 2 * q, 1, (OCHRE, RED, CREAM)[q % 3], f.t + q)
    x, y = cam((8.2, 24.6 - 8.2 * 2, 0))
    s = cam.scale((8.2, 8.2, 0))
    c = p.c
    c.save()
    c.translate(x - s * 1.6, y)
    c.scale(1, -1)
    diver(Pen(c, 1), 0, 0, 6 * s, f.t, 1, .3)
    c.restore()
    k = f.k(i, .5, .3)
    a, b = cam((-16.4, 16.4, 0)), cam((-8.2, 16.4, 0))
    p.line([a, b], RED, 8, k)
    note(f, '8 FEET', (a[0] + b[0]) / 2, a[1] - 70, 62, k, CREAM, RED)


def million(f, i):
    """The dots from far away, with the count."""
    u = f.since(i)
    k = ss(u / 1.45)
    f.img[:] = bgr(PRUS)
    f.view(0, 0, math.exp(mix(math.log(7.), math.log(.92), k)), mid=H / 2 + 60)
    with f.world() as p:
        ripples(p, -1100, 1100, -700, 700, f.t, 70, PALE, 4, .6, 60)
        p.box(-780, -250, 780, 250, SAND, edge=INK, ew=p.unit * 6)
        z = f.z
        step = 18 if z > 2.4 else 18
        r = min(7.2, 7.2)
        x0, x1 = f.cx - 1000 / z, f.cx + 1000 / z
        y0, y1 = -640 / z, 640 / z
        for x in np.arange(-771, 780, step):
            if not x0 < x < x1:
                continue
            for y in np.arange(-243, 250, step):
                if y0 < y < y1:
                    p.disc(x, y, 5.2, mix_hex(BROWN, OCHRE, .3), edge=INK if z > 1.6 else None, ew=1.1)
        for q, (x, y, e) in enumerate(((-520, 120, 1), (-100, -140, -1), (360, 60, 1), (640, -170, -1))):
            x += e * 16 * f.t % 60
            p.poly([(x - 46, y - 15), (x + 40, y - 15), (x + 56, y), (x + 40, y + 15), (x - 46, y + 15)], RED, edge=INK, ew=3)
            p.box(x - 42, y - 9, x - 20, y + 9, CREAM, edge=INK, ew=2)
            for n in range(4):
                p.disc(x - 8 + n * 13, y, 4, OCHRE, edge=INK, ew=2)
            p.line([(x - 50 * e, y), (x - 130 * e, y + 5)], FOAM, 4, .7)
    c = int(np.interp(u, [.05, 1.15], [0, 1000000]) // 1000 * 1000)
    big(f, i, f'{c:,}', 235, 190, CREAM, sub='SAND DRAINS')


def japan(f, i):
    """Two heaps of sand columns."""
    u = f.since(i)
    wash(f, 'dusk', -.04)
    f.view(0, 0, 1)
    a, b = ss((u - .1) / 1.3), ss((u - 1.1) / 1.3)
    with f.world() as p:
        sun(p, 0, 30, 170, '#e8633c')
        p.poly([(-1100, -60), (-800, 40), (-560, -20), (-300, 120), (0, 30), (260, 170), (520, 20), (800, 90), (1100, -40), (1100, -400), (-1100, -400)], '#54405a', edge=INK, ew=5)
        p.box(-1100, -700, 1100, -330, '#3f5a50', edge=INK, ew=6)

        def heap(cx, base, rows, k, tone):
            s = 43
            n, total = 0, sum(base - q for q in range(rows))
            for r_ in range(rows):
                for q in range(base - r_):
                    n += 1
                    if n / total > k + 1e-6:
                        return
                    x = cx + (q - (base - r_ - 1) / 2) * s * 2.02
                    y = -290 + r_ * s * 1.74
                    p.poly([(x, y + s), (x + 70, y + s + 42), (x + 70 + s, y + 42), (x + s, y)], mix_hex(tone, INK, .3), edge=INK, ew=4)
                    p.disc(x, y, s, tone, edge=INK, ew=5)
                    for e in range(9):
                        p.disc(x + s * .72 * math.cos(e * 2.4) * (e / 9) ** .5, y + s * .72 * math.sin(e * 2.4) * (e / 9) ** .5, 4, mix_hex(tone, BROWN, .6))
        heap(-530, 9, 5, a, STONE)
        heap(450, 10, 5, b, GOLD)
        man(p, -40, -400 + 6 * abs(math.sin(f.t * 4)), 150, 0, 1, arms=((60 + 24 * math.sin(f.t * 6), 80 + 20 * math.sin(f.t * 6)), (-98, -104)), helmet=CREAM)
        man(p, 40, -404 + 6 * abs(math.sin(f.t * 4 + 1)), 156, 1, -1, arms=((120, 150 + 16 * math.sin(f.t * 5)), (-98, -104)), helmet=OCHRE)
        for q in range(5):
            gx, gy = -560 + q * 70 + 120 * u, 300 + 26 * math.sin(q * 2 + u)
            w = 13 * math.sin(f.t * 8 + q)
            p.line([(gx - 32, gy + w), (gx, gy), (gx + 32, gy + w)], CREAM, 6)
        bars(p, 560 - 40 * u, 210, 620, '#7a5a78', 3, 3, 28, .9)
    note(f, 'ALL OF JAPAN, 35 YEARS', 480, 150, 54, f.k(i, .2, .3))
    note(f, 'ABOUT 900,000', 480, 246, 66, f.k(i, .9, .3))
    note(f, 'THIS ISLAND', 1430, 150, 54, f.k(i, 1.2, .3), CREAM, RED)
    note(f, '1,000,000', 1430, 252, 80, f.k(i, 1.9, .3), CREAM, RED)


SHOTS = [('sixty', sixty), ('floor', floor), ('clay', clay), ('wet', wet), ('you', you), ('sponge', sponge), ('shrink', shrink), ('slow', slow), ('deep', deep_fall), ('empire', empire), ('choice', choice),
         ('blanket', blanket), ('towers', towers), ('pipe', pipe), ('fill', fill), ('pizza', pizza), ('race', race), ('straw', straw), ('grid', grid), ('million', million), ('japan', japan)]
