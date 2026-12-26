"""Shanghai Tower: cut-open 3D model. Metres. Twisting glass skin, round inner towers, concrete core, nine zones."""
from eng import *
import eng, cv2, os
from parts import grid,panel,streaks
BUILD=os.environ.get('FILM_BUILD','.')
HT,ROOF,TW,FLH=632.,586.,120.,4.5
ZB=[0,43,106,172,240,312,383,458,536,586]            # zone limits
MECH=[(z-9.,z) for z in ZB[1:9]]                      # two-storey machine floors
DEEP,RAFT,PILE=33.,6.,55.                             # pit, slab, pile length
R0=60.5                                               # pit radius (121 m across)
LAY=[(0,5,'Fill','#9c8562'),(5,24,'Soft clay','#7d705c'),(24,48,'Clay and silt','#6a6053'),(48,78,'Silt and sand','#5a524a'),(78,175,'Denser sand','#4a4440')]
P['clay']=hx('#7d705c')

# ---------- shape ----------
NP=720
def _support(b=1/8.4):
    f=np.linspace(0,2*np.pi,2880,endpoint=False); h=1+b*np.cos(3*f); d=-3*b*np.sin(3*f); X=h*np.cos(f)-d*np.sin(f); Y=h*np.sin(f)+d*np.cos(f)
    a=np.unwrap(np.arctan2(Y,X)); r=np.hypot(X,Y); g=np.linspace(0,2*np.pi,NP,endpoint=False); return np.interp(g,a,r,period=2*np.pi)
RHO=dict(tri=_support(),round=np.ones(NP),sq=1/np.maximum(abs(np.cos(np.linspace(0,2*np.pi,NP,endpoint=False))),abs(np.sin(np.linspace(0,2*np.pi,NP,endpoint=False)))))
def scale(z,k=.72): return 41.*np.exp(-k*np.asarray(z,float)/HT)
def tw(z,T=TW): return np.radians(T)*np.asarray(z,float)/HT-math.radians(150)
def R(th,z,T=TW,k=.72,kind='tri'):
    """outer skin radius at world angle th and height z"""
    a=(np.asarray(th)-tw(z,T))/(2*np.pi)*NP; i=np.floor(a).astype(int); f=a-i; r=RHO[kind]; return scale(z,k)*(r[i%NP]*(1-f)+r[(i+1)%NP]*f)*(.93 if kind=='sq' else 1)
def zone(z): return max(0,min(8,int(np.searchsorted(ZB,z,'right'))-1))
RI=[float(scale(ZB[i+1])*RHO['tri'].min()-1.) for i in range(9)]; RI[8]=RI[7]-1.2
def ri(z): return RI[zone(z)]
def rc(z): return 15. if z<312 else 13. if z<458 else 10.5  # core half width
def ztop(th,z=HT): d=(np.asarray(th)-tw(z)-math.radians(40)); return HT-44*(1-np.cos(d))/2
def outline(z,n=96,T=TW,kind='tri',k=.72,notch=True):
    """plan polygon of the skin at height z"""
    th=np.linspace(0,2*np.pi,n,endpoint=False); r=R(th,z,T,k,kind); p=np.stack([r*np.cos(th),r*np.sin(th)],1)
    if notch and kind=='tri':
        a0=float(tw(z,T)); s=float(scale(z,k)); q=[]; w=.05
        for d,f in((-w,1),(0,.93),(w,1)): rr=float(R(a0+d,z,T,k,kind))*f; q.append((rr*math.cos(a0+d),rr*math.sin(a0+d)))
        dd=(th-a0+np.pi)%(2*np.pi)-np.pi; keep=abs(dd)>w; i=int(np.argmin(np.where(dd>w,dd,9))); p=np.roll(p,-i,0); keep=np.roll(keep,-i); p=np.concatenate([p[keep],np.array(q)])
    return p
def nearclip(cam,pts,d=8.):
    """polygon cut at the camera plane, then projected"""
    v=(np.asarray(pts,float)-cam.pos)@cam.R.T; o=[]
    for a,b in zip(v,np.roll(v,-1,0)):
        if a[2]>=d: o.append(a)
        if (a[2]>=d)!=(b[2]>=d): f=(d-a[2])/(b[2]-a[2]); o.append(a+(b-a)*f)
    if len(o)<3: return None
    o=np.array(o); k=cam.f/o[:,2]; return np.stack([cam.cx+o[:,0]*k,cam.cy-o[:,1]*k],1)

# ---------- tower ----------
def _lvls(z0,z1,extra=(),step=11.):
    n=max(1,int(math.ceil((z1-z0)/step))); s=set(np.round(np.linspace(z0,z1,n+1),3).tolist())|{round(float(e),3) for e in extra if z0<e<z1}; return sorted(s)
def _band(x,cam,th,r0,u0,r1,u1,bend,colf,a,inner=False):
    """one storey band: visible arc between two levels, shaded with a gradient. returns arc"""
    b0,b1=bend(float(np.mean(u0))),bend(float(np.mean(u1))); cs,sn=np.cos(th),np.sin(th)
    A=np.stack([r0*cs+b0[0],r0*sn+b0[1],np.broadcast_to(u0,th.shape)],1); B=np.stack([r1*cs+b1[0],r1*sn+b1[1],np.broadcast_to(u1,th.shape)],1)
    e=A[1:]-A[:-1]; nr=np.stack([e[:,1],-e[:,0]],1); ln=np.hypot(nr[:,0],nr[:,1])+1e-9; nr/=ln[:,None]; mid=(A[1:,:2]+A[:-1,:2])/2; vis=((cam.pos[:2]-mid)*nr).sum(1)>0
    if inner: vis=~vis
    return A,B,nr,vis
def _runs(vis,wrap):
    n=len(vis); out=[]; i=0
    if vis.all(): return [(0,n)]
    if wrap and vis[0] and vis[-1]:
        s=n
        while vis[s-1]: s-=1
        e=0
        while vis[e]: e+=1
        out.append((s,n+e)); i=e; n=s
    while i<n:
        if vis[i]:
            j=i
            while j<n and vis[j]: j+=1
            out.append((i,j)); i=j
        else: i+=1
    return out
NOB=lambda z:(0.,0.)
def tower(x,cam,top=HT,cut=None,style='glass',a=1.,T=TW,k=.72,kind='tri',bend=None,z0=0.,zoff=0.,lines=True,crown=True,notch=True,hl=None,skin=1.,nth=72,face=True,only=None):
    """cut: None, or (z from, z to) of the part whose front half is taken away; camera on the -y side"""
    import copy
    if zoff: cam=copy.copy(cam); cam.pos=cam.pos-np.array([0,0,zoff])
    bend=bend or NOB
    if cut is not None and not isinstance(cut,tuple): cut=(cut,9999.)
    top=min(top,HT); body=min(top,ROOF if crown and kind=='tri' else HT)
    parts=[]; br=sorted({z0,body}|({c for c in cut if z0<c<body} if cut else set()))
    for u,v in zip(br,br[1:]): parts.append((u,v,bool(cut and u>=cut[0]-1e-6 and v<=cut[1]+1e-6)))
    for u,v,ic in parts:
        th=np.linspace(0,np.pi,nth//2+1) if ic else np.linspace(0,2*np.pi,nth+1); _skin(x,cam,u,v,th,not ic,T,k,kind,bend,style,a*skin,lines,notch,hl)
        if ic and face: cutface(x,cam,u,v,T,k,bend,a)
        if not ic and v<HT-1 and cam.pos[2]>v and (v<body or not crown or body<ROOF-1): _cap(x,cam,v,T,k,kind,bend,a,style)
    if crown and kind=='tri' and top>ROOF: _crown(x,cam,top,T,k,bend,a*skin,bool(cut and cut[1]>ROOF and cut[0]<ROOF+20),style)
def _cap(x,cam,z,T,k,kind,bend,a,style):
    p=outline(z,60,T,kind,k); b=bend(z); q=cam.pj(np.column_stack([p+np.array(b),np.full(len(p),z)])); x.poly(q,mixc(wallcol(np.array([0,-1.]),z,'conc' if style=='conc' else 'glass'),hx('#f2dcc0'),.45),a)
def _skin(x,cam,u,v,th,wrap,T,k,kind,bend,style,a,lines,notch,hl):
    if a<=.003: return
    c=x.c; L=_lvls(u,v); px=cam.sc((0,0,(u+v)/2)); step=FLH
    while step*px<4.6: step*=2
    prev=None; polys=[]; vl={}
    if cam.pos[2]<u: L2=list(zip(L,L[1:]))
    else: L2=list(zip(L,L[1:]))
    for z0,z1 in L2:
        r0,r1=R(th,z0,T,k,kind),R(th,z1,T,k,kind); A,B,nr,vis=_band(x,cam,th,r0,z0,r1,z1,bend,None,a); n=len(vis)
        qa,qb=cam.pj(A),cam.pj(B)
        for i,j in _runs(vis,wrap):
            ix=[m%n if wrap else m for m in range(i,j)]+[(j-1)%n+1 if wrap else j]
            pa,pb=qa[ix],qb[ix]; xs=(pa[:,0]+pb[:,0])/2; xl,xr=float(xs.min()),float(xs.max())
            if xr-xl<.5: continue
            up=np.array([0,-1.]) if pb[0][1]<pa[0][1] else np.array([0,1.]); g=C.LinearGradient(xl,0,xr,0); m=j-i; st=max(1,m//12)
            for s in range(0,m,st):
                q=ix[s] ; f=((xs[s]+xs[s+1])/2-xl)/(xr-xl); w=wallcol(nr[q],z0*1.31,style); g.add_color_stop_rgba(float(cl(f)),w[0],w[1],w[2],a)
            c.set_source(g); c.move_to(*pa[0])
            for p in pa[1:]: c.line_to(*p)
            for p in (pb+(up*.8 if a>.98 else 0))[::-1]: c.line_to(*p)
            c.close_path(); c.fill()
        if lines and px*step>3:
            f=math.ceil(z0/step-1e-6)*step; x.col('ink',(.34 if style!='conc' else .5)*a); c.set_line_width(max(.7,min(2.2,step*px*.16)))
            while f<z1:
                g=(f-z0)/(z1-z0)
                for i,j in _runs(vis,wrap):
                    ix=[m%n if wrap else m for m in range(i,j)]+[(j-1)%n+1 if wrap else j]; pp=qa[ix]+(qb[ix]-qa[ix])*g; c.move_to(*pp[0])
                    for p in pp[1:]: c.line_to(*p)
                f+=step
            c.stroke()
    if lines and style!='blue' and kind=='tri': _mull(x,cam,u,v,T,k,kind,bend,a,wrap,px)
    for (m0,m1) in MECH:
        if m0<v and m1>u and kind=='tri' and style=='glass' and T==TW: _ribbon(x,cam,max(m0,u),min(m1,v),th,wrap,T,k,kind,bend,.42*a)
    if notch and kind=='tri': _notch(x,cam,u,v,T,k,bend,a,wrap,hl,style)
def _ribbon(x,cam,z0,z1,th,wrap,T,k,kind,bend,a,col='ink'):
    A,B,nr,vis=_band(x,cam,th,R(th,z0,T,k,kind),z0,R(th,z1,T,k,kind),z1,bend,None,a); n=len(vis); qa,qb=cam.pj(A),cam.pj(B)
    for i,j in _runs(vis,wrap):
        ix=[m%n if wrap else m for m in range(i,j)]+[(j-1)%n+1 if wrap else j]; x.poly(np.concatenate([qa[ix],qb[ix][::-1]]),col,a)
def _line(cam,ph,zs,T,k,kind,bend,front=True,f=1.,back=False):
    """points of a line that follows the twist at local angle ph; None where hidden"""
    th=ph+tw(zs,T); r=R(th,zs,T,k,kind)*f; X,Y=r*np.cos(th),r*np.sin(th); e=1e-2; r2=R(th+e,zs,T,k,kind)*f; X2,Y2=r2*np.cos(th+e),r2*np.sin(th+e); nx,ny=Y2-Y,-(X2-X); vis=(cam.pos[0]-X)*nx+(cam.pos[1]-Y)*ny>0
    if back: vis&=Y>=0
    b=np.array([bend(float(z)) for z in zs]); return cam.pj(np.stack([X+b[:,0],Y+b[:,1],zs],1)),vis
def _mull(x,cam,u,v,T,k,kind,bend,a,wrap,px):
    w=2*math.pi*32*px; n=int(min(120,max(12,w/9))); n=min(n,96); zs=np.array(_lvls(u,v,step=22.)); c=x.c; x.col('#eaf6f4',.17*a); c.set_line_width(max(.7,min(1.8,w/n*.12)))
    for i in range(n):
        q,vis=_line(cam,2*math.pi*(i+.5)/n,zs,T,k,kind,bend,back=not wrap)
        for j in range(len(zs)-1):
            if vis[j] and vis[j+1]: c.move_to(*q[j]); c.line_to(*q[j+1])
    c.stroke()
def _notch(x,cam,u,v,T,k,bend,a,wrap,hl,style):
    zs=np.array(_lvls(u,v,step=10.)); L,vl=_line(cam,-.055,zs,T,k,'tri',bend,back=not wrap); M,vm=_line(cam,.0,zs,T,k,'tri',bend,f=.95,back=not wrap); Rr,vr=_line(cam,.055,zs,T,k,'tri',bend,back=not wrap)
    h=hl or 0.
    for j in range(len(zs)-1):
        if vl[j] and vl[j+1]: x.poly([L[j],M[j],M[j+1],L[j+1]],'ink',.62*a)
        if vr[j] and vr[j+1]: x.poly([M[j],Rr[j],Rr[j+1],M[j+1]],'#cfeaec' if style!='conc' else 'ink',.5*a)
    if h>0:
        run=[]
        for j in range(len(zs)+1):
            if j<len(zs) and (vl[j] or vr[j]): run.append((L[j]+Rr[j])/2)
            else:
                if len(run)>1: c=x.c; c.move_to(*run[0]); [c.line_to(*p) for p in run[1:]]; x.col('steel',h*a); c.set_line_width(max(4,min(15,7*cam.sc((0,0,float(zs.mean())))))); c.stroke()
                run=[]
def _crown(x,cam,top,T,k,bend,a,half,style):
    th=np.linspace(0,np.pi,37) if half else np.linspace(0,2*np.pi,73); zt=np.minimum(ztop(th),top); u=np.full(len(th),ROOF); b0=np.array(bend(ROOF)); b1=np.array(bend(HT)); cs,sn=np.cos(th),np.sin(th); zm=np.maximum(zt,ROOF)
    r0,r1=R(th,ROOF,T,k),R(th,zm,T,k); A=np.stack([r0*cs+b0[0],r0*sn+b0[1],u],1); B=np.stack([r1*cs+b1[0],r1*sn+b1[1],zm],1); e=A[1:]-A[:-1]; nr=np.stack([e[:,1],-e[:,0]],1); nr/=np.hypot(nr[:,0],nr[:,1])[:,None]+1e-9; vis=((cam.pos[:2]-(A[1:,:2]+A[:-1,:2])/2)*nr).sum(1)>0; qa,qb=cam.pj(A),cam.pj(B)
    for i in np.where(~vis)[0]: x.poly([qa[i],qa[i+1],qb[i+1],qb[i]],mixc(hx('#17323f'),hx('#4c7f8c'),.5+.5*float(-nr[i]@SUN)),a)
    px=cam.sc((0,0,600))
    for i in np.where(~vis)[0]: x.line(*qa[i],*qb[i],'#cfeaec',max(.8,.35*px),.3*a)
    if half: 
        r=RI[8]*.8; q=lambda s0,z0,s1,z1:cam.pj(np.array([[s0,0,z0],[s1,0,z0],[s1,0,z1],[s0,0,z1]])); x.poly(q(-r,ROOF,r,ROOF+14),'inner',a,stroke='cut',w=max(1.2,.4*px))
        for i in (0,-1): x.line(*qa[i],*qb[i],'glass',max(2,1.1*px),a)
    for i in np.where(vis)[0]: x.poly([qa[i],qa[i+1],qb[i+1],qb[i]],wallcol(nr[i],800,style),a)
    c=x.c; x.col('ink',.34*a); c.set_line_width(max(.7,min(2,.5*px)))
    for z in np.arange(ROOF+4.5,HT,max(4.5,5/px)):
        for i in np.where(vis)[0]:
            if zt[i]>z and zt[i+1]>z: f=(z-ROOF)/(zm[i]-ROOF); g=(z-ROOF)/(zm[i+1]-ROOF); c.move_to(*(qa[i]+(qb[i]-qa[i])*f)); c.line_to(*(qa[i+1]+(qb[i+1]-qa[i+1])*g))
    c.stroke()
    for i in range(len(th)-1): x.line(*qb[i],*qb[i+1],'#e8f4f2',max(1.2,.5*px),.75*a)
def edge(z,T=TW,k=.72): return -float(R(np.pi,z,T,k)),float(R(0.,z,T,k))
def cutface(x,cam,u,v,T=TW,k=.72,bend=NOB,a=1.):
    """section through the axis: skin, garden gap, round floors, core, columns"""
    c=x.c; f=lambda xx,z:cam.p1(xx+bend(z)[0],0,z); zs=np.array(_lvls(u,v,step=8.)); px=cam.sc((0,0,(u+v)/2)); L=[f(edge(z,T,k)[0],z) for z in zs]; Rr=[f(edge(z,T,k)[1],z) for z in zs]
    x.poly(L+Rr[::-1],'#1d4350',a)
    step=FLH
    while step*px<4.6: step*=2
    # struts and rings in the garden gap
    x.col('glass',.30*a); c.set_line_width(max(.8,min(2.4,.12*px*step/FLH))); z=math.ceil(u/step)*step
    while z<v:
        e0,e1=edge(z,T,k); r=ri(z); c.move_to(*f(e0,z)); c.line_to(*f(-r,z)); c.move_to(*f(r,z)); c.line_to(*f(e1,z)); z+=step
    c.stroke()
    for i in range(9):
        z0,z1=max(u,ZB[i]),min(v,ZB[i+1])
        if z1<=z0: continue
        r=RI[i]; x.poly([f(-r,z0),f(r,z0),f(r,z1),f(-r,z1)],'inner',a)
        if i<8:
            m0,m1=max(z0,ZB[i+1]-9),z1
            if m1>m0: 
                ea,eb=edge(m0,T,k),edge(m1,T,k); x.poly([f(ea[0],m0),f(ea[1],m0),f(eb[1],m1),f(eb[0],m1)],'#6a4a2c',a)
                if px>1.1:
                    x.col('steel',.8*a); c.set_line_width(max(1,.5*px)); n=8
                    for s in(-1,1):
                        for h in range(4): p,q=mix(rc(m0),r,h/4),mix(rc(m0),r,(h+1)/4); c.move_to(*f(s*p,m0 if h%2 else m1)); c.line_to(*f(s*q,m1 if h%2 else m0))
                    c.stroke()
        x.col('cut',.8*a); c.set_line_width(max(.9,min(5,.34*px*(step/FLH)**.5))); z=math.ceil(z0/step)*step
        while z<z1: c.move_to(*f(-r,z)); c.line_to(*f(r,z)); z+=step
        c.stroke()
        for s in(-1,1):
            h=max(1.1,1.3/px); q=rc(z0+1); x.poly([f(s*q-h/2,z0),f(s*q+h/2,z0),f(s*q+h/2,z1),f(s*q-h/2,z1)],'cut',a)
            h=max(mix(3.6,2.2,z0/HT),1.6/px); q=r-h*.7; x.poly([f(s*q-h/2,z0),f(s*q+h/2,z0),f(s*q+h/2,z1),f(s*q-h/2,z1)],'cut',a)
        for q in(-5,5):
            if px>.8: x.line(*f(q,z0),*f(q,z1),'cut',max(1,.5*px),.8*a)
        x.poly([f(-r,z0),f(r,z0),f(r,z1),f(-r,z1)],None,stroke='cut',w=max(1.2,min(4,.45*px)),sa=a)
    for W_ in(L,Rr):
        c.move_to(*W_[0]); [c.line_to(*p) for p in W_[1:]]; x.col('glass',a); c.set_line_width(max(2,min(7,1.0*px))); c.stroke()
def inner(x,cam,top=ROOF,z0=0.,a=1.,style='conc',core=None,gap=0.,cap=True,hl=None):
    """round floors stacked in zones, with the core sticking out on top"""
    c=x.c
    for i in range(9):
        u,v=max(z0,ZB[i]),min(top,ZB[i+1])
        if v<=u: continue
        dz=gap*i; r=RI[i]; th=np.linspace(0,2*np.pi,49); n=48; A,B,nr,vis=_band(x,cam,th,np.full(49,r),u+dz,np.full(49,r),v+dz,NOB,None,a); qa,qb=cam.pj(A),cam.pj(B); g=0 if hl is None else hl(i)
        for s,e in _runs(vis,True):
            ix=[m%n for m in range(s,e)]+[(e-1)%n+1]; pa,pb=qa[ix],qb[ix]; xl,xr=float(min(pa[0][0],pa[-1][0])),float(max(pa[0][0],pa[-1][0])); G=C.LinearGradient(xl,0,xr,0); m=e-s
            for q in range(0,m,2): w=mixc(wallcol(nr[ix[q]],u,style),P['steel'],.6*g); f=((pa[q][0]+pa[q+1][0])/2-xl)/(xr-xl); G.add_color_stop_rgba(float(cl(f)),*w,a)
            c.set_source(G); c.move_to(*pa[0]); [c.line_to(*p) for p in pa[1:]]; [c.line_to(*p) for p in pb[::-1]]; c.close_path(); c.fill()
            px=cam.sc((0,0,u)); step=FLH
            while step*px<4.6: step*=2
            x.col('ink',.5*a); c.set_line_width(max(.7,min(2.4,step*px*.16))); z=math.ceil(u/step)*step
            while z<v:
                f=(z-u)/(v-u); pp=pa+(pb-pa)*f; c.move_to(*pp[0]); [c.line_to(*p) for p in pp[1:]]; z+=step
            c.stroke()
            if i<8 and v>ZB[i+1]-9:
                f=max(0,(ZB[i+1]-9-u)/(v-u)); x.poly(np.concatenate([pa+(pb-pa)*f,pb[::-1]]),'ink',.42*a)
        if cam.pos[2]>v+dz and cap: x.poly(qb[:-1],mixc(wallcol(np.array([0,-1.]),v,style),hx('#f2dcc0'),.45),a)
    if core and core>top:
        s=rc(top); prism(x,cam,np.array([[-s,-s],[s,-s],[s,s],[-s,s]],float),top+gap*8*(top>0),core+gap*8,cap='cut',a=a)
def crane(x,cam,z,ang,base=(0,0),h=30,jib=42,col='steel',a=1.):
    bx,by=base; A=lambda r,zz:cam.p1(bx+r*math.cos(ang),by+r*math.sin(ang),zz); s=cam.sc((bx,by,z)); w=max(1.6,1.2*s); T_,B,J,K,Hh=A(0,z+h),A(0,z),A(jib,z+h+jib*.55),A(-11,z+h+3),A(jib,z-6); x.line(*B,*T_,col,w,a); x.line(*K,*T_,col,w,a); x.line(*T_,*J,col,w,a); x.line(*J,*Hh,col,max(1,.3*s),a*.8)
def build(x,cam,glass,steel,core,cranes=True,t=0.,a=1.):
    """construction state: glass skin low down, round steel floors above, concrete core on top"""
    if glass>1: tower(x,cam,top=min(glass,HT),a=a,crown=glass>ROOF)
    if steel>glass and glass<ROOF: inner(x,cam,top=min(steel,ROOF),z0=max(0,glass),a=a,style='conc',core=core if core>steel else None)
    elif core>steel and glass<ROOF: prism(x,cam,np.array([[-15,-15],[15,-15],[15,15],[-15,15]],float),max(0,steel),core,cap='cut',a=a)
    if cranes:
        z=max(core,steel)
        for j in range(4): an=j*math.pi/2+.4; crane(x,cam,z-8,an+t*.12*(1 if j%2 else -1)+.6,(17*math.cos(an),17*math.sin(an)),a=a)

# ---------- city, river, ground ----------
_q=np.random.default_rng(21)
def riv(xx): return 1020+230*math.sin(xx/620+.6)
RW=190
CITY=[]
while len(CITY)<430:
    X,Y=float(_q.uniform(-3000,3000)),float(130+4300*_q.random()**1.25)
    if abs(Y-riv(X))<RW+45 or (abs(X)<125 and Y<190) or (Y<480 and -760<X<-230): continue
    far=1. if Y>riv(X) else 1.25; CITY.append((X,Y,float(_q.uniform(24,62)),float(_q.uniform(22,55)),float(16+150*far*_q.random()**2.3)))
CITY.sort(key=lambda b:-b[1])
_st=np.random.default_rng(4).random((200,3))
GND={'dusk':('#a8875f','#655a49'),'night':('#2c4556','#1c2d3a'),'day':('#b9a47e','#7f745f')}
JM,WF,OP=(-590.,230.),(-400.,360.),(-1050.,640.)
def _lm(x,cam,kind,which=(1,1,1),a=1.):
    dark=kind=='night'; ca=hx('#2d4a57') if not dark else hx('#0f2130'); cb=hx(SKY[kind][-1][1]); hz=lambda y:.22+.5*cl(y/3200)
    def boxz(X,Y,w0,w1,z0,z1,col,al):
        A=[(X-w0,Y-w0,z0),(X+w0,Y-w0,z0),(X+w1,Y-w1,z1),(X-w1,Y-w1,z1)]; s=-1 if cam.pos[0]<X-w0 else 1; B=[(X+s*w0,Y-w0,z0),(X+s*w0,Y+w0,z0),(X+s*w1,Y+w1,z1),(X+s*w1,Y-w1,z1)]
        if cam.pos[0]<X-w0 or cam.pos[0]>X+w0: x.poly(cam.pj(np.array(B)),mixc(col,(0,0,0),.28),al)
        x.poly(cam.pj(np.array(A)),col,al)
    if which[0]*a>0:
        X,Y=OP; al=a*which[0]; col=mixc(mixc(ca,hx('#a5574c'),.35),cb,hz(Y)); g=cam.sc((X,Y,200))
        for dx in(-9,9): x.line(*cam.p1(X+dx,Y,0),*cam.p1(X+dx,Y,265),col,max(1.5,7*g),al)
        x.line(*cam.p1(X,Y,265),*cam.p1(X,Y,350),col,max(1.2,6*g),al); x.line(*cam.p1(X,Y,340),*cam.p1(X,Y,468),col,max(1,2.4*g),al)
        for z,r in((93,25),(265,22),(345,8)): p=cam.p1(X,Y,z); x.circ(*p,r*g,mixc(col,hx('#e0a07a'),.25),al); x.circ(p[0]-r*g*.25,p[1]-r*g*.25,r*g*.6,mixc(col,hx('#ffd9b0'),.25),al*.6)
    if which[1]*a>0:
        X,Y=WF; al=a*which[1]; col=mixc(mixc(ca,hx('#4f7f92'),.5),cb,hz(Y)); q=lambda s,z:(X+s,Y-20,z)
        side=[(X+(1 if cam.pos[0]>X else -1)*w,Y+d,z) for w,d,z in((29,-20,0),(29,30,0),(26,16,492),(26,-6,492))]; x.poly(cam.pj(np.array(side)),mixc(col,(0,0,0),.28),al)
        c=x.c; o=cam.pj(np.array([q(-29,0),q(29,0),q(29,250),q(26,492),q(-26,492),q(-29,250)])); h=cam.pj(np.array([q(-14,424),q(-19,472),q(19,472),q(14,424)]))
        for g in(o,h): c.move_to(*g[0]); [c.line_to(*p) for p in g[1:]]; c.close_path()
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD); x.col(col,al); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING)
    if which[2]*a>0:
        X,Y=JM; al=a*which[2]; col=mixc(mixc(ca,hx('#8d7a5c'),.4),cb,hz(Y)); z=0.; hs=[90,72,58,48,38,30,20,14,8]; w=27.
        for i,h in enumerate(hs): boxz(X,Y,w,w+1.2,z,z+h,col,al); z+=h; w-=1.2+i*.55
        x.line(*cam.p1(X,Y,z),*cam.p1(X,Y,421),col,max(1.2,3*cam.sc((X,Y,400))),al)
def world(x,cam,kind='dusk',front=1.,city=True,piles=1.,water=0.,land=1.,haze=0.,pit=True):
    """sky, river, city, landmarks, ground. front: 1 = solid ground, 0 = ground cut open at the tower axis"""
    c=x.c; hor=horizon(cam); g=C.LinearGradient(0,min(hor-900,0) if hor>200 else hor-900,0,hor)
    for o,q in SKY[kind]: g.add_color_stop_rgb(o,*hx(q))
    c.set_source(g); c.paint()
    if kind=='night':
        for a,b,r in _st:
            if b*hor*.9<hor: x.circ(a*W,b*hor*.85,r*1.5+.4,'txt',.15+.5*r)
    G=GND[kind]; g=C.LinearGradient(0,hor,0,hor+620); g.add_color_stop_rgb(0,*hx(SKY[kind][-1][1])); g.add_color_stop_rgb(.05,*hx(G[0])); g.add_color_stop_rgb(1,*hx(G[1])); c.set_source(g); c.rectangle(0,hor,W,H-hor+50); c.fill()
    if city:
        xs=np.linspace(-3600,3600,49); rv=[(u,riv(u)-RW,0) for u in xs]+[(u,riv(u)+RW,0) for u in xs[::-1]]; q=nearclip(cam,rv)
        if q is not None: g=C.LinearGradient(0,hor,0,hor+260); rc0=mixc(hx('#6b8a94'),hx(SKY[kind][-1][1]),.45) if kind!='night' else hx('#1d3f55'); g.add_color_stop_rgb(0,*rc0); g.add_color_stop_rgb(1,*(hx('#4a6f7d') if kind!='night' else hx('#12293a'))); c.set_source(g); c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path(); c.fill()
        ca,cb=hx('#2d4a57') if kind!='night' else hx('#0f2130'),hx(SKY[kind][-1][1]); done=[0,0,0]
        for bx,by,w,d,h in CITY:
            for j,L_ in enumerate((OP,WF,JM)):
                if not done[j] and by<L_[1]: done[j]=1; _lm(x,cam,kind,tuple(float(i==j) for i in range(3)),land)
            if (bx-cam.pos[0])*cam.R[2][0]+(by-cam.pos[1])*cam.R[2][1]<60: continue
            v=cam.pj(np.array([[bx-w/2,by,0],[bx+w/2,by,0],[bx+w/2,by,h],[bx-w/2,by,h]]))
            if v[1][0]<-20 or v[0][0]>W+20 or v[2][1]>H: continue
            z=.35+.6*cl(by/3600); s=-1 if cam.pos[0]<bx-w/2 else 1; v2=cam.pj(np.array([[bx+s*w/2,by,0],[bx+s*w/2,by+d,0],[bx+s*w/2,by+d,h],[bx+s*w/2,by,h]])); x.poly(v2,mixc(mixc(ca,(0,0,0),.35),cb,z)); x.poly(v,mixc(ca,cb,z))
            if kind=='night' and by<2400:
                for k in range(int(bx*7)%5+2): f=((k*37+int(bx))%97)/97; q=((k*53+int(by))%89)/89; x.rect(*mixp(v,f*.8+.1,q*.8+.1),2.4,2.4,'steel',.6)
        for j in range(3):
            if not done[j]: _lm(x,cam,kind,tuple(float(i==j) for i in range(3)),land)
    if front>=1: return
    E0,E1=span(cam)
    for z0,z1,n,col in LAY:
        if z1>170: z1=2500
        x.poly(cam.pj(np.array([[E0,0,-z0],[E1,0,-z0],[E1,0,-z1],[E0,0,-z1]])),col)
    if water>0: x.poly(cam.pj(np.array([[E0,0,-2],[E1,0,-2],[E1,0,-2500],[E0,0,-2500]])),'water',.2*water); x.line(*cam.p1(E0,0,-2),*cam.p1(E1,0,-2),'water',3,water)
    x.line(*cam.p1(E0,0,0),*cam.p1(E1,0,0),'#f3d9a8',3)
    if pit: found(x,cam,piles)
    if front>0:
        g=C.LinearGradient(0,hor,0,hor+620); g.add_color_stop_rgba(0,*hx(G[0]),front); g.add_color_stop_rgba(1,*hx(G[1]),front); c.set_source(g); a=cam.p1(E0,0,0); b=cam.p1(E1,0,0); c.move_to(*a); c.line_to(*b); c.line_to(b[0],H*4); c.line_to(a[0],H*4); c.close_path(); c.fill()
PX=np.linspace(-58,58,28)
def found(x,cam,k=1.,raft=1.,base=1.,wall=1.,a=1.):
    """basement, slab, ring wall and piles in section"""
    q=lambda a0,b,c0,d:cam.pj(np.array([[a0,0,b],[c0,0,b],[c0,0,d],[a0,0,d]])); px=cam.sc((0,0,-40)); D=DEEP
    if k>0:
        for xx in PX: h=max(1.3,1.6/px); x.poly(q(xx-h/2,-D,xx+h/2,-D-PILE*k),'cut',a)
    if wall>0:
        for s in(-1,1): h=max(1.6,2/px); x.poly(q(s*(R0+h/2)-h/2,0,s*(R0+h/2)+h/2,-46*wall),'#c9d3d6',a)
    if base>0:
        x.poly(q(-R0,0,R0,-(D-RAFT)*base),'inner',a)
        if base>=1:
            for i in range(1,5): x.poly(q(-R0,-i*5.4+.4,R0,-i*5.4-.4),'cut',a)
            x.poly(q(-R0,.4,R0,-.6),'cut',a)
            for xx in(-45,-30,-15,15,30,45): h=max(1.2,1.6/px); x.poly(q(xx-h/2,0,xx+h/2,-(D-RAFT)),'cut',a)
    if raft>0: x.poly(q(-R0,-D,R0,-D+RAFT*raft),'cut',a); x.poly(q(-R0,-D,R0,-D+RAFT*raft),None,stroke='txt',w=1.6,sa=.45*a)

# ---------- gauge ----------
_gz=np.linspace(0,HT,44); _gl=[edge(z) for z in _gz]
def gauge(x,h,a=1.,txt=None):
    X,Y0,Y1=1822,872,150; lo=-95; y=lambda z:Y0-(z-lo)/(HT-lo+16)*(Y0-Y1); s=.62
    pts=[(X+l*s,y(z)) for z,(l,r) in zip(_gz,_gl)]+[(X+r*s,y(z)) for z,(l,r) in zip(_gz[::-1],_gl[::-1])]; pts[len(_gz)-1]=(pts[len(_gz)-1][0],y(HT-30)); x.poly(pts,'mut',.38*a)
    x.line(X-46,y(0),X+46,y(0),'mut',2,.6*a); x.rect(X-R0*s*.8,y(0),R0*2*s*.8,y(-DEEP)-y(0),'mut',.38*a)
    for i in range(10): xx=X-R0*s*.8+2+i*(R0*2*s*.8-4)/9; x.line(xx,y(-DEEP),xx,y(-88),'mut',1.6,.38*a)
    if isinstance(h,tuple):
        yy=y((h[0]+h[1])/2); st=txt; c=x.c; c.move_to(X+36,y(h[1])); c.line_to(X+48,y(h[1])); c.line_to(X+48,y(h[0])); c.line_to(X+36,y(h[0])); x.col('cut',a); c.set_line_width(4); c.stroke(); ax=X+50
    else: yy=y(h); st=txt or unit(h); ax=X+42
    x.poly([(ax,yy),(ax+16,yy-10),(ax+16,yy+10)],'cut',a); x.line(X-40,yy,ax,yy,'cut',3,a); x.text(st,X-48,yy+9,28,'txt',a,'r',sh=1)

# ---------- plan drawing ----------
def planform(x,cx,cy,S,z,T=TW,outer=1.,floor=1.,core=1.,cols=1.,gard=0.,lifts=1.,a=1.,corecol='cut',dimf=1.,rot=0.,refz=None):
    """plan of one level at pixel scale S. The skin turns with z, the rest stays"""
    xf=lambda p:np.stack([cx+p[:,0]*S,cy-p[:,1]*S],1); o=outline(z,96,T); r=ri(z) if refz is None else refz
    if outer>0: x.poly(xf(o),'#1d4350',a*outer)
    if gard>0:
        rn=np.random.default_rng(5)
        for j in range(3):
            a0=float(tw(z,T))+j*2*math.pi/3
            for i in range(9):
                d=(i-4)*.115; Rm=float(R(a0+d,z,T)); rr=mix(r+1.2,Rm-1.8,.25+.5*rn.random()); s0=rn.random()*.5+1.1
                if Rm-r>3.4: x.circ(cx+rr*math.cos(a0+d)*S,cy-rr*math.sin(a0+d)*S,s0*S*gard,mixc(P['good'],hx('#3f8f63'),rn.random()),a*gard)
    if floor>0:
        x.circ(cx,cy,r*S,'#22394a',a*floor,stroke='txt',w=5)
        for i in range(24): q=i*math.pi/12; x.line(cx+17*S*math.cos(q),cy+17*S*math.sin(q),cx+(r-1)*S*math.cos(q),cy+(r-1)*S*math.sin(q),'mut',1.5,.25*a*floor)
    if outer>0: x.poly(xf(o),None,stroke='glass',w=7,sa=a*outer)
    if cols>0:
        for i in range(4):
            q=i*math.pi/2
            for s in(-1,1): u,v=(r-3.2),s*8.5; px,py=u*math.cos(q)-v*math.sin(q),u*math.sin(q)+v*math.cos(q); w,h=(3.2,5) if i%2==0 else (5,3.2); x.rect(cx+(px-w/2)*S,cy-(py+h/2)*S,w*S,h*S,'cut',a*cols,stroke='ink',lw=1.5)
            q+=math.pi/4; px,py=(r-3)*math.cos(q),(r-3)*math.sin(q); x.c.save(); x.c.translate(cx+px*S,cy-py*S); x.c.rotate(-q); x.rect(-1.3*S,-1.7*S,2.6*S,3.4*S,'cut',.75*a*cols,stroke='ink',lw=1.5); x.c.restore()
    if core>0:
        s=float(np.interp(z,[0,300,322,448,468,640],[15,15,13,13,10.5,10.5])); g=s/15; x.rect(cx-s*S,cy-s*S,2*s*S,2*s*S,'inner',a*core); x.c.save(); w=1.2
        for u in(-s,-5.4*g,4.2*g,s-w): x.rect(cx+u*S,cy-s*S,w*S,2*s*S,corecol,a*core); x.rect(cx-s*S,cy+u*S,2*s*S,w*S,corecol,a*core)
        x.rect(cx-s*S,cy-s*S,2*s*S,2*s*S,None,stroke='txt',lw=2,sa=.5*a*core); x.c.restore()
        if lifts>0:
            for i in range(3):
                for j in range(3):
                    if i==1 and j==1: continue
                    for m in(-1,1): x.rect(cx+((i-1)*9.7+m*2)*S*g-1.4*S*g,cy+((j-1)*9.7)*S*g-1.8*S*g,2.8*S*g,3.6*S*g,'#3a5766',a*lifts,stroke='mut',lw=1.2)

# ---------- wind simulation ----------
_sim={}
def simframe(n,i,big):
    if n not in _sim:
        NX,NY,cx,px,ang,nf=np.load(f'{BUILD}/sim/{n}.npy'); NX,NY,nf=int(NX),int(NY),int(nf); lut=np.zeros((256,1,3),np.uint8); bg=np.array(hx('#122836'))[::-1]; A=np.array(hx('#8fe3ee'))[::-1]; B=np.array(hx('#ffcf5c'))[::-1]
        for q in range(256): d=(q-127.5)/127.5; k=min(1,abs(d)*1.5)**.8; lut[q,0]=np.uint8(255*(bg*(1-k)+(A if d>0 else B)*k))
        _sim[n]=(np.memmap(f'{BUILD}/sim/{n}.raw',np.uint8,'r',shape=(nf,NY,NX)),lut,nf,np.loadtxt(f'{BUILD}/sim/{n}.l'))
    M,lut,nf,l=_sim[n]; i=int(i)%nf; g=np.array(M[i]); g[:3]=127; g[-3:]=127; g[:,:3]=127; g[:,-4:]=g[:,-5:-4]; g=cv2.GaussianBlur(g,(3,3),0); g=cv2.resize(g,big,interpolation=cv2.INTER_CUBIC); b=cv2.LUT(cv2.merge([g,g,g]),lut); b=cv2.cvtColor(b,cv2.COLOR_BGR2BGRA)
    return C.ImageSurface.create_for_data(bytearray(b.tobytes()),C.FORMAT_RGB24,big[0],big[1])
def simpaint(x,n,i,X,Y,w,h,a=1.): paint(x,simframe(n,i,(w,h)),X,Y,a); x.rect(X,Y,w,h,None,stroke='mut',lw=2,sa=.5*a)
def lift(n,i): simframe(n,0,(8,8)); l=_sim[n][3]; m=l-l.mean(); return float(m[int(i)%len(m)]/(abs(m).max()+1e-9))

# ---------- small drawing helpers ----------
def grp(x,a,f):
    if a<=.003: return
    if a>=.999: f(); return
    x.c.push_group(); f(); x.c.pop_group_to_source(); x.c.paint_with_alpha(a)
def big(x,t,X,Y,z,col='txt',a=1.,al='l'): x.text(t,X,Y,z,col,a,al,'an',sh=1)
def cross(x,X,Y,r,k,a=1.):
    if k<=0: return
    q=cl(k*2); x.line(X-r,Y-r,mix(X-r,X+r,q),mix(Y-r,Y+r,q),'cut',16,a); q=cl(k*2-1)
    if q>0: x.line(X-r,Y+r,mix(X-r,X+r,q),mix(Y+r,Y-r,q),'cut',16,a)
def tick(x,X,Y,r,k,a=1.):
    if k<=0: return
    c=x.c; c.move_to(X-r,Y); q=cl(k*2); c.line_to(mix(X-r,X-r*.25,q),mix(Y,Y+r*.7,q))
    if k>.5: q=k*2-1; c.line_to(mix(X-r*.25,X+r,q),mix(Y+r*.7,Y-r*.75,q))
    x.col('good',a); c.set_line_width(r*.34); c.stroke()
def tree(x,X,Y,h,k=1.,a=1.): x.rect(X-h*.05,Y-h*.5*k,h*.1,h*.5*k,'#5c4630',a); x.circ(X,Y-h*.68*k,h*.3*k,'good',a); x.circ(X-h*.17,Y-h*.52*k,h*.2*k,mixc(P['good'],hx('#3f8f63'),.5),a)
def moon(x,X=1500,Y=170,r=46,a=1.): x.circ(X,Y,r,'#f4ecd8',.95*a); x.circ(X+18,Y-10,r*.86,'#0a1624',a)
def mixer(x,X,Y,s,t=0.,a=1.):
    x.rect(X,Y-20*s,92*s,8*s,'#c9d3d6',a); x.rect(X+70*s,Y-46*s,24*s,30*s,'steel',a,r=4*s); x.rect(X+80*s,Y-41*s,11*s,12*s,'ink',.55*a); x.poly([(X+2*s,Y-30*s),(X+14*s,Y-56*s),(X+48*s,Y-58*s),(X+66*s,Y-40*s),(X+62*s,Y-22*s),(X+10*s,Y-20*s)],'cut',a)
    for i in range(3): u=((t*.6+i/3)%1); x.line(X+(12+u*40)*s,Y-(54-u*6)*s,X+(18+u*40)*s,Y-(24)*s,'ink',3*s,.25*a)
    for w in(14,32,80): x.circ(X+w*s,Y-9*s,9*s,'ink',a,stroke='mut',w=2)
def wiggle(x,pts,col,w,a=1.,close=False):
    c=x.c; c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; 
    if close: c.close_path()
    x.col(col,a); c.set_line_width(w); c.stroke()

def part(x,t,s,e,f):
    """one drawing of a scene: fades in at s, stays under the next one until that has faded in"""
    a=1. if s<=0 else sg(t,s-.1,.4)
    if a>0 and t<e+.35: grp(x,a,f)
def flat(x,g=.07,col='#142634'): x.rect(0,0,W,H,col); grid(x,g) if g else None
def damper(x,cam,ang=0.,a=1.,z1=580.,L=15.):
    """the weight on its cables, in the section plane"""
    X=L*math.sin(ang); z=z1-L*math.cos(ang); f=lambda u,v:cam.p1(u,0,v); px=cam.sc((0,0,570))
    for s in(-3.6,-1.5,1.5,3.6): x.line(*f(s,z1),*f(s+X,z),'txt',max(1.2,.35*px),a)
    x.poly([f(X-5,z),f(X+5,z),f(X+5,z-5.5),f(X-5,z-5.5)],'steel',a,stroke='ink',w=max(1,.2*px))
