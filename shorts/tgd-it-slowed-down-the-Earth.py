topic('tgd-it-slowed-down-the-Earth',
      'How One Lake in China Made Your Day Longer',
      'The lake behind the Three Gorges Dam is so heavy that it slows the whole Earth down, by a hair. Here is the physics, with a figure skater.',
      'bench',
      ['https://en.wikipedia.org/wiki/Three_Gorges_Dam'],
      ['China', 'dam', 'Earth', 'how it works'],
      """
A longer day|Filling one lake in China made your day longer.
0.06 microseconds|NASA did the math: about sixty billionths of a second. So how does a lake slow down a planet?
Three Gorges Dam|Start with the dam, almost six hundred feet of concrete.
10 trillion gallons|Behind it, a river backs up: ten trillion gallons of water.
No dam, no lake|Without the dam, it runs off, and spreads around the oceans.
Earth, cut open|Now cut the Earth open, seen from the South Pole. It turns around its center line.
Farther out|Parked in this lake, the water sits a little farther from that line.
Like a skater|Think of a skater. She opens her arms, and the spin slows down.
Each turn takes longer|Same here. More weight farther out, and every turn takes a bit longer.
45,000 years|You won't notice. It takes about forty-five thousand years to add up to a second.
A very full lake|Your day is longer, because of one very full lake.
""", """
establish|start with the dam|raise|wedge concrete 262 366 252 384|block stone 40 750 560 40
follow|backs up|raise|block water 40 388 222 362
detail|runs off|slide|arrow glass 520 676 150 58
establish|cut the Earth|spin|ring water 420 240 250 250|disc copper 442 262 206 206|wheel copper 446 266 198 198|disc steel 500 320 90 90
detail|farther from that|slide|arrow water 594 344 76 42
follow|opens her arms|slide|arrow water 496 344 -76 42
section|every turn|trace|3
overhead|add up|trace|1
""", 'without the dam', [['she opens her arms', 'the spin slows down'], ['more weight farther out', 'every turn takes a bit longer']], 3)
