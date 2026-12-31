"""The shelf of hand-drawn Shorts. No drawing, no voice, no network."""
from pathlib import Path
from unittest import TestCase, main, mock

import hand


def e(name, **more):
    base = dict(ID=name, TOPIC='t', TITLE='T ' + name, ABOUT='About ' + name, TAGS=['a'], SOURCES=[('x', 'https://a.org'), ('y', 'https://b.org')],
                LINES=[('First *line.*', None, .2), ('Last|line 5.', 'Last line five.', .2)], STRUCTURE=name.title() + ' Tower', WORLD=name, TELLING=name, KIND=name, COUNTRY='usa',
                OPENING=name, ENDING_KIND=name)
    return dict(base, **more)


class Shelf(TestCase):
    def setUp(self):
        self.shelf = {}
        for ctx in (mock.patch.object(hand, 'queue', side_effect=lambda: list(self.shelf)), mock.patch.object(hand, 'facts', side_effect=lambda n: self.shelf[n])):
            ctx.start()
            self.addCleanup(ctx.stop)

    def put(self, *rows):
        self.shelf = {r['ID']: r for r in rows}

    def test_never_twice_and_never_the_same_structure_within_30_days(self):
        self.put(e('a'), e('b'), e('c'))
        history = [dict(theme='A Tower · a', drawn='a', slot='2099-01-01-08'), dict(theme='B Tower · old template', slot='2099-01-01-19')]
        with mock.patch.object(hand.spacing, 'datetime') as clock:
            from datetime import datetime, timezone
            clock.now.return_value = datetime(2099, 1, 2, tzinfo=timezone.utc)
            self.assertEqual([x['ID'] for x in hand.ready(history, [])], ['c'])
            self.assertEqual(hand.ready(history + [dict(theme='C Tower · c', drawn='c', slot='2099-01-02-08')], []), [])

    def test_neighbours_differ(self):
        a, b = hand.traits(e('a')), hand.traits(e('b'))
        self.assertEqual(hand.clashes(b, [a]), [])
        self.assertIn('world', hand.clashes(hand.traits(e('x', WORLD='a')), [a, b]))
        self.assertIn('kind', hand.clashes(hand.traits(e('x', KIND='b')), [a, b]))
        self.assertNotIn('kind', hand.clashes(hand.traits(e('x', KIND='a')), [a, b]))
        far = [hand.traits(e(n, COUNTRY=c)) for n, c in (('p', 'France'), ('q', 'Japan'))]
        self.assertIn('third foreign one in a row', hand.clashes(hand.traits(e('r', COUNTRY='Egypt')), far))
        self.assertEqual(hand.clashes(hand.traits(e('r')), far), [])

    def test_a_better_neighbour_goes_first(self):
        self.put(e('b', WORLD='night'), e('c'))
        history = [dict(theme='Z · z', drawn='z', slot='2026-01-01-08', **hand.traits(e('z', WORLD='night')))]
        with mock.patch.object(hand.spacing, 'film_log', return_value=[]):
            self.assertEqual(hand.episode(history)['drawn'], 'c')

    def test_plan_for_the_uploader(self):
        self.put(e('a'))
        with mock.patch.object(hand.spacing, 'film_log', return_value=[]):
            d = hand.episode([])
            self.assertIsNone(hand.episode([dict(theme=d['theme'], drawn='a')]))
        self.assertEqual((d['scenes'], d['sources'], d['waiting']), ([['1', 'First line.'], ['2', 'Last line five.']], ['https://a.org', 'https://b.org'], 0))
        import youtube
        text = youtube.description(d)
        self.assertTrue(text.startswith('About a\n'))
        self.assertIn('https://b.org', text)
        self.assertIn('AI-generated narration', text)
        self.assertEqual(youtube.prepare(d, 'public')['snippet']['title'], 'T a #Shorts')


class Files(TestCase):
    def test_every_file_on_the_shelf_is_complete(self):
        for name in hand.queue():
            row = hand.facts(name)
            self.assertLessEqual(len(row['TITLE']), 90, name)
            self.assertTrue(row['STRUCTURE'] and row['LINES'] and row['TAGS'], name)
        self.assertEqual(len(set(hand.queue())), len(hand.queue()))
        self.assertTrue((Path(hand.SHELF) / 'GUIDE.md').is_file())


if __name__ == '__main__':
    main()
