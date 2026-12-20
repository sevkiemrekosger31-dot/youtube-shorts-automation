"""Offline regression tests for the two planning failures and upload deduplication."""
from contextlib import redirect_stdout
from io import StringIO
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import plan
import research
import reserves


class Recovery(unittest.TestCase):
    def setUp(self):
        # Keep simulated model failures and upload markers out of production logs.
        self.messages=self.enterContext(redirect_stdout(StringIO()))

    def test_valid_plan_does_not_use_reserve(self):
        d=dict(reserves.empire(),verified=True)
        with patch.object(research,'queue',return_value=('USA',['Empire State Building'])), \
             patch.object(research,'page',return_value=('url','body',{})), \
             patch.object(research,'ask',side_effect=[d,d]) as model, \
             patch.object(research,'standby',side_effect=AssertionError('unexpected standby')):
            result=research.episode([])
            self.assertEqual(model.call_count,2)
            self.assertEqual(result['theme'],'Empire State Building')
            self.assertEqual(result['section'],'plan')

    def test_truncated_and_malformed(self):
        for reply in ({'stop_reason':'max_tokens'}, {'content':[{'type':'text','text':'{"title":'}]},
                      {'content':[{'type':'text','text':'{bad}'}]}):
            with self.assertRaises(research.PlanError):
                research.parse_reply(reply)

    def test_both_candidates_fail(self):
        for errors in ([ValueError(),ValueError()], [AssertionError(),ValueError()]):
            with patch.object(research,'queue',return_value=('USA',['Empire State Building','Gateway Arch','third'])), \
                 patch.object(research,'page',return_value=('url','body',{})), \
                 patch.object(research,'blueprint',side_effect=errors) as build:
                d=research.episode([])
                self.assertEqual(build.call_count, 2)
                self.assertEqual(d['theme'], 'Gateway Arch')
                self.assertEqual(d['section'], 'gateway')

    def test_used_and_pending_never_replayed(self):
        history=[]
        for theme in ('Gateway Arch','Empire State Building','Washington Monument'):
            story=reserves.standby(history)
            self.assertEqual(story['theme'],theme)
            self.assertTrue(story['sources'])
            self.assertTrue(90<=sum(len(line.split()) for _,line in story['scenes'])<=160)
            if story['section']=='plan':
                research.validate_plan(dict(story, verified=True))
            history.append(dict(theme=theme,status='reserved' if not history else 'uploaded'))
        with self.assertRaises(RuntimeError):
            reserves.standby(history)

    def test_normalization(self):
        d=dict(reserves.empire(),verified=True)
        d['parts'][0]=['0','247',735.0,226,31,'RECT','stone']
        d['scenes'][0]=dict(label='OPEN',speech=d['scenes'][0][1])
        scenes,parts,focus=research.validate_plan(d)
        self.assertEqual(parts[0],reserves.empire()['parts'][0])
        self.assertEqual(scenes[0][0],'OPEN')
        self.assertEqual(focus,2)

    def test_unsafe_or_unverified_rejected(self):
        for bad in [dict(verified=False),dict(verified='true'),dict(scenes=[]),dict(title='<tag>')]:
            d=dict(reserves.empire(),verified=True)
            d.update(bad)
            with self.assertRaises(research.PlanError):
                research.validate_plan(d)
        for index,value in [(1,10000),(3,False),(4,-4),(5,'script'),(7,50),(0,11)]:
            d=dict(reserves.empire(),verified=True)
            d['parts'][0][index]=value
            with self.assertRaises(research.PlanError):
                research.validate_plan(d)

    def test_rotation_and_reservation(self):
        with tempfile.TemporaryDirectory() as td, patch.dict(os.environ,GITHUB_OUTPUT=td+'/out'):
            with patch.object(Path,'exists',return_value=True), patch.object(Path,'read_text',side_effect=['2026-12-19-08','2026-12-19-19']):
                first,second=[research.queue([])[1][:2] for _ in range(2)]
            self.assertTrue(set(first).isdisjoint(second))
            with patch.object(plan,'read',return_value=[dict(slot='2026-12-19-19',status='reserved')]):
                plan.begin('2026-12-19-19')
            self.assertIn('skip=true',Path(td+'/out').read_text())


if __name__=='__main__':
    unittest.main()
