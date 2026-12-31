"""Films drawn with kit/ (from January 2027). One file, films/<slug>/film.py, holds story, drawings, cover and sound.

films/<slug>/meta.py is only:  from drawnfilm import of; META = of(__file__)
Nothing here costs money: the narrator of the kit speaks on the same machine.
"""
import ast, json, os, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NEEDED = ('ID', 'TITLE', 'ABOUT', 'TAGS', 'SOURCES', 'STRUCTURE', 'WORLD', 'KIND', 'COUNTRY', 'CHAPTERS')


def of(file):
    """What the uploader needs, read without loading any drawing library."""
    folder = Path(file).resolve().parent; out = {}
    for node in ast.parse((folder / 'film.py').read_text(encoding='utf-8')).body:
        name = getattr(node.targets[0], 'id', '') if isinstance(node, ast.Assign) else ''
        if name in NEEDED: out[name] = ast.literal_eval(node.value)
    missing = [n for n in NEEDED if n not in out]
    if missing or out['ID'] != folder.name: raise ValueError(f'{folder.name}: missing {missing or "matching ID"}')
    return dict(drawn=True, theme=out['STRUCTURE'], title=out['TITLE'], blurb=out['ABOUT'], tags=out['TAGS'] + ['KarmaVibe', 'how it was built', 'engineering'],
                sources=tuple(dict.fromkeys(u for _, u in out['SOURCES'])), chapters=out['CHAPTERS'], world=out['WORLD'], kind=out['KIND'], country=out['COUNTRY'])


def run(slug, *what):
    subprocess.run([sys.executable, '-m', 'kit.film', f'films/{slug}/film.py', *what], cwd=ROOT, check=True,
                   env={k: v for k, v in os.environ.items() if k not in ('FONTCONFIG_FILE', 'PYTHONPATH')})


def finish(slug, build):
    """The kit has made and checked the film. Put it where the uploader looks."""
    done = ROOT / 'output' / slug
    report = json.loads((done / 'quality.json').read_text())
    if not report.get('passed') or report.get('id') != slug: raise RuntimeError('The quality check has not passed')
    for a, b in (('video.mp4', 'film.mp4'), ('subtitles.srt', 'film.srt'), ('cover.jpg', 'cover.jpg')): shutil.copyfile(done / a, build / b)
    text = json.loads((done / 'youtube.json').read_text(encoding='utf-8'))['description']
    if len(text.encode()) > 4900: raise ValueError('Description breaks a YouTube limit')
    (build / 'description.txt').write_text(text, encoding='utf-8')
