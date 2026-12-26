"""Hoover Dam in Black Canyon: 3D model, 2D cross-section and gauge.
Axes in meters: x across the canyon (Nevada is -x), y upstream (the lake is +y), z above the lowest foundation rock."""
from eng import *
from parts import grid,panel,streaks
from eng import _st
HD=726.4*.3048          # crest above the lowest foundation: 726.4 ft
R0=500*.3048            # radius of the crest arch
ZB,ZW=38.,42.5          # old river bed, river surface below the dam
ZTOP,ZFULL,ZNOW=213.2,215.,163.6   # spillway lip (1,205 ft), full lake, December 2026 (1,042 ft)
ROCK=[(-400,'#3f3431'),(0,'#4d3b34'),(60,'#62493b'),(130,'#7a5b45'),(200,'#926d50'),(280,'#ab8159'),(420,'#c0925f')]
CONC1=hx('#e6d4b8')
ZLK=206.                # lake level used where the level itself is not the subject
V=lambda *a:np.array(a,float)
# ---------- shape of the dam ----------
def Uo(z): return 16*np.clip((150-np.asarray(z,float))/150,0,1)
def Do(z): return 13.7+171.3*np.clip((213-np.asarray(z,float))/213,0,1)**1.18
def sag(x): return R0-np.sqrt(np.maximum(R0**2-np.minimum(np.abs(np.asarray(x,float)),R0-2)**2,0))
def yup(x,z): return Uo(z)-sag(x)
def ydn(x,z): return -Do(z)-sag(x)*(.3+.7*np.clip(np.asarray(z,float)/HD,0,1))
WZ=np.array([(-6,24),(0,28),(20,45),(38,58),(45,62),(62,69),(80,75),(105,84),(130,93),(155,102),(180,112),(203,122),(214.5,127),(221.4,130),(240,150),(262,178),(290,210),(316,246)],float)
def wz(z): return np.interp(z,WZ[:,0],WZ[:,1])
def zb(x): return np.interp(np.abs(x),WZ[:,1],WZ[:,0])
# ---------- canyon mesh ----------
YS=np.array([-2100,-1700,-1400,-1150,-960,-800,-680,-580,-500,-430,-370,-315,-265,-225,-195,-160,-125,-90,-55,-20,18,45,80,120,165,215,270,335,410,500,610,740,900,1100,1350,1700,2200,3000],float)
PL=[(330,322),(560,338),(980,352),(1700,372),(3000,395)]
def _mesh():
    r=np.random.default_rng(21); n=len(YS); L=len(WZ)+len(PL); X=np.zeros((2,n,L)); Z=np.zeros((2,n,L))
    far=np.clip(np.maximum(YS-60,-215-YS)/170,0,1)
    cen=np.where(YS<-300,-.00020*(YS+300)**2,0)*1.+np.where(YS>300,.00010*(np.minimum(YS,1400)-300)**2,0)
    for s in (0,1):
        sg0=-1 if s==0 else 1; ph=r.random(4)*6.3
        slow=.13*np.sin(YS/118+ph[0])+.10*np.sin(YS/61+ph[1]); wide=1+np.clip((YS-420)/600,0,None)**1.35*1.1
        for k in range(L):
            if k<len(WZ): z,w=WZ[k]; j=r.normal(size=n)*.055*min(1,max(0,(z-30)/70)); x=w*(1+far*(slow*min(1,z/110)+j))*(1+(wide-1)*(.35+.65*min(1,z/200))); zz=z+far*r.normal(size=n)*3.*(60<z<250)
            else: x0,z0=PL[k-len(WZ)]; x=x0*(1+.05*r.normal(size=n)*(400<x0<2500))+(wide-1)*150+(70*slow if x0<400 else 0); zz=z0+r.normal(size=n)*(2 if x0<400 else 7+x0*.010)+(0 if x0<400 else 16)*np.sin(YS/200+k+s*2)
            X[s,:,k]=cen+sg0*x; Z[s,:,k]=zz
        if s==0: pass
    Y=np.zeros((n,L)); zk=np.r_[WZ[:,0],[HD]*len(PL)]
    for k in range(L):
        z=min(HD,max(0,zk[k])); w=float(np.interp(z,WZ[:,0],WZ[:,1])); e,u=float(ydn(w,z)),float(yup(w,z)); Y[:,k]=np.where((YS>=-265)&(YS<=80),np.interp(YS,[-265,-90,-20,80],[-265,e,u,80]),YS)
    return X,Z,Y
MX,MZ,MY=_mesh(); IE,IU=int(np.where(YS==-90)[0][0]),int(np.where(YS==-20)[0][0])
def rockcol(z):
    zs=[q[0] for q in ROCK]; cs=np.array([hx(q[1]) for q in ROCK]); z=np.asarray(z,float); return np.stack([np.interp(z,zs,cs[:,i]) for i in range(3)],-1)
_rj=np.random.default_rng(5).normal(size=(2,len(YS)-1,len(WZ)+len(PL)-1))*.055
def edge_x(s,i,zl):
    """x of the canyon wall of side s at station i and height zl (arrays ok)"""
    return np.interp(zl,MZ[s,i,:len(WZ)],MX[s,i,:len(WZ)])
def edge_y(i,zl): return float(np.interp(zl,WZ[:,0],MY[i,:len(WZ)]))
class Facets:
    def __init__(s): s.q=[];s.c=[];s.b=[];s.e=[];s.u=[];s.o=[]
    def add(s,q,c,bias=0.,edge=0.,unlit=False,out=0):
        q=np.asarray(q,float).reshape(-1,4,3); n=len(q)
        if n==0: return
        c=np.asarray(hx(c) if isinstance(c,str) else c,float); c=np.broadcast_to(c,(n,3)); s.q.append(q); s.c.append(c); s.b.append(np.full(n,float(bias))); s.e.append(np.full(n,float(edge))); s.u.append(np.full(n,bool(unlit))); s.o.append(np.full(n,out))
    def box(s,x0,x1,y0,y1,z0,z1,c,bias=0.,edge=0.,top=None):
        p=lambda *k:[(( x0,x1)[a],(y0,y1)[b],(z0,z1)[d]) for a,b,d in k]
        s.add([p((0,0,0),(1,0,0),(1,0,1),(0,0,1)),p((1,1,0),(0,1,0),(0,1,1),(1,1,1)),p((0,1,0),(0,0,0),(0,0,1),(0,1,1)),p((1,0,0),(1,1,0),(1,1,1),(1,0,1))],c,bias,edge); s.add([p((0,0,1),(1,0,1),(1,1,1),(0,1,1))],top or c,bias,edge)
    def cyl(s,X,Y,r0,r1,z0,z1,c,n=12,bias=0.,edge=0.,cap=True):
        a=np.linspace(0,2*np.pi,n+1); P=np.stack([np.cos(a),np.sin(a)],1); q=[]
        for i in range(n): q.append([(X+P[i,0]*r0,Y+P[i,1]*r0,z0),(X+P[i+1,0]*r0,Y+P[i+1,1]*r0,z0),(X+P[i+1,0]*r1,Y+P[i+1,1]*r1,z1),(X+P[i,0]*r1,Y+P[i,1]*r1,z1)])
        s.add(q,c,bias,edge)
        if cap: s.add([[(X+P[i,0]*r1,Y+P[i,1]*r1,z1),(X+P[i+1,0]*r1,Y+P[i+1,1]*r1,z1),(X,Y,z1),(X,Y,z1)] for i in range(n)],c,bias-1)
LIGHT=V(-.62,-.50,.60); LIGHT/=np.linalg.norm(LIGHT)
def clipx(q,c):
    """keep the part of a quad with x>=c"""
    out=[]
    for i in range(4):
        a,b=q[i],q[(i+1)%4]
        if a[0]>=c: out.append(a)
        if (a[0]>=c)!=(b[0]>=c): out.append(a+(b-a)*((c-a[0])/(b[0]-a[0])))
    return np.array(out)
def paintf(x,cam,F,kind='dusk',cut=None,haze=1.):
    if not F.q: return
    q=np.concatenate(F.q); col=np.concatenate(F.c); bias=np.concatenate(F.b); ed=np.concatenate(F.e); un=np.concatenate(F.u); ot=np.concatenate(F.o)
    if cut is not None: k=q[:,:,0].max(1)>cut+.01; q,col,bias,ed,un,ot=q[k],col[k],bias[k],ed[k],un[k],ot[k]
    dep=(q-cam.pos)@cam.R[2]; k=dep.min(1)>4.; q,col,bias,ed,un,ot=q[k],col[k],bias[k],ed[k],un[k],ot[k]
    n=np.cross(q[:,2]-q[:,0],q[:,3]-q[:,1]); ar=np.linalg.norm(n,axis=1); k=(ar>.05)&((ot==0)|(((cam.pos-q.mean(1))*n).sum(1)*ot>0)); q,col,bias,ed,un,n,ar=q[k],col[k],bias[k],ed[k],un[k],n[k],ar[k]; n/=ar[:,None]
    ce=q.mean(1); v=cam.pos-ce; d=np.linalg.norm(v,axis=1); n*=np.sign((n*v).sum(1))[:,None]+1e-9
    f=n@LIGHT; lit=.60+.52*np.clip(f,0,1)+.10*np.clip(f,-1,0)+.10*n[:,2]; c=col*lit[:,None]; warm=np.clip(f,0,1)[:,None]*.16; c=c*(1-warm)+np.array(hx('#ffce93'))*warm*np.clip(lit,0,1)[:,None]
    cool=np.clip(-f,0,1)[:,None]*.35; c=c*(1-cool)+np.array(hx('#22394a'))*cool; c=np.where(un[:,None],col,c)
    hz=np.array(hx(SKY[kind][-1][1])); h=haze*(1-np.exp(-np.clip(d-900,0,None)/4200))[:,None]*.85; 
    if kind=='night': c=c*.42+np.array(hx('#0c1a28'))*.35
    c=np.clip(c*(1-h)+hz*h,0,1)
    P2=cam.pj(q); on=(P2[:,:,0].max(1)>-5)&(P2[:,:,0].min(1)<W+5)&(P2[:,:,1].max(1)>-5)&(P2[:,:,1].min(1)<H+5); o=np.argsort(-(d-bias)); o=o[on[o]]
    cc=x.c; cc.set_line_width(1.1); ink=P['ink']
    for i in o:
        p=P2[i]
        if cut is not None and q[i,:,0].min()<cut-.01: p=cam.pj(clipx(q[i],cut))
        cc.move_to(p[0][0],p[0][1])
        for r in p[1:]: cc.line_to(r[0],r[1])
        cc.close_path(); cc.set_source_rgb(*c[i]); cc.fill_preserve()
        if ed[i]>0: cc.set_source_rgba(ink[0],ink[1],ink[2],ed[i])
        cc.stroke()
# ---------- parts of the scene ----------
def canyon(F,up=ZLK,down=ZW,dry=None,t=0.,ripples=True,top=HD,ring=0.):
    """canyon walls, water and floor. up/down: water level on each side of the dam (None: no water).
    dry=(y0,y1,depth): pumped-out stretch between the cofferdams, dug down to z=depth. top: height of the dam (rock behind it is skipped)"""
    lev=np.where(YS>-60,up if up is not None else ZB,down if down is not None else ZB).astype(float); wet=np.where(YS>-60,up is not None,down is not None)
    if dry: 
        y0,y1,zd=dry; ins=(YS>=y0)&(YS<=y1); wet=wet&~ins; pit=np.where((YS>=-196)&(YS<=20),zd,np.where((YS>=-265)&(YS<=48),mix(ZB,zd,.45),ZB)); lev=np.where(ins,pit,lev)
    nl=len(WZ)
    E=np.zeros((2,len(YS)))
    for s in (0,1):
        X,Z=MX[s].copy(),MZ[s].copy(); e=np.array([edge_x(s,i,lev[i]) for i in range(len(YS))]); E[s]=e
        b=Z<lev[:,None]; X=np.where(b,e[:,None],X); Z=np.where(b,lev[:,None],Z); Y=np.where(b,np.array([edge_y(i,lev[i]) for i in range(len(YS))])[:,None],MY); G=np.stack([X,Y,Z],-1)
        q=np.stack([G[:-1,:-1],G[1:,:-1],G[1:,1:],G[:-1,1:]],2); zc=q[...,2].mean(-1); c=rockcol(zc)*(1+_rj[s])[...,None]
        if ring>0 and up: m=((zc<214.5)&(zc>up-1)&(YS[:-1,None]>=-20))[...,None]*ring*.8; c=c*(1-m)+np.array(hx('#efe4d0'))*m
        hid=np.zeros(zc.shape,bool); hid[IE:IU]=q[IE:IU,:,:,2].max(-1)<=top+1; q,c=q[~hid],c[~hid]; F.add(q.reshape(-1,4,3),np.clip(c,0,1).reshape(-1,3),out=1 if s==0 else -1)
    for i in range(len(YS)-1):
        w=wet[i] and wet[i+1]; a,b=edge_y(i,lev[i]),edge_y(i+1,lev[i+1]); sp=np.linspace(0,1,5 if b-a<130 else 3)
        if up is not None and up>60 and -90<=YS[i]<80: continue
        if top>ZW and IE<=i<IU: continue
        for f0,f1 in zip(sp,sp[1:]):
            xa=lambda f:mix(E[0][i],E[1][i],f); xb=lambda f:mix(E[0][i+1],E[1][i+1],f)
            F.add([[(xa(f0),a,lev[i]),(xa(f1),a,lev[i]),(xb(f1),b,lev[i+1]),(xb(f0),b,lev[i+1])]],WLAKE if w and a>-60 and up>60 else WRIV if w else '#8f7252',bias=-14,unlit=bool(w))
    if up is not None and up>60:
        xe=np.linspace(-wz(up)-.3,wz(up)+.3,20); q=[[(u,float(yup(u,up)),up),(v,float(yup(v,up)),up),(v,80.,up),(u,80.,up)] for u,v in zip(xe,xe[1:])]; F.add(q,WLAKE,bias=-14,unlit=True)
    if ripples:
        r=np.random.default_rng(8)
        for wtr,lv,ya,yb,sp,n in ((up is not None and up>60,up,30,1500,6,70),(down is not None and not(dry),down,-900,-352,-42,46),(up is not None and up<=60 and not dry,up,-900,1500,-42,90),(dry and up is not None,up,(dry or (0,0))[1]+50,1300,0,26),(dry and down is not None,down,-900,(dry or (0,0))[0]-40,0,20)):
            if not wtr: continue
            for _ in range(n):
                y=ya+((r.random()*(yb-ya)+t*sp)%(yb-ya)); i=int(np.searchsorted(YS,y))-1; g=(y-YS[i])/(YS[i+1]-YS[i]); xl,xr=mix(E[0][i],E[0][i+1],g),mix(E[1][i],E[1][i+1],g); u=mix(xl,xr,.12+.76*r.random()); L=10+22*r.random(); wd=1.3
                if abs(lv-lev[i])>1: continue
                q=[(u-wd*3,y,lv+.2),(u+wd*3,y,lv+.2),(u+wd*3,y+2.6,lv+.2),(u-wd*3,y+2.6,lv+.2)] if sp==6 else [(u-wd,y,lv+.2),(u+wd,y,lv+.2),(u+wd,y+L,lv+.2),(u-wd,y+L,lv+.2)]
                F.add([q],'#9fd4e8' if sp==6 else '#cfe3ea',bias=30,unlit=True)
WLAKE,WRIV=hx('#2f7fb4'),hx('#3f7f95')
XE=np.linspace(-131,131,20)
def dam(F,h=HD,lines=.16,crest=True,house=True,style=None):
    """finished dam up to height h"""
    zs=np.r_[np.arange(0,h-1,15.24),h]; c=CONC1 if style is None else hx(style); w=wz(zs)+.4
    for a,b,wa,wb in zip(zs,zs[1:],w,w[1:]):
        for u,v in zip(XE,XE[1:]):
            ua,va,ub,vb=np.clip(u,-wa,wa),np.clip(v,-wa,wa),np.clip(u,-wb,wb),np.clip(v,-wb,wb)
            if vb-ub<.1: continue
            F.add([[(ua,ydn(ua,a),a),(va,ydn(va,a),a),(vb,ydn(vb,b),b),(ub,ydn(ub,b),b)]],c,edge=lines); F.add([[(ua,yup(ua,a),a),(va,yup(va,a),a),(vb,yup(vb,b),b),(ub,yup(ub,b),b)]],mixc(c,P['ink'],.12),edge=lines)
    for u,v in zip(XE,XE[1:]): F.add([[(u,ydn(u,h),h),(v,ydn(v,h),h),(v,yup(v,h),h),(u,yup(u,h),h)]],'#6f6a66' if crest else mixc(P['cut'],hx('#ffffff'),.12),bias=2)
    if crest and h>=HD-1:
        for u,v in zip(XE,XE[1:]):
            for fy,off in ((ydn,.6),(yup,-.6)): F.add([[(u,fy(u,h)+off,h),(v,fy(v,h)+off,h),(v,fy(v,h)+off,h+2.6),(u,fy(u,h)+off,h+2.6)]],'#fff0d6',bias=4)
        for X in (-58,-24,24,58): y=float(ydn(X,h))if abs(X)<40 else float(yup(X,h)); F.box(X-4.5,X+4.5,y-4,y+4.5,h-10,h+12,'#f6e7cd',bias=6,edge=.2)
    if house: powerhouse(F)
def powerhouse(F):
    c='#dccbb0'; F.box(-60,60,-166,-112,41,76,c,edge=.25,bias=8,top='#a89a86')
    for s in (-1,1):
        for k in range(4): y1=-166-k*46; a,b=sorted((s*35,s*62)); F.box(a,b,y1-46,y1,41,74,c,edge=.25,bias=8,top='#a89a86')
        for k in range(16): y=-172-k*11.6; X=s*34.8; F.add([[(X,y,50),(X,y-5.5,50),(X,y-5.5,68),(X,y,68)]],'#3b5a68',bias=14)
    for k in range(9): X=-32+k*8; F.add([[(X-2.6,-166.3,50),(X+2.6,-166.3,50),(X+2.6,-166.3,68),(X-2.6,-166.3,68)]],'#3b5a68',bias=14)
TWR=[(-72,48),(72,48),(-74,112),(74,112)]
def towers(F,base=101.,top=1.):
    for X,Y in TWR:
        F.cyl(X,Y,17,14,40,base,'#6b4f3f',8); z=lambda f:base+120*f*top
        F.cyl(X,Y,12.5,11,z(0),z(.55),'#efdfc4',edge=.22); F.cyl(X,Y,11,9.6,z(.55),z(1),'#f3e5cc',edge=.22); F.cyl(X,Y,11.6,11.6,z(1),z(1)+2.5,'#fff3dc',bias=3,edge=.3); F.cyl(X,Y,6.6,6.2,z(1)+2.5,z(1)+13*top,'#f3e5cc',bias=6,edge=.25)
_bo=np.random.default_rng(12); BOFF=np.array([[((i*3+j*2)%4)*3.05-4.6+_bo.integers(-1,2)*1.52 for j in range(16)] for i in range(19)])
def blocks(F,h,off=1.,col=None,glow=None):
    """dam under construction: separate columns at different heights around the level h"""
    T=np.full((21,18),-99.); BY=[20-15.6*j for j in range(17)]
    def tp(i,j): return min(HD,h+BOFF[i,j]*off)
    cells={}
    for i,(u,v) in enumerate(zip(XE,XE[1:])):
        m=(u+v)/2; b=float(zb(max(0,abs(m)-7)))
        for j in range(16):
            z=tp(i,j)
            if z<=b+.5: continue
            y1=min(BY[j],float(Uo(z))); y0=max(BY[j+1],-float(Do(z)))
            if y1-y0<.8: continue
            cells[i,j]=(u,v,y0,y1,z,b)
    s=lambda X,y,z: y-float(sag(X))*(1-.7*(1-min(1,z/HD))*min(1,max(0,-y/140)))
    for (i,j),(u,v,y0,y1,z,b) in cells.items():
        w=float(wz(z))+2; u,v=max(u,-w),min(v,w)
        if v-u<.5: continue
        c=glow(i,j,z) if glow else mixc(CONC1,P['cut'],.18+.10*((i+j)%2)) if col is None else col
        A,B,C2,D=(u,s(u,y0,z)),(v,s(v,y0,z)),(v,s(v,y1,z)),(u,s(u,y1,z)); F.add([[(*A,z),(*B,z),(*C2,z),(*D,z)]],mixc(c,hx('#ffffff'),.12),bias=3,edge=.45)
        def side(p,q,o):
            zo=o[4] if o else b
            if zo<z-.3: F.add([[(*p,max(zo,b)),(*q,max(zo,b)),(*q,z),(*p,z)]],c,edge=.3)
        side(A,B,cells.get((i,j+1)) or None if cells.get((i,j+1)) else (0,0,0,0,z-14,0) if y0>-float(Do(max(z-15,0)))-.1 and y0<=-float(Do(z))+.1 else None); side(C2,D,cells.get((i,j-1))); side(D,A,cells.get((i-1,j))); side(B,C2,cells.get((i+1,j)))
    # sloping downstream face and upstream face below the blocks
    zs=np.r_[np.arange(0,max(1,h-9),15.24),max(1,h-9)]
    for a,b in zip(zs,zs[1:]):
        for u,v in zip(XE,XE[1:]):
            wa,wb=float(wz(a))+2,float(wz(b))+2; ua,va,ub,vb=np.clip(u,-wa,wa),np.clip(v,-wa,wa),np.clip(u,-wb,wb),np.clip(v,-wb,wb)
            if vb-ub<.1: continue
            c=mixc(CONC1,P['cut'],.16); F.add([[(ua,ydn(ua,a),a),(va,ydn(va,a),a),(vb,ydn(vb,b),b),(ub,ydn(ub,b),b)]],c,edge=.3); F.add([[(ua,yup(ua,a),a),(va,yup(va,a),a),(vb,yup(vb,b),b),(ub,yup(ub,b),b)]],mixc(c,P['ink'],.12),edge=.3)
def coffer(F,k=1.,up=True,down=True):
    for on,y0,h,c in ((up,122,30,'#9c7b55'),(down,-335,20,'#9c7b55')):
        if not on or k<=0: continue
        hh=h*k; z1=ZB+hh; wa,wb=float(wz(ZB))+4,float(wz(z1))+4; m=np.linspace(-1,1,7); s=1.9*h
        for a,b in zip(m,m[1:]): F.add([[(a*wa,y0-s-5,ZB),(b*wa,y0-s-5,ZB),(b*wb,y0-5,z1),(a*wb,y0-5,z1)],[(a*wa,y0+s+5,ZB),(b*wa,y0+s+5,ZB),(b*wb,y0+5,z1),(a*wb,y0+5,z1)]],c,edge=.12,bias=45); F.add([[(a*wb,y0-5,z1),(b*wb,y0-5,z1),(b*wb,y0+5,z1),(a*wb,y0+5,z1)]],'#c9a673',bias=50)
def backdrop(x,cam,kind='dusk'):
    """sky, desert plain and far ridges (same palette as eng.world)"""
    c=x.c; hor=horizon(cam); g=C.LinearGradient(0,min(hor-900,0) if hor>200 else hor-900,0,hor)
    for o,q in SKY[kind]: g.add_color_stop_rgb(o,*hx(q))
    c.set_source(g); c.paint()
    if kind=='night':
        for a,b,r in _st:
            if b*hor*.9<hor: x.circ(a*W,b*hor*.85,r*1.5+.4,'txt',.15+.5*r)
    G=GND[kind]; g=C.LinearGradient(0,hor,0,hor+620); g.add_color_stop_rgb(0,*hx(SKY[kind][-1][1])); g.add_color_stop_rgb(.05,*hx(G[0])); g.add_color_stop_rgb(1,*hx(G[1])); c.set_source(g); c.rectangle(0,hor,W,max(0,H-hor)+50); c.fill()
    az0=math.atan2(cam.R[2][0],cam.R[2][1]); cs,ce=hx('#4b4a4d') if kind!='night' else hx('#101f2d'),hx(SKY[kind][-1][1])
    for D,hh,m,sd in ((15000,900,.62,1.3),(10500,620,.42,4.1),(7600,430,.22,7.7)):
        pts=[]
        for i in range(61):
            a=az0-.75+i*.025; h=330+hh*(.30+.30*math.sin(a*9+sd)+.22*math.sin(a*23+sd*2)+.13*math.sin(a*51+sd*3)); v=V(cam.pos[0]+D*math.sin(a),cam.pos[1]+D*math.cos(a),h)
            if (v-cam.pos)@cam.R[2]>100: pts.append(cam.p1(*v))
        if len(pts)>2: x.poly([(pts[0][0],hor+40)]+pts+[(pts[-1][0],hor+40)],mixc(cs,ce,m))
def cutplane(x,cam,c,up=ZLK,down=ZW,h=HD,dug=True,joints=False,a=1.,house=True,heat=0.,rockk=1.):
    """painted section at the plane x=c. The camera must stand on the side x<c."""
    s=0 if c<0 else 1; nl=len(WZ); d0=float((V(c,0,0)-cam.pos)@cam.R[2]); fy=float(cam.R[2][1]); lo,hi=-2050.,2900.; near=max(30.,d0*.10)
    if fy>1e-6: lo=max(lo,(near-d0)/fy)
    if fy<-1e-6: hi=min(hi,(near-d0)/fy)
    ys=np.unique(np.r_[lo,YS[(YS>lo)&(YS<hi)],hi]); gz=[]
    for y in ys:
        i=min(len(YS)-2,max(0,int(np.searchsorted(YS,y))-1)); g=(y-YS[i])/(YS[i+1]-YS[i]); f=lambda j:np.interp((c if s else -c),MX[s,j] if s else -MX[s,j],MZ[s,j]); gz.append(max(0. if False else -6.,mix(f(i),f(i+1),g)))
    gz=np.array(gz); inn=abs(c)<58; base=np.minimum(gz,np.interp(ys,[-900,-260,-205,0,30,90,900],[14,10,0,0,3,10,16])) if inn else gz; top=np.maximum(base,ZB) if inn else gz
    p=lambda y,z:cam.p1(c,y,z); pl=lambda ya,za:[p(y,z) for y,z in zip(ya,za)]
    zt=float(zb(c)) if abs(c)>28 else 0.; dd=abs(c)<float(wz(h))
    # water
    if up is not None and up>ZW+20:
        k=ys>(yup(c,up) if dd else -60); yy=np.r_[yup(c,up) if dd else -60.,ys[k]]; pw=pl(yy,np.full(len(yy),up))+pl(yy[::-1],np.interp(yy[::-1],ys,np.minimum(top,up))); g=C.LinearGradient(0,p(20,up)[1],0,p(20,ZB)[1]); g.add_color_stop_rgba(0,*hx('#3f9fdc'),.93*a); g.add_color_stop_rgba(1,*hx('#123a5c'),.97*a); cc=x.c; cc.move_to(*pw[0]); [cc.line_to(*r) for r in pw[1:]]; cc.close_path(); cc.set_source(g); cc.fill(); x.poly(pl(yy,np.full(len(yy),up)),None,stroke='#cfeaf6',w=3,close=False,sa=a)
    elif up is not None and inn: yy=ys[ys>-205]; x.poly(pl(yy,np.full(len(yy),up))+pl(yy[::-1],np.full(len(yy),ZB)),'#2b6f8a',a)
    if down is not None and inn: yy=ys[ys<-150]; x.poly(pl(yy,np.full(len(yy),down))+pl(yy[::-1],np.full(len(yy),ZB)),'#2b6f8a',a)
    # rock and gravel
    if inn: x.poly(pl(ys,top)+pl(ys[::-1],base[::-1]),'#a98257',a)
    dep=np.full(len(ys),-900.); x.poly(pl(ys,base)+pl(ys[::-1],dep),'#5b483f',a)
    for q0,q1,co in ((-60,-130,'#514038'),(-130,-900,'#443a38')): x.poly(pl(ys,np.minimum(base,q0+10*np.sin(ys/90)))+pl(ys[::-1],np.full(len(ys),q1)+10*np.sin(ys[::-1]/90)),co,a)
    if not inn:
        for z0,co in ((60,'#5b483f'),(130,'#6a5243'),(200,'#7a5f4a'),(400,'#8b6c50')):
            pass
        for q0,co in ((240,'#7d6049'),(150,'#6f5644'),(60,'#5b483f')): x.poly(pl(ys,np.minimum(base,q0+8*np.sin(ys/70)))+pl(ys[::-1],np.full(len(ys),-60.)),co,a*.9)
    x.poly(pl(ys,top),None,stroke='#f3d9a8',w=3,close=False,sa=a)
    # dam
    if dd and h>zt+1:
        zs=np.linspace(zt,h,40); D=pl(ydn(c,zs),zs); U=pl(yup(c,zs),zs); poly=D+U[::-1]; x.poly(poly,'cut',a)
        if heat>0: x.poly(poly,'#ffb347',.55*heat*a)
        x.hatch(poly,gap=13,a=.5*a)
        if joints:
            for j in range(1,12):
                y=20-15.6*j; zz=zs[(ydn(c,zs)<y)&(yup(c,zs)>y)]
                if len(zz)>1: x.line(*p(y,zz[0]),*p(y,zz[-1]),'ink',2,.55*a)
            for z in np.arange(math.ceil(zt/7.62)*7.62,h,7.62): x.line(*p(ydn(c,z),z),*p(yup(c,z),z),'ink',1.2,.35*a)
        x.poly(poly,None,stroke='txt',w=3,sa=.85*a)
        if h>=HD-1: x.poly([p(ydn(c,HD),HD),p(yup(c,HD),HD),p(yup(c,HD),HD+3),p(ydn(c,HD),HD+3)],'#fff0d6',a)
        if house and h>=HD-1 and abs(c)<60: q=[p(-112,46),p(-166,46),p(-166,76),p(-112,76)]; q=[p(float(ydn(c,46)),46),p(-166,46),p(-166,76),p(float(ydn(c,76)),76)]; x.poly(q,'inner',a,stroke='steel',w=3); x.line(*p(-120,60),*p(-166,60),'steel',2,a)
class Keys3:
    """camera keyframes: (t, tx,ty,tz, yaw,pitch,dist, cx,cy)"""
    def __init__(s,k): a=np.array(k,float); a[:,6]=np.log(a[:,6]); s.i=PchipInterpolator(a[:,0],a[:,1:]); s.a,s.b=a[0,0],a[-1,0]
    def __call__(s,t,f=1700): X,Y,Z,y,p,d,cx,cy=s.i(cl(t,s.a,s.b)); return Cam((X,Y,Z),y,p,math.exp(d),f,cx,cy)
# ---------- flat cross-section: lake on the left, river on the right ----------
SZ=np.r_[np.linspace(0,206,34),213,HD]
def secpts(z0=0.,z1=HD,n=None):
    z=np.r_[z0,SZ[(SZ>z0)&(SZ<z1)],z1]; return [(-float(Uo(q)),q) for q in z]+[(float(Do(q)),q) for q in z[::-1]]
def section(x,X,Y,z0=0.,z1=HD,a=1.,fill='cut',gap=12,edge=True,parapet=True):
    """dam in section; X(u) and Y(z) map meters to pixels, u is downstream"""
    p=[(X(u),Y(z)) for u,z in secpts(z0,z1)]; x.poly(p,fill,a); 
    if fill=='cut': x.hatch(p,gap=gap,a=.55*a)
    if edge: x.poly(p,None,stroke='txt',w=2.5,sa=.7*a)
    if parapet and z1>=HD: 
        for u in (0,13.7): x.rect(X(u)-(0 if u==0 else 3),Y(HD+3),3,Y(HD)-Y(HD+3),'txt',a)
def ground2(x,X,Y,u0,u1,a=1.,gravel=True,pit=None,zmin=-140):
    """bedrock and river gravel in section between u0 and u1"""
    us=np.linspace(u0,u1,60); b=np.interp(us,[-900,-90,-30,0,205,260,900],[16,10,2,0,0,10,14]); P0=[(X(u),Y(z)) for u,z in zip(us,b)]
    if gravel: x.poly([(X(u),Y(ZB)) for u in us]+P0[::-1],'#a98257',a)
    x.poly(P0+[(X(u1),Y(zmin)),(X(u0),Y(zmin))],'#5b483f',a); x.poly([(X(u),Y(-45+7*math.sin(u/40))) for u in us]+[(X(u1),Y(zmin)),(X(u0),Y(zmin))],'#4a3c37',a)
    return us,b
def rocktex(x,X,Y,u0,u1,z0,z1,n=70,seed=3,a=.2):
    r=np.random.default_rng(seed)
    for _ in range(n): u,z=mix(u0,u1,r.random()),mix(z0,z1,r.random()); L=5+14*r.random(); x.line(X(u),Y(z),X(u+L),Y(z-L*.18),'ink',1.6,a)
def gauge(x,h=None,a=1.,txt=None):
    """small section at the right edge that shows where we are"""
    s=.62; X0,Y0=1768,846; X=lambda u:X0+u*s; Y=lambda z:Y0-z*s; x.rect(X(-46)-9,Y(HD)-14,261*s+18,HD*s+32,'ink',.42*a,r=9)
    x.rect(X(-46),Y(ZTOP),46*s-1,(ZTOP-ZB)*s,'water',.26*a); x.poly([(X(u),Y(z)) for u,z in secpts()],'mut',.42*a); x.rect(X(-46),Y(0),(46+215)*s,7,'mut',.30*a); x.line(X(-46),Y(0),X(215),Y(0),'mut',2,.6*a)
    if h is None: return
    if isinstance(h,tuple):
        yy=Y((h[0]+h[1])/2); c=x.c; q=X(-52); c.move_to(q+10,Y(h[1])); c.line_to(q,Y(h[1])); c.line_to(q,Y(h[0])); c.line_to(q+10,Y(h[0])); x.col('cut',a); c.set_line_width(4); c.stroke(); x.poly([(q-2,yy),(q-16,yy-9),(q-16,yy+9)],'cut',a); s0=txt; tx=q-24
    else: yy=Y(h); q=X(-50); x.line(q,yy,X(float(Do(max(h,0)))+8),yy,'cut',3,a); x.poly([(q,yy),(q-16,yy-9),(q-16,yy+9)],'cut',a); s0=txt or unit(h); tx=q-24
    x.text(s0,tx,yy+9,26,'txt',a,'r',sh=1)
def grp(x,a,f):
    if a<=.003: return
    if a>=.999: f(); return
    x.c.push_group(); f(); x.c.pop_group_to_source(); x.c.paint_with_alpha(a)

def cen(y): return -.00020*(y+300)**2 if y<-300 else .00010*(min(y,1400)-300)**2 if y>300 else 0.
def tunpath(k,n=60):
    """diversion tunnel k (0,1 Nevada outer/inner; 2,3 Arizona inner/outer) from inlet to outlet: list of (x,y)"""
    sd=-1 if k<2 else 1; outer=k in(0,3); L=168 if outer else 112; Y0=640 if outer else 560; P=[(56,Y0),(84,Y0-55),(L*.93,Y0-150),(L,Y0-260),(L,0),(L,-Y0+260),(L*.93,-Y0+150),(84,-Y0+55),(56,-Y0)]
    p=np.array(P,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; u=np.linspace(0,d[-1],n); f=PchipInterpolator(d,p); q=f(u); return [(sd*a+cen(b),b) for a,b in q]
TUN=[tunpath(k) for k in range(4)]
def scene3(x,cam,t=0.,up=ZLK,down=ZW,dry=None,h=HD,bl=None,tw=True,cof=0.,cut=None,kind='dusk',joints=False,house=True,style=None,heat=0.,extra=None,glow=None,ring=0.,off=1.,crest=True):
    """one call for every 3D shot. h: finished dam height (0: none), bl: level of the blocks under construction"""
    backdrop(x,cam,kind); F=Facets(); canyon(F,up,down,dry,t,top=max(0,bl-9) if bl else h if h>0 else -99,ring=ring)
    if bl: blocks(F,bl,off,glow=glow)
    elif h>0: dam(F,h,house=house and h>=HD-1,style=style,crest=crest)
    if tw: towers(F)
    if cof>0: coffer(F,cof)
    if extra: extra(F)
    paintf(x,cam,F,kind,cut)
    if cut is not None: cutplane(x,cam,cut,up,down,h if not bl else bl,joints=joints,house=house,heat=heat)
def dashes(x,pts,t,col='#dff3fa',w=3,a=.8,on=26,off=34,sp=130):
    """moving flow marks along a pixel path"""
    if a<=0 or len(pts)<2: return
    c=x.c; c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; x.col(col,a); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_ROUND); c.set_dash([on,off],-t*sp); c.stroke(); c.set_dash([]); c.set_line_cap(C.LINE_CAP_BUTT)
def part(pts,k):
    n=len(pts)-1; m=cl(k)*n; i=int(m); r=list(pts[:i+1]); 
    if i<n: a,b=pts[i],pts[i+1]; r.append((mix(a[0],b[0],m-i),mix(a[1],b[1],m-i)))
    return r
def pline(x,pts,col,w,a=1.,cap=True):
    if len(pts)<2 or a<=0: return
    c=x.c; c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; x.col(col,a); c.set_line_width(w); c.set_line_cap(C.LINE_CAP_ROUND if cap else C.LINE_CAP_BUTT); c.stroke(); c.set_line_cap(C.LINE_CAP_BUTT)
_LV=[(300,'#8a6a4e'),(221.4,'#6f543f'),(130,'#574135'),(62,'#453630')]
_PY=np.linspace(-1150,1150,60)
def _lvl(z,s): return np.interp(_PY,YS,np.array([edge_x(s,i,z) for i in range(len(YS))]))
_LW={z:(_lvl(z,0),_lvl(z,1)) for z,_ in _LV}; _LW['r']=(_lvl(45,0),_lvl(45,1)); _LW['l']=(_lvl(206,0),_lvl(206,1))
def plan(x,t,S=.98,cx=850,cy=500,tun=(0,0,0,0),div=0.,bar=0.,cof=0.,site=0.,damk=0.,lake=0.,flow=1.,tcol='cut',hl=None,wet=None,a=1.):
    """the canyon from above. The river runs from left to right. div: 0 river in its bed, 1 river in the tunnels"""
    X=lambda y:cx-y*S; Y=lambda v:cy-v*S; x.rect(0,0,W,H,'#9a7858',a); r=np.random.default_rng(6)
    for i in range(46): xx,yy=r.random()*W,r.random()*H; L=30+80*r.random(); x.line(xx,yy,xx+L,yy+L*.2*(r.random()-.5),'ink',2,.10*a)
    for z,col in _LV: l,q=_LW[z]; x.poly([(X(y),Y(v)) for y,v in zip(_PY,q)]+[(X(y),Y(v)) for y,v in zip(_PY[::-1],l[::-1])],col,a)
    l,q=_LW['r']
    def band(y0,y1,col,al,lv='r'):
        l,q=_LW[lv]; ys=np.r_[y0,_PY[(_PY>y0)&(_PY<y1)],y1]; A=np.interp(ys,_PY,q); B=np.interp(ys,_PY,l); x.poly([(X(y),Y(v)) for y,v in zip(ys,A)]+[(X(y),Y(v)) for y,v in zip(ys[::-1],B[::-1])],col,al)
    band(-1150,1150,'#8f7252',a); yb=470.; ye=-470.
    if div<1: band(-1150,1150,'#3f87a5',a*(1-div))
    if div>0: band(yb,1150,'#3f87a5',a*div); band(-1150,ye,'#3f87a5',a*div)
    if lake>0: band(-70 if damk else yb,1150,'#2f7fb4',a*lake,'l')
    if flow>0:
        for i,v in enumerate((-.62,-.2,.25,.66)):
            for y0,y1,al in ((-1150,yb,(1-div)),(yb+40,1150,1.),(-1150,ye-30,div)):
                if al<=0: continue
                ys=np.linspace(y1,y0,40); m=(np.interp(ys,_PY,l)+np.interp(ys,_PY,q))/2; hw=(np.interp(ys,_PY,q)-np.interp(ys,_PY,l))/2; dashes(x,[(X(y),Y(u+v*w)) for y,u,w in zip(ys,m,hw)],t+i*.31,'#d8edf4',3,.55*flow*al*a)
    for k in range(4):
        if tun[k]<=0: continue
        p=[(X(y),Y(v)) for v,y in TUN[k]]; p=part(p,tun[k]); al=a*(1 if hl is None or k in hl else .35); pline(x,p,'ink',21*S,.55*al); pline(x,p,tcol,15*S,al)
        if wet and wet[k]>0: pline(x,part(p,wet[k]),'#3f9fdc',11*S,al); dashes(x,part(p,wet[k]),t,'#e8f8ff',3.5,.9*al,sp=190)
    if bar>0: v0,v1=np.interp(yb,_PY,l)-6,np.interp(yb,_PY,q)+6; x.rect(X(yb)-9,mix(Y(v0),Y(v1),0)-abs(Y(v1)-Y(v0))*bar,18,abs(Y(v1)-Y(v0))*bar,'cut',a,stroke='txt',lw=2,sa=.6*a)
    if cof>0:
        for y,w in ((250,58),(-380,42)): 
            v0,v1=np.interp(y,_PY,l)-8,np.interp(y,_PY,q)+8; hh=(Y(v0)-Y(v1))*cof; x.rect(X(y)-w/2,Y(v0)-hh,w,hh,'#c9a673',a); x.rect(X(y)-7,Y(v0)-hh,14,hh,'#e9cf9f',a)
    vs=np.linspace(-129,129,40); D=[(X(float(yup(v,HD))),Y(v)) for v in vs]; E=[(X(float(ydn(v,max(0,float(zb(v)) if abs(v)>28 else 0)))),Y(v)) for v in vs[::-1]]; E1=[(X(float(ydn(v,HD))),Y(v)) for v in vs[::-1]]
    if site>0: c=x.c; c.set_dash([16,11],t*24); x.poly(D+E,'cut',.16*site*a,stroke='cut',w=4,sa=site*a); c.set_dash([])
    if damk>0: x.poly(D+E,mixc(CONC1,P['ink'],.12),damk*a,stroke='txt',w=2,sa=.6*damk*a); x.poly(D+E1,'cut',damk*a,stroke='txt',w=2,sa=.8*damk*a)
    return X,Y
def compass(x,a,X=1500,Y=820):
    x.arrow(X,Y,X+120,Y,'txt',6,a); x.text('Downstream',X-14,Y+11,30,'txt',a,'r','sb',sh=1)
def card(x,a,s,s2,X,Y,k,dimk=1.):
    a0=k*dimk; x.rect(X,Y-34,8,118*k,'cut',a0); x.text(a,X+30,Y-8,27,'mut',a0,'l','sb'); x.text(s,X+30,Y+46,54,'txt',a0,'l','b')
    if s2: x.text(s2,X+30,Y+84,28,'mut',a0,'l','m')
PAL=P
