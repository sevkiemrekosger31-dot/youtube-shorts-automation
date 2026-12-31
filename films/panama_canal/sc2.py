from kit import *
from sc1 import lens
# 6 ---------------------------------------------------------------
DAMP=[(-1300,15),(-200,85),(-50,105),(50,105),(200,85),(1300,15)]
def damsec(x,X0,Y0,s,v=1.,k=1.,a=1.,lake=1.,t=0.,mud=255,toes=1.,core=1.,slip=0.,ground_=True,top=105,crest=1.,rocky=True):
    """the dam along the river, lake on the left. s px per foot, v height stretch. core, toes, crest: how much is built"""
    c=x.c; X=lambda u:X0+u*s; Y=lambda f:Y0-f*s*v
    if ground_:
        x.rect(0,Y(15),W,H,'#8a7355',a); dirt(x,0,Y(15),W,(mud+15)*s*v,'mud',a,5,150); x.rect(0,Y(-mud),W,H,'#4c4346',a); r=np.random.default_rng(6)
        if rocky:
            for i in range(70): u,w=r.random()*W,Y(-mud)+8+r.random()*max(10,H-Y(-mud)); L=18+30*r.random(); x.line(u,w,u+L,w-L*.4,'ink',2,.3*a)
            x.line(0,Y(-mud),W,Y(-mud),'#8b857b',3,a)
    g=lambda P_:[(X(u),Y(f)) for u,f in P_]
    if lake>0: wat(x,-10,Y(mix(15,85,lake)),X(mix(-1300,-200,lake))+10,(mix(15,85,lake)-15)*s*v,t,a)
    if toes>0:
        for d in(-1,1):
            q=slip if d<0 else 0; T=[(d*990,15),(d*(630+30*(1-toes)),15+45*toes*(1-.62*q)),(d*(570-30*(1-toes)),15+45*toes*(1-.62*q)),(d*330,15)]; x.poly(g(T),'rock',a); r=np.random.default_rng(3+d)
            for i in range(60):
                u=r.uniform(330,990); h=np.interp(abs(u),[330,570,630,990],[15,15+45*toes*(1-.62*q),15+45*toes*(1-.62*q),15]); f=15+r.random()*max(0,h-17); w=r.uniform(16,34)*s*1.0; x.poly([(X(d*u)-w/2,Y(f)),(X(d*u),Y(f)-w*.42),(X(d*u)+w/2,Y(f)-w*.1),(X(d*u)+w*.2,Y(f)+w*.35)],'#a19a8e',.8*a,stroke='#5f5a52',w=1.2)
    if core>0:
        h=mix(15,60,cl(core)); wd=mix(330,570,cl(core)); C_1=[(-330,15),(-wd,h),(wd,h),(330,15)]; x.poly(g(C_1),'#b7925c',a)
        for i in range(1,6):
            f=15+(h-15)*i/6; w=mix(330,wd,i/6); x.line(X(-w+8),Y(f),X(w-8),Y(f),'#8d6b3f',2,.7*a)
    if crest>0 and core>=1: 
        top=[(-1300,15),(-200*1.0-430*(1-crest),mix(60,85,crest)),(-50-500*(1-crest),mix(60,105,crest)),(50+500*(1-crest),mix(60,105,crest)),(200+430*(1-crest),mix(60,85,crest)),(1300,15),(990,15),(600,60),(-600,60),(-990,15)]; x.poly(g(top),'#a27c4e',a)
        x.poly(g([(-1300,15),(-200-430*(1-crest),mix(60,85,crest)),(-50-500*(1-crest),mix(60,105,crest)),(50+500*(1-crest),mix(60,105,crest)),(200+430*(1-crest),mix(60,85,crest)),(1300,15)]),None,stroke='#f3d9a8',w=4,close=False,sa=a)
    return X,Y
def damtrees(x,X,Y,s,a=1.,seed=4):
    r=np.random.default_rng(seed)
    for i in range(34):
        u=r.uniform(320,1500) ; f=np.interp(u,[200,1300,3000],[85,15,15]); h=r.uniform(20,40)*max(s,.5); px,py=X(u),Y(f); x.circ(px,py-h*.5,h*.6,'#3f5f41',a); x.circ(px-h*.16,py-h*.7,h*.36,'#5f7f48',a)
def paper(x,X,Y,w,h,head,sub,k=1.,ang=-.06):
    if k<=0: return
    c=x.c; c.save(); c.translate(X+w/2,Y+h/2); c.rotate(ang); z=mix(1.25,1,k); c.scale(z,z); x.rect(-w/2,-h/2,w,h,'#efe4cb',k,r=4); x.text(sub,0,-h/2+44,28,'#5b4a3a',k,'c','sb'); x.line(-w/2+24,-h/2+60,w/2-24,-h/2+60,'#5b4a3a',2,k); 
    for i,s_ in enumerate(head): x.text(s_,0,-h/2+136+i*78,72,'#1a1512',k,'c','an')
    y0=-h/2+136+(len(head)-1)*78+34
    for j in range(2):
        yy=y0
        while yy<h/2-22: x.rect(-w/2+30+j*(w/2-10),yy,w/2-50,6,'#b9ab8f',k); yy+=17
    c.restore()
def dam(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[2]+.35:
        paint(x,sky('dusk',700)); k=ss((t-.6)/2.4); X,Y=damsec(x,870,660,.60,1.,t=t,mud=255,rocky=False); 
        aa=1-ss((t-b[0]-.2)/2.2)
        if aa>0: # the grass hill before the slice
            P_=[(X(u),Y(f)) for u,f in DAMP]; w0=X(mix(1500,-1500,1-aa)) ; c.save(); c.rectangle(-10,0,w0+10,H); c.clip(); x.poly([(0,Y(15)),*P_,(W,Y(15)),(W,H),(0,H)],'#5f7a4d'); wat(x,-10,Y(85),X(-200)+10,70*.6,t); x.poly([(-10,Y(15)),(X(-1300),Y(15)),(X(-200),Y(85)),(X(-200),H),(-10,H)],'#5f7a4d'); wat(x,-10,Y(85),X(-240)+10,44,t); c.restore(); x.line(w0,240,w0,880,'cut',6,1)
        damtrees(x,X,Y,.60); [human(x,X(u),Y(105),12,helmet=False) for u in(-20,0,26)]; ship2(x,X(-1050),Y(85),84)
        x.text('Lake',120,Y(85)-26,44,'#bfe0ff',1,'l','b',sh=1); x.text('Gatun Dam',X(0),Y(105)-150,64,'txt',sg(t,b[0]+2.2)*(1-sg(t,b[1]-.1)),'c','b',sh=1); x.text('drawn in its real proportions',X(0),Y(105)-104,38,'mut',sg(t,b[0]+2.6)*(1-sg(t,b[1]-.1)),'c','sb',sh=1)
        g=sg(t,fr(q,1,.10),1.2); x.dim(X(-1300),Y(15)+70,X(1300),Y(15)+70,'about half a mile',g,size=64,off=-74); g=sg(t,fr(q,1,.62),.6); x.dim(X(-50),Y(105)-34,X(50),Y(105)-34,'',g); big(x,'100 ft',X(0),Y(105)-70,72,'txt',sg(g,.4,.5),'c')
    a=on(t,q,2,4)
    if a>0:
        def f():
            paint(x,sky('dusk',600)); nk=ss((t-fr(q,3,.44))/1.6); X,Y=damsec(x,870,430,.60,1.35,t=t); damtrees(x,X,Y,.60)
            k=sg(t,fr(q,2,.45),.6)*(1-sg(t,b[3]-.1)); x.dim(X(330),Y(5),X(330),Y(-255),'',k,col='txt'); big(x,'200+ ft',X(330)+30,Y(-120),100,'txt',k); x.text('of mud and clay',X(330)+34,Y(-120)+48,42,'steel',k,'l','b',sh=1); x.text('Rock, far below',120,Y(-255)+52,42,'mut',k,'l','sb',sh=1)
            u=t-b[3]
            if u>-.1:   # the way of the water
                P_=smooth([(X(-1330),Y(15)),(X(-1180),Y(-70)),(X(-700),Y(-128)),(X(0),Y(-146)),(X(700),Y(-128)),(X(1180),Y(-70)),(X(1330),Y(17))],120); m=ss((u-.1)/(q[3][1]-b[3])); n=int(119*m)+1
                for i in range(n):
                    if (i//3)%2==0: x.circ(*P_[i],mix(9,3,i/119),mixc(hx('#58b0ff'),hx('#8fb3bd'),i/119),mix(1,.45,i/119))
                x.circ(*P_[n-1],15*mix(1,.45,m),'#bfe6ff'); x.text('A long way under',X(0),Y(-190)+20,54,'#bfe0ff',sg(t,fr(q,3,.45)),'c','b',sh=1); x.text('almost nothing gets through',X(0),Y(-190)+72,40,'good',sg(t,fr(q,3,.80)),'c','b',sh=1)
            note(x,'Heights slightly exaggerated')
        page(x,a,f,None)
    a=on(t,q,4,7)
    if a>0:
        def f():
            paint(x,sky('dusk',560)); tk=ss((t-b[4]-.1)/(q[4][1]-b[4])); co=cl((t-fr(q,5,.10))/(q[5][1]-b[5])*1.15); cr=ss((t-q[5][1]+.2)/1.2); sl=ss((t-fr(q,6,.12))/1.6); X,Y=damsec(x,870,640,.78,3.,t=t,mud=60,toes=max(.02,tk),core=ss(co)*.98 if co<1 else 1.,crest=0,lake=0,slip=sl)
            for d in(-1,1):   # trains on the rock ridges
                yy=Y(15+45*tk); 
                if tk>.2 and t<b[6]: rail(x,X(d*600)-56,X(d*600)+56,yy-2,5); cars2(x,X(d*600)+58*0+50,yy-2,5,1,t=t,engine=False)
            r=np.random.default_rng(2)
            if tk<1:
                for i in range(40): f0=(r.random()+t*1.3)%1; d=1 if i%2 else -1; x.circ(X(d*(600+(r.random()-.5)*300*f0)),mix(Y(80),Y(15+45*tk),f0),4+6*r.random(),'rock',.9)
            x.text('Rock and earth',X(-600),Y(60)-60,46,'txt',win(t,fr(q,4,.45),b[5]+.2),'c','b',sh=1); x.text('Rock and earth',X(600),Y(60)-60,46,'txt',win(t,fr(q,4,.45),b[5]+.2),'c','b',sh=1)
            k=sg(t,b[5]+.1,.4)*(1-sg(t,b[6]-.1))
            if k>0:
                h=mix(15,60,ss(co)); wat(x,X(-330-240*ss(co)*.95),Y(h)-16,(660+480*ss(co)*.95)*.78,18,t,.9*k,2,'#8d7a58','#6d5a3c'); 
                for d in(-1,1):
                    Xp=X(d*545); Yp=Y(60)-58; x.line(X(d*1180),Y(15)-20,X(d*700),Yp,'#4a565d',26,k); x.line(X(d*700),Yp,Xp-d*20,Yp,'#4a565d',26,k); x.line(X(d*1180),Y(15)-20,X(d*700),Yp-6,'#8a9ba3',5,k)
                    for i in range(16): f0=((i/16)+t*1.5)%1; u=f0; px=Xp-d*(20+120*u); py=Yp+ (Y(h)-Yp-10)*u*u; x.circ(px,py,13-3*u,'#8d6b3f',.9*k)
                x.text('Mud and clay',X(0),Y(60)-130,50,'steel',k,'c','b',sh=1); x.text('pumped in with water',X(0),Y(60)-84,38,'txt',k,'c','sb',sh=1); 
                kk=sg(t,fr(q,5,.62),.5)*k
                if kk>0:
                    def g():
                        rr=np.random.default_rng(5); 
                        for i in range(24): u,v=1420+(rr.random()-.5)*380,330+(rr.random()-.5)*380; x.circ(u,v,26+20*rr.random(),'#c9a36c',1,stroke='#7d5638',w=3)
                        m=ss((t-fr(q,5,.72))/1.4)
                        for i in range(330): u,v=1420+(rr.random()-.5)*380,330+(rr.random()-.5)*380; x.circ(u,v-(1-m)*200*rr.random(),6+3*rr.random(),'#6f4030',m)
                    lens(x,1420,330,170*eo(kk),g,1,'#2f6f8f'); x.text('Clay fills every gap',1420,548,42,'txt',kk,'c','b',sh=1)
            if t>b[6]-.1:
                k=sg(t,fr(q,6,.10),.4); x.arrow(X(-600),Y(60)-90,X(-600),Y(60)+40*sl,'cut',18,k); big(x,'1908',120,280,140,'steel',k); paper(x,1010,170,600,360,['DAM GIVES WAY?'],'CABLE FROM PANAMA',sg(t,fr(q,6,.52),.35)) 
            note(x,'Heights exaggerated')
        page(x,a,f,None)
    a=on(t,q,7)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#6e7a4f'); r=np.random.default_rng(5)
            for i in range(130): u,v=r.random()*W,r.random()*H; x.circ(u,v,12+16*r.random(),'#566343',.7); 
            wat(x,0,120,W,270,t,1,0,'#2f8fc4','#2f7fb0',False); s=1520/7700; X0,Yc=200,470; wd=2640*s*.5
            P_=[(X0-20,Yc-110),(X0+300,Yc-140),(X0+800,Yc-128),(X0+1300,Yc-140),(X0+1540,Yc-100),(X0+1530,Yc+90),(X0+1200,Yc+130),(X0+700,Yc+140),(X0+200,Yc+120),(X0-10,Yc+80)]; x.poly(smooth(P_+[P_[0]],120),'#a27c4e',1,stroke='#f3d9a8',w=4); x.line(X0-10,Yc,X0+1530,Yc,'#d9b377',10); x.text('Lake',860,250,64,'#e6f3fb',1,'c','b',sh=1)
            g=sg(t,fr(q,7,.62),.9); x.dim(X0,Yc+220,X0+1520,Yc+220,'almost 1.5 miles',g,size=68,off=-76); k=sg(t,b[7]+.1,.4); XX=X0+560; rr=100*s; x.circ(XX,Yc-108,max(6,rr),'cut',k); x.circ(XX,Yc-108,48+6*math.sin(t*6),None,k,stroke='cut',w=6); x.lab(XX+44,Yc-90,XX+150,Yc-26,'The slide: about 200 ft',sg(t,fr(q,7,.22)),size=54,dot=False); note(x,'Seen from above, schematic')
        page(x,a,f,None)
    gauge2(x,'dam')

# 7 ---------------------------------------------------------------
def wallsec(x,X,Y,s,a=1.,ang=0.,flip=False,hole=True,k=1.,water=0.,t=0.):
    """side wall, chamber face at X, floor at Y, s px per foot"""
    d=-1 if flip else 1; c=x.c; c.save()
    if ang: px,py=X,Y; c.translate(px,py); c.rotate(ang); c.translate(-px,-py)
    P_=[(X+d*w*s,Y-min(h,81*k)*s) for w,h in WALLP]; x.poly(P_,'cut',a); x.hatch(P_,gap=14,a=.55*a); x.poly(P_,None,stroke='txt',w=3,sa=.8*a)
    if hole: x.circ(X+d*18*s,Y-13*s,9*s,'inner',a,stroke='txt',w=3); 
    if hole and water>0: c.save(); c.new_path(); c.arc(X+d*18*s,Y-13*s,9*s-3,0,6.3); c.clip(); wat(x,X+d*18*s-9*s,Y-13*s+9*s-18*s*water,18*s,18*s,t); c.restore(); c.new_path()
    c.restore()
def dirtfill(x,X,Y,s,a=1.,flip=False,W1=None):
    d=-1 if flip else 1; P_=[(X+d*w*s,Y-h*s) for w,h in WALLP[2:]]; X1=(W+20) if d>0 else -20; x.poly([(P_[0][0],Y-77*s),(X1,Y-77*s),(X1,H+20),(P_[-1][0],H+20),(P_[-1][0],Y)]+P_[::-1][1:-1]+[(P_[0][0],Y-77*s)],'soil',a); r=np.random.default_rng(4)
    for i in range(130):
        u=r.uniform(50,190); f=r.uniform(-20,74); 
        if u>np.interp(f,[0,18,28,38,50,62,81],[52,46,40,32,24,16,9]): x.line(X+d*u*s,Y-f*s,X+d*(u+r.uniform(2,7))*s,Y-f*s,'ink',2,.25*a)
def lockends(x,X,Y,s,lv1,lv2,t,a=1.,ship=None,gap=11,cul=0.,house=True,holes=True):
    """both chambers seen end on. X = middle, Y = floor, s px per foot; lv in feet over the floor"""
    x.rect(0,Y-77*s,W,H,'soil',a); 
    x.rect(X-(30+110)*s,Y-81*s-200,(280)*s,81*s+200,None) if False else None
    for d,lv in((-1,lv1),(1,lv2)):
        x0=X+d*30*s if d>0 else X-140*s; x.rect(x0,Y-81*s,110*s,81*s,'#1d3441',a); wat(x,x0,Y-lv*s,110*s,lv*s,t,a,2)
        if ship and d==ship[0]: endship(x,X+d*85*s,Y-lv*s,s,a)
    x.conc(X-190*s,Y,380*s,14*s,a,gap)
    for d in(-1,1): wallsec(x,X+d*140*s,Y,s,a,flip=d<0,hole=False)
    x.conc(X-30*s,Y-81*s,60*s,81*s,a,gap)
    for u in(0,-158,158): x.circ(X+u*s,Y-13*s,9*s,mixc(hx('#1a2530'),hx('#3f97d6'),cul),a,stroke='txt',w=2)
    for i in range(3): x.rect(X-9*s,Y-(40+i*13)*s,18*s,9*s,'inner',a,stroke='txt',lw=1.5)
    for d in(-1,1):
        for i in range(5): x.rect(X+d*(45+i*20)*s-2*s,Y,4*s,8*s,mixc(hx('#1a2530'),hx('#3f97d6'),cul),a)
        x.rect(X+(30 if d>0 else -140)*s,Y+6*s,110*s,5*s,mixc(hx('#1a2530'),hx('#3f97d6'),cul),a)
def endship(x,X,Yw,s,a=1.):
    """steamer seen from the front, 60 ft wide"""
    x.poly([(X-30*s,Yw-26*s),(X-29*s,Yw+22*s),(X-20*s,Yw+30*s),(X+20*s,Yw+30*s),(X+29*s,Yw+22*s),(X+30*s,Yw-26*s)],'#24404f',a,stroke='#8a9ba3',w=1.5); x.poly([(X-29.4*s,Yw),(X-29*s,Yw+22*s),(X-20*s,Yw+30*s),(X+20*s,Yw+30*s),(X+29*s,Yw+22*s),(X+29.4*s,Yw)],'#8f3a2a',.9*a); x.rect(X-22*s,Yw-40*s,44*s,14*s,'#e9dcc6',a); x.rect(X-15*s,Yw-52*s,30*s,12*s,'#e9dcc6',a); [x.rect(X-13*s+i*7*s,Yw-49*s,5*s,4*s,'#23343d',a) for i in range(4)]; x.rect(X-5*s,Yw-84*s,10*s,32*s,'#d98a3a',a); x.line(X,Yw-26*s,X,Yw-110*s,'#c9a36c',max(1.5,.9*s),a)
def walls(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.35:
        cam=K3(t,(0,520,-20,0,-52,20,640,960,520),(b[1]+.4,500,-20,0,-40,21,520,960,520)); backdrop(x,cam); locks(x,cam,t,dry=True,ships=(),near=(1,1,1),far=(1,1,1),go={(k,i):1. for k in 'nf' for i in range(4)},mules=())
        g=sg(t,fr(q,0,.52),.9); z=flo(1)+.5; A,B=cam.p1(CP+36,-LY-6,z),cam.p1(CP+322,-LY-6,z); 
        if g>0: l3(x,cam,(CP+26,-LY,z),(CP+26+286*g,-LY,z),'txt',5); [l3(x,cam,(u,-LY-6,z),(u,-LY+6,z),'txt',5,g) for u in(CP+26,CP+26+286*g)]; p=cam.p1(CP+165,-LY,z); big(x,'1,000 ft',p[0]-20,p[1]-150,96,'txt',sg(g,.4,.5),'c')
        g=sg(t,fr(q,0,.80),.6); 
        if g>0: l3(x,cam,(CP+60,-YO,z),(CP+60,-YO+2*HL*g,z),'steel',6); p=cam.p1(CP+60,-YO,z); big(x,'110 ft',p[0]-10,p[1]+104,84,'steel',sg(g,.4,.5),'c')
    a=on(t,q,1,4)
    if a>0:
        def f():
            paint(x,sky('dusk')); s=6.9; X,Y=900,800; dr=ss((t-fr(q,2,.34))/1.8); u=t-b[3]; wob=.018*math.sin(u*2.6)*win(t,b[3]+.1,b[3]+3.6,.5) if u>0 else 0
            x.rect(0,Y-81*s,X,81*s,'#1d3441',.55); lv=mix(70,0,dr); wat(x,0,Y-lv*s,X,lv*s,t,1,3) if lv>.5 else None; x.rect(0,Y+10,W,H,'soil'); x.conc(-20,Y,X+50*s+20,16*s); dirtfill(x,X,Y,s); wallsec(x,X,Y,s,ang=max(-.02,-abs(wob)),hole=False); human(x,X-120,Y,5.83*s if dr>.95 else 0.01,a=1 if dr>.95 else 0); 
            x.text('Chamber',X-420,300,54,'txt',1,'c','b',sh=1); x.text('Wet earth',1390,Y-77*s-30,54,'txt',1,'c','b',sh=1)
            aa=1-sg(t,b[2]-.1); g=sg(t,fr(q,1,.40),.5)*aa; x.dim(X,Y-81*s-24,X+8*s,Y-81*s-24,'',g); big(x,'8 ft',X+4*s,Y-81*s-50,72,'txt',g,'c'); g=sg(t,fr(q,1,.66),.8)*aa; x.dim(X,Y+34,X+50*s,Y+34,'',g,col='ink'); big(x,'50 ft',X+25*s,Y-6*s,96,'txt',g,'c')
            for i in range(5): h=10+i*14; L=60+(4-i)*34; bx_=X+(np.interp(h,[0,18,28,38,50,62,81],[50,45,39,31,23,15,8]))*s; x.arrow(bx_+30+L+8*math.sin(t*4),Y-h*s,bx_+24,Y-h*s,'cut' if False else '#fff4e2',13,sg(t,fr(q,2,.55)+i*.08,.4))
            k=sg(t,b[3]+.1,.4); x.arrow(X+19*s,Y-52*s,X+19*s,Y-14*s,'ink',30,k); x.text('Its own weight',X-40,Y-34*s,54,'good',sg(t,fr(q,3,.45)),'r','b',sh=1); x.text('holds everything back',X-40,Y-34*s+52,42,'txt',sg(t,fr(q,3,.6)),'r','sb',sh=1)
        page(x,a,f,None)
    a=on(t,q,4,5)
    if a>0:
        def f():
            u=t-b[4]; pr=mix(4,17,cl(u/(q[4][1]-b[4]+.6))); 
            def bld(i,key):
                if i<0 or i>=27: return 0
                off={'c':0,'n':-2.4,'f':-1.2}[key]; return ss(cl(pr+off-(i-8)*.95)) if i>=8 else 1.
            Xf=cl((pr+8-.6)*36.,8*36.,26*36.); cam=Cam((Xf+40,-6,mix(4,16,cl((Xf-290)/500))),mix(-50,-30,cl(u/8)),19,300,1700,1080,520); backdrop(x,cam); locks(x,cam,t,dry=True,build=bld,gates=0,house=False)
            for key,Y0 in(('c',0.),):
                i=int(cl(pr+8-.6,8,26)); X0=i*36.; z0=flo(int(X0//CP)); z1=top_(int(X0//CP))+3
                for e in(-1,1):
                    for v in range(4): l3(x,cam,(X0+v*12,e*(CW+1.5),z0),(X0+v*12,e*(CW+1.5),z1),'steel',max(1.6,.9*cam.sc((X0,0,z0))))
                    for w in range(5): z=mix(z0,z1,w/4); l3(x,cam,(X0,e*(CW+1.5),z),(X0+36,e*(CW+1.5),z),'steel',max(1.4,.6*cam.sc((X0,0,z0))))
                for w in(0,36): l3(x,cam,(X0+w,-CW-1.5,z1),(X0+w,CW+1.5,z1),'steel',4)
                p=cam.p1(X0+18,-CW,z1); x.lab(p[0],p[1],p[0]-640,p[1]+240,'Steel mold, rolls on rails',sg(t,fr(q,4,.45)),size=52,col='steel')
            big(x,'36-FT BLOCKS',120,280,120,'txt',sg(t,fr(q,4,.18)))
        page(x,a,f,None)
    a=on(t,q,5,6)
    if a>0:
        def f():
            paint(x,sky('dusk')); s=1.62; X,Y=880,760; x.rect(0,Y-20*s,W,H,'soil'); dirt(x,0,Y-20*s,W,H,'soil',1,7,120); p=ss((t-b[5]+1)/(D-b[5]+4)); x.rect(X-190*s,Y-20*s,380*s,20*s,'#22343d'); x.conc(X-190*s,Y,380*s,14*s)
            for d,k in((-1,.75),(1,.35)): wallsec(x,X+d*140*s,Y,s,flip=d<0,hole=True,k=k+.2*p)
            x.conc(X-30*s,Y-81*s*(.55+.25*p),60*s,81*s*(.55+.25*p)); X0,X1=X-400*s,X+400*s; Yt=Y-20*s-150*s*.9
            Tw=lambda u:[(u-22*s*.6,Y-20*s),(u,Y-20*s-85*s),(u+22*s*.6,Y-20*s)]
            Yc=Y-105*s; 
            for u in(X0,X1):
                P_=Tw(u); x.poly(P_,None,stroke='steel',w=7,close=False)
                for i in range(1,5): f0=i/5; w=22*s*.6*(1-f0); yy=Y-20*s-85*s*f0; x.line(u-w,yy,u+w,yy,'steel',4)
            sag=lambda v:Yc+ 34*(1-(2*v-1)**2); PC=[(mix(X0,X1,v),sag(v)) for v in np.linspace(0,1,60)]; x.poly(PC,None,stroke='#e9eef0',w=4,close=False); x.poly([(a_,b_-14) for a_,b_ in PC],None,stroke='#e9eef0',w=3,close=False,sa=.6)
            for i in range(3):
                f0=(t*.16+i/3)%1; v=f0*2 if f0<.5 else 2-f0*2; ld=f0<.5; bx_=mix(X0+30,X1-60,v*.92); yy=sag(v*.92); hh=26+90*win(f0,.36,.56,.07); x.circ(bx_-9,yy,7,'steel'); x.circ(bx_+9,yy,7,'steel'); x.line(bx_,yy,bx_,yy+hh,'#e9eef0',3); x.poly([(bx_-22,yy+hh),(bx_+22,yy+hh),(bx_+16,yy+hh+42),(bx_-16,yy+hh+42)],'#4a565d',1,stroke='#c9d3d6',w=3); x.rect(bx_-19,yy+hh-7,38,9,'cut',1 if ld else 0)
            for i,u in enumerate((X-160*s,X-20*s,X+8*s,X+150*s,X+168*s)): human(x,u,Y-81*s*((.95 if u<X-60 else .80 if u<X+60 else .55)+.0*p)*1.0-2,5.83*s*1.9)
            big(x,'≈ 6 TONS',120,280,130,'txt',sg(t,fr(q,5,.24))); x.text('of concrete in every bucket',126,340,44,'steel',sg(t,fr(q,5,.36)),'l','b',sh=1)
        page(x,a,f)
    a=on(t,q,6,7)
    if a>0:
        def f():
            paint(x,sky('dusk')); z=ss((t-fr(q,6,.40))/1.6); s=mix(6.4,17,z); X=mix(760,470,z); Y=mix(800,860,z); x.rect(0,0,W,H,'#1d3441',.45); x.rect(0,Y+10,W,H,'soil'); x.conc(-20,Y,X+50*s+20,200 if z>.5 else 16*s); dirtfill(x,X,Y,s); wallsec(x,X,Y,s); k=sg(z,.55,.45); cx,cy=X+18*s,Y-13*s
            if k>0: x.dim(cx-9*s,cy-10.5*s,cx+9*s,cy-10.5*s,'',k); big(x,'18 ft',cx,cy-11.6*s,110,'txt',k,'c'); human(x,cx-2.6*s,cy+8.2*s,5.83*s,a=k,helmet=True); human(x,cx+2.8*s,cy+8.2*s,5.5*s,'#d9c9a4',k)
            aa=1-sg(t,fr(q,6,.40),.4); big(x,'2 MILLION',120,290,150,'txt',sg(t,b[6])*aa); x.text('cubic yards at Gatun alone',126,352,46,'steel',sg(t,b[6]+.3)*aa,'l','b',sh=1)
        page(x,a,f,None)
    a=on(t,q,7)
    if a>0:
        def f():
            paint(x,sky('dusk')); s=3.7; X,Y=930,800; k=ss((t-b[7]-.3)/(D-b[7]-.6)); lv=mix(44,72,k); lockends(x,X,Y,s,lv,46,t,ship=(-1,),cul=1.); 
            for i in range(5):
                u=X-(45+i*20)*s
                f0=(t*.8+i*.23)%1; x.arrow(u,Y-4-f0*70,u,Y-62-f0*70,'#e6f3fb',10,win(f0,0,1,.3))
            for d in(-1,): 
                for j in range(5): f0=(t*.9+j/5)%1; uu=X-158*s+f0*118*s; x.circ(uu,Y+8.5*s,6,'#e6f3fb',.9*win(f0,0,1,.15))
            x.arrow(X-158*s,Y-13*s,X-158*s+4,Y+8*s,'#e6f3fb',7,.9); x.lab(X-158*s,Y-13*s,60,Y-38*s,'From the lake',1,size=38,col='#cfe8ff'); x.text('NO PUMPS',1180,250,100,'good',sg(t,fr(q,7,.35)),'l','an',sh=1); x.text('gravity does the lifting',1184,306,44,'txt',sg(t,fr(q,7,.55)),'l','b',sh=1)
        page(x,a,f,None)
    gauge2(x,'gatun')

# 8 ---------------------------------------------------------------
def leaf(x,X,Y,s,a=1.,cutk=0.,water=0.,t=0.):
    """gate leaf from the front, 65 x 82 ft; X left, Y bottom. cutk: skin removed"""
    w,h=65*s,82*s; c=x.c; x.rect(X,Y-h,w,h,'#5d6a70',a)
    if cutk<1:
        for i in range(13): x.line(X,Y-h*i/13,X+w,Y-h*i/13,'ink',2,.35*a)
        for i in range(1,8): x.line(X+w*i/8,Y-h,X+w*i/8,Y,'ink',1.6,.25*a)
        for i in range(1,13):
            for j in range(26): x.circ(X+w*(j+.5)/26,Y-h*i/13+7,1.8,'#aab6ba',.7*a)
    if cutk>0:
        c.save(); c.rectangle(X,Y-h,w*cutk,h); c.clip(); x.rect(X,Y-h,w,h,'#1a2831',a); x.rect(X,Y-h/2,w,h/2,'#e8dcc0',.95*a)
        for i in range(14): x.rect(X,Y-h*i/13-5,w,10,'steel',a)
        for i in range(9): x.rect(X+w*i/8-4,Y-h,8,h,'steel',a)
        x.rect(X,Y-h/2-8,w,16,'cut',a); c.restore()
    x.rect(X,Y-h,w,h,None,stroke='txt',lw=4,sa=.8*a)
def clock(x,X,Y,R,v,s_,a=1.):
    x.circ(X,Y,R,'#0b1722',a,stroke='txt',w=6); [x.line(X+R*.80*math.cos(i*math.pi/6),Y+R*.80*math.sin(i*math.pi/6),X+R*.92*math.cos(i*math.pi/6),Y+R*.92*math.sin(i*math.pi/6),'mut',4,a) for i in range(12)]; an=-math.pi/2+v*2*math.pi; c=x.c
    c.new_path(); c.move_to(X,Y); c.arc(X,Y,R*.72,-math.pi/2,an); c.close_path(); x.col('cut',.55*a); c.fill(); x.line(X,Y,X+R*.74*math.cos(an),Y+R*.74*math.sin(an),'txt',6,a); x.circ(X,Y,8,'txt',a); x.text(s_,X,Y+R+56,46,'txt',a,'c','b',sh=1)
def plangate(x,X,Y,s,op,t,a=1.,lvl=1.,arrows=0.):
    """one pair of gates from above. chamber runs left to right, high water on the right"""
    hw=55*s; x.rect(0,Y-hw,W,2*hw,'#235f80',a); x.rect(X,Y-hw,W-X,2*hw,'#3f97d6',a*lvl)
    lf=65*s; an0=math.asin(min(.999,math.sqrt(1-(55/65)**2)))
    for d in(-1,1):
        x.conc(-20,Y+d*hw-(0 if d>0 else 400),W+40,400,a); x.rect(X-14*s,Y+d*hw-(0 if d>0 else 9*s),lf+22*s,9*s,'#235f80' if False else '#3f97d6',a*0)
        an=mix(an0,math.pi/2,op); hx_,hy=X,Y+d*hw; tx,ty=hx_+lf*math.sin(an),hy-d*lf*math.cos(an); dx,dy=(tx-hx_)/lf,(ty-hy)/lf; n=(-dy*3.5*s,dx*3.5*s); x.poly([(hx_+n[0],hy+n[1]),(tx+n[0],ty+n[1]),(tx-n[0],ty-n[1]),(hx_-n[0],hy-n[1])],'steel',a,stroke='ink',w=3); x.circ(hx_,hy,5*s,'#c9d3d6',a,stroke='ink',w=3)
        # wheel in the wall and the arm that pushes the gate
        wx,wy=X+34*s,Y+d*(hw+15*s); wa=mix(.5,2.6,op)*d; px,py=wx+7*s*math.cos(wa),wy+7*s*math.sin(wa); gx,gy=hx_+dx*18*s,hy+dy*18*s; x.circ(wx,wy,10*s,'#2a3b46',a,stroke='steel',w=5); [x.line(wx,wy,wx+9*s*math.cos(wa+i*1.05),wy+9*s*math.sin(wa+i*1.05),'steel',3,a) for i in range(6)]; x.line(px,py,gx,gy,'#c9d3d6',9,a); x.circ(px,py,6,'ink',a); x.circ(gx,gy,6,'ink',a)
        if arrows>0:
            for i in range(6): f0=(i+.6)/6.4; ex,ey=hx_+dx*lf*f0,hy+dy*lf*f0; nx,ny=dy*d,-dx*d; nx,ny=(nx,ny) if nx>0 else (-nx,-ny); L=(84+12*math.sin(t*4+i))*arrows; x.arrow(ex+nx*(L+5*s),ey+ny*(L+5*s),ex+nx*5*s,ey+ny*5*s,'txt',10,a*arrows)
def gates(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.35:
        op=1-ss((t-.8)/2.0); cam=K3(t,(0,640,-22,20,58,12,170,960,560),(b[1]+.4,650,-24,20,66,9,125,960,560)); backdrop(x,cam); locks(x,cam,t,near=(0,.0,1),far=(1,1,1),go={('n',2):op},ships=(('f',CP*2.5,None,dict(d=-1)),),mules=((CP*1.86,-YO-3),))
    a=on(t,q,1,2)
    if a>0:
        def f():
            s=7.3; X,Y=560,858; x.rect(0,Y,W,H,'#6b5140'); x.line(0,Y,W,Y,'#f3d9a8',4); leaf(x,X,Y,s*ss((t-b[1]+.5)/.6)); human(x,X-70,Y,5.83*s); human(x,X-120,Y,5.6*s,'#d9c9a4'); g=sg(t,fr(q,1,.14),.6); x.dim(X,Y-82*s-26,X+65*s,Y-82*s-26,'65 ft',g,size=60,off=14); g=sg(t,fr(q,1,.46),.6); x.dim(X-190,Y,X-190,Y-82*s,'',g); big(x,'82 ft',X-215,Y-330,96,'txt',sg(g,.4,.5),'r')
            g=sg(t,fr(q,1,.30),.5); x.rect(X+65*s+60,Y-82*s,7*s,82*s,'#5d6a70',g,stroke='txt',lw=3); x.text('7 ft thick',X+65*s+60+7*s+24,Y-82*s+50,48,'txt',g,'l','b',sh=1); k=sg(t,fr(q,1,.70)); big(x,'730 TONS',1200,640,140,'cut',k); x.text('the heaviest ones',1206,694,42,'txt',k,'l','b',sh=1)
        page(x,a,f)
    a=on(t,q,2,3)
    if a>0:
        def f():
            op=ss((t-b[2])/(D and (b[3]-b[2]))); plangate(x,700,500,5.0,op,t,lvl=1-op*.0 if False else .0); clock(x,1420,480,120,op*.9999*2/12 if False else min(.999,op),'2 minutes'); x.text('Seen from above',120,310,40,'txt',1,'l','sb',sh=1); x.text('Electric motor turns the wheel',890,858-10,0.1,'txt',0)
        page(x,a,f)
    a=on(t,q,3,4)
    if a>0:
        def f():
            s=7.0; X,Y=300,840; k=ss((t-b[3]-.2)/2.0); lv=46*s; x.rect(0,Y,W,H,'#6b5140'); wat(x,0,Y-lv,W,lv,t,.75); leaf(x,X,Y,s,1,k); x.line(X,Y,X+65*s,Y,'#f3d9a8',4); kk=sg(t,fr(q,3,.42)); x.lab(X+55*s,Y-22*s,900,Y-34*s,'Sealed, full of air',kk,sub='like the hull of a ship',size=54); x.lab(X+55*s,Y-62*s,900,Y-66*s,'Steel frame',sg(t,fr(q,3,.30)),size=54,col='steel')
            g=sg(t,fr(q,3,.80),.4)
            for i in range(5): u=X+65*s*(i+.5)/5; x.arrow(u,Y-2*s+0,u,Y-20*s-10*math.sin(t*4+i),'good',17,g)
            x.text('The water pushes up',900,Y-10*s,54,'good',g,'l','b',sh=1)
        page(x,a,f)
    a=on(t,q,4,5)
    if a>0:
        def f():
            u=t-b[4]; X,Y,w,h=-40,150,1180,724; x.rect(X,Y,w,h,'#5d6a70'); [x.rect(X+i*300-6,Y,12,h,'#48545a') for i in range(1,4)]; [x.rect(X,Y+i*236-2,w,12,'#48545a') for i in range(1,3)]
            n=ss((t-fr(q,4,.30))/2.6)*200; k=0
            for i in range(12):
                for j in range(15):
                    px,py=X+70+j*76,Y+36+i*59
                    if k<n: hot=cl(1-(n-k)/14.); x.circ(px+3,py+3,15,'ink',.35); x.circ(px,py,15,mixc(hx('#9fabb0'),hx('#ff7a3a'),hot)); x.circ(px-4,py-5,5,'#e6eef0',.6)
                    else: x.circ(px,py,11,'#22343d')
                    k+=1
            r=np.random.default_rng(int(t*12)); m=min(179,int(n)); px,py=X+70+(m%15)*76,Y+36+(m//15)*59
            if 0<n<179: [x.line(px,py,px+r.uniform(-70,70),py+r.uniform(-60,60),'steel',3,.8) for _ in range(9)]
            x.rect(1140,0,W,H,'#122533',.0); kk=sg(t,fr(q,4,.48)); big(x,f'{6*eo((t-fr(q,4,.48))/1.4):.0f} MILLION',1190,440,120,'txt',kk); x.text('rivets',1196,500,54,'steel',kk,'l','b',sh=1); k2=sg(t,fr(q,4,.80)); big(x,'92',1190,680,120,'txt',k2); x.text('doors',1310,676,54,'steel',k2,'l','b',sh=1)
        page(x,a,f)
    a=on(t,q,5,6)
    if a>0:
        def f():
            op=1-ss((t-b[5]+.1)/1.5); ar=sg(t,fr(q,5,.46),.6); plangate(x,560,500,5.0,op,t,lvl=ss((t-b[5]-1.)/1.),arrows=ar); x.text('Low water',120,500,50,'#bfe0ff',1,'l','b',sh=1); x.text('High water',1250,500,60,'txt',1,'l','b',sh=1); x.text('Seen from above',120,310,40,'txt',1,'l','sb',sh=1)
            k=sg(t,fr(q,5,.72),.4); x.circ(560+65*5*.533+0,500,62+6*math.sin(t*6),None,k,stroke='good',w=8)
        page(x,a,f)
    a=on(t,q,6)
    if a>0:
        def f():
            paint(x,sky('dusk')); s=6.; Yw=560; x.rect(0,Yw-20*0,W,H,'#6b5140'); wat(x,0,Yw,W,300,t); x.conc(-20,Yw+300,W+40,300); T=t-b[6]; hit=(q[6][1]-b[6])*.42; Xc=960; sp=230.; dist=70*s
            if T<hit: Xb=Xc-14-(hit-T)*sp
            else: tau=2*dist/sp; w_=min(1,(T-hit)/tau); Xb=Xc-14+dist*(2*w_-w_*w_)
            ship2(x,Xb-450,Yw,900); st=max(0,Xb-(Xc-14)); 
            x.rect(Xc-16,Yw-46,32,346,'#4a565d'); x.circ(Xc,Yw-46,20,'#8a9ba3'); P0=(Xc,Yw-40)
            ex=Xc+st; c.set_dash([16,8]); x.line(P0[0],P0[1],ex+4,Yw-26,'steel',11); c.set_dash([])
            x.rect(1500,Yw-150,60,450,'steel',1,stroke='ink',lw=3); x.text('Gate',1530,Yw-176,46,'steel',1,'c','b',sh=1); g=sg(T,hit+1.2,.8); x.dim(Xc,Yw+190,Xc+dist,Yw+190,'about 70 ft',g,size=60,off=20); x.text('Iron chain',Xc-20,Yw+130-300+0,0.1,'txt',0); x.lab(Xc,Yw+4,Xc-420,Yw+130,'Iron chain',sg(T,.3),size=54,col='steel'); k=sg(T,(q[6][1]-b[6])*.60); big(x,'10,000 TONS',120,290,130,'txt',k)
        page(x,a,f,None)
    gauge2(x,'gatun')

# 9 ---------------------------------------------------------------
def boomp(x,X,Y,k,s=1.,seed=0):
    """blast: dust and flying rock"""
    if not 0<k<1: return
    r=np.random.default_rng(seed)
    if k<.25: x.circ(X,Y-34*s,30*s*k*4,'#ffe2a8',.9*(1-k*4)); 
    for i in range(16): an=r.uniform(-2.5,-.6); v=r.uniform(.4,1.); x.circ(X+math.cos(an)*v*190*s*eo(k)*.6,Y+math.sin(an)*v*210*s*eo(k),(16+40*k)*s*r.uniform(.6,1.2),'#c9b595',.42*(1-k))
    for i in range(18): an=r.uniform(-2.4,-.7); v=r.uniform(.5,1.2); px,py=X+math.cos(an)*v*300*s*k,Y+math.sin(an)*v*420*s*k+420*s*k*k; x.rect(px,py,9*s,8*s,'#6d655a',1-k*.6)
def cut(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.35:
        cam=K3(t,(0,0,240,90,-20,8,760,960,500),(b[1]+.4,0,200,80,-8,8,620,960,500)); culebra(x,cam,t,72,59,.6); x.text('What the French left behind',120,250,56,'txt',sg(t,1.6),'l','b',sh=1)
    a=on(t,q,1,2)
    if a>0:
        def f():
            p=Prof(0,50,0,W,660,1.0); longprof(x,t,p,dig=0,fill=0,steps=0); k=sg(t,b[1]+.3,.8); ms=np.linspace(31.2,31.2+8.8*k,80); g=hills_(ms); x.poly([(p.X(m),p.Y(v)) for m,v in zip(ms,g)]+[(p.X(ms[-1]),p.Y(40)),(p.X(ms[0]),p.Y(40))],'cut',.85); x.hatch([(p.X(m),p.Y(v)) for m,v in zip(ms,g)]+[(p.X(ms[-1]),p.Y(40)),(p.X(ms[0]),p.Y(40))],gap=14,a=.5)
            gg=sg(t,fr(q,1,.42),.8); x.dim(p.X(31.2),p.Y(40)+50,p.X(40),p.Y(40)+50,'',gg); big(x,'9 MILES',p.X(35.6),p.Y(40)+130,84,'txt',gg,'c'); k=sg(t,fr(q,1,.70)); x.text('Continental Divide',p.X(36.6),p.Y(330)-50,52,'txt',k,'c','b',sh=1); x.text('Atlantic',60,590,42,'#bfe0ff',1,'l','b',sh=1); x.text('Pacific',1660,590,42,'#bfe0ff',1,'r','b',sh=1); big(x,'CULEBRA CUT',120,280,120,'cut',sg(t,b[1]+.1)); note(x,'Schematic, heights exaggerated')
        page(x,a,f)
    a=on(t,q,2,3)
    if a>0:
        def f():
            paint(x,sky('dusk')); Y=470; bt=fr(q,2,.62); x.rect(0,Y,W,H,'clay'); r=np.random.default_rng(4)
            for i in range(120): u,v=r.random()*W,Y+10+r.random()*600; x.line(u,v,u+20+40*r.random(),v,'clay2',2.4,.8)
            x.line(0,Y,W,Y,'#f3d9a8',4); d=ss((t-b[2]+.3)/1.5); n=8
            for i in range(n):
                X=150+i*180; hd=300*d; x.rect(X-9,Y,18,hd,'ink'); k=sg(t,b[2]+1.1+i*.08,.3)
                for j in range(5): x.rect(X-7,Y+hd-26-j*34,14,28,'cut',k); 
                x.line(X,Y,X,Y-20,'#e9dcc6',2,k)
                u=(t-bt-i*.12)/1.5; 
                if t<bt+i*.12:
                    x.poly([(X-34,Y),(X,Y-150),(X+34,Y)],None,stroke='steel',w=5,close=False); x.line(X,Y-160+20*math.sin(t*14+i),X,Y+hd*(1-k),'#c9d3d6',5); human(x,X+58,Y,66) if i%2 else 0
                else: boomp(x,X,Y,u,1.2,i)
            g=sg(t,b[2]+1.,.5)*(t<bt); x.dim(1500,Y,1500,Y+300,'',g); big(x,'24 ft',1526,Y+110,84,'txt',g); k=sg(t,fr(q,2,.45)); big(x,'600 HOLES',120,260,140,'txt',k); x.text('every day',126,318,48,'steel',k,'l','b',sh=1)
        page(x,a,f,None)
    a=on(t,q,3,4)
    if a>0:
        def f():
            paint(x,sky('dusk')); Y=800; s=33; x.poly([(1180,Y),(1230,560),(1330,520),(1380,330),(1480,290),(1560,150),(W,130),(W,H),(0,H),(0,Y)],'clay'); r=np.random.default_rng(3); 
            for i in range(70): u,v=1240+r.random()*700,300+r.random()*700; x.line(u,v,u+30,v,'clay2',3,.7) if v>620 or u>1500 else 0
            x.poly([(1380,330),(1480,290),(1560,150),(W,130),(W,300),(1500,360)],'rock'); rail(x,0,1180,Y,s*.8); ph=(t-b[3])/2.9%1; dg=ph/.45 if ph<.45 else 1; sw=ss((ph-.5)/.2)*(1-ss((ph-.88)/.12))
            cars2(x,1200,Y+0,24,3,engine=False,t=t) if False else None
            shovel2(x,820,Y,s,dg if ph<.9 else 1-(ph-.9)/.1,full=.2<ph<.72,num='222')
            for i in range(18): f0=(r.random()+t*1.4)%1; x.circ(1150+r.random()*60,600+f0*190,5+7*r.random(),'#a8794f',.9*(ph<.45))
            steam(x,820-4.5*s,Y-7.9*s,s*.6,t); human(x,300,Y,5.83*.3048*s); human(x,360,Y,5.6*.3048*s,'#d9c9a4'); k=sg(t,fr(q,3,.62),.4); big(x,'8+ TONS',120,280,150,'txt',k); x.text('in a single bite',126,342,48,'steel',k,'l','b',sh=1); k=sg(t,fr(q,3,.28),.4)*(1-sg(t,fr(q,3,.60))); big(x,'UP TO 43 SHOVELS',120,280,120,'txt',k)
        page(x,a,f,None)
    a=on(t,q,4,5)
    if a>0:
        def f(): cam=K3(t,(b[4]-.2,-10,230,56,-26,10,420,960,520),(b[5]+.4,10,230,54,-8,10,390,960,520)); culebra(x,cam,t,160,BOT,1.,None,trains=5); x.text('Every stair, its own railroad',120,250,60,'txt',sg(t,fr(q,4,.45)),'l','b',sh=1)
        page(x,a,f,None)
    a=on(t,q,5,6)
    if a>0:
        def f():
            paint(x,sky('dusk')); hp=lambda X:700-190*math.exp(-((X-870)/520.)**2); xs=np.linspace(-20,W+20,140); x.poly([(u,330-60*math.sin(u/300+1)-30*math.sin(u/120)) for u in xs]+[(W+20,H),(-20,H)],'#6f4030',.75); x.poly([(u,hp(u)) for u in xs]+[(W+20,H),(-20,H)],'clay'); x.poly([(u,hp(u)) for u in xs],None,stroke='#c9d3d6',w=6,close=False)
            def tr(u0,d,load,n,sz):
                for i in range(n+1):
                    u=u0-d*i*12*sz; 
                    if -60<u<W+60: an=math.atan2(hp(u+6)-hp(u-6),12); c.save(); c.translate(u,hp(u)-3); c.rotate(an); (cars2(x,5*sz*d,0,sz,0,t=t,flip=d<0) if i==0 else cars2(x,5*sz*d,0,sz,1,engine=False,load=load,flip=d<0)); c.restore()
            u=t-b[5]; L=q[5][1]-b[5]; g=max(0,u-L*.38)
            tr(1000+30+50*g*g*.55+0,1,True,3,9.); tr(740-30-50*g*g*.55,-1,True,3,9.)
            k=sg(u,L*.70,.5)
            if k>0: e=max(0,u-L*.70); tr(-260+52*e,1,False,3,9.) ; tr(W+260-52*e,-1,False,3,9.)
            k=sg(t,fr(q,5,.20)); x.text('Highest in the middle',870,420,56,'txt',k,'c','b',sh=1); x.arrow(870,440,870,494,'txt',9,k); k=sg(u,L*.42); x.arrow(1240,500,1470,590,'good',16,k); x.arrow(500,500,270,590,'good',16,k); x.text('downhill',1400,500,50,'good',k,'l','b',sh=1); x.text('downhill',330,500,50,'good',k,'r','b',sh=1); note(x,'Slope exaggerated')
        page(x,a,f,None)
    a=on(t,q,6,7)
    if a>0:
        def f():
            paint(x,sky('dusk')); u=t-b[6]; L=q[6][1]-b[6]; Y=560; s=13.2; x.poly([(0,Y),(W,Y),(W,H),(0,H)],'#6b5140'); x.poly([(0,Y+70),(W,Y+70),(W,H),(0,H)],'#8a6a4a'); rail(x,0,W,Y,s); n=11; X0=1700; m=ss((u-L*.10)/(L*.78)); xp=mix(60,1660,m)
            cars2(x,X0,Y,s,n,engine=False,load=False); r=np.random.default_rng(4)
            for i in range(n):
                a0=X0-(i*11.4+10.6)*s; a1=X0-i*11.4*s; l0=max(a0,xp+30)
                if l0<a1-10: x.poly([(l0,Y-1.35*s)]+[(mix(l0,a1,j/7),Y-(1.35+1.7*math.sin(math.pi*(j+.4)/7.8)+.2*math.sin(j*2+i))*s) for j in range(8)]+[(a1-3,Y-1.35*s)],'#a8794f',1,stroke='#7d5638',w=2)
            if xp>90:
                us=np.linspace(-20,xp-30,60); tp=[Y+16-9*math.sin(v/37.)-7*math.sin(v/17.+1)+80*(1-cl((xp-30-v)/90)) for v in us]; bt=[Y+128+10*math.sin(v/45.)-70*(1-cl((xp-30-v)/110)) for v in us]; x.poly(list(zip(us,tp))+list(zip(us,bt))[::-1],'#a8794f',1,stroke='#7d5638',w=3)
                for i in range(150):
                    v=r.random(); u_=v*1640; w_=Y+30+r.random()*84; ww=6+13*r.random()
                    if u_<xp-90: x.circ(u_,w_,ww,'#8d6b3f' if i%2 else '#bb8c5e',.8)
            for i in range(26): f0=(r.random()+t*1.6)%1; x.circ(xp+r.random()*70-20,Y-30+f0*110,7+12*r.random(),'#a8794f',.95*(0<m<1))
            x.line(xp+60,Y-1.9*s,W,Y-1.9*s,'#e9eef0',4); x.poly([(xp-50,Y-1.4*s),(xp+70,Y-1.4*s),(xp+20,Y-4.6*s),(xp-50,Y-4.6*s)],'steel',1,stroke='ink',w=3); x.arrow(xp+110,Y-5.6*s,xp+240,Y-5.6*s,'txt',12)
            k=sg(t,fr(q,6,.62)); big(x,'20 CARS',120,280,130,'txt',k); clock(x,1430,240,84,10/60*ss((t-fr(q,6,.62))/2.),'10 minutes',k); x.lab(xp,Y-4.6*s,xp-40 if xp<900 else xp-420,Y-160,'Steel plow',win(t,b[6]+.9,fr(q,6,.62),.3),size=50,col='steel')
        page(x,a,f,None)
    a=on(t,q,7)
    if a>0:
        def f():
            n=160; m=ss((t-b[7]+.1)/2.2)*n
            for i in range(n):
                if i<m: X=150+(i%16)*93; Y=390+(i//16)*47; x.rect(X-26,Y-8,24,8,'#a8794f'); x.rect(X-54,Y-8,24,8,'#a8794f'); x.rect(X+2,Y-15,26,15,'#c9d3d6'); x.rect(X+20,Y-22,5,8,'#c9d3d6'); x.rect(X-56,Y+1,86,3,'mut')
            big(x,f'{m:.0f}',120,290,170,'steel',1); x.text('loaded trains, every day',120+x.tw(f'{m:.0f}',170,'an')+34,270,54,'txt',1,'l','b',sh=1)
        page(x,a,f)
    gauge2(x,'cut',1-win(t,b[1]-.1,b[2]+.2,.3)*.999-.0)
