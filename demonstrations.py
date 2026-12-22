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


def pelton(s,t,j,p):
    environment(s,'bench')
    full=j<3 or j>=13
    s.box((0,.23,0),(10.3,.4,4.7),iron,3)
    s.rod((-4,7,0),(-4,1.52,0),.45,steel)
    s.rod((-4,1.52,0),(-2.31,1.52,0),.43,steel)
    if full or j>=4:path(s,(-4,7,.46),(-4,1.52,.46),t*.55,10,.19)
    if full or j>=5:
        s.box((-2.17,.74,0),(.71,1.1,.91),iron,3)
        s.cyl((-2.25,1.52,0),.57,.14,steel,3,rz(pi/2),32)
        for k in range(6):
            a=k*tau/6
            s.cyl((-2.14,1.52+.49*cos(a),.49*sin(a)),.09,.16,gold,3,rz(pi/2),6)
        s.shape('cone',(-1.91,1.52,0),(.79,1,.79),gold,3,rz(-pi/2))
        s.rod((-1.71,1.52,0),(1,1.52,0),.092,blue,5)
        path(s,(-1.71,1.52,0),(1,1.52,0),t*2,12,.18,'b6f3ff')
    if full or j>=6:
        a=t*2 if full or j in (7,11,12) else 0
        s.cyl((1,3.94,-.21),2.07,.45,iron,3,rx(pi/2),40)
        s.rod((1,3.94,-2.85),(1,3.94,.66),.3,gold)
        for z in (-1.1,-2.05):
            s.box((1,1.91,z),(.68,3.35,.53),iron,3)
            s.cyl((1,3.94,z),.44,.42,steel,3,rx(pi/2),32)
            s.cyl((1,3.94,z+.22),.32,.11,gold,3,rx(pi/2),32)
        s.cyl((1,3.94,-2.45),.34,.38,gold,3,rx(pi/2),24)
        if full or j>=12:s.cyl((1,3.94,-2.5),1.27,1.94,red,3,rx(pi/2))
        for u in range(16):
            b=a+u*tau/16
            x,y=1+2.43*sin(b),3.94-2.43*cos(b)
            s.rod((1,3.94,.09),(x,y,.09),.078,steel)
            s.box((x,y,0),(.56,.56,.068),gold,3,rz(b))
            for sign in (-1,1):
                for k in range(7):
                    c=pi*k/6
                    off=.33*sin(c)
                    s.box((x+cos(b)*off,y+sin(b)*off,sign*.35*(1-cos(c))),
                          (.07,.56,.195),steel,3,mul(rz(b),ry(sign*(pi/2-c))))
        if full or j>=9:
            for sign in (-1,1):
                for k in range(20):
                    q=(k/20+1.6*t)%1
                    dot(s,(1+.23*sin(q*pi)-1.72*q*q,1.52-q*q,sign*(1.26*q)),.113)
    if j==5:camera(s,p,(-2.14,1.45,0),6.15,.47,.46)
    elif j in (1,8,9,10,11,14):camera(s,p,(.61,1.51,.08),4.23,-.48,1.24)
    elif j==12:camera(s,p,(1,3.9,-1),12.6,1.87,.33)
    else:camera(s,p,(-.28,3.54,0),20.5,-.21,.28)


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


def press(s,t,j,p):
    environment(s,'bench')
    full=j<3 or j>=13
    s.box((0,.57,0),(6,1.13,3.58),wood,1)
    for k in (-1,1):
        s.box((k*2.55,3,0),(.55,6,.8),wood,1)
        for y in (1.36,5.1):s.box((k*2.55,y,0),(.611,.27,.89),iron,3)
    s.box((0,5.6,0),(5.76,.88,.97),wood,1)
    q=ease(p) if j==9 else 1 if j==10 else 1-ease(p) if j==11 else 0
    s.cyl((0,4.9-q*1.21,0),.33,4.22,iron)
    for k in range(19):
        s.cyl((0,3+k*.199-1.21*q,0),.396,.059,gold,3,rz(.074))
    s.rod((0,4.54-1.21*q,0),(2*cos(2.7*q),4.54-1.21*q,2*sin(2.7*q)),.089,wood)
    s.box((0,2.92-1.21*q,0),(3.88,.25,2.74),wood,1)
    if j!=3:
        def letter(x,y,z,rev,c):
            for X,Z,w,l in [(-.36,0,.18,1.38),(.07,-.61,.96,.18),(-.01,-.02,.75,.18)]:
                s.box((x+X*rev,y,z+Z),(w,.046,l),c,1)
        s.box((0,1.29,0),(1.24,.31,1.62),steel,3)
        letter(0,1.463,0,-1,ink if full or j>=7 else gold)
        if full or j>=5:
            for sign in (-1,1):
                s.box((sign*(1.31+1.61*(1-progress(j,p,5))),1.29,0),(1.21,.31,1.61),iron,3)
            for z in (-.93,.93):s.box((0,1.32,z),(3.89,.25,.17),gold,3)
        if j>=8 or j==0:
            show=ease(p) if j==11 else 1 if j>11 or j==0 else 0
            y=1.533+.87*(1-progress(j,p,8))+.07*show
            s.box((0,y,2.38*show),(3.8,.051,2.1),white,1)
            if show>.86:letter(0,y+.043,2.38*show,1,ink)
    if j in (0,11,12,14):camera(s,p,(0,1.57,2.38),3.1,.07,1.91)
    elif j in (1,2,4,5,6,7,8):camera(s,p,(0,1.41,.11),4.5,.04,.71)
    elif j in (9,10):camera(s,p,(0,2.5,.21),8.9,.22,.41)
    else:camera(s,p,(0,3.23,.24),14.21,.3,.33)


def buttress(s,t,j,p):
    environment(s,'land')
    full=j<3 or j>=13
    for z in (-3,-1,1,3):
        for side in (-1,1):
            x=side*1.86
            s.cyl((x,.17,z),.54,.34,stone,1,N=16)
            for course in range(19):
                if j==3 and course>=max(2,int(19*ease(p))):continue
                s.cyl((x,.16+(course+.5)*.313,z),.3,.309,stone,1,N=16)
            for y in (.32,3.72,5.94):
                if j!=3 or y<.32+6*ease(p):s.cyl((x,y,z),.42,.28,white,1)
            if j!=3:
                s.box((x,5.23,z-.92),(.19,2.6,1.9),stone,1)
                s.box((x+.14*side,5.28,z-.92),(.08,1.9,1.38),'2769a4',4)
            if full or j>=6:
                s.box((3*side,3.21,z-.9),(2.61,.2,2.1),iron,3,rz(-.31*side))
                s.box((4.21*side,1.44,z),(.36,2.88,.52),stone,1)
            if full or j>=7:
                s.box((5.58*side,2.08,z),(.82,4.18,.89),stone,1)
                s.shape('hip',(5.58*side,4.66,z),(.94,1.38,.94),stone,1)
            for k in range(int(20*progress(j,p,9))):
                u=(k+.5)/20
                s.box((x+side*3.72*u,6.24-2.13*u*u,z),(.193*sqrt(1+1.14*u*u),.43,.48),stone,1,rz(-side*.84*u))
            if j==5:path(s,(x,6.17,z+.4),(x+1.5*side,6.17,z+.4),t,5,.14,red)
            if j in (10,11,12,14):
                for k in range(13):
                    u=(t*.64+k/13)%1
                    dot(s,(x+side*3.72*u,6.24-2.13*u*u+(.31 if j!=10 else .03),z+.29),.126,red if j==10 else blue)
        if j!=3:arc(s,0,6.13,3.79,1.9,z,.45,22)
    if j in (7,8,9,10,11,12,14):camera(s,p,(3.82,5.06,2.36),10.67,.39,.41)
    elif j in (1,3,4,5):camera(s,p,(0,5.65,1.7),12.4,.08,.26)
    else:camera(s,p,(0,3.71,0),26,.5,.25)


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


MODELS={f.__name__:f for f in (foil,twins,pelton,aqueduct,suspension,press,buttress,wind)}


def direct(s,d,t,j,p):
    (wind_extended if d['model']=='wind' and len(d['scenes'])>15 else MODELS[d['model']])(s,t,j,p)
    if j in (0,1,4,7,9,10,11) and .06<p<.91:
        s.label=d['scenes'][j][0]

