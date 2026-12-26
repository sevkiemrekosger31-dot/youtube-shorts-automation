topic('hoover-the-river-moved-first',
      'They Moved a Whole River to Build Hoover Dam',
      'Before the first bucket of concrete, the Colorado River had to leave its own canyon. Four giant tunnels show where it went.',
      'land',
      ['https://en.wikipedia.org/wiki/Hoover_Dam'],
      ['Colorado River', 'dam', 'tunnels', 'how it works'],
      """
Move the river|To build this dam, they had to move a river first.
1932|It's Hoover Dam. In nineteen thirty-two, the Colorado ran right through here. So where do you put a river?
The canyon|Moving water covers the canyon floor, and you can't pour a dam in that.
Four tunnels|So they cut four tunnels through solid rock, two on each side.
56 ft|Each one was fifty-six feet across. That's about five stories.
Concrete lining|Then they lined them with three feet of concrete.
Blocked|Next, they dumped rock into the river until its path was blocked.
The detour|The Colorado turned into two of the tunnels. The other two waited for floods.
A dry floor|With the river gone, the canyon floor drained dry.
June 1933|In June nineteen thirty-three, the first concrete went in.
Up it goes|And the dam grew right where the water used to run.
The river went first|The dam is famous. But the river moved first.
""", """
establish|moving water covers|raise|block water 262 716 196 74|wedge stone 40 323 270 467|wedge stone 680 323 -270 467
follow|cut four tunnels|reveal|ring slate 44 700 46 46 2 48|ring slate 582 700 46 46 2 48
detail|fifty-six feet across|trace|1
section|lined them|fit|ring concrete 586 704 38 38 2 48|ring concrete 48 704 38 38 2 48
follow|dumped rock|lower|block slate 264 702 192 88
establish|two of the tunnels|fit|disc water 591 709 28 28 2 48|wheel water 592 710 26 26 2 48
overhead|canyon floor|raise|block stone 272 764 176 26
follow|concrete went in|stack|block concrete 298 720 38 44 3 43
establish|the dam grew|stack|block concrete 150 512 420 278|wedge stone 140 496 170 294|wedge stone 580 496 -170 294
""", 'moving water covers the canyon floor', [['dumped rock into the river', 'its path was blocked'], ['with the river gone', 'the canyon floor drained dry']], 8)
