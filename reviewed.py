"""Individually directed episodes for normal rotation and offline recovery."""
from sequence import validate
import reserves


def taj():
    return dict(theme='Taj Mahal', category='Build', section='taj',
        title='What’s Under the White Marble of the Taj Mahal?',
        plot='Lift one panel in Agra and rebuild the wall from the inside out. Then follow a tiny stone petal into the marble. Animated reconstruction with scale and timing simplified.',
        tags=['Taj Mahal','Agra','architecture','marble inlay','how it was built'],
        sources=['https://www.tajmahal.gov.in/overview.aspx','https://www.tajmahal.gov.in/the-taj-exteriors.aspx',
                 'https://tajmahal.gov.in/creation-history-of-taj-mahal.aspx',
                 'https://artsandculture.google.com/story/stone-crafts-of-agra-how-carved-and-inlaid-products-are-made-dastkari-haat-samiti/HgUhBzMmLJ-aKQ?hl=en'],
        scenes=[
            ['TAJ MAHAL','Peel the marble off the Taj Mahal. What color is the wall underneath?'],
            ['UNDER THE MARBLE','Reddish brown. You’re looking at bricks.'],
            ['AGRA • INDIA','So how do you make those bricks disappear?'],
            ['THE PLATFORM','Start in Agra, on a raised, square platform.'],
            ['THE CORE','Lay thin earthen bricks, one row over another.'],
            ['THE ARCH','Leave room for that enormous arch in the middle.'],
            ['WHITE MARBLE','Now cover the brickwork with white marble from Makrana.'],
            ['THE DRUM','Above the roof, build a cylinder called a drum.'],
            ['THE DOME','Set that great onion-shaped dome on top.'],
            ['FOUR CORNERS','Raise a minaret at each corner. Now come closer.'],
            ['STONE FLOWERS','See those flowers? How do you get color inside the marble?'],
            ['THE RECESS','Trace each petal and carve a shallow pocket.'],
            ['THE INLAY','Fit colored stone inside. Polish it until the whole surface feels smooth.'],
            ['CONGRATULATIONS!','Congratulations, you just built the Taj Mahal!'],
            ['BENEATH THE FLOWERS','And behind those delicate stone flowers? Row after row of brick.']])


def steam():
    return dict(theme='Steam engine', category='Mechanism', section='steam',
        title='Why a Steam Engine Keeps Turning When Its Piston Stops',
        plot='Freeze a single-cylinder steam engine at the end of a stroke. Follow the pressure through a double-acting cylinder and see what gets the crank past dead center. Simplified animation with changes of speed.',
        tags=['Steam engine','flywheel','dead center','how it works','engineering'],
        sources=['https://ribblesteam.org.uk/wp-content/uploads/2020/04/How-a-Steam-Engine-Works-STEM-KS2.pdf',
                 'https://www.weedensteam.com/Downloads/SteamEngine.pdf#page=12'],
        scenes=[
            ['STEAM ENGINE','This piston stops twice every turn. So why doesn’t the wheel stop too?'],
            ['DEAD CENTER','Right here, even a harder push can’t turn the crank.'],
            ['ONE CYLINDER','Let’s build it and slow it down.'],
            ['THE PISTON','Slide a piston into a cylinder.'],
            ['STEAM IN','Let steam from the boiler in on one side.'],
            ['PRESSURE','Watch the pressure push the piston down.'],
            ['THE VALVE','Now switch sides. Let the used steam escape.'],
            ['RETURN STROKE','Fresh steam underneath pushes the piston back up.'],
            ['CONNECTING ROD','Link that up-and-down motion to a crank.'],
            ['THE CRANK','See how the pin travels in a circle?'],
            ['IN A STRAIGHT LINE','But twice a turn, everything lines up. You lose your turning force.'],
            ['THE FLYWHEEL','Add a heavy flywheel. Once it’s spinning, it stores energy.'],
            ['PAST DEAD CENTER','That energy carries the crank past the tricky spot.'],
            ['CONGRATULATIONS!','Congratulations, you just built a steam engine!'],
            ['WATCH THE PIN','Watch again. The piston pauses. The flywheel keeps going.']])


def empire():
    d = reserves.empire()
    d.pop('parts')
    d.pop('focus_scene')
    d.pop('ground')
    d.update(section='empire',category='USA',scenes=[
        ['EMPIRE STATE BUILDING','Where do you store a skyscraper on a crowded Manhattan street?'],
        ['NO STOCKPILE','Look down. There’s barely room for the steel.'],
        ['NEW YORK • 1930','So how do you keep the crews overhead working?'],
        ['TWO FLOORS','Break the steel order into batches. Two floors at a time.'],
        ['TWO DAYS AHEAD','Place each order two days ahead.'],
        ['EAST RIVER','Bring the steel to the East River docks by boat.'],
        ['THE DOCK','Lift the beams off the boat.'],
        ['ACROSS MANHATTAN','Load them onto trucks and head across town.'],
        ['FIFTH AVENUE','Now watch what happens when a truck arrives.'],
        ['THE DERRICK','A derrick takes the steel straight up.'],
        ['THE FRAME','Set the beams in place. Bring up the next batch.'],
        ['TIME LAPSE','The frame climbs about four and a half stories a week.'],
        ['THE CROWN','Finish the skyline with a stainless steel mast.'],
        ['CONGRATULATIONS!','Congratulations, you just built the Empire State Building!'],
        ['JUST IN TIME','That missing storage space? The next two floors were still on their way.']])
    return d


def washington():
    d = reserves.washington()
    d.pop('parts')
    d.pop('focus_scene')
    d.pop('ground')
    d.update(section='obelisk',category='USA',scenes=[
        ['WASHINGTON MONUMENT','Why does the Washington Monument change color partway up?'],
        ['150 FEET','Look closely, about a hundred and fifty feet above the ground.'],
        ['THE SEAM','What happened between those two rows of marble?'],
        ['WASHINGTON • 1848','Go back to eighteen forty-eight. Start with a square base.'],
        ['THE STONE','Fit blocks of white marble together.'],
        ['BEHIND THE MARBLE','Back them with another stone called blue gneiss.'],
        ['THE SHAFT','Keep adding rows, narrowing the tower as you climb.'],
        ['1854','Now stop. It’s eighteen fifty-four.'],
        ['1879','By the time work resumes, it’s eighteen seventy-nine.'],
        ['A DIFFERENT QUARRY','Your next marble comes from a different quarry.'],
        ['LOOK CLOSER','Lay it against the old stone. See the difference?'],
        ['THE POINT','Finish the shaft and build a pyramid on top.'],
        ['ALUMINUM','Cap it with aluminum, less than nine inches tall.'],
        ['CONGRATULATIONS!','Congratulations, you just built the Washington Monument!'],
        ['25 YEARS','That little line in the marble marks a twenty-five-year pause.']])
    return d


BUILDERS = {'Taj Mahal':taj, 'Steam engine':steam, 'Empire State Building':empire,
            'Washington Monument':washington}


def story(name):
    d = BUILDERS[name]()
    d.update(validate(dict(d, verified=True), custom=True), format='Build')
    return d


def backup(history):
    seen = {v.get('theme') for v in history}
    for name in ('Empire State Building','Washington Monument','Taj Mahal','Steam engine'):
        if name not in seen:
            print('Using reviewed reserve:',name,flush=True)
            return story(name)
    raise RuntimeError('No unused verified episode available for this slot.')
