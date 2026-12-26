topic('huajiang-two-thousand-feet-of-air',
      'What Holds Up a Road With 2,000 Feet of Air Below?',
      'The highest bridge in the world crosses a canyon in China, and nothing stands underneath it. Look up instead of down to see why it stays.',
      'land',
      ['https://en.wikipedia.org/wiki/Huajiang_Canyon_Bridge', 'https://en.wikipedia.org/wiki/One_World_Trade_Center'],
      ['China', 'suspension bridge', 'highest bridge', 'how it works'],
      """
Nothing underneath|Under this road, there's nothing but two thousand feet of air.
The world's highest|It's the Huajiang Canyon Bridge in China, the highest bridge in the world. So what's holding it up?
2,051 ft|The canyon drops two thousand and fifty-one feet below the road.
No leg|A leg that tall would beat every building in America. So nobody built one.
Two towers|Instead, two giant towers stand up on the rims, one on each side.
4,660 ft|Steel cables cross the gap, forty-six hundred and sixty feet from tower to tower.
The road|Thinner ropes hang from the cables, and the road hangs from the ropes.
Into the cliffs|The road pulls down, the cables pull tight, and the towers push that weight into the cliffs.
From 70 minutes to 1|Getting across used to take seventy minutes. Now it's about one.
Just air|So there's still nothing under this road. The cliffs hold it up.
""", """
establish|canyon drops|raise|block water 285 768 150 22|block stone 40 460 92 330 2 548|wedge stone 130 460 172 330|wedge stone 590 460 -172 330
detail|that tall|slide|arrow slate 340 462 40 304
follow|two giant towers|raise|block concrete 120 296 18 164 2 462
follow|cross the gap|lower|sag steel 129 300 462 132|cable steel 129 300 -85 146|cable steel 591 300 85 146
follow|the road hangs|lift|truss steel 40 446 640 14|hangers steel 129 300 462 146
section|pull tight|trace|3
establish|about one|trace|4
""", 'a leg that tall would beat', [['ropes hang from the cables', 'the road hangs from the ropes'], ['the cables pull tight', 'the towers push that weight']], 3)
