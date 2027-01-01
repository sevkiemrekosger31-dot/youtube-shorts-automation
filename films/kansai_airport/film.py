"""Kansai Airport: an island poured into the sea, that sinks, and a building that is lifted a little at a time.

World: a woodblock print that moves. Paper, blue-black key lines, few flat colours, bands of mist, rain drawn as lines (press.py).
The story is measured with one thing: a red and white tide staff that shows how far the sea floor has gone down.
"""
from kit.cut import Script, shot_of

ID = 'kansai_airport'
STRUCTURE = 'Kansai Airport'
WORLD = 'Woodblock Sea'
KIND = 'airport'
COUNTRY = 'Japan'
TITLE = 'They Knew This Airport Would Sink. They Built It Anyway.'
ABOUT = ('Kansai Airport near Osaka, Japan, stands on an island that was poured into sixty feet of sea water, on top of clay that behaves like a wet sponge. '
         'Its engineers knew it would sink. By 1990 it had gone down much more than the plan allowed. '
         'This film shows the million sand drains under the island, the mountains that were shipped out to sea, the mile-long terminal that can be lifted on jacks, '
         'and the day in 2018 when a typhoon came over the wall. Drawings are simplified and not to scale. Settlement figures are averages published by the airport operator.')
TAGS = ['Kansai Airport', 'Sinking Airport', 'Artificial Island', 'Japan', 'Renzo Piano', 'Land Reclamation', 'Typhoon Jebi', 'Osaka']
SOURCES = [
    ('A million sand drains, 20 m long, 40 cm wide, 2.5 m apart; 900,000 in all Japan in the 35 years before; soft layer done in under a year; deep layer cannot be treated; 9.82 m before opening (airport operator)',
     'https://www.kansai-airports.co.jp/en/efforts/our-tech/kix/sink/sink3.html'),
    ('Clay about 70 percent water, squeezed like a sponge; the study before construction expected settlement (airport operator)', 'https://www.kansai-airports.co.jp/en/efforts/our-tech/kix/sink/sink2.html'),
    ('Layers of clay and sand from the last two million years, 10,000 years of soft clay on top (airport operator)', 'https://www.kansai-airports.co.jp/en/efforts/our-tech/kix/sink/sink1.html'),
    ('27 feet by 1990 instead of 19, five feet of sand, 48,000 blocks, steel chambers, laboratory estimates too low, 900 columns, plates under the jacks (Smithsonian Air & Space)',
     'https://www.smithsonianmag.com/air-space-magazine/how-to-save-a-sinking-airport-180968985/'),
    ('Water 18.5 m deep, 178 million cubic metres of fill, 400 m of deep clay, basement 8 m deep, jacks at every column, roof cut from a ring 16.4 km across, air nozzles, earthquake 30 km away without damage (Arup Journal, 1995)',
     'https://www.arup.com/-/media/arup/files/publications/t/the_arup_journal_issue_1_1995.pdf'),
    ('Fifteen teams in 1988, 82,000 identical steel panels, 10,000 workers at the peak, roof shaped by moving air with Peter Rice (Renzo Piano Foundation)',
     'https://www.fondazionerenzopiano.org/media/project_document_en/5aec20e636809874017291.pdf?v=v1.2'),
    ('Iron ore under the building, plates of 6 and 16 mm, four jacks of 300 tons on one column, about 10 mm a time, folding pipes, walls that stop short, water gauges (Japan Society of Civil Engineers, 2021)',
     'https://www.jsce.or.jp/journal/student/tachiirikinshi/202109.pdf'),
    ('Up to 86 barges, bottoms that open, radio positioning to about one metre, conveyors above the water (Operations Research Society of Japan)', 'https://orsj.org/wp-content/or-archives50/pdf/bul/Vol.38_02_067.pdf'),
    ('Sinking two inches a month, eleven feet of extra fill, seven-mile wall, three mountains, iron ore (Ferrovial)', 'https://blog.ferrovial.com/en/?p=40245'),
    ('Opening moved by 15 months to summer 1994 (Engineering News-Record, 1992)', 'https://trid.trb.org/view/365226'),
    ('Wall from January 1987 to December 1988 (Marine Pollution Bulletin, 1991)', 'https://www.emecs.or.jp/en/wp-content/uploads/2023/09/574.pdf'),
    ('Old airport: jets from June 1964, noise, vibration, exhaust, planes to stop at 9 p.m. (Supreme Court of Japan)', 'https://www.courts.go.jp/app/hanrei_en/detail?id=66'),
    ('Old airport: lawsuit of December 1969, ruling of November 1975', 'https://en.wikipedia.org/wiki/Itami_Airport'),
    ('Opening day, second island, more than 6,000 dead in the earthquake, window glass intact, longest terminal', 'https://en.wikipedia.org/wiki/Kansai_International_Airport'),
    ('Gust of 58.1 m/s at 1:38 p.m., waves over 5 m, 90 percent of the water came over the top (Journal of Natural Disaster Science)', 'https://www.jsnds.org/jnds/40_2_3.pdf'),
    ('Tanker with 11 people hits the bridge at about 1:40 p.m., nobody hurt (Japan Transport Safety Board)', 'https://jtsb.mlit.go.jp/annualreport2020e/E07chapter1.pdf'),
    ('Up to about 7,800 people overnight, high-speed boats (The Japan Times)', 'https://www.japantimes.co.jp/news/2018/09/06/national/typhoon-jebi-highlights-vulnerability-offshore-kansai-airport/'),
    ('Closed terminal and full reopening on September 21 (ICAO)', 'https://www.icao.int:443/environmental-protection/Documents/EnvironmentalReports/2019/ENVReport2019_pg263-267.pdf'),
    ('Wall up to 2.7 m higher, 40,000 new blocks of 12 to 20 tons, power moved out of the basement (airport operator)', 'https://www.kansai-airport.or.jp/en/sdgs/2'),
    ('Runway raised about 1 m in 10 cm layers, mostly at night (The Yomiuri Shimbun)', 'https://elevenmyanmar.com/news/height-of-kansai-airport-runway-to-be-raised-asianewsnetwork'),
    ('13.72 m in all, 17.67 m on the second island, 5 cm a year, December 2025', 'https://nhk.shigeyuki.net/?p=30780'),
    ('Parts at sea level by 2067 if nothing is done (University of Illinois)', 'https://www.ideals.illinois.edu/items/45584'),
    ('33.55 million passengers in fiscal 2025', 'https://www.aci-asiapac.aero/media-centre/news/kix-reaches-600-million-passenger-milestone'),
    ('The airport says it has never lost a bag (NPR)', 'https://www.npr.org/2024/05/27/nx-s1-4983055/airport-lost-luggage-japan-record-travel'),
]
TYPE = dict(family='Abril Fatface', edge='#18233a')
CAPTION = dict(family='Fira Sans SemiBold', colour='#18233a', strong='#c23a22', edge='#f6ebd0', outline=0, shadow=False, plate=('#f6ebd0', .93))
PACE = 1.0

ROWS = [
    # --- the birthday ---
    ('hook', 'The *ocean* is pouring over the runway.|And this airport is *sinking.*', None, .20),
    ('people', 'As many as *7,800 people*|are stuck inside.', 'As many as seventy-eight hundred people are stuck inside.', .18),
    ('tanker', 'Because a *tanker* just slammed|into the only *bridge.*', None, .28),
    ('birthday', 'And it\'s the airport\'s *birthday.*|It opened 24 years ago, to the *day.*', 'And it\'s the airport\'s birthday. It opened twenty-four years ago, to the day.', .25),
    ('kansai', 'This is *Kansai Airport,* in Japan.|They *poured* this island into the sea.', None, .25),
    ('sunk45', 'And since they started pouring,|the sea floor has dropped *45 feet.*', 'And since they started pouring, the sea floor has dropped forty-five feet.', .30),
    ('knew', 'The engineers *knew* it would sink.|They just got the *number* wrong.', None, .55),
    # --- nobody could sleep ---
    ('jets', 'Osaka, *1964.*|The first *jets* arrive at the old airport.', 'Osaka, nineteen sixty-four. The first jets arrive at the old airport.', .22),
    ('roofs', 'It sits right in the middle|of people\'s *homes.*', None, .20),
    ('rattle', 'The noise shakes the *walls.*|The air smells like *exhaust.*', None, .25),
    ('sue', 'So in 1969, the neighbors *sue.*', 'So in nineteen sixty-nine, the neighbors sue.', .20),
    ('nine', 'And a court orders the planes|to stop at *nine* every night.', None, .28),
    ('nextdoor', 'Osaka needs a *new* airport.|But who wants one *next door?*', None, .28),
    ('beach', 'So the planners look the other way.|Out to *sea.*', None, .22),
    ('three', 'Three miles out,|the noise can\'t reach a single *bedroom.*', None, .28),
    ('noland', 'There\'s just one problem.|There\'s no *land* there.', None, .50),
    # --- wetter than you are ---
    ('sixty', 'The water is *sixty feet* deep.|That\'s the *good* news.', None, .25),
    ('floor', 'Because the bottom only *looks* solid.', None, .22),
    ('clay', 'It\'s *clay.*|Sixty-five feet of it. And it\'s *soft.*', None, .25),
    ('wet', 'And about *seventy percent*|of that clay is *water.*', None, .20),
    ('you', 'It\'s wetter than *you* are.', None, .30),
    ('sponge', 'Put weight on it,|and it acts like a *sponge.*', None, .22),
    ('shrink', 'The water squeezes out.|The ground *shrinks.*|Whatever\'s on top goes *down.*', None, .25),
    ('slow', 'But clay lets go of water *slowly.*|This could take *decades.*', None, .28),
    ('deep', 'And under that? More clay. More sand.|More clay. *Thirteen hundred feet* of it.', None, .25),
    ('empire', 'That\'s about as deep|as the Empire State Building is *tall.*', None, .28),
    ('choice', 'So you can build on the sponge.|Or you can squeeze it *first.*', None, .50),
    # --- a million straws ---
    ('blanket', 'First, they cover the mud|with *five feet* of sand.', None, .22),
    ('towers', 'Then come some very strange *ships.*|They carry *towers.*', None, .22),
    ('pipe', 'Every tower pushes a steel *pipe*|sixty-five feet into the clay.', None, .22),
    ('fill', 'Fill it with *sand.* Pull it out.|The sand *stays.*', None, .25),
    ('pizza', 'Each hole is *sixteen inches* wide.|Like a large *pizza.*', None, .25),
    ('race', 'Water *crawls* through clay.|Through sand, it *runs.*', None, .22),
    ('straw', 'So every hole is a *straw,*|and the island will do the *squeezing.*', None, .28),
    ('grid', 'The next straw goes in *eight feet* away.|And the next. And the *next.*', None, .22),
    ('million', 'They need a *million* of them.', None, .30),
    ('japan', 'In the thirty-five years before,|*all of Japan* had built fewer than that.', None, .50),
    # --- three mountains go to sea ---
    ('wall', 'Now they build a *wall.*|In the open *ocean.*', None, .22),
    ('blocks', 'Steel chambers. Rock.|And *48,000* concrete blocks with four legs.', 'Steel chambers. Rock. And forty-eight thousand concrete blocks with four legs.', .22),
    ('legs', 'The legs hook together.|Waves run into them and *fall apart.*', None, .25),
    ('ring', 'The wall is about *seven miles* long.|And all it protects is more *water.*', None, .30),
    ('need', 'So they go and get some *mountains.*', None, .25),
    ('dig', '*Three* of them. Blasted, crushed,|and carried down to the *sea.*', None, .22),
    ('barges', 'At the peak, it takes *eighty-six barges.*', None, .22),
    ('open', 'And nobody *unloads* them.|The bottom of the ship just *opens.*', None, .22),
    ('fall', 'A piece of a mountain|falls through the *floor.*', None, .28),
    ('even', 'But pile it up *crooked,*|and the clay sinks crooked, too.', None, .22),
    ('radio', 'So *radio* signals steer every barge|to within about *three feet.*', None, .25),
    ('belt', 'When it gets too shallow for ships,|*conveyor belts* take over.', None, .22),
    ('yards', 'All together, it\'s more than|*230 million* cubic yards.', 'All together, it\'s more than two hundred thirty million cubic yards.', .22),
    ('earth', 'Load that on dump trucks, and the line|goes around the *Earth.* Four *times.*', None, .28),
    ('island', 'And out of the water|comes an *island.*', None, 1.2),
    # --- the wrong number ---
    ('works', 'At first, everything goes to *plan.*|The straws *drink.* The soft clay *shrinks.*', None, .22),
    ('stopped', 'In less than a year, that layer is *done.*|It stops *moving.*', None, .30),
    ('survey', 'The *island* doesn\'t.', None, .40),
    ('inches', 'It\'s still going down.|About *two inches* every month.', None, .28),
    ('plan19', 'By 1990, the plan said,|it would sink *nineteen feet.*', 'By nineteen ninety, the plan said, it would sink nineteen feet.', .22),
    ('real27', 'It\'s down *twenty-seven.*', None, .40),
    ('reach', 'It\'s the *deep* layers.|The ones no machine could *reach.*', None, .25),
    ('lab', 'They had tested that clay in a *lab.*|Out here, it gives way *more.*', None, .28),
    ('low', 'So now you own an island|that will end up too *low.*|What do you *do?*', None, .28),
    ('eleven', 'You make it *higher.*|*Eleven more feet* of mountain.', None, .25),
    ('heavier', 'But higher means *heavier.*|And heavier means it sinks even *more.*', None, .30),
    ('anyway', 'They do it *anyway.*', None, .28),
    ('slips', 'The opening slips by *fifteen months.*', None, .28),
    ('longest', 'And on this ground, they want to put|the *longest* airport terminal in the *world.*', None, .55),
    # --- a glider, a mile long ---
    ('piano', '*Fifteen* teams compete for it.|An Italian wins: *Renzo Piano.*', None, .22),
    ('glider', 'He draws a *glider*|that just touched down on the island.', None, .22),
    ('mile', 'From wing tip to wing tip,|it\'s more than a *mile.*', None, .25),
    ('air', 'Engineer *Peter Rice* shapes the roof|the way *air* wants to move.', None, .22),
    ('nozzle', 'Big nozzles blow air across the hall,|and the ceiling *carries* the breeze.', None, .25),
    ('ten', 'And that whole curve|is a slice of one *ring,*|*ten miles* across.', None, .25),
    ('same', 'Why? Because then the steel panels|can all be the *same.*|All *82,000* of them.', 'Why? Because then the steel panels can all be the same. All eighty-two thousand of them.', .25),
    ('workers', 'At the peak, *ten thousand* people|work here at once.', None, .28),
    ('basement', 'But the middle has a *basement.*|They dug out more weight|than they put *back.*', None, .25),
    ('speeds', 'So the middle and the wings|sink at *different speeds.*', None, .25),
    ('bend', 'And a building can sink.|What it can\'t do is *bend.*', None, .30),
    ('ore', 'So they make the middle *heavier.*|They cover the bottom with *iron ore.*', None, .25),
    ('notenough', 'It helps. It isn\'t *enough.*', None, .50),
    # --- nine hundred jacks ---
    ('tire', 'So they do what you do|with a *flat tire.*', None, .25),
    ('columns', 'The terminal stands on *900 columns.*|And every one can be *jacked up.*', 'The terminal stands on nine hundred columns. And every one can be jacked up.', .25),
    ('tube', 'Every column is *watched,*|with a simple trick:|water in a tube stays *level.*', None, .22),
    ('red', 'If one spot sags, a *computer* sees it.', None, .25),
    ('night', 'Then, late at night,|a crew goes down to the *basement.*', None, .22),
    ('four', 'Up to *four jacks* on one column.|Each one can lift *300 tons.*', 'Up to four jacks on one column. Each one can lift three hundred tons.', .22),
    ('gap', 'The column goes up|less than *half an inch.*', None, .25),
    ('plate', 'Somebody slides in a steel *plate.*|And they let it *down.*', None, .25),
    ('upstairs', 'Upstairs, nobody feels a *thing.*', None, .25),
    ('folds', 'Even the pipes can *stretch.*|And the walls stop just short|of the *ceiling.*', None, .25),
    ('opens', 'On September 4, 1994,|the airport *opens.*', 'On September fourth, nineteen ninety-four, the airport opens.', .22),
    ('under32', 'Under the first passengers, the sea floor|is already *32 feet* lower.', 'Under the first passengers, the sea floor is already thirty-two feet lower.', .25),
    ('twenty', 'And that year, it\'s dropping|by another *twenty inches.*', None, .50),
    # --- two tests ---
    ('quake', 'Four months later, at 5:46 in the morning,|the ground *jumps.*', 'Four months later, at five forty-six in the morning, the ground jumps.', .25),
    ('kobe', 'The *Kobe* earthquake.|More than *six thousand* people die.', None, .45),
    ('near', 'It starts less than *twenty miles*|from the runway.', None, .22),
    ('sway', 'The terminal *sways.*|Even the *windows* hold.', None, .30),
    ('second', 'So they build a *second* island,|right next to the first.', None, .22),
    ('faster', 'That one has sunk *58 feet.*', 'That one has sunk fifty-eight feet.', .30),
    ('butjack', 'But a jack only lifts the *building.*|It can\'t lift the *island.*', None, .25),
    ('lower', 'Every year, the wall against the sea|stands a little *lower.*', None, .55),
    # --- 1:38 p.m. ---
    ('jebi', 'September 4, *2018.*|Typhoon *Jebi* is coming up the bay.', 'September fourth, twenty eighteen. Typhoon Jebi is coming up the bay.', .22),
    ('gust', '1:38 p.m. A gust hits|*130 miles* an hour.', 'One thirty-eight p.m. A gust hits a hundred and thirty miles an hour.', .22),
    ('loose', 'About two minutes later, a loose *tanker*|runs into the *bridge.*', None, .25),
    ('crew', 'All *eleven* people on board survive.|But the bridge is *closed.*', None, .28),
    ('waves', 'Waves *sixteen feet* high|roll in over the wall.', None, .22),
    ('stairs', 'The water finds the *stairs.*|And the *power* room is in the basement.', None, .30),
    ('dark', 'That night, people sleep on the *floor.*|In the morning, *boats* come for them.', None, .28),
    ('days17', 'It takes *seventeen days*|to get the whole terminal back.', None, .28),
    ('over', 'The sea never *broke* the wall.|It just came in over the *top.*', None, .55),
    # --- forty-five feet and counting ---
    ('again', 'So what do they do?|What they\'ve *always* done. They go *up.*', None, .25),
    ('nine_ft', 'In places, the wall grows|by almost *nine feet.*', None, .22),
    ('more', '*40,000* new blocks go in.|Up to *twenty tons* each.', 'Forty thousand new blocks go in. Up to twenty tons each.', .25),
    ('runway', 'They even lift the *runway.*|Three feet of asphalt, *four inches* at a time.', None, .25),
    ('landing', 'Mostly at *night.*|In the morning, the planes *land* on it.', None, .30),
    ('card', 'Is it still sinking? *Yes.*|About *two inches* a year.|A *credit card.*', None, .28),
    ('study', 'An American study says parts of it|could reach *sea level* by 2067.', 'An American study says parts of it could reach sea level by twenty sixty-seven.', .25),
    ('nothing', 'If everybody just *stands* there.', None, .30),
    ('nobody', 'Nobody here just stands *there.*', None, .28),
    ('someone', 'Some night, somebody|will go down those stairs again,|with a steel *plate.*', None, .30),
    ('passengers', 'More than *33 million* people|use this airport in a year.', 'More than thirty-three million people use this airport in a year.', .25),
    ('bag', 'The airport says it has never lost|a single *suitcase.*', None, .45),
    ('end', 'Just *forty-five feet.*', None, .60),
]
S = Script(ROWS)
LINES = S.lines
CHAPTERS = {0: 'September 4, 2018', 7: 'The airport nobody could sleep next to', 16: 'Wetter than you are', 27: 'A million straws', 37: 'Three mountains go to sea',
            52: 'The wrong number', 66: 'A glider, a mile long', 79: 'Nine hundred jacks', 92: 'Before sunrise', 100: '1:38 p.m.', 109: 'Forty-five feet and counting'}


# --- pictures ----------------------------------------------------------------------------------------
def _shots():
    from films.kansai_airport import part1, part2, part3, part4, part5
    part3.INDEX.update(S.at)
    return part1.SHOTS + part2.SHOTS + part3.SHOTS + part4.SHOTS + part5.SHOTS


SHOTS = _shots()


def draw(f):
    from films.kansai_airport import press
    caps = f.scene.caps                                  # one caption at a time: with paper slips even a single double frame shows
    if not getattr(f.scene, 'tidy', False):
        f.scene.caps = [(a, min(b, caps[n + 1][0]) if n + 1 < len(caps) else b, text) for n, (a, b, text) in enumerate(caps)]
        f.scene.tidy = True
    i = f.i
    fn, first = shot_of(S, SHOTS, i)
    fn(f, first)
    n = max(k for k in CHAPTERS if k <= i)
    u = f.t - f.q[n][0] + .1
    if n:
        press.printing(f, u)
    press.finish(f)
    if n:
        press.chapter(f, u, sorted(CHAPTERS).index(n) + 1, CHAPTERS[n])


def cover(f):
    """The claw of the sea over a white plane that is going down with its ground."""
    from films.kansai_airport.press import (CREAM, DEEP, GOLD, INK, PEACH, PRUS, BLUE, RED, STONE, bars, breaker, col, finish, row, splash, sun, wash)
    from films.kansai_airport.things import band, jet
    f.t = 2.0
    wash(f, [(0, '#e9a877'), (.35, PEACH), (.75, CREAM), (1, CREAM)])
    f.view(0, 0, 1)
    with f.world() as p:
        sun(p, 480, 90, 420)
        row(p, -1000, 1000, -210, -700, 1.2, '#4f93ae', 16, 300, 1, lw=6)
        with p.at(430, -236, -14):
            body = [(-520, -60), (560, -60), (560, -560), (-520, -560)]
            p.poly(body, '#8a5a3c', edge=INK, ew=12)
            with p.clip(body):
                band(p, -520, 560, -100, -560, '#8a5a3c', 'rock', 5, n=70, size=4, line=False)
            p.box(-520, -100, 560, -52, '#3c4854', edge=INK, ew=12)
            jet(p, 0, -56, 4.5, 1, tail=PRUS)
        row(p, -1000, 1000, -330, -800, 2.2, BLUE, 30, 420, 1, lw=9)
        breaker(p, -700, -470, 850, 2.0, .47, body=PRUS, seed=3)
        row(p, -1000, 1000, -440, -900, 3.1, DEEP, 32, 380, 1, lw=9)
    s = f.s
    for dx, dy, tone in ((10, 14, INK), (0, 0, CREAM)):
        for text, x, y in (('45 FEET', 1400, 262), ('DOWN', 1400, 478)):
            s.text(text, x + dx, y + dy, 236, col(tone)[:3], 1, outline=.13, shadow=False, edge=col(INK)[:3])
    finish(f)


def sound(m):
    """Waves, wood and iron. Three wooden clappers open every chapter, as in a Japanese theatre."""
    at = lambda key, d=0.: m.at(S(key), d)
    marks = sorted(CHAPTERS)
    edge = [0.] + [m.at(n) - .25 for n in marks[1:]] + [m.seconds]
    plan = [('tension', .8), ('lounge', .6), ('dream', .45), ('office', .6), ('earth', .9), ('clock', .7), ('dream', .8), ('machine', .65), ('tide', .35), ('tension', 1.), ('earth', .7)]
    for (mood, energy), a, b in zip(plan, edge, edge[1:]):
        quiet = [(at('kobe') - .5, at('near') - .1)] if mood == 'tide' else [(at('survey') - .6, at('inches'))] if mood == 'clock' else []
        m.score(mood, a, b, energy, quiet)
    for n in marks[1:]:
        for k, g in ((-.02, .5), (.30, .62), (.62, .85)):
            m.fx(m.knock(980), m.at(n) + k - .1, g, .2)
            m.fx(m.knock(640), m.at(n) + k - .085, g * .5, -.2)
    wind = lambda a, b, g=.35, lo=250, hi=1700: m.fx(m.rush(b - a, lo, hi), a, g)
    sea = lambda a, b, g=.14: m.fx(m.rush(b - a, 120, 900), a, g)
    hum = lambda a, b, g=.16, f=90: m.fx(m.rumble(b - a, f), a, g)
    end = lambda key: m.q[S(key) + 1][0] if S(key) + 1 < len(m.q) else m.seconds
    # the storm
    wind(0, end('tanker'), .42)
    for d in (1.05, 3.15):
        m.fx(m.boom(2.2, 38), d, .9)
        m.fx(m.rush(1.6, 500, 5000), d, .5)
    m.fx(m.groan(1.8, 60, 40), at('hook', 2.1), .8)
    m.fx(m.crowd(2.6), at('people'), .28)
    m.fx(m.horn(1.2, 92), at('tanker', .1), .35)
    m.fx(m.explosion(3.), at('tanker', 1.22), .8)
    m.fx(m.groan(2.4, 88, 52), at('tanker', 1.4), .9)
    m.fx(m.whoosh(.9), at('birthday', .05), .5)
    m.fx(m.bell(2.), at('birthday', .3), .35)
    wind(at('birthday', 1.3), end('birthday'), .3)
    m.fx(m.rush(3., 900, 6000), at('kansai', 1.4), .42)
    hum(at('sunk45', .6), end('sunk45'), .5, 120)
    m.fx(m.rush(1.6, 2500, 8000), at('knew', .1), .10)
    m.fx(m.rush(1.7, 1800, 6000), at('knew', 1.65), .16)
    # the old airport
    m.fx(m.rush(4., 300, 4500), at('jets', .1), .75)
    m.fx(m.whoosh(2.6, 250, 3000, False), at('roofs', .1), .6)
    m.fx(m.rush(3.4, 260, 3600), at('rattle', .0), .6)
    for k in range(16):
        m.fx(m.ping(88 + k % 3, .22), at('rattle', .3 + .15 * k), .16, (k % 5 - 2) * .3)
    m.fx(m.crowd(2.4), at('sue'), .42)
    for k in range(4):
        m.fx(m.bell(1.8, 392), at('nine', 1.25 + .42 * k), .30)
    for k in range(7):
        m.fx(m.knock(240 + 20 * k), at('nextdoor', .45 + .52 * k), .5)
    sea(at('beach'), end('noland'), .22)
    m.fx(m.whoosh(1.6, 300, 2600, False), at('three', .2), .3)
    # clay
    m.fx(m.boom(1.8, 50), at('sixty', .1), .35)
    sea(at('sixty'), end('clay'), .16)
    for k in range(3):
        m.fx(m.knock(130), at('floor', .5 + .62 * k), .55)
    m.fx(m.rush(1.2, 300, 2500), at('clay', .0), .5)
    m.fx(m.boom(1.4, 60), at('clay', .95), .5)
    for k in range(9):
        m.fx(m.tick(900 + 90 * k), at('wet', .55 + .15 * k), .22)
    m.fx(m.ping(79), at('you', .9), .3)
    m.fx(m.rush(1.9, 700, 5000), at('sponge', .6), .5)
    hum(at('shrink', .3), end('shrink'), .5, 110)
    for k in range(7):
        m.fx(m.ping(66 + 2 * (k % 4), .7), at('slow', .5 + .42 * k), .2, (k % 3 - 1) * .5)
    m.fx(m.whoosh(4.2, 200, 1400, False), at('deep', .05), .55)
    m.fx(m.boom(2., 34), at('empire', .15), .6)
    m.fx(m.groan(1.5, 70, 46), at('choice', .5), .5)
    m.fx(m.rush(1.3, 700, 5000), at('choice', 2.1), .4)
    # straws
    m.fx(m.rush(3.2, 1500, 7000), at('blanket', .2), .25)
    m.fx(m.horn(2.2, 82), at('towers', .2), .4)
    for k in range(12):
        m.fx(m.knock(95 + 6 * (k % 3)), at('pipe', .2 + .24 * k), .6)
    m.fx(m.rush(1.2, 1800, 8000), at('fill', .0), .3)
    m.fx(m.whoosh(1.4, 300, 2400), at('fill', 1.25), .45)
    m.fx(m.knock(160), at('pizza', 1.85), .7)
    m.fx(m.rush(1.6, 900, 5000), at('race', 1.4), .4)
    m.fx(m.rush(1.6, 700, 4200), at('straw', 1.5), .4)
    for k in range(22):
        m.fx(m.tick(700 + 40 * (k % 8)), at('grid', .15 + .13 * k), .3, (k % 5 - 2) * .35)
    for k in range(20):
        m.fx(m.tick(1100 + 30 * k), at('million', .05 + .055 * k), .22)
    for k in range(14):
        m.fx(m.knock(170 + 10 * (k % 4)), at('japan', .15 + .17 * k), .3)
    # mountains
    sea(at('wall'), end('ring'), .26)
    m.fx(m.groan(1.6, 72, 58), at('wall', .2), .5)
    m.fx(m.boom(2.4, 36), at('wall', 1.5), .9)
    m.fx(m.rumble(1.4, 200), at('blocks', .7), .7)
    for k in range(12):
        m.fx(m.knock(110 + 12 * (k % 4)), at('blocks', 2.1 + .15 * k), .6)
    m.fx(m.rush(1.8, 400, 4500), at('legs', .9), .7)
    m.fx(m.whoosh(2., 300, 2200), at('ring', .2), .35)
    for k in (.25, .95, 1.6):
        m.fx(m.explosion(2.2), at('dig', k), .7)
    hum(at('dig'), end('dig'), .35)
    m.fx(m.horn(1.8, 98), at('barges', .2), .35)
    for k in range(14):
        m.fx(m.tick(600 + 35 * k), at('barges', .1 + .12 * k), .25)
    m.fx(m.clank(210), at('open', 1.85), .7)
    m.fx(m.rumble(2.6, 260), at('open', 2.0), 1.)
    m.fx(m.rumble(2.6, 200), at('fall', .0), .9)
    m.fx(m.groan(1.8, 66, 44), at('even', .8), .6)
    for k in range(6):
        m.fx(m.ping(86, .35), at('radio', .2 + .33 * k), .22, (-1) ** k * .6)
    m.fx(m.ping(91, .9), at('radio', 2.0), .35)
    hum(at('belt'), end('belt'), .3, 180)
    m.fx(m.rush(2.6, 900, 6000), at('belt', .1), .2)
    m.fx(m.rumble(2.8, 220), at('yards', .1), .7)
    for k in range(4):
        m.fx(m.whoosh(.7, 400, 4000), at('earth', .9 + .62 * k), .3)
    m.fx(m.rumble(3., 90), at('island', .1), 1.)
    m.fx(m.rush(3., 400, 4500), at('island', .3), .5)
    m.fx(m.boom(2.6, 32), at('island', 1.9), .8)
    # the number
    m.fx(m.rush(2.6, 700, 4000), at('works', 1.2), .25)
    m.fx(m.knock(150), at('stopped', 2.1), 1.)
    wind(at('survey', -.1), end('inches'), .16, 200, 900)
    for k in range(4):
        m.fx(m.tick(520), at('inches', .55 + .62 * k), .6)
    m.fx(m.whoosh(.7, 300, 2000, False), at('plan19', .5), .4)
    m.fx(m.whoosh(.6, 300, 3000, False), at('real27', .0), .6)
    m.fx(m.crack(), at('real27', .85), .6)
    m.fx(m.groan(2.6, 52, 34), at('reach', .8), .9)
    m.fx(m.clank(520), at('lab', .3), .3)
    m.fx(m.rumble(1.8, 120), at('lab', 1.9), .7)
    sea(at('low'), end('low'), .4)
    m.fx(m.rumble(2.6, 180), at('eleven', .3), .7)
    for k in range(3):
        m.fx(m.boom(1.6, 42), at('heavier', .75 + 1.0 * k), .9)
    hum(at('anyway'), end('anyway'), .7)
    for k in range(5):
        m.fx(m.whoosh(.4, 900, 6000), at('slips', .2 + .27 * k), .3, .4)
    m.fx(m.rush(3.0, 1500, 6000), at('longest', .5), .14)
    m.fx(m.boom(2.6, 40), at('longest', 2.1), .6)
    # the glider
    for k in range(14):
        m.fx(m.tick(760 + 50 * (k % 5)), at('piano', .1 + .15 * k), .22)
    m.fx(m.ping(81, 1.6), at('piano', 2.3), .4)
    wind(at('glider'), at('glider', 2.2), .22, 500, 2600)
    m.fx(m.whoosh(2.4, 300, 3000), at('mile', .3), .35)
    wind(at('air'), end('nozzle'), .2, 500, 3000)
    m.fx(m.whoosh(2.2, 120, 1600, False), at('ten', .3), .6)
    m.fx(m.boom(2.4, 36), at('ten', 2.5), .6)
    for k in range(26):
        m.fx(m.clank(620 + 70 * (k % 5)), at('same', .3 + .11 * k), .14, (k % 5 - 2) * .4)
    m.fx(m.crowd(2.6), at('workers'), .4)
    for k in range(6):
        m.fx(m.clank(380), at('workers', .2 + .4 * k), .3, (-1) ** k * .5)
    m.fx(m.rumble(1.8, 150), at('basement', .7), .8)
    m.fx(m.groan(2.8, 58, 46), at('speeds', .3), .6)
    m.fx(m.groan(1.1, 90, 130), at('bend', 1.05), .7)
    m.fx(m.crack(), at('bend', 2.15), 1.)
    m.fx(m.rumble(2.8, 260), at('ore', 1.2), .8)
    m.fx(m.clank(300), at('notenough', .6), .4)
    # jacks
    m.fx(m.whoosh(.5, 1200, 7000, False), at('tire', .0), .25)
    for k in range(5):
        m.fx(m.clank(460), at('tire', .6 + .26 * k), .3)
    m.fx(m.boom(2.6, 38), at('columns', .4), .6)
    for k in range(5):
        m.fx(m.ping(70 + 3 * k, .8), at('tube', .5 + .6 * k), .2)
    for k in range(4):
        m.fx(m.alarm(.35, 620), at('red', .95 + .5 * k), .6)
    for k in range(9):
        m.fx(m.knock(120 + 14 * (k % 2)), at('night', .2 + .33 * k), .5)
    hum(at('four', 1.8), end('four'), .5, 160)
    m.fx(m.clank(190), at('four', 1.8), .6)
    m.fx(m.groan(1.6, 74, 92), at('gap', .3), .7)
    m.fx(m.whoosh(1.1, 1800, 7000), at('plate', .15), .3)
    m.fx(m.clank(250), at('plate', 1.5), .7)
    m.fx(m.boom(1.6, 44), at('plate', 2.2), .7)
    m.fx(m.groan(2., 110, 96), at('folds', .3), .35)
    m.fx(m.rush(3.2, 300, 3800), at('opens', .2), .6)
    m.fx(m.crowd(3.2), at('opens', .4), .5)
    m.fx(m.whoosh(2.2, 200, 1400, False), at('under32', .5), .5)
    for k in range(4):
        m.fx(m.bell(1.4, 523), at('twenty', .15 + .675 * k), .22)
    # the earthquake
    m.fx(m.rumble(3.6, 60), at('quake', .8), 1.6)
    m.fx(m.explosion(3.), at('quake', .95), .8)
    for k in range(18):
        m.fx(m.ping(84 + k % 4, .2), at('quake', 1.0 + .13 * k), .14, (k % 5 - 2) * .3)
    sea(at('kobe'), end('kobe'), .10)
    m.fx(m.bell(4., 196), at('kobe', .2), .5)
    m.fx(m.rumble(2.2, 70), at('near', .0), .8)
    m.fx(m.groan(2.8, 62, 78), at('sway', .0), .9)
    for k in range(16):
        m.fx(m.ping(92 + k % 3, .18), at('sway', .1 + .14 * k), .12, (k % 5 - 2) * .4)
    m.fx(m.rush(2.6, 600, 5000), at('second', .5), .3)
    m.fx(m.rumble(1.6, 90), at('faster', .1), .7)
    m.fx(m.groan(1.2, 70, 90), at('butjack', .4), .5)
    m.fx(m.groan(1.4, 60, 38), at('butjack', 1.9), .7)
    sea(at('lower'), end('lower'), .35)
    # 1:38
    wind(at('jebi'), end('stairs'), .48)
    m.fx(m.whoosh(1.3, 300, 5000), at('gust', .6), .9)
    m.fx(m.rush(2.2, 500, 4200), at('gust', 1.0), .7)
    m.fx(m.horn(1.6, 78), at('loose', .6), .5)
    m.fx(m.explosion(3.2), at('loose', 2.48), 1.)
    m.fx(m.groan(2.6, 84, 46), at('loose', 2.6), .9)
    for k in range(22):
        m.fx(m.knock(70), at('crew', .1 + .125 * k), .35, .3)
    for k in (.2, 1.5):
        m.fx(m.boom(2.4, 34), at('waves', k), 1.)
        m.fx(m.rush(1.8, 400, 5000), at('waves', k), .7)
    m.fx(m.rush(3.6, 500, 5000), at('stairs', .2), .6)
    for k in (1.8, 2.3, 2.7, 3.0):
        m.fx(m.crack(), at('stairs', k), .4)
    m.fx(m.boom(2., 30), at('stairs', 3.0), .9)
    sea(at('dark', 2.2), end('dark'), .3)
    m.fx(m.horn(1.6, 130), at('dark', 2.4), .28)
    m.fx(m.rush(2.8, 600, 4500), at('days17', .1), .35)
    for k in range(17):
        m.fx(m.tick(800 + 20 * k), at('days17', .2 + .145 * k), .28)
    sea(at('over'), end('over'), .3)
    m.fx(m.whoosh(1.2, 400, 3500), at('over', 1.5), .5)
    # up again
    for k in range(3):
        m.fx(m.boom(1.6, 46), at('again', 1.85 + .5 * k), .8)
    m.fx(m.rush(1.6, 300, 1800), at('nine_ft', .4), .4)
    for k in range(13):
        m.fx(m.knock(100 + 12 * (k % 4)), at('more', .2 + .16 * k), .55)
    for k in range(9):
        m.fx(m.knock(84), at('runway', 1.45 + .30 * k), .7)
    hum(at('landing'), at('landing', 1.4), .5, 130)
    m.fx(m.rush(2., 300, 3800), at('landing', 1.3), .7)
    m.fx(m.whoosh(.35, 1800, 7000), at('landing', 2.65), .7)
    m.fx(m.tick(900), at('card', 2.9), .6)
    sea(at('study'), end('nothing'), .32)
    m.fx(m.boom(3., 32), at('study', 3.6), .6)
    m.fx(m.crowd(1.8), at('nobody'), .4)
    for k in range(6):
        m.fx(m.clank(420 + 60 * (k % 3)), at('nobody', .1 + .24 * k), .35, (-1) ** k * .5)
    for k in range(6):
        m.fx(m.knock(110 + 10 * (k % 2)), at('someone', .5 + .72 * k), .6)
    m.fx(m.crowd(3.), at('passengers'), .5)
    hum(at('bag'), end('bag'), .3, 150)
    m.fx(m.ping(84, 1.2), at('bag', 1.2), .4)
    sea(at('end'), m.seconds, .3)
    m.fx(m.tick(480), at('end', 2.6), .8)
    m.fx(m.groan(1.6, 46, 38), at('end', 2.5), .4)
    # the narrator always stays clear: under a spoken line no noise may be louder than this
    import numpy as np
    from scipy.ndimage import gaussian_filter1d
    rate, step = 48000, 480
    env = np.ones(len(m.effects) // step + 2, np.float32)
    for a, b in m.q:
        loud = float(np.sqrt((m.effects[int(a * rate):int(b * rate)] ** 2).mean()))
        if loud > .25:
            env[max(0, int((a - .12) * rate / step)):int((b + .12) * rate / step)] = .25 / loud
    env = gaussian_filter1d(env, 9)
    m.effects *= np.interp(np.arange(len(m.effects)) / step, np.arange(len(env)), env).astype(np.float32)[:, None]
