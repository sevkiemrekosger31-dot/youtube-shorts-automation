from eng2 import *
FF='#58a868'
def field(x,X,Y,w,h,a=1.):
    """football field seen from the side: a green strip with yard lines"""
    x.rect(X,Y,w,h,FF,a); [x.line(X+w*i/10,Y,X+w*i/10,Y+h,'txt',2.5,.85*a) for i in range(11)]
    for u in (0,w): x.line(X+u,Y,X+u,Y-34,'steel',4,a); 
def flame(x,X,Y,h,t,a=1.,seed=0):
    r=np.random.default_rng(seed); 
    for i in range(3): q=h*(1-.25*i)*(.85+.15*math.sin(t*7+i*2+seed)); w=h*.34*(1-.28*i); c=x.c; c.move_to(X-w,Y); c.curve_to(X-w*1.2,Y-q*.45,X-w*.2,Y-q*.55,X+w*.15*math.sin(t*5+i),Y-q); c.curve_to(X+w*.5,Y-q*.6,X+w*1.2,Y-q*.4,X+w,Y); c.close_path(); x.col(('#ff6a48','#ff9a3c','#ffe08a')[i],a); c.fill()

# 1 ---------------------------------------------------------------
def opening(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]
    K=Keys3([(0,0,-70,130,-17,22,1040,960,560),(b[0]+4.,0,-70,120,-10,21,780,960,550),(b[1]-.1,0,-70,118,-6,20,740,960,550),(b[1]+3.4,0,40,90,4,15,560,960,560),(b[2]+.5,0,40,90,8,15,560,960,560)]); K2=Keys3([(b[2]-.1,0,-40,100,44,15,720,960,560),(b[2]+3.2,0,-10,80,66,11,520,980,560),(b[3]+.5,0,-10,80,68,11,520,980,560)]); K3=Keys3([(b[3]-.1,0,-60,115,7,26,900,1330,520),(b[4]-.2,0,-60,110,15,25,860,1330,520),(b[4]+1.,0,-60,110,22,24,840,1320,520),(b[4]+4.2,0,-60,105,55,15,780,1290,540),(D,0,-60,105,64,14,760,1290,540)]); cam=K(t) if t<b[3]-.1 else K3(t); cam2=K2(t)
    if t<b[1]+.5:
        g=sg(t,b[0]+.3,1.6)*(.86+.14*math.sin(t*2.2)); st=mixc(CONC1,hx('#ff7a35'),.82*g); st='#%02x%02x%02x'%tuple(int(255*v) for v in st); scene3(x,cam,t,style=st)
        k=sg(t,b[0]+.6,.5)*(1-sg(t,b[1]-.3,.4))
        if k>0:
            for i in range(9):
                p=cam.p1(-90+i*22,-60,232); y0=p[1]-10; c=x.c; ph=t*2.4+i; c.move_to(p[0],y0); [c.line_to(p[0]+12*math.sin(ph+j*.7),y0-j*13) for j in range(1,11)]; x.col('#ffd9a0',.45*k); c.set_line_width(5); c.stroke()
            f=cl((t-b[0]-.9)/(q[0][1]-b[0]-1.6)); yr=[1935,1955,1975,1995,2015]; i=min(5,int(f*6)); x.text('Still cooling' ,120,270,64,'txt',k,'l','b',sh=1); x.text('TODAY' if i>4 else str(yr[i]),120,432,150,'cut' if i>4 else 'steel',k,'l','an',sh=1)
    a=sg(t,b[1]-.05,.45)*(t<b[2]+.45)
    if a>0:
        grp(x,a,lambda: scene3(x,cam,t*1.6,up=ZW,h=0,tw=False)); p=cam.p1(12,-60,ZW); x.lab(p[0],p[1],1240,420,'Colorado River',sg(t,b[1]+1.2,.7),size=48,a=a*(1-sg(t,b[1]+(q[1][1]-b[1])*.56,.4)),col='#bfe6f5')
        k=sg(t,b[1]+(q[1][1]-b[1])*.62,.6)*a
        if k>0:
            P0=[cam.p1(float(v),float(yup(v,h)),h) for h,vs in ((HD,np.linspace(-129,129,16)),) for v in vs]; B=[cam.p1(s*float(wz(z)),float(yup(wz(z),z)),z) for s,zs in ((1,np.linspace(HD,ZW,9)),(-1,np.linspace(ZW,HD,9))) for z in zs]; c=x.c; c.set_dash([18,12],t*20); x.poly(P0+B,'cut',.22*k,stroke='cut',w=5,sa=k); c.set_dash([]); m=cam.p1(0,0,150); x.text('The dam goes here',m[0],m[1],50,'txt',k,'c','b',sh=1)
    a=sg(t,b[2]-.05,.45)*(t<b[3]+.4)
    if a>0:
        def f():
            cam=cam2; scene3(x,cam,t,cut=0.,joints=False); L=q[2][1]-b[2]
            for i in range(8):
                z=ZB+8+i*20.5; k=eo((t-b[2]-1.-(7-i)*.10)/.8); ln=110*(ZLK-z)/(ZLK-ZB)+6; y0=float(yup(0,z)); A=cam.p1(0,y0+ln*k+6+2*math.sin(t*4),z); B=cam.p1(0,y0+3,z); x.arrow(*A,*B,'txt',9,k)
        grp(x,a,f); k=a*sg(t,b[2]+2.6,.5); x.text('45,000 lb',110,330,130,'txt',k,'l','an',sh=1); x.text('on every square foot',114,392,44,'cut',k,'l','b',sh=1)
    if t>b[3]-.05:
        a=sg(t,b[3]-.05,.4); c0=mix(-133,0,ss((t-b[4]-.9)/3.3)) if t>b[4]+.35 else None; cf=sg(t,b[4]+.35,.55)
        def f():
            if cf<1: scene3(x,cam,t)
            if cf>0: grp(x,cf,lambda: scene3(x,cam,t,cut=c0,joints=True))
            if c0 is not None and c0<-.5: yd,yu=float(ydn(c0,HD)),float(yup(c0,HD)); x.line(*cam.p1(c0,yd-60,HD+7),*cam.p1(c0,yu+60,HD+7),'cut',6,cf); x.line(*cam.p1(c0,yd-120,HD+7),*cam.p1(c0,yu+120,HD+7),'cut',2,.5*cf)
        grp(x,a,f); a=win(t,b[3],b[4],.3); r=q[3][1]-b[3]
        if a>0:
            for i,(s,d) in enumerate((('Build in a river?',.1),('Cool a mountain of concrete?',r*.30),("Why doesn't it get pushed away?",r*.62))): x.text(s,120,330+i*105,64,'txt',a*sg(t,b[3]+d,.35),'l','b',sh=1)
    k=eo((t-e-.25)/.7)
    if k>0: x.rect(96,300,14,330*k,'cut'); x.c.save(); x.c.rectangle(110,230,1000*k,480); x.c.clip(); x.text('HOOVER DAM',140,455,176,'txt',1,'l','an',sh=.7); x.text('HOW WAS IT BUILT?',140,612,120,'cut',1,'l','an',sh=.7); x.c.restore()

# 2 ---------------------------------------------------------------
RIV=[(1330,90),(1290,170),(1180,225),(1085,262),(1060,330),(1078,420),(1046,500),(1064,585),(1030,665),(1042,740),(1010,800),(1020,960)]
def smooth(p,n=140): p=np.array(p,float); d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; f=PchipInterpolator(d,p); return [tuple(v) for v in f(np.linspace(0,d[-1],n))]
RIVS=smooth(RIV); BRK=smooth([(1034,690),(960,735),(880,742),(790,700),(700,655),(610,610)],60)
VAL=[(500,480),(590,452),(690,520),(760,610),(800,700),(770,770),(680,762),(590,690),(520,600)]
def blob(p,k,cx,cy): return [(cx+(a-cx)*k,cy+(b-cy)*k) for a,b in smooth(p+[p[0]],90)]
def gorge(x,t,s=2.35,cx=850,Yb=800):
    """the canyon cut straight across, true proportions"""
    c=x.c; paint(x,sky('dusk',640)); X=lambda v:cx+v*s; Y=lambda z:Yb-z*s; zz=np.linspace(0,300,40); w=wz(zz); j=6*np.sin(zz/9)+4*np.sin(zz/4+1); x.rect(0,Y(316),W,H,'#7a5b45')
    for z0,co in ((240,'#6f543f'),(150,'#62493b'),(60,'#54413a')): x.poly([(i*40,Y(z0)+9*math.sin(i*.5+z0)) for i in range(50)]+[(W+80,H),(0,H)],co)
    rocktex(x,X,Y,-360,360,-60,300,90); hole=[(X(-250),Y(330))]+[(X(-v-u),Y(z)) for v,u,z in zip(w[::-1],j[::-1],zz[::-1])]+[(X(v+u),Y(z)) for v,u,z in zip(w,j,zz)]+[(X(250),Y(330))]
    c.save(); c.move_to(*hole[0]); [c.line_to(*p) for p in hole[1:]]; c.close_path(); c.clip(); paint(x,sky('dusk',720)); x.rect(0,Y(ZW),W,H,'#3f87a5'); x.rect(0,Y(ZB),W,H,'#a98257')
    for i in range(9): x.line(X(-50+i*12)+8*math.sin(t*3+i),Y(ZW-1.6),X(-44+i*12)+8*math.sin(t*3+i),Y(ZW-1.6),'#cfe3ea',3)
    c.restore(); x.poly(hole[1:-1],None,stroke='#f3d9a8',w=4,close=False); return X,Y,w,j,zz
def river(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[4]+.4:
        paint(x,sky('flat')); land=[(0,0),(W,0),(W,H),(0,H)]; x.poly(land,'#1b303c'); 
        x.poly(smooth([(330,-20),(420,160),(560,300),(690,390),(760,560),(860,760),(905,1100)],50)+[(-20,1100),(-20,-20)],'#22394a'); grid(x,.07); r=np.random.default_rng(3)
        for i in range(34):
            X,Y=r.random()*W,120+r.random()*800
            if 440<X<1150: continue
            s=16+20*r.random(); x.poly([(X-s,Y),(X-s*.2,Y-s*.95),(X+s*.35,Y-s*.4),(X+s*.6,Y-s*.7),(X+s*1.2,Y)],None,stroke='mut',w=2.5,sa=.30,close=False)
        x.poly(smooth([(700,-10),(700,170),(905,330),(1066,455)],30),None,stroke='mut',w=2,sa=.5,close=False); 
        for s0,X,Y in (('CALIFORNIA',250,560),('NEVADA',800,170),('ARIZONA',1400,480)): x.text(s0,X,Y,34,'mut',.75,'c','sb')
        fl=sg(t,b[0]+1.6,1.4)*(1-sg(t,b[1]+(q[1][1]-b[1])*.55,.8))+sg(t,b[2]+.9,.8)*(1-sg(t,b[3]+1.0,.8)); vol=.30*ss((t-b[0]-2.6)/3)+.42*ss((t-b[1]+.5)/(b[2]-b[1]))+.28*ss((t-b[2]-1.2)/2.4); vol*=1-.12*sg(t,b[3]+2.2,2)
        x.poly(blob(VAL,1.10,650,620),'#7a8a4a',.55); 
        for i in range(7): x.line(520+i*42,560+i*10,560+i*42,690+i*8,'#a9b86a',2,.35)
        if vol>0: x.poly(blob(VAL,vol,655,625),'water',.85,stroke='#cfeaf6',w=3)
        w0=20*(1-.45*fl); pline(x,RIVS,'#3f9fdc',20); 
        if fl>0: pline(x,part(BRK,min(1,fl*1.6) if t<b[1] else 1),'#3f9fdc',22*min(1,fl*1.3),1 if fl>.05 else fl*20); dashes(x,BRK,t,a=.9*min(1,fl))
        dashes(x,RIVS,t,a=.8); x.lab(1062,560,1150,610,'Colorado River',sg(t,b[0]+.5),size=44,col='#bfe6f5'); x.text('Imperial Valley',650,430,44,'#dfe8b0',sg(t,b[0]+3.),'c','b',sh=1)
        gp=win(t,b[1]+(q[1][1]-b[1])*.5,b[2]+.9,.3)+sg(t,b[3]+.9,.4)
        if gp>0: c.save(); c.translate(1000,714); c.rotate(-.35); x.rect(-13,-36,26,72,'cut',min(1,gp),stroke='txt',lw=2); c.restore()
        ev=[(b[0]+.3,b[1]+(q[1][1]-b[1])*.5,'1905','The river breaks loose','cut'),(b[1]+(q[1][1]-b[1])*.5,b[2]+.6,'November 1906','Gap closed','good'),(b[2]+.6,b[3]+.9,'December 1906','It breaks through again','cut'),(b[3]+.9,b[4],'February 1907','Under control','good')]
        for s0,s1,A,B,col in ev: a=win(t,s0,s1,.3); x.rect(110,232,10,104,col,a); x.text(A,142,284,70,'txt',a,'l','an',sh=1); x.text(B,144,330,38,col,a,'l','b',sh=1)
        k=win(t,b[3]+2.6,b[4],.4); x.text('Thousands of acres',650,606,38,'txt',k,'c','b',sh=1); x.text('lost for good',650,650,38,'txt',k,'c','b',sh=1); note(x,'Schematic map',1)
    a=sg(t,b[4]-.05,.4)*(t<b[5]+.45)
    if a>0:
        def f():
            X,Y,w,j,zz=gorge(x,t); s=2.35; L=q[4][1]-b[4]
            k=win(t,b[4]+L*.36,D,.4); A=X(-float(wz(160))); B=X(float(wz(160))); x.dim(A,Y(160),B,Y(160),'narrow',sg(t,b[4]+L*.36,.7),size=52)
            k=sg(t,b[4]+L*.56,.5)
            for sd in (-1,1): pts=[(X(sd*(v+u)),Y(z)) for v,u,z in zip(w,j,zz)][5:36]; x.poly(pts,None,stroke='good',w=13,close=False,sa=k)
            x.lab(X(float(wz(230)))+14,Y(230),1290,330,'Hard rock walls',k,size=48,col='good')
            k=sg(t,b[4]+L*.74,.5); x.line(X(-29),Y(0),X(29),Y(0),'steel',12,k); x.lab(X(24),Y(0),1290,790,'Bedrock you can reach',k,size=48,col='steel')
        grp(x,a,f)
    a=sg(t,b[5]-.05,.45)
    if a>0:
        cam=Keys3([(b[5]-.2,0,60,170,-12,20,1500,960,540),(b[5]+3,0,0,140,-4,16,1050,960,560),(b[6],0,-40,120,6,17,900,820,560),(D,0,-40,120,16,18,860,800,560)])(t); L=q[6][1]-b[6]; lk=sg(t,b[6]+L*.62,2.2)
        def f():
            scene3(x,cam,t,up=mix(ZW,120,lk) if lk>.02 else ZW,h=0 if lk<=.02 else HD*sg(t,b[6]+L*.5,1.),tw=False,house=False,style='#5f9db2',crest=False) if lk>.02 else scene3(x,cam,t,up=ZW,h=0,tw=False)
            k=win(t,b[5]+1.6,b[6]-.1,.4); p=cam.p1(0,-40,HD+60); x.text('BLACK CANYON',960,250,120,'txt',k*sg(t,b[5]+1.),'c','an',sh=1); x.text('NEVADA',420,430,54,'txt',k*sg(t,b[5]+3.),'c','b',sh=1); x.text('ARIZONA',1440,430,54,'txt',k*sg(t,b[5]+3.4),'c','b',sh=1)
            for i,(s0,st) in enumerate((('Better rock',b[6]+.1),('Less digging',b[6]+L*.24),('Room for a bigger lake',b[6]+L*.66))): k=sg(t,st,.4); y=300+i*100; x.rect(1090,y-46,9,60,'good',k); x.text(s0,1122,y,52,'txt',k,'l','b',sh=1)
        grp(x,a,f)

# 3 ---------------------------------------------------------------
def tunnels(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.4:
        cam=Keys3([(0,0,-40,110,-16,22,1050,960,560),(b[1]+.4,0,-60,90,-4,26,760,960,560)])(t); scene3(x,cam,t*1.5,up=ZW,h=0,tw=False); k=sg(t,b[0]+.7,.5); al=k*(.75+.25*math.sin(t*5))
        z=np.linspace(ZW,HD,9); L=[(-float(wz(v)),float(yup(wz(v),v)),v) for v in z[::-1]]+[(float(wz(v)),float(yup(wz(v),v)),v) for v in z]; top=[(float(v),float(yup(v,HD)),HD) for v in np.linspace(129,-129,14)]; c.set_dash([18,12],t*22); x.poly([cam.p1(*p) for p in L+top],'cut',.20*k,stroke='cut',w=5,sa=al); c.set_dash([]); m=cam.p1(0,0,140); x.text('The dam goes here',m[0],m[1],50,'txt',k,'c','b',sh=1)
    a=sg(t,b[1]-.05,.45)*(t<b[2]+.45)
    if a>0:
        def f():
            tk=[ss((t-b[1]-(q[1][1]-b[1])*.42-i*.42)/1.7) for i in (2,0,1,3)]; plan(x,t,tun=tk,site=1); compass(x,1)
            x.text('Dam site',850,512,36,'txt',1,'c','b',sh=1); k=sg(t,b[1]+(q[1][1]-b[1])*.5,.5); x.text('4 tunnels',120,250,96,'txt',k,'l','an',sh=1); k=sg(t,b[1]+(q[1][1]-b[1])*.78,.5); x.text('Two in the Arizona wall',780,238,38,'txt',k,'l','sb',sh=1); x.text('Two in the Nevada wall',780,800,38,'txt',k,'l','sb',sh=1)
        grp(x,a,f)
    a=sg(t,b[2]-.05,.45)*(t<b[3]+.45)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#62493b'); rocktex(x,lambda u:u*10,lambda z:H-z*10,0,192,0,108,150,5,.3); s=33.; R=8.53*s; cx,cy=700,500; k=eo((t-b[2]-.1)/1.2); x.circ(cx,cy,R*k,'#0f1c26',1,stroke='#f3d9a8',w=6)
            if k>.98:
                c.save(); c.arc(cx,cy,R-3,0,7); c.clip(); yb=cy+R*.86; x.rect(0,yb,W,400,'#33404a'); kk=eo((t-b[2]-(q[2][1]-b[2])*.52)/1.); fl=3.05*s; bw=8.6*s; x0=cx-bw/2+20
                for i in range(5):
                    y=yb-(i+1)*fl; al=cl(kk*5-i); x.rect(x0,y,bw-60,fl-3,'#3a5f72',al,stroke='#7fd3de',lw=2,sa=.6*al); [x.rect(x0+20+j*54,y+24,30,42,'steel',.75*al) for j in range(4)]
                c.restore(); human(x,cx-R*.62,yb,1.78*s)
            x.dim(cx-R,cy-R-34 if False else 178,cx+R,178,'56 ft',sg(t,b[2]+1.2,.8),size=64); 
            for u in (-R,R): x.line(cx+u,178,cx+u,cy,'txt',2,.45*sg(t,b[2]+1.2),dash=[8,8])
            k=sg(t,b[2]+(q[2][1]-b[2])*.62,.5); x.lab(cx+100,430,1090,420,'A five-story building',k,size=50,col='glass',sub='drawn to scale')
        grp(x,a,f)
    a=sg(t,b[3]-.05,.45)*(t<b[4]+.45)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#142634'); grid(x,.06); X0,X1=140,1660; tot=15946.; mi=5280.; xx=lambda v:X0+(X1-X0)*v/(3.05*mi); y=560; m=ss((t-b[3]-.8)/2.2)
            x.rect(0,y+70,W,H,'#3f3431'); x.rect(0,y-150,W,220,'#4d3b34'); rocktex(x,lambda u:u*10,lambda z:H-z*10,0,192,30,66,60,6,.35)
            for i in range(4): u0=i*tot/4; w=(xx(tot/4)-xx(0)); X=mix(X0+180,xx(u0),m); Y=mix(300+i*95,y-24,m); g=eo((t-b[3]+.2-i*.1)/.7); x.rect(X,Y,w*g-5,48,'cut',1,r=4); x.hatch([(X,Y),(X+w*g-5,Y),(X+w*g-5,Y+48),(X,Y+48)],a=.5); x.text(f'Tunnel {i+1}',X+w/2,Y+34,32,'ink',g*.9,'c','b')
            k=sg(t,b[3]+2.7,.6); x.line(X0,y+120,X1,y+120,'txt',3,k)
            for i in range(4): x.line(xx(i*mi),y+106,xx(i*mi),y+134,'txt',4,k); x.text(f'{i} mi' if i else '0',xx(i*mi),y+180,38,'txt',k,'c','sb')
            x.text('≈ 3 miles of tunnel',X0,300,110,'txt',sg(t,b[3]+1.6,.5),'l','an',sh=1); x.text('15,946 feet in all',X0+4,360,42,'steel',sg(t,b[3]+2.4,.5),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.05,.45)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); d=1-.55*sg(t,b[6],.6); card(x,'CONTRACTOR','Six Companies','joint venture, winning bid $48.9 million',120,300,sg(t,b[4]+.7,.45),d); card(x,'SUPERINTENDENT','Frank Crowe',None,120,500,sg(t,b[4]+2.8,.45),d)
            k=sg(t,b[5]+1.1,.5); x.text('“Hurry Up” Crowe',150,640,60,'steel',k*(1-.4*sg(t,b[6])),'l','b',sh=1)
            s=54.; X,Y=1220,800; k=eo((t-b[4]-.3)/1.2)
            if t<b[6]+.3:
                al=1-sg(t,b[6]-.1,.4); c.push_group(); x.rect(860,Y,830,60,'#3f3431'); x.rect(860,200,830,Y-200,'#4d3b34'); rocktex(x,lambda u:u*10,lambda z:H-z*10,86,169,28,88,60,9,.35); c.new_path(); c.move_to(1010,Y); c.line_to(1010,470); c.curve_to(1010,300,1430,300,1430,470); c.line_to(1430,Y); c.close_path(); x.col('#0f1c26'); c.fill_preserve(); x.col('#f3d9a8'); c.set_line_width(5); c.stroke()
                for i in range(5): u=(i*.2+t*.22)%1; w0=mix(20,250,u); x.line(1220-w0,Y-2,1220-w0*1.0+0,Y-2,'mut',2,0)
                jy=6*abs(math.sin(t*5)) if t>b[5]+.8 else 0; human(x,1220,Y-jy,340); k=sg(t,b[5]+.9,.3); 
                for i in range(3): x.line(1090-i*30-20*math.sin(t*9),620+i*44,1140-i*20,620+i*44,'txt',6,.6*k)
                c.pop_group_to_source(); c.paint_with_alpha(al*k if False else al*sg(t,b[4]+.2,.5))
            k=sg(t,b[6]+.1,.4)
            if k>0:
                n=int(max(0,(t-b[6]-1.0)*3.2)); n=min(n,14); X0,Y0=900,360; x.text(f'${3000*max(1,n):,}',X0,300,130,'cut',k,'l','an',sh=1); x.text('$3,000 for every day late',X0+4,820,42,'txt',k*sg(t,b[6]+2.4,.5),'l','b',sh=1)
                for i in range(14):
                    r0,j=divmod(i,7); xx=X0+j*106; yy=Y0+r0*190; on=i<n; x.rect(xx,yy,94,170,'#22394a' if not on else 'cut',k,stroke='mut',lw=2,sa=.5*k,r=8); x.rect(xx,yy,94,34,'#0b1722',.5*k,r=8); x.text(f'+{i+1}',xx+47,yy+114,44,'ink' if on else 'mut',k,'c','b')
        grp(x,a,f)
    if b[2]<t<b[3]: gauge(x,(ZW,ZW+17),win(t,b[2],b[3],.4),txt='Tunnels')

# 4 ---------------------------------------------------------------
def truck(x,X,Y,s,decks=True,drill=0.,t=0.,a=1.,men=True,exhaust=0.):
    """drilling jumbo: truck with three decks. X = front edge of the decks, Y = floor, s = px per meter"""
    x.rect(X-9.6*s,Y-1.75*s,9.2*s,.55*s,'#8fa3ab',a); x.rect(X-9.6*s,Y-3.7*s,2.3*s,2.1*s,'steel',a,r=8); x.rect(X-9.2*s,Y-3.4*s,1.0*s,.9*s,'ink',.6*a,r=4)
    for w in (-8.6,-3.3,-1.7): x.circ(X+w*s,Y-.55*s,.55*s,'ink',a,stroke='mut',w=4); x.circ(X+w*s,Y-.55*s,.2*s,'mut',a)
    if decks:
        for z in (1.75,5.6,9.45): x.rect(X-6.6*s,Y-z*s-.28*s,6.6*s,.28*s,'#d8b98a',a)
        for u in (-6.4,-3.3,-.25): x.rect(X+u*s,Y-12.9*s if u<-6 else Y-9.6*s,.16*s,(12.9-1.75 if u<-6 else 9.6-1.75)*s,'#c9d3d6',a)
        x.line(X-6.4*s,Y-2*s,X-.2*s,Y-5.6*s,'#c9d3d6',4,.8*a); x.line(X-6.4*s,Y-5.9*s,X-.2*s,Y-9.4*s,'#c9d3d6',4,.8*a)
        for i,z in enumerate((1.75,5.6,9.45)):
            for j in range(2):
                yy=Y-(z+1.15+j*1.35)*s; v=.10*s*math.sin(t*38+i*2+j) if 0<drill<1 else 0; ln=mix(.5,3.4,drill)*s; x.rect(X-1.9*s+v,yy-.2*s,1.7*s,.4*s,'cut',a,r=5); x.rect(X-.2*s+v,yy-.06*s,.55*s+ln,.12*s,'#eef3f4',a)
            if men: 
                for j,u in enumerate((-2.6,-4.8)): human(x,X+u*s,Y-z*s-.28*s,1.78*s*1.15,a=a)
    if exhaust>0:
        for i in range(9): f=(t*.35+i/9)%1; x.circ(X-9.7*s-f*90,Y-1.4*s-f*150-20*math.sin(i*2+t),10+44*f,'#8a7f6a',.42*exhaust*(1-f)*a)
def bore(x,Xf,Y0,Y1,t=0.):
    """tunnel cut lengthwise: rock everywhere, open space up to the face at Xf"""
    x.rect(0,0,W,H,'#62493b'); rocktex(x,lambda u:u*10,lambda z:H-z*10,0,192,0,108,170,5,.32); r=np.random.default_rng(4); pts=[(Xf+18*r.random()-9,mix(Y0,Y1,i/9)) for i in range(10)]; x.poly([(-10,Y0)]+pts+[(-10,Y1)],'#0f1c26'); x.poly([(-10,Y0)]+pts+[(-10,Y1)],None,stroke='#f3d9a8',w=5,close=False)
def jumbo(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; s=37.; Y1=832; Y0=Y1-17.07*s; Y0=max(Y0,200)
    L0=q[0][1]-b[0]
    if t<b[1]+.4:
        bore(x,1210,Y0,Y1); u=t-b[0]; bl=b[0]+L0*.50; k1=ss(u/1.6); k2=ss((t-bl-1.4)/2.2); boom=t-bl
        def scaf(k,fall=0.):
            r=np.random.default_rng(3)
            for i in range(4):
                for j in range(5):
                    if (i*5+j)/20>k: continue
                    X=820+j*78; y=Y1-(i+1)*140; dx,dy=(r.normal()*260*fall,abs(r.normal())*220*fall+fall*fall*200) if fall else (0,0); g=1-fall
                    if j<4: x.line(X+dx,y+dy,X+78+dx+60*fall,y+dy+40*fall,'#d8b98a',13,g)
                    x.line(X+dx,y+dy,X+dx-50*fall,min(Y1,y+140)+dy,'#c9a06a',11,g)
        if boom<0: scaf(k1); [human(x,860+i*150,Y1-140*(1+i%2)-7,70,a=sg(k1,.7,.3)) for i in range(2)]
        elif boom<1.3: scaf(1,cl(boom/1.1))
        else: scaf(k2)
        if 0<boom<1.2: g=1-boom/1.2; x.circ(1180,(Y0+Y1)/2,520*eo(boom/.5),'#ffd98a',.75*g); x.circ(1180,(Y0+Y1)/2,300*eo(boom/.4),'#ffffff',.8*g)
        x.lab(840,Y1-430,150,330,'Wooden scaffold',win(t,b[0]+1.,bl-.1,.4),size=46); k=sg(t,bl+1.4,.4); x.text('…and build it again',150,330,46,'cut',k,'l','b',sh=1)
    a=sg(t,b[1]-.05,.4)*(t<b[3]+.4)
    if a>0:
        def f():
            bore(x,1210,Y0,Y1); L=q[1][1]-b[1]; ar=eo((t-b[1]-.1)/2.2); X=mix(-120,1070,ar)+mix(0,60,ss((t-b[2]-.1)/1.2)); dr=cl((t-b[2]-1.3)/2.2) if t>b[2] else 0; truck(x,X,Y1,s,t=t,drill=dr,exhaust=(1-ar)*1.)
            if t<b[2]:
                x.lab(X-3.0*s,Y1-9.6*s,130,300,'3 decks',sg(t,b[1]+L*.42,.6),size=48); x.lab(X-9*s,Y1-3.6*s,130,480,'10-ton truck',sg(t,b[1]+L*.54,.6),size=48,col='steel'); x.lab(X-.6*s,Y1-10.7*s,1330,300,'30 drills',sg(t,b[1]+L*.68,.6),size=48,col='cut'); x.text('A “JUMBO”',1330,470,92,'txt',sg(t,b[1]+L*.88,.4),'l','an',sh=1)
            else:
                k=sg(t,b[2]+.2,.5); R=180; X0,Yc=1420,450; x.circ(X0,Yc,R*k,'#4d3b34',1,stroke='#f3d9a8',w=6); n=0
                for r0,m in ((36,4),(84,9),(136,17)):
                    for i in range(m):
                        an=i*2*math.pi/m+r0; g=cl((dr*34-n)/3); n+=1; x.circ(X0+r0*k*math.cos(an),Yc+r0*k*math.sin(an),10,'ink',k*g,stroke='steel',w=3)
                x.text('The rock face, head-on',X0,Yc+R+52,30,'txt',k,'c','sb',sh=1); x.text('All at once',X0,Yc-R-26,44,'steel',sg(t,b[2]+2.6,.4),'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.05,.35)*(t<b[4]+.4)
    if a>0:
        def f():
            L=q[3][1]-b[3]; bm=q[3][1]-.15; u=t-bm; adv=170 if u>0 else 0; sh=9*math.sin(t*60)*max(0,1-u/1.) if u>0 else 0; x.rect(0,0,W,H,'#62493b'); c.save(); c.translate(sh,sh*.6); bore(x,1210+adv,Y0,Y1); ld=ss((t-b[3]-.2)/(L*.42))
            if u<0:
                for i in range(6): yy=Y0+60+i*(Y1-Y0-120)/5; x.rect(1204,yy-7,116,14,'ink'); x.rect(1212+0,yy-5,100*ld,10,'cut')
            tx=mix(1130,-520,ss((t-b[3]-L*.52)/2.6)); truck(x,tx,Y1,s,t=t,drill=.0,exhaust=1.)
            x.lab(1262,Y0+60+(Y1-Y0-120)/5,1330,300,'≈ 1 ton of dynamite',win(t,b[3]+L*.16,bm,.3),size=46,col='cut')
            if u>0:
                r=np.random.default_rng(2); g=max(0,1-u/1.3)
                for i in range(70): an=math.pi*(.6+.8*r.random()); v=300+900*r.random(); px=1250+v*u*math.cos(an)*.8; py=520+(r.random()-.5)*420+v*u*math.sin(an)*.15+420*u*u; sz=8+26*r.random(); py=min(py,Y1-sz*.3); px=max(px,1380-560*r.random()) if py>=Y1-sz else px; x.poly([(px-sz,py),(px-sz*.3,py-sz*.9),(px+sz*.7,py-sz*.6),(px+sz,py+sz*.2)],mixc(hx('#7d5a43'),hx('#b98a5f'),r.random()))
                x.circ(1240,520,680*eo(u/.45),'#ffb75a',.8*g); x.circ(1240,520,400*eo(u/.35),'#ffffff',.85*g)
                for i in range(14): x.circ(1250-60*i*eo(u/2)+40*math.sin(i*3),560+150*math.sin(i*1.7),60+90*u,'#8a7f6a',.20*max(0,1-u/2.6))
            c.restore()
        grp(x,a,f)
    a=sg(t,b[4]-.05,.4)*(t<b[7]+.4)
    if a>0:
        def f():
            bore(x,1990,Y0,Y1); L=q[4][1]-b[4]; gas=sg(t,b[4]+L*.45,2.5); x.rect(-10,Y0,W+20,Y1-Y0,'#7a6a44',.34*gas)
            for i in range(3): X=((t*52+i*720)%2300)-150; x.rect(X-250,Y1-96,250,66,'#8fa3ab'); x.rect(X-84,Y1-140,84,110,'steel',1,r=8); x.rect(X-52,Y1-128,40,36,'ink',.6,r=4); [x.circ(X-d,Y1-22,22,'ink',1,stroke='mut',w=3) for d in (40,150,215)]; [x.circ(X-256-((t*.5+j/7)%1)*120,Y1-50-((t*.5+j/7)%1)*170,12+46*((t*.5+j/7)%1),'#a79a78',.45*(1-((t*.5+j/7)%1))) for j in range(7)]
            for i in range(7): human(x,190+i*235+8*math.sin(t*1.3+i),Y1,72,a=.95)
            r=np.random.default_rng(7)
            for i in range(120): px=(r.random()*2000+t*(20+30*r.random()))%2000-40; py=mix(Y0+10,Y1-10,(r.random()+.05*math.sin(t+i))%1); x.circ(px,py,4.5,'steel',.65*gas)
            dm=1-.0*gas; Yl=Y0+26
            for i in range(6): x.line(120+i*300,Y0,120+i*300,Yl,'mut',3); x.circ(120+i*300,Yl+10,12,'#ffe9a8',1); x.circ(120+i*300,Yl+10,mix(90,34,gas),'#ffe9a8',.09); x.circ(120+i*300,Yl+10,mix(52,22,gas),'#ffe9a8',.13)
            k=win(t,b[4],b[5]-.1,.4); x.text(f'{int(mix(80,140,ss((t-b[4]-L*.30)/1.6)))} °F',140,430,150,'cut',k*sg(t,b[4]+L*.28,.4),'l','an',sh=1); x.text('Carbon monoxide',880,420,66,'steel',k*sg(t,b[4]+L*.80,.4),'l','b',sh=1); x.text('from gasoline engines',884,474,40,'txt',k*sg(t,b[4]+L*.86,.4),'l','sb',sh=1)
            k=win(t,b[5],b[6]-.1,.35)
            if k>0:
                for X,h1,h2,h3,col,st in ((150,'NEVADA LAW','No gasoline trucks','underground','good',.1),(900,'THE COMPANY','“State law doesn’t apply','on a federal job”','cut',(q[5][1]-b[5])*.45)): kk=k*sg(t,b[5]+st,.4); panel(x,X,300,700,270,.9,kk); x.rect(X,300,10,270,col,kk); x.text(h1,X+44,356,32,'mut',kk,'l','sb'); x.text(h2.replace('“','') ,X+44,430,50,'txt',kk,'l','b'); x.text(h3.replace('”',''),X+44,496,50,'txt',kk,'l','b')
            k=win(t,b[6],b[7]-.05,.35)
            if k>0:
                X,Y,w,h=600,262,700,500; x.rect(X,Y,w,h,'#e6dcc8',k); x.rect(X,Y,w,72,'#c9bda4',k); x.text('Medical record',X+36,Y+49,36,'ink',k,'l','b'); 
                for i in range(2): x.line(X+36,Y+346+i*52,X+w-36,Y+346+i*52,'#9b907b',2.5,k)
                x.text('Diagnosis',X+36,Y+128,30,'#6b604d',k,'l','sb'); x.text('Pneumonia',X+36,Y+200,72,'ink',k*sg(t,b[6]+1.8,.3),'l','b'); z=sg(t,b[6]+3.2,.4); wd=x.tw('Pneumonia',72,'b'); x.line(X+28,Y+178,X+28+(wd+16)*z,Y+178,'cutd',9,k*z); x.text('Carbon monoxide',X+36,Y+284,62,'cutd',k*sg(t,b[6]+3.6,.3),'l','b'); x.text('According to historian Guy Rocha, PBS',X+36,Y+h-34,28,'#6b604d',k*sg(t,b[6]+.5,.4),'l','m')
        grp(x,a,f)
    a=sg(t,b[7]-.05,.4)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#62493b'); rocktex(x,lambda u:u*10,lambda z:H-z*10,0,192,0,108,150,5,.3); s2=35.; R=8.53*s2; r=R-.914*s2; cx,cy=640,512; L=q[7][1]-b[7]; k=ss((t-b[7]-.5)/2.2); x.circ(cx,cy,R,'#0f1c26',1,stroke='#f3d9a8',w=5)
            if k>0:
                c.new_sub_path(); c.arc(cx,cy,R-1,math.pi/2,math.pi/2+2*math.pi*k); c.arc_negative(cx,cy,r,math.pi/2+2*math.pi*k,math.pi/2); c.close_path(); x.col('cut'); c.fill_preserve(); c.save(); c.clip(); x.hatch([(cx-R,cy-R),(cx+R,cy-R),(cx+R,cy+R),(cx-R,cy+R)],gap=13,a=.55); c.restore(); c.new_path(); x.circ(cx,cy,r,None,stroke='txt',w=2.5,a=k)
            if t>b[7]+L*.6:
                w=ss((t-b[7]-L*.72)/2.4); c.save(); c.arc(cx,cy,r-1,0,7); c.clip(); yy=cy+r-(1.55*r)*w; c.move_to(cx-R,H); [c.line_to(cx-R+i*20,yy+5*math.sin(i*.5+t*4)) for i in range(34)]; c.line_to(cx+R,H); c.close_path(); x.col('#3f9fdc',.9); c.fill(); c.restore()
            human(x,cx,cy+r,1.78*s2,a=1-sg(t,b[7]+L*.7,.5)); an=-.62; x.lab(cx+(R+r)/2*math.cos(an),cy+(R+r)/2*math.sin(an),1090,300,'Concrete lining: 3 ft',sg(t,b[7]+L*.42,.6),size=50,col='cut'); x.dim(cx-r,cy,cx+r,cy,'50 ft',sg(t,b[7]+L*.78,.7),size=70,off=20); x.text('Blasted: 56 ft',1090,440,42,'txt',sg(t,b[7]+.5,.5),'l','sb',sh=1); x.text('Finished: 50 ft, smooth',1090,500,42,'txt',sg(t,b[7]+L*.74,.5),'l','sb',sh=1)
        grp(x,a,f)
    k=1-sg(t,b[4]-.3,.3)+sg(t,b[7],.4)
    if k>0: gauge(x,(ZW,ZW+17),k,txt='Tunnels')

# 5 ---------------------------------------------------------------
def shovel(x,X,Y,s,t,a=1.,flip=1):
    """1930s power shovel; X = center of the tracks"""
    f=lambda u:X+flip*u*s; r=lambda u,z,w,h,col:x.rect(min(f(u),f(u+w)),Y-(z+h)*s,w*s,h*s,col,a,r=3)
    r(-2.6,0,5.2,1.1,'ink'); r(-3.,1.2,5.4,3.2,'steel'); r(.6,2.4,1.4,1.4,'ink'); k=.5+.5*math.sin(t*1.7); T=(f(8.2),Y-8.6*s); x.line(f(1.8),Y-2.4*s,*T,'#c9d3d6',max(2,.45*s),a); B=(f(mix(6.4,9.8,k)),Y-mix(1.2,4.6,k)*s); x.line(f(4.6),Y-5.0*s,*B,'#c9d3d6',max(2,.35*s),a); x.line(*T,*B,'txt',max(1,.12*s),.8*a); x.rect(B[0]-.9*s,B[1]-.2*s,1.9*s,1.6*s,'cut',a,r=2)
def hauler(x,X,Y,s,a=1.,flip=1,load=True):
    f=lambda u:X+flip*u*s; r=lambda u,z,w,h,col:x.rect(min(f(u),f(u+w)),Y-(z+h)*s,w*s,h*s,col,a,r=2)
    r(-4,1.,5.6,1.6,'#8fa3ab'); r(1.8,.9,2.,2.4,'steel')
    if load: x.poly([(f(-4),Y-2.6*s),(f(-2.6),Y-3.5*s),(f(-.2),Y-3.6*s),(f(1.5),Y-2.6*s)],'#a98257',a)
    for u in (-3,-.4,2.8): x.circ(f(u),Y-.55*s,.6*s,'ink',a,stroke='mut',w=1.5)
def riverbed(x,t,X,Y,s,pump=1.,dig=1.,cof=1.,water=True):
    """cut along the river: cofferdams, dry stretch and the pit down to bedrock"""
    c=x.c; paint(x,sky('dusk',int(cl(Y(ZB)+60,300,1000)))); u0,u1=(0-X(0))/s-10,(W-X(0))/s+10; zd=ZB*(1-dig)
    for z0,co in ((205,'#7a5b45'),(150,'#6b503f')): x.poly([(X(u0),H)]+[(X(u),Y(z0+10*math.sin(u/37)+7*math.sin(u/13+z0)-(24 if z0<200 else 0))) for u in np.linspace(u0,u1,60)]+[(X(u1),H)],mixc(hx(co),hx('#c98a5a'),.22))
    if water: x.rect(X(u0),Y(ZW+3),X(-122)-X(u0),4*s+3*s,'#3f87a5'); x.rect(X(335),Y(ZW),X(u1)-X(335),4.5*s,'#3f87a5')
    lv=mix(ZW,ZB-.5,pump)
    if pump<1: x.rect(X(-122),Y(lv),X(335)-X(-122),(lv-ZB+1)*s,'#3f87a5')
    us=np.linspace(u0,u1,70); b=np.interp(us,[-900,-90,-30,0,205,260,900],[16,10,2,0,0,10,14]); L=-34; Rr=212; sl=1.5*(ZB-zd)
    g=[(u0,ZB),(L-sl,ZB),(L,zd),(Rr,zd),(Rr+sl,ZB),(u1,ZB)]; x.poly([(X(u),Y(z)) for u,z in g]+[(X(u1),Y(-400)),(X(u0),Y(-400))],'#a98257'); r=np.random.default_rng(4)
    for i in range(260):
        u,z=mix(-420,620,r.random()),mix(1,ZB-1,r.random())
        gz=np.interp(u,[p[0] for p in g],[p[1] for p in g])
        if z<gz-1: q=(.5+1.5*r.random()**2)*s; x.circ(X(u),Y(z),q,'#7d5f42' if i%2 else '#c9a673',.75)
    x.poly([(X(u),Y(z)) for u,z in zip(us,b)]+[(X(u1),Y(-400)),(X(u0),Y(-400))],'#5b483f'); x.poly([(X(u),Y(-30+7*math.sin(u/40))) for u in us]+[(X(u1),Y(-400)),(X(u0),Y(-400))],'#4a3c37'); rocktex(x,X,Y,-300,520,-90,-6,46,5,.25); x.poly([(X(u),Y(z)) for u,z in zip(us,b)],None,stroke='#f3d9a8',w=3,close=False,sa=.7)
    for uc,h,w in ((-122,30*cof,57),(335,20*cof,38)):
        if cof>0: p=[(X(uc-w-5),Y(ZB)),(X(uc-5),Y(ZB+h)),(X(uc+5),Y(ZB+h)),(X(uc+w+5),Y(ZB))]; x.poly(p,'#c9a673',stroke='txt',w=2,sa=.6); x.hatch(p,'#8d6a4c',gap=14,a=.7)
def switch(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[3]+.4:
        L0,L1=q[0][1]-b[0],q[1][1]-b[1]; bar=ss((t-b[0]-L0*.35)/(L0*.55)); dv=ss((t-b[1]-.3)/2.6); wt=[ss((t-b[1]-.1-i*.12)/2.2) for i in (1,0,0,1)]
        plan(x,t,tun=(1,1,1,1),bar=bar,div=dv,wet=wt,tcol='#22394a',site=1-.6*dv); compass(x,1-sg(t,b[2]-.1,.3))
        a=1-sg(t,b[1]-.2,.4); x.text('NOVEMBER 1932',120,250,96,'txt',a*sg(t,b[0]+.3,.4),'l','an',sh=1); x.lab(cen(470)+850-470*.98,560,300,770,'Barrier',sg(t,b[0]+L0*.5,.6),size=46,col='cut',a=1-sg(t,b[2]-.3,.3))
        a=win(t,b[1]+.2,b[2]-.1,.35); x.text('UNDER 24 HOURS',120,250,96,'steel',a,'l','an',sh=1); x.text('The river runs through the rock',850,790,46,'#bfe6f5',a*sg(t,b[1]+L1*.55,.5),'c','b',sh=1)
        k=win(t,b[2]-.05,b[3]+.4,.35)
        if k>0:
            panel(x,120,660,1530,200,.93,k); X=lambda m:200+m*43; f=ss((t-b[2]-.3)/1.2); x.rect(X(0),760,X(30)-X(0),20,'#22394a',k,r=6); x.rect(X(0),760,(X(19)-X(0))*f,20,'good',k,r=6); x.line(X(19),744,X(19),796,'good',5,k*sg(f,.9,.1)); x.line(X(30),744,X(30),796,'txt',5,k); x.text('River moved',X(19),728,34,'good',k*sg(f,.8,.2),'c','b'); x.text('Deadline',X(30),728,34,'txt',k,'c','b'); g=sg(t,b[2]+1.3,.7); x.rect(X(19),760,(X(30)-X(19))*g,20,'steel',.85*k); x.text('11 months early',(X(19)+X(30))/2,838,40,'steel',k*g,'c','b'); x.text('1931',X(0),838,30,'mut',k,'l','sb')
    a=sg(t,b[3]-.05,.4)*(t<b[4]+.4)
    if a>0:
        L=q[3][1]-b[3]; cam=Keys3([(b[3]-.2,0,-110,60,-14,33,1150,960,560),(b[3]+3,0,-100,50,-6,38,900,960,560),(b[4]+.4,0,-100,40,2,42,820,960,560)])(t); k1=ss((t-b[3]-L*.36)/1.6); k2=ss((t-b[3]-L*.78)/1.2)
        def f():
            def ex(F): coffer(F,k1,True,False); coffer(F,k2,False,True)
            scene3(x,cam,t,up=ZW,dry=(-340,130,ZB),h=0,tw=False,extra=ex)
            p=cam.p1(30,122,ZB+30); x.lab(p[0],p[1],1180,300,'Upstream cofferdam',sg(k1,.6,.4),size=48,col='steel'); x.text('98 ft of earth and rock',1180,350,36,'txt',sg(k1,.7,.3),'l','b',sh=1); p=cam.p1(30,-335,ZB+18); x.lab(p[0],p[1],1180,min(p[1]-60,730),'Downstream: 66 ft',sg(k2,.5,.5),size=48,col='steel')
        grp(x,a,f)
    a=sg(t,b[4]-.05,.4)*(t<b[6]+.4)
    if a>0:
        def f():
            pm=ss((t-b[4]-.3)/(q[4][1]-b[4]-1.0)); dg=.06*ss((t-b[4]-3.2)/1.)+.94*cl((t-b[5]-.3)/(q[5][1]-b[5]-.9))**1.15 if t>b[4]+3.2 else 0; z=sg(t,b[5]-.4,2.6); s=mix(2.45,6.0,z); cx=mix(610,322,z); yb=mix(620,520,z); X=lambda u:cx+u*s; Y=lambda v:yb-(v-ZB)*s; riverbed(x,t,X,Y,s,pm,dg); zd=ZB*(1-dg)
            for u0,fl in ((40,1),(150,-1),(95,1)):
                if dg>.02 or pm>.9: shovel(x,X(u0),Y(zd),s*1.5,t+u0,sg(t,b[4]+2.8,.6),fl)
            if pm>.85:
                for i in range(4): u=((t*16+i*52)%208)-0; hauler(x,X(205-u),Y(zd),s*1.2,sg(t,b[4]+3.2,.6),-1,i%2==0)
            for i in range(9): human(x,X(-24+i*27+3*math.sin(t+i)),Y(zd),2.4*s,a=sg(t,b[4]+2.8,.6)) if pm>.85 else 0
            k=win(t,b[4]+.2,b[5]+.1,.4)
            for uo,d in ((-62,-1),(292,1)):
                P=[(X(uo),Y(ZB+1)),(X(uo-d*0+0),Y(ZB+36 if d<0 else ZB+26)),(X(uo+d*118),Y(ZB+36 if d<0 else ZB+26)),(X(uo+d*118),Y(ZW+2))]; pline(x,P,'#c9d3d6',9,k,False); dashes(x,P,t,'#3f9fdc',5,k,on=16,off=14); x.rect(X(uo)-16,Y(ZB)-22,32,22,'cut',k)
            x.text('Pumped dry',X(110),Y(ZB)-190,60,'txt',win(t,b[4]+1.2,b[5]-.1,.4),'c','b',sh=1)
            k=sg(t,b[5]+.1,.4)
            if k>0:
                xd=X(-34)-1.5*(ZB-zd)*s*0-14; d=dg*125; XX=X(222); x.line(XX,Y(ZB),XX,Y(zd),'txt',4,k); x.line(XX-12,Y(ZB),XX+12,Y(ZB),'txt',4,k); x.line(XX-12,Y(zd),XX+12,Y(zd),'txt',4,k); x.text(f'{d:.0f} ft',120,300,150,'txt',k,'l','an',sh=1); x.text('below the old riverbed',126,354,40,'mut',k,'l','sb',sh=1); x.text('Solid bedrock',X(88),Y(0)+74,56,'steel',sg(dg,.93,.07),'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[6]-.05,.4)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x,.05); L=q[6][1]-b[6]; s=1.62
            for i,(X0,head,col) in enumerate(((330,'Loose layer left in','cut'),(1190,'Down to bedrock','good'))):
                k=sg(t,b[6]+.1+(0 if i==0 else L*.32),.45); Yb=700; X=lambda u:X0+u*s; Y=lambda z:Yb-z*s; x0=X(-140) if i else X(-160); wd=690; hh=60 if i==0 else 0
                c.push_group(); c.save(); c.rectangle(x0,190,wd,676); c.clip(); x.rect(x0,190,wd,676,'#1a2f3e'); x.rect(x0,Y(206)-hh,X(0)-x0,H,'#2f7fb4'); x.rect(x0,Yb,wd,400,'#5b483f'); 
                if i==0: x.rect(x0,Yb-hh,wd,hh+2,'#a98257'); r=np.random.default_rng(3); [x.circ(x0+r.random()*wd,Yb-hh+8+r.random()*(hh-14),4+7*r.random(),'#7d5f42' if n%2 else '#c9a673') for n in range(110)]
                else: x.rect(x0,Yb-34*s,X(-20)-x0,34*s,'#a98257'); x.rect(X(200),Yb-34*s,500,34*s,'#a98257')
                rocktex(x,X,Y,-150,330,-90,-8,40,6,.25); Yd=lambda z:Yb-hh-z*s; section(x,X,Yd)
                if i==0:
                    P=[(x0+60,Yb-hh-40),(X(-30),Yb-hh+14),(X(20),Yb-24),(X(140),Yb-24),(X(205),Yb-hh+10),(X(235),Yb-hh-44)]; P=smooth(P,60); g=ss((t-b[6]-L*.30)/2.2); pline(x,part(P,g),'#3f9fdc',15); dashes(x,part(P,g),t,'#e8f8ff',5,1,on=18,off=18,sp=170)
                    if g>.98: [x.circ(X(240)+j*17+6*math.sin(t*5+j),Yb-hh-46-abs(math.sin(t*3+j))*50,7,'#8fd0f5',.9) for j in range(6)]
                else:
                    P=[(x0+60,Yb-34*s-30),(X(-34),Yb-26),(X(-20),Yb-12)]; P=smooth(P,40); g=ss((t-b[6]-L*.72)/1.2); pline(x,part(P,g),'#3f9fdc',15); dashes(x,part(P,g),t,'#e8f8ff',5,1,on=18,off=18,sp=60*(g<.98)); kk=sg(g,.95,.05); x.line(X(-20),Yb+2,X(190),Yb+2,'good',10,kk); x.line(X(-44),Yb-34,X(-6),Yb+4,'cut',12,kk); x.line(X(-6),Yb-34,X(-44),Yb+4,'cut',12,kk)
                c.restore(); x.rect(x0,190,wd,676,None,stroke=col,lw=4,sa=.8); x.text(head,x0,170,44,col,1,'l','b',sh=1); x.text('Water gets through' if i==0 else 'Water is stopped',x0+wd/2,846,44,'txt',sg(t,b[6]+(L*.45 if i==0 else L*.84),.4),'c','b',sh=1); c.pop_group_to_source(); c.paint_with_alpha(k)
        grp(x,a,f)

# 6 ---------------------------------------------------------------
_ce=np.random.default_rng(31).normal(size=80)
def cliffx(v): i=np.clip(np.asarray(v,float)/95.,0,77); k=i.astype(int); f=i-k; return 660+(_ce[k]*(1-f)+_ce[k+1]*f)*46+34*np.sin(np.asarray(v)/410.)
def scaler(x,X,Y,h,t,ph,rope,drill=True):
    """a man on a rope working against the rock on his left"""
    u=h/7.6; sw=6*math.sin(t*1.3+ph); X+=sw; pline(x,[(rope[0],rope[1]),(X+u*.2,Y-u*6.2),(X+u*.2,Y-u*3.2)],'#e9dcc6',3.5,1,False); x.rect(X-u*1.7,Y-u*3.3,u*3.4,u*.34,'#d8b98a'); human(x,X,Y,h)
    if drill: v=5*math.sin(t*46+ph); A=(X-u*1.2+v,Y-u*4.6); x.line(*A,A[0]-u*3.6,A[1]+u*.9,'#c9d3d6',9); x.line(A[0]-u*.6,A[1]+u*.15,A[0]-u*2.3,A[1]+u*.58,'cut',17); r=np.random.default_rng(int(t*24)+int(ph*10)); [x.circ(A[0]-u*3.6+r.normal()*13,A[1]+u*.9+r.random()*26-6,2.5+3*r.random(),'#e8c89a',.85) for _ in range(9)]
    else: x.line(X-u*1.0,Y-u*4.6,X-u*3.6,Y-u*(3.4+.7*math.sin(t*3+ph)),'#c9d3d6',7)
def cliff(x,t,cv,fall,men=True,t0=0.):
    """rock wall in section on the left, open canyon on the right; cv = height of the view"""
    c=x.c; paint(x,sky('dusk',1000)); Y=lambda v:830-(v-cv); far=[(1590+70*math.sin(v/170)+40*math.sin(v/61),Y(v)*1.0) for v in range(-300,3600,70)]; x.poly([(W+20,Y(-300))]+far+[(W+20,Y(3600))],mixc(hx('#6f543f'),hx('#c98a5a'),.25))
    vv=np.arange(-300,2380,24.); ex=cliffx(np.maximum(vv,0)); top=2300; p=[(float(a),Y(v)) for a,v in zip(ex,vv) if v<=top]; p+=[(p[-1][0]-60,Y(top+24)),(-20,Y(top+40)),(-20,Y(-300))]; x.poly(p,'#62493b')
    c.save(); c.move_to(*p[0]); [c.line_to(*q) for q in p[1:]]; c.close_path(); c.clip()
    for v0,co in ((520,'#6b503f'),(1130,'#73563f'),(1720,'#7f6047')): x.poly([(-20,Y(v0)),(400,Y(v0+30)),(820,Y(v0-10)),(820,Y(top+90)),(-20,Y(top+90))],co)
    r=np.random.default_rng(9)
    for i in range(210): X,v=r.random()*720,r.random()*2300; x.line(X,Y(v),X+30+60*r.random(),Y(v+12*r.normal()),'ink',2,.22)
    for i in range(26): v=90+i*85; X=float(cliffx(v)); pline(x,[(X,Y(v)),(X-60,Y(v-26)),(X-95,Y(v-70)),(X-130,Y(v-84))],'ink',4,.55,False)
    c.restore(); x.poly(p[:-3],None,stroke='#f3d9a8',w=5,close=False)
    # loose slabs still hanging on the wall
    for i in range(17):
        v=200+i*122; X=float(cliffx(v)); R0=np.random.default_rng(i); f=fall(i); w0=52+26*R0.random(); h0=62+34*R0.random(); 
        if f<=0: dx=dy=rt=0
        else: dx=60*min(1,f*2)+130*f; dy=900*f*f; rt=f*2.4
        q=[(-10,-h0*.5),(w0*.6,-h0*.42),(w0,-h0*.05),(w0*.55,h0*.5),(-6,h0*.42)]; q=[(X+dx+a*math.cos(rt)-bb*math.sin(rt),Y(v)+dy+a*math.sin(rt)+bb*math.cos(rt)) for a,bb in q]
        if Y(v)+dy<Y(0)+60: x.poly(q,'#94704f',stroke='#f3d9a8',w=2,sa=.6)
    x.rect(-20,Y(0),W+40,2000,'#8f7252'); x.line(float(cliffx(0)),Y(0),W,Y(0),'#f3d9a8',5)
    return Y
def scalers(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[2]+.4:
        L=q[1][1]-b[1]; cv=1570*ss((t-b[1]-.2)/2.6)+60*sg(t,b[1]+3,3.); up=t>b[1]-.2
        def fall(i):
            if i in (1,3,5): u=t-b[0]-.5-((1,5,3).index(i))*1.15; return max(0,u/1.05) if u<3 else 99
            k={12:.55,14:.70,16:.86,13:1.02}.get(i); 
            if k is None: return 0
            u=t-b[1]-L*k; return max(0,u/1.25) if u<3 else 99
        Y=cliff(x,t,cv,fall)
        if cv<900:
            for i,X in enumerate((900,1040,1200,1330)): d=max(0,1-abs(t-b[0]-1.4-i*.5)/.5); human(x,X+30*d+4*math.sin(t*2+i),Y(0),96)
            shovel(x,1500,Y(0),19,t,1,-1); x.text('Falling rock',760,300,60,'cut',win(t,b[0]+.3,b[1]+.1,.35),'l','b',sh=1)
        if cv>500:
            for i,(v,h,dr) in enumerate(((1690,104,True),(1905,104,False),(2060,104,True),(1500,104,False),(2170,104,True))): X=float(cliffx(v+45))+92+(i%2)*26; scaler(x,X,Y(v),h,t,i*1.7,(float(cliffx(2290))-30+i*26,Y(2330)),dr)
            for i in range(5): X=float(cliffx(2290))-30+i*26; x.line(X,Y(2310),X,Y(2352),'steel',9)
            x.text('HIGH SCALERS',940,430,120,'txt',sg(t,b[1]+L*.62,.4),'l','an',sh=1); x.text('Loose rock had to go first',944,490,44,'steel',sg(t,b[1]+L*.80,.4),'l','b',sh=1)
    a=sg(t,b[2]-.05,.4)*(t<b[3]+.4)
    if a>0:
        def f():
            X,Y,w,j,zz=gorge(x,t,2.35,760,800); L=q[2][1]-b[2]; k=sg(t,b[2]+.6,.9); x.dim(X(-30),Y(ZW),X(-30),Y(ZW+800*.3048),'',k); x.text('800 ft',X(-30)+24,470,72,'txt',sg(k,.5,.5),'l','an',sh=1)
            for sd in (-1,1):
                for i,z in enumerate((120,165,205,245,275)): u=float(np.interp(z,zz,w+j)); Xm=X(sd*u)-sd*10; x.line(X(sd*(float(np.interp(298,zz,w+j)))),Y(300),Xm,Y(z)-12,'#e9dcc6',1.6,.9*k); human(x,Xm,Y(z)+2*math.sin(t*4+i),15,a=k)
            for i,(s0,st) in enumerate((('Jackhammers',.52),('Steel bars',.68),('Dynamite',.84))): kk=sg(t,b[2]+L*st,.35); x.rect(1290,330+i*110,10,66,'cut',kk); x.text(s0,1324,380+i*110,54,'txt',kk,'l','b',sh=1)
            m=1-sg(t,D,1); 
            for i in range(5): f0=(t*.55+i*.23)%1; sd=-1 if i%2 else 1; u=float(np.interp(270-f0*f0*220,zz,w+j)); x.circ(X(sd*(u-9)),Y(270-f0*f0*220),4.5,'#d9b377',k)
        grp(x,a,f)
    a=sg(t,b[3]-.05,.4)*(t<b[4]+.4)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#142634'); grid(x,.06); k=eo((t-b[3]-.2)/1.6); s=10.2; S=47.1*s*k; X,Y=560,806; d=S*.36; co=[hx(v) for v in ('#5b4233','#a8825f','#7f6047')]
            x.poly([(X+S,Y),(X+S+d,Y-d*.7),(X+S+d,Y-S-d*.7),(X+S,Y-S)],co[0]); x.poly([(X,Y-S),(X+d,Y-S-d*.7),(X+S+d,Y-S-d*.7),(X+S,Y-S)],co[1]); x.rect(X,Y-S,S,S,co[2]); r=np.random.default_rng(3)
            for i in range(60): u,v=r.random(),r.random(); q0=.03+.05*r.random(); x.line(X+S*u*.93,Y-S*v,X+S*(u*.93+q0),Y-S*(v-.02),'ink',2.5,.35*k)
            x.line(100,Y,1690,Y,'mut',3)
            for i in range(14): x.rect(300,Y-(i+1)*3.35*s,150,3.35*s-3,'#3a5766',k)
            x.text('14-story building',375,Y-14*3.35*s-18,30,'mut',k,'c','sb'); human(x,500,Y,1.78*s*1.2); x.dim(X+S+d+26,Y-d*.7,X+S+d+26,Y-S-d*.7,'155 ft',sg(t,b[3]+1.5),size=50,off=20); x.text(f'{int(137000*eo((t-b[3]-.2)/2)):,}+',X+24,Y-S+100,96,'txt',k,'l','an',sh=1); x.text('cubic yards of rock',X+28,Y-S+152,40,'txt',k,'l','b',sh=1); x.text('If it were one cube',X+28,Y-30,32,'steel',sg(t,b[3]+2,.5),'l','sb',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.05,.4)
    if a>0:
        cam=Keys3([(b[4]-.2,0,-60,120,-6,20,900,960,560),(D,0,-70,120,7,21,760,960,560)])(t); L=q[4][1]-b[4]
        def f():
            g=sg(t,b[4]+L*.46,1.1); 
            if g<1: scene3(x,cam,t,up=None,dry=(-340,130,8),h=0,tw=False,cof=1.)
            if g>0: grp(x,g,lambda: scene3(x,cam,t,tw=True))
            zs=np.linspace(HD,50,14); k=sg(t,b[4]+.5,.7)
            for sd in (-1,1):
                P=[cam.p1(sd*float(wz(z)),float(ydn(wz(z),z)),float(z)) for z in zs]; pline(x,part(P,k),'good',12,.95)
                for i,z in enumerate((190,140,95)):
                    kk=sg(t,b[4]+L*.62+i*.12,.4); w0=float(wz(z)); A=cam.p1(sd*(w0-34),float(ydn(w0-34,z))-4,z); B=cam.p1(sd*(w0+20+6*math.sin(t*5+i)),float(ydn(w0,z))-8,z); x.arrow(*A,*B,'good',15,kk)
            x.text('It leans on the rock',960,268,64,'good',sg(t,b[4]+L*.62,.4),'c','b',sh=1)
        grp(x,a,f)

# 7 ---------------------------------------------------------------
def secview(x,t,X,Y,zl=ZLK,rockc=True,fill='cut',tail=True,house=True):
    """flat cross-section with lake, river, gravel and bedrock"""
    paint(x,sky('dusk',int(Y(ZW))+40)); u0,u1=-X(0)/(X(1)-X(0))-5,(W-X(0))/(X(1)-X(0))+5; s=X(1)-X(0)
    x.poly([(X(u0),H)]+[(X(u),Y(238+16*math.sin(u/41)+9*math.sin(u/17)-(20 if u>0 else 0))) for u in np.linspace(u0,u1,60)]+[(X(u1),H)],mixc(hx('#7a5b45'),hx('#22394a'),.38))
    if zl>ZW: g=C.LinearGradient(0,Y(zl),0,Y(ZB)); g.add_color_stop_rgb(0,*hx('#3f9fdc')); g.add_color_stop_rgb(1,*hx('#123a5c')); x.c.rectangle(X(u0),Y(zl),X(6)-X(u0),Y(ZB)-Y(zl)); x.c.set_source(g); x.c.fill(); x.line(X(u0),Y(zl),X(3),Y(zl),'#cfeaf6',3)
    if tail: x.rect(X(100),Y(ZW),X(u1)-X(100),Y(ZB)-Y(ZW),'#3f87a5')
    us,bb=ground2(x,X,Y,u0,u1); r=np.random.default_rng(4)
    for i in range(150): u,z=mix(-260,430,r.random()),mix(10,ZB-3,r.random()); x.circ(X(u),Y(z),(.6+1.5*r.random())*s,'#7d5f42' if i%2 else '#c9a673',.6)
    rocktex(x,X,Y,-250,430,-80,-6,46,5,.25); x.line(X(u0),Y(ZB),X(-14),Y(ZB),'#f3d9a8',3); x.line(X(150),Y(ZB),X(u1),Y(ZB),'#f3d9a8',3)
    section(x,X,Y,fill=fill)
    if house: x.rect(X(112),Y(76),X(166)-X(112),Y(46)-Y(76),'inner',1,stroke='steel',lw=3); x.line(X(118),Y(60),X(166),Y(60),'steel',2); section(x,X,Y,fill=fill)
def shape(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; s=2.6; X0,Yb=650,745; X=lambda u:X0+u*s; Y=lambda z:Yb-z*s
    if t<b[1]+.3:
        cam=Keys3([(0,0,-60,110,14,24,900,960,540),(b[0]+.4,0,-60,108,24,23,860,960,530),(b[0]+3.3,0,-70,104,74,11,700,960,520),(b[1]+.3,0,-80,104,88,5,680,960,500)])(t); c0=mix(-133,0,ss((t-b[0]-.5)/2.2)) if t>b[0]+.1 else None; cf=sg(t,b[0]+.1,.5)
        if cf<1: scene3(x,cam,t)
        if cf>0:
            def f():
                scene3(x,cam,t,cut=c0); yd,yu=float(ydn(c0,HD)),float(yup(c0,HD)); k=1-sg(t,b[0]+2.8,.4); x.line(*cam.p1(c0,yd-60,HD+7),*cam.p1(c0,yu+60,HD+7),'cut',6,k)
            grp(x,cf,f)
    a=sg(t,b[1]-.1,.45)*(t<b[5]+.4)
    if a>0:
        def f():
            secview(x,t,X,Y); L1,L2=q[1][1]-b[1],q[2][1]-b[2]
            if t<b[3]+.4:
                k=1-sg(t,b[3]-.1,.4); x.dim(X(262),Y(0),X(262),Y(HD),'726 ft',sg(t,b[1]+.4,.9),size=72,off=24,a=k); 
                for z in (0,HD): x.line(X(15 if z else 190),Y(z),X(258),Y(z),'txt',2,.45*k*sg(t,b[1]+.6),dash=[8,9])
                k1=sg(t,b[1]+L1*.52,.7); yy=Y(HD)-34; x.line(X(0),yy,X(13.7),yy,'steel',4,k*k1); [x.line(X(u),yy-9,X(u),yy+9,'steel',4,k*k1) for u in (0,13.7)]; x.text('45 ft',X(13.7)+22,yy+16,60,'steel',k*k1,'l','an',sh=1); x.text('room for a road',X(13.7)+140,yy+14,34,'txt',k*sg(t,b[1]+L1*.75,.4),'l','sb',sh=1)
                xr=X(4)+1; x.rect(xr,Y(HD)-9,17,6,'cut',k*k1); 
                k2=sg(t,b[2]+.3,.8); y0=Yb+14; g1,g2=eo((t-b[2]-L2*.50)/.6),eo((t-b[2]-L2*.60)/.6); fw=91.44*s
                x.line(X(-16),Yb+62,X(185),Yb+62,'txt',4,k*k2); [x.line(X(u),Yb+50,X(u),Yb+74,'txt',4,k*k2) for u in (-16,185)]; x.text('660 ft',X(185)+24,Yb+88,72,'txt',k*k2,'l','an',sh=1)
                if g1>0: field(x,X(-7),y0,fw*g1,26,k)
                if g2>0: field(x,X(-7)+fw+4,y0,fw*g2,26,k)
                x.text('2 football fields',X(-24),Yb+74,38,'#9be8a8',k*sg(t,b[2]+L2*.72,.4),'r','b',sh=1)
            k=win(t,b[3]-.05,b[4]+.1,.4)
            if k>0:
                L=q[3][1]-b[3]
                for i in range(9): z=ZLK-8-i*(ZLK-ZB-12)/8; g=eo((t-b[3]-.6-i*.17)/.7); ln=(ZLK-z)*1.02*s*g+10; xe=X(-float(Uo(z)))-5; x.arrow(xe-ln+4*math.sin(t*4+i),Y(z),xe,Y(z),'txt',6+i*.9,k)
                x.text('Weak push',90,Y(ZLK)+60,40,'txt',k*sg(t,b[3]+1.,.4),'l','b',sh=1); x.text('Strong push',90,Y(ZB)+62,56,'txt',k*sg(t,b[3]+2.,.4),'l','b',sh=1)
            k=win(t,b[4]-.05,b[5]+.4,.4)
            if k>0:
                L=q[4][1]-b[4]; g=eo((t-b[4]-L*.10)/.8); xx=X(56); x.arrow(xx,Y(HD)-0+30,xx,mix(Y(HD)+40,Y(18),g),'ink',30,k); x.text('6.6 MILLION TONS',1000,300,96,'txt',k*sg(t,b[4]+L*.32,.4),'l','an',sh=1); x.text('Too heavy to slide',1004,364,46,'good',k*sg(t,b[4]+L*.66,.4),'l','b',sh=1); x.text('Too heavy to tip',1004,424,46,'good',k*sg(t,b[4]+L*.84,.4),'l','b',sh=1)
                for i in range(5): z=ZLK-30-i*34; x.arrow(X(-float(Uo(z)))-70-i*26+6*math.sin(t*4+i),Y(z),X(-float(Uo(z)))-6,Y(z),'txt',8,.85*k)
                gx=sg(t,b[4]+L*.55,.4)*k; [x.arrow(X(20+i*42),Yb+58,X(20+i*42)-44,Yb+58,'good',8,gx) for i in range(4)]; x.text('friction holds',X(-30),Yb+70,34,'good',gx,'r','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[5]-.05,.45)*(t<b[6]+.45)
    if a>0:
        cam=Keys3([(b[5]-.2,0,-60,150,0,18,860,960,540),(b[5]+4,0,-70,190,0,68,680,960,640),(b[6]+.4,0,-72,190,0,76,640,960,640)])(t)
        def f():
            scene3(x,cam,t,tw=False); k=ss((t-b[5]-2.4)/1.5); P=[cam.p1(float(v),float(yup(v,HD))-6.8,HD+1) for v in np.linspace(-129,129,50)]; pline(x,part(P,k),'cut',17,.95); x.text('AN ARCH',960,250,120,'txt',sg(t,b[5]+4.2,.4),'c','an',sh=1); x.text('lying on its side',960,308,46,'cut',sg(t,b[5]+4.7,.4),'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[6]-.05,.45)*(t<b[7]+.45)
    if a>0:
        def f():
            S=2.2; cx,cy=880,480; plan(x,t,S=S,cx=cx,cy=cy,damk=1,lake=1,flow=0); XX=lambda y:cx-y*S; YY=lambda v:cy-v*S; L=q[6][1]-b[6]; sq=1+.012*math.sin(t*3)
            for v in np.linspace(-108,108,8):
                g=eo((t-b[6]-.3-abs(v)*.004)/.8); y=float(yup(v,HD)); n=np.array([0,1.])if 0 else np.array([v/R0,math.sqrt(1-(v/R0)**2)]); p=np.array([v,y])+n*4; o=p+n*(74+4*math.sin(t*4+v)); x.arrow(XX(o[1]),YY(o[0]),mix(XX(o[1]),XX(p[1]),g),mix(YY(o[0]),YY(p[0]),g),'txt',12,g)
            x.text('The lake pushes',150,300,54,'txt',sg(t,b[6]+.6,.4),'l','b',sh=1)
            for sd in (-1,1):
                k=ss((t-b[6]-L*.38)/1.2); vs=np.linspace(4,121,30); P=[(XX(float(yup(v,HD))-6.8),YY(sd*v)) for v in vs]; pp=part(P,k)
                if len(pp)>2: pline(x,pp[:-1],'steel',13,1,False); x.arrow(*pp[-3],*(np.array(pp[-1])+(np.array(pp[-1])-np.array(pp[-3]))*1.4),'steel',13,1,hd=40)
                g=sg(t,b[6]+L*.68,.5); 
                for i in range(3): Xa=XX(-78)+(i-1)*44; Ya=YY(sd*133); x.arrow(Xa,Ya-sd*(92+7*math.sin(t*4+i)),Xa,Ya,'good',14,g)
            x.text('The arch squeezes tighter',1180,410,46,'steel',sg(t,b[6]+L*.46,.4),'l','b',sh=1); k=sg(t,b[6]+L*.72,.4); x.text('The canyon wall holds it',1150,170,46,'good',k,'l','b',sh=1); x.text('The canyon wall holds it',1150,822,46,'good',k,'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[7]-.05,.45)
    if a>0:
        cam=Keys3([(b[7]-.2,0,-60,110,38,24,820,1250,540),(D,0,-60,108,62,15,780,1250,540)])(t)
        def f():
            scene3(x,cam,t,cut=0.); g=C.LinearGradient(0,0,900,0); g.add_color_stop_rgba(0,*P['ink'],.75); g.add_color_stop_rgba(1,*P['ink'],0); c.set_source(g); c.rectangle(0,0,900,H); c.fill(); x.text('ARCH',120,300,130,'steel',sg(t,b[7]+.5,.4),'l','an',sh=1); x.text('+ GRAVITY',120,440,130,'cut',sg(t,b[7]+1.1,.4),'l','an',sh=1); card(x,'DESIGN TEAM LED BY','John Savage','U.S. Bureau of Reclamation',120,580,sg(t,b[7]+3.,.45))
        grp(x,a,f)
