topic('hoover-nobody-is-buried-inside',
      'Is Anybody Buried Inside Hoover Dam? One Bucket Says No',
      'The story says workers are still inside the concrete of Hoover Dam. The way the concrete was poured shows why that cannot be true.',
      'land',
      ['https://en.wikipedia.org/wiki/Hoover_Dam'],
      ['Colorado River', 'dam', 'myth', 'how it was built'],
      """
Nobody inside|Nobody is buried inside Hoover Dam, and one bucket proves it.
3.25 million|It took over three million cubic yards of concrete. So how can anybody be sure?
Never one big pour|The canyon was never filled in one big pour.
Columns of blocks|The dam grew in columns of square blocks, side by side.
5 ft at a time|Each block was up to fifty feet wide, but only five feet high.
20 tons|A cable brought the concrete in a twenty-ton bucket.
8 cubic yards|The bottom opened, and eight cubic yards dropped into the block.
Only about 1 inch|Sounds like a lot, but spread flat, it was only about an inch.
Nowhere to sink|And nobody can sink into an inch of concrete.
No flaws allowed|A body would leave a flaw, too. The engineers would never have allowed it.
Not inside the dam|Ninety-six people died building this dam. None of them is inside it.
One inch at a time|Nobody's buried in the dam. It was built one inch at a time.
""", """
establish|the canyon|raise|wedge stone 52 380 236 410|wedge stone 668 380 -236 410
follow|columns|stack|block concrete 210 732 60 58 5 60|block concrete 210 674 60 58 5 60|block concrete 150 616 60 58 7 60|block concrete 150 558 60 58 7 60
follow|five feet high|stack|block concrete 90 500 60 58 9 60|block concrete 90 442 60 58 4 60|block concrete 390 442 60 58 4 60|block concrete 330 474 60 26
establish|a cable brought|lower|block brass 346 374 28 28|cable steel 359 328 2 46|cable steel 60 326 600 2|truss steel 53 320 18 60 2 596
detail|the bottom opened|slide|arrow copper 352 406 16 60
section|spread flat|slide|block copper 336 469 48 5|panel timber 325 436 6 38|panel timber 389 436 6 38
detail|sink into|trace|5
overhead|leave a flaw|reveal|2
establish|none of them|trace|1
""", 'a body would leave a flaw', [['the bottom opened', 'dropped into the block'], ['only about an inch', 'nobody can sink into']], 2)
