"""Source notes, shot cues and spoken engineering demonstrations for the rotation."""
from sequence import validate, check_release, ACTIONS, require

FILMS = {}
SETUPS = {
'Phonograph':['metal cylinder','mount it between the bearings','keep the shaft aligned'],
'Petronas Towers':['deep foundations','cast a concrete raft above the piles','spread the weight of each tower'],
'Water turbine':['pipe downhill','bolt the nozzle','hold it in alignment'],
'Pont du Gard':['stone piers','stack the large stone blocks','carry the arches into the riverbed'],
'Golden Gate Bridge':['concrete piers','fasten the steel towers to the piers','carry the steelwork down into the foundations'],
'Printing press':['wooden frame','fit the screw through the crossbeam','hold the screw in alignment'],
'Wind turbine':['anchor bolts','cast concrete around the anchor cage','hold the tower against overturning'],
}



def register(name, category, model, title, plot, sources, sounds, risk, links, script):
    FILMS[name] = (category, model, title, plot, sources, sounds, risk, links, script)


def build(name):
    category, model, title, plot, sources, sounds, risk, links, script = FILMS[name]
    scenes = [row.split('|',1) for row in script.strip().splitlines()]
    actions = sounds.split()
    require(len(actions)==len(scenes)-5 and all(x in ACTIONS for x in actions),'missing sound cue')
    d = dict(theme=name, category=category, section='study', model=model, format='Build',
             title=title, plot=plot+' Animated reconstruction. Scale and timing simplified.',
             tags=[name,'engineering','how it works' if category=='Mechanism' else 'how it was built'],
             sources=sources, scenes=scenes, cues=actions,
             explanation=dict(risk=risk, links=links, payoff=scenes[-1][1]))
    d['explanation']['setup']=SETUPS[name]
    d.update(validate(dict(d,verified=True),custom=True))
    return check_release(d)


register('Phonograph','Origins','foil',
    'How Do You Trap a Voice in Tin Foil?',
    'Follow a vibration from a mouthpiece to a tiny dent and back inside the original 1877 phonograph.',
    ['https://www.nps.gov/media/video/view.htm?id=B9DCD826-E87F-4798-87EE-10111AA0BF81',
     'https://invention.si.edu/invention-stories/thomas-edisons-inventive-life'],
    'fit slide spin fit reveal pump trace slide spin pump',
    'the sound disappears',
    [['say hello','your voice shakes the disc'],['retraces every dent','shakes a second diaphragm']],
    """
TIN FOIL|How could a sheet of tin foil remember your voice?
SAY HELLO|Say hello. The sound disappears almost instantly.
1877|In eighteen seventy-seven, Edison found a way to leave a mark.
THE CYLINDER|Start with a metal cylinder and a shaft. Mount it between the bearings to keep the shaft aligned, leaving room for sideways travel. See that spiral groove?
THE WRAP|Stretch thin foil tightly over the grooved surface. The metal underneath supports it while leaving a space where the point can deform the foil.
HAND CRANK|Turn the handle attached to the shaft. Its screw feed moves the rotating cylinder sideways, so that the point follows the spiral instead of tracing the same circle.
THE DIAPHRAGM|Inside the mouthpiece, fit a thin disc called a diaphragm. Support the mouthpiece on a bracket just above the revolving cylinder.
A TINY POINT|Attach a point underneath and bring its tip against the foil. What will happen when air makes that diaphragm vibrate?
SOUND WAVES|Say hello again. Your voice shakes the disc.
THE RECORDING|The point follows along, denting the foil as it turns.
BACK TO THE START|Now go back. Switch to the playback point.
RETRACE|Turn the crank. That point retraces every dent.
LISTEN|Its motion shakes a second diaphragm, pushing air toward your ear.
PLAYBACK|The disc shakes the air, and you hear your voice again.
HELLO AGAIN|Your hello survived as a trail of tiny dents.
""")

register('Petronas Towers','Build','twins',
    'Why the Petronas Skybridge Needs Moving Joints',
    'Look down from the two-level bridge in Kuala Lumpur. The detail that lets its supports move is twelve floors below.',
    ['https://www.thorntontomasetti.com/project/petronas-twin-towers',
     'https://www.petronastwintowers.com.my/the-towers/design-structure/',
     'https://faculty.arch.tamu.edu/anichols/courses/applied-architectural-structures/projects-631/Files/PetronasTowers.pdf#page=11'],
    'lower raise stack fit lift reveal slide fit swing trace',
    'can move differently',
    [['two steel tubes','they hold up the middle'],['rotating bearing','legs can pivot']],
    """
PETRONAS TOWERS|Would you bolt these two skyscrapers together in a windstorm?
KUALA LUMPUR|In Kuala Lumpur, each tower can move differently in the wind.
THE CROSSING|That puts their shared bridge under strain.
BELOW GROUND|Start underground with deep foundations. Cast a concrete raft above the piles to spread the weight of each tower. From here the load passes into the supporting ground.
TWIN TOWERS|Raise two towers around their concrete structural cores. Bring each floor up with the surrounding support system, leaving open space between the two structures.
88 FLOORS|Take each one up eighty-eight floors.
THE SKYBRIDGE|Down below, assemble the bridge in steel sections, with two decks housed in the connecting frame. Prepare the complete bridge before it leaves the ground.
THE LIFT|Hoist the assembled bridge using lifting equipment from above until it meets the openings at floors forty-one and forty-two. Connect the ends without rigidly locking both towers together.
THE SPAN|Now look underneath. What supports the middle of that span?
STEEL LEGS|Angle two steel tubes up from the towers.
THE SUPPORT|Together they hold up the middle. Follow one leg down.
FLOOR 29|On floor twenty-nine, it meets a rotating bearing.
WIND|As the buildings sway, the legs can pivot with them.
THE CROSSING|The bridge stays supported as the buildings shift beneath it.
THE JOINT|That tiny turn lets two moving towers share one bridge.
""")

register('Water turbine','Mechanism','pelton',
    'Why a Pelton Wheel Throws Water Backward',
    'Follow a high-speed jet into one split bucket. Its changing direction explains the spin of a Pelton wheel.',
    ['https://www.energy.gov/cmei/water/types-hydropower-turbines',
     'https://www.andritz.com/products-en/hydro/products/turbines-hydropower',
     'https://www.me.psu.edu/cimbala/me320/Lesson_Notes/Fluid_Mechanics_Lesson_09F.pdf#page=3',
     'https://www1.eere.energy.gov/water/pdfs/doewater-10107-vol.1-pt1.pdf#page=138'],
    'fit flow slide fit spin reveal flow flow spin spin',
    'very little water',
    [['narrow nozzle','water shoots out'],['turning the water backward','pushes the bucket forward']],
    """
PELTON WHEEL|Why does this wheel throw water backward?
THE DROP|Up here, you have very little water.
THE CHALLENGE|But it has a long way to fall.
THE PIPE|Run a pipe downhill. Fix the outlet in a support so the pipe stays put.
PRESSURE|The column of water above the outlet puts the water here under pressure.
THE NOZZLE|Bolt the nozzle to its support to hold it in alignment. Through that narrow nozzle, water shoots out in a fast jet.
THE RUNNER|Mount a wheel on a shaft. Bearings let it spin. Fit curved buckets around the rim.
FIRST CONTACT|Aim at the rim. Just like pushing a door far from its hinges, that gives the jet leverage.
THE RIDGE|Zoom in. Why does each bucket have a ridge?
SPLIT STREAM|The ridge splits the jet. Half the water enters each pocket.
TWIN CURVES|Both pockets curve back toward the nozzle. Follow those two streams as they turn.
THE PUSH|Turning the water backward pushes the bucket forward.
THE SHAFT|Follow the spinning shaft behind the wheel. It drives the generator.
THE RETURN|Each bucket leaves the jet to make room for the next.
OPPOSITE DIRECTIONS|Watch again. Water goes back. The wheel goes forward.
""")

register('Pont du Gard','World','aqueduct',
    'Where Is the Water on the Pont du Gard?',
    'Climb a Roman aqueduct in southern France. The water that supplied Nîmes ran high above a different river.',
    ['https://pontdugard.fr/en/discover/monument',
     'https://pontdugard.fr/sites/default/files/2023-06/PlanGestionUNESCO.pdf#page=14',
     'https://pontdugard.fr/sites/default/files/2021-07/plan_du_site_2019_1.pdf#page=2'],
    'fit stack raise stack raise stack fit trace flow flow',
    'would have to climb',
    [['stack a second row','raise the crossing'],['a gentle slope','gravity pulls the water']],
    """
TWO WATERWAYS|Which way does water cross this Roman bridge in France?
THE RIVER|Follow the channel at the top.
THE VALLEY|Down here the water would have to climb uphill.
THE PIERS|Instead, build stone piers across the river. Stack the large stone blocks into thick supports that carry the arches into the riverbed.
SIX ARCHES|Span the gaps with six huge arches. Fit wedge-shaped blocks in curves, side by side across the depth of each arch. The stones push against their neighbors.
THE FIRST TIER|Each completed curve passes the load into the thick piers through compression. That gets you across. But are you high enough?
ELEVEN ARCHES|Stack a second row, this time with eleven arches. Their stone supports rest on the tier below, carrying the smaller top channel above the valley.
GAINING HEIGHT|Together they raise the crossing above the valley floor.
THE TOP ROW|Now add a third row of much smaller arches. This brings the route to its final elevation without constructing one massive solid wall across the river.
THE CHANNEL|Lay stone slabs to form the water channel along the top, with masonry enclosing a continuous passage between its walls.
THE SLOPE|Give the route to Nîmes a gentle slope. Across the aqueduct route the average drop was only about twenty-five centimeters over a kilometer.
GRAVITY|Gravity pulls the water downhill, even here above the river.
NÎMES|Follow it into town, to the fountains and baths.
THE CROSSING|The channel keeps its slope all the way across the valley.
LOOK UP|One river runs below. The city’s water crosses overhead.
""")

register('Golden Gate Bridge','USA','suspension',
    'How Do You Lift a 12,000-Ton Cable?',
    'Follow the wire-spinning wheel over the Golden Gate, then see how a finished cable carries the roadway.',
    ['https://www.goldengate.org/exhibits/spinning-the-main-cables/',
     'https://www.goldengate.org/exhibits/hanging-the-roadway-deck/',
     'https://www.goldengate.org/bridge/history-research/statistics-data/design-construction-stats/',
     'https://www.goldengate.org/assets/1/6/2025-0821-bocomm-no5-underwaterinspectionvideoembed-final.pdf#page=5'],
    'raise fit slide spin trace fit lower lift stack trace',
    'too heavy to hoist',
    [['gather them into strands','presses squeeze them together'],['hang suspender ropes','ropes carry its weight']],
    """
THE CABLE|How do you hoist a twelve-thousand-ton cable up there?
TOO HEAVY|It’s too heavy to hoist in one piece.
A THINNER START|So start with one wire as thick as a pencil.
STEEL TOWERS|Begin with concrete piers carrying the towers down into their foundations. Fasten the steel towers to the piers; they carry the steelwork down into the foundations. Assemble the rising sections above them.
ANCHORAGES|On each shore, concrete anchorages resist the pull of the wires. Secure the ends at these fixed points, rather than relying on the towers alone to resist that pull.
THE FIRST WIRE|Draw one wire from the anchorage, over saddles at the tops of both towers, down to the far shore. The curved route becomes the outline of the main cable.
SPINNING WHEEL|Fasten it there, then send the spinning wheel back with another wire. Repeat this trip across the strait until the thin wires form much larger strands.
27,572 WIRES|What happens after thousands of trips? Each cable contains twenty-seven thousand five hundred seventy-two wires.
COMPACTION|Gather them into strands. Hydraulic presses squeeze them together into one huge cable.
SUSPENDERS|Clamp bands onto the cable, and hang suspender ropes from them. The bands grip the cable so the vertical ropes can transfer the weight of the deck to it.
DECK LIFT|Lift a section of roadway from below and connect it to the vertical hangers. Those ropes carry its weight up into the cables. The triangular steelwork beneath stiffens the deck.
BALANCED LOAD|Install more sections gradually, keeping the load balanced.
FOLLOW THE LOAD|Watch how the road hangs from the cable instead of standing on columns.
THE LOAD|Now the cables carry the weight of the whole roadway.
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
BACKWARD TYPE|This F reads perfectly. So why carve it backward?
THE LETTER F|On the metal, the letter is backward.
THE PUZZLE|Press it against paper and the ink changes sides.
THE FRAME|Build a wooden frame. Fit the screw through the crossbeam to hold the screw in alignment.
MOVABLE TYPE|Here’s the metal type. The face of the F stands just above its base.
THE LINE|Set the pieces side by side, all at the same height. A low letter could miss the paper.
THE FORME|Lock them into a frame so they can’t slip sideways.
THE INK|Dab an ink ball across the metal. Which parts pick up ink?
RAISED EDGES|Only the raised faces. Lower a sheet of paper over them.
THE HANDLE|Pull the handle. As it turns, the screw drives a flat plate down.
CONTACT|It presses paper against type. Wet ink transfers onto the sheet.
THE REVEAL|Release the pressure. Lift the paper and turn it toward you.
MIRROR IMAGE|There’s your F, now facing the right way.
THE PRINT|The ink on the right of the type appears on the left.
ONE REVERSAL|Each print reverses the type, so a backward F reads correctly.
""")

register('Wind turbine','Mechanism','wind',
    'How Is a Wind Turbine Built and How Does It Generate Power?',
    'Build a typical onshore turbine from its anchor cage through crane installation, then follow the rotation from the blades to the generator. Gear ratios are illustrative.',
    ['https://www.energy.gov/articles/how-wind-turbine-works',
     'https://www.energy.gov/cmei/wind/articles/advanced-wind-turbine-drivetrain-trends-and-opportunities',
     'https://www.energy.gov/documents/eis-0438-deis-vol1-2012pdf-2#page=120',
     'https://www.energy.gov/cmei/systems/windexchange/large-community-wind-handbook'],
    'reveal fit flow lower lift lift fit spin trace fit spin spin spin spin flow',
    'wind pushes against it',
    [['air flows over each blade','lift helps turn the rotor'],['mesh it with a smaller gear','smaller one spins faster']],
    """
WIND TURBINE|What keeps this tower upright when the wind pushes against it?
THE LOAD|The blades act on a very long lever.
FROM THE GROUND|The foundation has to resist that load.
THE EXCAVATION|Excavate a broad pit for a spread foundation on suitable ground. Level the surrounding crane pad.
THE ANCHOR CAGE|Arrange reinforcing steel and a ring of anchor bolts. Their threads must line up with holes in the tower flange.
CONCRETE|Cast concrete around the anchor cage, leaving the threads exposed. The broad reinforced base helps hold the tower against overturning.
THE FLANGE|Lower the first steel section onto leveling nuts. Fill the gap with grout, let it cure, then tension the anchor bolts.
THE TOWER|Use a crane to lift hollow steel sections. Bolt their flanges together from inside to form a continuous column.
THE NACELLE|Hoist the nacelle onto the tower and secure it. Its yaw bearing lets the housing turn toward the wind.
HUB AND BLADES|Assemble three blades on the hub, lift the assembly and attach it to the nacelle's shaft.
THE LIFT|As air flows over each blade, lift helps turn the rotor. Their combined force rotates one shaft.
LOW SPEED|Imagine eighteen revolutions a minute at this shaft. How can it drive a much faster generator?
LARGE GEAR|Open a simplified gearbox. Attach a large gear to the shaft so its teeth move together.
SMALL GEAR|Mesh it with a smaller gear. Every tooth passing the contact point must pass a tooth on the other gear.
HIGH SPEED|The smaller one spins faster. With a tenth as many teeth, it turns ten times per revolution of the larger gear.
MORE STAGES|Connect a second large gear to that output shaft and mesh another small gear. Two ten-to-one stages multiply speed by a hundred.
THE GENERATOR|Couple the output shaft to the generator: eighteen hundred revolutions per minute in our simplified example.
ELECTRICITY|The generator converts rotation into electrical power. Cables carry it down the hollow tower to the electrical equipment below.
THE TWO SHAFTS|Watch the slow blades and the fast generator turn together.
FROM THE GROUND|The base resists the force while the gears multiply the speed.
""")


from cathedral import register_cathedral
from channel_crossing import register_film

register_cathedral(register, SETUPS)
register_film(register, SETUPS)

from chain_drive import register_cycle
register_cycle(register, SETUPS)
from arch_build import register_arch
register_arch(register, SETUPS)
