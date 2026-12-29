topic('cologne-a-crane-on-top-for-400-years',
      'The Church With a Crane on Top for 400 Years',
      'Cologne Cathedral stood half finished for centuries. Then half of a lost drawing turned up in an attic.',
      'land',
      ['https://structurae.net/en/structures/cologne-cathedral',
       'https://www.koelner-dom.de/fileadmin/media/PDF/newsroom/Geschichte_der_Koelner_Dombauhuette.pdf',
       'https://freies-deutsches-hochstift.de/en/mediaguide/romantik-ausstellung/3-obergeschoss/im-bilde-vollendet/wand-reproduktion/'],
      ['Germany', 'cathedral', 'engineering', 'how it was built'],
      """
The forgotten crane|This church had a crane on top for about four hundred years.
515 ft|This is Cologne Cathedral, in Germany, five hundred fifteen feet tall. But can you finish a building nobody's ever seen?
Started in 1248|They laid the first stone in twelve forty-eight, and the walls went up.
One tower|But the first tower only got partway, with a wooden crane on it.
The crane stays|Then the work stopped, for three hundred years. The crane just stayed.
No front|And the front was never built, so nobody could copy it.
1814|Then, about two hundred years ago, half of a medieval drawing turned up in an attic.
13 ft|The other half was in Paris. Together: the whole front, on a thirteen-foot sheet.
Both towers|So builders followed that drawing, and raised both towers.
1880|In eighteen eighty, it was done, and nothing on Earth was taller.
Crane gone|So the crane finally left, and the church got its towers.
""", """
establish|walls went up|stack|block stone 306 540 108 250|roof stone 306 470 108 72|arch marble 332 690 56 100
follow|only got partway|stack|block stone 414 600 100 190|block timber 452 556 46 44|cable timber 424 490 48 70|wire marble 424 492 2 70
detail|crane just stayed|fit|roof timber 446 526 58 30|block brass 417 562 16 14|cable timber 424 490 72 40
section|never built|fit|block stone 206 740 100 50
detail|medieval drawing|slide|panel marble 211 440 90 230|arch slate 229 550 54 114|wedge slate 256 452 20 98|wedge slate 256 452 -20 98
detail|other half|slide|panel marble 419 440 90 230|arch slate 437 550 54 114|wedge slate 464 452 20 98|wedge slate 464 452 -20 98
follow|raised both towers|raise|block stone 206 430 100 360 2 208|wedge stone 256 250 52 180 2 208|wedge stone 256 250 -52 180 2 208|arch glass 232 460 48 130 2 208
establish|nothing on earth|fit|arch glass 232 620 48 130 2 208|disc glass 338 590 44 44
""", 'nobody could copy it', [['the work stopped', 'the crane just stayed'], ['builders followed that drawing', 'raised both towers']], 1)
