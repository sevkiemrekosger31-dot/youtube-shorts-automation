topic('taipei-a-728-ton-ball-upstairs',
      'Why Does a 728-Ton Steel Ball Hang in This Skyscraper?',
      'Near the top of Taipei 101, a steel ball two stories tall hangs on cables. Its only job is to be late.',
      'land',
      ['https://en.wikipedia.org/wiki/Taipei_101'],
      ['Taiwan', 'skyscraper', 'tuned mass damper', 'how it works'],
      """
A ball upstairs|A seven-hundred-ton steel ball hangs inside this skyscraper.
1,667 ft|It's Taipei One-Oh-One, sixteen hundred and sixty-seven feet tall. Why hang a giant ball near the top?
Stacked up|The tower goes up like a stack of boxes, each one leaning out a little.
Typhoon country|And it stands in typhoon country, where the wind leans on every floor.
The sway|The wind won't knock it over. But up here, the top starts to sway.
A giant pendulum|So below the ninety-second floor, they hung a giant pendulum.
728 US tons|It's forty-one steel plates, stacked into one ball, two stories tall.
Always late|When the tower moves one way, the ball lags behind, and pulls it back.
Up to 40%|That can cut the movement by up to forty percent.
39 inches|In a typhoon in twenty fifteen, it swung more than three feet.
Let it swing|So if that ball starts swinging, relax. It's keeping the skyscraper steady.
""", """
establish|the tower goes up|raise|taper glass 277 667 160 123|hull glass 310 630 100 37|hull glass 310 593 100 37|hull glass 310 556 100 37
follow|typhoon country|raise|hull glass 310 519 100 37|hull glass 310 482 100 37|hull glass 310 445 100 37|arrow slate 170 480 120 44
follow|up here|lower|hull glass 310 408 100 37|hull glass 310 371 100 37|block glass 332 314 56 57|taper steel 353 235 14 79
detail|they hung|swing|beam steel 356 322 8 38|disc brass 337 356 46 46|wheel brass 338 357 44 44|beam copper 339 377 42 4
section|stacked|swing|3
detail|lags behind|swing|3
establish|cut the movement|trace|0
follow|it swung|swing|3
""", 'the wind leans on every floor', [['the wind leans on every floor', 'the top starts to sway'], ['the ball lags behind', 'pulls it back']], 3, [1667, 'tall'])
