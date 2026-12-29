topic('sagrada-finished-after-the-plans-burned',
      "How Do You Finish a Church When Its Plans Are Gone?",
      'Most of the drawings and models of the Sagrada Familia were destroyed in 1936. Broken pieces of plaster were enough to go on.',
      'land',
      ['https://99percentinvisible.org/episode/la-sagrada-familia/', 'https://cacm.acm.org/news/a-model-restoration',
       'https://en.ara.cat/culture/from-sandbags-to-nasa-software-innovations-at-the-sagrada-familia_1_5761232.html',
       'https://www.vaticannews.va/en/church/news/2026-02/basilica-sagrada-familia-cross-completed-tower-of-jesus-christ.print.html',
       'https://www.theartnewspaper.com/2026/06/04/gaudis-sagrada-familia-finally-shakes-off-its-incompletable-tag-as-pope-prepares-to-inaugurate-tallest-and-final-tower'],
      ['Barcelona', 'Gaudi', 'architecture', 'how it was built'],
      """
The plans burned|Most of the plans for this church burned in nineteen thirty-six.
566 ft|It's the Sagrada Familia in Barcelona, now five hundred sixty-six feet tall. How do you build a church without plans?
A quarter done|When Antoni Gaudi died in nineteen twenty-six, only a quarter of it was done.
Plaster models|He left drawings and plaster models. Ten years later, in the civil war, attackers burned and smashed them.
The broken pieces|Workers went back in, and saved the broken pieces.
Pure geometry|His curves are strict geometry, so a few points on one piece can lead you back to the whole shape.
Jet software|Computers did the math, with software made for designing jets.
Squeezed stone|For the tallest tower, steel squeezes the stone panels together, so wind can't open the joints.
February 2026|In February twenty twenty-six, its cross went on top, and no church on Earth is taller.
Still growing|The plans burned. The church just kept growing.
""", """
establish|only a quarter|raise|block stone 160 660 110 130|dome stone 166 480 44 310 2 52|arch marble 188 710 52 80
detail|plaster models|slide|dome marble 300 690 24 80 3 28|block timber 292 770 96 20
detail|broken pieces|lower|wedge marble 400 756 26 34|wedge marble 446 764 -18 26|block marble 274 776 14 14
section|a few points|trace|dome glass 304 560 72 230|disc brass 300 690 10 10 2 70|disc brass 312 610 10 10 2 46
follow|computers|raise|block stone 270 620 140 170|arch glass 288 650 44 140 2 60
detail|squeezes the stone|raise|dome stone 292 300 96 490|cable steel 326 330 2 460|cable steel 352 330 2 460
establish|cross went on top|fit|beam marble 335 240 10 62|beam marble 320 254 40 10|dome stone 244 400 48 390 2 144|dome stone 418 480 44 310 2 52
""", 'only a quarter of it', [['a few points on one piece', 'lead you back to the whole shape'], ['steel squeezes the stone', "wind can't open the joints"]], 5)
