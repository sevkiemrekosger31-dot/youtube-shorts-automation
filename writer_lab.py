import json, sys, research
from sequence import SequenceError
research.CALLS = 9
rows = {t['id']: dict(t, theme=t['structure']+' · '+t['angle']) for t in json.load(open('short_topics.json'))}
for id in sys.argv[1:]:
    t = rows[id]; print('\n=====', t['theme'], flush=True)
    u, body, _ = research.page(t['source'], t); print('EVIDENCE', body.replace('\n', ' // '), flush=True)
    try:
        d = research.original_cut(research.generate(t['kind'], t['structure'], body, u, research.ask, t), [])
        print('RESULT ok', json.dumps(d, ensure_ascii=False, separators=(',', ':')), flush=True)
    except (SequenceError, research.PlanError) as e: print('RESULT refused:', e, flush=True)
