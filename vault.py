"""Ready Shorts in the current format: written, drawn and looked at before release, so they cost no API request.

The first four live here. All others are files in shorts/, one per angle of short_topics.json (see shorts/GUIDE.md).
The planner takes the next unused one, and pays for a generated script only when none is left.

python vault.py check                 test every ready Short
python vault.py sheet ID OUT.jpg [N]  free contact sheet of one Short, N moments per scene
python vault.py left                  how many are still unused
"""
import json
import runpy
import sys
from pathlib import Path

from director import JOIN, structure as base
from sequence import check_release, validate

ROOT = Path(__file__).resolve().parent
BANK = {t['id']: t for t in json.loads((ROOT/'short_topics.json').read_text(encoding='utf-8'))}

SHORTS = {}


def add(structure, angle, category, title, plot, view, sources, tags, script, takes, risk, links, focus, size=None, film=None):
    scenes = [[part.strip() for part in row.split('|', 1)] for row in script.strip().splitlines()]
    d = dict(theme=structure+JOIN+angle, category=category, format='Build', section='sequence', title=title,
             plot=plot+' Simplified cross-section, not to scale.', view=view, focus=focus, scenes=scenes, sources=sources,
             tags=[structure, *tags], steps=[], shot_plan=[],
             explanation=dict(risk=risk, links=links, payoff=scenes[-1][1].rstrip('.')))
    if size:
        d['size'] = size
    if film:
        d['film'] = film
    for row in takes.strip().splitlines():
        mode, cue, action, *parts = [p.strip() for p in row.split('|')]
        d['shot_plan'].append([mode, cue])
        d['steps'].append([action, *(int(p) if p.isdigit() else p.split() for p in parts)])
    SHORTS[d['theme']] = d


def topic(id, title, plot, view, sources, tags, script, takes, risk, links, focus, size=None, film=None):
    """One Short from shorts/. The structure, the angle and the category come from its row in the topic bank."""
    t = BANK[id]
    add(t['structure'], t['angle'], t['kind'], title, plot, view, sources, tags, script, takes, risk, links, focus,
        size, film or t.get('film'))


def ready(history):
    """Unused Shorts, best first. The same structure waits until five others have been published."""
    used = {r.get('theme') for r in history}
    recent = {base(r.get('theme')) for r in [r for r in history if r.get('theme')][-5:]}
    fresh = [t for t in SHORTS if t not in used]
    return sorted(fresh, key=lambda t: base(t) in recent)


def short(theme):
    d = dict(SHORTS[theme])
    d.update(validate(dict(d, verified=True)))
    return check_release(d)


add('Golden Gate Bridge', 'it sinks on purpose', 'USA',
    'Why the Golden Gate Bridge Is Allowed to Sink 11 Feet',
    'The road on the Golden Gate Bridge can drop almost eleven feet, and that is exactly how it was designed.',
    'water', ['https://www.goldengate.org/bridge/history-research/statistics-data/design-construction-stats/',
              'https://en.wikipedia.org/wiki/Golden_Gate_Bridge'],
    ['San Francisco', 'suspension bridge', 'engineering', 'how it works'], """
Built to sink|This road can sink almost eleven feet, and nobody panics.
4,200 ft|It's the Golden Gate Bridge, forty-two hundred feet from tower to tower. So what lets a road that long move?
Steel towers|Start with two steel towers, standing on concrete piers in the water.
Main cable|Hang a steel cable between them, about three feet thick.
250 pairs of ropes|Then drop steel ropes from it, one pair every fifty feet.
The road|Now lift in the road. It doesn't stand on anything. It just hangs.
Hot steel gets longer|On a hot day, that cable warms up, and the steel gets longer.
A deeper curve|A longer cable sags deeper, and it takes the whole road down with it.
10.8 ft|Pack it with traffic too, and the middle can drop almost eleven feet.
Still hanging|So when the road sinks, nothing's broken. It's just hanging there.
""", """
establish|two steel towers|raise|truss steel 150 300 34 402 2 386|block concrete 136 694 62 96 2 386
follow|hang a steel cable|lower|sag steel 167 300 386 262|cable steel 167 300 -127 262|cable steel 553 300 127 262
detail|drop steel ropes|lower|hangers steel 167 300 386 284
establish|lift in the road|lift|truss steel 40 582 640 22
detail|warms up|trace|1
follow|sags deeper|fit|arrow copper 338 420 44 112
section|drop almost|reveal|3
""", 'sink almost eleven feet', [['the steel gets longer', 'takes the whole road down'], ['pack it with traffic', 'the middle can drop']], 1)

add('Hoover Dam', 'thick at the bottom', 'USA',
    'Why Hoover Dam Is Fifteen Times Thicker at the Bottom',
    'Forty-five feet of concrete at the top, six hundred and sixty at the bottom. One simple force explains the shape.',
    'land', ['https://www.usbr.gov/lc/hooverdam/faqs/damfaqs.html', 'https://en.wikipedia.org/wiki/Hoover_Dam'],
    ['Colorado River', 'dam', 'engineering', 'how it works'], """
Why so thick?|Hoover Dam is almost fifteen times thicker at the bottom.
726 ft|It's forty-five feet thick at the top, and six hundred and sixty down here. What is all that concrete fighting?
A giant wedge|Cut the dam open from the side, and you get one giant wedge.
The lake|Behind it, the Colorado River backs up into a lake.
Weak at the top|Near the surface, the water barely pushes at all.
Stronger with depth|But every foot deeper, there's more water above, and it shoves harder.
45,000 lb|At the very bottom, it can push with forty-five thousand pounds on every square foot.
6.6 million tons|So that's where they put the weight. More than six million tons of it hold the dam in place.
Weight wins|The water wants to slide it away, but the rock underneath keeps its grip.
Thin top, thick bottom|The dam gets thicker toward the bottom, because that's where the water fights back.
""", """
establish|cut the dam open|reveal|wedge concrete 330 330 262 388|block stone 40 718 640 72
follow|backs up|raise|block water 40 352 290 366
detail|barely pushes|slide|arrow glass 262 380 66 26
follow|shoves harder|slide|arrow glass 218 470 110 34|arrow glass 168 560 160 42
detail|push|slide|arrow steel 96 648 232 56
follow|put the weight|lower|arrow brass 420 560 56 128
section|keeps its grip|trace|0
""", 'it shoves harder', [["there's more water above", 'it shoves harder'], ['put the weight', 'hold the dam in place']], 0, [726, 'tall'])

add('Shanghai Tower', 'a thousand tons on ropes', 'World',
    'There Is a 1,000-Ton Pendulum Hidden in This Skyscraper',
    'Near the top of the Shanghai Tower hangs a weight that swings against the wind, so the people inside feel less of it.',
    'land', ['https://news.cgtn.com/news/2026-08-14/Shanghai-Tower-s-1-000-tonne-pendulum-that-tames-typhoon-winds-1PBzKRpyUXS/share_amp.html',
             'https://en.wikipedia.org/wiki/Shanghai_Tower'],
    ['Shanghai', 'skyscraper', 'tuned mass damper', 'how it works'], """
A hidden pendulum|There's a thousand-ton weight swinging inside this skyscraper.
2,073 ft|It's the Shanghai Tower, more than two thousand feet tall. Why would anybody hang that up there?
Wind load|Up here, the wind pushes on the tower all day long.
The sway|It won't knock the building over. But the top still moves, and people can feel it.
1,000 tons|So near the top, engineers hung a giant weight on steel.
It lags behind|The tower moves one way. The weight lags behind, and pulls it back.
Magnets|Underneath, magnets sweep past a metal plate. That slows the swing, and nothing ever touches.
Up to 60%|One study found it can cut the motion by up to sixty percent.
A calmer tower|So the skyscraper stays calm, because the weight does the swinging.
""", """
establish|the wind pushes|raise|taper glass 250 235 220 555|arrow slate 96 330 120 44|arrow slate 96 450 100 40
follow|top still moves|slide|arrow brass 392 236 118 40
detail|hung a giant weight|swing|beam steel 356 262 8 92|block brass 334 346 52 34
section|lags behind|swing|2
detail|magnets sweep|slide|panel copper 326 392 68 8|block steel 338 382 10 8 3 17
overhead|cut the motion|reveal|2
""", 'the top still moves', [['the weight lags behind', 'pulls it back'], ['magnets sweep past', 'slows the swing']], 2, [2073, 'tall'])

add('Three Gorges Dam', 'an elevator for ships', 'Mechanism',
    'How Does a 3,000-Ton Ship Ride an Elevator?',
    'At the Three Gorges Dam in China, a ship sails into a tub of water and goes straight up. The trick is what the motors never have to lift.',
    'bench', ['https://evolution.skf.com/the-big-lift/', 'https://en.wikipedia.org/wiki/Three_Gorges_Dam',
              'https://en.wikipedia.org/wiki/Falkirk_Wheel'],
    ['China', 'ship lift', 'machines', 'how it works'], """
A ship elevator|In China, a three-thousand-ton ship can ride an elevator.
371 ft|It goes straight up, three hundred and seventy-one feet. So how strong do those motors have to be?
Two towers|Start with two concrete towers, and put giant wheels on top.
A tub of water|Between them, ropes hold a steel tub full of water.
The ship sails in|The ship floats in, and pushes exactly its own weight in water out of the tub.
Same weight|So the tub weighs the same, with a ship or without one.
Counterweights|Now hang fifteen thousand five hundred tons on the other end of the ropes.
In balance|The two sides balance, and the wheels turn almost by themselves.
Four small gears|Four gears climb the towers. They only have to nudge it.
Up it goes|To the elevator, that huge ship weighs nothing extra at all.
""", """
establish|two concrete towers|raise|block concrete 104 338 46 452 2 466|wheel steel 62 262 130 130 2 466
follow|steel tub|lift|beam steel 192 690 336 24|block water 204 628 312 62|beam steel 192 606 14 86 2 322|cable steel 189 330 3 280 2 340
detail|floats in|slide|hull steel 232 588 252 80
section|weighs the same|trace|2
follow|hang|lower|block brass 42 560 50 120 2 586|cable steel 65 330 2 232 2 588
follow|wheels turn|spin|wheel copper 80 280 94 94 2 466
detail|gears climb|spin|gear brass 151 640 36 36 2 382
""", 'only have to nudge it', [['the ship floats in', 'pushes exactly its own weight'], ['the two sides balance', 'the wheels turn']], 1)


# In the order of the topic bank, so that the strongest hooks come first.
for _id in BANK:
    if (ROOT/'shorts'/f'{_id}.py').exists():
        runpy.run_path(str(ROOT/'shorts'/f'{_id}.py'), dict(topic=topic))


def draw(theme, out, moments=3):
    import os
    import subprocess
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        d = short(theme)
        (Path(tmp)/'episode.json').write_text(json.dumps(dict(d, beats=d['scenes'])))
        out = Path(out).resolve()
        for command in (['film.py', 'draft'], ['cutaway.py', 'sheet', str(out), str(moments)]):
            subprocess.run([sys.executable, str(ROOT/command[0]), *command[1:]], cwd=tmp, check=True,
                           env=dict(os.environ, PYTHONPATH=str(ROOT)), stdout=subprocess.DEVNULL)


if __name__ == '__main__':
    names = {next((i for i, t in BANK.items() if t['structure']+JOIN+t['angle'] == theme), theme): theme for theme in SHORTS}
    if sys.argv[1] == 'sheet':
        draw(names[sys.argv[2]], sys.argv[3], int((sys.argv[4:] or [3])[0]))
    elif sys.argv[1] == 'left':
        log = ROOT/'.karmavibe/history.json'
        print(len(ready(json.loads(log.read_text()) if log.exists() else [])))
    else:
        for name, theme in names.items():
            d = short(theme)
            print('ok', name, sum(len(line.split()) for _, line in d['scenes']), 'words')
