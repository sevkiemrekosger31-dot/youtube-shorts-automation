"""The same structure never comes back within 30 days. No network."""
from datetime import date, datetime, timezone
from pathlib import Path
import json
import sys
from unittest import TestCase, main, mock

ROOT = Path(__file__).resolve().parent
sys.path[:0] = [str(ROOT), str(ROOT / 'films/common')]
import release
import spacing
import vault

NOON = datetime(2027, 1, 1, 17, tzinfo=timezone.utc)


class Spacing(TestCase):
    def test_one_name_for_a_structure_everywhere(self):
        self.assertEqual(spacing.key('Hoover Dam'), spacing.key('hoover_dam'))
        self.assertEqual(spacing.key('Hong Kong–Zhuhai–Macau Bridge'), spacing.key('hong_kong_macao_bridge'))
        self.assertNotEqual(spacing.key('Shanghai Tower'), spacing.key('Shanghai World Financial Center'))
        self.assertTrue(spacing.key('Tower Bridge'))
        names = {f: spacing.key(f) for f in json.loads((ROOT / 'films/queue.json').read_text())}
        self.assertEqual(len(set(names.values())), len(names))

    def test_rested_structures_first(self):
        last = spacing.seen([dict(theme='A Dam · one', slot='2026-12-30-08'), dict(theme='B Dam · two', slot='manual-1')], [dict(film='c_dam', day='2026-12-01')])
        self.assertEqual(last, dict(a=date(2026, 12, 30), b=date(2026, 12, 30), c=date(2026, 12, 1)))
        self.assertEqual(spacing.order(['a_dam', 'c_dam', 'd_dam'], str, last, date(2026, 12, 31)), (['c_dam', 'd_dam', 'a_dam'], 2))
        self.assertEqual(spacing.order(['a_dam', 'c_dam'], str, last, date(2026, 12, 30))[1], 0)

    def test_film_waits_after_a_short_of_the_same_structure(self):
        rows, shorts = [dict(film='x', day='2026-12-29')], [dict(theme='Hoover Dam · river', slot='2026-12-30-19')]
        self.assertEqual(release.decide(rows, ['hoover_dam', 'panama_canal'], NOON, shorts=shorts)[0], 'panama_canal')
        self.assertEqual(release.decide(rows, ['hoover_dam'], NOON, shorts=shorts)[0], 'hoover_dam')          # late is better than nothing
        self.assertEqual(release.decide(rows, ['hoover_dam', 'panama_canal'], NOON, 'hoover_dam', True, shorts)[0], 'hoover_dam')

    def test_short_waits_after_a_film_of_the_same_structure(self):
        first = next(iter(vault.SHORTS))
        today = datetime.now(timezone.utc).date().isoformat()
        with mock.patch.object(spacing, 'film_log', return_value=[dict(film=first.split(' · ')[0], day=today)]):
            ready = vault.ready([])
        self.assertNotEqual(ready[0].split(' · ')[0], first.split(' · ')[0])
        self.assertEqual(len(ready), len(vault.SHORTS))


if __name__ == '__main__':
    main()
