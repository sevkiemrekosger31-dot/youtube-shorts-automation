topic('willis-nine-towers-in-a-bundle',
      'The Willis Tower Is Really Nine Towers in One',
      'Chicago has a skyscraper that is nine towers tied together, and most of them stop long before the top.',
      'land',
      ['https://en.wikipedia.org/wiki/Willis_Tower'],
      ['Chicago', 'skyscraper', 'bundled tube', 'how it works'],
      """
Nine towers in one|The Willis Tower isn't one skyscraper. It's nine of them.
1,729 ft|With its antennas, it's over seventeen hundred feet tall. So where are the other eight hiding?
Nine steel tubes|Look at the base. Nine square steel tubes stand side by side, three rows of three.
75 ft wide|Each one is seventy-five feet wide, with no columns in the middle.
Two stop at 50|All nine climb together to floor fifty. Then two of them just stop.
Two more at 66|Two more quit at floor sixty-six.
Three more at 90|Three end at floor ninety. Only two go all the way up.
Wind load|Up there, the wind pushes hard, and one skinny tube would bend.
Tied together|But the nine are tied together, so when one gets pushed, all of them push back.
Nine cigarettes|An architect explained the shape with nine cigarettes, some pushed up higher than others.
Like a bundle of sticks|It isn't one tower. It's a bundle of nine.
""", """
overhead|look at the base|raise|block steel 324 560 26 216 3 26|block steel 312 567 26 216 3 26|block steel 300 574 26 216 3 26
detail|each one|reveal|0
follow|all nine climb|stack|block steel 350 491 26 69 2 26|block steel 312 498 26 69 3 26|block steel 300 505 26 69 2 26
follow|two more|stack|block steel 350 388 26 103|block steel 312 395 26 103 3 26|block steel 326 402 26 103
establish|three end|stack|block steel 312 317 26 78 2 26|taper steel 321 235 8 82 2 26
establish|the wind pushes|slide|arrow slate 160 326 136 40|arrow slate 168 420 128 40
section|tied together|fit|beam copper 296 512 98 9|beam copper 308 404 84 9|beam copper 296 656 86 9
overhead|pushed up higher|trace|4
""", 'one skinny tube would bend', [['the wind pushes hard', 'tube would bend'], ['tied together', 'all of them push back']], 4, [1729, 'tall'])
