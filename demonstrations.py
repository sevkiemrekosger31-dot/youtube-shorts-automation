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
        s.shape('cone',(-1.91,1.52,0),(.79,1,.79),gold,3,rz(-pi/2))
        s.rod((-1.71,1.52,0),(1,1.52,0),.092,blue,5)
        path(s,(-1.71,1.52,0),(1,1.52,0),t*2,12,.18,'b6f3ff')
    if full or j>=6:
        a=t*2 if full or j in (7,11,12) else 0
        s.cyl((1,3.94,-.21),2.07,.45,iron,3,rx(pi/2),40)
        s.rod((1,3.94,-2.85),(1,3.94,.66),.3,gold)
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
    if j==5:camera(s,p,(-2.14,1.5,0),6.7,-.37,.52)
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
            s.box((x,y+base*u/2,0),(.2*w,base*u,1.47-.36*row),stone,1)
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
    environment(s,'water')
    def height(x):return 5+.1375*x*x if abs(x)<4 else 7.2-1.25*(abs(x)-4)
    h=progress(j,p,3)
    for side in (-1,1):
        s.box((4*side,.44,0),(1.1,.94,2.27),stone,1)
        if j!=3:s.box((8*side,1.11,0),(1.06,2.22,2.22),stone,1)
        for z in (-.81,.81):s.box((4*side,.77+3.26*h,z),(.39,6.52*h,.38),red,3)
        for k in range(5):
            if h*6.53>1.65+k:s.box((4*side,2.41+k,0),(.33,.23,1.62),red,3)
    thick=.082 if j<3 or j>=8 else .019
    for z in (-.81,.81):
        for k in range(int(64*progress(j,p,5))):
            x=-8+k*.25
            s.rod((x,height(x),z),(x+.25,height(x+.25),z),thick,red,3)
            if k%2==0 and abs(x)<7.5 and k<64*progress(j,p,9):
                s.rod((x,2.73,z),(x,height(x),z),.023,red)
        if j in (5,6,7):
            x=16*(p if j==5 else 1-p if j==6 else .5+.48*sin(t*3))-8
            dot(s,(x,height(x),z),.24,gold)
        if j in (11,12,13,14,0,1,2):
            for k in range(32):
                x=-8+k*.5
                s.rod((x,2.34+.34*(k%2),z),(x+.5,2.34+.34*((k+1)%2),z),.046,red)
            s.rod((-8,2.34,z),(8,2.34,z),.045,red)
    for k in range(16):
        x=k-7.5
        if abs(abs(x)-4)>progress(j,p,10)*4:continue
        s.box((x,2.7,0),(.992,.13,1.62),iron,3)
        s.box((x,2.77,0),(.63,.03,.042),white,1)
    if j==12:
        s.box((0,2.9,.38),(.52,.25,.23),gold,3)
        path(s,(0,2.82,.87),(0,5,.87),t,8,.1,gold)
    if j in (1,7,8,14):
        # Cut to the end of a compressed cable. Each rod represents a strand.
        for k in range(37):
            r=.097*sqrt(k)*(1+(.65*(1-p) if j==8 else 0))
            x=r*cos(k*2.4);y=4.57+r*sin(k*2.4)
            s.rod((x,y,1.94),(x,y,4.21),.047,gold if k==0 else steel)
        camera(s,p,(0,4.57,3.95),3.63,.5,.37)
    elif j in (4,5,6):
        target=-8 if j==4 else 16*(p if j==5 else 1-p)-8
        camera(s,p,(target,height(target),0),9.2,.26,.28)
    elif j in (9,10,11,12):camera(s,p,(0,3.58,.39),10.2,.43,.19)
    else:camera(s,p,(0,3.63,0),25.61,1,.26)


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
            s.cyl((x,3.05,z),.3,6.1,stone,1)
            for y in (.32,3.72,5.94):s.cyl((x,y,z),.42,.28,white,1)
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


MODELS={f.__name__:f for f in (foil,twins,pelton,aqueduct,suspension,press,buttress,wind)}


def direct(s,d,t,j,p):
    MODELS[d['model']](s,t,j,p)
    if j in (0,1,4,7,9,10,11) and .06<p<.91:
        s.label=d['scenes'][j][0]
