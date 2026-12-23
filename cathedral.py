"""Notre-Dame in section. X runs across the aisle, Y is up, Z faces the viewer."""
from math import atan2, cos, hypot, pi, sin, sqrt


def register_cathedral(register, SETUPS):
    name = 'Notre-Dame de Paris'
    SETUPS[name] = ['tall piers', 'stack courses of cut limestone',
                    'carry the weight down to the ground']
    register(name, 'Build', 'buttress',
        'Why Notre-Dame Spits Rain From Stone Mouths',
        'Follow a stream back from a gargoyle to the flying buttress of Notre-Dame in Paris. '
        'A cutaway shows why the same stones can protect a wall in two ways.',
        ['https://www.notredamedeparis.fr/en/understand/architecture/exterior-architecture/',
         'https://www.notredamedeparis.fr/en/understand/architecture/plans/'],
        'stack fit trace lower raise reveal fit trace flow flow',
        'pushes outward',
        [['fit curved ribs', 'the vault pushes outward'],
         ['fit stones into an arch', 'carries the sideways push']],
        """
NOTRE-DAME|Why does this stone monster spit rain off Notre-Dame?
THE GUTTER|Follow the water back up that arch.
TWO JOBS|Those same stones are holding the wall upright.
THE PIERS|Start with two rows of tall piers. Stack courses of cut limestone so the piers carry the weight down to the ground.
THE VAULT|Fit curved ribs between the piers. Fill the spaces with stone to form a vaulted ceiling.
SIDEWAYS|Its weight presses down. But where the ribs meet the wall, the vault pushes outward, too.
THE AISLE|Put a solid brace against that wall and you block the aisle below.
THE OUTER PIER|Move the support outside, beyond the aisle roof. Build it wide at the base.
THE GAP|Now it can't even touch the wall. How do you brace it from out here?
THE ARCH|Fit stones into an arch over the roof. Seat one end against the wall and the other on the outer pier.
FLYING BUTTRESS|Each stone presses against its neighbor. This flying buttress carries the sideways push across to the pier.
RAIN IN PARIS|Then it rains. Water running down the wall would wear away the limestone.
THE CHANNEL|Slope a gutter along the arch. It guides the water straight into a gargoyle's mouth.
CLEAR OF THE WALL|The stream shoots past the stonework and lands on the pavement.
ONE ARCH|One arch braces the wall and carries the rain away.
""")


# One section through three bays. The camera always looks toward the same side
# of the section so that the direction of thrust stays readable across cuts.
LIME = ('e8cda5', 'f2dfc1', 'd7b68d', 'ecd3ab', 'dec19c')
PALE, SHADE, LEAD = 'fff0cf', 'a38263', '304961'
WATER, GLINT, LOAD = '159ee1', 'acfcff', 'ff6827'
PIER, SPRING, TOE, OUTER = 1.68, 6.36, 5.36, 5.68
BAYS = (0., -2.32, -4.64)


def _ease(x):
    u = min(1., max(0., x))
    return u*u*(3-2*u)


def _tilt(angle):
    c, v = cos(angle), sin(angle)
    return (c, -v, 0, v, c, 0, 0, 0, 1)


def _strip(s, a, b, z, height, width, color, mat=1):
    x, y = a
    dx, dy = b[0]-x, b[1]-y
    s.box((x+dx*.5, y+dy*.5, z), (hypot(dx, dy), height, width),
          color, mat, _tilt(atan2(dy, dx)))


def _shot(s, target, distance, yaw, elevation):
    x,y,z = target
    s.camera((x+sin(yaw)*distance, y+elevation*distance, z+cos(yaw)*distance), target, 48)


def _walk(s, t, x, z, paused=False):
    """A cloaked pedestrian, about one twentieth of the vault height."""
    step = 0 if paused else .055*sin(7*t)
    y = .01 + abs(step)*.15
    for side in (-1,1):
        off = side*step
        s.rod((x,y+.19,z+.033*side),(x+off,y+.025,z+.033*side),.022,'422f27',1)
        s.box((x+off+.015,y+.022,z+.033*side),(.075,.036,.044),'302421',1)
        s.rod((x,y+.34,z+.075*side),(x-off,y+.195,z+.075*side),.023,'a23524',1)
    s.shape('taper',(x,y+.24,z),(.17,.24,.16),'ba3922',1)
    s.shape('sphere',(x,y+.402,z),(.106,.125,.108),'d59c71',1)
    s.cyl((x,y+.45,z),.065,.038,'522c24',1,N=10)


def _piers(s, z, amount):
    for sign in (-1,1):
        x = sign*PIER
        s.box((x,.09,z),(.88,.18,.86),SHADE,1)
        s.cyl((x,.24,z),.397,.17,PALE,1,N=12)
        for k in range(18):
            seat = _ease(amount*19-k)
            if seat <= 0:
                break
            y = .325+(k+.5)*.326+.57*(1-seat)
            s.cyl((x,y,z),.255,.322,LIME[k%5],1,N=12)
        for i in (-1,1):
            h = 5.82*amount
            if h>.01:
                s.cyl((x+.16*i,.32+h*.5,z+.175),.069,h,PALE,1,N=8)
        for y,r in ((2.67,.316),(4.02,.329),(6.19,.355),(6.31,.407)):
            if .32+6.04*amount >= y:
                s.cyl((x,y,z),r,.125,PALE,1,N=12)


def _vault(s, z, amount):
    # Build both slopes up to the crown, then fill the web between ribs.
    for sign in (-1,1):
        def point(u):
            return sign*PIER*(1-u), SPRING+2.28*(.28*u+.72*sqrt(u))
        for k in range(11):
            u = _ease(amount*18-k)
            if not u:
                break
            a, b = point(k/11), point((k+1)/11)
            rise = .53*(1-u)
            _strip(s,(a[0],a[1]+rise),(b[0],b[1]+rise),z,.244,.35,LIME[(k+1)%5])
            if z != BAYS[-1] and amount*18>11+k*.52:
                _strip(s,a,b,z-1.16,.135,2.32,'d0af87')
        # The head of the flyer must bear against masonry above the capital,
        # not the glass beside it or an empty point above the column.
        bearing = _ease(amount*3)
        if bearing:
            x = sign*PIER
            s.box((x,SPRING+.355*bearing,z),(.42,.71*bearing,.48),LIME[0],1)
            s.box((x,SPRING+.71*bearing,z),(.48,.106,.554),PALE,1)
        if z == BAYS[-1]:
            continue
        # Dark leadwork, two lancets and a small circular light in each bay.
        x,mid = sign*PIER, z-1.16
        h = 3.17*_ease(amount*2.8)
        s.box((x,3.88+h*.5,mid),(.18,h,2.31),LIME[1],1)
        if h>3.13:
            s.box((x,6.92,mid),(.31,.125,2.31),SHADE,1)
            s.box((x,7.06,mid),(.38,.141,2.31),PALE,1)
        if h>2.15:
            for a in (-1,1):
                for pane in (-1,1):
                    s.box((x+.101*a,4.91,mid+.398*pane),(.044,1.57,.69),'1d5497',4)
                    s.box((x+.131*a,4.91,mid+.398*pane),(.046,1.57,.047),SHADE,1)
                    for k in range(3):
                        s.box((x+.135*a,4.5+.4*k,mid+.398*pane),(.045,.038,.7),LEAD,3)
                for k in range(8):
                    angle = pi*k/4
                    s.shape('sphere',(x+.106*a,5.99+.174*sin(angle),mid+.174*cos(angle)),
                            (.083,.17,.17),'a93e32' if k%2 else '30659e',4)


def _aisle(s,z,amount):
    x = 4.61
    h = 3.23*amount
    s.cyl((x,h/2,z),.154,h,LIME[2],1,N=12)
    if z != BAYS[-1]:
        _strip(s,(PIER,3.94),(x+.21,3.23),z-1.16,.15,2.32,LEAD,3)
        for k in range(5):
            _strip(s,(PIER,4.03),(x+.21,3.32),z-.464*k,.035,.044,'96b4c4',3)
        s.box((x,3.12,z-1.16),(.33,.23,2.32),LIME[3],1)


def _outside(s,z,amount):
    for k in range(14):
        seat = _ease(15*amount-k)
        if not seat:
            break
        w = 1.25-.145*(k//4)
        y = (k+.5)*.335+.62*(1-seat)
        s.box((OUTER,y,z),(w,.332,w*.91),LIME[(k+3)%5],1)
        if k in (0,3,7,11,13):
            s.box((OUTER,y+.121,z),(w+.11,.095,w),PALE,1)


def _back(u):
    return 1.79+(TOE-1.79)*u, 7.04-1.93*u


def _belly(u):
    return SPRING+.19-.88*u-1.34*u*u


def _arch(s,z,amount):
    # Sloping back above a curved soffit. Sheared courses keep their top
    # faces flush with the gutter, without rotating gaps into the joints.
    for k in range(19):
        seat = _ease(21*amount-min(k,18-k)*2)
        if not seat:
            continue
        u = (k+.5)/19
        x,top = _back(u)
        h = top-_belly(u)
        slope = -1.93/(TOE-1.79)
        s.box((x,top-h*.5+.88*(1-seat),z),((TOE-1.79)/19-.003,h,.44),
              LIME[k%5],1,(1,0,0,slope,1,0,0,0,1))
        a,b = k/19,(k+1)/19
        if seat==1:
            _strip(s,(_back(a)[0],_belly(a)),(_back(b)[0],_belly(b)),z,.105,.493,PALE)
    if amount>=.99:
        _strip(s,(TOE-.06,4.87),(6.16,4.78),z,.455,.46,LIME[1])


def _beast(s,z):
    """A carved projecting spout. The dark gap between the jaws is the outlet."""
    s.box((6.197,4.84,z),(.88,.266,.35),LIME[2],1,_tilt(-.095))
    s.shape('rock',(6.455,5.022,z),(.597,.46,.51),LIME[2],1)
    for sign in (-1,1):
        side = z+sign*.182
        s.shape('cone',(6.31,5.312,side),(.153,.381,.135),LIME[3],1,_tilt(.44))
        s.rod((6.38,5.177,side),(6.667,5.122,side),.051,PALE,1)
        s.shape('sphere',(6.551,5.076,z+sign*.225),(.103,.09,.049),'291e19',1)
        s.shape('sphere',(6.577,5.087,z+sign*.244),(.03,.03,.026),PALE,1)
        s.shape('cone',(6.805,4.941,z+sign*.121),(.057,.112,.057),PALE,1,_tilt(pi))
        s.rod((6.06,4.56,z+sign*.21),(6.45,4.815,side),.066,LIME[3],1)
    s.box((6.677,5.033,z),(.51,.135,.337),LIME[3],1,_tilt(-.058))
    s.box((6.637,4.756,z),(.498,.104,.316),LIME[1],1,_tilt(-.09))
    s.box((6.7,4.883,z),(.12,.166,.26),'2b2421',1)


def _gutter(s,z,amount):
    x,y = _back(amount)
    for side in (-1,1):
        _strip(s,(1.79,7.08),(x,y+.04),z+side*.185,.103,.086,PALE)
        if amount>.96:
            _strip(s,(TOE,5.15),(6.32,5.045),z+side*.185,.103,.086,PALE)
    if amount>.94:
        _beast(s,z)


def _push(s, pos, angle, size=1.):
    x,y,z = pos
    dx,dy = cos(angle)*size,sin(angle)*size
    for sign in (-1,1):
        s.rod((x-.132*dx+.106*dy*sign,y-.132*dy-.106*dx*sign,z),
              (x,y,z),.039*size,LOAD,5)


def _thrust(s,t,j,p):
    # Orange depicts compression through the front section. Water remains
    # visibly separate on the sloping top of the masonry.
    if j in (5,6,8):
        for k in range(4):
            u = (t*.59+k/4)%1
            _push(s,(PIER,6.28-1.55*u,.44),-pi/2,1.23)
            if j!=5 or p>.44:
                _push(s,(PIER+.27+1.21*u,6.49,.44),0,1.17)
        return
    for k in range(9):
        u = (t*.36+k/9)%1
        if j==10 and u>p*2.6:
            continue
        x,top = _back(u)
        _push(s,(x,(top+_belly(u))/2,.287),atan2(-1.405-1.34*u,TOE-1.79),.89)
    if j!=10 or p>.39:
        for k in range(8):
            u = (t*.36+k/8)%1
            if j==10 and u>(p-.39)*2:
                continue
            _push(s,(OUTER,4.57-4.27*u,.671),-pi/2,1.02)


def _rain(s,t):
    for k in range(42):
        x,z = 1.67+(k*2.461)%5.57, .21-(k*.716)%4.63
        y = 4.14+((k*.732-4.8*t)%5.36)
        s.rod((x,y,z),(x-.026,y+.176,z),.009,'a7efff',5,N=5)


def _stream(s,t,amount):
    if amount<=0:
        return
    u = min(1,amount)
    x,y = _back(u)
    _strip(s,(1.79,7.099),(x,y+.059),0,.064,.246,WATER,2)
    if u>=1:
        _strip(s,(TOE,5.169),(6.365,5.044),0,.07,.236,WATER,2)
    for k in range(15):
        q = (t*.61+k/15)%1
        if q>u:
            continue
        x,y = _back(q)
        s.shape('sphere',(x,y+.096,.079*sin(k*2.4)),(.128,.047,.047),GLINT,5,_tilt(-.49))
    if amount<=1:
        return

    def jet(q):
        return 6.755+1.48*q,4.873-.154*q-4.66*q*q,0.
    tip = min(1,(amount-1)*3)
    for k in range(24):
        a,b = k/24,(k+1)/24
        if a>=tip:
            break
        s.rod(jet(a),jet(min(b,tip)),.061-.025*a,WATER,2,N=8)
        q = (k/24+t*1.27)%1
        if q<tip:
            x,y,z = jet(q)
            s.shape('sphere',(x,y,z+.042*sin(k*3.8)),(.052,.056+.064*q,.055),GLINT,5)
    if tip>=1:
        s.cyl((8.235,.018,0),.413,.029,'347c9e',2,N=24)
        for k in range(15):
            q = (k/15+t*2)%1
            s.shape('sphere',(8.235+q*.46*cos(k*2.4),.04+.84*q*(1-q),q*.46*sin(k*2.4)),
                    (.04,.057,.04),GLINT,5)


def buttress(s,t,j,p):
    """The opening previews the completed model. Beat three resets to bare piers."""
    u = _ease(p)
    full = j<3 or j>=13
    s.lightcenter=(3.5,4.,-1.)
    s.extent=11
    s.sun=(.49,.83,.72)
    s.sky=(.118,.294,.45) if full or j>=11 else (.22,.525,.751)
    s.box((0,-.204,0),(120,.4,100),'515b65',1)
    for k in range(13):
        s.box((3.,-.074,2.3-.691*k),(16,.151,.674),'aa947f' if k%2 else 'bba68e',1)
    # The cut face is kept unobstructed. From the outside, the repeated bays
    # give the camera parallax and make the sloping channel stand out in relief.
    for z in BAYS:
        _piers(s,z,_ease(p*1.21) if j==3 else 1)
        if j!=3:
            _vault(s,z,_ease(p*1.15) if j==4 else 1)
        if full or j>=6:
            _aisle(s,z,1)
        if full or j>=7:
            _outside(s,z,_ease((p-.25)*1.44) if j==7 else 1)
        if full or j>=9:
            _arch(s,z,_ease(p*1.23) if j==9 else 1)
        if full or j>=12:
            _gutter(s,z,_ease(p*1.91) if j==12 else 1)

    if j in (6,7):
        # A temporary solid brace occupies the walkable floor. Pull it out
        # before building the real foundation beyond the aisle roof.
        q = _ease(p*2.45) if j==6 else 1-_ease(p*3.8)
        if q>.002:
            x = 2.79+(1-q)*2.86 if j==7 else 2.79
            s.shape('taper',(x,3.22*q,.19),(1.92,6.44*q,.72),'c36c42',1)
        _walk(s,t,1.84+.184*min(1,p*2) if j==6 else 2.03+1.96*_ease((p-.19)*1.34),
              .565,j==6 and p>.5)
    else:
        _walk(s,t,.95*sin(t*.67),.52)
        _walk(s,t,3.09+.83*sin(t*.68),.39)
    if j in (2,5,6,8,10,14):
        _thrust(s,t,j,p)
    if full or j>=11:
        _rain(s,t)
    if j==11:
        for k in range(12):
            q = (t*.9+k/12)%1
            s.shape('sphere',(1.885,6.83-2.69*q,-.44-(k*.43)%1.28),
                    (.067,.236,.077),'6ecfff',5)
    if full or j==12:
        _stream(s,t,1.4 if full else max(0,1.9*(p-.23)))

    # Preserve room above and below the action for the native portrait overlay.
    if j==0:
        _shot(s,(6.68,4.92,.03),3.26+.78*u,1.04-.59*u,.22-.16*u)
    elif j in (1,12):
        q = 1-u if j==1 else _ease((p-.19)*1.33)
        x,y = _back(q)
        _shot(s,(x+.81*q,y-.27,0),5.94-.93*q,.29+.31*q,.67)
    elif j==2:
        _shot(s,(3.62,5.52,0),11.62-.93*u,.44-.22*u,.22)
    elif j==3:
        _shot(s,(0,1.09+2.24*u,0),9.17+2.11*u,.42-.21*u,.32-.19*u)
    elif j==4:
        _shot(s,(0,6.51+.41*u,0),10.43-.72*u,-.22+.29*u,.16)
    elif j==5:
        _shot(s,(1.56+.27*u,6.18,0),7.53-.71*u,.24+.13*u,.18)
    elif j in (6,7):
        _shot(s,(3.29+.36*u,2.19,0),13.27-.34*u,.11+.13*u,.12)
    elif j==8:
        _shot(s,(3.69,5.03,0),11.06-.74*u,.19+.24*u,.36)
    elif j==9:
        _shot(s,(3.66,5.62,0),10.7-.84*u,.12+.13*u,.17)
    elif j==10:
        _shot(s,(3.61+1.41*u,5.61-2.06*u,0),10.9-.7*u,.23+.19*u,.17)
    elif j==11:
        _shot(s,(1.80,6.11-1.10*u,-1.16),3.93+.31*u,1.47+.20*u,.16)
    elif j==13:
        _shot(s,(7.28+.37*u,4.62-3.5*u,0),5.12+1.53*u,.34+.21*u,.12+.29*u)
    else:
        _shot(s,(4.89,4.42,0),14.9+2.08*u,.27+.18*u,.23)
