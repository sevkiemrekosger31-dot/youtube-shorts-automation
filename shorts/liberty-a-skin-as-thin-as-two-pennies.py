topic('liberty-a-skin-as-thin-as-two-pennies',
      "The Statue of Liberty's Skin Is Thinner Than Two Pennies",
      'The copper on the Statue of Liberty is so thin that it can not hold itself up, and that is why there is an iron tower inside her.',
      'land',
      ['https://en.wikipedia.org/wiki/Statue_of_Liberty'],
      ['New York', 'copper', 'Gustave Eiffel', 'how it works'],
      """
Thin copper skin|The Statue of Liberty's skin is thinner than two stacked pennies.
0.09 in|It's copper, three thirty-seconds of an inch thick. So how does it survive the wind out there?
151 ft|She's a hundred and fifty-one feet tall, and that's without the pedestal.
60,000 lb|And the outside is nothing but copper sheet, sixty thousand pounds of it.
Copper skin|That's heavy, and a sheet that thin can't hold itself up.
Eiffel's iron tower|So Gustave Eiffel, yes, the tower guy, put an iron tower inside her.
Flat iron bars|Flat iron bars reach out from it and touch the skin from behind.
Like springs|They aren't stiff. They work like springs.
Wind|When the wind shoves the copper, the bars bend a little, and pass the push to the tower.
The iron frame|The iron takes the load. The copper just hangs on and rides along.
That's enough|So a skin thinner than two pennies is all she needs.
""", """
establish|feet tall|raise|panel glass 344 372 38 188|wedge glass 382 372 26 188|wedge glass 344 372 -26 188|block stone 312 560 102 230
follow|copper sheet|lower|cable glass 311 276 28 108 7 3|taper glass 344 302 5 28 5 8|disc glass 346 326 34 34|disc steel 304 248 30 30
detail|sheet that thin|trace|cable copper 344 372 -26 188|cable copper 382 372 26 188|block stone 247 728 232 62|block stone 303 560 120 11
section|iron tower|raise|truss steel 353 386 20 174
detail|reach out|slide|beam steel 319 528 34 5 2 54|beam steel 326 478 27 5 2 47|beam steel 336 428 17 5 2 37
section|like springs|trace|4
follow|wind shoves|slide|arrow slate 222 462 98 36
follow|takes the load|trace|3
""", "can't hold itself up", [['the wind shoves the copper', 'the bars bend a little'], ['the iron takes the load', 'the copper just hangs on']], 2, None)
