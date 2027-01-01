"""The birthday, and the airport nobody could sleep next to."""
from .things import *
from .isle import *
from .press import *


def far_terminal(p, x0, x1, y, h, lit=1., tone=PRUS, t=0.):
    """The long building in the distance."""
    xs = np.linspace(-1, 1, 80)
    pts = [(mix(x0, x1, (s + 1) / 2), y + h * mix(mix(.16, .66, (1 - abs(s)) ** .8), 1, ss((.25 - abs(s)) / .14))) for s in xs]
    p.poly([(x0, y)] + pts + [(x1, y)], tone, edge=INK, ew=p.unit * 3)
    with p.clip([(x0, y)] + pts + [(x1, y)]):
        for k in range(46):
            x = mix(x0, x1, (k + .5) / 46)
            v = (x1 - x0) / 46
            p.box(x - v * .34, y + h * .08, x + v * .34, y + h * .52, GOLD, lit * (.55 + .45 * math.sin(k * 5.1) ** 2))
    p.line(pts, CREAM, p.unit * 2.4, .7)


def debris(p, x, y, u, n, speed, size, tones, seed=1, gravity=260., up=(20, 160)):
    """Splinters that fly and turn."""
    r, q = np.random.default_rng(seed), p.unit
    for a, b, c, e in r.random((n, 4)):
        an, v = math.radians(mix(*up, a)), speed * (.3 + .8 * b)
        px, py = x + v * math.cos(an) * u, y + v * math.sin(an) * u - gravity * u * u / 2
        s, t = size * (.4 + c), 9 * u * (e - .5) + 6 * a
        p.poly([(px + s * math.cos(t + k) * (1, .5, .9, .4)[j], py + s * math.sin(t + k) * (1, .5, .9, .4)[j]) for j, k in enumerate((0, 1.7, 3.0, 4.6))], tones[int(e * len(tones))], edge=INK, ew=q * 2.4)


def hook(f, i):
    u = f.t
    wash(f, 'storm')
    mist(f, [(300, 130, 700, 4, 46, 1), (1200, 230, 900, 5, 40, 2), (700, 330, 800, 3, 34, 6)], '#2b3f55', .8, 60)
    lives = [((u + 1.66) / 4.2 + j * .5) % 1 for j in (0, 1)]                       # two waves take turns, without a seam
    sink = 13 * ss((u - 2.25) / 1.3)
    f.view(mix(6, 16, ss(u / 3)), mix(46, 36, ss((u - 1.9) / 1.6)), mix(6.6, 5.5, ss((u - 1.7) / 1.9)))
    f.shake(5 * sum(max(0, 1 - abs(v - .66) * 9) for v in lives) + 3 * ss((u - 2.2) / .3) * (1 - ss((u - 3.5) / .4)))
    with f.world() as p:
        row(p, -220, 220, 26, -80, u, '#4f7488', 6, 80, 2.2)
        with p.at(0, -sink):
            far_terminal(p, -8, 330, 13, 40, 1.)
        jy = 9 - sink
        jet(p, 98, jy, .74, -1, pitch=1.2 * math.sin(u * 2.3), t=u, lights=True, tail=RED)
        body = [(-44, -150), (-44, 15 - sink), (-30, 15 - sink), (-30, 9 - sink), (260, 9 - sink), (260, -150)]
        p.poly(body, mix_hex(STONE, INK, .16))
        with p.clip(body):
            band(p, -44, 260, 3 - sink, -46 - sink, mix_hex(BROWN, STONE, .35), 'rock', 5, n=150, size=1.5)
            band(p, -44, 260, -46 - sink, -140, CLAY, 'clay', 6, n=70)
            p.box(-30, 3 - sink, 260, 9 - sink, '#4a5560', edge=INK, ew=p.unit * 3)
        p.box(-44, -46 - sink, -30, 17 - sink, STONE, edge=INK, ew=p.unit * 4)
        for a in range(8):                                                       # the sea runs over the ground
            x = -30 + ((a * 41 + u * 60) % 290)
        row(p, -30, 260, 13.4 - sink * .3, 9 - sink, u, BLUE, 2.2, 34, 5., stripes=1, lw=3)
        with p.clip([(-320, -220), (-37, -220), (-37, 9 - sink), (320, 9 - sink), (320, 320), (-320, 320)]):
            for j, v in sorted(enumerate(lives), key=lambda q: q[1]):
                h = 104 * ss(v / .30) * (1 - ss((v - .74) / .22))
                if h > 4:
                    breaker(p, mix(-215, -84, ss(v / .62)), -8 - 10 * ss((v - .74) / .22), h, u + 3 * j, .10 + .90 * cl((v - .17) / .50), seed=j)
        row(p, -260, -44, -2, -150, u, PRUS, 8, 70, 2.4)
        pile(p, -86, -46, lambda x: mix(-34, 12, (x + 86) / 40) - sink, 11, 4, base=-44 - sink)
        for j, v in enumerate(lives):
            splash(p, 8, 12 - sink * .5, 58, cl((v - .58) / .32), 3 + j, 1.6)
        if sink > 0:
            for x in (60, 150):
                y = -19 - 2 * math.sin(u * 6)
                p.poly([(x - 6, y + 12), (x + 6, y + 12), (x + 6, y), (x + 14, y), (x, y - 14), (x - 14, y), (x - 6, y)], RED, ss((u - 2.3) / .3), edge=CREAM, ew=p.unit * 6)
    rain(f, 200, .42, .5, INK, 320, 2900, light=CREAM)


def people(f, i):
    u = f.since(i)
    wash(f, 'storm', -.1)
    f.view(0, 0, 1)
    with f.world() as p:                                                         # outside the glass
        row(p, -1000, 1000, 40, -400, f.t, '#4f7488', 26, 420, 2.)
        breaker(p, -560 + 60 * u, -80, 420, f.t, .35 + .4 * cl(u / 2.4), seed=2)
        jet(p, 520, -100, 3.0, -1, t=f.t, pitch=1.5 * math.sin(f.t * 2), tail=PRUS, lights=True)
        row(p, -1000, 1000, -70, -500, f.t, BLUE, 16, 260, 3.)
    rain(f, 130, .42, .55, INK, 320, 2800, light=CREAM)
    p = screen(f)
    for n in range(-1, 9):                                                       # leaning window frames
        x = n * 268 + 40 - 14 * u
        p.line([(x + 150, -20), (x, 900)], INK, 24)
        p.line([(x + 150, -20), (x, 900)], STONE, 14)
    for y in (300, 620):
        p.line([(0, y), (W, y)], INK, 15)
        p.line([(0, y), (W, y)], STONE, 8)
    p.box(0, 812, W, H, '#6b4a3a')
    p.line([(0, 812), (W, 812)], INK, 6)
    f.view(0, 0, 1)
    with f.world() as p:
        for r_, (y, h, n) in enumerate(((-292, 250, 17), (-430, 400, 11))):
            for k in range(n):
                x = -960 + (k + .5 * (r_ % 2)) * 1980 / n - 26 * u * (1 + r_)
                q = k * 5 + r_ * 3
                man(p, x, y - 26 * (q % 3), h * (.88 + .05 * (q % 4)), q, 1 if q % 2 else -1, long_hair=q % 4 == 1,
                    arms=((40 + 8 * math.sin(f.t * 3 + k), 80), (-98, -100)) if q % 5 == 0 else ((-60, 30), (-98, -104)) if q % 5 == 2 else ((-82, -76), (-98, -104)), bag=(RED, OCHRE, BLUE)[q % 3] if q % 3 == 1 else None)
    c = int(np.interp(u, [.1, 1.5], [0, 7800]) // 100 * 100)
    big(f, i, f'{c:,}', 250, 190, CREAM, sub='PEOPLE INSIDE')


def tanker_hit(f, i):
    u = f.since(i)
    hit = 1.25
    d = max(0, u - hit)
    wash(f, 'storm', .06)
    mist(f, [(500, 150, 900, 4, 42, 4), (1500, 260, 700, 3, 36, 5)], '#2b3f55', .8, 70)
    f.view(mix(-60, 40, ss(u / 1.4)), 130, mix(1.75, 2.35, ss(u / 1.5)))
    f.shake(16 * max(0, 1 - abs(d - .1) * 2.4) if d else 2)
    x = mix(520, 62, cl(u / hit) ** 1.3)
    with f.world() as p:
        row(p, -900, 900, 40, -400, f.t, '#4f7488', 20, 260, 2.4)
        far = lambda x0: None
        bridge(p, -760, 760, 128, f.t, 40, 1.1 * eo(d * 2.4) if d else 0, span=430)
        if d:
            w = p.unit * 4
            p.poly([(6, 214), (34, 196), (24, 176), (52, 158), (40, 126), (66, 126), (74, 160), (54, 178), (62, 200), (40, 218)], '#82908a', eo(d * 4), edge=INK, ew=w)
        tanker(p, x + 88, 26 + 9 * math.sin(f.t * 2.2), 1.36, 3.5 * math.sin(f.t * 2) + 7 * eo(d * 3) if d else 3.5 * math.sin(f.t * 2), -1)
        splash(p, x + 40, 20, 120, cl(d / 1.3), 7, 1.5)
        row(p, -900, 900, -4, -400, f.t, PRUS, 26, 320, 3.)
        row(p, -900, 900, -58, -400, f.t, DEEP, 20, 260, 3.4)
    if d:
        with f.world() as p:
            debris(p, 40, 185, d, 46, 250, 9, (STONE, PALE, INK, CREAM, RED), 3)
    rain(f, 190, .5, .5, INK, 330, 3000, light=CREAM)


def birthday(f, i):
    """Two prints of the same place, 24 years apart to the day."""
    u = f.since(i)
    split = mix(W + 60, W / 2 + 6, eo((u - .1) / .9))
    # left: 1994
    wash(f, 'day')
    f.view(0, 0, 1)
    p = screen(f)
    sun(p, 300, 330, 92)
    mist(f, [(250, 420, 520, 3, 34, 3), (760, 250, 460, 3, 30, 8)], CREAM, .95, 14)

    def place(p, storm):
        far_terminal(p, -520, 640, -110, 210, 1 if storm else .15, PRUS if storm else PALE)
        p.box(-1000, -600, 1000, -110, '#8c9a86' if storm else LEAF, edge=INK, ew=4)
        p.box(-1000, -330, 1000, -190, '#4a5560', edge=INK, ew=4)
        for k in range(-7, 8):
            p.box(k * 150 - 45, -266, k * 150 + 45, -256, CREAM)
    with f.world() as p:
        with p.at(-480, 0):
            place(p, False)
            for k in range(13):                                                    # flags on a line
                a = (-520 + k * 86, 250 - 60 * math.sin(math.pi * ((k + .5) / 13)))
                p.poly([a, (a[0] + 60, a[1] - 6), (a[0] + 28 + 9 * math.sin(f.t * 7 + k), a[1] - 62)], (RED, CREAM, OCHRE, BLUE)[k % 4], edge=INK, ew=3)
            p.line([(-540 + k * 45, 252 - 60 * math.sin(math.pi * k / 26)) for k in range(27)], INK, 3)
            jet(p, mix(-560, 40, eo(u / 2.4)), -262, 1.75, 1, t=f.t, tail=PRUS)
            for k in range(9):
                man(p, -430 + k * 104, -470 + 8 * math.sin(f.t * 6 + k), 150, k, 1 if k % 2 else -1, arms=((86 + 14 * math.sin(f.t * 9 + k), 88), (-98, -100)) if k % 2 else ((-82, -76), (-98, -104)))
    left = f.done().copy()
    wash(f, 'storm')
    mist(f, [(1300, 160, 700, 4, 40, 3), (1600, 270, 600, 3, 34, 8)], '#2b3f55', .85, 60)
    with f.world() as p:
        with p.at(480, 0):
            place(p, True)
            row(p, -520, 520, -170, -600, f.t, BLUE, 14, 230, 3.4)
            jet(p, 40, -262, 1.75, 1, t=f.t, tail=PRUS, pitch=1.5 * math.sin(f.t * 2), lights=True)
            row(p, -520, 520, -226, -600, f.t, PRUS, 17, 260, 3.)
            row(p, -520, 520, -330, -600, f.t, DEEP, 15, 210, 3.4)
    rain(f, 200, .42, .5, INK, 320, 2900, light=CREAM)
    right = f.done()
    x = int(cl(split, 0, W))
    f.img = right
    f.img[:, :x] = left[:, :x]
    p = screen(f)
    if x < W:
        p.box(split - 9, 0, split + 9, H, CREAM, edge=INK, ew=4)
    note(f, 'SEPTEMBER 4, 1994', 480, 128, 60, f.k(i, .15, .3), CREAM, RED)
    note(f, 'SEPTEMBER 4, 2018', 1440, 128, 60, f.k(i, 1.35, .3), CREAM, RED)


def kansai(f, i):
    """The island is poured, seen from the air."""
    u = f.since(i)
    k = ss((u - 1.7) / 2.5)
    a = math.radians(mix(-64, -40, ss(u / 5.5)))
    r = mix(18500, 14500, ss(u / 5))
    cam = Cam((r * math.sin(a), 1500 + r * math.cos(a), mix(9000, 7000, ss(u / 5))), (-200, -500, 0), 40, (W / 2, 560))
    wash(f, 'day', .12)
    st = Stage(f, cam)
    st.ocean(PRUS, PALE, f.t, 150)
    shore(st)
    pour = ss((u - 1.5) / .35) * (1 - ss((u - 4.1) / .4))
    show = 1 - ss((u - 1.45) / .25) if u < 1.7 else 0
    if u < 1.55:                                                                 # first the finished airport
        ground(st)
        apron(st, t=f.t)
        cargo(st)
        runway(st)
        terminal(st)
        road_bridge(st)
    else:                                                                        # then: how it came to be there
        z = mix(-60, 12, k)
        st.poly([(-HX, -HY, 0), (HX, -HY, 0), (HX, HY, 0), (-HX, HY, 0)], mix_hex(PRUS, SAND, .35 + .3 * k), w=2)
        n = 9
        for q in range(n * 3):
            x, y = -HX + HX * 2 * ((q % n) + .5) / n, -HY + HY * 2 * ((q // n) + .5) / 3
            g = cl(k * 1.9 - .5 * (q * 7 % 11) / 11)
            if g > 0:
                w_ = HX / n * (.5 + .56 * g)
                d_ = HY / 3 * (.5 + .56 * g)
                st.box(x - w_, y - d_, x + w_, y + d_, -20, 14 * g + 130 * math.sin(math.pi * g) * (1 - g), SAND, mix_hex(SAND, BROWN, .3), mix_hex(SAND, BROWN, .5), edge=INK if g < 1 else SAND, w=2)
        if k > .97:
            st.box(-HX, -HY, HX, HY, -20, 14, SAND, mix_hex(SAND, BROWN, .3), mix_hex(SAND, BROWN, .5), w=2)
        p = screen(f)
        rr = np.random.default_rng(4)
        if pour > 0:
            for q in range(5):
                x, y = -HX * .8 + HX * 1.6 * q / 4, HY * .5 * math.sin(q * 2.2)
                sx, sy = cam((x, y, 0))
                wq = 46 * pour
                p.poly([(sx - wq * .55, -20), (sx + wq * .55, -20), (sx + wq, sy), (sx - wq, sy)], SAND, .95, edge=INK, ew=3)
                for b, d, e in rr.random((30, 3)):
                    yy = (b * (sy + 40) + f.t * 1500 * (.7 + .5 * e)) % (sy + 40) - 30
                    p.line([(sx + (d - .5) * wq * 1.5, yy), (sx + (d - .5) * wq * 1.55, yy + 60)], mix_hex(SAND, BROWN, .45 * e), 3)
                for e in range(7):
                    p.disc(sx + (e - 3) * wq * .42, sy + 6 * math.sin(f.t * 12 + e), 22 + 8 * math.sin(f.t * 9 + e * 2), mix_hex(SAND, CREAM, .5), pour, edge=INK, ew=2.5)
    mist(f, [(200, 760, 600, 3, 30, 2), (1700, 420, 560, 3, 28, 5)], CREAM, .85, 20)
    big(f, i, 'KANSAI AIRPORT', 210, 150, CREAM, sub='OSAKA BAY, JAPAN', delay=.15)


def sunk45(f, i):
    """The sea floor goes down beside the staff, with a four-story house for scale."""
    u = f.since(i)
    k = ss((u - 1.0) / 2.9)
    d = 45 * k
    wash(f, 'under')
    f.view(0, -74, 9.6)
    with f.world() as p:
        for n in range(7):                                                       # light from above
            x = -90 + n * 30 + 6 * math.sin(f.t * .5 + n)
            p.poly([(x, 0), (x + 9, 0), (x - 10, -130), (x - 30, -130)], ICE, .10)
        row(p, -110, 110, -18 + 1, -140, f.t, PRUS, .01, 40, stripes=0, line=None, caps=False)
        for n in range(5):
            fish(p, -60 + ((n * 37 + f.t * (5 + n)) % 150), -34 - n * 7, 2.6 + n * .3, 1, (OCHRE, RED, CREAM)[n % 3], f.t + n)
        base = lambda x: -60 - d + 1.2 * math.sin(x * .13) + .8 * math.sin(x * .31)
        old = -60
        p.box(-110, old - .4, 110, -200, CLAY2, .16)
        band(p, -110, 110, base, -200, CLAY, 'clay', 4, n=120, size=1.2)
        band(p, -110, 110, base, lambda x: base(x) - 3, SAND, 'sand', 5, n=90)
        for x in np.arange(-100, 104, 9):                                        # where it used to be
            p.line([(x, old), (x + 4.6, old)], CREAM, .5)
        hx, hy = -44, base(-44)                                                     # a house as tall as the drop
        g = ss((k - .30) / .5)
        for n in range(4):
            y = hy + 11.2 * n
            if g * 4 > n:
                q = cl(g * 4 - n)
                p.box(hx - 13, y, hx + 13, y + 11.2 * q, (ROSE, SAND, ROSE, SAND)[n], .97, edge=INK, ew=.4)
                if q > .9:
                    for v in range(4):
                        p.box(hx - 10.4 + v * 5.6, y + 3, hx - 6.8 + v * 5.6, y + 8.6, GOLD, edge=INK, ew=.3)
        staff(p, 34, 0, -110, 0, 1, 6)
        yy = base(34)
        p.poly([(38, yy), (44, yy + 3.2), (44, yy + 1.2), (54, yy + 1.2), (54, yy - 1.2), (44, yy - 1.2), (44, yy - 3.2)], RED, edge=CREAM, ew=.4)
        man(p, -16, base(-16), 6, 1, helmet=OCHRE)
        bubbles(p, -16, base(-16) + 6, 7, 30, 2, .7, f.t)
        r = np.random.default_rng(12)
        for a, b, c, e in r.random((46, 4)):                                     # and the rock keeps falling
            v = (a + f.t * (.20 + .12 * b)) % 1
            x = (-94, 66)[int(c > .36)] + 30 * e
            y = mix(8, base(x), v)
            q = .7 + 1.5 * b
            an = 3 * f.t * (b - .5) + 7 * a
            p.poly([(x + q * math.cos(an + k), y + q * math.sin(an + k)) for k in (0, 1.2, 2.5, 3.6, 5)], (STONE, BROWN, SAND)[int(3 * b)], edge=INK, ew=.3)
    if k > 0:
        x, y = f.px(70, -60 - d)
        note(f, f'{d:.0f} FEET', x, min(y, 800), 92, ss(k * 8), CREAM, RED)
    x, y = f.px(66, -60)
    note(f, 'OLD SEA FLOOR', x + 18, y - 42, 40, f.k(i, .2, .3))


def knew(f, i):
    """The forecast on paper, and the brush that does not stop."""
    u = f.since(i)
    wash(f, 'room')
    p = screen(f)
    for y in range(0, H, 154):                                                    # table boards
        p.line([(0, y), (W, y + 14)], BROWN, 4, .6)
    f.view(mix(0, 40, ss(u / 4)), mix(0, -40, ss((u - 1.8) / 1.4)), mix(1., 1.13, ss((u - 1.6) / 1.6)), mid=H / 2)
    with f.world() as p:
        p.box(-836, -452, 836, 416, INK, .25)
        p.box(-850, -430, 850, 440, CREAM, edge=INK, ew=5)
        for y in (-430, 440):
            p.box(-890, y - 18, 890, y + 18, BROWN, edge=INK, ew=5, r=16)
        for n in range(1, 9):
            p.line([(-720 + n * 170, 330), (-720 + n * 170, -350)], STONE, 2, .7)
            p.line([(-720, 330 - n * 80), (760, 330 - n * 80)], STONE, 2, .7)
        p.line([(-720, 350), (-720, -350)], INK, 7)
        p.line([(-720, 330), (780, 330)], INK, 7)
        plan = [(-720 + 1400 * v, 330 - 270 * (1 - math.exp(-3.2 * v))) for v in np.linspace(0, 1, 60)]
        real = [(-720 + 1400 * v, 330 - 660 * (1 - math.exp(-3.4 * v)) * (.94 + .06 * v)) for v in np.linspace(0, 1, 80)]
        n = int(60 * ss((u - .15) / 1.3))
        if n > 1:
            p.line(plan[:n], BLUE, 13)
        n = int(80 * ss((u - 1.7) / 1.5))
        if n > 1:
            p.line(real[:n], INK, 26)
            p.line(real[:n], RED, 18)
            x, y = real[n - 1]
            with p.at(x, y, -32):                                                 # a brush
                p.poly(curve([(0, 0), (-14, 34), (-12, 66), (12, 66), (14, 34)], 5), RED, edge=INK, ew=4)
                p.box(-13, 64, 13, 92, GOLD, edge=INK, ew=4)
                p.box(-10, 92, 10, 420, WOOD, edge=INK, ew=4, r=8)
                p.poly(curve([(-46, 200), (-20, 262), (60, 300), (120, 420), (220, 700), (420, 700), (240, 330), (120, 220), (30, 170)], 6), SKIN, edge=INK, ew=5)
                p.line(curve([(-40, 214), (0, 206), (34, 196)], 5, False), INK, 4)
                p.line(curve([(-32, 238), (4, 232), (44, 226)], 5, False), INK, 4)
    a, b = f.px(300, 128), f.px(330, -372)
    note(f, 'THE PLAN', a[0], a[1], 62, f.k(i, .9, .3), CREAM, BLUE)
    note(f, 'THE SEA FLOOR', b[0] - 520, b[1] - 60, 62, f.k(i, 2.6, .3), CREAM, RED)


# --- Osaka, 1964 ---------------------------------------------------------------------------------
def laundry(p, x0, x1, y, t, n=6, s=1.):
    p.line([(mix(x0, x1, v), y - 10 * s * math.sin(math.pi * v)) for v in np.linspace(0, 1, 16)], INK, 2.6 * s)
    for k in range(n):
        x = mix(x0, x1, (k + .5) / n)
        w = 9 * s * math.sin(t * 9 + k)
        yy = y - 10 * s * math.sin(math.pi * (k + .5) / n)
        p.poly([(x - 20 * s, yy), (x + 20 * s, yy), (x + 20 * s + w, yy - 54 * s), (x - 20 * s + w, yy - 54 * s)], (CREAM, RED, PALE, OCHRE)[k % 4], edge=INK, ew=2.6 * s)


def jets(f, i):
    u = f.since(i)
    wash(f, 'dawn', .05)
    f.view(0, 0, 1)
    p = screen(f)
    sun(p, 1480, 520, 130)
    mist(f, [(300, 430, 600, 3, 34, 2), (1300, 360, 500, 3, 30, 4)], CREAM, .85, 16)
    f.view(0, -70, 1)
    f.shake(11 * math.exp(-((u - 2.0) / .8) ** 2))
    with f.world() as p:
        p.box(-1000, -700, 1000, -540, WOOD, edge=INK, ew=5)
        for k in range(16):                                                      # roofs far away
            house(p, -960 + k * 130, -210 + 12 * (k * 7 % 3), 120, 84, k + 1, .6)
        x = mix(-1500, 1500, cl(u / 4.4))
        jet(p, x, 40 + 40 * (u - 2), 5.6, 1, 4, gear=1, old=True, t=f.t, tail=RED)
        for k in range(26):                                                      # smoke behind the engines
            v = (f.t * 1.6 + k / 26) % 1
            p.disc(x - 60 - 900 * v, 96 + 60 * math.sin(k * 3) * v, 10 + 46 * v, INK, .20 * (1 - v))
        for k, (hx, hw, hh) in enumerate(((-800, 330, 250), (-440, 300, 230), (-60, 340, 262), (330, 300, 236), (720, 340, 256))):
            house(p, hx, -560, hw, hh, k, .5)
        for hx in (-620, 140, 530):                                              # poles and wires
            p.box(hx - 7, -560, hx + 7, -150, BARK, edge=INK, ew=3)
            p.box(hx - 46, -178, hx + 46, -168, BARK, edge=INK, ew=3)
        sag = lambda a, b: [(mix(a, b, v), -172 - 34 * math.sin(math.pi * v) + 9 * math.sin(f.t * 16 + v * 6) * math.exp(-((u - 2.0) / .9) ** 2)) for v in np.linspace(0, 1, 18)]
        for a, b in ((-1000, -620), (-620, 140), (140, 530), (530, 1000)):
            p.line(sag(a, b), INK, 4)
        laundry(p, -300, 100, -372, f.t, 6, 1.5)
        for k, hx in enumerate((-660, -250, 60, 250, 560)):
            man(p, hx, -548, 168, k, 1 if k % 2 else -1, arms=((96, 120), (100, 124)) if k % 2 else ((50, 70), (-98, -104)), long_hair=k % 3 == 1)
    note(f, 'OSAKA, 1964', 1560, 160, 84, f.k(i, .25, .3), CREAM, RED)


def roofs(f, i):
    """The old airport from straight above, packed in roofs."""
    u = f.since(i)
    f.img[:] = bgr('#5b6a70')
    f.view(0, mix(-60, 60, ss(u / 3.2)), mix(1.65, .92, ss(u / 2.6)), mid=H / 2)
    with f.world() as p:
        r = np.random.default_rng(8)
        for gx in range(-13, 14):
            for gy in range(-8, 9):
                x, y = gx * 92 + 6 * r.normal(), gy * 84 + 6 * r.normal()
                a, b = 34 + 8 * r.random(), 27 + 8 * r.random()
                tone = ('#3f5770', PRUS, '#7a5a4c', '#8a6a52', '#54707c', BLUE)[r.integers(6)]
                v = (x * .42 - y * .91)
                if abs(v) < 176:
                    continue
                with p.at(x, y, r.normal() * 5):
                    p.box(-a + 7, -b - 8, a + 7, b - 8, INK, .35)
                    p.poly([(-a, -b), (a, -b), (a, b), (-a, b)], tone, edge=INK, ew=3)
                    p.poly([(-a, b), (a, b), (a * .55, 0), (-a * .55, 0)], mix_hex(tone, CREAM, .22), edge=INK, ew=2)
                    p.line([(-a * .55, 0), (a * .55, 0)], INK, 4)
        with p.at(0, 0, math.degrees(math.atan2(.42, .91))):
            p.box(-1700, -150, 1700, 150, LEAF, edge=INK, ew=5)
            p.box(-1700, -64, 1700, 64, '#4a5560', edge=INK, ew=4)
            for k in range(-14, 15):
                p.box(k * 120 - 34, -4, k * 120 + 34, 4, CREAM)
            jet_top(p, mix(-700, 1050, cl(u / 3.6) ** 1.6), 0, .82 + .16 * cl(u / 3.5), 0, RED)
    p = screen(f)
    p.poly([(0, 0), (W, 0), (W, H), (0, H)], p.shade(0, 0, 0, H, [(0, NIGHT, .45), (.3, NIGHT, 0), (1, NIGHT, .25)]))


def rattle(f, i):
    """Inside one of the houses."""
    u = f.since(i)
    s = .35 + .65 * math.exp(-((u - 1.4) / .9) ** 2)
    j = lambda a, n: a * s * math.sin(f.t * 47 + n * 2.1)
    f.img[:] = bgr('#e2c48c')
    f.view(0, -75, 1)
    f.shake(9 * s)
    with f.world() as p:
        p.box(-1000, -330, 1000, 600, '#e9cf9c')
        for k in range(-5, 6):
            p.line([(k * 210, -330), (k * 210, 600)], BROWN, 5, .5)
        wx = [(-470, -120), (560, -120), (560, 430), (-470, 430)]                  # window
        p.poly(wx, PEACH, edge=INK, ew=6)
        with p.clip(wx):
            p.box(-470, 150, 560, 430, PALE)
            p.box(-470, 60, 560, 200, PEACH)
            jet(p, mix(1400, -1500, cl(u / 4.6)), 60, 5.2, -1, 3, old=True, t=f.t, tail=RED)
            for k in range(7):
                house(p, -430 + k * 160, -150, 150, 110, k, .4)
            for k in range(24):                                                    # exhaust drifts in
                v = (f.t * .35 + k / 24) % 1
                p.disc(700 - 1300 * v, 60 + 90 * math.sin(k * 2.3) + 40 * v, 40 + 70 * v, '#5b5248', .20 * math.sin(math.pi * v))
        for x in (-470, -127, 217, 560):
            p.line([(x + j(5, x), -120), (x + j(5, x + 1), 430)], INK, 18)
            p.line([(x + j(5, x), -120), (x + j(5, x + 1), 430)], WOOD, 11)
        for y in (-120, 155, 430):
            p.line([(-470, y + j(4, y)), (560, y + j(4, y))], INK, 18)
            p.line([(-470, y + j(4, y)), (560, y + j(4, y))], WOOD, 11)
        with p.at(-740, 330, j(5, 3)):                                             # a picture on the wall
            p.box(-90, -120, 90, 0, CREAM, edge=INK, ew=6)
            p.disc(20, -46, 22, RED)
            p.poly([(-84, -114), (-30, -50), (10, -90), (50, -60), (84, -114)], BLUE, edge=INK, ew=3)
        with p.at(0, 600, 5 * math.sin(f.t * 5) * s):                                # lamp
            p.line([(0, 0), (0, -150)], INK, 5)
            p.poly([(-26, -150), (26, -150), (84, -220), (-84, -220)], RED, edge=INK, ew=5)
            p.lamp(0, -226, 130, '#fff0c0', .6)
        p.box(-1000, -700, 1000, -330, '#a5b07a', edge=INK, ew=6)                     # mats
        for k in range(-3, 4):
            p.line([(k * 330, -330), (k * 510, -700)], PINE, 9)
        man(p, 700, -520, 520, 4, -1, arms=((104, 142), (110, 146)), long_hair=True, top=RED, sit=False)
        man(p, -700, -500, 330, 3, 1, arms=((104, 142), (110, 146)))
        p.poly([(-420, -350), (440, -350), (520, -420), (-500, -420)], WOOD, edge=INK, ew=6)     # low table
        p.box(-500, -444, 520, -420, BROWN, edge=INK, ew=5)
        for x in (-440, 450):
            p.box(x - 16, -560, x + 16, -444, BROWN, edge=INK, ew=5)
        for k, x in enumerate((-280, -90, 110, 310)):
            up = abs(j(26, k))
            with p.at(x + j(6, k + 4), -372 + up, j(9, k)):
                p.poly(curve([(-38, 0), (-46, 46), (46, 46), (38, 0)], 3), (BLUE, CREAM, RED, PALE)[k], edge=INK, ew=5)
                p.disc(0, 46, 45, mix_hex(LEAF, CREAM, .2), squash=.24, edge=INK, ew=4)
            for q in range(3):
                p.disc(x + 30 * (q - 1) + j(20, q + k), -318 + up * 2.2 + 18 * q, 6, LEAF, edge=INK, ew=2.5)
        for k in range(26):
            v = (f.t * .22 + k / 26) % 1
            p.disc(-1000 + 2100 * v, 300 - 500 * ((k * 7 % 13) / 13), 50 + 60 * v, '#6b5d4c', .07)


def sue(f, i):
    """The steps of the court."""
    u = f.since(i)
    wash(f, 'grey')
    f.view(0, mix(-20, 30, ss(u / 3)), mix(1.0, 1.1, ss(u / 3)))
    with f.world() as p:
        p.box(-620, -60, 620, 330, CREAM, edge=INK, ew=5)
        p.poly([(-690, 330), (690, 330), (0, 520)], STONE, edge=INK, ew=5)
        p.box(-690, 300, 690, 342, STONE, edge=INK, ew=5)
        p.disc(0, 398, 44, GOLD, edge=INK, ew=5)
        for x in range(-540, 560, 180):
            p.box(x - 32, -60, x + 32, 300, mix_hex(CREAM, STONE, .4), edge=INK, ew=5)
            for d in (-14, 0, 14):
                p.line([(x + d, -50), (x + d, 292)], STONE, 5)
        p.box(-90, -60, 90, 210, BARK, edge=INK, ew=5)
        p.line([(0, -60), (0, 210)], INK, 4)
        for k in range(9):
            y = -60 - k * 48
            p.box(-660 - 46 * k, y - 48, 660 + 46 * k, y, mix_hex(STONE, INK, .04 * k), edge=INK, ew=4)
        for k in range(30):                                                       # everybody walks up
            row_ = k // 6
            v = cl((u + .4) / 3.4)
            y = -470 + 48 * 6 * v - row_ * 74 + 48 * 1.0
            x = -560 + (k % 6) * 224 + (row_ % 2) * 100
            s = 1 - .0009 * (y + 470)
            step = math.sin(f.t * 7 + k)
            man(p, x * s, y, 176 * s, k, 1 if k % 2 else -1, step=.5 * step, long_hair=k % 4 == 2, arms=((-10, 40), (-98, -104)))
            if k % 2 == 0:
                q = 1 if k % 2 else -1
                p.box(x * s + q * 40 - 26, y + 92 * s, x * s + q * 40 + 26, y + 164 * s, FOAM, edge=INK, ew=4)
                for e in range(3):
                    p.line([(x * s + q * 40 - 16, y + (108 + 16 * e) * s), (x * s + q * 40 + 16, y + (108 + 16 * e) * s)], INK, 3)
    note(f, '1969', 300, 250, 110, f.k(i, .3, .3), CREAM, RED)


def nine(f, i):
    """Lights out at nine."""
    u = f.since(i)
    wash(f, 'night')
    stars(f, 90, 5, .5)
    f.view(0, 0, 1)
    off = ss((u - 1.7) / 1.1)
    with f.world() as p:
        p.disc(-600, 270, 100, CREAM)
        p.disc(-560, 290, 88, NIGHT)
        bars(p, -760 + 90 * u, 210, 480, '#3d5876', 3, 3, 26, .9)
        bars(p, 330 - 70 * u, 430, 620, '#22395a', 6, 3, 30, .9)
        p.box(-1000, -130, 1000, -124, INK)
        for k in range(17):
            house(p, -960 + k * 122, -140 + 10 * (k * 5 % 3), 112, 80, k, .9 * (1 - off) if k % 3 else .9 * (1 - ss((u - 2.3) / .5)))
        p.box(-1000, -600, 1000, -140, '#29463f', edge=INK, ew=5)
        p.poly([(-900, -600), (-260, -190), (150, -190), (980, -600)], '#33404c', edge=INK, ew=5)
        for k in range(12):                                                       # runway lamps go out one after another
            v = k / 11
            y = mix(-585, -192, 1 - (1 - v) ** 2)
            on = 1 - ss((u - 1.5 - .1 * (11 - k)) / .16)
            for x in (mix(-880, -258, 1 - (1 - v) ** 2), mix(960, 148, 1 - (1 - v) ** 2)):
                p.disc(x, y, mix(11, 3, v), GOLD if on > .5 else '#4a5560', edge=INK, ew=3)
                p.lamp(x, y, mix(90, 24, v), '#ffd87a', .8 * on)
        jet(p, -60, -345, 2.5, -1, old=True, t=f.t, tail=RED, lights=off < .5, body=mix_hex(CREAM, NIGHT, .25 + .2 * off))
        cx, cy, r = 470, 210, 178                                                    # the clock
        p.box(cx - 60, -140, cx + 60, 60, BARK, edge=INK, ew=5)
        p.disc(cx, cy, r + 26, BARK, edge=INK, ew=7)
        p.disc(cx, cy, r, CREAM, edge=INK, ew=5)
        for k in range(12):
            a = k * math.pi / 6
            p.line([(cx + r * .80 * math.sin(a), cy + r * .80 * math.cos(a)), (cx + r * .92 * math.sin(a), cy + r * .92 * math.cos(a))], INK, 11 if k % 3 == 0 else 6)
        h = mix(8.35, 9., ss((u - .1) / 1.4))
        a, m = h / 12 * 2 * math.pi, (h % 1) * 2 * math.pi
        p.line([(cx, cy), (cx + r * .50 * math.sin(a), cy + r * .50 * math.cos(a))], INK, 17)
        p.line([(cx, cy), (cx + r * .76 * math.sin(m), cy + r * .76 * math.cos(m))], RED, 10)
        p.disc(cx, cy, 13, INK)


def nextdoor(f, i):
    """The map: every place somebody points at says no."""
    u = f.since(i)
    f.img[:] = bgr(BLUE)
    f.view(0, 0, mix(1, 1.06, ss(u / 4)), mid=H / 2)
    spots = [(-560, 190), (-240, -120), (90, 230), (330, -60), (-620, -190), (30, -330), (560, 210)]
    with f.world() as p:
        ripples(p, -960, 960, -540, 540, f.t, 40, ICE, 3, .5, 70)
        land = curve([(-1100, 620), (-1100, -620), (-420, -620), (-80, -470), (300, -520), (560, -330), (600, -120), (840, 20), (760, 240), (900, 420), (860, 620)], 9)
        p.poly(land, '#e6d7a4', edge=INK, ew=8)
        p.line(land, CREAM, 3)
        with p.clip(land):
            r = np.random.default_rng(6)
            for a, b, e in r.random((26, 3)):
                p.poly(curve([(-1000 + 1700 * a + 90 * math.cos(v) * (1 + e), -540 + 1080 * b + 60 * math.sin(v)) for v in np.linspace(0, 5.4, 6)], 5), LEAF, .5)
            for a, b, e in r.random((150, 3)):
                x, y = -960 + 1750 * a, -520 + 1040 * b
                s = 13 + 9 * e
                p.box(x - s, y - s * .7, x + s, y + s * .5, CREAM, edge=INK, ew=2.4)
                p.poly([(x - s * 1.3, y + s * .5), (x, y + s * 1.4), (x + s * 1.3, y + s * .5)], (RED, PRUS, BROWN)[int(e * 3)], edge=INK, ew=2.4)
            p.line(curve([(-1000, 380), (-640, 20), (-300, 60), (60, -120), (400, -260), (620, -240)], 9, False), INK, 21)
            p.line(curve([(-1000, 380), (-640, 20), (-300, 60), (60, -120), (400, -260), (620, -240)], 9, False), BLUE, 15)
        q = (u - .2) / .52
        for k, (x, y) in enumerate(spots):
            z = cl((q - k) * 2.2)
            if q > k:
                p.disc(x, y, 74 * eo(z), None, edge=RED, ew=9)
                no = eo((q - k - .5) * 3)
                if no > .01:
                    for e in range(5):                                             # flags of protest
                        a = e * 1.257 + .5
                        fx, fy = x + 66 * math.cos(a), y + 46 * math.sin(a)
                        p.line([(fx, fy), (fx, fy + 70 * no)], INK, 5)
                        w = 7 * math.sin(f.t * 8 + e)
                        p.poly([(fx, fy + 70 * no), (fx + 48, fy + 62 * no + w), (fx + 44, fy + 36 * no + w), (fx, fy + 40 * no)], RED, edge=INK, ew=4)
        k = min(len(spots) - 1, max(0, int(q)))
        a, b = spots[max(0, k - 1)], spots[k]
        v = eo((q - k) * 1.8)
        jx, jy = mix(a[0], b[0], v), mix(a[1], b[1], v)
        jet_top(p, jx, jy + 20, .95, math.degrees(math.atan2(b[1] - a[1], b[0] - a[0])) if k else 20, PRUS)
    big(f, i, 'NOT HERE!', 235, 150, CREAM, delay=1.75)


def beach(f, i):
    """The planners on the sand, seen from behind."""
    u = f.since(i)
    wash(f, 'dawn', -.02)
    f.view(0, 0, mix(1.0, 1.12, ss(u / 3)))
    p = screen(f)
    sun(p, 1040, 470, 150)
    mist(f, [(500, 330, 700, 3, 34, 4), (1500, 400, 640, 3, 32, 7)], CREAM, .85, 14)
    with f.world() as p:
        sea(p, -1000, 1000, [(40, 5, 180, PALE), (0, 8, 220, BLUE), (-60, 12, 280, PRUS)], f.t, -600)
        for k in range(9):
            y = 30 - k * 13
            p.line([(80 - 60 - 8 * k + 16 * math.sin(f.t * 2 + k), y), (80 + 60 + 8 * k + 16 * math.sin(f.t * 2 + k), y)], GOLD, 5, .8)
        p.poly(curve([(-1000, -160), (-500, -190), (0, -170), (500, -200), (1000, -170)], 8, False) + [(1000, -700), (-1000, -700)], SAND, edge=INK, ew=5)
        p.line(curve([(-1000, -176), (-500, -206 + 8 * math.sin(f.t * 1.4)), (0, -186), (500, -216 + 8 * math.sin(f.t * 1.4 + 1)), (1000, -186)], 8, False), FOAM, 13)
        tree = curve([(-1000, -420), (-880, -200), (-860, 60), (-760, 300), (-800, 320), (-930, 90), (-960, -190), (-1060, -420)], 6)
        p.poly(tree, BARK, edge=INK, ew=6)
        for k, (x, y, r_) in enumerate(((-820, 330, 160), (-620, 270, 130), (-960, 400, 170), (-700, 420, 150))):
            y += 6 * math.sin(f.t * 1.5 + k)
            p.poly(curve([(x + r_ * 1.35 * math.cos(v) * (1 + .1 * (n % 2)), y + r_ * .42 * math.sin(v) * (1 + .22 * (n % 2))) for n, v in enumerate(np.linspace(0, 6.0, 15))], 4), PINE, edge=INK, ew=5)
            for n in range(5):
                p.line([(x - r_ + n * r_ * .45, y - 10), (x - r_ * .7 + n * r_ * .45, y + 18)], LEAF, 5)
        point = ss((u - .9) / .5)
        for k, x in enumerate((-330, -140, 70, 280)):
            arms = ((mix(-80, 6, point), mix(-76, 4, point)), (-98, -104)) if k == 2 else ((-120, -60), (-60, -120)) if k == 1 else ((-82, -76), (-98, -104))
            man(p, x, -470 - 14 * (k % 2), 400 - 20 * (k % 3), (1, 5, 3, 0)[k], 1, arms=arms, top=(DEEP, '#5b6a70', DEEP, BARK)[k], legs=INK, coat=k != 1, hat=(None, None, DEEP, BARK)[k])
            p.poly([(x - 90, -478), (x + 70, -478), (x - 130, -560), (x - 300, -560)], INK, .25)
        with p.at(-140, -250, -4 + 2 * math.sin(f.t * 2)):                            # the big plan
            p.box(-20, -40, 190, 56, FOAM, edge=INK, ew=5)
            p.line([(0, 0), (160, 20)], BLUE, 7)
            p.line([(20, 34), (120, -24)], RED, 5)
        for k in range(4):
            gx, gy = 300 + k * 110 + 60 * u, 250 + 40 * math.sin(k * 2 + u)
            w = 14 * math.sin(f.t * 8 + k)
            p.line([(gx - 40, gy + w), (gx, gy), (gx + 40, gy + w)], INK, 6)


def three(f, i):
    """How far three miles is, for a sound."""
    u = f.since(i)
    wash(f, 'night', .04)
    stars(f, 70, 9, .4)
    f.view(0, 0, 1)
    with f.world() as p:
        jx = 640
        for k in range(7):                                                        # sound dies on the way
            v = (f.t * .33 + k / 7) % 1
            r = 90 + 900 * v
            p.c.new_path()
            p.c.arc(jx, 60, r, math.pi * .80, math.pi * 1.16)
            p._fill(None, 1, None, 0)
            pts = [(jx + r * math.cos(a), 60 + r * math.sin(a)) for a in np.linspace(math.pi * .80, math.pi * 1.16, 30)]
            p.line(pts, GOLD, 15 * (1 - v) + 1, (1 - v) ** 1.6)
        row(p, -1000, 1000, -170, -600, f.t, BLUE, 8, 210, 1.2)
        p.poly([(330, -190), (350, -128), (980, -128), (1000, -190)], STONE, edge=INK, ew=5)
        far_terminal(p, 380, 900, -128, 74, 1.)
        jet(p, jx - 40 + 30 * u, 6 + 34 * u, 1.5, 1, 14, gear=.4, t=f.t, tail=RED, lights=True)
        row(p, -1000, 1000, -214, -600, f.t, PRUS, 13, 260, 1.5)
        row(p, -1000, 1000, -300, -600, f.t, DEEP, 14, 240, 1.8)
        p.poly(curve([(-1000, -130), (-700, -150), (-500, -190), (-380, -330), (-340, -620)], 8, False) + [(-1000, -620)], '#31564c', edge=INK, ew=6)
        # a house, cut open: somebody sleeps
        x, y = -700, -170
        p.box(x - 190, y, x + 190, y + 260, '#caa06a', edge=INK, ew=6)
        p.box(x - 170, y + 16, x + 170, y + 244, '#22395a', edge=INK, ew=5)
        p.poly([(x - 260, y + 246), (x - 160, y + 300), (x - 104, y + 392), (x + 104, y + 392), (x + 160, y + 300), (x + 260, y + 246)], PRUS, edge=INK, ew=6)
        for v in np.linspace(-1, 1, 13):
            p.line([(x + v * 246, y + 254), (x + v * 100, y + 386)], PALE, 4, .6)
        p.box(x + 60, y + 100, x + 150, y + 200, '#4d6f94', edge=INK, ew=5)
        p.disc(x + 118, y + 168, 17, CREAM)
        p.box(x - 150, y + 18, x + 100, y + 48, CREAM, edge=INK, ew=5, r=8)
        br = 6 * math.sin(f.t * 1.6)
        p.disc(x - 112, y + 68, 25, SKIN, edge=INK, ew=5)
        p.poly(curve([(x - 138, y + 72), (x - 118, y + 98), (x - 90, y + 84), (x - 106, y + 84)], 4), INK)
        p.poly(curve([(x - 88, y + 46), (x - 60, y + 88 + br), (x + 20, y + 84 + br), (x + 100, y + 60), (x + 104, y + 46)], 5), RED, edge=INK, ew=5)
        k = ss((u - .35) / .9)
        a, b = -480, mix(-480, 330, k)
        p.line([(a, 262), (b, 262)], CREAM, 8)
        for q, d in ((a, 1), (b, -1)):
            p.poly([(q, 262), (q + d * 34, 280), (q + d * 34, 244)], CREAM)
            p.line([(q, 224), (q, 300)], CREAM, 6)
    note(f, '3 MILES', *f.px(-75, 262), 84, f.k(i, .8, .3))


def noland(f, i):
    """The empty bay with the airport drawn on it."""
    u = f.since(i)
    a = mix(.5, .9, ss(u / 4))
    cam = Cam((-9000 * a, 15500, 4600), (300, -400, 0), 40, (W / 2, 560))
    wash(f, 'noon', .04)
    st = Stage(f, cam)
    st.ocean(PRUS, PALE, f.t, 230, size=1.3)
    shore(st)
    k = ss((u - .3) / 1.2)
    k = k * (1 - .75 * ss((u - 2.2) / .6))
    sq = lambda x0, y0, x1, y1: [(x0, y0, 0), (x1, y0, 0), (x1, y1, 0), (x0, y1, 0), (x0, y0, 0)]
    if k > .02:
        fine = lambda q: [tuple(mix(np.array(m, float), np.array(n, float), v)) for m, n in zip(q, q[1:]) for v in np.linspace(0, 1, 14)]
        for q, w in ((sq(-HX, -HY, HX, HY), 10), (sq(-5700, 1100, 5700, 1400), 7), (sq(-2790, TERM - 120, 2790, TERM + 120), 7)):
            pts = fine(q)
            dashes(st, pts[:max(2, int(len(pts) * k * (1 if u < 2.2 else 4)))], CREAM if w < 9 else RED, w, t=f.t)
    p = screen(f)
    x, y = cam((1500 - 900 * u, 1250, 900 - 60 * u))
    f.view(0, 0, 1)
    with f.world() as p:                                                         # a plane that finds nowhere to land
        jet(p, mix(-1000, 300, ss(u / 4.2)), 215 + 36 * math.sin(u * 1.3), 1.55, 1, 3 * math.cos(u * 1.3), t=f.t, tail=RED)
    mist(f, [(300, 330, 600, 3, 28, 2), (1600, 300, 640, 3, 26, 5)], CREAM, .85, 18)
    big(f, i, '18 STORIES? NO.' if False else 'NO LAND', 250, 180, CREAM, delay=1.6)


SHOTS = [('hook', hook), ('people', people), ('tanker', tanker_hit), ('birthday', birthday), ('kansai', kansai), ('sunk45', sunk45), ('knew', knew),
         ('jets', jets), ('roofs', roofs), ('rattle', rattle), ('sue', sue), ('nine', nine), ('nextdoor', nextdoor), ('beach', beach), ('three', three), ('noland', noland)]
