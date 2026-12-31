"""One command line for every long film.

  python films/common/film.py <film> draft            silent timeline for drawing work (free)
  python films/common/film.py <film> voice            record missing chapters (paid, cached)
  python films/common/film.py <film> time             timeline from the recording
  python films/common/film.py <film> still S out t..  contact sheet of scene S at given seconds
  python films/common/film.py <film> sheet            one frame every few seconds of the whole film
  python films/common/film.py <film> render [S..]     draw scenes to video
  python films/common/film.py <film> mix | cover | pack | check | all
"""
import importlib, json, os, re, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
SLUG = sys.argv[1]
FILM = ROOT / SLUG
B = Path(os.environ.get('FILM_BUILD_ROOT') or ROOT.parent / 'build') / SLUG
for d in ('out', 'frames', 'sim', 'voice'): (B / d).mkdir(parents=True, exist_ok=True)
os.environ['FILM_BUILD'] = str(B)
conf = B / 'fonts.conf'
conf.write_text(f'<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig><dir>{ROOT / "fonts"}</dir><cachedir>{B / "fc"}</cachedir></fontconfig>')
os.environ['FONTCONFIG_FILE'] = str(conf)
sys.path[:0] = [str(FILM), str(HERE)]
os.environ['PYTHONPATH'] = os.pathsep.join([str(FILM), str(HERE), os.environ.get('PYTHONPATH', '')])
from meta import META


def script(): return importlib.import_module('script').S
def timeline(): return json.loads((B / 'timeline.json').read_text())


class Studio:
    def __init__(s):
        import numpy, cv2
        s.np, s.cv2 = numpy, cv2
        s.e = importlib.import_module(META['engine']); s.mods = [importlib.import_module(m) for m in META['scenes']]
        s.T = {v['id']: v for v in timeline()['scenes']}; ids = list(s.T); s.first, s.last = ids[0], ids[-1]
    def fn(s, i): return next(getattr(m, i) for m in s.mods if hasattr(m, i))
    def frame(s, sid, f, surf=None, x=None):
        e = s.e; S = s.T[sid]; t = f / e.FPS; surf = surf or e.surf(); x = x or e.Cx(surf)
        x.c.save(); s.fn(sid)(x, t, S['q'], S['n'] / e.FPS); x.c.restore(); x.c.new_path(); e.title(x, t - .15, S['title']); e.subtitle(x, t, S['caps'])
        D = S['n'] / e.FPS
        k = max(1 - t / (.8 if sid == s.first else .35), 1 - (D - t) / (1.2 if sid == s.last else .3), 0)
        if k > 0: x.rect(0, 0, e.W, e.H, '#08111a', e.cl(k))
        return surf
    def pixels(s, surf):
        surf.flush(); return s.np.frombuffer(surf.get_data(), s.np.uint8).reshape(s.e.H, s.e.W, 4)
    def sheet(s, shots, out, cols=2, scale=.5):
        im = []
        for sid, t in shots:
            a = s.pixels(s.frame(sid, int(t * s.e.FPS)))[:, :, :3]
            im.append(s.cv2.resize(a, None, fx=scale, fy=scale, interpolation=s.cv2.INTER_AREA))
        z = s.np.zeros_like(im[0]); rows = [s.np.hstack((im[i:i + cols] + [z] * cols)[:cols]) for i in range(0, len(im), cols)]
        s.cv2.imwrite(str(out), s.np.vstack(rows), [s.cv2.IMWRITE_JPEG_QUALITY, 88])
    def render(s, sid):
        e = s.e; S = s.T[sid]; out = B / 'out' / f'{sid}.mp4'; tmp = B / 'out' / f'{sid}.tmp.mp4'; surf = e.surf(); x = e.Cx(surf); t0 = time.time()
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{e.W}x{e.H}', '-r', str(e.FPS), '-i', '-',
            '-vf', 'scale=out_color_matrix=bt709:out_range=tv,format=yuv420p', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '18', '-g', '60', '-threads', '1',
            '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-video_track_timescale', '30000', str(tmp)], stdin=subprocess.PIPE)
        for f in range(S['n']):
            s.frame(sid, f, surf, x); p.stdin.write(s.cv2.cvtColor(s.pixels(surf), s.cv2.COLOR_BGRA2RGB).data)
        p.stdin.close()
        if p.wait(): raise RuntimeError('encoder failed ' + sid)
        tmp.rename(out); print(sid, S['n'], round(time.time() - t0, 1), flush=True)


def simulate():
    if (FILM / 'sim.py').exists() and not (B / 'sim' / 'ready').exists():
        subprocess.run(['gcc', '-O3', '-march=native', '-o', str(B / 'sim' / 'lbm'), str(HERE / 'lbm.c'), '-lm'], check=True, stderr=subprocess.DEVNULL)
        subprocess.run([sys.executable, str(FILM / 'sim.py')], check=True, cwd=B); (B / 'sim' / 'ready').touch()


def render(ids):
    simulate(); todo = ids or [s['id'] for s in timeline()['scenes']]
    size = {s['id']: s['n'] for s in timeline()['scenes']}; todo = sorted(todo, key=lambda i: -size[i])
    workers = int(os.environ.get('WORKERS') or os.cpu_count() or 2); run = []
    while todo or run:
        run = [p for p in run if p.poll() is None or (p.returncode and sys.exit('render failed'))]
        while todo and len(run) < workers: run.append(subprocess.Popen([sys.executable, __file__, SLUG, 'one', todo.pop(0)]))
        time.sleep(.4)


def stamp(t): m = int(round(t * 1000)); return f'{m // 3600000:02d}:{m // 60000 % 60:02d}:{m // 1000 % 60:02d},{m % 1000:03d}'


def describe(T):
    ch = '\n'.join(f"{int(s['off']) // 60}:{int(s['off']) % 60:02d} {META['chapters'][s['id']]}" for s in T['scenes'])
    text = '\n'.join([META['blurb'], '', 'In this film:', *['• ' + q for q in META['questions']], '', 'CHAPTERS', ch, '', 'SOURCES', *['• ' + s for s in META['sources']], '',
                      META['note'], '', META.get('ask', 'What should we cut open next? Tell me in the comments.'), '', ' '.join(META['hashtags'])])
    if len(text.encode()) > 4900 or re.search('[<>]', text): raise ValueError('Description breaks a YouTube limit')
    if not 5 <= len(META['title']) <= 95: raise ValueError('Title length')
    return text


def pack():
    T = timeline(); out = B / 'out'; (out / 'list.txt').write_text(''.join(f"file '{s['id']}.mp4'\n" for s in T['scenes']))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'list.txt', '-i', 'mix.m4a', '-map', '0:v', '-map', '1:a', '-c', 'copy', '-shortest',
                    '-movflags', '+faststart', '-metadata:s:a:0', 'language=eng', '../film.mp4'], cwd=out, check=True)
    n, rows = 1, []
    for s in T['scenes']:
        for a, b, c in s['caps']: rows.append(f"{n}\n{stamp(s['off'] + a)} --> {stamp(s['off'] + b)}\n{c}\n"); n += 1
    (B / 'film.srt').write_text('\n'.join(rows)); (B / 'description.txt').write_text(describe(T))


def check():
    T = timeline(); p = B / 'film.mp4'
    v, a = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'stream=codec_name,width,height,nb_frames,duration', '-of', 'json', str(p)], capture_output=True, text=True, check=True).stdout)['streams']
    assert (v['codec_name'], v['width'], v['height']) == ('h264', 1920, 1080) and int(v['nb_frames']) == sum(s['n'] for s in T['scenes']), v
    assert a['codec_name'] == 'aac' and abs(float(v['duration']) - float(a['duration'])) < .5, a
    assert 240 < float(v['duration']) < 14.8 * 60, 'length outside the channel limit'
    e = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', str(p), '-vf', 'scale=320:-1,blackdetect=d=1.5:pix_th=0.04', '-af', 'silencedetect=n=-50dB:d=3,ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    assert 'black_start' not in e and 'silence_start' not in e, 'black or silent stretch'
    loud = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', e)[-1]); assert -16.5 < loud < -12.5, loud
    c = B / 'cover.jpg'; assert 20000 < c.stat().st_size < 2_000_000, 'cover size'
    describe(T); print('Film checks passed', v['duration'], 's', loud, 'LUFS', flush=True)


def main():
    cmd, args = sys.argv[2], sys.argv[3:]
    if META.get('drawn'):                                      # drawn with kit/: one command makes and checks everything
        import drawnfilm
        if cmd == 'all': drawnfilm.run(SLUG, 'make'); drawnfilm.finish(SLUG, B)
        elif cmd == 'voice': print('The narrator of the kit speaks while the film is made. Nothing to record.')
        else: drawnfilm.run(SLUG, cmd, *args)
        return
    if cmd == 'voice':
        import voice; voice.record(script(), B / 'voice')
    elif cmd in ('draft', 'time'):
        import timing; timing.build(script(), B / 'voice', B, cmd == 'draft')
    elif cmd == 'sim': simulate()
    elif cmd == 'still': simulate(); Studio().sheet([(args[0], float(t)) for t in args[2:]], args[1])
    elif cmd == 'sheet':
        simulate(); st = Studio(); step = float(args[0]) if args else 4.; shots = [(i, t) for i, S in st.T.items() for t in st.np.arange(step * .6, S['n'] / 30 - .2, step)]
        for k in range(0, len(shots), 48): st.sheet(shots[k:k + 48], B / 'frames' / f'sheet{k // 48}.jpg', 6, .25)
        print(len(shots), 'frames in', B / 'frames')
    elif cmd == 'lines':     # one still per spoken line, just before it ends: do words and picture agree?
        simulate(); st = Studio(); shots = [(i, min(b - .05, S['n'] / 30 - .1)) for i, S in st.T.items() for a, b in S['q']]
        for k in range(0, len(shots), 42): st.sheet(shots[k:k + 42], B / 'frames' / f'lines{k // 42}.jpg', 6, .25)
        print(len(shots), 'lines in', B / 'frames')
    elif cmd == 'one': Studio().render(args[0])
    elif cmd == 'render': render(args)
    elif cmd == 'mix': subprocess.run([sys.executable, str(FILM / 'music.py')], cwd=B, check=True)
    elif cmd == 'cover': subprocess.run([sys.executable, str(FILM / 'cover.py')], cwd=B, check=True)
    elif cmd == 'pack': pack()
    elif cmd == 'check': check()
    elif cmd == 'all':
        for c in ('time', 'render', 'mix', 'cover', 'pack', 'check'): subprocess.run([sys.executable, __file__, SLUG, c], check=True)
    else: sys.exit(__doc__)


if __name__ == '__main__':
    main()
