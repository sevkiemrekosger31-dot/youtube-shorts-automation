"""Reusable shot design for validated article plans and the hand-reviewed reserves."""
from studio import *
import random

surface={'steel':('748897',3),'brass':('ffb531',3),'copper':('da672e',3),
         'stone':('d0bfa3',1),'brick':('b85834',1),'timber':('ab6d38',1),
         'marble':('f6eed9',1),'glass':('143547',4),'water':('087f9d',2),
         'rubber':('1e242b',0),'slate':('3c4f5b',1)}
gold='ffb422'; iron='3f515b'; white='f7edd6'; steel='a9b7b9'

def environment(s,view):
    rng=random.Random(39)
    if view=='bench':
        s.sky=(.1,.19,.26)
        s.fog=.35
        s.box((0,-.43,0),(48,.8,25),'344957',3)
        for i in range(-12,13):
            s.box((i*2,8,-8),(1.976,19,.6),'243747',1)
            s.box((i*2,12,-7.67),(.058,14,.15),'374c59',3)
            if i%3==0:
                for y in (1.6,2.21,2.82,3.43):
                    s.box((i*2,y,-7.53),(1.44,.18,.1),'162736')
                s.box((i*2,13,-7.51),(3.47,.224,.21),'ffdc99',5)
        for i in [-1,1]:
            s.box((i*9.5,5,-4),(.24,19,.38),iron,3)
            s.box((i*9.5,4,-3.76),(.105,8,.07),'d08c32',5)
    else:
        water=view=='water'
        s.box((0,-.85,0),(170,1.67,167),'135e94' if water else '749547',2 if water else 6)
        if not water:
            s.box((0,-.12,0),(19,.24,11),'beac8e',1)
            for i in range(34):
                x=rng.uniform(-30,30)
                z=rng.uniform(-22,-9.8)
                h=rng.uniform(1.6,3.4)
                s.cyl((x,h/3,z),.17,h*.88,'754c30',1,N=8)
                s.shape('rock',(x,h*.77,z),(1.72,h*.79,1.82),rng.choice(['446e31','3d7144','7d923c']),6)
        if water:
            # Background land and shore make the river/bay legible instead of a blue void.
            for i in range(15):
                x=-64+i*9
                z=-28-4*sin(i*.85)
                s.shape('rock',(x,-1.1,z),(13,4.8+rng.random()*5,11),'a99b70',1)
                s.shape('rock',(x,1.4,z-1),(13,3.8+rng.random()*4,10),'72945a',6)
                for k in range(5):
                    xx=x+rng.uniform(-4,4);zz=z+rng.uniform(-1.4,1.4)
                    yy=2.35+rng.uniform(-.2,.35);hh=rng.uniform(.32,.77)
                    s.shape('cone',(xx,yy+hh*.5,zz),(.48,hh,.48),'38735d',6)
        for i in range(22):
            s.shape('rock',(rng.uniform(-55,55),-2,rng.uniform(-65,-35)),
                    (rng.uniform(17,42),rng.uniform(8,24),rng.uniform(12,20)),'4c7866',6)


def steelwork(s,x,y,z,w,h,d,c,m):
    b=max(.025,min(w,h)*.145)
    if w>=h:
        for k in (-1,1):s.box((x,y+k*(h-b)/2,z),(w,b,d),c,m)
        s.box((x,y,z),(w,h,d*.28),c,m)
    else:
        for k in (-1,1):s.box((x+k*(w-b)/2,y,z),(b,h,d),c,m)
        s.box((x,y,z),(w,h,d*.28),c,m)


def element(s,part,op,u,t,index,hot,view):
    shape,mat,left,top,ww,hh,n,dx=part
    c,m=surface[mat]
    x=(left+ww/2-360+index*dx)/45
    y=(790-top-hh/2)/45
    w,h=abs(ww)/45,hh/45
    r=min(w,h)
    front=1.25 if view!='bench' else .42
    z=0
    depth=min(2*front,max(.3,w*.72,h*.24))
    if shape in ('window','panel','wire','piston','gear','wheel','disc','blade','tube'):z=front+.12
    if shape in ('block','truss','arch'):depth=front*2
    if shape=='window':depth=.127
    if mat=='glass' and shape=='panel':depth=.175
    if shape in ('gear','wheel','blade','disc'):depth=min(.58,.22*r)
    if u<=.00001:return
    if u<1:
        if op in ('lower','stack'):y+=(1-u)*min(4.2,2.3+h*.45)
        elif op=='lift':y-=(1-u)*min(3.1,1.9+h*.32)
        elif op=='raise':y-=h*(1-u)/2;h*=u
        elif op=='slide':x-=4*(1-u)
        else:z+=2.4*(1-u)
    if shape in ('block','beam','panel','window'):
        rot=I
        if op=='swing':
            a=.56*(1-cos(t*2.63))
            x+=w*(cos(a)-1)/2;z+=w*sin(a)/2;rot=ry(-a)
        if shape=='beam' and op!='swing':
            steelwork(s,x,y,z,w,h,depth,c,m)
        else:
            s.box((x,y,z),(w,h,depth),c,m,rot)
            if shape=='window':
                s.box((x,y,z+.074),(.049,h,.059),steel,3)
                for k in range(max(1,min(int(h/.49),15))):
                    s.box((x,y-h*.5+h*(k+.5)/max(1,min(int(h/.49),15)),z+.079),(w,.036,.06),iron)
            if shape=='block' and mat in ('marble','stone','brick','timber'):
                rows=min(14,int(h/.34))
                for k in range(1,rows):
                    s.box((x,y-h/2+k*h/rows,z+depth/2),(w,.013,.015),'877464',1)
                if w>.5:
                    s.box((x,y+h/2,z),(w+.09,.069,depth+.13),c,m)
    elif shape=='arch':
        a=min(w/2,h*.75);b=w*.105;leg=h-a
        for k in (-1,1):
            s.box((x+k*(w-b)*.5,y-a*.5,z),(b,leg,depth),c,m)
        for i in range(21):
            ang=pi*(i+.5)/21
            s.box((x+(w-b)*.5*cos(ang),y+h*.5-a+(a-b*.5)*sin(ang),z),
                (b,.157*w*.5,depth),c,m,rz(ang))
    elif shape=='dome':
        for k in range(15):
            radius=.5*w*sqrt(1-((k+.5)/15)**2)
            s.cyl((x,y-h/2+h*(k+.5)/15,z),radius,h/14.68,c,m,N=32)
        s.cyl((x,y-h/2,z),.52*w,.08,gold)
    elif shape=='roof':s.shape('hip',(x,y,z),(w,h,max(.32,min(3,w*.88))),c,m)
    elif shape=='truss':
        for a in (-1,1):s.box((x,y+a*h/2,z),(w,.087,.197),c,m)
        segments=max(2,min(18,round(w/h*1.5)))
        for k in range(segments):
            s.rod((x-w/2+k*w/segments,y+(-1)**k*h/2,z),(x-w/2+(k+1)*w/segments,y-(-1)**k*h/2,z),.061,c,m)
    elif shape in ('cable','wire','tube'):
        if shape=='tube':
            a,b=((x-w/2,y,z),(x+w/2,y,z)) if w>=h else ((x,y+h/2,z),(x,y-h/2,z))
            radius=r*.50
        else:
            a,b=(x-ww/90,y+h/2,z),(x+ww/90,y-h/2,z)
            radius=.065 if shape=='cable' else .043
        s.rod(a,b,radius,c,m,16)
        for frac in (0,.97):s.rod(blend(a,b,frac),blend(a,b,frac+.03),radius*1.34,steel)
        if op in ('flow','trace'):
            for j in range(6):
                q=(j/6+t*.57)%1
                pos=blend(a,b,q)
                s.shape('sphere',(pos[0],pos[1],pos[2]+radius),(radius*1.11,)*3,'67ecff',5)
    elif shape in ('wheel','gear','disc','blade'):
        ang=t*2.86*(-1 if int(left/55)%2 else 1) if op=='spin' else 0
        if shape in ('gear','disc'):
            s.cyl((x,y,z),r*(.415 if shape=='gear' else .5),depth,c,m,rx(pi/2),40)
        if shape=='wheel':
            for k in range(36):
                a=k*pi/18+ang
                s.box((x+.453*r*cos(a),y+.453*r*sin(a),z),(.096*r,.086*r,depth),c,m,rz(a))
        if shape=='gear':
            for k in range(16):
                a=k*pi/8+ang
                s.box((x+.442*r*cos(a),y+.442*r*sin(a),z),(.12*r,.089*r,depth),c,m,rz(a))
        for k in range(3 if shape=='blade' else 6):
            a=k*pi/(1.5 if shape=='blade' else 3)+ang
            s.box((x+.23*r*cos(a),y+.23*r*sin(a),z+depth*.35),(.46*r,(.126 if shape=='blade' else .043)*r,depth*.49),c if shape!='disc' else iron,m,rz(a))
        s.cyl((x,y,z),r*.131,depth*1.53,steel,3,rx(pi/2))
        s.cyl((x,y,z+.85*depth),r*.063,depth*.31,iron,3,rx(pi/2),6)
        s.cyl((x+.345*r*cos(ang),y+.345*r*sin(ang),z+depth*.59),r*.046,depth*.31,gold,3,rx(pi/2))
    elif shape=='piston':
        for k in (-1,1):
            s.box((x+k*w*.485,y,z),(.056*w,h,.48*w),steel,3)
        y0=y+.299*h*sin(4*t) if op=='pump' else y
        s.cyl((x,y0,z),.46*w,.24*h,c,m)
        for k in (-1,1):s.cyl((x,y0+k*.071*h,z),.47*w,.017*h,iron)
        s.cyl((x,y0-.421*h,z),.106*w,.68*h,steel)
    if hot and op in ('trace','reveal'):
        # An actual moving tracer that follows the axis of the featured geometry.
        for k in range(5):
            q=(t*.55+k*.2)%1
            pos=(x+w*(q-.5),y,z+depth*.56+.05) if w>=h else (x,y+h*(q-.5),z+depth*.56+.05)
            s.shape('sphere',pos,(.115,)*3,'ffbd35',5)


def construct(s,d,t,j,p,action_phase=None):
    if d['section']=='study':
        from demonstrations import direct
        return direct(s,d,t,j,p)
    if d['section']!='sequence':
        from landmarks import special
        return special(s,d,t,j,p)
    view=d['view'];environment(s,view)
    steps=d['steps'];focus=d['focus']
    final=len(d['scenes'])-2
    finished=j<3 or j>=final
    here=focus if finished else j-3
    item=steps[here]
    mode=d['shot_plan'][j-3][0] if not finished else 'establish'
    u0=p if action_phase is None else action_phase
    current=item[1] if type(item[1]) is int else here
    fx,fy,W,H,n,dx=steps[current][1][2:]
    x=(fx+.5*W+(n-1)*dx*.5-360)/45;y=(790-fy-.5*H)/45
    size=max((abs(W)+(n-1)*dx)/45,H/62)
    for i,row in enumerate(steps):
        if not finished and i>here:break
        if type(row[1]) is int:continue
        # Section inserts expose a real model part, not an unrelated illustration.
        if not finished and mode=='section' and i!=current and not any(
                max(min(q[2],q[2]+q[4]),min(fx,fx+W)-35)
                <= min(max(q[2],q[2]+q[4])+(q[6]-1)*q[7],max(fx,fx+W)+35)
                for q in row[1:]):
            # Keep nearby support/context, suppress remote geometry that can obscure the cutaway.
            continue
        act=item[0] if i==current else row[0]
        if i!=current:
            for change in steps[i+1:(len(steps) if finished else here+1)]:
                if change[1]==i and change[0] in ('spin','pump','swing','flow'):act=change[0]
        for k,part in enumerate(row[1:]):
            for l in range(part[6]):
                u=ease((u0-.035*k-.12*l/part[6])/.82) if i==here and not finished else 1
                element(s,part,act if not k else 'fit',u,t,l,i==current,view)
    allparts=[a for row in steps if type(row[1]) is list for a in row[1:]]
    left=min(min(a[2],a[2]+a[4]) for a in allparts)
    right=max(max(a[2],a[2]+a[4])+(a[6]-1)*a[7] for a in allparts)
    top=min(a[3] for a in allparts);base=max(a[3]+a[5] for a in allparts)
    world=((left+right-720)/90,(1580-top-base)/90-.44,0)
    broad=max((right-left)/45*2.53,(base-top)/45*1.56,12.4)
    tight=max(6.4,min(broad,3.15*size+3))
    amount={0:.16+.39*p,1:.94,2:.12,final:.03,final+1:.55+.42*ease(p)}.get(j,
        {'establish':.12,'follow':.61,'detail':.96,'section':1.,'overhead':.33}[mode])
    center=blend(world,(x,y-.13,.85),amount)
    dist=lerp(broad,tight,amount)+.6*(1-p)
    # Distinct camera grammar: wide geographic context, tracking, close technical insert,
    # side-on inspection and a high view of the actual spatial arrangement.
    a=([.38,-.25,.18,-.42,.2][j%5]+.30*(p-.5))
    elev=.20+.08*sin(j*.92+p)
    if not finished:
        if mode=='overhead':elev=1.42; a=.22+.26*p
        elif mode=='section':a=.09*(p-.5);elev=.12;dist*=.9
        elif mode=='detail':a=.32+.22*p;elev=.24;dist*=.9
        elif mode=='follow':a=-.35+.5*ease(p)
        else:a=.57-.23*p;elev=.45
    s.camera((center[0]+sin(a)*dist,center[1]+dist*elev,cos(a)*dist+center[2]),center,48)
    label=d['scenes'][j][0]
    if (j in (1,7,10) or any(c.isdigit() for c in label)) and .08<p<.91:s.label=label

