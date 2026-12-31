"""Hand-drawn Shorts from drawn/: which one is next, and everything the uploader needs. No key, no paid request.

    python hand.py left      # how many are waiting, for people and for the task that refills the shelf
    python hand.py check     # neighbours must differ: world, telling, kind, country, opening, ending, first frame
"""
import ast
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys

from director import JOIN
import spacing

ROOT = Path(__file__).resolve().parent
SHELF = ROOT / 'drawn'
NAMES = ('ID', 'TOPIC', 'TITLE', 'ABOUT', 'TAGS', 'SOURCES', 'LINES', 'STRUCTURE', 'WORLD', 'TELLING', 'KIND', 'COUNTRY', 'OPENING', 'ENDING_KIND')
TRAITS = dict(world='WORLD', telling='TELLING', kind='KIND', country='COUNTRY', opening_shape='OPENING', ending_kind='ENDING_KIND')
REST = dict(world=5, telling=4, opening_shape=3, ending_kind=3, kind=1, country=1)      # not among the last n Shorts
FRAME = 20                                                                               # LAB distance of first frames


def queue():
    return json.loads((SHELF / 'queue.json').read_text(encoding='utf-8'))


def facts(name):
    """The names at the top of an episode file, read without loading any drawing library."""
    out = {}
    for node in ast.parse((SHELF / f'{name}.py').read_text(encoding='utf-8')).body:
        target = getattr(node.targets[0], 'id', '') if isinstance(node, ast.Assign) else ''
        if target in NAMES:
            out[target] = ast.literal_eval(node.value)
    missing = [n for n in NAMES if n not in out]
    if missing or out['ID'] != name:
        raise ValueError(f'{name}: missing {missing or "matching ID"}')
    return out


def theme(e):
    return e['STRUCTURE'] + JOIN + e['ID'].replace('-', ' ')


def traits(e):
    return {k: str(e[v]).strip().casefold() for k, v in TRAITS.items()}


def clashes(now, before):
    """Which rules this Short breaks after the ones before it (oldest first)."""
    before = [b for b in before if b]
    wrong = [k for k, n in REST.items() if now[k] in [b[k] for b in before[-n:]] and not (k == 'country' and now[k] == 'usa')]
    if now['kind'] == 'bridge' and sum(b['kind'] == 'bridge' for b in before[-5:]) >= 2:
        wrong.append('third bridge in six')
    if len(before) >= 2 and 'usa' not in (now['country'], before[-1]['country'], before[-2]['country']):
        wrong.append('third foreign one in a row')
    return wrong


def aired(history):
    """The traits of the hand-drawn Shorts in the ledger, oldest first. Old template Shorts count as nothing."""
    return [{k: r[k] for k in TRAITS} if r.get('drawn') and all(k in r for k in TRAITS) else None for r in history]


def ready(history, films=None):
    """Waiting Shorts, the best next one first: rested structure, then fitting its neighbours, then queue order."""
    used = {r.get('theme') for r in history} | {r.get('drawn') for r in history}
    left = [e for e in map(facts, queue()) if theme(e) not in used and e['ID'] not in used]
    last = spacing.seen(history, spacing.film_log() if films is None else films)
    left, free = spacing.order(left, lambda e: e['STRUCTURE'], last)
    before = aired(history)
    return sorted(left[:free], key=lambda e: len(clashes(traits(e), before)))


def episode(history):
    """The plan of the next hand-drawn Short, or None when the shelf holds nothing that has rested."""
    left = ready(history)
    if not left:
        return None
    e = left[0]
    said = [[f'{n}', ' '.join((s or c).replace('*', '').replace('|', ' ').split())] for n, (c, s, _) in enumerate(e['LINES'], 1)]
    return dict(drawn=e['ID'], section='drawn', theme=theme(e), title=e['TITLE'], plot=e['ABOUT'].strip(), scenes=said,
                sources=list(dict.fromkeys(url for _, url in e['SOURCES'])), tags=e['TAGS'], credits=[], waiting=len(left) - 1, **traits(e))


def make(d):
    """Speak, draw, score and check it. The kit refuses a video that fails one of its checks."""
    subprocess.run([sys.executable, '-m', 'kit.film', f"drawn/{d['drawn']}.py", 'make'], check=True, cwd=ROOT)
    done = ROOT / 'output' / d['drawn']
    report = json.loads((done / 'quality.json').read_text())
    if not report['passed']:
        raise RuntimeError('Quality check failed')
    shutil.copyfile(done / 'video.mp4', 'short.mp4')
    shutil.copyfile(done / 'cover.jpg', 'drawn-cover.jpg')
    Path('clock.json').write_text(json.dumps(report))
    Path('short.sha256').write_text(hashlib.sha256(Path('short.mp4').read_bytes()).hexdigest() + '  short.mp4\n')


def first_frame(name):
    """The first picture as the channel page shows it, tiny, in LAB."""
    import cv2
    import numpy as np
    from kit.cut import load
    from kit.film import picture, scene_of
    small = cv2.resize(picture(scene_of(load(SHELF / f'{name}.py')), .4), (9, 16), interpolation=cv2.INTER_AREA)
    return cv2.cvtColor(small.astype('float32') / 255, cv2.COLOR_BGR2LAB).astype(np.float64)


def check(pictures=True):
    """Every rule for the whole queue. Returns what is wrong."""
    wrong, before, frames = [], [], []
    for name in queue():
        e = facts(name)
        now = traits(e)
        wrong += [f'{name}: {k}' for k in clashes(now, before)]
        first = ' '.join((e['LINES'][0][1] or e['LINES'][0][0]).replace('*', '').replace('|', ' ').split())
        last = ' '.join((e['LINES'][-1][1] or e['LINES'][-1][0]).replace('*', '').replace('|', ' ').split())
        wrong += [f'{name}: {what}' for what, bad in {
            'first line longer than 12 words': len(first.split()) > 12, 'last line starts with So': last.lower().startswith(('so ', "that's why")),
            'title too long': len(e['TITLE']) > 90, 'fewer than two source pages': len({u for _, u in e['SOURCES']}) < 2}.items() if bad]
        if pictures:
            frame = first_frame(name)
            for other, old in frames[-10:]:
                far = float(((frame - old) ** 2).sum(2).mean() ** .5)
                if far < FRAME:
                    wrong.append(f'{name}: first frame only {far:.0f} away from {other}')
            frames.append((name, frame))
        before.append(now)
    return wrong


if __name__ == '__main__':
    if sys.argv[1:2] == ['check']:
        os.environ.setdefault('HR_SIZE', '1080x1920')
        problems = check()
        print('\n'.join(problems) or f'{len(queue())} Shorts, all neighbours differ')
        sys.exit(bool(problems))
    log = ROOT / '.karmavibe/history.json'
    left = ready(json.loads(log.read_text(encoding='utf-8')))
    print(f'Hand-drawn Shorts waiting: {len(left)} ({len(left) / 2:.1f} days): ' + ', '.join(e['ID'] for e in left))
