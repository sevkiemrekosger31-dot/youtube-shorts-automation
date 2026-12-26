"""Golden Gate Bridge: 3D model that can be cut open along the line of the near tower legs. Meters. x along the bridge
(minus = San Francisco, plus = Marin), y across it (camera on the bay side, minus), z above the water."""
from eng import *
import eng
TX,AX,YL=640.,983.,13.7; YC=-YL                      # tower, pylon, half distance between the cables; YC is the cutting plane
P.update(iop=hx('#d8502f'),iol=hx('#f38a62'),iod=hx('#8a2f1c'),rock=hx('#7a6552'),conc2=hx('#b9ad9b'))
ROCK1,ROCK2,ROCK3='#8d7459','#6a5545','#4a3b36'
def cz(u):
    a=abs(u)
    if a<=TX: return 81.5+146*(a/TX)**2
    if a<=AX: f=(a-TX)/(AX-TX); return mix(227.5,72,f)-4*9*f*(1-f)
    return 72-(a-AX)*(.30 if u<0 else .16)
def dz(u): a=abs(u); return 76.5-3*(a/TX)**2 if a<TX else 73.5-7.5*min(1,(a-TX)/(AX-TX))
_BP=[(-9000,70),(-2600,60),(-1700,38),(-1300,24),(-1080,6),(-985,2.5),(-960,-4),(-880,-13),(-720,-20),(-600,-22),(-430,-46),(-200,-84),(40,-113),(260,-92),(450,-44),(570,-16),(622,-5),(640,3),(690,9),(800,24),(950,52),(1100,78),(1400,120),(2600,170),(9000,190)]
_BU=np.arange(-9000,9001,5.); _BZ=PchipInterpolator([p[0] for p in _BP],[p[1] for p in _BP])(_BU)
def bed(u): return float(np.interp(u,_BU,_BZ))
BX=np.concatenate([np.linspace(-5200,-1500,10),np.linspace(-1400,1400,113),np.linspace(1500,5200,10)])
SEA={'dusk':('#c79a68','#2c6a7c','#174a60'),'night':('#2a4c60','#123246','#0b2231'),'day':('#cfe0dc','#3f8ea0','#1f6680')}
def dep(cam,p): return (np.asarray(p,float)-cam.pos)@cam.R[2]
def strip(cam,xs,z0,z1,y=YC):
    xs=np.asarray(xs,float); d=dep(cam,np.stack([xs,np.full(len(xs),y),np.zeros(len(xs))],1)); xs=xs[d>30]
    if len(xs)<2: return None
    a=cam.pj(np.stack([xs,np.full(len(xs),y),[z0(v) for v in xs]],1)); b=cam.pj(np.stack([xs,np.full(len(xs),y),[z1(v) for v in xs]],1)); return np.concatenate([a,b[::-1]])
def segs(x,cam,A,B,col,w,a=1.,near=6.):
    """many straight members in one stroke"""
    A,B=np.asarray(A,float).reshape(-1,3),np.asarray(B,float).reshape(-1,3)
    if not len(A): return
    k=(dep(cam,A)>near)&(dep(cam,B)>near)
    if not k.any(): return
    p,q=cam.pj(A[k]),cam.pj(B[k]); c=x.c
    for u,v in zip(p.tolist(),q.tolist()): c.move_to(*u); c.line_to(*v)
    x.col(col,a); c.set_line_width(w); c.stroke()
def pol(x,cam,pts,fill,a=1.,stroke=None,w=2,sa=None):
    p=np.asarray(pts,float)
    if dep(cam,p).min()<5: return
    x.poly(cam.pj(p),fill,a,stroke=stroke,w=w,sa=sa)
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
    if P0[2]<z0: x.poly(v([[x0,y0,z0],[x1,y0,z0],[x1,y1,z0],[x0,y1,z0]]),cols[1],a)
REDC=(hx('#cc4c2c'),hx('#8f3320'),hx('#f08a63'),hx('#e86b43')); CON=(hx('#a99d8c'),hx('#7b7164'),hx('#d3c8b6'),hx('#cbbfac'))
def ocol(n):
    k=.5+.5*float(n[0]*SUN[0]+n[1]*SUN[1]); return mixc(hx('#7a2a19'),hx('#f0713f'),k**1.15)
def pris(x,cam,poly,z0,z1,colf,cap,a=1.,flute=0):
    n=len(poly); q=np.roll(poly,-1,0); e=q-poly; ln=np.hypot(e[:,0],e[:,1]); nr=np.stack([e[:,1],-e[:,0]],1)/ln[:,None]; mid=(poly+q)/2
    lo3=np.column_stack([poly,np.full(n,z0)]); hi3=np.column_stack([poly,np.full(n,z1)])
    if min(dep(cam,lo3).min(),dep(cam,hi3).min())<6: return
    vis=((cam.pos[:2]-mid)*nr).sum(1)>0; lo=cam.pj(lo3); hi=cam.pj(hi3)
    for j in np.argsort(-np.hypot(*(cam.pos[:2]-mid).T)):
        if not vis[j]: continue
        j2=(j+1)%n; x.poly([lo[j],lo[j2],hi[j2],hi[j]],colf(nr[j]),a)
        if flute and math.hypot(*(lo[j2]-lo[j]))>14 and ln[j]>2.4:
            for f in ((.18,.36),(.64,.82)):
                m=lambda A,B,k:A+(B-A)*k; x.poly([m(lo[j],lo[j2],f[0]),m(lo[j],lo[j2],f[1]),m(hi[j],hi[j2],f[1]),m(hi[j],hi[j2],f[0])],'ink',.24*a)
    if cam.pos[2]>z1: x.poly(hi,cap,a)
# tower: stages (z0, z1, half length along the bridge, half width across); 15x9 cells at the base, 7x3 at the top
STG=[(13.4,48,8.0,4.8),(48,74,7.4,4.4),(74,120.5,6.4,3.7),(120.5,163,5.5,3.0),(163,197.5,4.7,2.4),(197.5,227.5,3.75,1.9)]
STR=[(114.6,126.8,3),(158.5,168.6,2.6),(193.5,201.8,2.2),(220.2,227.5,1.8)]
def notch(X,Y,ax,by): i,j=ax*.72,by*.70; return ccw(Polygon([(X-i,Y-by),(X+i,Y-by),(X+i,Y-j),(X+ax,Y-j),(X+ax,Y+j),(X+i,Y+j),(X+i,Y+by),(X-i,Y+by),(X-i,Y+j),(X-ax,Y+j),(X-ax,Y-j),(X-i,Y-j)]))
_nt={(s,sy,i):notch(s*TX,sy*YL,g[2],g[3]) for s in(-1,1) for sy in(-1,1) for i,g in enumerate(STG)}
def leg(x,cam,s,sy,top,a=1.):
    for i,(z0,z1,ax,by) in enumerate(STG):
        if top<=z0: break
        pris(x,cam,_nt[s,sy,i],z0,min(z1,top),ocol,'iol',a,1)
    if top>=227.4: bx(x,cam,s*TX-2.6,s*TX+2.6,sy*YL-1.5,sy*YL+1.5,227.5,230.5,REDC,a)
def cutleg(x,cam,s,top,a=1.):
    """near leg sliced: hollow steel cells"""
    X=s*TX; px=cam.sc((X,YC,120)); q=lambda a0,b0,a1,b1:[[X+a0,YC,b0],[X+a1,YC,b0],[X+a1,YC,b1],[X+a0,YC,b1]]
    n=(15,13,11,9,8,7)
    for i,(z0,z1,ax,by) in enumerate(STG):
        if top<=z0: break
        z1=min(z1,top); pol(x,cam,q(-ax,z0,ax,z1),'inner',a); m=n[i]; st=1
        while 2*ax/m*st*px<5 and st<m: st+=1
        A=[];B=[]
        for k in range(0,m+1,st): u=-ax+2*ax*k/m; A.append([X+u,YC,z0]); B.append([X+u,YC,z1])
        segs(x,cam,A,B,'steel',max(1.,min(4,.16*px)),.8*a); A=[];B=[]; z=math.ceil(z0/10.67)*10.67
        while z<z1: A.append([X-ax,YC,z]); B.append([X+ax,YC,z]); z+=10.67
        segs(x,cam,A,B,'steel',max(1.2,min(4,.14*px)),.9*a)
        for u in(-ax,ax): segs(x,cam,[[X+u,YC,z0]],[[X+u,YC,z1]],'steel',max(2.4,min(7,.42*px)),a)
        segs(x,cam,[[X-ax,YC,z1]],[[X+ax,YC,z1]],'steel',max(2,min(6,.3*px)),a)
def strutw(z): return next(g for g in STG if z<=g[1])
def strut(x,cam,s,i,a=1.):
    z0,z1,t=STR[i]; y=YL-strutw(z0)[3]*.8; X=s*TX; bx(x,cam,X-t,X+t,-y,y,z0,z1,REDC,a); px=cam.sc((X,0,z0))
    if px>.8:
        for sy in(-1,1):
            for k,(w,h) in enumerate(((3.2,2.6),(1.7,5.0))): y0=sy*y; y1=sy*(y-w); bx(x,cam,X-t*.9,X+t*.9,min(y0,y1),max(y0,y1),z0-h,z0,REDC,a)
        for sd in(-1,1):
            if (cam.pos[0]-X)*sd>t: X1=X+sd*t; A=[[X1,v,z0+1.2] for v in np.linspace(-y*.8,y*.8,9)]; B=[[X1,v,z1-1.2] for v in np.linspace(-y*.8,y*.8,9)]; segs(x,cam,A,B,'ink',max(1,.35*px),.28*a)
def xbrace(x,cam,s,top,a=1.):
    X=s*TX; px=cam.sc((X,0,40)); y=YL-4.
    for z0,z1 in((15,43),(43,71)):
        if top<z1: break
        segs(x,cam,[[X,-y,z0],[X,y,z0]],[[X,y,z1],[X,-y,z1]],'iod',max(2,1.9*px),a); segs(x,cam,[[X,-y,z0],[X,y,z0]],[[X,y,z1],[X,-y,z1]],'iop',max(1.2,1.1*px),a); segs(x,cam,[[X,-y,z1]],[[X,y,z1]],'iop',max(2,2.2*px),a)
def tower3(x,cam,s,top,part,a=1.,cut=False):
    """part 0: far leg and struts, part 1: near leg"""
    if top<=13.5: return
    if part==0:
        leg(x,cam,s,1 if cam.pos[1]<0 else -1,top,a); xbrace(x,cam,s,top,a)
        for i,g in enumerate(STR):
            if top>=g[1]-.1: strut(x,cam,s,i,a)
    elif cut: cutleg(x,cam,s,top,a)
    else: leg(x,cam,s,-1 if cam.pos[1]<0 else 1,top,a)
# south pier: oval fender, pier. North pier on its ledge
def oval(rx,ry,X=-TX,n=36): e=np.linspace(0,2*math.pi,n,endpoint=False); f=lambda v,p:np.sign(v)*abs(v)**p; return np.stack([X+rx*f(np.cos(e),.62),ry*f(np.sin(e),.62)],1)
FO,FI,PO,PN=oval(25.9,47.4),oval(17,37.6),oval(12.5,25),oval(11.5,24,TX)
ccol=lambda n:mixc(hx('#5f564b'),hx('#d6cab6'),.5+.5*float(n[0]*SUN[0]+n[1]*SUN[1]))
def pier(x,cam,s,k=1.,fend=1.,a=1.,cut=False,inside='water'):
    """above water parts; k pier height, fend fender height"""
    zf=4.6*fend; X=s*TX
    if s<0 and fend>0:
        F=FO if not cut else FO[FO[:,1]>YC-1]
        if dep(cam,np.column_stack([FO,np.zeros(len(FO))])).min()<8: return
        pris(x,cam,FO if not cut else ccw(Polygon(F)),0,zf,ccol,'#d8ccb8',a)
        if cam.pos[2]>zf+2: I=FI if not cut else FI[FI[:,1]>YC-1]; x.poly(cam.pj(np.column_stack([I,np.full(len(I),zf)])),inside,a) if inside!='water' else x.poly(cam.pj(np.column_stack([I,np.full(len(I),zf)])),'#1c5a70',a)
    if k>0: P1=(PO if s<0 else PN); P1=P1 if not cut else ccw(Polygon(P1[P1[:,1]>YC-1])); pris(x,cam,P1,0 if s<0 else 1,mix(1,13.4,k),ccol,'#ddd2bf',a)
def piercut(x,cam,s,k=1.,a=1.,fend=1.,floor=1.):
    """what the slice at YC shows"""
    X=s*TX; px=cam.sc((X,YC,-10)); q=lambda a0,b0,a1,b1:[[X+a0,YC,b0],[X+a1,YC,b0],[X+a1,YC,b1],[X+a0,YC,b1]]
    def cc(*r):
        p=np.asarray(q(*r),float)
        if dep(cam,p).min()<6: return
        v=cam.pj(p); x.poly(v,'cut',a); 
        if px>1.6: x.hatch([tuple(i) for i in v.tolist()],gap=max(7,min(14,1.3*px)),a=.5*a,w=1.6)
        x.poly(v,None,stroke='txt',w=max(1.2,min(2.4,.3*px)),sa=.55*a)
    if s<0:
        if floor>0: cc(-25.9,-30.5,25.9,mix(-30.5,-10.4,floor))
        if fend>0:
            for d in(-1,1): cc(*(sorted((d*25.9,d*17))[0],-10.4,sorted((d*25.9,d*17))[1],4.6*fend))
        if k>0: cc(-12.5,-10.4,12.5,mix(-10.4,13.4,k))
    elif k>0: cc(-11.5,-6,11.5,mix(-6,13.4,k))
def horiz(x,cam,kind): 
    c=x.c; hor=horizon(cam); g=C.LinearGradient(0,min(hor-900,0) if hor>200 else hor-900,0,hor)
    for o,q in SKY[kind]: g.add_color_stop_rgb(o,*hx(q))
    c.set_source(g); c.paint()
    if kind=='night':
        for a,b,r in eng._st:
            if b*hor*.9<hor: x.circ(a*W,b*hor*.85,r*1.5+.4,'txt',.15+.5*r)
    S=SEA[kind]; g=C.LinearGradient(0,hor,0,hor+520); g.add_color_stop_rgb(0,*hx(SKY[kind][-1][1])); g.add_color_stop_rgb(.09,*hx(S[1])); g.add_color_stop_rgb(1,*hx(S[2])); c.set_source(g); c.rectangle(0,hor,W,H-hor+50); c.fill(); return hor
_hr=np.random.default_rng(8); _hp=[(float(_hr.uniform(.0008,.006)),float(_hr.uniform(0,6.3)),float(_hr.uniform(.0006,.004)),float(_hr.uniform(5,17))) for _ in range(9)]
def hgt(u,y):
    """hills: Marin Headlands on the right, the low Presidio bluff on the left"""
    n=sum(a*math.sin(k*u+p+y*m) for k,p,m,a in _hp)
    if u>0:
        e=u-(655+.10*max(0,y-60)+60*math.sin(y*.004)); 
        if e<=0: return 0.
        r=1-math.exp(-e/330); f=min(1,(y+60)/500); return max(0,(16+30*f)*(1-math.exp(-e/26))+r*(66+122*f+26*math.sin(y*.0031))+n*r*(.4+.7*f))
    e=-u-(985+.16*max(0,y-40)); 
    if e<=0: return 0.
    r=1-math.exp(-e/420); return max(0,15*(1-math.exp(-e/22))+r*(26+30*min(1,y/900))+.45*n*r)
HS2=[3000,2500,2100,1750,1450,1200,1000,830,680,550,440,340,250,170,105,50,14]
_uL=np.concatenate([np.linspace(-4200,-1500,14),np.linspace(-1450,-1090,12),np.linspace(-1080,-985,20)]); _uR=np.concatenate([np.linspace(600,900,40),np.linspace(920,1500,24),np.linspace(1560,4200,16)])
HP=[(y,s,U,np.array([hgt(float(u),y) for u in U])) for y in HS2 for s,U in((-1,_uL),(1,_uR))]
def hills(x,cam,kind='dusk',a=1.):
    b0,b1=(hx('#33433c'),hx('#6b6a4a')) if kind!='night' else (hx('#0c1a24'),hx('#16303c')); hz=hx(SKY[kind][-1][1])
    for y,s,U,Z in HP:
        d=dep(cam,np.stack([U,np.full(len(U),y),Z],1)); k=d>40
        if k.sum()<2: continue
        u,z=U[k],Z[k]; p=cam.pj(np.stack([u,np.full(len(u),y),z],1)); q=cam.pj(np.stack([u,np.full(len(u),y),np.zeros(len(u))],1))
        if p[:,0].max()<-50 or p[:,0].min()>W+50: continue
        i=HS2.index(y); m=mixc(b0,b1,.22+.40*((i*2)%5)/4) if s>0 else mixc(b0,b1,.12+.30*((i*2)%5)/4); x.poly(np.concatenate([p,q[::-1]]),mixc(m,hz,.06+.62*cl(y/3400)**.8),a)
def ocean(x,cam,kind='dusk',front=1.,t=0.,soil=True,land=True,waves=True):
    """front: 1 = closed sea, 0 = cut open at YC"""
    c=x.c; hor=horiz(x,cam,kind)
    if land: hills(x,cam,kind)
    r=np.random.default_rng(3); S=SEA[kind]
    if waves:
        n=150; X=r.uniform(-2600,2600,n)+t*6; Y=YC+30+4200*r.random(n)**2.2; Y[:46]=-30-620*r.random(46)**1.3 if front>=1 else Y[:46]; L=r.uniform(12,60,n)
        for i in range(n):
            if -985-.16*max(0,Y[i])<X[i]<655+.1*max(0,Y[i]) or Y[i]>3100:
                if dep(cam,[[X[i],Y[i],0]])[0]<60: continue
                p=cam.p1(X[i],Y[i],0); q=cam.p1(X[i]+L[i],Y[i],0)
                if -50<p[0]<W+50 and p[1]>hor+6: x.line(*p,*q,'txt',1.6,.13+.08*math.sin(t*1.4+i))
    if front>=1: return
    q=strip(cam,BX,lambda u:0.,lambda u:min(0,bed(u)))
    if q is not None:
        y0=cam.p1(0,YC,0)[1]; y1=cam.p1(0,YC,-113)[1]; g=C.LinearGradient(0,y0,0,max(y1,y0+4)); g.add_color_stop_rgb(0,*hx('#2f87a3')); g.add_color_stop_rgb(1,*hx('#0c3550')); c.move_to(*q[0]); [c.line_to(*v) for v in q[1:]]; c.close_path(); c.set_source(g); c.fill()
    if soil:
        for f0,f1,col in((bed,lambda u:bed(u)-9,ROCK1),(lambda u:bed(u)-9,lambda u:bed(u)*.7-60,ROCK2),(lambda u:bed(u)*.7-60,lambda u:-3000.,ROCK3)):
            q=strip(cam,BX,f0,f1)
            if q is not None: x.poly(q,col)
        q=strip(cam,BX,bed,bed)
        if q is not None: x.poly(q[:len(q)//2],None,stroke='#f0d5a0',w=2.5,close=False)
    n=[u for u in BX if bed(u)<=0]; q=strip(cam,n,lambda u:0.,lambda u:0.)
    if q is not None: x.poly(q[:len(q)//2],None,stroke='#bfe4ee',w=2.5,close=False,sa=.8)
def seafront(x,cam,front,kind='dusk'):
    """closes the sea in front of the slice; draw after the submerged parts"""
    if front<=0: return
    S=SEA[kind]; hor=horizon(cam); c=x.c; lo=strip(cam,BX,lambda u:0.,lambda u:0.)
    if lo is None: return
    n=len(lo)//2; g=C.LinearGradient(0,hor,0,hor+520); g.add_color_stop_rgba(0,*hx(S[1]),front); g.add_color_stop_rgba(1,*hx(S[2]),front); c.move_to(*lo[0]); [c.line_to(*v) for v in lo[1:n]]; c.line_to(lo[n-1][0]+3000,H*4); c.line_to(lo[0][0]-3000,H*4); c.close_path(); c.set_source(g); c.fill()
def pline(x,cam,pts,col,w,a=1.,near=8.):
    q=np.asarray(pts,float); q=q[dep(cam,q)>near]
    if len(q)>1: x.poly(cam.pj(q),None,stroke=col,w=w,close=False,sa=a)
def cable(x,cam,y,u0,u1,a=1.,col='iol',w=None,zf=cz,dzz=0.):
    n=max(1,int(abs(u1-u0)/110)); e=np.linspace(u0,u1,n+1)
    sw=lambda v:(MOVE['y'](v)*max(0,227.5-zf(v))/146 if MOVE['y'] else 0.)
    for p,q in zip(e,e[1:]):
        m=(p+q)/2; wd=w or max(2.,min(11,1.25*cam.sc((m,y,zf(m)))) if dep(cam,[[m,y,zf(m)]])[0]>20 else 9); us=np.linspace(p,q,9); pline(x,cam,[[v,y+sw(v),zf(v)+dzz] for v in us],'iod',wd*1.35,a); pline(x,cam,[[v,y+sw(v),zf(v)+dzz] for v in us],col,wd,a)
MOVE={'y':None,'z':None}
def dp(u,y,h=0.):
    return [u,y+(MOVE['y'](u) if MOVE['y'] else 0.),dz(u)+h+(MOVE['z'](u,y) if MOVE['z'] else 0.)]
def truss(x,cam,y,u0,u1,a=1.,far=False,drop=0.):
    """25 ft deep side truss of the road"""
    if u1-u0<1: return
    if u1-u0>250:      # near and far parts get their own line weight
        n=int((u1-u0)//121.92); e=[u0+121.92*i for i in range(n)]+[u1]
        for p,q in sorted(zip(e,e[1:]),key=lambda v:-abs((v[0]+v[1])/2-cam.pos[0])): truss(x,cam,y,p,q,a,far,drop)
        return
    s=max(.01,cam.sc(((u0+u1)/2,y,72))); st=7.62
    while st*s<9: st*=2
    n=max(1,int(round((u1-u0)/st))); U=np.linspace(u0,u1,n+1); T=np.array([dp(u,y,-drop) for u in U]); B=T-[0,0,7.6]; col='iod' if far else 'iop'
    if s<1.15:
        d=dep(cam,T)>8
        if d.sum()>1: x.poly(np.concatenate([cam.pj(T[d]),cam.pj(B[d])[::-1]]),'iod',.62*a)
    segs(x,cam,T,B,col,max(1,.45*s),.9*a); segs(x,cam,[T[i] if i%2 else B[i] for i in range(n)],[B[i+1] if i%2 else T[i+1] for i in range(n)],col,max(1,.55*s),.9*a)
    for L in(T,B): segs(x,cam,L[:-1],L[1:],col,max(2,1.0*s),a)
def road(x,cam,u0,u1,a=1.,drop=0.,bot=False):
    if u1-u0<1: return
    n=max(1,int((u1-u0)/30)); U=np.linspace(u0,u1,n+1); U=sorted(zip(U,U[1:]),key=lambda p:-abs((p[0]+p[1])/2-cam.pos[0])); up=cam.pos[2]
    for p,q in U:
        z0=dz(p)-drop; f=lambda y0,y1,h,c:pol(x,cam,[dp(p,y0,h-drop),dp(q,y0,h-drop),dp(q,y1,h-drop),dp(p,y1,h-drop)],c,a)
        if up>z0: f(-YL,YL,.4,'#59646a'); f(-13.7,-10.2,.5,'#8d8577'); f(10.2,13.7,.5,'#8d8577')
        else: f(-YL,YL,0,'#3a2a26')
def hang(x,cam,y,ok,a=1.,drop=0.):
    U=[u for u in np.arange(-AX+15.24,AX-10,15.24) if abs(abs(u)-TX)>9 and ok(u)]; s=cam.sc((0,y,120)); 
    if s<1.1: U=U[::2]
    for k in range(0,len(U),12):
        G=U[k:k+12]; m=G[len(G)//2]; w=max(.9,min(3,.22*cam.sc((m,y,120)))); segs(x,cam,[[u,y+(MOVE['y'](u)*max(0,227.5-cz(u))/146 if MOVE['y'] else 0.),cz(u)] for u in G],[dp(u,y,-drop) for u in G],'#f0b49a',w,.75*a)
def cars(x,cam,t,a=1.,lim=AX):
    r=np.random.default_rng(2)
    for i in range(80):
        d=1 if i%2 else -1; u=((r.uniform(0,2*lim)+d*t*22)%(2*lim))-lim; y=(2+3*(i%3)) if d>0 else -(2+3*(i%3)); u,y,z=dp(u,y,1.2)
        if dep(cam,[[u,y,z]])[0]<30: continue
        p=cam.p1(u,y,z); s=cam.sc((u,y,z)); x.rect(p[0]-max(1.2,2.3*s),p[1]-max(1,1.*s),max(2.4,4.6*s),max(1.6,1.6*s),['#fff4e2','#ffcf5c','#7fd3de','#ff6a48'][i%4],a)
def fort(x,cam,a=1.):
    b=(hx('#9c5c45'),hx('#6e3d2e'),hx('#c0886c'),hx('#b8745a')); bx(x,cam,-1072,-1008,-6,34,2,15,b,a); s=cam.sc((-1040,-6,8))
    if s>1.1:
        for i in range(9):
            for z in(4.4,9.4): pol(x,cam,[[-1069+i*7,-6,z],[-1066+i*7,-6,z],[-1066+i*7,-6,z+3],[-1069+i*7,-6,z+3]],'ink',.6*a)
def arch(x,cam,y,a=1.,far=False):
    u=np.linspace(-1089,-991,21); f=(u+1040)/49; lo=8+42*(1-f**2); hi=13+42*(1-f**2)*1.02; s=cam.sc((-1040,y,40)); col='iod' if far else 'iop'; A=np.stack([u,np.full(21,y),lo],1); B=np.stack([u,np.full(21,y),hi],1)
    pline(x,cam,A,col,max(2,1.3*s),a); pline(x,cam,B,col,max(2,1.3*s),a); segs(x,cam,A,B,col,max(1,.5*s),a); segs(x,cam,A[:-1],B[1:],col,max(1,.5*s),a); segs(x,cam,B[::2],[[v,y,58.5] for v in u[::2]],col,max(1.2,.7*s),a)
def pylon(x,cam,u,a=1.,z1=79.):
    z0=max(0,bed(u))-2; 
    for sy in(1,-1) if cam.pos[1]<0 else (-1,1): bx(x,cam,u-5,u+5,sy*17-5.5,sy*17+5.5,z0,z1,CON,a); bx(x,cam,u-3.6,u+3.6,sy*17-4,sy*17+4,z1,z1+4.5,CON,a)
    bx(x,cam,u-3.4,u+3.4,-12,12,z0,58,CON,a)
def approach(x,cam,a=1.,deck=True,arc=1.):
    """viaducts, pylons, arch over Fort Point"""
    for u0,u1,st in((-1560,-1104,57),(1046,1330,57)):
        for u in np.arange(u0,u1+1,st):
            z0=bed(float(u))-2; zt=60 if u<0 else 62; s=cam.sc((u,0,30))
            if zt-z0<4: continue
            y=11; segs(x,cam,[[u-3,-y,z0],[u+3,-y,z0],[u-3,y,z0],[u+3,y,z0]],[[u-3,-y,zt],[u+3,-y,zt],[u-3,y,zt],[u+3,y,zt]],'iod',max(1.6,1.1*s),a)
        if deck: truss(x,cam,YL-2,u0,u1,a,True); road(x,cam,u0,u1,a); truss(x,cam,-YL+2,u0,u1,a)
    fort(x,cam,a)
    if arc>0: arch(x,cam,11,a*arc,True); road(x,cam,-1098,-986,a*arc); truss(x,cam,YL-2,-1098,-986,a*arc,True); truss(x,cam,-YL+2,-1098,-986,a*arc); arch(x,cam,-11,a*arc)
def anchorcut(x,cam,s,a=1.):
    u=-1142 if s<0 else 1075; z=bed(u); q=[[u-23,YC,z-16],[u+23,YC,z-16],[u+23,YC,z+3],[u-23,YC,z+9]]
    p=np.asarray(q,float)
    if dep(cam,p).min()<8: return
    v=cam.pj(p); x.poly(v,'cut',a); x.hatch([tuple(i) for i in v.tolist()],gap=9,a=.5*a); x.poly(v,None,stroke='txt',w=1.6,sa=.6*a)
def anchor3(x,cam,a=1.):
    for u in(-1142,1075):
        z=bed(u)
        for sy in((1,-1) if cam.pos[1]<0 else (-1,1)): bx(x,cam,u-23,u+23,sy*YL-6,sy*YL+6,z-3,z+15 if u<0 else z+6,CON,a)
def bridge(x,cam,t=0.,cut=False,tn=1.,ts=1.,cab=1.,deck=1.,traffic=1.,pn=1.,ps=1.,fend=1.,appr=True,side=1.,front=1.,kind='dusk',a=1.,floor=1.,hangers=True,arc=1.,anc=True):
    """tn, ts: tower heights 0..1 (north, south); cab: cable drawn from the left; deck: road grown out from both towers"""
    far=1; order=(-1,1) if cam.pos[0]>0 else (1,-1); hN,hS=mix(13.4,227.5,tn),mix(13.4,227.5,ts); H0={1:hN,-1:hS}; PK={1:pn,-1:ps}
    if appr: 
        for u in(-1100,1040,-AX,AX): pylon(x,cam,u,a)
        approach(x,cam,a,arc=arc)
    if anc and not cut: anchor3(x,cam,a)
    if anc and cut: anchorcut(x,cam,-1,a); anchorcut(x,cam,1,a)
    for s in order: pier(x,cam,s,PK[s],fend if s<0 else 1,a,cut)
    def cb(y,k):
        if cab<=0: return
        e=mix(-1130,1066,cab); pts=[-1130,-AX,-TX,TX,AX,1066]
        for u0,u1 in zip(pts,pts[1:]):
            if e>u0: cable(x,cam,y,u0,min(u1,e),a,'iop' if k else 'iol')
    g=lambda u:(abs(abs(u)-TX)/TX if abs(u)<TX else (abs(u)-TX)/(AX-TX))
    ok=(lambda u:g(u)<=deck+.001) if hangers is True else hangers
    ysgn=1 if cam.pos[1]<0 else -1
    if cab>=1 and deck>0: hang(x,cam,ysgn*YL,ok,a)
    cb(ysgn*YL,1)
    for s in order: tower3(x,cam,s,H0[s],0,a)
    if deck>0:
        L=[(-TX-(AX-TX)*deck,-TX+TX*deck),(TX-TX*deck,TX+(AX-TX)*deck)] if deck<1 else [(-AX,AX)]
        for u0,u1 in L: truss(x,cam,ysgn*YL,u0,u1,a,True); road(x,cam,u0,u1,a)
        if traffic>0: cars(x,cam,t,a*traffic)
        for u0,u1 in L: truss(x,cam,-ysgn*YL,u0,u1,a)
        for s in order:        # struts stand in front of the far part of the road
            for i,gg in enumerate(STR):
                if H0[s]>=gg[1]-.1: strut(x,cam,s,i,a)
    if cab>=1 and deck>0: hang(x,cam,-ysgn*YL,ok,a)
    if cut:
        for s in order: piercut(x,cam,s,PK[s],a,fend,floor)
    for s in order: tower3(x,cam,s,H0[s],1,a,cut)
    cb(-ysgn*YL,0)
def fogbank(x,t,y,a=1.,h=150,seed=1,n=16,col='#f3e6d6',sp=16):
    """soft drifting fog, screen space"""
    if a<=.003: return
    r=np.random.default_rng(seed); c=x.c
    for i in range(n):
        X=(r.uniform(-300,W+300)+t*sp*(.6+.8*r.random()))%(W+700)-350; Y=y+r.uniform(-.35,.35)*h; R=h*r.uniform(1.,1.9); c.save(); c.translate(X,Y); c.scale(2.6,.62); g=C.RadialGradient(0,0,0,0,0,R); k=hx(col); g.add_color_stop_rgba(0,*k,.40*a); g.add_color_stop_rgba(.55,*k,.20*a); g.add_color_stop_rgba(1,*k,0); c.set_source(g); c.arc(0,0,R,0,2*math.pi); c.fill(); c.restore(); c.new_path()
def ship(x,cam,u,y,L=110,col='#24404f',a=1.,d=1,ferry=False):
    if dep(cam,[[u,y,0]])[0]<60: return
    q=lambda l:cam.pj(np.array([[u+d*L*m,y,z] for m,z in l],float)); x.poly(q([(-.5,0),(.46,0),(.55,11),(-.5,9)]),col,a); x.poly(q([(-.46,9),(-.3,9),(-.3,26),(-.46,26)]),'#e9dcc6',a)
    if ferry: x.poly(q([(-.36,9),(.36,9),(.32,19),(-.33,19)]),'#fff4e2',a); x.poly(q([(-.05,19),(.02,19),(.02,30),(-.05,30)]),'#2a3a42',a); return
    for i in range(5): x.poly(q([(-.24+i*.14,10),(-.12+i*.14,10),(-.12+i*.14,18),(-.24+i*.14,18)]),['#b8563f','#3f7f92','#d9a13f','#6c7f86','#b8563f'][i],a)
# side gauge: the south tower, seen from the road, with its pier
def gauge2(x,h,a=1.,txt=None):
    X,Y0,Y1=1822,872,150; y=lambda z:Y0-(z+36)/270*(Y0-Y1); s=1.62
    for i,(z0,z1,ax,by) in enumerate(STG):
        for sy in(-1,1): x.rect(X+(sy*YL-by)*s,y(z1),2*by*s,y(z0)-y(z1)+.6,'mut',.42*a)
    for z0,z1,_ in STR: x.rect(X-9*s,y(z1),18*s,y(z0)-y(z1),'mut',.42*a)
    for z0,z1 in((15,43),(43,71)): x.line(X-9*s,y(z0),X+9*s,y(z1),'mut',1.8,.42*a); x.line(X+9*s,y(z0),X-9*s,y(z1),'mut',1.8,.42*a)
    x.rect(X-38,y(76),76,y(69)-y(76),'mut',.55*a); x.rect(X-25*s*.95,y(13.4),50*s*.95,y(-10)-y(13.4),'mut',.38*a); x.rect(X-46,y(-10),92,y(-30.5)-y(-10),'mut',.38*a)
    for d in(-1,1): x.rect(X+d*46-(10 if d>0 else 0),y(4.6),10,y(-10)-y(4.6),'mut',.38*a)
    x.line(X-56,y(0),X+56,y(0),'water',2.4,.8*a)
    if isinstance(h,tuple):
        yy=y((h[0]+h[1])/2); st=txt; c=x.c; c.move_to(X+50,y(h[1])); c.line_to(X+60,y(h[1])); c.line_to(X+60,y(h[0])); c.line_to(X+50,y(h[0])); x.col('cut',a); c.set_line_width(4); c.stroke()
    else: yy=y(h); st=txt or unit(h)
    x.poly([(X+58,yy),(X+74,yy-10),(X+74,yy+10)],'cut',a); x.line(X-52,yy,X+58,yy,'cut',3,a); x.text(st,X-60,yy+9,28,'txt',a,'r',sh=1)

def tower2(x,X,Yw,s,top=227.5,a=1.,col=None,deck=True,z00=13.4,brace=True):
    """tower seen from the road, flat; X centre, Yw water line, s px per meter; col(z) gives the paint"""
    col=col or (lambda z:P['iop']); y=lambda z:Yw-z*s; c=x.c
    if brace:
        for z0,z1 in((15,43),(43,71)):
            if top>=z1:
                for d in(-1,1): x.line(X-d*(YL-4)*s,y(z0),X+d*(YL-4)*s,y(z1),mixc(col(z0),(0,0,0),.25),max(2,1.7*s),a)
                x.rect(X-(YL-4)*s,y(z1+1.2),2*(YL-4)*s,2.4*s,col(z1),a)
    for z0,z1,t in STR:
        if top>=z1-.2:
            w=(YL-strutw(z0)[3]*.9)*s; x.rect(X-w,y(z1),2*w,(z1-z0)*s,col(z0),a)
            for i in range(1,12): x.line(X-w+i*w/6,y(z1-1.2),X-w+i*w/6,y(z0+1.2),'ink',max(1,.35*s),.25*a)
            for d in(-1,1):
                for ww,hh in((3.4,2.6),(1.8,5.2)): x.rect(X+d*w-(ww*s if d>0 else 0),y(z0)-1,ww*s,hh*s,col(z0),a)
    for z0,z1,ax,by in STG:
        if top<=z0: break
        z1=min(z1,top)
        for sy in(-1,1):
            u=X+sy*YL*s; z=z0
            while z<z1-.01: q=min(z1,(math.floor(z/8+1e-6)+1)*8); x.rect(u-by*s,y(q),2*by*s,(q-z)*s+.7,col((z+q)/2),a); z=q
            for f0,f1,k in((-1,-.70,.20),(-.30,-.12,.22),(.12,.30,.22),(.70,1,.30)): x.rect(u+f0*by*s,y(z1),(f1-f0)*by*s,(z1-z0)*s,'ink',k*a)
    if deck: x.rect(X-YL*1.04*s,y(75),YL*2.08*s,1.6*s,'#59646a',a); x.rect(X-(YL-3)*s,y(73.4),2*(YL-3)*s,.9*s,mixc(P['iop'],(0,0,0),.2),a)
