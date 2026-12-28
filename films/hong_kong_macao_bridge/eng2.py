"""Hong Kong-Zhuhai-Macao Bridge: 3D model that can be cut open along the near road of the tunnel. Meters. x along the
route (minus = Zhuhai and Macao, plus = Hong Kong), y across it (camera on the minus side), z above the water.
Parts are true to scale, the tunnel is shortened to 11 of its 33 pieces."""
from eng import *
import eng
NE,EL=11,180.; HT=NE*EL/2; IC,IA,IB=HT+312.,318.,96.; YC=-10.    # tunnel half length, island centre and half axes, cutting plane
BED=-10.; TW,TH=37.95,11.4
P.update(mud=hx('#6d5a48'),mud2=hx('#574a41'),clay=hx('#43393a'),fill=hx('#8a7156'),sand=hx('#c9a36c'),stone=hx('#8d8a82'),con=hx('#b9b3a6'),road=hx('#4a565d'))
_tp=PchipInterpolator([0,220,420,620,820,990],[-44.5,-44,-41,-33.5,-23.8,-14.8])
def tb(u): return float(_tp(min(abs(u),HT)))                      # underside of the tunnel
def rz(u):
    """road level"""
    a=abs(u)
    if a<=HT: return tb(a)+1.6
    if a<=1340: return mix(tb(HT)+1.6,5.6,ss((a-HT)/350)*.35+.65*(a-HT)/350)
    if a<=1600: return 5.6
    return dkz(u)
def dkz(u):
    """bridge deck, top"""
    a=abs(u)
    if a<1600: return 5.6
    if u<0: return mix(5.6,26,ss((a-1600)/520))+22*math.exp(-((a-NAV)/620)**2)
    return mix(5.6,22,ss((a-1600)/600))
NAV=2900.                                                          # big cable-stayed bridge, 458 m between its towers
def by(u):
    """the bridge curves away behind the islands"""
    a=abs(u); return 0. if a<1500 else (a-1500)**2/(5200. if u<0 else 3600.)*(1 if a<3300 else 1)+0. if a<4000 else 0.+(2500**2)/(5200. if u<0 else 3600.)+(a-4000)*2*2500/(5200. if u<0 else 3600.)
SEA={'dusk':('#c79a68','#2c6a7c','#174a60'),'night':('#2a4c60','#123246','#0b2231'),'day':('#cfe0dc','#3f8ea0','#1f6680')}
class CamZ(Cam):
    """camera that stretches everything below the water by vz"""
    vz=1.
    def zz(s,v):
        v=np.asarray(v,float)
        if s.vz==1: return v
        v=v.copy(); v[...,2]=np.where(v[...,2]<0,v[...,2]*s.vz,v[...,2]); return v
    def pj(s,v): return Cam.pj(s,s.zz(v))
def dep(cam,p): p=cam.zz(p) if hasattr(cam,'zz') else np.asarray(p,float); return (p-cam.pos)@cam.R[2]
SKY['storm']=[(0,'#0c1318'),(.65,'#243239'),(1,'#4f6166')]; SEA['storm']=('#43555b','#1b3a47','#0c222d')
def KX(k,vz=1.):
    """camera keys (t, x along the route, z, yaw, pitch, dist, cx, cy[, depth stretch])"""
    a=np.array(k,float); a[:,5]=np.log(a[:,5]); i=PchipInterpolator(a[:,0],a[:,1:])
    def f(t):
        r=i(cl(t,a[0,0],a[-1,0])); c=CamZ((r[0],0,r[1]),r[2],r[3],math.exp(r[4]),1700,r[5],r[6]); c.vz=r[7] if len(r)>7 else vz; return c
    return f
def segs(x,cam,A,B,col,w,a=1.,near=6.):
    A,B=np.asarray(A,float).reshape(-1,3),np.asarray(B,float).reshape(-1,3)
    if not len(A): return
    k=(dep(cam,A)>near)&(dep(cam,B)>near)
    if not k.any(): return
    p,q=cam.pj(A[k]),cam.pj(B[k]); c=x.c
    for u,v in zip(p.tolist(),q.tolist()): c.move_to(*u); c.line_to(*v)
    x.col(col,a); c.set_line_width(w); c.stroke()
def pol(x,cam,pts,fill,a=1.,stroke=None,w=2,sa=None,near=5):
    p=np.asarray(pts,float)
    if dep(cam,p).min()<near: return None
    v=cam.pj(p); x.poly(v,fill,a,stroke=stroke,w=w,sa=sa); return v
def pline(x,cam,pts,col,w,a=1.,near=8.):
    q=np.asarray(pts,float); q=q[dep(cam,q)>near]
    if len(q)>1: x.poly(cam.pj(q),None,stroke=col,w=w,close=False,sa=a)
def band(x,cam,us,z0,z1,col,a=1.,y=YC,hatch=0,edge=None,ew=2.,near=12.):
    """vertical face in the cutting plane between two height curves"""
    us=np.asarray(us,float); q=np.stack([us,np.full(len(us),y),np.zeros(len(us))],1); us=us[dep(cam,q)>near]
    if len(us)<2: return None
    f=lambda z:z if callable(z) else (lambda u:z)
    A=cam.pj(np.array([[u,y,f(z0)(u)] for u in us])); B=cam.pj(np.array([[u,y,f(z1)(u)] for u in us])); v=np.concatenate([A,B[::-1]]); x.poly(v,col,a)
    if hatch: x.hatch([tuple(p) for p in v.tolist()],gap=hatch,a=.5*a,w=1.6)
    if edge: x.poly(v,None,stroke=edge,w=ew,sa=.6*a)
    return v
def bx(x,cam,x0,x1,y0,y1,z0,z1,cols,a=1.,edge=None,ew=1.5):
    """box; cols = front, side, top"""
    P0=cam.pos
    if dep(cam,[[x0,y0,z0],[x1,y0,z0],[x0,y1,z1],[x1,y1,z1]]).min()<6: return
    v=lambda q:cam.pj(np.array(q,float))
    if P0[1]>y1: x.poly(v([[x0,y1,z0],[x1,y1,z0],[x1,y1,z1],[x0,y1,z1]]),cols[0],a,stroke=edge,w=ew)
    if P0[0]<x0: x.poly(v([[x0,y0,z0],[x0,y1,z0],[x0,y1,z1],[x0,y0,z1]]),cols[3] if len(cols)>3 else cols[1],a,stroke=edge,w=ew)
    if P0[0]>x1: x.poly(v([[x1,y0,z0],[x1,y1,z0],[x1,y1,z1],[x1,y0,z1]]),cols[1],a,stroke=edge,w=ew)
    if P0[1]<y0: x.poly(v([[x0,y0,z0],[x1,y0,z0],[x1,y0,z1],[x0,y0,z1]]),cols[0],a,stroke=edge,w=ew)
    if P0[2]>z1: x.poly(v([[x0,y0,z1],[x1,y0,z1],[x1,y1,z1],[x0,y1,z1]]),cols[2],a,stroke=edge,w=ew)
WHITE=(hx('#b7b0a2'),hx('#7f796f'),hx('#e6ddcb'),hx('#cfc6b5')); CON=(hx('#a99d8c'),hx('#7b7164'),hx('#d3c8b6'),hx('#cbbfac'))
ccol=lambda n:mixc(hx('#6c6458'),hx('#e2d7c3'),.5+.5*float(n[0]*SUN[0]+n[1]*SUN[1]))
rcol=lambda n:mixc(hx('#4f4a45'),hx('#a2907a'),.5+.5*float(n[0]*SUN[0]+n[1]*SUN[1]))
gcol=lambda n:mixc(hx('#28505f'),hx('#e8b98a'),(.5+.5*float(n[0]*SUN[0]+n[1]*SUN[1]))**1.6)
def pris(x,cam,poly,z0,z1,colf,cap,a=1.,near=8):
    n=len(poly); lo3=np.column_stack([poly,np.full(n,z0)]); hi3=np.column_stack([poly,np.full(n,z1)])
    if min(dep(cam,lo3).min(),dep(cam,hi3).min())<near: return
    q=np.roll(poly,-1,0); e=q-poly; ln=np.hypot(e[:,0],e[:,1])+1e-9; nr=np.stack([e[:,1],-e[:,0]],1)/ln[:,None]; mid=(poly+q)/2
    vis=((cam.pos[:2]-mid)*nr).sum(1)>0; lo=cam.pj(lo3); hi=cam.pj(hi3)
    for j in np.argsort(-np.hypot(*(cam.pos[:2]-mid).T)):
        if vis[j]: j2=(j+1)%n; x.poly([lo[j],lo[j2],hi[j2],hi[j]],colf(nr[j]),a,stroke=colf(nr[j]),w=.8)
    if cam.pos[2]>z1 and cap: x.poly(hi,cap,a)
def frus(x,cam,A,B,z0,z1,colf,cap,a=1.):
    """sloping bank between two outlines"""
    n=len(A); lo3=np.column_stack([A,np.full(n,z0)]); hi3=np.column_stack([B,np.full(n,z1)])
    if min(dep(cam,lo3).min(),dep(cam,hi3).min())<8: return
    q=np.roll(A,-1,0); e=q-A; ln=np.hypot(e[:,0],e[:,1])+1e-9; nr=np.stack([e[:,1],-e[:,0]],1)/ln[:,None]; mid=(A+q)/2; lo=cam.pj(lo3); hi=cam.pj(hi3)
    vis=((cam.pos[:2]-mid)*nr).sum(1)>-(cam.pos[2]*2.2)
    for j in np.argsort(-np.hypot(*(cam.pos[:2]-mid).T)):
        if vis[j]: j2=(j+1)%n; x.poly([lo[j],lo[j2],hi[j2],hi[j]],colf(nr[j]),a,stroke=colf(nr[j]),w=.8)
    if cap: x.poly(hi,cap,a)
def oval(X,rx,ry,n=44,p=.72): e=np.linspace(0,2*math.pi,n,endpoint=False); f=lambda v:np.sign(v)*abs(v)**p; return np.stack([X+rx*f(np.cos(e)),ry*f(np.sin(e))],1)
def clipy(poly,y0=YC,y1=1e4): return ccw(Polygon(poly).intersection(box(-1e5,y0,1e5,y1)))
ISL={s:(oval(s*IC,IA,IB),oval(s*IC,IA-13,IB-13)) for s in(-1,1)}; ISLC={s:(clipy(ISL[s][0]),clipy(ISL[s][1])) for s in(-1,1)}
ISW=5.6
def cans(s,n=61):
    """centres of the steel cans around one island"""
    p=oval(s*IC,IA+4,IB+4,400); d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.vstack([p,p[:1]]),axis=0).T))]; q=np.linspace(0,d[-1],n,endpoint=False); pp=np.vstack([p,p[:1]]); return np.stack([np.interp(q,d,pp[:,0]),np.interp(q,d,pp[:,1])],1)
CANS={-1:cans(-1,61),1:cans(1,59)}
def horiz(x,cam,kind):
    c=x.c; hor=horizon(cam); g=C.LinearGradient(0,min(hor-900,0) if hor>200 else hor-900,0,hor)
    for o,q in SKY[kind]: g.add_color_stop_rgb(o,*hx(q))
    c.set_source(g); c.paint()
    if kind=='night':
        for a,b,r in eng._st:
            if b*hor*.9<hor: x.circ(a*W,b*hor*.85,r*1.5+.4,'txt',.15+.5*r)
    S=SEA[kind]; g=C.LinearGradient(0,hor,0,hor+520); g.add_color_stop_rgb(0,*hx(SKY[kind][-1][1])); g.add_color_stop_rgb(.09,*hx(S[1])); g.add_color_stop_rgb(1,*hx(S[2])); c.set_source(g); c.rectangle(0,hor,W,H-hor+50); c.fill(); return hor
_hr=np.random.default_rng(21)
def _ridge(u,y,k):
    n=sum(a*math.sin(f*u+p+y*.0013) for f,p,a in(((.0011,.4,1.),(.0027,1.9,.55),(.0059,4.,.28),(.0131,2.2,.12)))); return n
HP=[]
for y,h,s in((15000,760,1),(12500,640,1),(10500,520,1),(8800,360,1),(15500,300,-1),(13000,190,-1)):
    U=np.linspace(-1500,16000,70)*s if s>0 else np.linspace(-15000,-2500,60); e=(U+1500)/6000 if s>0 else np.minimum(1,np.minimum((U+15000)/3000,(-2500-U)/3500)); e=np.clip(e,0,1)**.8
    HP.append((y,s,U,np.maximum(0,h*e*(.72+.30*np.array([_ridge(float(u),y,h) for u in U])))))
_cr=np.random.default_rng(5); TWR=sorted([(float(_cr.uniform(-14000,-4200)),float(_cr.uniform(11200,12400)),float(_cr.uniform(60,150)),float(40+330*_cr.random()**2.4)) for _ in range(90)]+[(float(_cr.uniform(2200,9800)),float(_cr.uniform(8000,8600)),float(_cr.uniform(50,120)),float(50+300*_cr.random()**2)) for _ in range(80)],key=lambda b:-b[1])
def hills(x,cam,kind='dusk',a=1.):
    b0=hx('#3a4b46') if kind!='night' else hx('#0c1a24'); hz=hx(SKY[kind][-1][1])
    def twr(lo,hi):
        for X,y,w,h in TWR:
            if lo<=y<hi:
                if dep(cam,[[X,y,0]])[0]<100: continue
                v=cam.pj(np.array([[X-w/2,y,0],[X+w/2,y,0],[X+w/2,y,h],[X-w/2,y,h]]))
                if v[1][0]<0 or v[0][0]>W: continue
                x.poly(v,mixc(b0,hz,.62 if y>9000 else .50),a)
                if kind=='night': x.rect(v[3][0]+2,mix(v[3][1],v[0][1],.4),2.4,2.4,'steel',.7*a)
    for i,(y,s,U,Z) in enumerate(HP):
        d=dep(cam,np.stack([U,np.full(len(U),y),Z],1)); k=d>60
        if k.sum()<2: continue
        u,z=U[k],Z[k]; p=cam.pj(np.stack([u,np.full(len(u),y),z],1)); q=cam.pj(np.stack([u,np.full(len(u),y),np.zeros(len(u))],1)); x.poly(np.concatenate([p,q[::-1]]),mixc(b0,hz,(.74,.62,.50,.38,.80,.70)[i]),a)
    twr(9000,20000); twr(0,9000)
def ocean(x,cam,kind='dusk',front=1.,t=0.,waves=True,land=True,soil=True,fill=1.,trench=1.):
    """front: 1 closed sea, 0 cut open at YC. trench: 0 untouched seafloor, 1 dug. fill: mud back in the trench"""
    c=x.c; hor=horiz(x,cam,kind)
    if land: hills(x,cam,kind)
    r=np.random.default_rng(3)
    if waves:
        n=170; X=r.uniform(-4200,4200,n)+t*6; Y=YC+20+6500*r.random(n)**2.2; L=r.uniform(14,70,n)
        if front>=1: Y[:70]=-10-1500*r.random(70)**1.4
        Q=np.stack([X,Y,np.zeros(n)],1); d=dep(cam,Q); R=Q.copy(); R[:,0]+=L; p,q=cam.pj(Q),cam.pj(R)
        for i in range(n):
            if d[i]>60 and -60<p[i][0]<W+60 and p[i][1]>hor+6: x.line(*p[i],*q[i],'txt',1.6,.13+.08*math.sin(t*1.4+i))
    if front>=1: return
    US=np.concatenate([np.linspace(-9000,-1700,12),np.linspace(-1690,1690,140),np.linspace(1700,9000,12)])
    if soil: soils(x,cam,US,fill,trench)
_sr=np.random.default_rng(9); _sg=np.stack([_sr.uniform(-1700,1700,700),-10-90*_sr.random(700)**1.2,_sr.uniform(5,26,700)],1)
def trz(u,trench=1.):
    """bottom of the dredged trench"""
    a=abs(u); 
    if a>=HT+4: return BED
    return mix(BED,min(BED,tb(u)-1.6),trench)
def soils(x,cam,US,fill=1.,trench=1.):
    c=x.c; f=lambda u:trz(u,trench); top=lambda u:mix(f(u),BED,fill)
    y0=cam.p1(0,YC,0)[1]; y1=cam.p1(0,YC,-46)[1]; v=band(x,cam,US,0.,top,'#1d6480')
    if v is not None:
        g=C.LinearGradient(0,y0,0,max(y1,y0+4)); g.add_color_stop_rgb(0,*hx('#2f87a3')); g.add_color_stop_rgb(1,*hx('#0f4059')); c.move_to(*v[0]); [c.line_to(*p) for p in v[1:]]; c.close_path(); c.set_source(g); c.fill()
    band(x,cam,US,BED,-3000.,'clay'); band(x,cam,US,-78,-3000.,'#392f33')
    for z0,z1,col in((BED,-26,'mud'),(-26,-50,'mud2')): band(x,cam,US,z0,z1,col)
    A=_sg[:,0:1]*0+YC; Q=np.stack([_sg[:,0],A[:,0],_sg[:,1]],1); R=Q.copy(); R[:,0]+=_sg[:,2]; k=[i for i in range(len(Q)) if not(abs(Q[i][0])<HT and Q[i][2]>trz(Q[i][0],trench)-1)]; segs(x,cam,Q[k],R[k],'ink',max(1.3,min(3,.35*cam.sc((cam.t[0],YC,-30)))),.24)
    IN=[u for u in np.linspace(-HT-4,HT+4,90)]
    if trench>0:
        band(x,cam,IN,BED,lambda u:f(u),'#1d6480' if fill<1 else 'fill')
        if 0<fill<1: band(x,cam,IN,top,f,'fill')
        if fill<1:
            v=band(x,cam,IN,BED,top,'#17536e')
    pline(x,cam,[[u,YC,top(u)] for u in US],'#f0d5a0',2.6); pline(x,cam,[[u,YC,0] for u in US],'#bfe4ee',2.4,.85)
def seafront(x,cam,front,kind='dusk'):
    """closes the sea in front of the slice"""
    if front<=0: return
    S=SEA[kind]; hor=horizon(cam); c=x.c; us=np.concatenate([np.linspace(-9000,-1700,12),np.linspace(-1690,1690,60),np.linspace(1700,9000,12)]); q=np.stack([us,np.full(len(us),YC),0*us],1); q=q[dep(cam,q)>12]
    if len(q)<2: return
    lo=cam.pj(q); g=C.LinearGradient(0,hor,0,hor+520); g.add_color_stop_rgba(0,*hx(S[1]),front); g.add_color_stop_rgba(1,*hx(S[2]),front); c.move_to(*lo[0]); [c.line_to(*v) for v in lo[1:]]; c.line_to(lo[-1][0]+4000,H*5); c.line_to(lo[0][0]-4000,H*5); c.close_path(); c.set_source(g); c.fill()
def tunnelcut(x,cam,k0=-HT,k1=HT,a=1.,t=0.,hl=None,cars_=True,joints=True,gravel=True):
    """the tunnel, sliced: roof, floor, road, joints. Drawn between k0 and k1"""
    if k1-k0<2: return
    us=np.linspace(k0,k1,max(6,int((k1-k0)/30)+1)); px=cam.sc((0,YC,-40))
    if gravel: band(x,cam,us,lambda u:tb(u)-1.6,tb,'stone',a)
    band(x,cam,us,tb,lambda u:tb(u)+TH,'#141d26',a)
    band(x,cam,us,lambda u:tb(u)+1.5,lambda u:tb(u)+TH-1.5,'#22313b',a); band(x,cam,us,lambda u:tb(u)+TH-2.6,lambda u:tb(u)+TH-2.1,'#ffe2a8',.75*a)
    ht=max(6,min(14,1.5*px)) if px>1.5 else 0
    band(x,cam,us,tb,lambda u:tb(u)+1.6,'cut',a,hatch=ht); band(x,cam,us,lambda u:tb(u)+TH-1.6,lambda u:tb(u)+TH,'cut',a,hatch=ht)
    if joints:
        for i in range(NE+1):
            u=-HT+i*EL
            if k0-1<=u<=k1+1: segs(x,cam,[[u,YC,tb(u)-.3]],[[u,YC,tb(u)+TH+.3]],'steel',max(2.2,min(7,.9*px)),a)
    if hl is not None:
        i,k=hl; u0=-HT+i*EL; uu=np.linspace(u0,u0+EL,9)
        A=cam.pj(np.array([[u,YC,tb(u)-1] for u in uu])); B=cam.pj(np.array([[u,YC,tb(u)+TH+1] for u in uu])); x.poly(np.concatenate([A,B[::-1]]),None,stroke='steel',w=5,sa=k*a)
    if cars_: cars(x,cam,t,a,k0,k1,inside=True)
CARC=['#fff4e2','#ffcf5c','#7fd3de','#ff6a48']
def cars(x,cam,t,a=1.,u0=-3000,u1=3000,inside=False,n=None,seed=2):
    r=np.random.default_rng(seed); L=u1-u0; n=n or int(L/ (62 if inside else 46))
    for i in range(n):
        d=1 if (i%2 or inside) else -1; u=((r.uniform(0,L)+d*t*30)%L)+u0; y=(-YL(i) if d>0 else YL(i)) if not inside else YC; z=rz(u)+1.2; yy=y+by(u)
        if not inside and abs(u)<1190: continue
        if dep(cam,[[u,yy,z]])[0]<30: continue
        p=cam.p1(u,yy,z); s=cam.sc((u,yy,z)); w=5.2 if i%5 else 11.; h=1.9 if i%5 else 3.6; x.rect(p[0]-max(1.4,w/2*s),p[1]-max(.9,h*.5*s),max(2.8,w*s),max(1.8,h*s),CARC[i%4],a,r=min(4,.5*s))
def YL(i): return 3.5+3.6*(i%3)
def rampcut(x,cam,s,a=1.):
    """island, sliced: sand fill, can walls, ramp"""
    px=cam.sc((s*1200,YC,0)); U=lambda p,q,n=16:np.linspace(s*p,s*q,n); hi=IC+IA; lo=IC-IA+2
    band(x,cam,U(lo,hi,30),ISW,-34.,'sand',a)
    r=np.random.default_rng(7)
    if px>.9:
        for i in range(120): p=cam.p1(s*r.uniform(lo,hi),YC,r.uniform(-33,3)); x.circ(*p,max(1,.3*px),'ink',.22*a)
    band(x,cam,U(lo-24,lo,6),lambda u:mix(BED,ISW,cl((abs(u)-lo+24)/24)),BED,'stone',a); band(x,cam,U(hi,hi+24,6),lambda u:mix(ISW,BED,cl((abs(u)-hi)/24)),BED,'stone',a)
    # covered part, then open ramp
    q=[u for u in np.linspace(HT,1180,12)]; m=[u for u in np.linspace(1180,1340,10)]
    fl=lambda u:rz(u); ht=max(6,min(13,1.5*px)) if px>1.5 else 0
    band(x,cam,[s*u for u in q],lambda u:fl(u)-1.6,lambda u:min(ISW,fl(u)+9.8),'#22313b',a); band(x,cam,[s*u for u in m],lambda u:fl(u)-1.6,ISW+.4,'#2a3b46',a)
    band(x,cam,[s*u for u in q]+[s*u for u in m],fl,lambda u:fl(u)-1.7,'cut',a,hatch=ht); band(x,cam,[s*u for u in q],lambda u:min(ISW+1,fl(u)+8.3),lambda u:min(ISW+2.4,fl(u)+9.8),'cut',a,hatch=ht)
    for u in(lo+4,lo+26,hi-26,hi-4): segs(x,cam,[[s*u,YC,3]],[[s*u,YC,-40]],'steel',max(2.4,min(8,.7*px)),a)
    pline(x,cam,[[s*lo,YC,ISW]]+[[s*u,YC,ISW] for u in(1180,)],'#f3d9a8',2.4,a); pline(x,cam,[[s*1340,YC,ISW],[s*hi,YC,ISW]],'#f3d9a8',2.4,a)
def pal(x,cam,X,Y,z,h,a=1.):
    p=cam.p1(X,Y,z); s=cam.sc((X,Y,z)); 
    if s<.4: return
    x.circ(p[0],p[1]-h*s*.55,h*s*.5,'#4c6a4a',a); x.circ(p[0]-h*s*.14,p[1]-h*s*.68,h*s*.28,'#6d8a55',a)
def island(x,cam,s,a=1.,cut=False,build=1.,road_=True,t=0.,green=True):
    O,I=(ISLC if cut else ISL)[s]
    frus(x,cam,O,I,0.,ISW,rcol,None,a)
    top=cam.pj(np.column_stack([I,np.full(len(I),ISW)]))
    if min(dep(cam,np.column_stack([I,np.full(len(I),ISW)])))<8: return
    x.poly(top,'#c3a274',a,stroke='#e9d3a4',w=1.6)
    J=np.stack([s*IC+(I[:,0]-s*IC)*.93,I[:,1]*.86 if not cut else np.where(I[:,1]<YC+1,I[:,1],I[:,1]*.86)],1); x.poly(cam.pj(np.column_stack([J,np.full(len(J),ISW)])),'#8f8a5f' if green else '#c3a274',.75*a if green else 0)
    y0=YC if cut else -17
    if road_:
        # deck on the island, open ramp slot, mouth of the tunnel
        pol(x,cam,[[s*1335,y0,ISW+.1],[s*(IC+IA),y0,ISW+.1],[s*(IC+IA),17,ISW+.1],[s*1335,17,ISW+.1]],'road',a)
        U=np.linspace(1180,1340,9); fl=[[s*u,17,rz(u)] for u in U]; fn=[[s*u,y0,rz(u)] for u in U]
        pol(x,cam,[[s*1180,y0,ISW],[s*1340,y0,ISW],[s*1340,17,ISW],[s*1180,17,ISW]],'#1c2a34',a)
        pol(x,cam,fn+fl[::-1],'road',a); pol(x,cam,fl+[[s*1340,17,ISW+.4],[s*1180,17,ISW+.4]],'#8d8577',a)
        pol(x,cam,[[s*1180,y0,rz(1180)],[s*1180,17,rz(1180)],[s*1180,17,ISW+.6],[s*1180,y0,ISW+.6]],'#0b131a',a)
        L=[[s*u,0 if not cut else 4,rz(u)+.2] for u in np.linspace(1182,IC+IA,14)]; pline(x,cam,L,'#e9dcc6',max(1.2,.5*cam.sc((s*1300,0,5))),.8*a)
        pline(x,cam,[[s*1180,17,ISW+.6],[s*1180,y0,ISW+.6]],'cut',max(2.5,1.4*cam.sc((s*1180,0,5))),a)
    if build>0:
        B=[(s*1085,62,40,0,9),(s*1088,54,33,9,17),(s*1092,43,25,17,23),(s*1096,28,17,23,28)]
        for X,rx,ry,z0,z1 in B:
            q=oval(X,rx,ry,30,.8); q=q if not cut else clipy(q,YC); pris(x,cam,q,ISW+z0*build,ISW+(z0+(z1-z0)*.62)*build,gcol,'#e9e0cf',a); q2=oval(X,rx+3,ry+3,30,.8); q2=q2 if not cut else clipy(q2,YC); pris(x,cam,q2,ISW+(z0+(z1-z0)*.62)*build,ISW+z1*build,ccol,'#efe6d4',a)
    if green:
        r=np.random.default_rng(11+s)
        for i in range(34):
            X=s*IC+r.uniform(-.8,.8)*IA; Y=r.choice([-1,1])*r.uniform(26,70); 
            if cut and Y<0 or abs(abs(X)-1090)<75: continue
            pal(x,cam,X,Y,ISW,9,a)
def deckseg(x,cam,U,a=1.):
    """steel box deck of the bridge, 33 m wide"""
    w=16.5
    for u0,u1 in sorted(zip(U,U[1:]),key=lambda p:-math.hypot((p[0]+p[1])/2-cam.pos[0],by((p[0]+p[1])/2)-cam.pos[1])):
        z0,z1=dkz(u0),dkz(u1); y0,y1=by(u0),by(u1); s=cam.sc(((u0+u1)/2,y0,z0))
        T=lambda dy,dz:[[u0,y0+dy,z0+dz],[u1,y1+dy,z1+dz]]; f=lambda A,B:A+B[::-1]
        if cam.pos[2]>z0: pol(x,cam,f(T(-w,0),T(w,0)),'road',a); pol(x,cam,f(T(-1,.3),T(1,.3)),'#8d8577',a)
        pol(x,cam,f(T(-w,.9),T(-w,-1.6)),'#e3d8c6',a); pol(x,cam,f(T(-w,-1.6),T(-7,-4.6)),'#8d8578',a)
        pol(x,cam,f(T(w,1),T(w,0)),'#b8ad9b',a)
def pierb(x,cam,u,a=1.,foot=False):
    z=dkz(u)-4.4; y=by(u); s=cam.sc((u,y,0)); 
    if z<3: return
    bx(x,cam,u-2,u+2,y-5.4,y+5.4,-1,z-3,WHITE,a); bx(x,cam,u-2.2,u+2.2,y-9,y+9,z-3.4,z,WHITE,a)
def stay(x,cam,a=1.,h=1.,cables=1.):
    """cable-stayed channel bridge with its two H towers and the knot"""
    for d in(-1,1):
        u=-NAV+d*229; y=by(u); z1=163*h
        for sy in(1,-1):
            q=lambda z,dy:[u,y+sy*(20-6*cl((z-60)/100)+dy),z]; s=cam.sc((u,y,80)); pline(x,cam,[q(-1,0),q(60,0),q(z1,0)],'#8a8274',max(2,7.2*s),a); pline(x,cam,[q(-1,-.8),q(60,-.8),q(z1,-.8)],'#e6dccb',max(1.4,4.6*s),a)
        s=cam.sc((u,y,140))
        if h>.95: 
            for A,B in(((14,150),(-14,122)),((-14,150),(14,122)),((14,122),(-14,122)),((14,150),(-14,150))): pline(x,cam,[[u,y+A[0],A[1]],[u,y+B[0],B[1]]],'cut',max(1.6,3.6*s),a)
        segs(x,cam,[[u,y-19,dkz(u)-8]],[[u,y+19,dkz(u)-8]],'#cfc6b5',max(1.6,6*s),a)
        if cables>0:
            for sy in(1,-1):
                A=[];B=[]
                for i in range(14):
                    for e in(-1,1): v=u+e*(18+i*15.2); A.append([u,y+sy*14.4,z1*(.64+.026*i)]); B.append([v,by(v)+sy*15.6,dkz(v)+.6])
                segs(x,cam,A,B,'#f3dcc0' if sy<0 else '#a9a094',max(.8,.45*s),.85*a*cables)
def dolph(x,cam,u,a=1.,h=1.,tilt=0.):
    """steel tower shaped like a dolphin"""
    y=by(u); z=dkz(u); pts=[(-7,0),(7,0),(8,30),(6,58),(4,78),(9,88),(3,92),(0,104),(-5,96),(-10,80),(-11,55),(-9,28)]; c0,s0=math.cos(tilt),math.sin(tilt)
    p=[[u+(px*c0+pz*h*s0),y,z+(pz*h*c0-px*s0)] for px,pz in pts]; pol(x,cam,p,'#c9d3d6',a,stroke='#7e8c92',w=1.4)
def span_(a0,a1,st): return np.linspace(a0,a1,max(2,int(round(abs(a1-a0)/st))+1))
def bridges(x,cam,a=1.,west=1.,east=1.,t=0.,traffic=1.,piers=1.,tow=1.,cab=1.):
    """west and east: how far the deck has grown from the islands"""
    it=[]
    for s,k in((-1,west),(1,east)):
        end=5600 if s<0 else 5200
        if piers>0:
            for u in np.arange(1710,1710+(end-1710)*piers,110):
                if s<0 and (abs(u-NAV)<250): continue
                it.append((u*s,0))
        if k>0:
            U=span_(1590,1590+(end-1590)*k,55 if True else 110)*s
            it+=[((p+q)/2,1,p,q) for p,q in zip(U,U[1:])]
    it.sort(key=lambda i:-math.hypot(i[0]-cam.pos[0],by(i[0])-cam.pos[1]) -(0 if len(i)>2 else 1.))
    for i in it:
        if len(i)==2: pierb(x,cam,i[0],a)
        else: deckseg(x,cam,[i[2],i[3]],a)
    if west>.62 or tow<1: stay(x,cam,a,tow,cab if west>.45 else 0)
    if west>.95 and tow>=1:
        for u in(-4180,-4440,-4700): dolph(x,cam,u,a)
    if traffic>0:
        if west>=1: cars(x,cam,t,a*traffic,-5200,-1180,n=80,seed=2)
        if east>=1: cars(x,cam,t,a*traffic,1180,5000,n=70,seed=3)
def link(x,cam,t=0.,cut=False,a=1.,west=1.,east=1.,iw=1.,ie=1.,build=1.,tk=(-HT,HT),traffic=1.,piers=1.,tow=1.,cab=1.,hl=None,green=True,road_=True):
    """everything: bridges, islands, and when cut the tunnel under the sea"""
    bridges(x,cam,a,west,east,t,traffic,piers,tow,cab)
    order=(-1,1) if cam.pos[0]>0 else (1,-1)
    for s in order:
        k=iw if s<0 else ie
        if k>0:
            if cut: rampcut(x,cam,s,a*k)
            island(x,cam,s,a*k,cut,build,road_,t,green)
            if traffic>0 and build>0: cars(x,cam,t,a*traffic*k,1180 if s>0 else -IC-IA,IC+IA if s>0 else -1180,n=9,seed=5+s)
    if cut and tk: tunnelcut(x,cam,tk[0],tk[1],a,t,hl,cars_=traffic>0)
def ship(x,cam,u,y,L=110,col='#24404f',a=1.,d=1,z=0.,tank=False):
    if dep(cam,[[u,y,0]])[0]<60: return
    q=lambda l:cam.pj(np.array([[u+d*L*m,y,z+zz*L/110] for m,zz in l],float)); x.poly(q([(-.5,0),(.46,0),(.55,11),(-.5,9)]),col,a); x.poly(q([(-.46,9),(-.3,9),(-.3,26),(-.46,26)]),'#e9dcc6',a)
    if tank: x.poly(q([(-.26,10),(.44,10),(.44,12),(-.26,12)]),'#b8563f',a); return
    for i in range(5): x.poly(q([(-.24+i*.14,10),(-.12+i*.14,10),(-.12+i*.14,18),(-.24+i*.14,18)]),['#b8563f','#3f7f92','#d9a13f','#6c7f86','#b8563f'][i],a)
# ---------- flat parts ----------
def _box():
    o=Polygon([(-TW/2,0),(TW/2,0),(TW/2,TH-2.6),(TW/2-3.2,TH),(-TW/2+3.2,TH),(-TW/2,TH-2.6)]); w=14.45; h=[Polygon([(s*2.95,1.5),(s*(2.95+w),1.5),(s*(2.95+w),TH-3),(s*(2.95+w-1.6),TH-1.5),(s*3.9,TH-1.5),(s*2.95,TH-2.4)]) for s in(-1,1)]; h+=[box(-2.1,1.5,2.1,4.4),box(-2.1,4.9,2.1,7.2),box(-2.1,7.7,2.1,TH-1.5)]; return o,o.difference(unary_union(h)),h
BOXO,BOXS,BOXH=_box()
def hgeom(x,g,xf,col='cut',a=1.,gap=12,edge=True,hcol='cutd'):
    """filled and hatched section with holes"""
    if a<=.003: return
    geom(x,g,xf,col,a); c=x.c; c.save()
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        for r in [p.exterior]+list(p.interiors):
            q=xf(np.array(r.coords)); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path()
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(C.FILL_RULE_WINDING); b=xf(np.array(g.envelope.exterior.coords)); x0,y0=b.min(0); x1,y1=b.max(0); x.hatch([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],hcol,gap=gap,a=.55*a); c.restore(); c.new_path()
    if edge:
        for p in (g.geoms if hasattr(g,'geoms') else [g]):
            for r in [p.exterior]+list(p.interiors): x.poly(xf(np.array(r.coords)),None,stroke='txt',w=2,sa=.6*a)
def boxsec(x,X,Y,S,a=1.,t=0.,cars_=1.,air='#22313b',lights=1.,gap=12):
    """one piece of the tunnel seen end on; Y is its underside, S pixels per meter"""
    xf=lambda p:np.stack([X+p[:,0]*S,Y-p[:,1]*S],1); geom(x,BOXO,xf,air,a); hgeom(x,BOXS,xf,'cut',a,gap)
    for s in(-1,1):
        cx=X+s*(2.95+7.2)*S; x.rect(cx-7*S,Y-2.1*S,14*S,.6*S,'road',a)
        if lights>0:
            for d in(-3.6,3.6): x.rect(cx+d*S-1.*S,Y-(TH-1.9)*S,2*S,.35*S,'#ffe2a8',a*lights)
        if cars_>0:
            for i,d in enumerate((-4.6,0,4.6)):
                w,h=(2.,1.5) if (i+s)%3 else (2.6,3.6); y0=Y-2.1*S; col=CARC[(i*2+s)%4]; x.rect(cx+(d-w/2)*S,y0-(h+.35)*S,w*S,h*S,col,a*cars_,r=.35*S); x.rect(cx+(d-w/2+.25)*S,y0-(h+.05)*S,(w-.5)*S,.5*S,'#22313b',a*cars_,r=.12*S)
                for e in(-1,1): x.rect(cx+(d+e*w*.34-.2)*S,y0-.5*S,.4*S,.5*S,'ink',a*cars_); x.circ(cx+(d+e*w*.33)*S,y0-.85*S,.17*S,'#fff4c0' if s>0 else '#ff3b2a',a*cars_)
def mixpt(A,B,k): return (mix(A[0],B[0],k),mix(A[1],B[1],k))
# side gauge: a bridge tower above the water, the tunnel in the mud below
def gauge2(x,h,a=1.,txt=None):
    X,Y0,Y1=1822,872,150; y=lambda z:Y0-(z+58)/225*(Y0-Y1); s=1.9
    for d in(-1,1): x.poly([(X+d*22*s-4,y(0)),(X+d*22*s+4,y(0)),(X+d*14*s+4,y(163)),(X+d*14*s-4,y(163))],'mut',.42*a)
    for A,B in(((14,150),(-14,122)),((-14,150),(14,122)),((14,122),(-14,122)),((14,150),(-14,150))): x.line(X+A[0]*s,y(A[1]),X+B[0]*s,y(B[1]),'mut',4,.42*a)
    x.rect(X-24*s,y(44),48*s,9,'mut',.55*a); x.line(X-60,y(0),X+60,y(0),'water',2.4,.8*a); x.rect(X-60,y(BED),120,y(-54)-y(BED),'mud',.55*a)
    x.rect(X-19*s,y(-33),38*s,y(-44.5)-y(-33),'mut',.75*a); 
    for d in(-1,1): x.rect(X+d*9.4*s-7*s,y(-34.6),14*s,y(-43)-y(-34.6),'ink',.8*a)
    if isinstance(h,tuple):
        yy=y((h[0]+h[1])/2); st=txt; c=x.c; c.move_to(X+52,y(h[1])); c.line_to(X+62,y(h[1])); c.line_to(X+62,y(h[0])); c.line_to(X+52,y(h[0])); x.col('cut',a); c.set_line_width(4); c.stroke()
    else: yy=y(h); st=txt or unit(h)
    x.poly([(X+60,yy),(X+76,yy-10),(X+76,yy+10)],'cut',a); x.line(X-56,yy,X+60,yy,'cut',3,a); x.text(st,X-64,yy+9,28,'txt',a,'r',sh=1)
def crosscut(x,cam,u=-690.,t=0.,a=1.,z=None,ships=()):
    """everything in front of the plane x = u is taken away: water, mud and the tunnel seen end on, the island behind it.
    The camera looks toward the west island"""
    c=x.c; z=tb(u) if z is None else z; Y=np.linspace(-1500,1500,301); Y=Y[dep(cam,np.stack([np.full(301,u),Y,np.full(301,-60.)],1))>12]; f=lambda y0,y1,z0,z1:[[u,y0,z0],[u,y1,z0],[u,y1,z1],[u,y0,z1]]
    def face(z0,z1,col): 
        P0=[[u,y,z0] for y in Y]+[[u,y,z1] for y in Y[::-1]]; pol(x,cam,P0,col,a,near=1)
    face(0,BED,'#2a7d98'); face(BED,-27,'mud'); face(-27,-48,'mud2'); face(-48,-80,'clay'); face(-80,-400,'#392f33')
    r=np.random.default_rng(5); A=np.stack([np.full(150,u),r.uniform(-150,150,150),-12-60*r.random(150)],1); B=A.copy(); B[:,1]+=r.uniform(3,9,150); segs(x,cam,A,B,'ink',2,.25*a)
    pol(x,cam,[[u,-62,BED],[u,-24,z-1.8],[u,24,z-1.8],[u,62,BED]],'fill',a,stroke='#f3d9a8',w=2,sa=.6); pol(x,cam,f(-23,23,z-1.8,z),'stone',a)
    pline(x,cam,[[u,y,BED] for y in Y],'#f0d5a0',3,a); pline(x,cam,[[u,y,0] for y in Y],'#bfe4ee',3.4,a)
    xf=lambda p:cam.pj(np.column_stack([np.full(len(p),u),-np.asarray(p)[:,0],z+np.asarray(p)[:,1]])); s=cam.sc((u,0,z)); geom(x,BOXO,xf,'#22313b',a)
    for sd in(-1,1):
        cx=sd*(2.95+7.2); road_=[(cx-7,1.5),(cx+7,1.5),(cx+7,2.1),(cx-7,2.1)]; x.poly(xf(road_),'road',a)
        for d in(-3.6,3.6): x.poly(xf([(cx+d-1,TH-1.9),(cx+d+1,TH-1.9),(cx+d+1,TH-2.3),(cx+d-1,TH-2.3)]),'#ffe2a8',a)
        for i,d in enumerate((-4.6,0,4.6)):
            w,h=(2.,1.5) if (i+sd)%3 else (2.6,3.6); col=CARC[(i*2+sd)%4]; x.poly(xf([(cx+d-w/2,2.4),(cx+d+w/2,2.4),(cx+d+w/2,2.4+h),(cx+d-w/2,2.4+h)]),col,a); x.poly(xf([(cx+d-w/2+.25,1.5+h),(cx+d+w/2-.25,1.5+h),(cx+d+w/2-.25,2.1+h),(cx+d-w/2+.25,2.1+h)]),'#22313b',a)
            for e in(-1,1): q=xf([(cx+d+e*w*.33,3.)])[0]; x.circ(q[0],q[1],max(1.2,.17*s),'#fff4c0' if sd>0 else '#ff3b2a',a)
    hgeom(x,BOXS,xf,'cut',a,max(7,min(14,1.1*s)))
def shipy(x,cam,u,y,L=110,col='#24404f',a=1.,d=1):
    """ship crossing the route"""
    if dep(cam,[[u,y,0]])[0]<20: return
    q=lambda l:cam.pj(np.array([[u,y+d*L*m,zz*L/110] for m,zz in l],float)); x.poly(q([(-.5,0),(.46,0),(.55,11),(-.5,9)]),col,a); x.poly(q([(-.46,9),(-.3,9),(-.3,26),(-.46,26)]),'#e9dcc6',a)
    for i in range(5): x.poly(q([(-.24+i*.14,10),(-.12+i*.14,10),(-.12+i*.14,18+3*(i%2)),(-.24+i*.14,18+3*(i%2))]),['#b8563f','#3f7f92','#d9a13f','#6c7f86','#b8563f'][i],a)
