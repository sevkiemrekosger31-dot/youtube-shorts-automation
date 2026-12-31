from kit import *
from sc2 import clock,big,boomp,endship,lens,paper
# 10 --------------------------------------------------------------
def slides(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.35:
        sl=ss((t-fr(q,0,.45))/3.6); sh=.35*math.sin(t*38)*win(t,fr(q,0,.40),b[1]+.4,.4); cam=K3(t,(0,60+sh,190,66,14,9,640,960,500),(b[1]+.4,70+sh,150,62,6,8.5,540,960,500)); culebra(x,cam,t,140,BOT+8,1.,None,slip=sl*.8,side=1,trains=3 if sl<.02 else 0); big(x,'OCTOBER 1907',120,270,120,'steel',sg(t,.9))
    a=on(t,q,1,2)
    if a>0:
        def f():
            paint(x,sky('dusk')); u=(t-b[1])/(b[2]-b[1]); s=Sec(760,790,4.9); sect(x,s,140,BOT+8,1.,slip=mix(.35,1.25,u),side=1,ghost=0)
            ph=s.X(92-60*u); 
            for i in range(5): x.arrow(s.X(150-i*22)-20*math.sin(t*2+i)*0,s.Y(74-i*9)-30,s.X(150-i*22)-86,s.Y(74-i*9)+12,'cut',13,.55+.4*math.sin(t*3-i))
            big(x,'500,000',120,270,140,'cut',sg(t,b[1]+.1)); x.text('cubic yards on the move',126,330,46,'txt',sg(t,b[1]+.4),'l','b',sh=1); k=sg(t,fr(q,1,.40)); big(x,'14 FT A DAY',760,262,110,'txt',k)
        page(x,a,f,None)
    a=on(t,q,2,4)
    if a>0:
        def f():
            paint(x,sky('dusk')); s=Sec(790,790,5.0); op=ss((t-fr(q,3,.48))/1.4); L3=b[3]; hw=mix(0,120,op); sl=ss((t-fr(q,3,.72))/2.2)*.8
            sect(x,s,hw if op>.02 else 0,mix(GR-2,BOT+4,op),.8 if op>.9 else 0.,slip=sl,side=1)
            k=sg(t,fr(q,2,.22),.5); kk=sg(t,b[3]+.1,.4); x.text('Hard, heavy rock',s.X(118),s.Y(82),50,'txt',k*(1-sl),'l','b',sh=1); k2=sg(t,fr(q,2,.50),.5); x.text('Soft clay',s.X(118),s.Y(40),56,'steel',k2*(1-.0*sl),'l','b',sh=1); rn=win(t,fr(q,2,.68),b[3]+.1,.5); streaks_(x,t,rn,330)
            w=sg(t,fr(q,2,.76),1.2); 
            if w>0:
                r=np.random.default_rng(3)
                for i in range(90):
                    X=r.uniform(-150,190); 
                    if op>.02 and abs(X)<hw+4: continue
                    f0=(r.random()+t*.13)%1; zt=float(ground0(X,0.)); x.circ(s.X(X),s.Y(mix(zt-4,18,f0)),4.5,'#8cc8f0',w*win(f0,0,1,.2)*(1-sl))
            # weight from above, pushed sideways
            for i in range(4): X=128+i*17; x.arrow(s.X(X-10),s.Y(98)-52-10*math.sin(t*3+i),s.X(X-10),s.Y(98)-4,'#ffffff',12,sg(t,fr(q,3,.10)+i*.07)*(1-sl))
            if op<.5:
                k=sg(t,b[3]+.1)*(1-op*2)
                for i,X in enumerate((10,40,70)): x.arrow(s.X(X+24),s.Y(34),s.X(X+6),s.Y(34),'txt',9,k); x.arrow(s.X(X-20),s.Y(34),s.X(X-2),s.Y(34),'txt',9,k)
                x.text('Nowhere to go',s.X(26),s.Y(16),48,'good',k,'c','b',sh=1)
            else: x.arrow(s.X(112),s.Y(38),s.X(58),s.Y(30),'cut',22,sg(t,fr(q,3,.62)))
        page(x,a,f,None)
    a=on(t,q,4,5)
    if a>0:
        def f():
            paint(x,sky('dusk')); u=t-b[4]; n=u/1.55; ph=n%1; s=Sec(700,810,4.6); xs,z=sect(x,s,125,BOT+4,.9,slip=.30+.12*math.floor(n)+.12*ss((ph-.45)/.5),side=1); XS=s.X(-24); sp=15; Y=s.Y(max(float(np.interp(v,xs,z)) for v in(-44,-36,-28,-20,-12)))+2; x.poly([(XS-7.4*sp,Y),(XS+4.*sp,Y),(XS+7*sp,Y+70),(XS-9*sp,Y+70)],'clay'); x.line(XS-7.4*sp,Y,XS+4*sp,Y,'#f3d9a8',4)
            tip=shovel2(x,XS,Y,sp,ph/.5 if ph<.5 else 1-(ph-.5)/.5,full=.15<ph<.6,num='222'); steam(x,XS-4.5*sp,Y-7.9*sp,10,t); r=np.random.default_rng(6)
            for i in range(30): f0=(r.random()+t*.8)%1; X=mix(158,58,f0); x.circ(s.X(X),s.Y(float(np.interp(X,xs,z)))-8-10*r.random(),5+9*r.random(),'rock' if i%2 else '#a8794f')
            x.text('Dig here',s.X(8),420,56,'txt',sg(t,fr(q,4,.20)),'c','b',sh=1); x.arrow(s.X(8),440,s.X(10),s.Y(40)-24,'txt',12,sg(t,fr(q,4,.20))); x.text('and more comes down here',s.X(128),196,52,'cut',sg(t,fr(q,4,.55)),'c','b',sh=1); x.arrow(s.X(128),216,s.X(128),s.Y(98)-16,'cut',16,sg(t,fr(q,4,.60)))
        page(x,a,f,None)
    a=on(t,q,5,6)
    if a>0:
        def f():
            paint(x,sky('dusk')); hv=ss((t-fr(q,5,.52))/2.6)*18*FT; s=Sec(860,800,6.4); sect(x,s,118,BOT+4,.7,slip=0,heave=hv)
            k=sg(t,fr(q,5,.20))
            for d in(-1,1):
                for i in range(3): X=d*(96+i*22); x.arrow(s.X(X),s.Y(70)-20,s.X(X),s.Y(34),'txt',20,k*(.75+.25*math.sin(t*3)))
                P_=smooth([(s.X(d*104),s.Y(22)),(s.X(d*70),s.Y(1)),(s.X(d*32),s.Y(-6)),(s.X(d*8),s.Y(0))],30); g=sg(t,fr(q,5,.42),.8); path(x,P_,g,'steel',9,g,[18,12],-t*40)
            x.arrow(s.X(0),s.Y(-9),s.X(0),s.Y(BOT+4)+20-hv*s.S,'steel',22,sg(t,fr(q,5,.55))); x.line(s.X(-HB),s.Y(BOT+4),s.X(HB),s.Y(BOT+4),'txt',3,sg(t,fr(q,5,.50)),[10,8]); k=sg(t,fr(q,5,.74)); big(x,'18 FT UP',s.X(0),s.Y(46),120,'cut',k,'c'); x.text('the floor rises',s.X(0),s.Y(46)+52,44,'txt',k,'c','b',sh=1)
            Y=s.Y(BOT+4)-3; tl=.0
            for d in(-1,1): xx=s.X(d*30); rail(x,xx-90,xx+90,Y-hv*s.S*.27,6)
        page(x,a,f,None)
    a=on(t,q,6)
    if a>0:
        def f():
            u=t-fr(q,6,.42); k=ss(u/3.2); up=k*6; sp=44; paint(x,sky('dusk')); Y=790; xs=np.linspace(-20,W+20,100); ys=[Y-up*sp*math.exp(-((v-900)/330.)**4)-3*math.sin(v/60.) for v in xs]; x.poly(list(zip(xs,ys))+[(W+20,H),(-20,H)],'clay'); r=np.random.default_rng(2)
            for i in range(70): v=r.random()*W; x.line(v,Y+30+r.random()*240,v+30,Y+30+r.random()*2+r.random()*0+240*0+30,'clay2',0,0)
            for i in range(80): v,w=r.random()*W,r.random()*230; y0=float(np.interp(v,xs,ys)); x.line(v,y0+26+w,v+34,y0+26+w,'clay2',3,.75)
            for v in(560,640,1170,1250):     # cracks at the edge of the bulge
                y0=float(np.interp(v,xs,ys)); x.line(v,y0,v+(-12 if v<900 else 12),y0+90*k,'ink',7,k)
            x.poly(list(zip(xs,ys)),None,stroke='#f3d9a8',w=4,close=False); human(x,900,Y-up*sp+2,5.83*sp); human(x,300,float(np.interp(300,xs,ys))+2,5.6*sp,'#d9c9a4')
            x.line(700,Y,1100,Y,'txt',3,k,[12,9]); x.dim(1090,Y,1090,Y-6*sp*k-.1,'',k); big(x,'6 FT',1120,Y-100,110,'cut',sg(t,fr(q,6,.62))); clock(x,1480,330,110,5/60*k,'5 minutes',sg(t,fr(q,6,.62))); kk=sg(t,b[6]+.3); card(x,120,240,'IN CHARGE OF THE CUT','David Gaillard',None,kk,60)
        page(x,a,f,None)
    gauge2(x,'cut')
def streaks_(x,t,a,Ym):
    if a<=0: return
    r=np.random.default_rng(5)
    for i in range(90): X=r.random()*1720; Y=130+(r.random()*Ym+t*800)%Ym; x.line(X,Y,X-8,Y+36,'#9fd0ff',3,.6*a)

# 11 --------------------------------------------------------------
def again(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[2]+.35:
        paint(x,sky('dusk')); s=Sec(860,790,3.05); u=ss((t-fr(q,0,.55))/(q[1][1]-fr(q,0,.55)-.6)); hw=mix(118,274,u); 
        def zf(xs):
            z0=np.minimum(ground0(xs,0.),cutz(xs,0.,118,BOT,.7)); z1=np.minimum(ground0(xs,0.),cutz(xs,0.,274,BOT,.85)); 
            lv=mix(112,12,u)              # the upper part goes first
            return np.minimum(z0,np.maximum(z1,lv))
        xs,z=sect(x,s,118,BOT,.7,zfun=zf,ghost=sg(t,b[1],.6)); kk=win(t,.4,fr(q,0,.70),.3)
        for d in(-1,1):
            for i in range(3): x.arrow(s.X(d*(130+i*36)),s.Y(100)-90,s.X(d*(130+i*36)),s.Y(100)-14,'txt',15,kk*(.7+.3*math.sin(t*4)))
        if t>b[1]-.2 and u<.995:
            lv=mix(112,12,u)
            for d in(-1,1):
                X=d*float(np.interp(max(lv,BOT+2),[BOT,GR],[HB+8,240])); Y=s.Y(float(np.interp(X,xs,z))); shovel2(x,s.X(X),Y+2,9,.5+.5*math.sin(t*3+d),flip=d<0,full=math.sin(t*3+d)>.2); steam(x,s.X(X)-d*40,Y-70,7,t)
        x.text('Take the top off',W/2-100,260,72,'steel',win(t,fr(q,0,.55),b[2]+.2),'c','b',sh=1); x.text('from the top down',W/2-100,322,46,'txt',win(t,fr(q,1,.30),b[2]+.2),'c','b',sh=1)
    a=on(t,q,2,3)
    if a>0:
        def f():
            paint(x,sky('dusk')); s=Sec(860,790,3.05); w=ss((t-fr(q,2,.50))/1.6); hw=mix(102,274,w); sect(x,s,hw,BOT,.85*w,ghost=1); g=sg(t,fr(q,2,.12),.7); a1=1-.0*w; Yd=s.Y(GR)-40; x.dim(s.X(-102),Yd,s.X(102),Yd,'',g); big(x,'670 ft planned',s.X(0),Yd-26,76,'txt',g,'c'); g=sg(t,fr(q,2,.62),.9); x.dim(s.X(-274),Yd-150,s.X(274),Yd-150,'',g,col='cut'); big(x,'1,800 ft',s.X(0),Yd-176,120,'cut',sg(g,.4,.5),'c')
            for d in(-1,1): x.line(s.X(d*102),Yd,s.X(d*HB),s.Y(BOT),'txt',3,g,[12,9])
        page(x,a,f,None)
    a=on(t,q,3,4)
    if a>0:
        def f():
            n=100; m=ss((t-b[3])/1.9)*n; red=ss((t-fr(q,3,.62))/1.4)*25
            for i in range(n):
                if i<m:
                    X=180+(i%20)*70; Y=430+(i//20)*78; hot=(i%20)<5 and (i//20)*5+(i%20)<red; x.poly([(X,Y+56),(X+8,Y+22),(X+26,Y+6),(X+46,Y+20),(X+58,Y+56)],'cut' if hot else '#a8794f',1,stroke='ink',w=2)
            big(x,'≈ 100 MILLION',120,270,140,'txt',sg(t,b[3]+.1)); x.text('cubic yards',126,330,46,'mut',sg(t,b[3]+.3),'l','b',sh=1); k=sg(t,fr(q,3,.66)); big(x,'A QUARTER',1080,270,110,'cut',k); x.text('was landslides',1086,330,46,'txt',k,'l','b',sh=1); x.text('Each pile: 1 million cubic yards',870,848,32,'mut',1,'c','m',sh=1)
        page(x,a,f)
    a=on(t,q,4,5)
    if a>0:
        def f():
            u=t-b[4]; L=q[4][1]-b[4]; m=ss((u-.2)/(L*.80)); paint(x,sky('dusk')); Y=760; s=24; X1=mix(60,560,m); X2=mix(1700,1200,m); l0,l1=X1+9.6*s,X2-9.6*s; br=ss((m-.80)/.19); l0,l1=mix(l0,878,br),mix(l1,882,br); x.poly([(-10,330),(400,300),(900,340),(1400,300),(W+10,330),(W+10,H),(-10,H)],'#6f4030',.8); x.rect(0,Y,W,H,'clay'); 
            if l1-l0>16: x.poly([(l0,Y),(l0+min(30,(l1-l0)/3),560),(l0+min(80,(l1-l0)/2.2),470),(l1-min(80,(l1-l0)/2.2),470),(l1-min(30,(l1-l0)/3),560),(l1,Y)],'clay',1,stroke='#f3d9a8',w=3)
            rail(x,0,X1+60,Y,s*.8); rail(x,X2-60,W,Y,s*.8); ph=.5+.5*math.sin(t*4); done=m>.97; shovel2(x,X1,Y,s,.75 if done else ph,num='222',full=done); shovel2(x,X2,Y,s,.75 if done else 1-ph,num='230',flip=True,full=done); steam(x,X1-4.5*s,Y-7.9*s,13,t); steam(x,X2+4.5*s,Y-7.9*s,13,t)
            r=np.random.default_rng(int(t*9)); 
            if not done: [x.circ(l0+r.uniform(-20,40),r.uniform(480,Y),r.uniform(5,12),'#a8794f') for _ in range(9)]; [x.circ(l1-r.uniform(-20,40),r.uniform(480,Y),r.uniform(5,12),'#a8794f') for _ in range(9)]
            x.line(0,Y+66,0,Y+66,'txt',1,0); big(x,'MAY 1913',120,270,130,'steel',sg(t,b[4]+.1)); k=sg(t,fr(q,4,.76)); x.text('The two ends meet',W/2-80,440,64,'good',k,'c','b',sh=1); x.text('40 ft above the sea',W/2-80,Y+80,44,'txt',k,'c','b',sh=1)
        page(x,a,f,None)
    a=on(t,q,5)
    if a>0:
        def f():
            u=t-b[5]; cam=K3(t,(b[5]-.2,0,260,80,-14,9,760,960,480),(D,0,220,80,-6,9,700,960,480)); culebra(x,cam,t,274,BOT,.85,None,kind='somb'); x.rect(0,0,W,H,'#08111a',.28); k=sg(u,.5,.6); x.text('David Gaillard',W/2,300,96,'txt',k,'c','b',sh=1); x.text('died in December 1913',W/2,370,50,'mut',sg(u,2.2,.6),'c','sb',sh=1)
        page(x,a,f,None)
    gauge2(x,'cut')

# 12 --------------------------------------------------------------
def carib(x,t,k):
    """sketch of the sea between the islands and Panama"""
    x.rect(0,0,W,H,'#1c5a74'); r=np.random.default_rng(3)
    for i in range(60): u,v=r.random()*W,r.random()*H; x.line(u,v,u+30,v,'txt',1.6,.10)
    x.poly(smooth([(-40,760),(160,740),(330,800),(470,860),(600,840),(720,800),(860,850),(980,800),(1150,760),(1400,740),(1700,770),(1980,720),(1980,1200),(-40,1200),(-40,760)],160),'#6e7a4f',1,stroke='#e9d3a4',w=3)
    J=smooth([(560,330),(620,300),(710,305),(760,330),(700,356),(600,356),(560,330)],50); x.poly(J,'#6e7a4f',1,stroke='#e9d3a4',w=3); x.poly(smooth([(860,250),(960,215),(1130,220),(1210,262),(1140,300),(990,296),(900,300),(860,250)],50),'#6e7a4f',1,stroke='#e9d3a4',w=3); x.poly(smooth([(-40,170),(200,150),(420,190),(560,226),(420,232),(180,206),(-40,214),(-40,170)],50),'#6e7a4f',1,stroke='#e9d3a4',w=3)
    for i,(u,v) in enumerate(((1360,270),(1420,310),(1450,360),(1465,410),(1470,460),(1460,510))): x.circ(u,v,10,'#6e7a4f',1,stroke='#e9d3a4',w=2)
    B=(1560,450); x.circ(*B,15,'#6e7a4f',1,stroke='#e9d3a4',w=3); P=(690,806); x.circ(*P,13,'cut',1); x.text('Panama',P[0],P[1]+58,44,'txt',1,'c','b',sh=1); x.text('Jamaica',660,276,44,'steel',sg(k,.62,.2),'c','b',sh=1); x.text('Barbados',1560,404,44,'steel',sg(k,.42,.2),'c','b',sh=1)
    for A,ctl,k0 in((B,(1130,640),.42),((660,350),(650,560),.62)):
        g=sg(k,k0,.4); Q=[((1-v)**2*A[0]+2*v*(1-v)*ctl[0]+v*v*P[0],(1-v)**2*A[1]+2*v*(1-v)*ctl[1]+v*v*(P[1]-20)) for v in np.linspace(0,1,60)]; path(x,Q,g,'steel',6,1,[16,12],-t*30) if g>0 else None
        if g>=1:
            for j in range(3): v=(t*.12+j/3)%1; px,py=Q[int(v*59)]; ship2(x,px,py,74,flip=True)
def people(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.35:
        k=(t-b[0])/(q[0][1]-b[0]); carib(x,t,k); big(x,'40,000+',120,560,140,'txt',sg(t,b[0]+.5)); x.text('people at a time',126,618,44,'txt',sg(t,b[0]+.8),'l','b',sh=1); note(x,'Schematic map')
    a=on(t,q,1,2)
    if a>0:
        def f():
            Y=780; x.rect(0,Y,W,H,'#4a372a'); x.line(0,Y,W,Y,'#e9d3a4',4)
            for i,(X,col,s1,s2,n,st) in enumerate(((150,'gold','GOLD','White Americans',4,.18),(900,'silver','SILVER','Almost everyone else',13,.58))):
                k=sg(t,fr(q,1,st),.5); x.rect(X,250,330,Y-250,'#8a6a4a',1); x.rect(X-16,232,362,26,'#6b4a33'); x.rect(X+50,380,230,170,'#ffe2a8' if i==0 else '#dfe6e8',.92); x.rect(X+40,550,250,18,'#4a372a'); human(x,X+165,628,190,'#5b4a3a',1,False) if False else x.circ(X+165,460,40,'#5b4a3a'); x.rect(X+120,500,90,50,'#5b4a3a',1,r=12)
                big(x,s1,X+165,346,86,col,k,'c'); x.text(s2,X+(165 if i==0 else 380),856,46,'txt',k,'c','b',sh=1)
                for j in range(n): human(x,X+390+j*(46 if i else 62),Y,118,'txt' if i==0 else ('#d9c9a4','#c9b28a','#e9dcc6')[j%3],1 if i==0 else 1,False)
                f0=(t*1.3+i*.4)%1; x.circ(X+300+f0*70,560-60*math.sin(f0*math.pi)+20*f0,13,col,k,stroke='ink',w=2)
        page(x,a,f)
    a=on(t,q,2,3)
    if a>0:
        def f():
            paint(x,sky('dusk')); Y=800; x.rect(0,Y,W,H,'#4a372a'); X0,X1=200,1440; w=X1-X0; h=400; x.poly([(X0-60,Y-h),(W/2-140,Y-h-150),(X1+60,Y-h)],'#7a3626'); x.rect(X0,Y-h,w,h,'#2a3b46'); x.rect(X0-14,Y-h,14,h,'wood'); x.rect(X1,Y-h,14,h,'wood'); n=ss((t-fr(q,2,.10))/2.2)*72; k=0
            for lv in range(3):
                for j in range(12):
                    X=X0+22+j*101; Yb=Y-26-lv*122; x.rect(X,Yb,88,7,'#c9d3d6'); x.rect(X+2,Yb-9,84,9,'#e9dcc6',.9)
                    for d in range(2):
                        k+=1
                        if k<=n: yy=Yb-9-d*22; x.circ(X+12,yy-10,8,'#8a5a3f' if d==0 else '#a06a4a'); x.rect(X+20,yy-17,62,15,'#8fb3bd' if d==0 else '#6f93a0',1,r=7)
                [x.line(X0+18+j*101,Y,X0+18+j*101,Y-26-2*122-30,'#8a9ba3',5) for j in range(13)] if lv==0 else 0
            kk=sg(t,fr(q,2,.14)); big(x,f'{n:.0f} MEN',1500-20,300,110,'txt',kk,'r') if False else None; big(x,f'{int(round(n))}',1480,420,150,'cut',kk); x.text('men',1484,476,50,'txt',kk,'l','b',sh=1); g=sg(t,fr(q,2,.52),.8); x.dim(X0,Y+40,X1,Y+40,'',g); x.text('50 ft',X1+30,Y+56,54,'txt',g,'l','b',sh=1)
        page(x,a,f,None)
    a=on(t,q,3,4)
    if a>0:
        def f():
            paint(x,sky('somb')); u=t-fr(q,3,.30); x.poly([(0,620),(500,600),(900,640),(1400,590),(W,610),(W,H),(0,H)],'#3a2f2c'); boomp(x,900,620,u/3.0,4.6,3) if u>0 else None; x.rect(0,0,W,H,'#ffe2a8',.30*win(u,0,.7,.25)) if 0<u<.7 else None
            x.text('December 1908',120,240,56,'mut',sg(t,b[3]+.1),'l','b',sh=1); k=sg(t,fr(q,3,.68)); n=26
            for i in range(n): human(x,300+(i%13)*106,560+(i//13)*200,150,'txt',sg(t,fr(q,3,.66)+i*.03,.3)*.92,False)
            x.text('26 killed',W/2-20,830,0.1,'txt',0); big(x,'22 TONS',120,350,100,'cut',sg(t,fr(q,3,.22)))
        page(x,a,f,None)
    a=on(t,q,4)
    if a>0:
        def f():
            n=5609; m=int(ss((t-b[4]-.1)/3.0)*n); more=ss((t-b[5]-.2)/3.2); cols=95; dx=15.6; c.new_path()
            X0,Y0=140,400; 
            x.col('txt',.92)
            for i in range(m): X=X0+(i%cols)*dx; Y=Y0+(i//cols)*7.6; c.rectangle(X,Y,8,4.6)
            c.fill()
            if more>0:
                r=np.random.default_rng(3); x.col('mut',.5)
                for i in range(int(3600*more)):
                    X=r.random()*1700; Y=150+r.random()*730
                    if X0-14<X<X0+cols*dx+8 and Y0-10<Y<Y0+60*7.6+8 or Y<390 and X<1620: continue
                    c.rectangle(X,Y,8,4.6)
                c.fill()
            big(x,f'{m:,}',120,300,170,'txt',1); x.text('deaths in the hospital records',126,360,44,'mut',1,'l','sb',sh=1); k=sg(t,b[5]+.3); x.text('and probably many more',950,300,54,'cut',k,'l','b',sh=1)
        page(x,a,f)

# 13 --------------------------------------------------------------
def dredge(x,X,Y,s,t,a=1.):
    """floating suction dredge, s px per meter"""
    x.poly([(X-22*s,Y-2.4*s),(X+22*s,Y-2.4*s),(X+20*s,Y+2*s),(X-20*s,Y+2*s)],'#24404f',a); x.rect(X-16*s,Y-8*s,28*s,5.6*s,'#e9dcc6',a); x.rect(X-13*s,Y-11.4*s,18*s,3.4*s,'#e9dcc6',a); [x.rect(X-14*s+i*4.4*s,Y-6.6*s,2.4*s,2.2*s,'#23343d',a) for i in range(6)]; x.rect(X-6*s,Y-19*s,2.6*s,8*s,'#262d31',a); steam(x,X-5*s,Y-19*s,s*1.6,t,a)
    x.line(X+20*s,Y-14*s,X+13*s,Y-2.4*s,'steel',max(2,.7*s),a); x.line(X+20*s,Y-14*s,X+24*s,Y-2.4*s,'steel',max(2,.7*s),a)
def water(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[3]+.35:
        paint(x,sky('dusk')); s=Sec(850,790,5.0); k=ss((t-fr(q,0,.72))/2.4); lv=mix(BOT+.5,LV,k); sl=.16; xs,z=sect(x,s,190,BOT,.8,slip=sl,side=1,lvl=lv if k>0 else None,t=t); Y=s.Y(lv)
        kk=sg(t,fr(q,0,.22))*(1-sg(t,b[1]-.1)); panel(x,96,170,640,150,.8,kk); card(x,130,232,'CHIEF ENGINEER','George Goethals',None,kk,58); x.text('Flood it',s.X(0),Y-150,72,'#bfe0ff',sg(t,fr(q,0,.80))*(1-sg(t,b[1]-.1)),'c','b',sh=1)
        k1=win(t,b[1]+.1,b[2]+.3,.4)
        for d in(-1,1):
            for i in range(2): X=d*(20+i*5); yy=s.Y(BOT+3.4+i*6); xe=d*(HB+4+i*6); x.arrow(s.X(d*14),yy,s.X(xe)-d*6,yy,'txt',12,k1*(.7+.3*math.sin(t*4+i)))
            for i in range(2): x.arrow(s.X(d*(150+i*24)),s.Y(78-i*2)-26,s.X(d*(118+i*22)),s.Y(56)-6+10*i,'cut',14,k1*.9)
        x.text('Water pushes back',s.X(0),230,64,'#bfe0ff',sg(t,b[1]+.1)*(1-sg(t,b[2]-.1)),'c','b',sh=1); x.text('and props up the banks',s.X(0),290,44,'txt',sg(t,fr(q,1,.45))*(1-sg(t,b[2]-.1)),'c','b',sh=1)
        k2=sg(t,b[2]-.1,.4)
        if k2>0:
            X=s.X(mix(-70,14,ss((t-b[2]+.2)/2.2))); dredge(x,X,Y,6.6,t,k2); P0=(X+124,Y+8); P1=(s.X(40),s.Y(BOT+6)); g=ss((t-b[2]-1.2)/.8); 
            if g>0: x.line(*P0,mix(P0[0],P1[0],g),mix(P0[1],P1[1],g),'#8a9ba3',12); r=np.random.default_rng(2); [x.circ(P1[0]+r.uniform(-30,30),P1[1]+r.uniform(-16,16),r.uniform(5,12),'#8d6b3f',.8*g) for _ in range(14)]; [x.circ(mix(P1[0],P0[0],(i/6+t)%1),mix(P1[1],P0[1],(i/6+t)%1),5,'#8d6b3f',g) for i in range(6)]
            x.text('Floating dredge',X,Y-190,50,'steel',sg(t,b[2]+.6),'c','b',sh=1)
    a=on(t,q,3,4)
    if a>0:
        def f():
            tb=fr(q,3,.62); u=t-tb; tp=fr(q,3,.30); 
            c.save(); c.rectangle(0,0,W,430); c.clip(); x.rect(0,0,W,430,'#22404c'); x.rect(0,360,W,80,'#5a4334'); pr=ss((t-tp)/.35); x.rect(500,300,420,60,'#6b4a33'); x.rect(660,270,100,32,'#c9d3d6'); x.rect(682,252+14*pr,56,22,'cut',1,r=6); x.poly([(1050,430),(1010,330),(900,262+10*pr),(740,240+14*pr),(700,236+14*pr),(700,254+14*pr),(760,268+14*pr),(900,310),(960,430)],'#d9b08c'); x.rect(960,330,140,110,'#1a2530'); x.text('Washington',120,250,56,'txt',1,'l','b',sh=1); x.text('October 10, 1913',120,310,44,'steel',sg(t,b[3]+.1),'l','b',sh=1); x.text('President Wilson',1160,320,46,'txt',sg(t,fr(q,3,.2)),'l','b',sh=1); c.restore()
            c.save(); c.rectangle(0,430,W,H); c.clip(); paint(x,sky('dusk',760),0,60); Yw=640; Yb=830; flo=ss((u-.7)/2.4); x.rect(0,Yb,W,H,'soil'); wat(x,-10,Yw,980,Yb-Yw+4,t,1,3); wat(x,900,mix(Yb-6,Yw+1,flo),W,Yb-mix(Yb-6,Yw+1,flo)+4,t,1,3+7*win(u,.6,3.2,.5)); g=ss((u-.1)/.7); h=mix(230,34,g); 
            x.poly([(760,Yb),(880,Yb-h),(1000,Yb-h),(1130,Yb)],'#8a6a4a',1,stroke='#f3d9a8',w=3)
            if g>.4: x.poly([(870,Yw+6),(1010,Yw+10),(1180,mix(Yw+90,Yw+30,flo)),(1180,Yb),(900,Yb-20)],'#8cc4ea',.75*(1-flo))
            boomp(x,940,Yb-150,u/1.9,2.4,5); boomp(x,1010,Yb-120,(u-.15)/1.9,2.,9); x.text('Panama',120,540,56,'txt',1,'l','b',sh=1); x.text('Last dike',940,Yb-256,46,'txt',1-sg(t,tb-.1,.2),'c','b',sh=1); x.text('Lake',330,Yw+110,50,'txt',1,'c','b',sh=1); x.text('The cut',1450,Yb-100 if flo<.5 else Yw+130,50,'txt',1,'c','b',sh=1); c.restore(); x.line(0,430,W,430,'mut',4)
            k=win(t,tp+.1,tb+.2,.2); P_=[(710,300),(710,430),(710,500),(940,540),(940,Yb-240)]; path(x,smooth(P_,60),ss((t-tp-.1)/(tb-tp-.1)),'steel',7,k)
        page(x,a,f,None)
    a=on(t,q,4,5)
    if a>0:
        def f():
            cam=K3(t,(b[4]-.2,0,120,30,18,8,420,960,520),(b[5]+.4,0,120,30,10,7.5,390,960,520)); y0=215-(t-b[4])*13; culebra(x,cam,t,274,BOT,.85,LV,ships=()); crane3(x,cam,4,y0,LV); k=sg(t,b[4]+.2); big(x,'JANUARY 7, 1914',120,270,110,'steel',k); x.text('First trip all the way through',126,328,46,'txt',sg(t,b[4]+.9),'l','b',sh=1); p=cam.p1(4,y0-10,LV+18); x.lab(p[0],p[1],p[0]+230,p[1]-90,'Old French crane boat',sg(t,fr(q,4,.25)),size=48)
        page(x,a,f,None)
    a=on(t,q,5,6)
    if a>0:
        def f():
            cam=K3(t,(b[5]-.2,440,-20,14,-40,15,290,900,600),(b[6]+.4,470,-20,14,-30,14,280,900,600)); backdrop(x,cam); X=CP*1.25+(t-b[5])*10; locks(x,cam,t,near=(1,1,1),far=(1,0,1),ships=(('n',X,None,dict(kind='old',Ln=150,B=9)),),go={('n',2):1.,('n',1):0.},mules=((X+90,-YO-3),(X-70,-YO-3),(X+90,-CW+2),(X-70,-CW+2)))
            k=sg(t,b[5]+.2); big(x,'AUGUST 15, 1914',120,270,110,'steel',k); x.text('SS Ancon makes the official trip',126,328,46,'txt',sg(t,b[5]+.9),'l','b',sh=1); paper(x,1000,170,560,330,['WAR IN EUROPE'],'AUGUST 1914',sg(t,fr(q,5,.45),.35),.05)
        page(x,a,f,None)
    a=on(t,q,6)
    if a>0:
        def f():
            sl=ss((t-fr(q,6,.30))/2.6); cam=K3(t,(b[6]-.2,20,150,40,14,9,470,960,520),(D,30,130,40,8,8.5,430,960,520)); culebra(x,cam,t,240,BOT,.85,LV,slip=1.35*sl,side=1,ships=((-4,520,dict(d=-1,kind='old',Ln=130,B=8)),)); k=sg(t,b[6]+.3); big(x,'1915',120,280,150,'steel',k); k=sg(t,fr(q,6,.62)); big(x,'CLOSED',W/2+350,330,170,'cut',k,'c'); x.text('for months',W/2+350,392,50,'txt',k,'c','b',sh=1)
        page(x,a,f,None)
    gauge2(x,'gatun' if b[5]<=t<b[6] else 'cut',1-win(t,b[3]-.1,b[4]+.3,.3)*.999)
def crane3(x,cam,X,Y,z):
    """low barge with a crane"""
    L=[]
    for x0,x1,y0,y1,z0,z1,cc in((X-7,X+7,Y-26,Y+26,z,z+3.4,'#24404f'),(X-5,X+5,Y+4,Y+20,z+3.4,z+8,'#e9dcc6')): L+=boxq(x0,x1,y0,y1,z0,z1,cc,cam)
    quads(x,cam,L); s=cam.sc((X,Y,z)); w=max(2,.7*s); A=(X,Y-10,z+3.4); B=(X,Y-22,z+30)
    for e in(-4,4): l3(x,cam,(X+e,Y-10,z+3.4),B,'steel',w)
    l3(x,cam,(X,Y+2,z+14),B,'steel',w*.7); l3(x,cam,(X-3,Y+2,z+3.4),(X,Y+2,z+14),'steel',w); l3(x,cam,(X+3,Y+2,z+3.4),(X,Y+2,z+14),'steel',w); l3(x,cam,B,(X,Y-22,z+12),'#e9eef0',w*.4); quads(x,cam,boxq(X-1.6,X+1.6,Y+10,Y+13,z+8,z+17,'#262d31',cam)); p=cam.p1(X,Y+11.5,z+17); steam(x,p[0],p[1],s*1.4,0.3)

# 14 --------------------------------------------------------------
def trip(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; e=[c_[1] for c_ in q]
    if t<b[4]+.35:
        # camera window on the long profile, and the ship's way through it
        W0=PchipInterpolator([0,b[1]-.3,b[1]+1.4,b[2]-.3,b[2]+1.2,b[3]-.4,b[3]+.9,fr(q,3,.36),fr(q,3,.62),b[4]+1],[0,0,5.6,5.8,8,20,28,39.5,39.7,39.9]); W1=PchipInterpolator([0,b[1]-.3,b[1]+1.4,b[2]-.3,b[2]+1.2,b[3]-.4,b[3]+.9,fr(q,3,.36),fr(q,3,.62),b[4]+1],[50,50,9.,9.2,20,32,42,44.3,44.5,44.7]); m0,m1=float(W0(t)),float(W1(t)); vz=float(np.interp(m1-m0,[3.4,14,50],[3.2,2.7,2.1])); p=Prof(m0,m1,0,W,float(np.interp(m1-m0,[3.4,14,50],[700,690,640])),vz)
        L=(GL[1]-GL[0])/3; T1=b[1]+1.4; T2=b[2]+.2; dT=(T2-T1)/3
        K_=[(0,1.2,0),(b[1]-.2,2.4,0),(b[1]+1.0,6.1,0)]
        for i in range(3): K_+=[(T1+i*dT,GL[0]+(i+.5)*L,28.3*i),(T1+(i+.62)*dT,GL[0]+(i+.5)*L+.001*(i+1),28.3*(i+1))]
        K_+=[(T2+.1,GL[1]+.25,85),(b[2]+1.4,12.5,85),(b[3]-.3,27,85),(fr(q,3,.22),36.4,85),(fr(q,3,.36),PM+.38,85),(fr(q,3,.48),PM+.381,54),(fr(q,3,.60),MF[0]+.17,54),(fr(q,3,.68),MF[0]+.171,27),(fr(q,3,.74),MF[0]+.52,27),(fr(q,3,.82),MF[0]+.521,0),(b[4]+1,44.5,0)]
        kt=[k[0] for k in K_]; m=float(np.interp(t,kt,[k[1] for k in K_])); v=float(np.interp(t,kt,[k[2] for k in K_])); gi=-1 if m<GL[0] else min(3,int((m-GL[0])/L)); glv=[v if i==gi else 28.33*i if i>gi and t>b[1]-.5 else 28.33*(i+1) for i in range(3)]; md=(MF[0]+MF[1])/2; pmlv=v if PM<m<PM+.8 else 85 if m<=PM else 54; mfl=(v if MF[0]<m<md else 54 if m<=MF[0] else 27,v if md<=m<MF[1] else 27 if m<md else 0)
        paint(x,sky('dusk')); longprof(x,t,p,ghost=.8,trees=1.,glv=glv,pmlv=pmlv,mflv=mfl); px=p.X(1)-p.X(0)
        if px>250:      # lock walls behind the water
            for m0_,m1_,lo_,hi_ in [(GL[0]+i*L,GL[0]+(i+1)*L,glv[i],28.33*(i+1)+15) for i in range(3)]+[(PM,PM+.8,pmlv,100),(MF[0],md,mfl[0],68),(md,MF[1],mfl[1],41)]: x.rect(p.X(m0_),p.Y(hi_),p.X(m1_)-p.X(m0_),p.Y(lo_)-p.Y(hi_),'#8f887b'); x.rect(p.X(m0_),p.Y(hi_),p.X(m1_)-p.X(m0_),8,'#cfc4b1'); Ls=max(.24,min(2.4,150/px)) if px<200 else .30; ship2(x,p.X(m),p.Y(v),px*Ls)
        if m0>4 and m1<12 and m<GL[1]-.06:   # mules
            for d in(-1,1): X=p.X(m)+d*px*.17; mm_=p.m0+(X-p.X0)/(p.X1-p.X0)*(p.m1-p.m0); Yt=p.Y(28.33*min(3,max(1,math.floor((mm_-GL[0])/L)+1))+15); x.rect(X-26,Yt-18,52,18,'#8a9ba3',1,r=3); x.rect(X-26,Yt-32,18,14,'steel'); x.rect(X+8,Yt-32,18,14,'steel'); x.line(X,Yt-10,p.X(m)+d*px*.10,p.Y(v)-px*.02,'#e9eef0',3)
            x.text('Mules',p.X(m)+px*.17+60,p.Y(28.3*min(3,max(1,int((m-GL[0])/L)+1))+16)-34,48,'steel',win(t,fr(q,1,.45),b[2],.3),'l','b',sh=1); big(x,'+28 ft each',120,290,110,'#bfe0ff',win(t,fr(q,1,.14),b[2]+.2,.4)) 
        k=win(t,b[0]-.3,b[1]+.3,.5)
        for mm,s_ in((7.2,'Gatun'),(19,'Gatun Lake'),(35.4,'Culebra Cut'),(43.6,'Two more locks')): x.text(s_,p.X(mm)+(20 if mm<9 else 0),p.Y(85)-150 if mm!=35.4 else p.Y(330)-60 if p.Y(330)>190 else 200,42,'txt',k*sg(t,.8+mm*.03),'c','b',sh=1)
        x.text('A drowned forest',W/2,770,58,'#d9c9a4',win(t,fr(q,2,.55),b[3]+.2,.4),'c','b',sh=1); x.text('Culebra Cut',p.X(36),p.Y(85)-160,54,'txt',win(t,b[3]+.2,fr(q,3,.40),.3),'c','b',sh=1); x.text('Pacific',1500,p.Y(0)-90,60,'#bfe0ff',sg(t,fr(q,3,.80)),'c','b',sh=1); note(x,'Schematic, heights exaggerated')
    a=on(t,q,4,5)
    if a>0:
        def f():
            u=t-b[4]; p=Prof(0,50,0,W,650,2.0); paint(x,sky('dusk')); longprof(x,t,p,ghost=.6); k=sg(t,fr(q,4,.20)); big(x,'52 MILLION GALLONS',120,270,130,'#bfe0ff',k); x.text('of fresh water, for every trip',126,328,46,'txt',k,'l','b',sh=1)
            for d in(-1,1):
                P_=smooth([(p.X(7.9),p.Y(80)),(p.X(7.1),p.Y(52)),(p.X(6.6),p.Y(20)),(p.X(4.4),p.Y(-6)),(p.X(1),p.Y(-8))],60) if d<0 else smooth([(p.X(40.1),p.Y(80)),(p.X(41),p.Y(56)),(p.X(42.3),p.Y(34)),(p.X(43.2),p.Y(4)),(p.X(45.5),p.Y(-8)),(p.X(49),p.Y(-8))],60); 
                for i in range(14): f0=(t*.35+i/14)%1; X,Y=P_[int(f0*59)]; x.circ(X,Y,10,'#e6f3fb',.95*win(f0,0,1,.12))
            rn=sg(t,fr(q,4,.72)); r=np.random.default_rng(2)
            for i in range(80): X=p.X(9+31*r.random()); Y=360+(r.random()*110+t*420)%110; x.line(X,Y,X-6,Y+28,'#9fd0ff',4,.8*rn)
            x.text('Only rain fills it up again',p.X(24),770,54,'#bfe0ff',rn,'c','b',sh=1); note(x,'Schematic, heights exaggerated')
        page(x,a,f,None)
    a=on(t,q,5)
    if a>0:
        def f():
            u=t-b[5]; dr=ss((t-b[5]-.3)/2.4); paint(x,sky('dusk',700)); x.circ(1500,270,80,'steel'); [x.line(1500+104*math.cos(i*math.pi/6+t*.2),270+104*math.sin(i*math.pi/6+t*.2),1500+136*math.cos(i*math.pi/6+t*.2),270+136*math.sin(i*math.pi/6+t*.2),'steel',8) for i in range(12)]
            n=36; m=36-14*ss((t-fr(q,5,.62))/1.3)
            for i in range(n):
                X=170+(i%12)*126; Y=560+(i//12)*82; on_=i<m-.5; ship2(x,X,Y,104,1 if on_ else .16)
            Yl=790+30*dr; x.rect(0,800,W,H,'#a8794f'); wat(x,0,Yl,W,H-Yl,t,1,3)
            for i in range(26): r=np.random.default_rng(i); X=r.random()*W; x.line(X,802,X+30*r.uniform(-1,1),802+20*dr,'#5b3a26',3,dr)
            big(x,'2023',120,290,150,'steel',sg(t,b[5]+.1)); k=sg(t,fr(q,5,.40)); big(x,f'{m:.0f}',620,290,190,'txt' if m>35 else 'cut',k); x.text('ships a day',620+x.tw('36',190,'an')+24,280,52,'txt',k,'l','b',sh=1)
        page(x,a,f,None)

# 15 --------------------------------------------------------------
def years(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; Y3=b[3]
    if t<b[2]+.3:
        dg=ss((t-b[1])/(b[2]-b[1])); cam=K3(t,(0,0,200,70,18,9,720,960,520),(b[2]+.4,0,170,66,4,8.5,620,960,520)); culebra(x,cam,t,mix(72,190,dg),mix(59,BOT+14,dg),.9,None,trains=2 if t>b[1] else 0)
    a=on(t,q,2,3)
    if a>0:
        def f():
            u=t-b[2]; pr=u/(b[3]-b[2])*24; bld=lambda i,key: 0 if i<0 or i>=27 else ss(cl(pr+{'c':0,'n':-3.,'f':-1.5}[key]-i*.78)); cam=K3(t,(b[2]-.2,430,-10,0,-44,19,420,960,560),(b[3]+.4,540,-10,0,-30,18,400,960,560)); backdrop(x,cam); locks(x,cam,t,dry=True,build=bld,gates=0,house=False)
        page(x,a,f,None)
    a=on(t,q,3,4)
    if a>0:
        def f(): fl=ss((t-fr(q,3,.40))/2.6); cam=K3(t,(b[3]-.2,0,900,100,-16,22,4700,960,540),(b[4]+.4,0,1100,100,-6,23,4600,960,540)); valley(x,cam,t,dam=1,lvl=fl)
        page(x,a,f,None)
    a=on(t,q,4)
    if a>0:
        def f():
            nw=t>b[5]-.1; cam=K3(t,(b[4]-.2,560,0,16,-34,12,460,1060,560),(b[5],600,0,16,-24,11,440,1060,560),(D,650,0,16,-12,11,440,1060,560)); backdrop(x,cam); X=CP*1.35+(t-b[4])*7; kw=dict(kind='old',Ln=150,B=9)
            locks(x,cam,t,near=(1,1,1),far=(1,.4,1),ships=(('n',X,None,kw),('f',CP*2.5,None,dict(kind='old',Ln=150,B=9,d=-1))) if not nw else (('n',CP*1.5+(t-b[5])*4,None,{}),('f',CP*2.5,None,dict(d=-1))),mules=((CP*1.8,-YO-3),(CP*1.2,-YO-3),(CP*1.8,-CW+2)))
            k=win(t,fr(q,4,.36),b[5]+.1,.4); panel(x,1010,310,640,190,.85,k); big(x,'$375 MILLION',1040,410,96,'good',k); x.text('less than the 1907 estimate',1044,464,38,'txt',k,'l','sb',sh=1)
            k=sg(t,fr(q,5,.50)); panel(x,1010,310,640,190,.85,k); big(x,'13,000+ SHIPS',1040,410,96,'#bfe0ff',k); x.text('every year',1044,464,38,'txt',k,'l','sb',sh=1)
        page(x,a,f,None)
    ev=[('1904','Americans begin',b[1]),('Aug 1909','First concrete',b[2]),('June 1913','The lake rises',b[3]),('Aug 1914','Opening',b[4]),('Dec 1999','Panama takes over',b[5])]; X0,X1,Y=170,1690,190; x.rect(0,140,W,150,'#08131d',.5); x.line(X0,Y,X1,Y,'mut',4,.5); g=cl(sum(sg(t,e_[2],.5) for e_ in ev)-1,0,4); x.line(X0,Y,mix(X0,X1,g/4),Y,'cut',6) if g>0 else 0
    for i,(d,s_,st) in enumerate(ev): k=sg(t,st,.4); xx=mix(X0,X1,i/4); al='l' if i==0 else 'r' if i==4 else 'c'; xt=xx-30 if i==0 else xx+30 if i==4 else xx; x.circ(xx,Y,13,'cut' if k>.5 else '#42545e'); x.text(d,xt,Y+48,38,'txt',k,al,'b',sh=1); x.text(s_,xt,Y+82,28,'#dfe6e8',k,al,'sb',sh=1)

# 16 --------------------------------------------------------------
def ending(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]; c=x.c; m1=fr(q,1,.52)
    if t<m1+.3:
        cam=K3(t,(0,0,320,56,20,9,900,960,500),(m1+.3,0,240,46,8,8,640,960,500)); culebra(x,cam,t,274,BOT,.8,LV,ships=((0,420-t*16,dict(d=-1)),))
        x.text('Room to lie down',120,250,60,'txt',win(t,b[1]+.1,m1+.3,.3),'l','b',sh=1)
    a=sg(t,m1-.1,.5)*(t<b[2]+.4)
    if a>0:
        def f(): cam=K3(t,(m1-.2,0,900,100,-20,22,4600,960,540),(b[2]+.4,0,1200,100,-10,23,4600,960,540)); valley(x,cam,t,dam=1,lvl=1); x.text('A river turned into a road',120,250,60,'txt',sg(t,m1+.2),'l','b',sh=1)
        page(x,a,f,None)
    a=sg(t,b[2]-.1,.6)
    if a>0:
        def f():
            cam=K3(t,(b[2]-.2,520,0,14,-46,13,560,960,560),(b[3],560,0,14,-36,12,520,960,560),(b[3]+1.6,560,0,14,-34,12,600,560,700),(D,600,0,14,-22,12,620,560,700)); backdrop(x,cam,'night'); X=CP*1.5+(t-b[2])*3; locks(x,cam,t,near=(0,mix(.2,1,ss((t-b[2])/9)),1),far=(1,1,1),ships=(('n',CP*1.52,None,{}),('f',CP*2.5,None,dict(d=-1))),kind='night',mules=((CP*1.86,-YO-3),(CP*1.14,-YO-3),(CP*1.86,-CW+2)))
            streaks_(x,t,.5*win(t,b[2]+.4,b[3]+.6,.6),600)
        page(x,a,f,None)
    k=sg(t,b[3]+.2,.6)
    if k>0:
        x.rect(0,0,W,H,'ink',.40*k); x.text('WHAT SHOULD WE CUT NEXT?',740,250,96,'txt',k,'l','an',sh=.8); x.text('Tell me in the comments',744,316,50,'cut',sg(t,b[3]+1.6),'l','b',sh=1); kk=sg(t,e+.4,.6)
        if kk>0: x.rect(740,400,620,349,'#0b1722',.7*kk,stroke='txt',lw=3,r=12,sa=.5*kk); x.circ(1550,574,120,'#0b1722',.7*kk,stroke='txt',w=3); x.text('Next video',1050,590,34,'mut',.8*kk,'c','sb'); x.text('Subscribe',1550,586,34,'mut',.8*kk,'c','sb')
