"""Three mountains go to sea, and the wrong number."""
from kit.draw import EARTH

from .things import *
from .isle import *
from .press import *
from .part1 import debris, far_terminal
from .part2 import CLAYBED, FLOOR, bed, diver, rays


def cell(p, x, y, r, h, t, full=0.):
    """A steel chamber, seen a little from above."""
    w = p.unit * 4
    sq = .24
    body = [(x - r, y + h)] + [(x - r, y)] + [(x + r * math.cos(a), y + r * sq * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 20)] + [(x + r, y + h)]
    p.poly(body, GREY, edge=INK, ew=w)
    with p.clip(body):
        for q in range(-7, 8):
            a = q / 7.6 * math.pi / 2
            p.line([(x + r * math.sin(a), y - r * sq), (x + r * math.sin(a), y + h)], mix_hex(GREY, INK, .5), p.unit * 3)
        p.box(x - r, y - r, x - r * .62, y + h, CREAM, .25)
        p.box(x + r * .5, y - r, x + r, y + h, INK, .22)
        for q in (.3, .68):
            p.line([(x + r * math.cos(a), y + h * q + r * sq * math.sin(a)) for a in np.linspace(math.pi, 2 * math.pi, 20)], RED, p.unit * 7)
    p.disc(x, y + h, r, mix_hex(GREY, INK, .55), squash=sq, edge=INK, ew=w)
    if full:
        p.disc(x, y + h - 2, r * .95, SAND, squash=sq, edge=INK, ew=p.unit * 2)
    p.disc(x, y + h, r, None, squash=sq, edge=CREAM, ew=p.unit * 2)


def wall(f, i):
    u = f.since(i)
    wash(f, 'day', -.04)
    f.view(0, 62, mix(4.6, 5.3, ss(u / 3)))
    mist(f, [(330, 250, 700, 4, 32, 2), (1500, 330, 700, 3, 30, 5)], CREAM, .9, 16)
    drop = mix(80, -18, ss((u - .2) / 2.2))
    with f.world() as p:
        row(p, -220, 220, 18, -80, f.t, PALE, 3, 60, 1.)
        for q, x in enumerate((-186, -136)):
            cell(p, x, -36, 27, 78, f.t, 1)
        row(p, -220, 220, 2, -80, f.t, BLUE, 4, 70, 1.4)
        cell(p, -74, -34, 33, 90, f.t, 1)
        x = 14 + 1.6 * math.sin(f.t * 1.3)
        cell(p, x, drop, 36, 92, f.t)
        for e in (-1, 0, 1):
            p.line([(x + e * 34, drop + 92), (42, 214)], INK, .9)
        splash(p, x, 2, 26, cl((u - 1.15) / 1.2), 5, 2.0)
        row(p, -220, 220, -12, -90, f.t, PRUS, 5, 80, 1.8)
        y = 2 + 1.2 * math.sin(f.t * 1.1)                                            # the crane ship
        p.poly([(76, y + 14), (230, y + 14), (230, y - 18), (84, y - 18)], RED, edge=INK, ew=.9)
        p.box(76, y + 9, 230, y + 16, INK)
        p.box(160, y + 16, 205, y + 44, CREAM, edge=INK, ew=.9)
        for q in range(4):
            p.box(164 + q * 10, y + 30, 171 + q * 10, y + 39, BLUE, edge=INK, ew=.6)
        lattice(p, (112, y + 16), (42, 218), 12, 14, OCHRE, .9)
        lattice(p, (150, y + 16), (118, 128), 8, 8, OCHRE, .7)
        p.line([(118, 128), (42, 218)], INK, 1.2)
        for q, a in enumerate((92, 102, 132)):
            man(p, a, y + 16, 9, q, -1, helmet=(OCHRE, CREAM, RED)[q], arms=((70, 90), (-98, -104)) if q == 0 else ((10, 20), (-98, -104)))
        man(p, -74, 58, 9, 3, 1, helmet=OCHRE, arms=((80 + 20 * math.sin(f.t * 6), 90), (80 + 20 * math.cos(f.t * 6), 96)))
        row(p, -220, 220, -32, -110, f.t, DEEP, 5, 70, 2.1)


def blocks(f, i):
    """Steel, rock, and the four-legged blocks."""
    u = f.since(i)
    wash(f, 'noon', -.02)
    f.view(mix(-30, 10, ss(u / 4)), 20, mix(7.2, 6.2, ss(u / 4)))
    b = ss((u - .9) / .5)
    with f.world() as p:
        sun(p, -96, 84, 13)
        row(p, -190, 190, 6, -90, f.t, BLUE, 2.6, 44, 1.2)
        row(p, -190, 190, -6, -100, f.t, PRUS, 3.4, 40, 1.7)
        for q in range(4):
            cell(p, 62 + q * 48, -50, 23, 82, f.t, 1)
        g = lambda x: mix(-58, 22, cl((x + 60) / 108)) * b + -60 * (1 - b)
        xs = np.linspace(-62, 52, 30)
        p.poly([(-62, -90)] + [(x, g(x)) for x in xs] + [(52, -90)], STONE, edge=INK, ew=.7)
        with p.clip([(-62, -90)] + [(x, g(x)) for x in xs] + [(52, -90)]):
            band(p, -62, 52, 24, -90, mix_hex(STONE, BROWN, .25), 'rock', 5, n=150, size=1.4, line=False)
        for a, c, e in np.random.default_rng(3).random((40, 3)):                     # the rock tumbles in
            v = (u - .7 - .7 * a) / .7
            if 0 < v < 1:
                x = -50 + 96 * c
                p.poly([(x + 5 * math.cos(k + 9 * v), mix(96, g(x), v * v) + 4 * math.sin(k + 9 * v)) for k in (0, 1.3, 2.6, 3.9, 5)], STONE, edge=INK, ew=.5)
        n = 0
        for lay in range(4):
            for q in range(9 - lay):
                n += 1
                x = -76 + q * 14.5 + lay * 9
                t0 = 1.9 + .052 * n
                v = cl((u - t0) / .4)
                if v > 0:
                    y = mix(-58, 30, cl((x + 68) / 112)) + 4 + lay * 7
                    tetra(p, x, mix(y + 70, y, v * v), 11.5, 47 * n + 80 * (1 - v), mix_hex(STONE, CREAM, .12 * (n % 3)))
        crane(p, 92, 32, 92, -62, lambda p, x, y: tetra(p, x, y - 9, 12, 20 * math.sin(f.t)), tone=RED, drop=.34 + .2 * math.sin(f.t * 1.2), t=f.t)
        man(p, 74, 32, 8, 1, -1, helmet=OCHRE, arms=((70, 92), (-98, -104)))
    c = int(np.interp(u, [1.9, 3.7], [0, 48000]) // 1000 * 1000)
    if c:
        big(f, i, f'{c:,}', 235, 180, CREAM, delay=1.9)


def legs(f, i):
    """A wave walks into the blocks and is taken apart."""
    u = f.since(i)
    wash(f, 'grey')
    v = ((u + .35) / 3.1) % 1
    f.view(0, 30, 7.4)
    with f.world() as p:
        row(p, -150, 150, 24, -80, f.t, '#6f97a3', 4, 60, 1.6)
        k = .30 + .55 * cl(v * 1.5)
        fade = 1 - ss((v - .52) / .16)
        if fade > .02:
            breaker(p, mix(-190, -62, ss(v / .5)), -14, 74 * (.30 + .70 * fade) * ss((v + .06) / .28), f.t, k, body=PRUS, foam=fade)
        g = lambda x: 12 + 50 * ss((x + 30) / 120)
        pile(p, -36, 150, g, 17, 5, STONE, -40)
        for q, (x, y) in enumerate(((-26, 12), (-6, 22), (14, 30), (34, 40), (-34, -6), (4, 2), (28, 14))):   # many small, harmless pieces
            splash(p, x, y, 21, cl((v - .42 - .035 * q) / .42), 20 + q, 1.0, 15)
        for q in range(11):                                                        # water runs back between the legs
            e = (f.t * .8 + q * .31) % 1
            x = -30 + q * 12
            p.line([(x - 8 * e, g(x) - 6 - 30 * e), (x - 8 * e - 4, g(x) - 14 - 30 * e)], FOAM, 2, ss((v - .5) / .1) * (1 - e))
        row(p, -150, 150, -14, -80, f.t, DEEP, 4, 54, 2.)
        for q in range(4):                                                         # gulls sit it out
            x = 62 + q * 19
            y = g(x) + 13
            p.poly(curve([(x - 5, y), (x - 2, y + 3.4), (x + 3, y + 3), (x + 4, y + 6), (x + 7, y + 5.4), (x + 5, y + 1), (x + 1, y - 1)], 4), CREAM, edge=INK, ew=.5)


def barge3(st, x, y, turn=0., s=1., load=SAND, w=1.4, wake=True):
    """A loaded barge with its pusher, from above."""
    c, d = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    q = lambda a, b, z=0.: (x + s * (a * c - b * d), y + s * (a * d + b * c), z * s)
    if wake:
        for e in (-1, 1):
            st.line([q(-170, 0), q(-420, e * 90)], FOAM, w * 1.6, .7)
    deck = [(-110, -34), (100, -34), (124, 0), (100, 34), (-110, 34)]
    for (a0, b0), (a1, b1) in zip(deck, deck[1:] + deck[:1]):
        st.poly([q(a0, b0, 0), q(a1, b1, 0), q(a1, b1, 16), q(a0, b0, 16)], RED, w=w)
    st.poly([q(a, b, 16) for a, b in deck], BROWN, w=w)
    st.poly([q(-100, -26, 16), q(92, -26, 16), q(60, 0, 44), q(-70, 0, 44)], load, w=w * .8)
    st.poly([q(-100, 26, 16), q(92, 26, 16), q(60, 0, 44), q(-70, 0, 44)], mix_hex(load, BROWN, .3), w=w * .8)
    st.poly([q(-170, -18, 10), q(-114, -18, 10), q(-114, 18, 10), q(-170, 18, 10)], DEEP, w=w)
    st.poly([q(-158, -11, 34), q(-126, -11, 34), q(-126, 11, 34), q(-158, 11, 34)], CREAM, w=w)


def ring_wall(st, z=14., w=2., gap=False, wide_=130.):
    """The wall alone, water inside."""
    m = wide_
    for x0, y0, x1, y1 in ((-HX, HY - m, HX, HY), (-HX, -HY, -HX + m, HY), (HX - m, -HY, HX, HY), (-HX, -HY, HX, -HY + m)):
        st.box(x0, y0, x1, y1, -10, z + 14, CREAM, STONE, mix_hex(STONE, INK, .25), w=w)


def ring(f, i):
    u = f.since(i)
    a = math.radians(mix(30, 62, ss(u / 4.6)))
    cam = Cam((13500 * math.sin(a), 13500 * math.cos(a), mix(5200, 6400, ss(u / 4))), (0, -300, 0), 42, (W / 2, 540))
    wash(f, 'dawn', .1)
    st = Stage(f, cam)
    st.ocean(PRUS, '#c79a86', f.t, 190)
    shore(st)
    st.poly([(-HX, -HY, 2), (HX, -HY, 2), (HX, HY, 2), (-HX, HY, 2)], BLUE, edge=None)
    r = np.random.default_rng(6)
    for b, d, e in r.random((60, 3)):
        x, y = -HX * .92 + 1.84 * HX * b, -HY * .86 + 1.72 * HY * d
        st.line([(x - 130 * e, y, 3), (x, y + 14, 3), (x + 150 * e, y, 3)], PALE, 2.4, .5 + .4 * math.sin(f.t + 9 * b))
    ring_wall(st)
    k = ss((u - .2) / 2.0)
    path = [(-HX, HY), (HX, HY), (HX, -HY), (-HX, -HY), (-HX, HY)]
    L = [2 * HX, 2 * HY, 2 * HX, 2 * HY]
    go, pts = k * sum(L), []
    for (x0, y0), (x1, y1), l in zip(path, path[1:], L):
        v = cl(go / l)
        pts += [(mix(x0, x1, q), mix(y0, y1, q), 60) for q in np.linspace(0, v, 12)]
        go -= l
        if go <= 0:
            break
    st.line(pts, RED, 11)
    x, y = cam((1500 + 30 * u, 200, 4))                                             # one rowing boat, very well protected
    p = st.p
    with p.at(x, y, 0, 1):
        p.poly(curve([(-58, -8), (-40, 16), (40, 16), (62, -12)], 5, False), WOOD, edge=INK, ew=4)
        p.c.scale(1, -1)
        man(p, -4, 0, 74, 0, 1, arms=((20 + 24 * math.sin(f.t * 4), 0), (-40, 10)), hat=OCHRE)
    big(f, i, '7 MILES OF WALL' if u < 2.7 else '0 ACRES OF LAND', 215, 140, CREAM, delay=.4)


def peaks(p, tone=(PINE, '#4d7a7c', '#7fa3a5'), cut=0., y=-240.):
    """Three mountains. cut: how much of their tops is gone."""
    M = [(-560, 360, 470, 0), (60, 470, 560, 1), (640, 330, 460, 2)]
    out = []
    for x, h, w, n in (M[1], M[0], M[2]):
        pts = [(x - w, y), (x - w * .62, y + h * .30), (x - w * .34, y + h * .62), (x - w * .12, y + h * .95), (x + w * .02, y + h), (x + w * .16, y + h * .92), (x + w * .40, y + h * .58), (x + w * .68, y + h * .26), (x + w, y)]
        pts = curve(pts, 8, False)
        lim = y + h * (1 - .72 * cut)
        pts = [(a, min(b, lim + 6 * math.sin(a * .05))) for a, b in pts]
        out.append((pts, tone[n], x, h, w, lim))
    return out


def need(f, i):
    u = f.since(i)
    wash(f, 'dawn', -.03)
    f.view(0, 0, mix(1.0, 1.08, ss(u / 3)))
    with f.world() as p:
        sun(p, 420, 230, 96)
        for n, (pts, tone, x, h, w, lim) in enumerate(peaks(p)):
            p.poly(pts, p.shade(0, -240 + h, 0, -240, [(0, tone), (.55, mix_hex(tone, LEAF, .4)), (1, CREAM)]), edge=INK, ew=6)
            for q in range(26):                                                    # tree strokes
                v = (q * 7 % 26) / 26
                xx = x - w * .7 + 1.4 * w * v
                top = np.interp(xx, [a for a, _ in pts], [b for _, b in pts])
                for e in range(3):
                    yy = top - 36 - e * 70 - 20 * (q % 3)
                    if yy > -200:
                        p.poly([(xx - 15, yy), (xx, yy + 34), (xx + 15, yy)], mix_hex(tone, INK, .35), edge=INK, ew=3)
            k = ss((u - .45 - .18 * n) / .4)
            if k:
                cut = [(a, b + 16) for a, b in pts if b > -240 + h * .36]
                m = max(2, int(len(cut) * k))
                p.line(cut[:m], RED, 11, 1, dash=[30, 20])
                if k >= 1:
                    p.line([cut[0], cut[-1]], RED, 11, 1, dash=[30, 20])
        bars(p, -380 + 9 * f.t, -180, 900, CREAM, 3, 4, 42, .95)
        bars(p, 560 - 7 * f.t, -130, 800, CREAM, 5, 3, 40, .95)
        sea(p, -1000, 1000, [(-250, 6, 200, PALE), (-300, 10, 240, BLUE), (-370, 12, 260, PRUS)], f.t, -600)
        x = mix(-900, -430, ss(u / 3))                                               # somebody comes for them
        barge(p, x, -342, 1.25, full=0, t=f.t)
        row(p, -1000, 1000, -400, -700, f.t, DEEP, 12, 230, 1.8)
        for q in range(5):
            gx, gy = -80 + q * 90 + 40 * u, 300 + 30 * math.sin(q * 2 + u)
            w = 12 * math.sin(f.t * 8 + q)
            p.line([(gx - 34, gy + w), (gx, gy), (gx + 34, gy + w)], INK, 5)


def dig(f, i):
    """The mountain comes down in steps and leaves on a belt."""
    u = f.since(i)
    wash(f, 'noon')
    f.view(mix(-20, 20, ss(u / 4)), 20, 6.0)
    with f.world() as p:
        back = curve([(-190, 0), (-150, 70), (-110, 96), (-70, 60), (-20, 84), (30, 50), (80, 0)], 8, False)
        p.poly(back, '#7fa3a5', edge=INK, ew=.9)
        steps = [(-190, 96), (-120, 96), (-116, 72), (-78, 72), (-74, 48), (-34, 48), (-30, 24), (22, 24), (26, 0), (26, -90), (-190, -90)]
        p.poly(steps, '#c98a55', edge=INK, ew=1)
        with p.clip(steps):
            for q in range(13):
                y = -60 + q * 13
                p.line([(x, y + 4 * math.sin(x * .05 + q)) for x in range(-190, 30, 8)], (BROWN, SAND, PEACH)[q % 3], 2.2, .8)
        p.poly(curve([(-190, 96), (-176, 108), (-150, 104), (-120, 96)], 5, False), PINE, edge=INK, ew=.9)
        for q in range(5):
            x = -184 + q * 14
            p.poly([(x - 5, 100), (x, 118), (x + 5, 100)], PINE, edge=INK, ew=.8)
        for n, (x, y, t0) in enumerate(((-98, 74, .25), (-54, 50, .95), (-134, 98, 1.6))):       # blasts
            v = u - t0
            if 0 < v < 1.5:
                for q in range(13):
                    a = math.radians(20 + 11 * q)
                    d = 34 * eo(v * 1.5)
                    p.disc(x + d * math.cos(a) * (.5 + .1 * (q % 5)), y + d * math.sin(a) * (.4 + .12 * (q % 4)) + 5, 11 * eo(v * 2) * (1 - .25 * (q % 3)), (CREAM, SAND, PEACH)[q % 3], 1 - ss((v - .7) / .8), edge=INK, ew=.7)
                debris(p, x, y, v, 26, 62, 3.4, (BROWN, SAND, STONE), 5 + n, 60)
        digger(p, -96, 72, 1.05, 1, .5 + .5 * math.sin(f.t * 1.8))
        truck(p, mix(-76, -40, (u * .22) % 1), 48, 1.0, 1, f.t)
        digger(p, 2, 24, 1.15, -1, .5 + .5 * math.sin(f.t * 1.6 + 2))
        p.poly([(6, 24), (34, 24), (30, 46), (10, 46)], GREY, edge=INK, ew=.8)           # crusher
        for q in range(4):
            p.disc(13 + q * 5, 48 + 2 * abs(math.sin(f.t * 9 + q)), 2.6, SAND, edge=INK, ew=.5)
        a, b = (28, 30), (126, 52)                                                    # the belt
        p.line([a, b], INK, 6.5)
        p.line([a, b], GREY, 4.2)
        for q in range(22):
            v = (f.t * .32 + q / 22) % 1
            p.disc(mix(a[0], b[0], v), mix(a[1], b[1], v) + 4.2, 2.4, (SAND, BROWN, STONE)[q % 3], edge=INK, ew=.5)
        for x in (56, 92, 122):
            y = mix(a[1], b[1], (x - a[0]) / (b[0] - a[0]))
            p.line([(x, y - 3), (x - 4, -60)], INK, 2)
            p.line([(x, y - 3), (x + 4, -60)], INK, 2)
        row(p, 26, 220, 2, -100, f.t, BLUE, 2.2, 40, 1.3)
        for q in range(16):                                                           # falls into the barge
            v = (f.t * 1.3 + q / 16) % 1
            p.disc(127 + 9 * v + 3 * math.sin(q * 3), 50 - 34 * v * v, 1.9, SAND, edge=INK, ew=.4)
        barge(p, 136, 2 + .8 * math.sin(f.t), .46, load=SAND, full=.25 + .6 * cl(u / 4), t=f.t, tug=False)
        row(p, 26, 220, -14, -100, f.t, PRUS, 2.6, 46, 1.7)


def barges(f, i):
    """The bay full of them."""
    u = f.since(i)
    a = mix(0, 1, ss(u / 3.2))
    cam = Cam((mix(5200, 3000, a), mix(5200, 7600, a), mix(900, 2900, a)), (-1500, -3600, 0), 46, (W / 2, 520))
    wash(f, 'day', .08)
    st = Stage(f, cam)
    st.ocean(PRUS, PALE, f.t, 170)
    shore(st)
    n = int(np.interp(u, [.05, 1.7], [4, 86]))
    spots = []
    for q in range(86):
        lane = q % 7
        x = -6400 + lane * 1500 + 260 * math.sin(q * 1.9)
        y = -13500 + (q // 7) * 1500 + 330 * math.sin(q * 2.7) + 420 * u
        spots.append((x, y, q))
    for x, y, q in sorted(spots, key=lambda s: -np.hypot(s[0] - cam.e[0], s[1] - cam.e[1])):
        if (q * 37 % 86) < n and np.hypot(x - cam.e[0], y - cam.e[1]) > 700:
            barge3(st, x, y, 90 + 5 * math.sin(q), 3.5, (SAND, STONE, '#c98a55')[q % 3], w=2)
    mist(f, [(300, 260, 600, 3, 26, 2), (1500, 220, 700, 3, 26, 5)], CREAM, .85, 16)
    big(f, i, str(n), 260, 230, CREAM, sub='BARGES')


def hull(p, k, t, load=1.):
    """A barge cut across. k opens the two halves at the keel. 62 wide, waterline y 0."""
    for s in (-1, 1):
        with p.at(s * 31, 15, s * 27 * k):
            q = [(0, 0), (-s * 31, 0), (-s * 31, -1), (-s * 27, -23), (-s * 4, -27), (0, -23)]
            inner = [(-s * 7, 0), (-s * 31, 0), (-s * 30.6, -3), (-s * 7, -20)]
            p.poly([(0, 0), (-s * 7, 0), (-s * 7, -19), (-s * 31, -24), (-s * 31, -28), (-s * 4, -28), (0, -23)], RED, edge=INK, ew=.7)
            p.box(-s * 7, -1.5, 0, 1.5, OCHRE, edge=INK, ew=.6)


def rocks(p, pts, s, t=0., seed=1, tones=(STONE, BROWN, SAND, '#c98a55')):
    r = np.random.default_rng(seed)
    for (x, y), (a, b, c) in zip(pts, r.random((len(pts), 3))):
        q = s * (.5 + .9 * a)
        o = 6.28 * b + t * (c - .5) * 4
        p.poly([(x + q * math.cos(o + k) * (1, .8, .95, .85, .9)[j], y + q * math.sin(o + k) * (1, .8, .95, .85, .9)[j]) for j, k in enumerate((0, 1.2, 2.5, 3.7, 5.0))], tones[int(c * len(tones))], edge=INK, ew=p.unit * 2.6)


def opens(f, i):
    u = f.since(i)
    k = ss((u - 1.9) / .8)
    d = max(0, u - 2.05)
    wash(f, 'noon', .0)
    f.view(0, mix(6, -14, ss((u - 1.7) / 1.4)), mix(12.6, 10.4, ss((u - 1.7) / 1.4)))
    f.shake(5 * max(0, 1 - abs(u - 2.3) * 1.6))
    with f.world() as p:
        sun(p, -62, 42, 9)
        bars(p, 44 + f.t, 38, 50, CREAM, 3, 3, 3, .9)
        p.poly([(-110, 0), (110, 0), (110, -90), (-110, -90)], p.shade(0, 0, 0, -70, [(0, '#4f93ae'), (.5, BLUE), (1, PRUS)]))
        rays(p, -100, 100, 0, -80, f.t, .10)
        rise = 4 * ss(d / 1.0)
        r = np.random.default_rng(2)
        pts = []
        for a, b, c in r.random((150, 3)):
            x = (a - .5) * 44 * (1 - .18 * b)
            y = -11 + 34 * b * (1 - .5 * (abs(a - .5) * 2) ** 2)
            v = max(0, d - .55 * b - .10 * c)
            x = x * (1 - .55 * ss(v / .3)) + x * 1.1 * v * (.3 + c * .5)
            pts.append((x, y + (rise if v <= 0 else 0) - 50 * v ** 1.5 - 8 * v))
        with p.at(0, rise):
            for s in (-1, 1):
                p.poly([(s * 24, -6), (s * 31, -6), (s * 31, 10), (s * 24, 10)], RED) if False else None
        rocks(p, pts, 2.6, d)
        with p.at(0, rise):
            hull(p, k, f.t)
            p.box(26, 16.5, 38, 18, INK)
            p.box(-38, 16.5, -26, 18, INK)
            man(p, 32, 18, 7.6, 1, -1, helmet=OCHRE, arms=((30 + 20 * ss(math.sin(f.t * 2)), 110), (-98, -104)))      # he drinks his tea
            p.box(28.6, 24.6, 29.8, 26.2, CREAM, edge=INK, ew=.25)
            man(p, -32, 18, 7.6, 0, 1, helmet=CREAM, arms=((-60, 30), (-60, 20)))
        for q in range(6):
            fish(p, -80 + ((q * 29 + f.t * (8 + 30 * k)) % 160), -24 - 6 * q, 2, 1, (OCHRE, CREAM, RED)[q % 3], f.t + q)
        row(p, -110, -29 - 3 * k, .6, -.6, f.t, BLUE, 1.3, 22, 1.4, stripes=0)
        row(p, 29 + 3 * k, 110, .6, -.6, f.t, BLUE, 1.3, 22, 1.4, stripes=0)
        if d:
            bubbles(p, 0, -60, 26, 56, 50, 1.1, f.t)


def fall(f, i):
    """From the sea floor, looking up."""
    u = f.since(i)
    f.img[:] = bgr(DEEP)
    p = screen(f)
    c = p.c
    g = C.RadialGradient(W / 2, 430, 20, W / 2, 430, 1050)
    for s, t, a in ((0, '#d8efe6', 1), (.16, '#8fc3c6', 1), (.42, BLUE, 1), (.75, PRUS, 1), (1, DEEP, 1)):
        g.add_color_stop_rgba(s, *col(t, a))
    c.set_source(g)
    c.paint()
    for q in range(14):                                                            # light in rings on the surface
        r = 60 + 62 * q
        pts = [(W / 2 + r * (1 + .03 * math.sin(a * 7 + f.t * 2 + q)) * math.cos(a), 430 + r * .62 * (1 + .03 * math.sin(a * 5 + q)) * math.sin(a)) for a in np.linspace(0, 6.3, 60)]
        p.line(pts, ICE, 3, .30 * (1 - q / 15))
    x, y = W / 2, 400                                                                # the belly of the ship
    for s in (-1, 1):
        o = 46 + 30 * ss(u / .6)
        p.poly([(x + s * o, y - 250), (x + s * 200, y - 210), (x + s * 226, y), (x + s * 200, y + 230), (x + s * o, y + 260)], RED, edge=INK, ew=8)
        for q in range(-4, 5):
            p.line([(x + s * o, y + q * 54), (x + s * 212, y + q * 48)], INK, 4)
    r = np.random.default_rng(6)
    items = []
    for a, b, d, e in r.random((120, 4)):
        v = (a + f.t * .55) % 1
        z = 1 - v                                                                    # 1 far, 0 at the lens
        s = 1 / (z * 9 + .55)
        an = 6.28 * b
        rad = (20 + 50 * d) + 1150 * d * v ** 2.2
        items.append((z, x + (d - .5) * 70 * (1 - v) + rad * math.cos(an) * v * 1.25, y + 190 * (b - .5) * (1 - v) + rad * .8 * math.sin(an) * v, 64 * s * (.5 + e), an, e))
    for z, sx, sy, s, an, e in sorted(items, reverse=True):
        o = an + f.t * 2 * (e - .5)
        pts = [(sx + s * math.cos(o + k) * m, sy + s * math.sin(o + k) * m) for k, m in ((0, 1), (1.1, .82), (2.2, 1), (3.3, .8), (4.3, .95), (5.3, .85))]
        tone = mix_hex((STONE, BROWN, '#c98a55', SAND)[int(e * 4)], PRUS, .5 * z)
        p.poly(pts, tone, edge=INK, ew=2 + 4 * (1 - z))
        p.poly([pts[0], pts[1], (sx, sy)], mix_hex(tone, CREAM, .35), .8)
    for q in range(9):                                                               # the fish leave
        a = q * .7 + .3
        d = 330 + 460 * eo(u / 1.8) + 30 * math.sin(f.t * 3 + q)
        fx, fy = x + d * 1.25 * math.cos(a), y + 60 + d * .75 * math.sin(a)
        with p.at(fx, fy, 0, 1):
            c.scale(1, -1)
            fish(p, 0, 0, 40, 1 if math.cos(a) > 0 else -1, (OCHRE, CREAM, RED)[q % 3], f.t * 2 + q)


def even(f, i):
    """One heap on the wrong side."""
    u = f.since(i)
    wash(f, 'day', .06)
    k = ss((u - .5) / 2.4)
    f.view(0, -56, 5.2)
    lean = lambda x: -34 * k * ss((x + 30) / 120) * (1 - ss((x - 128) / 60)) + 9 * k * math.exp(-((x - 172) / 20) ** 2) + 5 * k * math.exp(-((x + 70) / 30) ** 2)
    with f.world() as p:
        p.poly([(-200, 0), (200, 0), (200, -140), (-200, -140)], p.shade(0, 0, 0, -64, [(0, '#4f93ae'), (.5, BLUE), (1, PRUS)]))
        rays(p, -190, 190, 0, FLOOR, f.t, .1)
        fl = lambda x: FLOOR + lean(x)
        band(p, -200, 200, fl, CLAYBED, CLAY, 'clay', 6, n=100, size=1.2)
        for q in range(-11, 12):                                                     # the straws lean too
            x = q * 17
            b_ = x - 10 * k * ss((x + 30) / 120)
            p.poly([(x - 2.4, fl(x)), (x + 2.4, fl(x)), (b_ + 2.4, CLAYBED), (b_ - 2.4, CLAYBED)], SAND, edge=INK, ew=.5)
        band(p, -200, 200, CLAYBED, -170, mix_hex(SAND, BROWN, .25), 'sand', 9, n=100)
        h = lambda x: 16 + 40 * k * math.exp(-((x - 84) / 46) ** 2)
        xs = np.linspace(-150, 170, 50)
        body = [(-168, fl(-168))] + [(x, fl(x) + h(x)) for x in xs] + [(188, fl(188))] + [(x, fl(x)) for x in xs[::-1]]
        p.poly(body, mix_hex(BROWN, STONE, .4), edge=INK, ew=.9)
        with p.clip(body):
            band(p, -170, 190, 20, -110, mix_hex(BROWN, STONE, .4), 'rock', 4, n=150, size=1.3, line=False)
        p.poly(body, None, edge=INK, ew=.9)
        barge(p, 84, 1, .56, full=1 - .7 * k, t=f.t)
        rocks(p, [(84 + 26 * math.sin(q * 2.3), mix(-8, FLOOR + 20, (f.t * .9 + q / 15) % 1)) for q in range(15)], 3, f.t, 4)
        row(p, -200, 200, 0, -3, f.t, BLUE, 1.8, 32, 1.3, stripes=0)
        g = f.k(i, 1.7, .3)
        with p.at(-78, fl(-78) + h(-78) + 11, 0, 1):                                                    # a spirit level
            a = -11 * k
            with p.at(0, 0, a):
                p.box(-52, -9, 52, 9, OCHRE, edge=INK, ew=1, r=3)
                p.box(-16, -5, 16, 5, LEAF, edge=INK, ew=.9, r=4)
                p.line([(-5, -5), (-5, 5)], INK, .8)
                p.line([(5, -5), (5, 5)], INK, .8)
                p.disc(-11 * k, 0, 4, CREAM, edge=INK, ew=.8, squash=.9)
    big(f, i, 'CROOKED', 240, 150, CREAM, delay=1.5)


def radio(f, i):
    """Lines in the air cross where the rock has to fall."""
    u = f.since(i)
    f.img[:] = bgr(PRUS)
    k = ss((u - .2) / 2.0)
    f.view(0, 0, mix(1.0, 1.28, ss((u - 1.6) / 1.5)), mid=H / 2)
    tx, ty = 130, 60
    masts = [(-700, -470), (620, -500)]
    with f.world() as p:
        ripples(p, -1000, 1000, -560, 560, f.t, 60, PALE, 4, .4, 60)
        land = curve([(-1100, -360), (-760, -380), (-420, -470), (0, -430), (380, -450), (700, -380), (1100, -420), (1100, -700), (-1100, -700)], 8)
        p.poly(land, LEAF, edge=INK, ew=7)
        p.line([(-820, -240), (900, -240), (900, 400), (-820, 400), (-820, -240)], CREAM, 22)
        p.line([(-820, -240), (900, -240), (900, 400), (-820, 400), (-820, -240)], INK, 3)
        for gx in range(-820, 901, 172):
            p.line([(gx, -240), (gx, 400)], PALE, 2.5, .5)
        for gy in range(-240, 401, 128):
            p.line([(-820, gy), (900, gy)], PALE, 2.5, .5)
        for n, (mx, my) in enumerate(masts):
            d0 = math.hypot(tx - mx, ty - my)
            a0 = math.atan2(ty - my, tx - mx)
            for q in range(9):
                v = (f.t * .4 + q / 9) % 1
                r = 1500 * v
                a = np.linspace(a0 - .5, a0 + .5, 30)
                p.line([(mx + r * math.cos(w), my + r * math.sin(w)) for w in a], (GOLD, ROSE)[n], 5, .8 * (1 - v))
            a = np.linspace(a0 - .34, a0 + .34, 40)
            p.line([(mx + d0 * math.cos(w), my + d0 * math.sin(w)) for w in a], (GOLD, ROSE)[n], 11)
        for n, (mx, my) in enumerate(masts):
            lattice(p, (mx - 0, my - 20), (mx, my + 210), 54, 7, RED, 3)
            p.disc(mx, my + 214, 17, GOLD, edge=INK, ew=5)
        x, y = mix(-640, tx, k), mix(330, ty, k) + 5 * math.sin(f.t * 2) * (1 - k)
        turn = mix(-34, 0, k)
        with p.at(x, y, turn):                                                         # barge from above
            p.line([(-150, 0), (-320, 50)], FOAM, 6, 1 - k)
            p.line([(-150, 0), (-320, -50)], FOAM, 6, 1 - k)
            p.poly([(-120, -40), (100, -40), (136, 0), (100, 40), (-120, 40)], RED, edge=INK, ew=6)
            p.poly([(-104, -28), (92, -28), (116, 0), (92, 28), (-104, 28)], SAND, edge=INK, ew=4)
            for q in range(18):
                p.disc(-90 + (q * 41 % 180), -18 + (q * 23 % 38), 5, mix_hex(SAND, BROWN, .6))
            p.box(-176, -22, -124, 22, DEEP, edge=INK, ew=5)
            p.box(-162, -14, -136, 14, CREAM, edge=INK, ew=4)
        on = ss((u - 2.0) / .3)
        for r in (34, 92, 160):
            p.disc(tx, ty, r * (1 + .03 * math.sin(f.t * 5)), None, .35 + .65 * on, edge=CREAM, ew=7)
        for a in range(4):
            c_, s_ = math.cos(a * math.pi / 2), math.sin(a * math.pi / 2)
            p.line([(tx + 130 * c_, ty + 130 * s_), (tx + 200 * c_, ty + 200 * s_)], CREAM, 8, .35 + .65 * on)
    note(f, 'WITHIN 3 FEET', 420, 250, 76, on, CREAM, RED)


def belt(f, i):
    """Too shallow for ships: a long arm throws the sand ashore."""
    u = f.since(i)
    wash(f, 'noon', .02)
    f.view(mix(-16, 16, ss(u / 3.5)), 34, 6.0)
    with f.world() as p:
        sun(p, 110, 92, 13)
        bars(p, -60 + 2 * f.t, 100, 120, CREAM, 4, 4, 6, .9)
        row(p, -190, 190, 8, -90, f.t, PALE, 2, 50, 1.)
        top = lambda x: 4 + 26 * ss((x - 6) / 50) + 7 * math.sin(x * .09) * ss((x - 20) / 40)
        xs = np.linspace(-12, 200, 50)
        pour = (58, 62)
        hill = lambda x: top(x) + (16 + 9 * cl(u / 3)) * math.exp(-((x - 60) / 21) ** 2)
        row(p, -190, 190, 0, -90, f.t, BLUE, 2.8, 44, 1.5)
        beach_ = [(-70, -90), (-30, -14)] + [(x, hill(x)) for x in xs] + [(200, -90)]
        p.poly(beach_, SAND, edge=INK, ew=1)
        with p.clip(beach_):
            band(p, -70, 200, 60, -60, SAND, 'sand', 4, n=170, size=1.3, line=False)
        ship = (-112, 2 + .8 * math.sin(f.t))
        x, y = ship
        p.poly([(x - 76, y + 16), (x + 74, y + 16), (x + 84, y + 21), (x + 74, y - 14), (x - 72, y - 14)], PINE, edge=INK, ew=1)
        p.box(x - 78, y + 11, x + 78, y + 17, INK)
        p.poly([(x - 66, y + 17), (x - 50, y + 31), (x - 20, y + 34), (x + 6, y + 17)], SAND, edge=INK, ew=.9)
        p.box(x + 34, y + 17, x + 66, y + 38, CREAM, edge=INK, ew=1)
        for q in range(3):
            p.box(x + 37 + q * 9, y + 25, x + 43 + q * 9, y + 33, BLUE, edge=INK, ew=.6)
        a, b = (x - 6, y + 24), (56, 92)
        for c_, w in ((INK, 9), (RED, 6.4)):
            p.line([a, b], c_, w)
        p.line([(x + 20, y + 17), (x + 40, 104), b], INK, 1.4)
        p.line([(x + 40, 104), a], INK, 1.4)
        lattice(p, (x + 24, y + 17), (x + 40, 104), 8, 8, OCHRE, .8)
        for q in range(30):
            v = (f.t * .5 + q / 30) % 1
            p.disc(mix(a[0], b[0], v), mix(a[1], b[1], v) + 3.6, 2.5, (SAND, BROWN, CREAM)[q % 3], edge=INK, ew=.5)
        for q in range(46):                                                             # the throw
            v = (f.t * 1.0 + q * .377) % 1
            s = 1 + .5 * ((q * 7) % 5) / 5
            p.disc(b[0] + 6 * v * s + 4 * math.sin(q), b[1] - 42 * v * v, 1.6 * s, (SAND, mix_hex(SAND, BROWN, .4), CREAM)[q % 3], edge=INK, ew=.35)
        f_ = f.t
        dozer(p, mix(150, 108, (f_ * .12) % 1), top(128) + 1, 1.15, -1, f_)
        man(p, 92, top(92) + 2, 8, 1, -1, helmet=OCHRE, arms=((60, 84), (-98, -104)))
        row(p, -190, 190, -24, -110, f.t, PRUS, 3, 40, 1.8)


def yards(f, i):
    """All of it in one heap, behind a city."""
    u = f.since(i)
    wash(f, 'dusk', -.05)
    k = ss((u - .1) / 2.3)
    f.view(0, 640, mix(.66, .54, k))
    with f.world() as p:
        sun(p, -1050, 560, 170, '#e8633c')
        h = 1430 * k ** .6
        r = 2040 * k ** .6
        cone = [(520 - r, 0), (520 - r * .5, h * .49), (520 - r * .06, h * .97), (520 + r * .05, h * .97), (520 + r * .5, h * .5), (520 + r, 0)]
        p.poly(curve(cone, 6, False), '#c98a55', edge=INK, ew=9)
        with p.clip(curve(cone, 6, False)):
            p.poly([(520, h * 1.1), (520 + r, 0), (520 + r * .2, 0), (550, h * .5)], BROWN, .75)
            for a, b, c in np.random.default_rng(4).random((240, 3)):
                y = h * b
                x = 520 + r * (1 - b) * (2 * a - 1)
                s = 9 + 16 * c
                p.poly([(x - s, y), (x - s * .2, y + s * .7), (x + s, y + s * .1), (x + s * .3, y - s * .6)], (SAND, BROWN, STONE)[int(3 * c)], edge=INK, ew=3)
            for n in range(40):
                v = (f.t * .6 + n * .29) % 1
                s = 1 if n % 2 else -1
                p.disc(520 + s * r * v, h * (1 - v), 13, SAND, edge=INK, ew=3)
        for n in range(22):                                                             # it comes down from above
            v = (f.t * 1.5 + n / 22) % 1
            p.disc(520 + 26 * math.sin(n * 2.2), mix(1900, h, v), 18, (SAND, '#c98a55')[n % 2], 1 - ss((u - 2.5) / .4), edge=INK, ew=4)
        rr = np.random.default_rng(14)
        for n in range(44):
            x = -1800 + n * 84
            b = 90 + 420 * rr.random() ** 2.2
            w = 30 + 22 * rr.random()
            p.box(x - w, -20, x + w, b, (PRUS, DEEP, '#3d5876', '#54405a')[n % 4], edge=INK, ew=5)
            for a in range(int(b // 34)):
                for e in (-.5, 0, .5):
                    if rr.random() > .4:
                        p.box(x + e * w - 6, 10 + a * 34, x + e * w + 6, 26 + a * 34, GOLD)
        p.box(-1900, -400, 1900, -18, '#2c3a4e', edge=INK, ew=6)
        for n in range(9):
            truck(p, -1700 + ((n * 430 + 260 * f.t) % 3600), -150, 7.5, 1, f.t, load=SAND, tone=(RED, PINE, BLUE)[n % 3])
    c = int(np.interp(u, [.1, 2.5], [0, 230]))
    note(f, f'{c} MILLION+', 440, 220, 96, ss(u / .3), CREAM, RED)
    note(f, 'CUBIC YARDS', 440, 342, 60, f.k(i, .4, .3))


@functools.lru_cache(2)
def _land(n=900):
    """Land or sea of the whole world, from the kit's map, cleaned up for a wood block."""
    src = EARTH[max(EARTH)]
    b, g, r = [v.astype(np.int16) for v in cv2.split(src)]
    m = ((r + g) * .5 > b + 2).astype(np.uint8) * 255
    return cv2.GaussianBlur(cv2.medianBlur(m, 9), (0, 0), 3)


@functools.lru_cache(2)
def _sphere(R):
    y, x = np.mgrid[-R:R, -R:R].astype(np.float32) / R
    z2 = 1 - x * x - y * y
    return x, y, np.sqrt(np.clip(z2, 0, 1)), z2


def globe(f, cx, cy, R, lon, lat=.35):
    """A printed earth: flat blue, flat land, one key line."""
    R = int(R)
    x, y, z, z2 = _sphere(R)
    Y, Z = -y * math.cos(lat) + z * math.sin(lat), y * math.sin(lat) + z * math.cos(lat)
    la, lo = np.arcsin(np.clip(Y, -1, 1)), np.arctan2(x, Z) + lon
    m = _land()
    h, w = m.shape
    u = ((lo / (2 * math.pi) + .5) % 1 * (w - 1)).astype(np.float32)
    v = ((.5 - la / math.pi) * (h - 1)).astype(np.float32)
    land = cv2.remap(m, u, v, cv2.INTER_LINEAR)
    img = np.empty((2 * R, 2 * R, 3), np.float32)
    k = (land.astype(np.float32) / 255 > .5)[..., None]
    shade = np.clip((x * .5 + y * .6 + .35) * 1.2, 0, 1)[..., None]
    sea_, soil = np.float32(bgr(BLUE)), np.float32(bgr(LEAF))
    dark, soild = np.float32(bgr(DEEP)), np.float32(bgr(PINE))
    img = np.where(k, soil + (soild - soil) * (shade > .55), sea_ + (dark - sea_) * (shade * .8))
    e = cv2.Canny((land > 127).astype(np.uint8) * 255, 50, 150)
    img[cv2.dilate(e, np.ones((3, 3), np.uint8)) > 0] = bgr(INK)
    a = np.clip(z2 * R * .5, 0, 1)[..., None]
    f._bake()
    x0, y0 = int(cx - R), int(cy - R)
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(W, x0 + 2 * R), min(H, y0 + 2 * R)
    if X1 > X0 and Y1 > Y0:
        q = (slice(Y0 - y0, Y1 - y0), slice(X0 - x0, X1 - x0))
        f.img[Y0:Y1, X0:X1] = (f.img[Y0:Y1, X0:X1] * (1 - a[q]) + img[q] * a[q]).astype(np.uint8)
    screen(f).disc(cx, cy, R, None, edge=INK, ew=6)


def earth(f, i):
    u = f.since(i)
    wash(f, 'night', .1)
    stars(f, 130, 6, 1.)
    cx, cy, R = W / 2, 560, 330
    turns = 4 * ss((u - .8) / 2.9)
    total, lead = 620, int(620 * turns / 4)
    lon = -2.4 + .25 * u
    spots = []
    for n in range(lead):                                                            # a spiral of trucks
        a = n / total * 4 * 2 * math.pi
        y = mix(.66, -.70, n / total)
        r = math.sqrt(max(0, 1 - y * y)) * 1.10
        x, z = r * math.sin(a), r * math.cos(a)
        Y, Z = y * 1.10 * math.cos(.35) - z * math.sin(.35), y * 1.10 * math.sin(.35) + z * math.cos(.35)
        spots.append((Z, cx + R * x, cy - R * Y, a, n))
    p = screen(f)

    def line(front):
        p = screen(f)
        for Z, x, y, a, n in spots:
            if (Z > 0) != front:
                continue
            s = 4.6 + 2.6 * (Z + 1) / 2
            tone = (RED, OCHRE, CREAM)[n % 3]
            if not front:
                tone = mix_hex(tone, NIGHT, .55)
            k = math.cos(a) if abs(math.cos(a)) > .3 else .3
            p.box(x - s * 1.5 * abs(k), y - s, x + s * 1.5 * abs(k), y + s, tone, edge=INK, ew=2)
    line(False)
    globe(f, cx, cy, R, lon)
    line(True)
    p = screen(f)
    with f.world() as _:
        pass
    f.view(0, 0, 1)
    with f.world() as p:                                                             # and one of them close up
        x = mix(-1300, -560, eo(u / 1.2))
        p.poly([(-1000, -330), (-420, -330), (-360, -600), (-1000, -600)], INK) if False else None
        truck(p, x - 60, -300 + 5 * abs(math.sin(f.t * 9)), 13, 1, f.t)
    n = max(1, min(4, int(turns + .15)))
    if turns > .2:
        big(f, i, f'{n}x', 300, 1, CREAM) if False else None
        note(f, f'{n}x AROUND' if n > 1 else 'ONCE AROUND', 1540, 250, 80, 1, CREAM, RED)


def island(f, i):
    """It comes up like an animal, water running off its back."""
    u = f.since(i)
    k = ss((u - .05) / 2.1)
    wash(f, 'dawn', .05)
    f.view(0, 0, mix(1.14, 1.0, ss(u / 3.5)))
    f.shake(6 * (1 - k) * ss(u / .4))
    with f.world() as p:
        for q in range(18):                                                            # rays
            a = math.pi * q / 18 + .03 * u
            p.poly([(0, -40), (1500 * math.cos(a), -40 + 1500 * math.sin(a)), (1500 * math.cos(a + .09), -40 + 1500 * math.sin(a + .09))], GOLD, .34 * k)
        sun(p, 0, mix(-60, 120, k), 210)
        bars(p, -640 + 12 * f.t, 260, 560, CREAM, 3, 4, 34, .95)
        bars(p, 660 - 10 * f.t, 310, 520, CREAM, 5, 3, 32, .95)
        row(p, -1000, 1000, -70, -600, f.t, '#c77a5c', 7, 200, 1.)
        y = mix(-420, -96, k)
        top = curve([(-760, y - 20), (-700, y + 26), (-420, y + 50), (-100, y + 62), (260, y + 56), (560, y + 34), (700, y + 20), (770, y - 24)], 8, False)
        body = [(-860, -700)] + top + [(880, -700)]
        p.poly(body, SAND, edge=INK, ew=7)
        with p.clip(body):
            band(p, -900, 900, y + 80, y - 60, SAND, 'sand', 5, n=150, size=2, line=False)
            band(p, -900, 900, lambda x: y - 34 + 8 * math.sin(x * .02), -700, '#b98a5c', 'rock', 6, n=150, size=2.6)
        wet_ = (1 - .55 * k)
        for q in range(27):                                                             # waterfalls
            x = -770 + q * 59
            h0 = np.interp(x, [a for a, _ in top], [b for _, b in top]) - 30
            w = 12 + 12 * ((q * 7) % 5) / 5
            if h0 > -230:
                p.poly([(x - w, h0), (x + w, h0), (x + w * 1.4, -260), (x - w * 1.4, -260)], BLUE, .9 * wet_, edge=INK, ew=3)
                for e in range(4):
                    v = (f.t * 1.7 + e / 4 + q * .17) % 1
                    yy = mix(h0, -250, v)
                    p.line([(x + w * .4 * math.sin(e * 2), yy), (x + w * .4 * math.sin(e * 2), yy - 26)], FOAM, 5, wet_)
        row(p, -1000, 1000, -226, -600, f.t, BLUE, 15, 240, 1.9)
        for q in range(15):
            x = -850 + q * 122
            s = 1 + .2 * math.sin(f.t * 5 + q)
            for e in (-1, 0, 1):
                p.disc(x + e * 30, -226 + 9 * (e == 0) + 6 * math.sin(f.t * 4 + q + e), 30 * s * (1 - .4 * k), FOAM, edge=INK, ew=4)
        row(p, -1000, 1000, -300, -600, f.t, PRUS, 16, 270, 2.1)
        g = ss((u - 1.95) / .4)
        for q, x in enumerate((-60, 10, 76)):                                            # the first people on it
            man(p, x, y + 56, 92 * g + .01, q, 1 if q < 2 else -1, helmet=(OCHRE, CREAM, RED)[q], arms=((88, 92), (84, 88)) if q == 1 else ((60, 80), (-98, -104)))
        row(p, -1000, 1000, -392, -700, f.t, DEEP, 14, 240, 2.4)


# --- the wrong number -----------------------------------------------------------------------------
def works(f, i):
    """The straws drink."""
    u = f.since(i)
    wash(f, 'day', .06)
    k = ss((u - 1.3) / 2.7)
    f.view(0, -48, mix(5.2, 5.9, ss(u / 5)))
    d = 22 * k
    fl = FLOOR - d
    with f.world() as p:
        row(p, -200, 200, 0, -200, f.t, BLUE, 2.2, 36, 1.2)
        band(p, -200, 200, fl, CLAYBED, mix_hex(CLAY, INK, .10 * k), 'clay', 6, n=int(110), size=1.1)
        band(p, -200, 200, CLAYBED, -170, mix_hex(SAND, BROWN, .25), 'sand', 9, n=100)
        body = [(-160, fl + 5), (-128, 22 - d), (200, 22 - d), (200, fl + 5)]
        p.poly(body, '#c98a55', edge=INK, ew=.9)
        with p.clip(body):
            band(p, -160, 200, 24, fl + 5, '#c98a55', 'rock', 4, n=120, size=1.4, line=False)
        p.poly(body, None, edge=INK, ew=.9)
        band(p, -200, 200, fl + 5, fl, SAND, 'sand', 8, n=90)
        for q in range(-10, 11):
            x = q * 18
            p.box(x - 3, CLAYBED, x + 3, fl + 1, SAND, edge=INK, ew=.6)
            for n in range(5):
                v = (f.t * .8 + n / 5 + q * .13) % 1
                p.disc(x, mix(CLAYBED + 2, fl + 3, v), 1.9, BLUE, edge=INK, ew=.4)
            for n in range(6):
                v = (f.t * .6 + n / 6 + q * .21) % 1
                s = 1 if n % 2 else -1
                p.disc(x + s * mix(9, 3, v), mix(CLAYBED, fl, (n + .5) / 6), 1.2, ICE, math.sin(math.pi * v), edge=INK, ew=.35)
        for n in range(20):                                                              # out through the sand blanket
            v = (f.t * .5 + n / 20) % 1
            p.disc(-140 - 50 * v, fl + 3 + 30 * v ** 2, 2.2, BLUE, 1 - v, edge=INK, ew=.4)
        for q in range(3):
            truck(p, -90 + q * 78 + 6 * f.t % 60, 22 - d, 1.0, 1, f.t)
        g = f.k(i, 1.5, .4)
        p.line([(-184, FLOOR), (-184, fl)], RED, 2.4, g)
        for y in (FLOOR, fl):
            p.line([(-190, y), (-178, y)], RED, 2.2, g)


def stopped(f, i):
    """A pen on a paper drum: the line goes flat."""
    u = f.since(i)
    wash(f, 'room')
    f.view(0, 0, mix(1, 1.07, ss(u / 4)))
    with f.world() as p:
        p.box(-1100, -700, 1100, -340, BROWN, edge=INK, ew=6)
        p.box(-760, -330, 760, 400, OCHRE, edge=INK, ew=8, r=22)
        for x in (-730, 730):
            for y in (-300, 370):
                p.disc(x, y, 11, GREY, edge=INK, ew=4)
        p.box(-690, -270, 690, 340, CREAM, edge=INK, ew=6)
        go = f.t * 120
        with p.clip([(-690, -270), (690, -270), (690, 340), (-690, 340)]):
            for n in range(-1, 16):
                x = -690 + (n * 100 - go) % 1500
                p.line([(x, -270), (x, 340)], STONE, 2.5, .8)
            for y in range(-230, 341, 80):
                p.line([(-690, y), (690, y)], STONE, 2.5, .8)
            pen = 330
            fn = lambda w: 270 - 400 * ss((w + .9) / 2.6) + 5 * math.sin(w * 23) * (1 - ss((w - 1.1) / .8))
            pts = [(x, fn(u - (pen - x) / 120 * .42)) for x in np.linspace(-690, pen, 130)]
            p.line(pts, RED, 13)
            y = fn(u)
        p.line([(pen + 20, y + 14), (940, y + 150)], INK, 15)
        p.line([(pen + 20, y + 14), (940, y + 150)], GREY, 8)
        p.poly([(pen, y), (pen + 46, y + 10), (pen + 30, y + 38)], INK)
        man(p, -800, -700, 860, 1, 1, helmet=OCHRE, arms=((mix(-70, 52, ss((u - 2.0) / .4)), mix(-60, 88, ss((u - 2.0) / .4))), (-98, -104)))
    note(f, 'SOFT CLAY', 620, 210, 62, f.k(i, .2, .3))
    k = f.k(i, 2.1, .16)
    if k > 0:
        s = f.s
        c = s.c
        c.save()
        c.translate(1120, 400)
        c.rotate(-.16)
        z = mix(1.7, 1, k)
        c.scale(z, z)
        s.pill(-210, -96, 420, 176, col(RED)[:3], 0, 12)
        s.text('DONE', 0, 52, 158, col(RED)[:3], k, outline=0, shadow=False)
        c.set_source_rgba(*col(RED)[:3], k)
        c.set_line_width(12)
        c.rectangle(-230, -100, 460, 190)
        c.stroke()
        c.restore()


def survey(f, i):
    """Nobody there but two men and an instrument."""
    u = f.since(i)
    wash(f, 'dusk', -.06)
    f.view(mix(-20, 20, ss(u / 2.4)), 0, mix(1.0, 1.05, ss(u / 3)))
    with f.world() as p:
        sun(p, 620, -110, 150, '#e8633c')
        row(p, -1000, 1000, -130, -600, f.t, '#54405a', 5, 200, 1.)
        p.poly(curve([(-1100, -230), (-600, -190), (0, -176), (600, -186), (1100, -220)], 8, False) + [(1100, -700), (-1100, -700)], '#8a5a3c', edge=INK, ew=6)
        for a, b, c in np.random.default_rng(4).random((90, 3)):
            x, y = -1050 + 2100 * a, -230 - 330 * b
            p.line([(x - 30 * (1 + b), y), (x + 30 * (1 + b), y + 3)], BARK, 3 + 3 * b, .7)
        for d in (0, 1):                                                                # truck tracks
            p.line([(-300 + 60 * d, -190), (-620 + 180 * d, -600)], BARK, 7 + 5 * d, .8)
        x, y = 330, -250                                                                 # the rod
        staff(p, x + 56, y + 250, y, 0, 25, 22)
        man(p, x, y, 190, 2, 1, helmet=CREAM, arms=((12, 30), (-98, -104)))
        ix, iy = -420, -470                                                              # the instrument
        for d in (-76, 0, 76):
            p.line([(ix + d, iy), (ix, iy + 250)], INK, 15)
            p.line([(ix + d, iy), (ix, iy + 250)], WOOD, 8)
        p.box(ix - 30, iy + 246, ix + 30, iy + 268, GREY, edge=INK, ew=5)
        p.box(ix - 62, iy + 268, ix + 74, iy + 312, OCHRE, edge=INK, ew=5, r=10)
        p.box(ix + 74, iy + 276, ix + 96, iy + 304, INK)
        man(p, ix - 130, iy - 30, 400, 1, 1, helmet=OCHRE, arms=((-20, 46), (-60, 20)), lean=-5)
        p.line([(ix + 100, iy + 290), (x + 46, y + 190)], CREAM, 4, .6 + .4 * math.sin(f.t * 6), dash=[18, 16])
        for q in range(3):
            gx, gy = -60 + q * 120 + 30 * u, 190 + 24 * math.sin(q * 2 + u)
            w = 12 * math.sin(f.t * 7 + q)
            p.line([(gx - 32, gy + w), (gx, gy), (gx + 32, gy + w)], INK, 5)


def inches(f, i):
    """What he sees in the telescope."""
    u = f.since(i)
    f.img[:] = bgr(NIGHT)
    R = 455
    months = ['JANUARY', 'FEBRUARY', 'MARCH', 'APRIL', 'MAY']
    m = cl((u - .5) / .62, 0, 4.0)
    n = min(4, int(m))
    down = (n + eo((m - n) * 2.2)) * 2                                                     # inches
    f.view(7 * math.sin(f.t * 1.9), 6 * math.sin(f.t * 2.7), 1, mid=500)
    with f.world() as p:
        ring_ = [(R * math.cos(a), R * math.sin(a)) for a in np.linspace(0, 6.2832, 80)]
        with p.clip(ring_):
            p.poly([(-R, -R), (R, -R), (R, R), (-R, R)], p.shade(0, R, 0, -R, [(0, '#5a6f8e'), (.55, PEACH), (.66, '#d9593a'), (.67, '#8a5a3c'), (1, BARK)]))
            z = 66.                                                                           # one inch on the glass
            with p.at(0, -down * z):
                for q in range(-8, 24):
                    y = q * z
                    p.box(-120, y, 120, y + z, RED if q % 2 == 0 else CREAM, edge=INK, ew=3)
                    p.line([(-120, y + z / 2), (-76, y + z / 2)], INK, 4)
                p.box(-120, -8 * z, 120, 24 * z, None, edge=INK, ew=7)
                y = 0
                p.poly([(-120, y), (-190, y + 24), (-190, y - 24)], GOLD, edge=INK, ew=5)
        p.line([(-R, 0), (R, 0)], INK, 5)
        p.line([(0, -R), (0, R)], INK, 3, .7)
        for d in (-150, 150):
            p.line([(-50, d), (50, d)], INK, 4)
        p.disc(0, 0, R + 16, None, edge=INK, ew=42)
        p.disc(0, 0, R + 4, None, edge=OCHRE, ew=14)
    note(f, months[n], 320, 330, 78, ss(u / .3))
    note(f, f'{n * 2 if m < 4 else 8} INCHES DOWN' if n else 'START', 1668, 330, 54, ss(u / .3), CREAM, RED)


def chart(f, i, second):
    """Two banners on the wall of the site office."""
    a = ss((f.since(S_('plan19')) - .5) / 1.0)
    b = eo((f.since(S_('real27')) - .05) / .8) if second else 0
    u = f.since(i)
    wash(f, [(0, '#3f6a5e'), (1, '#5c8a74')])
    if second:
        f.view(mix(0, 70, ss(u / 1.4)), mix(-10, -120, ss(u / .9)), mix(1.0, .96, ss(u / 1.4)))
    else:
        f.view(0, -10, mix(1.10, 1.0, ss(u / 3)))
    per = 27.5
    with f.world() as p:
        for x in range(-1000, 1001, 160):
            p.line([(x, -700), (x, 600)], PINE, 4, .5)
        p.box(-900, 400, 900, 424, BARK, edge=INK, ew=5)
        for q in range(0, 30, 5):
            p.line([(-620, 380 - q * per), (760, 380 - q * per)], CREAM, 3, .5)
        p.box(-1100, -900, 1100, -352, WOOD, edge=INK, ew=6)                                   # a cabinet
        p.box(-1100, -372, 1100, -340, BROWN, edge=INK, ew=5)
        for x, tone, v in ((-250, BLUE, 19 * a), (330, RED, 27 * b)):
            p.box(x - 150, 380, x + 150, 410, BROWN, edge=INK, ew=5, r=10)
            y = 380 - v * per
            sway = 6 * math.sin(f.t * 2 + x)
            p.poly([(x - 130, 384), (x + 130, 384), (x + 130 + sway, y), (x - 130 + sway, y)], CREAM, edge=INK, ew=5)
            p.poly([(x - 96, 384), (x + 96, 384), (x + 96 + sway, y + 12), (x - 96 + sway, y + 12)], tone)
            p.box(x - 142 + sway, y - 14, x + 142 + sway, y + 12, BROWN, edge=INK, ew=5, r=10)
        x, y = 520 if not second else 520 + 240 * b, -340 - 460 * ss((u - .35) / .6) if second else -340   # the vase
        with p.at(x, y, -100 * b):
            p.poly(curve([(-34, 0), (-58, 60), (-22, 120), (-30, 146), (30, 146), (22, 120), (58, 60), (34, 0)], 6), PRUS, edge=INK, ew=5)
            p.line(curve([(0, 146), (16, 230), (-10, 300)], 6, False), PINE, 7)
            for q in range(5):
                p.disc(-10 + 20 * math.cos(q * 1.26), 300 + 20 * math.sin(q * 1.26), 15, RED, edge=INK, ew=3)
        man(p, -700, -560, 640, 0, 1, arms=((mix(-10, 84, b), mix(30, 92, b)), (mix(-60, 84, b), mix(-60, 92, b))), helmet=OCHRE)
    x0, y0 = f.px(-250, 380 - 19 * a * per / 2)
    note(f, 'PLAN', f.px(-250, 0)[0], f.px(0, 300)[1], 60, a)
    note(f, '19 FEET', x0, f.px(0, 60)[1], 84, a, BLUE)
    if second:
        note(f, 'REAL', f.px(330, 0)[0], f.px(0, 300)[1], 60, b)
        note(f, '27 FEET', f.px(330, 0)[0], f.px(0, 60)[1], 92, b, RED)


S_ = lambda key: __import__('sys').modules[__name__].INDEX[key]
INDEX = {}


def plan19(f, i):
    chart(f, i, False)


def real27(f, i):
    chart(f, i, True)


def reach(f, i):
    """How short the straws are."""
    u = f.since(i)
    wash(f, 'day', .12)
    k = ss((u - .8) / 2.6)
    f.view(0, mix(-120, -420, ss((u - .3) / 1.8)), mix(2.3, .96, ss((u - .3) / 1.8)))
    give = lambda x, y: -46 * k * math.exp(-(x / 620) ** 4) * (1 - cl((-y - 128) / 1100)) - 0
    with f.world() as p:
        row(p, -1100, 1100, 0, FLOOR - 70, f.t, BLUE, 6, 120, stripes=1)
        low = lambda x: CLAYBED - 3 + give(x, -128)
        fl = lambda x: FLOOR - 22 + give(x, -128)
        band(p, -1100, 1100, fl, low, CLAY2, 'clay', 6, n=90)
        body = [(-700, fl(-700))] + [(x, 24 + give(x, -128) * .9) for x in np.linspace(-640, 640, 30)] + [(700, fl(700))] + [(x, fl(x)) for x in np.linspace(690, -690, 40)]
        p.poly(body, '#c98a55', edge=INK, ew=p.unit * 4)
        for q in range(-32, 33):
            x = q * 20
            p.line([(x, fl(x)), (x, low(x))], INK, 6)
            p.line([(x, fl(x)), (x, low(x))], SAND, 3.6)
        deep(p, -1100, 1100, give, size=.9, n=44)
        g = ss((u - 1.0) / .6)
        for j, (a, b, kind) in enumerate(DEEP_LAYERS[:12]):                                   # the layers that give way
            if kind == 'clay':
                pu = .5 + .5 * math.sin(f.t * 4 - j)
                xs = np.linspace(-640, 640, 40)
                up = [(x, a + 5 * math.sin(x * .006 + j) + 2.4 * math.sin(x * .021 + j * 2) + give(x, a)) for x in xs]
                dn = [(x, b + 5 * math.sin(x * .006 + j + 1) + 2.4 * math.sin(x * .021 + j * 2 + 2) + give(x, b)) for x in xs]
                p.poly(up + dn[::-1], RED, g * (.22 + .24 * pu))
        for x in (-360, 0, 360):
            y = -210 - 40 * ((f.t * 1.2) % 1)
            p.poly([(x - 22, y), (x + 22, y), (x + 22, y - 110), (x + 52, y - 110), (x, y - 180), (x - 52, y - 110), (x - 22, y - 110)], RED, g, edge=CREAM, ew=7)
    a, b = f.px(-760, -92)
    note(f, 'STRAWS END HERE', 420, b + 64, 54, f.k(i, .3, .3))


def lab(f, i):
    """A clay sample the size of a cookie."""
    u = f.since(i)
    wash(f, 'room', -.02)
    f.view(0, 0, mix(1, 1.06, ss(u / 4)))
    k = ss((u - .3) / 1.4)
    with f.world() as p:
        win_ = [(250, -90), (900, -90), (900, 420), (250, 420)]                               # window to the real thing
        p.poly(win_, PEACH, edge=INK, ew=7)
        with p.clip(win_):
            sun(p, 720, 300, 62)
            row(p, 250, 900, 110, -100, f.t, BLUE, 6, 130, 1.3)
            d = 70 * ss((u - 1.9) / 1.6)
            p.poly([(330, 60), (372, 150 - d), (790, 150 - d), (830, 60)], '#c98a55', edge=INK, ew=5)
            p.box(520, 150 - d, 560, 214 - d, CREAM, edge=INK, ew=4)
            truck(p, 660, 150 - d, 3, 1, f.t)
            row(p, 250, 900, 76, -100, f.t, PRUS, 8, 130, 1.7)
            p.poly([(590, 330), (622, 330), (622, 270), (648, 270), (606, 218), (564, 270), (590, 270)], RED, ss((u - 1.9) / .3), edge=CREAM, ew=5)
        for x in (250, 575, 900):
            p.line([(x, -90), (x, 420)], INK, 20)
            p.line([(x, -90), (x, 420)], WOOD, 12)
        for y in (-90, 420):
            p.line([(240, y), (910, y)], INK, 20)
            p.line([(240, y), (910, y)], WOOD, 12)
        p.box(-1100, -700, 1100, -310, BROWN, edge=INK, ew=6)
        p.box(-1100, -336, 1100, -306, WOOD, edge=INK, ew=5)
        x = -330                                                                               # the press
        p.box(x - 190, -306, x + 190, -262, GREY, edge=INK, ew=6)
        for d in (-160, 130):
            p.box(x + d, -262, x + d + 30, 260, GREY, edge=INK, ew=6)
        p.box(x - 190, 240, x + 190, 290, GREY, edge=INK, ew=6)
        h = mix(96, 74, k)
        p.box(x - 104, -262, x + 104, -246, INK)
        band(p, x - 96, x + 96, -246 + h, -246, CLAY, 'clay', 4, n=16, size=1.2)
        p.box(x - 96, -246, x + 96, -246 + h, None, edge=INK, ew=6)
        for d in (-118, 96):
            p.box(x + d, -262, x + d + 22, -140, GOLD, edge=INK, ew=5)
        p.box(x - 90, -246 + h, x + 90, -246 + h + 22, STONE, edge=INK, ew=5)
        p.box(x - 16, -246 + h + 22, x + 16, 330, PALE, edge=INK, ew=5)
        for q in range(3):
            p.box(x - 110 + 12 * q, 330 + 44 * q - (96 - h), x + 110 - 12 * q, 374 + 44 * q - (96 - h), INK, edge=CREAM, ew=3, r=6)
        dx, dy = x + 290, 90                                                                     # the dial
        p.line([(x + 20, dy), (dx, dy)], INK, 9)
        p.disc(dx, dy, 92, CREAM, edge=INK, ew=9)
        for q in range(12):
            a = q * math.pi / 6
            p.line([(dx + 70 * math.sin(a), dy + 70 * math.cos(a)), (dx + 84 * math.sin(a), dy + 84 * math.cos(a))], INK, 5)
        a = 2.2 * k + .04 * math.sin(f.t * 9)
        p.line([(dx, dy), (dx + 66 * math.sin(a), dy + 66 * math.cos(a))], RED, 9)
        p.disc(dx, dy, 9, INK)
        for q in range(9):
            v = (f.t * .8 + q / 9) % 1
            p.disc(x + (100 + 60 * v) * (1 if q % 2 else -1), -240 - 60 * v * v, 8, BLUE, k * (1 - v), edge=INK, ew=3)
        man(p, -800, -640, 860, 4, 1, arms=((14, 30), (-60, 10)), top=CREAM, legs=PRUS, coat=True)
        p.box(-610, 30, -500, 170, FOAM, edge=INK, ew=5)
        for q in range(4):
            p.line([(-594, 146 - q * 28), (-520, 146 - q * 28)], INK, 4)
    note(f, 'IN THE LAB', 620, 120, 60, f.k(i, .2, .3))
    note(f, 'OUT HERE', 1540, 120, 60, f.k(i, 1.9, .3), CREAM, RED)


def low(f, i):
    """Shoes at the edge."""
    u = f.since(i)
    wash(f, 'grey', .0)
    k = ss((u - .2) / 2.6)
    f.view(0, 0, mix(1.0, 1.10, ss(u / 4)))
    with f.world() as p:
        row(p, -1000, 1000, 160, -600, f.t, PALE, 9, 260, 1.1)
        row(p, -1000, 1000, 70, -600, f.t, '#6f97a3', 14, 320, 1.4)
        g = mix(-150, -262, k)
        ground_ = curve([(-1100, g - 60), (-300, g - 30), (0, g), (500, g + 20), (1100, g + 26)], 8, False) + [(1100, -800), (-1100, -800)]
        row(p, -1000, 1000, -40, -600, f.t, BLUE, 18, 340, 1.7)
        p.poly(ground_, SAND, edge=INK, ew=7)
        with p.clip(ground_):
            band(p, -1100, 1100, g + 40, -800, SAND, 'sand', 4, n=170, size=2, line=False)
        x = 120
        for q, d in enumerate((-95, 75)):                                                       # two big legs
            y = np.interp(x + d, [-300, 0, 500], [g - 30, g, g + 20]) - 4
            p.poly([(x + d - 62, y + 60), (x + d + 62, y + 60), (x + d + 76, 800), (x + d - 76, 800)], (DEEP, PRUS)[q], edge=INK, ew=8)
            p.poly(curve([(x + d - 74, y), (x + d - 80, y + 70), (x + d - 50, y + 118), (x + d + 50, y + 118), (x + d + 84, y + 66), (x + d + 176, y + 46), (x + d + 190, y)], 6), BARK, edge=INK, ew=8)
            p.box(x + d - 78, y - 16, x + d + 192, y + 8, INK, r=8)
            for e in range(3):
                p.line([(x + d + 30 + 24 * e, y + 92 - 12 * e), (x + d + 62 + 24 * e, y + 100 - 16 * e)], CREAM, 7)
        v = .5 + .5 * math.sin(f.t * 1.7)
        reach_ = mix(-420, 330, k) + 120 * v
        lev = mix(-206, -214, k)
        xs = np.linspace(-1100, reach_, 50)
        p.poly([(a, lev + 14 * math.sin(a * .012 + f.t * 2) * (1 - cl((a - reach_ + 300) / 300)) + 8) for a in xs] + [(reach_, lev - 46), (-1100, -800)], BLUE, .88, edge=INK, ew=5)
        for q in range(12):
            a = reach_ - q * 46
            p.disc(a, lev + 2 + 5 * math.sin(f.t * 4 + q), 19 - q * .7, FOAM, edge=INK, ew=3.5)
        row(p, -1000, 1000, -420 - 30 * (1 - k), -800, f.t, PRUS, 15, 300, 2., stripes=2)
        # a small boat is as high as he is
    note(f, 'TOO LOW', 480, 260, 110, f.k(i, 1.5, .3), CREAM, RED)


def eleven(f, i):
    u = f.since(i)
    wash(f, 'day')
    k = ss((u - .5) / 1.9)
    f.view(0, 15, mix(15.5, 13.5, ss(u / 3)))
    edge_ = mix(-70, 66, k)
    with f.world() as p:
        sun(p, -44, 42, 6.5)
        bars(p, 30 + .6 * f.t, 41, 50, CREAM, 3, 4, 2.4, .95)
        row(p, -80, 80, 3, -20, f.t, PALE, 1, 24, 1.)
        p.box(-80, -40, 80, 0, '#a5744a', edge=INK, ew=.5)
        band(p, -80, 80, 0, -30, '#a5744a', 'rock', 4, n=110, size=1.9)
        h = lambda x: 11 * (1 - ss((x - edge_ + 12) / 14))
        xs = np.linspace(-80, 80, 90)
        new = [(x, h(x)) for x in xs] + [(80, 0), (-80, 0)]
        p.poly(new, SAND, edge=INK, ew=.5)
        with p.clip(new):
            band(p, -80, 80, 11, 0, SAND, 'sand', 8, n=170, size=1.9, line=False)
        x = edge_ - 30
        truck(p, x - 18, 11, .82, 1, f.t, tip=.5 + .5 * math.sin(f.t * 1.4), load=SAND)
        truck(p, x - 50, 11, .82, 1, f.t, tone=PINE)
        dozer(p, x + 15, 11 - 2, .8, 1, f.t)
        for q in range(16):
            v = (f.t * 1.4 + q / 16) % 1
            p.disc(edge_ - 8 + 12 * v, 11 - 11 * v * v, .7, (SAND, BROWN)[q % 2], edge=INK, ew=.16)
        man(p, 52, 0, 5.8, 1, -1, helmet=OCHRE, arms=((120, 150), (-98, -104))) if edge_ < 44 else man(p, 47, 11, 5.8, 1, -1, helmet=OCHRE, arms=((86, 90), (84, 88)))
        g = f.k(i, 1.5, .3)
        mx = -36
        p.line([(mx, 0), (mx, 11)], RED, .9, g)
        for y in (0, 11):
            p.line([(mx - 2.4, y), (mx + 2.4, y)], RED, .9, g)
    a, b = f.px(-33, 5.5)
    note(f, '+11 FEET', a + 10, b, 84, g, CREAM, RED, 'l')


def heavier(f, i):
    """Add a layer, go down. Add a layer, go down."""
    u = f.since(i)
    wash(f, 'dawn', .02)
    f.view(0, 0, 1)
    n = cl((u - .35) / 1.0, 0, 3)
    full = min(2, int(n))
    part = n - full
    drop = 78 * (full + ss((part - .45) / .55))
    with f.world() as p:
        sun(p, -560, 250, 90)
        p.box(-1100, -360, 1100, -700, BROWN, edge=INK, ew=6)
        surf = lambda x: -60 - drop * (1 / (1 + math.exp((abs(x) - 520) / 46))) + 26 * ss(n) * math.exp(-((abs(x) - 690) / 70) ** 2)
        xs = np.linspace(-1000, 1000, 120)
        pad = [(-1000, -360)] + [(x, surf(x)) for x in xs] + [(1000, -360)]
        p.poly(pad, GOLD, edge=INK, ew=8)
        with p.clip(pad):
            for a, b, c in np.random.default_rng(3).random((120, 3)):
                x = -980 + 1960 * a
                p.disc(x, mix(-350, surf(x) - 10, b), 10 + 20 * c, mix_hex(GOLD, BROWN, .55), squash=mix(.85, .4, ss(n / 3) * (abs(x) < 560)), edge=INK, ew=3)
        y = surf(0)
        tones = ('#a5744a', SAND, '#c98a55', SAND)
        for q in range(4):
            if q <= full or (q == full + 1 and part > 0):
                fall_ = 0 if q <= full else mix(420, 0, ss(part / .45) ** 2)
                yy = y + q * 74 + fall_
                p.box(-500, yy, 500, yy + 74, tones[q], edge=INK, ew=7, r=6)
                for e in range(15):
                    p.disc(-470 + e * 67, yy + 20 + 32 * ((e * 7 % 5) / 5), 6, mix_hex(tones[q], INK, .35))
        t = y + (full + 1) * 74 + (74 if part > .45 else 0)
        far_terminal(p, -300, 120, t, 0.01, 0) if False else None
        man(p, 300, t, 150, 1, -1, helmet=OCHRE, arms=((60 + 20 * math.sin(f.t * 5), 100), (70, 110)))
        x = 800                                                                                    # a fixed mark
        p.box(x - 9, -60, x + 9, 320, BARK, edge=INK, ew=4)
        for q in range(8):
            p.line([(x - 9, -40 + 46 * q), (x - 50, -40 + 46 * q)], INK, 5)
        p.poly([(x - 60, t), (x - 120, t + 26), (x - 120, t - 26)], RED, edge=INK, ew=5)


def anyway(f, i):
    """Trucks against the sun."""
    u = f.since(i)
    wash(f, 'dawn', .12)
    f.view(0, 0, 1)
    with f.world() as p:
        sun(p, 0, 40, 400)
        bars(p, -520 + 20 * f.t, 130, 700, CREAM, 4, 4, 30, .9)
        bars(p, 560 - 16 * f.t, 60, 620, CREAM, 6, 3, 30, .9)
        ridge = lambda x: -236 + 46 * math.sin(x * .0028 + .6)
        for q in range(7):
            x = -1250 + ((q * 400 + 250 * f.t) % 2800)
            a = math.degrees(math.atan(46 * .0028 * math.cos(x * .0028 + .6)))
            with p.at(x, ridge(x) + 2, a):
                truck(p, 0, 3 * abs(math.sin(f.t * 11 + q)), 11.5, 1, f.t, tone=(RED, PINE, PRUS)[q % 3], load=SAND)
            for e in range(5):
                v = (f.t * 1.1 + e / 5) % 1
                p.disc(x - 170 - 130 * v, ridge(x) + 20 + 50 * v, 16 + 30 * v, SAND, .5 * (1 - v), edge=INK, ew=2.5)
        xs = np.linspace(-1100, 1100, 60)
        p.poly([(x, ridge(x)) for x in xs] + [(1100, -700), (-1100, -700)], BARK, edge=INK, ew=7)
        for a, b, c in np.random.default_rng(4).random((90, 3)):
            x, y = -1050 + 2100 * a, -280 - 300 * b
            p.line([(x - 40, y), (x + 40, y + 4)], BROWN, 5, .7)


def slips(f, i):
    """The calendar loses its leaves."""
    u = f.since(i)
    wash(f, 'day', .1)
    f.view(0, 0, 1)
    names = ['MARCH 1993', 'JUNE 1993', 'SEPTEMBER 1993', 'DECEMBER 1993', 'MARCH 1994', 'SUMMER 1994']
    m = cl((u - .15) / .27, 0, 5)
    n = min(5, int(m))
    with f.world() as p:
        p.box(-1100, -700, 1100, 700, '#e4d1a0')
        for x in range(-1000, 1100, 200):
            p.line([(x, -700), (x, 700)], SAND, 30, .6)
        p.box(-420, -340, 420, 440, INK, .2)
        p.box(-440, -320, 400, 460, RED, edge=INK, ew=7)
        p.box(-410, -300, 370, 330, CREAM, edge=INK, ew=6)
        for q in range(4):
            p.disc(-330 + q * 205, 396, 18, INK)
        for r_ in range(5):
            for c_ in range(7):
                x, y = -360 + c_ * 100, 70 - r_ * 78
                p.box(x, y, x + 84, y + 62, (PEACH if c_ == 0 else ICE), edge=INK, ew=3)
                if (r_ * 7 + c_) % 31 < 30:
                    p.line([(x + 14, y + 42), (x + 40, y + 42)], INK, 6)
        for q in range(5):                                                                     # leaves in the wind
            v = (m - q) / 1.0
            if 0 < v < 6:
                e = ss(v) if v < 1 else v
                x, y = -20 + 560 * v ** 1.3, 15 + 190 * math.sin(v * 1.6) + 90 * v
                with p.at(x, y, -38 * v + 10 * math.sin(v * 5 + q), max(.25, 1 - .15 * v), sx=max(.15, abs(math.cos(v * 1.7)))):
                    p.box(-390, -315, 390, 315, CREAM, edge=INK, ew=6)
                    p.box(-330, 170, 330, 250, PALE)
                    for r_ in range(4):
                        for c_ in range(7):
                            p.box(-350 + c_ * 100, 60 - r_ * 90, -270 + c_ * 100, 120 - r_ * 90, ICE, edge=INK, ew=3)
    if not f.clean:
        f.s.text(names[n], W / 2 - 20, 346, 84, col(INK)[:3], 1, outline=0, shadow=False, fit=700)
    note(f, '15 MONTHS LATE', 1480, 820, 72, f.k(i, 1.3, .25), CREAM, RED)


def longest(f, i):
    """A drawing a mile long is rolled out over the sand."""
    u = f.since(i)
    k = ss((u - .5) / 3.2)
    cam = Cam((mix(-640, -800, ss(u / 4)), mix(-560, -800, ss(u / 4)), mix(210, 420, ss(u / 4))), (900, 20, -60), 52, (W / 2, 470))
    wash(f, 'dusk', -.02)
    st = Stage(f, cam)
    st.ocean('#3d4468', '#c79a86', f.t, 60)
    st.poly([(-5000, -2600, 2), (9000, -2600, 2), (9000, 2600, 2), (-5000, 2600, 2)], '#c98a55', w=3)
    r = np.random.default_rng(5)
    for a, b, c in r.random((240, 3)):
        x, y = -900 + 6500 * a ** 1.6, -2300 + 4600 * b
        st.line([(x - 60 * c, y, 3), (x + 60 * c, y + 10, 3)], BROWN, 2.6, .6)
    x0, x1 = -300, mix(-200, 5280, k)
    w = 260
    st.poly([(x0, -w - 20, 4), (x1, -w - 20, 4), (x1, w - 20, 4), (x0, w - 20, 4)], INK, .3, edge=None)
    st.poly([(x0, -w, 8), (x1, -w, 8), (x1, w, 8), (x0, w, 8)], CREAM, w=4)
    for y, t, tone in ((-170, 7, PRUS), (170, 7, PRUS), (0, 3, RED)):
        st.line([(x, y * (1 if x < 3000 else 1), 9) for x in np.linspace(x0 + 60, x1 - 60, 30)], tone, t)
    for x in np.arange(x0 + 100, x1 - 60, 130):
        st.line([(x, -170, 9), (x, 170, 9)], BLUE, 2.5)
        st.line([(x, -170, 9), (x + 130 if x + 130 < x1 else x, 170, 9)], PALE, 2)
    p = st.p
    if k < 1:                                                                                   # the roll
        for q in np.linspace(-w, w, 26):
            st.dot((x1, q, 46), 48, CREAM if int((q + w) / 20) % 2 else mix_hex(CREAM, STONE, .25), edge=None)
        st.line([(x1, -w, 94), (x1, w, 94)], INK, 4)
        st.line([(x1 - 46, -w, 46), (x1 - 46, w, 46)], INK, 3)
    for q in range(7):
        y = -230 + q * 78
        if cam.q((x1 - 80, y, 0))[2] > 5:
            sx, sy = cam((x1 - 90 + 10 * (q % 2), y, 8))
            s = cam.scale((x1 - 90, y, 0))
            with p.at(sx, sy, 0, 1):
                p.c.scale(1, -1)
                man(p, 0, 0, max(6, 62 * s), q, 1, line=s > .35, helmet=(OCHRE, CREAM, RED)[q % 3], step=math.sin(f.t * 8 + q), lean=-14, arms=((20, 20), (20, 20)))
    for q, (x, y) in enumerate(((60, -420), (160, 420), (420, -470), (-120, 380))):
        sx, sy = cam((x, y, 2))
        s = cam.scale((x, y, 0))
        with p.at(sx, sy, 0, 1):
            p.c.scale(1, -1)
            man(p, 0, 0, 62 * s, q + 1, -1 if y > 0 else 1, helmet=(CREAM, OCHRE)[q % 2], arms=((86 + 10 * math.sin(f.t * 6 + q), 92), (-98, -104)))
    big(f, i, 'MORE THAN A MILE' if False else 'THE LONGEST', 225, 150, CREAM, sub='AIRPORT TERMINAL IN THE WORLD', delay=2.1)


SHOTS = [('wall', wall), ('blocks', blocks), ('legs', legs), ('ring', ring), ('need', need), ('dig', dig), ('barges', barges), ('open', opens), ('fall', fall), ('even', even), ('radio', radio), ('belt', belt),
         ('yards', yards), ('earth', earth), ('island', island),
         ('works', works), ('stopped', stopped), ('survey', survey), ('inches', inches), ('plan19', plan19), ('real27', real27), ('reach', reach), ('lab', lab), ('low', low), ('eleven', eleven),
         ('heavier', heavier), ('anyway', anyway), ('slips', slips), ('longest', longest)]
