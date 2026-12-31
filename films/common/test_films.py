"""Offline tests for the long-film system. No network, no uploads, no paid calls."""
import json, os, sys, tempfile, unittest
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock
HERE = Path(__file__).resolve().parent; ROOT = HERE.parent
sys.path[:0] = [str(HERE), str(HERE.parents[1])]
import publish, release, timing, voice

U = lambda s: datetime.fromisoformat(s).replace(tzinfo=timezone.utc)
Q = ['a', 'b', 'c']


class Release(unittest.TestCase):
    def test_first_film_waits_for_a_person(self):
        self.assertEqual(release.decide([], Q, U('2026-12-27T12:00'))[0], '')
        self.assertEqual(release.decide([], Q, U('2026-12-27T12:00'), manual=True)[:2], ('a', '2026-12-27'))
    def test_every_three_days(self):
        rows = [dict(film='a', day='2026-12-27', status='uploaded')]
        self.assertEqual(release.decide(rows, Q, U('2026-12-29T18:00'))[0], '')
        self.assertEqual(release.decide(rows, Q, U('2026-12-30T08:20'))[:2], ('b', '2026-12-30'))
        self.assertEqual(release.decide(rows, Q, U('2027-01-02T08:20'))[0], 'b')       # a missed day is caught up
        self.assertEqual(release.decide(rows, Q, U('2026-12-31T03:30'))[0], '')        # 10:30 pm in New York
    def test_never_twice_and_empty_queue(self):
        rows = [dict(film='a', day='2026-12-20', status='reserved')]
        self.assertEqual(release.decide(rows, Q, U('2026-12-27T12:00'), 'a', True)[0], '')
        self.assertEqual(release.decide(rows, ['a'], U('2026-12-27T12:00'))[0], '')
        self.assertEqual(release.decide(rows, Q, U('2026-12-27T12:00'), 'zzz', True)[0], '')
    def test_publish_time(self):
        self.assertEqual(release.delivery('2026-12-30', U('2026-12-30T09:00')), dict(privacyStatus='private', publishAt='2026-12-30T19:00:00Z'))
        self.assertEqual(release.delivery('2027-07-01', U('2027-07-01T09:00'))['publishAt'], '2027-07-01T18:00:00Z')
        self.assertEqual(release.delivery('2026-12-30', U('2026-12-30T20:00')), dict(privacyStatus='public'))
        self.assertEqual(release.delivery('2026-12-30', U('2026-12-30T09:00'), True), dict(privacyStatus='public'))


class Publish(unittest.TestCase):
    def test_confirmation(self):
        plan = dict(privacyStatus='private', publishAt='2026-12-30T19:00:00Z')
        self.assertTrue(publish.confirmed(plan, dict(privacyStatus='private', publishAt='2026-12-30T19:00:00.000Z', uploadStatus='uploaded')))
        self.assertFalse(publish.confirmed(plan, dict(privacyStatus='private', uploadStatus='uploaded')))
        self.assertFalse(publish.confirmed(dict(privacyStatus='public'), dict(privacyStatus='private')))
    def test_reservation_blocks_a_second_upload(self):
        with mock.patch.object(release, 'read', return_value=([dict(film='a', status='reserved')], 'x')), mock.patch.object(release, 'write') as w:
            with self.assertRaises(RuntimeError): publish.log('a', status='reserved')
            w.assert_not_called()
    def test_only_main_may_upload(self):
        with mock.patch.dict(os.environ, dict(PUBLISH='true', GITHUB_REF='refs/heads/x')), self.assertRaises(RuntimeError): publish.main()


class Voice(unittest.TestCase):
    S = [('x', None, [('It rises 2,717 feet. Really.', 'It rises two thousand, seven hundred and seventeen feet. Really.', .4), ('So why?', None, 2.)])]
    def fake(self, text, *_):
        return b'0' * 9000, [[i * .3, i * .3 + .25, w] for i, w in enumerate(text.split())]
    def test_paid_once(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, dict(FISH_API_KEY='k', FISH_VOICE_ID='v', FILM_VOICE='paid')), mock.patch.object(voice, 'request', side_effect=self.fake) as r:
            self.assertEqual(voice.record(self.S, d), 1); self.assertEqual(voice.record(self.S, d), 0); self.assertEqual(r.call_count, 1)
    def test_cost_guard(self):
        big = [('x', None, [('word ' * 4000, None, 0)])]
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, dict(FILM_VOICE='paid')), mock.patch.object(voice, 'request') as r:
            with self.assertRaises(RuntimeError): voice.record(big, d)
            r.assert_not_called()
    def test_free_narrator_is_the_normal_way(self):
        import types
        import numpy as np
        said = []
        kit = types.SimpleNamespace(RATE=44100, line=lambda text, folder, speed: said.append(text) or np.full(44100, .1, 'f4'))
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ), mock.patch.object(voice, 'request') as r, mock.patch.dict(sys.modules, {'kit.voice': kit, 'kit': types.SimpleNamespace(voice=kit)}):
            os.environ.pop('FILM_VOICE', None); os.mkdir(d + '/out')
            self.assertEqual(voice.record(self.S, d), 0); self.assertEqual(voice.record(self.S, d), 0)
            r.assert_not_called(); self.assertEqual(said, [voice.spoken(l) for l in self.S[0][2]])
            timing.build(self.S, d, d); s = json.load(open(d + '/timeline.json'))['scenes'][0]
            self.assertEqual(len(s['q']), 2); self.assertLess(s['q'][0][1], s['q'][1][0])
    def test_never_more_than_two_tries(self):
        with tempfile.TemporaryDirectory() as d, mock.patch.dict(os.environ, dict(FISH_API_KEY='k', FISH_VOICE_ID='v', FILM_VOICE='paid')), mock.patch.object(voice, 'request', side_effect=RuntimeError('x')) as r, mock.patch('time.sleep'):
            with self.assertRaises(RuntimeError): voice.record(self.S, d)
            self.assertEqual(r.call_count, 2)
    def test_digits_in_captions_follow_spoken_numbers(self):
        with tempfile.TemporaryDirectory() as d:
            os.mkdir(d + '/out'); timing.build(self.S, None, d, True); s = json.load(open(d + '/timeline.json'))['scenes'][0]
            self.assertEqual(len(s['q']), 2); self.assertTrue(all(a < b for a, b, _ in s['caps'])); self.assertLess(s['q'][0][1], s['q'][1][0])


class Films(unittest.TestCase):
    def test_every_queued_film_is_complete(self):
        import importlib.util
        def load(p): sp = importlib.util.spec_from_file_location('m_' + p.parent.name + p.stem, p); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m
        queue = json.loads((ROOT / 'queue.json').read_text()); self.assertEqual(len(queue), len(set(queue)))
        for f in queue:
            M = load(ROOT / f / 'meta.py').META
            if M.get('drawn'):
                with self.subTest(film=f):
                    self.assertTrue(15 <= len(M['title']) <= 90 and len(M['sources']) >= 8 and 5 <= len(M['tags']) <= 15 and len(M['chapters']) >= 5)
                    self.assertTrue(120 <= len(M['blurb']) <= 900); self.assertEqual(min(M['chapters']), 0)
                    self.assertNotRegex(M['title'] + M['blurb'], r'[<>]'); self.assertNotIn('/home/', (ROOT / f / 'film.py').read_text())
                continue
            S = load(ROOT / f / 'script.py').S
            with self.subTest(film=f):
                self.assertEqual({s[0] for s in S}, set(M['chapters'])); self.assertTrue(10 <= len(S) <= 18)
                self.assertLessEqual(sum(len(voice.chapter_text(l).encode()) for _, _, l in S), 12500)
                self.assertTrue(5 <= len(M['title']) <= 95 and len(M['sources']) >= 5 and len(M['tags']) >= 8)
                self.assertIsNone(S[0][1]); self.assertIsNone(S[-1][1]); self.assertGreaterEqual(S[-1][2][-1][2], 5)
                text = ' '.join(a + (b or '') for _, _, l in S for a, b, _ in l); self.assertNotRegex(text, r'[çğıöşüÇĞİÖŞÜ<>]')
                src = ''.join(p.read_text() for p in (ROOT / f).glob('*.py')); self.assertNotIn('/home/', src)
                for n in ('music.py', 'cover.py'): self.assertTrue((ROOT / f / n).exists())
                for s in S: self.assertRegex(src, rf'def {s[0]}\(x, ?t, ?q, ?D\)')


if __name__ == '__main__': unittest.main()
