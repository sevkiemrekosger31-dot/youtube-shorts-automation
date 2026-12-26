topic('tgd-a-staircase-for-ships',
      'How Ships Climb a Staircase to Get Past This Giant Dam',
      'Beside the Three Gorges Dam in China, ships of up to ten thousand tons go up a staircase of five giant locks, and gravity does the lifting.',
      'land',
      ['https://en.wikipedia.org/wiki/Three_Gorges_Dam'],
      ['China', 'ship locks', 'machines', 'how it works'],
      """
Stairs for ships|To get past this dam, ships climb a flight of stairs.
360 ft up|Behind China's Three Gorges Dam, the water is up to three hundred sixty feet higher. How does a ship climb that?
Five steps|Beside the dam sit five giant tubs, each one higher than the last.
Steel gates|Huge steel gates stand between them.
918 ft long|So every step holds its own water, in a tub over nine hundred feet long.
The valve|Now the bottom one. The gate shuts, a valve opens, and water runs down from the step above.
10,000 tons|The water rises, and lifts a ten-thousand-ton ship along with it.
Next step|Once both sides are level, the next gate opens, and the ship moves on.
About 4 hours|Five tubs later, about four hours in all, it's at the top.
Only gravity|Nothing hoists it. Gravity does all the lifting.
Water down, ships up|The water runs down the stairs, and the ships climb up.
""", """
establish|five giant tubs|raise|block concrete 40 728 498 62|block concrete 40 666 384 62|block concrete 40 604 270 62|block concrete 40 542 156 62
follow|steel gates|lower|panel steel 530 616 8 112|panel steel 416 554 8 112|panel steel 302 492 8 112|panel steel 188 430 8 112
establish|holds its own water|raise|block water 40 440 148 102|block water 196 502 106 102|block water 310 564 106 102|block water 424 688 106 40
detail|a valve opens|flow|tube steel 466 744 74 22|panel steel 644 678 8 112|block water 538 750 142 40|arrow glass 462 696 18 46
detail|the water rises|lift|hull steel 546 666 90 46|block water 538 688 106 62
follow|the next gate opens|slide|arrow brass 612 622 -120 32
establish|five tubs later|fit|hull steel 86 418 94 46|hull steel 318 542 90 46
section|gravity|flow|3
""", 'each one higher than the last', [['a valve opens', 'water runs down'], ['the water rises', 'lifts a ten-thousand-ton ship']], 2)
