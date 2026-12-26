"""Hand-directed Shorts that can be started by name in the workflow (input "episode")."""
import json
from pathlib import Path

EPISODES = {'burj-khalifa': 'burj_piles'}


def episode(name):
    if name not in EPISODES:
        raise ValueError('Unknown episode. Choose one of: '+', '.join(EPISODES))
    from sequence import check_release, validate
    d = json.loads((Path(__file__).parent/EPISODES[name]/'episode.json').read_text(encoding='utf-8'))
    validate(dict(d, verified=True), custom=True)
    return check_release(d)
