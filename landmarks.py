"""Shot-specific staging for the four reviewed stories."""
from workshop import environment,steelwork,element,iron,gold,steel,white
from studio import *
import math, random


def camera(s,p,target,radius,angle=.4,high=.28):
    a=angle+.32*(p-.5);r=radius*(1.053-.115*p)
    s.camera((target[0]+sin(a)*r,target[1]+high*r,target[2]+cos(a)*r),target,48)


def district(s):
    rng=random.Random(743)
    for k in range(45):
        x=rng.uniform(-28,28);z=rng.uniform(-24,-7);h=rng.uniform(2,9.7)
        c=rng.choice(['998164','8e6c53','b6a17c','9a897f'])
        s.box((x,h/2,z),(3,h,3),c,1)
        s.box((x,h,z),(3.21,.14,3.21),iron)
        for i in range(5):
            s.box((x-1+.48*i,h*.5,z+1.54),(.19,h-.5,.1),'304047',4)


def empire(s,j,p):
    dock=5<=j<=6
    s.box((0,-.62,0),(96,1.22,84),'0f8399' if dock else '626062',2 if dock else 1)
    district(s)
    if j in (1,2,3,4,5,6,7,8,9,14):
        if dock:
            off=lerp(-9,0,ease(p)) if j==5 else 0
            s.box((off,.28,0),(9,1.09,3.32),'2f4252',3)
            s.box((off,.864,0),(9.1,.13,3.42),'ba5233')
            s.box((off-3.37,1.54,0),(1.69,1.16,2.61),white)
            s.box((off-3.37,1.83,0),(1.72,.31,2.64),'142938',4)
            s.box((0,.28,-5.89),(41,1.07,6.44),'a5937d',1)
        else:
            s.box((0,.04,-4.43),(46,.34,5),'baa88b',1)
            for k in range(21):s.box((-20+k*2,.009,2),(1.15,.024,.156),'f1c363')
            off=lerp(-8,2,ease(.15+.85*p)) if j in (7,14) else 0
            if j in (7,8,9,14,1):
                s.box((off-.44,.86,0),(7.23,.37,2.71),'79402e',1)
                s.box((off+2.68,1.77,0),(1.77,1.83,2.51),'b43323')
                s.box((off+2.7,2.09,0),(1.8,.74,2.56),'123141',4)
                s.box((off+2.68,2.78,0),(1.96,.176,2.8),iron)
                for k in (-1,1):
                    for x in (-3.1,-1.75,2.42):
                        s.cyl((off+x,.615,k*1.322),.622,.39,'14191e',0,rx(pi/2),24)
                        s.cyl((off+x,.615,k*1.526),.28,.076,steel,3,rx(pi/2))
            else:s.box((0,.49,0),(6.4,1,2.9),'877052',1)
        x=off+(.82 if dock else -1.16 if j in (7,8,9,14,1) else 0)
        lift=(5.3 if j==6 else 8.3)*ease(p) if j in (6,9) else 0
        for n in range(2):
            for k in range(4):
                steelwork(s,x,1.31+.46*n+lift,(k-1.5)*.57,5.31,.429,.473,'9c5638' if n else iron,3)
        if j in (6,8,9):
            s.rod((4,0,-3.5),(x,12,0),.144,iron)
            for b in (-1,1):
                s.rod((x,2.99+lift,0),(x+b*1.9,2.01+lift,0),.043,gold)
            s.rod((x,2.99+lift,0),(x,12,0),.039,iron)
            s.cyl((x,3+lift,0),.34,.278,gold,3,rx(pi/2))
        camera(s,p,(x*.74,1.61+lift,.23),15.6 if j in (1,5,7,14) else 10.76,-.53+.17*(j%3),.39)
        return
    tower=[(0,1.58,4.55),(1.58,2.84,3.71),(2.84,4.56,2.82),(4.56,10.6,2.17),(10.6,11.64,1.71),
           (11.64,12.2,1.27),(12.2,12.77,.89)]
    height=2.65+2.6*p if j==10 else 5.25+7.52*p if j==11 else 12.77
    for bot,top,width in tower:
        dy=min(height,top)-bot
        if dy<=0:break
        y=bot+dy/2
        if j in (10,11) and height-top<1.38:
            for i in range(6):
                x=width*(i/5-.5)
                for sign in (-1,1):s.box((x,y,sign*width*.48),(.085,dy,.081),'854027',3)
            for k in range(1+int(dy/.36)):
                s.box((0,bot+k*.36,0),(width,.072,width),'93604a',3)
        else:
            s.box((0,y,0),(width,dy,width),'cfb894',1)
            s.box((0,bot+dy,0),(width+.086,.08,width+.086),'f4d4a8',1)
            for k in range(9):
                x=width*(k-4)/10
                s.box((x,y,0),(width*.058,dy*.94,width+.023),'34434c',4)
                s.box((0,y,x),(width+.023,dy*.94,width*.058),'34434c',4)
            for k in range(1,int(dy/.195)):
                s.box((0,bot+.195*k,0),(width+.052,.026,width+.052),'a48c76',1)
    if j not in (10,11):
        extra=3*(1-ease(p)) if j==12 else 0
        for h,r,dy in [(13.04,.38,.55),(13.68,.277,.83),(14.19,.201,.21),(14.7,.071,1.08)]:
            s.cyl((0,h+extra,0),r,dy,steel,3)
    if j==12:camera(s,p,(0,13.76,.0),7.53,-.49,.29)
    elif j in (10,11):camera(s,p,(0,height-1.25,0),11.4,.53,.41)
    else:camera(s,p,(0,6.83,0),22.9,.51,.158)


def washington(s,j,p):
    environment(s,'land')
    s.box((0,.144,0),(3.77,.33,3.77),'b8a88f',1)
    if j==3:
        s.box((0,.47,0),(2.78*ease(p),.34,2.78*ease(p)),white,1)
    levels={3:0,4:4*ease(p),5:4,6:4+8*ease(p),7:12,8:12,9:12+ease(p),10:13+2*ease(p),11:15+25*ease(p*1.27)}
    rows=levels.get(j,40)
    for k in range(math.ceil(rows)):
        width=1.94-.021*k
        color='e9cca4' if k<12 else 'f0efdf'
        y=.47+k*.327
        for i in range(3):
            dy=1-sat((rows-k)*3-i)
            if dy>=1:continue
            s.box(((i-1)*width/3,y+dy*.9,0),(width*.33,.323,width),color,1)
    if j==5:
        for i in range(3):
            s.box((0,1.8+i*.25,0),(1.31,.245,1.31),'515354',1)
        for a in (-1,1):s.box((a*.855,2.03,0),(.32,.73,1.82),white,1)
        s.box((0,2.03,-.8),(1.41,.73,.32),white,1)
    if rows>39.99:
        s.shape('hip',(0,14.12,0),(1.12,1.54,1.12),white,1)
        s.shape('hip',(0,14.89+(1.44*(1-ease(p)) if j==12 else 0),0),(.146,.205,.146),'afb5ba',3)
        for x in (-.28,.28):s.box((x,13.08,.559),(.141,.18,.04),iron)
    if j in (0,13):camera(s,p,(0,6.75,0),21.8,.32,.061)
    elif j in (1,2,7,8,9,10,14):camera(s,p,(0,4.27,.32),5.98,.44 if j%2 else -.34,.21)
    elif j==12:camera(s,p,(0,15.14,0),2.6,.41,.25)
    elif j==11:camera(s,p,(0,rows*.32,0),7.58,.53,.39)
    else:camera(s,p,(0,.7+rows*.29,0),6.72,-.45,.72)


def special(s,d,t,j,p):
    kind=d['section']
    if kind=='empire':empire(s,j,p)
    elif kind=='obelisk':washington(s,j,p)
    elif kind=='steam':engine(s,t,j,p)
    elif kind=='taj':agra(s,j,p)
    else:raise ValueError('Unrecognized 3D sequence')
    if (j in (1,7,10) or any(k.isdigit() for k in d['scenes'][j][0])) and .06<p<.91:s.label=d['scenes'][j][0]


def engine(s,t,j,p):
    environment(s,'bench')
    a=2*pi*t*.54
    if j==1:a=pi
    if j==5:a=pi*p
    if j==7:a=pi+pi*p
    x=1.9*sin(a);y=3.28+1.9*cos(a)
    h=y+sqrt(6.5**2-x**2)
    for side in (-1,1):
        s.box((side*1.85,9.82,0),(.27,6.72,2.61),steel,3)
        s.box((0,9.82+side*3.38,0),(4.35,.28,2.88),iron,3)
    s.cyl((0,h,0),1.655,1.04,'b9743f')
    for k in (-1,1):s.cyl((0,h+.34*k,0),1.69,.098,iron)
    for k in range(38):
        v=(k*.261+t*1.53)%1
        high=sin(a)>0
        alt=lerp(13 if high else 6.64,h+(.54 if high else -.54),v)
        s.shape('sphere',(-1.49+k%6*.59,alt,.88),(.107,)*3,'a9fcff',5)
    if j<3 or j>=8:
        element(s,['wheel','brass',225,507,270,270,1,0],'spin',1,(pi/2-a)/2.86,0,False,'bench')
        s.rod((0,h,0),(x,y,1.28),.24,steel)
        s.cyl((x,y,1.22),.433,.79,'e25c21',3,rx(pi/2))
        s.cyl((x,y,1.61),.163,.14,iron,3,rx(pi/2),8)
    if 3<=j<8:camera(s,p,(0,9.77,.15),11.53,-.26)
    elif 8<=j<13 or j in (1,14):camera(s,p,(0,3.66,.84),12.97,.19)
    else:camera(s,p,(0,6.53,.4),20.8,.23)


def agra(s,j,p):
    environment(s,'land')
    s.box((0,.32,0),(13.8,.68,8.9),white,1)
    complete=j<3 or j>12
    if j!=3:
        core='98412c' if j<6 else white
        for k in (-1,1):
            s.box((k*3.02,2.52,0),(3.29,3.76,4.05),core,1)
            if j>=6 or j==0:
                s.box((k*3.02,2.52,2.117+(1.91*ease(p) if j==0 else 0)),(3.27,3.76,.17),white,1)
            if j>=9 or complete:
                for b in (-1,1):
                    s.cyl((k*6,3.41,b*3.5),.27,5.46,white,1)
                    for n in range(3):s.cyl((k*6,2.54+n*1.73,b*3.5),.357,.17,white,1)
                    s.shape('sphere',(k*6,6.23,b*3.5),(.62,.8,.62),white,1)
        if j>=5 or complete:
            element(s,['arch','marble',279,583,162,178,1,0],'fit',1,0,0,False,'land')
            s.box((0,4.56,0),(9.48,.39,4.38),white,1)
        if j>=7 or complete:s.cyl((0,5.3,0),1.84,1.11,white,1,N=32)
        if j>=8 or complete:
            s.shape('sphere',(0,6.86,0),(4.3,4.31,4.3),white,1)
            s.shape('cone',(0,8.81,0),(2.38,1.13,2.38),white,1)
            s.cyl((0,9.39,0),.056,.92,gold)
    if 10<=j<=12:
        for i in range(8):
            a=i*pi/4
            s.shape('sphere',(3+.27*cos(a),2.5+.27*sin(a),2.208+(.32*(1-p) if j==12 else 0)),(.38,.16,.05),'574031' if j==11 else 'b44123',1,rz(a))
        camera(s,p,(3,2.5,2.24),2.79,.24)
    elif j in (0,1,2,4,6):camera(s,p,(3.05,2.76,1.85),9.31,.49,.36)
    else:camera(s,p,(0,4.56,0),28,.21)
