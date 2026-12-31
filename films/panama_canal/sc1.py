from kit import *

# 1 ---------------------------------------------------------------
SHIPS=(('n',CP*1.52,None,{}),('f',CP*2.5,None,dict(d=-1)))
def intro(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]; c=x.c
    if t<b[2]+.3:
        dg=ss((t-b[1]-.2)/((q[1][1]-b[1])*.52)); sl=ss((t-fr(q,1,.68))/2.6) if t>b[1] else 0
        if t<b[1]+.3:
            cam=K3(t,(0,0,420,60,24,12,1150,960,520),(fr(q,0,.45),0,160,45,14,8,560,960,520),(b[1]+.4,0,60,34,8,7,390,960,500)); culebra(x,cam,t,274,BOT,.8,LV,ships=((0,300-t*17,dict(d=-1)),))
            k=sg(t,fr(q,0,.62),.6)
            if k>0:
                l3(x,cam,(-330*k,0,0),(330*k,0,0),'txt',4,k,[16,12]); p=cam.p1(-70,0,0); x.text('Sea level',p[0]-250,p[1]+48,40,'txt',k,'l','b',sh=1)
                A,B=cam.p1(-14,0,0),cam.p1(-14,0,LV); g=sg(t,fr(q,0,.70),.7); x.dim(A[0],A[1],B[0],B[1],'',g,size=10); x.text('85 ft',A[0]+26,mix(A[1],B[1],.18),84,'txt',sg(g,.4,.5),'l','an',sh=1)
        a=on(t,q,1)
        if a>0:
            def f():
                cam=K3(t,(b[1]-.2,0,150,70,16,10,760,960,500),(b[2]+.4,30,120,60,2,9,640,960,500)); culebra(x,cam,t,102*dg if dg>.02 else 0,mix(GR-4,BOT+20,dg),1. if dg>.3 else 0.,None,slip=sl*1.1,side=1,trains=2 if .8<dg and sl<=0 else 0)
                k=sg(t,fr(q,1,.70),.4); p=cam.p1(190,0,60); x.arrow(p[0]+40,p[1]-60,p[0]-190,p[1]+70,'cut',16,k)
            grp(x,a,f)
    a=on(t,q,2,3)
    if a>0:
        def f():
            s=Sec(560,850,5.2); sl=ss((t-fr(q,2,.30))/3.4); paint(x,sky('dusk')); xs,z=sect(x,s,150,BOT+6,1.,slip=sl*1.25,side=1,t=t)
            zz=lambda X:float(np.interp(X,xs,z))
            for i,(X,n,v) in enumerate(((-128,5,2),(-86,6,-3),(10,7,2.4))): Y=s.Y(zz(X)); rail(x,s.X(X-34),s.X(X+34),Y,3.2) if False else None
            f0=prof(np.array([0.]),150,BOT+6,1.)[0]
            x0=s.X(-40+ (t-b[2])*3); 
            for X,dr in((-26,1),(14,-1)):
                Y=s.Y(zz(X))-2; k=cl(sl*1.6-.2); c.save(); c.translate(s.X(X),Y); c.rotate(-.42*k*dr); shovel2(x,0,0,7.4,.5+.5*math.sin(t*1.6)) if dr>0 else cars2(x,170,0,7.4,2,t=t); c.restore()
            r=np.random.default_rng(8)
            for i in range(42):
                X=r.uniform(8,150); zt=zz(X); k=cl(sl*1.5-r.random()*.4); an=r.uniform(-.9,.9)*k; L=r.uniform(60,120); px,py=s.X(X),s.Y(zt)-2+r.uniform(0,22)*k; dx,dy=math.cos(an)*L/2,math.sin(an)*L/2
                x.line(px-dx,py-dy,px+dx,py+dy,'#dfe6e8',5,1); [x.line(px-dx+2*dx*v,py-dy+2*dy*v-7,px-dx+2*dx*v,py-dy+2*dy*v+8,'#5b3a26',6,1) for v in(.15,.5,.85)]
            k=sg(t,fr(q,2,.58),.4); big(x,f'{200*eo((t-fr(q,2,.58))/1.3):.0f} MILES',120,300,190,'cut',k); x.text('of track buried or wrecked in one year',126,364,46,'txt',k,'l','b',sh=1)
        page(x,a,f,None)
    a=on(t,q,3,4)
    if a>0:
        def f():
            cam=K3(t,(b[3]-.2,0,200,70,-16,10,760,960,440),(b[4]+.4,0,160,70,-6,9,640,960,440)); culebra(x,cam,t,72,59,.6,None,kind='somb'); x.rect(0,0,W,H,'#08111a',.30)
            k=sg(t,fr(q,3,.46),.5); n=100; m=ss((t-fr(q,3,.60))/2.2)
            for i in range(n):
                X=250+(i%25)*58; Y=520+(i//25)*92; human(x,X,Y,74,'txt' if (i*37%n)/n>m else '#3d4a50',k,False)
            big(x,'≈ 20,000 PEOPLE',W/2,280,150,'txt',k,'c'); x.text('estimated deaths in the first attempt',W/2,346,44,'mut',k,'c','sb',sh=1); x.text('Each figure: 200 people',W/2,868-22,30,'mut',k,'c','m',sh=1)
        page(x,a,f,None)
    a=on(t,q,4)
    if a>0:
        def f():
            u=t-b[5]-1.5; op=ss(u/2.5); X0=mix(-1,CP*.62,op); cam=K3(t,(b[4]-.2,430,0,20,-52,15,560,1300,560),(b[5]-.1,520,0,20,-38,13,520,1340,560),(b[5]+2.2,330,0,10,46,17,520,1300,560),(b[5]+4.2,330,0,8,62,15,440,1330,540),(D,330,0,8,68,14,430,1330,540)); backdrop(x,cam)
            locks(x,cam,t,near=(.0,.55+.45*math.sin(t*.4)**2,1),far=(1,1,.4),ships=(('n',CP*1.52,None,{}),('f',CP*.98 if False else CP*2.5,None,dict(d=-1))),xcut=X0 if u>0 else None,mules=((CP*1.2,-YO-3),(CP*1.8,-YO-3),(CP*1.2,-CW+2),(CP*1.8,-CW+2)))
            if 0<op<1:
                P0=[cam.p1(X0,s*(YO+42),z) for s,z in((-1,-22),(1,-22),(1,34),(-1,34))]; x.poly(P0,None,stroke='cut',w=5,sa=win(op,0,1,.12))
            aa=win(t,b[4],b[5]+.2,.3); r=q[4][1]-b[4]
            for i,(s_,d) in enumerate((('What went wrong the first time?',.1),('How do you stop a mountain of mud?',r*.28),('A lake in the hills?',r*.60))): x.text(s_,120,300+i*96,58,'txt',aa*sg(t,b[4]+d,.35),'l','b',sh=1)
            k=eo((t-e-.25)/.7)
            if k>0:
                g=C.LinearGradient(0,0,1150,0); g.add_color_stop_rgba(0,*hx('#07111b'),.72*k); g.add_color_stop_rgba(1,*hx('#07111b'),0); c.set_source(g); c.rectangle(0,0,1150,H); c.fill()
                x.rect(96,300,14,330*k,'cut'); c.save(); c.rectangle(110,230,1150*k,480); c.clip(); x.text('PANAMA CANAL',140,455,168,'txt',1,'l','an',sh=.7); x.text('HOW WAS IT BUILT?',140,612,120,'cut',1,'l','an',sh=.7); c.restore()
        grp(x,a,f)

# 2 ---------------------------------------------------------------
def bed(x,X,Y,s,t,a=1.,trays=1.):
    """iron hospital bed, legs in trays; Y floor, s px per meter"""
    L=2.05*s; x.rect(X,Y-.62*s,L,.10*s,'#c9d3d6',a); x.rect(X+.05*s,Y-.80*s,L-.1*s,.20*s,'#e9dcc6',a,r=8); x.rect(X+.08*s,Y-.92*s,.42*s,.16*s,'#fff4e2',a,r=10)
    for u in(0,L-.05*s): x.rect(X+u,Y-1.15*s if u==0 else Y-.95*s,.05*s,(1.15 if u==0 else .95)*s-.03*s,'#c9d3d6',a)
    x.circ(X+.33*s,Y-1.02*s,.13*s,'#c98f6b',a); x.poly([(X+.5*s,Y-.82*s),(X+.6*s,Y-1.03*s),(X+1.2*s,Y-1.02*s),(X+1.85*s,Y-.92*s),(X+2.*s,Y-.8*s)],'#8fb3bd',a)
    if trays>0:
        for u in(.025*s,L-.025*s): w=.34*s; x.rect(X+u-w/2,Y-.13*s*trays,w,.13*s*trays,'#8a9ba3',a); x.rect(X+u-w/2+5,Y-.11*s*trays,w-10,.09*s*trays,'#3f97d6',a); x.line(X+u-w/2+5,Y-.11*s,X+u+w/2-5,Y-.11*s,'#cfe8ff',3,a)
def lens(x,X,Y,R,f,a=1.,col='#e8dcc0'):
    if a<=0 or R<2: return
    c=x.c; c.save(); c.arc(X,Y,R,0,2*math.pi); c.clip(); x.rect(X-R,Y-R,2*R,2*R,col,a); f(); c.restore(); c.new_path(); x.circ(X,Y,R,None,a,stroke='txt',w=7)
def french(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    # map and the man
    if t<b[1]+.35:
        isth(x,t,1,riv=0,route=ss((t-fr(q,0,.30))/2.2),names=1); card(x,1180,250,'IN CHARGE','Ferdinand de Lesseps','The man behind the Suez Canal',sg(t,fr(q,0,.45),.5)) if False else None
        k=sg(t,fr(q,0,.42),.5); panel(x,1090,170,560,170,.88,k); card(x,1125,238,'IN CHARGE','Ferdinand de Lesseps','The man behind the Suez Canal',k,46); x.text('Early 1880s',120,250,0.1,'txt',0); big(x,'1880s',120,720,150,'steel',sg(t,2.3)); x.text('The French begin',126,780,46,'txt',sg(t,2.6),'l','b',sh=1); note(x,'Schematic map')
    a=on(t,q,1,2)
    if a>0:
        def f():
            p=Prof(0,50,0,W,640,.92); d=ss((t-fr(q,1,.24))/3.4); longprof(x,t,p,dig=0,fill=0,steps=0,ditch=d,ghost=1); 
            if d>.98: shipm(x,p,mix(2,30,cl((t-fr(q,1,.24)-3.4)/5)),0,2.6)
            x.text('Atlantic',60,560,42,'#bfe0ff',1,'l','b',sh=1); x.text('Pacific',1660,560,42,'#bfe0ff',1,'r','b',sh=1); big(x,'ONE DITCH',W/2,240,130,'txt',sg(t,fr(q,1,.26)),'c'); x.text('at sea level, no locks',W/2,302,46,'steel',sg(t,fr(q,1,.50)),'c','b',sh=1); note(x,'Schematic, heights exaggerated')
        page(x,a,f)
    a=on(t,q,2,3)
    if a>0:
        def f():
            c.save(); c.rectangle(0,0,W,470); c.clip(); X=np.linspace(0,W,60); Y=[330-8*math.sin(v/190) for v in X]; wy=342; x.poly(list(zip(X,Y))+[(W,470),(0,470)],'#d9b377'); x.poly(list(zip(X,[v+46 for v in Y]))+[(W,470),(0,470)],'#bb8e5c'); wat(x,0,wy,W,34,t,1,2); x.poly(list(zip(X,[384 for v in Y]))+[(W,470),(0,470)],'#a98257'); c.restore(); ship2(x,420+t*14,344,190)
            x.text('Suez',120,250,60,'txt',1,'l','b',sh=1); x.text('flat desert',120,302,38,'mut',1,'l','sb',sh=1)
            c.save(); c.rectangle(0,480,W,H); c.clip(); g=C.LinearGradient(0,480,0,900); g.add_color_stop_rgb(0,*hx('#0f2233')); g.add_color_stop_rgb(1,*hx('#3b5a5c')); c.set_source(g); c.paint(); k=ss((t-fr(q,2,.28))/1.8); p=Prof(22,46,0,W,850,1.02*max(.02,k)); longprof(x,t,p,dig=0,fill=0,steps=0); c.restore(); x.line(0,476,W,476,'mut',3,.6)
            x.text('Panama',120,570,60,'txt',sg(t,fr(q,2,.28)),'l','b',sh=1); g_=sg(t,fr(q,2,.62),.7); XX=p.X(36.7); x.dim(XX,850,XX,p.Y(322),'',g_); big(x,'300+ ft',XX+34,770,100,'txt',sg(g_,.4,.5)); x.text('lowest pass',XX+36,820,36,'txt',sg(g_,.4,.5),'l','sb',sh=1); note(x,'Heights exaggerated')
        page(x,a,f)
    a=on(t,q,3,4)
    if a>0:
        def f():
            paint(x,sky('dusk')); L=q[3][1]-b[3]; d=ss((t-b[3]+.1)/(L*.55)); sl=ss((t-fr(q,3,.62))/2.4); s=Sec(1000,800,3.6); sect(x,s,mix(56,84,d),mix(GR-6,62,d),.5,slip=sl,side=1,ghost=1,t=t); k=sg(t,b[3]+.2); big(x,f'{75*d:.0f} MILLION+',120,270,140,'txt',k); x.text('cubic yards dug out',126,330,46,'steel',k,'l','b',sh=1)
            if sl>0: x.arrow(s.X(150),s.Y(96)-60,s.X(60),s.Y(70)-20,'cut',16,win(t,fr(q,3,.62),b[4]+.4,.4))
        page(x,a,f)
    a=on(t,q,4,6)
    if a>0:
        def f():
            x.rect(0,0,W,760,'#22404c'); [x.rect(0,150+i*110,W,3,'ink',.18) for i in range(6)]; x.rect(0,760,W,H-760,'#5a4334'); x.line(0,760,W,760,'#e9d3a4',4); x.rect(1180,190,260,300,'#6f9aa0'); x.line(1310,190,1310,490,'#c9d3d6',8); x.line(1180,340,1440,340,'#c9d3d6',8); x.rect(1180,190,260,300,None,stroke='#c9d3d6',lw=10); jx=[(1230,450),(1400,430),(1330,470)]; [x.circ(u,v,50,'#36553c') for u,v in jx] if False else None
            s=mix(300,360,sg(t,b[4],6)); bed(x,150,760,s,t,trays=sg(t,fr(q,4,.44),.5)); k=sg(t,fr(q,4,.50),.6)
            X0,Y0=150+.025*s,745; R=205*eo(k); LX,LY_=1120,560
            if k>0:
                x.circ(150+2.02*s,744,64,None,k,stroke='steel',w=5); x.line(150+2.02*s+60,724,LX-R*.96,LY_+40,'steel',4,k)
                def g():
                    x.rect(LX-60,LY_-260,120,500,'#c9d3d6'); x.rect(LX-230,LY_+130,460,30,'#8a9ba3'); wat(x,LX-230,LY_+10,460,122,t,.85); x.rect(LX-60,LY_+10,120,120,'#c9d3d6',.4); m=sg(t,b[5]+.1,1.)
                    for i in range(9): larva(x,LX-176+i*44+(26 if i>3 else 0)-(20 if i<4 else 0),LY_+14,11,t,i*1.3,m)
                    ants=1-m
                    for i in range(5): u=LX-200+((i*70+t*30)%130); x.circ(u,LY_+124-6,5,'ink',ants)
                lens(x,LX,LY_,R,g,1,'#35545e'); x.text('Tray of water',LX,LY_+262,42,'txt',k*(1-sg(t,b[5]+.1)),'c','b',sh=1); x.text('Mosquito larvae',LX,LY_+262,42,'cut',sg(t,b[5]+.2),'c','b',sh=1)
            for i in range(4):
                k=sg(t,b[5]+.7+i*.5,.5); ph=t*1.1+i*1.7; x.save if False else None
                if k>0: X,Y=1500-90*i+90*math.sin(ph),360+i*46+50*math.cos(ph*1.3); x.circ(X-12,Y,66,'#e8dcc0',.16*k); mosq(x,X,Y,9.5,t+i,k,.2*math.sin(ph))
            k=sg(t,fr(q,5,.45),.4); x.text('Yellow fever?',120,240,64,'txt',k,'l','b',sh=1); x.text('Nobody had proof yet',120,300,42,'steel',k,'l','sb',sh=1)
        page(x,a,f)
    a=on(t,q,6)
    if a>0:
        def f():
            cam=K3(t,(b[6]-.2,0,190,70,14,10,700,960,470),(D,0,150,70,6,9,620,960,470)); culebra(x,cam,t,72,59,.6,None,kind='somb',slip=.6); p=cam.p1(-20,6,59); shovel2(x,p[0]-40,p[1]+8,17,.1); r=np.random.default_rng(3)
            for i in range(26): X=p[0]-190+r.random()*300; y=p[1]+10-r.random()*26*sg(t,b[6]-.3,1.4); R_=9+11*r.random(); x.circ(X,y,R_,'#36553c'); x.circ(X-3,y-4,R_*.6,'#5f7f48')
            k=sg(t,b[6]+.1,.4); big(x,'1889',W/2,330,230,'cut',k,'c'); x.text('The company collapses',W/2,410,54,'txt',sg(t,b[6]+.6),'c','b',sh=1)
        page(x,a,f,None)

# 3 ---------------------------------------------------------------
def fever(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[2]+.35:
        k=sg(t,b[1]-.1,.6); isth(x,t,1,route=1,zone=k*ss((t-fr(q,1,.45))/1.2),riv=0); aa=1-k
        panel(x,100,560,640,230,.88,max(aa*sg(t,2.3),0)); big(x,'1904',130,680,120,'steel',aa*sg(t,2.3)); x.text('The United States takes over',134,740,40,'txt',aa*sg(t,2.5),'l','b',sh=1)
        g=aa*sg(t,fr(q,0,.45)); panel(x,1130,170,520,190,.88,g); big(x,'$40 MILLION',1160,270,100,'good',g); x.text('for what the French had left',1162,324,36,'txt',g,'l','sb',sh=1)
        k2=k*sg(t,b[1]+.2); 
        if k2>0: x.text('PANAMA',1250,330,74,'txt',k2,'c','an',sh=1); x.text('COLOMBIA',1725,300,0.1,'mut',0); x.arrow(1500,250,1690,222,'mut',8,k2); x.text('Colombia',1660,176,40,'mut',k2,'r','sb',sh=1)
        k3=sg(t,fr(q,1,.62)); x.lab(700,470,250,640,'Canal Zone',k3,size=52,col='steel',sub='run by the United States'); note(x,'Schematic map')
    a=on(t,q,2,3)
    if a>0:
        def f():
            paint(x,sky('dusk')); wat(x,0,742,W,400,t,1,5); x.rect(-20,700,980,60,'#6b4a33'); [x.rect(40+i*150,740,26,260,'#4a372a') for i in range(7)]; dx=26*ss((t-fr(q,2,.70))/3); ship2(x,1330+dx*8,752,820); x.line(900,702,1000+dx*2,716,'#c9a36c',10)
            n=26
            for i in range(n):
                u=(-300+i*62+(t-b[2])*78); 
                if -40<u<930: human(x,u,700+3*abs(math.sin(t*7+i)),104,'txt' if i%3 else '#d9c9a4',1,False); x.rect(u+16,664,28,22,'#8a4a35',1,r=4)
            k=sg(t,b[2]+.3); big(x,'1905',120,280,150,'steel',k); k=sg(t,fr(q,2,.62)); big(x,'≈ 500',560,280,150,'cut',k); x.text('American workers flee',566,340,46,'txt',k,'l','b',sh=1)
        page(x,a,f)
    a=on(t,q,3,4)
    if a>0:
        def f():
            LX,LY_,R=1230,480,300*eo(sg(t,b[3]-.1,.6)); lens(x,LX,LY_,R,lambda:mosq(x,LX+70,LY_-60,43,t*.35,1,.05*math.sin(t*2)),1); x.text('Aedes aegypti',LX,LY_+356,44,'mut',sg(t,b[3]+1.),'c','sb',sh=1); k=sg(t,fr(q,3,.55),.5); card(x,120,330,'U.S. ARMY DOCTOR','William Gorgas','In charge of health on the canal',k,70); k=sg(t,fr(q,3,.18)); x.text('Proved in Cuba, 1900',120,600,48,'good',k,'l','b',sh=1); x.text('A mosquito carries the disease',120,656,40,'txt',k,'l','sb',sh=1)
        page(x,a,f)
    a=on(t,q,4,5)
    if a>0:
        def f():
            L=q[4][1]-b[4]; X,Y,w,h=420,250,1080,560; oil=ss((t-fr(q,4,.50))/2.); die=ss((t-fr(q,4,.70))/2.6); x.rect(X-26,Y-90,26,h+116,'#8a6a4a'); x.rect(X+w,Y-90,26,h+116,'#8a6a4a'); x.rect(X-26,Y+h,w+52,26,'#8a6a4a'); [x.rect(X-34,Y+v,w+68,18,'#4a565d') for v in(-60,)] if False else None
            wat(x,X,Y+60,w,h-60,t,.95,3,'#2f6f8f','#15405c'); 
            for i in range(13):
                Xx=X+70+i*78; d=die*(330+30*math.sin(i*2.)); s_=15; al=1-.55*die
                bob=(1-die)*(6*math.sin(t*1.7+i)); larva(x,Xx,Y+66+d+max(0,bob)*6*(i%2),s_,t*(1-die*.96),i*1.3,1 if die<.05 else 1,'#d9c9a4' if die<.6 else '#8b8372')
            x.rect(X,Y+44,w*oil,20,'#e0a33a',.95); x.rect(X,Y+44,w*oil,6,'#ffe2a8',.9) if oil>0 else None
            k=sg(t,b[4]+.5)*(1-oil); 
            for i in range(4): Xx=X+109+i*234; x.arrow(Xx,Y-40+8*math.sin(t*3+i),Xx,Y+40,'#cfe8ff',8,k)
            x.text('Air',X+w/2,Y-60,50,'#cfe8ff',k,'c','b',sh=1); k=sg(t,fr(q,4,.55)); x.text('Thin film of oil',X+w/2,Y-10,56,'steel',k,'c','b',sh=1); x.text('No air',X+w/2,Y+230,64,'cut',sg(t,fr(q,4,.82)),'c','b',sh=1)
        page(x,a,f)
    a=on(t,q,5,6)
    if a>0:
        def f():
            paint(x,sky('dusk')); x.rect(0,770,W,H,'#6b5140'); x.line(0,770,W,770,'#f3d9a8',4); X,Y,w,h=760,770,640,380; x.poly([(X-60,Y-h),(X+w/2,Y-h-180),(X+w+60,Y-h)],'#8a4a35'); x.rect(X,Y-h,w,h,'#2a3b46'); L=q[5][1]-b[5]; sm=ss((t-fr(q,5,.62))/2.); r=np.random.default_rng(4)
            c.save(); c.rectangle(X,Y-h,w,h); c.clip(); x.rect(X+60,Y-90,220,16,'#c9d3d6'); x.rect(X+66,Y-112,208,26,'#e9dcc6'); [x.rect(X+u,Y-90,10,90,'#c9d3d6') for u in(60,270)]
            for i in range(26): f0=(r.random()+t*.10)%1; x.circ(X+430+(r.random()-.5)*(80+520*f0),Y-60-f0*300,30+66*f0,'#d9d2b8',.34*sm*win(f0,0,1,.2))
            x.rect(X+400,Y-44,70,44,'#4a565d'); x.circ(X+435,Y-50,20,'#ff9a4a',sm) ; 
            for i in range(3): 
                f0=ss((t-fr(q,5,.68)-i*.4)/1.4); mosq(x,X+190+i*130,mix(Y-250+i*30,Y-14,f0),9,t if f0<.9 else 0,1,1.5*f0)
            c.restore(); wall=[(X,Y-h,16,h),(X+w-16,Y-h,16,h)]; [x.rect(*v,'#c9b28a') for v in wall]
            k=sg(t,fr(q,5,.42),.5)
            for u,v,ww,hh in((X-4,Y-300,24,70),(X-4,Y-150,24,60),(X+w-20,Y-240,24,90),(X+90,Y-h-8,70,20),(X+420,Y-h-8,90,20)): x.rect(u,v,ww,hh,'ink',1-k); x.rect(u-3,v-3,ww+6,hh+6,'steel',k)
            bx_,by_=1500,770; x.rect(bx_,by_-150,130,150,'#8a6a4a'); [x.rect(bx_-4,by_-v,138,10,'#4a565d') for v in(130,40)]; x.rect(bx_+10,by_-150,110,12,'#3f97d6'); x.rect(bx_+10,by_-153,110*sg(t,fr(q,5,.86),.8),9,'steel')
            for i in range(9): human(x,(90+i*66+ (t-b[5])*16),770,112,'txt' if i%2 else '#d9c9a4',1,True)
            k=sg(t,b[5]+.1); big(x,'4,000 PEOPLE',120,270,130,'txt',k); 
            for i,(s_,f0) in enumerate((('Seal the cracks',.42),('Smoke the rooms',.62),('Oil the water',.86))): k=sg(t,fr(q,5,f0)); x.text(s_,126,350+i*62,46,'steel',k,'l','b',sh=1)
        page(x,a,f)
    a=on(t,q,6)
    if a>0:
        def f():
            X0,X1,Y0,Y1=260,1420,760,250; k=ss((t-b[6]+.1)/2.0); 
            u=t-b[6]; LX,LY_=960,500; R=230; lens(x,LX,LY_,R,lambda:mosq(x,LX+60,LY_-40+260*ss((u-1.4)/1.2),32,t*.35 if u<1.4 else 0,1,1.4*ss((u-1.4)/.8)),1)
            big(x,'NOVEMBER 11, 1905',LX,220,110,'txt',sg(t,b[6]+.1),'c'); x.text('Last case of yellow fever in Panama City',LX,812,50,'good',sg(t,b[6]+.9),'c','b',sh=1)
        page(x,a,f)

# 4 ---------------------------------------------------------------
def votes(x,X,Y,n1,n2,dx,cols,h,k,c1='cut',c2='good'):
    m=int((n1+n2)*cl(k))
    for i in range(m): human(x,X+(i%cols)*dx,Y+(i//cols)*(h*1.2),h,c1 if i<n1 else c2,1,False)
def river_(x): pass
def river(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.35:
        cam=K3(t,(0,0,150,70,-14,9,760,960,470),(b[1]+.4,0,130,70,-4,8.5,660,960,470)); st=t<fr(q,0,.72); culebra(x,cam,t if st else fr(q,0,.72),80,56,1.,None,trains=2); k=sg(t,fr(q,0,.25),.5); panel(x,96,170,560,160,.8,k); card(x,130,232,'CHIEF ENGINEER, 1905','John Stevens',None,k,60); k=sg(t,fr(q,0,.76),.25); z=mix(1.5,1,k); x.text('STOP',W/2+330,430,250*z,'cut',k,'c','an',sh=1)
    a=on(t,q,1,2)
    if a>0:
        def f():
            paint(x,sky('dusk')); x.poly([(0,640)]+[(i*60,600-26*math.sin(i*.7)-14*math.sin(i*1.9)) for i in range(33)]+[(W,1080),(0,1080)],'#4f6a45'); n=9
            for i in range(n):
                k=eo((t-b[1]-.2-i*.22)/.5); X=110+i*190; Y=690
                if k>0: house2(x,X,Y,130,86*k,1,['#e9dcc6','#d9c9a4','#c9b28a'][i%3]); 
            x.rect(0,690,W,400,'#5f7a4d'); k2=ss((t-fr(q,1,.34))/1.4); x.rect(0,800,W,300,'#6b5140'); rail(x,0,W*k2,800,13); 
            if k2>0: X=-60+(t-fr(q,1,.42))*300; cars2(x,X,800,13,9,t=t)
            x.text('Towns for the workers',120,250,60,'txt',sg(t,b[1]+.3),'l','b',sh=1); x.text('A new railroad',120,326,60,'steel',sg(t,fr(q,1,.36)),'l','b',sh=1); x.text('to carry the dirt away',120,384,42,'txt',sg(t,fr(q,1,.66)),'l','sb',sh=1)
        page(x,a,f)
    a=on(t,q,2,4)
    if a>0:
        def f():
            fl=ss((t-b[3])/1.6); cam=K3(t,(b[2]-.2,-100,1400,150,-22,30,6400,960,540),(b[3],0,900,120,-14,23,4600,960,540),(b[4]+.3,-60,500,120,-6,19,3300,960,540)); valley(x,cam,t,dam=0,lvl=0,flood=fl)
            k=ss((t-fr(q,2,.55))/1.6); y=np.linspace(-1700,6200,70); R0=np.array([(260*math.sin(v/1500.+2.)+ (v/6200)*900-300,v,float(valley0(260*math.sin(v/1500.+2.)+(v/6200)*900-300,v))+26) for v in y]); g=R0[:max(2,int(len(R0)*k))]; g=g[dep(cam,g)>20]
            if k>0 and len(g)>1: c.set_dash([22,14]); x.poly(cam.pj(g),None,stroke='cut',w=8,close=False); c.set_dash([])
            aa=1-sg(t,b[3]-.1); x.text('Chagres River',120,250,64,'#9fd0ff',sg(t,b[2]+.5)*aa,'l','b',sh=1); x.text('Canal route',120,320,48,'cut',sg(t,fr(q,2,.6))*aa,'l','b',sh=1)
            k=sg(t,fr(q,3,.40)); big(x,'1,000,000+ GALLONS',120,290,140,'#9fd0ff',k); x.text('every second, in a big flood',126,352,48,'txt',k,'l','b',sh=1); streaks_rain(x,t,fl); note(x,'Heights exaggerated')
        page(x,a,f,None)
    a=on(t,q,4,5)
    if a>0:
        def f():
            L=q[4][1]-b[4]; d=ss((t-b[4])/(L*.42)); fw=ss((t-fr(q,4,.52))/1.4); paint(x,sky('dusk')); Yt=430; Yb=mix(Yt,800,d); Xl,Xr=960,1430
            x.rect(0,Yt,W,H-Yt,'soil'); dirt(x,0,Yt,W,H-Yt,'soil'); x.rect(0,Yt+190,W,H,'#6b4f3c'); x.poly([(0,Yt),(Xl,Yt),(Xl,Yt+70),(0,Yt+70)],'#22343d'); wat(x,0,Yt+8-10*fw,Xl,64+10*fw,t,1,4); x.line(0,Yt+72,Xl,Yt+72,'#f3d9a8',3)
            sk=lambda Y:(Xl+ (Y-Yt)*.34,Xr-(Y-Yt)*.34); a0,a1=sk(Yb); x.poly([(Xl,Yt-3),(Xr,Yt-3),(a1,Yb),(a0,Yb)],'#17303f'); x.poly([(Xl,Yt),(a0,Yb),(a1,Yb),(Xr,Yt)],None,stroke='#f3d9a8',w=4,close=False)
            if d>.9:
                lv=mix(Yb-26,Yt+150,ss((t-fr(q,4,.55))/3.)); q0,q1=sk(lv); c.save(); c.move_to(Xl,Yt); c.line_to(a0,Yb); c.line_to(a1,Yb); c.line_to(Xr,Yt); c.close_path(); c.clip(); wat(x,q0-10,lv,q1-q0+20,Yb-lv+10,t,1,4+8*fw)
                if fw>0:
                    P1=[]; P2=[]
                    for i in range(15): u=i/14*fw; P1.append((Xl-6+260*u,Yt+10+430*u*u)); P2.append((Xl-6+150*u,Yt+74+400*u*u))
                    x.poly(P1+P2[::-1],'#8cc4ea',.95); r=np.random.default_rng(3)
                    for i in range(26): u=((r.random()+t*.9)%1)*fw; v=r.random(); x.line(Xl+mix(260,150,v)*u,Yt+mix(10,74,v)+mix(430,400,v)*u*u,Xl+mix(260,150,v)*(u+.06),Yt+mix(10,74,v)+mix(430,400,v)*(u+.06)**2,'#e6f3fb',3,.8)
                    for i in range(14): f0=(r.random()+t)%1; x.circ(Xl+130+r.random()*200,lv-f0*70,8+16*f0,'#eef6f7',.5*(1-f0)*fw)
                c.restore(); c.new_path()
            x.line(Xl-60,800,Xr+120,800,'txt',3,d,[14,10]); x.text('Sea level',Xr+136,812,40,'txt',d,'l','b',sh=1); x.text('River',120,Yt-30,56,'#9fd0ff',1,'l','b',sh=1); x.text('Ditch',(Xl+Xr)/2,Yt-30,56,'txt',d,'c','b',sh=1); x.arrow(330,Yt+38,520,Yt+38,'txt',10,.9); x.arrow(620,Yt+38,810,Yt+38,'txt',10,.9)
        page(x,a,f)
    a=on(t,q,5)
    if a>0:
        def f():
            aa=1-.55*sg(t,b[6]-.1); x.c.push_group(); votes(x,190,520,8,5,96,13,150,(t-b[5])/2.0,'cut','good'); x.text('Board of experts, 1906',150,300,46,'mut',1,'l','sb',sh=1); k=sg(t,fr(q,5,.55)); x.text('8  sea level',150,622,54,'cut',k,'l','b',sh=1); x.text('5  locks',958,622,54,'good',k,'l','b',sh=1); x.c.pop_group_to_source(); x.c.paint_with_alpha(1-sg(t,b[6]-.1,.4))
            k=sg(t,b[6]-.05,.4)
            if k>0:
                x.text('U.S. Senate, June 1906',150,250,46,'mut',k,'l','sb',sh=1); m=ss((t-fr(q,6,.35))/2.); n=67
                for i in range(n):
                    if i/n>m: break
                    g=i<36; j=i if g else i-36; X=(190 if g else 1010)+(j%9)*76; Y=390+(j//9)*104; human(x,X,Y,84,'good' if g else 'cut',k,False)
                k=sg(t,fr(q,6,.66)); big(x,'36',160,860,130,'good',k); x.text('for locks',300,856,50,'txt',k,'l','b',sh=1); big(x,'31',980,860,130,'cut',k); x.text('against',1112,856,50,'txt',k,'l','b',sh=1)
        page(x,a,f)
def streaks_rain(x,t,a):
    if a<=0: return
    r=np.random.default_rng(5)
    for i in range(110): X=r.random()*2100-60; Y=(r.random()*1100+t*900)%1100-60; x.line(X,Y,X-10,Y+44,'#cfe8ff',2,.36*a)

# 5 ---------------------------------------------------------------
def lake(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.35:
        flat(x); m1=fr(q,0,.30); m2=fr(q,0,.68); p=Prof(20,50,0,W,690,1.0); k=ss((t-m2)/1.8); wat(x,p.X(45.2),p.Y(0),W-p.X(45.2),120,t)
        lv=mix(0,85,k); X=p.X(24); 
        aa=1-sg(t,m2-.1); xx=p.X(36.7); x.arrow(xx,p.Y(300),xx,p.Y(60),'cut',22,sg(t,m1)*aa); x.line(xx-70,p.Y(200),xx+70,p.Y(60),'cut',14,sg(t,fr(q,0,.38),.3)*0); x.text('Mountain down?',xx+60,p.Y(330),54,'cut',sg(t,m1)*aa,'l','b',sh=1)
        wat(x,0,p.Y(lv),p.X(30.4),(lv+60)*p.vz,t); x.rect(0,p.Y(-50),W,60,'soil'); x.rect(0,p.Y(-50)+34,W,H,'#6b4f3c'); x.rect(0,p.Y(-60)+110*p.vz,W,H,'deep'); x.line(0,p.Y(-50),W,p.Y(-50),'#f3d9a8',3); longprof_land(x,p); 
        ship2(x,X,p.Y(lv),230); x.arrow(X+170,p.Y(0),X+170,p.Y(80),'good',18,sg(t,m2)); x.text('Ships up!',X-60,p.Y(190),64,'good',sg(t,m2),'c','b',sh=1); note(x,'Schematic, heights exaggerated')
    a=on(t,q,1,3)
    if a>0:
        def f():
            dk=ss((t-b[1])/1.4); fl=ss((t-fr(q,1,.45))/3.6); cam=K3(t,(b[1]-.2,0,500,100,-24,22,4700,960,540),(b[2]+.2,0,1100,100,-12,24,5000,960,540),(b[3]+.4,0,1300,100,0,26,5000,960,540)); valley(x,cam,t,dam=dk,lvl=fl*.999)
            k=win(t,b[1]+.9,b[2]+.2,.4); p=cam.p1(300,0,105*FT*VE); x.lab(p[0],p[1],p[0]+130,p[1]+150,'Dam',k,size=54)
            k=sg(t,fr(q,2,.22)); big(x,'85 FT',120,290,170,'#bfe0ff',k); x.text('above the sea',126,350,48,'txt',k,'l','b',sh=1); note(x,'Heights exaggerated')
        page(x,a,f,None)
    a=on(t,q,3,5)
    if a>0:
        def f():
            u=(t-b[3])/(q[3][1]-b[3]); p=Prof(0,50,0,W,620,2.0); longprof(x,t,p,ghost=.7)
            K_=[(0,1,0),(.18,5.4,0),(.22,6.8,28),(.30,7.2,57),(.36,7.7,85),(.42,9,85),(.70,39,85),(.76,41,54),(.82,42.2,27),(.88,43.4,0),(1.05,48,0)]; m=np.interp(u,[k[0] for k in K_],[k[1] for k in K_]); v=np.interp(u,[k[0] for k in K_],[k[2] for k in K_]); shipm(x,p,float(m),float(v),2.8)
            for m_,s_,k in((7.2,'3 steps up',.12),(24,'across the lake',.44),(41.8,'down again',.74)): x.text(s_,p.X(m_)+(40 if m_<10 else -60 if m_>40 else 0),330,46,'txt',sg(u,k,.08)*(1-sg(t,b[4]-.1)),'c','b',sh=1)
            r=np.random.default_rng(2); rn=sg(t,b[4]-.1); 
            for i in range(60): X=p.X(9+31*r.random()); Y=210+(r.random()*220+t*420)%220; x.line(X,Y,X-5,Y+20,'#9fd0ff',3,.7*rn)
            for i in range(5): X=p.X(14+i*5); x.arrow(X,350,X,p.Y(93),'#9fd0ff',12,rn*(.7+.3*math.sin(t*4+i)))
            x.text('Rain and the river keep it full',p.X(24),760,50,'#bfe0ff',sg(t,fr(q,4,.45)),'c','b',sh=1); note(x,'Schematic, heights exaggerated')
        page(x,a,f)
    a=on(t,q,5,6)
    if a>0:
        def f():
            paint(x,sky('dusk')); s=Sec(860,640,5.2); k=ss((t-b[5])/2.4); k2=ss((t-fr(q,5,.68))/1.4); deep_=-14.; 
            zf=lambda xs:np.minimum(ground0(xs,0.),cutz(xs,0.,102,deep_)); xs,z=sect(x,s,102,BOT,0.,lvl=LV if False else None,t=t,ghost=.0,zfun=lambda v:np.minimum(ground0(v,0.),cutz(v,0.,102,mix(GR,BOT,k),0.)))
            x.line(0,s.Y(0),W,s.Y(0),'#bfe0ff',4,1,[18,12]); x.text('Sea level',120,s.Y(0)-16,40,'#bfe0ff',1,'l','b',sh=1); g=sg(t,fr(q,5,.38),.6); x.dim(s.X(-HB-9),s.Y(0),s.X(-HB-9),s.Y(BOT),'',g); x.text('40 ft',s.X(-HB-13),s.Y(2.6),62,'txt',sg(g,.4,.5),'r','an',sh=1)
            if k2>0:
                P_=[(s.X(v),s.Y(w)) for v,w in((-HB,BOT),(HB,BOT),(HB+6,BOT),(HB-6,deep_),(-HB+6,deep_))]; P_=[(s.X(-HB),s.Y(BOT)),(s.X(HB),s.Y(BOT)),(s.X(HB-8),s.Y(deep_)),(s.X(-HB+8),s.Y(deep_))]; x.hatch(P_,'good',14,3,k2); x.poly(P_,None,stroke='good',w=4,sa=k2); x.lab(s.X(HB-10),s.Y(2),s.X(HB)+120,s.Y(-13),'No need to dig this',k2,size=52,col='good')
            x.text('The Cut',s.X(0),s.Y(GR)-24,0.1,'txt',0)
        page(x,a,f)
    a=on(t,q,6)
    if a>0:
        def f():
            cam=K3(t,(b[6]-.2,0,700,120,14,17,3900,960,520),(D,0,500,120,2,14,3300,960,520)); valley(x,cam,t,dam=1,lvl=1)
            k=sg(t,fr(q,6,.55)); big(x,'164 SQUARE MILES',120,290,140,'#bfe0ff',k); x.text('of water',126,350,48,'txt',k,'l','b',sh=1); k=sg(t,fr(q,6,.18)); p=cam.p1(120,-250,48*VE); x.lab(p[0],p[1],p[0]-420,p[1]+60,'A pile of dirt',k,size=56,col='steel')
            for i in range(5): A,B=cam.p1(-900+i*420,620,LV*VE),cam.p1(-900+i*420,190,LV*VE); x.arrow(*A,*B,'txt',12,sg(t,fr(q,6,.35))*(.65+.35*math.sin(t*4+i))); 
            note(x,'Heights exaggerated')
        page(x,a,f,None)
def longprof_land(x,p):
    ms=np.linspace(29,51,200); g=np.maximum(hills_(ms),0); B=[(p.X(m),p.Y(max(v,0))) for m,v in zip(ms,g) if m<45.4]; x.poly(B+[(B[-1][0],H),(B[0][0],H)],'soil'); x.poly([(a_,max(b_+36*p.vz,p.Y(-60))) for a_,b_ in B]+[(B[-1][0],H),(B[0][0],H)],'#6b4f3c'); x.poly([(a_,max(b_+36*p.vz,p.Y(-60))+110*p.vz) for a_,b_ in B]+[(B[-1][0],H),(B[0][0],H)],'deep'); x.poly(B,None,stroke='#f3d9a8',w=3,close=False)
def ghosthill(x,p,a=.40):
    ms=np.linspace(8.4,44.4,260); g=np.maximum(hills_(ms),0); x.poly([(p.X(m),p.Y(v)) for m,v in zip(ms,g)],None,stroke='mut',w=3,close=False,sa=.9*a)
