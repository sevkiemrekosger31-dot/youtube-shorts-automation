topic('esb-a-parking-spot-for-airships',
      'The Empire State Building Was Built to Park Airships',
      'The mast on top of the Empire State Building was meant for airships to tie up. One simple problem killed the plan.',
      'land',
      ['https://en.wikipedia.org/wiki/Empire_State_Building'],
      ['New York', 'skyscraper', 'airship', 'how it works'],
      """
Airship parking|The top of the Empire State Building was built to park airships.
1,250 ft|The plan was to tie them up twelve hundred and fifty feet above Manhattan. So where are they?
86 floors|Start with the building, up to the eighty-sixth floor.
158 ft|Then they added a steel mast, a hundred and fifty-eight feet tall.
The airship|An airship would float in nose first, and a cable would hold it there.
Floor 102|People would just walk off, on the hundred and second floor.
Held by the nose|But that ship's hundreds of feet long, and held only by its nose.
Strong wind|And way up there, strong wind pushes on the whole side of the ship.
Like a flag|So the tail swings around, like a flag on a pole.
The antenna|You can't unload a flag. So the plan was dropped, and an antenna went up instead.
No parking|That's why nobody parks airships on the Empire State Building.
""", """
establish|the building|raise|block glass 128 440 84 350|block glass 110 650 120 140|block glass 92 752 156 38|block glass 138 396 64 46
follow|steel mast|lower|beam steel 160 318 20 78|dome steel 160 304 20 15|block glass 148 380 44 18
establish|float in|slide|beam brass 176 309 312 6|dome slate 184 286 302 26|hull slate 184 313 302 22|wedge slate 494 272 -44 40
detail|walk off|slide|beam timber 180 346 56 4|taper copper 190 332 7 14 3 13|disc marble 190 326 7 7 3 13|block brass 234 336 40 14
detail|held only|trace|2
follow|strong wind pushes|slide|arrow slate 210 236 120 38|arrow slate 320 366 120 38
follow|the tail swings|swing|2
establish|an antenna|lower|truss steel 166 228 8 78
""", 'held only by its nose', [['float in nose first', 'a cable would hold it there'], ['strong wind pushes', 'the tail swings around']], 1, None)
