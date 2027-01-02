"""Sydney Opera House: a building that was started before anybody knew how to build its roof.

World: a paper theatre. Everything is cut from paper, hangs in layers that throw shadows, and is lit with coloured stage light (stage.py).
The sails are a small model in space, cut from one sphere, exactly as the real ones are (house.py).
"""
from kit.cut import Script, shot_of

ID = 'sydney_opera_house'
STRUCTURE = 'Sydney Opera House'
WORLD = 'Paper Theater'
KIND = 'opera house'
COUNTRY = 'Australia'
TITLE = 'Why They Blew Up Part of the Sydney Opera House at Rush Hour'
ABOUT = ('The Sydney Opera House was started in 1959 before anybody knew how to build its roof. Twelve roof designs were analyzed, the columns that were already standing turned out to be too weak, '
         'and they had to be blown up and replaced. This film shows how one sphere solved the sails of architect Jørn Utzon, how a former spy calculated the steel arch that carried them, '
         'how 2,194 pieces were glued together, and why Utzon never saw his building finished. '
         'Costs are in Australian dollars. Drawings are simplified and not to scale.')
TAGS = ['Sydney Opera House', 'Jorn Utzon', 'Ove Arup', 'Sydney', 'Australia', 'Architecture', 'Concrete Shells', 'Joe Bertony']
SOURCES = [
    ('Columns too weak for the roof, explosives in 1963, mostly at morning rush hour to hide the noise, a piece of concrete on a passenger ferry; fees withheld; 300,000 people on opening day; 1,056,006 tiles after three years of work; 496 lotteries (ArchitectureAU)',
     'https://architectureau.com/articles/fifty-years-of-sydney-opera-house-in-50-facts/'),
    ('Columns demolished and replaced in four months, blasts at rush hour', 'https://www.dedeceblog.com/2013/03/26/the-opera-house-project/'),
    ('Start on March 2, 1959 in the rain, Cahill aged 68 and in a hurry, his words about courage, his death, loose ground full of sea water, steel-cased shafts, concourse beams of about 49 m (Sydney Opera House)',
     'https://www.sydneyoperahouse.com/our-story/construction-begins'),
    ('Plastic ruler, every shell different, three years without an answer, question about other engineers, the stacked shells, the sphere, the orange is a myth (Sydney Opera House)', 'https://sydneyoperahouse.com/our-story/the-spherical-solution'),
    ('Meeting of February 28, 1966, 15 minutes, "You are always threatening to quit", march of about 1,000 people, end of the friendship with Arup, flight on April 28, "back within two years" (Sydney Opera House)',
     'https://www.sydneyoperahouse.com/our-story/utzon-departs-the-house'),
    ('Entry 218, twelve drawings, aged 38 (Sydney Opera House)', 'https://www.sydneyoperahouse.com/our-story/jorn-utzon'),
    ('More than 200 entries, tiles over 1.62 hectares, largely paid by a state lottery, Robeson at lunch in 1960, $7 million and $102 million (Sydney Opera House)', 'https://sydneyoperahouse.com/our-story/sydney-opera-house-facts.html'),
    ('Peter Hall, no working drawings, last segment number 2,194 on January 17, 1967, more than 6,200 square metres of glass from France (Sydney Opera House)', 'https://sydneyoperahouse.com/our-story/peter-hall-and-completion-opera-house'),
    ('Utzon had not built outside Denmark, budget about five times the first estimate by 1965, about $103,000 owed (National Museum of Australia)', 'https://nma.gov.au/defining-moments/resources/sydney-opera-house'),
    ('Roof schemes, steel option, rib segments of about 10 tonnes, three cranes, four erection arches moved by rams, glue joints of 0.8 to 3 mm, cables, tile panels cast in moulds, folded beams instead of columns (The Arup Journal, 1973)',
     'https://www.arup.com/globalassets/downloads/arup-journal/the-arup-journal-1973-issue-3.pdf'),
    ('Twelve trial schemes, one sphere (Arup)', 'https://www.arup.com/en-us/projects/designing-the-sydney-opera-house/'),
    ('Erection arch, an eighth of an inch below is three inches above, a segment could kick out and snap, readings by cab to a computer overnight, sphere of 246 ft radius, 4,253 tile panels (Engineering Heritage Australia)',
     'https://mywikis-wiki-media.s3.us-central-1.wasabisys.com/eha/SOH_Nomination.pdf'),
    ('Roof about 26,800 tons on 32 columns, piers more than 70 ft below sea level, 217 miles of cable, no deaths in the roof stage, one crane operator later (Royal Society of New South Wales)',
     'https://royalsoc.org.au/wp-content/uploads/2024/09/106_12_hoare.pdf'),
    ('Rented computer, runs of 12 to 14 hours, ten more years by hand, no engineer before the competition (Victoria and Albert Museum)', 'https://www.vam.ac.uk/articles/computers-and-the-sydney-opera-house'),
    ('Joe Bertony, spy, two arrests, two escapes, 30,000 calculations by hand in six months, half an inch, checked at night on a rocket range computer without an error', 'https://en.wikipedia.org/wiki/Joe_Bertony'),
    ('Joe Bertony and the telescopic truss (Engineers Australia)', 'https://createdigital.org.au/?p=22550'),
    ('Corbet Gore, the travelling arch, cranes from France, the strongest of their time (ABC News)', 'https://www.abc.net.au/news/2023-10-21/opera-house-dream-became-reality-with-hornibrook-construction/102997276'),
    ('Saarinen four days late; Utzon Room designed from Denmark (The Sydney Institute)', 'https://thesydneyinstitute.com.au/blog/the-sydney-opera-house-its-history-and-its-people/'),
    ('The reject pile, probably close to the truth (Google Arts & Culture)', 'https://artsandculture.google.com/story/0AWRpfYjYqbjKg'),
    ('A shipyard builds the top of a sphere from wood (Google Arts & Culture)', 'https://artsandculture.google.com/story/ZAXhhA_whFJ_Kg'),
    ('Opera House Lottery, 5 pounds a ticket, first prize 100,000 pounds (New South Wales Treasury)',
     'https://www.nsw.gov.au/departments-and-agencies/nsw-treasury/about-us/nsw-treasury-bicentenary/walking-a-tightrope/moments/house-lotteries-built'),
    ('Paul Robeson sings to the workers (National Film and Sound Archive of Australia)', 'https://www.nfsa.gov.au/collection/curated/paul-robeson-first-singer-opera-house'),
    ('Two kinds of tiles, ice and snow, and a Japanese rice bowl (Qantas)', 'https://qantas.com/travelinsider/en/trending/sydney-opera-house-facts.html'),
    ('Concert hall with 2,679 seats, shells held by tensioned cable (Designing Buildings)', 'https://www.designingbuildings.co.uk/wiki/Sydney_Opera_House'),
    ('Nobody names Utzon at the opening; advice from the late 1990s on (Google Arts & Culture)', 'https://artsandculture.google.com/story/the-surprising-story-of-the-sydney-opera-house-39-s-construction/CAVhiDXG4On-xA?hl=en'),
    ('Tiles tapped by hand from ropes every five years (The Art Newspaper)', 'https://www.theartnewspaper.com/2016/12/08/sydney-opera-house-roof-gets-special-soundcheck'),
    ('Utzon agrees in 1999, Utzon Room in 2004 (Sydney Opera House)', 'https://www.sydneyoperahouse.com/our-story/conserving-and-celebrating-our-heritage'),
    ('"He just has to close his eyes to see it" (Jan Utzon)', 'https://bendbulletin.com/?p=255013'),
]
TYPE = dict(family='Limelight', edge='#1d0a24')
CAPTION = dict(family='Fira Sans SemiBold', colour='#fff6e6', strong='#ffc845', edge='#1d0a24', outline=.19, shadow=True)
PACE = 1.0

ROWS = [
    # --- rush hour ---
    ('hook', 'It\'s *rush hour.*|And they\'re *blowing up*|the Sydney Opera House.', None, .22),
    ('noise', 'They picked rush hour on purpose.|The *traffic* hides the noise.', None, .22),
    ('ferry', 'Then a chunk of concrete|lands on a *passenger ferry.*', None, .28),
    ('roofless', 'They\'ve been building for *four years.*|And there\'s still no *roof.*', None, .22),
    ('nobody', 'Because they started|before anybody knew *how* to build one.', None, .25),
    ('twelve', 'They\'ve gone through *twelve* different roofs.|On paper.', None, .25),
    ('price', 'It was supposed to cost *$7 million.*|It\'ll cost *$102 million.*', 'It was supposed to cost seven million dollars. It\'ll cost a hundred and two.', .25),
    ('man', 'And the man who drew it|will *never* see it finished.', None, .55),
    # --- number 218 ---
    ('denmark', 'Denmark, *1956.*|An architect named *Jørn Utzon*|enters a contest.', 'Denmark, nineteen fifty-six. An architect named Yorn Utzon enters a contest.', .22),
    ('young', 'He\'s *38.* He\'s never built anything|outside *Denmark.*', 'He\'s thirty-eight. He\'s never built anything outside Denmark.', .25),
    ('contest', 'Sydney wants an opera house.|More than *two hundred* designs come in.', None, .22),
    ('sails', 'His is just *twelve drawings.*|White *sails,* on a harbor.', None, .25),
    ('noeng', 'No *engineer* has ever looked at them.', None, .28),
    ('pile', 'The story goes, the judges|throw out number *218.*', 'The story goes, the judges throw out number two hundred eighteen.', .22),
    ('late', 'Then one judge shows up *four days late.*|Eero Saarinen, from *America.*', 'Then one judge shows up four days late. Arrow Saarinen, from America.', .22),
    ('winner', 'He goes through the *rejects.*|And he pulls out the *winner.*', None, .28),
    ('stand', 'So now Sydney has a building.|And nobody knows if it can *stand up.*', None, .55),
    # --- start before you're ready ---
    ('cahill', 'The state is run by *Joe Cahill.*|He\'s 68. And he\'s in a *hurry.*', 'The state is run by Joe Cahill. He\'s sixty-eight. And he\'s in a hurry.', .22),
    ('courage', 'A young country, he says,|ought to be *courageous.*', None, .25),
    ('lottery', 'He doesn\'t have the *money,* either.|So they hold a *lottery.*', None, .25),
    ('rain', 'March 2, 1959. It\'s raining.|The *jackhammers* start anyway.', 'March second, nineteen fifty-nine. It\'s raining. The jackhammers start anyway.', .25),
    ('rock', 'They think they\'re standing|on solid *sandstone.*', None, .20),
    ('mud', 'They\'re *not.* It\'s loose dirt,|soaked with *sea water.*', None, .25),
    ('shafts', 'So they drill *hundreds* of shafts,|some more than *seventy feet* below the sea.', None, .25),
    ('died', 'Seven months in, Cahill falls *ill.*|He dies the *next day.*', None, .45),
    ('cars', 'They keep building.|Cars should drive in *under* the front steps.', None, .22),
    ('columns', 'So Utzon draws a row of *columns.*|And then he wants them *gone.*', None, .25),
    ('flat', 'Try it with a sheet of *paper.*|Flat, it *flops.*', None, .22),
    ('fold', '*Fold* it, and it holds.', None, .28),
    ('beams', 'So his engineer, *Ove Arup,* folds concrete.|A hundred and sixty feet,|with *nothing* underneath.', 'So his engineer, Oova Arup, folds concrete. A hundred and sixty feet, with nothing underneath.', .28),
    ('robeson', 'In 1960, the American star *Paul Robeson*|sings here for the *workers,* at lunch.', 'In nineteen sixty, the American star Paul Robeson sings here for the workers, at lunch.', .25),
    ('first', 'It\'s the first concert at the Opera House.|It doesn\'t have *walls* yet.', None, .55),
    # --- twelve wrong roofs ---
    ('ruler', 'And the *roof?*|Utzon bends a plastic *ruler*|and traces the curve.', None, .22),
    ('london', 'The lines go to London.|The engineers start to *calculate.*', None, .22),
    ('egg', 'A shell can be thin and strong.|Think of an *egg.*', None, .22),
    ('toes', 'But these aren\'t eggs.|They\'re *sails,* standing on their *toes.*', None, .25),
    ('bend', 'The weight doesn\'t run down the wall.|It *bends* it.', None, .25),
    ('shapes', 'They try *parabolas.* No.|They try *ellipses.* No.', None, .22),
    ('steel', '*Steel* bones, in a concrete skin?|It could work. Utzon doesn\'t *want* it.', None, .25),
    ('molds', 'And every sail is *different.*|So every piece needs its own *mold.*', None, .25),
    ('rent', 'The math gets so big|they have to rent a *computer.*', None, .22),
    ('run', 'One run can take *twelve hours.*|By hand, it\'s another *ten years.*', None, .28),
    ('other', 'After three years, the government asks him:|do you want *different engineers?*', None, .22),
    ('no', 'He says *no.*|He still doesn\'t have a *roof.*', None, .55),
    # --- the ball ---
    ('alone', 'One evening in 1961,|he\'s *alone* in his office.', 'One evening in nineteen sixty-one, he\'s alone in his office.', .22),
    ('stack', 'He\'s *stacking* the shells|of a big model.', None, .22),
    ('fit', 'And they look almost *the same.*', None, .35),
    ('ball', 'What if they\'re all pieces|of one *ball?*', None, .30),
    ('cut', 'One ball, almost *500 feet* across.|Cut every sail out of *that.*', 'One ball, almost five hundred feet across. Cut every sail out of that.', .30),
    ('same', 'Now every curve is the *same* curve.|The pieces can share the same *molds.*', None, .25),
    ('orange', 'You may have heard|he was peeling an *orange.*', None, .22),
    ('myth', 'The Opera House says that\'s a *myth.*|It\'s still a good way to *see* it.', None, .28),
    ('shipyard', 'He has a *shipyard*|build him a piece of the ball, in *wood.*', None, .25),
    ('solved', 'Almost *five years* after he won,|the Opera House has a *roof.*', None, .55),
    # --- too heavy ---
    ('weight', 'Then they add up the *weight.*', None, .25),
    ('tons', '*Twenty-seven thousand tons.*', None, .28),
    ('thirty2', 'And all of it comes down|on *thirty-two* columns.', None, .25),
    ('already', 'Columns that are already *standing.*|Built for a roof nobody had *weighed.*', None, .28),
    ('weak', 'And they\'re too *weak.*', None, .35),
    ('blast', 'So in 1963,|they bring in the *explosives.*', 'So in nineteen sixty-three, they bring in the explosives.', .25),
    ('rush2', 'Mostly at *rush hour.* So people hear|the *cars,* and not the *bang.*', None, .25),
    ('ferry2', 'Until the *ferry* gets its own piece|of the Opera House.', None, .28),
    ('months', 'It takes about *four months.*|Weak columns out. *Strong* ones in.', None, .55),
    # --- the spy with a pencil ---
    ('lean', 'Next problem. How do you hold up|a curve that *leans* out over nothing?', None, .22),
    ('forest', 'You could fill the whole place|with *scaffolding.*', None, .22),
    ('gore', 'The builder, *Corbet Gore,* wants something else.|A steel arch that *travels.*', 'The builder, Corbett Gore, wants something else. A steel arch that travels.', .22),
    ('tele', 'It *grows.* It *shrinks.*|When one rib is done, it moves to the *next.*', None, .25),
    ('joe', 'Somebody has to calculate it.|His name is *Joe Bertony.*', None, .25),
    ('spy', 'In the war, he was a French *spy.*|The Germans caught him *twice.*', None, .25),
    ('escaped', 'He *escaped* twice.', None, .35),
    ('pencil', 'Now he picks up a *pencil.*|*Thirty thousand* calculations. By hand.', None, .25),
    ('half', 'It takes *six months.* And it has to be right|to about *half an inch.*', None, .25),
    ('rocket', 'To check him, they borrow|a giant computer at a *rocket range.*', None, .22),
    ('zero', 'It goes through every number.|And finds *zero* mistakes.', None, .55),
    # --- glue ---
    ('factory', 'Next to the site, they build a *factory.*|All it makes is *ribs.*', None, .22),
    ('pieces', 'Every rib comes in pieces.|Each one weighs about *eleven tons.*', None, .22),
    ('crane', 'Three cranes come from *France.*|The *strongest* in the world.', None, .22),
    ('tilt', 'They hang a piece in the air,|*tilted* just right.', None, .22),
    ('glue', 'And then they *glue* it on.', None, .28),
    ('pennies', 'The glue is never thicker|than *two pennies.*', None, .22),
    ('cable', 'Steel *cables* run through every rib,|and squeeze it tight.', None, .25),
    ('eighth', 'But twist it an *eighth of an inch* down here,|and up there, you\'re off by *three inches.*', None, .25),
    ('snap', 'Then it can kick out.|And *snap.*', None, .30),
    ('taxi', 'So they measure every piece.|And a *taxi* takes the numbers|to a computer.', None, .22),
    ('morning', 'By *morning,* they know|which way to move it.', None, .25),
    ('open', 'And rib by rib,|the sails *open.*', None, 2.1),
    # --- snow and ice ---
    ('gray', 'But concrete is *gray.*|And Utzon wants them *white.*', None, .22),
    ('bowl', 'White like a Japanese *rice bowl.*|Soft. But it *shines.*', None, .25),
    ('sweden', 'A factory in *Sweden* works on it|for *three years.*', None, .22),
    ('million', 'And then it bakes *1,056,006* tiles.', 'And then it bakes one million, fifty-six thousand, and six tiles.', .28),
    ('two', 'Shiny ones, like *ice.*|And dull ones, like *snow.*', None, .25),
    ('facedown', 'They lay them *face down* on the ground,|and pour concrete on their *backs.*', None, .22),
    ('lids', 'That makes a *lid.* More than|*four thousand* lids get bolted to the roof.', None, .55),
    # --- fifteen minutes ---
    ('bill', 'By now, the bill is at least|*five times* the first guess.', None, .22),
    ('hughes', 'And there\'s a new man|who holds the *money.* Davis Hughes.', None, .22),
    ('owed', 'Utzon wants to be *paid.*|He\'s owed about *$100,000.*', 'Utzon wants to be paid. He\'s owed about a hundred thousand dollars.', .25),
    ('noon', 'February 28, 1966. *Noon.*|He goes to see him.', 'February twenty-eighth, nineteen sixty-six. Noon. He goes to see him.', .22),
    ('quit', 'He says he might quit. And Hughes says:|you\'re *always* threatening to quit.', None, .28),
    ('fifteen', '*Fifteen minutes.* That\'s all it takes.|Utzon walks *out.*', None, .35),
    ('march', 'A *thousand people* march|to get him back.', None, .22),
    ('arup', 'But Ove Arup stays on the job.|And that\'s the end of a *friendship.*', 'But Oova Arup stays on the job. And that\'s the end of a friendship.', .25),
    ('plane', 'In April, he gets on a plane,|*minutes* before the doors close.', None, .22),
    ('years', 'He tells his people|he\'ll be back in *two years.*', None, .30),
    ('never', 'He never comes *back.*', None, .60),
    # --- without him ---
    ('last', 'January 1967. Piece number *2,194.*|The last one goes in *without* him.', 'January, nineteen sixty-seven. Piece number two thousand, one hundred ninety-four. The last one goes in without him.', .25),
    ('deaths', 'Nobody died building that roof.|Later on, one man did, rigging a *crane.*', None, .30),
    ('hall', 'Now *Peter Hall* has to finish the inside.|He asks for the *plans.*', None, .22),
    ('sketches', 'There are *sketches.*|There are no working *plans.*', None, .25),
    ('glass', 'He hangs *glass* under the sails.|An acre and a half of it.', None, .22),
    ('inside', 'And into the tallest ones|he fits a hall for about *2,700* people.', 'And into the tallest ones he fits a hall for about twenty-seven hundred people.', .28),
    ('queen', 'October 20, 1973.|The *Queen* opens it. *Ten years* late.', 'October twentieth, nineteen seventy-three. The Queen opens it. Ten years late.', .22),
    ('crowd', '*Three hundred thousand* people|line the harbor.', None, .22),
    ('name', 'Nobody up there|says Utzon\'s *name.*', None, .30),
    ('gamblers', 'And who paid for it? Mostly *gamblers.*|In almost *five hundred* lotteries.', None, .28),
    ('ropes', 'Today, every *five years,*|people go down the sails on *ropes.*', None, .22),
    ('tap', 'They *tap* the tiles with a hammer.|And they *listen.*', None, .45),
    ('help', 'In 1999, Sydney asks Utzon for *help.*|And he says *yes.*', 'In nineteen ninety-nine, Sydney asks Utzon for help. And he says yes.', .25),
    ('room', 'He redesigns one *room.*|From the other side of the *world.*', None, .25),
    ('dies', 'He dies in 2008.|He never saw it *finished.*', 'He dies in two thousand eight. He never saw it finished.', .40),
    ('son', 'But his *son* once said:', None, .20),
    ('end', 'He just has to *close his eyes*|to see it.', None, .60),
]
S = Script(ROWS)
LINES = S.lines
CHAPTERS = {0: 'Rush hour', 8: 'Number 218', 17: 'Start before you\'re ready', 32: 'Twelve wrong roofs', 44: 'The ball', 54: 'Too heavy', 63: 'The spy with a pencil',
            74: 'Glue', 86: 'Snow and ice', 93: 'Fifteen minutes', 104: 'Without him'}
ENDING = 5.0


# --- pictures ----------------------------------------------------------------------------------------
def _shots():
    import importlib
    out = []
    for n in range(1, 7):
        try:
            out += importlib.import_module(f'films.sydney_opera_house.part{n}').SHOTS
        except ModuleNotFoundError:
            pass
    return out


SHOTS = _shots()


def draw(f):
    from films.sydney_opera_house import stage
    caps = f.scene.caps                                  # one caption at a time, also for a single frame
    if not getattr(f.scene, 'tidy', False):
        f.scene.caps = [(a, min(b, caps[n + 1][0]) if n + 1 < len(caps) else b, text) for n, (a, b, text) in enumerate(caps)]
        f.scene.tidy = True
    i = f.i
    fn, first = shot_of(S, SHOTS, i)
    f.view(0, 0, 1)
    fn(f, first)
    n = max(k for k in CHAPTERS if k <= i)
    if n:
        number = sorted(CHAPTERS).index(n) + 1
        stage.scene_change(f, f.t - f.q[n][0] + .12, number, CHAPTERS[n], number % 4)


def cover(f):
    """The sails sit on thin columns, and the columns are going up in a flash."""
    import math
    import numpy as np
    from films.sydney_opera_house.part1 import blast, scraps
    from films.sydney_opera_house.props import (AMBER, BUTTER, CONC, CONC2, CORAL, CREAM, GOLD, GRAN, PLUM, SNOW, VELVET, WINE, Model, back, chunk, column, lamps, mix_hex, orbit, sheet, star, whole)
    f.t = 1.3
    f.view(0, 0, 1)
    back(f, (0, '#0d5f74'), (.55, '#1b94a0'), (1, '#0b3a4e'))
    with sheet(f, 14, dark=.35) as p:                                                  # rays from the blast
        for n in range(18):
            a = 2 * math.pi * n / 18 + .06
            p.poly([(40, -250), (40 + 2200 * math.cos(a), -250 + 2200 * math.sin(a)), (40 + 2200 * math.cos(a + .17), -250 + 2200 * math.sin(a + .17))], '#2aa9ae')
    c = orbit(10, 3, 640, (8, 0, 74), 38, (930, 612), roll=-3.)
    whole(f, c, base=False, glass=True, lift=22, shade='#9a86c0', halls=('minor', 'major'))
    with sheet(f, 20, 18) as p:                                                        # the slab it stands on, breaking in the middle
        for e, t in ((-1, -3.5), (1, 5.)):
            with p.at(40 + e * 40, -208, t):
                p.box(0 if e > 0 else -980, -34, 980 if e > 0 else 0, 34, GRAN)
                p.box(0 if e > 0 else -980, 20, 980 if e > 0 else 0, 34, mix_hex(GRAN, CREAM, .5))
        for n, x in enumerate((-820, -560, 620, 860)):
            column(p, x, -620, -240 + (8 if x < 0 else 0), 100, CONC, True, .8 if n in (1, 2) else 0)
    for n, (r, tone) in enumerate(((430, VELVET), (350, '#f2602f'), (262, AMBER), (176, BUTTER), (90, SNOW))):
        with sheet(f, 14, dark=.35) as p:
            star(p, 40, -400, r, 13 + 2 * (n % 2), tone, .52, .3 * n, n + 3)
    r = np.random.default_rng(4)
    with sheet(f, 16) as p:
        for n in range(12):
            a = math.pi * (.02 + .30 * n / 5 if n < 6 else .68 + .30 * (n - 6) / 5)
            d = 470 + 170 * r.random()
            chunk(p, 40 + d * 1.25 * math.cos(a), -400 + d * .74 * math.sin(a), 24 + 34 * r.random(), 360 * r.random(), (CONC, CONC2, GRAN)[n % 3], n)
    lamps(f, '#dfe2e6', [(1000, 860, 1000, '#ffd9a0', .55), (900, 380, 800, '#ffffff', .3)], .12)
    with sheet(f, 26, 16, .62, screen=True) as p:
        cr = p.c
        cr.select_font_face('Alfa Slab One')
        for dx, dy, tone in ((0, 0, None),):
            size = 300
            cr.set_font_size(size)
            w = cr.text_extents('TOO HEAVY')[4]
            size *= 1740 / w
            cr.set_font_size(size)
            cr.move_to(90, 246)
            cr.text_path('TOO HEAVY')
            cr.set_source_rgba(.114, .04, .141, 1)
            cr.set_line_width(26)
            cr.set_line_join(1)
            cr.stroke_preserve()
            cr.set_source_rgba(1, .785, .27, 1)
            cr.fill()


def sound(m):
    """A theatre: cloth and pulleys, an interval chime before every act, and real noises for what the paper does."""
    import numpy as np
    from scipy.ndimage import gaussian_filter1d
    at = lambda key, d=0.: m.at(S(key), d)
    fx = lambda a, key, d=0., g=.5, pan=0.: m.fx(a, at(key, d), g, pan)
    marks = sorted(CHAPTERS)
    edge = [0.] + [m.at(n) - .25 for n in marks[1:]] + [m.seconds]
    plan = [('time', .85), ('carnival', .55), ('office', .6), ('noir', .6), ('dream', .6), ('deep', .8), ('night', .8), ('clock', .7), ('carnival', .5), ('tension', .6), ('earth', .55)]
    for (mood, energy), a, b in zip(plan, edge, edge[1:]):
        quiet = {'office': [(at('died') - .4, at('cars') - .2)], 'dream': [(at('fit') - .3, at('ball', .6))], 'tension': [(at('never') - .3, at('never', 2.6))],
                 'earth': [(at('deaths') - .2, at('hall') - .2), (at('name') - .2, at('gamblers') - .2), (at('dies') - .2, m.seconds)]}.get(mood, [])
        m.score(mood, a, b, energy, quiet)
    m.score('dream', at('dies') - .1, m.seconds, .45)
    for n in marks[1:]:                                                                # the chime that calls people back to their seats
        for k, note in enumerate((79, 76, 72)):
            m.fx(m.ping(note, 1.5), m.at(n) + .30 + .26 * k, .24, (-.3, 0, .3)[k])
        m.fx(m.whoosh(1.1, 200, 1800), m.at(n) - .12, .55)
        m.fx(m.rush(1., 900, 5000), m.at(n) - .05, .10)
    end_ = lambda key: m.q[S(key) + 1][0] if S(key) + 1 < len(m.q) else m.seconds
    wind = lambda a, b, g=.3, lo=250, hi=1700: m.fx(m.rush(b - a, lo, hi), a, g)
    sea = lambda a, b, g=.16: m.fx(m.rush(b - a, 120, 900), a, g)
    hum = lambda a, b, g=.2, f=90: m.fx(m.rumble(b - a, f), a, g)
    pop = lambda key, d, g=.45, note=84: (fx(m.knock(420), key, d, g), fx(m.ping(note, .5), key, d + .02, g * .35))
    paper = lambda key, d, g=.3, n=.5: fx(m.whoosh(n, 1400, 8000), key, d, g, .2)
    chew = lambda key, d, n, step, f=900, g=.25: [fx(m.tick(f + 60 * (k % 5)), key, d + step * k, g, (k % 5 - 2) * .25) for k in range(n)]
    horn = lambda key, d, f=330, g=.35, n=.62: fx(m.horn(max(n, .62), f), key, d, g, (-1) ** int(d * 10) * .5)
    bang = lambda key, d, g=1.: (fx(m.explosion(3.2), key, d, g), fx(m.crack(), key, d, g * .7))
    # 1 rush hour
    m.fx(m.explosion(3.4), 0., 1.)
    m.fx(m.crack(), .02, .8)
    bang('hook', 1.35, .9)
    bang('hook', 2.3, .6)
    for d in (.5, 1.0, 1.75, 2.8):
        horn('hook', d, 300 + 60 * (d > 1) + 40 * (d > 2), .28)
    hum(0., end_('noise'), .35, 160)
    for d in (.1, .55, .9, 1.5, 2.1, 2.6, 2.9):
        horn('noise', d, (290, 350, 410, 262)[int(d * 7) % 4], .42, .4)
    fx(m.boom(1.8, 40), 'noise', 1.9, .8)
    fx(m.whoosh(1.2, 300, 3500, False), 'ferry', .02, .7)
    fx(m.boom(2., 42), 'ferry', 1.18, 1.)
    fx(m.crack(), 'ferry', 1.2, .8)
    fx(m.horn(1.6, 110), 'ferry', 1.5, .45)
    sea(at('ferry'), end_('roofless'), .22)
    for k in range(5):
        fx(m.groan(.5, 140 + 20 * k, 170 + 20 * k), 'roofless', 1.0 + .22 * k, .22)
    fx(m.whoosh(1.6, 250, 2600), 'roofless', 1.15, .6)
    fx(m.whoosh(.9, 250, 2200, False), 'nobody', .1, .5)
    fx(m.boom(2.4, 36), 'nobody', .95, .7)
    for k in range(12):
        fx(m.whoosh(.35, 500, 3000, False), 'twelve', .95 + .17 * k, .28, (k % 6 - 2.5) * .3)
        fx(m.knock(150 + 10 * (k % 3)), 'twelve', 1.25 + .17 * k, .35, (k % 6 - 2.5) * .3)
    chew('price', .15, 7, .11, 1900, .35)
    chew('price', 1.5, 30, .058, 1500, .30)
    fx(m.boom(2., 38), 'price', 2.25, .6)
    for k in range(9):
        fx(m.rush(.24, 2500, 8000), 'man', .15 + .2 * k, .14)
    fx(m.whoosh(1.6, 150, 1200, False), 'man', 1.7, .4)
    # 2 number 218
    wind(at('denmark'), end_('denmark'), .16, 300, 1400)
    fx(m.groan(.9, 120, 90), 'denmark', .4, .3)
    fx(m.boom(1.2, 60), 'denmark', 1.2, .4)
    fx(m.whoosh(1.8, 250, 2200), 'young', 1.0, .4)
    pop('young', 2.55)
    for k in range(14):
        fx(m.whoosh(.35, 700, 4500), 'contest', .05 + .2 * k, .18, (-1) ** k * .6)
        fx(m.knock(230 + 20 * (k % 4)), 'contest', .3 + .2 * k, .22, (-1) ** k * .4)
    for k in range(11):
        fx(m.rush(.12, 2500, 8000), 'sails', .03 + .05 * k, .2)
    for k in range(7):
        fx(m.rush(.24, 2400, 7000), 'sails', .95 + .24 * k, .17)
    fx(m.boom(1.4, 60), 'noeng', .05, .35)
    fx(m.ping(67, 1.6), 'noeng', .7, .25)
    fx(m.whoosh(.8, 600, 4000, False), 'pile', .85, .5)
    fx(m.knock(140), 'pile', 1.8, .6)
    for k in range(4):
        paper('late', .5 + .38 * k, .3, .4)
    fx(m.groan(.8, 150, 110), 'late', .05, .4)
    for k in range(3):
        fx(m.knock(120), 'late', .2 + .45 * k, .5)
    paper('winner', .35, .6, 1.)
    for k, note in enumerate((72, 76, 79, 84, 88)):
        fx(m.ping(note, 1.1), 'winner', 1.4 + .09 * k, .26, (k - 2) * .2)
    fx(m.crowd(1.6), 'stand', .0, .35)
    fx(m.groan(1.9, 130, 62), 'stand', .95, .6)
    # 3 start before you're ready
    chew('cahill', .1, 24, .125, 1250, .30)
    fx(m.crowd(3.2), 'courage', .0, .55)
    fx(m.horn(1., 196), 'courage', .2, .2)
    for k in range(22):
        fx(m.knock(520 + 60 * (k % 5)), 'lottery', .05 + .14 * k, .2, (k % 5 - 2) * .2)
    pop('lottery', 1.25, .5, 84)
    pop('lottery', 2.05, .5, 88)
    wind(at('rain'), end_('rain'), .22, 1500, 7000)
    for k in range(34):
        fx(m.knock(88), 'rain', .1 + .125 * k, .5, (k % 3 - 1) * .5)
    for k in range(3):
        fx(m.knock(260), 'rock', .05 + .8 * k, .7)
    fx(m.whoosh(.9, 300, 3500, False), 'mud', .1, .7)
    fx(m.rush(2.4, 200, 1400), 'mud', .8, .4)
    fx(m.groan(1.6, 80, 54), 'mud', 1.2, .5)
    for k in range(11):
        fx(m.knock(76 + 4 * (k % 3)), 'shafts', .15 + .25 * k, .75)
    fx(m.groan(2.4, 190, 170), 'shafts', .5, .14)
    wind(at('died'), end_('died'), .20, 1200, 6000)
    fx(m.bell(3.6, 220), 'died', 1.9, .4)
    hum(at('cars'), end_('cars'), .35, 170)
    horn('cars', 1.9, 392, .22)
    for k in range(6):
        fx(m.boom(.9, 62), 'columns', .15 + .10 * k, .45)
    for k in range(6):
        fx(m.whoosh(.35, 400, 3000), 'columns', 2.05 + .10 * k, .32)
    fx(m.whoosh(.5, 500, 2500, False), 'flat', .6, .3)
    fx(m.boom(1.2, 55), 'flat', 1.5, .8)
    for k in range(5):
        fx(m.rush(.09, 1500, 8000), 'fold', .02 + .09 * k, .5)
    for d in (.5, .7, .9):
        fx(m.knock(170), 'fold', d, .6)
    for k in range(9):
        fx(m.rumble(.5, 220), 'beams', .2 + .17 * k, .35)
    fx(m.ping(79, 1.4), 'beams', 2.35, .3)
    for k, note in enumerate((43, 48, 50, 55, 50, 48)):
        fx(m.horn(.95, 440 * 2 ** ((note - 69) / 12)), 'robeson', .3 + .72 * k, .26)
    sea(at('first'), end_('first'), .2)
    fx(m.crowd(2.2), 'first', 1.2, .4)
    # 4 twelve wrong roofs
    fx(m.groan(1.1, 200, 320), 'ruler', .6, .25)
    for k in range(3):
        fx(m.rush(.42, 2200, 7000), 'ruler', 1.95 + .46 * k, .28)
    fx(m.whoosh(1.5, 700, 3600), 'london', .05, .4)
    chew('london', 1.4, 15, .11, 1700, .25)
    fx(m.boom(1.2, 60), 'egg', .68, .6)
    fx(m.crack(), 'egg', 1.25, .18)
    for k, note in enumerate((84, 86, 88, 91, 88, 86)):
        fx(m.ping(note, .6), 'toes', .35 + .36 * k, .2, (k % 3 - 1) * .4)
    fx(m.groan(2., 86, 44), 'bend', 1.0, .9)
    fx(m.crack(), 'bend', 2.0, .5)
    half = .5 * (m.q[S('shapes')][1] - m.q[S('shapes')][0])
    for d in (half * .60, half * 1.60):
        fx(m.boom(1.2, 52), 'shapes', d, .9)
        fx(m.knock(210), 'shapes', d, .9)
    fx(m.groan(1.4, 260, 210), 'steel', .35, .25)
    for k in range(6):
        fx(m.clank(360 + 50 * (k % 3)), 'steel', .5 + .17 * k, .25, (k % 3 - 1) * .4)
    for k in range(20):
        fx(m.knock(240 + 30 * (k % 6)), 'molds', .08 + .06 * k, .22, (k % 5 - 2) * .35)
    fx(m.clank(900), 'rent', 1.45, .5)
    chew('rent', 1.5, 12, .13, 1100, .3)
    chew('run', .05, 26, .08, 1400, .25)
    fx(m.whoosh(.6, 400, 3000), 'run', 1.5, .4)
    paper('other', .05, .5, .8)
    for k in range(6):
        fx(m.knock(130), 'other', 1.3 + .14 * k, .4, .4)
    fx(m.rush(.55, 900, 8000), 'no', .35, .9)
    wind(at('no'), end_('no'), .24, 1300, 6500)
    # 5 the ball
    for k in range(6):
        fx(m.tick(4200), 'alone', .3 + .5 * k, .10, (-1) ** k * .7)
    for k in range(4):
        fx(m.knock(330), 'stack', .25 + .46 * k + .5, .5)
        paper('stack', .25 + .46 * k, .2, .4)
    fx(m.ping(84, 2.2), 'fit', .95, .35)
    for k, note in enumerate((67, 71, 74, 79)):
        fx(m.ping(note, 1.6), 'ball', .25 + .22 * k, .26, (k - 1.5) * .3)
    fx(m.boom(2.6, 40), 'ball', 1.35, .6)
    fx(m.whoosh(1.0, 300, 3000), 'cut', .1, .4)
    for k in range(20):
        fx(m.whoosh(.45, 500, 4500), 'cut', 1.25 + .07 * k, .2, (k % 7 - 3) * .25)
    for k in range(10):
        fx(m.boom(.9, 52 + 3 * (k % 4)), 'cut', 2.55 + .13 * k, .35, (k % 5 - 2) * .25)
    for k in range(3):
        fx(m.clank(180), 'same', .5 + 1.1 * k, .6)
        fx(m.rush(.5, 300, 1800), 'same', .55 + 1.1 * k, .4)
    fx(m.rush(2.0, 1400, 5200), 'orange', .2, .22)
    fx(m.boom(1.3, 52), 'myth', 1.62, .9)
    fx(m.knock(210), 'myth', 1.62, .9)
    for k in range(11):
        fx(m.knock(560 + 40 * (k % 3)), 'shipyard', .1 + .27 * k, .55, (k % 3 - 1) * .5)
    fx(m.whoosh(1.4, 200, 1800), 'solved', .1, .6)
    fx(m.crowd(3.), 'solved', .9, .6)
    for k, note in enumerate((72, 76, 79, 84)):
        fx(m.ping(note, 1.8), 'solved', 1.0 + .1 * k, .25)
    # 6 too heavy
    fx(m.boom(1.6, 48), 'weight', .68, .9)
    fx(m.groan(1.2, 110, 80), 'weight', .75, .5)
    bang('tons', .28, .9)
    for k in range(8):
        fx(m.boom(1., 46), 'thirty2', .7 + .24 * k, .35, (k % 3 - 1) * .5)
    wind(at('already'), end_('already'), .12, 200, 900)
    fx(m.groan(2.4, 70, 56), 'already', .6, .5)
    fx(m.crack(), 'weak', .55, 1.)
    fx(m.groan(1.3, 90, 48), 'weak', .5, .9)
    chew('blast', .2, 12, .14, 620, .5)
    fx(m.knock(90), 'blast', 1.98, 1.)
    bang('blast', 2.06, .9)
    for d in (.1, .5, .8, 1.3, 1.9, 2.5):
        horn('rush2', d, (290, 350, 410, 262)[int(d * 7) % 4], .5, .42)
    fx(m.boom(1.8, 40), 'rush2', 1.75, .6)
    fx(m.whoosh(.5, 300, 3500, False), 'ferry2', .05, .7)
    bang('ferry2', .55, .8)
    fx(m.horn(1.5, 110), 'ferry2', 1.1, .35)
    sea(at('ferry2'), end_('ferry2'), .25)
    for k in range(4):
        fx(m.whoosh(.45, 300, 2600), 'months', .25 + .65 * k, .5)
        fx(m.boom(1.6, 42), 'months', .97 + .65 * k, .9)
    # 7 the spy with a pencil
    for k in range(8):
        fx(m.knock(160), 'lean', .3 + .24 * k, .6)
    fx(m.groan(1.3, 92, 54), 'lean', 2.4, .9)
    for k in range(20):
        fx(m.knock(380 + 50 * (k % 5)), 'forest', .1 + .1 * k, .4, (k % 5 - 2) * .4)
    fx(m.rumble(2.2, 200), 'gore', .5, .7)
    fx(m.clank(200), 'gore', 2.65, .7)
    fx(m.groan(2.8, 210, 260), 'tele', .2, .22)
    for k in range(7):
        fx(m.clank(300 + 40 * (k % 3)), 'tele', .3 + .5 * k, .35)
    for k in range(4):
        fx(m.knock(115), 'joe', .1 + .42 * k, .6)
    wind(at('spy'), end_('spy'), .16, 200, 800)
    for d in (1.85, 2.55):
        fx(m.clank(150), 'spy', d, 1.)
        fx(m.boom(1.4, 46), 'spy', d, .8)
    hum(at('escaped'), end_('escaped'), .7, 130)
    for k in range(8):
        fx(m.knock(105), 'escaped', .1 + .21 * k, .5, (-1) ** k * .3)
    for k in range(18):
        fx(m.rush(.13, 2400, 8000), 'pencil', .3 + .19 * k, .24)
    for k in range(6):
        fx(m.whoosh(.25, 900, 5000, False), 'half', .15 + .22 * k, .25, (k - 2.5) * .25)
    fx(m.tick(1500), 'half', 2.8, .8)
    fx(m.rush(3.0, 120, 2400), 'rocket', .3, .9)
    hum(at('rocket', .3), end_('rocket'), .8, 80)
    chew('zero', .1, 18, .09, 1300, .26)
    for k, note in enumerate((72, 79, 84, 91)):
        fx(m.ping(note, 1.6), 'zero', 1.95 + .08 * k, .3)
    # 8 glue
    fx(m.rumble(2.8, 170), 'factory', .6, .45)
    for k in range(7):
        fx(m.clank(260 + 30 * (k % 4)), 'factory', .7 + .36 * k, .28, (k % 3 - 1) * .5)
    for k in range(8):
        fx(m.knock(150 + 12 * k), 'pieces', .55 + .08 * k, .4)
    fx(m.boom(1.8, 44), 'pieces', 1.5, .6)
    for k in range(3):
        fx(m.groan(1., 150 + 30 * k, 200 + 30 * k), 'crane', .15 + .3 * k, .35, (k - 1) * .5)
    wind(at('tilt'), end_('tilt'), .25, 300, 1600)
    fx(m.groan(1.3, 130, 105), 'tilt', .5, .35)
    fx(m.rush(1.3, 250, 1500), 'glue', .1, .55)
    fx(m.clank(1300), 'pennies', .78, .3)
    fx(m.clank(1400), 'pennies', 1.15, .3)
    fx(m.whoosh(1.4, 500, 4000), 'cable', .2, .3)
    fx(m.groan(1.1, 84, 150), 'cable', 1.3, .8)
    fx(m.knock(110), 'cable', 2.1, .8)
    fx(m.tick(700), 'eighth', 1.1, .7)
    fx(m.groan(1.3, 74, 58), 'eighth', 1.9, .6)
    fx(m.groan(.9, 76, 120), 'snap', .0, .8)
    bang('snap', .95, .8)
    for k in range(5):
        fx(m.tick(4400), 'taxi', .2 + .3 * k, .08, -.6)
    fx(m.rush(1.1, 200, 1400), 'taxi', .8, .5, .5)
    horn('taxi', 1.75, 392, .25, .25)
    fx(m.rush(1.2, 250, 2000), 'taxi', 3.2, .5, .7)
    for k in range(5):
        fx(m.ping(91 + (k * 5) % 7, .25), 'morning', .2 + .33 * k, .10, .5)
    fx(m.groan(.8, 100, 88), 'morning', 1.1, .4)
    for k in range(24):
        fx(m.boom(.8, 50 + 4 * (k % 5)), 'open', .2 + .15 * k, .32, (k % 7 - 3) * .28)
    for k, note in enumerate((60, 64, 67, 72, 76, 79, 84, 88)):
        fx(m.ping(note, 1.8), 'open', 1.3 + .3 * k, .22, (k % 3 - 1) * .4)
    fx(m.boom(2.8, 34), 'open', 3.7, .6)
    # 9 snow and ice
    wind(at('gray'), end_('gray'), .16, 250, 1000)
    fx(m.rush(1.4, 900, 6000), 'gray', 1.1, .5)
    fx(m.bell(2.4, 880), 'bowl', 1.2, .30)
    fx(m.flames(2.4), 'sweden', .4, .6)
    for k in range(46):
        fx(m.ping(90 + (k * 7) % 11, .16), 'million', .05 + .062 * k, .10, (k % 9 - 4) * .2)
    fx(m.ping(96, 1.2), 'two', .25, .35)
    fx(m.rush(.5, 400, 1500), 'two', 1.45, .3)
    for k in range(13):
        fx(m.knock(700), 'facedown', .35 + .09 * k, .32, (k - 6) * .1)
    fx(m.rush(1.9, 150, 900), 'facedown', 1.7, .8)
    fx(m.whoosh(1.2, 300, 3000), 'lids', .2, .5)
    for k in range(18):
        fx(m.clank(620 + 50 * (k % 4)), 'lids', 1.6 + .1 * k, .18, (k % 5 - 2) * .35)
    # 10 fifteen minutes
    fx(m.rush(2.4, 1500, 7000), 'bill', .2, .4)
    fx(m.boom(1.4, 46), 'bill', 1.55, .6)
    fx(m.groan(.7, 130, 100), 'hughes', .2, .35)
    fx(m.boom(1.6, 52), 'hughes', 2.0, .9)
    fx(m.clank(240), 'hughes', 2.05, .6)
    chew('hughes', 2.2, 8, .11, 800, .4)
    fx(m.boom(1.2, 56), 'owed', 1.45, .8)
    fx(m.knock(210), 'owed', 1.45, .8)
    for k in range(9):
        fx(m.knock(100), 'noon', .2 + .42 * k, .5)
    fx(m.bell(2.8, 330), 'noon', 1.5, .4)
    fx(m.boom(1.2, 50), 'quit', .46 * (m.q[S('quit')][1] - m.q[S('quit')][0]), .5)
    chew('fifteen', .05, 11, .1, 1250, .4)
    for k in range(6):
        fx(m.knock(104), 'fifteen', .9 + .42 * k, .5)
    paper('fifteen', .4, .4, 1.2)
    fx(m.crowd(2.6), 'march', .0, .8)
    for k in range(9):
        fx(m.knock(92), 'march', .1 + .27 * k, .45)
    fx(m.rush(1.3, 800, 7000), 'arup', 1.7, .7)
    fx(m.boom(2., 40), 'arup', 2.2, .5)
    fx(m.rush(3.2, 400, 5200), 'plane', .0, .30)
    for k in range(13):
        fx(m.knock(130), 'plane', .1 + .25 * k, .4)
    hum(at('years'), end_('years'), .5, 190)
    fx(m.tick(420), 'never', 1.3, .7)
    # 11 without him
    wind(at('last'), end_('last'), .18, 300, 1500)
    fx(m.groan(2.4, 150, 120), 'last', 1.6, .25)
    fx(m.boom(2.2, 42), 'last', m.q[S('last')][1] - m.q[S('last')][0] - .9, .8)
    fx(m.bell(3.2, 262), 'deaths', .5 * (m.q[S('deaths')][1] - m.q[S('deaths')][0]) + .2, .30)
    for k in range(13):
        fx(m.knock(210 + 20 * (k % 3)), 'hall', 1.5 + .07 * k, .42, (k % 4 - 1.5) * .3)
    fx(m.rush(2.4, 1400, 7000), 'sketches', .05, .3)
    for k in range(7):
        fx(m.ping(88 + k, .9), 'glass', .5 + .27 * k, .16, (k % 3 - 1) * .5)
    for k, f0 in enumerate((220, 277, 330, 440)):
        fx(m.horn(2.6, f0), 'inside', .8 + .05 * k, .16, (k - 1.5) * .3)
    fx(m.crowd(3.4), 'queen', .1, .7)
    for k, f0 in enumerate((262, 330, 392, 523)):
        fx(m.horn(.66 if k < 3 else 1.1, f0), 'queen', .5 + .28 * k, .26)
    fx(m.crowd(2.8), 'crowd', .0, .8)
    for k in range(7):
        fx(m.boom(1.2, 58), 'crowd', .15 + .38 * k, .6, (k % 3 - 1) * .6)
        fx(m.rush(.5, 2500, 9000), 'crowd', .25 + .38 * k, .3, (k % 3 - 1) * .6)
    fx(m.tick(900), 'name', .15, .6)
    fx(m.boom(1.6, 40), 'name', .6, .3)
    for k in range(28):
        fx(m.whoosh(.25, 1200, 6000), 'gamblers', .1 + .085 * k, .12, (-1) ** k * .6)
    wind(at('ropes'), end_('ropes'), .28, 300, 1600)
    k = 0
    while at('tap') + .62 * k < end_('tap') - .2:                                      # the last one sounds hollow
        d = .62 * k + .05
        last_ = at('tap') + .62 * (k + 1) >= end_('tap') - .2
        fx(m.ping(93 if not last_ else 62, .7), 'tap', d, .55 if not last_ else .7)
        fx(m.knock(900 if not last_ else 210), 'tap', d, .6)
        k += 1
    for k in range(7):
        fx(m.rush(.2, 2400, 7000), 'help', .55 * (m.q[S('help')][1] - m.q[S('help')][0]) + .02 + .13 * k, .28)
    for k in range(16):
        fx(m.tick(520 + 20 * (k % 3)), 'room', .35 + .12 * k, .32, (k - 8) * .1)
    sea(at('dies'), end_('son'), .26)
    sea(at('end', 1.2), m.seconds, .10)
    for k, note in enumerate((67, 71, 74, 79, 83, 86, 91)):
        fx(m.ping(note, 2.6), 'end', 1.55 + .30 * k, .24, (k % 3 - 1) * .4)
    fx(m.boom(3., 36), 'end', 1.5, .35)
    # under a spoken line no noise may be louder than this
    rate, step = 48000, 480
    env = np.ones(len(m.effects) // step + 2, np.float32)
    for a, b in m.q:
        loud = float(np.sqrt((m.effects[int(a * rate):int(b * rate)] ** 2).mean()))
        if loud > .24:
            env[max(0, int((a - .12) * rate / step)):int((b + .12) * rate / step)] = .24 / loud
    env = gaussian_filter1d(env, 9)
    m.effects *= np.interp(np.arange(len(m.effects)) / step, np.arange(len(env)), env).astype(np.float32)[:, None]
