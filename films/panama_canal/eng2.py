"""Models of the Panama Canal. Meters, z above sea level.
Locks: x along the canal (0 = Atlantic end of the steps, plus = toward the lake), y across it, camera on the minus side.
Cut: y along the canal (away from the camera), x across it, the slice is the plane y = 0.
Valley: the Chagres valley with the dam, heights stretched six times."""
from eng import *
import eng
FT=.3048
P.update(rock=hx('#8b857b'),clay=hx('#96593d'),clay2=hx('#6f4030'),deep=hx('#453a3b'),soil=hx('#8a6a4a'),jung=hx('#4f6a45'),mud=hx('#6d5a48'),con=hx('#cfc4b1'),gold=hx('#ffcf5c'),silver=hx('#c9d3d6'),wood=hx('#b98a55'))
C_=lambda a,b,k: mixc(hx(a) if isinstance(a,str) else a,hx(b) if isinstance(b,str) else b,k)
LV=85*FT; STEP=LV/3; CP=330.                                   # lake level, lift per step, length of one step with its gates
HL,CW=110*FT/2,60*FT/2; LY=CW+HL                               # half lane, half center wall, lane axis
YO=CW+2*HL                                                     # inner face of the side walls
top_=lambda i:(i+1)*STEP+7*FT if i<3 else LV+7*FT
flo=lambda i:top_(min(max(i,0),2))-81*FT
class Cam(Cam):
    """camera that can stretch heights: vz"""
    vz=1.
    def zz(s,v):
        v=np.asarray(v,float)
        if s.vz==1: return v
        v=v.copy(); v[...,2]=v[...,2]*s.vz; return v
    def pj(s,v): v=s.zz(v); q=(v-s.pos)@s.R.T; d=np.maximum(q[...,2],1.); k=s.f/d; return np.stack([s.cx+q[...,0]*k,s.cy-q[...,1]*k],-1)
    def sc(s,pt): return s.f/max(1.,float((s.zz(np.array(pt,float))-s.pos)@s.R[2]))
    @property
    def eye(s): return s.pos/np.array([1,1,s.vz]) if s.vz!=1 else s.pos
def dep(cam,p): return ((cam.zz(p) if hasattr(cam,'zz') else np.asarray(p,float))-cam.pos)@cam.R[2]
def clipnear(cam,A,B,d=8.):
    a,b=float(dep(cam,A)),float(dep(cam,B))
    if a<d and b<d: return None
    A,B=np.array(A,float),np.array(B,float)
    if a<d: A=A+(B-A)*((d-a)/(b-a))
    elif b<d: B=B+(A-B)*((d-b)/(a-b))
    return A,B
def poly3(cam,V,d=8.):
    V=np.asarray(V,float); D=dep(cam,V)
    if D.min()>=d: return cam.pj(V)
    if D.max()<d: return None
    o=[]; n=len(V)
    for i in range(n):
        j=(i+1)%n
        if D[i]>=d: o.append(V[i])
        if (D[i]>=d)!=(D[j]>=d): o.append(V[i]+(V[j]-V[i])*((d-D[i])/(D[j]-D[i])))
    return cam.pj(np.array(o)) if len(o)>2 else None
def p3(x,cam,V,fill,a=1.,hatch=0,**k):
    v=poly3(cam,V)
    if v is None: return None
    x.poly(v,fill,a,**k)
    if hatch: x.hatch([tuple(q) for q in v.tolist()],gap=hatch,a=.55*a,w=1.7)
    return v
def l3(x,cam,A,B,col='txt',w=2,a=1.,dash=None):
    r=clipnear(cam,A,B)
    if r is None: return
    p,q=cam.pj(r[0]),cam.pj(r[1]); x.line(p[0],p[1],q[0],q[1],col,w,a,dash)
def pl3(x,cam,pts,col='txt',w=2,a=1.):
    q=np.asarray(pts,float); q=q[dep(cam,q)>8]
    if len(q)>1: x.poly(cam.pj(q),None,stroke=col,w=w,close=False,sa=a)
class Keys3:
    """camera keyframes: (t, x, y, z, yaw, pitch, dist, cx, cy)"""
    def __init__(s,k): a=np.array(k,float); a[:,6]=np.log(a[:,6]); s.i=PchipInterpolator(a[:,0],a[:,1:]); s.a,s.b=a[0,0],a[-1,0]
    def __call__(s,t,f=1700,vz=1.): X,Y,Z,y,p,d,cx,cy=s.i(cl(t,s.a,s.b)); c=Cam((X,Y,Z*vz),y,p,math.exp(d),f,cx,cy); c.vz=vz; return c
def K3(t,*k,vz=1.): return Keys3(k)(t,vz=vz)
def grp(x,a,f):
    if a<=.003: return
    if a>=.999: f(); return
    x.c.push_group(); f(); x.c.pop_group_to_source(); x.c.paint_with_alpha(a)
HZ={'dusk':'#dba468','night':'#2a4c60','day':'#e0b988','somb':'#4a5456'}
SKY['somb']=[(0,'#12181d'),(.7,'#2c3538'),(1,'#4a5456')]
WCOL={'dusk':('#b9a583','#2c6f86','#1b5570'),'night':('#27465a','#143a52','#0d2a3e'),'somb':('#59686c','#2f454f','#22343d')}
def backdrop(x,cam,kind='dusk',ground='#5c6a4c',hills=True,seed=3):
    """sky, far hills, flat ground to the horizon"""
    c=x.c; hor=horizon(cam); g=C.LinearGradient(0,min(hor-900,0) if hor>200 else hor-900,0,hor)
    for o,q in SKY[kind]: g.add_color_stop_rgb(o,*hx(q))
    c.set_source(g); c.paint(); hz=hx(HZ[kind])
    if kind=='night':
        for a,b,r in eng._st: x.circ(a*W,b*hor*.85,r*1.5+.4,'txt',.15+.5*r)
    if hills:
        d=cam.R[2][:2]; ya=math.atan2(d[0],d[1])
        for l,(hh,k) in enumerate(((104,.74),(66,.56),(34,.42))):
            pts=[(-20,hor+4)]
            for i in range(0,62): X=-20+i*33; u=(X-W/2)/cam.f+ya; pts.append((X,hor-max(4,hh*cam.f/1700*(.55+.40*math.sin(u*6.1+l*2+seed)+.25*math.sin(u*15+l)+.12*math.sin(u*37+seed)))))
            pts.append((W+20,hor+4)); x.poly(pts,mixc(hx('#2f4a42'),hz,k))
    if hor<H:
        g=C.LinearGradient(0,hor,0,hor+640); g.add_color_stop_rgb(0,*mixc(hx(ground),hz,.6)); g.add_color_stop_rgb(.25,*mixc(hx(ground),hz,.18)); g.add_color_stop_rgb(1,*mixc(hx(ground),hx('#1c2a2a'),.25 if kind!='night' else .7)); c.set_source(g); c.rectangle(0,hor,W,H-hor+60); c.fill()
def shade(col,k): return mixc(mixc(hx('#1b2a33'),col,.35),mixc(col,hx('#fff0d4'),.35),k)
def boxq(x0,x1,y0,y1,z0,z1,col,cam,skip=''):
    """visible faces of a box: list of (quad, color)"""
    if isinstance(col,str): col=P.get(col) or hx(col)
    px,py,pz=cam.eye if hasattr(cam,'eye') else cam.pos; o=[]
    if pz>z1 and 't' not in skip: o.append(([(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)],shade(col,.95)))
    if py<y0 and 'f' not in skip: o.append(([(x0,y0,z0),(x1,y0,z0),(x1,y0,z1),(x0,y0,z1)],shade(col,.62)))
    if py>y1 and 'b' not in skip: o.append(([(x0,y1,z0),(x1,y1,z0),(x1,y1,z1),(x0,y1,z1)],shade(col,.40)))
    if px<x0 and 'l' not in skip: o.append(([(x0,y0,z0),(x0,y1,z0),(x0,y1,z1),(x0,y0,z1)],shade(col,.74)))
    if px>x1 and 'r' not in skip: o.append(([(x1,y0,z0),(x1,y1,z0),(x1,y1,z1),(x1,y0,z1)],shade(col,.30)))
    return o
def quads(x,cam,L,a=1.,sort=True,edge=.5):
    """painter's order inside one layer"""
    if not L: return
    if sort: L=sorted(L,key=lambda q:-float(dep(cam,np.mean(np.asarray(q[0],float),0))))
    for V,c in L:
        v=poly3(cam,V)
        if v is None or v[:,0].max()<-20 or v[:,0].min()>W+20 or v[:,1].min()>H+20: continue
        x.poly(v,c,a,stroke=c if edge else None,w=.8)

# ---------- ship ----------
BOXC=['#c8553d','#e0a33a','#3f7f92','#8a9ba3','#b8563f','#d9c9a4','#2f5f75']
def shipq(X,Y,Z,cam,Ln=240.,d=1,kind='box',draft=11.,B=16.):
    """a ship; X bow-stern middle, Z the water level. Returns quads sorted back to front along x"""
    L=[]; hull=hx('#24404f') if kind!='old' else hx('#2a2f33'); red=hx('#8f3a2a'); dk=9. if kind!='old' else 7.; q=lambda u:X+d*u*Ln; z0=Z-draft; z1=Z+dk
    U=[(-.5,.86),(-.46,1),(-.2,1),(.1,1),(.34,1),(.42,.82),(.47,.45),(.5,.05)]
    for (u,b),(v,e) in zip(U,U[1:]):
        xa,xb=q(u),q(v); rise=lambda s:2.6*max(0,(s-.3)/.2)
        for s in(-1,1):
            nx=-(e-b)*B*s/(abs(xb-xa)+1e-6)*d; ny=s
            if (cam.pos[1]-(Y+s*B*(b+e)/2))*ny+(cam.pos[0]-(xa+xb)/2)*(-(e-b)*B/(xb-xa))>0:
                k=.62 if s<0 else .34; k+=.12 if u>.33 else 0
                L.append(([(xa,Y+s*B*b,z0),(xb,Y+s*B*e,z0),(xb,Y+s*B*e,Z),(xa,Y+s*B*b,Z)],shade(red,k))); L.append(([(xa,Y+s*B*b,Z),(xb,Y+s*B*e,Z),(xb,Y+s*B*e,z1+rise(v)),(xa,Y+s*B*b,z1+rise(u))],shade(hull,k)))
        if (cam.eye if hasattr(cam,'eye') else cam.pos)[2]>z1: L.append(([(xa,Y-B*b,z1+rise(u)),(xb,Y-B*e,z1+rise(v)),(xb,Y+B*e,z1+rise(v)),(xa,Y+B*b,z1+rise(u))],shade(hx('#8c5a44'),.7)))
    if (cam.pos[0]-q(-.5))*(-d)>0: L.append(([(q(-.5),Y-B*.86,z0),(q(-.5),Y+B*.86,z0),(q(-.5),Y+B*.86,z1),(q(-.5),Y-B*.86,z1)],shade(hull,.5)))
    sup=[]; ex=lambda u,v:(min(q(u),q(v)),max(q(u),q(v)))
    if kind=='old':
        a,b=ex(-.20,.14); sup+=boxq(a,b,Y-B*.72,Y+B*.72,z1,z1+5,'#e9dcc6',cam); a,b=ex(-.14,.10); sup+=boxq(a,b,Y-B*.55,Y+B*.55,z1+5,z1+9,'#e9dcc6',cam)
        for u in(-.055,.035): a,b=ex(u-.016,u+.016); sup+=boxq(a,b,Y-2.2,Y+2.2,z1+9,z1+24,'#d98a3a',cam)
        for u in(-.33,.30): a,b=ex(u-.004,u+.004); sup+=boxq(a,b,Y-.6,Y+.6,z1,z1+34,'#c9a36c',cam)
    else:
        cols=[]; r=np.random.default_rng(12); n=11
        for i in range(n):
            u=-.36+i*.066; h=[2,4,5,5,5,5,4,4,4,3,2][i]
            for j in range(4):
                y0=Y-B*.94+j*B*.47; hh=max(1,h-int(r.integers(0,2))); a,b=ex(u,u+.060)
                for m in range(hh): cols.append((u,boxq(a,b,y0,y0+B*.45,z1+m*2.6,z1+(m+1)*2.6-.15,BOXC[int(r.integers(0,7))],cam,'' if m==hh-1 else 't')))
        for _,c in cols: sup+=c
        a,b=ex(-.45,-.40); sup+=boxq(a,b,Y-B*.9,Y+B*.9,z1,z1+20,'#efe4cf',cam); a,b=ex(-.445,-.405); sup+=boxq(a,b,Y-B,Y+B,z1+17,z1+19.4,'#22343d',cam); a,b=ex(-.485,-.462); sup+=boxq(a,b,Y-3,Y+3,z1,z1+22,'#c8553d',cam)
    return L,sup
def ship3(x,cam,X,Y,Z,a=1.,water=True,**k):
    L,S=shipq(X,Y,Z,cam,**k)
    if water: # only what is above the water
        o=[]
        for V,c in L:
            zz=[p[2] for p in V]
            if max(zz)<=Z+.01: continue
            o.append((V,c))
        L=o
    quads(x,cam,L,a); quads(x,cam,S,a)

# ---------- locks ----------
def lockfloor(X): return flo(int(min(max(X//CP,0),2)))
def locks(x,cam,t=0.,near=(0,1,1),far=(1,1,0),ships=(),kind='dusk',cut=None,xcut=None,gates=1.,dry=False,build=None,house=True,mules=(),lake=LV,sea=0.,go=None):
    """near, far: how full each chamber is, 0 to 1. ships: (lane, x, level or None, dict). cut: everything in front of the axis
    of the near lane is taken away. xcut: everything with x < xcut is taken away. build: height of each wall block, 0 to 1"""
    gr=hx('#6f8450') if kind!='night' else hx('#16302f'); W0=WCOL[kind]; con=hx('#cfc4b1') if kind!='night' else hx('#5d6d73'); dw=C_(W0[1],W0[2],.4); lo=-620. if xcut is None else xcut; hi=1560.
    lev=dict(n=[STEP*(i+near[i]) for i in range(3)],f=[STEP*(i+far[i]) for i in range(3)])
    bld=build or (lambda i,y:1.)
    # ground: terraces beside the locks
    TR=[t_ for t_ in LTREES if t_[0]>lo+8]
    def slabs():
        for i in (3,2,1,0,-1):
            a0,a1=(i*CP,(i+1)*CP) if 0<=i<3 else (3*CP,9000.) if i==3 else (-9000.,0.)
            yield i,max(a0,lo),a1
    zt=lambda i:(top_(i)-1.4 if i>=0 else 2.2)
    farside=[]; nearside=[]; shd=(lambda c_,k_:mixc(c_,(0,0,0),.5*(.62-k_))) if kind=='night' else shade
    for i,a0,a1 in slabs():
        if a1<=a0: continue
        z=zt(i); c=mixc(gr,hx(HZ[kind]),.10+.03*max(i,0))
        if i==3: # lake
            for s,L in((1,farside),(-1,nearside)): L.append(([(a0,s*(YO+2),z),(1700,s*(YO+2),z),(2300,s*260,z),(a0,s*900,z)],shd(c,.62)))
            continue
        if i==-1:
            for s,L in((1,farside),(-1,nearside)): L.append(([(max(lo,-420),s*(YO+2),z),(a1,s*(YO+2),z),(a1,s*900,z),(max(lo,-700),s*330,z)],shd(c,.62)))
            continue
        for s,L in((1,farside),(-1,nearside)):
            L.append(([(a0,s*(YO+2),z),(a1,s*(YO+2),z),(a1,s*900,z),(a0,s*900,z)],shd(c,.62)))
            if i>=0 and a0>=i*CP: zb=zt(i-1); L.append(([(a0,s*(YO+2),zb),(a0,s*900,zb),(a0+14,s*900,z),(a0+14,s*(YO+2),z)],shd(c,.40)))
    # lake and sea
    sea_=[(-9000,-5000,sea),(max(lo,-420) if lo<0 else lo,-5000,sea)]
    if lo<-300: p3(x,cam,[(-60000,-60000,sea),(-60000,60000,sea),(-560,60000,sea),(-560,-60000,sea)],dw)
    p3(x,cam,[(3*CP+300,-4200,lake),(9000,-9000,lake),(9000,9000,lake),(3*CP+300,4200,lake)],C_(W0[0],W0[1],.55))
    quads(x,cam,farside); apron(x,cam,1,lo,kind); jungle(x,cam,[t_ for t_ in TR if t_[1]>0],kind)
    # lanes: far wall, far lane, center wall, near lane, near wall
    N=36; seg=[]; X=-300.
    while X<1290: seg.append((X,min(X+N,1290))); X+=N
    def wall(y0,y1,inner,key):
        L=[]
        for a0,a1 in seg:
            if a1<=lo: continue
            a0=max(a0,lo); m=(a0+a1)/2; i=int(m//CP) if 0<=m<3*CP else (-1 if m<0 else 3); zt_=top_(i) if i>=0 else STEP+7*FT
            if i==-1 and key!='c' and m<-170 or i==3 and key!='c' and m>1150: continue
            zb=flo(i) if i>=0 else -14; h=bld(int(m//N),key); 
            if h<=0: continue
            zt_=mix(zb,zt_,h); L+=boxq(a0,a1,y0,y1,zb,zt_,con,cam,'' if h<1 else '')
        return L
    def lane(key):
        s=-1 if key=='n' else 1; Y=s*LY; y0,y1=Y-HL,Y+HL; L=[]
        if key=='n' and cut: y0=cut
        # dry floor or water
        segw=[(-420,0,sea,0)]+[(i*CP,(i+1)*CP,lev[key][i],1) for i in range(3)]+[(3*CP,1400,lake,0)]
        for a0,a1,z,ch in segw:
            if a1<=lo: continue
            a0=max(a0,lo); i=int((a0+a1)/2//CP); zf=flo(i) if ch else -13
            if dry and ch: z=zf
            n=6
            for j in range(n):
                u0,u1=mix(a0,a1,j/n),mix(a0,a1,(j+1)/n); 
                x.poly(v,c) if False else None
                q=p3(x,cam,[(u0,y0,z),(u1,y0,z),(u1,y1,z),(u0,y1,z)],mixc(shade(con,.42),hx('#5a4a3a'),.3) if dry and ch else mixc(dw,hx(W0[0]),.10+.06*max(0,i)),stroke=mixc(shade(con,.42),hx('#5a4a3a'),.3) if dry and ch else mixc(dw,hx(W0[0]),.10+.06*max(0,i)),w=.8)
        it=[]
        if gates>0:
            for i in range(4):
                gx=i*CP; op=(go or {}).get((key,i),0.)
                for dx in ((0,26) if i in(0,1,2,3) else (0,)): 
                    if gx+dx>=lo-1: it.append((gx+dx,'g',i,op))
        for sh in ships:
            if sh[0]==key: it.append((sh[1],'s',sh,0))
        it.sort(key=lambda q:-abs(q[0]-cam.pos[0]))
        for gx,k_,i,op in it:
            if k_=='s':
                _,X,lv,kw=i; j=int(min(max(X//CP,0),2)); z=lv if lv is not None else lev[key][j] if 0<=X<3*CP else sea if X<0 else lake; ship3(x,cam,X,s*LY,z,**kw)
            else: gate3(x,cam,gx,Y,i,op,a=gates,ycut=cut if key=='n' else None)
    ord_=[('f+',lambda:quads(x,cam,wall(YO,YO+3.,1,'f'))),('f',lambda:lane('f')),('c',lambda:(quads(x,cam,wall(-CW,CW,1,'c')),house and ctrl(x,cam,kind,lo),[mule(x,cam,mx,my) for mx,my in mules if my>-CW-1])),('n',lambda:lane('n')),('n+',lambda:None if cut is not None else (quads(x,cam,wall(-YO-3.,-YO,1,'n')),quads(x,cam,nearside),apron(x,cam,-1,lo,kind),[mule(x,cam,mx,my) for mx,my in mules if my<-CW-1],jungle(x,cam,[t_ for t_ in TR if t_[1]<0],kind)))]
    if cam.pos[1]>0 : ord_=ord_[::-1]
    if abs(cam.pos[1])<=CW: ord_=[ord_[0],ord_[4],ord_[1],ord_[3],ord_[2]]
    elif abs(cam.pos[1])<=YO: ord_=[ord_[0],ord_[1],ord_[4],ord_[2],ord_[3]] if cam.pos[1]<0 else [ord_[0],ord_[1],ord_[2],ord_[3],ord_[4]]
    for _,f in ord_: f()
    if cut is not None: lockcut(x,cam,cut,lev['n'],lo,dry,gates,go,sea,lake,bld)
    if xcut is not None: crosscut(x,cam,xcut,lev,dry)
_tr=np.random.default_rng(17); LTREES=[]
while len(LTREES)<620:
    X=float(_tr.uniform(-400,1500)); s_=1 if _tr.random()<.5 else -1; Y=float(120+_tr.random()**1.25*900); n_=math.sin(X/97+s_)+math.sin(Y/61+X/140)+.6*math.sin(X/31+Y/23)
    if n_<.15 and Y<560: continue
    if X>1080 and Y<130+ (X-1080)*.35: continue
    i_=int(X//CP) if X>=0 else -1; LTREES.append((X,s_*Y,(top_(min(i_,2))-1.4) if i_>=0 else 2.2,float(_tr.uniform(7,15)),float(_tr.random())))
def jungle(x,cam,T,kind='dusk',a=1.,hz_=(400,3200,.55)):
    """tree crowns"""
    if not T: return
    Q=np.array([(q[0],q[1],q[2]) for q in T]); d=dep(cam,Q); p=cam.pj(Q); hz=hx(HZ[kind])
    for i in np.argsort(-d):
        if d[i]<25: continue
        X,Y=p[i]; s=cam.f/d[i]; r=T[i][3]*s*(ss((d[i]-110)/140) if d[i]<250 else 1)
        if X<-r or X>W+r or Y<-r or Y-2*r>H or r<.6 or d[i]<60: continue
        al=a
        c0=mixc(hx('#36553c'),hx('#5f7f48'),T[i][4]) if kind!='night' else hx('#142a2c'); c0=mixc(c0,hz,hz_[2]*cl((d[i]-hz_[0])/hz_[1])); v=getattr(cam,'vz',1.); x.circ(X,Y-r*.7*v,r*.95,mixc(c0,(0,0,0),.28),al); 
        if r>2.4: x.circ(X-r*.22,Y-r*.95*v,r*.70,c0,al); x.circ(X-r*.38,Y-r*1.2*v,r*.36,mixc(c0,hx('#ffe3b0'),.22 if kind!='night' else .03),al)
def apron(x,cam,s,lo,kind):
    """concrete strip with rails and lamps next to the wall"""
    c=hx('#b7ad9a') if kind!='night' else hx('#46555b'); L=[]
    for i in range(3):
        for j in range(6):
            a0,a1=i*CP+j*55,i*CP+(j+1)*55
            if a1<=lo: continue
            z=top_(i)-.6; L.append(([(max(a0,lo),s*YO,z),(a1,s*YO,z),(a1,s*(YO+15),z),(max(a0,lo),s*(YO+15),z)],shade(c,.8)))
    quads(x,cam,L)
    for i in range(3):
        if (i+1)*CP>lo: z=top_(i)-.3; w=max(.8,.4*cam.sc(((i+.5)*CP,s*YO,z))); [l3(x,cam,(max(i*CP+20,lo),s*(YO+e),z),((i+1)*CP-6,s*(YO+e),z),'#5b5148',min(3,w),.8) for e in(2.2,4.4)]
    for k in range(24):
        X=20+k*41.
        if X<lo+4 or X>3*CP: continue
        z=top_(int(X//CP)); d=float(dep(cam,(X,s*(YO+10),z)))
        if d<30: continue
        S=cam.f/d
        if S>.7: l3(x,cam,(X,s*(YO+10),z-.6),(X,s*(YO+10),z+9),'#e9dcc6',max(1.,.45*S)); q=cam.p1(X,s*(YO+10),z+9.4); x.circ(q[0],q[1],max(1.3,.9*S),'#ffe2a8' if kind=='night' else '#fff4e2')
        if kind=='night' and S>.5: x.circ(q[0],q[1],5*S,'#ffcf7a',.16) if S>.7 else None
def gate3(x,cam,gx,Y,i,op=0.,a=1.,ycut=None,full=False):
    """pair of leaves; V points to the lake (plus x)"""
    z0=flo(max(i-1,0))+0; z1=top_(min(i,2))-1.; lf=math.hypot(HL,HL*.45); an0=math.atan2(HL*.45,HL); Ls=[]
    for s in(-1,1):
        an=mix(an0,math.pi/2,op); yh=Y+s*HL; tipx=gx+lf*math.sin(an); tipy=yh-s*lf*math.cos(an)
        if ycut is not None and s<0: continue
        w=2.1; A=np.array([gx,yh]); B=np.array([tipx,tipy]); dr=(B-A)/np.hypot(*(B-A)); n_=np.array([-dr[1],dr[0]])*w/2; q=[A-n_,B-n_,B+n_,A+n_]; col=hx('#59666b')
        V=lambda z:[(p[0],p[1],z) for p in q]
        fs=[]
        for j in range(4):
            e=(j+1)%4; nn=np.array([q[e][1]-q[j][1],-(q[e][0]-q[j][0])]); 
            if s>0 or True:
                cen=(np.array(q[0])+q[2])/2; mid=(q[j]+q[e])/2; nn=nn if (mid-cen)@nn>0 else -nn
            if (cam.pos[:2]-mid)@nn>0: fs.append(([(q[j][0],q[j][1],z0),(q[e][0],q[e][1],z0),(q[e][0],q[e][1],z1),(q[j][0],q[j][1],z1)],shade(col,.66 if j%2==0 else .4)))
        if cam.eye[2]>z1: fs.append((V(z1),shade(hx('#8f989a'),.95)))
        Ls+=[(s,fs)]
    for s,fs in sorted(Ls,key=lambda q:-abs(cam.pos[1]-(Y+q[0]*HL))): 
        quads(x,cam,fs,a)
def ctrl(x,cam,kind,lo):
    """control house on the center wall"""
    X=2*CP-60
    if X<lo+20: return
    z=top_(1); L=boxq(X-16,X+16,-6.5,6.5,z,z+11,'#efe4cf',cam); quads(x,cam,L); R=boxq(X-18,X+18,-8.4,8.4,z+11,z+12.4,'#b8563f',cam); quads(x,cam,R); quads(x,cam,boxq(X-10,X+10,-5,5,z+12.4,z+17,'#efe4cf',cam)); quads(x,cam,boxq(X-12,X+12,-6.6,6.6,z+17,z+18.6,'#b8563f',cam))
    if kind=='night': 
        for k in range(5): p=cam.p1(X-12+k*6,-6.6,z+6); s=cam.sc((X,-6,z)); x.rect(p[0]-1.2*s,p[1]-1.6*s,2.4*s,3.2*s,'#ffcf7a',.95)
def mule(x,cam,X,Y,a=1.):
    i=int(min(max(X//CP,0),2)) if X>=0 else -1; z=top_(i) if i>=0 else STEP+2.1; quads(x,cam,boxq(X-4.9,X+4.9,Y-1.3,Y+1.3,z+.6,z+3.4,'#8a9ba3',cam),a); quads(x,cam,boxq(X-4.9,X-2.4,Y-1.3,Y+1.3,z+3.4,z+4.6,'#ffcf5c',cam),a); quads(x,cam,boxq(X+2.4,X+4.9,Y-1.3,Y+1.3,z+3.4,z+4.6,'#ffcf5c',cam),a)
def lockcut(x,cam,yc,lev,lo,dry,gates,go,sea,lake,bld):
    """the slice along the axis of the near lane"""
    f=lambda pts:[(X,yc,z) for X,z in pts]; px=cam.sc((cam.t[0],yc,0)); ht=max(7,min(14,2.2*px))
    p3(x,cam,f([(max(lo,-3000),-13),(0,-13),(0,flo(0)-4),(CP,flo(0)-4),(CP,flo(1)-4),(2*CP,flo(1)-4),(2*CP,flo(2)-4),(3*CP+40,flo(2)-4),(3*CP+40,flo(2)+4),(3*CP+300,flo(2)+4),(5000,flo(2)+4),(5000,-1500),(max(lo,-3000),-1500)]),'#735746')
    p3(x,cam,f([(max(lo,-3000),-50),(5000,-50),(5000,-1500),(max(lo,-3000),-1500)]),'#5b483f')
    W_=[(max(lo,-3000),0,sea,-13)]+[(i*CP,(i+1)*CP,lev[i],flo(i)) for i in range(3)]+[(3*CP,5000,lake,flo(2)+4)]
    for j,(a0,a1,z,zf) in enumerate(W_):
        if a1<=lo: continue
        a0=max(a0,lo)
        if dry and 0<j<4: continue
        p3(x,cam,f([(a0,zf),(a1,zf),(a1,z),(a0,z)]),'#2f86d8',.93); l3(x,cam,(a0,yc,z),(a1,yc,z),'#cfe8ff',3)
    for i in range(3):
        a0,a1=max(i*CP-14,lo),(i+1)*CP+(14 if i==2 else -14)
        if a1<=lo: continue
        z=flo(i); p3(x,cam,f([(a0,z-4),(a1,z-4),(a1,z),(a0,z)]),'cut',hatch=ht,stroke='txt',w=1.6,sa=.5)
        if i>0: p3(x,cam,f([(a0,flo(i-1)-4),(a0+30,flo(i-1)-4),(a0+30,z),(a0,z)]),'cut',hatch=ht,stroke='txt',w=1.6,sa=.5)
    p3(x,cam,f([(3*CP+10,flo(2)-4),(3*CP+44,flo(2)-4),(3*CP+44,flo(2)+4),(3*CP+10,flo(2)+4)]),'cut',hatch=ht)
    if gates>0:
        for i in range(4):
            op=(go or {}).get(('n',i),0.)
            for dx in(0,26):
                X=i*CP+dx+HL*.45*(1-op); z0=flo(max(i-1,0)) if dx==0 or i==0 else flo(min(i,2)); z1=top_(min(i,2))-1
                if op<.5 and X>lo: p3(x,cam,f([(X-1.2,z0),(X+1.2,z0),(X+1.2,z1),(X-1.2,z1)]),'steel',gates,stroke='ink',w=1)
WALLP=[(0,0),(0,81),(8,81),(8,62),(15,62),(15,50),(23,50),(23,38),(31,38),(31,28),(39,28),(39,18),(50,18),(50,0)]      # side wall in feet, chamber face at 0
def crosscut(x,cam,X,lev,dry,a=1.):
    """the slice across both lanes at x = X: walls, tunnels, water"""
    i=int(min(max(X//CP,0),2)); zf=flo(i); f=lambda pts:[(X,y,z) for y,z in pts]; px=cam.sc((X,0,zf+12)); ht=max(7,min(15,1.5*px)); zt=zf+81*FT
    for s in(-1,1): p3(x,cam,f([(s*YO,zf-4),(s*2500,zf-4),(s*2500,zt-1.4),(s*(YO+2),zt-1.4)]),'#8a6a4a',a)
    p3(x,cam,f([(-2500,zf-4),(2500,zf-4),(2500,-600),(-2500,-600)]),'#6b5140',a)
    for s,k in((-1,'n'),(1,'f')):
        z=zf if dry else lev[k][i]
        if z>zf+.3: p3(x,cam,f([(s*CW,zf),(s*YO,zf),(s*YO,z),(s*CW,z)]),'#2f86d8',.90*a); l3(x,cam,(X,s*CW,z),(X,s*YO,z),'#cfe8ff',3,a)
    p3(x,cam,f([(-YO,zf-4),(YO,zf-4),(YO,zf),(-YO,zf)]),'cut',a,hatch=ht,stroke='txt',w=2,sa=.6)
    for s in(-1,1): p3(x,cam,f([(s*(YO+w*FT),zf-(4 if h==0 else 0)+h*FT) for w,h in WALLP]),'cut',a,hatch=ht,stroke='txt',w=2,sa=.7)
    p3(x,cam,f([(-CW,zf-4),(CW,zf-4),(CW,zt),(-CW,zt)]),'cut',a,hatch=ht,stroke='txt',w=2,sa=.7)
    # tunnels
    def hole(y,z,r):
        v=cam.pj(np.array([(X,y+r*math.cos(q),z+r*math.sin(q)) for q in np.linspace(0,2*math.pi,25)[:-1]])); x.poly(v,'#17303f' if dry else '#2f86d8',a,stroke='txt',w=2,sa=.7)
    r=9*FT; hole(0,zf+4.6,r); hole(-YO-5.6,zf+4.4,r); hole(YO+5.6,zf+4.4,r)
    for j in range(3): z=zf+9.6+j*4.6; p3(x,cam,f([(-3,z),(3,z),(3,z+3.4),(-3,z+3.4)]),'#1a2530',a,stroke='txt',w=1.6,sa=.6)

# ---------- Culebra Cut ----------
BOT,GR=40*FT,312*FT                                             # floor of the cut, ground on the line
HB=150*FT
def ground0(x_,y):
    """hills before the digging"""
    x_,y=np.asarray(x_,float),np.asarray(y,float); h=GR+9*np.sin(x_/170+.6)*np.cos(y/260)+7*np.sin(x_/83+y/190)+np.abs(x_)*.030*(1-np.exp(-np.abs(x_)/500))
    h=h+(534*FT-GR-4)*np.exp(-(((x_-295)/118)**2+((y-470)/165)**2)**1.25)+(410*FT-GR+4)*np.exp(-(((x_+262)/125)**2+((y-420)/170)**2)**1.25)
    h=h+30*np.exp(-((x_+620)/230)**2-((y-900)/420)**2)+38*np.exp(-((x_-690)/240)**2-((y-1250)/480)**2)
    return h-14*np.clip((y-900)/1600,0,1)*np.exp(-(x_/420)**2)
def cutz(x_,y,hw,floor=BOT,ter=0.,sh=0.):
    """floor and banks of the cut. hw: half width at ground level; ter: terraces"""
    d=np.abs(np.asarray(x_,float)-sh); near=np.exp(-((np.asarray(y,float)-450)/260)**2); w=hw*(1-near*.42*cl((hw-110)/160)); s=(GR-floor)/np.maximum(w-HB,4.); z=floor+np.maximum(d-HB,0)*s
    if ter>0: st=(GR-floor)/6.; u=(z-floor)/st; fr=u-np.floor(u); z=np.where(d>HB,mixv(z,floor+(np.floor(u)+np.clip((fr-.62)/.38,0,1))*st,ter),z)
    return z
def mixv(a,b,k): return a+(b-a)*k
_cx=np.unique(np.concatenate([np.arange(-300,301,10),np.arange(-1300,-300,100),np.arange(400,1301,100),[-HB,HB,0]])).astype(float); _cy=np.array([0,45,95,150,210,275,345,420,500,590,690,810,950,1120,1330,1600,1950,2400,3000,3800],float)
_CX,_CY=np.meshgrid(_cx,_cy,indexing='ij'); _G0=ground0(_CX,_CY); _NS=np.random.default_rng(4).random(_CX.shape)
def surfz(hw,floor,ter,slip=0.,side=1,sh=0.,heave=0.):
    Z=np.minimum(_G0,cutz(_CX,_CY,hw,floor,ter,sh)) if hw>0 else _G0.copy()
    return Z if slip<=0 else slipz(_CX,_CY,Z,slip,side,floor)
def slipz(X,Y,Z,k,side,floor=BOT,yc=60.,wy=330.):
    """a slide: the bank sags, its foot runs into the cut"""
    u=np.asarray(X)*side; w=np.exp(-((np.asarray(Y)-yc)/wy)**4)*k; top_z=np.exp(-((u-190)/75.)**2)*34; foot=np.exp(-((u-(62-70*k))/72.)**2)*40
    n=np.sin(u/11.+np.asarray(Y)/23.)*2.2*np.exp(-((u-80)/110)**2)
    return np.maximum(np.maximum(Z-top_z*w,np.where(u>66,np.minimum(Z,floor+26),-1e9))+(foot+n)*w,np.minimum(Z,floor))
def terrain(x,cam,X,Y,Z,Z0,lvl=-1e9,kind='dusk',haze=3800.,green='#5f7a4d',earth='#b07c50',a=1.,noise=None,fade=None):
    """grid of ground cells, back to front, clipped at the water level"""
    n,m=X.shape; Pp=np.stack([X,Y,Z],-1); D=dep(cam,Pp); q=cam.pj(Pp); hz=hx(HZ[kind]); gg,ee=hx(green),hx(earth); sun=np.array([-.62,-.38,.68]); cells=[]
    A=Pp[1:,:-1]-Pp[:-1,:-1]; B=Pp[:-1,1:]-Pp[:-1,:-1]; N=np.cross(A,B); N/=np.linalg.norm(N,axis=-1,keepdims=True); K=np.clip(.36+.60*(N@sun),0.05,1)
    ZC=(Z[:-1,:-1]+Z[1:,:-1]+Z[1:,1:]+Z[:-1,1:])/4; ZO=(Z0[:-1,:-1]+Z0[1:,:-1]+Z0[1:,1:]+Z0[:-1,1:])/4; DC=(D[:-1,:-1]+D[1:,:-1]+D[1:,1:]+D[:-1,1:])/4; mx=np.maximum.reduce([Z[:-1,:-1],Z[1:,:-1],Z[1:,1:],Z[:-1,1:]]); mn=np.minimum.reduce([Z[:-1,:-1],Z[1:,:-1],Z[1:,1:],Z[:-1,1:]]); dn=np.minimum.reduce([D[:-1,:-1],D[1:,:-1],D[1:,1:],D[:-1,1:]])
    idx=np.argsort(-DC,axis=None)
    for f in idx:
        i,j=divmod(int(f),m-1)
        if mx[i,j]<=lvl or DC[i,j]<10: continue
        if dn[i,j]<10 or mn[i,j]<lvl:
            V=[Pp[i,j],Pp[i+1,j],Pp[i+1,j+1],Pp[i,j+1]]; o=[]
            for k in range(4):
                p,r=V[k],V[(k+1)%4]
                if p[2]>=lvl: o.append(p)
                if (p[2]>=lvl)!=(r[2]>=lvl): o.append(p+(r-p)*((lvl-p[2])/(r[2]-p[2])))
            v=poly3(cam,o,10.) if len(o)>2 else None
            if v is None: continue
        else: v=np.array((q[i,j],q[i+1,j],q[i+1,j+1],q[i,j+1]))
        if v[:,0].max()<-10 or v[:,0].min()>W+10 or v[:,1].min()>H+10 or v[:,1].max()<-10: continue
        e=cl((ZO[i,j]-ZC[i,j])/3.); c=mixc(gg,ee,e); k=float(K[i,j])
        if noise is not None: k=cl(k+(noise[i,j]-.5)*.055)
        c=mixc(mixc(mixc(c,hx('#0f1e24'),.62 if kind!='night' else .85),mixc(c,hx('#ffe9c4'),.22 if kind!='night' else -.0),k),hz,.80*cl((float(DC[i,j])-500)/haze)**.8)
        x.poly(v,c,a,stroke=c,w=1.1)
_t2=np.random.default_rng(23); CT=[]
while len(CT)<520:
    X=float(_t2.uniform(-1000,1000)); Y=float(8+_t2.random()**1.3*1900); n_=math.sin(X/77)+math.sin(Y/91+X/120)+.7*math.sin(X/29+Y/37)
    if n_>.0: CT.append((X,Y,float(ground0(X,Y)),float(_t2.uniform(6,12)),float(_t2.random())))
def culebra(x,cam,t=0.,hw=274.,floor=BOT,ter=1.,lvl=None,kind='dusk',slip=0.,side=1,face=True,ships=(),trains=0,shovels=0,cap=1.,back=True):
    """the Culebra Cut with its slice at y = 0"""
    if back: backdrop(x,cam,kind,'#5c6a4c')
    Z=surfz(hw,floor,ter,slip,side)
    if lvl is not None: p3(x,cam,[(-1300,0,lvl),(1300,0,lvl),(1300,3800,lvl),(-1300,3800,lvl)],C_(WCOL[kind][0],WCOL[kind][1],.62))
    terrain(x,cam,_CX,_CY,Z,_G0,lvl if lvl is not None else -1e9,kind,noise=_NS)
    if hw>0: T=np.array([(q[0],q[1]) for q in CT]); zz=cutz(T[:,0],T[:,1],hw,floor,0.); T=[q for q,z_ in zip(CT,zz) if z_>q[2]+3 and not (slip>0 and 60<q[0]*side<360 and q[1]<420)]
    else: T=CT
    jungle(x,cam,T,kind)
    for X,Y,kw in ships: shipy(x,cam,X,Y,lvl,**kw)
    if trains: trains3(x,cam,t,hw,floor,ter,trains,shovels)
    if face: cutface2(x,cam,hw,floor,ter,lvl,slip,side,cap)
def prof(xs,hw,floor=BOT,ter=0.,slip=0.,side=1,y=0.):
    xs=np.asarray(xs,float); Z=np.minimum(ground0(xs,y),cutz(xs,y,hw,floor,ter)) if hw>0 else ground0(xs,y)
    return Z if slip<=0 else slipz(xs,y,Z,slip,side,floor)
capz=lambda xs:ground0(xs,0.)-30-6*np.sin(np.asarray(xs)/140.)
FX=np.unique(np.concatenate([np.arange(-420,421,6),np.linspace(-6000,-420,24),np.linspace(420,6000,24)]))
def cutface2(x,cam,hw,floor,ter,lvl,slip,side,cap=1.,a=1.):
    xs=FX; z=prof(xs,hw,floor,ter,slip,side); D=dep(cam,np.stack([xs,0*xs,z],1)); k=D>10; xs,z=xs[k],z[k]
    if len(xs)<2: return
    f=lambda zz:cam.pj(np.stack([xs,0*xs,zz],1)); T=f(z); x.poly(np.concatenate([T,f(np.interp(xs,_cx,prof(_cx,hw,floor,ter,slip,side)))[::-1]]),'#a8794f',a); lo=np.full(len(xs),-700.); B=f(lo); x.poly(np.concatenate([T,B[::-1]]),'deep',a)
    cz=np.minimum(z,np.maximum(floor-34,z*0-22.)); x.poly(np.concatenate([T,f(cz)[::-1]]),'clay',a)
    r=np.random.default_rng(6); s=cam.sc((0,0,40))
    for i in range(150):
        X=r.uniform(-700,700); zz=r.uniform(-22,82); 
        if zz<float(np.interp(X,xs,z))-3: p=cam.p1(X,0,zz); L=r.uniform(6,22)*s; x.line(p[0],p[1],p[0]+L,p[1]+L*.05,'clay2',max(1.4,.7*s),.75*a)
    if cap>0:
        c0=capz(xs); top=z; bot=np.minimum(z,c0); x.poly(np.concatenate([T,f(bot)[::-1]]),'rock',a*cap)
        for i in range(110):
            X=r.uniform(-900,900); g=float(ground0(X,0.)); zz=g-r.uniform(3,27); 
            if zz<float(np.interp(X,xs,z))-2: p=cam.p1(X,0,zz); w=r.uniform(5,11)*s; h=r.uniform(3,6)*s; x.poly([(p[0]-w/2,p[1]-h*.3),(p[0]+w*.1,p[1]-h/2),(p[0]+w/2,p[1]+h*.2),(p[0]-w*.2,p[1]+h/2)],None,stroke='#5f5a52',w=max(1.2,.5*s),sa=.7*a*cap)
    if lvl is not None:
        g=np.linspace(-240,240,161); zz=prof(g,hw,floor,ter,slip,side); m=zz<lvl
        if m.any():
            # each wet stretch
            i=0
            while i<len(g):
                if m[i]:
                    j=i
                    while j+1<len(g) and m[j+1]: j+=1
                    P0=[(X,0,lvl) for X in (g[max(i-1,0)],g[min(j+1,len(g)-1)])]
                    A=[(g[q],0,min(zz[q],lvl)) for q in range(max(i-1,0),min(j+2,len(g)))]; v=poly3(cam,A+[(A[-1][0],0,lvl),(A[0][0],0,lvl)],6.)
                    if v is not None: x.poly(v,'#2f86d8',.95*a)
                    l3(x,cam,(A[0][0],0,lvl),(A[-1][0],0,lvl),'#cfe8ff',3,a); i=j+1
                else: i+=1
    x.poly(T,None,stroke='#f3d9a8',w=3,close=False,sa=a)
def shipy(x,cam,X,Y,z,Ln=230.,B=16.,d=1,kind='box',a=1.):
    """ship lying along y: the x model, turned"""
    class R_: pass
    # rotate the camera into the ship frame: ship x = world y, ship y = -world x
    cc=R_(); cc.pos=np.array([cam.pos[1],-cam.pos[0],cam.eye[2]]); L,S=shipq(Y,-X,z,cc,Ln=Ln,d=d,kind=kind,B=B)
    f=lambda V:[(-p[1],p[0],p[2]) for p in V]; L=[(f(V),c) for V,c in L if max(p[2] for p in V)>z+.01]; S=[(f(V),c) for V,c in S]; quads(x,cam,L,a); quads(x,cam,S,a)
def loco(x,cam,A,dv,n,z,a=1.,s_=1.,load=True):
    """dirt train: A front point (x,y), dv direction, n cars"""
    for i in range(n,-1,-1):
        p=np.array(A)-np.array(dv)*i*11.6; h=p+np.array(dv)*9.6; w=np.array([dv[1],-dv[0]])*1.5
        if dep(cam,[[p[0],p[1],z]])[0]<14: continue
        L=[(p-w),(h-w),(h+w),(p+w)]; col=hx('#22292d') if i==0 else hx('#6b4a33'); zz=z+(3.6 if i==0 else 1.4)
        def pr(z0,z1,c):
            q=np.array(L); o=[]
            for j in range(4):
                e=(j+1)%4; nn=np.array([q[e][1]-q[j][1],-(q[e][0]-q[j][0])]); mid=(q[j]+q[e])/2; nn=nn if (mid-q.mean(0))@nn>0 else -nn
                if (cam.pos[:2]-mid)@nn>0: o.append(([(*q[j],z0),(*q[e],z0),(*q[e],z1),(*q[j],z1)],shade(c,.66 if j%2==0 else .42)))
            o.append(([(*u,z1) for u in q],shade(c,.95))); quads(x,cam,o,a,False)
        pr(z,zz,col)
        if i>0 and load: pr(zz,zz+1.5,hx('#b07c50'))
        if i==0:
            c=cam.p1(*(p+np.array(dv)*8),z+5.4); s=cam.sc((p[0],p[1],z)); x.rect(c[0]-.5*s,c[1],1.*s,2.2*s,'#22292d',a)
            for k in range(5): x.circ(c[0]-(k*2.2)*s*np.sign(dv[0]+.01),c[1]-(1.5+k*1.9)*s,(1.1+k*.8)*s,'#d9d2c4',a*(.55-.09*k))
def trains3(x,cam,t,hw,floor,ter,n=5,shovels=3):
    """trains on the stairs of the cut"""
    st=(GR-floor)/6.; it=[]
    for lv in range(6):
        for s in(-1,1):
            z=floor+lv*st; w=hw*1.; X=HB+(z-floor)/((GR-floor)/(w-HB))+ (w-HB)/6*.30
            if lv==0: X=HB*.45
            it.append((s*X,z+.4,lv,s))
    r=np.random.default_rng(8); J=[]
    for k,(X,z,lv,s) in enumerate(it):
        if (k*5+3)%12>=n*1.6+2: continue
        dr=1 if (lv+(s>0))%2 else -1; Y=(r.uniform(0,900)+dr*t*22)%1100+20; J.append((Y,X,z,dr,s,lv))
    for Y,X,z,dr,s,lv in sorted(J,key=lambda q:-q[0]):
        for e in(-1.2,1.2): l3(x,cam,(X+e,2,z),(X+e,800,z),'#3a3230',max(.8,.35*cam.sc((X,120,z))),.7)
        loco(x,cam,(X,Y),(0,dr),7,z)

# ---------- Chagres valley ----------
VE=6.
_vx=np.linspace(-3600,3600,73); _vy=np.concatenate([np.linspace(-2600,0,17)[:-1],np.linspace(0,7200,50)]); _VX,_VY=np.meshgrid(_vx,_vy,indexing='ij')
def river(y): y=np.asarray(y,float); return 260*np.sin(y/900.)+520*np.sin(y/2300.+.4)*np.clip(y/2500,0,1)-120
def valley0(X,Y):
    r=river(Y); d=np.abs(X-r); w=760+260*np.sin(Y/1400.+1)+420*np.clip(Y/3000,0,1); k=np.clip((d-w*.45)/(w*1.05),0,1); h=4+k*k*(3-2*k)*46
    n=np.sin(X/430+.5)*np.cos(Y/520+1.1)+.6*np.sin((X+Y)/310+2)*np.cos((X-Y)/400)+.4*np.sin(X/170+Y/210)
    h=h+np.clip((d-w*.5)/900,0,1)*(22*n+12)+np.clip((d-w)/1500,0,1.6)*26
    for bx,by,bh,bw in((-700,2300,34,330),(420,3300,40,360),(-1300,3900,46,420),(900,1700,30,260),(1500,4700,50,460),(-300,5400,44,400)): h=h+bh*np.exp(-((X-bx)/bw)**2-((Y-by)/bw)**2)
    h=np.where(d<70,np.minimum(h,1.5),h)
    return np.maximum(h,1.)*VE
_V0=valley0(_VX,_VY); _VN=np.random.default_rng(9).random(_V0.shape)
DAMW=1240.
VT=[]; _t3=np.random.default_rng(31)
while len(VT)<760:
    X=float(_t3.uniform(-3300,3300)); Y=float(_t3.uniform(-2300,6400)); n_=math.sin(X/230)+math.sin(Y/270+X/400)+.7*math.sin(X/90+Y/110)
    if n_<-.35 or abs(X-float(river(Y)))<150 or abs(X)<1560 and -520<Y<520: continue
    VT.append((X,Y,float(valley0(X,Y)),float(_t3.uniform(24,46)),float(_t3.random())))
def damz(X,Y,k=1.):
    """the long low dam across the valley mouth at y = 0"""
    c=105*FT*VE*k; e=np.clip((1500-np.abs(X))/240,0,1); return np.maximum(0,c*np.clip(1-(np.abs(Y)-40)/420,0,1))*e
def valley(x,cam,t=0.,dam=1.,lvl=0.,kind='dusk',flood=0.,sea=True,ditch=0.,back=True,trees=True):
    """valley with the dam and a lake at height lvl (0 to 1)"""
    if back: backdrop(x,cam,kind,'#54664a')
    Z=np.maximum(_V0,damz(_VX,_VY,dam)) if dam>0 else _V0.copy(); L=lvl*LV*VE; W0=WCOL[kind]; wc=C_(W0[0],W0[1],.62)
    # water first, land is clipped above it
    up=_vy>=0
    if lvl>0.02: p3(x,cam,[(-3600,60,L),(3600,60,L),(3600,7200,L),(-3600,7200,L)],wc)
    j0=int(np.argmax(_vy>=0))
    lt=[q for q in VT if q[2]>L+6]; far_=[q for q in lt if q[1]>=0]; nr_=[q for q in lt if q[1]<0 or False]
    terrain(x,cam,_VX[:,j0:],_VY[:,j0:],Z[:,j0:],_V0[:,j0:]*0+1e9 if False else Z[:,j0:]+np.where(damz(_VX,_VY,dam)[:,j0:]>_V0[:,j0:],9,0),L if lvl>.02 else -1e9,kind,haze=15000.,green='#587a4a',earth='#b58a5c',noise=_VN[:,j0:])
    jungle(x,cam,far_,kind,1.,(2500,9000,.6))
    if lvl<=.35:
        y=np.linspace(0 if dam<.2 else 480,7000,90); Q=[(float(river(v)),v,max(8.,float(valley0(river(v),v))+4)) for v in y]
        if lvl<=.02 or True:
            q=np.array(Q); q=q[dep(cam,q)>20]
            if len(q)>2 and lvl<.05:
                for a_,b_ in list(zip(q,q[1:]))[::-1]:
                    d=float(dep(cam,((a_+b_)/2)[None])[0]); p,r=cam.pj(a_),cam.pj(b_); x.line(p[0],p[1],r[0],r[1],'#4fa4e6',max(1.6,(60+70*flood)*cam.f/d*.55),.95)
    terrain(x,cam,_VX[:,:j0+1],_VY[:,:j0+1],Z[:,:j0+1],Z[:,:j0+1]+np.where(damz(_VX,_VY,dam)[:,:j0+1]>_V0[:,:j0+1],9,0),-1e9,kind,haze=15000.,green='#587a4a',earth='#b58a5c',noise=_VN[:,:j0+1])
    jungle(x,cam,nr_,kind,1.,(2500,9000,.6))
    y=np.linspace(-430 if dam>.2 else 0,-2600,30); q=np.array([(float(river(v)),v,12.) for v in y]); q=q[dep(cam,q)>20]
    if len(q)>2:
        for a_,b_ in zip(q,q[1:]): d=float(dep(cam,((a_+b_)/2)[None])[0]); p,r=cam.pj(a_),cam.pj(b_); x.line(p[0],p[1],r[0],r[1],'#4fa4e6',max(1.6,(60+70*flood)*cam.f/d*.55),.95)

# ---------- the whole canal from the side (flat) ----------
# distance along the canal in miles, ground height in feet
_pp=PchipInterpolator([0,3,5.5,7,8.5,9.5,12,15,18,22,26,29,31,33,35,36.6,37.6,38.6,40,41,42.5,43.5,45,47,50],[8,14,40,105,60,34,26,40,30,52,44,92,150,210,260,330,300,250,170,110,96,60,30,18,6])
def hills_(m): m=np.asarray(m,float); return _pp(m)+6*np.sin(m*2.3)+4*np.sin(m*5.1+1)
GL,CUTM,PM,MF=(6.6,7.8),(31.2,40.),40.4,(42.,42.7)
def canalfloor(m):
    """bottom of the finished canal, feet above the sea"""
    return -42 if m<GL[0] else mix(-42,38,(m-GL[0])/(GL[1]-GL[0])) if m<GL[1] else 38 if m<PM else -2 if m<MF[0] else -45
def canalwater(m,fill=1.):
    if m<GL[0]: return 0.
    if m<GL[1]: return 85*fill*(math.floor((m-GL[0])/(GL[1]-GL[0])*3)+1)/3
    if m<PM+.25: return 85*fill
    if m<MF[0]+.35: return 54*fill
    if m<MF[1]: return 27*fill
    return 0.
# ---------- gauge: the canal from above, Atlantic on top ----------
GYS=dict(gatun=(196,250),dam=(214,262),lake=(262,560),cut=(560,716),pedro=(716,738),mira=(752,786),all=(150,872))
def gauge2(x,part,a=1.,txt=None):
    X=1822; c=x.c
    x.rect(X-5,150,10,46,'water',.35*a); x.rect(X-5,196,10,54,'mut',.5*a)
    for i in range(4): x.line(X-11,196+i*18,X+11,196+i*18,'mut',3,.6*a)
    x.rect(X-34,252,24,7,'mut',.5*a)
    pts=[(X-6,250),(X+8,250),(X+30,300),(X+18,350),(X+36,410),(X+12,470),(X+20,520),(X+6,560),(X-6,560),(X-26,510),(X-14,450),(X-36,390),(X-18,330),(X-30,290)]; x.poly(pts,'water',.35*a)
    x.rect(X-3,560,6,156,'water',.40*a); x.poly([(X-6,565),(X-24,600),(X-15,640),(X-22,700),(X-6,712)],'mut',.38*a); x.poly([(X+6,565),(X+22,610),(X+13,650),(X+24,695),(X+6,712)],'mut',.38*a)
    x.rect(X-5,716,10,22,'mut',.5*a); x.rect(X-5,738,10,14,'water',.35*a); x.rect(X-5,752,10,34,'mut',.5*a); x.rect(X-5,786,10,86,'water',.35*a)
    for y in(716,738,752,769,786): x.line(X-11,y,X+11,y,'mut',3,.6*a)
    y0,y1=GYS[part] if isinstance(part,str) else part; yy=(y0+y1)/2; c.move_to(X+40,y0); c.line_to(X+50,y0); c.line_to(X+50,y1); c.line_to(X+40,y1); x.col('cut',a); c.set_line_width(4); c.stroke()
    x.poly([(X+54,yy),(X+70,yy-10),(X+70,yy+10)],'cut',a); x.text(txt or dict(gatun='Gatun Locks',dam='Gatun Dam',lake='Gatun Lake',cut='Culebra Cut',pedro='Pedro Miguel',mira='Miraflores',all='Whole canal')[part],X-46,yy+9,28,'txt',a,'r',sh=1)
