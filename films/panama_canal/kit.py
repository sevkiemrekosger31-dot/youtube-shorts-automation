"""Small drawings shared by the scenes: map, long profile, flat section of the cut, trains, shovels, insects."""
from eng2 import *
from parts import grid,panel,streaks
def fr(q,i,k): return q[i][0]+(q[i][1]-q[i][0])*k
def big(x,s,X,Y,z,col='txt',a=1.,al='l'): return x.text(s,X,Y,z,col,a,al,'an',sh=1)
def flat(x): paint(x,sky('flat')); grid(x)
def page(x,a,f,bg='flat'):
    """group with its own background, so one drawing dissolves into the next"""
    def g():
        if bg=='flat': flat(x)
        elif bg: paint(x,sky(bg))
        f()
    grp(x,a,g)
def on(t,q,i,j=None,last=False,f=.4):
    """visible from line i to line j (not included)"""
    a=sg(t,q[i][0]-.12,f) if i>0 else 1.
    return a*(1. if j is None or t<q[j][0]+.32 else 0.)
def card(x,X,Y,l,n,s2=None,k=1.,z=56):
    if k<=0: return
    x.rect(X,Y-34-(z-56)*.75,8,((118 if s2 else 84)+(z-56)*.75)*k,'cut',k); x.text(l,X+30,Y-8-(z-56)*.75,28,'steel',k,'l','sb',sh=1); x.text(n,X+30,Y+46,z,'txt',k,'l','b',sh=1)
    if s2: x.text(s2,X+30,Y+86,30,'mut',k,'l','m',sh=1)
def smooth(p,n=140): p=np.array(p,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; f=PchipInterpolator(d,p); return [tuple(v) for v in f(np.linspace(0,d[-1],n))]
def path(x,P_,k,col,w,a=1.,dash=None,off=0.):
    n=max(2,int(len(P_)*cl(k)))
    if k<=0: return P_[0]
    c=x.c; c.move_to(*P_[0]); [c.line_to(*p) for p in P_[1:n]]; x.col(col,a); c.set_line_width(w)
    if dash: c.set_dash(dash,off)
    c.stroke(); c.set_dash([]); return P_[n-1]
def wat(x,X,Y,w,h,t=0.,a=1.,amp=3.,c0='#3f97d6',c1='#1b5b94',line=True):
    if h<=0 or w<=0: return
    c=x.c; g=C.LinearGradient(0,Y,0,Y+max(h,1)); g.add_color_stop_rgba(0,*hx(c0),a); g.add_color_stop_rgba(1,*hx(c1),a); xs=np.linspace(X,X+w,max(3,int(w/16))); ys=Y+amp*np.sin(xs*.028+t*2.3)
    c.move_to(X,Y+h); [c.line_to(u,v) for u,v in zip(xs,ys)]; c.line_to(X+w,Y+h); c.close_path(); c.set_source(g); c.fill()
    if line: x.poly(list(zip(xs,ys)),None,stroke='#cfe8ff',w=3,close=False,sa=a)
def dirt(x,X,Y,w,h,col='soil',a=1.,seed=3,n=90):
    x.rect(X,Y,w,h,col,a); r=np.random.default_rng(seed)
    for i in range(n): u,v=X+r.random()*w,Y+6+r.random()*max(1,h-8); x.line(u,v,min(X+w,u+10+34*r.random()),v,'ink',1.7,.20*a)
def men(x,n,X,Y,dx,dy,cols,h,k=1.,col='txt',a=1.,helmet=False,lit=None):
    m=int(round(n*cl(k)))
    for i in range(m): human(x,X+(i%cols)*dx,Y+(i//cols)*dy,h,col if lit is None or lit(i) else '#42545e',a,helmet)

# ---------- map ----------
ATL=smooth([(-40,392),(180,352),(380,338),(560,286),(640,262),(740,246),(900,196),(1130,168),(1400,104),(1700,72),(1980,40)]); PAC=smooth([(-40,1010),(200,930),(420,905),(640,960),(840,900),(1010,800),(1130,742),(1240,680),(1400,650),(1560,560),(1720,520),(1980,560)])
ROUTE=smooth([(648,232),(660,300),(700,372),(790,440),(880,470),(960,540),(1050,650),(1120,742),(1160,800)],160)
CHAG=smooth([(1560,250),(1420,300),(1300,290),(1190,360),(1080,380),(985,440),(930,500),(860,470),(780,450),(700,400),(640,350),(560,330),(520,292)],160)
def isth(x,t,a=1.,riv=0.,route=0.,zone=0.,lake=0.,names=1.,flood=0.):
    x.rect(0,0,W,H,'#1c5a74',a); r=np.random.default_rng(3)
    for i in range(80): u,v=r.random()*W,r.random()*H; x.line(u+6*math.sin(t+i),v,u+30+6*math.sin(t+i),v,'txt',1.6,.10*a)
    land=ATL+PAC[::-1]; x.poly(land,'#6e7a4f',a,stroke='#e9d3a4',w=3)
    for i in range(170):
        u,v=r.random()*W,r.random()*H; s=8+16*r.random()
        if Polygon(land).buffer(-24).contains(__import__('shapely').geometry.Point(u,v)): x.poly([(u-s,v+s*.4),(u-s*.1,v-s*.55),(u+s,v+s*.4)],'#566343',.8*a); x.poly([(u-s*.1,v-s*.55),(u+s,v+s*.4),(u+s*.1,v+s*.4)],'#48543a',.8*a)
    if zone>0: Z_=[(p[0]+70,p[1]-46) for p in ROUTE[12:-14]]; Q=[(p[0]-70,p[1]+46) for p in ROUTE[12:-14]]; x.poly(Z_+Q[::-1],'steel',.34*zone*a,stroke='steel',w=3,sa=zone*a)
    if lake>0: x.poly([(660,320),(700,300),(760,330),(800,300),(850,350),(930,340),(960,400),(1000,430),(960,470),(980,520),(930,530),(880,500),(850,540),(800,520),(760,560),(720,500),(660,500),(640,440),(600,420),(620,370)],'#3a8fc4',lake*a,stroke='#cfe8ff',w=2)
    if riv>0: path(x,CHAG,riv,'#58b0ff',9+9*flood,a)
    if route>0: path(x,ROUTE[10:-12],route,'cut',11,a)
    if names>0: x.text('ATLANTIC',250,235,46,'#bfe0ff',names*a,'c','an',sh=.6); x.text('PACIFIC',1500,800,46,'#bfe0ff',names*a,'c','an',sh=.6)

# ---------- long profile ----------
class Prof:
    """the canal from the side: miles m to pixels, feet f to pixels"""
    def __init__(s,m0=0.,m1=50.,X0=0.,X1=W,Y0=640.,vz=1.05): s.m0,s.m1,s.X0,s.X1,s.Y0,s.vz=m0,m1,X0,X1,Y0,vz
    def X(s,m): return s.X0+(m-s.m0)/(s.m1-s.m0)*(s.X1-s.X0)
    def Y(s,f): return s.Y0-f*s.vz
def longprof(x,t,p,dig=1.,fill=1.,a=1.,ghost=0.,sealevel=0.,steps=1.,trees=0.,lk=85.,dam=1.,ditch=0.,sky_=True,seaf=1.,glv=None,pmlv=None,mflv=None):
    """dig: 0 to 1 the cut; fill: the lake; ditch: a trench at sea level all the way"""
    c=x.c; ms=np.linspace(p.m0-1,p.m1+1,520); hz=p.X(1)-p.X(0)
    g=np.array([max(float(v),0) if 5.2<m<44.8 else mix(-46,float(v),0) if m<4.2 or m>46.4 else mix(-46,8,cl((m-4.2)) if m<20 else cl(46.4-m)/1.6) for m,v in zip(ms,hills_(ms))]); h=g.copy()
    flo_=np.array([canalfloor(m) if m<GL[0] else -42+(80*min(1,(1+math.floor((m-GL[0])/(GL[1]-GL[0])*3))/3)) if m<GL[1] else 38 if m<PM else -2 if m<MF[0] else -24 if m<(MF[0]+MF[1])/2 else -45 for m in ms])
    if dig>0: h=np.where(ms>9,np.minimum(h,mixv(np.maximum(h,flo_),np.minimum(h,flo_),dig)),h)
    if steps>0: h=np.where(((ms>=GL[0]-.6)&(ms<9)),mixv(h,flo_,steps),h); h=np.where(ms<GL[0],np.minimum(h,mixv(h,np.full(len(h),-42.),steps)),h); h=np.where(ms>PM,mixv(h,np.minimum(flo_,h),steps),h)
    if ditch>0: h=np.minimum(h,np.where((ms-4)/42<ditch,-44.,h))
    B=[(p.X(ms[-1]),H+40),(p.X(ms[0]),H+40)]
    if ghost>0: x.poly([(p.X(m),p.Y(v)) for m,v in zip(ms,g)]+B,'#4a6b6f',.45*ghost*a)
    # water behind the land
    if seaf>0:
        for m0,m1 in((p.m0-1,GL[0] if steps>.5 else 5.2),(MF[1] if steps>.5 else 45.2,p.m1+1)):
            X0,X1=max(-20,p.X(m0)),min(W+20,p.X(m1))
            if X1>X0: wat(x,X0,p.Y(0),X1-X0,120*p.vz,t,a*seaf)
    if ditch>0: X0,X1=max(-20,p.X(4)),min(W+20,p.X(4+42*ditch)); wat(x,X0,p.Y(0),X1-X0,80*p.vz,t,a)
    if fill>0:
        L=mix(0,lk,fill); X0,X1=max(-20,p.X(GL[1]-.1)),min(W+20,p.X(PM))
        if X1>X0: wat(x,X0,p.Y(L),X1-X0,max(2,(L+20)*p.vz),t,a)
        if steps>.5:
            for i in range(3):
                m0=GL[0]+i*(GL[1]-GL[0])/3; m1=m0+(GL[1]-GL[0])/3; wat(x,p.X(m0),p.Y(glv[i] if glv else lk*fill*(i+1)/3),p.X(m1)-p.X(m0),60*p.vz,t,a,1.5)
            wat(x,p.X(PM),p.Y((85 if pmlv is None else pmlv)*fill),p.X(PM+.8)-p.X(PM),90*p.vz,t,a,1.5); wat(x,p.X(PM+.8),p.Y(54*fill),p.X(MF[0])-p.X(PM+.8),60*p.vz,t,a,1.5); ml=mflv or (54,27); m=(MF[0]+MF[1])/2; wat(x,p.X(MF[0]),p.Y(ml[0]*fill),p.X(m)-p.X(MF[0]),70*p.vz,t,a,1.5); wat(x,p.X(m),p.Y(ml[1]*fill),p.X(MF[1])-p.X(m),70*p.vz,t,a,1.5)
    T=[(p.X(m),p.Y(v)) for m,v in zip(ms,h)]; x.poly(T+B,'soil',a); G=[(X,max(Y+36*p.vz,p.Y(-60))) for X,Y in T]; x.poly(G+B,'#6b4f3c',a); x.poly([(X,Y+110*p.vz) for X,Y in G]+B,'deep',a); x.poly(T,None,stroke='#f3d9a8',w=3,close=False,sa=a)
    if steps>.5:       # lock gates and walls
        for m in [GL[0]+i*(GL[1]-GL[0])/3 for i in range(4)]+[PM,PM+.8,MF[0],(MF[0]+MF[1])/2,MF[1]]:
            up=85 if PM-.1<m<PM+.9 or m>=GL[1]-.01 and m<20 else 54 if abs(m-MF[0])<.01 else 27 if m>42 and m<MF[1]-.01 or m<=GL[0]+.01 or m>=MF[1]-.01 else 57; f0=float(np.interp(m,ms,h)); w=max(3,.05*hz); x.rect(p.X(m)-w/2,p.Y(up+9),w,max(3,(up+9-f0)*p.vz),'steel',a*steps)
    if trees>0:
        r=np.random.default_rng(5)
        for i in range(60):
            m=r.uniform(9.5,30); X=p.X(m)
            if -20<X<W+20: Y=p.Y(float(np.interp(m,ms,h))); hh=r.uniform(24,44)*p.vz; x.line(X,Y,X,Y-hh,'#3a2f2a',max(1.6,.06*hz),trees*a); [x.line(X,Y-hh*f,X+s_*hh*.28,Y-hh*(f+.22),'#3a2f2a',max(1.2,.04*hz),trees*a) for f,s_ in((.45,1),(.6,-1),(.75,1))]
    return ms,h
def shipm(x,p,m,f,L=1.3,a=1.,old=True):
    """little steamer on the profile; L in miles"""
    s=(p.X(1)-p.X(0))*L; ship2(x,p.X(m),p.Y(f),s,a,old)
def ship2(x,X,Y,L,a=1.,old=True,flip=False,col='#24404f'):
    """ship from the side, L px long, Y the water line"""
    d=-1 if flip else 1; q=lambda u,v:(X+d*u*L,Y-v*L); x.poly([q(-.5,.055),q(-.47,-.035),q(.44,-.035),q(.5,.075),q(.40,.055)],'#8f3a2a',a); x.poly([q(-.5,.055),q(-.485,0),q(.47,0),q(.5,.075),q(.40,.055)],col,a)
    if old:
        x.poly([q(-.26,.055),q(.22,.055),q(.22,.085),q(-.26,.085)],'#e9dcc6',a); x.poly([q(-.20,.085),q(.17,.085),q(.17,.108),q(-.20,.108)],'#e9dcc6',a)
        for u in(-.07,.05): x.poly([q(u-.018,.108),q(u+.018,.108),q(u+.013,.195),q(u-.023,.195)],'#d98a3a',a)
        for u in(-.36,.32): x.line(*q(u,.055),*q(u-.01,.24),'#c9a36c',max(1.2,L*.007),a)
        if L>90:
            for i in range(9): x.circ(*q(-.23+i*.053,.069),max(1,L*.0055),'#23343d',a)
    else:
        x.poly([q(-.46,.055),q(-.38,.055),q(-.38,.17),q(-.46,.17)],'#e9dcc6',a)
        for i in range(9):
            for j in range(3 if i%4 else 2): x.poly([q(-.33+i*.077,.056+j*.026),q(-.33+i*.077+.071,.056+j*.026),q(-.33+i*.077+.071,.056+(j+1)*.026),q(-.33+i*.077,.056+(j+1)*.026)],BOXC[(i*3+j*2)%7],a,stroke='ink',w=max(.6,L*.0015))

# ---------- flat section of the cut ----------
class Sec:
    """cross-section: X center, Y of sea level, S pixels per meter"""
    def __init__(s,X=880.,Y=760.,S=2.6): s.X0,s.Y0,s.S=X,Y,S
    def X(s,m): return s.X0+m*s.S
    def Y(s,z): return s.Y0-z*s.S
def sect(x,s,hw,floor=BOT,ter=0.,slip=0.,side=1,lvl=None,t=0.,a=1.,cap=1.,ghost=0.,heave=0.,skyk='dusk',rough=0.,zfun=None,wet=0.):
    c=x.c; lo,hi=(-40-s.X0)/s.S,(W+40-s.X0)/s.S; xs=np.linspace(lo,hi,460); z=prof(xs,hw,floor,ter,slip,side) if zfun is None else zfun(xs)
    if heave>0: z=np.where(np.abs(xs)<HB,z+heave*np.exp(-(xs/26.)**2),z)
    g0=ground0(xs,0.); f=lambda zz:[(s.X(u),s.Y(v)) for u,v in zip(xs,zz)]; bt=[(W+60,H+60),(-60,H+60)]
    if ghost>0: x.poly(f(g0)+f(z)[::-1],'#3d5a62',.5*ghost*a); path(x,f(g0),1,'mut',3,.7*ghost*a,[12,10])
    if lvl is not None:
        w=np.where(z<lvl)[0]
        if len(w): 
            m=np.abs(xs)<230; k=np.where((z<lvl)&m)[0]
            if len(k): X0,X1=s.X(xs[k[0]]),s.X(xs[k[-1]]); wat(x,X0-6,s.Y(lvl),X1-X0+12,(lvl-floor+6)*s.S,t,a)
    x.poly(f(z)+bt,'clay',a); cz=np.minimum(z,-14+0*z); x.poly(f(cz)+bt,'deep',a)
    r=np.random.default_rng(6)
    for i in range(240):
        X=r.uniform(lo,hi); zz=r.uniform(-12,88); top=float(np.interp(X,xs,z)); c0=float(capz(X))
        if zz<min(top,c0 if cap>0 else 999)-2: x.line(s.X(X),s.Y(zz),s.X(X)+(6+18*r.random())*s.S,s.Y(zz),'clay2',2.4,.8*a)
    if cap>0:
        b_=np.minimum(z,capz(xs)); x.poly(f(z)+f(b_)[::-1],'rock',a*cap)
        for i in range(260):
            X=r.uniform(lo,hi); g=float(ground0(X,0.)); zz=g-r.uniform(3,28); 
            if zz<float(np.interp(X,xs,z))-1.5 and zz>float(capz(X))+1.5: px,py=s.X(X),s.Y(zz); w,h=r.uniform(5,12)*s.S,r.uniform(3,6)*s.S; x.poly([(px-w/2,py-h*.3),(px+w*.1,py-h/2),(px+w/2,py+h*.2),(px-w*.2,py+h/2)],None,stroke='#5f5a52',w=2,sa=.75*a*cap)
    if wet>0: x.poly(f(z)+bt,'water',.0)
    path(x,f(z),1,'#f3d9a8',4,a); return xs,z
def palms(x,xs,ys,seed=2,n=26,s=1.,a=1.,where=None):
    r=np.random.default_rng(seed)
    for i in range(n):
        k=int(r.integers(4,len(xs)-4)); X,Y=xs[k],ys[k]; h=r.uniform(16,30)*s
        if where is not None and not where(X): continue
        x.circ(X,Y-h*.55,h*.62,'#3f5f41',a); x.circ(X-h*.18,Y-h*.75,h*.38,'#5f7f48',a)

# ---------- machines ----------
def cars2(x,X,Y,s,n=6,a=1.,flip=False,load=True,engine=True,t=0.,empty_to=None,smoke=True):
    """dirt train from the side. X = front of the engine, Y = rail, s = px per meter. Runs to the right unless flip"""
    d=-1 if flip else 1
    def R(u0,u1,v0,v1,col,r=0): A,B=X-d*u0*s,X-d*u1*s; x.rect(min(A,B),Y-v1*s,abs(B-A),(v1-v0)*s,col,a,r=r)
    u=0.
    if engine:
        R(1.4,8.2,1.3,3.1,'#262d31',3); R(.9,2.,1.5,2.9,'#3a4348'); R(6.4,9.6,1.2,4.2,'#262d31'); R(6.1,9.9,4.2,4.5,'#8f3a2a'); R(7.,8.8,2.8,3.8,'#ffcf7a'); R(1.9,2.7,3.1,4.6,'#262d31'); R(4.,4.8,3.1,3.7,'#c9843c'); A=[X-d*.2*s,X-d*1.4*s]; x.poly([(A[0],Y-.2*s),(A[1],Y-1.4*s),(A[1],Y-.2*s)],'#8f3a2a',a)
        for v in(2.,3.6,5.2,7.4,8.9): x.circ(X-d*v*s,Y-.62*s,.62*s if v<6 else .5*s,'#11171a',a,stroke='#8a9ba3',w=max(1,.09*s))
        R(10.4,15.,1.,3.2,'#262d31'); [x.circ(X-d*v*s,Y-.5*s,.5*s,'#11171a',a,stroke='#8a9ba3',w=max(1,.08*s)) for v in(11.4,12.6,13.9)]; u=15.8
        if smoke:
            for k in range(6): f=(t*.7+k/6)%1; x.circ(X-d*(2.3+f*9)*s,Y-(5+f*4.5)*s,(.5+1.7*f)*s,'#d9d2c4',.5*a*(1-f))
    r=np.random.default_rng(4)
    for i in range(n):
        u0=u+i*11.4; R(u0,u0+10.6,.95,1.35,'#6b4a33'); [x.circ(X-d*(u0+v)*s,Y-.45*s,.45*s,'#11171a',a) for v in(1.4,2.7,7.9,9.2)]
        if load:
            full=empty_to is None or X-d*(u0+10.6)*s<empty_to
            if full:
                pts=[(X-d*(u0+.3)*s,Y-1.35*s)]+[(X-d*(u0+.3+10.*j/7)*s,Y-(1.35+(1.5+.35*math.sin(j*2.1+i))*math.sin(math.pi*(j+.35)/7.7))*s) for j in range(8)]+[(X-d*(u0+10.3)*s,Y-1.35*s)]; x.poly(pts,'#a8794f',a,stroke='#7d5638',w=max(1,.1*s))
    return u+n*11.4
def rail(x,X0,X1,Y,s,a=1.):
    x.rect(X0,Y,X1-X0,max(2,.16*s),'#c9d3d6',a)
    step=max(7,.9*s); X=X0+4
    while X<X1-4: x.rect(X,Y+max(2,.16*s),step*.45,max(2,.2*s),'#4a372a',a); X+=step
def shovel2(x,X,Y,s,ph=0.,a=1.,flip=False,num=None,full=False):
    """95-ton steam shovel from the side. ph 0..1: digs, lifts, swings"""
    d=-1 if flip else 1; P_=lambda u,v:(X+d*u*s,Y-v*s); q=lambda L,c,**k:x.poly([P_(*p) for p in L],c,a,**k)
    for v in(-5.4,-4.2,1.2,2.4): x.circ(*P_(v,.5),.5*s,'#11171a',a,stroke='#8a9ba3',w=max(1,.08*s))
    q([(-6.6,1),(3.4,1),(3.4,1.5),(-6.6,1.5)],'#3a4348'); q([(-6.4,1.5),(1.2,1.5),(1.2,4.8),(-6.4,4.8)],'#7a3626'); q([(-6.8,4.8),(1.6,4.8),(1.4,5.2),(-6.6,5.2)],'#9b4a33')
    for u in(-5.2,-3.2,-1.2): q([(u-.6,2.8),(u+.6,2.8),(u+.6,4.),(u-.6,4.)],'#ffcf7a')
    q([(-4.9,5.2),(-4.2,5.2),(-4.2,7.8),(-4.9,7.8)],'#262d31'); tip=(9.4,8.6); x.line(*P_(2.4,1.6),*P_(*tip),'#3a4348',max(3,.62*s),a); x.line(*P_(2.4,1.6),*P_(*tip),'#8a9ba3',max(1.5,.2*s),a); x.line(*P_(1.6,5.),*P_(*tip),'#8a9ba3',max(1.2,.12*s),a)
    an=mix(-.62,.42,ss(ph)); piv=(5.7,4.9); L=mix(6.2,5.6,ph); e=(piv[0]+L*math.cos(an),piv[1]+L*math.sin(an)); b0=(piv[0]-2.6*math.cos(an),piv[1]-2.6*math.sin(an)); x.line(*P_(*b0),*P_(*e),'#b98a55',max(3,.42*s),a); x.line(*P_(*tip),*P_(*e),'#d9e2e4',max(1,.09*s),a)
    w=1.15; bk=[(e[0]-.4,e[1]+w),(e[0]+1.7,e[1]+w*.8),(e[0]+1.9,e[1]-w*.9),(e[0]-.2,e[1]-w)]; q(bk,'#4a565d',stroke='#c9d3d6',w=max(1,.1*s))
    if full or ph>.25: q([(e[0]-.4,e[1]+w),(e[0]+.2,e[1]+w+.7),(e[0]+1.2,e[1]+w+.6),(e[0]+1.7,e[1]+w*.8)],'#a8794f')
    if num: x.text(num,*P_(-2.8,1.85),max(10,.95*s),'txt',a,'c','b')
    return P_(e[0]+.8,e[1])
def steam(x,X,Y,s,t,a=1.,n=5):
    for k in range(n): f=(t*.6+k/n)%1; x.circ(X-f*3.4*s,Y-f*4.6*s,(.4+1.5*f)*s,'#e6dfd0',.45*a*(1-f))
def mosq(x,X,Y,s,t=0.,a=1.,ang=0.):
    """mosquito, s px per unit, facing right"""
    c=x.c; c.save(); c.translate(X,Y); c.rotate(ang); wf=math.sin(t*42)
    for k,o in((1,.32),(-.6,.24)): c.save(); c.rotate(.62+.34*wf*k); x.poly([(0,0),(-2.2*s,-1.2*s),(-5.2*s,-1.1*s),(-5.6*s,-.3*s),(-2.4*s,.1*s)],'#dfeef2',o*a+.12*a,stroke='#dfeef2',w=1.5,sa=.6*a); c.restore()
    x.poly([(-.6*s,-.1*s),(-6.2*s,1.7*s),(-6.*s,2.3*s),(-.4*s,.9*s)],'#2a2320',a)
    for i in range(6): u=-1.4-i*.8; x.line(u*s,(.1-.33*u-.35)*s,(u-.05)*s,(.45-.33*u)*s,'#e9e2d2',max(1.5,.26*s),a)
    x.circ(.4*s,0,1.15*s,'#3a302b',a); x.circ(2.*s,.5*s,.66*s,'#2a2320',a); x.circ(2.2*s,.4*s,.26*s,'cut',a); x.line(2.4*s,.8*s,5.*s,2.5*s,'#2a2320',max(1.5,.2*s),a)
    for u,(k1,k2),(e1,e2) in((1.,(2.8,-1.2),(4.2,4.2)),(.4,(.8,3.2),(2.4,5.6)),(-.2,(-1.8,2.8),(-2.4,6.)),(-.6,(-3.4,-.8),(-5.6,-1.8))): x.poly([(u*s,.6*s),(k1*s,k2*s),(e1*s,e2*s)],None,stroke='#2a2320',w=max(1.4,.17*s),close=False,sa=a)
    c.restore()
def larva(x,X,Y,s,t,ph,a=1.,col='#3a2f2a'):
    """hangs head down from the surface, breathing through a tube"""
    w=.35*math.sin(t*5+ph); P_=[(X,Y)]; an=.55+.15*math.sin(ph)
    for i in range(1,8): P_.append((X+i*s*math.sin(an+w*i/7),Y+i*s*math.cos(an+w*i/7)))
    for i,p in enumerate(P_[1:]): x.circ(p[0],p[1],s*(.42 if i<4 else .60 if i<6 else .8),col,a)
    x.line(X,Y,*P_[1],col,max(2,.3*s),a)
def house2(x,X,Y,w,h,a=1.,col='#c9b28a',roof='#8a4a35',win_=True):
    x.rect(X,Y-h,w,h,col,a); x.poly([(X-w*.10,Y-h),(X+w/2,Y-h*1.55),(X+w*1.10,Y-h)],roof,a)
    if win_: x.rect(X+w*.16,Y-h*.70,w*.20,h*.30,'#23343d',a); x.rect(X+w*.60,Y-h*.62,w*.22,h*.62,'#5a3f30',a)
