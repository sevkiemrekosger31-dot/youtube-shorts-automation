topic('burj-rain-from-the-air',
      'The Burj Khalifa Makes Its Own Water Out of Thin Air',
      'The tallest tower on Earth collects about eighteen million gallons of water a year, and none of it falls as rain.',
      'land',
      ['https://en.wikipedia.org/wiki/Burj_Khalifa'],
      ['Dubai', 'skyscraper', 'air conditioning', 'how it works'],
      """
Water from air|The Burj Khalifa makes its own water out of thin air.
18 million gal a year|About eighteen million gallons a year, right in the desert. So where does it come from?
2,717 ft|The tower is half a mile tall, and in Dubai, that takes a lot of cooling.
Cold pipes|So chilled water climbs through miles of pipe, up into metal coils.
Hot, wet air|Hot outside air blows in. You can't see it, but it's carrying water.
It cools down|It hits those cold coils, and cools down fast.
Drop by drop|Cold air can't hold as much water. So it drops out, right on the metal.
Like a cold glass|The coils sweat, like a cold glass of soda in July.
A drain pipe|The drops fall into a pan, and a pipe carries them down.
~50,000 gallons a day|That's almost fifty thousand gallons a day, and it waters the park next door.
Free water|So the tower sweats, and the trees get the water.
""", """
establish|tower|raise|block glass 228 395 44 395|block glass 200 478 28 312 2 72|block glass 172 612 28 178 2 128|taper steel 240 235 20 160
follow|chilled water climbs|raise|tube copper 256 584 11 206|beam copper 230 516 5 66 6 7
follow|blows in|slide|arrow copper 124 530 100 40
detail|cools down fast|slide|arrow glass 274 532 84 36
detail|it drops out|fit|taper water 231 536 5 8 6 7|taper water 231 558 5 8 6 7
detail|sweat|lower|taper water 230 585 6 10 3 9|taper water 235 600 6 10 2 9
follow|carries them down|flow|tube glass 234 618 10 196|beam steel 226 612 28 7
establish|waters the park|flow|tube glass 234 802 430 12|beam timber 432 730 6 60 4 62|disc glass 412 694 46 46 4 62
""", "can't hold as much water", [['it hits those cold coils', 'cools down fast'], ['the drops fall', 'carries them down']], 1)
