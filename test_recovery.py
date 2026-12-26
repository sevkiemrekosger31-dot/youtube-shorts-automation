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
import json
import vault


def fixture():
    """A realistic draft in the current format, with evidence that the tests hand to the planner."""
    d=json.loads(json.dumps(vault.short('Three Gorges Dam · an elevator for ships')))
    d.update(verified=True,support=['steam pushes a piston','energy stored in the flywheel','a piston inside a cylinder'])
    return d


def topic(n):
    return dict(id=str(n),structure='Example '+str(n),angle='test',theme='Example '+str(n)+' · test',hook='h',facts='f',why='w',
                source='https://example.org',proof=[],kind='World')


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
        with patch.object(research,'topics',return_value=[topic(1),topic(2),topic(3)]), \
             patch.object(research,'page',return_value=('url','body',{})), \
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
        # These tests are about the paid writer. It only runs when no prepared Short is left.
        self.enterContext(patch.object(research,'prepared',return_value=[]))
        self.enterContext(patch.dict(os.environ,SHORTS_WRITER='api'))

    def test_paid_writer_is_off_by_default(self):
        with patch.dict(os.environ,SHORTS_WRITER=''), patch.object(research,'attempt',side_effect=AssertionError('paid')), \
             patch.object(research,'page',side_effect=AssertionError('fetch')):
            self.assertIn(research.episode([])['theme'],vault.SHORTS)

    def test_valid_plan_does_not_use_reserve(self):
        for category in research.catalog:
            d=fixture()
            with patch.object(research,'topics',return_value=[]), \
                 patch.object(research,'queue',return_value=(category,['Example'])), \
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
        for name in (*(None for _ in vault.SHORTS),'Washington Monument','Taj Mahal','Steam engine',*featured.FILMS):
            d=research.standby(history)
            self.assertNotIn(d['theme'],[h['theme'] for h in history])
            if name:self.assertEqual(d['theme'],name)
            else:self.assertIn(d['theme'],vault.SHORTS)
            low,high=(15,21) if name else (9,12)
            name=d['theme']
            self.assertEqual(d['format'],'Build')
            self.assertTrue(low<=len(d['scenes'])<=high)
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
        with tempfile.TemporaryDirectory() as td, chdir(td), patch.object(research,'topics',return_value=[]), \
                patch.object(research,'ask',side_effect=AssertionError):
            for hour,utc,kind in [(8,'2026-12-20T13:00:00Z','Build'),(19,'2026-12-21T00:00:00Z','Mechanism')]:
                with patch.dict(os.environ,GITHUB_EVENT_NAME='schedule',GITHUB_RUN_ID='1',
                                CRON=f'0 {hour} * * *',START=utc):
                    Path('slot').write_text(plan.slot())
                    d=research.episode(history)
                    self.assertEqual(d['category'],kind)
                    self.assertNotIn(d['theme'],[h['theme'] for h in history])
                    history.append(dict(series='kv-doc',theme=d['theme'],status='uploaded'))

    def test_reject_bad_animation(self):
        for bad in (dict(verified=False),dict(view='x'),dict(focus=-1),dict(scenes=[]),dict(size=['tall',3]),
                    dict(title='<tag>'),dict(steps=[['trace',0]]*7)):
            data=fixture()
            data.update(bad)
            with self.assertRaises(sequence.SequenceError):
                sequence.validate(data)
        for op in (['spin',1],['flow',1],['trace',9],['raise',['script','steel',25,300,235,70]],
                   ['raise',['block','steel',25,300,-235,70]],['lift',['beam','steel',250,350,290,60,3,1000]]):
            data=fixture()
            data['steps'][3]=op
            with self.assertRaises(sequence.SequenceError):
                sequence.validate(data)
        # Hook without a question, a number early, one question only, and a last line that loops back.
        for index,line in ((0,'Can a three-thousand-ton ship ride an elevator in China?'),(0,'Ships ride.'),
                           (3,'Between them, what holds a steel tub full of water?'),
                           (9,'Subscribe for more!'),(9,'Nobody expected that to work so well.')):
            data=fixture()
            data['scenes'][index][1]=line
            with self.assertRaises(sequence.SequenceError):
                sequence.validate(data)
        long=fixture()
        long['scenes'][3][1]+=' '+' '.join(['and it is slow']*8)
        with self.assertRaises(sequence.SequenceError):
            sequence.validate(long)

    def test_animation(self):
        import numpy as np
        import film
        with tempfile.TemporaryDirectory() as td, chdir(td):
            previous=sys.modules.pop('art',None)
            try:
                data=[reviewed.story(k) for k in reviewed.BUILDERS]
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

    def test_answer_arrives_as_a_form(self):
        reply=dict(stop_reason='tool_use',content=[dict(type='tool_use',input=dict(notes='none',verified=True,
            changes=dict(takes='[["detail","the","reveal",0]]',title='New')))])
        self.assertEqual(research.parse_reply(reply),dict(verified=True,changes=dict(takes=[['detail','the','reveal',0]],title='New')))
        plain=lambda **form:research.parse_reply(dict(stop_reason='tool_use',content=[dict(type='tool_use',input=form)]))
        self.assertEqual(plain(notes='none',verified=True),dict(verified=True,changes={}))
        self.assertEqual(plain(verified=False),dict(verified=False))

    def test_failed_topic_never_costs_a_second_script(self):
        def paid(*args,**kwargs):
            research.spent.append(.02)
            raise sequence.SequenceError('insufficient evidence')
        self.addCleanup(research.spent.clear)
        with patch.object(research,'topics',return_value=[topic(1),topic(2)]), \
             patch.object(research,'page',return_value=('url','body',{})), \
             patch.object(research,'generate',side_effect=paid) as build:
            d=research.episode([])
        self.assertEqual(build.call_count,1)
        self.assertEqual(d['section'],'sequence')
        self.assertIn(d['theme'],vault.SHORTS)

    def test_topic_without_evidence_is_skipped_for_free(self):
        good=dict(fixture(),theme='Example 2 · test')
        def page(source,t):
            if t['id']=='1':raise sequence.SequenceError('evidence does not mention x')
            return 'url','body',{}
        with patch.object(research,'topics',return_value=[topic(1),topic(2)]), \
             patch.object(research,'page',side_effect=page), \
             patch.object(research,'generate',return_value=good) as build:
            self.assertIs(research.episode([]),good)
            build.assert_called_once()

    def test_call_limit_cache_and_cost_line(self):
        import io
        from unittest.mock import Mock
        reply=Mock(status_code=200)
        reply.json.return_value=dict(content=[dict(type='text',text='{"a":1}')],usage=dict(input_tokens=400,
            cache_creation_input_tokens=2000,cache_read_input_tokens=0,output_tokens=1000))
        busy=Mock(status_code=529)
        self.addCleanup(research.spent.clear)
        research.spent.clear()
        with patch.dict(os.environ,ANTHROPIC_API_KEY='test',CLAUDE_MODEL='claude-sonnet-4-6'), patch.object(research.time,'sleep'), \
                patch('research.requests.post',side_effect=[busy,reply,reply,reply]) as post, redirect_stdout(io.StringIO()) as log:
            self.assertEqual(research.ask('draft',shared='evidence'),dict(a=1))
            research.ask('check',shared='evidence')
            research.ask('check',shared='evidence')
            with self.assertRaises(research.PlanError):
                research.ask('fourth')
        self.assertEqual(post.call_count,4)
        blocks=post.call_args.kwargs['json']['messages'][0]['content']
        self.assertEqual([b['text'] for b in blocks],['evidence','check'])
        self.assertEqual(blocks[0]['cache_control'],{'type':'ephemeral'})
        self.assertEqual(post.call_args.kwargs['json']['tool_choice'],{'type':'tool','name':'save_short'})
        self.assertAlmostEqual(research.spent[0],(400*3+2000*3.75+1000*15)/1e6)
        self.assertIn('Claude call 3/3',log.getvalue())
        self.assertIn('USD',log.getvalue())

    def test_prepared_shorts_come_first_and_cost_nothing(self):
        history=[dict(theme='Hoover Dam · something',opening='a',last='b')]
        with patch.object(research,'prepared',side_effect=vault.ready), \
             patch.object(research,'page',side_effect=AssertionError('fetch')), \
             patch.object(research,'ask',side_effect=AssertionError('paid')):
            for _ in range(min(6,len(vault.SHORTS))):
                left=vault.ready(history)
                d=research.episode(history)
                self.assertEqual(d['theme'],left[0])
                recent=[h['theme'].split(' · ')[0] for h in history[-5:]]
                if any(t.split(' · ')[0] not in recent for t in left):
                    self.assertNotIn(d['theme'].split(' · ')[0],recent)
                history.append(dict(theme=d['theme'],title=d['title'],opening=d['scenes'][0][1],last=d['scenes'][-1][1]))
        for file in Path(vault.ROOT/'shorts').glob('*.py'):
            t=vault.BANK[file.stem]
            self.assertIn(t['structure']+' · '+t['angle'],vault.SHORTS)

    def test_topic_bank(self):
        rows=json.loads(research.BANK.read_text(encoding='utf-8'))
        self.assertGreaterEqual(len(rows),40)
        self.assertEqual(len({r['id'] for r in rows}),len(rows))
        self.assertEqual(len({(r['structure'],r['angle']) for r in rows}),len(rows))
        for r in rows:
            self.assertLessEqual({'id','structure','angle','hook','facts','why','source','proof','kind'},set(r))
            self.assertRegex(r['source'],r'^https://')
            self.assertIn(r['kind'],research.catalog)
            self.assertTrue(r['proof'])
            self.assertLess(len(r['hook'].split()),19)
            if 'film' in r:self.assertRegex(r['film'],r'^https://youtu\.be/[\w-]{11}$')
        # Used per angle: an old row about a structure does not block its other angles, a used angle never returns.
        with patch.dict(os.environ,GITHUB_RUN_ID=''):
            first=research.topics([])[0]
            again=research.topics([dict(theme=first['theme'],status='uploaded')])
            self.assertNotIn(first['theme'],[t['theme'] for t in again])
            self.assertIn(first['structure'],[t['structure'] for t in again])
            old=research.topics([dict(theme='Hoover Dam',status='uploaded')])
            self.assertEqual(len(old),len(rows))
            self.assertNotIn('Hoover Dam',[t['structure'] for t in old[:20]])
            history=[]
            for _ in range(20):
                t=research.topics(history)[0]
                self.assertNotIn(t['structure'],[h['theme'].split(' · ')[0] for h in history[-5:]])
                history.append(dict(theme=t['theme'],status='scheduled'))
        self.assertEqual(len(research.topics([dict(theme=t['theme']) for t in research.topics([])])),0)

    def test_evidence_is_short_and_on_topic(self):
        filler=['Paragraph %d talks about tourism, opening hours, films and the local restaurants near the site. '%i*6 for i in range(40)]
        key='The top may shift away from the sun by up to 18 cm because the metal on the side facing the sun expands.'
        text=filler[:20]+[key]+filler[20:]
        t=dict(hook='The Eiffel Tower leans away from the sun.',facts='7 inches',why='expands',angle='sun',proof=['18 cm|7 in'])
        body=research.evidence(text,t)
        self.assertIn(key,body)
        self.assertLessEqual(len(body),5600)
        self.assertLess(len(body),len('\n'.join(text))/3)
        self.assertLessEqual(len(research.evidence(text)),7500)
        html='<div class="mw-parser-output"><table class="infobox"><tr><th>Height</th><td>1,083 ft</td></tr></table>'+''.join('<p>%s</p>'%p for p in text)+'</div>'
        with patch.object(research,'get',return_value=type('R',(),dict(content=html.encode(),url='https://en.wikipedia.org/wiki/X'))()):
            url,body,_=research.page('X',t)
            self.assertIn('Height 1,083 ft',body)
            with self.assertRaises(sequence.SequenceError):
                research.page('X',dict(t,proof=['42 elephants']))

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

