from eng2 import *
from parts import grid,panel,streaks
import eng2
def fr(q,i,k): return q[i][0]+(q[i][1]-q[i][0])*k
def grp(x,a,f):
    if a<=.003: return
    if a>=.999: f(); return
    x.c.push_group(); f(); x.c.pop_group_to_source(); x.c.paint_with_alpha(a)
def flat(x): x.rect(0,0,W,H,'#142634'); grid(x,.05)
def sea2(x,X,Y,w,h,t=0,a=1.,amp=4,c0='#2f87a3',c1='#0f4059'):
    c=x.c; g=C.LinearGradient(0,Y,0,Y+max(h,1)); g.add_color_stop_rgba(0,*hx(c0),a); g.add_color_stop_rgba(1,*hx(c1),a); c.move_to(X,Y+h)
    for i in range(0,int(w)+24,24): u=min(i,w); c.line_to(X+u,Y+amp*math.sin((X+u)*.02+t*2.2)+amp*.5*math.sin((X+u)*.011-t*1.5))
    c.line_to(X+w,Y+h); c.close_path(); c.set_source(g); c.fill()
def ground2(x,X,w,L,a=1.,seed=3):
    """flat soil layers: L = [(y0,y1,colour), ...]"""
    r=np.random.default_rng(seed); 
    for i,(y0,y1,col) in enumerate(L):
        x.rect(X,y0,w,y1-y0+1,col,a)
        for j in range(int(w*(y1-y0)/9000)): u=X+r.random()*w; v=y0+6+r.random()*max(1,y1-y0-8); x.line(u,v,min(X+w,u+12+40*r.random()),v,'ink',1.6,.20*a)
    x.line(X,L[0][0],X+w,L[0][0],'#f3d9a8',3,a)
def dusk2(x,h=600):
    c=x.c; g=C.LinearGradient(0,0,0,h); [g.add_color_stop_rgb(o,*hx(v)) for o,v in((0,'#0d1f30'),(.6,'#2a4d58'),(1,'#dba468'))]; c.set_source(g); c.rectangle(0,0,W,h); c.fill()
def big(x,s,X,Y,z,col='txt',a=1.,al='l'): return x.text(s,X,Y,z,col,a,al,'an',sh=1)
def ships(x,X,Y,s,col='#24404f',a=1.,d=1,kind='box'):
    """ship from the side; X centre, Y water line, s pixels per meter, 110 m long"""
    q=lambda l:[(X+d*m*110*s,Y-z*s) for m,z in l]; x.poly(q([(-.5,-4),(.44,-4),(.55,11),(.46,11),(.44,9),(-.5,9)]),col,a); x.poly(q([(-.47,9),(-.32,9),(-.32,27),(-.47,27)]),'#e9dcc6',a)
    if kind=='tank': x.poly(q([(-.28,9),(.42,9),(.42,11.5),(-.28,11.5)]),'#b8563f',a); [x.line(X+d*m*110*s,Y-11*s,X+d*m*110*s,Y-17*s,'#e9dcc6',max(1.5,1.2*s),a) for m in(-.1,.1,.3)]
    elif kind=='box':
        for i in range(6): x.poly(q([(-.27+i*.12,9),(-.165+i*.12,9),(-.165+i*.12,18+3*(i%2)),(-.27+i*.12,18+3*(i%2))]),['#b8563f','#3f7f92','#d9a13f','#6c7f86','#b8563f','#3f7f92'][i],a)
    elif kind=='ferry': x.poly(q([(-.36,9),(.38,9),(.30,18),(-.33,18)]),'#fff4e2',a)
def plane(x,X,Y,s,a=1.,ang=.09,d=1):
    c=x.c; c.save(); c.translate(X,Y); c.scale(d*s,s); c.rotate(ang); x.poly([(-34,-3),(26,-3),(36,1),(26,4),(-30,4)],'#dfe7ea',a); x.poly([(-34,-3),(-30,-16),(-24,-16),(-20,-3)],'cut',a); x.poly([(-6,1),(8,1),(-8,14),(-15,14)],'#9fb0b6',a); x.circ(-2,8,3,'#5f7680',a); c.restore(); c.new_path()
def tug(x,X,Y,s,ang=0.,a=1.,col='#b8563f'):
    """tugboat from above"""
    c=x.c; c.save(); c.translate(X,Y); c.rotate(ang); c.scale(s,s); x.poly([(-17,-6),(8,-6),(17,0),(8,6),(-17,6)],col,a); x.rect(-9,-4,12,8,'#fff4e2',a); x.circ(-13,0,2.4,'#24404f',a); c.restore(); c.new_path()
def barge(x,X,Y,S,a=1.,cab=0.,L=52.):
    """sinking barge from the side, straddling the piece; Y water line, cab = depth of the cables in meters"""
    x.rect(X-L/2*S,Y-3.4*S,L*S,5.4*S,'#5f7680',a,r=3); x.rect(X-L*.42*S,Y-9.5*S,L*.2*S,6.2*S,'#e9dcc6',a); x.rect(X-3*S,Y-13*S,20*S,9.6*S,'steel',a*.0); 
    for d in(-13,13): x.poly([(X+(d-4)*S,Y-3.4*S),(X+d*S,Y-14*S),(X+(d+4)*S,Y-3.4*S)],None,stroke='steel',w=max(3,.8*S),close=False,sa=a); x.line(X+d*S,Y-14*S,X+d*S,Y+cab*S,'#e8eef0',max(2,.4*S),a)
    x.line(X-13*S,Y-14*S,X+13*S,Y-14*S,'steel',max(3,.8*S),a)
def longbox(x,X,Y,S,n=8,a=1.,bulk=True,inner='#22313b',gap=11,bw=0.,L=180.,lights=True):
    """one piece from the side, cut open: X left end, Y underside, S px per meter"""
    w=L*S; h=TH*S; x.rect(X,Y-h,w,h,inner,a); x.conc(X,Y-h,w,1.5*S,a,gap,False); x.conc(X,Y-1.5*S,w,1.5*S,a,gap,False)
    if lights: x.rect(X+2*S,Y-h+2.*S,w-4*S,.4*S,'#ffe2a8',.6*a)
    for i in range(1,n): u=X+w*i/n; x.line(u,Y-h,u,Y-h+1.5*S,'ink',max(1.5,.35*S),.8*a); x.line(u,Y-1.5*S,u,Y,'ink',max(1.5,.35*S),.8*a); x.line(u,Y-h+1.5*S,u,Y-1.5*S,'mut',1.5,.35*a)
    if bulk:
        for u in(X+(1.2+bw)*S,X+w-(1.2+bw)*S): x.rect(u-.45*S,Y-h+1.5*S,.9*S,h-3*S,'steel',a)
    x.rect(X,Y-h,w,h,None,stroke='txt',lw=2,sa=.6*a)
def carrier(x,X,Y,s,a=1.):
    """aircraft carrier from the side, 333 m"""
    q=lambda l:[(X+m*s,Y-z*s) for m,z in l]; x.poly(q([(-158,-8),(140,-8),(166,19),(-166,19),(-162,4)]),'#5f7680',a); x.poly(q([(30,19),(66,19),(64,36),(56,36),(55,47),(44,47),(43,36),(32,36)]),'#8fa3ab',a); x.line(X+50*s,Y-47*s,X+50*s,Y-60*s,'#8fa3ab',max(2,2*s),a)
    for m in(-120,-90,-60,96,122): x.poly(q([(m-8,19.6),(m+9,20.6),(m+2,23),(m-4,23),(m-7,27),(m-9,27)]),'#c9d3d6',a)

# 1 ---------------------------------------------------------------
def intro(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]; c=x.c
    K=KX([(0,-1700,10,-34,17,1500,960,560,1),(b[0]+2.4,-1360,5,-20,20,760,960,560,1),(b[1]-.2,-1190,0,-6,24,420,960,560,1),(b[1]+1.7,1180,0,10,19,620,960,560,1),(b[2]-.2,1230,0,20,17,700,960,560,1),(b[2]+1.6,60,-30,8,7,430,960,590,1.),(b[3]-.2,10,-30,2,7,400,960,590,1.),(b[3]+1.2,20,-24,-4,7,300,960,560,1.),(b[4]-.3,20,-24,-7,7,290,960,560,1.),(b[4]+1.6,-1900,0,-20,13,2000,960,330,1),(b[5]-.1,-1900,0,-15,13,2000,960,330,1),(b[5]+1.5,0,-20,2,6,2300,960,530,4.2),(D,0,-20,-4,7,2250,960,560,4.2)])
    cam=K(t); f=1-sg(t,b[2]-.1,1.2)*(1-sg(t,b[4]-.4,1.)); swp=None
    if t>b[5]+1.2: swp=mix(-2300,2400,ss((t-b[5]-1.2)/3.2))
    if swp is not None and swp<2390:
        ocean(x,cam,front=1,t=t); link(x,cam,t); p=cam.p1(swp,YC,0)[0]; c.save(); c.rectangle(0,0,p,H); c.clip(); ocean(x,cam,front=0,t=t); link(x,cam,t,cut=True); c.restore(); x.line(p,0,p,H,'cut',6)
    else:
        cut=swp is not None or f<.98; ocean(x,cam,front=0 if cut else 1,t=t); hi=(5,win(t,fr(q,2,.45),b[3],.4)); link(x,cam,t,cut=cut,hl=hi if hi[1]>0 else None)
        if swp is None and cut: seafront(x,cam,f)
    k=win(t,fr(q,0,.55),b[1]-.1,.35)
    if k>0:
        p=cam.p1(-1180,0,-1); pu=.5+.5*math.sin(t*5); x.circ(p[0],p[1],46+10*pu,None,k,stroke='cut',w=6); x.lab(p[0]+40,p[1]-26,p[0]+150,p[1]-150,'The road goes under',sg(t,fr(q,0,.6)),size=52,a=k)
    k=win(t,b[1]+.3,b[2]-.1,.35); big(x,'4 miles later',960,280,130,'txt',k,'c')
    k=win(t,fr(q,2,.42),b[3]-.1,.4)
    if k>0:
        A,B=cam.p1(-HT+5*EL,YC,tb(0)+TH+1),cam.p1(-HT+6*EL,YC,tb(90)+TH+1); x.text('80,000 tons',(A[0]+B[0])/2,A[1]-30,78,'txt',k,'c','an',sh=1); x.line(A[0],A[1]-12,B[0],B[1]-12,'steel',4,k)
        kk=k*sg(t,fr(q,2,.66),.5); S=1.55; X=960; Y=268; panel(x,X-300,92,600,222,.86,kk); carrier(x,X,Y-20,S,kk); x.text('Aircraft carrier: 97,000 tons',X,292,32,'txt',kk,'c','sb')
    a=win(t,b[3]+.6,b[4]-.2,.4)
    if a>0:
        u=70; A,B=cam.p1(u,YC,0),cam.p1(u,YC,tb(u)); kk=sg(t,fr(q,3,.16),.8); x.dim(A[0],A[1],B[0],B[1],'150 ft',kk,size=66,off=24,a=a); p=cam.p1(-75,YC,-20); x.text('Mud',p[0],p[1]+12,52,'#f0d5a0',a*sg(t,b[3]+.3),'c','b',sh=1)
        kk=sg(t,fr(q,3,.52),.4)*a
        if kk>0:
            z0,z1=tb(-90)+1.6,tb(-90)+TH-1.6; p=cam.p1(-90,YC,(z0+z1)/2); s=cam.sc((-90,YC,-38)); r=np.random.default_rng(4); x.circ(p[0],p[1],8*s*(1+.06*math.sin(t*8)),None,kk,stroke='cut',w=7)
            for i in range(40):
                f0=(r.random()+t*1.5)%1; sg0=1 if i%2 else -1; x.circ(p[0]+sg0*f0*34*s*(.4+r.random()),p[1]-3.6*s+8*s*f0*f0+r.uniform(-1,1)*s,2.2+3*r.random(),'#bfe4f6',kk*(1-f0))
    a=win(t,b[4],b[5]-.02,.3)
    if a>0:
        for i,(s,d) in enumerate((('Why sink half a bridge?',.02),('How do you build on mud?',.28),('Two boxes, no leak?',.56))): x.text(s,120,600+i*96,62,'txt',a*sg(t,fr(q,4,d),.35),'l','b',sh=1)
    k=eo((t-e-.25)/.7)
    if k>0: 
        x.rect(96,130,14,330*k,'cut'); c.save(); c.rectangle(110,70,1600*k,460); c.clip(); x.text('HONG KONG-MACAO BRIDGE',140,282,152,'txt',1,'l','an',sh=.7); x.text('HOW WAS IT BUILT?',140,442,124,'cut',1,'l','an',sh=.7); c.restore()

# 2 ---------------------------------------------------------------
def smooth(P0,seed=12,amp=9,n=160):
    p=np.array(P0,float); u=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; v=np.linspace(0,u[-1],n); w=PchipInterpolator(u,p)(v); r=np.random.default_rng(seed); k=np.convolve(r.normal(size=(n+12)),np.ones(13)/13,'valid')*amp; w[:,1]+=k[:n]*np.minimum(1,np.minimum(np.arange(n),np.arange(n)[::-1])/12); return w.tolist()
WEST=smooth([(690,-10),(700,110),(650,230),(570,330),(500,420),(470,520),(448,600),(408,690),(330,770),(250,870),(180,960),(150,1095)])+[(-20,1095),(-20,-10)]
EAST=smooth([(850,-10),(890,120),(970,240),(1090,325),(1210,380),(1330,410),(1420,395),(1500,425),(1600,470),(1720,500),(1940,480)],5)+[(1940,-10)]
LAN=smooth([(1282,640),(1300,590),(1370,560),(1470,565),(1570,590),(1600,640),(1540,700),(1430,730),(1330,715),(1282,640)],7,5,90); HKI=smooth([(1690,640),(1740,600),(1830,605),(1880,650),(1810,700),(1720,690),(1690,640)],8,4,70)
AIR=[(1322,520),(1440,508),(1446,540),(1328,553)]
ROUTE=[(456,612),(620,622),(820,606),(960,592),(1110,574),(1230,556),(1322,540)]; _ru=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(ROUTE,float),axis=0).T))]; _rp=PchipInterpolator(_ru/_ru[-1],np.array(ROUTE,float))
AROUND=[(456,600),(440,480),(500,350),(600,220),(660,90),(740,40),(850,60),(930,170),(1060,290),(1210,350),(1400,370),(1560,430),(1640,474)]; _au=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(AROUND,float),axis=0).T))]; _ap=PchipInterpolator(_au/_au[-1],np.array(AROUND,float))
def chart(x,t,a=1.,names=1.):
    c=x.c; x.rect(0,0,W,H,'#1c5a73',a); r=np.random.default_rng(6)
    for i in range(110): X,Y=(r.random()*W+t*5)%W,r.random()*H; x.line(X,Y,X+18+30*r.random(),Y,'txt',1.6,.12*a)
    for P0,col in((WEST,'#7d7550'),(EAST,'#8c7f5c'),(LAN,'#7d7550'),(HKI,'#8c7f5c'),(AIR,'#a9a094')):
        c.move_to(*P0[0]); [c.line_to(*p) for p in P0[1:]]; c.close_path(); x.col(col,a); c.fill_preserve(); x.col('#e7cf9c',a); c.set_line_width(5); c.stroke()
    if names>0: 
        for s,X,Y,z in(('Zhuhai',300,560,44),('Macao',300,700,44),('Hong Kong',1700,420,44),('Mainland China',330,250,34)): x.text(s,X,Y,z,'txt',a*names,'c','b',sh=1)
        for X,Y in((430,612),(398,694),(1640,474)): x.circ(X,Y,8,'txt',a*names)
def path_(x,f,k0,k1,col,w,a=1.,dash=None,n=80):
    if k1<=k0: return
    x.c.set_dash(dash or []); x.poly([tuple(f(k0+(k1-k0)*i/n)) for i in range(n+1)],None,stroke=col,w=w,close=False,sa=a); x.c.set_dash([])
def person(x,X,Y,l,n,s2=None,k=1.,a=1.):
    x.rect(X,Y-34,8,118*k,'cut',a*k); x.text(l,X+30,Y-8,27,'mut',a*k,'l','sb',sh=1); x.text(n,X+30,Y+46,54,'txt',a*k,'l','b',sh=1)
    if s2: x.text(s2,X+30,Y+84,28,'mut',a*k,'l','m',sh=1)
def idea(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; m=float(t<b[3]+.35 or t>b[5]-.2)
    if m>0:
        chart(x,t); k=sg(t,fr(q,0,.25),.4)*(1-sg(t,b[1]-.1,.4)); pu=.5+.5*math.sin(t*4)
        x.circ(1640,474,34+8*pu,None,k,stroke='steel',w=5); k=sg(t,fr(q,0,.62),.4)*(1-sg(t,b[1]-.1,.4)); x.circ(415,650,66+8*pu,None,k,stroke='steel',w=5)
        k=ss((t-b[1])/2.6); al=1-.75*sg(t,b[2],.6) if t<b[5]-.2 else 0
        if t>b[1] and al>0:
            path_(x,_ap,0,k,'#ffe2a8',7,al,[18,12]); p=_ap(k); x.rect(p[0]-15,p[1]-9,30,18,'cut',al,r=5); x.text(f'{max(1,round(4*k)):.0f} hour'+('s' if k>.38 else ''),1010,190,110,'steel',al*sg(t,b[1]+.4)*(1-sg(t,b[2]-.1,.3)),'l','an',sh=1); x.text('by land, up to',1014,66,38,'txt',al*sg(t,b[1]+.4)*(1-sg(t,b[2]-.1,.3)),'l','b',sh=1)
        k=win(t,b[2]-.1,b[3]+.5,.4)
        if k>0: panel(x,960,120,520,170,.78,k); person(x,990,180,'1983, HONG KONG DEVELOPER','Gordon Wu','Proposed the crossing',sg(t,fr(q,2,.12)),k)
        k=ss((t-fr(q,2,.55))/1.5); path_(x,_rp,0,k,'steel',9,(1 if t<b[3]+.5 else 0),[22,13])
        k=ss((t-b[5]-.1)/1.9)
        if t>b[5]-.2:
            path_(x,_rp,0,k,'cut',11); kk=sg(t,b[5]+.3,.5); big(x,f'{34*cl((t-b[5]-.3)/1.5):.0f} miles',800,300,150,'txt',kk,'l'); 
            g=sg(t,fr(q,5,.72),.4)
            if g>0:
                p=_rp(.70); path_(x,_rp,.60,.80,'#1c5a73',15,g); path_(x,_rp,.60,.80,'steel',7,g*(.55+.45*math.sin(t*7)),[13,11]); x.circ(p[0],p[1],104+7*pu,None,g,stroke='steel',w=6); x.text('One spot',p[0],p[1]+170,52,'steel',g,'c','b',sh=1)
        note(x,'Schematic map')
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            flat(x); Y=520; k=eo((t-b[3])/1.8); sea2(x,0,Y,W,360,t); x.rect(0,730,W,H,'mud'); x.line(0,730,W,730,'#f3d9a8',3); w=lambda u:u<=1920*k
            zt=lambda X:Y+16+190*(ss((X-560)/250)*(1-ss((X-1110)/250)))
            for X0,X1 in((-10,500),(1420,1930)):
                x.rect(X0,Y-56,(X1-X0),14,'#e3d8c6',k); [x.rect(X0+i*62+20,Y-44,12,256,'#a99d8c',k) for i in range(int((X1-X0)/62))]
            for X0 in(490,1330): x.poly([(X0-40,740),(X0,Y-36),(X0+110,Y-36),(X0+150,740)],'sand',k,stroke='#f3d9a8',w=3)
            P1=[(X,zt(X)) for X in np.linspace(560,1370,60)]; x.poly(P1+[(p[0],p[1]+46) for p in P1[::-1]],'cut',k,stroke='txt',w=2,sa=.6*k); x.poly([(p[0],p[1]+9) for p in P1]+[(p[0],p[1]+37) for p in P1[::-1]],'#22313b',k)
            for i in range(7):
                u=((t*.09+i/7)%1)*1920; yy=Y-60 if (u<520 or u>1410) else zt(u)+33 if 570<u<1360 else Y-40; x.rect(u-13,yy-12,26,13,CARC[i%4],k,r=3)
            u=960+260*math.sin(t*.25); ships(x,u,Y,1.7,a=k)
            x.text('Chesapeake Bay Bridge-Tunnel',960,250,66,'txt',sg(t,fr(q,3,.40)),'c','b',sh=1); x.text('Virginia, USA',960,312,44,'steel',sg(t,fr(q,3,.28)),'c','b',sh=1); note(x,'Schematic, not to scale')
            for X0,X1,s in((60,440,'Bridge'),(620,1310,'Tunnel'),(1480,1860,'Bridge')): kk=sg(t,b[3]+1.6,.5); x.text(s,(X0+X1)/2,(Y-90) if s=='Bridge' else 810,40,'mut' if s=='Bridge' else 'cut',kk,'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.3)
    if a>0:
        def f():
            flat(x); X0,X1,Y=230,1690,560; k=ss((t-b[4]-.1)/2.9); x.line(X0,Y,X1,Y,'mut',6,.6); x.line(X0,Y,mix(X0,X1,k),Y,'cut',9)
            for i in range(27): X=mix(X0,X1,i/26); x.line(X,Y-(26 if i in(0,26) else 13),X,Y+(26 if i in(0,26) else 13),'txt' if k*26>=i else 'mut',4 if i in(0,26) else 2.5,1 if k*26>=i else .5)
            big(x,f'{1983+26*k:.0f}',960,380,220,'txt',1,'c'); x.text('1983',X0,Y+84,48,'mut',1,'c','b'); x.text('2009',X1,Y+84,48,'mut' if k<1 else 'cut',1,'c','b'); x.text('Work begins',X1,Y+128,34,'txt',sg(k,.95,.05),'c','sb'); x.text('26 years',960,Y+110,64,'steel',sg(t,b[4]+.4),'c','b')
            r=np.random.default_rng(2)       # plans pile up
            for i in range(int(16*k)): X=430+i*66; c.save(); c.translate(X,760+r.uniform(-12,12)); c.rotate(r.uniform(-.2,.2)); x.rect(-34,-44,68,88,'#e9dcc6',.9,r=3); [x.line(-24,-28+j*14,24-r.random()*14,-28+j*14,'#7d8a90',3) for j in range(5)]; c.restore(); c.new_path()
        grp(x,a,f)

# 3 ---------------------------------------------------------------
def cstay(x,X,Y,s,zd,zt,a=1.,half=229,out=260,col='#e6dccb',w=7,cc='#f3dcc0',cab=1.):
    """flat side view of a cable-stayed bridge; zd deck height, zt tower height"""
    y=lambda z:Y-z*s; x.rect(X-(half+out)*s,y(zd),2*(half+out)*s,5*s,'#e3d8c6',a); x.line(X-(half+out)*s,y(zd),X+(half+out)*s,y(zd),'txt',2,.6*a)
    for d in(-1,1):
        u=X+d*half*s; x.rect(u-w/2*s,y(zt),w*s,zt*s+6*s,col,a)
        if cab>0:
            for i in range(11):
                for e in(-1,1): x.line(u,y(zd+(zt-zd)*(.55+.04*i)),u+e*(20+i*19)*s,y(zd),cc,1.8,.8*a*cab)
    for d in(-1,1):
        for i in range(2): x.rect(X+d*(half+105+i*110)*s-4*s,y(zd-4),8*s,(zd+4)*s,'#a99d8c',a)
def why(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.35)
    if a>0:
        x.rect(0,0,W,H,'#1c5a73'); r=np.random.default_rng(6)
        for i in range(120): X,Y=r.random()*W,(r.random()*H+t*4)%H; x.line(X,Y,X+18+30*r.random(),Y,'txt',1.6,.12)
        x.rect(620,0,560,H,'#164a60',.55); [x.line(X,0,X,H,'#bfe0ec',3,.4,dash=[26,20]) for X in(620,1180)]; r=np.random.default_rng(14); n=int(64*eo((t-.2)/2.6))
        for i in range(64):
            d=1 if i%2 else -1; big_=i%5==0; X=(660+r.random()*200 if d>0 else 940+r.random()*200) if i<34 else r.uniform(60,1860); Y=(r.random()*1300+d*t*(34 if i<34 else 52))%1300-110; s=(1.9 if big_ else 1.15) if i<34 else .75
            if i<n: c.save(); c.translate(X,Y); c.rotate(d*math.pi/2); x.poly([(-44*s,-9*s),(28*s,-9*s),(46*s,0),(28*s,9*s),(-44*s,9*s)],['#24404f','#8a4a38','#5f7680','#e9dcc6'][i%4]); [x.rect((-26+j*13)*s,-6*s,10*s,12*s,CARC[(i+j)%4],.9) for j in range(4)] if i<34 else 0; x.line(-46*s,0,-90*s,0,'txt',3,.25); c.restore(); c.new_path()
        x.rect(0,140,W,222,'#0b1722',.55*sg(t,b[0]+.2)); big(x,f'{4000*eo((t-b[0]-.1)/2.2):,.0f}',960,284,150,'txt',sg(t,b[0]+.1),'c'); x.text('ships and boats a day, at most',960,340,36,'steel',sg(t,b[0]+.9),'c','b',sh=1)
    a=sg(t,b[1]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            S=1.62; Y=600; X=860; dusk2(x,Y); x.rect(0,Y-1,W,16,'#dba468'); sea2(x,0,Y,W,54,t); ground2(x,0,W,[(Y+46,Y+130,'mud'),(Y+130,Y+230,'mud2'),(Y+230,H,'clay')]); y=lambda z:Y-z*S
            u=ss((t-b[1])/2.6); lo=sg(t,b[4]-.1,.6)*(1-sg(t,fr(q,4,.40),.7)); hi=sg(t,fr(q,4,.36),.5)*(1-sg(t,fr(q,4,.70),.5)); go=ss((t-fr(q,4,.74))/1.6)
            k=sg(t,b[2]-.1,.6); zd=mix(18,76,ss((t-fr(q,2,.12))/1.6)); zt=mix(50,238,ss((t-fr(q,2,.55))/1.7)); zd=mix(zd,24,lo); zt=mix(max(zt,zd+42),100,lo)
            xs=mix(-330,X,u) if t<b[4] else mix(X,X-250,ss((t-b[4])/.8)*lo)
            # airport and flight path
            kp=sg(t,b[3]-.1,.6)
            if kp>0:
                x.rect(1590,Y-14,340,60,'#a9a094',kp); x.rect(1590,Y-20,340,8,'road',kp); x.poly([(1740,Y-20),(1740,Y-54),(1800,Y-66),(1920,Y-66),(1920,Y-20)],'#8fa3ab',kp); x.text('Airport',1655,Y+82,38,'txt',kp,'c','b',sh=1)
                x.line(110,y(262),1610,Y-24,'cut',5,.0); g=C.LinearGradient(0,150,0,y(176)); g.add_color_stop_rgba(0,*P['cut'],.0); g.add_color_stop_rgba(1,*P['cut'],.30*kp*(1-go)); c.set_source(g); c.rectangle(0,130,W,y(176)-130); c.fill(); x.line(0,y(176),W,y(176),'cut',4,kp*(1-go*.8),dash=[20,13]); x.text('Keep clear for planes',1330,y(176)-20,40,'cut',kp*sg(t,b[3]+.6)*(1-go),'l','b',sh=1)
                for i in range(2): f0=((t-b[3])*.14+i*.5)%1; plane(x,mix(60,1600,f0),mix(175,Y-60,f0**2.2),1.5,kp*min(1,(1-f0)*9),.10+.22*f0)
            if k*(1-go)>0:
                bad=max(sg(t,fr(q,3,.45),.4)*(1-lo),hi*.9) if t>b[3] else 0; cc=mixc(hx('#e6dccb'),P['cut'],cl(bad)*(.7+.3*math.sin(t*7))); cstay(x,X,Y,S,zd,zt,k*(1-go),half=229,col=cc,w=9)
            ships(x,xs,Y,3.0*S/1.0*1.0,a=1,kind='tank',col='#24404f'); kk=win(t,fr(q,1,.45),b[2]-.05,.4); x.text('300,000 tons',X,Y-150,96,'txt',kk,'c','an',sh=1); x.dim(xs-165*S*1.0,Y+84,xs+180*S,Y+84,'',sg(t,fr(q,1,.45),.8)*(t<b[2]),a=1-sg(t,b[2]-.3,.3)) ; x.text('One ship, longer than 3 football fields' if False else 'Main channel',X,Y+150,40,'#bfe0ec',kk,'c','b',sh=1)
            kk=win(t,fr(q,2,.55),b[3]-.1,.35); x.text('Taller towers',X+229*S+34,y(196),46,'steel',kk,'l','b',sh=1); kk=win(t,fr(q,2,.12)+.6,b[3]-.1,.35)
            if kk>0: x.dim(X-330*S+20,Y,X-330*S+20,y(zd),'High road',kk,size=42,al='r',off=18)
            for s,k1 in(('TOO LOW',lo),('TOO HIGH',hi)): x.text(s,X,300 if s=='TOO LOW' else 470,150,'cut',k1 if s=='TOO LOW' else k1*(t>fr(q,4,.36)),'c','an',sh=1)
            if go>0:
                zz=lambda u_:Y+20+128*(1-abs((u_-X)/620)**2.2) if abs(u_-X)<620 else Y-26; N=80; xe=mix(-10,1930,go); P1=[(v,zz(v)) for v in np.linspace(X-612,X+612,N) if v<xe]
                if len(P1)>1: x.poly(P1+[(p[0],p[1]+30) for p in P1[::-1]],'cut',1,stroke='txt',w=2); x.poly([(p[0],p[1]+7) for p in P1]+[(p[0],p[1]+23) for p in P1[::-1]],'#22313b')
                for i in range(8): v=((t*.10+i/8)%1)*1240+X-620; x.rect(v-9,zz(v)+12,18,9,CARC[i%4],1 if v<xe-20 else 0,r=3)
                x.text('Under both',X,Y+290 if False else 300,96,'good',sg(t,fr(q,4,.80)),'c','an',sh=1)
            if t<b[2]: x.text('',0,0,1)
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)
    if a>0:
        def f():
            cam=KX([(b[5]-.2,-1300,0,-16,9,900,900,560),(b[5]+3.5,-1200,0,-8,10,760,900,560),(D,-1160,0,0,12,740,900,560)])(t); ocean(x,cam,t=t,trench=0); us=span_(-3000,-1330,55); [deckseg(x,cam,[p,q_]) for p,q_ in zip(us,us[1:])]
            p=cam.p1(-1330,0,5.6); kk=sg(t,b[5]+.5,.4); r=.6+.4*math.sin(t*6); x.line(p[0],p[1]-60,p[0],p[1]+60,'cut',8,kk*r)
            for i in range(4): u=(t*.35+i/4)%1; A=[-1310+330*u,0,5-60*u*u]; Q=cam.p1(A[0],0,max(A[2],-1)); x.circ(*Q,7,'cut',kk*(1-u))
            x.text('?',p[0]+170,p[1]+30,190,'cut',win(t,fr(q,5,.12),fr(q,5,.56)),'l','an',sh=1); k=sg(t,fr(q,5,.52),.6)
            if k>0: O=cam.pj(np.column_stack([ISL[-1][0],np.zeros(len(ISL[-1][0]))])); c.set_dash([20,14],-t*20); x.poly(O,None,stroke='steel',w=6,sa=k*(.6+.4*math.sin(t*5))); c.set_dash([]); p=cam.p1(-1190,0,0); x.text('Needs land here',p[0]+40,p[1]-150,64,'steel',k,'c','b',sh=1); x.text('Nothing but open water',960,250,50,'txt',sg(t,fr(q,5,.80)),'c','b',sh=1)
        grp(x,a,f)

# 4 ---------------------------------------------------------------
def can(x,X,Yt,S,a=1.,h=50.,d=22.,cut=False,fill=0.,shake=0.):
    """steel can from the side; Yt its rim"""
    w=d*S; X0=X-w/2+shake; c=x.c
    if cut:
        x.rect(X0,Yt,w,h*S,'#2a3b46',.55*a); 
        if fill>0: x.rect(X0,Yt+h*S*(1-fill),w,h*S*fill,'sand',a)
        for u in(X0,X0+w): x.rect(u-3,Yt,6,h*S,'steel',a)
    else:
        g=C.LinearGradient(X0,0,X0+w,0); [g.add_color_stop_rgba(o,*hx(v),a) for o,v in((0,'#7c5a22'),(.28,'#ffd873'),(.55,'#d9a13f'),(1,'#6b4a1c'))]; c.set_source(g); c.rectangle(X0,Yt,w,h*S); c.fill()
        for i in range(1,9): x.line(X0,Yt+h*S*i/9,X0+w,Yt+h*S*i/9,'ink',1.6,.28*a)
        for i in range(1,7): u=X0+w*(.5-.5*math.cos(math.pi*i/7)); x.line(u,Yt,u,Yt+h*S,'ink',1.4,.20*a)
        c.save(); c.translate(X0+w/2,Yt); c.scale(1,.14); c.new_sub_path(); c.arc(0,0,w/2,0,2*math.pi); c.restore(); x.col('#3a2c18',a); c.fill_preserve(); x.col('#ffe39a',a); c.set_line_width(4); c.stroke()
def hammers(x,X,Yt,S,a=1.,t=0.,on=0.,d=22.):
    j=2.4*math.sin(t*40)*on
    x.rect(X-d*.62*S,Yt-7.6*S+j,d*1.24*S,2.4*S,'#5f7680',a,r=4); 
    for i in range(4):
        u=X+(-.42+i*.28)*d*S; x.rect(u-1.7*S,Yt-5.4*S+j,3.4*S,4.2*S,'cut',a,r=4); x.rect(u-.9*S,Yt-1.4*S+j,1.8*S,1.8*S,'#c9d3d6',a)
        if on>0: [x.line(u+e*2.6*S,Yt-4.8*S+k*1.6*S,u+e*(3.6+.6*math.sin(t*40+k))*S,Yt-4.8*S+k*1.6*S,'txt',3,.7*a*on) for e in(-1,1) for k in range(2)]
    x.line(X,Yt-7.6*S+j,X,-20,'#e8eef0',5,a); x.line(X-d*.55*S,Yt-7.4*S+j,X,Yt-15*S,'#e8eef0',3,a); x.line(X+d*.55*S,Yt-7.4*S+j,X,Yt-15*S,'#e8eef0',3,a)
def ringplan(x,X,Y,S,n,N,fill,a=1.,rx=IA,ry=IB):
    p=CANS[-1 if N==61 else 1]; cx=-IC if N==61 else IC; O=[(X+(u-cx)*S,Y-v*S) for u,v in p.tolist()]
    if fill>0: x.poly(O,'sand',a*fill)
    for i in range(N):
        if i<n: k=min(1,n-i); x.circ(O[i][0],O[i][1],14.6*S*.98*(2-k),'#7c5a22',a*k,stroke='steel',w=3); x.circ(O[i][0],O[i][1],8*S,'sand',a*fill)
def islands(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; S=7.2; Y=300; bedy=Y+10*S; cl0=Y+40*S
    a=float(t<b[1]+.35)
    if a>0:
        cam=KX([(0,-500,0,-10,15,3300,960,520),(b[1]+.4,0,0,0,17,3300,960,500)])(t); ocean(x,cam,t=t)
        for i,s in enumerate((-1,1)): k=sg(t,b[0]+.2+i*.5,.6); O=cam.pj(np.column_stack([ISL[s][0],np.zeros(len(ISL[s][0]))])); c.set_dash([20,14],-t*24); x.poly(O,'steel',.16*k,stroke='steel',w=6,sa=k); c.set_dash([]); p=cam.p1(s*IC,0,0); x.text(f'Island {i+1}',p[0],p[1]-54,60,'steel',k,'c','b',sh=1)
    def section(sub=0.):
        dusk2(x,Y); x.rect(0,Y-1,W,14,'#dba468'); sea2(x,0,Y,W,10*S+2,t); ground2(x,0,W,[(bedy,bedy+15*S,'mud'),(bedy+15*S,cl0,'mud2'),(cl0,H,'clay')])
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            section(); k=sg(t,fr(q,1,.10),.6); x.text('Soft mud',120,bedy+56,54,'#f0d5a0',k,'l','b',sh=1); x.dim(1560,bedy,1560,cl0,'',sg(t,fr(q,1,.22),1.)); x.text('up to 100 ft',1534,(bedy+cl0)/2+18,52,'txt',sg(t,fr(q,1,.30)),'r','b',sh=1); x.text('Firm ground',120,cl0+60,40,'mut',k,'l','b',sh=1)
            # rock dumped the usual way sinks into the mud
            r=np.random.default_rng(3); u=t-fr(q,1,.42)
            if u>-.2:
                x.poly([(620,Y-36),(1010,Y-36),(985,Y+16),(645,Y+16)],'#5f7680',1); x.rect(650,Y-86,70,52,'#e9dcc6')
                for i in range(150):
                    g=u-i*.022
                    if g<0: continue
                    X0=r.uniform(740,930); z=r.random(); sp=(X0-835)*(1+.8*min(1,g)); fall=min(1,g/.7); dep_=bedy+z*120-60*(1-abs(X0-835)/110)+min(1,g/3.2)*70; X1=835+sp*1.5*min(1,g/1.2); s=9+11*r.random(); yy=mix(Y+10,dep_,fall**1.5); x.poly([(X1+s*math.cos(a_+i),yy+s*.8*math.sin(a_+i)) for a_ in(0,1.2,2.3,3.5,4.9)],mixc(hx('#5b5148'),hx('#a2907a'),r.random()))
                for e in(-1,1): x.arrow(835+e*170,bedy+60,835+e*250,bedy+30+40*math.sin(t*3)*0,'cut',9,sg(u,1.4,.5))
                x.arrow(835,bedy+90,835,bedy+180,'cut',11,sg(u,1.4,.5)); x.text('It sinks and spreads',835,bedy+250,46,'cut',sg(u,1.7,.5),'c','b',sh=1)
            k=sg(t,fr(q,1,.62),.5); panel(x,1090,110,560,150,.86,k); x.text('The usual way',1120,162,34,'mut',k,'l','sb'); x.text('about 3 years',1120,232,64,'txt',k,'l','an'); 
        grp(x,a,f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            section(); k=ss((t-b[2]+.1)/1.6); yt=mix(-430,Y-26*S,k)+6*math.sin(t*1.3); X=860; can(x,X,yt+0,S); x.line(X,yt-15*S,X,-20,'#e8eef0',5); [x.line(X+e*10.6*S,yt,X,yt-15*S,'#e8eef0',3) for e in(-1,1)]
            x.dim(X-11*S,yt-40,X+11*S,yt-40,'',0); k=sg(t,fr(q,2,.30),.6); x.dim(X-11*S,yt+50*S+34,X+11*S,yt+50*S+34,'',k); x.text('72 ft across',X,yt+50*S+92,48,'txt',k,'c','b',sh=1); k=sg(t,fr(q,2,.50),.7); x.dim(X+11*S+40,yt,X+11*S+40,yt+50*S,'165 ft',k,size=62,off=24); k=sg(t,fr(q,2,.80),.5); big(x,'≈ 500 tons',X-11*S-60,yt+220,96,'steel',k,'r')
            x.rect(1180,Y-20,420,30,'#5f7680'); x.rect(1500,Y-76,80,58,'#e9dcc6'); human(x,1260,Y-20,1.78*S,a=1); x.circ(1260,Y-27,20,None,.9*sg(t,b[2]+1.2),stroke='txt',w=2.5); x.text('Worker, same scale',1196,Y+62,30,'txt',sg(t,b[2]+1.2),'l','sb',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            flat(x); k=eo((t-b[3])/.7); 
            for X,n,s1 in((470,'Soda can','drawn at the same size'),(1000,'Steel can','')):
                w,h=300,470; Y0=250; g=C.LinearGradient(X-w/2,0,X+w/2,0); st=((0,'#6b1f16'),(.3,'#ff8467'),(.6,'#c9452a'),(1,'#5a1a12')) if X<800 else ((0,'#7c5a22'),(.28,'#ffd873'),(.55,'#d9a13f'),(1,'#6b4a1c')); [g.add_color_stop_rgb(o,*hx(v)) for o,v in st]; c.set_source(g); c.rectangle(X-w/2,Y0,w,h*k); c.fill()
                c.save(); c.translate(X,Y0); c.scale(1,.16); c.new_sub_path(); c.arc(0,0,w/2,0,2*math.pi); c.restore(); x.col('#1c2a34'); c.fill_preserve(); x.col('txt'); c.set_line_width(4); c.stroke(); x.text(n,X,Y0+h+62,46,'txt',k,'c','b')
                if X<800: x.rect(X-w/2,Y0+130,w,26,'#fff4e2',.8*k); x.rect(X-w/2,Y0+330,w,26,'#fff4e2',.8*k)
            x.text('Drawn at the same size',735,Y0+h+118,34,'mut',sg(t,b[3]+.6),'c','sb')
            u=eo((t-fr(q,3,.42))/.8)
            if u>0:
                cx,cy,R=1440,470,218*u; x.line(470+150,470,cx-R*.94,cy-60,'mut',3,.6*u); x.line(1000+150,470,cx-R*.94,cy+60,'mut',3,.6*u); x.circ(cx,cy,R,'#0b1722',1,stroke='txt',w=6); c.save(); c.arc(cx,cy,R-3,0,2*math.pi); c.clip()
                x.rect(cx-126,cy-230,92,460,'cut'); x.hatch([(cx-126,cy-230),(cx-34,cy-230),(cx-34,cy+230),(cx-126,cy+230)],a=.5); x.rect(cx+66,cy-230,40,460,'steel'); c.restore(); c.new_path()
                kk=sg(t,fr(q,3,.62),.4); x.text('The walls, magnified',cx,cy-R-24,36,'mut',u,'c','sb'); x.text('Soda can',cx-80,cy+R+56,36,'cut',kk,'c','b'); x.text('Steel can',cx+100,cy+R+56,36,'steel',kk,'c','b'); 
            k=win(t,fr(q,3,.06),b[4]-.05,.4); x.text('5/8 inch of steel',1000,196,54,'steel',k,'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            section(); X=700; p=ss((t-fr(q,4,.42))/(q[4][1]-fr(q,4,.42)+.2)); on=win(t,fr(q,4,.38),q[4][1]+.35,.3); yt=mix(Y-34*S,Y-4*S,p); sh=1.8*math.sin(t*40)*on; can(x,X,yt,S,cut=True,shake=sh); hammers(x,X,yt,S,1,t,on)
            if on>0:
                for i in range(3):
                    r=(t*1.6+i/3)%1; c.new_sub_path(); 
                    for e in(-1,1): x.line(X+e*(11*S+14+60*r),yt+50*S-90,X+e*(11*S+14+60*r),yt+50*S-14,'#f0d5a0',4,on*(1-r))
            x.dim(X-11*S-46,bedy,X-11*S-46,cl0,'',sg(t,fr(q,4,.55),.8)); x.text('≈ 100 ft',X-11*S-72,(bedy+cl0)/2+18,56,'txt',sg(t,fr(q,4,.62)),'r','b',sh=1)
            k=sg(t,b[4]+.3,.5); panel(x,1130,140,530,560,.86,k); cx,cy=1395,440; x.text('Seen from above',cx,192,34,'mut',k,'c','sb'); x.circ(cx,cy,150,None,k,stroke='steel',w=9)
            for i in range(8):
                g=i*math.pi/4+.39; kk=sg(t,b[4]+.4+i*.09,.3); pu=1+.10*math.sin(t*40)*on; X1,Y1=cx+150*math.cos(g),cy+150*math.sin(g); x.circ(X1,Y1,33*pu,'cut',k*kk,stroke='txt',w=3); 
                for j in range(2): r=(t*2.2+j/2)%1; x.circ(X1,Y1,34+36*r,None,k*on*(1-r)*.8,stroke='cut',w=3)
            big(x,'8',cx,cy+44,130,'txt',k,'c'); x.text('hammers, one rhythm',cx,668,40,'txt',k*sg(t,fr(q,4,.70)),'c','b')
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)*(t<b[6]+.35)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#1c5a73'); r=np.random.default_rng(6)
            for i in range(100): X,Y1=(r.random()*W+t*5)%W,r.random()*H; x.line(X,Y1,X+18+30*r.random(),Y1,'txt',1.6,.12)
            p=cl((t-b[5]-.1)/(fr(q,5,.62)-b[5])); n=120*p; fi=ss((t-fr(q,5,.72))/1.4); SS=1.12
            ringplan(x,480,560,SS,min(61,n),61,fi); ringplan(x,1310,560,SS,max(0,n-61),59,fi); big(x,f'{int(n+.5)}',960,300,190,'txt',sg(t,b[5]),'c'); x.text('steel cans',960,356,44,'steel',sg(t,b[5]+.2),'c','b',sh=1)
            for X,s in((480,'West island'),(1310,'East island')): x.text(s,X,770,42,'txt',sg(t,b[5]+.4),'c','b',sh=1)
            [x.text('Filled in',X,575,46,'txt',fi,'c','b',sh=1) for X in(480,1310)]; note(x,'Seen from above, distance shortened')
        grp(x,a,f)
    a=sg(t,b[6]-.1,.4)
    if a>0:
        def f():
            cam=KX([(b[6]-.2,-1100,0,-24,24,1100,960,600),(b[6]+2.4,0,0,-4,17,3500,880,560),(D,0,0,2,17,3400,880,560)])(t); ocean(x,cam,t=t); link(x,cam,t,west=0,east=0,build=0,traffic=0,piers=0,cab=0,tow=0.001,green=False,road_=False)
            for s in(-1,1): 
                O=[(u,v) for u,v in CANS[s].tolist()]; s_=cam.sc((s*IC,0,0))
                for u,v in sorted(O,key=lambda p:-p[1]): p=cam.p1(u,v,ISW+1); 
            k=sg(t,b[6]+.1,.4); big(x,'7 months',960,250,150,'txt',k,'c'); x.text('instead of about 3 years',960,316,46,'steel',sg(t,b[6]+1.2),'c','b',sh=1)
        grp(x,a,f)
    if t>b[1]: gauge2(x,(-40,3),txt='Island')
