topic('akashi-the-earthquake-that-made-it-longer',
      'How an Earthquake Made This Bridge 3 Feet Longer',
      'The towers of the Akashi Kaikyo Bridge were already standing when the Kobe earthquake hit. Afterward, the gap between them was wider.',
      'water',
      ['https://en.wikipedia.org/wiki/Akashi_Kaikyo_Bridge'],
      ['Japan', 'suspension bridge', 'earthquake', 'engineering'],
      """
Three feet longer|An earthquake made this bridge three feet longer before it opened.
6,532 ft|It's the Akashi Kaikyo Bridge in Japan, over a mile between its towers. What could stretch something that big?
January 1995|In January nineteen ninety-five, the towers were up, but the road wasn't.
Magnitude 7.3|Then the Kobe earthquake hit, with a magnitude of seven point three.
Moved apart|The ground under the towers shifted, and each tower moved with it.
3.3 ft wider|When it stopped, the gap between them was about three feet wider.
Built for 8.5|Both towers held. They're built for even stronger earthquakes.
Main cables|Steel cables run from tower to tower, and they carry the road.
A longer road|So the engineers left the towers alone, and made the road longer.
6.6 ft in a day|It still moves today. In the heat, it can grow over six feet in one day.
Longer than planned|That's why this bridge is three feet longer than anyone planned.
""", """
establish|the towers were up|raise|truss steel 150 380 30 310 2 390|block concrete 134 690 62 100 2 390|block slate 40 790 312 56 2 328|block concrete 40 626 56 164 2 584
detail|earthquake hit|slide|arrow copper 346 802 -130 32|arrow copper 374 802 130 32
follow|each tower moved|slide|arrow brass 140 470 -96 36|arrow brass 580 470 96 36
establish|the gap|trace|cable brass 182 620 356 2
section|both towers held|trace|0
establish|steel cables run|lower|sag steel 165 380 390 215|cable steel 165 380 -110 250|cable steel 555 380 110 250|hangers steel 165 380 390 234
follow|made the road longer|fit|block copper 340 610 40 24|truss steel 58 612 282 20|truss steel 380 612 282 20
section|it can grow|trace|6
""", 'the gap between them', [['the ground under the towers shifted', 'each tower moved with it'], ['left the towers alone', 'made the road longer']], 5)
