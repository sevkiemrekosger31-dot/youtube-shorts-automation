topic('verrazzano-towers-that-lean-with-the-planet',
      "Why This New York Bridge's Towers Aren't Parallel",
      'The towers of the Verrazzano Bridge are farther apart at the top than at the bottom, and the reason is the shape of the planet.',
      'water',
      ['https://en.wikipedia.org/wiki/Verrazzano-Narrows_Bridge'],
      ['New York', 'suspension bridge', 'engineering', 'how it works'],
      """
Not parallel|The two towers of this New York bridge aren't parallel. On purpose.
1.6 in|It's the Verrazzano. At the top, the towers are one and five-eighths inches farther apart than at the bottom. What went wrong?
693 ft|Nothing. Each tower goes straight up, six hundred and ninety-three feet.
Main cables|Steel cables hang between them, each one three feet thick.
4,260 ft|The road hangs below. It's forty-two hundred and sixty feet from tower to tower.
Earth's curve|And over that distance, the Earth itself curves away a little.
Staten Island side|Over here, gravity pulls straight down, toward the middle of the planet.
Brooklyn side|Over there, it pulls toward the same middle, so the angle changes a tiny bit.
Spread, exaggerated|Both towers stand perfectly straight, so their tops spread apart.
Parallel lines|Make them parallel, and at least one of them would be leaning.
Round planet|So the towers aren't parallel, because they're standing on a ball.
""", """
establish|straight up|raise|cable steel 144 300 24 400 8 3|cable steel 555 300 -24 400 8 3|block concrete 150 694 56 96 2 364|beam steel 140 290 30 14 2 410
follow|cables hang|lower|sag steel 155 300 410 262|cable steel 155 300 -115 270|cable steel 565 300 115 270
establish|the road hangs|lift|truss steel 40 582 640 22|hangers steel 155 300 410 284
follow|curves away|raise|dome stone 20 712 680 78
detail|gravity pulls|trace|cable copper 155 300 34 572
detail|it pulls|trace|cable copper 565 300 -34 572
establish|spread apart|slide|arrow brass 138 318 -100 54|arrow brass 582 318 100 54
follow|parallel|lower|cable glass 190 300 2 392 2 338
""", 'one of them would be leaning', [['toward the same middle', 'the angle changes'], ['stand perfectly straight', 'their tops spread apart']], 7, None)
