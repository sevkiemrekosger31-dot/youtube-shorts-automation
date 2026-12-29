topic('underground-two-fake-houses',
      'These Two London Houses Are Fake. Look Behind Them',
      'Numbers 23 and 24 Leinster Gardens have no rooms at all. They hide a leftover from the time when subway trains ran on steam.',
      'land',
      ['https://ltmuseum.co.uk/collections/stories/transport/public-transport-victorian-london-underground',
       'https://www.londonmuseum.org.uk/collections/london-stories/building-victorian-underground-railway',
       'https://www.urban75.org/blog/the-incredible-fake-houses-in-paddington/',
       'https://www.discoveringbritain.org/activities/greater-london/viewpoints/bayswater.html'],
      ['London', 'subway', 'steam train', 'how it was built'],
      """
Two fake houses|Two of the houses on this London street are fake.
5 ft thick|They're only five feet thick, and nobody lives there. So what are they hiding?
20 ft deep|To build the world's first subway, London dug a trench right down the street, twenty feet deep.
Brick arch|Brick walls, a brick arch on top, and the street went back over it.
Steam in 1863|But in eighteen sixty-three, the trains ran on steam. Underground, that would fill the tunnel with smoke.
Open to the sky|So in some places, they left the roof off, and let the smoke escape.
Leinster Gardens|At Leinster Gardens, two houses had to go, and left a gap in the row.
Just the front|So they built just the front back up, to hide the hole.
18 painted windows|Eighteen painted windows, a door with no letter box, and right behind it, trains.
Still running|The houses are fake. The trains behind them still run.
""", """
establish|dug a trench|reveal|block slate 292 790 132 80|block marble 120 540 170 250 2 306|window glass 138 560 34 200 2 306|window glass 188 560 34 200 2 306
follow|brick arch|raise|arch brick 292 790 132 80|beam timber 290 782 136 8|window glass 238 560 34 200 2 306
detail|ran on steam|slide|block copper 330 822 56 40|disc steel 334 808 48 48|block slate 352 796 12 16
follow|left the roof off|reveal|block slate 306 776 104 40|disc slate 338 726 48 48|disc slate 318 672 58 58 2 26|disc slate 322 612 78 78
follow|left a gap|fit|beam steel 290 640 138 10|beam steel 290 710 138 10
establish|front back up|stack|panel marble 290 540 136 250|beam stone 116 604 484 8|beam stone 116 664 484 8|beam stone 116 724 484 8
detail|painted windows|fit|window slate 298 560 14 40 6 22|window slate 298 616 14 44 6 22|window slate 298 676 14 44 6 22|block timber 312 742 24 48 2 68
""", 'would fill the tunnel with smoke', [['they left the roof off', 'let the smoke escape'], ['built just the front back up', 'to hide the hole']], 6)
