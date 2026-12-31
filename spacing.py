"""The same structure never comes back within 30 days, neither as a Short nor as a long film."""
from datetime import date, datetime, timedelta, timezone
import json
import re
import subprocess
import unicodedata

DAYS = 30
COMMON = {'the', 'of', 'and', 'de', 'dam', 'bridge', 'tower', 'towers', 'canal', 'tunnel', 'zhuhai'}      # "Hoover Dam" is hoover_dam


def key(name):
    """One name for a structure, whatever file or ledger it comes from."""
    text = unicodedata.normalize('NFKD', name or '').encode('ascii', 'replace').decode().lower().replace('macau', 'macao')
    words = re.findall(r'[a-z0-9]+', text)
    return ' '.join(w for w in words if w not in COMMON) or ' '.join(words)


def _day(row):
    m = re.match(r'(\d{4}-\d{2}-\d{2})', str(row.get('day') or row.get('slot') or row.get('publish_at') or ''))
    return date.fromisoformat(m[1]) if m else None


def seen(shorts, films=()):
    """The last day of every structure. A Short without a date was made around the one before it, or two came out a day."""
    last, day, today = {}, None, datetime.now(timezone.utc).date()
    shorts = list(shorts)
    for i, row in enumerate(shorts):
        known = _day(row) or day
        day = known
        if not known:
            known = today - timedelta((len(shorts) - 1 - i) // 2)
        name = key((row.get('theme') or '').split(' · ')[0])
        if name:
            last[name] = max(known, last.get(name, known))
    for row in films:
        name, day = key(row.get('film')), _day(row)
        if name and day:
            last[name] = max(day, last.get(name, day))
    return last


def order(items, name, last, today=None):
    """Free ones first, in their own order. Then the ones that rested longest."""
    today = today or datetime.now(timezone.utc).date()
    wait = lambda x: last.get(key(name(x)), date.min)
    free = [x for x in items if today - wait(x) >= timedelta(DAYS)] if items else []
    return free + sorted((x for x in items if x not in free), key=wait), len(free)


def film_log():
    """The long films already out, from their own branch. An empty list when it cannot be read."""
    try:
        subprocess.run(['git', 'fetch', '-q', '--depth=1', 'origin', 'film-log'], check=True, capture_output=True, timeout=60)
        return json.loads(subprocess.run(['git', 'show', 'FETCH_HEAD:films.json'], check=True, capture_output=True, text=True, timeout=20).stdout)
    except Exception:
        return []
