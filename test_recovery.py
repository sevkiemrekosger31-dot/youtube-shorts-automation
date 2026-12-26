"""Offline regression tests for the two planning failures and upload deduplication."""
from contextlib import redirect_stdout, chdir
from io import StringIO
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import plan
import research
import reserves
import reviewed
import featured
import sequence
import sys
import importlib


def fixture():
    d = reviewed.steam()
    d.update(view='bench', focus=9, verified=True, steps=[
        ['fit',['block','steel',160,690,400,55]],
        ['raise',['piston','brass',265,280,135,204]],
        ['flow',['tube','copper',82,296,183,23]],
        ['slide',['beam','steel',310,475,20,104]],
        ['pump',1],
        ['lower',['panel','slate',275,520,90,30]],
        ['spin',['wheel','brass',206,510,206,206]],
        ['lift',['gear','steel',409,574,118,118]],
        ['spin',7],
        ['trace',6]])
    d['shot_plan']=[
        [mode,d['scenes'][j+3][1].split()[0]] for j,mode in enumerate(
        ('establish','follow','section','detail','follow','section','detail','overhead','detail','follow'))]
    d['support']=['steam pushes a piston','energy stored in the flywheel','a piston inside a cylinder']
    return d


class Recovery(unittest.TestCase):
    def test_description_uses_only_this_build(self):
        d = reserves.gateway()
        self.assertEqual(sequence.episode_intro(d), d['plot'])
        for bad in (None, '  ', '#Shorts', 'Follow the creation of a book at a medieval monastery.'):
            d['plot'] = bad
            self.assertEqual(sequence.episode_intro(d), ' '.join(line for _,line in d['scenes'][:3]))

    def test_recycled_puzzle_falls_through_inside_existing_budget(self):
        cut=fixture()
        prior=dict(title="Old title",opening=cut['scenes'][0][1].upper(),
                   last=cut['scenes'][-1][1]+'!',status='scheduled')
        other=dict(cut, title="Another subject", scenes=[["A","Can this part turn?"],["B","It turns."]])
        with patch.object(research,'queue',return_value=('USA',['Example','Other','Third'])), \
             patch.object(research,'page',return_value=('url','body',[])), \
             patch.object(research,'generate',side_effect=[cut,other]) as build:
            self.assertIs(research.episode([prior]),other)
            self.assertEqual(build.call_count,2)
        with self.assertRaises(research.PlanError):
            research.original_cut(cut,[dict(title=cut['title'].upper()+'!')])
        self.assertEqual(len({sequence.opening_direction(n) for n in research.catalog['USA'].split('|')}),5)

    def test_older_subjects_wait_for_fresh_ones(self):
        h=[dict(series='kv-doc',theme="Big Ben",status="uploaded")]
        h.extend(dict(series='kv-doc',theme=str(i),status='uploaded') for i in range(74))
        h.append(dict(theme='Colosseum',status='reserved'))
        kind, names=research.queue(h)
        self.assertEqual(kind,'World')
        self.assertNotIn('Colosseum',names)
        self.assertEqual(names[-1],"Big Ben")

    def setUp(self):
        # Keep simulated model failures and upload markers out of production logs.
        self.messages=self.enterContext(redirect_stdout(StringIO()))

    def test_valid_plan_does_not_use_reserve(self):
        for category in research.catalog:
            d=fixture()
            with patch.object(research,'queue',return_value=(category,['Example'])), \
                 patch.object(research,'page',return_value=('url','steam pushes a piston and energy stored in the flywheel and a piston inside a cylinder',{})), \
                 patch.object(research,'ask',side_effect=[d,d]) as model, \
                 patch.object(research,'media',side_effect=AssertionError('photo fallback')), \
                 patch.object(research,'standby',side_effect=AssertionError('unexpected standby')):
                result=research.episode([])
                self.assertEqual(model.call_count,2)
                self.assertEqual(result['category'],category)
                self.assertEqual(result['section'],'sequence')
                self.assertNotIn('shots',result)

    def test_all_automatic_reserves_match_format_and_skip_duplicates(self):
        history=[dict(theme='Hoover Dam',status='uploaded')]
        for name in ('Washington Monument','Taj Mahal','Steam engine',*featured.FILMS):
            d=research.standby(history)
            self.assertEqual(d['theme'],name)
            self.assertEqual(d['format'],'Build')
            self.assertTrue(15<=len(d['scenes'])<=21)
            self.assertNotIn('congratulations',d['scenes'][-2][1].lower())
            history.append(dict(theme=name,status='reserved'))
        with self.assertRaises(RuntimeError):
            research.standby(history)

    def test_current_format_against_hoover_reference(self):
        import json
        path=Path(__file__).parent/'specials/hoover/episode.json'
        d=json.loads(path.read_text())
        out=sequence.validate(dict(d,verified=True),custom=True)
        self.assertEqual(out['scenes'],d['scenes'])

    def test_scheduled_build_and_mechanism(self):
        # Reproduce slot selection independently from any future ledger changes.
        history=[dict(series='kv-doc',status='uploaded',theme=name) for name in
                 ('Tower Bridge','Statue of Liberty','Cadillac Runabout and Tonneau','Florence Cathedral',
                  'Espresso machine','Brooklyn Bridge','Gateway Arch','Hoover Dam')]
        with tempfile.TemporaryDirectory() as td, chdir(td), patch.object(research,'ask',side_effect=AssertionError):
            for hour,utc,name in [(8,'2026-12-20T13:00:00Z','Taj Mahal'),(19,'2026-12-21T00:00:00Z','Steam engine')]:
                with patch.dict(os.environ,GITHUB_EVENT_NAME='schedule',GITHUB_RUN_ID='1',
                                CRON=f'0 {hour} * * *',START=utc):
                    Path('slot').write_text(plan.slot())
                    d=research.episode(history)
                    self.assertEqual(d['theme'],name)
                    self.assertEqual(len(d['scenes']),15)
                    history.append(dict(series='kv-doc',theme=name,status='uploaded'))

    def test_reject_bad_animation(self):
        for bad in (dict(verified=False),dict(view='x'),dict(focus=-1),dict(scenes=[]),
                    dict(title='<tag>'),dict(steps=[['trace',0]]*10)):
            data=fixture()
            data.update(bad)
            with self.assertRaises(sequence.SequenceError):
                sequence.validate(data)
        for op in (['spin',0],['flow',1],['trace',9],['raise',['script','steel',25,300,235,70]],
                   ['lift',['beam','steel',250,350,290,60,3,1000]]):
            data=fixture()
            data['steps'][4]=op
            with self.assertRaises(sequence.SequenceError):
                sequence.validate(data)
        for index,line in ((13,'You made it.'),(14,'Subscribe for more!')):
            data=fixture()
            data['scenes'][index][1]=line
            with self.assertRaises(sequence.SequenceError):
                sequence.validate(data)

    def test_animation(self):
        import numpy as np
        import film
        with tempfile.TemporaryDirectory() as td, chdir(td):
            previous=sys.modules.pop('art',None)
            try:
                data=[reviewed.story(k) for k in reviewed.BUILDERS]
                data.append(dict(sequence.validate(fixture()),theme='Test',format='Build',section='sequence'))
                for d in data:
                    plan.write(d,'episode.json')
                    film.sound(d,True)
                    art=importlib.import_module('art')
                    for a,b in zip(art.times,art.times[1:]):
                        def sample(q):
                            surface=art.draw(a+q*(b-a))
                            buf=np.frombuffer(surface.get_data(),np.uint8).reshape(1280,720,4)
                            return buf[200:880:3,::3,:3].copy()
                        first,last=sample(.09),sample(.84)
                        self.assertGreater(first.std(),14)
                        self.assertGreater(np.count_nonzero(first!=last),90,(d['theme'],a))
                    sys.modules.pop('art')
            finally:
                sys.modules.pop('art',None)
                if previous is not None:
                    sys.modules['art']=previous

    def test_truncated_and_malformed(self):
        for reply in ({'stop_reason':'max_tokens'}, {'content':[{'type':'text','text':'{"title":'}]},
                      {'content':[{'type':'text','text':'{bad}'}]}):
            with self.assertRaises(research.PlanError):
                research.parse_reply(reply)

    def test_both_candidates_fail(self):
        for errors in ([ValueError(),ValueError()], [AssertionError(),ValueError()]):
            with patch.object(research,'queue',return_value=('USA',['Example','Another','third'])), \
                 patch.object(research,'page',return_value=('url','steam pushes a piston and energy stored in the flywheel and a piston inside a cylinder',{})), \
                 patch.object(research,'generate',side_effect=errors) as build:
                d=research.episode([])
                self.assertEqual(build.call_count, 2)
                self.assertEqual(d['theme'], 'Washington Monument')
                self.assertEqual(d['section'], 'obelisk')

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

