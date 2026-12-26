topic('shanghai-a-twist-that-fights-the-wind',
      'Why Is This Skyscraper Twisted by a Third of a Turn?',
      'The Shanghai Tower turns one hundred and twenty degrees on its way up. It looks like art, but the real reason is the wind.',
      'land',
      ['https://en.wikipedia.org/wiki/Shanghai_Tower'],
      ['Shanghai', 'skyscraper', 'wind', 'how it works'],
      """
Twisted on purpose|This skyscraper is twisted by a third of a turn, on purpose.
2,073 ft|It's the Shanghai Tower, over two thousand feet tall. Why would anybody twist a building?
Wind|Up here, the wind never leaves it alone.
Swirls|It doesn't just push. It peels off the sides in swirls.
All together|On a straight tower, every floor does that in one rhythm, and the swirls tug it side to side.
The twist|So the glass skin turns as it climbs, about one degree per floor.
120 degrees|By the top, it's turned one hundred and twenty degrees.
Out of step|Now every floor meets the wind at a different angle, and the swirls fall out of step.
24%|It's designed to cut the wind load by twenty-four percent.
$58 million|Less wind means less steel, and that saved about fifty-eight million dollars.
Not for looks|So this skyscraper isn't twisted for looks. It's twisted to confuse the wind.
""", """
establish|the wind|raise|taper glass 218 235 180 555|arrow slate 66 330 130 44|arrow slate 66 480 120 44
follow|peels off|spin|blade glass 380 296 54 54|blade glass 384 436 54 54|blade glass 386 576 54 54
detail|tug it|slide|arrow brass 350 252 96 32|arrow brass 366 382 96 32|arrow brass 380 512 96 32
follow|turns as it climbs|raise|taper water 214 231 188 559|cable steel 252 605 -34 185|cable steel 298 420 -46 185|cable steel 327 235 -28 185
follow|by the top|raise|cable steel 321 605 -58 185|cable steel 350 420 -30 185|cable steel 346 235 4 185|cable steel 372 512 -19 278
section|different angle|slide|arrow brass 350 246 124 46|arrow copper 246 376 -124 46|arrow brass 380 506 124 46
establish|cut the wind load|trace|3
detail|less steel|reveal|0
""", 'the wind never leaves it alone', [['the glass skin turns', "it's turned one hundred and twenty degrees"], ['every floor meets the wind', 'the swirls fall out of step']], 3, [2073, 'tall'])
