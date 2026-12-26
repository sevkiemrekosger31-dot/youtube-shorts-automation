from eng2 import *
from parts import grid,panel,streaks
def big(x,s,X,Y,z,col='txt',a=1.,al='l'): return x.text(s,X,Y,z,col,a,al,'an',sh=1)

# 1 ---------------------------------------------------------------
def opening(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]; m1=b[1]+(q[1][1]-b[1])*.60
    K=Keys3([(0,0,500,120,30,26,3300,960,560),(b[1]-.5,0,350,120,12,21,2900,960,540),(b[1]+.8,0,-60,110,0,9,2450,960,520),(m1-.5,0,-60,110,-3,9,2400,960,520),(m1+1.7,-60,-50,95,58,6,560,980,500),(b[3]-.5,-60,-50,95,52,6,600,980,500)])
    if t<b[3]-.1 or t>=b[4]-.25:
        if t<b[3]: cam=K(t); cut=None if t<m1-.2 else mix(-1150,-60,ss((t-m1+.2)/1.7)); sp=0
        else:
            cam=Keys3([(b[4]-.3,60,-60,110,-34,11,1500,1080,540),(b[5]-.2,60,-60,110,-24,10,1450,1080,540),(b[5]+.9,-300,-60,100,30,10,1500,1150,520),(b[5]+3.6,40,-55,92,52,8,640,1410,520),(D,40,-55,92,47,8,620,1410,520)])(t); cut=None if t<b[5]+.7 else mix(-1150,40,ss((t-b[5]-.7)/3.0)); sp=1
        scene3(x,cam,t,cut=cut,spill=sp)
        if cut is not None and cut<30 and t>b[5]:
            A,B=cam.p1(cut,12,215),cam.p1(cut,-130,215); x.line(*A,*B,'cut',5); x.line(*cam.p1(cut,60,215),*cam.p1(cut,-190,215),'cut',2,.5)
    else:
        cam=Keys3([(b[3]-.2,0,-900,70,200,15,2500,960,560),(b[4],-100,-1700,70,188,13,2700,960,560)])(t); scene3(x,cam,t,town=1.)
        for i in range(3):
            for k in range(3):
                f=((t-b[3])*.35+k/3)%1; y=-250-2600*f; X=float(center(np.array(y)))+(i-1)*230; arr3(x,cam,(X,y+140,70),(X,y-160,70),'cut',13*(1.25-.6*f),win(f,0,1,.18)*sg(t,b[3]+.9,.6))
        x.text('Millions of people live downstream',120,230,60,'txt',sg(t,b[3]+1.7)*(1-sg(t,b[4]-.4,.3)),'l','b',sh=1)
    # lake length
    a=win(t,b[0]+1.2,b[1]-.1,.5)
    if a>0:
        k=ss((t-b[0]-1.2)/2.0); Y=np.linspace(260,260+5200*k,30); P=[cam.p1(float(center(np.array(y)))*.9,float(y),176) for y in Y]; x.poly(P,None,stroke='txt',w=7,sa=a,close=False); x.arrow(*P[-4],*P[-1],'txt',7,a,34); big(x,'≈ 400 miles',120,330,130,a=a*sg(t,b[0]+1.9)); x.text('of lake behind it',126,392,46,'txt',a*sg(t,b[0]+2.2),'l','sb',sh=1)
    a=win(t,b[1]+.4,m1-.2,.35)
    if a>0:
        k=eo((t-b[1]-.5)/1.4); A,B=cam.p1(-1130*k,0,228),cam.p1(1130*k,0,228); x.line(*A,*B,'txt',4,a); [x.line(p[0],p[1]-14,p[0],p[1]+14,'txt',4,a) for p in(A,B)]; big(x,'almost 1½ miles',960,A[1]-46,104,a=a*sg(t,b[1]+1.),al='c')
    a=win(t,m1+1.1,b[2]+.3,.4)
    if a>0:
        k=eo((t-m1-1.2)/1.1); A,B=cam.p1(-60,34,4),cam.p1(-60,34,4+181*k); x.line(*A,*B,'txt',4,a); [x.line(p[0]-14,p[1],p[0]+14,p[1],'txt',4,a) for p in(A,B)]; big(x,'594 ft',A[0]-34,(A[1]+B[1])/2+34,104,a=a*sg(t,m1+1.5),al='r')
    a=win(t,b[2],b[3]-.2,.35)
    if a>0:
        L=q[2][1]-b[2]
        for i in range(6): z=22+i*27; f=.5+.5*math.sin(t*4-i*.5); w=(178-z)*.62; arr3(x,cam,(-60,30+w+10*f,z),(-60,8+10*f,z),'#d6ebff',11,a*sg(t,b[2]+.3+i*.06))
        g=sg(t,b[2]+L*.62,.4); p=cam.p1(-60,-30,150); r=cam.p1(-60,-38,24); x.arrow(p[0],p[1]-20,r[0],r[1],'txt',26,a*g); x.text('Its own weight',1230,250,72,'cut',a*g,'l','b',sh=1)
    a=win(t,b[4],b[5],.3); r=q[4][1]-b[4]
    if a>0:
        for i,(s,d) in enumerate((('A wall in the middle of a river?',.08),("Why doesn't it slide?",r*.42),('How does a ship get past?',r*.74))): x.text(s,110,235+i*92,60,'txt',a*sg(t,b[4]+d,.35),'l','b',sh=1)
    k=eo((t-e-.25)/.7)
    if k>0:
        x.rect(96,300,14,330*k,'cut'); x.c.save(); x.c.rectangle(110,230,1150*k,480); x.c.clip(); x.text('THREE GORGES DAM',140,455,150,'txt',1,'l','an',sh=.8); x.text('HOW WAS IT BUILT?',140,612,120,'cut',1,'l','an',sh=.8); x.c.restore()

# 2 ---------------------------------------------------------------
RIV=[(91.5,34.2),(94,33.8),(97,32.8),(98.6,31),(99,28.5),(99.9,26.9),(100.3,27.4),(100.9,26.3),(102,26.1),(103,27),(103.8,28.3),(104.6,28.8),(105.5,28.9),(106.55,29.6),(107.7,30),(108.4,30.8),(109.5,31.),(110.4,31.),(111.,30.82),(111.4,30.5),(112.2,30.3),(112.9,29.7),(113.1,29.45),(114.3,30.6),(115.1,30.2),(116,29.75),(117,30.5),(118.4,31.4),(118.75,32.1),(119.5,32.2),(120.9,32.),(121.8,31.4),(122.6,31.3)]
def ll(o,l): return 120+(o-91.5)*49,190+(34.6-l)*66
def smooth(P,n=8):
    P=np.array(P); i=np.arange(len(P)); u=np.linspace(0,len(P)-1,(len(P)-1)*n+1); return np.stack([PchipInterpolator(i,P[:,k])(u) for k in(0,1)],1)
def house(x,X,Y,w,h,a=1.,col='#c9b28a',roof='#8a4a35'):
    x.rect(X,Y-h,w,h,col,a); x.poly([(X-w*.12,Y-h),(X+w*1.12,Y-h),(X+w*.85,Y-h*1.38),(X+w*.15,Y-h*1.38)],roof,a)
    for i in range(2): x.rect(X+w*(.16+.42*i),Y-h*.72,w*.24,h*.30,'#ffcf7a',a*.9)
def leveesec(x,t,lvl,over,somb):
    """city, levee, river, levee, farms. lvl: river surface y, over: water depth in the streets (px)"""
    YS=700; paint(x,sky('dusk',YS)); 
    if somb>0: paint(x,sky('somb'),a=somb)
    bed=[(0,YS),(520,YS),(640,500),(720,500),(840,800),(1240,830),(1370,500),(1450,500),(1570,YS),(W,YS)]
    x.poly([(700,lvl),(1390,lvl),(1390,860),(700,860)],'#3d8fe0'); waves(x,722,1368,lvl,t); x.poly(bed+[(W,H),(0,H)],mixc(hx('#8f6748'),hx('#4b4038'),somb)); x.poly(bed,None,stroke='#e2c79a',w=4,close=False)
    r=np.random.default_rng(3)
    for i in range(150): X=r.random()*W; Y=850+r.random()*220; x.line(X,Y,X+20+40*r.random(),Y,'ink',1.6,.2)
    for i,(X,w,h) in enumerate(((60,86,104),(178,70,150),(280,96,96),(404,64,128),(1610,84,92),(1730,74,130),(1830,80,86))): house(x,X,YS,w,h)
    if over>0:
        Y=YS-over; c=x.c
        for X0,X1,xl in ((0,mix(520,640,over/200),0),(mix(1570,1450,over/200),W,1)): x.poly([(X0,Y),(X1,Y),(520 if not xl else W,YS),(0 if not xl else 1570,YS)] if not xl else [(X0,Y),(W,Y),(W,YS),(1570,YS)],'#3d8fe0',.82); waves(x,X0,X1,Y,t,a=.8)
def floods(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.35:
        paint(x,sky('flat')); grid(x); k=ss((t-.2)/3.0); up=sg(t,b[0]+(q[0][1]-b[0])*.62,1.6); P=smooth(RIV); P=[ll(*p) for p in P]; n=max(2,int(len(P)*k))
        sea=[ll(*p) for p in((119.6,34.8),(120.4,34.2),(121.,32.9),(121.9,32.),(121.9,31.2),(121.,30.5),(122.,29.9),(121.7,28.8),(120.7,27.6),(119.7,25.9),(119.2,25))]; x.poly(sea+[(W,sea[-1][1]),(W,sea[0][1])],'water',.16); x.poly(sea,None,stroke='water',w=3,sa=.5,close=False)
        x.poly(P[:n],None,stroke='water',w=mix(9,24,up),sa=.35,close=False); x.poly(P[:n],None,stroke='#5fb0ff',w=mix(7,17,up),close=False)
        r=np.random.default_rng(6)
        for i in range(150):
            X=180+r.random()*1330; Y0=r.random(); Y=170+((Y0+t*.9)%1)*620; x.line(X,Y,X-7,Y+30,'#9fd0ff',2.5,.55*up)
        for (o,l,s,tx,ty,al),d in zip(((111.,30.82,'Three Gorges',-10,-52,'c'),(114.3,30.6,'Wuhan',18,-30,'l'),(121.6,31.4,'Shanghai',-14,64,'r')),(1.2,1.7,2.4)):
            X,Y=ll(o,l); g=sg(t,b[0]+d,.4); x.circ(X,Y,13,'cut' if s[0]=='T' else 'txt',g); x.text(s,X+tx,Y+ty,44 if s[0]=='T' else 36,'txt',g,al,'b',sh=1)
        x.text('YANGTZE',566,470,64,'#9fd0ff',sg(t,b[0]+.5),'l','an',sh=1)
    a=sg(t,b[1]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            sm=sg(t,b[2]-.3,.8); lv=mix(668,560,ss((t-b[1]-1.4)/3.6)); ov=0
            if t>b[2]-.2: ov=95*ss((t-b[2]+.2)/2.)+55*sg(t,b[3],2.)-120*sg(t,b[3]+(q[3][1]-b[3])+.2,.7)+100*sg(t,b[4]+.3,1.6); lv=mix(560,492,ss((t-b[2]+.3)/1.2))
            leveesec(x,t,lv,ov,sm*.85)
            if t<b[2]+.1:
                for X in (560,1530): human(x,X-(80 if X<900 else -80)+0,700,46)
                k=1-sg(t,b[2]-.4,.3); x.text('River',1045,lv+66,50,'txt',k*sg(t,b[1]+1.4),'c','b',sh=1); x.lab(1410,560,1330,330,'Levee',sg(t,b[1]+.9),size=44,a=k); g=sg(t,b[1]+4.,.8)*k; x.line(440,700,mix(440,1640,g),700,'cut',4,g,dash=[16,10]); x.text('Street level',1045,752,40,'cut',g,'c','b',sh=1)
            else:
                for i in range(2): X=(150,1660)[i]+24*math.sin(t*.7+i*2); Y=700-ov+3*math.sin(t*2); g=cl((ov-60)/40); x.poly([(X-62,Y-14),(X+62,Y-14),(X+42,Y+8),(X-42,Y+8)],'#6b4a33',g); human(x,X-14,Y-6,52,a=g,helmet=False); human(x,X+18,Y-6,46,a=g,helmet=False)
                for i,(yr,s1,s2) in enumerate((('1931','One of the deadliest disasters on record',None),('1954','More than 33,000 people died','Water stood in Wuhan for three months'),('1998','More than 1,500 people were killed',None))):
                    st,en=b[2+i],b[3+i]; k=win(t,st-.05,en-.05,.35)
                    if k>0: big(x,yr,120,330,190,a=k); x.text(s1,520,262 if s2 else 292,50,'txt',k*sg(t,st+(1.6 if i!=1 else (en-st)*.6)),'l','b',sh=1); x.text(s2 or '',522,326,40,'#cdd6d8',k*sg(t,st+1.6),'l','sb',sh=1)
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); X0,Y0,w,h=130,790,900,540; u=t-b[5]; L=q[5][1]-b[5]; F=lambda s:.20+.74*math.exp(-((s-.46)/.13)**2); lim=.52
            x.line(X0,Y0,X0+w,Y0,'txt',3); x.line(X0,Y0,X0,Y0-h,'txt',3); x.text('River flow',X0+14,Y0-h+4,34,'mut',1,'l','sb'); x.text('Time',X0+w,Y0+44,34,'mut',1,'r','sb')
            k=ss((u-.4)/2.0); n=100; pts=[(X0+w*i/n,Y0-h*F(i/n)) for i in range(int(n*k)+1)]; x.line(X0,Y0-h*lim,X0+w,Y0-h*lim,'cut',4,sg(u,1.2,.5),dash=[16,10]); x.text('Levees overflow',X0+w-8,Y0-h*lim-18,36,'cut',sg(u,1.4,.5),'r','b',sh=1)
            if len(pts)>1: x.poly([(X0,Y0)]+pts+[(pts[-1][0],Y0)],'water',.30); x.poly(pts,None,stroke='#9fd0ff',w=6,close=False)
            g=ss((u-L*.50)/1.3); top=[(X0+w*i/n,Y0-h*F(i/n)) for i in range(n+1) if F(i/n)>.46]
            if g>0: x.poly(top+[(top[-1][0],Y0-h*.46),(top[0][0],Y0-h*.46)],'steel',.85*g); x.text('caught',X0+w*.46,Y0-h*.66,38,'ink',g,'c','b')
            r=ss((u-L*.76)/1.8); 
            if r>0: tail=[(X0+w*i/n,Y0-h*(min(F(i/n),.455) if i<46 else mix(.455,.20,sg(i/n,.86,.12)))) for i in range(24,n+1)]; m=int(len(tail)*r); x.poly(tail[:max(2,m)],None,stroke='good',w=9,close=False); x.text('let go slowly',X0+w*.765,Y0-h*.345,36,'good',sg(r,.5,.4),'c','b',sh=1)
            S=2.35; Xd,Yd=1500,790; V=sec(Xd,Yd,S); lake=mix(118,172,g*(1-.35*r)); rockbed(x,Yd,400,1130,560); x.poly([(1130,V([(0,lake)])[0][1]),(Xd,V([(0,lake)])[0][1]),(Xd,Yd),(1130,Yd)],'#3d8fe0'); waves(x,1130,Xd,V([(0,lake)])[0][1],t); x.rect(1130,V([(0,lake)])[0][1],Xd-1130,max(0,V([(0,118)])[0][1]-V([(0,lake)])[0][1]),'steel',.55*(g>0)); x.rect(Xd,V([(0,40)])[0][1],1690-Xd,Yd-V([(0,40)])[0][1],'#3d8fe0'); cpoly(x,V(PROF)); x.text('Lake',1220,Yd-120,40,'txt',1,'l','b',sh=1); x.text('Dam, cut open',1505,Yd-181*S-24,36,'txt',1,'c','sb',sh=1)
        grp(x,a,f)

# 3 ---------------------------------------------------------------
def idea(x,t,q,D):
    b=[c[0] for c in q]; paint(x,sky('flat')); grid(x); v=sg(t,b[4]-.3,.6)
    if v<1:
        cam=Cam((60,-60,40),32-t*.35,20,3350,1700,1200,470); k=eo((t-.5)/2.4); a=(1-v)*mix(1,.45,sg(t,b[2]+2.,.8)); off=sg(t,b[2]+(q[2][1]-b[2])*.55,.7)
        for y0,y1 in((0,1500),(-76,-900)): p3(x,cam,[(-1100,y0,66),(1100,y0,66),(1100,y1,66),(-1100,y1,66)],'water',.16*a)
        for i in range(5): X=-1100+i*550; l3(x,cam,(X,0,66),(X,1500,66),'glass',1.4,.25*a); l3(x,cam,(X,-76,66),(X,-900,66),'glass',1.4,.25*a)
        grp(x,a*mix(1,.35,off),lambda:dam(x,cam,top=mix(5,185,k),style='blue'))
        g=win(t,b[2]-.1,b[3]+.1,.4)
        for i in range(54): X=640+(i%27)*39; human(x,X,(700,806)[i//27],78,'txt',g*sg(t,b[2]+.1+i*.03,.3)*(1-.6*off))
        x.text('54 engineers trained in the U.S.',640,592,44,'txt',g*sg(t,b[2]+.8)*(1-off),'l','b',sh=1)
        g=win(t,b[1]+1.2,b[2]+.1,.4)*(1-v); u=(t-b[1]-1.4)/3.6
        if g>0:
            panel(x,1130,560,530,290,.9,g); V=sec(1400,824,1.02); Pp=V(PROF); Pp=Pp+Pp[:1]; n=cl(u)*(len(Pp)-1)
            for i in range(int(n)+1):
                if i<len(Pp)-1: k0=min(1,n-i); x.line(*Pp[i],mix(Pp[i][0],Pp[i+1][0],k0),mix(Pp[i][1],Pp[i+1][1],k0),'glass',4,g)
            x.line(1160,824,1630,824,'mut',2.5,g); k0=cl(u*1.6-.5); x.line(1160,V([(0,175)])[0][1],mix(1160,1398,k0),V([(0,175)])[0][1],'#9fd0ff',3,g*(k0>0),dash=[12,8]); x.text('A first plan, on paper',1156,606,30,'mut',g,'l','m')
        kk=sg(t,b[2]+(q[2][1]-b[2])*.62,.5)*(1-sg(t,b[3]+.1,.4)); x.text('STOPPED',1160,560,150,'cut',kk*(1-v),'c','an',sh=1)
        for i,(s,f) in enumerate((('Mud',.52),('Cost',.66),('People in the valley',.80))): g=sg(t,b[3]+(q[3][1]-b[3])*f,.4)*(1-v); X=(760,940,1130)[i]; x.text(s,X,300,54,'steel',g,'l','b',sh=1)
    for i,(a,s,s2,d) in enumerate((('1919','Sun Yat-sen','Writes about a dam here',b[0]+2.6),('1944','John Savage','U.S. Bureau of Reclamation',b[1]+1.8),('1992','The vote','National People\'s Congress',b[4]+.5))):
        a0=sg(t,d,.45)*(1-.5*sg(t,(b[1],b[2],1e9)[i],.6)); Y=300+i*185; x.rect(120,Y-34,8,118*sg(t,d,.45),'cut',a0); x.text(a,150,Y-8,30,'steel',a0,'l','b'); x.text(s,150,Y+46,54,'txt',a0,'l','b'); x.text(s2,150,Y+84,28,'mut',a0,'l','m')
    if v>0:
        L=q[4][1]-b[4]; N=[(1767,'in favor','good',.34),(177,'against','cut',.62),(664,'abstained','steel',.78),(25,'did not vote','mut',.90)]; cols=62; S=12.2; X0,Y0=900,212; i=0; hl=sg(t,b[5]+.6,.5)
        for n,s,col,f in N:
            m=int(n*eo((t-b[4]-L*f)/1.1)); al=1 if col!='good' else 1-.72*hl
            x.col(col,al*v); c=x.c
            x.col('mut',.16*v)
            for j in range(m,n): r,k=divmod(i+j,cols); c.new_sub_path(); c.arc(X0+k*S,Y0+r*S,4.5,0,6.3)
            c.fill(); x.col(col,al*v)
            for j in range(m): r,k=divmod(i+j,cols); c.new_sub_path(); c.arc(X0+k*S,Y0+r*S,4.5,0,6.3)
            c.fill(); i+=n
        for j,(n,s,col,f) in enumerate(N[:3]): g=sg(t,b[4]+L*f,.4)*v; w=big(x,f'{n:,}',560,330+j*170,96,col,g*(1 if j else 1-.5*hl)); x.text(s,562,372+j*170,34,'txt',g*(1 if j else 1-.5*hl),'l','sb')
        x.text('Each dot is one delegate',900,772,30,'mut',v*sg(t,b[4]+1.),'l','m'); x.text('About a third did not say yes',900,838,50,'txt',hl*v,'l','b',sh=1)

# 4 ---------------------------------------------------------------
def planmap(x,t,q,b):
    """from above: north is up, the river runs left to right"""
    c=x.c; A=1010; k2=ss((t-b[3]-.4)/1.6); dig=ss((t-b[2]-1.4)/(q[2][1]-b[2]-.9)); L3=q[3][1]-b[3]; blk=ss((t-b[3]-L3*.30)/1.3); dry=ss((t-b[3]-L3*.50)/1.2); d1=ss((t-b[3]-L3*.62)/2.4); blk2=ss((t-b[4]-.4)/1.3); dry2=ss((t-b[4]-1.2)/1.0); d2=ss((t-b[4]-1.6)/1.6); thru=ss((t-b[4]-.2)/1.0)
    x.rect(0,0,W,H,'#8a7350')
    for i in range(9):
        off=26+i*34; 
        for s,Y in((-1,258),(1,790)): c.move_to(0,Y+s*off+14*math.sin(i)); c.curve_to(500,Y+s*(off*1.25)-20,1300,Y+s*(off*.75)+22,W,Y+s*off*1.1); x.col('ink',.16); c.set_line_width(2.5); c.stroke()
    def band(y0,y1,col,a=1.,x0=-20,x1=W+20,amp=1.):
        g=lambda X,s:s+amp*(18*math.sin(X*.0042+.6)+8*math.sin(X*.011)); P=[(X,g(X,y0)) for X in np.arange(x0,x1+1,30)]; Q=[(X,g(X,y1)) for X in np.arange(x0,x1+1,30)][::-1]; x.poly(P+Q,col,a); return g
    rv='#2f78bf'; band(270,610,rv); g=lambda X:18*math.sin(X*.0042+.6)+8*math.sin(X*.011)
    # new channel along the south bank
    en=lambda X:ss((470-X)/330) if X<900 else ss((X-1540)/330)
    chan=lambda y0,y1,x0,x1:[(X,y0+g(X)-118*en(X)) for X in np.arange(x0,x1+1,20)]+[(X,y1+g(X)-222*en(X)) for X in np.arange(x0,x1+1,20)][::-1]
    if dig>0: x.poly(chan(690,805,250,mix(250,1760,dig)),'#6b5238'); x.poly(chan(690,805,250,mix(250,1760,dig)),None,stroke='#e2c79a',w=3,sa=.7)
    if k2>0: x.poly(chan(691,804,140,mix(140,1870,k2)),rv)
    # water dashes
    r=np.random.default_rng(2)
    for i in range(110):
        s=r.random(); X=((r.random()*2300+t*(240 if s<.75 else 330)))%2300-200; ch=s>=.72; y=mix(285,595,s/.72) if not ch else mix(706,790,(s-.72)/.28); a=.55
        if not ch and blk>.5 and 600<X<1420: continue
        if not ch and blk>.5 and thru<=0: a=.0 if X>1420 or X<600 else .5
        if not ch and thru>0 and 560<X<1460 : a=.55 if 380<y<500 else 0
        if ch and (k2<=0 or X>180+1660*k2 or not 480<X<1530): a=0
        if ch and blk2>.5: a=0
        x.line(X,y+g(X),X+46,y+g(X+46),'#cfe8ff',3,a)
    # drained pits
    pit=[(X,268) for X in range(700,1331,30)]+[(X,612) for X in range(700,1331,30)][::-1]
    if dry>0: x.poly([(X,Y+g(X)) for X,Y in pit],'#6b5238',dry*(1-.85*thru)); 
    # barriers
    bar=lambda X0,Y0,X1,Y1,k,w=20: x.line(X0,Y0+g(X0),mix(X0,X1,k),mix(Y0+g(X0),Y1+g(X1),k),'steel',w)
    kl=ss((t-b[2]-.5)/1.4)
    if kl>0: bar(470,650,1560,650,kl,24)
    if blk>0 and thru<1: [ (bar(X,262,X,262+190*blk,1,22),bar(X,640,X,640-192*blk,1,22)) for X in(690,1340)]
    # dam
    if d1>0: y0=236; x.poly([(A-13,y0+g(A)),(A+13,y0+g(A)),(A+13,mix(y0,650,d1)+g(A)),(A-13,mix(y0,650,d1)+g(A))],'cut',1,stroke='txt',w=2.5)
    if blk2>0:
        for X in(700,1330): bar(X,672,X,824,blk2,22)
        x.poly([(X,688+g(X)) for X in range(706,1327,31)]+[(X,807+g(X)) for X in range(706,1327,31)][::-1],'#6b5238',dry2)
    if d2>0: x.poly([(A-13,650+g(A)),(A+13,650+g(A)),(A+13,mix(650,846,d2)+g(A)),(A-13,mix(650,846,d2)+g(A))],'cut',1,stroke='txt',w=2.5)
    if thru>0:
        for i in range(7): Y=392+i*17+g(A); f=(t*1.4+i*.31)%1; x.line(A-70+100*f,Y,A-20+100*f,Y,'txt',5,.9*thru*win(f,0,1,.25))
    # words
    n=1 if t<b[3]-.1 else 2 if t<b[4]-.1 else 3; st=b[1+n]; kk=sg(t,st-.1,.4); x.rect(72,146,10,120,'cut',kk); x.text(f'STEP {n}',104,246,104,'txt',kk,'l','an',sh=1)
    a=win(t,b[2],b[3]-.1,.35); x.lab(1180,652+g(1180),1240,560,'Temporary wall',sg(t,b[2]+.9),size=42,col='steel',a=a); x.text('New channel',760,768,46,'txt',a*sg(t,b[2]+2.4),'l','b',sh=1); x.text('Yangtze',140,455,48,'txt',a,'l','b',sh=1); x.arrow(330,440,440,436,'txt',8,a)
    a=win(t,b[3],b[4]-.1,.35); x.lab(1340,440+g(1340),1410,420,'Barriers',sg(t,b[3]+L3*.36),size=42,col='steel',a=a); x.text('dry',850,460,54,'txt',a*dry,'c','b',sh=1); x.lab(A,520,1075,560,'First half',sg(t,b[3]+L3*.75),size=42,a=a); x.text('The whole river goes here',640,766,44,'txt',a*sg(t,b[3]+1.),'l','b',sh=1)
    a=win(t,b[4],b[5]-.1,.35); x.lab(A,745+g(A),1074,768,'Second half',sg(t,b[4]+1.9),size=38,a=a)
    x.text('N',1628,222,40,'txt',1,'c','b',sh=1); x.arrow(1628,300,1628,236,'txt',6); x.text('Seen from above (schematic)',1690,868,28,'txt',.8,'r','m',sh=1)
def divert(x,t,q,D):
    b=[c[0] for c in q]
    if t<b[2]+.35:
        cam=Keys3([(0,0,100,80,24,20,2700,960,540),(b[1]-.2,0,60,70,30,16,1900,960,540),(b[1]+2.4,40,-20,40,42,9,1050,960,470),(b[2]+.4,40,-20,40,36,9,1000,960,470)])(t); cut=None if t<b[1]+.5 else mix(-1150,20,ss((t-b[1]-.5)/2.4)); scene3(x,cam,t,lake=TAIL,cut=cut,top=0.)
        g=win(t,b[0]+.5,b[1]+.6,.5)
        if g>0: grp(x,.5*g,lambda:dam(x,cam,top=185*eo((t-.5)/2),style='blue'))
        x.text('River first, dam second',120,250,60,'txt',win(t,b[0]+2.8,b[1]-.1,.4),'l','b',sh=1)
        g=win(t,b[1]+1.3,b[2]+.1,.4); x.text('Sandouping',120,250,72,'txt',g,'l','b',sh=1); x.text('Hubei province, China',122,300,38,'#dfe6e8',g,'l','sb',sh=1)
        if cut is not None and cut>-300:
            a=win(t,b[1]+1.6,b[2]+.1,.4); p=cam.p1(cut,60,-60); x.text('Solid rock',p[0],p[1],64,'txt',a*sg(t,b[1]+3.),'c','b',sh=1); p=cam.p1(cut,-60,66); p=cam.p1(cut,-40,46); x.text('River',p[0],p[1]+10,44,'txt',a,'c','b',sh=1)
    a=sg(t,b[2]-.1,.4)*(t<b[5]+.35)
    if a>0: grp(x,a,lambda:planmap(x,t,q,b))
    a=sg(t,b[5]-.1,.4)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); L=q[5][1]-b[5]; u=t-b[5]; S=3.0; Xd,Yd=560,770; V=sec(Xd,Yd,S); rockbed(x,Yd,500,72,860); lv=V([(0,82)])[0][1]; tl=V([(0,70)])[0][1]; h=V([(0,170)])[0][1]
            x.rect(72,lv,Xd-72,Yd-lv,'#3d8fe0'); x.rect(Xd,tl,932-Xd,Yd-tl,'#3d8fe0'); waves(x,72,Xd,lv,t); waves(x,Xd+230,932,tl,t); P=clipz(PROF,170); cpoly(x,V(P)); o=sg(t,b[5]+L*.42,.6); y0,y1=V([(0,66)])[0][1],V([(0,54)])[0][1]; Xe=V([(-80,60)])[0][0]+8
            if o>0:
                x.rect(Xd-2,y0,(Xe-Xd)*o+20,y1-y0,'#3d8fe0'); x.line(Xd,y0,Xd+(Xe-Xd)*o,y0,'txt',3); x.line(Xd,y1,Xd+(Xe-Xd)*o,y1,'txt',3)
                for i in range(6): X=Xd-150+((t*230+i*90)%560); x.arrow(X,(y0+y1)/2,X+52,(y0+y1)/2,'txt',7,o*win((X-Xd+150)/560,0,1,.15))
            x.text('Cut from the side',90,300,36,'mut',1,'l','sb',sh=1); X0=1010; w=640/22; Yb=770; HT=430; x.rect(X0,Yb-HT,650,HT,C_('#4d5d64','#ece6d6',.62)); x.rect(X0,Yb-90,650,90,'#2f6f9f',.35)
            for i in range(23): x.line(X0+5+i*w,Yb-HT,X0+5+i*w,Yb,'ink',2,.25)
            n=int(22*eo((u-L*.70)/1.2)); Y0=Yb-150
            for i in range(n):
                X=X0+5+i*w+w*.24; x.rect(X,Y0,w*.55,40,'#14222a'); x.poly([(X,Y0+16),(X+w*.55,Y0+16),(X+w*.68,Yb),(X-w*.13,Yb)],'#dcedf2',.85); 
                for j in range(3): yy=Y0+20+((t*150+j*44+i*17)%130); x.line(X+3+j*4,yy,X+3+j*4,min(Yb,yy+22),'#6fb4e6',2.5,.8)
            big(x,str(n),X0,270,150,'steel',sg(u,L*.70,.3)); x.text('openings near the bottom',X0+178,262,40,'txt',sg(u,L*.74),'l','b'); x.text('Seen from the front',X0,820,30,'mut',1,'l','m')
        grp(x,a,f)

# 5 ---------------------------------------------------------------
def truck(x,X,Y,s,flip=False,tip=0.,load=True,a=1.):
    """dump truck, about 30 ft long; X center, Y wheels"""
    d=-1 if flip else 1; c=x.c; c.save(); c.translate(X,Y); c.scale(d*s,s)
    x.rect(-4.6,-1.7,9.2,.55,'#3a4a52',a); x.rect(2.4,-3.6,2.1,2.1,'steel',a,r=.3); x.rect(3.3,-3.2,1.,.9,'#23343d',a)
    c.save(); c.translate(-4.4,-1.7); c.rotate(tip*.9); x.poly([(0,0),(6.5,0),(7.1,-2.2),(-.7,-2.0)],'#c98a2e',a)
    if load: x.poly([(-.2,-2.),(6.6,-2.1),(4.6,-3.2),(1.6,-3.3)],'#8b7a68',a)
    c.restore()
    for w in(-3.4,-1.8,3.): x.circ(w,-.75,.85,'#141d23',a); x.circ(w,-.75,.35,'mut',a)
    c.restore()
def rocks(x,pts,seed,n,a=1.,size=(5,15),frame=None):
    """rubble inside a polygon; with a fixed frame the stones stay put while the polygon grows"""
    c=x.c; x.poly(pts,'#6f6154',a); c.save(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.clip(); r=np.random.default_rng(seed); xs=[p[0] for p in pts]; ys=[p[1] for p in pts]; X0,X1,Y0,Y1=frame or (min(xs),max(xs),min(ys),max(ys)); bx0,bx1,by0,by1=min(xs)-20,max(xs)+20,min(ys)-20,max(ys)+20
    for i in range(n):
        X,Y=X0+r.random()*(X1-X0),Y0+r.random()*(Y1-Y0); s=mix(size[0],size[1],r.random()); q=[(X+s*(.7+.4*r.random())*math.cos(j*1.05+r.random()*.4),Y+s*(.6+.4*r.random())*math.sin(j*1.05)) for j in range(6)]; k=r.random()
        if bx0<X<bx1 and by0<Y<by1: x.poly(q,mixc(hx('#5c5047'),hx('#b3a18b'),k),a)
    c.restore()
def closing(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[4]+.35:
        paint(x,sky('dusk',330)); S=6.6; YW=322; bed=lambda X:YW+60*S*(1-.55*((X-860)/1000)**2)+10*math.sin(X*.013)+6*math.sin(X*.05)
        L2=q[2][1]-b[2]; g=0; 
        for st,d,v in((b[0]+.1,3.,.10),(b[2]+.6,L2-.2,.72),(b[3]-.4,3.3,1.)): g=mix(g,v,ss((t-st)/d))
        half=mix(700,0,g); cx=900; x.rect(0,YW,W,H,'#2f78bf'); r=np.random.default_rng(4); spd=1+2.4*g
        for i in range(120):
            f=(r.random()+t*.20*spd)%1; X=cx+(r.random()-.5)*2*max(half+150,10)*(1.25-.5*f); Y=YW+18+f*(bed(X)-YW-20); x.line(X,Y,X+(X-cx)*.02,Y+24+22*f,'#cfe8ff',2+2*f,.50*win(f,0,1,.2)*(half>20))
        P=[(X,bed(X)) for X in range(0,W+1,24)]; x.poly(P+[(W,H),(0,H)],'#735746'); x.poly([(X,Y+46) for X,Y in P]+[(W,H),(0,H)],'#5b483f'); x.poly(P,None,stroke='#e2c79a',w=4,close=False)
        crest=YW-34
        for d in(-1,1):
            e=cx+d*half; sl=1.25; far=0 if d<0 else W; foot=[]; X=e
            while (X-cx)*d>-900 and crest+(e-X)*d/sl*1.<bed(X): X-=d*2
            m=[(far,crest),(e,crest)]+([(X,bed(X))] if half>20 else [(cx,crest),(cx,bed(cx))])+[(u,bed(u)+4) for u in (range(int(X if half>20 else cx),-1,-24) if d<0 else range(int(X if half>20 else cx),W+1,24))]+[(far,bed(far))]
            c.save(); 
            if half<=560: c.rectangle(0 if d<0 else cx,0,cx if d<0 else W-cx,H); c.clip()
            rocks(x,m,11+d,1700,frame=(0,W,crest,760)); c.restore(); x.line(far,crest,e,crest,'#e2c79a',5)
            for k in range(3):
                TX=e+d*(46+k*170)+d*(0 if k else 5*math.sin(t*1.7+d)); tp=max(0,math.sin(t*2.1+d))**2 if k==0 else 0
                if half<30 and k==0: continue
                truck(x,TX,crest-2,8.2,flip=d<0,tip=-tp,load=tp<.4 or k>0)
            if half>30:
                for k in range(16):
                    f=((t*.9+k*.137)%1); X=e+d*-1*0+d*(-1)*0+(-d)*(6+f*70+r.random()*30); Y=crest+6+f*f*330; s0=5+7*r.random()
                    if Y<bed(X)-4: x.circ(X,Y,s0,'#a08e79',.95)
        a=win(t,b[0]+1.,b[1]+.2,.4); k=eo((t-b[0]-1.6)/1.4); x.dim(cx,YW,cx,bed(cx),'≈ 200 ft deep',k,size=64,off=30,a=a); x.text('Fall 1997',120,214,64,'txt',a*sg(t,b[0]+.6),'l','b',sh=1)
        a=win(t,b[1],b[2]-.1,.35); big(x,'2 million+ gallons',cx,610,112,a=a*sg(t,b[1]+.5),al='c'); x.text('every second',cx,672,48,'txt',a*sg(t,b[1]+.9),'c','b',sh=1)
        a=win(t,b[2]+.3,b[3]-.1,.35); k=eo((t-b[2]-L2*.55)/1.6); big(x,f'{int(250000*k):,}',120,218,106,'steel',a*sg(t,b[2]+L2*.5)); x.text('cubic yards of rock in one day',480,212,44,'txt',a*sg(t,b[2]+L2*.62),'l','b',sh=1)
        a=win(t,b[3],b[4]+.2,.35); big(x,'November 8, 1997',120,216,86,a=a); x.text('3:30 p.m.',780,212,56,'steel',a*sg(t,b[3]+1.6),'l','b',sh=1)
        human(x,cx+half+131,crest-2,1.78*8.2*1.6)
    a=sg(t,b[4]-.1,.4)
    if a>0:
        def f():
            u=t-b[4]; L4=q[4][1]-b[4]; z=ss((t-b[5]+.5)/1.6); z2=ss((t-b[6]+.4)/1.6); paint(x,sky('dusk',330)); pump=ss((t-b[5]-1.8)/(q[5][1]-b[5]-1.4))
            # camera: one barrier -> two barriers -> the dry bottom
            S=mix(mix(6.2,2.35,z),18,z2); fx=mix(mix(0,250,z),134,z2); fy=mix(mix(26,14,z),60,z2); X=lambda m:mix(820,900,z)+(m-fx)*S; Y=lambda m:mix(mix(520,470,z),560,z2)+(m-fy)*S
            hd,wt,b0=74.,70.,0.; top_=2; bedY=70
            x.rect(0,Y(8),W,H,'#2f78bf')
            lv=mix(14,bedY,pump); 
            x1,x2=X(0),X(500)
            # inner basin: air above the falling water
            if z>0 or True:
                g=C.LinearGradient(0,Y(8),0,Y(bedY)); g.add_color_stop_rgb(0,*hx('#c08d5c')); g.add_color_stop_rgb(1,*hx('#6b5238')); c.rectangle(x1,Y(8),x2-x1,(Y(bedY)-Y(8))); c.set_source(g); c.fill(); x.rect(x1,Y(lv),x2-x1,max(0,Y(bedY)-Y(lv)),'#2f78bf')
            x.rect(0,Y(bedY),W,H+2000,'#735746'); x.rect(0,Y(bedY+14),W,H+2000,'#5b483f'); x.rect(0,Y(bedY+44),W,H+2000,'#443a38'); x.line(0,Y(bedY),W,Y(bedY),'#e2c79a',4)
            r=np.random.default_rng(3)
            for i in range(90): xx=r.random()*W; yy=Y(bedY)+12+r.random()*500; x.line(xx,yy,xx+30,yy-9,'ink',1.6,.22)
            for m,s in((0,1),(500,-1)):
                P=[(X(m-12),Y(0)),(X(m+12),Y(0)),(X(m+92),Y(bedY)),(X(m-92),Y(bedY))]; rocks(x,P,5+m,int(mix(500,260,z)),size=(4*S/3.2,11*S/3.2)); x.poly(P,None,stroke='#e2c79a',w=3)
                sl=ss((u-L4*.34)/1.5) if m==0 else 1; fl=ss((u-L4*.62)/1.5) if m==0 else 1
                x.rect(X(m)-1.6*S,Y(0),3.2*S,(Y(bedY+7)-Y(0))*sl,'ink')
                if fl>0: h=(Y(bedY+7)-Y(0))*fl; x.conc(X(m)-1.6*S,Y(bedY+7)-h,3.2*S,h,gap=8)
            waves(x,0,X(-12)-(Y(8)-Y(0))*1.14,Y(8),t); waves(x,X(512)+(Y(8)-Y(0))*1.14,W,Y(8),t) if X(512)<W else None; 
            if pump<.97: waves(x,X(12)+(Y(lv)-Y(0))*1.14,X(488)-(Y(lv)-Y(0))*1.14,Y(lv),t)
            # leaks
            lk=win(t,b[4]+.5,b[4]+L4*.70,.5)
            if lk>0:
                for i in range(7):
                    yy=26+i*6.4; f=(t*.33+i*.21)%1; xa,xb=X(-14-yy*1.14),X(14+yy*1.14); xx=mix(xa-40,xb+40,f); x.arrow(xx-52,Y(yy+4*math.sin(f*9)),xx,Y(yy+4*math.sin(f*9)),'#9fd0ff',7,lk*win(f,0,1,.15))
                x.text('Leaks',X(74),Y(20),54,'#9fd0ff',lk*sg(t,b[4]+.9),'l','b',sh=1)
            k=win(t,b[4]+L4*.36,b[5]-.3,.4); x.lab(X(0),Y(44),X(60),Y(6),'Slot, filled with concrete',sg(t,b[4]+L4*.60),size=48,a=k); x.text('River',X(-128),Y(40),48,'txt',1-z,'l','b',sh=1)
            k=win(t,b[5]+.6,b[6]-.4,.4); x.text('Upstream',X(0),Y(0)-56,40,'txt',k,'c','b',sh=1); x.text('Downstream',X(500),Y(0)-56,40,'txt',k*sg(t,b[5]+1.4),'c','b',sh=1)
            if k>0:
                px=X(395); x.poly([(px,Y(lv)-6 if pump<.95 else Y(bedY-4)),(px,Y(-6)),(X(530),Y(-6)),(X(560),Y(4))],None,stroke='#c9d3d6',w=9,sa=k,close=False); x.rect(px-16,Y(lv)-20 if pump<.95 else Y(bedY-4)-20,32,34,'steel',k)
                for i in range(5): f=(t*1.3+i*.2)%1; x.circ(X(560)+f*16,Y(4)+f*f*36,6,'#cfe8ff',k*(1-f*.6)*(pump>0))
                x.text('Pumped out',X(250),Y(34),52,'txt',k*sg(t,b[5]+2.4),'c','b',sh=1)
            if z2>0:
                for i,m in enumerate((104,107,113,121,139,142,171)): human(x,X(m)+(6*math.sin(t*1.3+i)),Y(bedY),1.78*S,a=z2)
                truck(x,X(155)-20*(t-b[6]),Y(bedY),S,flip=True,a=z2); truck(x,X(128)-0,Y(bedY),S,a=z2,load=False); x.text('The bottom of the Yangtze',120,270,76,'txt',sg(t,b[6]+.5),'l','b',sh=1)
            note(x,'Schematic: distances shortened',1-z2)
        grp(x,a,f)

# 6 ---------------------------------------------------------------
def weight(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.3:
        cam=Keys3([(0,0,-60,100,-20,12,1500,960,540),(b[0]+.8,0,-60,100,10,11,1300,960,540),(b[1]-.2,-60,-56,95,74,4,560,900,500),(b[1]+.4,-60,-56,95,84,2,540,900,500)])(t); cut=None if t<b[0]+.5 else mix(-1150,-60,ss((t-b[0]-.5)/1.7)); scene3(x,cam,t,cut=cut)
    a=sg(t,b[1]-.1,.4)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); S=3.25; Xd,Yd=700,742; V=sec(Xd,Yd,S); lv=V([(0,175)])[0][1]; rockbed(x,Yd,700,0,W)
            thin=win(t,b[1]+.5,b[1]+(q[1][1]-b[1])*.42,.4); sl=ss((t-b[1]-1.3)/1.5)
            x.rect(0,lv,Xd,Yd-lv,'#3d8fe0'); waves(x,0,Xd,lv,t); P=V(PROF); k=1-thin
            up=ss((t-b[5]-1.4)/1.6)*(1-ss((t-b[6]-2.2)/1.4)); lift=-7*up*(1+.25*math.sin(t*6)); P=[(X,Y+lift) for X,Y in P]
            if k>0: cpoly(x,P,k)
            if thin>0:
                dx=70*sl**2; an=.16*sl**2; c.save(); c.translate(Xd+dx,Yd); c.rotate(an); c.translate(-Xd,-Yd); T=[(Xd,Yd),(Xd,Yd-181*S),(Xd+18*S,Yd-181*S),(Xd+18*S,Yd)]; cpoly(x,T,thin); c.restore(); x.text('A straight wall',1000,300,56,'cut',thin,'l','b',sh=1); x.text('slides and tips',1000,362,44,'txt',thin*sg(t,b[1]+1.7),'l','sb',sh=1)
            # rough scale: a person on the crest
            if k>.5: human(x,Xd+9*S,Yd-181*S+lift,1.78*S*2.0,a=k)
            a1=sg(t,b[1]+(q[1][1]-b[1])*.62)*(1-sg(t,b[2]-.1,.4)); x.dim(Xd,Yd+44,Xd+115*S,Yd+44,'',a1); x.text('≈ 380 ft',Xd+57*S,Yd+104,54,'txt',a1,'c','b',sh=1); x.dim(Xd+130*S,Yd,Xd+130*S,Yd-181*S,'594 ft',a1,size=54,off=24)
            # pressure
            k2=sg(t,b[2],.5)*(1-.0*sg(t,b[3],.4)); n=12
            for i in range(n):
                z=(i+.6)/n*171; ln=z*1.62*sg(t,b[2]+.3+i*.09,.5); Y=lv+z*S; push=6*math.sin(t*4-i*.5)
                if ln>14: x.arrow(Xd-8-ln+push,Y,Xd-8+push*.4,Y,'#e3f1ff',9,k2*(1-.55*sg(t,b[5]-.1,.4)))
            a2=win(t,b[2]+3.6,b[3]-.1,.4); x.lab(Xd-6,Yd-8,1130,560,'240 psi',sg(t,b[2]+4.),size=110,a=0) ; 
            if a2>0: x.circ(Xd,Yd-6,13,'steel',a2); x.line(Xd,Yd-6,1140,470,'steel',3,a2); big(x,'≈ 240 psi',1150,480,120,'steel',a2); x.text('at the bottom of the lake',1154,538,40,'txt',a2,'l','sb',sh=1)
            a3=win(t,b[3]+.1,b[5]-.2,.4)
            if a3>0:
                u=(t-b[3]); g=sg(t,b[3]+3.4,.8); x.arrow(Xd-330,Yd-171*S/3,Xd-20,Yd-171*S/3,'txt',34,a3*g); kc=eo((t-b[3]-3.6)/1.6); big(x,f'{int(4500*kc):,} t',1130,330,104,'#9fd0ff',a3*g); x.text('the lake pushes',1134,384,42,'txt',a3*g,'l','sb',sh=1)
                g2=sg(t,b[4]+.4,.7); kd=eo((t-b[4]-.5)/1.6); x.arrow(Xd+38*S,Yd-118*S,Xd+38*S,Yd-22*S,'txt',34,a3*g2); big(x,f'{int(8000*kd):,} t',1130,556,140,'cut',a3*g2); x.text('the dam weighs',1134,614,42,'txt',a3*g2,'l','sb',sh=1)
                x.text('One-foot slice, our rough estimate',1134,686,32,'mut',a3*sg(t,b[3]+.4),'l','m',sh=1)
                g3=sg(t,b[4]+(q[4][1]-b[4])*.66,.5)
                for i in range(9): X=Xd+16+i*42; x.arrow(X+44+4*math.sin(t*5+i),Yd+20,X+4*math.sin(t*5+i),Yd+20,'good',9,a3*g3)
                x.text('Friction',Xd+190,Yd+78,48,'good',a3*g3,'c','b',sh=1)
            # uplift, grout, drains
            a4=sg(t,b[5]-.05,.4)
            if a4>0:
                X1=Xd+115*S; gr=ss((t-b[6]-.4)/1.8); dr=ss((t-b[6]-(q[6][1]-b[6])*.42)/1.6); rk=np.random.default_rng(12)
                for i in range(5):
                    y0=Yd+8+i*22; pts=[(Xd-190+i*26,Yd+2)]; 
                    for j in range(9): pts.append((Xd-120+j*62,y0+10*math.sin(j*1.9+i)))
                    x.poly(pts,None,stroke='#7fc1ff',w=5-.5*i,sa=.8*a4*sg(t,b[5]+.3+i*.12,.8)*(1 if i<4 else .8),close=False)
                for i in range(26):
                    f=(rk.random()+t*.16)%1; X=mix(Xd-150,X1+20,f); y0=Yd+10+(i%5)*22; stop=gr>.8 and X>Xd+26; x.circ(X,y0+8*math.sin(X*.03+i),5,'#cfe8ff',a4*(0 if stop else 1)*sg(t,b[5]+.8,.5))
                for i in range(8): X=Xd+24+i*46; h=mix(74,34,i/7)*up; x.arrow(X,Yd+4+lift*.3,X,Yd-10-h+lift,'txt',10,a4*up) if h>14 else None
                x.text('Water pushes up',1130,420,58,'#9fd0ff',a4*sg(t,b[5]+1.6)*(1-sg(t,b[6],.4)),'l','b',sh=1); x.text('and tries to lift the dam',1132,476,40,'txt',a4*sg(t,b[5]+2.)*(1-sg(t,b[6],.4)),'l','sb',sh=1)
                if gr>0: x.rect(Xd+8,Yd,20,118*gr,'#c9d3d6',a4); x.rect(Xd+8,Yd,20,118*gr,None,stroke='txt',lw=2,sa=a4); x.lab(Xd+20,Yd+60,1130,430,'Cement in the cracks',sg(t,b[6]+1.2),size=48,sub='A curtain that blocks the water',a=a4,col='#dfe6e8')
                if dr>0:
                    x.line(Xd+58,Yd-30,Xd+58,Yd-30+126*dr,'good',10,a4); x.rect(Xd+44,Yd-54,30,30,'inner',a4,stroke='good',lw=3); x.lab(Xd+62,Yd-40,1130,590,'Drains',sg(t,b[6]+(q[6][1]-b[6])*.52),size=48,sub='Catch what still gets through',a=a4,col='good')
                    for i in range(5): f=(t*.8+i*.2)%1; x.circ(Xd+58,Yd+90-f*130,5,'#cfe8ff',a4*dr)
            x.text('Lake',90,lv+80,52,'txt',1-.0,'l','b',sh=1); x.text('Rock',90,Yd+64,44,'txt',.9,'l','b',sh=1)
        grp(x,a,f)
    gauge(x,'whole' if t<b[1] else (-70,70),txt=None if t<b[1] else 'Cut here')
