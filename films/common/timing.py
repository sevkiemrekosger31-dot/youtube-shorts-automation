"""Turn recorded chapters (or a silent draft) into the frame timeline that the scenes read."""
import json, re
import numpy as np
import soundfile as sf
import voice

R = 48000
FPS = 30


def split(text):
    """Caption chunks: whole sentences where they fit, balanced halves where they do not."""
    parts = [p for p in re.split(r'(?<=[.?!;:])\s+', text) if p]
    out = []
    for p in parts:
        if out and len(out[-1]) + len(p) < 64:
            out[-1] += ' ' + p
        else:
            out.append(p)
    done = []
    for p in out:
        while len(p) > 88:
            cuts = [i.end() for i in re.finditer(r'(?<!\d),\s', p) if 24 < i.end() < len(p) - 20] or [i.end() for i in re.finditer(r'\s', p)]
            k = min(cuts, key=lambda q: abs(q - len(p) / 2))
            done.append(p[:k].strip()); p = p[k:]
        done.append(p.strip())
    return done


def draft(lines):
    """Silent stand-in at a natural pace, for drawing work before the paid recording."""
    t, words = .05, []
    for l in lines:
        for w in voice.spoken(l).split():
            d = .10 + .040 * len(w); words.append([round(t, 3), round(t + d, 3), w]); t += d + .03
            if w[-1] in '.?!': t += .32
            elif w[-1] in ',:;': t += .16
    x = np.zeros(int((t + .2) * R), 'f4')
    return x, words


def build(script, folder, out, drafted=False):
    scenes, takes, off = [], [], 0.
    first = script[0][0]
    for sid, title, lines in script:
        x, words = draft(lines) if drafted else voice.load(folder, sid, R)
        want, ws, we = voice.place(voice.chapter_text(lines), words)
        n = [len(voice.tokens(voice.spoken(l))) for l in lines]; edge = np.r_[0, np.cumsum(n)]
        spans = [(ws[a], we[b - 1]) for a, b in zip(edge, edge[1:])]
        env = np.sqrt(np.convolve(x ** 2, np.ones(480) / 480, 'same'))
        cut = [max(0., spans[0][0] - .12)]
        for (a0, a1), (b0, b1) in zip(spans, spans[1:]):
            i, j = int(max(a0, min(a1, b0) - .03) * R), int(max(b0, a1) * R) + 1
            cut.append((i + int(env[i:j].argmin())) / R if j - i > 8 else b0)
        cut.append(min(len(x) / R, spans[-1][1] + .35))
        t = .9 if sid == first else .7 if title is None else 1.7
        q, caps = [], []
        for i, l in enumerate(lines):
            piece = x[int(cut[i] * R):int(cut[i + 1] * R)].copy(); f = min(240, len(piece) // 2)
            if f: piece[:f] *= np.linspace(0, 1, f); piece[-f:] *= np.linspace(1, 0, f)
            shift = t - spans[i][0]; takes.append((off + shift + cut[i], piece))
            a, b = spans[i]; q.append([round(t, 3), round(t + b - a, 3)])
            # caption times from the spoken words, also where the caption shows digits
            lo, hi = edge[i], edge[i + 1]
            inside = [[ws[k] + shift, we[k] + shift, want[k]] for k in range(lo, hi)]
            chunks = split(l[0]); sizes = [len(voice.tokens(c)) for c in chunks]
            try:
                _, cs, ce = voice.place(l[0], inside)
            except RuntimeError:
                m = sum(sizes); cs = np.linspace(t, t + b - a, m + 1)[:-1]
            k = 0; st = []
            for s in sizes: st.append(float(cs[min(k, len(cs) - 1)])); k += s
            st[0] = t
            for c, u, v in zip(chunks, st, st[1:] + [t + b - a + .22]): caps.append([round(u, 3), round(v, 3), c])
            natural = (spans[i + 1][0] - b) if i + 1 < len(lines) else 0.
            t += (b - a) + max(l[2], min(natural, l[2] + .35))
        frames = int(np.ceil(t * FPS))
        scenes.append(dict(id=sid, title=title, off=round(off, 4), n=frames, q=q, caps=caps)); off += frames / FPS
    json.dump(dict(total=off, scenes=scenes), open(f'{out}/timeline.json', 'w'), ensure_ascii=False, indent=1)
    N = np.zeros(int((off + 1) * R), 'f4')
    for t, p in takes:
        i = max(0, int(t * R)); p = p[:len(N) - i]; N[i:i + len(p)] += p
    sf.write(f'{out}/out/narration.wav', N, R)
    print(f'{off / 60:.2f} min', [(s['id'], round(s['n'] / FPS, 1)) for s in scenes], flush=True)
