topic('hzmb-a-bridge-that-dives-into-the-sea',
      'This Bridge Drives Into the Ocean and Disappears',
      'Out at sea near Hong Kong, a giant bridge simply vanishes. The road is still there. It dives through an island that people built.',
      'water',
      ['https://en.wikipedia.org/wiki/Hong_Kong%E2%80%93Zhuhai%E2%80%93Macau_Bridge'],
      ['Hong Kong', 'bridge', 'tunnel', 'how it works'],
      """
Into the ocean|This bridge drives straight into the ocean and disappears.
34 miles|It links Hong Kong and Macau, thirty-four miles in all. So where does the road go?
On concrete legs|Out here it's a normal bridge, a steel road on concrete legs.
Room for ships|In some spots it hangs from cables, so ships can pass underneath.
The problem|But then the road has to go under. If it just dipped into the waves, the sea would pour in.
A new island|So they built an island in open water, where there wasn't one before.
The ramp|And it's really a ramp. The road rolls down inside, and the island keeps the water out.
4.2 miles|At the bottom it turns into a tunnel, more than four miles long.
Back up|A second island lifts the road back up.
Ships on top|And in between, ships sail right over the cars.
Still a road|So the bridge never ended. It just dove under the ocean.
""", """
establish|a steel road|raise|beam steel 40 668 130 10|block concrete 48 678 10 112 2 104|beam steel 550 668 130 10|block concrete 558 678 10 112 2 104
follow|hangs from cables|lower|block concrete 101 500 8 290 2 510|cable steel 105 506 62 162 2 510|cable steel 105 506 -62 162 2 510
detail|would pour in|slide|arrow marble 288 714 -112 40
follow|built an island|raise|block stone 160 676 130 114
section|rolls down|trace|cable steel 170 670 118 126|cable steel 170 684 118 126
follow|turns into a tunnel|trace|tube steel 286 794 148 20
follow|second island|raise|block stone 430 676 130 114|cable steel 550 670 -118 126|cable steel 550 684 -118 126
establish|ships sail|slide|hull steel 312 668 96 42
""", 'the sea would pour in', [['the road rolls down inside', 'the island keeps the water out'], ['a second island', 'lifts the road back up']], 5)
