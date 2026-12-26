"""A semicircular arch built from radial wedges on removable centering."""
from math import pi, sin, cos, tan


def register_arch(register, setups):
    setups['Stone arch'] = ['timber posts', 'brace the posts with diagonal timbers',
                             'keep the posts from shifting']
    register('Stone arch','Build','masonry',
        'What Holds the Last Stone Up When the Wood Comes Out?',
        'Take apart a stone arch, build a wooden support under it, then follow the push from the keystone to the ground.',
        ['https://askabiologist.asu.edu/what-keystone',
         'https://rochesterbridgetrust.org.uk/wp-content/uploads/2023/10/LAB1-Chapter-Di-Arches-The-Science-of-Arches-DIGITAL.pdf#page=4',
         'https://dadev.deanza.edu/faculty/karmiyael/artsoneb/documents/Rome.pdf#page=9'],
        'stack raise fit lower stack reveal fit lower trace trace reveal',
        'would fall',
        [['brace the posts with diagonal timbers','keep the posts from shifting'],
         ['lower the final wedge','its sloping faces press']],
        """
THE KEYSTONE|Take the wood away. Why doesn’t this stone fall?
OPEN JOINT|A moment earlier, these stones would fall without support.
THE CROWN|One last wedge changes how they push on each other.
ABUTMENTS|Start at ground level. Build solid masonry supports on either side of the opening. These are the abutments.
TIMBER POSTS|Between them, stand timber posts under a horizontal beam. Brace the posts with diagonal timbers to keep the posts from shifting sideways.
CENTERING|Fit curved wooden ribs above the beam. Their upper edges trace the underside of the arch. Builders call this temporary frame the centering.
THE FIRST PAIR|Set the first stones at the two ends of the curve, directly on the supports.
BUILD BOTH SIDES|Lay more blocks from both sides toward the middle. For now, the timber carries their weight.
THE GAP|What shape is the gap at the very top? Look closer. It’s wider on the outside.
THE LAST WEDGE|Lower the final wedge into that gap. It’s the keystone.
TRANSFER|Ease the wooden frame down. As the keystone takes the load, its sloping faces press against both neighbors.
COMPRESSION|Each stone pushes on the next. Follow that squeeze down the curve.
OUTWARD THRUST|At the bottom, the stones push down and out. The abutments resist that outward thrust.
CLEAR SPAN|Pull the timber away. The opening is clear.
UNDER LOAD|The arch carries weight across the opening to both supports.
LOCKED IN|That top stone stays up because it’s squeezed from both sides.
""")


N = 15
HALF = N//2
STEP = pi/N
INNER, OUTER = 2.58, 3.44
BASE = 2.3


def masonry(s,t,j,p):
    from studio import sat, ease, rz, blend
    from workshop import environment
    from landmarks import camera
    environment(s,'land')
    stone = ['dabb8e','f0d3a3','dab483','ffe1b1','f4cc98']
    timber, end, gold = '934521','d37f38','f5951b'
    complete = j==0 or j>=13
    if j==3:
        rows=1+int(ease(p)*5)
    else:
        rows=6
    for sign in (-1,1):
        for i in range(rows):
            blocks=3 if i%2 else 2
            w=2.24/blocks
            for k in range(blocks):
                x=sign*(INNER+(k+.5)*w)
                s.box((x,(i+.5)*BASE/6,0),(w-.009,BASE/6-.008,2.68),stone[(i+k)%5],1)
    # The centering is lowered first. It then withdraws along the opening.
    if j==0: drop=.52*ease(p)
    elif j==10: drop=.52*ease(p)
    elif j>=11: drop=.52
    else: drop=0
    depth=9*ease(p) if j==13 else 0
    if j==0 or 1<=j<=2 or 4<=j<=13:
        for z in (-.75,.75):
            at=z-depth
            rise=ease(min(1,p*2)) if j==4 else 1
            y=(BASE-.16-drop)*rise
            for x in (-2.,0.,2.):
                s.box((x,y/2,at),(.2,y,.21),timber,1)
            s.box((0,y+.08,at),(5.03,.16,.265),end,1)
            for sign in (-1,1):
                f=ease(sat(2*p-1)) if j==4 else 1
                a=(2*sign,.2,at)
                s.rod(a,blend(a,(0,y,at),f),.096,end,1)
            if j!=4:
                for k in range(-HALF,HALF+1):
                    if j==5 and abs(k)<(HALF+1)*(1-p)-1: continue
                    a=k*STEP
                    x=(INNER-.09)*sin(a)
                    yy=BASE-drop+(INNER-.09)*cos(a)
                    s.box((x,yy,at),(.545,.165,.21),end,1,rz(-a))
                    if k%2==0:
                        s.rod((x,BASE-drop,at),(x,yy,at),.074,timber,1)
        if j!=4:
            for k in range(-HALF,HALF+1):
                if j==5 and abs(k)<(HALF+1)*(1-p)-1: continue
                a=k*STEP
                s.box(((INNER-.027)*sin(a),BASE-drop+(INNER-.027)*cos(a),0),
                      (.528,.045,1.84),timber,1,rz(-a))
    for k in range(-HALF,HALF+1):
        a=k*STEP
        level=HALF-abs(k)
        lift=0
        if j in (3,4,5):continue
        if j==6:
            if level:continue
            lift=1.62*(1-ease(p))
        if j==7:
            if k==0 or level>1+int(p*6):continue
            if level:lift=1.83*(1-ease(sat(p*6-level+1)))
        if not k:
            if j in (1,8):continue
            if j in (2,9):lift=2.4*(1-ease(p))
        r=(INNER+OUTER)/2
        center=(r*sin(a),BASE+r*cos(a)+lift,0)
        color=gold if not k else stone[(k+8)%5]
        if j in (10,11,12,14,15) and abs(k)==round(p*HALF):
            color='ffb32b'
        s.shape('voussoir',center,(2*OUTER*tan(STEP/2)*.994,OUTER-INNER,2.27),color,1,rz(-a))
    if j in (10,11,12,14,15):
        for sign in [-1,1]:
            for i in range(8):
                a=(.44*t-i*.029)%1*pi/2
                if j==10 and a>.52:continue
                s.shape('sphere',(3*sign*sin(a),BASE+3*cos(a),1.18),(.134,)*3,'25cfff',5)
            if j in (12,14):
                x=sign*3.08
                s.rod((x,2.29,1.415),(x+sign*.82,1.83,1.415),.055,'f25c18',5)
                for dy in (.28,-.22):
                    s.rod((x+sign*.82,1.83,1.415),(x+sign*(.64 if dy>0 else .5),1.88+dy,1.415),.054,'f25c18',5)
    focal = {0:((0,4.38,0),12,.15),1:((0,5,0),8.5,-.27),
             2:((0,5.34,.21),8.5,.23),4:((0,1.75,0),14.1,-.31),
             5:((0,3.3,0),15.3,.39),6:((2.94,2.69,.22),6.9,.53),
             8:((0,5.41,.6),5.75,-.29),9:((0,5.76,.36),8.52,.26),
             10:((0,4.85,.36),9,.29),12:((3,2.2,.4),8.71,.16),
             15:((0,5.23,.55),6.4,-.15)}
    target,dist,angle=focal.get(j,((0,2.65,0),21.8,.32 if j%2 else -.13))
    camera(s,p,target,dist,angle,.21 if j!=8 else .44)
