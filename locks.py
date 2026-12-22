"""An original short about one chamber of the original Panama locks."""
from sequence import validate, check_release


def panama():
    scene = [
        ["PANAMA CANAL", "How do you get this whole ship up a flight of stairs?"],
        ["THE STEP", "On the Panama Canal, the water ahead is higher than your bow."],
        ["THE PROBLEM", "Open those gates now, and that water comes straight at you."],
        ["THE CHAMBER", "First, build a concrete chamber with high walls and room for your ship. The lock gates will be fitted against these walls. Bring your ship inside."],
        ["MITER GATES", "Fit and hinge two steel doors at the sides of the chamber. Swing them shut behind your ship. Their V-shaped joint helps hold back the water."],
        ["THE INLET", "Now, leave both ends shut. Where's the water gonna come from?"],
        ["THE WALL", "Right through the wall."],
        ["18 FT ACROSS", "Hide an eighteen-foot-wide tunnel inside it."],
        ["THE VALVE", "Open a valve, and gravity pulls water down from the higher side."],
        ["UNDER THE HULL", "But one huge jet could toss the ship around."],
        ["100 OPENINGS", "So split the flow underneath the floor, between a hundred openings."],
        ["THE LIFT", "Watch the red stripe. The whole ship floats up."],
        ["LEVEL", "Once the levels match, swing the gates open."],
        ["CONGRATULATIONS!", "Congratulations, you just built a Panama Canal lock!"],
        ["NEXT STEP", "See that gate up ahead? That’s the next step."],
    ]
    d=dict(theme='Panama Canal', category='World', section='locks', format='Build',
        title='How Do You Lift a Cargo Ship Up a Flight of Stairs?',
        plot='Build one of the original Panama Canal locks. Follow water through the wall and find out why a hundred openings lie under the ship. Animated model with distances, levels and timing simplified.',
        tags=['Panama Canal','canal locks','engineering','how it works'],
        sources=['https://pancanal.com/en/design-of-the-locks/'],scenes=scene)
    d.update(validate(dict(d,verified=True),custom=True))
    d['explanation']=dict(risk='jet could toss the ship',setup=['concrete chamber','fit and hinge two steel doors','helps hold back the water'],links=[
        ['open a valve','gravity pulls water'],
        ['split the flow','whole ship floats up']],payoff='the next step')
    return check_release(d)
