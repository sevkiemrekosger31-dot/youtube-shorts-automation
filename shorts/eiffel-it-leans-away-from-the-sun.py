topic('eiffel-it-leans-away-from-the-sun',
      'The Eiffel Tower Leans Away From the Sun',
      'On a sunny day, the top of the Eiffel Tower can move up to seven inches, and at night it comes back again.',
      'land',
      ['https://en.wikipedia.org/wiki/Eiffel_Tower'],
      ['Paris', 'iron', 'physics', 'how it works'],
      """
It leans|The Eiffel Tower leans away from the sun.
7 in|The top can move as much as seven inches. So how does sunlight push eight thousand tons of iron?
Four iron legs|It doesn't push at all. Start with four iron legs, standing on stone.
Floor by floor|They lean in toward each other, floor by floor.
1,083 ft|Then they join, and it's one thin tower, more than a thousand feet tall.
One sunny side|Now the sun comes up, and it only hits one side.
Hot iron grows|That side warms up, and warm iron gets a little longer.
Cool side|The side in the shade stays cool, so it stays shorter.
The lean, exaggerated|One side's longer than the other, so the whole top bends away from the heat.
Back by morning|At night the iron cools, both sides match, and the tower straightens up again.
Here comes the sun|And when the sun comes back, the Eiffel Tower leans away from it.
""", """
establish|four iron legs|raise|cable steel 301 694 -46 96 5 7|cable steel 391 694 46 96 5 7|block stone 246 782 48 8 2 180|arch steel 292 697 136 62
follow|floor by floor|lower|beam steel 292 684 136 12|cable steel 327 595 -24 89 4 5|cable steel 378 595 24 89 4 5|beam steel 320 585 80 10
establish|one thin tower|raise|taper steel 330 400 60 186|taper steel 347 320 26 80|beam steel 344 310 32 11|beam steel 357 235 6 76
establish|sun comes up|spin|gear steel 66 296 100 100|disc steel 81 311 70 70|arrow brass 186 370 130 34|arrow brass 160 516 140 34
detail|warm iron|trace|cable copper 347 400 -17 186|cable copper 354 320 -7 80|cable copper 327 595 -24 89|cable copper 301 694 -46 96
section|stays cool|trace|cable glass 373 400 17 186|cable glass 366 320 7 80|cable glass 393 595 24 89|cable glass 419 694 46 96
follow|bends away|slide|arrow copper 384 262 96 40|cable copper 404 235 -40 351
section|both sides match|trace|2
""", 'it only hits one side', [['that side warms up', 'warm iron gets a little longer'], ["one side's longer than the other", 'the whole top bends away']], 2, None)
