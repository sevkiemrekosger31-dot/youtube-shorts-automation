"""Narration order, limits and word times with fake HTTP. No provider is contacted."""
import base64, contextlib, json, os, tempfile, types, unittest
from datetime import date
from io import BytesIO, StringIO
from pathlib import Path
from unittest.mock import patch

import numpy as np
from scipy.io import wavfile

import film
import vault

KEYS = dict(FISH_API_KEY='fish', FISH_VOICE_ID='owner', OPENAI_API_KEY='openai', FISH_MODEL='')
BEFORE, AFTER = date(2027, 1, 5), date(2027, 1, 6)


def tone(seconds, rate=24000):
    out = BytesIO()
    wavfile.write(out, rate, (np.sin(np.arange(int(seconds*rate))*2*np.pi*180/rate)*9000).astype('int16'))
    return out.getvalue()


def words_of(d):
    return ' '.join(line for _, line in d['scenes']).split()


class Reply:
    def __init__(self, status=200, content=b'', rows=()):
        self.status_code, self.ok, self.content, self.rows = status, status < 400, content, rows

    def iter_lines(self):
        return iter(self.rows)


def timed(d, seconds=50, words=None):
    """The event stream of the endpoint with word times: audio in two chunks, each with its own offset."""
    words = words or words_of(d)
    step = seconds/len(words)
    half = len(words)//2
    audio = tone(seconds)
    rows = []
    for n, (part, sound) in enumerate(((words[:half], audio[:len(audio)//2]), (words[half:], audio[len(audio)//2:]))):
        segs = [dict(text=w, start=i*step, end=(i+.8)*step) for i, w in enumerate(part)]
        rows.append(b'data: '+json.dumps(dict(audio_base64=base64.b64encode(sound).decode(), chunk_seq=n,
                    chunk_audio_offset_sec=n*half*step, alignment=dict(segments=segs))).encode())
    return Reply(rows=rows)


class Voice(unittest.TestCase):
    def setUp(self):
        self.log = self.enterContext(contextlib.redirect_stdout(StringIO()))
        self.enterContext(contextlib.chdir(self.enterContext(tempfile.TemporaryDirectory())))
        self.enterContext(patch.dict(os.environ, KEYS))
        self.local = self.enterContext(patch.object(film, 'local', side_effect=RuntimeError('no model here')))
        self.d = vault.short('Hoover Dam · thick at the bottom')

    def run_voice(self, replies, today=BEFORE):
        class Day(date):
            @classmethod
            def today(cls):
                return today
        with patch('film.date', Day), patch('film.requests.post', side_effect=replies) as post:
            film.voice(self.d)
        return post

    def test_order(self):
        self.assertEqual(film.order(BEFORE), ['local'] + ['fish-timed', 'openai'])
        self.assertEqual(film.order(AFTER), ['local'] + ['fish-timed', 'fish-plain'])
        with patch.dict(os.environ, FISH_API_KEY=''):
            self.assertEqual(film.order(BEFORE), ['local'] + ['openai'])
            self.assertEqual(film.order(AFTER), ['local'])
        with patch.dict(os.environ, OPENAI_API_KEY=''):
            self.assertEqual(film.order(BEFORE), ['local'] + ['fish-timed', 'fish-plain'])

    def test_the_free_narrator_comes_first(self):
        words = words_of(self.d)
        self.local.side_effect = None
        self.local.return_value = tone(50), [[i*50/len(words), (i+.8)*50/len(words), w] for i, w in enumerate(words)]
        self.assertEqual(self.run_voice([]).call_count, 0)
        self.assertIn('about 0.000 USD', self.log.getvalue())
        with patch.dict('sys.modules', {'faster_whisper': None}):
            film.sound(self.d)
        self.assertEqual(json.loads(Path('clock.json').read_text())['words'], words)

    def test_fish_with_word_times_needs_no_local_alignment(self):
        post = self.run_voice([timed(self.d)])
        self.assertEqual(post.call_count, 1)
        self.assertTrue(post.call_args.args[0].endswith('/with-timestamp'))
        self.assertEqual(post.call_args.kwargs['headers']['model'], 's3-pro')
        self.assertEqual(post.call_args.kwargs['json']['reference_id'], 'owner')
        self.assertIn('USD', self.log.getvalue())
        self.assertEqual(wavfile.read('voice.wav')[0], 48000)
        with patch.dict('sys.modules', {'faster_whisper': None}):       # importing it would fail
            film.sound(self.d)
        clock = json.loads(Path('clock.json').read_text())
        n = len(words_of(self.d))
        self.assertEqual((len(clock['words']), clock['fps'], len(clock['times'])), (n, 30, len(self.d['scenes'])+1))
        self.assertEqual(clock['starts'], sorted(clock['starts']))
        self.assertLess(max(abs(s-50*i/n) for i, s in enumerate(clock['starts'][:-1])), .1)
        self.assertEqual(wavfile.read('mix.wav')[0], 48000)

    def test_free_model_setting_does_not_downgrade_the_voice(self):
        for value, model in (('s3-pro-free', 's3-pro'), ('s4-pro', 's4-pro')):
            with patch.dict(os.environ, FISH_MODEL=value):
                self.assertEqual(self.run_voice([timed(self.d)]).call_args.kwargs['headers']['model'], model)

    def test_openai_only_before_it_closes(self):
        post = self.run_voice([Reply(503), Reply(content=tone(50))])
        self.assertEqual([c.args[0].split('/')[2] for c in post.call_args_list], ['api.fish.audio', 'api.openai.com'])
        self.assertFalse(Path('voice.json').exists())
        post = self.run_voice([Reply(503), Reply(content=tone(50))], AFTER)
        self.assertEqual([c.args[0].split('/')[2] for c in post.call_args_list], ['api.fish.audio']*2)
        self.assertTrue(post.call_args.args[0].endswith('/v1/tts'))

    def test_never_more_than_two_paid_requests(self):
        for today in (BEFORE, AFTER):
            with self.assertRaises(RuntimeError):
                self.run_voice([Reply(500), Reply(500)], today)      # a third request would raise StopIteration
            self.assertEqual(film.VOICE_REQUESTS, 2)

    def test_wrong_words_are_not_used(self):
        post = self.run_voice([timed(self.d, words=['something', 'else']*70), Reply(content=tone(50))])
        self.assertEqual(post.call_count, 2)
        self.assertFalse(Path('voice.json').exists())

    def test_whisper_is_the_spare_aligner(self):
        self.run_voice([Reply(503), Reply(content=tone(50))])
        words = words_of(self.d)
        heard = [types.SimpleNamespace(word=w, start=i*50/len(words)) for i, w in enumerate(words)]

        class Local:
            def __init__(self, *a, **k): pass
            def transcribe(self, y, **k):
                assert abs(len(y)/16000-50) < .5
                return [types.SimpleNamespace(words=heard)], None
        with patch.dict('sys.modules', {'faster_whisper': types.SimpleNamespace(WhisperModel=Local)}):
            film.sound(self.d)
        self.assertEqual(json.loads(Path('clock.json').read_text())['words'], words)

    def test_one_minute_limit(self):
        self.run_voice([timed(self.d, 64)])
        film.sound(self.d)                     # a little too long: same pitch, slightly faster
        clock = json.loads(Path('clock.json').read_text())
        self.assertLess(clock['times'][-1], 61)
        self.assertLess(clock['starts'][-2], 60)
        self.run_voice([timed(self.d, 75)])
        with self.assertRaises(ValueError):
            film.sound(self.d)


if __name__ == '__main__':
    unittest.main()
