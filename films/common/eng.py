import math, numpy as np, cairocffi as C, functools
from shapely.geometry import Polygon, LineString, box
from shapely.ops import unary_union
W,H,FPS=1920,1080,30
def hx(s): s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
P=dict(ink='#0d1a26',sky0='#0f2233',sky1='#22485c',sky2='#c98a5a',txt='#fff4e2',mut='#a9bcc4',cut='#ff6a48',cutd='#c9452a',steel='#ffcf5c',glass='#7fd3de',water='#3f9dff',good='#7ddc9a',inner='#1a2530',room='#4a3a30',line='#e9dcc6')
P={k:hx(v) for k,v in P.items()}
LAY=[(0,3.7,'Sand','#d9b377'),(3.7,9.8,'Calcarenite','#bb8e5c'),(9.8,16,'Sand and silt','#a98257'),(16,31,'Limy sandstone','#8f6748'),(31,71,'Limy siltstone','#735746'),(71,93.5,'Conglomerate','#5b483f'),(93.5,175,'Claystone and siltstone','#443a38')]
def cl(x,a=0.,b=1.): return a if x<a else b if x>b else x
def ss(x): x=cl(x); return x*x*(3-2*x)
def eo(x): x=cl(x); return 1-(1-x)**3
def sg(t,a,d=.6,f=ss): return f((t-a)/d) if d>0 else float(t>=a)
def mix(a,b,k): return a+(b-a)*k
def mixc(a,b,k): return tuple(a[i]+(b[i]-a[i])*k for i in range(3))
def win(t,a,b,f=.4): return min(sg(t,a,f),1-sg(t,b-f,f))

class Cx:
    """Cairo sarmalayici: kisa cagrilar"""
    def __init__(s,surf): s.s=surf; s.c=C.Context(surf); s.c.set_line_join(C.LINE_JOIN_ROUND)
    def col(s,c,a=1.): 
        if isinstance(c,str): c=P.get(c) or hx(c)
        s.c.set_source_rgba(c[0],c[1],c[2],a)
    def poly(s,pts,fill=None,a=1.,stroke=None,w=2,sa=None,close=True):
        c=s.c; it=iter(pts); p=next(it); c.move_to(p[0],p[1])
        for p in it: c.line_to(p[0],p[1])
        if close: c.close_path()
        if fill is not None:
            s.col(fill,a); (c.fill_preserve if stroke is not None else c.fill)()
        if stroke is not None: s.col(stroke,a if sa is None else sa); c.set_line_width(w); c.stroke()
    def rect(s,x,y,w,h,fill=None,a=1.,stroke=None,lw=2,r=0,sa=None):
        c=s.c
        if r:
            r=min(r,abs(w)/2,abs(h)/2); c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
        else: c.rectangle(x,y,w,h)
        if fill is not None: s.col(fill,a); (c.fill_preserve if stroke is not None else c.fill)()
        if stroke is not None: s.col(stroke,a if sa is None else sa); c.set_line_width(lw); c.stroke()
    def line(s,x0,y0,x1,y1,col='txt',w=2,a=1.,dash=None):
        c=s.c; s.col(col,a); c.set_line_width(w)
        if dash: c.set_dash(dash)
        c.move_to(x0,y0); c.line_to(x1,y1); c.stroke()
        if dash: c.set_dash([])
    def circ(s,x,y,r,fill=None,a=1.,stroke=None,w=2):
        c=s.c; c.new_sub_path(); c.arc(x,y,max(r,.01),0,2*math.pi)
        if fill is not None: s.col(fill,a); (c.fill_preserve if stroke is not None else c.fill)()
        if stroke is not None: s.col(stroke,a); c.set_line_width(w); c.stroke()
    def font(s,size,wt='sb'):
        f={'an':'Anton','r':'Fira Sans','m':'Fira Sans Medium','sb':'Fira Sans SemiBold','b':'Fira Sans ExtraBold'}[wt]
        s.c.select_font_face(f,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_NORMAL); s.c.set_font_size(size)
    def tw(s,t,size,wt='sb'): s.font(size,wt); return s.c.text_extents(t)[4]
    def text(s,t,x,y,size=32,col='txt',a=1.,al='l',wt='sb',sh=0):
        if a<=.003: return 0
        s.font(size,wt); w=s.c.text_extents(t)[4]; x0=x-(w if al=='r' else w/2 if al=='c' else 0)
        if sh: 
            s.c.move_to(x0,y); s.c.text_path(t); s.col('ink',.75*a*sh); s.c.set_line_width(size*.16); s.c.stroke()
        s.col(col,a); s.c.move_to(x0,y); s.c.show_text(t); return w
    def arrow(s,x0,y0,x1,y1,col='txt',w=6,a=1.,hd=None):
        if a<=.003: return
        d=math.hypot(x1-x0,y1-y0)
        if d<1: return
        hd=min(hd or w*3.2,d); ux,uy=(x1-x0)/d,(y1-y0)/d; bx,by=x1-ux*hd,y1-uy*hd
        s.line(x0,y0,bx,by,col,w,a); s.poly([(x1,y1),(bx-uy*hd*.55,by+ux*hd*.55),(bx+uy*hd*.55,by-ux*hd*.55)],col,a)
    def dim(s,x0,y0,x1,y1,t,k=1.,col='txt',size=34,off=16,al=None,a=1.):
        """olcu cizgisi: k ile uzar"""
        if k<=0: return
        mx,my=(x0+x1)/2,(y0+y1)/2; ax,ay=mix(mx,x0,k),mix(my,y0,k); bx,by=mix(mx,x1,k),mix(my,y1,k)
        s.line(ax,ay,bx,by,col,2.5,a); d=math.hypot(x1-x0,y1-y0); nx,ny=-(y1-y0)/d,(x1-x0)/d
        for px,py in((ax,ay),(bx,by)): s.line(px-nx*10,py-ny*10,px+nx*10,py+ny*10,col,2.5,a)
        if abs(y1-y0)>abs(x1-x0): s.text(t,mx+(off if al!='r' else -off),my+size*.35,size,col,a*sg(k,.5,.5),al or 'l',sh=1)
        else: s.text(t,mx,my-off,size,col,a*sg(k,.5,.5),'c',sh=1)
    def lab(s,x,y,tx,ty,t,k=1.,sub=None,size=34,col='txt',al='l',dot=True,a=1.):
        """isaret cizgili etiket: (x,y) hedef, (tx,ty) yazi"""
        if k<=0: return
        ex=tx-14 if al=='l' else tx+14; ey=ty-size*.32; q=eo(k*1.6); wd=s.tw(t,size)
        if al=='l' and x>tx+wd: ex=tx+wd+14
        elif al=='l' and x>tx: ex=min(max(x,tx+20),tx+wd-20); ey=ty-size*.95 if y<ty else ty+size*(1.75 if sub else .3)
        if dot: s.circ(x,y,5.5*q,col,a)
        s.line(x,y,mix(x,ex,q),mix(y,ey,q),col,2.2,.85*a); b=sg(k,.45,.55)*a
        s.text(t,tx,ty,size,col,b,al,sh=1)
        if sub: s.text(sub,tx,ty+size*.95,size*.74,'mut',b,al,'m',sh=1)
    def hatch(s,pts,col='cutd',gap=11,w=2,a=.8):
        c=s.c; xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; c.save(); c.move_to(*pts[0])
        for p in pts[1:]: c.line_to(*p)
        c.close_path(); c.clip(); x0,x1,y0,y1=min(xs),max(xs),min(ys),max(ys); h=y1-y0; s.col(col,a); c.set_line_width(w)
        x=x0-h-((x0-h)%gap)
        while x<x1: c.move_to(x,y1); c.line_to(x+h,y0); x+=gap
        c.stroke(); c.restore()
    def conc(s,x,y,w,h,a=1.,gap=12,edge=True):
        """kesilmis beton yuzeyi"""
        if h<=0 or w<=0: return
        s.rect(x,y,w,h,'cut',a); s.hatch([(x,y),(x+w,y),(x+w,y+h),(x,y+h)],gap=gap,a=.55*a)
        if edge: s.rect(x,y,w,h,None,stroke='txt',lw=2,sa=.55*a)

def surf(w=W,h=H,al=False): return C.ImageSurface(C.FORMAT_ARGB32 if al else C.FORMAT_RGB24,w,h)
@functools.lru_cache(8)
def sky(kind='dusk',hor=820):
    s=surf(); x=Cx(s); g=C.LinearGradient(0,0,0,hor)
    st={'dusk':[(0,'#0d1f30'),(.55,'#1f4557'),(.82,'#5b6a66'),(1,'#d39a63')],'night':[(0,'#070f1a'),(.7,'#10273a'),(1,'#24445a')],'flat':[(0,'#10212f'),(1,'#17303f')],'somb':[(0,'#12181d'),(1,'#242a2d')]}[kind]
    for o,c in st: g.add_color_stop_rgb(o,*hx(c))
    x.c.set_source(g); x.c.paint()
    if kind=='night':
        r=np.random.default_rng(4)
        for _ in range(170): x.circ(r.random()*W,r.random()*hor*.8,r.random()*1.6+.4,'txt',r.random()*.6+.1)
    return s
def paint(x,s,dx=0,dy=0,a=1.): x.c.set_source_surface(s,dx,dy); (x.c.paint() if a>=1 else x.c.paint_with_alpha(a))

# ---------- KULE MODELI ----------
FLOOR=3.75
MECH=[(64,72),(150,162),(276,287),(408,419),(510,521),(578,585)]
NS=27; HS=[72+i*(585-72)/(NS-1) for i in range(NS)]
WL=[[54-4.55*k for k in range(10)] for _ in range(3)]
DIRS=[math.radians(d) for d in (180,60,-60)]
def wing(L,ang,hw=9.5):
    if L<17: return None
    n=6.2; b=L-n; pts=[(0,-hw),(b-1.5,-hw),(b-1.5,-n)]+[(b+n*math.cos(q),n*math.sin(q)) for q in np.linspace(-math.pi/2,math.pi/2,7)]+[(b-1.5,n),(b-1.5,hw),(0,hw)]
    c,s=math.cos(ang),math.sin(ang); return Polygon([(px*c-py*s,px*s+py*c) for px,py in pts])
def hexa(r,rot=0): return Polygon([(r*math.cos(rot+i*math.pi/3),r*math.sin(rot+i*math.pi/3)) for i in range(6)])
def circp(r,n=12): return Polygon([(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for i in range(n)])
def ccw(p):
    p=p.simplify(.05); q=np.array(p.exterior.coords)[:-1]
    return q if p.exterior.is_ccw else q[::-1]
TIERS=[]  # (z0,z1,poly,wing uzunluklari)
_k=[0,0,0]; z=0.
for i in range(NS):
    Ls=[WL[w][_k[w]] for w in range(3)]
    pl=unary_union([hexa(13.5,math.pi/6)]+[g for g in (wing(Ls[w],DIRS[w]) for w in range(3)) if g is not None])
    TIERS.append((z,HS[i],ccw(pl),Ls)); z=HS[i]; _k[i%3]+=1
SP=[(585,604,11.5),(604,632,9),(632,664,7),(664,700,5.2),(700,742,3.6),(742,788,2.3),(788,828,1.1)]
for a,b,r in SP: TIERS.append((a,b,ccw(circp(r)),[r]*3))
def half(poly,back=True):
    p=Polygon(poly).intersection(box(-200,0,200,200) if back else box(-200,-200,200,0))
    if p.geom_type!='Polygon': p=max(p.geoms,key=lambda g:g.area)
    return ccw(p)
HALF=[half(t[2]) for t in TIERS]
def chord(poly):
    g=Polygon(poly).intersection(LineString([(-200,0),(200,0)])); return (g.bounds[0],g.bounds[2])
CH=[chord(t[2]) for t in TIERS]

class Cam:
    def __init__(s,tgt=(0,0,400),yaw=0,pitch=0,dist=1500,f=1700,cx=W/2,cy=H/2):
        s.t=np.array(tgt,float); s.cx,s.cy,s.f=cx,cy,f; y,p=math.radians(yaw),math.radians(pitch)
        fw=np.array([math.sin(y)*math.cos(p),math.cos(y)*math.cos(p),-math.sin(p)]); r=np.array([math.cos(y),-math.sin(y),0]); u=np.cross(r,fw)
        s.R=np.stack([r,u,fw]); s.pos=s.t-fw*dist
    def pj(s,v):
        q=(np.asarray(v,float)-s.pos)@s.R.T; d=np.maximum(q[...,2],1.); k=s.f/d
        return np.stack([s.cx+q[...,0]*k,s.cy-q[...,1]*k],-1)
    def p1(s,x,y,z): r=s.pj(np.array([x,y,z],float)); return float(r[0]),float(r[1])
    def sc(s,pt): return s.f/max(1.,float((np.array(pt,float)-s.pos)@s.R[2]))
SUN=np.array([-.82,-.57]); 
def wallcol(n,z,style):
    d=float(n@SUN); k=.5+.5*d
    if style=='conc': return mixc(hx('#6e4437'),hx('#d98a68'),k)
    if style=='blue': return mixc(hx('#1c4a63'),hx('#57a6bd'),k)
    b=mixc(hx('#15303f'),hx('#79b9c4'),k**1.5); w=max(0,d)**3; b=mixc(b,hx('#ffcf9a'),.55*w); return mixc(b,hx('#dfeff0'),.10*z/828)
def rot2(p,a): c,s=math.cos(a),math.sin(a); return p@np.array([[c,s],[-s,c]])
def tower(x,cam,top=828.,rot=0.,cut=None,style='glass',zs=1.,a=1.,glassto=None,hl=None,twist=0.,bend=None,lines=True,floors=True,z0=0.,zoff=0.,mech=True):
    """cut: kesik olan bolumun alt siniri (z>cut kesik). Kamera -y tarafinda."""
    if zoff: import copy; cam=copy.copy(cam); cam.pos=cam.pos-np.array([0,0,zoff])
    camz=cam.pos[2]; parts=[]
    if cut is not None and not isinstance(cut,tuple): cut=(cut,9999.)
    for i,(a0,b0,poly,Ls) in enumerate(TIERS):
        if a0>=top: break
        br=sorted({a0,min(b0,top)}|({c for c in cut if a0<c<min(b0,top)} if cut is not None else set())|({glassto} if glassto is not None and a0<glassto<min(b0,top) else set())|({z0} if a0<z0<min(b0,top) else set()))
        for u,v in zip(br,br[1:]):
            if v<=z0: continue
            parts.append((i,u,v))
    if not parts: return
    lo=[p for p in parts if p[1]*zs<camz]; hi=[p for p in parts if p[1]*zs>=camz][::-1]
    for i,u,v in (lo+hi):
        iscut=cut is not None and u>=cut[0]-1e-6 and v<=cut[1]+1e-6; pg=HALF[i] if iscut else TIERS[i][2]
        if rot or twist: pg=rot2(pg,rot+twist*u/828)
        st=style if glassto is None or v<=glassto+1e-6 else 'conc'
        off=np.zeros(2) if bend is None else np.array(bend(u)); off2=off if bend is None else np.array(bend(v))
        n=len(pg); q=np.roll(pg,-1,0); e=q-pg; ln=np.hypot(e[:,0],e[:,1]); nr=np.stack([e[:,1],-e[:,0]],1)/ln[:,None]
        mid=(pg+q)/2+off; vis=((cam.pos[:2]-mid)*nr).sum(1)>0; order=np.argsort(-np.hypot(*(cam.pos[:2]-mid).T))
        lo3=cam.pj(np.column_stack([pg+off,np.full(n,u*zs)])); hi3=cam.pj(np.column_stack([pg+off2,np.full(n,v*zs)])); pxm=cam.sc((off[0],off[1],u*zs))
        above=camz>v*zs
        for j in order:
            if not vis[j]: continue
            if iscut and abs(nr[j][1]+1)<1e-3 and abs(pg[j][1])<1e-3 and not rot: continue
            j2=(j+1)%n; c=wallcol(nr[j],u,st); quad=[lo3[j],lo3[j2],hi3[j2],hi3[j]]
            x.poly(quad,c,a)
            if not lines: continue
            wpx=math.hypot(*(lo3[j2]-lo3[j])); hpx=math.hypot(*(hi3[j]-lo3[j]))
            if hpx>6:
                step=FLOOR*zs; 
                while step*pxm<4.2: step*=2
                k=math.ceil(u*zs/step); cc=x.c; x.col('ink',.34*a if st!='conc' else .5*a); cc.set_line_width(max(.7,min(2.2,step*pxm*.16)))
                while k*step<v*zs:
                    f=(k*step/zs-u)/(v-u); p=lo3[j]+(hi3[j]-lo3[j])*f; r=lo3[j2]+(hi3[j2]-lo3[j2])*f; cc.move_to(*p); cc.line_to(*r); k+=1
                cc.stroke()
            if st=='glass' and wpx>7:
                m=max(1,int(ln[j]/1.5)); 
                while wpx/m<3.6 and m>1: m//=2
                cc=x.c; x.col('#eaf6f4',.17*a); cc.set_line_width(max(.7,min(1.8,wpx/m*.18)))
                for g in range(1,m):
                    f=g/m; p=lo3[j]+(lo3[j2]-lo3[j])*f; r=hi3[j]+(hi3[j2]-hi3[j])*f; cc.move_to(*p); cc.line_to(*r)
                cc.stroke()
            for (m0,m1) in MECH:
                if mech and m0<v and m1>u and st!='blue':
                    f0=max(0,(m0-u)/(v-u)); f1=min(1,(m1-u)/(v-u)); d0,d1=hi3[j]-lo3[j],hi3[j2]-lo3[j2]
                    x.poly([lo3[j]+d0*f0,lo3[j2]+d1*f0,lo3[j2]+d1*f1,lo3[j]+d0*f1],'ink',.42*a)
        if above: x.poly(hi3,mixc(wallcol(np.array([0,-1.]),v,st),hx('#f2dcc0'),.45),a)
        if hl is not None and hl(i)>0 : x.poly(hi3,None,stroke='steel',w=4,sa=hl(i)*a)
        if iscut and not rot: cutface(x,cam,i,u,v,zs,a,floors)
def cutface(x,cam,i,u,v,zs=1.,a=1.,floors=True):
    x0,x1=CH[i]; f=lambda xx,zz:cam.p1(xx,0,zz*zs)
    A,B,D,E=f(x0,u),f(x1,u),f(x1,v),f(x0,v); steel=u>=585
    x.poly([A,B,D,E],'inner' if not steel else '#3a3220',a); px=cam.sc((0,0,u*zs)); c=x.c
    col='steel' if steel else 'cut'
    if not steel:
        for (m0,m1) in MECH:
            if m0<v and m1>u: q0,q1=max(m0,u),min(m1,v); x.poly([f(x0,q0),f(x1,q0),f(x1,q1),f(x0,q1)],'#5a3b34',a)
    step=FLOOR if not steel else 6.
    while step*px*zs<4.4: step*=2
    k=math.ceil(u/step); x.col(col,.8*a); c.set_line_width(max(.9,min(4,.32*px*(step/FLOOR)**.5)))
    if floors:
        while k*step<v: c.move_to(*f(x0,k*step)); c.line_to(*f(x1,k*step)); k+=1
        c.stroke()
    ws=[(-12.2,1.3),(-4.2,.9),(4.2,.9),(12.2,1.3)] if not steel else [(x0*.0,.5)]
    if not steel and x0<-20: ws+=[(xx,.8) for xx in np.arange(-21,x0+3,-9)]
    for xx,wd in ws:
        if x0<=xx<=x1:
            h=max(wd,1.3/px); x.poly([f(xx-h/2,u),f(xx+h/2,u),f(xx+h/2,v),f(xx-h/2,v)],col,a)
    x.poly([A,B,D,E],None,stroke=col,w=max(1.6,min(5,.5*px)),sa=a)

# ---------- ZEMIN (3B kesit) ----------
_r=np.random.default_rng(11)
CITY=sorted([(float(_r.uniform(-2600,2600)),float(_r.uniform(330,4200)),float(_r.uniform(22,60)),float(_r.uniform(22,55)),float(16+120*_r.random()**2.2)) for _ in range(330)],key=lambda b:-b[1])
SKY={'dusk':[(0,'#0d1f30'),(.5,'#1f4557'),(.82,'#6d7468'),(1,'#dba468')],'night':[(0,'#060d17'),(.7,'#0f2537'),(1,'#2a4c60')],'day':[(0,'#2b5a70'),(.7,'#6f9aa0'),(1,'#e0b988')]}
GND={'dusk':('#c8945f','#8d6a4c'),'night':('#2c4556','#1c2d3a'),'day':('#d9ae78','#a98058')}
_st=np.random.default_rng(4).random((200,3))
def horizon(cam):
    d=cam.R[2][:2]; n=max(1e-6,math.hypot(*d)); v=np.array([cam.pos[0]+d[0]/n*4e4,cam.pos[1]+d[1]/n*4e4,0.]); return cam.p1(*v)[1] if (v-cam.pos)@cam.R[2]>50 else -9000.
def world(x,cam,kind='dusk',front=1.,city=True,layers=True,piles=1.,water=0.,cutfade=None):
    """gok, sehir, zemin. front: 1 = on taraf kapali zemin, 0 = zemin kesiti acik"""
    c=x.c; hor=horizon(cam); g=C.LinearGradient(0,min(hor-900,0) if hor>200 else hor-900,0,hor)
    for o,q in SKY[kind]: g.add_color_stop_rgb(o,*hx(q))
    c.set_source(g); c.paint()
    if kind=='night':
        for a,b,r in _st:
            if b*hor*.9<hor: x.circ(a*W,b*hor*.85,r*1.5+.4,'txt',.15+.5*r)
    G=GND[kind]; g=C.LinearGradient(0,hor,0,hor+620); g.add_color_stop_rgb(0,*hx(SKY[kind][-1][1])); g.add_color_stop_rgb(.05,*hx(G[0])); g.add_color_stop_rgb(1,*hx(G[1])); c.set_source(g); c.rectangle(0,hor,W,H-hor+50); c.fill()
    if city:
        ca,cb=hx('#2d4a57') if kind!='night' else hx('#0f2130'),hx(SKY[kind][-1][1])
        for bx,by,w,d,h in CITY:
            v=cam.pj(np.array([[bx-w/2,by,0],[bx+w/2,by,0],[bx+w/2,by,h],[bx-w/2,by,h]]))
            if v[1][0]<-20 or v[0][0]>W+20 or v[2][1]>H: continue
            z=.35+.6*cl(by/3600); x.poly(v,mixc(ca,cb,z)); s=-1 if cam.pos[0]<bx-w/2 else 1
            v2=cam.pj(np.array([[bx+s*w/2,by,0],[bx+s*w/2,by+d,0],[bx+s*w/2,by+d,h],[bx+s*w/2,by,h]])); x.poly(v2,mixc(mixc(ca,(0,0,0),.35),cb,z))
            if kind=='night' and by<2400:
                n=int(bx*7)%5+2; 
                for k in range(n): f=((k*37+int(bx))%97)/97; q=((k*53+int(by))%89)/89; x.rect(*mixp(v,f*.8+.1,q*.8+.1),2.4,2.4,'steel',.6)
    if front>=1: return
    E0,E1=span(cam)
    for z0,z1,n,col in LAY:
        if z1>170: z1=2500
        x.poly(cam.pj(np.array([[E0,0,-z0],[E1,0,-z0],[E1,0,-z1],[E0,0,-z1]])),col)
    if water>0: x.poly(cam.pj(np.array([[E0,0,-2.5],[E1,0,-2.5],[E1,0,-2500],[E0,0,-2500]])),'water',.2*water); x.line(*cam.p1(E0,0,-2.5),*cam.p1(E1,0,-2.5),'water',3,water)
    x.line(*cam.p1(E0,0,0),*cam.p1(E1,0,0),'#f3d9a8',3)
    if piles>0: found(x,cam,piles)
    if front>0:
        g=C.LinearGradient(0,hor,0,hor+620); g.add_color_stop_rgba(0,*hx(G[0]),front); g.add_color_stop_rgba(1,*hx(G[1]),front); c.set_source(g); a=cam.p1(E0,0,0); b=cam.p1(E1,0,0); c.move_to(*a); c.line_to(*b); c.line_to(b[0],H*4); c.line_to(a[0],H*4); c.close_path(); c.fill()
def span(cam,E=5200):
    a=float(-cam.pos@cam.R[2]); b=float(cam.R[2][0]); d=max(40,a*.12); lo,hi=-E,E
    if b>1e-6: lo=max(lo,(d-a)/b)
    if b<-1e-6: hi=min(hi,(d-a)/b)
    return lo,hi
def mixp(v,f,q): a=v[0]+(v[1]-v[0])*f; b=v[3]+(v[2]-v[3])*f; r=a+(b-a)*q; return float(r[0]),float(r[1])
def found(x,cam,k=1.):
    q=lambda a,b,c,d:cam.pj(np.array([[a,0,b],[c,0,b],[c,0,d],[a,0,d]]))
    px=cam.sc((0,0,-30))
    for xx in np.arange(-55,17,4.5):
        h=max(1.4,1.7/px); x.poly(q(xx-h/2,-10,xx+h/2,-10-47.5*k),'cut')
    x.poly(q(-58,-6.3,19,-10),'cut'); x.poly(q(-56,0,17,-6.3),'inner')
    for xx in (-56,-30,-12,12,16.4): x.poly(q(xx,0,xx+max(.8,1.6/px),-6.3),'cut')
    x.poly(q(-56,-2.8,17,-3.4),'cut')
def prism(x,cam,poly,z0,z1,style='conc',cap=None,a=1.):
    n=len(poly); q=np.roll(poly,-1,0); e=q-poly; ln=np.hypot(e[:,0],e[:,1]); nr=np.stack([e[:,1],-e[:,0]],1)/ln[:,None]; mid=(poly+q)/2
    vis=((cam.pos[:2]-mid)*nr).sum(1)>0; lo=cam.pj(np.column_stack([poly,np.full(n,z0)])); hi=cam.pj(np.column_stack([poly,np.full(n,z1)]))
    for j in np.argsort(-np.hypot(*(cam.pos[:2]-mid).T)):
        if vis[j]: j2=(j+1)%n; x.poly([lo[j],lo[j2],hi[j2],hi[j]],wallcol(nr[j],z0,style),a)
    if cam.pos[2]>z1: x.poly(hi,cap or mixc(wallcol(np.array([0,-1.]),z1,style),hx('#f2dcc0'),.4),a)
    return hi
from scipy.interpolate import PchipInterpolator
class Keys:
    """kamera anahtar kareleri: (t, z, yaw, pitch, dist, cx, cy)"""
    def __init__(s,k,x=0): a=np.array(k,float); a[:,4]=np.log(a[:,4]); s.i=PchipInterpolator(a[:,0],a[:,1:]); s.a,s.b=a[0,0],a[-1,0]
    def __call__(s,t,f=1700,tx=0): z,y,p,d,cx,cy=s.i(cl(t,s.a,s.b)); return Cam((tx,0,z),y,p,math.exp(d),f,cx,cy)
# plan duvarlari
def ring(poly,t): return Polygon(poly).difference(Polygon(poly).buffer(-t))
def planwalls(Ls):
    core=[ring(np.array(hexa(13.5,math.pi/6).exterior.coords)[:-1],1.3)]+[box(-13,-4.4,13,-3.6),box(-13,3.6,13,4.4),box(-4.4,-12,-3.6,12),box(3.6,-12,4.4,12)]
    core=unary_union([core[0],unary_union(core[1:]).intersection(hexa(13.4,math.pi/6))]); wings=[]
    for w in range(3):
        L=Ls[w]
        if L<17: wings.append(None); continue
        g=[box(11,-1.75,L-4,-1.15),box(11,1.15,L-4,1.75)]
        for xx in np.arange(20,L-5,9.): g+=[box(xx-.3,-9,xx+.3,-1.7),box(xx-.3,1.7,xx+.3,9)]
        g+=[box(L-7,-6,L-6.2,6)]; g+=[Polygon(circp(.75,8).exterior.coords)]*0
        from shapely import affinity
        g=[affinity.rotate(q,math.degrees(DIRS[w]),origin=(0,0)) for q in g]; wings.append(unary_union(g))
    return core,wings
def geom(x,g,xf,fill,a=1.,stroke=None,w=1.5):
    if g is None: return
    for p in (g.geoms if hasattr(g,'geoms') else [g]):
        c=x.c
        for ringc in [p.exterior]+list(p.interiors):
            q=xf(np.array(ringc.coords)); c.move_to(*q[0])
            for r in q[1:]: c.line_to(*r)
            c.close_path()
        c.set_fill_rule(C.FILL_RULE_EVEN_ODD); x.col(fill,a)
        if stroke: c.fill_preserve(); x.col(stroke,a); c.set_line_width(w); c.stroke()
        else: c.fill()
        c.set_fill_rule(C.FILL_RULE_WINDING)

# ---------- ARAYUZ: baslik, gosterge, altyazi ----------
def _gprof():
    pts=[]; 
    for (a0,b0,p,Ls) in TIERS: l=p[:,0].min(); r=p[:,0].max(); pts.append((a0,b0,l,r))
    return pts
GP=_gprof()
def unit(h): return f"{h/.3048:,.0f} ft" if h>=0 else f"−{-h/.3048:,.0f} ft"
def gauge(x,h,a=1.,txt=None):
    """sag kenarda, kesitin kule uzerindeki yeri"""
    X,Y0,Y1=1822,872,150; y=lambda z:Y0-(z+60)/(888)*(Y0-Y1)
    for a0,b0,l,r in GP: x.rect(X+l*.42,y(b0),(r-l)*.42,y(a0)-y(b0)+.6,'mut',.38*a)
    x.line(X-46,y(0),X+46,y(0),'mut',2,.6*a); x.rect(X-22,y(0),36,y(-10)-y(0),'mut',.38*a)
    for i in range(7): x.line(X-20+i*5.4,y(-8),X-20+i*5.4,y(-57),'mut',1.6,.38*a)
    if isinstance(h,tuple):
        yy=y((h[0]+h[1])/2); s=txt; c=x.c; c.move_to(X+26,y(h[1])); c.line_to(X+38,y(h[1])); c.line_to(X+38,y(h[0])); c.line_to(X+26,y(h[0])); x.col('cut',a); c.set_line_width(4); c.stroke()
    else: yy=y(h); s=txt or unit(h)
    x.poly([(X+42,yy),(X+58,yy-10),(X+58,yy+10)],'cut',a); x.line(X-40,yy,X+42,yy,'cut',3,a)
    x.text(s,X-48,yy+9,28,'txt',a,'r',sh=1)
def title(x,t,s,hold=1.5):
    if not s: return
    k=sg(t,hold,.7); q=eo(t/.5); X=mix(120,72,k); Y=mix(850,92,k); z=mix(118,44,k)
    if k<1: x.rect(0,0,W,H,'ink',.42*(1-k)*q)
    x.rect(X-26 if k>.5 else X-34,Y-z*.92,mix(12,7,k),z*1.06*q,'cut'); x.c.save(); x.c.rectangle(0,0,mix(0,W,q) if t<.5 else W,H); x.c.clip()
    x.text(s.upper().replace('I','I') if False else tr_up(s),X,Y,z,'txt',1,'l','an',sh=1); x.c.restore()
def tr_up(s): return s.upper()
def note(x,s,a=1.): x.text(s,72,1050,22,'mut',.8*a,'l','m')
def wrap(x,s,size,mx):
    ws=s.split(); 
    if x.tw(s,size,'sb')<=mx: return [s]
    best=None
    for i in range(1,len(ws)):
        a,b=' '.join(ws[:i]),' '.join(ws[i:]); m=max(x.tw(a,size,'sb'),x.tw(b,size,'sb'))
        if best is None or m<best[0]: best=(m,[a,b])
    return best[1]
def subtitle(x,t,caps):
    for a,b,s in caps:
        if a-.02<=t<b:
            L=wrap(x,s,44,1180); n=len(L); w=max(x.tw(l,44,'sb') for l in L)+56; hh=56*n+22; y0=1010-hh
            x.rect(W/2-w/2,y0,w,hh,'#08111a',.74,r=10)
            for i,l in enumerate(L): x.text(l,W/2,y0+52+i*56,44,'#ffffff',1,'c','sb')
            return
def human(x,X,Y,h,col='txt',a=1.,helmet=True):
    """baret takan insan figuru; Y ayak, h boy (px)"""
    u=h/7.6; x.rect(X-u*.85,Y-u*6.0,u*1.7,u*2.9,col,a,r=u*.5); x.rect(X-u*.78,Y-u*3.5,u*.68,u*3.5,col,a,r=u*.25); x.rect(X+u*.10,Y-u*3.5,u*.68,u*3.5,col,a,r=u*.25)
    x.rect(X-u*1.28,Y-u*5.9,u*.42,u*2.7,col,a,r=u*.2); x.rect(X+u*.86,Y-u*5.9,u*.42,u*2.7,col,a,r=u*.2); x.circ(X,Y-u*6.85,u*.62,col,a)
    if helmet: x.c.new_path(); x.c.arc(X,Y-u*6.95,u*.74,math.pi,0); x.c.close_path(); x.col('steel',a); x.c.fill(); x.rect(X-u*.9,Y-u*7.02,u*1.8,u*.18,'steel',a)
