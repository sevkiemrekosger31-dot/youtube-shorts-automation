topic('eye-built-lying-down',
      'Why They Built the London Eye Lying Down',
      'The London Eye was put together flat on the Thames, and then hauled upright. The reason is hidden in its spokes.',
      'water',
      ['https://ingenia.org.uk/articles/the-wheel-the-british-airways-london-eye/', 'https://www.cranestodaymagazine.com/?p=11345',
       'https://www.londoneye.com/our-company/blog/how-the-london-eye-was-built/'],
      ['London', 'observation wheel', 'engineering', 'how it was built'],
      """
Built lying down|The London Eye was built lying flat on the river Thames.
443 ft|Today it's four hundred forty-three feet tall. So why build a giant wheel lying down?
Steel legs|First, crews drove steel legs into the riverbed, with platforms on top.
Four pieces|The rim came by barge, in four pieces, and a floating crane laid them down flat.
64 cables|Here's the catch. This wheel has no stiff spokes, only sixty-four steel cables.
Pulled tight|Until every one is pulled tight, the rim can't hold its shape.
1,500 tons|So they finished it flat. Then four giant jacks had to pull fifteen hundred tons upright.
First try|On the first try, two cables came loose, and everything stopped.
October 1999|A month later, it rose, all weekend long, slower than you can crawl.
32 capsules|Last came thirty-two glass capsules, all around the rim.
Off the river|So the wheel that towers over London started flat on the river.
""", """
establish|drove steel legs|lower|beam steel 170 684 10 106 5 86|block timber 140 676 414 10
follow|laid them down|lower|truss steel 150 660 394 16
detail|only sixty-four|lower|block brass 341 626 12 50|cable steel 347 628 197 34|cable steel 347 628 -197 34
section|pulled tight|trace|cable steel 353 640 191 22|cable steel 341 640 -191 22
follow|upright|raise|cable steel 347 447 -127 235|cable steel 347 447 127 235
detail|came loose|slide|arrow brass 330 415 34 62
establish|it rose|raise|wheel steel 150 250 394 394
follow|glass capsules|fit|disc glass 259 252 26 26 2 150|disc glass 152 359 26 26 2 364|disc glass 152 509 26 26 2 364|disc glass 259 616 26 26 2 150
""", "the rim can't hold its shape", [['every one is pulled tight', "the rim can't hold its shape"], ['four giant jacks', 'pull fifteen hundred tons upright']], 6)
