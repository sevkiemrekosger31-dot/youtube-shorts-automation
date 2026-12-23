"""Original cutaway of the French marine service drive, including its tail seal.

The full crossing, T1 machine, ring joint and seal are separate scales. Orange
follows the central road. Cyan shows incoming water, gold the sliding seal.
"""
from math import pi, sin, cos, tau, tan, atan2


def register_film(register, SETUPS):
    SETUPS['Channel Tunnel'] = [
        'steel bulkhead', 'fit a steel bulkhead behind the cutterhead', 'keep water out of the workspace']
    register('Channel Tunnel', 'World', 'crossing',
        'Why the Channel Tunnel Has a Road Between Its Trains',
        'Two rail tunnels and one narrow road. Follow the French service tunnel machine through wet chalk, then see where a door beside the tracks leads.',
        ['https://www.getlinkgroup.com/en/our-group/eurotunnel/channel-tunnel/',
         'https://www.robbinstbm.com/projects/the-channel-tunnel/',
         'https://www.robbinstbm.com/wp-content/uploads/2010/09/ChannelTunnel_RETC_1989.pdf#page=6',
         'https://www.ice.org.uk/what-is-civil-engineering/infrastructure-projects/the-channel-tunnel'],
        'spin flow fit reveal spin pump lift fit trace fit slide pump reveal trace',
        'water could rush in',
        [['fit a steel bulkhead behind the cutterhead', 'keep water out of the workspace'],
         ['pressed against the concrete', 'sliding seal stopped water']],
        """
THE CHANNEL TUNNEL|Why is there a road between two railway tunnels under the English Channel?
THREE TUNNELS|The outer tunnels carry trains.
THE FIRST BORE|Crews dug the smaller middle tunnel first to test the ground.
FRANCE · 1988|In nineteen eighty-eight, a rotating cutterhead bit into chalk on the French side.
BELOW THE SEABED|At a low point beneath the seabed, water could rush in through cracks.
THE BULKHEAD|Fit a steel bulkhead behind the cutterhead to keep water out of the workspace.
WET CHALK|But how do you get the wet chalk through that wall?
THE SCREW|A screw carried broken chalk backward under pressure.
TWIN PISTONS|Two pistons took turns passing it out without opening a direct path for water.
THE LINING|The machine paused. A mechanical arm lifted curved concrete pieces into place.
ONE RING|Workers bolted them together into a ring that supported the surrounding rock.
THE GAP|But the steel shell still had to slide over that ring.
FOUR ROWS|Inside the shell, four rows of greased wire brushes pressed against the concrete.
A MOVING SEAL|That sliding seal stopped water leaking into the tunnel.
GROUT|Behind the shell, crews pumped cement grout between the concrete and the rock.
DECEMBER 1990|In December nineteen ninety, the French and British crews met underground.
SIDE PASSAGES|Cross passages connect the railways to that road roughly every three hundred seventy-five meters.
THE EXIT|A door beside the tracks opens onto the escape route.
THE FIRST TUNNEL|The first tunnel through became a way out.
""")


NAVY='142940'
ROCK='7c786d'
STONE='d4c9ab'
GOLD='ffc442'
COPPER='f5792f'
ICE='5aeaff'
TEAL='16758b'
WHITE='fff4d8'
STEEL='a3b7bc'
SHADOW='293c4e'


def _beads(s,start,end,u,count=7,color=ICE,r=.07):
    for i in range(count):
        k=(i/count+u)%1
        pos=tuple(a+(b-a)*k for a,b in zip(start,end))
        s.shape('sphere',pos,(r,r,r),color,5)


def _strata(s):
    # A geological section, open at the front of the stage.
    for bottom,top,color in [(-9,-2.1,'4c4644'),(-2.1,-1.52,'868375'),
                             (-1.52,4.34,'a8a182'),(4.34,4.74,'c9bea0'),
                             (4.74,5.11,'786f60'),(5.11,5.31,'d3bb83')]:
        s.box((0,(top+bottom)/2,-4.17),(38,top-bottom,7.95),color,1)
    s.box((0,6.4,-4.17),(38,2.18,7.95),'0f5b78',1)
    s.box((0,7.49,-4.17),(38,.11,7.95),'0a90b2',2)


def _ferry(s,x,t,ry):
    y=7.72+.055*sin(2.2*t)
    s.shape('hull',(x,y,-2.5),(1.32,.69,4.74),NAVY,3,ry(-pi/2))
    s.box((x-.17,y+.38,-2.5),(3.63,.1,1.36),COPPER)
    s.box((x-.41,y+.73,-2.5),(2.72,.62,1.12),WHITE)
    s.box((x+.5,y+1.14,-2.5),(1,.31,.93),TEAL,4)
    s.cyl((x-.95,y+1.26,-2.5),.22,.54,COPPER)
    for k in range(8):
        s.box((x-1.53+.31*k,y+.76,-1.923),(.22,.17,.05),NAVY,4)
    for k in range(11):
        v=(k/11+.77*t)%1
        s.shape('rock',(x-2.32-2*v,7.57,-2.5+.31*sin(17*v)),(.46,.055,.23),WHITE,5)


def _ring(s,x,y,z,r,width,color,rz,cut=False,rail=False):
    # Thin tangential voussoirs, axis along Z. The front lip remains visible.
    for i in range(24):
        a=tau*(i+.5)/24
        if cut and cos(a)>(-.33 if abs(z)<.15 or abs(abs(z)-6.9)<.15 else .05):
            continue
        s.box((x-r*sin(a),y+r*cos(a),z),
              (2*r*tan(pi/24)*1.005,r*.13,width),color,1,rz(a))
    if rail:
        s.box((x,y-.72*r,z),(1.35*r,.12*r,width),SHADOW,1)
        for k in (-1,1):
            s.box((x+k*.24*r,y-.63*r,z),(.07*r,.085*r,width),STEEL,3)
    else:
        s.box((x,y-.59*r,z),(1.55*r,.15*r,width),ROCK,1)


def _train(s,x,z,sign):
    for i in range(3):
        zz=z-i*sign*2.58
        s.box((x,.1,zz),(1.07,1.19,2.48),WHITE,1)
        s.box((x,.04,zz),(1.09,.14,2.5),COPPER)
        s.box((x,.74,zz),(.89,.14,2.44),TEAL)
        for k in range(4):
            s.box((x,.38,zz-.9+.6*k),(1.084,.34,.44),NAVY,4)
        if i==0:
            s.box((x,.38,zz+sign*1.252),(.92,.42,.055),NAVY,4)
            for h in (-.35,.35):
                s.box((x+h,-.15,zz+sign*1.27),(.17,.1,.067),GOLD,5)


def _tubes(s,t,j,p,camera,rx,ry,rz,ease):
    overview=j in (0,1,18)
    if overview:
        _strata(s)
        _ferry(s,-3.7+6.3*p,t,ry)
    else:
        # Cut away the crown at track level, preserving solid earth under
        # the three bores and the side passages.
        s.box((0,-1.51,0),(34,1.24,44),ROCK,1)
        for x,w in [(-9.7,9.1),(-1.77,1.68),(1.77,1.68),(9.7,9.1)]:
            s.box((x,-.55,0),(w,.79,30),STONE,1)
        for x in (-1.78,1.78):
            for z in (-9.39,-3.45,3.45,9.39):
                s.box((x,.013,z),(1.74,.42,4.29),'9f9279',1)
    for k in (-1,0,1):
        x=3.87*k
        r=1.23 if k else .79
        if overview:
            # In this view the near cut plane looks directly into three bores.
            s.cyl((x,.36,-.15),r*1.11,.16,NAVY,0,rx(pi/2),32)
            _ring(s,x,.36,.41,r,1.16,STONE if k else COPPER,rz,rail=bool(k))
            if k:
                # At a section boundary allow the nose only as far as the rails.
                _train(s,x,-1.11+.66*(p if k<0 else 1-p),1)
            else:
                s.box((0,-.027,.49),(.066,.03,1.01),GOLD,5)
                # An access vehicle underscores the road's much smaller bore.
                v=.19+.38*ease(p)
                s.box((0,.191,v),(.51,.27,.64),GOLD,3)
                s.box((0,.426,v-.054),(.461,.215,.466),TEAL,4)
                s.box((0,.559,v-.054),(.483,.078,.471),GOLD,3)
                for side in (-1,1):
                    s.cyl((side*.258,.072,v+.16),.106,.067,NAVY,0,rz(pi/2))
                    s.box((side*.17,.198,v+.33),(.093,.048,.024),WHITE,5)
        else:
            for a in range(9):
                z=(a-4)*2.3
                _ring(s,x,.36,z,r,2.28,STONE if k else COPPER,rz,True,bool(k))
                if a not in (1,4,7):
                    for side in (-1,1):
                        s.box((x+side*.89*r,.41,z),(.12,.36,2.28),SHADOW)
                if not k:
                    s.box((0,-.025,z),(.042,.025,1.15),GOLD,5)
    if overview:
        if j==1:
            camera(s,p,(-2.82,.53,.52),11.2,-.3,.28)
        elif j==18:
            camera(s,p,(0,.52+1.84*ease(p),.5),7.1+17*ease(p),0,.14)
        else:
            camera(s,p,(0,2.84,.12),24.3,.024,.19)
        return

    # Roof removed. The two railways flank a central road. Cross passages
    # are lateral, never a track connection to the service tunnel.
    for index,z in enumerate((-6.9,0,6.9)):
        for side in (-1,1):
            length=2.73*(ease(2.1*p-.51*index) if j==16 else 1)
            if length<.01:continue
            x=side*(.47+length*.5)
            s.box((x,.012,z),(length,.123,1.17),STONE,1)
            for dz in (-.57,.57):
                s.box((x,.3,z+dz),(length,.575,.102),TEAL,3)
            s.box((x,.082,z),(length,.026,.067),GOLD,5)
    for side in (-1,1):
        _train(s,3.87*side,side*(2.15 if j==17 else 4.8-9.6*p),-side)
    if j==16:
        camera(s,p,(0,.2,2.6-5.2*p),8.4,.17,2.53)
    else:
        # A door retracts along the wall. A light trace then runs through
        # the opening towards the road, with no fictitious third track.
        u=ease((p-.075)/.42)
        for dz in (-.65,.65):
            s.box((2.63,.66,dz),(.14,1.23,.13),STEEL,3)
        s.box((2.63,1.3,0),(.14,.14,1.44),STEEL,3)
        s.box((2.63,.67,-1.19*u),(.1,1.17,1.17),COPPER,3)
        s.box((2.56,.71,-1.19*u),(.054,.14,.92),WHITE,5)
        if p>.43:
            _beads(s,(2.73,.21,0),(2.72-2.69*ease((p-.43)/.47),.21,0),
                   t*.77,9,'77ffaf',.135)
        camera(s,p,(2.41-1.24*ease(p),.35,0),7.32,-.7,.85)


def _profile(s,t,j,p,camera,ry,rz,ease):
    _strata(s)
    _ferry(s,-3.9+7.3*p,t,ry)
    amount=.16+.65*ease(p) if j==2 else .81+.19*ease(1.32*p)
    # Longitudinal schematic. Exaggerate the sag to show that the route
    # descends below the seabed. No depth value is inferred from the drawing.
    for side in (-1,1):
        def at(u):
            return (side*6.2*(1-u),.21+2.84*(1-u)**2,.08)
        for i in range(30):
            a,b=i/30,(i+1)/30
            if a>=amount:break
            s.rod(at(a),at(min(b,amount)),.26,SHADOW,1)
            if i%2==0:s.rod(at(a),at(min(b,amount)),.275,STONE,1)
            x,y,_=at(a)
            s.box((x,y,.36),(.2,.098,.06),GOLD,5)
        x,y,z=at(amount)
        if amount<.985:
            s.cyl((x,y,z),.39,.49,COPPER,3,rz(side*pi/2),24)
            s.cyl((x-.24*side,y,z),.31,.08,STEEL,3,rz(side*pi/2),24)
    if j==15:
        if amount>.994:
            _beads(s,(-2,.38,.42),(2,.38,.42),t*.36,12,'85ffd8',.14)
        camera(s,p,(0,.71,0),12.5-3.7*ease(p),.06,.1)
    else:
        camera(s,p,(0,2.4,.1),23.6,-.2,.15)


def _machine(s,t,j,p,camera,rx,rz,ease):
    # Longitudinal half-section of T1. X increases toward the cutting face.
    s.sky=(.074,.12,.16)
    s.box((0,.45,-2.29),(30,17,.36),'4f5153',1)
    if j==3:
        s.box((-3.54,0,0),(.5,18,19),ROCK,1)
        s.cyl((-1.17,0,0),1.46,4.19,TEAL,3,rz(pi/2),40)
        for k in range(6):
            s.cyl((-2.84+k*.62,0,0),1.505,.117,GOLD if k%3==0 else STEEL,3,rz(pi/2),40)
    for side in (-1,1):
        if j==3:continue
        s.box((0,side*3.57,-.26),(21,3.94,3.3),ROCK,1)
        s.box((0,side*1.64,-.39),(21,.15,3.23),STONE,1)
        for k in range(14):
            s.box(((k-7)*.82,side*(2.17+(k%3)*.4),1.403),
                  (.72,.058,.025),'a1937c',1,rz(.19))
    # Front-on view strips away the chalk to see the face. In section the
    # head contacts the edge of the unexcavated material.
    if j!=3:
        s.box((4.34,0,-.1),(5,3.14,3.1),STONE,1)
    if j==4:
        path=[(2.89,4.22,1.48),(2.38,3.12,1.48),(2.63,2.61,1.48),
              (2.02,1.95,1.48),(2.19,1.48,1.48),(1.49,.87,1.48)]
        for a,b in zip(path,path[1:]):
            s.rod(a,b,.073,NAVY,0)
            _beads(s,a,b,t*1.43,5,ICE,.092)
        _beads(s,path[-1],(.82,-.82,1.48),t*1.55,12,ICE,.109)
    for side in (-1,1):
        s.box((-.89,side*1.44,0),(4.54,.19,2.19),TEAL,3)
        s.box((-.89,side*1.47,1.14),(4.54,.12,.1),GOLD,3)
    # Broken face enters the sealed working chamber, ahead of the partition.
    for i in range(45):
        a=t*2.3+i*1.718
        x=.99+.31*sin(a*.63)
        s.shape('rock',(x,.9*cos(a),.64*sin(a)),(.28,.28,.29),STONE if i%2 else ROCK,1)
    for dx,r,h,c in [(1.58,1.51,.38,TEAL),(1.793,1.47,.073,NAVY),
                      (1.87,.343,.19,COPPER),(1.996,.16,.085,STEEL)]:
        s.cyl((dx,0,0),r,h,c,3,rz(pi/2),40)
    for i in range(8):
        a=t*1.8+tau*i/8
        s.box((1.874,.85*cos(a),.85*sin(a)),(.084,1.22,.171),COPPER,3,rx(a))
        for h in (.41,.68,.97,1.28):
            s.cyl((1.98,h*cos(a),h*sin(a)),.098,.076,STEEL,3,rx(a),12)
        s.box((1.891,1.395*cos(a+.29),1.395*sin(a+.29)),(.11,.14,.51),GOLD,3,rx(a+.29))
    if j>=5:
        y=2.71*(1-ease(p*1.42)) if j==5 else 0
        s.box((.48,y,0),(.22,2.8,2.59),COPPER,3)
        for k in range(-3,4):
            s.cyl((.48,y+k*.39,1.32),.065,.1,STEEL,3,rx(pi/2),6)
        for i in range(5):
            _beads(s,(1.37,.98-.31*i,1.054),(.641,.87-.31*i,1.054),t*.82,5,ICE,.081)
    if j>=6:
        # Section through the screw casing, with a continuous pitched helix.
        s.box((-.66,-.68,.76),(3.03,.63,.16),SHADOW,3)
        for side in (-1,1):
            s.box((-.66,-.68+side*.34,1.03),(3.03,.067,.56),TEAL,3)
        s.rod((-2.1,-.68,1.08),(.84,-.68,1.08),.061,STEEL)
        for i in range(92):
            h=i/92
            a=-t*4.9+h*6*tau
            s.box((.837-2.93*h,-.68+.16*cos(a),1.08+.16*sin(a)),
                  (.058,.298,.124),GOLD,3,rx(a))
        for i in range(9):
            v=(i/9+t*.133)%1
            s.shape('rock',(.808-v*2.87,-.66+.074*sin(48*v),1.31),(.143,.128,.104),STONE,1)
        for side in (-1,1):
            y=-.68+side*.34
            u=.5+.5*side*sin(3.4*t)
            s.rod((-2.76,-.68,1.09),(-2.16,y,1.09),.11,COPPER)
            s.rod((-2.19,y,1.09),(-2.1,-.68,1.09),.11,COPPER)
            s.box((-3.03,y,1.11),(1.5,.51,.3),TEAL,3)
            s.box((-3.03,y,1.28),(1.38,.356,.063),NAVY)
            s.box((-3.61+.54*u,y,1.344),(.2+1.08*u,.237,.08),STONE,1)
            s.rod((-2.21,y,1.39),(-3.52+1.08*u,y,1.39),.071,STEEL)
            s.box((-3.52+1.08*u,y,1.4),(.121,.361,.15),COPPER,3)
            if j==8 and u<.51:
                _beads(s,(-3.83,y,1.32),(-4.65,y-.44,1.35),t*.83,6,STONE,.124)
    targets={3:((1.77,0,0),8.92,1.17,.24),4:((1.76,1.34,.84),8.4,.1,.11),
             5:((.65,.04,.71),7.86,-.42,.17),6:((.29,-.02,1.13),6.72,.17,.19),
             7:((-.67,-.66,1.13),6.09,-.32,.19),8:((-3.07,-.67,1.28),5.52,.13,.13)}
    camera(s,p,*targets[j])


def _lining(s,t,j,p,camera,rx,rz,ease):
    # Frontal section, looking back along the bore. The closing arc is
    # animated as a single segment held by the telescoping erector.
    s.box((0,0,-4.3),(22,20,1.7),ROCK,1)
    s.cyl((0,0,-3.34),2.71,.34,SHADOW,0,rx(pi/2),40)
    for layer in range(4):
        for i in range(36):
            a=tau*(i+.5)/36
            r=2.35
            c=STONE if (i//6+layer)%2==0 else 'a59d89'
            y=0
            if layer==0 and (i>=33 or i<3):
                y=-1.71*(1-ease((p-.02)/.77)) if j==9 else 0
                c=WHITE
            s.box((-r*sin(a),r*cos(a)+y,-layer*.949),(.417,.345,.93),c,1,rz(a))
            if layer==0 and i%6==3:
                s.box((-r*sin(a-pi/36),r*cos(a-pi/36),.48),(.038,.312,.036),SHADOW,1,rz(a-pi/36))
        if layer:
            for side in (-1,1):
                s.rod((side*1.85,-.8,-layer*.96),(side*1.85,-.8,-layer*.96+.84),.044,GOLD,5)
    if j==9:
        lift=1.71*ease((p-.02)/.77)
        s.cyl((0,-1.4,.74),.46,.58,COPPER,3,rx(pi/2),24)
        s.rod((0,-1.21,.74),(0,-.19,.74),.19,TEAL)
        s.rod((0,-.28,.74),(0,.31+lift,.74),.109,STEEL)
        s.box((0,.31+lift,.43),(.93,.243,.87),GOLD,3)
        s.box((0,-1.9,.66),(1.45,.46,1.35),TEAL,3)
        camera(s,p,(0,.11,0),12.56,.29,.06)
    else:
        for i in range(6):
            a=tau*(i+.5)/6
            for side in (-1,1):
                angle=a+.061*side
                x,y=-2.31*sin(angle),2.31*cos(angle)
                z=.53+.84*(1-ease((p-.08)/.55))
                s.cyl((x,y,z-.22),.052,.46,STEEL,3,rx(pi/2),12)
                s.cyl((x,y,z),.101,.081,COPPER,3,rx(pi/2),6)
                s.box((x,y,z+.049),(.123,.021,.029),SHADOW,0,rz(7*ease(p/.68)))
        camera(s,p,(-1.15,1.91,.41),4.88+.73*ease(p),-.33,.115)


def _seal(s,t,j,p,camera,rx,rz,ease):
    # Radial section through the top of the lining. The lining stays fixed.
    # The sleeve, wire seals and grout nozzle advance together to the right.
    q=0 if j<13 else ease(p) if j==13 else 1+ease(p)
    edge=-2.25+q*1.38
    s.sky=(.07,.147,.223)
    s.box((0,.52,-1.31),(25,18,.25),NAVY)
    s.box((0,2.83,-.34),(22,3.41,2.41),ROCK,1)
    s.box((0,1.13,-.34),(22,.095,2.4),STONE,1)
    for k in range(-5,6):
        x=k*1.68
        s.box((x,-.632,-.1),(1.66,1.12,2.22),STONE,1)
        s.box((x,-1.21,-.1),(1.63,.093,2.14),WHITE,1)
        for dx in (-.52,.52):
            s.cyl((x+dx,-.73,1.04),.128,.077,SHADOW,3,rx(pi/2),6)
            s.cyl((x+dx,-.73,1.089),.083,.034,STEEL,3,rx(pi/2),6)
    s.box((edge+4.5,.878,-.15),(9,.407,2.21),TEAL,3)
    s.box((edge+4.5,1.042,.971),(9,.1,.076),GOLD,3)
    for n in range(12):
        x=edge+.36+n*.59
        s.cyl((x,.865,.984),.069,.058,STEEL,3,rx(pi/2),6)
    # Cut away the grease in the frontmost plane to reveal the four rows.
    if j>=12:
        for k in range(4):
            x=edge+.43+k*.559
            u=ease(4.9*p-.93*k) if j==12 else 1
            s.box((x,.67,.29),(.34,.11,1.25),COPPER,3)
            if u<=.015:continue
            s.box((x-.09,.273,.22),(.56,.69*u,.92),GOLD,1)
            for i in range(11):
                v=i/10
                s.rod((x+.23*(v-.5),.64,.962),
                      (x-.264*u+.361*(v-.5),.64-.699*u,.95+.043*sin(i)),.021,
                      WHITE if i%3 else GOLD,3,6)
    if j in (11,12,13):
        for k in range(3):
            a=(edge-2.63,.034+k*.186,.86)
            b=(edge+(.043 if j>11 else 3.5),a[1],.86)
            _beads(s,a,b,.65*t,9,ICE,.089)
    if j==14:
        # A pump line discharges at the trailing edge. Grout fills the space
        # exposed by the moving shield, always outside the finished ring.
        end=edge-.035
        s.rod((edge+4.32,1.06,1.09),(edge-.15,1.06,1.09),.082,COPPER)
        s.rod((edge-.15,1.06,1.09),(edge-.15,.71,1.09),.085,COPPER)
        _beads(s,(edge+3.51,1.06,1.18),(edge-.15,1.06,1.18),t*.84,13,WHITE,.098)
        h=.27+.865*ease(p*1.72)
        s.box(((end-8)/2,.5*h-.036,-.15),(8+end,h,2.1),'c5c9c1',1)
        for n in range(9):
            a=(t*1.92+n/9)%1
            s.shape('rock',(edge-.15-.22*a,.76-.59*a,1.04),(.177,.148,.14),WHITE,1)
    target=(edge+(1.21 if j!=14 else -.45),.42,.61)
    camera(s,p,target,{11:10.6,12:7.45,13:7.96,14:8.52}[j],-.19 if j%2 else .31,.17)


def crossing(s,t,j,p):
    # Keep registration free of GPU imports for the planning and voice jobs.
    from studio import rx,ry,rz,ease
    from landmarks import camera
    s.sky=(.36,.69,.87)
    s.sun=(.37,.69,.92)
    s.fog=.62
    s.extent=14
    if j in (0,1,16,17,18):
        _tubes(s,t,j,p,camera,rx,ry,rz,ease)
    elif j in (2,15):
        _profile(s,t,j,p,camera,ry,rz,ease)
    elif 3<=j<=8:
        _machine(s,t,j,p,camera,rx,rz,ease)
    elif j in (9,10):
        _lining(s,t,j,p,camera,rx,rz,ease)
    elif 11<=j<=14:
        _seal(s,t,j,p,camera,rx,rz,ease)
    else:
        raise ValueError('Unexpected Channel Tunnel shot')
