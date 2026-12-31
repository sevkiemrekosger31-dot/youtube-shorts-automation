"""The cover: from the air, a white road runs out over a turquoise sea and dives. Drawn from scratch, nothing from the film."""
import cv2
import numpy as np
from eng import C, Cx, H, W, hx, mix, ss

F, HIGH, HOR = 1500., 100., -330.          # lens, height above the sea, horizon above the picture: we look down


def px(x, z, y=0.):
    return W * .37 + F * x / z, HOR + F * (HIGH - y) / z


def road(z):
    """The middle of the road, x for every distance z. It swings in from the left and straightens before the island."""
    return -26 * ss((150 - z) / 95) - 8 + z * .03


def noise(seed, w, h):
    r, out = np.random.default_rng(seed), 0
    for k in range(5):
        out = out + cv2.resize(r.random((max(2, h * 2 ** k), max(2, w * 2 ** k))).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) / 1.7 ** k
    return (out - out.min()) / (out.max() - out.min())


def sea():
    y = np.linspace(0, 1, H)[:, None, None]
    near, mid, far = (np.array(hx(c)) for c in ('#19c8c4', '#0fa6b4', '#0a7f9c'))
    a = np.where(y < .45, far + (mid - far) * y / .45, mid + (near - mid) * (y - .45) / .55) * np.ones((H, W, 1))
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    z = F * HIGH / (yy - HOR)
    u, v = (xx - W * .37) * z / F, z
    n = noise(4, 60, 34)
    ripple = np.sin(u * 2.2 + n * 9 + v * .8) * np.sin(v * 1.9 - n * 12) * np.clip(1.3 - z / 190, .15, 1)
    sand = noise(9, 7, 4)
    a += ((sand - .5) * .14)[..., None] * np.array([.6, 1, .9]) + (ripple * .028)[..., None]
    x0, y0 = px(road(150), 150)
    d = np.hypot((xx - x0) / 430, (yy - y0) / 190)
    a += (np.clip(1 - d, 0, 1) ** 1.3 * .32)[..., None] * np.array([.75, 1, .8])             # shallow water round the island
    glint = np.clip(noise(21, 150, 90) - .73, 0, 1) * 2.2 * np.clip(1.5 - yy / H * 1.1, .2, 1)
    return np.clip(a + glint[..., None] * .5, 0, 1)


def strip(x, zs, w, y=0., dx=0.):
    left = [px(road(z) + dx - w / 2, z, y) for z in zs]
    return left + [px(road(z) + dx + w / 2, z, y) for z in reversed(zs)]


def draw(path):
    base = (sea() * 255).astype(np.uint8)
    deep = np.zeros((H, W, 3), np.uint8)
    buf = np.zeros((H, W, 4), np.uint8)
    s = C.ImageSurface.create_for_data(memoryview(buf.reshape(-1)), C.FORMAT_ARGB32, W, H, W * 4)
    x = Cx(s)

    def lay(blur=0., alpha=1.):
        nonlocal base
        s.flush()
        b = buf.astype(np.float32)
        if blur:
            b = cv2.GaussianBlur(b, (0, 0), blur)
        k = b[..., 3:] / 255 * alpha
        base = np.clip(base * (1 - k) + b[..., 2::-1] * alpha, 0, 255).astype(np.uint8)
        buf[:] = 0
        s.mark_dirty()

    far = list(np.linspace(150, 330, 40))
    # under water: the dark tube of the tunnel, its lit openings, softer and softer with depth
    x.poly(strip(0, far, 13), '#043f52', .85); lay(7, .9)
    x.poly(strip(0, far, 8.6), '#0a5b6c', 1.); lay(3, .8)
    for z in np.geomspace(156, 300, 17):
        a, b = px(road(z) - 1.6, z), px(road(z) + 1.6, z)
        x.line(*a, *b, '#ffd76a', max(2., 900 / z), .95 - (z - 156) / 220)
    lay(2.2, .95)
    # shadow of the bridge on the water
    near = list(np.linspace(38, 143, 80))
    x.poly(strip(0, near, 7.4, dx=5.5), '#04566a', .75); lay(5)
    # island: breakwater, rock, lawn
    x0 = road(152)
    ring = lambda rx, rz, y=0.: [px(x0 + rx * np.cos(t), 152 + rz * np.sin(t), y) for t in np.linspace(0, 2 * np.pi, 90)]
    x.poly(ring(27, 21), '#ffffff', .75); lay(4)
    x.poly(ring(24, 18), '#c9b48c'); x.poly(ring(23, 17, 1.2), '#8d8f86'); x.poly(ring(21, 15.2, 2), '#e9e2cd'); x.poly(ring(19, 13.4, 2.1), '#7fae62')
    r = np.random.default_rng(3)
    for t in np.linspace(0, 2 * np.pi, 150):
        q = px(x0 + (23.4 + r.normal() * .5) * np.cos(t), 152 + (17.4 + r.normal() * .4) * np.sin(t), .8)
        x.circ(*q, 3 + r.random() * 4, ['#b3b1a4', '#6f736d', '#d4d0c0'][r.integers(3)])
    for _ in range(46):
        t, k = r.random() * 6.28, .45 + .5 * r.random() ** .5
        bx, bz = x0 + 18 * k * np.cos(t), 152 + 12.4 * k * np.sin(t)
        if abs(bx - road(bz)) > 6.5:
            q = px(bx, bz, 3)
            x.circ(q[0] + 3, q[1] + 4, 9, '#3f6b37', .5); x.circ(*q, 8, '#4f8a45'); x.circ(q[0] - 2, q[1] - 2, 4, '#8fc26b')
    # piers and the road itself
    for z in np.geomspace(41, 128, 13)[::-1]:
        for dx in (-1.6, 1.6):
            a, b = px(road(z) + dx, z, 0), px(road(z) + dx, z, 7)
            x.line(*b, *a, '#b9c6c8', 190 / z * 1.6)
    whole = list(np.linspace(38, 163, 110))
    lift = lambda z: 7.4 - 5.2 * ss((z - 120) / 22) - 3.4 * ss((z - 145) / 16)          # down onto the island, then into the ground
    band = lambda w, zs, dx=0., dy=0.: [px(road(z) + dx - w / 2, z, lift(z) + dy) for z in zs] + [px(road(z) + dx + w / 2, z, lift(z) + dy) for z in reversed(zs)]
    x.poly(band(7.6, whole, dy=-1.1), '#8fa3a6'); x.poly(band(7.6, whole), '#ffffff'); x.poly(band(6.4, whole), '#e4e8e6')
    x.poly(band(2.75, whole, -1.7), '#5a656b'); x.poly(band(2.75, whole, 1.7), '#5a656b')
    for dx in (-1.7, 1.7):
        for z0 in np.geomspace(39, 158, 60):
            x.poly(band(.13, [z0, z0 * 1.009], dx), '#ffffff')
    # the mouth of the tunnel
    m = 163
    x.poly([px(road(m) - 5.2, m, 1.), px(road(m) - 5.2, m, 5.4), px(road(m) + 5.2, m, 5.4), px(road(m) + 5.2, m, 1.)], '#f4efe2')
    for dx in (-2.1, 2.1):
        x.poly([px(road(m) + dx - 1.7, m, .2), px(road(m) + dx - 1.7, m, 4.), px(road(m) + dx + 1.7, m, 4.), px(road(m) + dx + 1.7, m, .2)], '#071a22')
    # cars
    for z, dx, colour in ((46, -1.9, '#ff5a3c'), (57, 1.6, '#ffffff'), (66, -1.6, '#ffcf3c'), (84, 1.8, '#ff5a3c'), (101, -1.7, '#ffffff'), (118, 1.6, '#2b6cff')):
        x.poly(band(1.35, [z, z * 1.045], dx, .5), '#16323a', .5); x.poly(band(1.25, [z * 1.003, z * 1.042], dx, 1.2), colour); x.poly(band(.95, [z * 1.012, z * 1.028], dx, 1.6), '#16323a')
    lay()
    # a container ship sails right over the hidden road
    cx, cz = road(222) + 8, 222
    for w, k in ((7, .35), (3.4, .6)):
        x.poly([px(cx + 22, cz + .6), px(cx + 95, cz + w), px(cx + 95, cz - w), px(cx + 22, cz - .6)], '#e9fbfa', k)
        lay(5)
    hull = lambda x1, x2, y1, y2, c, z=cz: x.poly([px(x1, z, y1), px(x1, z, y2), px(x2, z, y2), px(x2, z, y1)], c)
    x.poly([px(cx - 30, cz, 5), px(cx + 25, cz, 5), px(cx + 25, cz, 0), px(cx - 24, cz, 0)], '#a8261d'); x.poly([px(cx - 30, cz, 8), px(cx + 25, cz, 8), px(cx + 25, cz, 3), px(cx - 27, cz, 3)], '#17313c')
    for i in range(11):
        for j in range(3 if i % 4 else 2):
            hull(cx - 23 + i * 3.7, cx - 19.6 + i * 3.7, 8 + j * 3, 10.8 + j * 3, ['#ff7a3c', '#ffd23c', '#e8f0ef', '#2aa7c9', '#d8432f'][(i * 2 + j * 3) % 5])
    hull(cx + 18.5, cx + 23, 8, 21, '#ffffff'); hull(cx + 18.5, cx + 23, 17.5, 19, '#17313c')
    lay()

    # three words: the last one is already sinking
    def word(t, X, Y, size, colour='#ffffff'):
        x.font(size, 'an'); x.c.move_to(X, Y); x.c.text_path(t); x.col('#043b4c', .92); x.c.set_line_width(size * .11); x.c.stroke_preserve(); x.col(colour); x.c.fill()
    word('IT GOES', 1040, 610, 262); lay()
    word('DOWN', 1040, 950, 346)
    s.flush()
    y = np.arange(H, dtype=np.float32)[:, None, None]
    wave = 838 + 10 * np.sin(np.arange(W, dtype=np.float32) / 46)[None, :, None] + 5 * np.sin(np.arange(W, dtype=np.float32) / 17)[None, :, None]
    wet = np.clip((y - wave) / 4, 0, 1)
    b = buf.astype(np.float32)
    keep = b[..., 3:] / 255 * (1 - wet * .52)
    out = base * (1 - keep) + b[..., 2::-1] * (1 - wet * .52)
    foam = np.clip(1 - np.abs(y - wave) / 5, 0, 1) * (b[..., 3:] / 255)
    out = out * (1 - foam) + 255 * foam
    cv2.imwrite(path, np.clip(out[..., ::-1], 0, 255).astype(np.uint8), [cv2.IMWRITE_JPEG_QUALITY, 93])


draw('cover.jpg')
