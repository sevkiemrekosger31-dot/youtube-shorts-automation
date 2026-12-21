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
            sequence.check_detail(json.loads(json.dumps(d)))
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
            self.assertEqual(titles,set(featured.FILMS))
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
            sequence.generate('Mechanism','Demo','Steam pushes a piston. Energy stored in the flywheel.',
                              'https://example.org',ask)
            self.assertEqual(ask.call_count,2)
            self.assertIn('Repair this issue',ask.call_args.args[0])
            self.assertTrue(all(c.kwargs['max_tokens']==3000 for c in ask.call_args_list))

    def test_fabricated_evidence_cannot_pass(self):
        with patch('research.ask',return_value=fixture()) as ask:
            with self.assertRaises(sequence.SequenceError):
                sequence.generate('Mechanism','Demo','No actual support','https://example.org',ask)
            self.assertEqual(ask.call_count,2)

    def test_pending_theme_never_used(self):
        history=[dict(theme=k, status='reserved') for k in featured.FILMS]
        history.extend(dict(theme=k,status='uploaded') for k in reviewed.BUILDERS)
        with self.assertRaises(RuntimeError):
            research.standby(history)


if __name__=='__main__':
    unittest.main()
