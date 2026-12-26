"""Offline release simulation and screen-safe text checks, no cloud calls."""
from unittest import TestCase
from unittest.mock import patch
from pathlib import Path
from PIL import Image
import os, tempfile, contextlib
import featured, research
from test_studio import timeline
from theatre import phrases, lines_for, overlay_process


class Screen(TestCase):
    def test_caption_coverage(self):
        for theme in featured.FILMS:
            d=featured.build(theme)
            for _,line in d['scenes']:
                words=tuple(line.split())
                groups=phrases(words)
                self.assertEqual([i for a,b in groups for i in range(a,b)],list(range(len(words))))
                for a,b in groups:
                    px,lines=lines_for(words[a:b],1080)
                    self.assertGreaterEqual(px,40,(theme,words[a:b]))
                    self.assertLessEqual(len(lines),2)
                    self.assertTrue(all(length<=1080*.78 for start,end,length in lines))

    def test_words_visible_below_action(self):
        for theme in featured.FILMS:
            d=featured.build(theme)
            clock=timeline(d)
            for i in range(len(d['scenes'])):
                img=Image.new('RGBA',(360,640))
                overlay_process(img,d,clock,i,.42,3*i+1.26)
                x,y,r,b=img.getbbox()
                self.assertGreater(x,16)
                self.assertLess(r,314)
                self.assertGreater(y,390)
                self.assertLess(b,502)

    def test_scheduled_rotation(self):
        first=['Tower Bridge','Statue of Liberty','Cadillac Runabout and Tonneau',
               'Florence Cathedral','Espresso machine','Brooklyn Bridge','Gateway Arch',
               'Hoover Dam','Taj Mahal','Steam engine','Panama Canal','Empire State Building',
               'Phonograph','Petronas Towers','Wind turbine','Pont du Gard',
               'Golden Gate Bridge','Printing press']
        h=[dict(series='kv-doc',theme=name,status='uploaded') for name in first]
        with tempfile.TemporaryDirectory() as temp,contextlib.chdir(temp), \
             patch.object(research,'topics',return_value=[]), patch.object(research,'prepared',return_value=[]), patch.dict(os.environ,SHORTS_WRITER='api'), \
             patch.object(research,'page',side_effect=AssertionError), \
             patch.object(research,'ask',side_effect=AssertionError):
            for key,expected in [('23-19','Notre-Dame de Paris'),('24-08','Water turbine'),
                                 ('24-19','Channel Tunnel'),('25-08','Washington Monument')]:
                Path('slot').write_text('2026-12-'+key)
                d=research.episode(h)
                self.assertEqual(d['theme'],expected)
                h.append(dict(series='kv-doc',theme=expected,status='scheduled'))
