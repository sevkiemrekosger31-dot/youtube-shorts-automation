topic('gwb-a-second-road-underneath',
      'They Hung a Second Road Under a Busy Bridge',
      'The George Washington Bridge got a whole second road while cars kept driving overhead, and the old cables were ready for it.',
      'water',
      ['https://www.aisc.org/globalassets/modern-steel/archives/1961-1995/1962v04.pdf', 'https://www.structuremag.org/?p=23380'],
      ['New York', 'suspension bridge', 'engineering', 'how it was built'],
      """
A second road|New York hung a second road under this bridge, without closing it.
3,500 ft|The George Washington Bridge spans thirty-five hundred feet, and it's always full of cars. Where do you even start?
Two steel towers|Start with two steel towers, about six hundred feet tall.
3 ft thick|Steel cables run over the top, each three feet thick.
1931|From those cables hung one single road, opened in nineteen thirty-one.
Hidden tracks|In nineteen fifty-eight, crews hung tracks under it, with hoists rolling along them.
76 pieces|The new road arrived in seventy-six steel pieces, some of them on barges.
220 tons|The hoists pulled each one up, as much as two hundred twenty tons.
Nonstop traffic|And up top, the cars never stopped.
Ready since 1931|That's a lot of extra weight. But thirty years earlier, the engineer had made the cables strong enough to carry it.
It was waiting|So the second road came late. The bridge had been waiting for it.
""", """
establish|two steel towers|raise|truss steel 138 330 30 370 2 384|block concrete 122 690 62 100 2 384
follow|over the top|lower|sag steel 153 330 384 196|cable steel 153 330 -113 214|cable steel 537 330 113 214
establish|one single road|lift|hangers steel 153 330 384 214|beam steel 40 544 640 10
detail|hung tracks|slide|cable brass 190 562 310 3|wheel copper 300 556 14 14 2 96
follow|on barges|slide|hull slate 262 676 166 40|truss copper 300 652 90 24
detail|pulled each one up|lift|truss copper 300 572 110 24
establish|cars never stopped|slide|block marble 196 533 24 11 7 48|truss copper 40 572 640 24
section|strong enough|trace|1
""", 'a lot of extra weight', [['crews hung tracks under it', 'the hoists pulled each one up'], ['made the cables strong enough', 'to carry it']], 2)
