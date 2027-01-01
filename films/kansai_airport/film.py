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
    ('island', 'And out of the water|comes an *island.*', None, .60),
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
    ('loose', 'Two minutes later, a loose *tanker*|runs into the *bridge.*', None, .25),
    ('crew', 'All *eleven* people on board survive.|But the bridge is *closed.*', None, .28),
    ('waves', 'Waves *sixteen feet* high|roll in over the wall.', None, .22),
    ('stairs', 'The water finds the *stairs.*|And the *power* room is in the basement.', None, .30),
    ('dark', 'That night, people sleep on the *floor.*|In the morning, *boats* come for them.', None, .28),
    ('days17', 'It takes *seventeen days*|to get the big terminal running.', None, .28),
    ('over', 'The sea never *broke* the wall.|It just came in over the *top.*', None, .55),
    # --- forty-five feet and counting ---
    ('again', 'So what do they do?|What they\'ve *always* done. They go *up.*', None, .25),
    ('nine_ft', 'The wall grows by almost *nine feet.*', None, .22),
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
    from films.kansai_airport import part1, part2, part3, part4
    part3.INDEX.update(S.at)
    return part1.SHOTS + part2.SHOTS + part3.SHOTS + part4.SHOTS


SHOTS = _shots()


def draw(f):
    from films.kansai_airport import press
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
    draw(f)


def sound(m):
    m.score('tide')
