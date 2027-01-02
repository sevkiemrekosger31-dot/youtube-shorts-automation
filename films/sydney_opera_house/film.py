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
    ('run', 'One run takes *twelve hours.*|By hand, it\'s another *ten years.*', None, .28),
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
    ('rush2', 'Only at rush hour. So people hear|the *cars,* and not the *bang.*', None, .25),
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
ENDING = 4.2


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
