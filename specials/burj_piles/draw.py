"""What's holding up the Burj Khalifa? Drawn with the film's own model, ground, piles and pile shaft.

Numbers and wording follow films/burj_khalifa/script.py.
"""
import importlib.util
import math
import os
import tempfile

import numpy as np

import cutaway as cut
from cutaway import E, LEFT, RIGHT, W, H, cl, ss, eo, mix, sg, win
from director import cue_index

os.environ.setdefault('FILM_BUILD', tempfile.gettempdir())      # sc1 only needs it for wind data, unused here
_spec = importlib.util.spec_from_file_location('burj_sc1', cut.ROOT/'films/burj_khalifa/sc1.py')
SC1 = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(SC1)
MID = 510


def big(x, t, X, Y, size, col='txt', a=1., al='l'):
    x.text(t, X, Y, size, col, a, al, 'an', sh=.7)


def ground(x, w, y):
    """The film's soil layers, with the deepest one down to the edge of the picture."""
    x.rect(0, y(0), w, H, E.LAY[-1][3])
    SC1.strata(x, 0, w, y, 400)


class Film:
    def __init__(s, d, clock):
        s.k = clock
        t = clock['times']
        a, b, e = t[0], t[2], t[-1]
        # time, height, yaw, pitch, distance, screen x, screen y: one dive down, one climb back to the first frame
        s.dive = E.Keys([(a, 380, -30, -11, 1760, 835, 760), (a+1.5, 330, -27, -9, 1560, 780, 780),
                         (t[1]-.2, 70, -20, 1, 700, 540, 700), (t[1]+1.1, -4, -14, 7, 430, 510, 640),
                         (b, -10, -8, 7, 400, 510, 640)])
        s.climb = E.Keys([(t[-2]-.1, -14, 8, 7, 420, 510, 640), (t[-2]+1.3, 40, 0, 4, 620, 520, 680),
                          (e-.5, 370, -28, -10.5, 1730, 822, 760), (e, 380, -30, -11, 1760, 835, 760)])

    def at(s, j, phrase, early=.15):
        i = cue_index(s.k['words'], *s.k['idx'][j:j+2], phrase)
        a, b = s.k['times'][j:j+2]
        return max(a, min(b-.3, s.k['starts'][i]-early)) if i is not None else a

    def frame(s, x, t, j):
        times = s.k['times']
        (s.world if j < 2 or j == len(times)-2 else getattr(s, 'scene%d' % j))(x, t, times[j], times[j+1], j)
        # Cuts between drawings are short fades through the paper, as in the film.
        k = max(1-(t-times[j])/.14 if j >= 2 else 0, 1-(times[j+1]-t)/.12 if 1 <= j < len(times)-2 else 0, 0)
        if k > 0:
            x.rect(0, 0, W, H, '#0d1a26', cl(k)*.9)

    def overlay(s, x, t, j):
        pass

    # ----- 0, 1 and the last scene: the real tower and the ground under it
    def world(s, x, t, a, b, j):
        end = j > 1
        cam = (s.climb if end else s.dive)(t)
        if end:
            opened, piles, low = 1-sg(t, a+1.4, 1.1), 1., 140*(1-sg(t, a+1.5, 1.2))
        else:
            opened, piles, low = sg(t, s.k['times'][1]-.7, 1.), 0., 120*sg(t, s.k['times'][1]-.2, 1.3)
        E.world(x, cam, 'dusk', front=1-opened, piles=piles)
        E.tower(x, cam, cut=(0, low) if low > 1 else None)
        if j == 0:
            k = eo((t-a-1.9)/.9)
            if k > 0:
                A, B = cam.p1(110, 0, 0), cam.p1(110, 0, 828*k)
                x.dim(*A, *B, '', 1, a=win(t, a+1.9, b+.1, .3))
                big(x, f'{2717*k:,.0f} ft', LEFT+10, 560, 128, a=win(t, a+2.2, b, .25))
        if j == 1:
            k = win(t, a+.6, b-.05, .35)
            for m, z, text, d, X in ((-48, -1.6, 'Sand', .7, 90), (-30, -24, 'Weak, crumbly rock', 1.3, 90)):
                p = cam.p1(m, 0, z)
                x.lab(p[0], p[1], X, p[1]+(-90 if z > -5 else 120), text, sg(t, a+d, .7), size=52, a=k)
            q = s.at(1, 'holding')
            r = eo((t-q)/.35)
            if r > 0:
                big(x, '?', 850, 640, 330*r, 'cut', k)
        if end:
            p = cam.p1(-6, 0, -34)
            for i in range(9):
                for sgn in (-1, 1):
                    u = cam.p1(-20+sgn*(6+i*7.5), 0, -44+((t*9+i*4) % 22))
                    x.arrow(u[0], u[1]+22, u[0], u[1]-22, 'good', 8, opened*sg(t, a+.1, .4))

    # ----- 2: survey drilling
    def scene2(s, x, t, a, b, j):
        Y0, k = 455, 4.72
        y = lambda d: Y0+d*k
        E.paint(x, E.sky('dusk', Y0))
        ground(x, W, y)
        r = np.random.default_rng(3)
        for i in range(230):
            d, X = r.random()**1.4*300, r.random()*W
            x.line(X, y(d), X+20+60*r.random(), y(d), 'ink', 1.7, .2) if i % 4 else x.circ(X, y(d), 2+4*r.random(), 'txt', .10)
        x.line(0, Y0, W, Y0, '#f3d9a8', 5)
        for z, n, w in ((23, 'Weak sandstone', .5), (50, 'Weak siltstone', .8), (82, 'Conglomerate', 1.1), (118, 'Claystone', 1.4)):
            x.text(n, LEFT+20, y(z)+13, 40, 'txt', sg(t, a+w, .4), 'l', 'sb', sh=.8)
        d = 140*ss((t-a-.35)/max(1.6, s.at(2, 'still')-a-.4))
        X = 600
        x.poly([(X-78, Y0), (X, Y0-150), (X+78, Y0)], None, stroke='steel', w=9, close=False)
        x.line(X-40, Y0-73, X+40, Y0-73, 'steel', 7)
        x.rect(X-13, Y0, 26, d*k, 'ink')
        x.line(X, Y0-145, X, y(d), 'steel', 8)
        for i in range(int(d*k/34)):
            yy = Y0+(i*34+t*90) % max(1, d*k)
            x.line(X-11, yy, X+11, yy-9, '#b98a2c', 4)
        x.poly([(X-24, y(d)-34), (X+24, y(d)-34), (X, y(d)+8)], 'steel')
        big(x, f'{d*460/140:.0f} ft', X+58, max(y(d), Y0+130), 122)
        q = eo((t-s.at(2, 'still'))/.4)
        if q > 0:
            x.text('No solid bedrock', LEFT+20, y(140)+6, 54, 'cut', q, 'l', 'b', sh=1)

    # ----- 3: the foundation, cut open, and seen from above
    def scene3(s, x, t, a, b, j):
        k, Y0 = 9.6, 545
        X, y = (lambda m: MID+m*k), (lambda d: Y0+d*k)
        E.paint(x, E.sky('dusk', Y0))
        ground(x, W, y)
        x.line(0, Y0, W, Y0, '#f3d9a8', 5)
        x.rect(X(-38), y(-13), 76*k, 23*k, 'inner')
        for i in range(4):
            x.line(X(-38), y(-i*3.75-1), X(38), y(-i*3.75-1), 'cut', 6)
        for m in (-38, -20, -6, 6, 20, 38):
            x.line(X(m), y(-13), X(m), y(7), 'cut', 8)
        x.conc(X(-40), y(6.3), 80*k, 3.7*k)
        on = s.at(3, 'grips')
        for i in range(17):
            h = 47.4*k*eo((t-on-i*.045)/1.3)
            x.conc(X(-38.2+i*4.77)-.75*k, y(10), 1.5*k, h, gap=9)
            if h > 60:
                for sgn in (-1, 1):
                    f = (t*.8+i*.37) % 1
                    x.arrow(X(-38.2+i*4.77)+sgn*1.55*k, y(10)+h*(1-f*.85), X(-38.2+i*4.77)+sgn*1.55*k, y(10)+h*(1-f*.85)-30, 'txt', 4, .8*math.sin(f*math.pi))
        n = s.at(3, 'hundred')
        q = sg(t, n, .35)
        c = x.c
        if q > 0:
            S = 2.3
            px, py = 800, 330
            E.geom(x, SC1.RAFT, lambda p: np.stack([px+p[:, 0]*S, py-p[:, 1]*S], 1), 'cutd', .45*q, stroke='cut', w=3)
            m = int(194*eo((t-n)/.75))
            for i in range(m):
                x.circ(px+SC1.PILES[i][0]*S, py-SC1.PILES[i][1]*S, 3.4, 'cut' if i % 2 else '#ffb09a')
            big(x, str(m), LEFT+10, 394, 136, a=q)
            x.text('concrete piles', LEFT+226, 392, 44, 'txt', q, 'l', 'b', sh=1)

    # ----- 4: one pile, with a person for scale
    def scene4(s, x, t, a, b, j):
        k, Y0 = 13.2, 400
        y = lambda d: Y0+d*k
        X = 250
        cut.blueprint(x)
        c = x.c
        c.save()
        c.rectangle(0, 0, 480, H)
        c.clip()
        E.paint(x, E.sky('dusk', Y0))
        ground(x, 480, y)
        x.line(0, Y0, 480, Y0, '#f3d9a8', 5)
        c.restore()
        x.conc(X-.75*k, Y0, 1.5*k, 47.4*k, gap=10)
        E.human(x, X-60, Y0, 1.78*k)
        q = sg(t, s.at(4, 'hundred'), .8)
        x.dim(X+62, y(47.4), X+62, Y0, '', q)
        big(x, '≈ 150 ft', X+84, y(24), 74, a=sg(q, .4, .6))
        # The same pile, seen from above and enlarged until a person fits next to it.
        w = eo((t-a-.1)/.6)
        S, cx, cy = 172, 690, 620
        x.line(X+10, y(2), cx-129*w, cy-60, 'txt', 3, .7*w)
        ring = cut.ellipse(cx, cy, 129*w, 129*w, 0, 2*math.pi, 48)
        x.poly(ring, 'cut')
        cut.lined(x, ring, 'cutd', 17, 2.4)
        for i in range(14):
            u = 2*math.pi*i/14
            x.circ(cx+104*w*math.cos(u), cy+104*w*math.sin(u), 8, 'steel')
        x.circ(cx, cy, 129*w, None, stroke='txt', w=4)
        x.dim(cx-129, cy-166, cx+129, cy-166, '', sg(t, s.at(4, 'five'), .6))
        big(x, '5 ft', cx, cy-190, 84, a=sg(t, s.at(4, 'five')+.2, .4), al='c')
        E.human(x, cx+190, cy+150, 1.78*S, a=sg(t, a+.4, .4))
        x.line(cx-150, cy+150, RIGHT-10, cy+150, 'mut', 4, w)
        x.text('One pile, from above', cx+35, cy+215, 38, 'mut', w, 'c', 'sb')

    # ----- 5: drill, cage, concrete
    def scene5(s, x, t, a, b, j):
        cut.blueprint(x)
        marks = [a, s.at(5, 'lower'), s.at(5, 'pump'), b]
        m = 0 if t < marks[1] else 1 if t < marks[2] else 2
        p = ss((t-marks[m]-.05)/max(.5, (marks[m+1]-marks[m])*(.95 if m < 2 else .8)))
        c = x.c
        c.save()
        c.translate(MID, 420)
        c.scale(1.25, 1.12)
        SC1.shaft(x, 0, 0, 640, 170, m, p, t)
        c.restore()
        for i, (text, u) in enumerate((('Drill a shaft', marks[0]), ('Lower a steel cage', marks[1]), ('Pump in concrete', marks[2]))):
            k = win(t, u, marks[i+1]+(.3 if i == 2 else .02), .16)
            if k > 0:
                big(x, str(i+1), LEFT+10, 372, 116, 'cut', k)
                x.text(text, LEFT+84, 360, 60, 'txt', k, 'l', 'b', sh=1)
        if m == 2:
            x.arrow(870, 1010, 870, 1010-190*(.4+.6*p), 'good', 16)
            x.text('bottom up', 870, 1080, 40, 'good', 1, 'c', 'b', sh=1)

    # ----- 6 and 7: where the load goes
    def pile(s, x, t, z=1., cy=0.):
        """One loaded pile in the ground. z zooms in on its tip."""
        k = 12.4*z
        Y0 = mix(470, 1010-47.4*k, cy)
        y = lambda d: Y0+d*k
        E.paint(x, E.sky('dusk', max(300, Y0)))
        ground(x, W, y)
        x.line(0, Y0, W, Y0, '#f3d9a8', 5)
        w = 104*z
        x.conc(MID-w/2, Y0, w, 47.4*k, gap=15)
        return y, w

    def scene6(s, x, t, a, b, j):
        q = ss((t-s.at(6, 'the tip', .5))/1.1)
        y, w = s.pile(x, t, mix(1, 1.75, q), q)
        x.arrow(MID, y(0)-165+9*math.sin(t*4), MID, y(0)-8, 'cut', 34, 1-q)
        x.text('Load', MID+60, y(0)-90, 52, 'txt', 1-q, 'l', 'b', sh=1)
        k = sg(t, s.at(6, 'the tip')+.3, .4)
        yy = y(47.4)
        for i in (-1, 1):
            x.arrow(MID+i*44, yy+96+5*math.sin(t*4), MID+i*44, yy+14, 'mut', 13, k)
        x.lab(MID+w/2-14, yy-20, 690, yy-150, 'The tip', k, size=56)
        x.text('very little support', 690, yy-92, 40, 'mut', sg(k, .5, .5), 'l', 'sb', sh=1)

    def scene7(s, x, t, a, b, j):
        y, w = s.pile(x, t)
        x.arrow(MID, y(0)-165+9*math.sin(t*4), MID, y(0)-8, 'cut', 34)
        on = s.at(7, 'sides')
        grip = s.at(7, 'grips')
        for i in range(9):
            Y = y(3.6+i*4.9)
            k = eo((t-on-i*.06)/.45)
            for sgn in (-1, 1):
                if k > .05:
                    lift = 10*math.sin(t*5-i*.8)
                    x.arrow(MID+sgn*(w/2+46), Y+34+lift, MID+sgn*(w/2+46), Y+34-68*k+lift, 'good', 14, k)
                g = win(t, grip, b, .3)*(.55+.45*math.sin(t*6+i))
                if g > 0:
                    x.arrow(MID+sgn*(w/2+190), Y, MID+sgn*(w/2+96), Y, 'txt', 8, g)
        k = sg(t, s.at(7, 'friction'), .35)
        big(x, 'FRICTION', MID+175, 420, 96, 'good', k)
        if k > 0:
            x.rect(MID-w/2-7, y(0), 14, 47.4*12.4, 'good', .55*k)
            x.rect(MID+w/2-7, y(0), 14, 47.4*12.4, 'good', .55*k)

    # ----- 8: the skin of the pile, unrolled next to its tip
    def scene8(s, x, t, a, b, j):
        cut.blueprint(x)
        k, Y0 = 15., 340       # everything in this drawing has the same scale
        h, X = 47.4*k, 390
        u = ss((t-a-.35)/1.2)
        w = 4.71*k
        x.rect(X, Y0, w*u, h, 'cut')
        x.hatch([(X, Y0), (X+w*u, Y0), (X+w*u, Y0+h), (X, Y0+h)], gap=14, a=.5)
        x.rect(X, Y0, w*u, h, None, stroke='txt', lw=3, sa=.8)
        x.conc(X-1.5*k-14, Y0, 1.5*k, h, gap=9)
        x.text('Side, unrolled', X+w+30, Y0+230, 50, 'txt', sg(t, a+.9, .4), 'l', 'b', sh=1)
        big(x, '2,400 sq ft', X+w+30, Y0+330, 92, 'cut', sg(t, a+1.1, .4))
        q = sg(t, s.at(8, 'as tip', .5), .4)
        x.circ(X-.75*k-14, Y0+h+42, .75*k*eo(q), 'steel', 1, 'txt', 2)
        x.lab(X-.75*k, Y0+h+42, X+w+30, Y0+h-20, 'Tip', q, size=50)
        big(x, '19 sq ft', X+w+30, Y0+h+64, 92, 'steel', q)
        n = eo((t-s.at(8, 'hundred'))/.5)
        if n > 0:
            big(x, '100x', LEFT, Y0+330, 120*(.8+.2*n), 'txt', n)
            x.text('and more', LEFT+4, Y0+385, 40, 'mut', n, 'l', 'sb', sh=1)

    # ----- 9: the load test
    def scene9(s, x, t, a, b, j):
        k, Y0 = 10.4, 640
        y = lambda d: Y0+d*k
        E.paint(x, E.sky('dusk', Y0))
        ground(x, W, y)
        x.line(0, Y0, W, Y0, '#f3d9a8', 5)
        test = s.at(9, 'testing')
        f = mix(1, 2.03, ss((t-test-.1)/1.5))
        down = 7*sg(t, test+.9, .9)
        x.conc(MID-52, Y0+down, 104, 47.4*k, gap=15)
        for i in range(8):
            for sgn in (-1, 1):
                Y = y(4+i*5.4)+9*math.sin(t*5-i)
                x.arrow(MID+sgn*100, Y+30, MID+sgn*100, Y-30*f**.5, 'good', 9+3*f, sg(t, a+.2, .4))
        fall = eo((t-a)/.55)
        h = 92*f
        top = Y0+down-h-(1-fall)*260
        x.rect(MID-180, top, 360, h, '#c9d3d6', stroke='ink', lw=4)
        v = 3000*f
        x.text(f'{min(v, 6000):,.0f}{"+" if v > 6000 else ""} t', MID, top+h/2+28, 76, 'ink', fall, 'c', 'an')
        X0, X1, Y = 100, 900, 300
        x.rect(X0, Y, X1-X0, 40, '#22394a', r=8)
        x.rect(X0, Y, (X1-X0)*min(1, v/6200)*fall, 40, 'cut', r=8)
        for v0, n, al, on in ((3000, 'Every day', 'c', a), (6000, 'Load test', 'r', test)):
            XX = X0+(X1-X0)*v0/6200
            q = sg(t, on, .4)
            x.line(XX, Y-12, XX, Y+52, 'txt', 5, q)
            x.text(n, XX if al == 'c' else X1, Y+94, 40, 'txt', q, al, 'b', sh=1)
