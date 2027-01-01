"""A glider, a mile long, and nine hundred jacks."""
from .things import *
from .isle import *
from .press import *
from .part1 import debris, far_terminal
from .part2 import CLAYBED, FLOOR
from .part3 import rocks

SOIL = '#a5744a'


def model(p, x, y, s, n):
    """A paper model of an airport, each one different. n 7 is the winner."""
    w = 3
    c = [CREAM, FOAM, ICE, PEACH][n % 4]
    if n == 7:
        xs = np.linspace(-1, 1, 30)
        p.poly([(x + s * v, y + s * (.10 + .34 * (1 - abs(v)) ** 1.3 + .12 * ss((.3 - abs(v)) / .15))) for v in xs] + [(x + s, y), (x - s, y)], PALE, edge=INK, ew=w + 1)
        for v in np.linspace(-.86, .86, 15):
            p.line([(x + s * v, y), (x + s * v, y + s * (.08 + .30 * (1 - abs(v)) ** 1.3))], INK, 2)
        return
    k = n % 7
    if k == 0:
        for q in range(3):
            p.box(x - s * (.8 - .55 * q), y, x - s * (.4 - .55 * q), y + s * (.3 + .2 * q), c, edge=INK, ew=w)
    elif k == 1:
        p.poly(curve([(x - s * .8, y), (x - s * .5, y + s * .5), (x, y + s * .7), (x + s * .5, y + s * .5), (x + s * .8, y)], 6, False), c, edge=INK, ew=w)
    elif k == 2:
        for q in range(4):
            p.poly([(x - s * .8 + q * s * .4, y), (x - s * .6 + q * s * .4, y + s * .6), (x - s * .4 + q * s * .4, y)], c, edge=INK, ew=w)
    elif k == 3:
        p.box(x - s * .9, y, x + s * .9, y + s * .22, c, edge=INK, ew=w)
        p.box(x - s * .1, y + s * .22, x + s * .1, y + s * .9, RED, edge=INK, ew=w)
    elif k == 4:
        for q in range(3):
            p.disc(x + (q - 1) * s * .5, y + s * .24, s * .26, c, edge=INK, ew=w)
        p.box(x - s * .9, y, x + s * .9, y + s * .1, c, edge=INK, ew=w)
    elif k == 5:
        p.poly([(x - s * .9, y), (x - s * .7, y + s * .5), (x + s * .9, y + s * .2), (x + s * .9, y)], c, edge=INK, ew=w)
    else:
        for q in range(5):
            p.box(x - s * .9 + q * s * .2, y + q * s * .11, x + s * .9 - q * s * .2, y + (q + 1) * s * .11, c, edge=INK, ew=w)


def piano(f, i):
    u = f.since(i)
    wash(f, [(0, NIGHT), (.5, DEEP), (1, '#3a2c2a')])
    win_ = ss((u - 2.2) / .5)
    f.view(0, mix(0, 10, win_), mix(1.0, 1.16, win_))
    with f.world() as p:
        p.box(-1100, -700, 1100, -360, '#4a3630', edge=INK, ew=6)
        for r_ in range(3):
            for c_ in range(5):
                n = (2 - r_) * 5 + c_
                x, y = (c_ - 2) * (330 + 26 * (2 - r_)), 210 - (2 - r_) * 235
                s = 104 + 12 * (2 - r_)
                lit = 1 if n != 7 and (u < 2.2) else 0
                dark = .62 * win_ if n != 7 else 0
                p.box(x - s * 1.12, y - 120, x + s * 1.12, y - 6, mix_hex(WOOD, NIGHT, .35 + dark * .6), edge=INK, ew=5)
                p.box(x - s * 1.2, y - 16, x + s * 1.2, y, mix_hex(CREAM, NIGHT, dark), edge=INK, ew=5)
                if n == 7:
                    p.poly([(x - 46, 700), (x + 46, 700), (x + s * 1.9, y - 10), (x - s * 1.9, y - 10)], '#fff0c0', .30 * win_)
                    p.lamp(x, y + 40, 210, '#fff0c0', .6 * win_)
                hop = 16 * abs(math.sin(f.t * 4)) * win_ if n == 7 else 0
                model(p, x, y + 2 + hop, s * (1 + .18 * win_ if n == 7 else 1), n)
                if n != 7 and dark:
                    p.box(x - s * 1.25, y - 2, x + s * 1.25, y + s * .95, NIGHT, .5 * win_)
        scan = cl(u / 2.2)
        if u < 2.3:                                                                     # the spotlight looks around
            n = min(14, int(scan * 15))
            order = [0, 4, 12, 2, 9, 5, 14, 1, 10, 6, 13, 3, 11, 8, 7]
            q = order[n]
            r_, c_ = 2 - q // 5, q % 5
            x, y = (c_ - 2) * (330 + 26 * (2 - r_)), 210 - (2 - r_) * 235
            p.poly([(x - 40, 700), (x + 40, 700), (x + 190, y - 10), (x - 190, y - 10)], '#fff0c0', .26)
            p.lamp(x, y + 40, 200, '#fff0c0', .5)
        for q, x in enumerate((-760, 760)):
            man(p, x, -560, 470, 0 if q else 5, 1 if not q else -1, arms=((30, 60), (-98, -104)) if q else ((-120, -20), (-60, -130)), coat=True)
    note(f, '15 DESIGNS', 1560, 120, 66, ss((u - .1) / .3) * (1 - win_))
    note(f, 'RENZO PIANO', 1500, 130, 84, win_, CREAM, RED)


def glider(f, i):
    """A glider comes down and becomes a building. From above."""
    u = f.since(i)
    f.img[:] = bgr(PRUS)
    k, m = ss(u / 1.15), ss((u - 1.25) / .75)
    f.view(0, 0, mix(1.16, 1.0, ss(u / 3.5)), mid=H / 2 - 30)
    with f.world() as p:
        ripples(p, -1000, 1000, -600, 600, f.t, 60, PALE, 4, .5, 60)
        p.poly([(-1100, -330), (1100, -330), (1100, 420), (-1100, 420)], '#c98a55', edge=INK, ew=9)
        for a, b, c in np.random.default_rng(6).random((170, 3)):
            x, y = -1050 + 2100 * a, -310 + 710 * b
            p.line([(x - 26 * c, y), (x + 26 * c, y + 3)], BROWN, 3, .7)
        p.box(-1100, 250, 1100, 330, '#4a5560', edge=INK, ew=5)
        for q in range(-7, 8):
            p.box(q * 150 - 44, 286, q * 150 + 44, 294, CREAM)
        # wing outline: glider -> terminal plan
        G = [(0, 96), (20, 60), (26, 26), (300, 30), (620, 14), (760, -2), (620, -14), (300, -18), (26, -24), (13, -190), (86, -222), (86, -244), (0, -236)]
        T = [(0, 40), (86, 40), (90, 24), (300, 22), (620, 14), (780, 8), (780, -8), (620, -14), (300, -18), (90, -24), (90, -74), (50, -76), (0, -76)]
        pts = [(mix(a[0], b[0], m), mix(a[1], b[1], m)) for a, b in zip(G, T)]
        shape = pts + [(-a, b) for a, b in pts[::-1]]
        sway = 9 * (1 - k) * math.sin(f.t * 1.6)
        h = (1 - k)
        with p.at(60 + 300 * h, -40 - 190 * h, sway, 1 - .2 * h):
            p.poly(shape, INK, .34)
        with p.at(-80 * h, 30 + 130 * h, sway, 1 + .42 * h):
            p.poly(shape, mix_hex(CREAM, PALE, m), edge=INK, ew=6)
            if m < .99:
                p.poly(curve([(0, 84), (11, 58), (0, 30), (-11, 58)], 5), BLUE, 1 - m, edge=INK, ew=3)
                for s in (-1, 1):
                    p.poly([(s * 560, 17), (s * 700, 6), (s * 700, -8), (s * 560, -14)], RED, 1 - m, edge=INK, ew=3)
            for q in range(-25, 26):
                x = q * 30.5
                w = 20 if abs(x) > 90 else 58
                p.line([(x, 14 - .012 * abs(x)), (x, -w + .012 * abs(x) * (w < 30))], INK, 2.6, m)
            p.line([(-770, 0), (770, 0)], INK, 3, m)
        for q in range(-8, 9):                                                            # planes come to the wing
            v = ss((u - 1.85 - .03 * abs(q)) / .5)
            if v > 0 and abs(q) > 0:
                jet_top(p, q * 88, mix(260, 84, v), .36, -90, (RED, PRUS, PINE, OCHRE)[q % 4])


def mile(f, i):
    """Standing at the tip of one wing."""
    u = f.since(i)
    wash(f, 'day', -.02)
    go = mix(0, 260, cl(u / 3.4))
    cam = Cam((-3330 + go, TERM + 330, 190 + 14 * u), (-1900 + go, TERM + 50, 30), 35, (W / 2, 600))
    st = Stage(f, cam)
    sun(st.p, 1500, 330, 84)
    mist(f, [(1500, 420, 620, 3, 30, 3)], CREAM, .9, 12)
    st.poly([(-3600, TERM - 900, 0), (9000, TERM - 900, 0), (9000, 3000, 0), (-3600, 3000, 0)], '#b9b79d', w=3)
    for x in range(-3000, 3400, 160):
        st.line([(x, TERM + 110, .5), (x, TERM + 560, .5)], CREAM, 2.4, .8)
    st.line([(-3600, TERM + 330, .5), (5000, TERM + 330, .5)], OCHRE, 5)
    terminal(st, 0, 1, n=150, w=2.2, lit=.3)
    for j, x in enumerate(range(2500, -2700, -300)):
        jet3(st, x, TERM + 250, 16, -90, .95, tail=(RED, PRUS, PINE, OCHRE)[j % 4], w=2)
    p = st.p
    for q in range(16):
        x, y = -2760 + q * 60 + 14 * f.t, TERM + 128 + 26 * (q % 4)
        if cam.q((x, y, 0))[2] > 12:
            sx, sy = cam((x, y, 0))
            s = cam.scale((x, y, 0))
            with p.at(sx, sy, 0, 1):
                p.c.scale(1, -1)
                man(p, 0, 0, 6 * s, q, 1 if q % 2 else -1, step=.7 * math.sin(f.t * 6 + q), line=6 * s > 40, bag=(RED, OCHRE, BLUE)[q % 3] if q % 2 else None)
    note(f, '1.1 MILES', 1440, 210, 100, f.k(i, 1.5, .3), CREAM, RED)


def air(f, i):
    """He lets the wind draw the roof."""
    u = f.since(i)
    wash(f, 'noon', .06)
    f.view(0, 52, 3.45)
    k = ss((u - 1.0) / 1.9)
    with f.world() as p:
        p.box(-400, -200, 400, 0, LEAF, edge=INK, ew=1.6)
        p.box(-200, -2, 262, 2, STONE, edge=INK, ew=1)
        for n in range(9):                                                             # streams of air
            off = 12 + 9 * n
            path = [(x, max(roof_y(min(x, 232)) - .3 * max(0, x - 232), 20) + off * (1 - .25 * cl(-x / 300)) - 5) for x in np.linspace(-300, 276, 70)]
            path = [(-440 + 8 * q, 56 + off + 6 * math.sin(q * .6 + n)) for q in range(17)] + path + [(284 + 9 * q, 29.5 - 1.1 * q + off + 1.4 * math.sin(q * .7)) for q in range(16)]
            m = len(path)
            for s in range(3):
                v = (f.t * (.34 + .03 * (n % 3)) + s / 3 + n * .137) % 1.25
                a, b = int((v - .22) * m), int(v * m)
                seg = path[max(0, a):max(0, min(m, b))]
                if len(seg) > 2:
                    p.line(seg, INK, 4.4, .9)
                    p.line(seg, (CREAM, PALE, FOAM)[n % 3], 2.9)
        r = [q for q in ROOF if q[0] <= mix(-300, 276, k)]
        if len(r) > 2:
            low = [(x, y - 11 * math.sin(math.pi * cl((x + 176) / 330)) ** .6 * (1 if -176 < x < 154 else 0) - 3) for x, y in r]
            p.poly(r + low[::-1], RED, edge=INK, ew=1.4)
        px, py = r[-1] if r else ROOF[0]
        man(p, -60, 0, 70, 0, 1, arms=((58, 76), (-98, -104)), coat=True, top=PRUS)        # the engineer and his ribbon
        rib = [(-36 + 3 * q, 62 + 5 * math.sin(q * .5 - f.t * 9) + .3 * q) for q in range(26)]
        p.line(rib, INK, 5)
        p.line(rib, GOLD, 3)
        man(p, 70, 0, 64, 2, -1, arms=((86, 90), (-98, -104)))
    note(f, 'PETER RICE', 1540, 190, 64, f.k(i, .25, .3))


def nozzle(f, i):
    """The hall, cut open."""
    u = f.since(i)
    wash(f, 'day', .04)
    f.view(mix(-90, 10, ss(u / 4)), 60, mix(5.2, 4.5, ss(u / 4)))
    with f.world() as p:
        sun(p, 190, 120, 18)
        p.box(-400, -100, 400, -2, LEAF, edge=INK, ew=1)
        jet(p, 372, -2, .86, -1, t=f.t, tail=RED)
        p.poly([(-176, 56), (-176, 88)] + [q for q in ROOF if -176 < q[0] < 130] + [(130, 66), (130, 38), (96, 38), (96, 56)], '#f7ecce')
        hall(p, f.t, line=1)
        for x in (-166,):                                                               # the nozzles
            for d in (0, 1):
                p.poly([(x + 4, 72 + d * 9), (x + 20, 74 + d * 9), (x + 20, 80 + d * 9), (x + 4, 81 + d * 9)], RED, edge=INK, ew=.7)
        for n in range(7):
            off = 15 + 4.2 * n
            path = [(x, mix(78 + 2 * n, roof_y(x) - off - 3, ss((x + 150) / 90))) for x in np.linspace(-146, 118, 60)]
            for s in range(3):
                v = (f.t * (.42 + .04 * (n % 3)) + s / 3 + n * .21) % 1.3
                seg = path[max(0, int((v - .26) * 60)):max(0, min(60, int(v * 60)))]
                if len(seg) > 2:
                    fade = 1 - .3 * n / 7
                    p.line(seg, INK, 2.9, fade)
                    p.line(seg, (BLUE, PALE, ICE)[n % 3], 1.9, fade)
        for q in range(5):                                                              # a mobile that turns in the draught
            x = -110 + q * 48
            y = roof_y(x) - 22 - 3 * (q % 2)
            a = f.t * 1.3 + q
            p.line([(x, roof_y(x) - 12), (x, y)], INK, .6)
            p.poly([(x - 11 * math.cos(a), y - 2), (x, y + 3), (x + 11 * math.cos(a), y - 2), (x, y - 1)], RED, edge=INK, ew=.6)


def ten(f, i):
    """The circle the roof was cut from."""
    u = f.since(i)
    k = ss((u - .9) / 1.9)
    z = math.exp(mix(math.log(.30), math.log(.0138), ss((u - .35) / 1.9)))
    R = 26900.
    f.view(0, 500 - (535 - mix(520, 164, ss((u - .35) / 1.9))) / z, z, mid=535)
    wash(f, 'dawn', .12)
    with f.world() as p:
        q = p.unit
        ground_ = [(-140000, -200), (140000, -200), (90000, -90000), (-90000, -90000)]
        p.poly(ground_, BARK, edge=INK, ew=q * 6)
        for n in range(16):
            y = -3200 - n * 3900
            p.line([(x, y + 500 * math.sin(x * .00009 + n) + 180 * math.sin(x * .0004 + n)) for x in np.linspace(-72000, 72000, 90)], (BROWN, '#6e4936', WOOD)[n % 3], q * (7 - (n % 3)), .7)
        for a, b, c in np.random.default_rng(3).random((90, 3)):
            p.disc(-70000 + 140000 * a, -2500 - 60000 * b, 160 + 420 * c, '#6e4936', edge=INK, ew=q * 2)
        h = [(x, 400 + 3200 * math.exp(-((x - 21000) / 5200) ** 2) + 2300 * math.exp(-((x - 28500) / 4200) ** 2) + 2700 * math.exp(-((x + 27000) / 6000) ** 2)) for x in np.linspace(-72000, 72000, 140)]
        p.poly([(-72000, -250)] + h + [(72000, -250)], PINE, edge=INK, ew=q * 5)
        p.poly([(-15000, -200), (15000, -200), (14000, -1100), (-14000, -1100)], BLUE, edge=INK, ew=q * 4)
        p.poly([(-7400, 100), (7400, 100), (8200, -1100), (-8200, -1100)], SAND, edge=INK, ew=q * 4)
        arc = lambda a0, a1, n: [(R * math.sin(a), -R + 500 + R * math.cos(a)) for a in np.linspace(a0, a1, n)]
        if k > 0:
            for s in (-1, 1):
                pts = arc(0, s * math.pi * k, 120)
                p.line(pts, INK, q * 27)
                p.line(pts, CREAM, q * 18)
        for n in range(60):                                                                # panels on the ring
            a = n / 60 * 2 * math.pi
            if min(a, 2 * math.pi - a) < math.pi * k:
                x, y = R * math.sin(a), -R + 500 + R * math.cos(a)
                p.line([(x * .985, (y + R - 500) * .985 - R + 500), (x * 1.015, (y + R - 500) * 1.015 - R + 500)], INK, q * 3)
        for n in range(3):                                                                  # sparks that run around it
            a = (f.t * 1.7 + n * 2.1) % (2 * math.pi)
            if min(a, 2 * math.pi - a) < math.pi * k:
                p.disc(R * math.sin(a), -R + 500 + R * math.cos(a), q * 15, GOLD, edge=INK, ew=q * 4)
        a = 2790 / R
        pts = arc(-a, a, 20)
        p.line(pts, INK, max(q * 30, 300))
        p.line(pts, RED, max(q * 20, 210))
        if k > .9:
            g = ss((k - .9) / .1)
            y = -R + 500
            p.line([(-R * g, y), (R * g, y)], GOLD, q * 7)
            for s in (-1, 1):
                p.poly([(s * R * g, y), (s * (R * g - 1900), y + 950), (s * (R * g - 1900), y - 950)], GOLD)
    a, b = f.px(0, -R + 500)
    note(f, '10 MILES', a, b + 10, 100, ss((k - .8) / .2), CREAM, RED)
    a, b = f.px(0, 700)
    note(f, 'THE TERMINAL', a + 330, 122, 50, ss((u - 2.4) / .3))


def same(f, i):
    """Panels, one like the other."""
    u = f.since(i)
    wash(f, 'noon', .0)
    f.view(0, 0, mix(1.0, 1.07, ss(u / 4)))
    n0 = 0
    with f.world() as p:
        sun(p, 660, 330, 74)
        base = lambda x: 210 - 360 * ((x - 120) / 1000) ** 2
        q0 = f.t * 0
        r = np.random.default_rng(3)
        for row_ in range(7):
            for c_ in range(-10, 11):
                n0 += 1
                x = c_ * 112 + (row_ % 2) * 0
                y = base(x) - row_ * 108
                tilt = math.degrees(math.atan(-720 * (x - 120) / 1e6))
                t0 = .15 + .30 * row_ * .55 + .9 * ((c_ * 7 + row_ * 3) % 21) / 21
                v = eo((u - t0) / .55)
                if v <= 0:
                    continue
                fx, fy = x + (1 - v) * 260 * (r.random() - .5), y + (1 - v) * 620
                with p.at(fx, fy, tilt + (1 - v) * 130):
                    tone = (ICE, mix_hex(PALE, CREAM, .5), mix_hex(ICE, GREY, .18))[(c_ + row_ * 2) % 3]
                    p.box(-54, -52, 54, 52, tone, edge=INK, ew=5, r=3)
                    p.line([(-42, 34), (-42, -40)], FOAM, 7)
                    p.line([(30, 40), (42, 28)], FOAM, 6)
                    if 1 > v > .9 or (v >= 1 and u - t0 < .9):
                        p.box(-54, -52, 54, 52, FOAM, .5)
        for q, x in enumerate((-640, -250, 210, 600)):
            y = base(x) + 52
            man(p, x, y, 190, q, 1 if q % 2 else -1, helmet=(OCHRE, CREAM, RED, OCHRE)[q], arms=((-20 + 24 * math.sin(f.t * 7 + q), -40), (-60, -20)), lean=8)
            p.line([(x, y + 110), (x - 130, 700)], INK, 4)
    with f.world() as p:                                                                # the light slides over the steel
        x = -1500 + (u * 760) % 3200
        for d, w, a in ((0, 150, .22), (190, 50, .28)):
            p.poly([(x + d, -620), (x + d + w, -620), (x + d + w + 420, 210 - 360 * ((x + d + 300) / 1000) ** 2), (x + d + 420, 210 - 360 * ((x + d + 300) / 1000) ** 2)], FOAM, a)
    c = int(np.interp(u, [1.6, 3.6], [0, 82000]) // 1000 * 1000)
    if c:
        note(f, f'{c:,} PANELS', 380, 190, 80, 1, CREAM, RED)


def workers(f, i):
    """A sea of helmets in front of the steel."""
    u = f.since(i)
    wash(f, 'dawn', .0)
    f.view(0, 0, mix(1.12, 1.0, ss(u / 3)))
    with f.world() as p:
        sun(p, -520, 250, 120)
        for q in range(-3, 4):                                                         # the ribs of the roof
            x0 = q * 300
            s = 1.7
            pts = [(x0 + (x * .42 + 60) * 1.0, -120 + y * s * 2.1) for x, y in ROOF[::3]]
            p.line(pts, INK, 20)
            p.line(pts, PALE, 12)
        for k in range(3, 16, 3):
            pts = [(q * 300 + ROOF[k * 3][0] * .42 + 60, -120 + ROOF[k * 3][1] * 3.57) for q in range(-4, 5)]
            p.line(pts, INK, 11)
            p.line(pts, CREAM, 6)
        for q, (x, s) in enumerate(((-820, 1), (690, -1))):
            crane(p, x, -140, 560, 330, lambda p, x, y: p.box(x - 90, y - 24, x + 90, y, PALE, edge=INK, ew=5), face=s, drop=.24 + .1 * math.sin(f.t + q), t=f.t)
        for q in range(12):                                                            # welders
            k = (q * 5 % 15) * 3
            x, y = (q % 7 - 3) * 300 + ROOF[k][0] * .42 + 60, -120 + ROOF[k][1] * 3.57
            man(p, x, y + 4, 54, q, 1, helmet=OCHRE, line=False)
            if math.sin(f.t * 9 + q * 2) > .2:
                p.lamp(x + 20, y + 6, 56, '#fff6d8', .9)
                p.disc(x + 20, y + 6, 7, FOAM)
        p.box(-1100, -700, 1100, -140, '#a5744a', edge=INK, ew=5)
        for r_ in range(9):
            h = 62 + 26 * r_
            y = -196 - 34 * r_ - 4 * r_ ** 1.55
            n = int(2200 / (h * .52))
            for q in range(n):
                x = -1080 + (q + .5 * (r_ % 2)) * 2160 / n + 5 * math.sin(f.t * 3 + q * 2 + r_)
                yy = y + 5 * abs(math.sin(f.t * 4 + q * 1.7 + r_))
                tone = CLOTHES[(q * 3 + r_) % 7][0]
                s = h
                p.poly(curve([(x - .24 * s, yy - .6 * s), (x - .22 * s, yy + .30 * s), (x, yy + .44 * s), (x + .22 * s, yy + .30 * s), (x + .24 * s, yy - .6 * s)], 3, False), tone, edge=INK, ew=3)
                p.disc(x, yy + .56 * s, .15 * s, SKIN, edge=INK, ew=3)
                p.poly(curve([(x - .19 * s, yy + .58 * s), (x - .15 * s, yy + .74 * s), (x, yy + .80 * s), (x + .15 * s, yy + .74 * s), (x + .19 * s, yy + .58 * s)], 3, False), (OCHRE, CREAM, OCHRE, RED, CREAM, GOLD)[(q * 5 + r_ * 3) % 6], edge=INK, ew=3)
    c = int(np.interp(u, [.1, 1.5], [0, 10000]) // 100 * 100)
    big(f, i, f'{c:,}', 250, 200, CREAM, sub='WORKERS')


def basement(f, i):
    """A block of earth comes out like a drawer."""
    u = f.since(i)
    wash(f, 'day', .02)
    k = ss((u - .7) / 1.5)
    f.view(mix(0, 104, k), 14, mix(3.2, 2.35, k))
    with f.world() as p:
        p.box(-500, -300, 500, -2, SOIL, edge=INK, ew=1.6)
        band(p, -500, 500, -2, -300, SOIL, 'rock', 4, n=130, size=1.3, line=False)
        p.line([(-500, -2), (500, -2)], INK, 2)
        hole = [(-170, -2), (170, -2), (170, -30), (-170, -30)]
        if k > 0:
            p.poly(hole, CREAM, edge=INK, ew=1.6)
            for x in range(-150, 160, 37):
                p.box(x - 2, -30, x + 2, -2, GREY, edge=INK, ew=.8)
        hall(p, f.t)
        # the drawer: out to the right and up on a hook
        dx, dy = 420 * k ** 1.3 + 9 * k * math.sin(f.t * 1.8), 74 * ss(k * 1.2) + 4 * k * math.sin(f.t * 2.3)
        q = [(-170 + dx, -2 + dy), (170 + dx, -2 + dy), (170 + dx, -30 + dy), (-170 + dx, -30 + dy)]
        if k < .02:
            p.line(hole + hole[:1], RED, 3, ss((u - .2) / .3), dash=[9, 6])
        else:
            p.poly(q, '#b9804f', edge=INK, ew=2)
            with p.clip(q):
                band(p, -170 + dx, 170 + dx, -2 + dy, -30 + dy, '#b9804f', 'rock', 9, n=50, size=1.3, line=False)
            p.poly([(-170 + dx, -2 + dy), (170 + dx, -2 + dy), (190 + dx, 10 + dy), (-150 + dx, 10 + dy)], PINE, edge=INK, ew=1.6)
            for s in (-120, 120):
                p.line([(s + dx, 6 + dy), (dx, 190 + dy)], INK, 2)
            p.line([(dx, 190 + dy), (dx, 400)], INK, 2.4)
            for n in range(12):
                v = (f.t * .9 + n / 12) % 1
                p.disc(-160 + dx + 29 * n, -32 + dy - 50 * v * v, 2.6, SOIL, 1 - v, edge=INK, ew=.8)
    a, b = f.px(0, -16)
    note(f, 'BASEMENT', a, b, 44, ss((u - 1.9) / .3))


def long_house(p, x0, x1, y, h, dip=lambda s: 0., tone=PALE, lit=0., n=60):
    """The whole mile from the side; dip(s) moves each part down."""
    xs = np.linspace(-1, 1, n)
    top = [(mix(x0, x1, (s + 1) / 2), y + h * mix(mix(.16, .62, (1 - abs(s)) ** .8), 1, ss((.25 - abs(s)) / .10)) + dip(s)) for s in xs]
    low = [(mix(x0, x1, (s + 1) / 2), y + dip(s)) for s in xs]
    p.poly(low + top[::-1], tone, edge=INK, ew=p.unit * 4)
    for k in range(1, n - 1, 1):
        a, b = low[k], top[k]
        p.line([(a[0], a[1] + h * .05), (a[0], mix(a[1], b[1], .72))], INK, p.unit * 2.6)
    p.line([(a, b + h * .04) for a, b in low], mix_hex(tone, INK, .5), p.unit * 6)
    p.line([(a, mix(b, d, .76)) for (a, b), (_, d) in zip(low, top)], INK, p.unit * 2.6)
    return low, top


def speeds(f, i):
    """Three parts, three needles."""
    u = f.since(i)
    wash(f, 'dusk', -.05)
    k = ss((u - .3) / 3.0)
    f.view(0, 0, 1)
    mid_, wing = 60 * k, 128 * k
    dip = lambda s: -mix(wing, mid_, ss((.34 - abs(s)) / .18))
    with f.world() as p:
        sun(p, 0, 120, 190, '#e8633c')
        xs = np.linspace(-1, 1, 80)
        soil = [(930 * s, -96 + dip(s)) for s in xs]
        p.poly([(-1100, -700), (-1100, -96)] + [(-960, -96)] + soil + [(960, -96), (1100, -96), (1100, -700)], SOIL, edge=INK, ew=6)
        for n in range(6):
            p.line([(930 * s * 1.2, -170 - 62 * n + dip(s) * (1 - n / 7)) for s in np.linspace(-1, 1, 60)], (BROWN, SAND, WOOD)[n % 3], 7, .8)
        long_house(p, -900, 900, -92, 250, dip, PALE)
        for x, d, n in ((-620, wing, 0), (0, mid_, 1), (620, wing, 2)):
            y = -190 - d
            a = 60 + 10 * math.sin(f.t * 5)
            tone = RED if n != 1 else GOLD
            s = 1 if n != 1 else .62
            p.poly([(x - 20 * s, y), (x + 20 * s, y), (x + 20 * s, y - a * s), (x + 50 * s, y - a * s), (x, y - (a + 66) * s), (x - 50 * s, y - a * s), (x - 20 * s, y - a * s)], tone, edge=CREAM, ew=5)
    for x, d, name, tone in ((340, 1.0, 'WING', RED), (960, .47, 'MIDDLE', BLUE), (1580, 1.0, 'WING', RED)):                # dials
        p = screen(f)
        y = 250
        p.disc(x, y, 104, CREAM, edge=INK, ew=8)
        for q in range(11):
            a = math.radians(210 - 24 * q)
            p.line([(x + 80 * math.cos(a), y - 80 * math.sin(a)), (x + 92 * math.cos(a), y - 92 * math.sin(a))], INK, 5)
        a = math.radians(210 - 200 * d * ss((u - .2) / .8) - 5 * math.sin(f.t * 7 + x))
        p.line([(x, y), (x + 74 * math.cos(a), y - 74 * math.sin(a))], tone, 10)
        p.disc(x, y, 12, INK)
        note(f, name, x, y + 150, 46, 1, CREAM, tone)


def bend(f, i):
    """Two hands and a long, stiff thing."""
    u = f.since(i)
    wash(f, 'dawn', -.05)
    f.view(0, 0, 1)
    down = ss(u / 1.2)
    k = ss((u - 1.05) / 1.0)
    snap = u - 2.15
    y0 = mix(190, 60, down)
    b = 190 * k if snap < 0 else 190 + 60 * eo(snap * 2)
    dip = (lambda s: b * (1 - s * s) * .9) if snap < 0 else (lambda s: b * (1 - abs(s)) * 1.15 - 60)
    f.shake(9 * max(0, 1 - snap * 3) if snap > 0 else 1.5 * k)
    with f.world() as p:
        p.disc(0, -30, 330, '#f3b98a')
        if snap < 0:
            long_house(p, -700, 700, y0 - 110, 200, dip, PALE)
        else:                                                                             # two halves
            for s0 in (-1, 1):
                with p.at(s0 * 8, 0):
                    edge = [(0, -900), (s0 * 30, y0 - 20), (s0 * -6, y0 + 60), (s0 * 26, y0 + 130), (0, y0 + 210), (s0 * 22, 900), (s0 * 1200, 900), (s0 * 1200, -900)]
                    with p.clip(edge):
                        long_house(p, -700, 700, y0 - 110, 200, dip, PALE)
            debris(p, 0, y0 + 230, snap, 44, 420, 22, (PALE, CREAM, ICE, RED), 7, 620)
        for s in (-1, 1):                                                                  # the hands
            y = y0 - 110 + dip(.93)
            p.poly(curve([(s * 650, y - 70), (s * 640, y + 20), (s * 690, y + 84), (s * 820, y + 96), (s * 980, y + 70), (s * 980, y - 96), (s * 800, y - 104)], 6), SKIN, edge=INK, ew=7)
            for q in range(4):
                a_, b_ = (s * (628 + 46 * q), y + 96 - 8 * q), (s * (634 + 46 * q), y + 2 - 5 * q)
                p.line([a_, b_], INK, 54)
                p.line([a_, b_], SKIN, 41)
            p.line([(s * 790, y - 62), (s * 640, y - 74)], INK, 62)
            p.line([(s * 790, y - 62), (s * 640, y - 74)], SKIN, 48)
            p.poly([(s * 930, y - 110), (s * 1000, y + 92), (s * 1300, y + 60), (s * 1300, y - 230)], (PRUS, RED)[s > 0], edge=INK, ew=7)
    note(f, 'SINK: FINE', 960, 150, 66, ss((u - .1) / .25) * (1 - ss((u - 1.05) / .15)), CREAM, PINE)
    note(f, 'BEND: NEVER', 960, 150, 76, ss((u - 1.25) / .25), CREAM, RED)


def ore(f, i):
    """Black, heavy stones on the basement floor."""
    u = f.since(i)
    wash(f, 'room', .3)
    f.view(mix(-6, 6, ss(u / 4)), 3, 17)
    k = ss((u - 1.3) / 2.2)
    with f.world() as p:
        p.box(-80, -14, 80, 30, '#d9c396')
        p.box(-80, 24, 80, 40, STONE, edge=INK, ew=.4)
        p.box(-80, -60, 80, -14, STONE, edge=INK, ew=.5)
        band(p, -80, 80, -17, -60, SOIL, 'rock', 3, n=70, size=1.8)
        for x in range(-66, 70, 22):                                                        # columns
            p.box(x - 1.6, -14, x + 1.6, 24, GREY, edge=INK, ew=.3)
            p.box(x - 3.2, -14, x + 3.2, -12.4, INK)
            p.poly([(x + 9, 24), (x + 13, 24), (x + 12.4, 22.4), (x + 9.6, 22.4)], RED, edge=INK, ew=.2)
            p.lamp(x + 11, 21, 12, '#fff0c0', .5)
        lay = lambda x: -14 + 6.2 * k * ss((66 * k * 1.9 - 62 - x) / 16)
        xs = np.linspace(-80, 80, 90)
        bed_ = [(x, lay(x)) for x in xs] + [(80, -14), (-80, -14)]
        p.poly(bed_, '#4a3236', edge=INK, ew=.4)
        r = np.random.default_rng(8)
        pts = [(a, mix(-13.4, lay(a) - .2, b)) for a, b in zip(r.uniform(-80, 80, 360), r.random(360)) if lay(a) > -13.2]
        rocks(p, pts, 1.1, 0, 5, ('#3a2a34', '#5a3a3c', '#2c2430', '#7a3a34'))
        tx = mix(-44, 22, cl(u / 4.2))                                                       # the truck that brings it
        truck(p, tx, max(-14, lay(tx)) if False else -14 + 6.2 * ss((u - 1.2) / .8), .62, 1, f.t, load='#4a3236', tone=OCHRE, tip=ss((u - .9) / .7))
        for q in range(30):
            v = (f.t * 1.5 + q / 30) % 1
            x = tx - 9 - 3.5 * v + 1.6 * math.sin(q * 2)
            rocks(p, [(x, mix(-1.5, lay(x) + .5, v * v))], .8, f.t, q, ('#3a2a34', '#5a3a3c')) if u > 1.2 else None
        for q, x in enumerate((-30, 34, 48)):
            y = lay(x)
            man(p, x, y, 5.8, q, -1 if q else 1, helmet=(OCHRE, CREAM, RED)[q], arms=((-30 + 22 * math.sin(f.t * 5 + q), -50), (-60, -40)))
            p.line([(x - 2.6 if q else x + 2.6, y + 3.6), (x - 4.4 if q else x + 4.4, y + .1)], INK, .22)
    big(f, i, 'IRON ORE', 260, 150, CREAM, delay=2.0)


def notenough(f, i):
    """The scale gets closer to level, not level."""
    u = f.since(i)
    wash(f, 'noon', .0)
    f.view(0, 0, mix(1, 1.06, ss(u / 3)))
    a = mix(17, 6, ss((u - .2) / 1.1)) + 1.1 * math.sin(f.t * 3) * math.exp(-max(0, u - 1.3) * .8)
    with f.world() as p:
        p.box(-1100, -700, 1100, -370, WOOD, edge=INK, ew=6)
        p.poly([(-210, -370), (210, -370), (90, -310), (40, 250), (-40, 250), (-90, -310)], GOLD, edge=INK, ew=7)
        with p.at(0, 250, a):
            p.poly(curve([(-640, 6), (-300, 34), (0, 44), (300, 34), (640, 6), (640, -16), (300, 4), (0, 10), (-300, 4), (-640, -16)], 4), GOLD, edge=INK, ew=7)
        p.disc(0, 262, 44, RED, edge=INK, ew=7)
        r = math.radians(a)
        for s, what in ((-1, 'earth'), (1, 'house')):
            x, y = s * 630 * math.cos(r), 250 + s * 630 * math.sin(r)
            for d in (-210, 210):
                p.line([(x, y - 6), (x + d, y - 330)], INK, 6)
            p.poly(curve([(x - 250, y - 326), (x - 170, y - 388), (x, y - 404), (x + 170, y - 388), (x + 250, y - 326)], 6, False), GOLD, edge=INK, ew=7)
            if what == 'earth':
                p.box(x - 180, y - 326, x + 180, y - 120, SOIL, edge=INK, ew=7)
                with p.clip([(x - 180, y - 326), (x + 180, y - 326), (x + 180, y - 120), (x - 180, y - 120)]):
                    band(p, x - 180, x + 180, y - 120, y - 326, SOIL, 'rock', 4, n=34, size=2.2, line=False)
                p.box(x - 190, y - 132, x + 190, y - 112, PINE, edge=INK, ew=6)
            else:
                k = ss((u - .1) / 1.0)
                pts = [(x - 160 + 320 * m, y - 318 + 30 * n * k) for m, n in np.random.default_rng(4).random((60, 2)) * (1, 1.4)]
                rocks(p, pts, 19, 0, 5, ('#3a2a34', '#5a3a3c', '#2c2430'))
                long_house(p, x - 190, x + 190, y - 288 + 20 * k, 150, lambda s: 0, PALE, n=24)
                for q in range(9):
                    v = (f.t * 1.6 + q / 9) % 1
                    if u < 1.5:
                        rocks(p, [(x - 90 + 24 * q, mix(600, y - 250, v))], 16, f.t, q, ('#3a2a34', '#5a3a3c'))
    note(f, 'THE EARTH THEY TOOK', 430, 880, 46, 0)
    note(f, 'STILL OFF', 960, 150, 84, f.k(i, 1.35, .25), CREAM, RED)


# --- jacks -------------------------------------------------------------------------------------------
def car(p, x, y, s, flat=0., up=0., tone=RED):
    """A small car, 150 long. flat: the front tire, up: how far the jack has lifted the front."""
    with p.at(x - 48 * s, y, 7 * up, s):
        with p.at(48, 0):
            w = 2.2
            p.poly(curve([(-82, 14), (-84, 40), (-62, 48), (-40, 76), (24, 78), (48, 50), (80, 42), (84, 16)], 5, False), tone, edge=INK, ew=w)
            p.poly([(-46, 49), (-33, 70), (-8, 71), (-8, 49)], PALE, edge=INK, ew=w)
            p.poly([(-2, 49), (-2, 71), (20, 71), (36, 49)], PALE, edge=INK, ew=w)
            p.line([(-5, 46), (-5, 16)], INK, w)
            p.disc(80, 34, 5, GOLD, edge=INK, ew=w)
            p.box(-88, 12, 88, 18, GREY, edge=INK, ew=w)
            p.disc(-48, 14, 15, INK)
            p.disc(-48, 14, 7, STONE)
            if flat:
                p.poly(curve([(32, 16), (36, 26), (48, 29), (60, 26), (64, 16), (70, 1), (26, 1)], 5), INK)
            else:
                p.disc(48, 14, 15, INK)
            p.disc(48, 15, 7, STONE)


def tire(f, i):
    u = f.since(i)
    wash(f, 'dusk', -.1)
    f.view(0, -110, 1)
    up = ss((u - .5) / 1.3) + .03 * math.sin(f.t * 9) * (u < 1.8)
    with f.world() as p:
        sun(p, 520, 10, 150, '#e8633c')
        p.poly([(-1100, -120), (-700, 110), (-420, -30), (-60, 160), (300, -60), (640, 90), (1100, -100), (1100, -400), (-1100, -400)], '#54405a', edge=INK, ew=5)
        bars(p, -300 + 10 * f.t, -60, 700, '#c79a86', 3, 3, 30, .9)
        p.box(-1100, -700, 1100, -240, '#4a5560', edge=INK, ew=6)
        p.line([(-1100, -262), (1100, -262)], CREAM, 9)
        for q in range(-6, 7):
            p.box(q * 190 - 60, -560, q * 190 + 60, -548, GOLD)
        for x in (-860, 830):                                                          # trees of a country road
            p.poly(curve([(x - 20, -250), (x - 12, 120), (x + 12, 120), (x + 20, -250)], 4), BARK, edge=INK, ew=5)
            for q in range(4):
                p.poly(curve([(x - 150 + 20 * q, 90 + 70 * q), (x, 190 + 70 * q), (x + 150 - 20 * q, 90 + 70 * q), (x, 60 + 70 * q)], 5), PINE, edge=INK, ew=5)
        y = -430
        jx = 190                                                                         # the jack
        h = 64 + 66 * up
        car(p, 30, y, 4.4, 1, 1.25 * up)
        for d in (-1, 1):
            p.line([(jx - d * 46, y + 6), (jx, y + h)], INK, 16)
            p.line([(jx - d * 46, y + 6), (jx, y + h)], OCHRE, 9)
            p.line([(jx - d * 46, y + 6), (jx + d * 46, y + h * .5)], INK, 7)
        p.box(jx - 60, y - 2, jx + 60, y + 12, INK)
        p.box(jx - 26, y + h - 4, jx + 26, y + h + 10, OCHRE, edge=INK, ew=4)
        a = f.t * 9
        p.line([(jx + 46, y + h * .5), (jx + 330, y + 70), (jx + 330 + 34 * math.cos(a), y + 70 + 34 * math.sin(a))], INK, 12)
        man(p, 610, y - 30, 470, 4, -1, arms=((-60 + 9 * math.cos(a), -6 + 9 * math.sin(a)), (-100, -40)), sit=False, lean=24, top=CREAM, legs=PRUS)
        spare = -560
        p.disc(spare, y + 62, 66, INK)
        p.disc(spare, y + 62, 31, STONE, edge=CREAM, ew=5)


def columns(f, i):
    """Under the terminal: columns as far as the lamps reach."""
    u = f.since(i)
    f.img[:] = bgr('#2a2430')
    cam = Cam((-46 + 2 * u, mix(-60, 30, cl(u / 4.6)), 9.5), (30 + 2 * u, mix(160, 250, cl(u / 4.6)), 6.5), 56, (W / 2, 520))
    st = Stage(f, cam)
    st.poly([(-400, -80, 0), (400, -80, 0), (400, 900, 0), (-400, 900, 0)], '#8a6f58', edge=None)
    st.poly([(-400, -80, 22), (400, -80, 22), (400, 900, 22), (-400, 900, 22)], '#4b3d40', edge=None)
    for y in range(-60, 900, 30):
        st.line([(-400, y, 22), (400, y, 22)], INK, 3, .8)
    for x in range(-390, 400, 30):
        st.line([(x, -80, 0), (x, 900, 0)], '#6d5646', 2.4)
        st.line([(x, -80, 22), (x, 900, 22)], INK, 3, .8)
    k = lambda y: ss((u - 2.3 - (y - cam.e[1]) / 260) / .35)
    for gy in range(880, -70, -30):
        if cam.q((0, gy, 6))[2] < 6:
            continue
        depth = cl((gy - cam.e[1]) / 620)
        for gx in sorted(range(-390, 400, 30), key=lambda v: -abs(v - cam.e[0])):
            x = gx
            if cam.q((x, gy, 6))[2] < 9:
                continue
            sx, _ = cam((x, gy, 5))
            if not -200 < sx < W + 200:
                continue
            fog = lambda c: mix_hex(c, '#2a2430', depth * .8)
            up = .9 * k(gy) * (.6 + .4 * math.sin(f.t * 3 + gy * .05 + gx * .03))
            if depth < .75:
                for dx, dy in ((-2.6, -2.6), (2.6, -2.6)):
                    st.box(x + dx - .8, gy + dy - .8, x + dx + .8, gy + dy + .8, 0, 3.0 + up, fog(GOLD), fog(RED), fog(BROWN), w=2)
            st.box(x - 3.6, gy - 3.6, x + 3.6, gy + 3.6, 3.0 + up, 4.6 + up, fog(CREAM), fog(GREY), fog(GREY), w=2)
            st.box(x - 1.7, gy - 1.7, x + 1.7, gy + 1.7, 4.6 + up, 22, fog(CREAM), fog(CREAM), fog(STONE), w=2.2)
        if (gy // 30) % 3 == 0 and depth < .8:
            for gx in range(-375, 390, 60):
                if cam.q((gx, gy, 19))[2] > 9:
                    a, b = cam((gx, gy, 20))
                    s = cam.scale((gx, gy, 20))
                    st.p.lamp(a, b, 15 * s, '#ffe2a0', .55 * (1 - depth))
                    st.p.disc(a, b, .7 * s, '#fff6d8', 1 - depth * .5)
    for q, (x, y) in enumerate(((14, 92), (-22, 140))):
        yy = y + cam.e[1] * 0
        if cam.q((x, yy, 0))[2] > 10:
            sx, sy = cam((x, yy, 0))
            s = cam.scale((x, yy, 0))
            with st.p.at(sx, sy, 0, 1):
                st.p.c.scale(1, -1)
                man(st.p, 0, 0, 5.9 * s, q + 1, 1 if q else -1, helmet=(OCHRE, CREAM)[q], arms=((20, 50), (-98, -104)), step=.3 * math.sin(f.t * 4))
    big(f, i, '900', 240, 200, CREAM, sub='COLUMNS', delay=.5)


def tube(f, i):
    """Water between two columns keeps its level while one goes down."""
    u = f.since(i)
    wash(f, [(0, '#4b3d40'), (.2, '#a58a68'), (1, '#c9ab7c')])
    f.view(0, 0, 1)
    d = 74 * ss((u - 2.2) / 1.9)
    with f.world() as p:
        p.box(-1100, 400, 1100, 700, STONE, edge=INK, ew=6)
        p.box(-1100, -700, 1100, -370, '#8a6f58', edge=INK, ew=6)
        lev = 60
        for x, dd in ((-520, 0), (520, d)):
            p.box(x - 84, -400, x + 84, 600, CREAM, edge=INK, ew=7)
            p.box(x - 84, -400, x - 52, 600, STONE)
            p.line([(x - 84, -400), (x - 84, 600)], INK, 7)
            with p.at(0, -dd):
                p.box(x - 126, -380, x + 126, -330, GREY, edge=INK, ew=6)
                for n in range(7):
                    yy = -120 + 60 * n
                    p.line([(x + 84 * (1 if x < 0 else -1), yy), (x + (40 if x < 0 else -40), yy)], INK, 7)
                p.poly([(x + (74 if x < 0 else -74), 60), (x + (22 if x < 0 else -22), 84), (x + (22 if x < 0 else -22), 36)], RED, edge=INK, ew=4)
        # the tube: a U along the floor
        xl, xr = -396, 396
        path = [(xl, 250), (xl, -250), (xl + 60, -310), (xr - 60, -310), (xr, -250), (xr, 250)]
        p.line(path, INK, 62)
        p.line(path, ICE, 50)
        wat = [(xl, lev), (xl, -250), (xl + 60, -310), (xr - 60, -310), (xr, -250), (xr, lev)]
        p.line(wat, BLUE, 46, round_=False)
        for x in (xl, xr):
            p.poly([(x - 23, lev - 10), (x + 23, lev - 10), (x + 23, lev + 5 * math.sin(f.t * 3 + x)), (x - 23, lev - 5 * math.sin(f.t * 3 + x))], BLUE)
            p.line([(x - 14, 220), (x - 14, -230)], FOAM, 6, .8)
        for n in range(7):
            v = (f.t * .22 + n / 7) % 1
            p.disc(mix(xl + 40, xr - 40, v), -310 + 7 * math.sin(f.t * 3 + n), 7, ICE, edge=INK, ew=2)
        g = ss((u - 1.5) / .6)
        p.line([(-520, lev), (mix(-520, 520, g), lev)], RED, 7, 1, dash=[24, 16])
        man(p, 0, -560, 560, 1, 1, helmet=OCHRE, arms=((12 + 14 * math.sin(f.t * 2.2), 34 + 10 * math.sin(f.t * 2.2)), (-98, -104)))
        p.lamp(-180 + 30 * math.sin(f.t * .9), 330, 560, '#fff0c0', .34 + .05 * math.sin(f.t * 7))
        if d > 3:
            x = 720
            p.line([(x, 60), (x, 60 - d)], RED, 9)
            for y in (60, 60 - d):
                p.line([(x - 26, y), (x + 26, y)], RED, 9)
    note(f, 'LEVEL', 960, 500 - 60, 54, ss((u - 1.9) / .3) * 0)


def red(f, i):
    """The plan of the terminal on a wall, one lamp per column."""
    u = f.since(i)
    wash(f, [(0, '#1b2a3c'), (1, '#2f4658')])
    f.view(0, 0, mix(1, 1.12, ss((u - .8) / 1.6)))
    blink = .5 + .5 * math.sin(f.t * 11)
    with f.world() as p:
        p.box(-900, -130, 900, 430, NIGHT, edge=INK, ew=9, r=12)
        p.box(-870, -100, 870, 400, '#142a44', edge=PALE, ew=4, r=8)
        out = [(-830, 140), (-820, 176), (-220, 196), (-214, 300), (214, 300), (220, 196), (820, 176), (830, 140), (820, 124), (220, 116), (214, 20), (-214, 20), (-220, 116), (-820, 124)]
        p.poly(out, '#1d3f5f', edge=PALE, ew=5)
        bad = (430, 158)
        dots = [(x, y) for x in range(-800, 801, 26) for y in (136, 150, 164) if abs(x) > 220] + [(x, y) for x in range(-200, 201, 26) for y in range(40, 290, 26)]
        b0 = min(dots, key=lambda q: math.hypot(q[0] - bad[0], q[1] - bad[1]))
        on = ss((u - .9) / .2)
        for x, y in dots:
            hot = (x, y) == b0
            near = math.hypot(x - b0[0], y - b0[1]) < 40
            tone = mix_hex(LEAF, RED if hot else GOLD, on if hot else on * near)
            p.disc(x, y, 6.5 if not hot else 6.5 + 9 * on, tone)
            if hot and on:
                p.lamp(x, y, 100, '#ff6a4a', .8 * on * blink)
                for q in range(2):
                    v = (f.t * 1.1 + q / 2) % 1
                    p.disc(x, y, 20 + 80 * v, None, on * (1 - v), edge=RED, ew=6)
        for q in range(5):                                                                     # a strip chart
            p.line([(-840 + 8 * k, -40 + 14 * math.sin(k * .3 + q * 2 + f.t * 2) * math.exp(-((k - 30 * q - 20) / 22) ** 2)) for k in range(0, 210, 2)], (PALE, LEAF, GOLD, BLUE, ROSE)[q], 3, .7)
        p.box(-1100, -700, 1100, -330, '#3d2f30', edge=INK, ew=6)
        p.box(-760, -330, 560, -230, GREY, edge=INK, ew=6, r=8)
        for q in range(16):
            p.disc(-710 + q * 80, -280 + 18 * (q % 2), 12, (RED, GOLD, LEAF, CREAM)[q % 4], edge=INK, ew=4)
        jump = ss((u - 1.0) / .25)
        man(p, 40, -640 + 26 * jump, 560, 0, 1, arms=((mix(-50, 46, jump), mix(-10, 58, jump)), (-98, -104)))
        man(p, -420, -660, 540, 4, 1, arms=((-40, 50), (-98, -104)), long_hair=True)
        p.box(-286, -286, -256, -250, CREAM, edge=INK, ew=4)


def night(f, i):
    """Down the stairs, with lamps."""
    u = f.since(i)
    f.img[:] = bgr('#141c2e')
    f.view(0, 0, mix(1.06, 1.0, ss(u / 3)))
    with f.world() as p:
        p.box(-1100, 330, 1100, 700, '#0f1830')
        for q in range(6):                                                               # the hall above, asleep
            x = -820 + q * 330
            p.box(x - 120, 356, x + 120, 700, '#22395a', edge=INK, ew=6)
        p.disc(420, 470, 54, CREAM)
        p.box(-1100, 300, 1100, 336, STONE, edge=INK, ew=6)
        p.poly([(-1100, 300), (1100, 300), (1100, -700), (-1100, -700)], '#3a2e38')
        for y in range(-640, 300, 64):                                                       # wall of blocks
            for x in range(-1100, 1100, 150):
                p.box(x + (y // 64 % 2) * 75, y, x + (y // 64 % 2) * 75 + 146, y + 60, '#443641', edge='#2c2430', ew=4)
        n = 13
        st_ = lambda q: (-900 + 128 * q, 250 - 62 * q)
        pts = []
        for q in range(n + 1):
            x, y = st_(q)
            pts += [(x, y), (x + 128, y)]
        p.poly([(-1100, 250)] + pts + [(1100, -700), (-1100, -700)], '#77616a', edge=INK, ew=8)
        for q in range(n + 1):
            x, y = st_(q)
            p.box(x, y - 8, x + 128, y + 6, CREAM, edge=INK, ew=4)
        for q in range(0, n, 2):                                                               # hand rail
            x, y = st_(q)
            p.line([(x + 30, y), (x + 30, y + 150)], GREY, 8)
        p.line([(st_(0)[0], st_(0)[1] + 150), (st_(n)[0], st_(n)[1] + 150)], INK, 17)
        p.line([(st_(0)[0], st_(0)[1] + 150), (st_(n)[0], st_(n)[1] + 150)], OCHRE, 10)
        for q in range(5):                                                                      # five workers
            g = u * 1.25 + 6.4 - q * 1.65
            e, fr = int(math.floor(g)), g - math.floor(g)
            x0, y0 = st_(e)
            x1, y1 = st_(e + 1)
            x = mix(x0, x1, fr) + 64
            y = mix(y0, y1, ss(fr)) + 14 * math.sin(math.pi * fr)
            lx, ly = x + 92, y + 138
            p.poly([(lx, ly), (lx + 560, ly - 120), (lx + 520, ly - 420)], '#ffe2a0', .16)
            p.lamp(lx, ly, 260, '#ffe2a0', .5)
            man(p, x, y, 300, q + 1, 1, helmet=(OCHRE, CREAM, RED, OCHRE, CREAM)[q], step=.55 * math.cos(math.pi * g), arms=((-34, 4), (-98, -104)))
            p.box(lx - 12, ly - 15, lx + 15, ly + 15, GOLD, edge=INK, ew=4, r=4)
            if q % 2 == 0:
                p.box(x - 120, y + 44, x - 52, y + 88, RED, edge=INK, ew=5, r=4)
                p.line([(x - 104, y + 88), (x - 104, y + 102), (x - 68, y + 102), (x - 68, y + 88)], INK, 5)
    note(f, '1:00 A.M.', 1560, 180, 66, 0)


def jack(p, x, y, s, up, t, hose=1):
    """A hydraulic jack, 120 wide, standing on y."""
    with p.at(x, y, 0, s):
        w = 5
        p.box(-64, 0, 64, 16, INK)
        p.box(-52, 14, 52, 120, RED, edge=INK, ew=w, r=5)
        p.box(-44, 18, -28, 114, ROSE)
        p.box(-58, 104, 58, 124, OCHRE, edge=INK, ew=w)
        p.box(-30, 122, 30, 128 + up, PALE, edge=INK, ew=w)
        p.line([(-18, 126), (-18, 126 + up)], FOAM, 7)
        p.box(-40, 126 + up, 40, 144 + up, GREY, edge=INK, ew=w)
        if hose:
            p.line(curve([(52, 40), (96, 30), (120, -10), (190, -12), (300, -12)], 7, False), INK, 15)
            p.line(curve([(52, 40), (96, 30), (120, -10), (190, -12), (300, -12)], 7, False), GREY, 8)


def four(f, i):
    u = f.since(i)
    wash(f, [(0, '#3a2e38'), (.5, '#6a5560'), (1, '#8a6f58')])
    f.view(0, 0, mix(1.0, 1.08, ss(u / 4)))
    up = 26 * ss((u - 1.9) / 1.8) + 1.5 * math.sin(f.t * 21) * (1.9 < u < 3.7)
    f.shake(1.6 if 1.9 < u < 3.8 else 0)
    with f.world() as p:
        p.box(-1100, -700, 1100, -330, '#a88a6a', edge=INK, ew=7)
        p.lamp(0, 380, 700, '#ffe2a0', .35)
        base = -330
        for x in (-215, 215):                                                                   # the two behind
            jack(p, x, base + 46, 1.15, up / 1.15, f.t, 0)
        y = base + 46 + 1.15 * 144 + up
        p.poly([(-380, y), (380, y), (440, y - 60), (-440, y - 60)], GREY, edge=INK, ew=7)
        p.box(-440, y - 96, 440, y - 58, mix_hex(GREY, CREAM, .3), edge=INK, ew=7)
        p.box(-120, y, 120, 800, CREAM, edge=INK, ew=8)
        p.box(-120, y, -74, 800, STONE)
        p.line([(-120, y), (-120, 800)], INK, 8)
        for s in (-1, 1):
            p.poly([(s * 120, y), (s * 300, y), (s * 120, y + 190)], STONE, edge=INK, ew=7)
        for q, x in enumerate((-340, 340)):                                                      # and two in front
            t0 = .2 + .35 * q
            jack(p, x, base - 30, 1.42, up / 1.42 * 1.0, f.t, 1)
        man(p, -740, base - 90, 560, 1, 1, helmet=OCHRE, arms=((-16, 18), (-98, -104)))
        p.box(-620, base + 330, -500, base + 450, CREAM, edge=INK, ew=6, r=8)                     # gauge in his hand
        a = math.radians(210 - 200 * ss((u - 1.9) / 1.8))
        p.line([(-560, base + 376), (-560 + 44 * math.cos(a), base + 376 + 44 * math.sin(a))], RED, 8)
        for s in (-1, 1):
            yy = y + 250 + 9 * math.sin(f.t * 6)
            p.poly([(s * 250 - 22, yy), (s * 250 + 22, yy), (s * 250 + 22, yy + 60), (s * 250 + 52, yy + 60), (s * 250, yy + 126), (s * 250 - 52, yy + 60), (s * 250 - 22, yy + 60)], RED, ss((u - 2.0) / .3), edge=CREAM, ew=5)
    note(f, '300 TONS EACH', 1520, 210, 72, f.k(i, 1.7, .3), CREAM, RED)


def macro(f, k, plate_=0., rest=0., hand=True):
    """The joint at the foot of a column, as big as a door."""
    wash(f, [(0, '#6a5560'), (1, '#b59a76')])
    f.view(0, 0, 1)
    gap = 118 * k
    with f.world() as p:
        p.box(-1100, -700, 620, -130, GREY, edge=INK, ew=8)
        p.box(-1100, -170, 620, -130, mix_hex(GREY, CREAM, .35), edge=INK, ew=6)
        y = -130 + gap - rest
        if plate_ > 0:
            x = mix(1300, -1100, plate_)
            p.box(x, -130, max(620, x + 1700) if plate_ < 1 else 620, -130 + 92, OCHRE, edge=INK, ew=7)
            p.line([(x + 20, -60), (620, -60)], CREAM, 7, .7)
            if plate_ < .98 and hand:
                hx = max(700, x + 900) if x < 400 else x + 420
                p.poly(curve([(hx - 90, -20), (hx - 130, 20), (hx - 60, 62), (hx + 60, 74), (hx + 300, 130), (hx + 900, 160), (hx + 900, -190), (hx + 300, -200), (hx + 40, -190), (hx - 70, -160), (hx - 20, -128)], 6), CREAM, edge=INK, ew=7)
                for q in range(3):
                    p.line(curve([(hx - 70 + 50 * q, -150), (hx - 30 + 50 * q, -172), (hx + 20 + 50 * q, -170)], 5, False), INK, 5)
                p.poly([(hx + 330, 150), (hx + 360, -210), (hx + 1000, -260), (hx + 1000, 210)], PRUS, edge=INK, ew=7)
        p.box(-1100, y, 620, y + 210, mix_hex(GREY, BLUE, .25), edge=INK, ew=8)
        p.box(-1100, y, 620, y + 36, mix_hex(GREY, CREAM, .3), edge=INK, ew=6)
        for x in range(-980, 620, 250):
            p.poly([(x - 52, y + 210), (x + 52, y + 210), (x + 60, y + 270), (x - 60, y + 270)], STONE, edge=INK, ew=6)
            p.disc(x, y + 276, 34, GREY, edge=INK, ew=6, squash=.5)
        p.box(-420, y + 210, 220, 800, CREAM, edge=INK, ew=8)
        p.box(-420, y + 210, -330, 800, STONE)
        p.line([(-420, y + 210), (-420, 800)], INK, 8)
        return y


def gap(f, i):
    u = f.since(i)
    k = ss((u - .35) / 1.5)
    f.shake(2.5 * (0 < k < 1))
    y = macro(f, k)
    with f.world() as p:
        for s in range(9):                                                                  # dust
            v = (f.t * .6 + s / 9) % 1
            p.disc(-900 + s * 180, -130 + 30 * v, 8 + 20 * v, CREAM, .3 * (1 - v) * (k > 0))
        p.box(660, -420, 800, 420, GOLD, edge=INK, ew=7)                                       # a ruler, one inch is 315
        for q in range(-7, 15):
            yy = -130 + q * 39.4
            p.line([(660, yy), (660 + (74 if q % 8 == 0 else 54 if q % 4 == 0 else 32), yy)], INK, 6 if q % 8 == 0 else 4)
        p.poly([(650, y), (600, y + 24), (600, y - 24)], RED, edge=INK, ew=4) if False else None
        p.line([(620, y), (812, y)], RED, 8)
        p.line([(620, -130), (812, -130)], RED, 8)
    if not f.clean:
        for n_, q in (('0', 0), ('1', 8)):
            a, b = f.px(776, -130 + q * 39.4)
            f.s.text(n_, a, b + 20, 60, col(INK)[:3], 1, outline=0, shadow=False)
    note(f, '3/8 INCH', 290, 200, 76, f.k(i, 1.2, .3), CREAM, RED)


def plate(f, i):
    u = f.since(i)
    a = ss((u - .15) / 1.4)
    r = ss((u - 2.0) / .6)
    macro(f, 1, a, 26 * r)
    with f.world() as p:
        if r > 0:
            for x in (-760, 420):
                y = 420 - 70 * r + 8 * math.sin(f.t * 6)
                p.poly([(x - 24, y), (x + 24, y), (x + 24, y - 74), (x + 56, y - 74), (x, y - 146), (x - 56, y - 74), (x - 24, y - 74)], RED, r, edge=CREAM, ew=6)
    note(f, 'STEEL PLATE', 1560, 860 - 620, 60, ss((u - 1.5) / .3))


def upstairs(f, i):
    """Above: sleep. Below: three hundred tons."""
    u = f.since(i)
    wash(f, 'night')
    f.view(0, 0, 1)
    up = 9 * ss((u - .5) / 1.4)
    if True:
        with f.world() as p:
            p.box(-1100, 60 + up, 1100, 620, '#22395a')
            for q in range(7):
                x = -900 + q * 300
                p.line([(x, 60 + up), (x + 60, 600)], INK, 17)
                p.line([(x, 60 + up), (x + 60, 600)], STONE, 9)
            jet(p, 430, 150 + up, 2.0, -1, t=f.t, tail=RED, lights=True)
            for q in range(4):                                                               # seats and sleepers
                x = -720 + q * 420
                p.box(x - 150, 96 + up, x + 150, 116 + up, RED, edge=INK, ew=6, r=6)
                p.box(x - 150, 110 + up, x - 120, 230 + up, RED, edge=INK, ew=6, r=6)
                for d in (-110, 110):
                    p.box(x + d - 8, 60 + up, x + d + 8, 98 + up, INK)
                man(p, x - 86, 62 + up, 260, q + 1, 1, sit=True, lean=-7, arms=((-60, -10), (-70, -20)), long_hair=q % 2 == 1)
                br = (f.t * .5 + q * .3) % 1
                f_ = 1 - br
                p.disc(x - 10 + 50 * br, 290 + up + 60 * br, 10 + 12 * br, CREAM, f_, edge=INK, ew=4)
            p.box(70, 60 + up, 190, 130 + up, WOOD, edge=INK, ew=6)
            cx, cy = 130, 130 + up                                                            # the coffee does not move
            p.poly([(cx - 30, cy + 48), (cx + 30, cy + 48), (cx + 24, cy), (cx - 24, cy)], CREAM, edge=INK, ew=6)
            for q in range(2):
                p.line([(cx - 9 + 18 * q + 6 * math.sin(f.t * 3 + e * .9), cy + 58 + 11 * e) for e in range(6)], CREAM, 5, .8)
            p.box(-1100, 10 + up, 1100, 62 + up, STONE, edge=INK, ew=7)
            p.box(-1100, -700, 1100, 10 + up, '#3a2e38')
            p.box(-1100, -700, 1100, -400, '#8a6f58', edge=INK, ew=7)
            p.lamp(-120, -120, 620, '#ffe2a0', .5)
            for x in (-640, 0, 640):
                h = -400 + 1.0 * 144 + up
                for d in (-96, 96):
                    jack(p, x + d, -400, 1.0, up, f.t, 0)
                p.box(x - 190, h, x + 190, h + 34, GREY, edge=INK, ew=6)
                p.box(x - 48, h + 34, x + 48, 10 + up, CREAM, edge=INK, ew=7)
            for q, x in enumerate((-370, 290, 400)):
                man(p, x, -430, 250, q + 1, 1 if q != 2 else -1, helmet=(OCHRE, CREAM, RED)[q], arms=((-24 + 14 * math.sin(f.t * 8 + q), 6), (-60, -30)))


def folds(f, i):
    """Everything in the basement is made to give."""
    u = f.since(i)
    wash(f, [(0, '#6a5560'), (1, '#c9ab7c')])
    f.view(0, 0, 1)
    k = .5 - .5 * math.cos(f.t * 2.2)
    k = k * ss(u / .6)
    lift = 76 * k
    with f.world() as p:
        p.box(-1100, -700, 1100, -400, '#8a6f58', edge=INK, ew=7)
        p.box(-1100, 330 + lift, 1100, 800, STONE, edge=INK, ew=8)
        p.line([(-1100, 352 + lift), (1100, 352 + lift)], GREY, 6)
        for n, (x, tone) in enumerate(((-720, RED), (-470, BLUE), (-220, OCHRE))):                # pipes with bellows
            p.box(x - 52, 120 + lift, x + 52, 340 + lift, tone, edge=INK, ew=7)
            p.box(x - 52, -400, x + 52, -130, tone, edge=INK, ew=7)
            a, b = -130, 120 + lift
            m = 7
            for q in range(m):
                y0, y1 = mix(a, b, q / m), mix(a, b, (q + 1) / m)
                ym = (y0 + y1) / 2
                w = 92 - 16 * k
                p.poly([(x - 50, y0), (x - w, ym), (x - 50, y1), (x + 50, y1), (x + w, ym), (x + 50, y0)], mix_hex(tone, CREAM, .35 if q % 2 else .15), edge=INK, ew=6)
            for y in (-130, 120 + lift):
                p.box(x - 78, y - 15, x + 78, y + 15, GREY, edge=INK, ew=6)
            p.line([(x - 30, 140 + lift), (x - 30, 320 + lift)], FOAM, 9, .7)
            p.line([(x - 30, -380), (x - 30, -150)], FOAM, 9, .7)
        x0, x1 = 150, 820                                                                          # a wall that stops short
        for r_ in range(9):
            for c_ in range(5):
                x = x0 + c_ * 148 - (r_ % 2) * 74
                y = -400 + r_ * 74
                a, b = max(x0, x), min(x1, x + 144)
                if b - a > 10:
                    p.box(a, y, b, y + 70, ('#d9b98a', CREAM, SAND)[(r_ + c_) % 3], edge=INK, ew=5)
        top = -400 + 9 * 74
        p.box(x0 - 40, top + 24, x0 + 0, 330 + lift, GREY, edge=INK, ew=6)                               # a skirt that hides the gap
        p.box(x1 + 0, top + 24, x1 + 40, 330 + lift, GREY, edge=INK, ew=6)
        p.line([(898, top), (898, 330 + lift)], RED, 9)
        for y in (top, 330 + lift):
            p.line([(872, y), (924, y)], RED, 9)
        man(p, 480, -560, 470, 1, 1, helmet=OCHRE, arms=((82, 92), (-98, -104)))


def deck94(f, i):
    """The first morning."""
    u = f.since(i)
    wash(f, 'dawn', -.03)
    f.view(0, 0, 1)
    k = cl(u / 3.3)
    with f.world() as p:
        sun(p, 0, 120, 250)
        bars(p, -620 + 14 * f.t, 250, 620, CREAM, 3, 4, 34, .95)
        bars(p, 660 - 12 * f.t, 300, 520, CREAM, 6, 3, 32, .95)
        far_terminal(p, -980, -220, -130, 130, .4, PALE)
        p.box(-1100, -800, 1100, -130, LEAF, edge=INK, ew=5)
        p.poly([(-120, -130), (120, -130), (900, -700), (-900, -700)], '#4a5560', edge=INK, ew=6)
        for q in range(7):
            v = ((q + f.t * 1.2) / 7) % 1
            y = mix(-132, -700, v ** 2.2)
            w = mix(2, 46, v ** 2.2)
            p.poly([(-w, y), (w, y), (w * 1.3, y - w * 2.4), (-w * 1.3, y - w * 2.4)], CREAM)
        y = mix(290, -118, ss(k * 1.05))
        s = mix(1.2, 4.6, k ** 1.5)
        touch = ss((u - 2.7) / .15)
        for d in (-1, 1):
            if touch:
                for q in range(6):
                    v = (f.t * 1.8 + q / 6) % 1
                    p.disc(d * 13 * s + d * 40 * v, y - 26 * s + 50 * v, 16 + 34 * v, CREAM, (1 - v) * (1 - ss((u - 3.5) / .5)), edge=INK, ew=3)
        jet_front(p, 0, y, s, 2.5 * math.sin(u * 1.5) * (1 - k), 1, RED, t=f.t)
        for q in range(13):                                                                          # people with flags
            x = -930 + q * 155
            if abs(x) < 330:
                continue
            h = 300 + 20 * (q % 3)
            a = 74 + 18 * math.sin(f.t * 8 + q)
            man(p, x, -590 + 14 * abs(math.sin(f.t * 5 + q)), h, q, 1 if x < 0 else -1, arms=((a, a + 6), (-98, -104)), long_hair=q % 3 == 1)
            s_ = 1 if x < 0 else -1
            hx, hy = x + s_ * h * .32 * math.cos(math.radians(a)), -590 + h * (.775 + .32 * math.sin(math.radians(a)))
            p.line([(hx, hy), (hx + s_ * 8, hy + 110)], INK, 6)
            p.poly([(hx + s_ * 8, hy + 110), (hx + s_ * 92, hy + 98 + 9 * math.sin(f.t * 10 + q)), (hx + s_ * 88, hy + 48 + 9 * math.sin(f.t * 10 + q)), (hx + s_ * 5, hy + 56)], (RED, CREAM, OCHRE, BLUE)[q % 4], edge=INK, ew=4)
    note(f, 'SEPTEMBER 4, 1994', 960, 130, 76, f.k(i, .2, .3), CREAM, RED)


def under32(f, i):
    """Down from a passenger's shoes to the sea floor."""
    u = f.since(i)
    k = ss((u - .5) / 2.3)
    top = 14.
    f.view(mix(0, 16, k), mix(10, -49, k), math.exp(mix(math.log(24), math.log(7.0), k)))
    wash(f, 'dawn', -.02)
    d = 32.
    with f.world() as p:
        sun(p, 26, 30, 9)
        fl = lambda x: FLOOR - d + .6 * math.sin(x * .2)
        row(p, -170, 170, 0, -120, f.t, BLUE, 1.6, 30, 1.2)
        body = [(-120, FLOOR - 20), (-94, 2), (170, 2), (170, FLOOR - d), (-100, FLOOR - d)]
        p.poly(body, SOIL, edge=INK, ew=.8)
        with p.clip(body):
            band(p, -120, 170, 2, FLOOR - d, SOIL, 'rock', 4, n=220, size=1.5, line=False)
        p.box(-94, -1, 170, 2, '#4a5560', edge=INK, ew=.6)
        band(p, -170, 170, lambda x: FLOOR - d * ss((x + 130) / 40) + .6 * math.sin(x * .2), -180, CLAY, 'clay', 6, n=130, size=1.3)
        p.line([(-170, FLOOR), (170, FLOOR)], CREAM, .7, 1, dash=[5, 4])
        jet(p, 72, 2, .5, -1, t=f.t, tail=RED)
        p.poly([(-5, 2), (-5, 4), (1, 4), (1, 6), (7, 6), (7, 8), (13, 8), (13, 10), (19, 10), (19, 2)], GREY, edge=INK, ew=.3)
        for q in range(7):
            x = 3 - q * 7.2 - 1.2 * (f.t % 6)
            man(p, x if x < -5 else x, 2 if x < -5 else 4.2, 5.8, q, -1, step=.7 * math.sin(f.t * 6 + q), bag=(RED, OCHRE, BLUE)[q % 3], line=f.z > 12)
        staff(p, 34, 2, FLOOR - d, 0, 1, 4) if k > .3 else None
        g = ss((u - 2.3) / .7)
        p.line([(50, FLOOR), (50, FLOOR - d * g)], RED, 1.6)
        for y in (FLOOR, FLOOR - d * g):
            p.line([(46, y), (54, y)], RED, 1.6, g)
    a, b = f.px(56, FLOOR - d / 2)
    note(f, '32 FEET', a + 20, b, 96, ss((u - 2.5) / .3), CREAM, RED, 'l')
    a, b = f.px(-60, FLOOR)
    note(f, 'OLD SEA FLOOR', 420, b - 40, 42, ss((u - 2.1) / .3))


def twenty(f, i):
    """One year, four seasons, and a man who goes down to his knees."""
    u = f.since(i)
    seg = 2.7 / 4
    n = min(3, int(max(0, u - .1) / seg))
    v = ss((u - .1 - n * seg) / .25)
    skies = [[(0, '#7fb0c4'), (.5, ICE), (1, '#f5cfc4')], 'day', [(0, '#5a6f8e'), (.5, '#e8b48a'), (1, '#d9793f')], [(0, '#5d6c7c'), (.5, '#a9b6b8'), (1, '#dfe4de')]]
    wash(f, skies[n])
    f.view(0, -120, mix(1.0, 1.06, ss(u / 4)))
    drop = 232 * cl((u - .1) / 2.7)                                                                    # 20 inches, he is 70
    g = -330
    with f.world() as p:
        sun(p, 560, 250, 84, RED if n != 3 else '#e08c6a')
        hills = [(-1100, -60), (-760, 130), (-420, 10), (-80, 190), (260, 0), (620, 120), (1100, -40), (1100, -500), (-1100, -500)]
        p.poly(hills, ('#9db58a', PINE, '#b5623a', CREAM)[n], edge=INK, ew=5)
        row(p, -1000, 1000, -150, -700, f.t, BLUE, 8, 220, 1.2)
        for s, x in ((1, -640),):                                                                       # a tree
            p.poly(curve([(x - 60, g - drop - 40), (x - 24, g - drop + 260), (x - 120, g - drop + 520), (x - 90, g - drop + 540), (x + 4, g - drop + 330), (x + 120, g - drop + 540), (x + 146, g - drop + 520), (x + 34, g - drop + 240), (x + 50, g - drop - 40)], 5), BARK, edge=INK, ew=6)
            if n < 3:
                for q in range(15):
                    a, b = x + 230 * math.cos(q * 2.4) * (q / 15) ** .5, g - drop + 590 + 120 * math.sin(q * 2.4) * (q / 15) ** .5
                    p.disc(a + 4 * math.sin(f.t * 2 + q), b, 74, (('#f3b6b4', '#f7cdc6'), (PINE, MOSS), (RED, OCHRE))[n][q % 2], edge=INK, ew=5)
            else:
                for a_ in (x - 105, x + 133):
                    for q in range(4):
                        e_ = (a_ - 84 + 56 * q, g - drop + 640 + 26 * (q % 2))
                        p.line([(a_, g - drop + 520), e_], INK, 15)
                        p.line([(a_, g - drop + 520), e_], BARK, 9)
                        p.line([(mix(a_, e_[0], .3) - 4, g - drop + 566), (e_[0] - 3, e_[1] + 6)], CREAM, 6)
        p.poly(curve([(-1100, g - drop + 10), (-400, g - drop), (200, g - drop + 4), (1100, g - drop - 6)], 8, False) + [(1100, -1200), (-1100, -1200)], ('#a9b878', MOSS, '#b98a4c', FOAM)[n], edge=INK, ew=7)
        px = 250                                                                                           # the post that stays
        p.box(px - 24, -900, px + 24, 470, CREAM, edge=INK, ew=7)
        for q in range(25):
            y = g + 11.6 * 2 * (q - 12)
            p.line([(px - 24, y), (px + (4 if q % 5 else 20), y)], INK, 5 if q % 5 == 0 else 3)
        p.line([(px - 90, g), (px + 90, g)], RED, 9)
        h = 812
        man(p, 20, g - drop + 2, h, 1, 1, arms=((mix(-40, 30, drop / 232), 20), (-98, -104)), helmet=OCHRE)
        yy = g - drop
        p.line([(px + 120, g), (px + 120, yy)], RED, 11)
        p.poly([(px + 120, yy), (px + 96, yy + 40), (px + 144, yy + 40)], RED) if drop > 50 else None
        for a, b, c in np.random.default_rng(6).random((42 if n != 1 else 0, 3)):                           # petals, leaves, snow
            w = (a + f.t * (.16 + .1 * c)) % 1
            x, y = -1000 + 2000 * b + 90 * math.sin(f.t * 1.4 + 9 * c), 560 - 1150 * w
            p.disc(x, y, (11, .01, 13, 10)[n], ('#f3b6b4', CREAM, RED, FOAM)[n], edge=INK, ew=3)
    note(f, ('SPRING', 'SUMMER', 'FALL', 'WINTER')[n], 330, 130, 66, v)
    a = int(20 * drop / 232 + .5)
    note(f, f'{a} INCHES', 1540, 640, 84, ss((u - .5) / .3), CREAM, RED)


SHOTS = [('piano', piano), ('glider', glider), ('mile', mile), ('air', air), ('nozzle', nozzle), ('ten', ten), ('same', same), ('workers', workers), ('basement', basement), ('speeds', speeds), ('bend', bend),
         ('ore', ore), ('notenough', notenough),
         ('tire', tire), ('columns', columns), ('tube', tube), ('red', red), ('night', night), ('four', four), ('gap', gap), ('plate', plate), ('upstairs', upstairs), ('folds', folds), ('opens', deck94),
         ('under32', under32), ('twenty', twenty)]
