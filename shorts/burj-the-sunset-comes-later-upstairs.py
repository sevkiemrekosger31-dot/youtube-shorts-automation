topic('burj-the-sunset-comes-later-upstairs',
      'Why the Sun Sets Twice in the Burj Khalifa',
      'At the top of the Burj Khalifa, the sun stays up for minutes after the street below has lost it. The reason is under your feet.',
      'land',
      ['https://en.wikipedia.org/wiki/Burj_Khalifa'],
      ['Dubai', 'skyscraper', 'sunset', 'how it works'],
      """
A later sunset|In the Burj Khalifa, the sun sets later upstairs than downstairs.
2,717 ft|It's more than twenty-seven hundred feet tall. But how can one building get two sunsets?
Curved ground|Start with the ground. It looks flat, but it's bending away from you.
Step by step|Now raise the tower, step by step.
The top floors|Then add the top floors, and a needle above them.
The sun is gone|In the evening, the sun drops low, and that bend covers it. In the street, it's gone.
Over the edge|But from the top, you can look farther, right over the edge.
Minutes of extra sun|So the last light still reaches the upper floors for several minutes.
33 ft a second|And the elevator climbs thirty-three feet a second. Be quick, and you can watch it set twice.
3 extra minutes|During Ramadan, people fast until sunset. Above floor one hundred fifty, they wait three extra minutes.
Still up there|One building, one sun, and it still sets later upstairs.
""", """
establish|the ground|raise|dome stone 40 684 620 116|dome timber 61 705 578 95|dome copper 78 722 544 78|dome brass 92 736 516 64
follow|raise the tower|raise|block glass 300 616 100 70|block glass 306 552 84 64|block glass 316 494 68 58|block glass 322 440 54 54
follow|the top floors|lower|block glass 331 392 40 48|block glass 336 350 30 42|block steel 343 312 16 38|taper steel 345 235 12 77
establish|the sun drops|lower|gear steel 634 702 46 46|cable copper 400 672 280 2
establish|look farther|trace|wire brass 352 245 305 480
follow|last light|slide|arrow steel 470 402 -90 26|arrow steel 470 356 -94 26
detail|elevator climbs|lift|block brass 344 450 12 20
section|wait three|reveal|2
""", 'that bend covers it', [['the sun drops low', 'that bend covers it'], ['look farther', 'still reaches the upper floors']], 1)
