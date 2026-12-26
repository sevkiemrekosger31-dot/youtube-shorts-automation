topic('gg-the-day-it-went-flat',
      'The Day the Golden Gate Bridge Went Flat',
      'In 1987, about three hundred thousand people stood on the Golden Gate Bridge at the same time, and the arch in the road disappeared.',
      'water',
      ['https://en.wikipedia.org/wiki/Golden_Gate_Bridge'],
      ['San Francisco', 'suspension bridge', 'history', 'how it works'],
      """
It went flat|One Sunday in nineteen eighty-seven, the Golden Gate Bridge went flat.
300,000 people|About three hundred thousand people were standing on it at once. So was it about to break?
Two towers|Start with two steel towers. In the end, they carry everything.
Main cables|Steel cables drape between them, and ropes hang down to the road.
Arch, exaggerated|Normally, that road isn't flat. It arches up a little in the middle.
The crowd|But the bridge was turning fifty, so they closed it to cars, and everybody walked on.
45 million pounds|Figure a hundred and fifty pounds each. That's forty-five million pounds.
Pulled down|All that weight pulls the cables down, and the road sinks with them.
No more arch|So the arch disappears, and the road goes flat.
Under 40%|The cables were fine. They stayed under about forty percent of their limit.
Back up again|Then the crowd went home, and the flat bridge arched right back up.
""", """
establish|two steel towers|raise|truss steel 150 300 34 402 2 386|block concrete 136 694 62 96 2 386
follow|cables drape|lower|sag steel 167 300 386 246|cable steel 167 300 -127 270|cable steel 553 300 127 270|hangers steel 167 300 386 268
detail|arches up|fit|arch glass 40 566 640 40
detail|walked on|slide|taper copper 192 559 9 16 17 21|disc marble 193 552 7 7 17 21
follow|forty-five million|lower|arrow brass 206 486 26 58 7 47
follow|pulls the cables|lower|arrow copper 334 400 52 112
establish|goes flat|fit|truss steel 40 576 640 22
section|stayed under|trace|1
""", 'all that weight pulls the cables', [['steel cables drape between them', 'ropes hang down to the road'], ['all that weight', 'the road sinks with them']], 3, None)
