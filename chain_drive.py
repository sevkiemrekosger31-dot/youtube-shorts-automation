"""A chain drive in section. Pitch circles and moving links share one clock."""
from math import acos, cos, sin, pi, tau, sqrt
from functools import lru_cache


def register_cycle(register, setups):
    setups['Safety bicycle'] = ['rear wheel', 'fit its axle into the frame',
                                 'bearings let the hub turn']
    register('Safety bicycle', 'Origins', 'bicycle',
        'How a Chain Made the Giant Front Wheel Disappear',
        'Track one link from the pedals to the rear hub. The gearing in this working model illustrates a two-to-one ratio, not the exact tooth counts of an original Rover.',
        ['https://collection.sciencemuseumgroup.org.uk/objects/co8421051/penny-farthing-bicycle',
         'https://collection.sciencemuseumgroup.org.uk/objects/co25833/rover-safety-bicycle-1885',
         'https://annex.exploratorium.edu/cycling/gears1.html',
         'https://sciencebehindthesport.wvu.edu/cycling/drivetrain'],
        'reveal fit fit slide fit trace spin reveal spin spin trace',
        'a longer fall',
        [['fit its axle into the frame', 'bearings let the hub turn'],
         ['pull the chain forward', 'links turn the small sprocket']],
        """
ONE TURN|Why did bicycles once need a front wheel this big?
DIRECT DRIVE|One pedal turn gave you one wheel turn.
HIGH SEAT|Bigger wheels meant more distance, and a longer fall.
THE ROVER|In eighteen eighty-five, John Kemp Starley’s Rover showed another way. Look at the back of the bike.
REAR AXLE|Take a much smaller rear wheel. Fit its axle into the frame. Inside, bearings let the hub turn around that axle.
THE SPROCKET|Mount a small toothed wheel on the hub. That’s the rear sprocket.
THE CRANK|Move the pedals away from the front wheel. Slide a crank spindle through bearings low in the frame.
THE CHAINRING|Fit a larger ring of teeth to the crank. Line it up with the rear sprocket.
THE LINKS|Loop a chain around both. See how each tooth fits into a gap between the rollers?
POWER STROKE|Turn the pedals. The teeth pull the chain forward along the top. At the back, the links turn the small sprocket.
COUNT THE TEETH|But how far does it turn? In this model, the front ring has twenty-four teeth. The back has twelve.
ONE TURN|Watch the gold mark on the back. Half a turn of the crank moves twelve links past it.
TWO TURNS|That’s one whole turn at the back. Complete the pedal revolution and the mark comes around again.
THE HUB|The hub carries that rotation straight to the spokes and the rim.
ON THE ROAD|One turn of the pedals now spins the rear wheel twice.
BACK ON THE GROUND|The chain gave you distance without putting you way up in the air.
""")


# Facing right, the upper span moves toward the chainring. The two arcs
# meet the straight spans at their common external tangents.
REAR, FRONT, Y = -2.1, 0.0, 1.55
D = FRONT - REAR
N = 44


def path_length(r):
    a = acos(-r / D)
    length = sqrt(D*D-r*r)
    return a, length, 2*length + 4*r*a + r*(tau-2*a)


def radii():
    lo, hi = .17, .48
    for _ in range(52):
        r = (lo+hi)/2
        if path_length(r)[2] > N*tau*r/12:
            lo = r
        else:
            hi = r
    return r, 2*r


R, BIG = radii()
A, L, LOOP = path_length(R)
PITCH = LOOP/N


def route(d):
    d %= LOOP
    if d < L:
        return REAR+R*cos(A)+d*sin(A), Y+R*sin(A)-d*cos(A)
    d -= L
    if d < 2*BIG*A:
        a = A-d/BIG
        return FRONT+BIG*cos(a), Y+BIG*sin(a)
    d -= 2*BIG*A
    if d < L:
        return FRONT+BIG*cos(A)-d*sin(A), Y-BIG*sin(A)-d*cos(A)
    a = -A-(d-L)/R
    return REAR+R*cos(a), Y+R*sin(a)


@lru_cache(maxsize=16)
def circle(n):
    return tuple((cos(tau*i/n), sin(tau*i/n)) for i in range(n))


def bicycle(s,t,j,p):
    from studio import rx, rz, ease, sat
    from landmarks import camera
    from workshop import environment, gold, steel, white, iron
    environment(s,'bench')
    navy, red, mint, tire = '133a52', 'e43d23', '25c5b9', '161a20'
    side = rx(pi/2)

    def ring(x,y,z,r,thick,color,n=48,material=3):
        for i,(a,b) in enumerate(circle(n)):
            s.box((x+r*a,y+r*b,z),(thick,2.02*r*sin(pi/n),thick),color,material,rz(tau*i/n))

    def wheel(x,y,r,angle,accent=False):
        ring(x,y,0,r-.065,.138,tire,56,0)
        ring(x,y,0,r-.15,.064,steel)
        s.cyl((x,y,0),.143,.41,steel,3,side)
        for k in range(24):
            a = angle+tau*k/24
            s.rod((x,y,.12*(-1)**k),(x+(r-.17)*cos(a),y+(r-.17)*sin(a),0),
                  .027 if accent and not k else .012, gold if accent and not k else steel)
        if accent:
            s.cyl((x+(r-.15)*cos(angle),y+(r-.15)*sin(angle),.045),.083,.094,gold,5,side)

    def crank(x,y,angle,length,z):
        for k in (-1,1):
            ex,ey=x+k*length*cos(angle),y+k*length*sin(angle)
            s.rod((x,y,z*k),(ex,ey,z*k),.062,steel)
            s.rod((ex,ey,z*k),(ex,ey,(z+.24)*k),.042,iron)
            s.box((ex,ey,(z+.19)*k),(.34,.116,.27),red,3)

    def handlebars(x,y):
        s.rod((x,y,0),(x,y+.45,0),.06,steel)
        s.rod((x,y+.45,-.78),(x,y+.45,.78),.056,steel)
        for k in (1,-1):
            s.rod((x,y+.45,.78*k),(x-.45,y+.39,.82*k),.081,'914820',1)

    if j <= 2:
        a = -t*1.75
        wheel(.78,2.35,2.35,a,True)
        wheel(-2.18,.62,.62,a*2.35/.62)
        for k in (-1,1):
            s.rod((.78,2.35,.17*k),(.49,4.86,.12*k),.072,red)
        crank(.78,2.35,a,.72,.31)
        for i in range(20):
            def spine(f):
                return .49-2.67*sin(pi*f/2), .62+4.24*cos(pi*f/2),0
            s.rod(spine(i/20),spine((i+1)/20),.072,red)
        s.box((-.14,4.98,0),(.81,.155,.5),'874020',1)
        handlebars(.49,4.86)
        if j==1:
            camera(s,p,(.78,2.35,.13),5.2,.28,.10)
        else:
            camera(s,p,(.05,2.14,0),14.9,-.33 if j==0 else .23,.14)
        return

    # In shots 11 and 12 the two half-turns align exactly with the words.
    angle = -t*1.48
    if 4<=j<=8: angle=0.
    if j==10: angle=0.
    if j in (11,12): angle=-pi*(j-11+ease(p))
    rear_angle=angle*2
    front=2.35
    full = j==3 or j>=13
    if j!=4:
        wheel(front,Y,Y,rear_angle)
    wheel(REAR,Y,Y,rear_angle,True)
    for sign in (-1,1):
        z=sign*.185
        for start,end in [((REAR,Y,z),(0,Y,0)), ((REAR,Y,z),(-.48,3.36,0)),
                          ((front,Y,z),(1.82,3.21,z*.45))]:
            s.rod(start,end,.062,mint)
    for start,end in [((0,Y,0),(-.56,3.78,0)),((-.48,3.36,0),(1.82,3.36,0)),
                      ((0,Y,0),(1.88,3.04,0)),((1.88,3.04,0),(1.76,3.87,0))]:
        s.rod(start,end,.083,mint)
    s.box((-.63,3.82,0),(.82,.16,.51),'a5562b',1)
    handlebars(1.76,3.87)
    axle = 1.25*(1-ease(p)) if j==4 else 0
    s.cyl((REAR,Y,axle),.062,.76,gold,3,side)
    if j==4:
        ring(REAR,Y,.227,.118,.036,iron,28)
        for a,b in circle(8):
            s.shape('sphere',(REAR+.088*a,Y+.088*b,.245),(.045,)*3,steel,3)
    if full or j>=6:
        s.cyl((0,Y,0),.153,.49,iron,3,side)
        s.cyl((0,Y,1.25*(1-ease(p)) if j==6 else 0),.083,1.03,steel,3,side)
    z=.353
    for x,r,n,step,phase in [(REAR,R,12,5,A+rear_angle),(FRONT,BIG,24,7,A+L/BIG+angle)]:
        if not full and j<step: continue
        depth = z+1.3*(1-ease(p)) if j==step else z
        ring(x,Y,depth,r-.071,.087,'b3622d' if n==12 else gold,n*2)
        for k in range(n):
            a=phase+(k+.5)*tau/n
            s.box((x+(r-.025)*cos(a),Y+(r-.025)*sin(a),depth),(.103,.051,.051),
                  gold if n==24 else 'bd632b',3,rz(a))
            if k%4==0:
                s.rod((x,Y,depth),(x+(r-.074)*cos(a),Y+(r-.074)*sin(a),depth),.034,steel)
        s.cyl((x,Y,depth),.094,.12,iron,3,side)
        if n==12:
            s.cyl((x+.147*cos(rear_angle),Y+.147*sin(rear_angle),depth+.084),.057,.044,gold,5,side)
    if full or j>=8:
        for k in range(N):
            if j==8 and k>=N*sat(1.12*p):break
            x,y=route(k*PITCH-angle*BIG)
            u,v=route((k+1)*PITCH-angle*BIG)
            for side_z in (-.053,.053):
                s.rod((x,y,z+side_z),(u,v,z+side_z),.026,
                      red if k==0 else '99aab9' if k%2 else '3a505d')
            s.cyl((x,y,z),.039,.159,red if k==0 else steel,3,side,10)
    if full or j>=7:
        crank(0,Y,angle,.93,.505)
    # Follow the complete bike in the final shot. Ground travels left under it.
    if j in (14,15):
        for n in range(-10,11):
            s.box((n*2-(-rear_angle*Y)%2,.005,.07),(.92,.022,.48),'9baab3',1)
    views={4:((REAR,Y,.45),2.6,.61),5:((REAR,Y,.36),3.36,-.32),
           6:((0,Y,.3),4.7,.92),7:((-.92,Y,.38),8.32,-.64),
           8:((-1.04,Y,.36),8.65,.12),9:((-1.08,1.77,.33),7.47,.25),
           10:((-.89,Y,.31),7.99,.06),11:((REAR,Y,.37),3.76,.23),
           12:((-.91,Y,.11),8.1,-.05),13:((REAR,Y,0),7.8,-.39)}
    target,dist,az=views.get(j,((.09,2.45,0),18.8,.26 if j!=15 else -.42))
    camera(s,p,target,dist,az,.14 if j!=7 else .48)
