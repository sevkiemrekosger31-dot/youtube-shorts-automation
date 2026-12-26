topic('gg-nineteen-men-in-a-net',
      'Nineteen Men Fell Off the Golden Gate Bridge and Lived',
      'During construction of the Golden Gate Bridge, nineteen men fell toward the water and survived. Something soft was waiting under the road.',
      'water',
      ['https://en.wikipedia.org/wiki/Golden_Gate_Bridge'],
      ['San Francisco', 'suspension bridge', 'safety net', 'how it was built'],
      """
Nineteen men fell|Nineteen men fell off the Golden Gate Bridge and lived.
220 ft up|The water was more than two hundred feet below them. So what caught them?
Two steel towers|First came two steel towers, seven hundred forty-six feet high.
Main cable|Steel cables went over the top, to hold everything up.
The unfinished road|The road was hung piece by piece, with only open air underneath.
The safety net|So a safety net was stretched under them, and it moved along with the work.
The net stretches|When a man fell, the net stretched. It sank, and slowed him down little by little.
A slower stop|A slower stop means a smaller force. That's what saved them.
Half Way to Hell Club|The men it saved gave themselves a name: the Half Way to Hell Club.
February 1937|It couldn't save everyone. In nineteen thirty-seven, a scaffold broke through, and ten men died.
Caught by a net|But nineteen men fell off this bridge, and a net caught them.
""", """
establish|two steel towers|raise|truss steel 150 300 34 402 2 386|block concrete 136 694 62 96 2 386
follow|steel cables|lower|sag steel 167 300 386 240|cable steel 167 300 -127 262|cable steel 553 300 127 262
establish|the road was hung|lift|truss steel 40 560 254 22|truss steel 426 560 254 22|hangers steel 167 300 386 262
detail|a safety net|slide|truss marble 262 638 196 34|cable marble 268 582 2 58 2 20|cable marble 430 582 2 58 2 20
detail|the net stretched|slide|arrow brass 340 566 40 78|sag marble 284 668 152 26
section|a slower stop|trace|3
follow|gave themselves a name|reveal|3
section|couldn't save everyone|reveal|0
""", 'only open air underneath', [['the net stretched', 'slowed him down'], ['a slower stop means', 'a smaller force']], 3)
