"""Shorts in the look of the long films: animated cross-sections in portrait, 1080x1920 at 30 fps.

python cutaway.py FIRST LAST        raw bgr0 frames on stdout, from episode.json and clock.json
python cutaway.py sheet OUT.jpg [N] contact sheet with N moments of every scene

Colors, fonts, hatching, labels and arrows come from films/common/eng.py. Nothing there is edited.
"""
import bisect, importlib.util, json, math, os, re, sys, tempfile
from functools import lru_cache
from pathlib import Path

import numpy as np

from captions import digits, phrases
from director import SHORT, cue_index, structure

ROOT = Path(__file__).resolve().parent
W, H, FPS = 1080, 1920, SHORT.fps
# The Shorts interface covers the top, the right edge and everything below the captions.
LEFT, RIGHT, TOP = 70, 950, 170
AX, AY = 510, 700                 # screen point that the camera looks at
GROUND, SURFACE = 790, 700        # model heights: ground or river bed, and water surface


def engine():
    """Load the film engine for a portrait canvas, with the film fonts."""
    folder = Path(tempfile.gettempdir()) / 'karmavibe-fonts'
    folder.mkdir(exist_ok=True)
    conf = folder / 'fonts.conf'
    text = ('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig>'
            f'<dir>{ROOT / "films/fonts"}</dir><dir>/usr/share/fonts/truetype/dejavu</dir>'
            f'<cachedir>{folder / "cache"}</cachedir></fontconfig>')
    if not conf.exists() or conf.read_text() != text:
        part = folder / f'fonts.{os.getpid()}'
        part.write_text(text)
        os.replace(part, conf)
    os.environ['FONTCONFIG_FILE'] = str(conf)
    # Last on the path: the repository's own film.py must stay the one that "import film" finds.
    if str(ROOT / 'films/common') not in sys.path:
        sys.path.append(str(ROOT / 'films/common'))
    import eng
    if eng.W != W:
        landscape = eng.surf
        eng.W, eng.H = W, H
        eng.surf = lambda w=W, h=H, al=False: landscape(w, h, al)
    return eng


E = engine()
C, Cx, cl, ss, eo, mix, mixc, sg, win, hx = E.C, E.Cx, E.cl, E.ss, E.eo, E.mix, E.mixc, E.sg, E.win, E.hx
PI = math.pi

# fill, line color, surface: how a cut face of this material looks in the films
MATERIAL = {
    'concrete': ('#ff6a48', '#c9452a', 'hatch'), 'stone': ('#d2ab78', '#8f6748', 'blocks'),
    'marble': ('#eadcc6', '#a8947a', 'blocks'), 'brick': ('#d8603f', '#8e3524', 'bricks'),
    'slate': ('#5f7f92', '#33475a', 'hatch'), 'timber': ('#c98f55', '#7d5330', 'grain'),
    'steel': ('#ffcf5c', '#b98a2c', 'metal'), 'brass': ('#e6ad3e', '#96691d', 'metal'),
    'copper': ('#e0824a', '#94472a', 'metal'), 'glass': ('#4fa3b5', '#bfeef4', 'glass'),
    'water': ('#3f9dff', '#bfe0ff', 'water'), 'rubber': ('#31414e', '#a9bcc4', 'metal'),
    'whole': ('#2b5468', '#7fd3de', 'plain'),     # uncut outside, before the section opens
}
ROUND = ('gear', 'wheel', 'disc', 'blade', 'ring')
LINES = ('cable', 'wire', 'sag', 'hangers')
MOVING = ('spin', 'swing', 'pump', 'flow')


# ---------- shapes: every part is a real section or elevation in screen pixels ----------
def ellipse(X, Y, a, b, t0, t1, n=28):
    return [(X + a*math.cos(t), Y - b*math.sin(t)) for t in np.linspace(t0, t1, n)]


def box(X, Y, w, h):
    return [(X, Y), (X+w, Y), (X+w, Y+h), (X, Y+h)]


def arch_lines(X, Y, w, h):
    """Outer and inner edge of an arch, from the left foot over the crown to the right foot."""
    rise = min(w/2, h*.78) if h < w*.8 else w/2
    t = max(5., min(w*.13, h*.4))
    top = Y + rise
    outer = [(X, Y+h)] + ellipse(X+w/2, top, w/2, rise, PI, 0) + [(X+w, Y+h)]
    inner = [(X+t, Y+h)] + ellipse(X+w/2, top, w/2-t, max(2, rise-t), PI, 0) + [(X+w-t, Y+h)]
    return outer, inner


def sag_line(X, Y, w, h, n=33):
    return [(X + w*q, Y + h*(1-(2*q-1)**2)) for q in np.linspace(0, 1, n)]


def ribbon(line, t):
    out = []
    for sgn in (-1, 1):
        side = []
        for i, p in enumerate(line):
            a, b = line[max(0, i-1)], line[min(len(line)-1, i+1)]
            d = math.hypot(b[0]-a[0], b[1]-a[1]) or 1
            side.append((p[0]-sgn*(b[1]-a[1])/d*t/2, p[1]+sgn*(b[0]-a[0])/d*t/2))
        out += side if sgn < 0 else side[::-1]
    return out


def gear_line(X, Y, r, teeth, a):
    out = []
    s = 2*PI/teeth
    for i in range(teeth):
        b = a + s*i
        for q, k in ((-.30, .88), (-.17, 1.), (.17, 1.), (.30, .88)):
            out.append((X + r*k*math.cos(b+q*s), Y + r*k*math.sin(b+q*s)))
    return out


def gear_teeth(r):
    """The same tooth pitch on every gear, so that two gears can mesh."""
    return int(cl(round(2*PI*r/15), 8, 90))


def hull_line(X, Y, w, h):
    return [(X, Y), (X+w, Y), (X+w*.93, Y+h*.62), (X+w*.84, Y+h), (X+w*.07, Y+h), (X+w*.01, Y+h*.6)]


def rope_spots(w, z):
    n = int(cl(w/z/16, 5, 40))
    return [i/n for i in range(1, n)]


def arrow_line(X, Y, w, h, neg=False):
    """A force: right, left with a negative width, or down when it is taller than wide."""
    if h > w:
        k = min(h*.55, w*.95)
        return [(X+w*.28, Y), (X+w*.72, Y), (X+w*.72, Y+h-k), (X+w, Y+h-k), (X+w/2, Y+h), (X, Y+h-k), (X+w*.28, Y+h-k)]
    k = min(w*.55, h*.95)
    pts = [(0, .28), (w-k, .28), (w-k, 0), (w, .5), (w-k, 1), (w-k, .72), (0, .72)]
    return [(X+(w-p if neg else p), Y+h*q) for p, q in pts]


def cable_px(z):
    return cl(3.4*z, 4, 13)


def outline(shape, X, Y, w, h, z, neg=False):
    """Closed silhouettes of a part, for ghosts, side faces and highlights."""
    if shape == 'arch':
        a, b = arch_lines(X, Y, w, h)
        return [a + b[::-1]]
    if shape == 'dome':
        return [ellipse(X+w/2, Y+h, w/2, h, PI, 0)]
    if shape == 'roof':
        return [[(X, Y+h), (X+w/2, Y), (X+w, Y+h)]]
    if shape == 'taper':
        return [[(X+w*.29, Y), (X+w*.71, Y), (X+w, Y+h), (X, Y+h)]]
    if shape == 'wedge':
        pts = [(0, 0), (.10, 0), (.13, .12), (1, 1), (0, 1)]
        return [[(X + w*((1-p) if neg else p), Y + h*q) for p, q in pts]]
    if shape in ('cable', 'wire'):
        a, b = ((X+w, Y), (X, Y+h)) if neg else ((X, Y), (X+w, Y+h))
        return [ribbon([a, b], cable_px(z)*(1 if shape == 'cable' else .6))]
    if shape == 'sag':
        return [ribbon(sag_line(X, Y, w, h), cable_px(z)*1.15)]
    if shape == 'hangers':
        t = cl(1.3*z, 2, 5)
        return [box(X+w*q-t/2, Y+h*(1-(2*q-1)**2)*.94, t, h*(1-.94*(1-(2*q-1)**2))) for q in rope_spots(w, z)]
    if shape == 'arrow':
        return [arrow_line(X, Y, w, h, neg)]
    if shape == 'hull':
        return [hull_line(X, Y, w, h)]
    if shape in ROUND:
        r = min(w, h)/2
        return [ellipse(X+w/2, Y+h/2, r, r, 0, 2*PI, 40)]
    return [box(X, Y, w, h)]


def clip(x, pts):
    x.c.move_to(*pts[0])
    for p in pts[1:]:
        x.c.line_to(*p)
    x.c.close_path()
    x.c.clip()


def lined(x, pts, col, gap, w=2., a=.55, slope=1.):
    """Section hatching fixed to the part, so it does not swim when the camera moves."""
    c = x.c
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, x1, y1, h = min(xs), max(xs), max(ys), max(ys)-min(ys)
    if h < 2 or x1-x0 < 2:
        return
    c.save()
    clip(x, pts)
    x.col(col, a)
    c.set_line_width(w)
    p = x0-h*slope
    while p < x1:
        c.move_to(p, y1)
        c.line_to(p+h*slope, y1-h)
        p += gap
    c.stroke()
    c.restore()


def courses(x, pts, col, row, brick, a=.55):
    """Staggered stone or brick joints."""
    c = x.c
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    n = max(1, round((y1-y0)/row))
    row = (y1-y0)/n
    c.save()
    clip(x, pts)
    x.col(col, a)
    c.set_line_width(cl(row*.09, 1.4, 3.5))
    for i in range(n):
        y = y0+row*i
        if i:
            c.move_to(x0, y)
            c.line_to(x1, y)
        p = x0 + row*brick*(.5 if i % 2 else 1)
        while p < x1-3:
            c.move_to(p, y)
            c.line_to(p, y+row)
            p += row*brick
    c.stroke()
    c.restore()


def solid(x, pts, mat, z, edge=1., plain=False):
    """A cut face with the hatching, joints or grain of its material."""
    fill, dark, kind = MATERIAL[mat]
    x.poly(pts, fill, .62 if kind in ('glass', 'water') else 1)
    if not plain:
        if kind == 'hatch':
            lined(x, pts, dark, cl(12*(z/1.35)**.5, 9, 24), cl(1.7*z**.5, 1.6, 4))
        elif kind in ('blocks', 'bricks'):
            courses(x, pts, dark, (17 if kind == 'blocks' else 9.5)*z, 1.9 if kind == 'blocks' else 2.4)
        elif kind == 'grain':
            lined(x, pts, dark, cl(9*z, 9, 40), cl(1.3*z, 1.3, 4), .5, .12)
    x.poly(pts, None, stroke='txt' if mat != 'whole' else dark, w=cl(1.6*z**.5, 1.6, 4),
           sa=.62*edge if mat != 'whole' else .9)


def lattice(x, a0, a1, b0, b1, n, col, w):
    """Zigzag bracing between two chords given by their end points."""
    def at(p, q, f):
        return mix(p[0], q[0], f), mix(p[1], q[1], f)
    for i in range(n):
        p, q = at(a0, a1, i/n), at(b0, b1, (i+1)/n)
        r, s = at(b0, b1, i/n), at(a0, a1, (i+1)/n)
        x.line(*(p if i % 2 else r), *(q if i % 2 else s), col, w)
        x.line(*s, *q, col, w*.8)


def draw(x, shape, mat, X, Y, w, h, z, t=0., spin=0., pump=None, swing=0., flow=None, neg=False, whole=False):
    """One part. whole=True shows the uncut outside."""
    c = x.c
    if whole and mat != 'water':
        mat = 'whole'
    fill, dark, kind = MATERIAL[mat]
    inner = E.P['inner']
    if shape == 'block':
        if kind == 'water':
            top = [(X+w*i/16, Y + 3*math.sin(t*2.3+i*1.1)) for i in range(17)]
            x.poly(top + [(X+w, Y+h), (X, Y+h)], 'water', .5)
            x.poly(top, None, stroke='#cfe8ff', w=4, close=False)
        elif (kind == 'glass' or mat == 'steel') and min(w, h) > 26:
            # A building volume cut open: floors, core walls and the outer skin.
            x.rect(X, Y, w, h, inner)
            n = max(1, round(h/(13*z)))
            col = 'cut' if kind == 'glass' else 'steel'
            for i in range(1, n):
                x.line(X, Y+h*i/n, X+w, Y+h*i/n, col, cl(1.9*z, 1.6, 8), .9)
            for f in ((.36, .64) if w > 34*z else (.5,)):
                x.line(X+w*f, Y, X+w*f, Y+h, col, cl(2.6*z, 2, 11))
            x.rect(X, Y, w, h, None, stroke='glass' if kind == 'glass' else 'steel', lw=cl(2.6*z, 2.5, 10))
        else:
            solid(x, box(X, Y, w, h), mat, z)
            if whole:
                n = int(h/(24*z))
                for i in range(1, n):
                    x.line(X, Y+h*i/n, X+w, Y+h*i/n, dark, 1.4, .35)
    elif shape == 'panel':
        solid(x, box(X, Y, w, h), mat, z)
        if kind == 'glass':
            c.save()
            clip(x, box(X, Y, w, h))
            f = (t*.16) % 1.6-.3
            x.poly([(X+w*f, Y+h), (X+w*(f+.16), Y+h), (X+w*(f+.16)+h*.5, Y), (X+w*f+h*.5, Y)], 'txt', .13)
            c.restore()
        n, m = max(1, round(w/(46*z))), max(1, round(h/(46*z)))
        for i in range(1, n):
            x.line(X+w*i/n, Y, X+w*i/n, Y+h, dark, cl(1.2*z, 1.3, 5), .7)
        for i in range(1, m):
            x.line(X, Y+h*i/m, X+w, Y+h*i/m, dark, cl(1.2*z, 1.3, 5), .7)
    elif shape == 'window':
        b = cl(min(w, h)*.12, 2, 14)
        x.rect(X, Y, w, h, 'ink' if not whole else fill)
        g = C.LinearGradient(0, Y, 0, Y+h)
        g.add_color_stop_rgb(0, *hx('#9fe1ea'))
        g.add_color_stop_rgb(1, *hx('#2f7d90'))
        c.set_source(g)
        c.rectangle(X+b, Y+b, max(1, w-2*b), max(1, h-2*b))
        c.fill()
        f = (t*.22) % 1.5-.25
        c.save()
        clip(x, box(X+b, Y+b, max(1, w-2*b), max(1, h-2*b)))
        x.poly([(X+w*f, Y+h), (X+w*(f+.2), Y+h), (X+w*(f+.2)+h*.4, Y), (X+w*f+h*.4, Y)], 'txt', .3)
        c.restore()
        x.rect(X, Y, w, h, None, stroke=dark if mat != 'glass' else 'txt', lw=cl(1.6*z, 1.6, 5))
    elif shape == 'beam':
        if kind != 'metal' or whole:
            solid(x, box(X, Y, w, h), mat, z)
            if mat == 'concrete':       # reinforcing bars inside the cut concrete
                for f in (.24, .76):
                    if w >= h:
                        x.line(X+4, Y+h*f, X+w-4, Y+h*f, 'steel', cl(h*.09, 2, 9))
                    else:
                        x.line(X+w*f, Y+4, X+w*f, Y+h-4, 'steel', cl(w*.09, 2, 9))
        else:
            x.rect(X, Y, w, h, mixc(hx(fill), hx(dark), .75))
            b = max(2.5, min(w, h)*.22)
            n = max(2, round(max(w, h)/(min(w, h)*1.7)))
            for i in range(1, n):
                if w >= h:
                    x.line(X+w*i/n, Y, X+w*i/n, Y+h, fill, cl(1.8*z, 1.8, 7), .8)
                else:
                    x.line(X, Y+h*i/n, X+w, Y+h*i/n, fill, cl(1.8*z, 1.8, 7), .8)
            for q in (0, 1):
                x.rect(*((X, Y+q*(h-b), w, b) if w >= h else (X+q*(w-b), Y, b, h)), fill)
            x.rect(X, Y, w, h, None, stroke='txt', lw=1.8, sa=.5)
    elif shape == 'truss':
        b = cl(min(w, h)*.12, 3, 16)
        col = fill if not whole else dark
        if w >= h:
            lattice(x, (X, Y+b/2), (X+w, Y+b/2), (X, Y+h-b/2), (X+w, Y+h-b/2), max(2, round(w/h/.95)), col, b*.72)
            for q in (0, 1):
                x.rect(X, Y+q*(h-b), w, b, col)
        else:
            lattice(x, (X+b/2, Y), (X+b/2, Y+h), (X+w-b/2, Y), (X+w-b/2, Y+h), max(2, round(h/w/.95)), col, b*.72)
            for q in (0, 1):
                x.rect(X+q*(w-b), Y, b, h, col)
    elif shape == 'arch':
        outer, inside = arch_lines(X, Y, w, h)
        if kind in ('metal', 'plain') and w > 60:
            col = fill if not whole else dark
            b = cl(3.6*z, 4, 16)
            n = len(outer)
            for i in range(1, n-1):
                j = i+1 if i < n-2 else i
                x.line(*(outer[i] if i % 2 else inside[i]), *(inside[j] if i % 2 else outer[j]), col, b*.45)
                x.line(*outer[i], *inside[i], col, b*.35)
            for line in (outer, inside):
                x.poly(line, None, stroke=col, w=b, close=False)
        else:
            solid(x, outer+inside[::-1], mat, z, plain=kind in ('blocks', 'bricks'))
            if kind in ('blocks', 'bricks'):
                lw = cl(1.6*z, 1.5, 5)
                for i in range(1, len(outer)-1, 2 if kind == 'blocks' else 1):
                    x.line(*outer[i], *inside[i], dark, lw, .75)
                spring = outer[1][1]
                for i in range(int((Y+h-spring)/(17*z))+1):
                    for a, b in ((outer[0], inside[0]), (inside[-1], outer[-1])):
                        x.line(a[0], spring+17*z*i, b[0], spring+17*z*i, dark, lw, .75)
    elif shape == 'dome':
        outer = ellipse(X+w/2, Y+h, w/2, h, PI, 0)
        if whole:
            solid(x, outer, mat, z)
            for f in (.33, .66):
                x.poly(ellipse(X+w/2, Y+h, w/2*f, h, PI, 0), None, stroke=dark, w=1.6, close=False, sa=.5)
        else:
            b = max(6., min(w, h*2)*.09)
            inside = ellipse(X+w/2, Y+h, max(2, w/2-b), max(2, h-b), PI, 0)
            x.poly(inside, inner, .88)
            for f in (.3, .6):
                x.poly(ellipse(X+w/2, Y+h, (w/2-b)*f, h-b, PI, 0), None, stroke='mut', w=1.6, close=False, sa=.35)
            solid(x, outer+inside[::-1], mat, z)
            x.rect(X-b*.25, Y+h-b*.55, w+b*.5, b*.55, 'steel')
    elif shape == 'roof':
        tri = [(X, Y+h), (X+w/2, Y), (X+w, Y+h)]
        if whole:
            solid(x, tri, mat, z)
        else:
            x.poly(tri, inner, .88)
            b = cl(min(w, h)*.13, 4, 30)
            x.line(X+w*.5, Y+b, X+w*.5, Y+h-b*.5, fill, b*.6)
            x.line(X+w*.25, Y+h*.52, X+w*.5, Y+h-b, fill, b*.55)
            x.line(X+w*.75, Y+h*.52, X+w*.5, Y+h-b, fill, b*.55)
            x.rect(X, Y+h-b*.8, w, b*.8, fill)
            solid(x, [(X, Y+h), (X+w/2, Y), (X+w, Y+h), (X+w-b*1.6, Y+h), (X+w/2, Y+b*1.5), (X+b*1.6, Y+h)], mat, z)
    elif shape == 'taper':
        pts = outline(shape, X, Y, w, h, z)[0]
        if kind == 'metal' and w > 24:
            b = cl(3.6*z, 3.5, 16)
            lattice(x, pts[0], pts[3], pts[1], pts[2], max(2, round(h/w*1.5)), fill, b*.55)
            for p, q in ((pts[0], pts[3]), (pts[1], pts[2]), (pts[0], pts[1])):
                x.line(*p, *q, fill, b)
        elif kind == 'glass' and not whole:     # a tower cut open, floor by floor
            x.poly(pts, inner)
            c.save()
            clip(x, pts)
            n = max(3, round(h/(13*z)))
            for i in range(1, n):
                x.line(X, Y+h*i/n, X+w, Y+h*i/n, 'cut', cl(1.9*z, 1.6, 8), .9)
            for f in (.42, .58):
                x.line(X+w*f, Y, X+w*f, Y+h, 'cut', cl(2.6*z, 2, 11))
            c.restore()
            x.poly(pts, None, stroke='glass', w=cl(2.8*z, 2.5, 11))
        else:
            solid(x, pts, mat, z)
            if whole:
                for i in range(1, int(h/(26*z))):
                    f = i*26*z/h
                    x.line(X+w*.29*(1-f), Y+h*f, X+w*(1-.29*(1-f)), Y+h*f, dark, 1.4, .4)
    elif shape == 'wedge':
        solid(x, outline(shape, X, Y, w, h, z, neg)[0], mat, z)
    elif shape in LINES:
        for line in outline(shape, X, Y, w, h, z, neg):
            x.poly(line, fill if not whole else dark, 1, stroke='ink', w=1.6, sa=.55)
    elif shape == 'arrow':
        d = cl(6*z, 6, 14)*math.sin(t*4)
        dx, dy = (0, d) if h > w else (-d if neg else d, 0)
        x.poly([(p[0]+dx, p[1]+dy) for p in arrow_line(X, Y, w, h, neg)], fill if not whole else dark, 1,
               stroke='ink', w=cl(2*z, 2, 5), sa=.7)
    elif shape == 'hull':
        pts = hull_line(X, Y, w, h)
        if whole:
            solid(x, pts, mat, z)
        else:
            x.poly(pts, inner)
            c.save()
            clip(x, pts)
            n = max(2, round(h/(17*z)))
            for i in range(1, n):
                x.line(X, Y+h*i/n, X+w, Y+h*i/n, 'cut', cl(2*z, 2, 8))
            m = max(3, round(w/(48*z)))
            for i in range(1, m):
                x.line(X+w*i/m, Y+h*.16, X+w*i/m, Y+h, 'cut', cl(2.4*z, 2, 9))
            c.restore()
            x.poly(pts, None, stroke=fill, w=cl(4*z, 4, 16))
    elif shape == 'tube':
        if h > w:
            c.save()
            c.translate(X+w/2, Y+h/2)
            c.rotate(PI/2)
            draw(x, 'tube', mat, -h/2, -w/2, h, w, z, t, flow=flow, whole=whole)
            c.restore()
            return
        b = cl(h*.17, 3, 30)
        x.rect(X, Y, w, h, fill if whole else inner)
        if whole:
            x.rect(X, Y, w, h, None, stroke=dark, lw=2.4)
        else:
            if flow is not None:
                x.rect(X, Y+b, w, h-2*b, flow[1], .8)
                c.save()
                c.rectangle(X, Y+b, w, h-2*b)
                c.clip()
                r = np.random.default_rng(5)
                for _ in range(int(cl(w/(16*z), 8, 40))):
                    f = (r.random()+flow[0]*.42) % 1
                    y = Y+b+(h-2*b)*(.12+.76*r.random())
                    n = cl(16*z, 12, 46)
                    x.line(X-n+(w+2*n)*f, y, X+(w+2*n)*f, y, 'txt', cl(1.7*z, 2, 7), .5+.4*r.random())
                c.restore()
            for q in (0, 1):
                solid(x, box(X, Y+q*(h-b), w, b), mat, z)
        for q in (0, 1):
            x.rect(X-b*.35+q*(w-b*.3), Y-b*.45, b, h+b*.9, fill if not whole else dark, r=2)
    elif shape == 'piston':
        if w > h*1.15:
            c.save()
            c.translate(X+w/2, Y+h/2)
            c.rotate(-PI/2)
            draw(x, 'piston', mat, -h/2, -w/2, h, w, z, t, pump=pump, whole=whole)
            c.restore()
            return
        b = max(4., w*.12)
        if whole:
            x.rect(X+w*.42, Y+h*.5, w*.16, h*.5, dark)
            x.rect(X, Y, w, h*.86, fill, stroke=dark, lw=2.4)
            return
        s = .5-.5*math.cos(pump) if pump is not None else .45
        top = Y+b+h*.05+h*.36*s
        x.rect(X, Y, w, h*.84, inner)
        x.rect(X+b, Y+b, w-2*b, top-Y-b, 'water' if pump is None or math.sin(pump) >= 0 else '#c9d3d6', .55)
        for a in (box(X, Y, b, h*.84), box(X+w-b, Y, b, h*.84), box(X, Y, w, b)):
            x.poly(a, '#c9d3d6')
            lined(x, a, '#5f7680', 11, 2, .8)
        x.rect(X+w*.42, top+h*.1, w*.16, Y+h-top-h*.1, '#c9d3d6', stroke='ink', lw=1.5)
        x.rect(X+b, top, w-2*b, h*.2, fill, stroke='ink', lw=2)
        for q in (.05, .10):
            x.line(X+b, top+h*q, X+w-b, top+h*q, 'ink', cl(1.7*z, 2, 7))
    else:
        r = min(w, h)/2
        X, Y = X+w/2, Y+h/2
        shade_ = mixc(hx(fill), hx(dark), .55)
        rim = dark if whole else 'txt'
        if shape == 'gear':
            x.poly(gear_line(X, Y, r, gear_teeth(r/z), spin), fill, 1, stroke=rim, w=2, sa=.55)
            x.circ(X, Y, r*.68, shade_)
            for i in range(5):
                a = spin+2*PI*i/5
                x.line(X, Y, X+r*.7*math.cos(a), Y+r*.7*math.sin(a), fill, r*.15)
            x.circ(X, Y, r*.24, fill)
            x.circ(X, Y, r*.09, 'ink')
        elif shape == 'wheel':
            x.circ(X, Y, r*.92, None, stroke=fill, w=r*.16)
            x.circ(X, Y, r, None, .55, stroke=rim, w=2)
            for i in range(8):
                a = spin+2*PI*i/8
                x.line(X, Y, X+r*.86*math.cos(a), Y+r*.86*math.sin(a), fill, cl(r*.055, 2, 12))
            x.circ(X, Y, r*.18, fill, stroke='ink', w=2)
        elif shape == 'disc':
            x.circ(X, Y, r, fill, stroke=rim, w=2.4)
            if not whole and kind != 'glass':
                lined(x, ellipse(X, Y, r, r, 0, 2*PI, 40), dark, cl(12*z**.5, 9, 24), 2, .4)
            x.circ(X, Y, r*.72, None, .8, stroke=dark, w=cl(r*.03, 2, 7))
            for i in range(8):
                a = spin+2*PI*i/8
                x.circ(X+r*.86*math.cos(a), Y+r*.86*math.sin(a), max(2, r*.055), 'ink', .8)
            u = (math.cos(spin), math.sin(spin))
            x.line(X+r*.3*u[0], Y+r*.3*u[1], X+r*.68*u[0], Y+r*.68*u[1], 'ink', cl(r*.05, 2, 10), .55)
            x.circ(X, Y, r*.2, shade_, stroke='ink', w=2)
        elif shape == 'blade':
            for i in range(3):
                a = spin+swing+2*PI*i/3
                u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
                pts = [(X+r*(u[0]*p+v[0]*q), Y+r*(u[1]*p+v[1]*q)) for p, q in
                       ((.08, -.045), (.2, -.12), (.42, -.09), (1, -.012), (1, .012), (.4, .05), (.08, .05))]
                x.poly(pts, fill, 1, stroke=rim if whole else 'ink', w=2, sa=.6)
            x.circ(X, Y, r*.13, 'txt' if not whole else dark, stroke='ink', w=2)
        else:       # ring: a tunnel or a tank in cross-section
            b = max(5, r*.17)
            x.circ(X, Y, r-b*.5, inner if not whole else fill, .92)
            c.save()
            c.set_fill_rule(C.FILL_RULE_EVEN_ODD)
            for q in (ellipse(X, Y, r, r, 0, 2*PI, 49), ellipse(X, Y, r-b, r-b, 0, 2*PI, 49)):
                c.move_to(*q[0])
                for p in q[1:]:
                    c.line_to(*p)
                c.close_path()
            c.clip()
            c.set_fill_rule(C.FILL_RULE_WINDING)
            solid(x, box(X-r, Y-r, 2*r, 2*r), mat, z, 0)
            for i in range(10):
                a = spin+2*PI*i/10
                u = (math.cos(a), math.sin(a))
                x.line(X+(r-b)*u[0], Y+(r-b)*u[1], X+r*u[0], Y+r*u[1], 'ink', cl(2*z, 2, 7), .7)
            c.restore()
            for q in (r, r-b):
                x.circ(X, Y, q, None, .6, stroke='txt', w=2)


def axis_paths(shape, X, Y, w, h, neg=False):
    """Lines that a load, a current or a finger would follow through the part."""
    m = (X+w/2, Y+h/2)
    if shape in ('arch', 'dome'):
        a, b = arch_lines(X, Y, w, h) if shape == 'arch' else (ellipse(m[0], Y+h, w/2, h, PI, 0, 29),)*2
        mid = [((p[0]+q[0])/2, (p[1]+q[1])/2) for p, q in zip(a, b)]
        k = len(mid)//2
        return [mid[:k+1][::-1], mid[k:]]
    if shape == 'sag':
        line = sag_line(X, Y, w, h)
        return [line[:17][::-1], line[16:]]
    if shape == 'hangers':
        return [[(X+w*q, Y+h), (X+w*q, Y+h*(1-(2*q-1)**2)*.94)] for q in (.2, .35, .65, .8)]
    if shape == 'arrow' and neg:
        return [[(X+w, m[1]), (X, m[1])]]
    if shape in ('cable', 'wire'):
        return [[(X+w, Y), (X, Y+h)] if neg else [(X, Y), (X+w, Y+h)]]
    if shape in ROUND:
        r = min(w, h)*.36
        return [ellipse(*m, r, r, 0, 2*PI, 40)]
    if shape == 'wedge':
        u = .8 if neg else .2
        return [[(X+w*u, Y+h*.12), (X+w*u, Y+h)], [(X+w*u, Y+h*.3), (X+w*(.42 if neg else .58), Y+h)]]
    if shape in ('roof', 'taper'):
        return [[(m[0], Y+h*.1), (X+w*.12, Y+h)], [(m[0], Y+h*.1), (X+w*.88, Y+h)]]
    if w >= h*1.15:
        return [[(X, m[1]), (X+w, m[1])]]
    return [[(m[0], Y), (m[0], Y+h)]]


def along(line, f):
    """Point and heading at the fraction f of a polyline."""
    d = [0.]
    for a, b in zip(line, line[1:]):
        d.append(d[-1]+math.hypot(b[0]-a[0], b[1]-a[1]))
    s = f*d[-1]
    i = min(len(line)-2, max(0, bisect.bisect_right(d, s)-1))
    q = (s-d[i])/max(1e-6, d[i+1]-d[i])
    a, b = line[i], line[i+1]
    return mix(a[0], b[0], q), mix(a[1], b[1], q), math.atan2(b[1]-a[1], b[0]-a[0])


def chevrons(x, line, t, col='good', size=17., k=1.):
    """Arrowheads that run along a path."""
    if k <= .01:
        return
    length = sum(math.hypot(b[0]-a[0], b[1]-a[1]) for a, b in zip(line, line[1:]))
    n = max(2, int(length/(size*4.6)))
    x.poly(line, None, stroke='ink', w=size*.8, close=False, sa=.35*k)
    for i in range(n):
        f = (i/n+t*62/max(length, 1)) % 1
        X, Y, a = along(line, f)
        u, v = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
        pts = [(X+size*(u[0]*p+v[0]*q), Y+size*(u[1]*p+v[1]*q)) for p, q in
               ((.75, 0), (-.45, .72), (-.12, 0), (-.45, -.72))]
        x.poly(pts, col, k*min(1, 6*f, 6*(1-f)), stroke='ink', w=2)


def curl(x, X, Y, r, a0, a1, col, w, a=1.):
    """Curved arrow around a turning part, as in the wind chapter of the film."""
    if a <= .01 or abs(a1-a0) < .02:
        return
    c = x.c
    c.new_sub_path()
    (c.arc if a1 > a0 else c.arc_negative)(X, Y, r, a0, a1)
    x.col(col, a)
    c.set_line_width(w)
    c.stroke()
    s = 1 if a1 > a0 else -1
    ex, ey = X+r*math.cos(a1), Y+r*math.sin(a1)
    tx, ty = -math.sin(a1)*s, math.cos(a1)*s
    x.poly([(ex+tx*w*2.6, ey+ty*w*2.6), (ex-ty*w*1.6, ey+tx*w*1.6), (ex+ty*w*1.6, ey-tx*w*1.6)], col, a)


# ---------- episode model ----------
class Part:
    def __init__(s, raw, step, k):
        s.shape, s.mat, x, s.y, w, s.h, s.n, s.dx = raw
        s.neg = w < 0
        s.x, s.w, s.step, s.k = min(x, x+w), abs(w), step, k
        s.bounds = (s.x, s.y, s.x+s.w+(s.n-1)*s.dx, s.y+s.h)

    def copy(s, i):
        return s.x+i*s.dx, s.y, s.w, s.h

    def edges(s, i):
        return s.x+i*s.dx, s.y, s.x+i*s.dx+s.w, s.y+s.h


def union(boxes):
    boxes = list(boxes)
    return min(b[0] for b in boxes), min(b[1] for b in boxes), max(b[2] for b in boxes), max(b[3] for b in boxes)


def fit(b, region, lift=.5, zmin=.5, zmax=7., pad=1.):
    """Camera (x, y, log zoom) that shows model box b inside a screen region."""
    x0, y0, x1, y1 = region
    w, h = max(8, b[2]-b[0])*pad, max(8, b[3]-b[1])*pad
    z = cl(min((x1-x0)/w, (y1-y0)/h), zmin, zmax)
    sx, sy = (x0+x1)/2, y0+(y1-y0-h*z)*lift+h*z/2
    return (b[0]+b[2])/2-(sx-AX)/z, (b[1]+b[3])/2-(sy-AY)/z, math.log(z)


class View:
    def __init__(s, cx, cy, lz):
        s.cx, s.cy, s.z = cx, cy, math.exp(lz)

    def X(s, x):
        return AX+(x-s.cx)*s.z

    def Y(s, y):
        return AY+(y-s.cy)*s.z

    def box(s, b):
        return s.X(b[0]), s.Y(b[1]), s.X(b[2]), s.Y(b[3])


NUMBER = re.compile(r'^([≈~+$]?\s?\d[\d,.]*)\s*(.*)$')
STAGE = (LEFT+20, 330, RIGHT-20, 1120)


class Model:
    """Generated episode data (section "sequence") as an animated drawing."""

    def __init__(s, d, clock):
        s.d, s.k = d, clock
        s.n = len(d['scenes'])
        s.lead, s.last = SHORT.lead, s.n-SHORT.tail
        s.steps = d['steps']
        s.parts = [[Part(p, i, k) for k, p in enumerate(row[1:])] if type(row[1]) is list else []
                   for i, row in enumerate(s.steps)]
        s.every = [p for row in s.parts for p in row]
        # A force arrow explains, it is not part of the structure: no outline, no share in the framing.
        s.solid = [p for p in s.every if p.shape != 'arrow'] or s.every
        s.all = union(p.bounds for p in s.solid)
        s.view = d.get('view', 'land')
        s.mesh()
        s.cams = [s.camera(j) for j in range(s.n)]
        s.tags = {}
        s.feet = None
        if d.get('size'):
            span = s.all[3]-s.all[1] if d['size'][1] == 'tall' else s.all[2]-s.all[0]
            s.feet = span/d['size'][0]        # model units per foot, for people and dimension lines

    def mesh(s):
        """Neighboring gears turn against each other, at the speed that their size gives them."""
        gears = [(p, i) for p in s.every if p.shape == 'gear' for i in range(p.n)]
        s.gear = {}
        for seed in gears:
            if seed in s.gear:
                continue
            s.gear[seed] = (1., 0.)
            queue = [seed]
            while queue:
                q = queue.pop()
                rate, phase = s.gear[q]
                b = q[0].copy(q[1])
                r = min(b[2:])/2
                for o in gears:
                    c = o[0].copy(o[1])
                    R = min(c[2:])/2
                    dx, dy = c[0]+c[2]/2-b[0]-b[2]/2, c[1]+c[3]/2-b[1]-b[3]/2
                    if o not in s.gear and .8 < math.hypot(dx, dy)/(r+R) < 1.12:
                        n, N = gear_teeth(r), gear_teeth(R)
                        a = math.atan2(dy, dx)
                        # A tooth of the driver meets a gap of the driven gear on the line of centers.
                        s.gear[o] = (-rate*n/N, a+PI+PI/N+(a-phase)*n/N)
                        queue.append(o)

    def target(s, j):
        """The part a scene is about."""
        i = s.d['focus'] if not s.lead <= j < s.last else j-s.lead
        i = s.steps[i][1] if type(s.steps[i][1]) is int else i
        return i, s.parts[i][0]

    def shown(s, j):
        return range(len(s.steps)) if not s.lead <= j < s.last else range(j-s.lead+1)

    def camera(s, j):
        """Start and end of the move: x, y, log zoom, blueprint, side depth, focus dim."""
        i, part = s.target(j)
        wide = fit(s.all, STAGE, .82, .8, 3.4)
        low = fit(s.all, (STAGE[0], 560, STAGE[2], 1120), .9, .6, 3)
        near = part.edges(part.n//2)
        if j == 0:
            return (*low, 0, 0, 0), (*wide, 0, 0, 0)
        if j >= s.last:
            return (*wide, 0, 0, 0), (*low, 0, 0, 0)
        if j < s.lead:
            if s.d.get('size'):
                return (*wide, 0, 0, 0), (wide[0], wide[1], wide[2]+.05, 0, 0, 0)
            return (*wide, 0, 0, 0), (wide[0], wide[1]+6, wide[2]+.09, 0, 0, 0)
        mode = s.d['shot_plan'][j-s.lead][0]
        seen = union([p.bounds for i in s.shown(j) for p in s.parts[i] if p.shape != 'arrow'] or [part.bounds])
        group = union(p.bounds for p in s.parts[i])
        if group[2]-group[0] > .7*(seen[2]-seen[0]):
            group = seen
        if part.shape == 'arrow':       # show what the force acts on, not a giant arrow
            near = group = union([group, (group[0]-90, group[1]-60, group[2]+90, group[3]+60)])
        elif near[2]-near[0] > .5*(s.all[2]-s.all[0]) and part.shape in ('sag', 'hangers', 'arch', 'hull'):
            near = ((near[0]+near[2])/2, near[1], near[2], near[3])      # one half says as much, twice as large
        if mode == 'establish':
            seen = union([seen, (s.all[0]*.5+seen[0]*.5, seen[1], s.all[2]*.5+seen[2]*.5, seen[3])])
            a = fit(seen, STAGE, .8, .8, 3., 1.12)
            return (*a, 0, 0, 0), (a[0], a[1], a[2]+.07, 0, 0, 0)
        if mode == 'overhead':
            a = fit(seen, STAGE, .75, .8, 2.6, 1.3)
            return (a[0], a[1], a[2]-.05, .55, .6, 0), (a[0]+4, a[1], a[2]+.03, .55, 1, 0)
        if mode == 'follow':
            a, b = fit(group, STAGE, .7, .9, 3.6, 1.45), fit(group, STAGE, .6, .9, 3.8, 1.18)
            return (*a, 0, 0, 0), (*b, 0, 0, .1)
        # A long part is shown by its end, the way the films cut in on a joint.
        if near[2]-near[0] > 6*(near[3]-near[1]):
            near = (near[0], near[1], near[0]+4.5*(near[3]-near[1]), near[3])
        a, b = (fit(near, STAGE, .5, 1., 5.2, p) for p in ((1.75, 1.42) if mode == 'detail' else (1.6, 1.5)))
        look = (.35, 0, .35) if mode == 'detail' else (1., 0, .78)
        return (*a, *look), (*b, *look)

    def state(s, j, t):
        a, b = s.k['times'][j:j+2]
        p = cl((t-a)/max(.01, b-a))
        q = ss(p) if j in (0, s.last) else p
        now = [mix(u, v, q) for u, v in zip(*s.cams[j])]
        k = ss((t-a)/min(.85, .6*(b-a))) if j else 1
        if k < 1:
            now = [mix(u, v, k) for u, v in zip(s.cams[j-1][1], now)]
        return now

    def phase(s, j, t):
        """0 to 1, starting with the word that names the action."""
        a, b = s.k['times'][j:j+2]
        i = cue_index(s.k['words'], *s.k['idx'][j:j+2], s.d['shot_plan'][j-s.lead][1])
        on = max(a+.12, s.k['starts'][i]-.3) if i is not None else a+.3
        on = min(on, a+.45*(b-a))        # never leave a scene waiting for a late verb
        return cl((t-on)/max(.3, min(2.1, .72*(b-on))))

    # ----- drawing
    def background(s, x, v, t, blue):
        c = x.c
        Y0 = v.Y(GROUND)
        top = v.Y(SURFACE) if s.view == 'water' else Y0
        flat = 1. if s.view == 'bench' else blue
        if flat < 1:
            g = C.LinearGradient(0, min(top-1250, 0), 0, max(top, 40))
            for o, q in ((0, '#0d1f30'), (.55, '#1c4356'), (.84, '#4b625f'), (1, '#c8925f')):
                g.add_color_stop_rgb(o, *hx(q))
            c.set_source(g)
            c.paint()
            if top < H:
                r = np.random.default_rng(12)
                for _ in range(46):     # a far skyline or shore gives the section a place
                    q = r.random(4)
                    X = (q[0]*2400-(v.cx-360)*v.z*.35) % 2400-600
                    n = (26+110*q[1]**2.4)*(.55 if s.view == 'water' else 1)
                    x.rect(X, top-n, 26+46*q[2], n+2, '#2d4a57', .28+.2*q[3])
                if s.view == 'water':
                    g = C.LinearGradient(0, top, 0, Y0)
                    g.add_color_stop_rgb(0, *hx('#2f7fa8'))
                    g.add_color_stop_rgb(1, *hx('#143a55'))
                    c.set_source(g)
                    c.rectangle(0, top, W, max(1, Y0-top))
                    c.fill()
                s.soil(x, v, Y0)
        if flat > 0:
            c.push_group()
            blueprint(x)
            x.line(0, Y0, W, Y0, 'mut', 3, .6)
            if s.view == 'water':
                x.line(0, top, W, top, 'water', 3, .7)
            c.pop_group_to_source()
            c.paint_with_alpha(flat)

    def soil(s, x, v, Y0):
        bands = ((0, 11, '#d9b377'), (11, 27, '#bb8e5c'), (27, 52, '#a07a52'), (52, 95, '#805d43'),
                 (95, 160, '#634a3d'), (160, 900, '#4a3b36'))
        for a, b, col in bands:
            u, w = v.Y(GROUND+a), v.Y(GROUND+b)
            if u < H and w > 0:
                x.rect(0, u, W, min(H, w)-u+1, col)
        r = np.random.default_rng(3)
        for i in range(150):
            q = r.random(3)
            X, Y = v.X(-150+q[0]*1020), v.Y(GROUND+4+q[1]**1.5*230)
            if Y0 < Y < H and 0 < X < W:
                x.line(X, Y, X+(14+30*q[2]), Y, 'ink', 1.7, .2) if i % 3 else x.circ(X, Y, 1.6+2*q[2], 'ink', .2)
        x.line(0, Y0, W, Y0, '#f3d9a8', 4)

    def motion(s, part, i, j, t, act):
        """Continuous movement of a finished part, on one clock for the whole film."""
        out = {}
        rate, shift = s.gear.get((part, i), (1. if i % 2 == 0 else -1., 0.))
        if act == 'spin':
            out['spin'] = shift+rate*t*1.5
        elif part.shape == 'gear':
            out['spin'] = shift
        if act == 'pump':
            out['pump'] = t*3.4+i*PI/2
        elif act == 'swing' and part.shape == 'blade':
            out['swing'] = .5*math.sin(t*1.7)
        elif act == 'flow':
            line = s.d['scenes'][j][1].lower()
            out['flow'] = (t, '#dfe7ea' if re.search(r'\b(?:steam|air|gas|wind|helium)\b', line) else
                           'cut' if re.search(r'\b(?:fuel|flame|exhaust|hot|fire|concrete)\b', line) else 'water')
        return out

    @staticmethod
    def role(part, act):
        """Only the first part of a step moves, except on a common hinge or between gears."""
        return act if not part.k or act == 'swing' or act == 'spin' and part.shape in ROUND else ''

    def acting(s, i, j):
        """The movement that a part performs in scene j, set by its own step or a later close-up."""
        act = s.steps[i][0]
        for k in s.shown(j):
            if s.steps[k][1] == i and s.steps[k][0] in MOVING:
                act = s.steps[k][0]
        return act

    def piece(s, x, v, part, i, t, act, j, q=1., whole=False, enter=None):
        """One copy of a part, q = how far its installation has come."""
        mx, my, mw, mh = part.copy(i)
        X, Y, w, h = v.X(mx), v.Y(my), mw*v.z, mh*v.z
        if X > W+60 or X+w < -60 or q <= 0:
            return
        kw = dict(z=v.z, t=t, neg=part.neg, whole=whole, **(s.motion(part, i, j, t, act) if not whole else {}))
        c = x.c
        head = s.parts[part.step][0]

        def go():
            if act != 'swing' or head.shape == 'blade' or whole:
                return draw(x, part.shape, part.mat, X, Y, w, h, **kw)
            # The first part of the step carries the hinge, and the rest of the step moves with it.
            m = head.copy(min(i, head.n-1))
            hanging = m[3] > m[2]
            px, py = v.X(m[0]+(m[2]/2 if hanging else 0)), v.Y(m[1]+(0 if hanging else m[3]/2))
            c.save()
            c.translate(px, py)
            c.rotate(-sway(t, hanging, i))
            c.translate(-px, -py)
            draw(x, part.shape, part.mat, X, Y, w, h, **kw)
            c.restore()
            if part is head:
                x.circ(px, py, cl(5*v.z, 6, 18), 'txt', 1, 'ink', 2)
        if q >= 1 or enter is None:
            return go()
        e = eo(q)
        if part.shape == 'arrow':       # a force grows from its tail
            if h > w:
                kw['neg'] = False
                return draw(x, 'arrow', part.mat, X, Y, w, max(8, h*e), **kw)
            return draw(x, 'arrow', part.mat, X+(w*(1-e) if part.neg else 0), Y, max(8, w*e), h, **kw)
        c.save()
        if enter == 'stack' and part.n == 1 and h > 30:
            rows = int(cl(h/(24*v.z), 3, 8))
            for r in range(rows):
                u = cl(q*rows*1.1-r)
                if u <= 0:
                    break
                drop = (1-eo(u))*190
                over = 60 if r == rows-1 else .6
                c.save()
                c.translate(0, -drop)
                c.rectangle(-60, Y+h-(r+1)*h/rows-over, W+120, h/rows+over)
                c.clip()
                go()
                c.restore()
        elif enter in ('lower', 'lift', 'stack'):
            rest = v.Y(GROUND)-Y-h
            far = max(210., min(620., Y+h-TOP-40)) if enter != 'stack' else 260.
            d = -(1-e)*far if enter != 'lift' or rest < 60 else (1-e)*min(rest, 560)
            c.translate(0, d)
            m = X+w/2
            if Y+d > TOP+40 and enter != 'stack':        # the crane rope and its hook
                x.line(m, -d-20, m, Y-26, 'txt', 4, .9*(1-q**6))
                x.poly([(m-13, Y-34), (m+13, Y-34), (m, Y-6)], 'steel', 1-q**6)
            go()
        elif enter == 'slide':
            left = X+w/2 < AX+40
            c.translate((1-e)*(-(X+w+40) if left else W-X+40), 0)
            go()
        elif enter in ('raise', 'trace', 'reveal') or enter in MOVING:
            c.save()
            c.rectangle(-60, Y+h-(h+40)*e, W+120, (h+40)*e+30)
            c.clip()
            go()
            c.restore()
            if enter == 'raise':
                y = Y+h-(h+40)*e
                x.line(max(LEFT, X-34), y, min(RIGHT, X+w+34), y, 'cut', 5, 1-q**8, dash=[16, 10])
        else:       # fit: ease into the joint, with a short ring when it seats
            k = 1+.55*(1-e)
            m = (X+w/2, Y+h/2)
            c.translate(*m)
            c.scale(k, k)
            c.translate(-m[0], -m[1])
            go()
            for p in outline(part.shape, X, Y, w, h, v.z, part.neg):
                x.poly(p, None, stroke='txt', w=cl(5*v.z, 5, 16), sa=win(q, .55, 1., .2))
        c.restore()

    def ghost(s, x, v, parts, a):
        """The rest of the plan as thin blueprint lines."""
        if a <= .01:
            return
        for p in parts:
            for i in range(p.n):
                mx, my, mw, mh = p.copy(i)
                for q in outline(p.shape, v.X(mx), v.Y(my), mw*v.z, mh*v.z, v.z, p.neg):
                    x.poly(q, None, stroke='glass', w=2, sa=a)

    def sides(s, x, v, parts, depth):
        """Side and top faces, so the raised camera shows a solid instead of a drawing."""
        d = depth*cl(46*v.z, 30, 90)
        vx, vy = d, -d*.72
        for p in parts:
            if p.mat == 'water' or p.shape == 'arrow':
                continue
            base = hx(MATERIAL[p.mat][0])
            low, high = mixc(base, hx('#0d1a26'), .5), mixc(base, hx('#fff4e2'), .4)
            for i in range(p.n-1, -1, -1):
                mx, my, mw, mh = p.copy(i)
                for q in outline(p.shape, v.X(mx), v.Y(my), mw*v.z, mh*v.z, v.z, p.neg):
                    area = sum(a[0]*b[1]-b[0]*a[1] for a, b in zip(q, q[1:]+q[:1]))
                    for a, b in zip(q, q[1:]+q[:1]):
                        nx, ny = (b[1]-a[1], a[0]-b[0]) if area > 0 else (a[1]-b[1], b[0]-a[0])
                        if nx*vx+ny*vy > 0:
                            col = mixc(low, high, cl(-ny/(math.hypot(nx, ny) or 1)))
                            x.poly([a, b, (b[0]+vx, b[1]+vy), (a[0]+vx, a[1]+vy)], col, 1, stroke=col, w=1)

    def arrows(s, x, v, part, act, q, t):
        """The direction of the action, next to the part that moves."""
        if part.shape == 'arrow':
            return
        i = min(part.n-1, int(q*part.n)) if q < 1 else part.n//2
        mx, my, mw, mh = part.copy(i)
        X, Y, w, h = v.X(mx), v.Y(my), mw*v.z, mh*v.z
        m = (X+w/2, Y+h/2)
        bob = 9*math.sin(t*5)
        if act in ('lift', 'raise', 'lower', 'stack') and q < 1:
            side = cl(X+w+52 if X+w+84 < RIGHT else X-52, LEFT+10, RIGHT-10)
            y = cl(m[1], 400, 1040)
            up = 66 if act in ('lift', 'raise') else -66
            x.arrow(side, y+up+bob, side, y-up+bob, 'good' if up > 0 else 'txt', 15, win(q, .02, 1., .12))
        elif act == 'slide' and q < 1:
            sgn = 80 if m[0] < AX+40 else -80
            y, x0 = cl(Y-44, 360, 1060), cl(m[0], 220, 800)
            x.arrow(x0-sgn+bob, y, x0+sgn+bob, y, 'txt', 15, win(q, .02, 1., .12))
        elif act == 'spin':
            r = min(w, h)/2+cl(16*v.z, 16, 34)
            ahead = s.gear.get((part, i), (1. if i % 2 == 0 else -1., 0))[0] > 0
            for a0 in (-2.5, .65):
                curl(x, *m, r, *((a0, a0+1.15) if ahead else (a0+1.15, a0)), 'txt', 9, ss(q)*(.75+.25*math.sin(t*3)))
        elif act == 'swing' and part.shape != 'blade':
            if h > w:
                u = 60*math.cos(t*2.1)
                y = cl(Y+h+46, 340, 1090)
                x.arrow(m[0]-u, y, m[0]+u, y, 'txt', 13, ss(q))
            else:
                curl(x, X, m[1], w*.86, 0, -.72 if i % 2 == 0 else .72, 'txt', 8, .8*ss(q))
        elif act == 'pump':
            up = 50 if math.sin(t*3.4+i*PI/2) < 0 else -50
            side = X+w+48 if X+w+80 < RIGHT else X-48
            x.arrow(side, Y+h*.42+up, side, Y+h*.42-up, 'good' if up > 0 else 'cut', 14, ss(q))
        elif act == 'flow' and part.shape == 'tube':
            for line in axis_paths(part.shape, X, Y, w, h):
                X1, Y1, a = along(line, 1.)
                u = (math.cos(a), math.sin(a))
                x.arrow(X1+u[0]*8, Y1+u[1]*8, X1+u[0]*(76+bob), Y1+u[1]*(76+bob), '#bfe0ff', 15, ss(q))
        elif act in ('flow', 'trace'):
            col = 'steel' if act == 'flow' and part.mat != 'steel' else 'good'
            for line in axis_paths(part.shape, X, Y, w, h, part.neg):
                chevrons(x, line, t, col, cl(9*v.z, 18, 30), ss(q))

    def tag(s, x, j):
        """Where the label of scene j goes: beside the drawing, never on top of the thing it names."""
        if j in s.tags:
            return s.tags[j]
        text = s.d['scenes'][j][0].strip()
        if text.isupper():
            text = text.capitalize()
        num = NUMBER.match(text)
        number, unit = None, ''
        scale = num and re.match(r'(million|billion)\b\s*(.*)$', num[2])
        if num and (num[2] or re.search(r'\d{2}', num[1])):
            number, unit = num[1].strip(), num[2].strip()
            if scale:
                number, unit = f'{number} {scale[1]}', scale[2]
            if unit.lower() in ('ft', 'feet', 'in', 'mi', 'miles', 'tons', 't', 'lb', 'lbs', 'mph', '%', '°f') and len(number) < 8:
                number, unit = f'{number} {unit}', ''
            size = min(128., 128*560/max(1, x.tw(number, 128, 'an')))
            tw, th = max(x.tw(number, size, 'an'), x.tw(unit, 46, 'b') if unit else 0), size*1.02+(56 if unit else 0)
        else:
            size = min(52., 52*560/max(1, x.tw(text, 52, 'b')))
            tw, th = x.tw(text, size, 'b'), size*1.15
        i, part = s.target(j)
        cam = s.cams[j][1]
        v = View(*[mix(u, w, .7) for u, w in zip(*s.cams[j])][:3])
        one = v.box(part.edges(part.n//2))
        seen = (cl(one[0], LEFT, RIGHT), cl(one[1], 320, 1130), cl(one[2], LEFT, RIGHT), cl(one[3], 320, 1130))
        m = ((seen[0]+seen[2])/2, (seen[1]+seen[3])/2)
        solids = []
        for k in s.shown(j):
            for p in s.parts[k]:
                weight = (.25 if p.shape in LINES+('truss', 'arch') else 1.)*(1-.75*cam[5])
                solids += [(*v.box(p.edges(q)), 2.6 if k == i else weight) for q in range(p.n)]
        best = None
        for X in range(LEFT+10, int(RIGHT-tw)+1, 30):
            for Y in range(320, int(1140-th), 35):
                cost = .03*abs(Y-430)
                for a in solids:
                    over = max(0, min(X+tw+26, a[2])-max(X-26, a[0]))*max(0, min(Y+th+22, a[3])-max(Y-22, a[1]))
                    cost += 420*a[4]*over/((tw+52)*(th+44))
                cost += .16*math.hypot(max(X-m[0], 0, m[0]-X-tw), max(Y-m[1], 0, m[1]-Y-th))
                if best is None or cost < best[0]:
                    best = (cost, X, Y)
        _, X, Y = best
        # The dot sits inside the part, on the side of the label.
        near = (cl(X+tw/2, seen[0], seen[2]), cl(Y+th/2, seen[1], seen[3]))
        dot = (mix(m[0], near[0], .62), mix(m[1], near[1], .62))
        if part.shape in LINES+('arch', 'dome', 'ring'):
            lines = axis_paths(part.shape, one[0], one[1], one[2]-one[0], one[3]-one[1], part.neg)
            if part.shape == 'ring':
                r = min(one[2]-one[0], one[3]-one[1])/2*.91
                lines = [ellipse((one[0]+one[2])/2, (one[1]+one[3])/2, r, r, 0, 2*PI, 40)]
            pts = [along(q, f/12)[:2] for q in lines for f in range(13)]
            pts = [p for p in pts if LEFT < p[0] < RIGHT and 320 < p[1] < 1130] or pts
            dot = min(pts, key=lambda p: math.hypot(p[0]-X-tw/2, p[1]-Y-th/2))
        s.tags[j] = (text, number, unit, size, X, Y, tw, th, ((dot[0]-AX)/v.z+v.cx, (dot[1]-AY)/v.z+v.cy))
        return s.tags[j]

    def label(s, x, v, j, t):
        a, b = s.k['times'][j:j+2]
        text, number, unit, size, X, Y, tw, th, m = s.tag(x, j)
        k = sg(t, a+.35, .7)*(1-sg(t, b-.22, .2))
        if s.lead <= j < s.last and s.parts[j-s.lead]:
            k *= ss(s.phase(j, t)*4-.6)         # name a part once it has arrived
        if k <= 0:
            return
        px, py = cl(v.X(m[0]), LEFT, RIGHT), cl(v.Y(m[1]), 300, 1150)
        col = 'cut' if '?' in s.d['scenes'][j][1] else 'txt'
        # Leader line: from the dot to the nearest side of the text.
        q = eo(k*1.5)
        if px < X:
            end = (X-16, Y+th*.5)
        elif px > X+tw:
            end = (X+tw+16, Y+th*.5)
        else:
            end = (cl(px, X+20, X+tw-20), Y+th+12 if py > Y else Y-12)
        if not (X-20 < px < X+tw+20 and Y-20 < py < Y+th+20):
            for ink, w, al in (('ink', 7, .4), ('txt', 3, .9)):
                x.line(px, py, mix(px, end[0], q), mix(py, end[1], q), ink, w, al*k)
        x.circ(px, py, 9*q, col, k, 'ink', 2)
        x.circ(px, py, 26+10*math.sin(t*5), None, .7*k, stroke=col, w=4)
        w = sg(k, .3, .6)
        if number:
            shown = number
            plain = re.sub(r'\D', '', number)
            year = len(plain) == 4 and ',' not in number and 1500 < int(plain) < 2100
            if plain and '.' not in number and not year:
                n = int(int(plain)*eo(max(0, t-a-.35)/1.1))
                shown = re.sub(r'\d[\d,]*', f'{n:,}', number, count=1)
            x.text(shown, X, Y+size*.86, size, 'txt', w, 'l', 'an', sh=.7)
            if unit:
                x.text(unit, X+3, Y+size*.86+54, 46, 'txt', w, 'l', 'b', sh=1)
        else:
            x.text(text, X, Y+size*.86, size, 'txt', w, 'l', 'b', sh=1)

    def person(s, x, v, a):
        """A worker at true scale, only when the episode knows the real size."""
        if not s.feet or a <= 0:
            return
        h = 5.9*s.feet*v.z
        gap = max(26, h*.55)
        left, right, Y = v.X(s.all[0])-gap, v.X(s.all[2])+gap, v.Y(GROUND)
        X = right if right < RIGHT-10 else left if left > LEFT+10 else None
        if 17 <= h <= 420 and X is not None and 300 < Y < 1175:
            E.human(x, X, Y, h, a=a)

    def dimension(s, x, v, k):
        feet, way = s.d['size']
        b = v.box(s.all)
        text = f'{feet:,} ft'
        if way == 'wide':
            Y = max(330, b[1]-52)
            x.dim(b[0], Y, b[2], Y, '', k, size=64)
            x.text(text, (b[0]+b[2])/2, Y-22, 64, 'txt', sg(k, .5, .5), 'c', 'an', sh=1)
        elif b[2]+66+x.tw(text, 64, 'an') < RIGHT:
            x.dim(b[2]+44, b[3], b[2]+44, b[1], '', k, size=64)
            x.text(text, b[2]+66, (b[1]+b[3])/2, 64, 'txt', sg(k, .5, .5), 'l', 'an', sh=1)
        else:
            X = max(LEFT+20, b[0]-44)
            x.dim(X, b[3], X, b[1], '', k, size=64)
            x.text(text, X+20, (b[1]+b[3])/2, 64, 'txt', sg(k, .5, .5), 'l', 'an', sh=1)

    def whole(s, x, v, t, j):
        """The finished structure. A cutting line opens it in the first scene and closes it in the last."""
        a, b = s.k['times'][j:j+2]
        c = x.c
        cut = 1.
        if j == 0:
            cut = ss((t-a-.45)/min(2.2, .75*(b-a)))
        elif j >= s.last:
            cut = 1-ss((t-a-.3)/max(.5, b-a-1.))
        line = mix(v.Y(s.all[1])-24, v.Y(s.all[3])+16, cut)
        for outside, y0, y1 in ((True, line, H), (False, -20, line)):
            if y1 <= y0 or outside and cut >= 1 or not outside and cut <= 0:
                continue
            c.save()
            c.rectangle(-20, y0, W+40, y1-y0)
            c.clip()
            for row, group in enumerate(s.parts):
                for p in group:
                    for i in range(p.n if p in s.solid else 0):
                        s.piece(x, v, p, i, t, s.role(p, s.acting(row, j)), j, whole=outside)
            c.restore()
        if 0 < cut < 1:
            x.line(LEFT-10, line, RIGHT+10, line, 'cut', 6)
            x.line(LEFT-60, line, RIGHT+60, line, 'cut', 2, .5)

    def opening(s, x, v, p, n, t, j, u, motion, new):
        """Uncut outside first, then the cutting line runs down one part."""
        c = x.c
        e = ss(cl((u-.18)/.7)) if new else ss(u)
        b = v.box(p.edges(n))
        line = mix(b[1]-20, b[3]+20, e)
        if e < 1:
            c.save()
            c.rectangle(-20, line, W+40, H)
            c.clip()
            s.piece(x, v, p, n, t, '', j, cl(u*5) if new else 1, True, 'fit')
            c.restore()
        if e > 0:
            c.save()
            c.rectangle(-20, -20, W+40, line+20)
            c.clip()
            s.piece(x, v, p, n, t, motion, j)
            c.restore()
        if 0 < e < 1:
            x.line(max(20, b[0]-40), line, min(W-20, b[2]+40), line, 'cut', 6)

    def frame(s, x, t, j):
        v = View(*s.state(j, t)[:3])
        blue, depth, dim = s.state(j, t)[3:]
        c = x.c
        s.background(x, v, t, blue)
        if not s.lead <= j < s.last:
            s.whole(x, v, t, j)
            if s.view == 'water':
                s.water(x, v, t, 1-blue)
            s.person(x, v, 1)
            return
        target, part = s.target(j)
        now = j-s.lead
        act = s.steps[now][0]
        new = bool(s.parts[now])
        u = s.phase(j, t)
        old = [i for i in range(now+1) if s.parts[i] and i != target]
        fresh = sg(t, s.k['times'][j], .5) if j == s.lead else 1.
        if fresh < 1:       # the finished structure gives way to the first step
            c.push_group()
            s.whole(x, v, t, 1)
            c.pop_group_to_source()
            c.paint_with_alpha(1-fresh)
        s.ghost(x, v, [p for p in s.solid if p.step > now], .17*(1-dim)*fresh)
        if depth > .01:
            s.sides(x, v, [p for i in old for p in s.parts[i]] + (s.parts[target] if not new or u >= 1 else []), depth)
        if old:
            if dim > .02:
                c.push_group()
            for i in old:
                for p in s.parts[i]:
                    if p.shape == 'arrow' and dim > .5:
                        continue
                    for n in range(p.n):
                        s.piece(x, v, p, n, t, s.role(p, s.acting(i, j)), j)
            if dim > .02:
                c.pop_group_to_source()
                c.paint_with_alpha(1-dim)
        motion = s.acting(target, j)
        crowd = len(s.parts[target])
        for p in s.parts[target]:
            for n in range(p.n):
                late = (.42*n/p.n if p.n > 1 else 0)+.16*p.k/crowd
                q = cl((u-late)/(1-.42*(p.n > 1)-.16*(crowd > 1))) if new else 1.
                if act == 'reveal' and not p.k:
                    s.opening(x, v, p, n, t, j, u, motion, new)
                else:
                    s.piece(x, v, p, n, t, s.role(p, motion), j, q,
                            enter=(act if not p.k or act == 'swing' else 'fit') if new else None)
        if s.view == 'water':
            s.water(x, v, t, 1-blue)
        if act in ('reveal', 'fit') and part.shape != 'arrow':        # a slow pulse on the part that matters
            glow = (.35+.35*math.sin(t*4))*ss(cl(u*2-1))
            for n in range(part.n):
                m = part.copy(n)
                for q in outline(part.shape, v.X(m[0]), v.Y(m[1]), m[2]*v.z, m[3]*v.z, v.z, part.neg):
                    x.poly(q, None, stroke='txt', w=4, sa=glow)
        s.arrows(x, v, part, act, u, t)
        s.person(x, v, 1-dim)

    def water(s, x, v, t, a):
        """The water in front of the section, with a moving surface."""
        if a <= .02:
            return
        Y, bed = v.Y(SURFACE), v.Y(GROUND)
        top = [(i*36, Y+4*math.sin(i*.7+t*2.1)+2*math.sin(i*1.9-t*3)) for i in range(32)]
        x.poly(top+[(W+40, bed), (0, bed)], 'water', .24*a)
        x.poly(top, None, stroke='#cfe8ff', w=4, close=False, sa=.9*a)

    def overlay(s, x, t, j):
        v = View(*s.state(j, t)[:3])
        if j == 1 and s.d.get('size'):
            s.dimension(x, v, sg(t, s.k['times'][j]+.2, 1.1))
            same = NUMBER.match(s.d['scenes'][j][0])
            if same and re.sub(r'\D', '', same[1]) == str(s.d['size'][0]):
                return
        if 0 < j < s.last:
            s.label(x, v, j, t)


def sway(t, hanging, i=0):
    """A pendulum swings both ways. A gate or a deck opens and closes."""
    return .16*math.sin(t*2.1) if hanging else .34*(1-math.cos(t*1.7))*(1 if i % 2 == 0 else -1)


# ---------- type and paper ----------
def blueprint(x):
    """Dark drawing paper with the film's grid."""
    c = x.c
    E.paint(x, E.sky('flat', 1500))
    x.col('glass', .10)
    c.set_line_width(1)
    for i in range(0, W, 60):
        c.move_to(i+.5, 0)
        c.line_to(i+.5, H)
    for i in range(0, H, 60):
        c.move_to(0, i+.5)
        c.line_to(W, i+.5)
    c.stroke()


def shade(x):
    """Calm band under the captions, light band behind the title. The ground stays visible below."""
    c = x.c
    for y0, y1, stops in ((1110, H, ((0, 0), (.13, .84), (.42, .80), (.62, .50), (1, .74))), (0, 330, ((0, .78), (1, 0)))):
        g = C.LinearGradient(0, y0, 0, y1)
        for o, a in stops:
            g.add_color_stop_rgba(o, *hx('#0d1a26'), a)
        c.set_source(g)
        c.rectangle(0, y0, W, y1-y0)
        c.fill()


@lru_cache(8)
def hook_lines(text, mx=840, top=196.):
    """One to three lines of the hook, as large as the safe width allows."""
    x = Cx(E.surf(8, 8))
    words = text.upper().split()
    best = None
    for cuts in range(1, min(3, len(words))+1):
        spots = range(1, len(words))
        for marks in ([()] if cuts == 1 else [(i,) for i in spots] if cuts == 2 else
                      [(i, k) for i in spots for k in spots if k > i]):
            edge = (0, *marks, len(words))
            rows = [' '.join(words[p:q]) for p, q in zip(edge, edge[1:])]
            size = min(top, *(100*mx/x.tw(r, 100, 'an') for r in rows))
            score = size*(1-.12*abs(cuts-2))      # two lines read fastest and fill the top
            if best is None or score > best[0]:
                best = (score, size, rows)
    return best[1:]


def hook(x, t, text, end=2.35):
    """Two seconds of a huge title, readable from the first frame."""
    a = 1-sg(t, end-.3, .3)
    if a <= 0:
        return
    size, rows = hook_lines(text)
    k = eo(t/.28)
    c = x.c
    x.rect(0, 0, W, H, 'ink', .30*a)
    x.rect(LEFT-6, 205, 14, (size*1.06*len(rows)+10)*mix(.7, 1, k), 'cut', a)
    c.save()
    c.translate(LEFT+30, 205)
    c.scale(1+.05*(1-k), 1+.05*(1-k))
    for i, row in enumerate(rows):
        x.text(row, 0, size*(.90+1.06*i), size, 'cut' if 0 < i == len(rows)-1 else 'txt', a, 'l', 'an', sh=.8)
    c.restore()


def heading(x, t, text, start=2.2):
    """Small running title in the corner, as in the chapters of the film."""
    k = sg(t, start, .4)
    if k <= 0:
        return
    size = min(50., 50*800/max(1, x.tw(text.upper(), 50, 'an')))
    x.rect(LEFT, 193, 8, size*1.12*k, 'cut')
    x.text(text.upper(), LEFT+24, 193+size*.98, size, 'txt', k, 'l', 'an', sh=.8)


@lru_cache(512)
def caption_lines(words, limit=800):
    """Font size, word widths, and one or two balanced lines."""
    x = Cx(E.surf(8, 8))
    size = 68
    while size > 40:
        gap = size*.25
        wd = [x.tw(w, size, 'b') for w in words]

        def total(a, b):
            return sum(wd[a:b])+gap*(b-a-1)
        if total(0, len(words)) <= limit:
            return size, gap, wd, ((0, len(words)),)
        cuts = [(max(total(0, i), total(i, len(words))), i) for i in range(1, len(words))]
        if cuts and min(cuts)[0] <= limit:
            i = min(cuts)[1]
            return size, gap, wd, ((0, i), (i, len(words)))
        size -= 2
    raise ValueError('Caption too wide')


def caption(x, t, clock, j):
    """Spoken words in one or two lines, the current word in yellow. Returns the box it covers."""
    lo, hi = clock['idx'][j:j+2]
    if hi <= lo or t > clock['starts'][-1]+.4:
        return None
    k = max(lo, min(hi-1, bisect.bisect_right(clock['starts'], t+.03)-1))-lo
    shown = digits(tuple(clock['words'][lo:hi]))
    at = next(i for i, (_, a, b) in enumerate(shown) if a <= k < b)
    a, b = next((a, b) for a, b in phrases(tuple(w for w, _, _ in shown)) if a <= at < b)
    row = tuple(w for w, _, _ in shown[a:b])
    size, gap, wd, lines = caption_lines(row)
    total = [sum(wd[p:q])+gap*(q-p-1) for p, q in lines]
    w, h = max(total)+64, len(lines)*size*1.2+34
    X0, Y0 = AX-w/2, 1318-h/2
    x.rect(X0, Y0, w, h, '#08111a', .78, r=16)
    for i, ((p, q), n) in enumerate(zip(lines, total)):
        X = AX-n/2
        for m in range(p, q):
            x.text(row[m], X, Y0+17+size*(.90+1.2*i), size, 'steel' if m+a == at else '#ffffff', 1, 'l', 'b')
            X += wd[m]+gap
    return X0, Y0, X0+w, Y0+h


def special(name):
    """Drawing code of a hand-directed episode, kept next to its data."""
    if not re.fullmatch('[a-z_]+', name):
        raise ValueError('Unknown episode')
    spec = importlib.util.spec_from_file_location('special_'+name, ROOT/'specials'/name/'draw.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.Film


class Movie:
    def __init__(s, d, clock):
        s.d, s.k = d, clock
        s.film = (special(d['model']) if d['section'] == 'cutaway' else Model)(d, clock)
        s.surf = E.surf()
        s.x = Cx(s.surf)

    def frame(s, t, overlay=True):
        """Cairo surface of the moment t. The next call draws on the same surface."""
        times, x = s.k['times'], s.x
        j = max(0, min(len(times)-2, bisect.bisect_right(times, t)-1))
        x.c.save()
        s.film.frame(x, t, j)
        x.c.restore()
        x.c.new_path()
        shade(x)
        if overlay:
            s.film.overlay(x, t, j)
            hook(x, t, s.d['scenes'][0][0])
            heading(x, t, structure(s.d['theme']))
            caption(x, t, s.k, j)
        s.surf.flush()
        return s.surf

    def pixels(s, t, overlay=True):
        return np.frombuffer(s.frame(t, overlay).get_data(), np.uint8).reshape(H, W, 4)


def sheet(movie, out, moments=3, cols=9, scale=.3):
    from PIL import Image
    times = movie.k['times']
    shots = [a+(b-a)*(i+.5)/moments for a, b in zip(times, times[1:]) for i in range(moments)]
    w, h = round(W*scale), round(H*scale)
    page = Image.new('RGB', (w*cols, h*math.ceil(len(shots)/cols)))
    for i, t in enumerate(shots):
        im = Image.fromarray(movie.pixels(t)[:, :, 2::-1]).resize((w, h), Image.LANCZOS)
        page.paste(im, (w*(i % cols), h*(i//cols)))
    page.save(out, quality=88)


if __name__ == '__main__':
    movie = Movie(json.loads(Path('episode.json').read_text()), json.loads(Path('clock.json').read_text()))
    if sys.argv[1] == 'sheet':
        sheet(movie, sys.argv[2], int((sys.argv[3:] or [3])[0]))
    else:
        for n in range(int(sys.argv[1]), int(sys.argv[2])):
            sys.stdout.buffer.write(movie.frame(n/FPS).get_data())
