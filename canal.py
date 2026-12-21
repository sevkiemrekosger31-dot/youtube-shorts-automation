"""Original Panama model. Coordinate origin is the lower waterline. Upstream is -Z."""
from studio import *
import random

WHITE='fff4da'; DARK='182a37'; RED='ef3820'; GOLD='ffb11e'; IRON='495965'; CONCRETE='c9c3ad'
CARGO=['bd3524','e7a32e','076573','ec6222','0d425c','99b4ac','942f21','19838a','ffbe45']


def ship(s,z,y,roll=0):
    # The waterline, deck and cargo all share one rigid transform.
    ca,sa=cos(roll),sin(roll)
    def part(p,size,c,m=0,r=I,kind='box'):
        x,h,d=p
        s.shape(kind,(ca*x-sa*h,y+sa*x+ca*h,z+d),size,c,m,mul(rz(roll),r) if roll else r)
    for h,b,w,l,col in [(-.45,1.6,5.42,14.75,'982612'),(.4,.38,5.53,14.94,RED),
                        (1.10,1.05,5.59,15.03,DARK),(1.64,.07,5.61,15.04,'efc884'),(1.70,.07,5.47,14.9,'475764')]:
        part((0,h,0),(w,b,l),col,0,kind='hull')
    for side in (-1,1):
        for j in range(5):
            part((side*2.798,.55+j*.135,3.9),(.025,.045,.19 if j%2 else .35),WHITE)
        for j in range(12):
            part((side*2.7,1.85,-3.35+j*.73),(.036,.25,.036),WHITE)
        part((side*2.7,1.98,.7),(.04,.04,8.4),WHITE)
        for j in range(6):
            part((side*2.791,1.42,-3.22+j*1.28),(.04,.135,.26),'080f18')
    for j in range(5):
        for i in range(5):
            height=1+int((j*2+i*3)%7!=1)+int(j in (1,2,3) and i in (1,2,3))
            if j==0 and i in (0,4):continue
            for k in range(height):
                x,h,d=(i-2)*1.008,2.197+k*.93,-4.35+j*1.938
                c=CARGO[(i*7+j*4+k*2)%9]
                part((x,h,d),(.964,.897,1.885),c)
                if k==height-1:
                    for off in (-.35,-.175,0,.175,.35):
                        part((x+off,h+.46,d),(.039,.027,1.76),c)
                if j in (0,4) or k==height-1:
                    for off in (-.33,-.08,.08,.33):
                        part((x+off,h,d-.954),(.032,.82,.032),'8f9689',3)
                if i in (0,4):
                    for n in range(8):
                        part((x+(-.493 if i==0 else .493),h,d-.77+n*.215),(.037,.835,.05),c)
    for j in range(3):
        part((0,2.14+j*.715,5.28),(3.43,.7,1.58),WHITE)
        part((0,2.46+j*.715,5.28),(3.78,.086,1.82),'e7d2b3')
        for i in range(7):
            part(((i-3)*.414,2.2+j*.715,5.28),(.233,.23,1.60),'103047',4)
    part((0,4.32,5.15),(4.9,.82,1.85),WHITE)
    for i in range(13):
        part(((i-6)*.365,4.43,5.15),(.31,.4,1.87),'0a283d',4)
    part((0,4.8,5.15),(5.07,.13,2.04),WHITE)
    for i in (-1,1):
        part((i*1.3,5.24,5.65),(.52,.52,.52),WHITE,0,kind='sphere')
        part((i*2,2.61,5.6),(.62,.62,1.48),'ff6524',0,kind='rock')
    part((0,5.68,5),(.108,1.74,.108),WHITE)
    for a in (5.24,5.9,6.38):part((0,a,5),(1.23 if a<6 else .69,.063,.065),WHITE)
    part((0,3.11,6.67),(1.1,2.81,.71),RED)
    part((0,4.35,6.67),(1.12,.58,.75),DARK)
    part((0,2.48,-6.61),(.085,1.54,.085),WHITE)
    part((0,2.97,-6.61),(.82,.07,.07),WHITE)


def gate(s,z,level,u,lit=False):
    # Both leaves swing toward the high side, folding into the side recesses.
    a=lerp(.319,pi/2,ease(u))
    top=level+1.02
    for side in [-1,1]:
        c=cos(a);f=sin(a)
        def bit(x,h,w,b,d,col,m=3,offset=0):
            s.box((side*(4.07-x*c)+side*f*offset,top+h,z-x*f+c*offset),(w,b,d),col,m,ry(-side*a))
        bit(2.145,-3.91,4.29,7.7,.45,'444e4e')
        for j in range(10):
            bit(2.145,-.43-.77*j,4.29,.12,.64,'8c8170')
        for j in range(6):
            bit(.15+j*.80,-3.85,.126,7.7,.69,'615f51')
        bit(2.145,-.031,4.29,.16,.79,GOLD if lit else 'bf7124',0)
        for i in range(9):
            bit(.12+i*.506,.29,.043,.6,.04,'ffe6ae',0,-.295)
        bit(2.14,.571,4.25,.046,.045,'ffcf56',0,-.295)
        s.cyl((side*4.07,top-3.7,z),.29,8.05,IRON)
        s.cyl((side*4.07,top+.34,z),.37,.21,GOLD,0)
        if lit:
            bit(2.145,.104,4.24,.098,.51,'ffd341',5)


def water(s,h,z1,z2,w=8):
    s.box((0,h-5,(z1+z2)/2),(w,10,z2-z1),'047e91',2)


def landscape(s,t):
    rng=random.Random(354)
    u=rng.uniform
    for k in (-1,1):
        s.box((k*22,0,-16),(30,2,244),'6f9b46',6)
        for i in range(32):
            h=u(4,21)
            s.shape('rock',(k*u(42,65),-4,u(-120,64)),(u(23,53),h*2,u(20,53)),'376f54',6)
        for i in range(86):
            x,z=k*u(10,24),u(-69,38)
            a=u(1.9,4.6)
            s.shape('rock',(x,1.55+a*.23,z),(a*1.4,a*1.4,a*1.4),rng.choice(['2f6b40','477939','255c3c','83a536']),6)
        for i in range(12):
            x,z=k*u(9,12),-52+i*7.53
            h=u(4,7)
            s.cyl((x,1+h*.5,z),.108,h,'80623b',1,N=8)
            for j in range(7):
                rot=j*2*pi/7
                s.shape('rock',(x+cos(rot)*.8,1+h+u(-.15,.2),z-sin(rot)*.8),(2.5,.27,.65),
                     '76a337' if j%2 else '387c34',0,mul(ry(rot),rz(u(-.46,.29))))
    for k in [-1,1]:
        water(s,0,52,194,70) if k==1 else water(s,7.2,-180,-82,70)
        for i in range(18):
            x=u(-47,47)
            s.shape('rock',(x,0,k*u(68,97)),(u(15,39),u(18,47),u(17,40)),rng.choice(['285d55','498364','275747']),6)
    for z,h in [(-17,5.25),(9,1.63),(-41,8.85)]:
        x=-6.47
        s.box((x,h+1.03,z),(2.98,2.13,4.43),'f3d6a6',1)
        for i in range(7):
            s.box((x,h+1.29,z+(.53*i-1.62)),(3.02,.96,.398),'24404d',4)
        for i in [-1,1]:
            s.box((x+i*.59,h+1.32,z),(1.06,.87,4.47),'24404d',4)
        s.shape('hip',(x,h+2.61,z),(3.51,1.24,5.21),'c14d32')
        s.cyl((x,h+3.82,z),.048,2.7,WHITE)


def surface(s,t,j,p,cue):
    lift=1 if j>=12 else ease((p-.19)/.73) if j==11 else ease((p-.1)/.95) if j==0 else 0
    h=3.6*lift

    behind=1 if j==3 else 1-ease((p-.045)/max(.25,cue('shut',.38))) if j==4 else 0
    ahead=ease((p-min(.48,cue('swing',.42)))/.47) if j==12 else 1 if j>=13 else .35*ease((p-.15)/.28) if j==2 else 0
    z=0
    if j==3:z=lerp(18,0,ease((p-.46)/.54))
    if j==13:z=-17*ease(p*.8)
    if j==14:z=-17*ease(.8)-10*ease(p)
    landscape(s,t)
    s.lightcenter=(0,2,-12 if j>=12 or j in (1,2) else 0)
    s.extent=31
    # Separate water surfaces terminate on the V, so no high-water triangles leak through.
    for side in (-1,1):
        for i in range(10):
            q=(i+.5)*.40
            end=-13.3+q*.33
            s.box((side*q,-1.4,(-37.37+end)/2),(.404,10,end+37.37),'087b89',2)
    for side in (-1,1):
        for i in range(10):
            x=(i+.5)*.40
            end=10.66+x*.33
            s.box((side*x,h-5,(-13.4+end)/2),(.404,10,end+13.4),'047e91',2)
    water(s,0,10.59,158)
    for side in (-1,1):
        for i in range(10):
            x=(i+.5)*.40
            end=-37.34+x*.33
            s.box((side*x,2.2,(-168+end)/2),(.404,10,end+168),'087b89',2)
    for side in (-1,1):
        for i in range(31):
            x=side*6.04;zz=31.5-i*3
            height=1.6 if zz>12 else 5.22 if zz>-36 else 8.82
            rise=0 if j!=3 else 10*(1-ease(p*3.2-.047*max(0,i-5)))
            if zz>12:rise=0
            y=height-rise
            s.box((x,y-6.5,zz),(4.08,13,2.989),('bfb5a1' if i%2 else 'c9bfa9'),1)
            s.box((x,y+.074,zz),(4.14,.15,2.994),'e9d8b6',1)
            s.box((side*6.2,y+.16,zz),(2.14,.051,3.01),'4a5556',1)
            for k in (5.32,7.08):s.box((side*k,y+.21,zz),(.065,.104,3.01),IRON,3)
            s.box((side*4.2,y+.17,zz),(.18,.074,2.99),'ffba28')
            if not i%2:
                s.box((side*3.987,y-3.54,zz),(.145,6.55,.39),'3b3931')
                s.cyl((side*4.59,y+.4,zz),.174,.49,DARK)
                s.cyl((side*4.59,y+.66,zz),.239,.08,GOLD,0)
            if i%4==1:
                s.cyl((side*7.73,y+1.56,zz),.059,3.1,'484338',N=8)
                s.box((side*7.5,y+3,zz),(.77,.22,.28),WHITE)
            if side==-1 and -9<zz<6:
                for n in range(15):
                    s.box((-3.979,y-.5-n*.33,zz+.9),(.055,.081,.49 if n%3==0 else .23),WHITE,5)
    gate(s,-36,7.2,0)
    gate(s,-12,3.6,ahead)
    gate(s,12,0,behind,j==4 and p>.63)
    ship(s,z,h+.023*sin(3.2*t),.005*sin(t*3))
    if j==0:
        s.camera(blend((2.45,7.8,-18.5),(8.4,21,-22),ease(p)),(0,h+1.72,-2),50)
    elif j==1:
        if p<.38:
            s.camera((13-7*p,31,-1+24*p),(0,1.7,-11),56)
            s.label='PANAMA CANAL'
        else:
            q=(p-.38)/.62
            s.camera((1.68,6.95-4.32*q,-3.48-3.54*q),(0,2.5,-12),52)
    elif j==2:
        s.camera((1.47-3.41*p,4.54-.64*p,-6.38-.43*p),(0,2.5,-12.5),57)
        # A brief, explicitly hypothetical surge, then reset to the construction site.
        q=ease((p-.32)/.63)
        if q>0:
            rng=random.Random(11)
            for n in range(284):
                x=rng.uniform(-3.4,3.4)*(.34+.66*q)
                a=rng.uniform(.01,.048)
                w=q*(1.8+rng.random()*2.72)
                s.shape('rock',(x,3.21+.37*sin(.79*w)+rng.random()*.77,-12.9+w),(1.82*a,1.73*a,3.17*a),WHITE if n%3==0 else '26b5cf',2)
            s.shape('rushing',(0,3.57,-13+q*3.28),(6.45,1,6.55*q),'08889b',7)
            s.label='WHAT IF?'
    elif j==3:s.camera((9.6-7*p,23+6*p,22-11*p),(0,1.2,3),54)
    elif j==4:s.camera((5-5*p,12+5*p,19-7*p),(0,1,11),54)
    elif j==5:
        if p<.56:s.camera((2+6*p,32-12*p,11),(0,1,0),59)
        else:
            q=ease((p-.56)/.44)
            s.camera((1.5-3.6*q,8-5.25*q,-8.45),(-4,1.95,-7.6),57)
    elif j==11:s.camera((1.68,3.76+1.04*p,-11.72),(-1.24,2.22+1.31*p,-6.76),61)
    elif j==12:s.camera((2.71-3.3*p,17.45-1*p,-6.25),(0,3.86,-13.25),61)
    elif j==13:s.camera((-6+10*p,12.4+1*p,-21+z*.64),(0,5.05,z-2.5),50)
    elif j==14:s.camera((5.6+7*p,14+18*p,z+12),(0,5.7,z-6),56)


def tunnel(s,z,length,r=2.68,cut=False):
    # Annular concrete liner. The missing side in the valve view exposes the sluice.
    for i in range(48):
        a=(i+.5)*pi/24
        if cut and cos(a)>.04:continue
        for rad,depth,c in [(r+.465,.96,'79796f'),(r+.09,.20,'c7bdab')]:
            s.box((rad*cos(a),rad*sin(a),z),(depth,rad*.135,length),c,1,rz(a))
        if not i%2:
            s.cyl((r*1.10*cos(a),r*1.10*sin(a),z+length/2+.041),.074,.123,IRON,3,rx(pi/2),8)
    for dz in [-length/2,length/2]:
        for i in range(24):
            a=(i+.5)*pi/12
            if cut and cos(a)>.04:continue
            rad=r+.36
            s.box((rad*cos(a),rad*sin(a),z+dz),(1.03,rad*.271,.061),'d08729',3,rz(a))


def valve(s,amount):
    y=5.9*amount
    for i in (-1,1):
        s.box((0,.8,i*.82),(.52,9.1,.32),'313c43',3)
        s.box((i*2.81,1.81,0),(.56,10.47,.64),'4d5e61',3)
        s.cyl((i*1.37,4.88+y,.0),.112,4.4,'acb5b0')
    s.box((0,0+y,0),(5.61,5.76,.37),'d95311',3)
    for i in range(7):
        s.box((0,-2.71+i*.86+y,0),(5.67,.147,.63),'ff9930')
        for k in [-2.46,2.46]:
            s.cyl((k,-2.66+i*.86+y,.35),.083,.09,'c4b9a1',3,rx(pi/2),8)
    s.box((0,y-2.86,0),(5.68,.21,.70),GOLD)


def detail(s,t,j,p,cue):
    s.sky=(.1,.25,.31);s.fog=.48
    s.lightcenter=(0,0,0);s.extent=13;s.sun=(.49,.85,.76)
    if j in (6,7):
        for k in [-1,1]:
            s.box((k*7.68,0,-6),(8,26,16),'b6aa92',1)
            s.box((0,k*7.68,-6),(7.36,8,16),'c3b69f',1)
        for z in (-14,-10,-6,-2,2):tunnel(s,z,3.98)
        s.box((0,0,-16.36),(12,12,.5),'132536')
        for i in range(12):
            z=-15+1.55*i
            s.box((0,2.42,z),(1.06,.125,.31),'ffde8f',5)
            for side in (-1,1):
                s.box((2.49*side,.0,z),(.096,.056,1.58),'ffa331',5)
        if j==6:
            for k in (-1,1):
                s.box((k*(5.6+6.72*ease(p*1.43)),0,4.43),(11.18,23,.72),'c3b9a6',1)
                for i in range(14):
                    s.box((k*(5.6+6.75*ease(p*1.43)),-7+i,4.8),(11.18,.028,.07),'756c60')
            s.camera((4.74-3.57*p,2.8-2*p,16.9-4.98*p),(0,0,3),54)
        else:
            s.camera((1.13-1.48*p,.78-.95*p,12-16*ease(p)),(0,0,-14),62)
            if .09<p<.79:s.label='18 FT ACROSS'
    elif j==8:
        q=ease((p-.091)/.43)
        tunnel(s,-5.32,9.56,cut=True);tunnel(s,5.32,9.56,cut=True)
        s.box((-4,0,0),(1.3,18,26),'37444a',1)
        s.box((0,-3.95,0),(7.8,2.2,26),'a99777',1)
        # Slide gate rises, revealing the upstream water in the open section.
        valve(s,q)
        z=ease((p-.15)/.76)*10
        s.box((-.88,-.64,-5.2),(2.88,3.94,9.68),'067792',2)
        s.box((-.88,-2.55+1.33*q,z/2),(2.86,.03+2.68*q,z),'0887a4',2)
        for i in range(42):
            x=-1.94+(i*31%19)*.143
            u=(-10+((i*.846+13*t)%20))
            if u>z-.24:continue
            h=-1.94+(i%6)*.66
            if u>-.4 and h>-.1:continue
            s.shape('sphere',(x,h,u),(.105,.092,.6),'7beaff',5)
        s.camera((8.4+4.9*p,2.83,7.4-6.11*p),(0,1.1-1.35*p,-1.1+p*3.05),57)
    elif j==9:
        # Hypothetical concentrated jet. The next shot shows the actual design.
        s.sun=(-.6,.9,-.32);s.sky=(.17,.56,.76)
        s.box((0,-4.8,0),(34,1,42),'747b73',1)
        s.box((-5.7,1,0),(2,15,42),'9f9179',1)
        s.box((-2,-2.28,0),(5.27,4.55,34),'0c7487',2)
        s.cyl((1,-4.18,1),1.1,.39,IRON)
        s.cyl((1,-3.95,1),.91,.13,DARK)
        q=ease((p-.10)/.33)
        ship(s,0,.74*q+.24*sin(p*14),-.24*q*sin(9*p))
        for i in range(93):
            v=((i*17.329+t*1.9)%1);a=i*7.31
            w=(.43+.56*v)
            s.shape('sphere',(1+w*sin(a),-3.87+q*(4.6*v),1+w*cos(a)),(.21,.85,.21),
                    'd1fcff' if i%3==0 else '42a8d0',5)
        s.camera((15-2*p,3.45+2*p,-9+7*p),(0,-.08,0),58)
        s.label='ONE JET?'
    else:
        s.sun=(-.32,.58,.71)
        s.box((0,-1.35,0),(30,1.1,31),'293237',1)
        for side in (-1,1):
            s.cyl((side*4.68,0,0),.74,23,'056178',3,rx(pi/2))
            for k in range(6):s.cyl((side*4.68,0,-10+4*k),.83,.157,GOLD,3,rx(pi/2))
        for i in range(20):
            z=i-9.5
            q=ease((p-.015*i)/.34)
            if i%2:s.cyl((-.387,0,z),.286,8.32,IRON,3,rz(pi/2))
            else:s.cyl((.387,0,z),.286,8.32,IRON,3,rz(pi/2))
            for k in range(5):
                x=(k-2)*1.668
                s.cyl((x,.39,z),.268,.67,'728b93',3,N=12)
                s.cyl((x,.68,z),.32,.13,GOLD,3,N=12)
                s.cyl((x,.765,z),.217,.05,'144467',0,N=12)
                h=q*(1+.42*sin(8*t+i*7+k))
                s.cyl((x,.795+h*.5,z),.162,h,'16bde4',2,N=8)
                s.shape('rock',(x,.84+h,z),(.308,.19,.308),'89f5ff',5)
        q=ease(p*1.33)
        s.camera(blend((3.91,4.82,7),(2.3,21,3.2),q),(-.4,0,4.21*(1-q)),56)
        if p>cue('hundred',.6)-.08:s.label='100 OPENINGS'
