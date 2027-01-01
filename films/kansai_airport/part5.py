"""Before sunrise, 1:38 p.m., and forty-five feet and counting."""
from .things import *
from .isle import *
from .press import *
from .part1 import debris, far_terminal, hook
from .part2 import CLAYBED, FLOOR, rays
from .part3 import ring_wall, rocks
from .part4 import SOIL, jack, long_house


def quake(f, i):
    """A wave goes through the ground, under sleeping houses."""
    u = f.since(i)
    wash(f, [(0, '#0a1530'), (.4, DEEP), (.62, '#4d5f86'), (.8, '#b0705e')])
    stars(f, 60, 11, .4)
    f.view(0, 0, 1)
    go = ss((u - .9) / .35) * (1 - .35 * ss((u - 3.6) / .8))
    f.shake(15 * go * (.6 + .4 * math.sin(f.t * 13)))
    amp = 66 * go
    gr = lambda x: -230 + amp * math.sin(x * .0062 - u * 9) * (.7 + .3 * math.sin(x * .0021 + u * 5)) + .25 * amp * math.sin(x * .021 - u * 19)
    with f.world() as p:
        p.disc(600, 330, 66, CREAM)
        for n in range(3):                                                              # hills
            p.poly([(x, -40 - 60 * n + 120 * math.sin(x * .003 * (1 + .2 * n) + n * 2) + 30 * math.sin(x * .011 + n)) for x in np.linspace(-1100, 1100, 60)] + [(1100, -700), (-1100, -700)], ('#3d5876', '#2f4a66', '#22395a')[n], edge=INK, ew=5)
        for q in range(9):
            x = -880 + q * 220
            a = math.degrees(math.atan((gr(x + 60) - gr(x - 60)) / 120))
            with p.at(x, gr(x) - 4 + 20 * go * abs(math.sin(u * 11 + q)), a * .9):
                house(p, 0, 0, 176, 130 + 26 * (q % 3), q, ss((u - 1.5 - .12 * (q * 5 % 9)) / .1))
                if go > .2:
                    for e in range(3):                                                   # tiles jump off
                        v = (f.t * 1.4 + e / 3 + q * .3) % 1
                        with p.at(-40 + 44 * e, 190 + 90 * v - 190 * v * v, 300 * v):
                            p.box(-9, -6, 9, 6, PRUS, go * (1 - v), edge=INK, ew=2.5)
        xs = np.linspace(-1100, 1100, 120)
        p.poly([(x, gr(x)) for x in xs] + [(1100, -800), (-1100, -800)], '#6d4a3a', edge=INK, ew=8)
        for n in range(6):
            p.line([(x, gr(x - 40 * n) * (1 - .05 * n) - 52 - 58 * n) for x in xs], (BROWN, WOOD, BARK)[n % 3], 8, .8)
        for q in (-770, -330, 110, 550, 990):                                             # poles whip
            b = 90 * go * math.sin(u * 12 + q)
            x0 = q
            p.line(curve([(x0, gr(x0)), (x0 + b * .2, gr(x0) + 170), (x0 + b, gr(x0) + 360)], 8, False), INK, 17)
            p.line(curve([(x0, gr(x0)), (x0 + b * .2, gr(x0) + 170), (x0 + b, gr(x0) + 360)], 8, False), BARK, 10)
            p.line([(x0 + b - 50, gr(x0) + 336), (x0 + b + 50, gr(x0) + 336)], INK, 10)
    note(f, '5:46 A.M.', 1560, 150, 84, f.k(i, 1.2, .3), CREAM, RED)


def kobe(f, i):
    """The city across the water. Nothing is said with a picture that the line does not say."""
    u = f.since(i)
    wash(f, [(0, DEEP), (.25, '#4d5f86'), (.46, '#b98a86'), (.58, '#e0a684'), (1, '#4d6f94')])
    f.view(0, 0, mix(1.0, 1.05, ss(u / 5)))
    with f.world() as p:
        for n in range(3):
            p.poly([(x, 20 - 46 * n + (150 - 30 * n) * (.5 + .5 * math.sin(x * .0026 * (1 + .25 * n) + n * 1.7)) + 20 * math.sin(x * .012 + n)) for x in np.linspace(-1100, 1100, 70)] + [(1100, -400), (-1100, -400)], ('#6b7f98', '#4d6580', '#3a506c')[n], edge=INK, ew=5)
        for q in range(46):
            x = -960 + q * 42
            b = 26 + 60 * ((q * 29 % 17) / 17)
            p.box(x - 19, -96, x + 19, -96 + b, ('#3d4f68', '#4a5a72', '#33455e')[q % 3], edge=INK, ew=4)
        for q, x in enumerate((-610, -220, 130, 540)):                                     # thin smoke
            pts = [(x + 26 * math.sin(v * 3 + f.t * .5 + q) * v + 130 * v * v, -40 + 420 * v) for v in np.linspace(0, 1, 30)]
            for e in range(6):
                p.line([(a + (e - 2.5) * 8 * (.4 + k / 30), b) for k, (a, b) in enumerate(pts)], '#33455e', 8, .30)
        p.box(-1100, -700, 1100, -96, p.shade(0, -96, 0, -560, [(0, '#c79a86'), (.3, '#5f7c9a'), (1, DEEP)]), edge=INK, ew=5)
        ripples(p, -1000, 1000, -540, -110, f.t, 60, CREAM, 3, .5, 70)
        r = np.random.default_rng(12)
        items = sorted(((-130 - 380 * b ** 1.4, a, c) for a, b, c in r.random((34, 3))), reverse=True)
        for y, a, c in items:                                                                 # lanterns on the water
            k = (-y - 90) / 420
            s = 14 + 62 * k
            x = -980 + 1960 * a + 12 * math.sin(f.t * .5 + 9 * c)
            yy = y + 3 * math.sin(f.t * 1.2 + 7 * c)
            p.lamp(x, yy + s * .5, s * 2.3, '#ffcf7a', .42)
            p.box(x - s * .42, yy, x + s * .42, yy + s, '#ffdf9a', edge=INK, ew=2 + 3 * k)
            p.box(x - s * .42, yy + s * .0, x + s * .42, yy + s * .14, BARK, edge=INK, ew=2)
            p.box(x - s * .3, yy - s * .7, x + s * .3, yy - s * .12, '#ffcf7a', .35)


def near(f, i):
    """Plan of the bay: the fault, the ring, the runway."""
    u = f.since(i)
    f.img[:] = bgr(PRUS)
    f.view(0, 0, mix(1.0, 1.1, ss(u / 3)), mid=H / 2)
    ex, ey, ax, ay = -560, 40, 320, -190
    f.shake(5 * max(0, 1 - u * 1.2))
    with f.world() as p:
        ripples(p, -1000, 1000, -560, 560, f.t, 60, PALE, 4, .45, 60)
        north = curve([(-1100, 700), (-1100, 190), (-760, 180), (-420, 150), (-60, 230), (260, 330), (480, 250), (590, 40), (650, -160), (760, -330), (820, -700), (1100, -700), (1100, 700)], 9)
        isl = curve([(-700, -40), (-610, 20), (-560, -60), (-620, -260), (-760, -460), (-980, -560), (-1000, -380), (-840, -200)], 9)
        for q in (north, isl):
            p.poly(q, '#e6d7a4', edge=INK, ew=8)
            with p.clip(q):
                for a, b, c in np.random.default_rng(6).random((60, 3)):
                    p.poly(curve([(-1050 + 2100 * a + 60 * math.cos(v) * (1 + c), -600 + 1200 * b + 36 * math.sin(v)) for v in np.linspace(0, 5.4, 6)], 4), LEAF, .5)
            p.line(q, CREAM, 3)
        for n in range(5):                                                                    # rings of the shock
            v = (u * .55 + n / 5) % 1
            p.disc(ex, ey, 40 + 1250 * v, None, (1 - v) * .95, edge=GOLD, ew=16 * (1 - v) + 3)
        crack = [(-800, -250), (-720, -130), (-660, -60), (ex, ey), (-470, 90), (-380, 190), (-250, 260)]
        p.line(crack, INK, 21)
        p.line(crack, RED, 13)
        p.disc(ex, ey, 26, RED, edge=CREAM, ew=7)
        with p.at(ax, ay, 52):                                                                    # the island
            p.box(-92, -28, 92, 28, SAND, edge=INK, ew=6)
            p.box(-76, 8, 76, 17, '#4a5560')
            p.box(-34, -14, 34, -6, PALE, edge=INK, ew=3)
        p.line([(ax + 30, ay - 40), (700, -310)], INK, 9)
        p.line([(ax + 30, ay - 40), (700, -310)], CREAM, 5)
        k = ss((u - .5) / .9)
        p.line([(ex, ey), (mix(ex, ax - 60, k), mix(ey, ay + 20, k))], CREAM, 9, 1, dash=[26, 18])
        for x, y in ((-240, 330), (560, 330)):
            for q in range(7):
                p.box(x + q * 24 - 9, y, x + q * 24 + 9, y + 22 + 26 * (q * 5 % 3), CREAM, edge=INK, ew=3)
    a, b = f.px(mix(ex, ax, .5), mix(ey, ay, .5))
    note(f, 'UNDER 20 MILES', a + 40, b - 74, 66, ss((u - 1.1) / .3), CREAM, RED)
    a, b = f.px(ax + 120, ay + 70)
    note(f, 'AIRPORT', a + 60, b, 44, ss((u - .3) / .3))


def sway(f, i):
    """The glass front racks from side to side. The panes turn in their rubber."""
    u = f.since(i)
    a = .145 * math.sin(u * 5.2) * (1 - .55 * ss((u - 2.0) / 1.4))
    wash(f, 'dawn', -.06)
    f.view(0, 0, 1)
    f.shake(7 * (1 - ss((u - 2) / 1.2)))
    base = -330
    X = lambda x, y: x + a * (y - base)
    with f.world() as p:
        sun(p, 380, 60, 120)
        far = lambda: None
        p.box(-1100, base - 60, 1100, base + 30, '#4a5560', edge=INK, ew=5)
        jet(p, -250, base + 26, 2.5, 1, t=f.t, tail=RED, pitch=a * 20)
        rows_, cols_ = 4, 8
        cw, ch = 246, 208
        for r_ in range(rows_):
            for c_ in range(-1, cols_):
                x0, y0 = -960 + c_ * cw, base + 30 + r_ * ch
                cx, cy = X(x0 + cw / 2, y0 + ch / 2), y0 + ch / 2
                with p.at(cx, cy, math.degrees(-a * .16)):                                        # a pane keeps its square corners
                    p.box(-cw / 2 + 15, -ch / 2 + 15, cw / 2 - 15, ch / 2 - 15, ICE, .46, edge=INK, ew=5)
                    p.line([(-cw / 2 + 36, -20), (-20, ch / 2 - 34)], FOAM, 8, .8)
                    p.line([(-cw / 2 + 36, -56), (16, ch / 2 - 34)], FOAM, 4, .8)
        for c_ in range(-1, cols_ + 1):
            x = -960 + c_ * cw
            q = [(X(x, y), y) for y in (base, 520)]
            p.line(q, INK, 27)
            p.line(q, CREAM, 17)
        for r_ in range(rows_ + 1):
            y = base + 30 + r_ * ch
            p.line([(X(-1200, y), y), (X(1200, y), y)], INK, 23)
            p.line([(X(-1200, y), y), (X(1200, y), y)], CREAM, 14)
        p.box(-1100, -800, 1100, base, '#8a5a3c', edge=INK, ew=7)
        for q, x in enumerate((-700, -470, -120, 240, 520, 760)):
            man(p, x + 9 * math.sin(f.t * 15 + q), base - 110, 250, q, 1 if q % 2 else -1, sit=True, lean=18, arms=((110, 160), (100, 150)), long_hair=q % 3 == 1)
    note(f, '0 WINDOWS BROKEN', 960, 150, 74, f.k(i, 1.9, .3), CREAM, RED)


def second(f, i):
    u = f.since(i)
    a = math.radians(mix(20, 42, ss(u / 4)))
    cam = Cam((16500 * math.sin(a) + 1500, 2500 + 16500 * math.cos(a), mix(7200, 8600, ss(u / 4))), (400, 1900, 0), 42, (W / 2, 540))
    wash(f, 'day', .1)
    st = Stage(f, cam)
    st.ocean(PRUS, PALE, f.t, 180)
    shore(st)
    k = ss((u - .5) / 2.3)
    Y = 2 * HY + 750

    def one():
        ground(st)
        apron(st, t=f.t)
        cargo(st)
        runway(st)
        terminal(st, w=1.2)
        road_bridge(st)

    def two():
        z = mix(-400, 12, k)
        st.poly([(600 - HX - 400, Y - HY - 300, 1), (600 + HX + 400, Y - HY - 300, 1), (600 + HX + 400, Y + HY + 300, 1), (600 - HX - 400, Y + HY + 300, 1)], mix_hex(BLUE, SAND, .2 * k), edge=None)
        h = 120 * math.sin(math.pi * k)
        st.box(600 - HX, Y - HY, 600 + HX, Y + HY, 0, 12 * k + h, SAND if k < .96 else LEAF, mix_hex(SAND, BROWN, .3), mix_hex(SAND, BROWN, .5), w=2)
        if k > .9:
            runway(st, Y + 500, 14, 6500, 600)
            st.poly([(600 - 300, HY - 100, 14), (600 + 300, HY - 100, 14), (600 + 300, Y - HY + 100, 14), (600 - 300, Y - HY + 100, 14)], STONE, w=2)
        elif k > .02:
            for q in range(40):
                e = (f.t * .8 + q * .27) % 1
                side = q % 2
                x = 600 - HX + 2 * HX * ((q * 17 % 40) / 40)
                y = Y + (HY if side else -HY)
                st.dot((x, y + (500 if side else -500) * e, 200 * e * (1 - e) * 3), 150 * (1 - .5 * e), FOAM, (1 - e), edge=INK)
    one()
    two()
    big(f, i, 'ISLAND NUMBER TWO', 215, 130, CREAM, delay=.7)


def faster(f, i):
    """How deep each of them has pressed itself in."""
    u = f.since(i)
    wash(f, 'under')
    k = ss((u - .1) / 1.6)
    f.view(0, -52, 6.3)
    a, b = 45 * k, 58 * k
    dip = lambda x: -a * (ss((x + 128) / 16) - ss((x + 22) / 16)) - b * (ss((x - 6) / 16) - ss((x - 112) / 16))
    with f.world() as p:
        p.poly([(-170, 80), (170, 80), (170, 0), (-170, 0)], p.shade(0, 44, 0, 0, [(0, PALE), (1, PEACH)]))
        row(p, -170, 170, 0, -160, f.t, BLUE, 1.8, 30, 1.2)
        band(p, -170, 170, lambda x: FLOOR + 20 + 5 * k * sum(math.exp(-((x - e) / 9) ** 2) for e in (-138, -12, 2, 124)), -170, CLAY, 'clay', 6, n=150, size=1.3)
        for x0, x1, d, top in ((-118, -30, a, 9), (18, 104, b, 9)):
            q = [(x0 - 8, FLOOR + 21 - d), (x0, top), (x1, top), (x1 + 8, FLOOR + 21 - d)]
            p.poly(q, SOIL, edge=INK, ew=.8)
            with p.clip(q):
                band(p, x0 - 8, x1 + 8, top, -110, SOIL, 'rock', 200 + int(x1), n=70, size=1.5, line=False)
            p.box(x0, top - 2, x1, top + 1.5, LEAF, edge=INK, ew=.6)
        far_terminal(p, -112, -58, 10.5, 9, .6, PALE)
        jet(p, 66, 10.5, .22, 1, t=f.t, tail=RED)
        y0 = FLOOR + 20
        p.line([(-170, y0), (170, y0)], CREAM, .7, 1, dash=[5, 4])
        for x, d, tone in ((-74, a, CREAM), (61, b, GOLD)):
            p.box(x - 4, y0 - d, x + 4, y0, RED, edge=INK, ew=.8)
            p.poly([(x - 10, y0 - d + 7), (x + 10, y0 - d + 7), (x, y0 - d - 4)], RED, edge=INK, ew=.8)
    for x, d, t_ in ((-74, 45, 'FIRST'), (61, 58, 'SECOND')):
        m, n = f.px(x, -40 - d * .5 * k)
        note(f, t_, f.px(x, 0)[0], 150, 54, ss(u / .3))
        note(f, f'{d * k:.0f} FEET', m + 180, n, 76 if d == 45 else 92, ss(u / .3), CREAM, RED if d == 58 else PRUS)


def butjack(f, i):
    """The house goes up, the ground goes down."""
    u = f.since(i)
    wash(f, 'grey', -.02)
    f.view(0, 0, 1)
    up = 70 * ss((u - .4) / 1.1)
    dn = 120 * ss((u - 1.9) / 1.3)
    with f.world() as p:
        row(p, -1100, 1100, -60, -700, f.t, '#6f97a3', 9, 260, 1.2)
        g = -120 - dn
        body = [(-700, -700), (-640, g), (720, g), (790, -700)]
        p.poly(body, SOIL, edge=INK, ew=7)
        with p.clip(body):
            band(p, -740, 800, g, -700, SOIL, 'rock', 4, n=110, size=2.1, line=False)
        p.box(-640, g - 14, 720, g, '#4a5560', edge=INK, ew=5)
        for x in range(-470, 560, 128):
            p.box(x - 24, g, x + 24, g + 38, INK)
            p.box(x - 19, g + 30, x + 19, g + 62, RED, edge=INK, ew=4)
            p.box(x - 10, g + 60, x + 10, g + 66 + up, PALE, edge=INK, ew=4)
        y = g + 66 + up
        p.box(-540, y, 620, y + 22, GREY, edge=INK, ew=6)
        long_house(p, -560, 640, y + 20, 250, lambda s: 0, PALE)
        for x, yy, d, k in ((-800, 190, 1, ss((u - .4) / .3)), (840, -60, -1, ss((u - 1.9) / .3))):
            m = 12 * math.sin(f.t * 5)
            p.poly([(x - 34, yy - d * (90 - m)), (x + 34, yy - d * (90 - m)), (x + 34, yy + d * (20 + m)), (x + 78, yy + d * (20 + m)), (x, yy + d * (130 + m)), (x - 78, yy + d * (20 + m)), (x - 34, yy + d * (20 + m))], PINE if d > 0 else RED, k, edge=CREAM, ew=7)
        row(p, -1100, 1100, -250, -800, f.t, PRUS, 17, 300, 1.8)
        row(p, -1100, 1100, -360, -800, f.t, DEEP, 16, 260, 2.2)
    note(f, 'BUILDING', 190, 120, 50, ss((u - .5) / .3), CREAM, PINE)
    note(f, 'ISLAND', 1770, 400, 50, ss((u - 2.0) / .3), CREAM, RED)


def lower(f, i):
    """Same sea, same bird, lower wall."""
    u = f.since(i)
    k = cl((u - .3) / 3.3)
    wash(f, [(0, mix_hex(BLUE, '#24374f', k)), (.3, mix_hex(PALE, '#4c6070', k)), (.7, mix_hex(PAPER, '#a8ab96', k))])
    f.view(0, 0, mix(1, 1.05, k))
    y = mix(250, -40, ss(k))
    with f.world() as p:
        sun(p, mix(-500, 420, k), 330, 78, mix_hex(RED, '#a8ab96', k * .6))
        storm = .5 + 1.0 * k
        row(p, -1100, 200, -190, -800, f.t, BLUE, 26 * storm, 300, 1.5)
        row(p, -1100, 200, -290, -800, f.t, PRUS, 26 * storm, 280, 1.9)
        row(p, -1100, 200, -410, -800, f.t, DEEP, 22 * storm, 260, 2.2)
        p.poly([(60, y), (330, y), (330, -800), (-60, -800)], STONE, edge=INK, ew=8)                 # wall in section
        p.poly([(60, y), (330, y), (330, y - 34), (52, y - 34)], CREAM, edge=INK, ew=6)
        for q in range(7):
            p.line([(60 - 14 * q, y - 110 - 92 * q), (330, y - 110 - 92 * q)], mix_hex(STONE, INK, .3), 5)
        gr = y - 150
        p.box(330, -800, 1100, gr, SOIL, edge=INK, ew=7)
        p.box(330, gr - 26, 1100, gr, '#4a5560', edge=INK, ew=6)
        jet(p, 810, gr, 1.9, -1, t=f.t, tail=RED)
        man(p, 420, gr, 150, 1, -1, helmet=OCHRE)
        for q in range(3):
            splash(p, 30, -170, 70 + 90 * k, ((f.t * .7 + q / 3) % 1), 5 + q, .8, 16)
        gx, gy = 190, y                                                                              # the gull
        p.poly(curve([(gx - 56, gy + 10), (gx - 20, gy + 54), (gx + 36, gy + 52), (gx + 48, gy + 92), (gx + 84, gy + 86), (gx + 64, gy + 30), (gx + 10, gy + 6)], 5), CREAM, edge=INK, ew=5)
        p.poly([(gx + 80, gy + 84), (gx + 110, gy + 76), (gx + 80, gy + 70)], OCHRE, edge=INK, ew=4)
        p.poly(curve([(gx - 76, gy + 18), (gx - 10, gy + 48), (gx + 20, gy + 32), (gx - 20, gy + 16)], 5), GREY, edge=INK, ew=4)
        p.line([(gx + 6, gy), (gx + 6, gy + 12)], OCHRE, 5)
        p.line([(gx + 22, gy), (gx + 22, gy + 12)], OCHRE, 5)
        p.line([(-60, 250), (330, 250)], RED, 6, ss((u - .8) / .5), dash=[22, 16])
    yr = int(1994 + 24 * k)
    note(f, str(yr), 420, 200, 120, 1, CREAM, RED)


# --- 1:38 p.m. ---------------------------------------------------------------------------------------
def spiral(p, x, y, R, t, arms=3, tone=CREAM):
    """A storm the way a printer would cut it: curling arms of mist."""
    p.disc(x, y, R * .96, '#4c6070', .55)
    for n in range(arms * 2):
        a0 = n * math.pi / arms - t * 1.5
        pts, back = [], []
        for v in np.linspace(.07, 1, 46):
            a = a0 + 4.4 * v ** .7
            w = R * .135 * math.sin(math.pi * v) ** .7
            r = R * v
            pts.append((x + (r + w) * math.cos(a), y + (r + w) * math.sin(a)))
            back.append((x + (r - w) * math.cos(a), y + (r - w) * math.sin(a)))
        p.poly(pts + back[::-1], (tone, PALE)[n % 2], edge=INK, ew=5)
        for e in (.35, .68):
            p.line([(mix(a, c, e), mix(b, d, e)) for (a, b), (c, d) in zip(pts, back)][5:-4], GREY, 3, .8)
    p.disc(x, y, R * .09, '#24374f', edge=INK, ew=6)


def jebi(f, i):
    u = f.since(i)
    f.img[:] = bgr('#24506e')
    k = ss(u / 4.4)
    f.view(mix(-160, 10, k), mix(-420, -40, k), 1.0, mid=H / 2)
    with f.world() as p:
        ripples(p, -1200, 1200, -760, 700, f.t, 70, PALE, 4, .45, 60)
        north = curve([(-1300, 900), (-1300, 300), (-760, 300), (-420, 270), (-60, 330), (260, 410), (480, 330), (590, 130), (650, -70), (760, -240), (860, -420), (900, -900), (1400, -900), (1400, 900)], 9)
        isl = curve([(-700, 60), (-610, 120), (-560, 40), (-620, -160), (-760, -360), (-980, -460), (-1000, -280), (-840, -100)], 9)
        sh = curve([(-1400, -260), (-1180, -330), (-1060, -520), (-1180, -760), (-1400, -900)], 9)
        for q in (north, isl, sh):
            p.poly(q, '#c9c49a', edge=INK, ew=8)
            with p.clip(q):
                for a, b, c in np.random.default_rng(6).random((70, 3)):
                    p.poly(curve([(-1300 + 2600 * a + 60 * math.cos(v) * (1 + c), -800 + 1600 * b + 36 * math.sin(v)) for v in np.linspace(0, 5.4, 6)], 4), MOSS, .55)
        with p.at(320, -60, 52):
            p.box(-92, -28, 92, 28, SAND, edge=INK, ew=6)
            p.box(-76, 8, 76, 17, '#4a5560')
            p.box(-34, -14, 34, -6, PALE, edge=INK, ew=3)
        p.line([(350, -100), (712, -200)], INK, 9)
        p.line([(350, -100), (712, -200)], CREAM, 5)
        q = .5 + .5 * math.sin(f.t * 8)
        p.disc(320, -60, 130 + 16 * q, None, edge=RED, ew=9)
        x, y = mix(-620, -190, k), mix(-900, -130, k)
        spiral(p, x, y, 430, f.t)
    rain(f, 90, .42, .5, INK, 260, 2800, light=CREAM)
    note(f, 'TYPHOON JEBI', 470, 330, 84, ss((u - .8) / .3), CREAM, RED)


def gust(f, i):
    """What 130 miles an hour does on an airfield."""
    u = f.since(i)
    wash(f, 'storm', .04)
    mist(f, [(300, 170, 900, 4, 44, 1), (1300, 280, 900, 4, 40, 2)], '#2b3f55', .85, 260)
    hit = ss((u - .9) / .3)
    f.view(0, 0, 1)
    f.shake(3 + 11 * hit)
    with f.world() as p:
        far_terminal(p, -1000, 300, -150, 160, 1)
        p.box(-1100, -700, 1100, -150, '#6f8580', edge=INK, ew=6)
        p.box(-1100, -470, 1100, -240, '#4a5560', edge=INK, ew=5)
        row(p, -1100, 1100, -430, -800, f.t, BLUE, 9, 150, 7., stripes=1)
        x = -430                                                                                  # wind sock
        p.box(x - 12, -260, x + 12, 330, CREAM, edge=INK, ew=6)
        tip = mix(-58, 3, .5 + .5 * hit)
        pts = [(x + 12 + 70 * q, 308 + 70 * q * math.sin(math.radians(tip)) + 12 * math.sin(f.t * 26 + q) * q * .3) for q in range(6)]
        for q in range(5):
            w0, w1 = 56 - 8 * q, 56 - 8 * (q + 1)
            (x0, y0), (x1, y1) = pts[q], pts[q + 1]
            p.poly([(x0, y0 + w0), (x1, y1 + w1), (x1, y1 - w1), (x0, y0 - w0)], RED if q % 2 == 0 else CREAM, edge=INK, ew=5)
        b = 140 * (.4 + .6 * hit) + 16 * math.sin(f.t * 12)                                           # two palms
        for px, h in ((520, 430), (800, 360)):
            tr = curve([(px, -260), (px + b * .25, -260 + h * .5), (px + b, -260 + h)], 10, False)
            p.line(tr, INK, 27)
            p.line(tr, WOOD, 17)
            tx, ty = tr[-1]
            for q in range(7):
                a = math.radians(-26 + 11 * q + 9 * math.sin(f.t * 15 + q))
                ln = 230 - 14 * abs(q - 3)
                p.poly(curve([(tx, ty - 8), (tx + ln * .5 * math.cos(a), ty + ln * .5 * math.sin(a) + 20), (tx + ln * math.cos(a), ty + ln * math.sin(a) - 16), (tx + ln * .5 * math.cos(a), ty + ln * .5 * math.sin(a) - 16)], 4), PINE, edge=INK, ew=4)
        v = max(0, u - 1.0)                                                                             # a van rolls away
        vx, vy = -760 + 620 * v, -330 + 60 * abs(math.sin(v * 4.2))
        with p.at(vx, vy + 50, -260 * v):
            p.box(-110, -50, 110, 60, CREAM, edge=INK, ew=6, r=14)
            p.box(-96, 4, -20, 46, BLUE, edge=INK, ew=4)
            p.box(6, 4, 96, 46, BLUE, edge=INK, ew=4)
            p.box(-110, -24, 110, -10, RED)
            for e in (-64, 64):
                p.disc(e, -52, 25, INK)
                p.disc(e, -52, 11, STONE)
        for q in range(26):                                                                             # everything flies
            e = (f.t * (1.1 + .5 * (q % 3)) + q * .31) % 1
            xx, yy = -1100 + 2300 * e, -200 + 620 * ((q * 13 % 26) / 26) + 70 * math.sin(e * 9 + q)
            with p.at(xx, yy, 900 * e + q * 40):
                p.box(-18, -11, 18, 11, (CREAM, RED, OCHRE, PALE)[q % 4], hit, edge=INK, ew=3)
    gusts(f, 10, .9, CREAM, 2400)
    rain(f, 170, 2.1, .55, INK, 150, 1500, light=CREAM)
    note(f, '1:38 P.M.', 330, 130, 80, f.k(i, .1, .25), CREAM, RED)
    k = f.k(i, 1.0, .35)
    note(f, f'{int(130 * k)} MPH', 1540, 150, 110, k, CREAM, RED)


def loose(f, i):
    """Through the windows of the ship."""
    u = f.since(i)
    hit = 2.5
    d = max(0, u - hit)
    wash(f, 'storm', .08)
    roll = 7 * math.sin(f.t * 1.7)
    f.view(0, 0, 1)
    f.shake(4 + 30 * max(0, 1 - d * 1.6) * (d > 0))
    z = math.exp(mix(math.log(.34), math.log(2.9), cl(u / hit) ** 1.4))
    with f.world() as p:
        with p.at(0, 40, roll, 1.1):
            row(p, -1300, 1300, -110, -900, f.t, '#4f7488', 22, 320, 2.4)
            with p.at(60 * math.sin(u), -70, 0, z):                                                       # the bridge comes closer
                bridge(p, -1500, 1500, 96, f.t, 0, 1.0 * eo(d * 3) if d else 0, span=490)
            row(p, -1300, 1300, -220, -900, f.t, PRUS, 34, 380, 2.8)
            row(p, -1300, 1300, -330, -900, f.t, DEEP, 30, 330, 3.2)
            breaker(p, -560, -330, 250, f.t, .35 + .25 * math.sin(f.t * 1.8), seed=4)
    rain(f, 170, .7, .55, INK, 330, 3000, light=CREAM)
    if d:
        with f.world() as p:
            debris(p, 0, 120, d, 60, 900, 34, (STONE, PALE, CREAM, INK), 4, 900, (0, 180))
    with f.world() as p:                                                                                   # the wheelhouse
        for x in (-960, -330, 330, 960):
            p.box(x - 30, -700, x + 30, 700, '#3a4656', edge=INK, ew=7)
        p.box(-1100, 400, 1100, 700, '#3a4656', edge=INK, ew=7)
        p.box(-1100, -800, 1100, -250, '#3a4656', edge=INK, ew=7)
        p.box(-1100, -292, 1100, -250, GREY, edge=INK, ew=6)
        for x in (-640, 0, 640):                                                                            # wipers
            a = math.radians(90 + 54 * math.sin(f.t * 7))
            p.line([(x, -250), (x + 400 * math.cos(a), -250 + 400 * math.sin(a))], INK, 13)
        for q in range(9):
            p.disc(-820 + q * 205, -345, 32, (CREAM, CREAM, RED, CREAM, GOLD, CREAM, CREAM, RED, CREAM)[q], edge=INK, ew=6)
            a = f.t * 5 + q
            p.line([(-820 + q * 205, -345), (-820 + q * 205 + 24 * math.cos(a), -345 + 24 * math.sin(a))], INK, 5)
        jolt = 40 * max(0, 1 - d * 2) * (d > 0)
        for q, (x, n) in enumerate(((-210, 0), (230, 4))):
            man(p, x + jolt * (1 if q else -1), -760, 760, n, 1 if q == 0 else -1, arms=((20 + 60 * (d > 0), 40 + 50 * (d > 0)), (-60, 20)), lean=-10 * (d > 0) + roll)
    note(f, '1:40 P.M.', 330, 130, 80, f.k(i, .15, .25), CREAM, RED)


def crew(f, i):
    """A helicopter over the bent bridge."""
    u = f.since(i)
    wash(f, 'storm', .16)
    mist(f, [(400, 200, 800, 4, 40, 1), (1500, 150, 800, 4, 36, 4)], '#4c6070', .8, 50)
    f.view(0, 130, 1.55)
    with f.world() as p:
        row(p, -900, 900, 30, -400, f.t, '#6f97a3', 15, 260, 1.9)
        bridge(p, -760, 760, 100, f.t, 40, 1.1, span=430)
        w = p.unit * 5
        p.poly([(-14, 196), (22, 176), (10, 150), (44, 126), (34, 92), (74, 92), (84, 130), (62, 152), (70, 180), (38, 202)], '#82908a', edge=INK, ew=w)
        tanker(p, 124, 16 + 5 * math.sin(f.t * 1.7), 1.36, 6 + 1.4 * math.sin(f.t * 1.5), -1)
        hx, hy = -160 + 8 * math.sin(f.t * 1.2), 352 + 7 * math.sin(f.t * 1.7)
        v = (f.t * .28) % 1
        rope = 150
        p.line([(hx, hy - 30), (hx + 40, hy - 30 - rope)], INK, 2.4)
        man(p, hx + 40, hy - 30 - rope - 40, 46, 2, 1, arms=((84, 88), (80, 84)), helmet=OCHRE)
        p.poly(curve([(hx - 66, hy - 4), (hx - 50, hy + 30), (hx + 14, hy + 36), (hx + 60, hy + 14), (hx + 62, hy - 14), (hx + 10, hy - 30), (hx - 46, hy - 26)], 6), RED, edge=INK, ew=w)
        p.poly(curve([(hx + 20, hy + 30), (hx + 54, hy + 12), (hx + 52, hy - 6), (hx + 18, hy - 2)], 5), PALE, edge=INK, ew=w * .8)
        p.poly([(hx - 60, hy + 10), (hx - 160, hy + 22), (hx - 176, hy + 52), (hx - 156, hy + 52), (hx - 146, hy + 32), (hx - 50, hy + 26)], RED, edge=INK, ew=w)
        p.line([(hx - 4, hy + 34), (hx - 4, hy + 50)], INK, 6)
        s = math.cos(f.t * 40)
        p.line([(hx - 4 - 130 * s, hy + 52), (hx - 4 + 130 * s, hy + 50)], INK, 5)
        p.disc(hx - 4, hy + 51, 128, CREAM, .25, squash=.10)
        for d in (-1, 1):                                                                                    # closed
            x = d * 300 + 40
            p.box(x - 46, 176, x + 46, 196, CREAM, edge=INK, ew=w)
            for q in range(4):
                p.poly([(x - 44 + 24 * q, 176), (x - 32 + 24 * q, 176), (x - 22 + 24 * q, 196), (x - 34 + 24 * q, 196)], RED)
            on = .5 + .5 * math.sin(f.t * 9 + d)
            p.disc(x, 206, 8, GOLD, edge=INK, ew=3)
            p.lamp(x, 206, 44, '#ffd87a', .9 * on)
        row(p, -900, 900, -20, -400, f.t, PRUS, 20, 300, 2.2)
        row(p, -900, 900, -70, -400, f.t, DEEP, 16, 240, 2.6)
    rain(f, 90, .4, .45, INK, 260, 2500, light=CREAM)
    note(f, 'CLOSED', 1560, 880 - 690, 84, f.k(i, 2.1, .3), CREAM, RED)
    note(f, '11 SAFE', 270, 380, 84, f.k(i, .6, .3), CREAM, PINE)


def waves(f, i):
    """From the runway, looking at the wall."""
    u = f.since(i)
    wash(f, 'storm', .02)
    k = (f.t * .42) % 1
    f.view(0, 0, 1)
    f.shake(9)
    with f.world() as p:
        r = np.random.default_rng(5)
        for n, (base, h, tone, sp) in enumerate(((0, 250, '#4f7488', .9), (-40, 330, BLUE, 1.2), (-90, 400, PRUS, 1.6))):        # walls of water, one behind the other
            xs = np.linspace(-1100, 1100, 150)
            top = lambda x: base + h * (.50 + .50 * math.sin(x * .0042 + n * 2.1 + f.t * sp * .6) * math.sin(f.t * sp * 1.1 + n * 1.9)) + 26 * math.sin(x * .017 + n + f.t * 2)
            pts = [(x, top(x)) for x in xs]
            p.poly(pts + [(1100, -700), (-1100, -700)], tone, edge=INK, ew=7)
            for e in range(1, 8):
                p.line([(x, y - 34 * e - .05 * e * (y - base)) for x, y in pts], (FOAM, PALE, ICE)[e % 3], 6 - .5 * e, .85)
            for q in range(44):                                                                                    # the foam on top, clawing at us
                x = -1080 + q * 50
                y = top(x)
                s = (24 + 26 * r.random()) * (.7 + .2 * n)
                p.disc(x, y + 4 + 5 * math.sin(f.t * 7 + q), s, FOAM, edge=INK, ew=5)
            for q in range(44):
                x = -1080 + q * 50
                p.disc(x, top(x) - 12, 24 * (.8 + .2 * n), FOAM)
            for q in range(15):
                x = -1040 + q * 148 + 30 * math.sin(n * 3 + q)
                y = top(x) - 6
                s = (.8 + .2 * n) * (1 + .2 * math.sin(f.t * 4 + q))
                p.poly(curve([(x - 26 * s, y), (x - 20 * s, y - 50 * s), (x + 4 * s, y - 92 * s), (x + 24 * s, y - 84 * s), (x + 6 * s, y - 54 * s), (x + 24 * s, y)], 5), FOAM, edge=INK, ew=5)
        wy = -170
        p.box(-1100, -420, 1100, wy, STONE, edge=INK, ew=8)
        p.box(-1100, wy - 30, 1100, wy, CREAM, edge=INK, ew=6)
        for x in range(-1050, 1100, 210):
            p.line([(x, -420), (x, wy - 30)], mix_hex(STONE, INK, .35), 6)
        for q in range(13):                                                                                         # it falls over the top
            x = -1000 + q * 168
            w = 62 + 30 * math.sin(q * 2.3)
            g = .5 + .5 * math.sin(f.t * 2.1 + q * 1.3)
            if g > .25:
                p.poly(curve([(x - w, wy + 26), (x - w * .9, wy - 60), (x - w * 1.1, -436), (x + w * 1.1, -436), (x + w * .9, wy - 60), (x + w, wy + 26), (x, wy + 54)], 5), BLUE, g, edge=INK, ew=5)
                for e in range(4):
                    v = (f.t * 2.2 + e / 4 + q * .2) % 1
                    xx = x + (e - 1.5) * w * .42
                    p.line([(xx, mix(wy, -420, v)), (xx, mix(wy, -420, v) - 46)], FOAM, 7, g)
                for e in range(5):
                    p.disc(x + (e - 2) * w * .5, -430 + 9 * math.sin(f.t * 11 + e), 28, FOAM, g, edge=INK, ew=4)
        row(p, -1100, 1100, -430, -800, f.t, BLUE, 13, 200, 4.2)
        man_x = None
        for x in (-560, 520):                                                                                         # runway lamps under water
            p.lamp(x, -470, 130, '#ffd87a', .8)
            p.disc(x, -470, 13, GOLD, edge=INK, ew=5)
    rain(f, 170, .4, .5, INK, 330, 3000, light=CREAM)
    note(f, '16 FEET', 960, 140, 110, f.k(i, .5, .3), CREAM, RED)


def stairs(f, i):
    """Cut open: the water looks for the lowest room."""
    u = f.since(i)
    wash(f, 'storm', .1)
    f.view(mix(-140, 110, ss((u - .9) / 2.0)), mix(60, -170, ss((u - .9) / 2.0)), mix(1.0, 1.12, ss(u / 4)))
    lv = mix(-520, -250, ss((u - 1.1) / 3.2))
    dead = ss((u - 3.0) / .12)
    flick = 1 - dead * (1 if (f.t * 9 % 1) > .25 or u > 3.5 else .3)
    with f.world() as p:
        p.box(-1300, 60, 1300, 420, '#33455e')
        for q in range(-7, 8):
            p.box(q * 190 - 78, 90, q * 190 + 78, 380, mix_hex('#22395a', GOLD, .55 * flick), edge=INK, ew=6)
        p.box(-1300, 380, 1300, 430, STONE, edge=INK, ew=6)
        p.box(-1300, -800, 1300, 60, SOIL, edge=INK, ew=7)
        band(p, -1300, 1300, 30, -800, SOIL, 'rock', 4, n=100, size=2, line=False)
        room = [(-420, 10), (-420, 60), (-700, 60), (-700, 10), (-250, -520), (1050, -520), (1050, -80), (-40, -80), (-420, 10)]
        p.poly([(-700, 60), (-380, 60), (-140, -90), (1050, -90), (1050, -520), (-220, -520)], mix_hex('#1b2130', '#d9c396', .85 * flick), edge=INK, ew=8)
        for q in range(12):                                                                                            # steps
            x, y = -690 + 40 * q, 60 - 49 * q
            p.poly([(x, y), (x + 42, y), (x + 42, y - 49), (x, y - 49)], STONE, edge=INK, ew=4) if y > -500 else None
        for q in range(7):                                                                                             # switch cabinets
            x = 10 + q * 146
            p.box(x, -516, x + 128, -190, mix_hex('#2c3c4c', '#7d98a8', .3 + .7 * flick), edge=INK, ew=7)
            p.box(x + 16, -290, x + 112, -214, mix_hex(NIGHT, CREAM, flick), edge=INK, ew=4)
            p.line([(x + 30, -262), (x + 54, -236), (x + 76, -268), (x + 98, -232)], RED, 5)
            p.poly([(x + 72, -330), (x + 48, -386), (x + 64, -386), (x + 54, -430), (x + 84, -366), (x + 68, -366)], GOLD, edge=INK, ew=4)
            for e in range(3):
                p.disc(x + 34 + 30 * e, -466, 8, (RED, LEAF, GOLD)[e], .25 + .75 * flick, edge=INK, ew=3)
        row(p, -1300, 1300, 92, 60, f.t, BLUE, 9, 160, 5., stripes=0)
        fall_ = ss((u - .2) / .6)                                                                                       # down the steps
        pts = [(-690 + 40 * q + 8, 66 - 49 * q + 13) for q in range(13)]
        n = max(2, int(13 * ss((u - .2) / .8)))
        for lw, tone in ((92, INK), (76, BLUE)):
            p.line(pts[:n], tone, lw)
        for q in range(30):
            v = (f.t * 1.3 + q / 30) % 1
            j = v * (n - 1)
            a, b = pts[int(j)], pts[min(n - 1, int(j) + 1)]
            x, y = mix(a[0], b[0], j % 1), mix(a[1], b[1], j % 1)
            p.disc(x + 14 * math.sin(q * 4), y + 22 * math.cos(q * 3) + 12, 11 + 8 * (q % 3), FOAM, edge=INK, ew=3.5)
        pool = [(-250 - (lv + 520) * .82, lv), (1050, lv), (1050, -520), (-220, -520)]
        with p.clip([(-700, 60), (-380, 60), (-140, -90), (1050, -90), (1050, -520), (-220, -520)]):
            row(p, -500, 1050, lv, -530, f.t, BLUE, 12, 190, 3.5, stripes=3)
        for q in range(5):                                                                                               # sparks
            x = 74 + 146 * ((q * 3 + int(f.t * 7)) % 7)
            if 1.7 < u < 3.3 and math.sin(f.t * 31 + q * 2) > .3:
                for e in range(6):
                    a = e * 1.05 + f.t * 9
                    p.line([(x + 14 * math.cos(a), lv + 20 + 14 * math.sin(a)), (x + 62 * math.cos(a), lv + 20 + 62 * math.sin(a))], GOLD, 7)
                p.lamp(x, lv + 20, 170, '#fff2b0', .9)
    f.veil(NIGHT, .42 * (1 - flick))
    note(f, 'POWER ROOM', 1380, 240, 62, f.k(i, 1.6, .3))


def dark(f, i):
    """Night on the floor, and boats in the morning."""
    u = f.since(i)
    m = ss((u - 2.15) / .35)
    f.view(0, 0, 1)
    if m < 1:
        wash(f, [(0, '#0a1326'), (.6, '#14233c'), (1, '#1b2c46')])
        with f.world() as p:
            for q in range(-4, 5):
                p.poly([(q * 250 - 100, -80), (q * 250 + 100, -80), (q * 250 + 150, 620), (q * 250 - 50, 620)], '#22395a', edge=INK, ew=7)
            p.disc(330, 330, 54, '#9fb0ad')
            p.box(-1100, -700, 1100, -80, '#2a2f45', edge=INK, ew=6)
            r = np.random.default_rng(9)
            for row_ in range(4):
                y = -140 - 118 * row_ - 12 * row_ ** 2
                s = 1 + .36 * row_
                for q in range(7 - row_):
                    x = -900 + (q + .5 * (row_ % 2)) * 1960 / (7 - row_)
                    t, l = CLOTHES[(q * 3 + row_) % 7]
                    lit = (q + row_ * 2) % 3 == 0
                    dim = .30 if lit else .58
                    br = 3 * math.sin(f.t * 1.6 + q + row_)
                    p.poly(curve([(x - 130 * s, y), (x - 130 * s, y + 16 * s), (x + 150 * s, y + 16 * s), (x + 150 * s, y)], 3), mix_hex(CREAM, NIGHT, .5), edge=INK, ew=4)
                    p.poly(curve([(x - 70 * s, y + 14 * s), (x - 52 * s, y + (58 + br) * s), (x + 30 * s, y + (54 + br) * s), (x + 140 * s, y + 34 * s), (x + 146 * s, y + 14 * s)], 5), mix_hex(t, NIGHT, dim), edge=INK, ew=5)
                    p.disc(x - 96 * s, y + 36 * s, 24 * s, mix_hex(SKIN, NIGHT, dim), edge=INK, ew=5)
                    p.poly(curve([(x - 122 * s, y + 38 * s), (x - 100 * s, y + 64 * s), (x - 74 * s, y + 50 * s), (x - 94 * s, y + 48 * s)], 4), INK)
                    if lit:                                                                                   # a phone
                        p.lamp(x - 52 * s, y + 74 * s, 120 * s, '#a8d8ff', .5 + .1 * math.sin(f.t * 5 + q))
                        p.box(x - 64 * s, y + 62 * s, x - 42 * s, y + 92 * s, '#dff2ff', edge=INK, ew=4)
    if m > 0:
        a = f.done().copy() if m < 1 else None
        wash(f, 'dawn', -.02)
        with f.world() as p:
            sun(p, 560, 140, 110)
            bars(p, -420 + 12 * f.t, 280, 640, CREAM, 4, 4, 32, .95)
            row(p, -1100, 1100, -60, -800, f.t, PALE, 6, 220, 1.1)
            for q, (x, y, s) in enumerate(((mix(900, 560, cl((u - 2.1) / 3)), -80, .8), (mix(480, 120, cl((u - 2.1) / 3)), -150, 1.5))):
                with p.at(x, y + 6 * math.sin(f.t * 2 + q), 3 * math.sin(f.t * 1.6 + q), s, sx=-s):
                    p.poly([(-170, 30), (150, 30), (210, 66), (130, -24), (-160, -24)], CREAM, edge=INK, ew=5)
                    p.poly([(-170, 4), (176, 4), (196, 20), (-170, 20)], RED, edge=INK, ew=3)
                    p.poly([(-130, 30), (80, 30), (40, 92), (-120, 92)], FOAM, edge=INK, ew=5)
                    for e in range(5):
                        p.box(-112 + 32 * e, 46, -90 + 32 * e, 74, BLUE, edge=INK, ew=3)
                    for e in range(5):
                        p.disc(-180 - 40 * e, -14 + 9 * math.sin(f.t * 9 + e), 22 - 2 * e, FOAM, edge=INK, ew=3)
                row(p, -1100, 1100, y - 34, -800, f.t, (BLUE, PRUS)[q], 12, 240, 1.5)
            p.poly([(-1100, -160), (-120, -160), (-60, -250), (-60, -800), (-1100, -800)], STONE, edge=INK, ew=7)
            p.poly([(-120, -160), (160, -230), (160, -250), (-110, -190)], BROWN, edge=INK, ew=5)
            for q in range(13):
                x = -1000 + ((q * 78 + 46 * f.t) % 950)
                man(p, x, -168, 270, q, 1, step=.45 * math.sin(f.t * 5 + q), long_hair=q % 4 == 1, bag=(RED, OCHRE, BLUE)[q % 3] if q % 2 else None)
            row(p, -60, 1100, -400, -800, f.t, DEEP, 13, 230, 1.9)
        if a is not None:
            f.img = cv2.addWeighted(f.done(), m, a, 1 - m, 0)


def days17(f, i):
    """Pumps, brooms, and the count of days."""
    u = f.since(i)
    wash(f, 'day', .06)
    k = cl((u - .2) / 2.5)
    f.view(0, 0, 1)
    lv = mix(-170, -470, k)
    with f.world() as p:
        far_terminal(p, -1000, 1000, -130, 330, .25, PALE)
        p.box(-1100, -800, 1100, -130, '#8c9a86', edge=INK, ew=6)
        for q in range(-5, 6):
            p.poly([(q * 220 - 30, -460), (q * 220 + 40, -460), (q * 320 + 60, -700), (q * 320 - 60, -700)], CREAM, .7)
        row(p, -1100, 1100, lv, -820, f.t, BLUE, 8, 190, 1.5)
        for q, x in enumerate((-760, 60, 800)):                                                       # pumps
            y = -430 - 20 * (q % 2)
            p.box(x - 96, y, x + 84, y + 96, (RED, OCHRE, PINE)[q], edge=INK, ew=7, r=10)
            p.disc(x - 40, y + 48, 30, GREY, edge=INK, ew=5)
            a = f.t * 14
            p.line([(x - 40 - 22 * math.cos(a), y + 48 - 22 * math.sin(a)), (x - 40 + 22 * math.cos(a), y + 48 + 22 * math.sin(a))], INK, 7)
            p.line(curve([(x + 84, y + 50), (x + 170, y + 90), (x + 230, y + 330), (x + 250, y + 420)], 7, False), INK, 35)
            p.line(curve([(x + 84, y + 50), (x + 170, y + 90), (x + 230, y + 330), (x + 250, y + 420)], 7, False), GREY, 23)
            for e in range(15):                                                                          # the jet of water
                v = (f.t * 1.5 + e / 15) % 1
                p.disc(x + 250 + 190 * v, y + 420 + 130 * v - 330 * v * v, 15 + 9 * v, BLUE, 1 - .6 * v, edge=INK, ew=3.5)
        for q, x in enumerate((-520, -280, 330, 560)):                                                    # brooms
            s = math.sin(f.t * 5 + q)
            fc = 1 if q % 2 else -1
            man(p, x, -560, 380, q + 1, fc, helmet=(OCHRE, CREAM, RED, OCHRE)[q], arms=((-34 + 12 * s, -30), (-60, -40)), step=.2 * s)
            p.line([(x + fc * 50, -300), (x + fc * (170 + 36 * s), -548)], INK, 15)
            p.line([(x + fc * 50, -300), (x + fc * (170 + 36 * s), -548)], WOOD, 8)
            p.box(x + fc * (170 + 36 * s) - 50, -572, x + fc * (170 + 36 * s) + 50, -542, GOLD, edge=INK, ew=5)
    big(f, i, f'DAY {max(1, int(round(17 * k)))}', 240, 190, CREAM, delay=.05)


def over_(f, i):
    """The wall afterwards. Not a crack."""
    u = f.since(i)
    wash(f, 'noon', .0)
    f.view(0, 0, mix(1.05, 1.0, ss(u / 4)))
    with f.world() as p:
        sun(p, -640, 320, 76)
        row(p, -1100, -60, -130, -800, f.t, PALE, 9, 240, 1.0)
        row(p, -1100, -40, -210, -800, f.t, BLUE, 12, 260, 1.3)
        y = 130
        p.poly([(-60, y), (130, y), (150, -800), (-130, -800)], STONE, edge=INK, ew=8)
        p.poly([(-64, y), (134, y), (136, y - 36), (-70, y - 36)], CREAM, edge=INK, ew=6)
        for q in range(6):
            p.line([(-70 - 9 * q, y - 120 - 100 * q), (138, y - 120 - 100 * q)], mix_hex(STONE, INK, .3), 5)
        for q in range(9):
            tetra(p, -300 + 56 * (q % 5) + 20 * (q // 5), -330 - 90 * (q // 5) + 34 * (q % 3), 62, 47 * q, mix_hex(STONE, CREAM, .1 * (q % 3)))
        g = -110
        p.box(140, -800, 1100, g, SOIL, edge=INK, ew=7)
        p.box(140, g - 30, 1100, g, '#4a5560', edge=INK, ew=6)
        band(p, 140, 1100, g - 34, -800, SOIL, 'rock', 4, n=44, size=2, line=False)
        for q, x in enumerate((330, 640, 930)):                                                             # puddles
            p.disc(x, g + 2, 110 - 16 * q, BLUE, squash=.14, edge=INK, ew=5)
        fx = 640 + 16 * math.sin(f.t * 3)                                                                     # somebody the sea forgot
        fish(p, fx, g + 46 + 40 * abs(math.sin(f.t * 6)), 62, -1, OCHRE, f.t * 2)
        k = ss((u - 1.5) / 1.1)
        path = curve([(-900, -40), (-560, 120), (-250, 330), (36, 372), (270, 240), (420, 40), (470, -30)], 12, False)
        n = max(2, int(len(path) * k))
        if k > .02:
            p.line(path[:n], INK, 41)
            p.line(path[:n], BLUE, 30)
            (x0, y0), (x1, y1) = path[max(0, n - 6)], path[n - 1]
            a = math.degrees(math.atan2(y1 - y0, x1 - x0))
            with p.at(x1, y1, a):
                p.poly([(76, 0), (-16, 54), (-16, -54)], BLUE, edge=INK, ew=7)
        man(p, 930, g, 210, 1, -1, helmet=OCHRE, arms=((120, 150), (-98, -104)))
    note(f, 'NOT BROKEN', 1010, 660, 58, f.k(i, .4, .3)) if False else None


# --- higher again ------------------------------------------------------------------------------------
def again(f, i):
    """One more layer, and one more, and one more."""
    u = f.since(i)
    wash(f, 'dawn', .0)
    f.view(0, mix(0, 135, ss(u / 4)), 1)
    n = cl((u - 1.5) / .5, 0, 3)
    with f.world() as p:
        sun(p, 560, 210, 120)
        row(p, -1100, 1100, -170, -900, f.t, PALE, 8, 240, 1.1)
        labels = []
        for q in range(4):
            v = cl(n - q + 1) if q else 1
            if v <= 0:
                continue
            y = -330 + q * 150 + (1 - eo(v)) * 560
            w = 560 - 44 * q
            p.box(-w - 120, y, w - 120, y + 150, (STONE, mix_hex(STONE, CREAM, .5), OCHRE, RED)[q], edge=INK, ew=8)
            for e in range(-3, 4):
                x = e * 150 + (q % 2) * 70 - 120
                if abs(x + 120) < w - 30:
                    p.line([(x, y), (x, y + 150)], INK, 5, .6)
        top = -330 + 150 * (1 + math.floor(n)) + (150 * 0)
        hgt = -330 + 150 * (1 + sum(1 for q in range(1, 4) if n - q + 1 >= .98))
        for q, x in enumerate((-430, -250, 30, 160)):
            hop = 40 * abs(math.sin(f.t * 5 + q)) * (0 < n < 3)
            man(p, x, hgt + hop, 210, q, 1 if q % 2 else -1, helmet=(OCHRE, CREAM, RED, OCHRE)[q], arms=((84 + 8 * math.sin(f.t * 7 + q), 90), (80, 88)))
        for x, s in ((-880, 1), (780, -1)):
            crane(p, x, -420, 760, 330, None, face=s, drop=.3, t=f.t, tone=PINE)
        row(p, -1100, 1100, -300, -900, f.t, BLUE, 13, 260, 1.5)
        row(p, -1100, 1100, -400, -900, f.t, PRUS, 15, 280, 1.9)


def nine_ft(f, i):
    u = f.since(i)
    wash(f, 'day', .0)
    k = ss((u - .4) / 1.3)
    f.view(0, 6.6, 56)
    with f.world() as p:
        sun(p, 12, 13.5, 1.6)
        bars(p, -9 + .2 * f.t, 13.6, 9, CREAM, 3, 4, .6, .95)
        row(p, -20, -3.4, 0, -12, f.t, BLUE, .5, 7, 1.4)
        p.poly([(-4, -12), (-3.2, 4.2), (1.6, 4.2), (2.0, -12)], STONE, edge=INK, ew=.14)
        for q in range(5):
            p.line([(-3.4 - .1 * q, 2 - 2 * q), (1.7, 2 - 2 * q)], mix_hex(STONE, INK, .3), .09)
        h = 8.8 * k
        p.box(-2.4, 4.2, .6, 4.2 + h, CREAM, edge=INK, ew=.14)
        with p.clip([(-2.4, 4.2), (.6, 4.2), (.6, 4.2 + h), (-2.4, 4.2 + h)]):
            for q in range(7):
                p.line([(-2.4, 4.2 + 1.4 * q), (.6, 4.2 + 1.4 * q)], STONE, .08)
        for x in (-2.9, .6):                                                                       # the boards it is poured into
            p.box(x, 4.2, x + .5, 4.2 + 9.4, WOOD, edge=INK, ew=.1)
            for q in range(5):
                p.line([(x, 5.6 + 1.9 * q), (x + .5, 5.6 + 1.9 * q)], INK, .07)
        for q in range(9):                                                                          # concrete falls in
            v = (f.t * 1.6 + q / 9) % 1
            p.disc(-.9 + .5 * math.sin(q * 3), mix(16, 4.2 + h, v), .30, mix_hex(STONE, CREAM, .5), k < .99, edge=INK, ew=.06) if k < .99 else None
        p.box(2, -12, 20, 4.2, SOIL, edge=INK, ew=.14)
        p.box(2, 3.7, 20, 4.2, '#4a5560', edge=INK, ew=.1)
        man(p, 5.0, 4.2, 5.8, 1, -1, helmet=OCHRE, arms=((60, 80), (-98, -104)))
        man(p, 7.4, 4.2, 5.6, 0, -1, helmet=CREAM)
        g = f.k(i, 1.1, .3)
        p.line([(2.6, 4.2), (2.6, 4.2 + h)], RED, .16, g)
        for y in (4.2, 4.2 + h):
            p.line([(2.2, y), (3.0, y)], RED, .16, g)
        row(p, -20, -3.6, -2.4, -12, f.t, PRUS, .5, 6, 1.8)
    a, b = f.px(3.2, 12.6)
    note(f, '+9 FEET', a, b, 92, g, CREAM, RED, 'l')


def more(f, i):
    """New blocks along the whole shore, in perspective."""
    u = f.since(i)
    cam = Cam((-60 + 26 * u, -92, 46 + 3 * u), (70 + 26 * u, 46, -2), 50, (W / 2, 540))
    wash(f, 'noon', .0)
    st = Stage(f, cam)
    st.ocean(PRUS, PALE, f.t, 90, size=1.2)
    st.box(-400, 34, 1200, 46, -20, 26, CREAM, STONE, w=3)
    st.poly([(-400, 46, 14), (1200, 46, 14), (1200, 900, 14), (-400, 900, 14)], '#b9b79d', w=3)
    p = st.p
    r = np.random.default_rng(8)
    spots = []
    for c_ in range(62):
        for l_ in range(4):
            spots.append((-130 + c_ * 9.4 + 3 * r.random(), 29 - l_ * 9 + 2 * r.random(), 12 - 5.4 * l_, r.random(), c_))
    for x, y, z, e, c_ in sorted(spots, key=lambda q: -cam.q(q[:3])[2]):
        if cam.q((x, y, z))[2] < 14:
            continue
        v = cl((u - .1 - .025 * c_ - .3 * e) / .45)
        if v <= 0:
            continue
        sx, sy = cam((x, y, z + 60 * (1 - v) ** 2))
        s = cam.scale((x, y, z))
        if -200 < sx < W + 200:
            with p.at(sx, sy, 0, 1):
                p.c.scale(1, -1)
                tetra(p, 0, 0, 7.4 * s, 360 * e + 120 * (1 - v), mix_hex(STONE, CREAM, .1 + .35 * e))
    for q, (x, y) in enumerate(((36, 62), (64, 60))):
        if cam.q((x, y, 14))[2] > 10:
            sx, sy = cam((x, y, 14))
            s = cam.scale((x, y, 14))
            with p.at(sx, sy, 0, 1):
                p.c.scale(1, -1)
                man(p, 0, 0, 7 * s, q + 1, 1, helmet=(OCHRE, CREAM)[q], arms=((70, 88), (-98, -104)))
    c = int(np.interp(u, [.1, 2.0], [0, 40000]) // 1000 * 1000)
    big(f, i, f'{c:,}', 230, 180, CREAM, sub='NEW BLOCKS')


def runway_up(f, i):
    """A slice of the runway, like cake, four inches at a time."""
    u = f.since(i)
    wash(f, 'dusk', -.05)
    f.view(0, 0, mix(1.05, 1.0, ss(u / 4)))
    lay = cl((u - 1.3) / .30, 0, 9)
    dx, dy = 250, 150
    with f.world() as p:
        sun(p, -560, 260, 110, '#e8633c')
        y = -430
        x0, x1 = -640, 420

        def slab_(a, b, top, side, tone, kind=None):
            p.poly([(x1, a), (x1 + dx, a + dy), (x1 + dx, b + dy), (x1, b)], side, edge=INK, ew=6)
            p.poly([(x0, b), (x1, b), (x1 + dx, b + dy), (x0 + dx, b + dy)], top, edge=INK, ew=6)
            p.poly([(x0, a), (x1, a), (x1, b), (x0, b)], tone, edge=INK, ew=6)
        slab_(y - 200, y + 60, '#c98a55', mix_hex(SOIL, INK, .3), SOIL)
        with p.clip([(x0, y - 200), (x1, y - 200), (x1, y + 60), (x0, y + 60)]):
            band(p, x0, x1, y + 60, y - 200, SOIL, 'rock', 4, n=40, size=2.2, line=False)
        slab_(y + 60, y + 130, '#59636c', '#39434e', '#4a5560')
        t = y + 130
        full = int(lay)
        for q in range(9):
            v = cl(lay - q)
            if v <= 0:
                break
            h = 42
            slide = (1 - eo(v)) * 900
            with p.at(-slide, (1 - eo(v)) * 30):
                slab_(t, t + h, ('#39434e', '#2c3540')[q % 2], '#1f2731', ('#55616d', '#414c58')[q % 2])
                for e in range(13):
                    p.disc(x0 + 40 + e * 82, t + 12 + 18 * ((e * 7 + q) % 2), 5, STONE)
            t += h * (1 if v >= 1 else eo(v))
        for e in range(4):                                                                              # the white line comes back last
            w = ss((lay - 8.7) / .3)
            a = .12 + .25 * e
            p.poly([(x0 + 1060 * a + 112, t + 66), (x0 + 1060 * (a + .13) + 112, t + 66), (x0 + 1060 * (a + .13) + 148, t + 88), (x0 + 1060 * a + 148, t + 88)], CREAM, w)
        mx = x0 - 60
        g = ss((u - 1.4) / .3)
        p.line([(mx, y + 130), (mx, t)], RED, 11, g)
        for yy in (y + 130, t):
            p.line([(mx - 26, yy), (mx + 26, yy)], RED, 11, g)
        rx = mix(-300, 380, .5 + .5 * math.sin(f.t * 1.5))                                                # a roller on top
        with p.at(rx, t + 62, 0, 1.25):
            for a in (-86, 86):
                p.disc(a, 46, 46, GREY, edge=INK, ew=6)
                p.line([(a, 46), (a + 40 * math.cos(-f.t * 4), 46 + 40 * math.sin(-f.t * 4))], INK, 5)
            p.box(-96, 76, 96, 116, OCHRE, edge=INK, ew=6)
            p.box(-36, 116, 46, 176, OCHRE, edge=INK, ew=6)
            p.box(-54, 212, 64, 224, RED, edge=INK, ew=5)
            p.line([(-46, 176), (-46, 212)], INK, 7)
            p.line([(56, 176), (56, 212)], INK, 7)
        for e in range(9):                                                                                 # it is hot
            v = (f.t * .6 + e / 9) % 1
            p.disc(-520 + 120 * e + 20 * math.sin(f.t + e), t + 70 + 150 * v, 16 + 26 * v, CREAM, .34 * (1 - v))
    note(f, f'{min(36, int(lay) * 4)} INCHES', 340, 150, 84, g, CREAM, RED)


def landing(f, i):
    """Work lamps, then a tire."""
    u = f.since(i)
    m = ss((u - 1.35) / .3)
    wash(f, [(0, mix_hex('#0a1530', PRUS, m)), (.35, mix_hex(NIGHT, PALE, m)), (.6, mix_hex(DEEP, PEACH, m)), (.75, mix_hex('#22395a', '#ea9a6c', m))])
    f.view(0, 0, 1)
    if m < .6:
        stars(f, 70, 4, .5)
    with f.world() as p:
        sun(p, 0, mix(-420, 30, ss((u - 1.3) / 1.2)), 170)
        p.box(-1100, -800, 1100, -150, mix_hex('#1f3a36', LEAF, m), edge=INK, ew=5)
        p.poly([(-110, -150), (110, -150), (1500, -800), (-1500, -800)], mix_hex('#1a222c', '#4a5560', m), edge=INK, ew=7)
        for q in range(7):
            v = ((q + .3) / 7) ** 2.0
            y, w = mix(-156, -760, v), mix(3, 62, v)
            p.poly([(-w * .5, y), (w * .5, y), (w * .7, y - w * 1.9), (-w * .7, y - w * 1.9)], CREAM, .35 + .65 * m)
        for q in range(9):
            v = (q / 8) ** 2
            for s in (-1, 1):
                x, y = s * mix(122, 1430, v), mix(-152, -770, v)
                p.lamp(x, y, mix(24, 120, v), '#ffd87a', .8 * (1 - .6 * m))
                p.disc(x, y, mix(3, 14, v), GOLD, edge=INK, ew=3)
        if m < 1:                                                                                            # the night shift
            a = 1 - m
            out = -900 * ss((u - 1.2) / .4)
            with p.at(out, 0):
                p.lamp(-60, -230, 640, '#fff0c0', .5 * a)
                p.box(-420, -430, 160, -240, OCHRE, edge=INK, ew=7)
                p.box(-470, -470, 210, -410, GREY, edge=INK, ew=7)
                p.box(-330, -240, -120, -120, OCHRE, edge=INK, ew=7)
                p.box(-310, -210, -140, -140, PALE, edge=INK, ew=5)
                for x in (-360, -130, 100):
                    p.disc(x, -470, 44, INK, edge=STONE, ew=7)
                for q in range(12):
                    v = (f.t * .7 + q / 12) % 1
                    p.disc(-440 + 56 * q, -460 + 190 * v, 22 + 40 * v, CREAM, .5 * (1 - v) * a, edge=INK, ew=2.5)
                for q, x in enumerate((-620, 330, 470)):
                    man(p, x, -560, 330, q + 1, 1 if q == 0 else -1, helmet=OCHRE, arms=((-36 + 14 * math.sin(f.t * 6 + q), -40), (-60, -30)))
                    p.line([(x + (70 if q == 0 else -70), -380), (x + (170 if q == 0 else -170), -560)], INK, 11)
        k = ss((u - 1.45) / 1.25)
        if k > 0:
            s = mix(.8, 6.4, k ** 1.6)
            y = mix(300, -190, k)
            jet_front(p, 0, y, s, 3 * math.sin(u * 2) * (1 - k), 1, RED, t=f.t)
            if u > 2.65:
                for d in (-1, 1):
                    for q in range(7):
                        v = (f.t * 2 + q / 7) % 1
                        p.disc(d * (13 * s + 90 * v), y - 28 * s + 60 * v, 20 + 52 * v, CREAM, 1 - v, edge=INK, ew=3)


def card(f, i):
    """Two inches, held against the post."""
    u = f.since(i)
    wash(f, 'day', .0)
    f.view(0, -165, mix(1, 1.05, ss(u / 4)))
    k = ss((u - 1.5) / 1.5)
    inch = 168.
    d = 2 * inch * k
    with f.world() as p:
        row(p, -1100, 1100, 20, -800, f.t, PALE, 9, 300, 1.0)
        row(p, -1100, 1100, -70, -800, f.t, BLUE, 13, 340, 1.3)
        gy = -130 - d
        p.poly(curve([(-1100, gy + 12), (-400, gy), (300, gy + 8), (1100, gy - 6)], 8, False) + [(1100, -1200), (-1100, -1200)], '#8c9a86', edge=INK, ew=8)
        band(p, -1100, 1100, gy - 60, -1200, SOIL, 'rock', 4, n=60, size=3)
        p.box(-330, -1000, -90, 700, CREAM, edge=INK, ew=9)                                         # the post
        p.box(-330, -1000, -270, 700, STONE)
        for q in range(-5, 30):
            y = -130 + (q - 12) * inch / 4
            p.line([(-90, y), (-90 - (110 if q % 4 == 0 else 54), y)], INK, 8 if q % 4 == 0 else 5)
        p.line([(-400, -130), (560, -130)], RED, 9, 1, dash=[30, 20])
        p.line([(-90, gy + 4), (200, gy + 4)], RED, 11, k > .05)
        c = eo((u - 2.5) / .6)                                                                        # the card, 2 1/8 by 3 3/8 inches
        x, y = mix(1300, 40, c), -130 - 2.125 * inch
        if c > 0:
            p.box(x + 14, y - 16, x + 3.375 * inch + 14, y + 2.125 * inch - 16, INK, .3, r=26)
            p.box(x, y, x + 3.375 * inch, y + 2.125 * inch, PRUS, edge=INK, ew=8, r=26)
            p.box(x + 4, y + 2.125 * inch - 110, x + 3.375 * inch - 4, y + 2.125 * inch - 50, INK)
            p.box(x + 54, y + 120, x + 140, y + 186, GOLD, edge=INK, ew=5, r=10)
            p.line([(x + 97, y + 120), (x + 97, y + 186)], INK, 4)
            p.line([(x + 54, y + 153), (x + 140, y + 153)], INK, 4)
            for q in range(4):
                p.line([(x + 54 + 124 * q, y + 66), (x + 146 + 124 * q, y + 66)], CREAM, 13)
            p.poly(curve([(x + 510, y + 250), (x + 470, y + 300), (x + 520, y + 330), (x + 640, y + 300), (x + 1200, y + 330), (x + 1200, y - 60), (x + 700, y - 10), (x + 560, y + 60), (x + 530, y + 130), (x + 600, y + 170)], 6), SKIN, edge=INK, ew=8)
    note(f, '2 INCHES A YEAR', 1420, 170, 76, f.k(i, 1.4, .3), CREAM, RED)


def flood(st, k, t):
    """Water that climbs over the flat island."""
    z = 12.5
    if k <= 0:
        return
    m = HY * (1 - k)
    a = HX * (1 - k * .98)
    edge = lambda x, y: (x + 90 * math.sin(y * .004 + t), y + 90 * math.sin(x * .0031 + t * 1.2), z)
    for (x0, y0, x1, y1) in ((-HX, -HY, HX, -m), (-HX, m, HX, HY), (-HX, -HY, -a, HY), (a, -HY, HX, HY)):
        st.poly([(x0, y0, z), (x1, y0, z), (x1, y1, z), (x0, y1, z)], BLUE, .88, edge=None)
    line = [edge(x, -m) for x in np.linspace(-a, a, 30)] + [edge(a, y) for y in np.linspace(-m, m, 12)] + [edge(x, m) for x in np.linspace(a, -a, 30)] + [edge(-a, y) for y in np.linspace(m, -m, 12)]
    st.line(line + line[:1], FOAM, 9)
    st.line(line + line[:1], INK, 3)


def study(f, i):
    u = f.since(i)
    a = math.radians(mix(-28, -8, ss(u / 5)))
    cam = Cam((12600 * math.sin(a), 12600 * math.cos(a), mix(5200, 4300, ss(u / 5))), (0, -250, 0), 42, (W / 2, 540))
    wash(f, 'dusk', .02)
    st = Stage(f, cam)
    st.ocean(DEEP, '#c79a86', f.t, 180)
    shore(st)
    k = .78 * ss((u - 1.2) / 3.2)
    ground(st)
    apron(st, t=f.t, planes=k < .3)
    runway(st)
    cargo(st)
    flood(st, k, f.t)
    terminal(st, -8 * k, w=1.3, lit=.6)
    road_bridge(st)
    yr = int(np.interp(u, [.6, 3.9], [2027, 2067]))
    note(f, str(yr), 960, 200, 130, ss((u - .4) / .3), CREAM, RED)


def nothing(f, i):
    """Hands in pockets, water at the knees."""
    u = f.since(i)
    wash(f, 'grey')
    f.view(0, 0, 1)
    lv = mix(-430, -270, ss(u / 2.2))
    with f.world() as p:
        far_terminal(p, -1000, 1000, -120, 260, .2, '#7f97a3')
        p.box(-1100, -800, 1100, -120, '#8c9a86', edge=INK, ew=6)
        for q in range(6):
            x = -780 + q * 312
            blink = math.sin(f.t * .8 + q)
            man(p, x, -540, 560 - 20 * (q % 3), q, 1 if q % 2 else -1, helmet=(OCHRE, CREAM, RED)[q % 3], arms=((-112, -58), (-68, -122)), line=True)
        row(p, -1100, 1100, lv, -900, f.t, BLUE, 12, 260, 1.3)
        for q in range(6):
            x = -780 + q * 312
            p.line([(x - 70, lv + 2), (x + 70, lv + 2)], FOAM, 9)
        dx = mix(-900, 300, cl(u / 4))                                                                    # a rubber duck goes by
        p.poly(curve([(dx - 50, lv + 8), (dx - 56, lv + 44), (dx - 20, lv + 36), (dx + 10, lv + 44), (dx + 6, lv + 84), (dx + 34, lv + 100), (dx + 58, lv + 76), (dx + 48, lv + 40), (dx + 50, lv + 10)], 5), GOLD, edge=INK, ew=6)
        p.poly([(dx + 56, lv + 80), (dx + 84, lv + 72), (dx + 56, lv + 64)], RED, edge=INK, ew=4)
        p.disc(dx + 36, lv + 82, 5, INK)
        row(p, -1100, 1100, lv - 150, -900, f.t, PRUS, 14, 280, 1.7)


def nobody(f, i):
    """The same people, a second later."""
    u = f.since(i)
    wash(f, 'day')
    f.view(0, 0, 1)
    f.shake(2)
    with f.world() as p:
        sun(p, 640, 300, 100)
        far_terminal(p, -1000, 1000, -120, 260, .2, PALE)
        crane(p, -760, -160, 700, 380, lambda p, x, y: tetra(p, x, y - 62, 76, 30 * math.sin(f.t)), drop=.25, t=f.t)
        p.box(-1100, -800, 1100, -160, '#b9b79d', edge=INK, ew=6)
        truck(p, mix(-1300, 1500, (u * .33 + .2) % 1), -236, 12, 1, f.t, load=SAND, tone=PINE)
        for q in range(7):
            s = 1 if q % 2 else -1
            x = -1250 + ((q * 371 + s * 330 * f.t) % 2500)
            y = -520 - 46 * (q % 3)
            h = 500 + 30 * (q % 3)
            step = math.sin(f.t * 10 + q * 2)
            man(p, x, y + 22 * abs(step), h, q, s, helmet=(OCHRE, CREAM, RED)[q % 3], step=step, lean=-9, arms=((60, 80), (-98, -104)) if q % 3 == 0 else ((10 + 20 * step, 50), (-120, -60)))
            if q % 3 == 0:                                                                                  # a plank, a jack, a shovel
                p.box(x - 250, y + h * 1.04, x + 250, y + h * 1.04 + 28, OCHRE, edge=INK, ew=6)
            elif q % 3 == 1:
                jack(p, x + s * 190, y + h * .48, .8, 10 + 10 * step, f.t, 0)
            else:
                p.line([(x + s * 110, y + h * .2), (x + s * 190, y + h * 1.1)], INK, 17)
                p.line([(x + s * 110, y + h * .2), (x + s * 190, y + h * 1.1)], WOOD, 10)
                p.poly([(x + s * 190 - 34, y + h * 1.1), (x + s * 190 + 34, y + h * 1.1), (x + s * 196 + 24, y + h * 1.1 + 84), (x + s * 196 - 24, y + h * 1.1 + 84)], GREY, edge=INK, ew=6)


def someone(f, i):
    """One person, one lamp, one plate. From below."""
    u = f.since(i)
    f.img[:] = bgr('#10182a')
    go = cl(u / 4.6)
    f.view(0, 0, 1)
    with f.world() as p:
        p.poly([(-210, 640), (210, 640), (300, 330), (-300, 330)], '#22395a', edge=INK, ew=7)                # the open door above
        p.disc(70, 500, 52, CREAM)
        for n in range(9, -1, -1):                                                                            # steps towards us
            v = n / 9
            w = mix(1250, 300, v)
            y = mix(-640, 300, v ** .82)
            y1 = mix(-640, 300, ((n + 1) / 9) ** .82)
            p.box(-w, y, w, max(y1, y + 20), mix_hex('#4a3d48', '#232a3c', v), edge=INK, ew=6)
            p.box(-w, max(y1, y + 20) - 16, w, max(y1, y + 20), mix_hex('#a08a90', '#39435a', v), edge=INK, ew=5)
        g = go * 5.2
        e, fr = math.floor(g), g - math.floor(g)
        d = (e + ss(fr)) / 5.2
        s = mix(.62, 1.42, d)
        y = mix(250, -470, d ** .9) + 16 * math.sin(math.pi * fr)
        lx, ly = 150 * s, y + 250 * s
        p.lamp(lx, ly, 900 * s, '#ffd890', .55)
        p.lamp(lx, ly, 330 * s, '#fff0c8', .7)
        h = 520 * s
        st_ = math.sin(math.pi * g)
        for k, x in enumerate((-36, 36)):
            up = 30 * s * max(0, (1 if k else -1) * st_)
            p.poly([(x * s - 30 * s, y + up), (x * s + 30 * s, y + up), (x * s + 34 * s, y + 250 * s), (x * s - 34 * s, y + 250 * s)], DEEP, edge=INK, ew=7)
            p.poly(curve([(x * s - 36 * s, y + up - 12 * s), (x * s + 36 * s, y + up - 12 * s), (x * s + 34 * s, y + up + 30 * s), (x * s - 34 * s, y + up + 30 * s)], 4), BARK, edge=INK, ew=6)
        p.poly(curve([(-86 * s, y + 440 * s), (86 * s, y + 440 * s), (100 * s, y + 330 * s), (74 * s, y + 230 * s), (-74 * s, y + 230 * s), (-100 * s, y + 330 * s)], 5), RED, edge=INK, ew=8)
        p.disc(0, y + 486 * s, 46 * s, SKIN, edge=INK, ew=7)
        p.poly(curve([(-58 * s, y + 494 * s), (-46 * s, y + 544 * s), (0, y + 560 * s), (46 * s, y + 544 * s), (58 * s, y + 494 * s)], 5, False), OCHRE, edge=INK, ew=7)
        p.box(-66 * s, y + 490 * s, 66 * s, y + 504 * s, OCHRE, edge=INK, ew=6)
        for a, b in (((90, 410), (150, 290)), ((-90, 410), (-140, 300))):
            p.line([(a[0] * s, y + a[1] * s), (b[0] * s, y + b[1] * s)], INK, 52 * s)
            p.line([(a[0] * s, y + a[1] * s), (b[0] * s, y + b[1] * s)], RED, 40 * s)
        p.box(-250 * s, y + 210 * s, -60 * s, y + 232 * s, GOLD, edge=INK, ew=7)                                 # the plate
        p.poly([(-250 * s, y + 232 * s), (-60 * s, y + 232 * s), (-90 * s, y + 282 * s), (-240 * s, y + 282 * s)], mix_hex(GOLD, CREAM, .4), edge=INK, ew=7)
        p.disc(-142 * s, y + 286 * s, 21 * s, SKIN, edge=INK, ew=6)
        p.disc(150 * s, y + 280 * s, 21 * s, SKIN, edge=INK, ew=6)
        p.box(lx - 22 * s, ly - 52 * s, lx + 22 * s, ly + 8 * s, '#fff0c8', edge=INK, ew=7, r=8)
        p.line([(lx - 20 * s, ly + 8 * s), (lx, ly + 34 * s), (lx + 20 * s, ly + 8 * s)], INK, 7)


def passengers(f, i):
    """The hall from the ceiling: rivers of people."""
    u = f.since(i)
    f.img[:] = bgr('#d9cba6')
    f.view(0, mix(-60, 60, cl(u / 4)), mix(1.14, 1.0, ss(u / 3)), mid=H / 2)
    with f.world() as p:
        for gx in range(-10, 11):
            for gy in range(-6, 7):
                if (gx + gy) % 2:
                    p.box(gx * 120 - 60, gy * 120 - 60, gx * 120 + 60, gy * 120 + 60, '#cdbd94')
        for x in (-620, 620):                                                                                     # moving walkways
            p.box(x - 74, -900, x + 74, 900, '#4a5560', edge=INK, ew=7)
            for q in range(34):
                y = -900 + ((q * 54 + 130 * f.t * (1 if x < 0 else -1)) % 1800)
                p.line([(x - 62, y), (x + 62, y)], GREY, 4)
            for d in (-74, 74):
                p.line([(x + d, -900), (x + d, 900)], RED, 11)
        for q, (x, y) in enumerate(((-250, 330), (270, -300), (-230, -380), (250, 360))):                            # trees in tubs
            p.disc(x, y, 74, WOOD, edge=INK, ew=7)
            for e in range(9):
                a = e * .7 + .05 * math.sin(f.t + q)
                p.poly(curve([(x, y), (x + 50 * math.cos(a - .25), y + 50 * math.sin(a - .25)), (x + 104 * math.cos(a), y + 104 * math.sin(a)), (x + 50 * math.cos(a + .25), y + 50 * math.sin(a + .25))], 4), (PINE, MOSS)[e % 2], edge=INK, ew=4)
        r = np.random.default_rng(15)
        for q, (a, b, c, d) in enumerate(r.random((150, 4))):                                                         # everybody from above
            lane = int(a * 6)
            if lane == 0:
                x, y, t_ = -620 + 40 * (c - .5) * 2, -900 + (b * 1800 + 240 * f.t) % 1800, 90
            elif lane == 1:
                x, y, t_ = 620 + 40 * (c - .5) * 2, 900 - (b * 1800 + 240 * f.t) % 1800, -90
            elif lane < 4:
                x, y, t_ = -1150 + (b * 2300 + (90 + 60 * d) * f.t) % 2300, -130 + 230 * c - 40, 0
            else:
                x, y, t_ = 1150 - (b * 2300 + (90 + 60 * d) * f.t) % 2300, 60 + 130 * c + 20, 180
            w = math.sin(f.t * 8 + q)
            with p.at(x, y, t_, 1.15):
                if q % 2:
                    p.line([(-16, 12), (-52, 16)], INK, 4)
                    p.box(-78, 2, -46, 30, (RED, OCHRE, BLUE, PINE)[q % 4], edge=INK, ew=4, r=5)
                p.poly(curve([(10 * w, -14), (18 + 10 * w, -12), (18 + 10 * w, -4), (10 * w, -4)], 3), INK)
                p.poly(curve([(-10 * w, 14), (18 - 10 * w, 12), (18 - 10 * w, 4), (-10 * w, 4)], 3), INK)
                p.poly(curve([(-13, -27), (12, -25), (15, 0), (12, 25), (-13, 27), (-17, 0)], 4), CLOTHES[q % 7][0], edge=INK, ew=4)
                p.disc(3, 0, 13, ('#1c1a26', BARK, '#3a2a26', OCHRE)[q % 4], edge=INK, ew=4)
    c = int(np.interp(u, [.1, 2.0], [0, 33]))
    big(f, i, f'{c} MILLION', 250, 180, CREAM, sub='PEOPLE A YEAR')


def suitcase(p, x, y, s, tone, n=0, turn=0.):
    with p.at(x, y, turn, s):
        p.line([(-26, 96), (-26, 124), (26, 124), (26, 96)], INK, 12)
        p.box(-82, 0, 82, 100, tone, edge=INK, ew=7, r=14)
        for d in (-48, 48):
            p.box(d - 9, 0, d + 9, 100, mix_hex(tone, INK, .28), edge=INK, ew=4)
        p.box(-18, 42, 18, 62, GOLD, edge=INK, ew=4)
        if n % 2:
            p.disc(-68 + 120 * (n % 3 == 1), 74, 13, CREAM, edge=INK, ew=3)


def bag(f, i):
    """Every case finds its owner."""
    u = f.since(i)
    wash(f, [(0, '#2f4658'), (.5, '#5f7c8a'), (1, '#93a8a4')])
    f.view(0, 0, 1)
    with f.world() as p:
        p.box(-1100, 180, 1100, 230, CREAM, edge=INK, ew=7)
        for q in range(-4, 5):
            p.box(q * 250 - 90, 270, q * 250 + 90, 430, DEEP, edge=INK, ew=6)
            p.line([(q * 250 - 60, 350), (q * 250 + 50, 350)], GOLD, 9)
            p.line([(q * 250 - 60, 318), (q * 250 + 10, 318)], LEAF, 7)
        go = 150 * f.t
        for q in range(7):                                                                                    # waiting behind the belt
            x = -900 + q * 300
            hop = 20 * abs(math.sin(f.t * 6 + q)) * ((q * 3) % 7 == int(u * 2) % 7)
            man(p, x, -170 + hop, 430, q, 1 if q % 2 else -1, long_hair=q % 3 == 1, arms=((70, 92), (-98, -104)) if hop else ((-60, 10), (-100, -60)))
        p.box(-1100, -330, 1100, -110, '#39434e', edge=INK, ew=8)
        p.box(-1100, -150, 1100, -106, '#59636c', edge=INK, ew=6)
        for q in range(20):
            x = -1150 + ((q * 120 + go) % 2400)
            p.poly([(x, -106), (x + 24, -106), (x + 10, -150), (x - 14, -150)], '#39434e')
        for q in range(8):
            x = -1250 + ((q * 312 + go) % 2500)
            suitcase(p, x, -112, 1.5 + .25 * (q % 3), (RED, OCHRE, BLUE, PINE, CREAM, BROWN, PALE, ROSE)[q], q, 1.5 * math.sin(f.t * 7 + q))
        p.box(-1100, -360, 1100, -326, GREY, edge=INK, ew=6)
        p.box(-1100, -800, 1100, -360, '#a88a6a', edge=INK, ew=7)
        for q in range(4):
            x = -820 + q * 540
            man(p, x, -760, 620, q + 3, -1 if q % 2 else 1, long_hair=q % 2 == 0, arms=((-20, 20), (-98, -104)))
    k = f.k(i, 1.2, .3)
    note(f, 'LOST: 0', 1500, 160, 110, k, CREAM, RED)


def end(f, i):
    """Evening. The island, the sea, the staff, one more tick."""
    u = f.since(i)
    wash(f, [(0, NIGHT), (.16, '#3a4a70'), (.32, '#c98a78'), (.42, '#ea9a6c'), (1, '#ea9a6c')])
    k = ss(u / 3.2)
    f.view(mix(20, 0, k), mix(-6, -34, k), mix(7.4, 5.3, k))
    stars(f, 40, 3, .22, .6)
    drop = 1.2 * ss((u - 2.6) / .5)
    with f.world() as p:
        sun(p, -96, 22, 27)
        bars(p, 90 - .8 * f.t, 62, 110, '#f2c29a', 4, 4, 5.4, .9)
        p.poly([(-230, 0), (230, 0), (230, -240), (-230, -240)], p.shade(0, 0, 0, -130, [(0, '#3f6f92'), (.3, PRUS), (1, NIGHT)]))
        for q in range(9):
            p.line([(-96 - 24 + 3 * math.sin(f.t * 1.5 + q) + q, -1.6 - 2.1 * q), (-96 + 24 + 3 * math.sin(f.t * 1.5 + q) - q, -1.6 - 2.1 * q)], '#ea9a6c', .9, .8)
        y0 = -60 - 45 - drop
        fl = lambda x: FLOOR + .8 * math.sin(x * .1) + 4 * math.exp(-((x + 72) / 9) ** 2) + 4 * math.exp(-((x - 150) / 9) ** 2)
        band(p, -230, 230, fl, -260, '#3f5560', 'clay', 6, n=110, size=1.3)
        body = [(-62, FLOOR - 34), (-44, 14 - drop), (116, 14 - drop), (140, FLOOR - 34), (134, y0), (-52, y0)]
        p.poly(body, '#7a5440', edge=INK, ew=.9)
        with p.clip(body):
            band(p, -70, 150, 14, -130, '#7a5440', 'rock', 4, n=120, size=1.4, line=False)
        p.box(-46, 11 - drop, 118, 14.5 - drop, '#2c3a4e', edge=INK, ew=.6)
        far_terminal(p, -26, 74, 14.5 - drop, 17, 1, DEEP)
        for q in range(9):
            p.lamp(-40 + 19 * q, 16 - drop, 6, '#ffd87a', .9)
        jet(p, mix(250, 96, ss(u / 4.5)), mix(74, 14.5 - drop, ss(u / 4.5) ** .9), .22, -1, -3, t=f.t, tail=RED, lights=True)
        row(p, -230, -45, 0, -.01, f.t, '#5f8ba6', 1.3, 30, 1.2, stripes=0)
        row(p, 118, 230, 0, -.01, f.t, '#5f8ba6', 1.3, 30, 1.2, stripes=0)
        staff(p, -104, 0, fl(-104), 0, 1, 5)
        sx = 33
        p.line([(-74, FLOOR), (160, FLOOR)], CREAM, .8, .9, dash=[6, 4])
        g = ss((u - .15) / .5)
        p.line([(sx, FLOOR), (sx, mix(FLOOR, y0, g))], RED, 2.2)
        p.poly([(sx - 5, mix(FLOOR, y0, g) + 7), (sx + 5, mix(FLOOR, y0, g) + 7), (sx, mix(FLOOR, y0, g))], RED, g)
        for q in range(4):
            fish(p, -190 + ((q * 41 + 6 * f.t) % 120), -22 - 9 * q, 2, 1, (OCHRE, CREAM)[q % 2], f.t + q)
    a, b = f.px(sx, (FLOOR + y0) / 2)
    note(f, '45 FEET', a + 40, b, 96, ss((u - .3) / .3), CREAM, RED, 'l')


SHOTS = [('quake', quake), ('kobe', kobe), ('near', near), ('sway', sway), ('second', second), ('faster', faster), ('butjack', butjack), ('lower', lower),
         ('jebi', jebi), ('gust', gust), ('loose', loose), ('crew', crew), ('waves', waves), ('stairs', stairs), ('dark', dark), ('days17', days17), ('over', over_),
         ('again', again), ('nine_ft', nine_ft), ('more', more), ('runway', runway_up), ('landing', landing), ('card', card), ('study', study), ('nothing', nothing), ('nobody', nobody), ('someone', someone),
         ('passengers', passengers), ('bag', bag), ('end', end)]
