"""The film-style renderer: every shape, material, action and camera, the captions, and all hand-made Shorts."""
import copy, json, subprocess, sys, tempfile, unittest
from pathlib import Path

import numpy as np

import cutaway as cut
import film
import sequence
import vault
from captions import digits, phrases
from specials import EPISODES, episode

DRAFT = vault.short('Three Gorges Dam · an elevator for ships')


def movie(d):
    return cut.Movie(d, film.make_clock(d, *film.pace(d)))


def small(m, t, overlay=False):
    return m.pixels(t, overlay)[250:1160:4, 60:980:4, :3].astype(np.int16).copy()


def scene(shape, mat, act, mode='establish', view='land'):
    """One test film in which row 0 is the part under test, and row 1 looks at it again."""
    d = copy.deepcopy(DRAFT)
    size = dict(cable=(300, 300), wire=(300, 300), beam=(360, 46), truss=(420, 60), tube=(420, 60), arrow=(260, 90),
                hull=(420, 120), sag=(480, 200), hangers=(480, 200), piston=(150, 300), taper=(180, 420))
    w, h = size.get(shape, (240, 240))
    first = [act, [shape, mat, 340-w//2, 780-h, w, h, 1, 0]]
    d['steps'] = [first]+[['fit', ['block', 'steel', 60+60*i, 770, 30, 20, 1, 0]] for i in range(6)]
    d['shot_plan'] = [[mode, d['scenes'][i+2][1].split()[0]] for i in range(7)]
    d.update(view=view, focus=0)
    return d


class Drawing(unittest.TestCase):
    def differs(self, d, name, j=2):
        """The part is visible, and the picture moves while the line is spoken."""
        m = movie(d)
        a, b = m.k['times'][j:j+2]
        early, late, last = (small(m, a+(b-a)*q) for q in (.12, .7, .92))
        self.assertGreater(early.std(), 6, name+' blank')
        self.assertGreater((np.abs(late-early).max(axis=2) > 12).mean(), .004, name+' does not appear')
        self.assertGreater((np.abs(last-late).max(axis=2) > 6).mean(), .0002, name+' stands still')

    def test_every_shape(self):
        for shape in sequence.SHAPES:
            with self.subTest(shape):
                self.differs(scene(shape, 'steel', 'fit'), shape)

    def test_every_material(self):
        seen = set()
        for mat in sequence.MATERIALS:
            with self.subTest(mat):
                d = scene('block', mat, 'raise')
                self.differs(d, mat)
                m = movie(d)
                seen.add(small(m, m.k['times'][3]-.3).tobytes())
        self.assertEqual(len(seen), len(sequence.MATERIALS))

    def test_every_action(self):
        for act in sequence.ACTIONS:
            for shape in sequence.TARGETS.get(act, ('block',)):
                with self.subTest(act+' '+shape):
                    self.differs(scene(shape, 'steel', act), act+' '+shape)

    def test_every_camera_and_view(self):
        looks = {}
        for mode in sequence.CAMERAS:
            for view in sequence.VIEWS:
                with self.subTest(mode+' '+view):
                    d = scene('taper', 'concrete', 'raise', mode, view)
                    self.differs(d, mode+' '+view)
                    m = movie(d)
                    looks[mode, view] = small(m, m.k['times'][3]-.4)
        # Five cameras look different in every setting. Settings differ too, except on the drawing paper of a section.
        for (mode, view), look in looks.items():
            for (other, place), against in looks.items():
                if (view == place and mode != other) or (mode == other != 'section' and view != place):
                    self.assertGreater(np.abs(look-against).mean(), .15, (mode, view, other, place))

    def test_gears_mesh(self):
        d = scene('gear', 'brass', 'spin')
        d['steps'][1] = ['fit', ['gear', 'steel', 445, 600, 120, 120, 1, 0]]
        model = cut.Model(d, film.make_clock(d, *film.pace(d)))
        (a, _), (b, _) = model.gear.values()
        self.assertLess(a*b, 0)
        self.assertAlmostEqual(abs(b/a), cut.gear_teeth(120)/cut.gear_teeth(60))


class Films(unittest.TestCase):
    def all(self):
        return [vault.short(k) for k in vault.SHORTS]+[episode(k) for k in EPISODES]

    def test_scenes_are_filled_and_move(self):
        for d in self.all():
            m = movie(d)
            for j, (a, b) in enumerate(zip(m.k['times'], m.k['times'][1:])):
                p, q = (small(m, a+(b-a)*u) for u in (.2, .8))
                self.assertGreater(p.std(), 7, (d['theme'], j))
                self.assertGreater((np.abs(p-q).max(axis=2) > 8).mean(), .004, (d['theme'], j))

    def test_loop_returns_to_the_first_picture(self):
        for d in self.all():
            m = movie(d)
            first, last = small(m, 0), small(m, m.k['times'][-1]-1/30)
            middle = small(m, m.k['times'][5])
            self.assertLess(np.abs(first-last).mean(), .5*np.abs(first-middle).mean(), d['theme'])

    def test_text_stays_in_the_safe_area(self):
        for d in self.all():
            m = movie(d)
            size, rows = cut.hook_lines(d['scenes'][0][0])
            self.assertGreaterEqual(size, 90, d['scenes'][0][0])
            self.assertTrue(all(m.x.tw(r, size, 'an') <= 841 for r in rows))
            for j, (a, b) in enumerate(zip(m.k['times'], m.k['times'][1:])):
                for t in np.arange(a+.01, b, .3):
                    area = cut.caption(m.x, t, m.k, j)
                    if area:
                        self.assertGreaterEqual(area[0], 60)
                        self.assertLessEqual(area[2], 960)
                        self.assertGreaterEqual(area[1], 1180)
                        self.assertLessEqual(area[3], 1450)
                if isinstance(m.film, cut.Model) and 0 < j < m.film.last:
                    _, _, _, _, X, Y, w, h, _ = m.film.tag(m.x, j)
                    self.assertTrue(X >= 60 and X+w <= 965 and Y >= 300 and Y+h <= 1180, (d['theme'], j))

    def test_captions_show_digits(self):
        for text, want in (('a hundred and ninety-four concrete piles.', '194 concrete piles.'),
                           ('two thousand, seven hundred and seventeen feet', '2,717 feet'),
                           ('opened in nineteen thirty-six.', 'opened in 1936.'),
                           ('five feet across and about six thousand tons', 'five feet across and about 6,000 tons'),
                           ('forty-five and a half', 'forty-five and a half'), ('two million people', '2 million people')):
            got = digits(tuple(text.split()))
            self.assertEqual(' '.join(w for w, _, _ in got), want)
            self.assertEqual([i for _, a, b in got for i in range(a, b)], list(range(len(text.split()))))
        for d in self.all():
            for _, line in d['scenes']:
                shown = tuple(w for w, _, _ in digits(tuple(line.split())))
                self.assertEqual([i for a, b in phrases(shown) for i in range(a, b)], list(range(len(shown))))

    def test_film_fonts_are_used(self):
        out = subprocess.run([sys.executable, '-c', 'import cutaway as c; x=c.Cx(c.E.surf(9,9)); print(*(round(x.tw("BRIDGE 1234",100,k)) for k in ("an","b","sb","r")))'],
                             capture_output=True, text=True, check=True, cwd=Path(__file__).parent).stdout.split()
        self.assertEqual(len(set(out)), 4, out)       # a missing font would fall back to one width
        self.assertLess(int(out[0]), 540)

    def test_command_line_writes_raw_frames(self):
        d = vault.short('Hoover Dam · thick at the bottom')
        with tempfile.TemporaryDirectory() as temp:
            Path(temp, 'episode.json').write_text(json.dumps(d))
            Path(temp, 'clock.json').write_text(json.dumps(film.make_clock(d, *film.pace(d))))
            raw = subprocess.run([sys.executable, str(Path(cut.__file__)), '40', '42'], cwd=temp, capture_output=True, check=True).stdout
        self.assertEqual(len(raw), 2*1080*1920*4)


if __name__ == '__main__':
    unittest.main()
