"""When and what to publish. One long film every three days, never the same film twice.

The log lives on its own branch (`film-log`), so it can never collide with the Shorts ledger on main.
"""
import base64, json, os, subprocess, sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import spacing

TZ = ZoneInfo('America/New_York')
HOUR = 14          # 2 pm New York, between the two daily Shorts
EVERY = 3          # days
LAST_HOUR = 22     # a late start may still go out the same evening
BRANCH, FILE = 'film-log', 'films.json'


def gh(*args, body=None):
    r = subprocess.run(['gh', 'api', *args, *(['--input', '-'] if body is not None else [])], capture_output=True, text=True,
                       input=json.dumps(body) if body is not None else None)
    if r.returncode: raise RuntimeError('GitHub log unavailable: ' + r.stderr.strip()[:160])
    return json.loads(r.stdout)


def path(): return f"repos/{os.environ['GITHUB_REPOSITORY']}/contents/{FILE}"


def read():
    d = gh(f'{path()}?ref={BRANCH}')
    return json.loads(base64.b64decode(d['content'])), d['sha']


def write(rows, sha, message):
    text = json.dumps(rows, indent=1, ensure_ascii=False) + '\n'
    gh('-X', 'PUT', path(), body=dict(message=message, branch=BRANCH, sha=sha, content=base64.b64encode(text.encode()).decode()))


def due(rows):
    """First day on which the next film may go out."""
    days = [date.fromisoformat(r['day']) for r in rows if r.get('day')]
    return max(days) + timedelta(days=EVERY) if days else None


def decide(rows, queue, now, wanted='', manual=False, shorts=()):
    """Return (film, day, reason). film is '' when nothing should be published now."""
    done = {r['film'] for r in rows}
    left, free = spacing.order([f for f in queue if f not in done], str, spacing.seen(shorts, rows), now.astimezone(TZ).date())
    local = now.astimezone(TZ)
    if wanted:
        if wanted not in queue: return '', '', 'Unknown film ' + wanted
        if wanted in done: return '', '', 'Already in the log. Check YouTube Studio before any retry.'
        return wanted, str(local.date()), 'Requested by hand'
    if not left: return '', '', 'The queue is empty. Add the next film.'
    if not free: print('::warning::Every film left in the queue shows a structure from the last 30 days. Add a new one.')
    if manual: return left[0], str(local.date()), 'Started by hand'
    d = due(rows)
    if d is None: return '', '', 'The first film is started by hand'
    if local.date() < d: return '', '', f'Next film is due on {d}'
    if local.hour >= LAST_HOUR: return '', '', 'Too late today, trying again tomorrow'
    return left[0], str(local.date()), 'Due'


def delivery(day, now, manual=False):
    """Upload early as private with a publish time, or publish at once when the hour has passed."""
    t = datetime.combine(date.fromisoformat(day), datetime.min.time(), TZ).replace(hour=HOUR)
    if manual or now >= t - timedelta(minutes=20): return dict(privacyStatus='public')
    return dict(privacyStatus='private', publishAt=t.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))


def main():
    rows, _ = read(); queue = json.loads((ROOT / 'films/queue.json').read_text())
    manual = os.environ.get('GITHUB_EVENT_NAME') == 'workflow_dispatch'
    film, day, why = decide(rows, queue, datetime.now(timezone.utc), os.environ.get('WANTED', '').strip(), manual,
                            json.loads((ROOT / '.karmavibe/history.json').read_text()))
    left = [f for f in queue if f not in {r['film'] for r in rows}]
    print(film or 'nothing', day, why, '| still in the queue:', len(left))
    if len(left) <= 2: print(f'::warning::Only {len(left)} long films left in the queue')
    with open(os.environ['GITHUB_OUTPUT'], 'a') as f: print(f'film={film}\nday={day}', file=f)
    with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as f: print(f'**{film or "No film today"}** {day} {why}. Films left: {len(left)}', file=f)


if __name__ == '__main__': main()
