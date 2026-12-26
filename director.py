"""KarmaVibe's film grammar and length rules, shared by the planner, the sound and both renderers."""
import re
from collections import namedtuple

CAMERAS = ('establish', 'follow', 'detail', 'section', 'overhead')
REVISION = 'process-film-v11-cutaway'

# scenes and words are (min, max). lead/tail are the scenes before and after the drawn process.
Rules = namedtuple('Rules', 'scenes words line seconds lead tail installs fps')
SHORT = Rules((9, 12), (95, 145), (2, 24), 60, 2, 1, 4, 30)
# Hand-made 3D episodes from before December 27, 2026. Never used for new writing.
LEGACY = Rules((15, 21), (114, 360), (2, 42), 175, 3, 2, 6, 24)
LEGACY_SECTIONS = frozenset(('study', 'taj', 'steam', 'obelisk', 'empire', 'locks', 'gateway', 'plan',
                             'east_river', 'hoover', 'dome'))


JOIN = ' · '       # "Hoover Dam · solid at the bottom": one structure, many small angles


def structure(theme):
    return (theme or '').split(JOIN)[0]


def rules(d):
    return LEGACY if d.get('section') in LEGACY_SECTIONS else SHORT


def cutaway(d):
    """Episodes drawn in the look of the long films."""
    return d.get('section') in ('sequence', 'cutaway')


def word_tokens(line):
    return re.findall(r"[a-z0-9]+", line.lower())

def cue_index(words, first, last, phrase):
    target = word_tokens(phrase)
    if not target:
        return None
    for i in range(first, last):
        acc = []
        for k in range(i, min(last, i+len(target)+2)):
            acc.extend(word_tokens(words[k]))
            if acc == target:
                return i
            if len(acc) >= len(target):
                break
    return None

def speech_phase(clock, scene, time, phrase):
    """Anticipate the spoken action slightly, then complete it within the beat."""
    a, b = clock['times'][scene:scene+2]
    start, stop = clock['idx'][scene:scene+2]
    idx = cue_index(clock['words'], start, stop, phrase)
    if idx is None:
        return max(0., min(1., (time-a)/max(.01,b-a)))
    onset = min(b-.22, max(a, clock['starts'][idx]-.15))
    # A late verb must not swallow the finishing frame.
    finish = min(b-.02, onset+max(.20,min(1.2,(b-onset)*.78)))
    return max(0.,min(1.,(time-onset)/max(.05,finish-onset)))
