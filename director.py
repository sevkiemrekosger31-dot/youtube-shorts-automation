"""KarmaVibe's original process-film grammar, shared by every renderer."""
import re

CAMERAS = ('establish', 'follow', 'detail', 'section', 'overhead')
# The bar measures narrated process steps, NOT a historical percentage.
REVISION = 'process-film-v8'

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

def stage_progress(scene, phase):
    if scene < 3:
        return ('THE QUESTION', 0., 0)
    if scene >= 13:
        return ('THE RESULT', 1., 10)
    return ('THE PROCESS', (scene-3+phase)/10, scene-2)
