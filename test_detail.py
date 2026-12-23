"""Offline contract tests for normal planning, reserve selection and speech."""
import contextlib
import copy
from io import StringIO
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import featured
import film
import research
import reviewed
import sequence
from locks import panama
from test_recovery import fixture


class Narration(unittest.TestCase):
    def setUp(self):
        self.enterContext(contextlib.redirect_stdout(StringIO()))

    def test_directed_and_standby(self):
        for d in [panama()]+[reviewed.story(k) for k in reviewed.BUILDERS]+[
                featured.build(k) for k in featured.FILMS]:
            self.assertTrue(d['sources'])
            sequence.check_release(json.loads(json.dumps(d)))
        self.assertNotIn('Empire State Building',reviewed.BUILDERS)

    def test_real_planner_eight_windows_without_text_or_image_requests(self):
        history=[dict(series='kv-doc',status='uploaded',theme=name) for name in (
          'Tower Bridge','Statue of Liberty','Cadillac Runabout and Tonneau','Florence Cathedral',
          'Espresso machine','Brooklyn Bridge','Gateway Arch','Hoover Dam','Taj Mahal',
          'Steam engine','Panama Canal','Empire State Building')]
        with tempfile.TemporaryDirectory() as temp, contextlib.chdir(temp), \
                patch('film.read',return_value=history), patch('sys.argv',['film.py','plan']), \
                patch.object(research,'page',side_effect=AssertionError('unexpected fetch')), \
                patch.object(research,'ask',side_effect=AssertionError('unexpected paid generation')):
            titles=set()
            for i in range(8):
                slot='2026-12-%02d-%s'%(21+(i+1)//2,'19' if i%2==0 else '08')
                Path('slot').write_text(slot)
                film.plan()
                d=json.loads(Path('episode.json').read_text())
                sequence.check_detail(d)
                self.assertEqual(d['section'],'study')
                self.assertNotIn('shots',d)
                self.assertEqual(d['category'],research.queue(history)[0])
                titles.add(d['theme'])
                history.append(dict(theme=d['theme'],series='kv-doc',slot=slot,status='uploaded'))
            self.assertEqual(len(titles),8)
            self.assertLess(titles,set(featured.FILMS))
            Path('slot').write_text('2026-12-25-19')
            film.plan()
            alternate=json.loads(Path('episode.json').read_text())
            self.assertEqual(alternate['category'],'World')
            self.assertEqual(titles|{alternate['theme']},set(featured.FILMS))
            self.assertEqual(research.standby(history)['theme'],'Washington Monument')

    def test_shallow_script_cannot_reach_paid_voice(self):
        with patch('film.requests.post') as api:
            for i in (5,8,9,10,11,14):
                d=panama()
                d['scenes'][i]=['THE LABEL HAS FACTS','Now watch the next piece slide into place.']
                with self.assertRaises(sequence.SequenceError):
                    film.voice(d)
            api.assert_not_called()

    def test_invalid_metadata_or_filler(self):
        for field,bad in [('risk','something entirely invented'), ('links',[]),
                          ('payoff','you just built'),('links',[['a big','mystery here']]*2)]:
            d=panama()
            d['explanation'][field]=bad
            with self.assertRaises(sequence.SequenceError):
                sequence.check_detail(d)
        d=panama()
        d['scenes'][4][1]='The whole thing just works like magic.'
        with self.assertRaises(sequence.SequenceError):
            sequence.check_detail(d)

    def test_review_repairs_draft_within_same_two_calls(self):
        d=fixture()
        bad=copy.deepcopy(d)
        bad.pop('explanation')
        with patch('research.ask',side_effect=[bad,d]) as ask:
            sequence.generate('Mechanism','Demo','Steam pushes a piston. Energy stored in the flywheel. A piston inside a cylinder.',
                              'https://example.org',ask)
            self.assertEqual(ask.call_count,2)
            self.assertIn('Repair this issue',ask.call_args.args[0])
            self.assertTrue(all(c.kwargs['max_tokens']==3000 for c in ask.call_args_list))

    def test_fabricated_evidence_cannot_pass(self):
        with patch('research.ask',return_value=fixture()) as ask:
            with self.assertRaises(sequence.SequenceError):
                sequence.generate('Mechanism','Demo','No actual support','https://example.org',ask)
            self.assertEqual(ask.call_count,2)

    def test_shot_plan_is_mandatory_and_audible(self):
        d=fixture()
        good=sequence.validate(d)
        self.assertEqual(len(good['shot_plan']),10)
        for bad in ([], [['follow','invented phrase']]*10,
                    [['follow',d['scenes'][j+3][1].split()[0]] for j in range(10)]):
            broken=copy.deepcopy(d)
            broken['shot_plan']=bad
            with self.assertRaises(sequence.SequenceError):
                sequence.validate(broken)

    def test_progress_and_action_clock(self):
        from director import speech_phase,stage_progress
        clock=dict(times=[0,4],idx=[0,4],words=['First','then','push','down'],
                   starts=[0,.8,2.0,2.7,4])
        self.assertEqual(speech_phase(clock,0,.8,'push down'),0)
        self.assertGreater(speech_phase(clock,0,2.6,'push down'),0)
        self.assertEqual(speech_phase(clock,0,3.95,'push down'),1)
        values=[stage_progress(j,.5)[1] for j in range(15)]
        self.assertEqual(values,sorted(values))
        self.assertEqual(values[-1],1)

    def test_release_rejects_skipped_installation_before_paid_voice(self):
        d=featured.build('Wind turbine')
        self.assertGreater(len(d['scenes']),15)
        self.assertGreater(sum(len(line.split()) for _,line in d['scenes']),280)
        with patch('film.requests.post') as api:
            old=copy.deepcopy(d)
            del old['explanation']['setup']
            with self.assertRaises(sequence.SequenceError):
                film.voice(old)
            d['scenes'][5][1]='Put that part in place and keep building.'
            with self.assertRaises(sequence.SequenceError):
                film.voice(d)
            api.assert_not_called()

    def test_extended_generic_camera_process(self):
        from test_studio import check
        d=fixture()
        # Two extra independent process shots, immediately before the result.
        d['scenes'][13:13]=[
            ['MOTION TRANSFER','Trace the connected wheel and see how it carries the turning motion.'],
            ['THE WHEEL','Observe the spinning wheel as it keeps moving with the shaft.']]
        d['steps'] += [['trace',6],['spin',7]]
        d['shot_plan'] += [['section','Trace the connected wheel'],['detail','spinning wheel']]
        d.update(sequence.validate(d),section='sequence',theme='Extended test')
        sequence.check_release(d)
        self.assertEqual(len(d['steps']),12)
        self.assertNotIn('congratulations',d['scenes'][-2][1].lower())
        check(d)
        from director import stage_progress
        self.assertEqual(stage_progress(len(d['scenes'])-2,.5,len(d['scenes']))[1:],(1.,12))

    def test_long_recording_is_not_trimmed(self):
        # Route the real timing and sound-mix path through a deterministic
        # speech-clock substitute, so no voice provider or model is contacted.
        import numpy as np
        import types
        from scipy.io import wavfile
        d=featured.build('Wind turbine')
        words=' '.join(line for _,line in d['scenes']).split()
        seconds=126
        rate=24000
        sample=(np.sin(np.arange(seconds*rate)*2*np.pi*220/rate)*4000).astype('int16')
        heard=[types.SimpleNamespace(word=w,start=i*seconds/len(words)) for i,w in enumerate(words)]
        class LocalWhisper:
            def __init__(self,*args,**kwargs):pass
            def transcribe(self,*args,**kwargs):
                return [types.SimpleNamespace(words=heard)],None
        with tempfile.TemporaryDirectory() as temp, contextlib.chdir(temp), \
                patch.dict('sys.modules',{'faster_whisper':types.SimpleNamespace(WhisperModel=LocalWhisper)}), \
                patch('film.requests.post') as api:
            wavfile.write('voice.wav',rate,sample)
            film.sound(d)
            clock=json.loads(Path('clock.json').read_text())
            self.assertEqual(clock['words'],words)
            self.assertEqual(len(clock['times']),len(d['scenes'])+1)
            self.assertGreater(clock['times'][-1],126)
            self.assertLess(clock['times'][-1],127)
            self.assertEqual(clock['frames'],round(clock['times'][-1]*24))
            self.assertGreaterEqual(wavfile.read('mix.wav')[1].shape[0]/rate,126)
            api.assert_not_called()

    def test_pending_theme_never_used(self):
        history=[dict(theme=k, status='reserved') for k in featured.FILMS]
        history.extend(dict(theme=k,status='uploaded') for k in reviewed.BUILDERS)
        with self.assertRaises(RuntimeError):
            research.standby(history)


if __name__=='__main__':
    unittest.main()

