"""Individually sourced, offline storyboards. Never recycle reserved or published episodes."""

def gateway():
    return dict(
        theme='Gateway Arch', section='gateway', format='Build',
        title='Why Firefighters Sprayed the Gateway Arch Before It Was Finished',
        plot='One steel section left. Follow the crew up the Gateway Arch in St. Louis and see why a fire hose mattered on the final morning. Animated reconstruction with movement and clearances exaggerated for clarity.',
        sources=[
            'https://www.nps.gov/jeff/planyourvisit/architecture.htm',
            'https://www.nps.gov/jeff/faqs.htm',
            'https://mohistory.org/blog/gateway-arch-3',
            'https://www.upi.com/Archives/1965/10/29/St-Louis-tops-off-lofty-Gateway-Arch/2221509071536/',
        ],
        tags=['Gateway Arch','St. Louis','Eero Saarinen','engineering','construction'],
        scenes=[
            ['ST. LOUIS • 1965', 'Why are firefighters hosing down an arch?'],
            ['ONE PIECE LEFT', 'Nothing’s burning. Look at that gap. Your last piece won’t fit.'],
            ['TWO YEARS EARLIER', 'Rewind to nineteen sixty-three. You’re building Eero Saarinen’s Gateway Arch in Saint Louis.'],
            ['TRIANGULAR SECTIONS', 'You weld steel sections together, one on top of another.'],
            ['CLIMBING CRANES', 'Watch the cranes. They climb right up the legs as you build.'],
            ['530 FEET UP', 'At five hundred thirty feet, you brace the two sides together.'],
            ['OCTOBER 28, 1965', 'Now you’re down to one piece. You can push the legs apart with hydraulic jacks.'],
            ['SOUTH LEG', 'But here comes the sun. Heat makes the steel expand, throwing the tips out of line.'],
            ['COLD WATER', 'So firefighters spray the south leg to keep it cool.'],
            ['THE KEYSTONE', 'Lower the last piece. Slowly. Now release the pressure.'],
            ['CONGRATULATIONS!', 'Congratulations, you just built the Gateway Arch!'],
            ['630 FEET', 'And that fire hose? It helped two ends meet, six hundred thirty feet in the air.'],
        ],
    )


def empire():
    return dict(
        theme='Empire State Building', section='plan', format='Build', focus_scene=2, ground='land',
        title='Where Did They Keep the Steel for the Empire State Building?',
        plot='A skyscraper in a hurry and a Manhattan job site with no space for stockpiles. Follow a shipment from the East River to Fifth Avenue. Illustrated construction sequence. Dimensions simplified.',
        sources=['https://www.esbnyc.com/about/architecture-design',
                 'https://old.skyscraper.org/EDUCATION/lesson_plans/DBQ_doc.pdf#page=18',
                 'https://www.skyscraper.org/supertall/building/empire-state-building/'],
        tags=['Empire State Building','New York','engineering','Art Deco'],
        scenes=[
            ['FIFTH AVENUE', 'Where do you store a skyscraper?'],
            ['NEW YORK • 1930', 'It’s nineteen thirty. You’re building the tower designed by Shreve, Lamb and Harmon.'],
            ['NO STORAGE', 'Look at your site. There’s no room to stockpile the steel.'],
            ['TWO FLOORS', 'So you order enough for two floors at a time, two days ahead.'],
            ['EAST RIVER', 'Boats carry the steel to the East River docks. Trucks take it across town.'],
            ['STREET TO SKY', 'A derrick lifts each load. The crew has to be ready the moment it arrives.'],
            ['THE FRAME', 'Now look how quickly that frame climbs. About four and a half stories a week.'],
            ['THE MAST', 'Crown it with a stainless steel mast. It’s May first, nineteen thirty-one.'],
            ['CONGRATULATIONS!', 'Congratulations, you just built the Empire State Building!'],
            ['TWO DAYS AHEAD', 'The trick was down here. Your next two floors arrived just when you needed them.'],
        ],
        parts=[
            [0,247,735,226,31,'rect','stone',1,0],
            [1,260,684,10,51,'rect','iron',9,24], [1,258,681,206,6,'rect','iron',1,0],
            [2,251,681,218,54,'rect','stone',1,0], [2,263,688,9,39,'window','glass',11,18],
            [2,345,702,30,33,'rect','slate',1,0],
            [3,276,638,168,44,'rect','stone',1,0], [3,284,642,9,36,'window','glass',9,18],
            [4,293,571,134,68,'rect','stone',1,0], [4,302,574,8,60,'window','glass',7,18],
            [5,307,456,106,115,'rect','stone',1,0], [5,314,460,8,110,'window','glass',7,14],
            [6,307,327,106,129,'rect','stone',1,0], [6,314,331,8,125,'window','glass',7,14],
            [6,318,300,84,27,'rect','stone',1,0], [6,325,303,7,22,'window','glass',5,16],
            [7,330,280,60,20,'rect','iron',1,0], [7,341,262,38,18,'rect','iron',1,0],
            [7,350,220,20,43,'rect','iron',1,0], [7,350,213,20,7,'dome','iron',1,0],
            [8,333,295,54,4,'rect','gold',1,0],
        ],
    )


def washington():
    return dict(
        theme='Washington Monument', section='plan', format='Build', focus_scene=4, ground='land',
        title='Why Does the Washington Monument Change Color?',
        plot='A line in the marble records a long pause in the construction of the Washington Monument. The colors and stone courses are exaggerated in this illustration.',
        sources=['https://www.nps.gov/places/000/information-panel-washington-the-man-the-monument-the-city.htm',
                 'https://www.nps.gov/articles/000/build-your-own-washington-monument.htm',
                 'https://home.nps.gov/articles/000/wamocap.htm'],
        tags=['Washington Monument','Washington DC','architecture','marble'],
        scenes=[
            ['LOOK CLOSER', 'Why does this tower change color?'],
            ['WASHINGTON • 1848', 'It’s eighteen forty-eight. In Washington, you’re starting a giant stone obelisk.'],
            ['MARBLE', 'Lay the marble in rows. Keep an eye on the color.'],
            ['1854', 'You reach about a hundred fifty feet. Then construction stops.'],
            ['1879', 'Jump ahead to eighteen seventy-nine. You’re building again, with stone from a different quarry.'],
            ['THE SEAM', 'From the ground, you can spot the change. Even the lengths of the blocks are different.'],
            ['500 FEET', 'Keep going until the shaft reaches five hundred feet. Now comes the point.'],
            ['DECEMBER 1884', 'Finish the pyramid with a tiny aluminum tip, less than nine inches tall.'],
            ['CONGRATULATIONS!', 'Congratulations, you just built the Washington Monument!'],
            ['A QUARTER CENTURY', 'That line in the marble? You’re looking at a twenty-five year pause.'],
        ],
        parts=[
            [0,305,735,110,34,'rect','stone',1,0], [1,323,711,74,24,'rect','stone',1,0],
            [2,324,648,72,63,'rect','stone',1,0], [2,354,714,12,21,'rect','slate',1,0],
            [3,325,600,70,48,'rect','stone',1,0], [4,326,576,68,24,'rect','marble',1,0],
            [5,327,489,66,87,'rect','marble',1,0], [5,329,384,62,105,'rect','marble',1,0],
            [6,331,285,58,99,'rect','marble',1,0], [6,343,295,8,6,'window','glass',2,26],
            [7,331,235,58,50,'roof','marble',1,0], [8,357,231,6,10,'roof','iron',1,0],
        ],
    )


def standby(history):
    seen = {item.get('theme') for item in history}
    for build in (gateway, empire, washington):
        story = build()
        if story['theme'] not in seen:
            print('Using reviewed reserve:', story['theme'], flush=True)
            return story
    raise RuntimeError('No verified short for this slot. All reviewed reserves have been used.')
