"""Directed 3D inserts for each of the ten spoken process steps, on the speech clock."""
from math import pi, sin, cos, sqrt
from studio import rx, ry, rz, mul, ease, sat, blend
from workshop import environment, steel, gold, iron, white
from landmarks import camera

brick, stone, red, blue, wood, ink = 'b25a2c','e0bd86','e64923','2fbaff','a65624','14293c'
tau = 2*pi


def dot(s, pos, size=.09, color=blue):
    s.shape('sphere',pos,(size,)*3,color,5)


def path(s,a,b,t,n=8,size=.1,color=blue):
    for k in range(n):
        dot(s,blend(a,b,(t+k/n)%1),size,color)


def progress(j,p,start):
    return 1 if j<3 or j>start else ease(p) if j==start else 0


def foil(s,t,j,p):
    environment(s,'bench')
    full=j<3 or j>=13
    s.box((0,.34,0),(8,.6,3.8),wood,1)
    for x in (-2.7,2.7):
        s.box((x,1.45,0),(.37,1.88,1.38),gold,3)
        s.cyl((x,2.4,0),.51,.38,gold,3,rz(pi/2))
    a=2.3*t if full or j>=5 else 0
    x=-.29*sin(.7*t) if j>=5 or full else 0
    s.rod((-3.45,2.4,0),(3.52,2.4,0),.16,steel)
    end=(3.52,2.4+cos(a),sin(a))
    s.rod((3.52,2.4,0),end,.12,gold)
    s.rod(end,(4.18,end[1],end[2]),.14,wood)
    s.cyl((x,2.4,0),1.26,4.05,'785136',3,rz(pi/2),32)
    for n in range(39):
        dx=x+(n-19)*.102
        s.cyl((dx,2.4,0),1.31,.096,steel if n<39*progress(j,p,4) else gold,3,rz(pi/2),32)
    if full or j>=6:
        wobble=.04*sin(46*t) if full or j in (8,9,11,12) else 0
        y=4.34+wobble+1.3*(1-progress(j,p,6))
        s.cyl((0,y,0),.64,.1,'fff2c0',1,N=32)
        for k in range(10):s.cyl((0,y+.13*k+.09,0),.39+.009*k*k,.14,gold,3,N=32)
        if j!=6:s.rod((0,3.72+wobble,0),(0,y,0),.05,red if j in (10,11,12) else iron)
        s.rod((0,y,-.6),(0,y,-1.66),.1,gold)
        s.rod((0,y,-1.66),(0,.63,-1.66),.115,iron)
        if j in (8,12,14):
            for n in range(4):
                q=(n*.25+t)%1
                yy=5.65+q*1.6
                for u in range(24):
                    dot(s,((.45+q)*sin(u*tau/24),yy,(.45+q)*cos(u*tau/24)),.064)
    if full or j>=9:
        for n in range(39):
            if j==9 and n>39*p:break
            ang=(n-19)*.076+.025*sin(4*n)
            dot(s,(x+.042*(n-19),2.4+1.309*cos(ang),1.309*sin(ang)),.074,'522a10')
    if j in (1,4,6,7,8,9,10,11,12,14):
        if j in (7,9,11,14):camera(s,p,(0,3.77,.12),3.21,.22 if j in (9,14) else -.54,.22)
        else:camera(s,p,(0,3.85,.11),6 if j not in (8,12) else 9,.39,.39)
    else:camera(s,p,(0,2.77,0),18.3,.49,.31)


def twins(s,t,j,p):
    environment(s,'land')
    full=j<3 or j>=13
    h=progress(j,p,4)*6.2+progress(j,p,5)*5.7
    q=progress(j,p,7)
    sw=.19*sin(t*2.3) if full or j>=11 else 0
    for sign in (-1,1):
        x=sign*(2.45+sw)
        s.box((x,.16,0),(2.69,.38,2.69),stone,1)
        for level in range(44):
            y=.36+level*.27
            if y>h+.35:break
            r=1.17-.12*(level//12)-.034*max(level-35,0)
            for shift in (0,pi/4):
                s.box((x,y,0),(r*1.65,.245,r*1.65),'275776',4,ry(shift))
                s.box((x,y+.12,0),(r*1.7,.06,r*1.7),steel,3,ry(shift))
        if h>11.8:
            s.shape('cone',(x,12.53,0),(1.29,.88,1.29),steel,3)
            s.cyl((x,13.43,0),.051,1.18,steel)
        if full or j>=9:
            foot=(x-sign*.83,4.17,.29)
            apex=(0,5.79,.29)
            s.rod(foot,blend(foot,apex,progress(j,p,9)),.095,white)
            s.cyl(foot,.175,.38,gold,3,rx(pi/2))
            if j in (10,11,12,14):dot(s,(foot[0],4.17,.51),.14,red)
    if full or j>=6:
        for k in range(3):
            y=.41+5.38*q+.18*k
            s.box((0,y,0),(3.6,.055,.74),steel,3)
            if k:s.box((0,y-.09,0),(3.51,.139,.69),'183753',4)
    if j in (1,7,8,9,10,12):camera(s,p,(0,4.67 if j!=7 else .5+5.38*q,0),10.4,.17,.17)
    elif j in (11,14):camera(s,p,(1.42,4.53,.2),5.15,-.29,.24)
    elif j in (3,6):camera(s,p,(0,.85,0),16.7,.24,.41)
    else:camera(s,p,(0,6.63,0),20.6,.25,.14)


def _pelton_valley(s,t,j,p):
    # Small high intake in a cliff, followed by the same penstock all the
    # way down. The last shot uses the identical elbow and outlet position.
    s.extent=16
    s.lightcenter=(-3.1,6,0)
    s.sky=(.176,.55,.769)
    s.box((0,-.38,0),(112,.762,108),'4d7851',6)
    for k in range(8):
        x=-14+k*5.34
        s.shape('rock',(x,1.64,-14-1.7*cos(k)),(9,10+4*sin(k*3.7),8),'4e7263',6)
    for k in range(6):
        s.shape('rock',(-6.65+.35*sin(k),1.02+1.73*k,-1.86),
                (5.26,3.13 if k==5 else 3.97,5.42),('79705c','847961','948873')[k%3],1)
    s.box((-5.81,10.77,-.76),(4.71,1.14,3.85),'776f62',1)
    s.box((-5.82,11.37,-.87),(4.55,.143,3.26),'0e99c9',2)
    for sign in (-1,1):
        s.box((-5.77,11.51,-.87+sign*1.735),(4.85,.46,.25),'ad9d81',1)
    for k in range(12):
        q=(k/12+.43*t)%1
        s.shape('sphere',(-7.94+4.23*q,11.449,-.5+.53*sin(k*4.2)),
                (.261,.029,.058),'b0f7ff',5)
    s.box((-3.5,11.36,-.85),(.33,.53,3.31),'baaf93',1)
    s.box((.1,.231,-1.13),(10.56,.46,7.56),'455c65',3)


def _cut_bucket(s,t,j,p):
    """One enlarged bucket, looking down on the splitter and the two cups."""
    environment(s,'bench')
    s.extent=6
    s.lightcenter=(0,2,0)
    u=ease(p)
    # The wheel moves right along the tangent at the bottom. In this close
    # view the camera tracks a short portion of that motion.
    x=-.19+1.21*u if j==11 else -.16+.61*u if j==14 else 0
    y=1.884
    s.box((x+.526,y-.508,0),(.986,.21,2.27),iron,3)
    s.cyl((x+.78,y-.775,0),.28,.43,gold,3,N=12)
    for side in (-1,1):
        # Sweep a dished floor and the outside lip around each return bend.
        for k in range(16):
            a=(k+.5)*pi/16
            for r,h,c in ((.108,-.132,steel),(.302,-.193,'779eb1'),
                          (.495,-.152,steel),(.691,-.06,'a3c3cc'),(.843,.077,iron)):
                s.box((x+r*sin(a),y+h,side*(.765-r*cos(a))),
                      (.211,.163 if r<.8 else .327,.207*r),c,3,
                      ry(side*(pi/2-a)))
        s.cyl((x,y-.15,side*.765),.172,.149,steel,3)
        # Sections of the central knife edge widen downstream. The gold
        # ridge projects above the water so it remains visible at contact.
        for k in range(8):
            a=k/7
            s.box((x-.026+a*.686,y+.135,side*(.028+.201*a*a)),
                  (.133,.345,.066+.173*a*a),gold,3,ry(-side*a*.44))
        s.rod((x-.078,y+.321,side*.014),(x+.659,y+.321,side*.206),.043,'ffd26b',5)
    # Solid, unbroken jet with moving white highlights. The ridge separates
    # the two trajectories at an identical point in every shot.
    s.rod((-3.85,y+.13,0),(x+.027,y+.13,0),.126,blue,5,N=14)
    path(s,(-3.85,y+.196,.012),(x,y+.196,.012),t*1.53,16,.103,'bcf9ff')
    limit=.058+.02*sin(t*5) if j==8 else .62*ease(p*1.56) if j==9 else .62+.38*ease(1.52*p) if j==10 else 1
    for side in (-1,1):
        def flow(q):
            a=min(q/.786,1)*pi
            return (x+.681*sin(a)-max(0,q-.786)*5.93,
                    y+.147+.046*sin(a*2),side*(.674*(1-cos(a))+max(0,q-.786)*.98))
        for k in range(23):
            if k/23>=limit:
                break
            s.rod(flow(k/23),flow(min(limit,(k+1)/23)),.076,'149bdb',5,N=8)
        for k in range(17):
            q=(t*1.74+k/17)%1
            if q<limit:
                dot(s,flow(q),.136,'a2faff')
        if limit>.93:
            for sign in (-1,1):
                s.rod((x-.811,y+.201,side*1.49+.154*sign),
                      (x-1.099,y+.201,side*1.501),.041,'e4fbff',5)
    if j in (11,14):
        s.rod((x+1.04,y+.25,0),(x+1.783,y+.25,0),.066,gold,5)
        for sign in (-1,1):
            s.rod((x+1.783,y+.25,0),(x+1.48,y+.25,.211*sign),.062,gold,5)
    dist=4.24-1.936*u if j==8 else 3.287 if j in (9,10) else 4.18
    camera(s,p,(x+.06,y,.011),dist,-.21,1.817)


def pelton(s,t,j,p):
    if j in (8,9,10,11,14):
        return _cut_bucket(s,t,j,p)
    _pelton_valley(s,t,j,p)
    u=ease(p)
    full=j<3 or j>=13
    # Cut away the front half of the pipe with an inset stream. As the
    # pressure builds the fill reaches the lower elbow and stops at the flange.
    fall=ease(p*1.62) if j==3 else 1
    bottom=11.34-9.82*fall
    s.rod((-3.61,11.34,0),(-4,11.34,0),.344,steel)
    s.rod((-4,11.34,0),(-4,bottom,0),.337,steel)
    for k in range(9):
        y=11.28-1.207*k
        if y>bottom:
            s.cyl((-4,y,0),.394,.121,iron,3)
    elbow=ease((p-.51)*3.3) if j==3 else 1
    if elbow>0:
        s.rod((-4,1.52,0),(-4+1.77*elbow,1.52,0),.344,steel)
        s.shape('sphere',(-4,1.52,0),(.698,)*3,steel,3)
        h=1.051*(ease((p-.67)*3.05) if j==3 else 1)
        s.box((-2.41,.43+h*.5,0),(.79,h,1.057),iron,3)
        s.box((-2.41,.49,0),(.991,.131,1.24),steel,3)
    if j!=3:
        fill=ease(p*2.45) if j==4 else 1
        end=11.34-9.82*fill
        s.rod((-4,11.34,.322),(-4,end,.322),.102,'188fc4',5)
        if j!=4 or p<.54:
            path(s,(-4,11.34,.393),(-4,end,.393),t*.69,24,.121,'91f3ff')
        if fill>.92:
            s.rod((-4,1.52,.322),(-2.241,1.52,.322),.114,'2fbaff',5)
        if j==4:
            for k in range(3):
                q=(k*.333+t*.67)%1
                h=1.53+.93*q
                s.cyl((-4,h,0),.43,.034,'ffae46',5,N=24)
    if full or j>=5:
        v=1-ease(p*3.86) if j==5 else 0
        s.cyl((-2.23+.74*v,1.52,0),.57,.18,steel,3,rz(pi/2),32)
        for k in range(8):
            a=k*tau/8
            x=-2.086+(.684*(1-ease((p-.206)*3.18)) if j==5 else 0)
            s.cyl((x,1.52+.479*cos(a),.479*sin(a)),.084,.176,gold,3,rz(pi/2),6)
        s.shape('cone',(-1.82+.74*v,1.52,0),(.81,.881,.81),gold,3,rz(-pi/2))
        s.cyl((-1.502+.74*v,1.52,0),.161,.306,iron,3,rz(pi/2),18)
        if j!=6:
            stream=ease((p-.596)*2.67) if j==5 else 1
            x=-1.363+(4.97 if j==5 else 2.364)*stream
            if stream>0:
                s.rod((-1.363,1.52,0),(x,1.52,0),.098,blue,5)
                path(s,(-1.363,1.52,.061),(x,1.52,.061),t*1.8,10,.082,'c9feff')
    if full or j>=6:
        seat=1-ease(p*3.3) if j==6 else 0
        a=2.13*t if j!=6 else 1.23*ease((p-.31)*2.93)
        z0=1.74*seat
        s.cyl((1,3.94,z0-.14),2.076,.297,iron,3,rx(pi/2),40)
        s.rod((1,3.94,-3.98),(1,3.94,.73),.268,gold)
        for z in (-1.1,-2.05):
            s.box((1,1.91,z),(.68,3.35,.53),iron,3)
            s.cyl((1,3.94,z),.44,.42,steel,3,rx(pi/2),32)
            s.cyl((1,3.94,z+.22),.32,.11,gold,3,rx(pi/2),32)
        s.cyl((1,3.94,z0+.179),.441,.39,steel,3,rx(pi/2),24)
        if full or j>=12:
            s.cyl((1,3.94,-3.508),1.117,2.08,red,3,rx(pi/2),32)
            for k in range(9):
                s.cyl((1,3.94,-2.603-.218*k),1.14,.065,iron,3,rx(pi/2),32)
            s.box((1,1.682,-3.37),(1.51,2.581,1.53),iron,3)
            s.cyl((1,3.94,-4.57),.833,.08,steel,3,rx(pi/2),24)
            for k in range(4):
                b=k*pi/2+a
                s.rod((1,3.94,-4.627),(1+.72*sin(b),3.94-.72*cos(b),-4.627),.068,gold)
            for z in (-.59,-1.62,-2.378):
                s.rod((1,3.94,z),(1+.32*sin(a),3.94-.32*cos(a),z),.081,'ffe49f',5)
        for n in range(16):
            b=a+n*tau/16
            x,y=1+2.42*sin(b),3.94-2.42*cos(b)
            if n%2==0:
                s.rod((1,3.94,.151+z0),(1+1.929*sin(b),3.94-1.929*cos(b),.151+z0),
                      .077,steel,3)
            fit=1-ease((p-.551-n*.021)*9) if j==6 else 0
            if fit>=1:
                continue
            x+=.47*fit*sin(b)
            y-=.47*fit*cos(b)
            s.rod((1+2*sin(b),3.94-2*cos(b),z0),(x,y,z0),.118,iron)
            s.box((x,y,z0),(.48,.558,.077),gold,3,rz(b))
            for sign in (-1,1):
                for k in range(8):
                    c=pi*(k+.5)/8
                    off=.321*sin(c)
                    s.box((x+cos(b)*off,y+sin(b)*off,z0+sign*.333*(1-cos(c))),
                          (.068,.54,.151),steel,3,mul(rz(b),ry(sign*(pi/2-c))))
        if j!=6:
            for side in (-1,1):
                for k in range(24):
                    q=(k/24+t*1.72)%1
                    bend=min(1,q*2.41)
                    dot(s,(1+.32*sin(bend*pi)-1.62*max(0,q-.4),
                           1.52-.84*q*q,side*(.333*(1-cos(bend*pi))+.72*q)),.102)
        if j==7:
            # A radial line and tangential arrow show the moment arm, without
            # implying that the horizontal jet acts at the shaft itself.
            s.rod((1,3.94,.782),(1,1.52,.782),.038,'ffcf57',5)
            for y in (1.52,3.94):
                dot(s,(1,y,.782),.15,'ffcf57')
            tip=1.54+.78*ease((p-.21)*1.56)
            s.rod((1,1.52,.782),(tip,1.52,.782),.046,'ffcf57',5)
            for sign in (-1,1):
                s.rod((tip-.263,1.52+sign*.164,.782),(tip,1.52,.782),.043,'ffcf57',5)
    if j==1:
        camera(s,p,(-4.92,11.25,-.472),7.84,.518,.617)
    elif j in (2,3):
        y=11.14-9.42*(u if j==2 else fall)
        camera(s,p,(-3.839+.557*(1-y/12),y,.077),7.19,.373,.29)
    elif j==4:
        camera(s,p,(-3.739,8.53-6.37*ease(2.16*p),.16),7.01,.359,.25)
    elif j==5:
        camera(s,p,(-2.085+1.16*ease((p-.48)*2.21),1.513,0),5.58+2.59*u,.561,.348)
    elif j==6:
        camera(s,p,(1,3.66,.44),13.9,.88-.57*u,.27)
    elif j==7:
        camera(s,p,(.55,2.695,.41),9.073,-.23,.227)
    elif j==12:
        camera(s,p,(1,3.94,-.37-2.801*u),9.441,1.464+.81*u,.33)
    elif j==0:
        camera(s,p,(.387,1.949,0),6.981,-.46,.39)
    else:
        camera(s,p,(.77,2.403,0),8.23,-.375,.361)


def arc(s,x,y,width,rise,z,depth,n=16,c=stone):
    for k in range(n):
        a=pi*k/n;b=pi*(k+1)/n
        s.box((x+width*.25*(cos(a)+cos(b)),y+rise*.5*(sin(a)+sin(b)),z),
              (pi*width/(2*n)*.98,width*.12,depth),c,1,rz((a+b)/2+pi/2))


def aqueduct(s,t,j,p):
    environment(s,'water')
    for row,(n,y,h) in enumerate(((6,0,4.7),(11,4.7,3.14),(47,7.84,1.11))):
        u=progress(j,p,3+row*2)
        v=progress(j,p,4+row*2)
        w=17/n
        for i in range(n+1):
            x=-8.5+w*i
            base=h-.54*w
            for course in range(max(1,int(6*base*u))):
                bh=base/ max(1,int(6*base))
                yy=y+bh*(course+.5)
                if yy>y+base*u:continue
                s.box((x,yy,0),(.2*w,bh*.97,1.47-.36*row),stone,1)
            if i<n and v*n>i:
                arc(s,x+w*.5,y+base,w,w*.5,0,1.47-.36*row,12 if row<2 else 6)
        if v:s.box((-8.5+8.5*v,y+h-.104,0),(17*v,.2,1.56-.34*row),stone,1)
    if j<3 or j>=9:
        for z in (-.38,.38):s.box((0,9.15,z),(17.2,.46,.11),stone,1,rz(-.014))
        s.box((0,9.11,0),(17.2,.08,.72),'147cc4',2,rz(-.014))
        path(s,(-8.5,9.33,0),(8.5,9.09,0),t*.19,38,.13)
    if j in (1,9,10,11,12,14):
        x={9:-2,10:0,11:3,12:6,14:0}.get(j,0)
        camera(s,p,(x+2*p-1,8.9,0),6.9 if j in (9,11) else 10.2,1.12 if j%2 else -.93,.63)
    elif j in (3,4,5):camera(s,p,(0,2.24,0),16,.61,.28)
    elif j in (6,7,8):camera(s,p,(0,6.86,0),15.33,.62,.36)
    else:camera(s,p,(0,4.58,0),28.4,.86,.22)


def suspension(s,t,j,p):
    """Original 3D scale model: whole crossing, cable tool, cross-section, deck hoist."""
    from studio import lerp
    full=j<3 or j>=13
    def height(x):return 5+.126*x*x if abs(x)<=4.2 else 7.22-1.15*(abs(x)-4.2)
    if j in (1,7,8,14):
        # Separate inspection stage makes actual wire geometry and press action readable.
        environment(s,'bench')
        z0=.0
        comp=ease(p) if j==8 else 1 if j in (1,14) else 0
        for k in range(61):
            r=.115*sqrt(k)*(1+.48*(1-comp))
            x=r*cos(k*2.39996);y=3.05+r*sin(k*2.39996)
            if j==7 and k>=max(3,int(61*ease(p))):continue
            s.rod((x,y,-1.25),(x,y,2.3),.057,steel if k%4 else 'c4d2d5',3,12)
        if j==8:
            for k in range(8):
                a=k*tau/8
                r=1.95-.63*comp
                x=r*cos(a);y=3.05+r*sin(a)
                s.box((x,y,1.45),(.63,.63,1.22),iron,3,rz(a))
                s.box(((r-.41)*cos(a),3.05+(r-.41)*sin(a),1.45),(.39,.74,1.11),gold,3,rz(a))
                s.rod((x,y,1.45),(2.45*cos(a),3.05+2.45*sin(a),1.45),.12,steel)
        camera(s,p,(0,3.05,.93),7.2 if j==8 else 4.9,.46,.22)
        return
    environment(s,'water')
    # Shores align with the ends of the crossing; the central water stays open.
    for side in (-1,1):
        s.shape('rock',(side*11.6,-.6,0),(7.2,4.2,7.8),'8b9770',6)
        s.box((side*8.3,.63,0),(1.8,1.22,2.55),stone,1)
    h=progress(j,p,3)
    for side in (-1,1):
        sx=4.2*side
        s.box((sx,.28,0),(1.42,.56,2.8),stone,1)
        if j==3:
            s.box((sx,-.37,0),(1.7,.75,3.1),stone,1)
            for z in (-.85,.85):
                for k in (-1,1):
                    s.cyl((sx+.16*k,.67,z),.064,.14,iron,3,N=6)
        s.box((sx,.58,0),(1.17,.24,2.36),white,1)
        for z in (-.85,.85):
            s.box((sx,.71+3.30*h,z),(.40,6.60*h,.39),red,3)
            for n in range(int(12*h)):
                s.box((sx,.85+.53*n,z),(.45,.065,.44),red,3)
        for k in range(5):
            y=1.72+k*1.28
            if y<h*6.61+.71:
                s.box((sx,y,0),(.32,.23,1.72),red,3)
                if k==0:
                    for sign in (-1,1):
                        s.rod((sx,y-.76,sign*.82),(sx,y+.74,-sign*.82),.075,red)
        if full or j>=5:
            for z in (-.85,.85):
                s.box((sx,7.24,z),(.62,.16,.54),iron,3)
    wire_frac=progress(j,p,5)
    thick=.093 if full or j>=8 else .025
    for z in (-.85,.85):
        for k in range(int(72*wire_frac)):
            x=-9+k*.25
            s.rod((x,height(x),z),(x+.25,height(x+.25),z),thick,red if thick>.05 else steel,3,12)
            if k%2==0 and abs(x)<8 and (full or j>=9):
                u=1 if full or j>9 else ease((p-k/72*.26)/.74)
                y=lerp(height(x),2.72,u)
                s.rod((x,y,z),(x,height(x),z),.027,red)
                s.box((x,height(x),z),(.116,.18,.18),gold,3)
        if j in (5,6):
            x=18*(p if j==5 else 1-p)-9
            y=height(x)
            # A steel wheel carries the running wire, rather than a free-floating dot.
            s.cyl((x,y+.27,z),.27,.13,iron,3,rx(pi/2),32)
            for k in range(6):
                a=t*8+k*tau/6
                s.rod((x,y+.27,z+.075),(x+.245*cos(a),y+.27+.245*sin(a),z+.075),.027,gold)
            s.rod((x-.42,y+.67,z),(x+.42,y+.67,z),.05,steel)
            s.rod((x,y+.27,z),(x,y+.67,z),.07,gold)
    # Deck portions are placed symmetrically from the tower areas.
    for k in range(18):
        x=k-8.5
        if not(full or j>=10):continue
        distance=abs(abs(x)-4.2)
        if j==10 and distance>.85:continue
        if j==11 and distance>1+4*ease(p):continue
        u=ease(p) if j==10 else ease((p-(distance-1)/5)*4) if j==11 else 1
        if j==11 and distance<=1:u=1
        yy=2.64-2.1*(1-u)
        s.box((x,yy,0),(.98,.17,1.7),iron,3)
        s.box((x,yy+.095,0),(.71,.025,.036),white,1)
        for z in (-.85,.85):
            s.rod((x-.49,yy-.34,z),(x+.49,yy-.34,z),.04,red)
            s.rod((x-.49,yy-.34,z),(x,yy-.06,z),.042,red)
            s.rod((x,yy-.06,z),(x+.49,yy-.34,z),.042,red)
            s.rod((x-.49,yy+.16,z),(x+.49,yy+.16,z),.025,white)
            if u<.98:s.rod((x,yy+.10,z),(x,2.72,z),.013,gold)
    if full or j==12:
        x=(t*.7%14)-7 if full else .25
        s.box((x,2.87,.41),(.43,.19,.25),gold,3)
        s.box((x-.03,3.02,.41),(.24,.12,.22),'344f62',4)
        if j==12:
            for z in (-.85,.85):
                path(s,(x,2.76,z),(x,height(x),z),t*.75,7,.075,'ffc65d')
                for k in range(12):
                    xx=lerp(x,4.2,(t*.6+k/12)%1)
                    dot(s,(xx,height(xx),z),.073,'ffc65d')
    if j==3:
        camera(s,p,(4.2,1.1+2.6*ease(p),0),10.7+3.1*p,.40,.28)
    elif j==4:
        camera(s,p,(-8.1,1.35,0),7.9,.37,.65)
    elif j in (5,6):
        x=18*(p if j==5 else 1-p)-9
        camera(s,p,(x,height(x),.68),9.1 if j==5 else 4.8,.52,.23)
    elif j in (9,10):
        camera(s,p,(4.2 if j==10 else 1.8,3.71,.48),8.9,-.38,.27)
    elif j==12:
        camera(s,p,(.25,3.72,.46),8.8,.25,.28)
    else:
        camera(s,p,(0,3.35,0),27.2,1.04,.43)


# The type and the underside of the paper share these exact coordinates.
# The stem is on the RIGHT until the sheet turns over around its long axis.
_F_FACE = ((.368,0,.205,1.407),(-.036,-.611,1.014,.185),
           (.04,-.052,.84,.18),(-.925,.0,.123,.123),(.925,.0,.123,.123))


def _press_frame(s,build,q):
    # Rails let the carriage come out from under the platen for inking.
    s.box((0,.43,1.58),(5.5,.87,5.78),'743c22',1)
    for sign in (-1,1):
        x=sign*2.28
        s.box((x,.56,0),(.74,1.12,1.25),wood,1)
        s.box((sign*1.246,.943,1.58),(.143,.147,5.74),iron,3)
        h=4.52*ease(build*2.8)
        s.box((x,.89+h*.5,0),(.51,h,.84),wood,1)
        for y in (1.23,4.63,5.26):
            if h+.89>y:
                s.box((x,y,0),(.546,.17,.88),iron,3)
                s.cyl((x,y,.462),.063,.06,gold,3,rx(pi/2),8)
    if build<.21:
        return
    rise=1-ease((build-.21)*4)
    s.box((0,5.12+1.05*rise,0),(5.37,.66,1.023),'bb6d36',1)
    s.cyl((0,5.12+1.05*rise,0),.509,.818,iron,3,N=16)
    if build<.42:
        return
    # A helical thread and the handle turn together. The platen does not rotate.
    fit=1-ease((build-.42)*2.06)
    y=2.85-1.117*q
    # One turn advances a full pitch (12 segments at .075 each).
    a=(1.117*q-2.51*fit)*tau/.9
    s.box((0,y,0),(3.21,.248,2.069),'c17946',1)
    s.box((0,y+.155,0),(3.033,.08,1.759),iron,3)
    s.cyl((0,y+.201,0),.45,.19,gold,3)
    y+=2.51*fit
    s.cyl((0,y+2.38,0),.252,4.35,iron,3,N=24)
    for k in range(55):
        def point(i):
            phase=a-i*pi/6
            return (.264*cos(phase),y+.32+.075*i,.264*sin(phase))
        s.rod(point(k),point(k+1),.034,'c5a56e',3,N=6)
    if fit>.04:
        return
    s.cyl((0,y+.831,0),.37,.337,gold,3,N=16)
    def tip(r):
        return (r*cos(a),y+.831,r*sin(a))
    s.rod(tip(-.55),tip(1.85),.092,'63311a',1)
    s.rod(tip(1.54),tip(1.85),.137,'c88443',1)
    s.shape('sphere',tip(1.85),(.273,)*3,gold,3)


def _paper(s,x,y,z,flip,printed,mark):
    # A local -Y ink layer starts against metal. A half-turn brings it up,
    # reversing X exactly once. The additional tilt faces it toward the lens.
    rot=mul(rx(.739*flip),rz(pi*flip))
    s.box((x,y,z),(2.632,.042,1.989),'fff6d8',1,rot)
    if not printed:
        return
    for k,(a,b,w,d) in enumerate(_F_FACE):
        off=(a,-.029,b)
        pos=tuple(v+sum(rot[i*3+h]*off[h] for h in range(3))
                  for i,v in enumerate((x,y,z)))
        s.box(pos,(w,.013,d),red if mark and k==0 else '111725',1,rot)


def _ink_contact(s,t,p):
    # Enlarged cut through the upright of the F. The sheet and platen meet
    # the ink together, then the wet film spreads into the lower paper fibres.
    contact=ease(p*2.6)
    transfer=ease((p-.36)*1.87)
    gap=.208*(1-contact)
    s.box((0,1.01,-.37),(2.7,.38,.74),iron,3)
    s.box((0,1.334,-.37),(.594,.268,.74),'c4954d',3)
    s.box((0,1.489,-.37),(.553+.054*contact,.042,.74),'142136',1)
    s.box((0,1.582+gap,-.37),(2.79,.146,.74),white,1)
    s.box((0,1.848+gap,-.37),(2.79,.387,.74),wood,1)
    for k in range(30):
        x=(k-14.5)*.02
        soak=ease((transfer-abs(x)*1.409)*1.76)
        h=soak*(.041+.013*sin(19*k))
        s.box((x,1.508+gap+h*.5,.003),(.0203,h,.006),'111725',1)
    for sign in (-1,1):
        s.shape('sphere',(sign*.299,1.487,.01),
                (.041+.045*contact,.049-.012*transfer,.059),'142136',3)
    camera(s,p,(0,1.568,.013),2.764-.421*transfer,-.076,.153)


def press(s,t,j,p):
    environment(s,'bench')
    s.extent=8
    s.lightcenter=(0,2.8,1.67)
    s.sun=(-.33,.94,.58)
    if j==10:
        return _ink_contact(s,t,p)
    u=ease(p)
    q=.95*ease((p-.11)*1.14) if j==9 else 1-ease(p*5.5) if j==11 else 0
    _press_frame(s,p if j==3 else 1,q)
    bed=3.094
    if j==8:
        bed*=1-ease((p-.69)*3.42)
    elif j==9:
        bed=0
    elif j==11:
        bed*=ease((p-.15)*3.48)
    s.box((0,1.084,bed),(3.23,.145,2.206),'a96d41',1)
    s.box((0,1.17,bed),(3.23,.045,2.206),iron,3)
    if j==3:
        camera(s,p,(0,2.74+.64*u,.85),13.9,.34,.23)
        return

    # Flush shoulders on the neighboring sorts. A recessed one briefly
    # demonstrates a missed impression before the bars tighten.
    left=1-ease((p-.04)*2.35) if j==5 else 0
    low=.19*sin(pi*sat((p-.49)*2.09)) if j==5 else 0
    s.box((0,1.342,bed),(1.255,.295,1.662),steel,3)
    if j!=4:
        for side in (-1,1):
            s.box((side*(.925+left*.66),1.342-(low*.5 if side<0 else 0),bed),
                  (.574,.295-(low if side<0 else 0),1.662),'8293a3',3)
    ink_x=3 if j<3 or j>=8 else -1.56+3.12*ease((p-.033)*1.49) if j==7 else -3
    for k,(x,z,w,d) in enumerate(_F_FACE):
        if k>=3 and j==4:
            continue
        if k>=3:
            x+=left*(.66 if x>0 else -.66)
        y=1.527-(low if k==3 else 0)
        s.box((x,y,bed+z),(w,.078,d),'c4954d',3)
        amount=max(0,min(w,ink_x-x+w/2))
        if amount:
            s.box((x+(amount-w)/2,y+.041,bed+z),(amount,.009,d),
                  red if j==13 and k==0 and p<.77 else '111725',1)
    if j<3 or j>=6:
        for sign in (-1,1):
            gap=.402*(1-ease(2.18*p)) if j==6 else 0
            s.box((0,1.31,bed+sign*(.914+gap)),(2.94,.22,.145),'354a56',3)
            gap=.279*(1-ease((p-.32)*1.96)) if j==6 else 0
            s.box((sign*(1.313+gap),1.31,bed),(.182,.228,1.69),gold,3)
            for side in (-1,1):
                s.cyl((sign*(1.313+gap),1.44,bed+side*.676),.065,.041,iron,3,N=6)
    if j==7:
        y=1.793+.126*(1+cos(8*pi*p))+.91*ease((p-.62)*3.1)
        s.shape('sphere',(ink_x,y,bed),(.781,.497,1.63),'151c22',1)
        s.cyl((ink_x,y+.179,bed),.363,.112,wood,1)
        s.rod((ink_x,y+.179,bed),(ink_x+.32,y+1.041,bed),.092,wood,1)
        s.shape('sphere',(ink_x+.32,y+1.041,bed),(.276,)*3,'bf7741',1)
    flip=1 if j==0 or j>=12 else ease((p-.53)*2.23) if j==11 else ease((p-.45)*1.87) if j==2 else 0
    lift=1 if j==0 or j>=12 else ease((p-.40)*2.12) if j==11 else ease((p-.36)*2.04) if j==2 else 0
    if j in (0,2) or j>=8:
        drop=1-ease((p-.25)*2.56) if j==8 else 1-ease(p*3.33) if j==2 else 0
        sheet_y=1.591+1.097*drop+2.38*lift
        _paper(s,0,sheet_y,bed+.072*lift,flip,
               j==0 or j==2 and p>=.3 or j>=11,
               j==13 and p>.37)

    if j in (0,12):
        camera(s,p,(0,3.97,3.166),4.14,.013,.969)
    elif j in (1,4):
        camera(s,p,(0,1.51,bed),2.045 if j==1 else 2.912,.08,2.11 if j==1 else .47+.87*u)
    elif j in (5,6,7):
        camera(s,p,(0,1.47,bed),3.609,.021,1.67)
    elif j==8:
        camera(s,p,(0,1.757,bed),6.541,.265,.74-.48*u)
    elif j==9:
        camera(s,p,(0,2.976-.46*u,.53),9.247,.35,.238)
    elif j==11:
        camera(s,p,(0,1.735+2.095*lift,bed),7.61-2.725*lift,.23-.19*u,.28+.84*lift)
    elif j==2:
        camera(s,p,(0,1.62+2.19*lift,bed),4.175,.12,.804)
    else:
        camera(s,p,(0,2.741,3.133),6.59,.014,.736)


from cathedral import buttress
from channel_crossing import crossing


def wind(s,t,j,p):
    environment(s,'land')
    full=j<3 or j>=13
    s.cyl((0,4.71,0),.39,9.48,white,1)
    s.box((0,9.39,-.6),(1.7,1.4,3.52),white,1)
    a=.19*t if j in (1,2,6,7,8,9,10,11,12,14) else .66*t
    if j!=3:
        for k in range(3):
            b=a+k*tau/3
            for n in range(12):
                r=.45+n*.34
                s.box((-r*sin(b),9.37+r*cos(b),1.47),(.58-.04*n,.358,.105),
                      red if n==11 else white,1,mul(rz(b),ry(.7-.04*n)))
        s.cyl((0,9.37,1.47),.57,1,gold,3,rx(pi/2))
    if 6<=j<=12 or j in (1,2,14):
        # Enlarged two-stage cutaway. Meshing teeth have matching pitch and speed.
        s.box((0,8.72,3.77),(7.7,4.45,.35),ink,3)
        s.rod((-3.14,8.74,4.35),(-1.66,8.74,4.35),.25,steel)
        for i,(x,y,r,n,ang,z) in enumerate([(-1.58,8.72,1.5,60,a,4.27),(.07,8.72,.15,6,-10*a+pi/6,4.27),
                (.07,8.72,1.2,60,-10*a,4.77),(1.39,8.72,.12,6,100*a+pi/6,4.77)]):
            if j>=6 and j<13 and j<min(7+i,10):break
            c=gold if i%2 else steel
            s.cyl((x,y,z),r*.94,.33,c,3,rx(pi/2),40)
            s.cyl((x,y,z+.21),min(.145,r*.38),.19,iron,3,rx(pi/2))
            for k in range(n):
                b=ang+k*tau/n
                s.box((x+r*cos(b),y+r*sin(b),z),(.085,.064,.3),c,3,rz(b))
            dot(s,(x+.68*r*cos(ang),y+.68*r*sin(ang),z+.18),min(.142,r*.46),red)
        if full or j>=11:
            s.cyl((2.45,8.72,4.77),.56,1.65,red,3,rz(pi/2))
            s.rod((1.39,8.72,4.77),(1.66,8.72,4.77),.065,gold)
            path(s,(3.28,8.72,4.83),(3.28,6.89,4.83),t,7,.121,gold)
        if j in (7,8,9):camera(s,p,(-.45,8.74,4.32),5.23,.09,.15)
        elif j in (10,11):camera(s,p,(1.12,8.74,4.67),7.91,-.12,.19)
        else:camera(s,p,(0,8.74,4.39),15.86,.17,.23)
    elif j in (4,5):camera(s,p,(0,9.26,1.4),15.64,.48,.23)
    else:camera(s,p,(0,7.31,0),21.68,.35,.11)


def wind_install(s,t,j,p):
    """A typical spread foundation and sectional tower: illustrative, not a construction drawing."""
    # Expose the footing rather than hiding the first stages under a flat ground mesh.
    s.sky=(.53,.73,.87);s.fog=.8
    for n in range(11):
        s.shape('rock',(-25+5*n,-1,-24),(9,5,10),'71976a',6)
    # Cutaway terrain, keeping the excavated shaft and cage visible.
    for x in (-5.8,5.8):s.box((x,-1.15,0),(7.2,2.3,15),'88704b',1)
    s.box((0,-1.15,-5.7),(5.4,2.3,4.1),'88704b',1)
    s.box((0,-2.55,0),(6,.5,7.4),'84674b',1)
    # visible foundation in the section, with exposed rebar and ring before concrete.
    footing=-1.64
    if j>=4:
        for k in range(16):
            a=k*tau/16;r=1.02
            x,z=r*cos(a),r*sin(a)
            height=.0+progress(j,p,4)*2.3
            s.rod((x,-2.05,z),(x,-2.05+height,z),.045,steel,3,12)
            s.cyl((x,-2.02,z),.105,.10,iron,3,N=12)
        for q in range(3):
            for k in range(16):
                a=k*tau/16;b=(k+1)*tau/16;r=1.63+.16*q
                s.rod((r*cos(a),-1.85+.52*q,r*sin(a)),
                      (r*cos(b),-1.85+.52*q,r*sin(b)),.053,iron,3,8)
        for k in range(9):
            v=(k-4)*.36
            s.rod((-1.8,-1.94,v),(1.8,-1.94,v),.035,iron)
            s.rod((v,-1.86,-1.8),(v,-1.86,1.8),.035,iron)
    if j>=5:
        level=progress(j,p,5)
        s.cyl((0,-2.15+.85*level,0),2.14,1.7*level,'b8b4a8',1,N=40)
        s.cyl((0,-.48,.0),1.15,.96*level,'c9c3ae',1,N=32)
        for k in range(16):
            a=k*tau/16;x,z=1.02*cos(a),1.02*sin(a)
            s.rod((x,-.035,z),(x,.32,z),.048,steel,3,12)
        if j==5:
            s.rod((2.65,2.2,-1.7),(1.68,.3,-.4),.145,'38464a')
            path(s,(1.68,.3,-.4),(1.68,-.32,-.4),t*1.8,7,.15,'a8a495')
    if j>=6:
        u=progress(j,p,6)
        dy=1.7*(1-u)
        # Lower the flange over the ring of studs, then grout and tension nuts.
        s.cyl((0,.26+dy,0),1.22,.14,steel,3,N=40)
        s.cyl((0,1.86+dy,0),.95,3.24,white,1,N=40)
        if u>.72:
            s.cyl((0,.1,0),1.19,.18,'b7ac98',1,N=40)
            for k in range(16):
                a=k*tau/16;x,z=1.02*cos(a),1.02*sin(a)
                y=.34+.25*(1-sat((p-.78)*5)) if j==6 else .34
                s.cyl((x,y,z),.13,.11,iron,3,N=6)
    if j>=7:
        # Two hollow-looking stacked shell modules, joined at visible flanges.
        u=progress(j,p,7)
        for n in range(2):
            f=ease(sat(u*2-n))
            if f<=0: continue
            y=3.48+n*3.03
            dy=(1-f)*2.95
            r=.95-n*.16
            s.cyl((0,y+1.46+dy,0),r,2.92,white,1,N=40)
            s.cyl((0,y+dy,0),r*1.045,.12,steel,3,N=40)
            s.cyl((0,y+2.92+dy,0),r*1.045,.12,steel,3,N=40)
    top=9.51
    if j>=8:
        dy=3.2*(1-progress(j,p,8))
        s.cyl((0,top+.08,0),.72,.16,steel,3,N=32)
        s.box((0,top+.65+dy,-.51),(1.69,1.12,3.05),white,1)
    if j>=9:
        q=progress(j,p,9);off=2.8*(1-q)
        s.cyl((0,top+.65+off,1.05),.49,.77,gold,3,rx(pi/2))
        for k in range(3):
            b=k*tau/3
            for n in range(12):
                r=.45+n*.31
                s.box((-r*sin(b),top+.65+off+r*cos(b),1.51),(.56-.034*n,.33,.105),white if n<11 else red,1,mul(rz(b),ry(.7-.04*n)))
    # An actual crane with load lines moving with the section/nacelle/hub.
    if j in (6,7,8,9):
        y={6:3.48+1.7*(1-progress(j,p,6)),7:8.84+2.5*(1-progress(j,p,7)),
           8:top+1.21+3.2*(1-progress(j,p,8)),9:top+.65+2.8*(1-progress(j,p,9))+3.9}[j]
        s.box((5.0,.28,-.6),(2.2,.56,1.2),iron,3)
        s.box((5,.84,-.6),(1.3,.65,.82),gold,3)
        A=(5,1.15,-.6);B=(.05,17.4,-.05)
        s.rod(A,B,.17,gold)
        for k in range(1,13):
            q=k/13
            x,y0,z=blend(A,B,q)
            s.rod((x-.24,y0,z-.24),(x+.24,y0,z+.24),.045,iron)
        if y<17.3:
            s.rod((.05,17.4,-.05),(.05,y+.12,-.05),.025,iron)
            s.rod((.05,y+.12,-.05),(0,y,-.05),.09,gold)
    if j<=5:camera(s,p,(0,-.62,0),8.9,.63,.68)
    elif j==6:camera(s,p,(0,.66,0),7.5,.51,.54)
    elif j==7:camera(s,p,(0,5.2,0),21.3,.44,.24)
    elif j==8:camera(s,p,(0,10.4,0),12.8,.32,.28)
    else:camera(s,p,(0,10.1,.3),15.5,.42,.18)


def wind_extended(s,t,j,p):
    if 3<=j<=9:
        return wind_install(s,t,j,p)
    # The remaining beats show the preserved drivetrain cutaway and final view.
    return wind(s,t,j-5 if j>=10 else j,p)


from arch_build import masonry
from chain_drive import bicycle
MODELS={f.__name__:f for f in (foil,twins,pelton,aqueduct,suspension,press,buttress,wind,crossing,bicycle,masonry)}


def direct(s,d,t,j,p):
    (wind_extended if d['model']=='wind' and len(d['scenes'])>15 else MODELS[d['model']])(s,t,j,p)
    if j in (0,1,4,7,9,10,11) and .06<p<.91:
        s.label=d['scenes'][j][0]

