topic('coulee-a-landslide-on-ice',
      'They Froze a Landslide to Build Grand Coulee Dam',
      'Wet clay kept sliding into the pit for one of the biggest dams in America. The answer was six miles of pipe and very cold salt water.',
      'land',
      ['https://www.npshistory.com/publications/burec/grand_coulee_dam/sec2a.htm',
       'https://npshistory.com/publications/burec/grand_coulee_dam/sec2b.htm', 'https://nps.gov/articles/washington-grand-coulee-dam.htm'],
      ['Washington State', 'dam', 'Columbia River', 'how it was built'],
      """
Frozen landslide|In nineteen thirty-six, engineers stopped a landslide by freezing it.
550 ft|It was heading into the pit for Grand Coulee Dam, in Washington State. What do you even freeze a hill with?
Down to the rock|A dam this heavy needs solid rock, so crews dug down to it.
Wet clay|But the wet clay beside them kept sliding in, two hundred thousand cubic yards of it.
6 miles of pipe|So they pushed six miles of pipe into the foot of the slide.
Zero degrees|They pumped in salt water at zero degrees, too salty to freeze.
A wall of ice|But the wet clay around the pipes froze, into an arch a hundred feet wide.
7 months|The hill pushed. The ice held, for seven months.
The thaw|When it thawed, the clay moved again. But the rock was already clear.
Almost a mile|And on that rock, they built a dam almost a mile long.
Ice first|The dam is all concrete. But ice stopped the landslide.
""", """
establish|dug down|raise|block stone 40 760 640 30|taper timber 10 430 400 330
follow|kept sliding in|slide|taper timber 190 630 250 130|arrow brass 230 550 130 56
detail|six miles of pipe|lower|beam steel 330 650 5 110 7 16
detail|pumped in|flow|tube steel 318 628 124 20
follow|froze|reveal|panel glass 322 650 116 110
detail|hill pushed|slide|arrow brass 188 676 126 56
section|clay moved|trace|1
establish|built a dam|stack|wedge concrete 318 430 310 330|block water 40 456 278 304|block steel 616 700 64 60
""", 'the clay moved again', [['the hill pushed', 'the ice held'], ['when it thawed', 'the clay moved again']], 7)
