"""Individually directed episodes for normal rotation and offline recovery."""
from sequence import validate, check_release
import reserves


def taj():
    return dict(theme='Taj Mahal', category='Build', section='taj',
        explanation=dict(risk='bricks disappear',setup=['square platform','lay thin earthen bricks','carry the walls down to the platform'],links=[
            ['lay thin earthen bricks','the red disappears'],
            ['carve a shallow pocket','fit colored stone inside']],payoff='row after row of brick'),
        title='What’s Under the White Marble of the Taj Mahal?',
        plot='Lift one panel in Agra and rebuild the wall from the inside out. Then follow a tiny stone petal into the marble. Animated reconstruction with scale and timing simplified.',
        tags=['Taj Mahal','Agra','architecture','marble inlay','how it was built'],
        sources=['https://www.tajmahal.gov.in/overview.aspx','https://www.tajmahal.gov.in/the-taj-exteriors.aspx',
                 'https://tajmahal.gov.in/creation-history-of-taj-mahal.aspx',
                 'https://artsandculture.google.com/story/stone-crafts-of-agra-how-carved-and-inlaid-products-are-made-dastkari-haat-samiti/HgUhBzMmLJ-aKQ?hl=en'],
        scenes=[
            ['TAJ MAHAL','Peel the marble off the Taj Mahal. What color is the wall underneath?'],
            ['UNDER THE MARBLE','Reddish brown. You’re looking at bricks.'],
            ['AGRA • INDIA','Here’s how the bricks disappear beneath the white surface.'],
            ['THE PLATFORM','Start in Agra, on a raised, square platform.'],
            ['THE CORE','Lay thin earthen bricks, one row over another, so the masonry can carry the walls down to the platform.'],
            ['THE ARCH','Leave an opening for that enormous central arch.'],
            ['WHITE MARBLE','Now cover the brickwork with white marble from Makrana. The red disappears.'],
            ['THE DRUM','Above the roof, build a cylinder called a drum.'],
            ['THE DOME','Set that great onion-shaped dome on top.'],
            ['FOUR CORNERS','Raise a minaret at each corner. Now come closer.'],
            ['STONE FLOWERS','See those flowers? How do you get color inside the marble?'],
            ['THE RECESS','Trace each petal and carve a shallow pocket.'],
            ['THE INLAY','Fit colored stone inside. Polish it until the whole surface feels smooth.'],
            ['THE RESULT','The polished stone petals sit flush with the marble.'],
            ['BENEATH THE FLOWERS','And behind those delicate stone flowers? Row after row of brick.']])


def steam():
    return dict(theme='Steam engine', category='Mechanism', section='steam',
        explanation=dict(risk='push can’t turn the crank',setup=['a piston','slide a piston into a cylinder','keeps the piston aligned'],links=[
            ['let steam from the boiler in','pressure push the piston down'],
            ['add a heavy flywheel','energy carries the crank']],payoff='flywheel keeps going'),
        title='Why a Steam Engine Keeps Turning When Its Piston Stops',
        plot='Freeze a single-cylinder steam engine at the end of a stroke. Follow the pressure through a double-acting cylinder and see what gets the crank past dead center. Simplified animation with changes of speed.',
        tags=['Steam engine','flywheel','dead center','how it works','engineering'],
        sources=['https://ribblesteam.org.uk/wp-content/uploads/2020/04/How-a-Steam-Engine-Works-STEM-KS2.pdf',
                 'https://www.weedensteam.com/Downloads/SteamEngine.pdf#page=12'],
        scenes=[
            ['STEAM ENGINE','This piston stops twice every turn. So why doesn’t the wheel stop too?'],
            ['DEAD CENTER','Right here, even a harder push can’t turn the crank.'],
            ['ONE CYLINDER','Let’s build it and slow it down.'],
            ['THE PISTON','Slide a piston into a cylinder. A close-fitting bore keeps the piston aligned and gives the steam a moving surface to press on.'],
            ['STEAM IN','Let steam from the boiler in on one side.'],
            ['PRESSURE','Watch the pressure push the piston down.'],
            ['THE VALVE','Now switch sides. Let the used steam escape.'],
            ['RETURN STROKE','Fresh steam underneath pushes the piston back up.'],
            ['CONNECTING ROD','Link that up-and-down motion to a crank.'],
            ['THE CRANK','See how the pin travels in a circle?'],
            ['IN A STRAIGHT LINE','But twice a turn, everything lines up. You lose your turning force.'],
            ['THE FLYWHEEL','Add a heavy flywheel. Once it’s spinning, it stores energy.'],
            ['PAST DEAD CENTER','That energy carries the crank past the tricky spot.'],
            ['THE RESULT','The pin pulls the piston into its next stroke.'],
            ['WATCH THE PIN','Watch again. The piston pauses. The flywheel keeps going.']])


def washington():
    d = reserves.washington()
    d.pop('parts')
    d.pop('focus_scene')
    d.pop('ground')
    d['sources'].extend(['https://www.nps.gov/wamo/learn/historyculture/index.htm',
                        'https://parkplanning.nps.gov/showFile.cfm?projectID=31299&sfid=117266#page=23'])
    d.update(section='obelisk',category='USA',
        explanation=dict(risk='money runs out',setup=['square base','fit white marble along the outside','gneiss supports the facing'],links=[
            ['fit white marble','gneiss supports the facing'],
            ['different quarry','the new rows leave a stripe']],payoff='line in the marble'),scenes=[
        ['WASHINGTON MONUMENT','Why does the Washington Monument change color partway up?'],
        ['150 FEET','Find the seam a hundred and fifty feet up.'],
        ['THE SEAM','Those two rows of stone went up decades apart.'],
        ['WASHINGTON • 1848','Go back to eighteen forty-eight. Build a square base of stepped masonry, spreading the load out below the towering shaft.'],
        ['THE STONE','Fit white marble along the outside, laying the blocks in courses. Now look behind the white facing at the masonry that carries it.'],
        ['BEHIND THE MARBLE','A thick layer of blue gneiss supports the facing. It forms the inner stonework of the early monument.'],
        ['THE SHAFT','Keep adding rows, narrowing the tower as you climb.'],
        ['1854','But what if the money runs out? In eighteen fifty-four, work stalls.'],
        ['REINFORCEMENT','Years later, strengthen the foundation before adding more weight. The new concrete support widens the old footing, helping it bear the much greater load of the finished tower.'],
        ['A DIFFERENT QUARRY','Your next marble comes from a different quarry.'],
        ['LOOK CLOSER','Lay it over the old marble. The new rows leave a stripe.'],
        ['THE POINT','Finish the shaft and build a pyramid on top.'],
        ['ALUMINUM','Cap it with aluminum, less than nine inches tall.'],
        ['THE RESULT','From the ground, the change in stone still shows.'],
        ['25 YEARS','That little line in the marble marks a twenty-five-year pause.']])
    return d


BUILDERS = {'Taj Mahal':taj, 'Steam engine':steam, 
            'Washington Monument':washington}


def story(name):
    d = BUILDERS[name]()
    d.update(validate(dict(d, verified=True), custom=True), format='Build')
    return check_release(d)


def backup(history):
    seen = {v.get('theme') for v in history}
    from vault import SHORTS, short
    for theme in SHORTS:
        if theme not in seen:
            print('Using hand-written short:',theme,flush=True)
            return short(theme)
    for name in ('Washington Monument','Taj Mahal','Steam engine'):
        if name not in seen:
            print('Using reviewed reserve:',name,flush=True)
            return story(name)
    from featured import FILMS, build
    for name in FILMS:
        if name not in seen:
            return build(name)
    raise RuntimeError('No unused verified episode available for this slot.')
