"""3D model of the Three Gorges Dam: valley, lake, river, dam, locks and ship lift, with a movable cut plane.
x runs along the dam (m, + = left bank, north), y upstream, z is the elevation above sea level in meters."""
from eng import *
import eng
L0,L1=-1155.,1155.; BASE,CREST,LAKE,TAIL=4.,185.,175.,66.
SPW=(-242.,241.); PWL=(262.,905.); PWR=(-846.,-262.); LIFT=(985.,1045.); LOCKX=1560.
PROF=[(0,4),(0,185),(-18,185),(-18,165),(-115,4)]              # solid gravity section (y,z)
SPIL=[(0,4),(0,152),(-7,158),(-16,156),(-32,140),(-86,82),(-100,76),(-112,80),(-118,60),(-122,4)]
HOUSE=[(-108,30),(-108,118),(-114,124),(-170,124),(-176,118),(-176,30)]
C_=lambda a,b,k: mixc(hx(a),hx(b),k)
def dcol(ny,nz,nx=0.):
    """dam concrete, lit from the left and downstream"""
    k=cl(.42+.42*(-ny*.62-nx*.45)+.36*max(nz,0)); return C_('#4d5d64','#ece6d6',k)
def faces(P): 
    n=len(P); return [(P[i],P[(i+1)%n]) for i in range(n)]
def ext(x,cam,P,x0,x1,top=1e9,col=None,a=1.,caps=True,skip=None):
    """extruded section between x0 and x1; P is clockwise or not, normals are found from the center"""
    P=clipz(P,top)
    if len(P)<3 or x1-x0<.5: return
    cy=sum(p[0] for p in P)/len(P); cz=sum(p[1] for p in P)/len(P); area=sum(P[i][0]*P[(i+1)%len(P)][1]-P[(i+1)%len(P)][0]*P[i][1] for i in range(len(P))); s=1 if area>0 else -1; out=[]
    for i,((y0,z0),(y1,z1)) in enumerate(faces(P)):
        ny,nz=(z1-z0)*s,-(y1-y0)*s; d=math.hypot(ny,nz)
        if d<1e-6: continue
        ny/=d; nz/=d; my,mz=(y0+y1)/2,(z0+z1)/2
        if (cam.pos[1]-my)*ny+(cam.pos[2]-mz)*nz<=0 or (skip and skip(y0,z0,y1,z1)): continue
        out.append((abs(cam.pos[1]-my)+abs(cam.pos[2]-mz),(y0,z0,y1,z1,ny,nz)))
    for _,(y0,z0,y1,z1,ny,nz) in sorted(out,reverse=True):
        v=cam.pj(np.array([[x0,y0,z0],[x1,y0,z0],[x1,y1,z1],[x0,y1,z1]])); x.poly(v,col(ny,nz) if col else dcol(ny,nz),a)
    if caps:
        for X,nx in ((x0,-1),(x1,1)):
            if (cam.pos[0]-X)*nx>0: x.poly(cam.pj(np.array([[X,y,z] for y,z in P])),col(0,0) if col else dcol(0,0,nx),a)
def clipz(P,top):
    if top>max(p[1] for p in P): return P
    g=Polygon(P).intersection(box(-1000,-500,1000,top))
    if g.is_empty: return []
    if g.geom_type!='Polygon': g=max(g.geoms,key=lambda q:q.area)
    return list(g.exterior.coords)[:-1]
def clipnear(cam,A,B,d=30.):
    """segment kept in front of the camera"""
    f=lambda p:float((np.array(p,float)-cam.pos)@cam.R[2]); a,b=f(A),f(B)
    if a<d and b<d: return None
    A,B=np.array(A,float),np.array(B,float)
    if a<d: A=A+(B-A)*((d-a)/(b-a))
    elif b<d: B=B+(A-B)*((d-b)/(a-b))
    return A,B
def poly3(cam,V,d=30.):
    """3D polygon clipped at the near plane, projected"""
    V=[np.array(v,float) for v in V]; D=[float((v-cam.pos)@cam.R[2]) for v in V]; o=[]
    for i in range(len(V)):
        j=(i+1)%len(V)
        if D[i]>=d: o.append(V[i])
        if (D[i]>=d)!=(D[j]>=d): o.append(V[i]+(V[j]-V[i])*((d-D[i])/(D[j]-D[i])))
    return cam.pj(np.array(o)) if len(o)>2 else None
def p3(x,cam,V,fill,a=1.,**k):
    v=poly3(cam,V)
    if v is not None: x.poly(v,fill,a,**k)
def l3(x,cam,A,B,col='txt',w=2,a=1.,dash=None):
    r=clipnear(cam,A,B)
    if r is None: return
    p,q=cam.pj(r[0]),cam.pj(r[1]); x.line(p[0],p[1],q[0],q[1],col,w,a,dash)

# ---------- valley ----------
def _noise(x,y,s):
    r=np.random.default_rng(s); v=0
    for f,a in((900,1.),(430,.5),(210,.27)): ph=r.random(6)*6.3; v=v+a*(np.sin(x/f+ph[0])*np.cos(y/f*1.1+ph[1])+.6*np.sin((x+y)/f*.8+ph[2])*np.cos((x-y)/f*.7+ph[3]))
    return v
def center(y): return 420*np.sin(np.maximum(y,0)/2600.)*np.minimum(1,np.maximum(y,0)/1500)-300*np.sin(np.maximum(-y,0)/2400.)*np.minimum(1,np.maximum(-y,0)/1500)
def ground_h(x,y):
    """valley floor and hills"""
    d=np.abs(x-center(y)); up=np.clip(y/3200,0,1); w=1010-430*up; k=np.clip((d-w*.62)/(w*.55),0,1); h=22+k*k*(3-2*k)*172
    far=np.clip((d-w*1.05)/1500,0,1.6); h=h+far**.8*(230+430*up)+np.clip((d-w*1.02)/500,0,1)*(62+70*up)*_noise(x,y,5)
    cut_=np.where((y<=0)&(y>-1500),40+np.clip(np.abs(x-1000)-70,0,None)*1.35,9e3)   # approach channel of the ship lift
    return np.minimum(h,cut_)
_xs=np.concatenate([np.arange(-5200,-1500,370),np.arange(-1500,1501,125),np.arange(1500+370,5201,370)]).astype(float)
def _mesh(ys):
    X,Y=np.meshgrid(_xs,ys,indexing='ij'); Z=ground_h(X,Y); return X,Y,Z
_up=_mesh(np.array([0,120,260,430,640,900,1200,1550,1950,2400,2950,3600,4400,5400,6700],float))
_dn=_mesh(np.array([0,-110,-230,-370,-540,-760,-1030,-1370,-1800,-2400,-3200,-4200,-5400],float))
HZ={'dusk':'#dba468','night':'#2a4c60','day':'#e0b988','somb':'#4a5456'}
KIND={'dusk':('#1e3a45','#a39a6c'),'night':('#101f2b','#2e4a55'),'somb':('#1c2528','#4b5552')}
def land(x,cam,M,lvl,kind='dusk',xmin=None,xmax=None,a=1.,haze=9000.):
    X,Y,Z=M; Z0=Z; Z=np.maximum(Z,lvl); n,m=X.shape; P=np.stack([X,Y,Z],-1); dep=(P-cam.pos)@cam.R[2]; q=cam.pj(P)
    c0,c1=(hx(v) for v in KIND[kind]); hz=hx(HZ[kind]); cells=[]
    for i in range(n-1):
        if xmin is not None and X[i+1,0]<=xmin+1 or xmax is not None and X[i,0]>=xmax-1: continue
        for j in range(m-1):
            zz=(Z0[i,j],Z0[i+1,j],Z0[i+1,j+1],Z0[i,j+1])
            if max(zz)<=lvl+.01: continue
            dd=(dep[i,j],dep[i+1,j],dep[i+1,j+1],dep[i,j+1])
            if max(dd)<60: continue
            gx=((zz[1]+zz[2])-(zz[0]+zz[3]))/2/(X[i+1,j]-X[i,j]); gy=((zz[2]+zz[3])-(zz[0]+zz[1]))/2/(Y[i,j+1]-Y[i,j]); nl=1/math.sqrt(1+gx*gx+gy*gy)
            if min(zz)<lvl or min(dd)<60:
                V=[(X[i,j],Y[i,j],zz[0]),(X[i+1,j],Y[i+1,j],zz[1]),(X[i+1,j+1],Y[i+1,j+1],zz[2]),(X[i,j+1],Y[i,j+1],zz[3])]; o=[]
                for k in range(4):
                    p,r=V[k],V[(k+1)%4]
                    if p[2]>=lvl: o.append(p)
                    if (p[2]>=lvl)!=(r[2]>=lvl): f=(lvl-p[2])/(r[2]-p[2]); o.append(tuple(p[m_]+(r[m_]-p[m_])*f for m_ in range(3)))
                v=poly3(cam,o,60.) if len(o)>2 else None
                if v is None: continue
            else: v=(q[i,j],q[i+1,j],q[i+1,j+1],q[i,j+1])
            if max(p[0] for p in v)<-30 or min(p[0] for p in v)>W+30 or min(p[1] for p in v)>H+20: continue
            k=cl(.30+.62*nl*(.82*gx+.57*gy+.42)); D=sum(dd)/4; cells.append((D,v,mixc(mixc(c0,c1,k),hz,.86*cl((D-900)/haze)**.75)))
    cells.sort(key=lambda c:-c[0])
    for D,v,c in cells: x.poly(v,c,a,stroke=c,w=1.2)
def skyback(x,cam,kind='dusk'):
    hor=horizon(cam); c=x.c; g=C.LinearGradient(0,min(hor-900,0) if hor>200 else hor-900,0,hor); S=SKY.get(kind) or [(0,'#12181d'),(.7,'#2c3538'),(1,'#4a5456')]
    for o,q in S: g.add_color_stop_rgb(o,*hx(q))
    c.set_source(g); c.paint()
    if kind=='night':
        for a,b,r in eng._st: x.circ(a*W,b*hor*.85,r*1.5+.4,'txt',.15+.5*r)
    r=np.random.default_rng(3); hz=hx(HZ[kind]); d=cam.R[2][:2]; ya=math.atan2(d[0],d[1])
    for l,(hh,k) in enumerate(((95,.80),(60,.62))):
        pts=[(-20,hor+4)]
        for i in range(0,61):
            X=-20+i*33; u=(X-W/2)/cam.f+ya; pts.append((X,hor-hh*cam.f/1700*(.55+.45*math.sin(u*7.3+l*2)+.25*math.sin(u*17+l)+.12*math.sin(u*41))))
        pts.append((W+20,hor+4)); x.poly(pts,mixc(hx('#38525a'),hz,k))
    x.rect(0,hor,W,H-hor+60,mixc(hx('#4d5b52'),hz,.55)) if hor<H else None
def wcol(kind): return {'dusk':('#a9a888','#1f5672'),'night':('#1d3f57','#12304a'),'somb':('#59686c','#2b3d46')}[kind]
def water(x,cam,z,y0,y1,xa,xb,kind='dusk',t=0.,a=1.,flow=1.,seed=3):
    """flat water surface with moving glints"""
    v=poly3(cam,[(xa,y0,z),(xb,y0,z),(xb,y1,z),(xa,y1,z)])
    if v is None: return
    ys=v[:,1]; far,near=wcol(kind); c=x.c; g=C.LinearGradient(0,float(max(min(ys),-50)),0,float(min(max(ys),H+200))); g.add_color_stop_rgba(0,*hx(far),a); g.add_color_stop_rgba(.35,*mixc(hx(far),hx(near),.7),a); g.add_color_stop_rgba(1,*hx(near),a)
    c.move_to(*v[0]); [c.line_to(*p) for p in v[1:]]; c.close_path(); c.set_source(g); c.fill()
    r=np.random.default_rng(seed); lo,hi=min(y0,y1),max(y0,y1); sp=hi-lo; near_=min(sp,2600); b0=lo if y1>y0 else hi
    for i in range(90):
        yy=(r.random()*near_-t*26*flow*(1 if True else 0))%near_; yy=(lo+yy) if abs(lo)<abs(hi) else (hi-near_+yy); X=xa+r.random()*(xb-xa); L=26+70*r.random(); q=clipnear(cam,(X,yy,z),(X+L,yy,z),80.)
        if q is None: continue
        d=float((q[0]-cam.pos)@cam.R[2]); l3(x,cam,(X,yy,z),(X+L,yy,z),'#d9eef0',max(.8,min(2.6,1900/d)),.30*a*cl(1.6-d/4200))

_h=np.random.default_rng(21); HOMES=[]
while len(HOMES)<230:
    _y=-float(_h.uniform(620,4600)); _s=1 if _h.random()>.5 else -1; _x=float(center(_y))+_s*float(_h.uniform(700,1080)); _z=float(ground_h(np.array(_x),np.array(_y)))
    if _z>72: HOMES.append((_x,_y,_z,float(_h.uniform(24,56)),float(_h.uniform(22,50)),float(14+70*_h.random()**2.2)))
def homes(x,cam,a=1.,kind='dusk',cut=None):
    """towns on the banks below the dam"""
    ca,cb=hx('#24404d'),hx(HZ[kind]); L=[(float((np.array(h[:3])-cam.pos)@cam.R[2]),h) for h in HOMES]
    for d,(bx,by,bz,w,dp,h) in sorted(L,reverse=True):
        if d<120 or cut is not None and bx<cut: continue
        z=.18+.55*cl((d-900)/5000); f=1 if cam.pos[1]>by else -1; s=-1 if cam.pos[0]<bx else 1; yf=by+f*dp/2; xs=bx+s*w/2; b0=bz-14
        x.poly(cam.pj(np.array([[bx-w/2,yf,b0],[bx+w/2,yf,b0],[bx+w/2,yf,bz+h],[bx-w/2,yf,bz+h]])),mixc(ca,cb,z),a); x.poly(cam.pj(np.array([[xs,by-dp/2,b0],[xs,by+dp/2,b0],[xs,by+dp/2,bz+h],[xs,by-dp/2,bz+h]])),mixc(mixc(ca,(0,0,0),.3),cb,z),a)
        if cam.pos[2]>bz+h: x.poly(cam.pj(np.array([[bx-w/2,by-dp/2,bz+h],[bx+w/2,by-dp/2,bz+h],[bx+w/2,by+dp/2,bz+h],[bx-w/2,by+dp/2,bz+h]])),mixc(mixc(ca,hx('#f2dcc0'),.45),cb,z),a)

# ---------- dam ----------
def opts(**k): return k
def dam(x,cam,top=185.,cut=None,t=0.,style='dam',a=1.,tops=None,house=1.,gates=1.,spill=0.,surf_=0.,lift=1.,lines=True,crane_=True,xr=None):
    """the whole dam between the cut plane and the left bank. tops: optional f(xm) -> height under construction"""
    lo=L0 if cut is None else max(L0,cut); hi=L1
    if xr: lo=max(lo,xr[0]); hi=min(hi,xr[1])
    if hi-lo<1: return
    col=None if style=='dam' else (lambda ny,nz:C_('#1c4a63','#57a6bd',cl(.45+.35*(-ny*.62)+.3*max(nz,0))))
    segs=[(L0,PWR[0],'n'),(PWR[0],PWR[1],'p'),(PWR[1],SPW[0],'n'),(SPW[0],SPW[1],'s'),(SPW[1],PWL[0],'n'),(PWL[0],PWL[1],'p'),(PWL[1],LIFT[0],'n'),(LIFT[0],LIFT[1],'l'),(LIFT[1],L1,'n')]
    parts=[]
    for s0,s1,k in segs:
        if tops is None: parts.append((s0,s1,k)); continue
        m=max(1,round((s1-s0)/21.)); parts+=[(mix(s0,s1,i/m),mix(s0,s1,(i+1)/m),k) for i in range(m)]
    parts=[(max(u,lo),min(v,hi),k,(u+v)/2) for u,v,k in parts if v>lo and u<hi]
    parts.sort(key=lambda p:-abs(cam.pos[0]-(p[0]+p[1])/2)); dist=lambda X,y=-60:max(60.,float((np.array([X,y,120.])-cam.pos)@cam.R[2]))
    for u,v,k,m in parts:
        h=top if tops is None else tops(m)
        if h<=BASE+1: continue
        ext(x,cam,PROF if k!='s' else PROF,u,v,h,col,a)
        if not lines: continue
        d=dist((u+v)/2); st=21.
        while 1700/d*st<7: st*=2
        P=clipz(PROF,h); yt,zt=min(((p[0],p[1]) for p in P if p[1]>=min(h,185)-.01),key=lambda p:p[0]) if P else (0,0)
        seg=[p for p in ((-18,185),(-18,165),(-115,4)) if p[1]<=h+.01]; seg=[(yt,zt)]+[p for p in seg if p!=(yt,zt)]
        X=math.ceil(u/st)*st
        while X<v+.1:
            for p,q in zip(seg,seg[1:]): l3(x,cam,(X,p[0]-.3,p[1]),(X,q[0]-.3,max(q[1],20)),'ink',max(.7,min(2.4,1700/d*.55)),.30*a)
            X+=st
        if h<184 or tops is not None: continue
        if k=='s' and col is None: spillway(x,cam,u,v,a,gates,spill,surf_,t)
        if k=='p' and col is None and house>0: penst(x,cam,u,v,a*house)
    order=sorted([p for p in parts if p[2] in 'pl'],key=lambda p:-abs(cam.pos[0]-(p[0]+p[1])/2))
    for u,v,k,m in order:
        if k=='p' and house>0 and tops is None and top>=120: powerhouse(x,cam,u,v,house,col,a)
        if k=='l' and lift>0 and tops is None and top>=184: lifttower(x,cam,u,v,col,a*lift)
    if crane_ and top>=184 and tops is None and col is None:
        for X in (-560,-80,130,640):
            if lo+20<X<hi: gantry(x,cam,X,a)
def spillway(x,cam,u,v,a,gates,spill,surf_,t):
    n=22; w=(SPW[1]-SPW[0])/23.; d=max(60.,float((np.array([(u+v)/2,-60,120.])-cam.pos)@cam.R[2])); px=1700/d
    S=lambda z:-18-(165-z)*.6025
    for i in sorted(range(n),key=lambda i:-abs(cam.pos[0]-(SPW[0]+(i+1)*w))):
        X=SPW[0]+(i+1)*w; a0,b0=X-4.6,X+4.6
        if a0<u or b0>v: continue
        p3(x,cam,[(a0,-1,185.2),(b0,-1,185.2),(b0,-18.2,185.2),(a0,-18.2,185.2)],'#31454e',a); p3(x,cam,[(a0,-18.3,184),(b0,-18.3,184),(b0,-18.3,158),(a0,-18.3,158)],'#22343d',a); p3(x,cam,[(a0,-18.4,mix(158,172,surf_)),(b0,-18.4,mix(158,172,surf_)),(b0,-18.4,178),(a0,-18.4,178)],'#c9843c',a*gates)
        p3(x,cam,[(a0,S(158)-.5,158),(b0,S(158)-.5,158),(b0,S(84)-.5,84),(a0,S(84)-.5,84)],'#8b9a9b',a*.55)
        if surf_>0: p3(x,cam,[(a0,-19,mix(158,164,surf_)),(b0,-19,mix(158,164,surf_)),(b0,S(66)-3,66),(a0,S(66)-3,66)],'#e6f3f5',.9*a*surf_)
    for i in sorted(range(23),key=lambda i:-abs(cam.pos[0]-(SPW[0]+(i+.5)*w))):
        X=SPW[0]+(i+.5)*w; a0,b0=X-4,X+4
        if a0<u or b0>v: continue
        z=100.; p3(x,cam,[(a0,S(z)-1.,z-7),(b0,S(z)-1.,z-7),(b0,S(z)-1.,z+6),(a0,S(z)-1.,z+6)],'#14222a',a)
        if spill>0: jet3(x,cam,X,S(z)-1,z-2,spill,a,t+i*.37)
def jet3(x,cam,X,y,z,k,a,t):
    """water thrown from a deep outlet"""
    pts=[]; v=31.; vz=10.
    for i in range(13):
        s=i/12*5.0*k; yy=y-v*s; zz=z+vz*s-4.9*s*s
        if zz<TAIL-1: break
        pts.append((yy,zz,3.6+1.4*i))
    if len(pts)<2: return
    L=[(X-w*.5,yy,zz) for yy,zz,w in pts]; R=[(X+w*.5,yy,zz) for yy,zz,w in pts]; p3(x,cam,L+R[::-1],'#e4f1f4',.72*a)
    yy,zz,w=pts[-1]; p=cam.p1(X,yy,TAIL); s=cam.sc((X,yy,TAIL)); r=np.random.default_rng(int(X)+900)
    if k>.9:
        for i in range(6): q=(r.random()+t*.8)%1; x.circ(p[0]+(r.random()-.5)*26*s,p[1]-q*24*s,(5+9*q)*s,'#eef6f7',.30*a*(1-q))
def penst(x,cam,u,v,a):
    n=max(1,round((v-u)/46.)); S=lambda z:-18-(165-z)*.6025; full=(PWL[1]-PWL[0]) if u>0 else (PWR[1]-PWR[0]); s0=PWL[0] if u>0 else PWR[0]; N=14 if u>0 else 12; w=full/N
    for i in range(N):
        X=s0+(i+.5)*w
        if X-7<u or X+7>v: continue
        for a0,b0,c in ((-7.2,-3,'#f3ead6'),(-3,3.4,'#d6d2c4'),(3.4,7.2,'#8f9a9b')): p3(x,cam,[(X+a0,S(128)-5,130),(X+b0,S(128)-5,130),(X+b0,S(92)-5,92),(X+a0,S(92)-5,92)],c,a)
def powerhouse(x,cam,u,v,k,col,a):
    P=[(y,mix(30,z,k)) for y,z in HOUSE]; c2=col or (lambda ny,nz:C_('#50616a','#e8d9bd',cl(.40+.45*(-ny*.62)+.34*max(nz,0)))); ext(x,cam,P,u,v,col=c2,a=a)
    if col or k<1: return
    d=max(60.,float((np.array([(u+v)/2,-176,100.])-cam.pos)@cam.R[2])); st=23.
    if 1700/d*st<4: return
    X=u+st/2
    while X<v-4:
        p3(x,cam,[(X-6,-176.6,96),(X+6,-176.6,96),(X+6,-176.6,112),(X-6,-176.6,112)],'#ffcf7a',.85*a); p3(x,cam,[(X-7,-176.6,68),(X+7,-176.6,68),(X+7,-176.6,84),(X-7,-176.6,84)],'#23343d',a); X+=st
def lifttower(x,cam,u,v,col,a):
    c2=col or (lambda ny,nz:C_('#566870','#efe2c6',cl(.40+.45*(-ny*.62)+.34*max(nz,0))))
    ext(x,cam,[(-20,30),(-20,196),(-140,196),(-140,30)],u,v,col=c2,a=a)
    if col is None: p3(x,cam,[(u+20,-140.6,72),(v-20,-140.6,72),(v-20,-140.6,182),(u+20,-140.6,182)],'#1c2c35',a)
def gantry(x,cam,X,a):
    s=cam.sc((X,-9,190)); w=max(1.,1.1*s)
    if s<.35: return
    for dx in (-7,7):
        for y in (-2,-16): l3(x,cam,(X+dx,y,185),(X+dx,y,207),'steel',w,a)
        l3(x,cam,(X+dx,8,207),(X+dx,-26,207),'steel',w*1.3,a)
    for y in (-2,-16): l3(x,cam,(X-7,y,207),(X+7,y,207),'steel',w,a)

class Keys3:
    """camera keyframes: (t, x, y, z, yaw, pitch, dist, cx, cy)"""
    def __init__(s,k): a=np.array(k,float); a[:,6]=np.log(a[:,6]); s.i=PchipInterpolator(a[:,0],a[:,1:]); s.a,s.b=a[0,0],a[-1,0]
    def __call__(s,t,f=1700): X,Y,Z,y,p,d,cx,cy=s.i(cl(t,s.a,s.b)); return Cam((X,Y,Z),y,p,math.exp(d),f,cx,cy)
def arr3(x,cam,A,B,col='txt',w=8,a=1.):
    r=clipnear(cam,A,B)
    if r is not None and a>.003: p,q=cam.pj(r[0]),cam.pj(r[1]); x.arrow(p[0],p[1],q[0],q[1],col,w,a)

# ---------- cut plane ----------
ROCK=[('#8f6748',0),('#735746',26),('#5b483f',70),('#443a38',150)]
def cutwall(x,cam,X,top=185.,lake=LAKE,tail=TAIL,a=1.,ya=-6500.,yb=9000.,prof=None,rock=True,t=0.,hot=1.,bed=30.):
    """cut face at x = X: rock, water and concrete"""
    V=lambda P:[(X,y,z) for y,z in P]
    g=lambda y: 4. if -130<y<14 else mix(4.,bed,ss((abs(y+58)-72)/150))
    ys=[ya,-3000,-900,-500,-330,-260,-200,-160,-130,14,60,120,200,300,500,900,1700,3200,yb]
    if rock:
        for i,(c,d) in enumerate(ROCK): p3(x,cam,V([(y,g(y)-d) for y in ys]+[(yb,-5000),(ya,-5000)]),c,a)
        l=[(X,y,g(y)) for y in ys]
        for p,q in zip(l,l[1:]): l3(x,cam,p,q,'#e2c79a',2.5,a)
    if lake>bed and top>BASE+1: p3(x,cam,V([(0,lake)]+[(yb,lake)]+[(y,g(y)) for y in ys[::-1] if y>=14]+[(0,4)]),'#3d8fe0',a); l3(x,cam,(X,0,lake),(X,yb,lake),'#cfe8ff',3,a)
    if top<=BASE+1 and tail>bed: p3(x,cam,V([(yb,tail),(ya,tail)]+[(y,g(y)) for y in ys]),'#3d8fe0',a); l3(x,cam,(X,yb,tail),(X,ya,tail),'#cfe8ff',3,a)
    elif tail>bed: p3(x,cam,V([(-60,tail)]+[(ya,tail)]+[(y,g(y)) for y in ys if y<=-130]+[(-115,4),(-60,60)]),'#3d8fe0',a); l3(x,cam,(X,-76,tail),(X,ya,tail),'#cfe8ff',3,a)
    if top>BASE+1: cutconc(x,cam,X,clipz(prof or PROF,top),a)
    if top>=184 and any(u<X<v for u,v in (PWL,PWR)):
        p3(x,cam,V(HOUSE),'inner',a); cutconc(x,cam,X,[(-100,4),(-100,66),(-176,66),(-176,4)],a); pw=cam.sc((X,-60,90)); PP=[cam.p1(X,y,z) for y,z in ((4,113),(-10,113),(-24,110),(-37,100),(-58,75),(-72,62),(-88,57),(-128,57))]; x.poly(PP,None,stroke='#dfe7ea',w=15*pw,close=False,sa=a); x.poly(PP,None,stroke='#2f86d8',w=11.5*pw,close=False,sa=a); PD=[cam.p1(X,y,z) for y,z in ((-137,54),(-137,42),(-143,34),(-176,36))]; x.poly(PD,None,stroke='#dfe7ea',w=13*pw,close=False,sa=a); x.poly(PD,None,stroke='#2f86d8',w=10*pw,close=False,sa=a)
        A,B=cam.p1(X,-137,50),cam.p1(X,-137,76); x.line(*A,*B,'#e9eef0',max(2,2.4*pw),a); x.line(*cam.p1(X,-128,75),*cam.p1(X,-146,75),'#d98a3a',max(3,5*pw),a); x.line(*cam.p1(X,-131,56),*cam.p1(X,-143,56),'steel',max(4,7*pw),a)
        H2=[(-108,66),(-108,118),(-114,124),(-170,124),(-176,118),(-176,66)]
        for A,B in zip(H2,H2[1:]+H2[:1]): l3(x,cam,(X,)+A,(X,)+B,'cut',max(2,5.*cam.sc((X,-140,80))),a)
def cutconc(x,cam,X,P,a=1.,gap=9.):
    v=poly3(cam,[(X,y,z) for y,z in P])
    if v is None: return
    x.poly(v,'cut',a); c=x.c; c.save(); c.move_to(*v[0]); [c.line_to(*q) for q in v[1:]]; c.close_path(); c.clip(); y0=min(p[0] for p in P)-10; y1=max(p[0] for p in P)+10; z0,z1=0,210
    s=cam.sc((X,-50,90)); g=gap
    while g*s<7: g*=1.5
    k=y0-(z1-z0)
    while k<y1: l3(x,cam,(X,k,z0),(X,k+(z1-z0),z1),'cutd',max(1.2,min(3,.7*s)),.75*a); k+=g
    c.restore(); x.poly(v,None,stroke='txt',w=max(2,min(5,1.1*s)),sa=.85*a)
def scene3(x,cam,t=0.,kind='dusk',lake=LAKE,tail=TAIL,cut=None,top=185.,near=True,rock=True,prof=None,town=0.,**k):
    """whole picture. cut: everything with x < cut is removed and the section is shown"""
    skyback(x,cam,kind); lo=-6000 if cut is None else cut
    def up():
        if lake>30: water(x,cam,lake,0,9000,lo,6000,kind,t)
        land(x,cam,_up,lake,kind,xmin=cut)
    def dn():
        if tail>10: water(x,cam,tail,-76 if top>70 else 0,-6500,lo,6000,kind,t,flow=2.2)
        if near: land(x,cam,_dn,tail,kind,xmin=cut)
        if town>0: homes(x,cam,town,kind,cut)
    if cam.R[2][1]>=0: up(); dam(x,cam,top=top,cut=cut,t=t,**k); dn()
    else: dn(); dam(x,cam,top=top,cut=cut,t=t,**k); up()
    if cut is not None: cutwall(x,cam,cut,top,lake,tail,rock=rock,prof=prof,t=t)

# ---------- gauge: the dam from above, north up, river left to right ----------
GS=.236; GY=lambda X:548-(X-90)*GS
PARTS=dict(whole=(L0,L1),spillway=SPW,left=PWL,power=(PWR[0],PWL[1]),lift=(LIFT[0]-22,LIFT[1]+22),locks=(1430.,1690.))
def gauge(x,part,a=1.,txt=None):
    """right edge: which part of the dam is being cut"""
    X=1822; x.c.save()
    x.rect(X-5,GY(L1),10,GY(L0)-GY(L1),'mut',.38*a); x.rect(X-9,GY(SPW[1]),18,GY(SPW[0])-GY(SPW[1]),'mut',.40*a)
    for u,v in (PWL,PWR): x.rect(X+7,GY(v),9,GY(u)-GY(v),'mut',.40*a)
    x.rect(X-2,GY(LIFT[1]+20),24,GY(LIFT[0]-20)-GY(LIFT[1]+20),'mut',.45*a)
    for i in range(5):
        for k in (0,1): x.rect(X-38+i*15,GY(1600+k*70)-5,13,8,'mut',.42*a)
    x.c.restore()
    p=PARTS[part] if isinstance(part,str) else part; y0,y1=GY(p[1]),GY(p[0]); yy=(y0+y1)/2; c=x.c
    c.move_to(X+34,y0); c.line_to(X+46,y0); c.line_to(X+46,y1); c.line_to(X+34,y1); x.col('cut',a); c.set_line_width(4); c.stroke()
    x.poly([(X+50,yy),(X+66,yy-10),(X+66,yy+10)],'cut',a); x.text(txt or {'whole':'Whole dam','spillway':'Spillway','left':'Powerhouse','power':'Powerhouses','lift':'Ship lift','locks':'Ship locks'}.get(part,''),X-48,yy+9,28,'txt',a,'r',sh=1)
eng.gauge=gauge

# ---------- flat sections (upstream left) ----------
def sec(X0,Y0,s): return lambda P:[(X0-y*s,Y0-(z-4)*s) for y,z in P]
def cpoly(x,pts,a=1.,gap=14,edge=True):
    """cut concrete of any shape"""
    x.poly(pts,'cut',a); x.hatch(pts,gap=gap,a=.55*a)
    if edge: x.poly(pts,None,stroke='txt',w=2.5,sa=.75*a)
def rockbed(x,Y,h=700,X=0,w=W,a=1.,seed=3,n=150):
    for (c,d),(e,f) in zip(ROCK,ROCK[1:]+[('',400)]):
        if Y+d*2.2<H: x.rect(X,Y+d*2.2,w,min(h,(f-d)*2.2+1),c,a)
    r=np.random.default_rng(seed)
    for i in range(n): xx=X+r.random()*w; yy=Y+8+r.random()*max(10,min(h,H-Y)); L=14+44*r.random(); x.line(xx,yy,xx+L,yy-L*.35,'ink',1.6,.22*a) if xx+L<X+w else None
def grp(x,a,f):
    if a<=.003: return
    if a>=.999: f(); return
    x.c.push_group(); f(); x.c.pop_group_to_source(); x.c.paint_with_alpha(a)
def waves(x,X0,X1,Y,t,col='#cfe8ff',a=1.,amp=3.,w=4):
    c=x.c; c.move_to(X0,Y+amp*math.sin(X0*.03+t*2.4)); X=X0
    while X<X1: X=min(X+14,X1); c.line_to(X,Y+amp*math.sin(X*.03+t*2.4))
    x.col(col,a); c.set_line_width(w); c.stroke()
def ship(x,X,Y,L,h=None,col='#c9d3d6',a=1.,cargo=True,flip=False):
    """river ship seen from the side; X center, Y waterline, L length"""
    h=h or L*.085; s=-1 if flip else 1; q=lambda u,v:(X+s*u*L,Y-v*h)
    x.poly([q(-.5,1.0),q(-.485,-.9),q(.44,-.9),q(.5,1.15),q(.44,1.0)],'#7c3a2a',a); x.poly([q(-.5,1.0),q(-.493,.1),q(.473,.1),q(.5,1.15),q(.44,1.0)],'#2c4a5a',a)
    x.rect(min(q(-.47,0)[0],q(-.36,0)[0]),Y-3.3*h,.11*L,2.3*h,'#e9dcc6',a); x.rect(min(q(-.46,0)[0],q(-.37,0)[0]),Y-2.9*h,.09*L,.45*h,'#23343d',a)
    if cargo:
        for i in range(9): x.rect(min(q(-.32+i*.082,0)[0],q(-.32+i*.082+.074,0)[0]),Y-(2.1 if i%3 else 2.9)*h,.074*L,(1.1 if i%3 else 1.9)*h,['cut','steel','glass','#8fa3ab'][(i*5)%4],.92*a)
