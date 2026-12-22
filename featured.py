"""Source notes, shot cues and spoken engineering demonstrations for the rotation."""
from sequence import validate, check_detail, ACTIONS, require

FILMS = {}


def register(name, category, model, title, plot, sources, sounds, risk, links, script):
    FILMS[name] = (category, model, title, plot, sources, sounds, risk, links, script)


def build(name):
    category, model, title, plot, sources, sounds, risk, links, script = FILMS[name]
    scenes = [row.split('|',1) for row in script.strip().splitlines()]
    actions = sounds.split()
    require(len(actions)==10 and all(x in ACTIONS for x in actions),'missing sound cue')
    d = dict(theme=name, category=category, section='study', model=model, format='Build',
             title=title, plot=plot+' Animated reconstruction. Scale and timing simplified.',
             tags=[name,'engineering','how it works' if category=='Mechanism' else 'how it was built'],
             sources=sources, scenes=scenes, cues=actions,
             explanation=dict(risk=risk, links=links, payoff=scenes[-1][1]))
    d.update(validate(dict(d,verified=True),custom=True))
    return check_detail(d)


register('Phonograph','Origins','foil',
    'How Do You Trap a Voice in Tin Foil?',
    'Follow a vibration from a mouthpiece to a tiny dent and back inside the original 1877 phonograph.',
    ['https://www.nps.gov/media/video/view.htm?id=B9DCD826-E87F-4798-87EE-10111AA0BF81'],
    'fit slide spin fit reveal pump trace slide spin pump',
    'the sound disappears',
    [['say hello','your voice shakes the disc'],['retraces every dent','shakes a second diaphragm']],
    """
TIN FOIL|How could a sheet of tin foil remember your voice?
SAY HELLO|Say hello. The sound disappears almost instantly.
1877|In eighteen seventy-seven, Edison found a way to leave a mark.
THE CYLINDER|Start with a metal cylinder. See that spiral groove?
THE WRAP|Stretch thin foil across it, nice and tight.
HAND CRANK|Turn the handle. The cylinder rotates and moves sideways.
THE DIAPHRAGM|Inside the mouthpiece, fit a thin disc called a diaphragm.
A TINY POINT|Attach a point underneath. Ready to record?
SOUND WAVES|Say hello again. Your voice shakes the disc.
THE RECORDING|The point follows along, denting the foil as it turns.
BACK TO THE START|Now go back. Switch to the playback point.
RETRACE|Turn the crank. That point retraces every dent.
LISTEN|Its motion shakes a second diaphragm, pushing air toward your ear.
CONGRATULATIONS!|Congratulations, you just built a phonograph!
HELLO AGAIN|Your hello survived as a trail of tiny dents.
""")

register('Petronas Towers','Build','twins',
    'Why the Petronas Skybridge Needs Moving Joints',
    'Look down from the two-level bridge in Kuala Lumpur. The detail that lets its supports move is twelve floors below.',
    ['https://www.thorntontomasetti.com/project/petronas-twin-towers',
     'https://www.petronastwintowers.com.my/the-towers/design-structure/'],
    'lower raise stack fit lift reveal slide fit swing trace',
    'can move differently',
    [['two steel tubes','they hold up the middle'],['rotating bearing','legs can pivot']],
    """
PETRONAS TOWERS|Would you bolt these two skyscrapers together in a windstorm?
KUALA LUMPUR|In Kuala Lumpur, each tower can move differently in the wind.
THE CROSSING|So how do you connect them halfway up?
BELOW GROUND|Start underground with deep foundations beneath each tower.
TWIN TOWERS|Raise two concrete towers, leaving daylight between them.
88 FLOORS|Take each one up eighty-eight floors.
THE SKYBRIDGE|Down below, assemble a bridge with two levels.
THE LIFT|Hoist it to floors forty-one and forty-two.
THE SPAN|Now look underneath. What supports the middle of that span?
STEEL LEGS|Angle two steel tubes up from the towers.
THE SUPPORT|Together they hold up the middle. Follow one leg down.
FLOOR 29|On floor twenty-nine, it meets a rotating bearing.
WIND|As the buildings sway, the legs can pivot with them.
CONGRATULATIONS!|Congratulations, you just built the Petronas Twin Towers!
THE JOINT|That tiny turn lets two moving towers share one bridge.
""")

register('Water turbine','Mechanism','pelton',
    'Why a Pelton Wheel Throws Water Backward',
    'Follow a high-speed jet into one split bucket. Its changing direction explains the spin of a Pelton wheel.',
    ['https://www.energy.gov/cmei/water/types-hydropower-turbines',
     'https://www.andritz.com/products-en/hydro/products/turbines-hydropower',
     'https://www.me.psu.edu/cimbala/me320/Lesson_Notes/Fluid_Mechanics_Lesson_09F.pdf#page=3'],
    'fit flow slide fit spin reveal flow flow spin spin',
    'very little water',
    [['narrow nozzle','water shoots out'],['turning the water backward','pushes the bucket forward']],
    """
PELTON WHEEL|Why would a turbine throw water right back where it came from?
THE DROP|High in the mountains, you have a long drop but very little water.
THE CHALLENGE|How do you get that trickle to turn a generator?
THE PIPE|Run a pipe downhill from the water above.
PRESSURE|Down at the bottom, the water is under pressure.
THE NOZZLE|Fit a narrow nozzle. Water shoots out in a fast jet.
THE RUNNER|Now mount a wheel and ring it with curved buckets.
FIRST CONTACT|Aim the jet at the rim. The wheel starts turning.
THE RIDGE|Zoom in. Why does each bucket have a ridge?
SPLIT STREAM|It splits the jet into two streams.
TWIN CURVES|Each curved pocket bends its stream almost all the way back.
THE PUSH|Turning the water backward pushes the bucket forward.
THE SHAFT|That turning shaft drives your generator.
CONGRATULATIONS!|Congratulations, you just built a Pelton turbine!
OPPOSITE DIRECTIONS|Watch again. Water goes back. The wheel goes forward.
""")

register('Pont du Gard','World','aqueduct',
    'Where Is the Water on the Pont du Gard?',
    'Climb a Roman aqueduct in southern France. The water that supplied Nîmes ran high above a different river.',
    ['https://pontdugard.fr/en/discover/monument',
     'https://pontdugard.fr/sites/default/files/2021-07/plan_du_site_2019_1.pdf#page=2'],
    'fit stack raise stack raise stack fit trace flow flow',
    'would have to climb',
    [['stack a second row','raise the crossing'],['a gentle slope','gravity pulls the water']],
    """
TWO WATERWAYS|Which way does water cross this Roman bridge in France?
THE RIVER|You’re looking at the wrong water. Look up.
THE VALLEY|Drop an open channel into this valley and the water would have to climb back out.
THE PIERS|Instead, plant stone piers across the river.
SIX ARCHES|Span the gaps with six huge arches.
THE FIRST TIER|That gets you across. But are you high enough?
ELEVEN ARCHES|Stack a second row, this time with eleven arches.
GAINING HEIGHT|Together they raise the crossing above the valley floor.
THE TOP ROW|Now add a third row of much smaller arches.
THE CHANNEL|Lay the water channel right along the top.
THE SLOPE|Give the route to Nîmes a gentle slope.
GRAVITY|Gravity pulls the water downhill, even here above the river.
NÎMES|Follow it into town, to the fountains and baths.
CONGRATULATIONS!|Congratulations, you just built the Pont du Gard!
LOOK UP|One river runs below. The city’s water crosses overhead.
""")

register('Golden Gate Bridge','USA','suspension',
    'How Do You Lift a 12,000-Ton Cable?',
    'Follow the wire-spinning wheel over the Golden Gate, then see how a finished cable carries the roadway.',
    ['https://www.goldengate.org/exhibits/spinning-the-main-cables/',
     'https://www.goldengate.org/exhibits/hanging-the-roadway-deck/',
     'https://www.goldengate.org/bridge/history-research/statistics-data/design-construction-stats/'],
    'raise fit slide spin trace fit lower lift stack trace',
    'too heavy to hoist',
    [['gather them into strands','presses squeeze them together'],['hang suspender ropes','ropes carry its weight']],
    """
THE CABLE|How do you hoist a twelve-thousand-ton cable up there?
TOO HEAVY|A finished cable is too heavy to hoist above this strait.
A THINNER START|Build it in the air with steel wire about as thick as a pencil.
STEEL TOWERS|Raise two steel towers above San Francisco Bay.
ANCHORAGES|On each shore, concrete anchorages resist the pull of the wires.
THE FIRST WIRE|Draw one wire over both towers to the far shore.
SPINNING WHEEL|Fasten it there, then send the spinning wheel back with another wire.
27,572 WIRES|What happens after thousands of trips? Each cable contains twenty-seven thousand five hundred seventy-two wires.
COMPACTION|Gather them into strands. Hydraulic presses squeeze them together into one huge cable.
SUSPENDERS|Clamp bands onto the cable, and hang suspender ropes from them.
DECK LIFT|Lift a section of roadway. Those ropes carry its weight up into the cables.
BALANCED LOAD|Install more sections gradually, keeping the load balanced.
FOLLOW THE LOAD|Watch how the road hangs from the cable instead of standing on columns.
CONGRATULATIONS!|Congratulations, you just built the Golden Gate Bridge!
WIRE BY WIRE|You never lifted that finished cable. You built it up there, wire by wire.
""")

register('Printing press','Origins','press',
    'Why Every Letter in This Press Starts Backward',
    'Put one reversed letter into a hand press. Track where the ink goes as the paper meets the type.',
    ['https://atlas.folger.edu/bookmaking.html',
     'https://www.si.edu/spotlight/printing-presses/wooden-presses',
     'https://www.vassar.edu/specialcollections/exhibit-highlights/2001-2005/Incunabula/kohl.html'],
    'raise fit slide fit reveal lower swing pump lift slide',
    'letter is backward',
    [['pull the handle','screw drives a flat plate down'],['presses paper against type','ink transfers']],
    """
BACKWARD TYPE|Why would a printer make this letter the wrong way around?
THE LETTER F|Look closely. Our metal letter is backward.
THE PUZZLE|How does it come out right on the page?
THE FRAME|First, build a sturdy wooden frame around a screw.
MOVABLE TYPE|Take a piece of metal type. Feel that raised letter?
THE LINE|Set it alongside the others, all facing up.
THE FORME|Lock the whole arrangement in a frame so nothing shifts.
THE INK|Dab ink across the top. Which parts pick it up?
RAISED EDGES|Only the raised faces. Lower a sheet of paper over them.
THE HANDLE|Pull the handle. The screw drives a flat plate down.
CONTACT|It presses paper against type. Wet ink transfers onto the sheet.
THE REVEAL|Release the pressure. Lift the paper and turn it toward you.
MIRROR IMAGE|There’s your F, now facing the right way.
CONGRATULATIONS!|Congratulations, you just built a printing press!
ONE REVERSAL|The letter started backward because the impression reverses it.
""")

register('Notre-Dame de Paris','Build','buttress',
    'Why Notre-Dame Needs Arches Outside Its Walls',
    'Trace two paths over a side aisle in Paris. One carries the thrust of a stone vault. The other carries rain.',
    ['https://www.notredamedeparis.fr/en/understand/architecture/exterior-architecture/',
     'https://www.notredamedeparis.fr/en/understand/architecture/plans/'],
    'raise stack raise fit stack trace lift trace flow flow',
    'pushes the walls outward',
    [['curve stone overhead','pushes the walls outward'],['bridge the gap','carries the sideways push']],
    """
NOTRE-DAME|Why are these arches outside Notre-Dame, high above the street?
PARIS|Inside, the weight of a stone ceiling creates a sideways problem.
THE GAP|And there’s an entire aisle between the wall and its support.
THE NAVE|Raise two rows of tall piers in Paris.
THE VAULT|Curve stone overhead to form a vault.
THE THRUST|Its weight pushes the walls outward as well as down.
THE AISLE|Now put a lower roof over the side aisle.
THE BUTTRESS|Build a massive stone support beyond that roof.
THE PUZZLE|How do you brace the upper wall from way out here?
THE FLYER|Bridge the gap with a single arch.
FOLLOW THE FORCE|It carries the sideways push across to that outer support.
RAIN IN PARIS|But watch the same arch when it rains.
DRAINAGE|Water also travels along it, away from the wall.
CONGRATULATIONS!|Congratulations, you just built a flying buttress at Notre-Dame!
TWO PATHS|One arch carries both the push of stone and the flow of rain.
""")

register('Wind turbine','Mechanism','wind',
    'How Can a Slow Wind Turbine Spin a Generator So Fast?',
    'Open a geared turbine and follow one blade through the drivetrain. The rotation speeds are an illustrative example.',
    ['https://www.energy.gov/articles/how-wind-turbine-works',
     'https://www.energy.gov/cmei/wind/articles/advanced-wind-turbine-drivetrain-trends-and-opportunities'],
    'raise fit spin trace spin fit spin spin spin trace',
    'blades look slow',
    [['air flows over each blade','lift helps turn the rotor'],['mesh it with a smaller gear','smaller one spins faster']],
    """
WIND TURBINE|These blades look slow. What’s spinning so fast inside?
18 RPM|Imagine a rotor turning just eighteen times a minute.
1,800 RPM|This generator needs eighteen hundred. How do you bridge that gap?
THE TOWER|Start with the tower and lift the housing on top.
THE ROTOR|Fit three long blades to a central hub.
LIFT|As air flows over each blade, lift helps turn the rotor.
LOW SPEED|Follow the shaft inside. It’s still turning slowly.
THE GEARBOX|Attach a large gear. Watch one tooth.
THE TEETH|Mesh it with a smaller gear. What happens?
HIGH SPEED|With fewer teeth to get through, the smaller one spins faster.
MORE STAGES|Combine gear stages until the output spins a hundred times faster.
THE GENERATOR|Connect the fast shaft to the generator.
ELECTRICITY|It converts that rotation into electrical power.
CONGRATULATIONS!|Congratulations, you just built a geared wind turbine!
LOOK INSIDE|One lazy turn outside means a hundred turns inside.
""")

