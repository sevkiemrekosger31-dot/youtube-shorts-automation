from eng import *
import cv2, os
BUILD=os.environ['FILM_BUILD']
def grid(x,a=.10,gap=60):
    c=x.c; x.col('glass',a); c.set_line_width(1)
    for i in range(0,W,gap): c.move_to(i+.5,0); c.line_to(i+.5,H)
    for i in range(0,H,gap): c.move_to(0,i+.5); c.line_to(W,i+.5)
    c.stroke()
def panel(x,X,Y,w,h,a=.8,k=1.): x.rect(X,Y,w,h,'#0b1722',a*k,r=10); x.rect(X,Y,w,h,None,stroke='mut',lw=1.5,sa=.35*k,r=10)
def streaks(x,t,a=1.,y0=60,y1=860,n=34,sp=900,seed=2,col='txt'):
    r=np.random.default_rng(seed)
    for i in range(n):
        y=mix(y0,y1,r.random()); L=120+260*r.random(); s=sp*(.7+.6*r.random()); X=(r.random()*2600+t*s)%2600-400
        g=C.LinearGradient(X,0,X+L,0); g.add_color_stop_rgba(0,*P[col],0); g.add_color_stop_rgba(1,*P[col],.42*a); x.c.set_source(g); x.c.set_line_width(2+1.5*r.random()); x.c.move_to(X,y)
        x.c.curve_to(X+L*.3,y+7*math.sin(t*2+i),X+L*.7,y-7*math.sin(t*2+i),X+L,y); x.c.stroke()
_sim={}
def simframe(n,i,big):
    """girdap karesi -> cairo yuzeyi"""
    if n not in _sim:
        NX,NY,cx,px,ang,nf=np.load(f'{BUILD}/sim/{n}.npy'); NX,NY,nf=int(NX),int(NY),int(nf)
        lut=np.zeros((256,1,3),np.uint8); bg=np.array(hx('#122836'))[::-1]; A=np.array(hx('#8fe3ee'))[::-1]; B=np.array(hx('#ffcf5c'))[::-1]
        for q in range(256): d=(q-127.5)/127.5; k=min(1,abs(d)*1.5)**.8; lut[q,0]=np.uint8(255*(bg*(1-k)+(A if d>0 else B)*k))
        _sim[n]=(np.memmap(f'{BUILD}/sim/{n}.raw',np.uint8,'r',shape=(nf,NY,NX)),lut,nf,np.loadtxt(f'{BUILD}/sim/{n}.l'))
    M,lut,nf,l=_sim[n]; i=int(i)%nf; g=np.array(M[i]); g[:3]=127; g[-3:]=127; g[:,:3]=127; g[:,-4:]=g[:,-5:-4]; g=cv2.GaussianBlur(g,(3,3),0); g=cv2.resize(g,big,interpolation=cv2.INTER_CUBIC); b=cv2.LUT(cv2.merge([g,g,g]),lut); b=cv2.cvtColor(b,cv2.COLOR_BGR2BGRA)
    return C.ImageSurface.create_for_data(bytearray(b.tobytes()),C.FORMAT_RGB24,big[0],big[1])
def simpaint(x,n,i,X,Y,w,h,a=1.): paint(x,simframe(n,i,(w,h)),X,Y,a); x.rect(X,Y,w,h,None,stroke='mut',lw=2,sa=.5*a)

# 1 ---------------------------------------------------------------
def acilis(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]
    K=Keys([(0,250,-34,-13,640,960,600),(b[0]+1.5,470,-22,-4,1500,960,520),(b[1]-.1,400,-14,1,1750,960,520),(b[1]+2.6,-14,-10,7,330,960,540),(b[3]-1.1,-22,8,7,300,960,540),(b[3]+.7,600,16,4,760,1100,560),(b[4]-.2,610,20,3,740,1200,540),(b[4]+2.2,390,14,3,1800,1290,520),(b[5]-.2,390,10,3,1850,1290,520),(b[5]+3.2,390,-8,3,1850,1250,520),(D,390,-16,3,1800,1290,520)])
    cam=K(t); f=1-sg(t,b[1]+.4,1.2); f=max(f,sg(t,b[3]-.7,.6)*(1-sg(t,b[5]+1.2,1.2))) if t<b[5]+3 else 0
    world(x,cam,'dusk',front=f,water=win(t,b[2]+2.,b[3],.6))
    lowc=130*sg(t,b[1]+.5,1.6)*(1-sg(t,b[3]-.8,.5)); swp=mix(840,0,ss((t-b[5]-.5)/3.0)) if t>b[5]+.5 else None
    bend=None
    if b[4]+1.9<t<b[4]+4: k=math.sin((t-b[4]-1.9)*5.2)*22*win(t,b[4]+1.9,b[4]+4,.4); bend=lambda z:(k*(z/828)**1.8,0)
    tower(x,cam,cut=(0,lowc) if lowc>1 else swp,bend=bend)
    if swp and swp>3:
        w=70; Y=cam.p1(0,0,swp)[1]; X=cam.p1(0,0,swp)[0]; x.line(X-260,Y,X+260,Y,'cut',5); x.line(X-360,Y,X+360,Y,'cut',2,.5)
    k=eo((t-b[0]-.9)/1.6)*(1-sg(t,b[1]-.2,.4))
    if k>0:
        A,B=cam.p1(120,0,0),cam.p1(120,0,828*k); x.line(*A,*B,'txt',3,k); x.line(A[0]-12,A[1],A[0]+12,A[1],'txt',3,k); x.line(B[0]-12,B[1],B[0]+12,B[1],'txt',3,k); x.text(f'{2717*k:,.0f} ft',B[0]+30,mix(A[1],B[1],.62),110,'txt',k,'l','an',sh=1)
    a=win(t,b[1]+2.6,b[3]-.7,.5)
    if a>0:
        p=cam.p1(-90,0,-1.8); x.lab(p[0],p[1],130,cam.p1(-120,0,40)[1],'Sand',sg(t,b[2]+.1),a=a,size=44); p=cam.p1(60,0,-38); x.lab(p[0],p[1],p[0]+150,p[1]+10,'Weak rock',sg(t,b[2]+.7),a=a,size=44); p=cam.p1(-85,0,-14); x.lab(p[0],p[1],130,p[1]+60,'Salty groundwater',sg(t,b[3]-3.2),a=a,size=44,col='#9fd0ff')
    streaks(x,t,win(t,b[3]-.3,b[4]+1,.7))
    a=win(t,b[4],b[5],.3); r=q[4][1]-b[4]
    if a>0:
        for i,(s,d) in enumerate((("Why doesn't it sink?",.1),("Why doesn't it fall over?",r*.24),('Concrete, 2,000 feet up?',r*.52))): x.text(s,120,330+i*105,64,'txt',a*sg(t,b[4]+d,.35),'l','b',sh=1)
        k=sg(t,b[4]+r*.55,1.3); 
        if k>0: A,B=cam.p1(-9,-30,0),cam.p1(-9,-30,606*k); x.line(*A,*B,'cut',9,a); x.circ(*B,11,'cut',a)
    k=eo((t-e-.25)/.7)
    if k>0: 
        x.rect(96,300,14,330*k,'cut'); x.c.save(); x.c.rectangle(110,230,1000*k,480); x.c.clip(); x.text('BURJ KHALIFA',140,455,176,'txt',1,'l','an',sh=.7); x.text('HOW WAS IT BUILT?',140,612,120,'cut',1,'l','an',sh=.7); x.c.restore()

# 2 ---------------------------------------------------------------
def eiffel(x,X,Y,h,col,a):
    c=x.c; w=h*.38; L=[(X-w/2,Y),(X-w*.2,Y-h*.3),(X-w*.075,Y-h*.62),(X-w*.018,Y-h*.93)]; R=[(2*X-p[0],p[1]) for p in L]
    c.move_to(*L[0]); c.curve_to(X-w*.33,Y-h*.13,X-w*.23,Y-h*.24,*L[1]); c.curve_to(X-w*.14,Y-h*.42,X-w*.1,Y-h*.5,*L[2]); c.line_to(*L[3]); c.line_to(X,Y-h); c.line_to(*R[3]); c.line_to(*R[2]); c.curve_to(X+w*.1,Y-h*.5,X+w*.14,Y-h*.42,*R[1]); c.curve_to(X+w*.23,Y-h*.24,X+w*.33,Y-h*.13,*R[0]); c.line_to(X+w*.3,Y); c.curve_to(X+w*.24,Y-h*.13,X-w*.24,Y-h*.13,X-w*.3,Y); c.close_path(); x.col(col,.55*a); c.fill_preserve(); x.col(col,a); c.set_line_width(2.5); c.stroke()
    for f,g in ((.17,.62),(.33,.42),(.86,.10)): x.rect(X-w*g/2,Y-h*f-3,w*g,6,col,a)
def fikir(x,t,q,D):
    b=[c[0] for c in q]; paint(x,sky('flat')); grid(x)
    g=sg(t,b[4]+.3,2.4); zs=mix(518/828,1,g); cam=Cam((0,0,400),-20+t*1.3,0,3000,2520,1060,500); base=cam.p1(0,0,0)[1]; y=lambda z:cam.p1(0,0,z)[1]
    x.line(560,base,1690,base,'mut',2,.7); k=eo((t-.3)/2.2)
    x.rect(1012,base,96,12,'cut',sg(t,b[5]+.2)); 
    for i in range(9): x.line(1016+i*11,base+12,1016+i*11,base+12+44*sg(t,b[5]+.2),'cut',3,sg(t,b[5]+.2))
    tower(x,cam,zs=zs,style='blue' if g<1 or True else 'glass',top=828*k)
    for i,(a,s,s2,d) in enumerate((('CLIENT','Emaar',None,b[0]+.9),('ARCHITECT','Adrian Smith','SOM, USA',b[1]+2.2),('STRUCTURE','Bill Baker','SOM, USA',b[1]+4.4))):
        a0=sg(t,d,.45)*(1-.55*sg(t,b[2],.6)); Y=300+i*185; x.rect(120,Y-34,8,118*sg(t,d,.45),'cut',a0); x.text(a,150,Y-8,27,'mut',a0,'l','sb'); x.text(s,150,Y+46,54,'txt',a0,'l','b'); 
        if s2: x.text(s2,150,Y+84,28,'mut',a0,'l','m')
    k=sg(t,b[2]+1.2,.8); a=1-sg(t,b[5]+.3,.4)*.0
    if k>0: x.dim(1190,base,1190,y(518),'1,700 ft',k,size=54,off=24)
    if g>0:
        x.line(980,y(518),1240,y(518),'mut',2,g,dash=[8,8]); eiffel(x,1545,mix(base,y(518),ss((t-b[4]-2.1)/1.3)),310*cam.sc((0,0,400)),'steel',sg(t,b[4]+1.6,.6)); x.text('Eiffel Tower',1545,y(518)+44,34,'steel',sg(t,b[4]+3.3,.5),'c','sb')
        q0=sg(t,b[4]+.6,1.6)
        if t<b[5]+.4: x.dim(1190,y(518),1190,y(518+310*g),'+1,017 ft',q0,size=54,off=24,col='steel')
    k=sg(t,b[5]+.9,.6)
    if k>0:
        z=828+18*math.sin(t*3.1)*(1-sg(t,D-1.4,.8)); Y=y(z); x.line(930,Y,1190,Y,'cut',4,k,dash=[14,9]); x.text('? ft',905,Y+34,96,'cut',k,'r','an'); x.text('Foundation ready',985,base+48,34,'cut',k,'r','sb')

# 3 ---------------------------------------------------------------
def zemin(x,t,q,D):
    b=[c[0] for c in q]; s=mix(30,4.75,sg(t,b[2]-.2,2.2)); Y0=mix(330,150,sg(t,b[2]-.2,2.2)); R=1690; y=lambda d:Y0+d*s
    paint(x,sky('dusk',int(Y0)+6 if False else 330)); k=ss((t-b[0]-.2)/2.2)
    x.rect(0,Y0,W,H,'#c29160')
    c=x.c; c.save(); c.rectangle(0,Y0,W,(H-Y0)*k+1); c.clip()
    for z0,z1,n,col in LAY:
        x.rect(0,y(z0),W,(H if z1>170 else y(z1))-y(z0)+1,col)
    r=np.random.default_rng(3)
    for i in range(260):
        d=r.random()**1.6*150; X=r.random()*W; j=next(v for v,l in enumerate(LAY) if l[0]<=d<l[1]); Y=y(d)
        if j in(0,2): x.circ(X,Y,1+2.2*r.random(),'ink',.22)
        elif j==5: x.circ(X,Y,3+6*r.random(),'txt',.12)
        else: x.line(X,Y,X+20+70*r.random(),Y,'ink',1.6,.2)
    c.restore(); x.line(0,Y0,W,Y0,'#f3d9a8',4)
    if k<1: x.line(0,Y0+(H-Y0)*k,W,Y0+(H-Y0)*k,'cut',5)
    for hx0 in (1480,1530): human(x,hx0,Y0,1.78*s*(1 if s>12 else 1))
    a=win(t,b[1],b[2]+.2,.4); 
    if a>0: x.rect(0,Y0,R,3.7*s,None,stroke='txt',lw=4,sa=a); x.dim(560,Y0,560,y(3.7),'≈ 13 ft of sand',sg(t,b[1]+.3,.8),size=60,off=30,a=a)
    N=[(3.7,9.8,'Calcarenite',0),(9.8,16,'Sand and silt',1),(16,31,'Limy sandstone',2),(31,71,'Limy siltstone',3),(71,93.5,'Conglomerate',4),(93.5,143,'Claystone and siltstone',5)]
    for z0,z1,n,i in N: x.text(n,120,(y(z0)+y(min(z1,142)))/2+11,31 if z1-z0>7 else 26,'txt',sg(t,b[2]+1.9+i*.33,.4),'l','sb',sh=.8) if z1-z0>7 else x.text(n,(215,350)[i],(y(z0)+y(z1))/2+9,25,'txt',sg(t,b[2]+1.9+i*.33,.4),'l','sb',sh=.8)
    pass
    a=win(t,b[3],b[4]+.1,.4)
    if a>0:
        panel(x,760,210,760,560,.86,a); x.text('Compressive strength',800,272,36,'txt',a,'l','sb')
        for X,v,n,col,d in ((900,25,'Ordinary concrete','cut',.5),(1230,2.5,'The rock here','#c9a07a',1.7)):
            g=eo((t-b[3]-d)/.9); h=v*13*g; x.rect(X-70,680-h,140,h,col,a); x.hatch([(X-70,680-h),(X+70,680-h),(X+70,680),(X-70,680)],'ink',a=.25*a) if h>4 else 0
            x.text('3,600 psi' if v>9 else '145–360 psi',X,660-h,42,'txt',a*g,'c','b'); x.text(n,X,730,30,'txt',a,'c','sb')
        x.line(790,680,1490,680,'txt',3,a)
    a=sg(t,b[4],.3)*(1-sg(t,b[6]-.2,.4)); d=140*ss((t-b[4]-.4)/3.4); X=980
    if a>0:
        x.poly([(X-60,Y0),(X,Y0-105),(X+60,Y0)],None,stroke='steel',w=7,sa=a,close=False); x.rect(X-9,Y0,18,d*s,'ink',.9*a); x.line(X,Y0-100,X,y(d),'steel',5,a); x.poly([(X-14,y(d)-22),(X+14,y(d)-22),(X,y(d)+4)],'steel',a)
        x.text(f'{d*460/140:.0f} ft',X+40,max(y(d),Y0+70)-6,68,'txt',a,'l','an',sh=1); x.text('No solid bedrock',X+40,y(d)-86,36,'cut',a*sg(t,b[4]+4.2,.5),'l','b',sh=1)
    k=sg(t,b[5]+1.2,1.2)
    if k>0:
        c.save(); c.move_to(0,H)
        for i in range(0,W+20,20): c.line_to(i,y(2.5)+3*math.sin(i*.02+t*2.4))
        c.line_to(W,H); c.close_path(); x.col('water',.27*k); c.fill_preserve(); c.restore(); c.new_path(); x.line(0,y(2.5),W,y(2.5),'water',4,k); x.lab(620,y(2.5),660,y(2.5)+92,'Groundwater: 8 ft down',sg(t,b[5]+2),size=42,col='#bfe0ff',a=1-sg(t,b[6]-.2,.4))
    a=sg(t,b[6]-.1,.5)
    if a>0: lens_rust(x,1130,520,300*eo((t-b[6]+.1)/.6),t-b[6])
    gauge(x,(-60,0),txt='Below ground')
def lens_rust(x,X,Y,R,u):
    c=x.c; c.save(); c.arc(X,Y,max(R,1),0,2*math.pi); c.clip(); x.rect(X-R,Y-R,2*R,2*R,'cut'); x.hatch([(X-R,Y-R),(X+R,Y-R),(X+R,Y+R),(X-R,Y+R)],a=.5)
    x.rect(X-R,Y-R,70,2*R,'water',.85); g=cl((u-.8)/3.4)
    for i in range(3):
        yy=Y-170+i*170; rr=46; x.circ(X+60,yy,rr+16*g*(1+.2*i),'#7a3b1e',g); x.circ(X+60,yy,rr*(1-.32*g),'steel')
    r=np.random.default_rng(8)
    for i in range(34): f=(r.random()+u*.22)%1; x.circ(X-R+40+f*(R+20),Y-R+r.random()*2*R,6,'#cfe8ff',.9*(1-f*.5))
    c.restore(); x.circ(X,Y,R,None,stroke='txt',w=6)
    if R>250: x.text('Salt water',X-R-24,Y-180,36,'#bfe0ff',1,'r','sb',sh=1); x.text('Rusting steel',X+R+22,Y+10,36,'steel',sg(u,1.4),'l','sb',sh=1)

# 4 ---------------------------------------------------------------
def pile_points():
    g=unary_union([hexa(19,math.pi/6)]+[Polygon([(0,-12.5),(52,-12.5),(60,-6),(60,6),(52,12.5),(0,12.5)])]*0)
    from shapely import affinity
    w=Polygon([(0,-12.2),(53,-12.2),(60,-6),(60,6),(53,12.2),(0,12.2)]); g=unary_union([hexa(20,math.pi/6)]+[affinity.rotate(w,math.degrees(a),origin=(0,0)) for a in DIRS]); from shapely.geometry import Point
    for s in np.arange(5.6,3.6,-.02):
        pts=[(i*s+(j%2)*s/2,j*s*.866) for j in range(-22,23) for i in range(-22,23)]; pts=[p for p in pts if g.contains(Point(p))]
        if len(pts)>=194: break
    k=len(pts)-194; pts.sort(key=lambda p:math.hypot(*p)); rm=set(np.linspace(8,len(pts)-30,k).astype(int).tolist()) if k else set(); pts=[p for i,p in enumerate(pts) if i not in rm]; return g,pts[:194]
RAFT,PILES=pile_points()
def strata(x,X,w,y,dmax,a=1.):
    for z0,z1,n,col in LAY:
        if z0>=dmax: break
        x.rect(X,y(z0),w,y(min(z1,dmax))-y(z0)+1,col,a)
def shaft(x,X,Y,h,w,mode,p,t):
    """kazik yapim adimi. mode 0 kuyu+sivi, 1 kafes, 2 beton; p ilerleme"""
    c=x.c; c.save(); c.rectangle(X-230,Y,460,h+50); c.clip(); 
    y=lambda d:Y+d*(h/50); strata(x,X-230,460,y,62); d=h*(p if mode==0 else 1); x.rect(X-w/2,Y,w,d,'#2f6b74'); r=np.random.default_rng(5)
    for i in range(24): x.circ(X-w/2+r.random()*w,Y+((r.random()*h-t*22)%h),2.5,'txt',.25) if mode!=2 and Y+((r.random()*h))<Y+d else 0
    def cage(top):
        for i in range(5): xx=X-w/2+16+i*(w-32)/4; x.line(xx,top,xx,top+h-14,'steel',5)
        for i in range(int(h/24)): x.line(X-w/2+16,top+8+i*24,X+w/2-16,top+8+i*24,'steel',2.5)
    if mode==0:
        x.line(X,Y-400,X,Y+d,'#c9d3d6',10)
        for i in range(6): yy=Y+d-14-i*20+(t*60%20); x.poly([(X-w/2+8,yy),(X+w/2-8,yy-12),(X+w/2-8,yy-5),(X-w/2+8,yy+7)],'#c9d3d6') if yy>Y else 0
    if mode==1: cage(Y-h*(1-p)+4)
    if mode==2:
        cage(Y+4); f=h*p; x.conc(X-w/2,Y+h-f,w,f,gap=14,edge=False); 
        if p<.99: x.rect(X-12,Y-60,24,h*(1-p)+30+60 if h*(1-p)+30<h else h+50,'#c9d3d6'); 
        for i in range(5): xx=X-w/2+16+i*(w-32)/4; x.line(xx,Y,xx,Y+h-14,'steel',3,.55)
    c.restore(); x.line(X-230,Y,X+230,Y,'#f3d9a8',4)
def kazik(x,t,q,D):
    b=[c[0] for c in q]; paint(x,sky('flat')); c=x.c
    # A: genel kesit + plan
    a=1-sg(t,b[3]-.3,.4)
    if a>0:
        s=11.2; Y0=170; y=lambda d:Y0+d*s; cx=520; X=lambda m:cx+m*s; c.push_group()
        c.save(); c.rectangle(0,Y0-60,1010,H); c.clip(); strata(x,0,1010,y,90); x.rect(0,Y0-60,1010,60,'#1f4557'); x.rect(X(-38),y(-20),76*s,20*s,'inner'); 
        for i in range(6): x.line(X(-38),y(-i*3.75),X(38),y(-i*3.75),'cut',4)
        for m in(-38,-20,-6,6,20,38): x.line(X(m),y(-20),X(m),y(10),'cut',6)
        x.rect(X(-38),y(0),76*s,6.3*s,'inner'); x.line(X(-38),y(3.2),X(38),y(3.2),'cut',5); x.conc(X(-40),y(6.3),80*s,3.7*s); k=sg(t,b[0]+1.6,2.2)
        for i in range(17): m=-38.2+i*4.77; x.conc(X(m)-.75*s,y(10),1.5*s,47.4*s*eo((t-b[0]-1.4-i*.05)/1.6),gap=9)
        x.line(0,Y0,1010,Y0,'#f3d9a8',4); c.restore()
        k=sg(t,b[2]+1.7,1.); x.dim(X(41.4),y(10),X(41.4),y(57.4),'',k); x.text('≈ 150 ft',X(41.4)+22,y(50),50,'txt',sg(k,.5,.5),'l','sb',sh=1); 
        k=sg(t,b[2]+.4,.7); x.line(X(-38.95),y(60),X(-37.45),y(60),'txt',5,k); x.text('5 ft across',X(-41),y(63.6),34,'txt',k,'l','sb',sh=1)
        k=sg(t,b[1]-.1,.5); n=int(194*eo((t-b[1]-.1)/2.0)); px,py=1370,500; S=5.0
        geom(x,RAFT,lambda p:np.stack([px+p[:,0]*S,py-p[:,1]*S],1),'cutd',.35*k,stroke='cut',w=3)
        for i in range(n): x.circ(px+PILES[i][0]*S,py-PILES[i][1]*S,5.4,'cut'); 
        x.text(str(n),1120,300,130,'txt',k,'l','an'); x.text('piles',1120,350,44,'txt',k,'l','sb'); x.text('Seen from above (schematic)',1400,812,28,'mut',k,'c','m')
        c.pop_group_to_source(); c.paint_with_alpha(a)
    a=win(t,b[3]-.1,b[6],.4)
    if a>0:
        c.push_group(); e3,e4,e5=q[3],q[4],q[5]
        for i,(n,st,en) in enumerate((('1  Drill, fill with fluid',b[3]+.25,e3[1]),('2  Lower the steel cage',b[4]-.2,e4[1]+.5),('3  Pour from the bottom',b[5],e5[1]+.2))):
            X=370+i*560; k=sg(t,st-.4,.5)
            if k<=0: continue
            c.push_group(); shaft(x,X,230,590,150,i,ss((t-st)/(en-st)),t); x.text(n,X-230,196,38,'txt',1,'l','b'); c.pop_group_to_source(); c.paint_with_alpha(k)
        c.pop_group_to_source(); c.paint_with_alpha(a)
        note(x,'Schematic drawing, width exaggerated',a)
    a=sg(t,b[6]-.1,.4)*(1-sg(t,b[8]-.3,.4))
    if a>0:
        c.push_group(); y=lambda d:150+d*12; c.save(); c.rectangle(0,150,940,H); c.clip(); strata(x,0,940,y,92); c.restore(); X=620; x.conc(X-46,150,92,570); 
        for i in range(9):
            Y=205+i*58; k=eo((t-b[6]-2.2-i*.07)/.5)*(.8+.2*math.sin(t*5-i)); 
            for sgn in(-1,1): x.arrow(X+sgn*96,Y+44,X+sgn*96,Y+44-62*k,'txt',9) if k>.1 else 0
        k=sg(t,b[6]+1,.5); x.arrow(X,830,X,735,'mut',10,.7*k); x.text('Little support here',X+40,810,32,'mut',k,'l','sb',sh=1); x.text('Friction',X+128,440,42,'txt',sg(t,b[6]+2.6,.5),'l','b',sh=1); x.arrow(X,60+0,X,146,'cut',18)
        k=sg(t,b[7],.5)
        if k>0:
            u=eo((t-b[7]-.3)/1.4); x.rect(1180,180,4.71*12.6*u,47.4*12.6,'cut',k); x.hatch([(1180,180),(1180+59*u,180),(1180+59*u,777),(1180,777)],a=.5*k); x.text('Side',1262,440,46,'txt',k*u,'l','b'); x.text('≈ 2,400 sq ft',1262,494,46,'cut',k*u,'l','b')
            x.circ(1060,768,9.5,'cut',k); x.text('Tip',1030,690,40,'txt',k,'c','b'); x.text('≈ 19 sq ft',1030,736,36,'cut',k,'c','b'); x.text('Same scale',1180,828,28,'mut',k,'l','m')
        c.pop_group_to_source(); c.paint_with_alpha(a)
    a=sg(t,b[8]-.1,.4)
    if a>0:
        y=lambda d:330+d*9; c.push_group(); c.save(); c.rectangle(0,330,1000,H); c.clip(); strata(x,0,1000,y,92); c.restore(); X=500; sk=6*sg(t,b[9]+1.2,1.); x.conc(X-50,330+sk,100,440); f=mix(1,2.03,ss((t-b[9]-.5)/1.6)); hh=62*f
        k=eo((t-b[8])/.7); x.rect(X-150,330-hh*k+sk-(1-k)*120,300,hh,'#c9d3d6'); x.text(f'{3000*f if f<2 else 6000:,.0f} t'+('+' if f>2 else ''),X,330-hh/2*k+sk+16-(1-k)*120,52,'ink',k,'c','b')
        for i in range(6):
            for sgn in(-1,1): x.arrow(X+sgn*92,420+i*62,X+sgn*92,420+i*62-44,'txt',8,k)
        G0,G1,Y=1110,1650,560; x.rect(G0,Y,G1-G0,54,'#22394a',r=8); v=3000*f; x.rect(G0,Y,(G1-G0)*min(1,v/6100)*k,54,'cut',r=8); 
        for v0,n in((3000,'Working load'),(6000,'Test load')): XX=G0+(G1-G0)*v0/6100; x.line(XX,Y-16,XX,Y+70,'txt',3); x.text(f'{v0:,} t',XX,Y-32,40,'txt',1 if v0<4000 else sg(t,b[9]+1,.5),'c','b'); x.text(n,XX,Y+112,30,'mut',1 if v0<4000 else sg(t,b[9]+1,.5),'c','sb')
        c.pop_group_to_source(); c.paint_with_alpha(a)
    gauge(x,(-57,-10),txt='−187 ft')

# 5 ---------------------------------------------------------------
def radye(x,t,q,D):
    b=[c[0] for c in q]; paint(x,sky('flat')); c=x.c; a=1-sg(t,b[2]-.3,.4)
    if a>0:
        c.push_group(); s=62; Y=440; X0=100; w=920; k=eo((t-b[0]-.3)/1.8); c.save(); c.rectangle(0,0,1020,H); c.clip(); x.rect(0,0,1020,440,'#1a2f3e'); x.rect(0,Y,1020,H,'#a98257'); r=np.random.default_rng(1)
        for i in range(120): x.circ(r.random()*1020,Y+r.random()*430,2,'ink',.25)
        for i in range(4): x.conc(150+i*4.6*s*.86,Y,1.5*s,660)
        x.conc(X0-200,Y-3.7*s*k,w+200+0,3.7*s*k); 
        for j in range(3):
            if k>.95: x.line(0,Y-3.7*s+22+j*88,1020,Y-3.7*s+22+j*88,'steel',4,.7)
        c.restore(); human(x,880,Y-3.7*s*k,1.78*s); x.dim(560,Y,560,Y-3.7*s,'12 ft',sg(t,b[0]+1.8,.8),size=72,off=26)
        px,py,S=1370,520,5.1; xf=lambda p:np.stack([px+p[:,0]*S,py-p[:,1]*S],1); kk=sg(t,b[1]-.2,.5); core=hexa(20,math.pi/6); L=q[1][1]-b[1]
        geom(x,RAFT,xf,'#22394a',kk,stroke='mut')
        for w0 in range(4):
            g=core if w0==3 else RAFT.difference(core).intersection(Polygon([(0,0)]+[(150*math.cos(DIRS[w0]+u),150*math.sin(DIRS[w0]+u)) for u in(-1.04,-.5,0,.5,1.04)]).buffer(.3)); k2=sg(t,b[1]+L*.42+w0*.45,.5); geom(x,g,xf,'cut',k2,stroke='ink',w=5)
            cc=g.centroid; x.text('center' if w0==3 else 'wing',px+cc.x*S,py-cc.y*S+11,34,'ink',k2,'c','b')
        x.text('The raft, from above',1370,228,36,'txt',kk,'c','sb'); c.pop_group_to_source(); c.paint_with_alpha(a)
    a=win(t,b[2]-.1,b[4]-.05,.4)
    if a>0:
        c.push_group(); L=q[2][1]-b[2]; X0,X1=120,1120; w=X1-X0
        rows=[(150,'conc'),(690,'mem'),(716,'soil')]; x.conc(X0,160,w,530,edge=False); x.rect(X0,690,w,26,'#1b5fae'); x.rect(X0,716,w,144,'#a98257'); x.rect(X0,716,w,144,'water',.35)
        r=np.random.default_rng(6)
        for i in range(40):
            f=(r.random()+t*.12)%1; X=X0+r.random()*w; x.circ(X,860-f*130,6,'#cfe8ff',.9*(1-f*.6))
        for i in range(11): x.circ(X0+60+i*88,400,26,'steel'); x.circ(X0+60+i*88,400,26,None,stroke='ink',w=2)
        x.line(X0,360,X1,360,'steel',12); ti=sg(t,b[2]+L*.68,.6)
        if ti>0:
            c.save(); c.rectangle(X0,560,w*ti,40); c.clip()
            for i in range(60): x.line(X0+i*18,566,X0+i*18+18,592,'#e8eef0',3); x.line(X0+i*18+18,566,X0+i*18,592,'#e8eef0',3)
            c.restore()
        cu=sg(t,b[3]+.2,.5)
        if cu>0:
            for i in range(11):
                for j in range(3): f=((t*.9+j/3+i*.13)%1); x.circ(X0+60+i*88,560-f*128,6,'good',cu*(1-abs(f-.5)))
                x.circ(X0+60+i*88,400,33,None,stroke='good',w=4,a=cu)
        for Y,s1,s2,d,col in((702,'Waterproofing','First line of defense',.30,'#9fc8ff'),(270,'Dense concrete','Hard for water to get in',.50,'cut'),(578,'Titanium mesh','Carries a tiny current',.72,'#e8eef0')):
            x.lab(X1-10,Y,1200,Y+4,s1,sg(t,b[2]+L*d,.7),sub=s2 if Y!=702 else 'First line of defense',size=42,col=col)
        x.lab(X0+60+10*88+26,400,1200,404,'Steel bars',sg(t,b[3]+1,.6),sub='The current stops the rust',size=42,col='good'); c.pop_group_to_source(); c.paint_with_alpha(a)
    a=sg(t,b[4]-.1,.4)
    if a>0:
        c.push_group(); Y0=250; S=6.0
        for X,v,n,s1,st,col in((430,75,'Calculated','≈ 3 in',b[4]+.6,'mut'),(1120,43,'Measured, February 2008','1.7 in',b[5]+1.4,'cut')):
            k=ss((t-st)/2.0); al=sg(t,st-.6,.4); d=v*S*k; x.rect(X-230,Y0,460,560,'#a98257',al); x.rect(X-150,Y0,300,560,'#8f6748',al); x.rect(X-150,Y0-70+0,300,d+70,'#1a2f3e',al); x.rect(X-150,Y0-70,300,70,'flat' if False else '#152b39',al)
            x.conc(X-150,Y0-120+d,300,120,al); x.line(X-250,Y0,X-150,Y0,'#f3d9a8',5,al); x.line(X+150,Y0,X+250,Y0,'#f3d9a8',5,al)
            for m in range(0,91,10): x.line(X+165,Y0+m*S,X+(200 if m%50 else 220),Y0+m*S,'txt',3,al)
            x.text(s1,X-250,Y0+500-30,0.1,'txt',0); x.text(s1,X,Y0+d+88,76,'txt',al*sg(k,.7,.3),'c','an',sh=1); x.text(n,X,Y0-150 if False else 850,34,'txt',al,'c','sb',sh=1)
        x.text('0',1120+236,Y0+12,30,'mut',sg(t,b[5]+.8,.4),'l','sb'); x.text('2 in',1120+236,Y0+50*S+10,30,'mut',sg(t,b[5]+.8,.4),'l','sb'); c.pop_group_to_source(); c.paint_with_alpha(a)
    gauge(x,-8)
