topic('suez-thirty-feet-that-were-not-there',
      'The Mistake That Hung Over the Suez Canal',
      'Around 1800, surveyors found the Red Sea thirty feet higher than the Mediterranean. A second look changed the whole canal.',
      'water',
      ['https://wondersofworldengineering.com/canal-building.html', 'https://www.witpress.com/Secure/elibrary/papers/MH03/MH03011FU.pdf'],
      ['Egypt', 'canal', 'engineering', 'how it was built'],
      """
30 feet too high|Surveyors once found one sea thirty feet higher than the other.
Two seas|They wanted to join them, with a canal through Egypt. So how do you connect seas that don't line up?
100 miles|Between them lay a hundred miles of desert.
Downhill|If one side's higher, water rushes downhill, and you need locks, like stairs for ships.
1847|Then, in eighteen forty-seven, a new team measured again. The first number was wrong. The seas were level.
Drinking water|So a simple ditch would do. But first, they dug another canal, to bring fresh water into the desert.
By hand, then by steam|Men dug by hand, many of them forced. Then steam dredgers took over.
Dry lakes|Then they let the sea in, and it flowed into dry lakes on the way.
No locks|In eighteen sixty-nine, ships sailed through the Suez Canal, without a single lock.
Never there|So the thirty feet were never there. Just two level seas.
""", """
establish|miles of desert|raise|block brass 190 648 340 142
follow|rushes downhill|slide|arrow glass 570 590 -160 62
follow|measured again|trace|cable copper 150 698 420 3|beam timber 214 610 7 38 3 142
detail|another canal|flow|cable water 190 668 340 6
detail|steam dredgers|reveal|block slate 190 698 340 56|hull timber 300 676 90 32|truss steel 334 626 12 52|cable steel 340 628 56 108
follow|let the sea in|raise|block water 190 698 340 56|block water 290 754 150 30
establish|ships sailed through|slide|hull steel 250 636 220 80|block marble 304 594 104 44|block copper 342 550 24 46|beam timber 276 546 5 92 2 164
""", "one side's higher", [["one side's higher", 'you need locks'], ['they let the sea in', 'it flowed into dry lakes']], 6)
