"""Offline contract tests for normal planning, reserve selection and speech."""
import os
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
import vault
from locks import panama
from test_recovery import fixture


class Narration(unittest.TestCase):
    def setUp(self):
        # These tests are about the older template Shorts, whatever lies on the hand-drawn shelf.
        p=patch('hand.queue',return_value=[]); p.start(); self.addCleanup(p.stop)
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
                patch.object(research,'topics',return_value=[]), patch.object(research,'prepared',return_value=[]), patch.dict(os.environ,SHORTS_WRITER='api'), \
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
            self.assertEqual(titles|{alternate['theme']},set(featured.FILMS)-{'Safety bicycle','Stone arch'})
            used=history+[dict(theme=k) for k in vault.SHORTS]
            self.assertEqual(research.standby(used)['theme'],'Washington Monument')

    def test_recovery_rotation_and_exhaustion(self):
        # Same input as the last published slot, independent of future ledgers.
        import release_clock
        catalog=['Tower Bridge','Statue of Liberty','Cadillac Runabout and Tonneau',
                 'Florence Cathedral','Espresso machine','Brooklyn Bridge','Gateway Arch',
                 'Hoover Dam','Taj Mahal','Steam engine','Panama Canal','Empire State Building',
                 'Phonograph','Petronas Towers','Wind turbine','Pont du Gard','Golden Gate Bridge',
                 'Printing press','Notre-Dame de Paris','Water turbine','Channel Tunnel','Washington Monument']
        history=[dict(series='kv-doc',status='uploaded',theme=name) for name in catalog]
        with tempfile.TemporaryDirectory() as tmp, contextlib.chdir(tmp), \
                patch('film.read',return_value=history), patch('sys.argv',['film.py','plan']), \
                patch.object(research, 'topics', return_value=[]), patch.object(research,'prepared',return_value=[]), patch.dict(os.environ,SHORTS_WRITER='api'), \
                patch.object(research, 'page', side_effect=AssertionError), \
                patch.object(research, 'ask', side_effect=AssertionError):
            for hour, expected in [('08','Safety bicycle'),('19','Stone arch')]:
                key='2026-12-26-'+hour
                Path('slot').write_text(key)
                self.assertEqual(release_clock.current(release_clock.target(key)),key)
                film.plan()
                d=json.loads(Path('episode.json').read_text())
                sequence.check_release(d)
                self.assertEqual(d['theme'],expected)
                self.assertEqual(d['category'],research.queue(history)[0])
                self.assertGreaterEqual(len(d['sources']),2)
                self.assertNotIn('shots',d)
                history.append(dict(series='kv-doc',theme=expected,slot=key,status='uploaded'))
            for _ in vault.SHORTS:
                name=research.standby(history)['theme']
                self.assertIn(name,vault.SHORTS)
                self.assertNotIn(name,[h['theme'] for h in history])
                history.append(dict(theme=name,status='uploaded'))
            with self.assertRaises(RuntimeError):
                research.standby(history)

    def test_chain_pitch_and_top_run(self):
        import math
        from chain_drive import route, BIG, R, PITCH, L, LOOP, N
        self.assertAlmostEqual(math.tau*R,12*PITCH)
        self.assertAlmostEqual(math.tau*BIG,24*PITCH)
        self.assertGreater(route(L*.75)[0],route(L*.25)[0])
        self.assertEqual(route(LOOP),route(0))
        for i in range(5*N):
            a=i*PITCH/5
            self.assertAlmostEqual(math.dist(route(a),route(a+PITCH)),PITCH,delta=.013*PITCH)

    def test_compact_review_must_verify_all_geometry_cues_and_evidence(self):
        d=fixture()
        d.pop('verified')
        d['takes']=[[*shot,action,*(v if type(v)==int else ' '.join(map(str,v)) for v in parts)]
                    for shot,(action,*parts) in zip(d.pop('shot_plan'),d.pop('steps'))]
        source='Steam pushes a piston. Energy stored in the flywheel. A piston inside a cylinder.'
        def run(review):
            with patch('research.ask',side_effect=[d,review,review]) as ask:
                try:
                    return sequence.generate('Mechanism','Demo',source,'https://example.org',ask)
                finally:
                    # A third request only repairs a format rule after the facts were approved.
                    calls=3 if review.get('verified') is True and review.get('changes') and 'title' not in review['changes'] else 2
                    self.assertLessEqual(ask.call_count,calls)
                    self.assertEqual({c.kwargs['max_tokens'] for c in ask.call_args_list},{3600})
        good=run(dict(verified=True,changes={'title':'How a tub of water lifts a ship'}))
        self.assertEqual(good['title'],'How a tub of water lifts a ship')
        self.assertEqual(good['steps'],sequence.validate(fixture())['steps'])
        for bad in [dict(verified=False,changes={}),dict(verified='true',changes={}),dict(verified=True),
                    dict(verified=True,changes={'support':['unrelated']*3}),
                    dict(verified=True,changes={'explanation':{}}),
                    dict(verified=True,changes={'sources':['https://example.org']}),
                    dict(verified=True,changes={'takes':d['takes'][:-1]}),
                    dict(verified=True,changes={'takes':[['detail','bad cue','fit','beam steel 0 0 0 0']]*10})]:
            with self.assertRaises(sequence.SequenceError):
                run(bad)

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
            self.assertTrue(all(c.kwargs['max_tokens']<=3600 for c in ask.call_args_list))

    def test_fabricated_evidence_cannot_pass(self):
        with patch('research.ask',return_value=fixture()) as ask:
            with self.assertRaises(sequence.SequenceError):
                sequence.generate('Mechanism','Demo','No actual support','https://example.org',ask)
            self.assertEqual(ask.call_count,2)

    def test_shot_plan_is_mandatory_and_audible(self):
        d=fixture()
        good=sequence.validate(d)
        self.assertEqual(len(good['shot_plan']),7)
        for bad in ([], [['follow','invented phrase']]*7,
                    [['follow',d['scenes'][j+2][1].split()[0]] for j in range(7)]):
            broken=copy.deepcopy(d)
            broken['shot_plan']=bad
            with self.assertRaises(sequence.SequenceError):
                sequence.validate(broken)

    def test_harmless_slips_are_repaired_but_words_are_not(self):
        d=fixture()
        d['shot_plan'][1]=['zoom','words nobody says']
        d['steps'][0][1]=['block','concrete','104','338','46','700',2,466]
        d['steps'][6][0]='flow'
        before=copy.deepcopy(d['scenes'])
        with self.assertRaises(sequence.SequenceError):
            sequence.validate(d)
        fixed=sequence.tidy(d)
        self.assertEqual(sequence.validate(fixed)['scenes'],before)
        self.assertEqual(fixed['steps'][6][0],'fit')
        for key in ('scenes','explanation','support','title'):
            self.assertEqual(fixed[key],d[key])

    def test_prompt_is_short_and_carries_the_angle(self):
        t=dict(hook='A hook.',facts='Two facts.',why='One reason.',theme='X · y',film='https://youtu.be/G0_U4iW9P-I')
        text=sequence.rulebook('World','Demo','',t)
        self.assertLess(len(text),4800)
        for part in ('A hook.','Two facts.','One reason.','9 to 12 pairs'):
            self.assertIn(part,text)
        d=fixture()
        source='Steam pushes a piston. Energy stored in the flywheel. A piston inside a cylinder.'
        with patch('research.ask',side_effect=[d,dict(verified=True,changes={})]) as ask:
            # A review may confirm without repeating the script.
            draft=dict(d)
            out=sequence.generate('Mechanism','Demo',source,'https://example.org',ask,t)
        self.assertEqual((out['theme'],out['film']),('X · y',t['film']))
        self.assertEqual(ask.call_args_list[0].kwargs['shared'],ask.call_args_list[1].kwargs['shared'])
        self.assertIn(source,ask.call_args.kwargs['shared'])

    def test_progress_and_action_clock(self):
        from director import speech_phase
        clock=dict(times=[0,4],idx=[0,4],words=['First','then','push','down'],
                   starts=[0,.8,2.0,2.7,4])
        self.assertEqual(speech_phase(clock,0,.8,'push down'),0)
        self.assertGreater(speech_phase(clock,0,2.6,'push down'),0)
        self.assertEqual(speech_phase(clock,0,3.95,'push down'),1)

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

    def test_description_links_the_long_film(self):
        import youtube
        from specials import episode
        d=episode('burj-khalifa')
        text=youtube.description(d)
        self.assertIn('\nFull film: https://youtu.be/G0_U4iW9P-I\n',text)
        self.assertNotIn('Full film',youtube.description(dict(d,film='https://example.org/x')))
        self.assertNotIn('Full film',youtube.description(vault.short(next(iter(vault.SHORTS)))))

    def test_named_episode_is_free_and_only_manual(self):
        from specials import EPISODES
        with tempfile.TemporaryDirectory() as temp, contextlib.chdir(temp), patch('film.read',return_value=[]), \
                patch('sys.argv',['film.py','plan']), patch.object(research,'ask',side_effect=AssertionError), \
                patch.object(research,'page',side_effect=AssertionError):
            for name in EPISODES:
                with patch.dict('os.environ',EPISODE=name,PUBLISH='false'):
                    film.plan()
                d=json.loads(Path('episode.json').read_text())
                self.assertEqual(d['section'],'cutaway')
                with patch('film.read',return_value=[dict(theme=d['theme'])]), \
                        patch.dict('os.environ',EPISODE=name,PUBLISH='true'), self.assertRaises(RuntimeError):
                    film.plan()
            with patch.dict('os.environ',EPISODE='../x'), self.assertRaises(ValueError):
                film.plan()
        words=' '.join(line for _,line in d['scenes'])
        for fact in ('hundred and ninety-four','five feet across','hundred and fifty feet long','three thousand metric tons','more than six thousand','four hundred and sixty feet'):
            self.assertIn(fact,words)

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
        history.extend(dict(theme=k,status='uploaded') for k in (*reviewed.BUILDERS,*vault.SHORTS))
        with self.assertRaises(RuntimeError):
            research.standby(history)


if __name__=='__main__':
    unittest.main()

