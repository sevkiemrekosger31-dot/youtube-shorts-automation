from sc1 import *
def clockf(x,X,Y,R,h,a=1.,col='txt'):
    """clock face, h in hours"""
    x.circ(X,Y,R,'#0b1722',.8*a,stroke=col,w=6)
    for i in range(12): g=i*math.pi/6; x.line(X+R*.80*math.sin(g),Y-R*.80*math.cos(g),X+R*.90*math.sin(g),Y-R*.90*math.cos(g),col,4,a)
    for g,l,w in((h/12*2*math.pi,.50,9),(h*2*math.pi,.74,5)): x.line(X,Y,X+R*l*math.sin(g),Y-R*l*math.cos(g),col if w>6 else 'cut',w,a)
    x.circ(X,Y,8,col,a)
def thermo(x,X,Y,h,k,col='cut',a=1.):
    x.rect(X-13,Y-h,26,h,'#0b1722',a,stroke='txt',lw=4,r=13); x.circ(X,Y+16,30,col,a,stroke='txt',w=4); x.rect(X-6,Y-(h-20)*k,12,(h-20)*k+10,col,a)
    for i in range(6): x.line(X+18,Y-20-i*(h-50)/5,X+32,Y-20-i*(h-50)/5,'txt',3,a)
def notes(x,X,Y,t,a=1.,n=4):
    for i in range(n):
        f=(t*.45+i/n)%1; u=X+f*230; v=Y-60*f+16*math.sin(t*3+i*2); k=a*math.sin(math.pi*f); x.circ(u,v,13,'steel',k); x.line(u+11,v,u+11,v-54,'steel',5,k); x.line(u+11,v-54,u+32,v-42,'steel',7,k)
def bigwater(x,t,Y,h): x.rect(0,Y,W,h,'#1c5a73')
def topsea(x,t,a=1.,n=110):
    x.rect(0,0,W,H,'#1c5a73',a); r=np.random.default_rng(6)
    for i in range(n): X,Y=(r.random()*W+t*5)%W,r.random()*H; x.line(X,Y,X+18+30*r.random(),Y,'txt',1.6,.12*a)
def topbox(x,X,Y,L,B,ang=0.,a=1.,col='#c9bfae'):
    """a piece from above"""
    c=x.c; c.save(); c.translate(X,Y); c.rotate(ang); x.rect(-L/2,-B/2,L,B,col,a,stroke='txt',lw=2.5); [x.line(-L/2+L*i/8,-B/2,-L/2+L*i/8,B/2,'ink',2,.5*a) for i in range(1,8)]; x.rect(-L/2,-B/2,7,B,'steel',a); x.rect(L/2-7,-B/2,7,B,'steel',a); c.restore(); c.new_path()

# 5 ---------------------------------------------------------------
def factory(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.35)
    if a>0:
        S=6.2; Y=330; dusk2(x,Y); x.rect(0,Y-1,W,14,'#dba468'); sea2(x,0,Y,W,45*S,t); x.poly([(0,Y+10*S),(420,Y+10*S),(700,Y+45*S),(1500,Y+45*S),(1780,Y+10*S),(1930,Y+10*S),(1930,H),(0,H)],'mud',1); x.poly([(0,Y+10*S),(420,Y+10*S),(700,Y+45*S),(1500,Y+45*S),(1780,Y+10*S),(1930,Y+10*S)],None,stroke='#f3d9a8',w=3,close=False)
        k=sg(t,.3,.7); c.set_dash([18,12],-t*18); x.rect(660,Y+45*S-TH*S-4,1116*.70+80,TH*S,None,k,stroke='steel',lw=5); c.set_dash([]); [x.line(660+(1116*.70+80)*i/8,Y+45*S-TH*S-4,660+(1116*.70+80)*i/8,Y+45*S-4,'steel',2,.5*k) for i in range(1,8)]
        kk=sg(t,b[0]+.4,.4); x.text("China's first in the open sea",1090,Y+45*S+70,50,'steel',kk,'c','b',sh=1); ships(x,300+t*22,Y,1.5); k=sg(t,fr(q,0,.55),.5); panel(x,96,470,560,170,.82,k); person(x,130,530,'CHIEF ENGINEER','Lin Ming','Islands and tunnel',k)
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            flat(x); Y=800; k=eo((t-fr(q,1,.02))/1.2); h=520*k; x.rect(330,Y-h,230,h,'cut'); x.hatch([(330,Y-h),(560,Y-h),(560,Y),(330,Y)],a=.4) if h>6 else 0; big(x,f'€{150*k:.0f} million',445,Y-h-30,88,'txt',k,'c'); x.text('The price',445,Y+46,38,'mut',k,'c','b')
            k=eo((t-fr(q,1,.52))/.9); h=104*k; x.rect(790,Y-h,230,h,'steel',1); x.text("Lin's offer",905,Y-h-26,46,'txt',k,'c','b'); x.text('A fraction',905,Y+46,38,'mut',k,'c','b'); x.line(230,Y,1120,Y,'mut',4)
            k=sg(t,fr(q,1,.76),.4)
            if k>0: x.rect(1180,300,440,190,'#fff4e2',k,r=26); x.poly([(1210,470),(1290,488),(1160,560)],'#fff4e2',k); x.text('We can sing',1400,378,48,'ink',k,'c','b'); x.text('you a prayer',1400,438,48,'ink',k,'c','b'); notes(x,1240,250,t,k)
        grp(x,a,f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            topsea(x,t); k=eo((t-b[2])/1.2); G=smooth([(200,470),(240,330),(400,260),(590,290),(680,400),(650,560),(520,690),(330,680),(220,600),(200,470)],9,6,90); c.move_to(*G[0]); [c.line_to(*p) for p in G[1:]]; c.close_path(); x.col('#6f7350'); c.fill_preserve(); x.col('#e7cf9c'); c.set_line_width(5); c.stroke()
            kk=sg(t,fr(q,2,.38),.5); x.rect(300,370,220,60,'#e9dcc6',kk,stroke='ink',lw=2); x.rect(300,450,220,60,'#e9dcc6',kk,stroke='ink',lw=2); [x.line(300+i*28,370,300+i*28,430,'mut',2,kk) or x.line(300+i*28,450,300+i*28,510,'mut',2,kk) for i in range(1,8)]; x.rect(520,350,170,180,'#1c5a73',kk,stroke='#e7cf9c',lw=3); topbox(x,602,400,130,27,0,kk*sg(t,fr(q,2,.55))); topbox(x,602,480,130,27,0,kk*sg(t,fr(q,2,.62))); x.text('Factory',410,340,48,'txt',kk,'c','b',sh=1)
            kk=sg(t,fr(q,2,.60),.9); X0,X1=720,1330; 
            if kk>0: c.set_dash([18,12],-t*30); x.line(X0,440,mix(X0,X1,kk),440,'steel',7); c.set_dash([]); x.text('7 miles',(X0+X1)/2,390,72,'txt',sg(kk,.5,.5),'c','an',sh=1); u=cl((t-fr(q,2,.72))/3.); topbox(x,mix(X0+30,X1-70,u),440,130,27,0,sg(kk,.6,.4)); [tug(x,mix(X0+30,X1-70,u)+96,440+e*16,1.1,0,sg(kk,.6,.4)) for e in(-1,1)]
            for s,X in((-1,1370),(1,1640)): 
                e=np.linspace(0,2*math.pi,40); x.poly([(X+34*math.cos(u),640+200*(0)-s*170+0*math.sin(u)+13*math.sin(u)) for u in e],'sand',0)
            kk=sg(t,b[2]+.3,.5); c.set_dash([14,10]); x.line(1400,230,1400,700,'cut',26,.35*kk); c.set_dash([]); x.line(1400,230,1400,700,'cut',4,kk); x.poly(oval(1400,30,74).tolist() and [(1400+u,190+v) for u,v in oval(0,26,60).tolist()],'sand',kk,stroke='#e7cf9c',w=3); x.poly([(1400+u,740+v) for u,v in oval(0,26,60).tolist()],'sand',kk,stroke='#e7cf9c',w=3); x.text('Tunnel route',1440,470 if False else 560,44,'cut',kk,'l','b',sh=1)
            u=((t-b[2])*.12)%1; ships(x,900+400*u,820,.0,a=0); note(x,'Seen from above, schematic')
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            flat(x); S=33.; X,Y=870,690; go=sg(t,fr(q,4,.42),.7)
            if go<1:
                def g_():
                    k=ss((t-b[3]-.1)/1.5); xf=lambda p:np.stack([X+p[:,0]*S,Y-p[:,1]*S],1); geom(x,BOXO,xf,'#b9ae9c'); [x.line(X+u*S,Y-1.2*S,X+u*S,Y-TH*S+1.2*S,'ink',2,.18) for u in range(-16,17,4)]; x.poly(xf(np.array(BOXO.exterior.coords)),None,stroke='txt',w=3,sa=.7); xc=X-TW/2*S-20+(TW*S+40)*k
                    c.save(); c.rectangle(0,0,xc,H); c.clip(); boxsec(x,X,Y,S,1,t,sg(t,b[3]+1.5,.5)); c.restore(); c.new_path()
                    if 0<k<1: x.line(xc,Y-TH*S-60,xc,Y+60,'cut',6)
                    e=1-sg(t,b[4]-.1,.3)
                    for sd in(-1,1): x.text('3 lanes',X+sd*10.2*S,Y-TH*S-34,52,'txt',e*sg(t,fr(q,3,.50)),'c','b',sh=1)
                    x.lab(X,Y-6*S,X+150,Y+96,'Narrow passage',e*sg(t,fr(q,3,.72)),size=46,col='steel')
                    x.dim(X-TW/2*S,Y+56,X+TW/2*S,Y+56,'',sg(t,b[4],.8)); x.text('125 ft',X,Y+128,80,'txt',sg(t,b[4]+.2),'c','an',sh=1); x.dim(X+TW/2*S+34,Y,X+TW/2*S+34,Y-TH*S,'',sg(t,fr(q,4,.20),.6)); x.text('37 ft',X+TW/2*S-0,Y-TH*S-30,80,'txt',sg(t,fr(q,4,.24)),'c','an',sh=1); human(x,X-TW/2*S-60,Y,1.78*S,a=1)
                grp(x,1-go,g_)
            if go>0:
                def g_():
                    S2=8.1; X0=130; Y2=470; longbox(x,X0,Y2,S2,8,1,False); human(x,X0-30,Y2,1.78*S2); x.dim(X0,Y2-TH*S2-40,X0+180*S2,Y2-TH*S2-40,'',sg(t,fr(q,4,.52),.8)); x.text('590 ft',X0+90*S2,Y2-TH*S2-66,96,'txt',sg(t,fr(q,4,.55)),'c','an',sh=1); k=sg(t,fr(q,4,.76),.6)
                    for j in range(2):
                        F=91.44*S2; X1=X0-1.4*S2*2+j*F; kk=sg(t,fr(q,4,.76)+j*.35,.5); x.rect(X1,Y2+60,F-4,200,'#2f6b46',kk,stroke='txt',lw=3)
                        for i in range(1,10): x.line(X1+F*i/10,Y2+60,X1+F*i/10,Y2+260,'txt',3 if i==5 else 2,.6*kk)
                    x.text('Football fields, 100 yards each',X0+90*S2,Y2+320,42,'txt',k,'c','b',sh=1)
                grp(x,go,g_)
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)*(t<b[6]+.35)
    if a>0:
        def f():
            flat(x); S2=8.1; X0=130; Y2=560; h=TH*S2; w=180*S2/8; T0=fr(q,5,.05); T1=q[5][1]+.2; x.line(90,Y2+3,X0+180*S2+40,Y2+3,'mut',5); 
            for i in range(8):
                f0=cl((t-T0)/(T1-T0)*8-i); X1=X0+i*w
                x.rect(X1,Y2-h,w,h,None,1,stroke='mut',lw=2,sa=.6)
                if f0>0:
                    hh=h*min(1,f0*1.15); c.save(); c.rectangle(X1,Y2-hh,w,hh); c.clip(); x.rect(X1,Y2-h,w,h,'#22313b'); x.conc(X1,Y2-h,w,1.6*S2,1,10,False); x.conc(X1,Y2-1.6*S2,w,1.6*S2,1,10,False); [x.conc(u,Y2-h,1.2*S2,h,1,10,False) for u in(X1,X1+w-1.2*S2)]; c.restore(); c.new_path(); x.rect(X1,Y2-hh,w,hh,None,stroke='txt',lw=2,sa=.7)
                    if f0<1: x.rect(X1+w*.3,Y2-h-120,w*.4,70,'#8fa3ab'); x.poly([(X1+w*.3,Y2-h-50),(X1+w*.7,Y2-h-50),(X1+w*.55,Y2-h-20),(X1+w*.45,Y2-h-20)],'#8fa3ab'); x.line(X1+w*.5,Y2-h-20,X1+w*.5,Y2-hh,'cut',12)
                x.text(str(i+1),X1+w/2,Y2+58,46,'txt' if f0>0 else 'mut',1,'c','b')
            hr=cl((t-T0)/(T1-T0))*8; clockf(x,1500,240,96,(hr%1)*33); x.text('33 hours',1380,232,80,'txt',sg(t,fr(q,5,.70),.4),'r','an',sh=1); x.text('for each block, in one go',1380,284,36,'steel',sg(t,fr(q,5,.76),.4),'r','b',sh=1); x.text('8 blocks',130,262,96,'txt',sg(t,b[5]+.1),'l','an',sh=1); note(x,'Order simplified')
        grp(x,a,f)
    a=sg(t,b[6]-.1,.4)
    if a>0:
        def f():
            flat(x); X0,Y0,Z=260,230,560; coolk=sg(t,fr(q,6,.70),.8); hot=ss((t-b[6]-.1)/2.2)*(1-coolk); g=C.RadialGradient(X0+Z/2,Y0+Z/2,20,X0+Z/2,Y0+Z/2,Z*.78)
            for o,m0,m1 in((0,'#ff6a48','#ffe39a'),(.55,'#ff6a48','#ff9a4a'),(1,'#d9553a','#c9452a')): g.add_color_stop_rgb(o,*mixc(hx(m0),hx(m1),hot))
            c.set_source(g); c.rectangle(X0,Y0,Z,Z); c.fill(); x.hatch([(X0,Y0),(X0+Z,Y0),(X0+Z,Y0+Z),(X0,Y0+Z)],a=.35); x.rect(X0,Y0,Z,Z,None,stroke='txt',lw=3)
            for i in range(8): g0=i*math.pi/4; L=(70+60*hot)*(1+.05*math.sin(t*6)); x.arrow(X0+Z/2+60*math.cos(g0),Y0+Z/2+60*math.sin(g0),X0+Z/2+(80+L)*math.cos(g0),Y0+Z/2+(80+L)*math.sin(g0),'ink',9,.7*hot)
            k=ss((t-fr(q,6,.24))/.9)*(1-coolk)
            if k>0:
                r=np.random.default_rng(3); P0=[(X0+Z,Y0+190)]; 
                for i in range(12): P0.append((X0+Z-(i+1)*30,Y0+190+34*(i%2)+r.uniform(-14,18)+i*7))
                n=max(2,int(len(P0)*k)); x.poly(P0[:n],None,stroke='ink',w=13,close=False,sa=1); kk=sg(t,fr(q,6,.42),.4)*(1-coolk)
                for i in range(12): f0=(t*.9+i/12)%1; j=f0*(n-1.01); p=mixpt(P0[int(j)],P0[int(j)+1],j%1); x.circ(p[0],p[1],9,'#8fd0f2',kk)
                x.text('A crack is a leak',X0+Z/2,Y0+Z+62,50,'#9fd8ff',kk,'c','b',sh=1)
            thermo(x,1080,640,360,mix(mix(.35,.92,ss((t-b[6]-.1)/2.2)),.40,coolk),'cut' if coolk<.5 else 'good'); x.text('Hardening concrete makes heat',930 if False else 1150,330,44,'txt',win(t,b[6]+.4,fr(q,6,.40),.35),'l','b',sh=1) if False else None
            k=win(t,b[6]+.3,fr(q,6,.70),.35); x.text('Too hot',1150,460,72,'cut',k*sg(t,fr(q,6,.16)),'l','an',sh=1); k=sg(t,fr(q,6,.76),.5); big(x,'75 °F',1150,470,170,'good',k); x.text('Fresh concrete, going in',1154,530,42,'txt',k,'l','b',sh=1)
        grp(x,a,f)

# 6 ---------------------------------------------------------------
def dock(x,t,lvl,k_b,lift=0.,S=8.1,X0=170,Yf=600,a=1.):
    """dry dock from the side; lvl water depth over the floor in m"""
    x.rect(0,Yf,W,H-Yf,'mud',a); x.line(0,Yf,W,Yf,'#f3d9a8',3,a); x.rect(1730,Yf-12.6*S,W-1730,12.6*S,'#2f87a3',a)
    if lvl>0:
        c=x.c; c.save(); c.rectangle(70,0,1620,H); c.clip(); sea2(x,70,Yf-lvl*S,1620,lvl*S,t,a,3); c.restore(); c.new_path()
    x.conc(0,Yf-16*S,70,16*S+30,a); x.conc(1690,Yf-16*S,40,16*S+30,a); y=Yf-lift*S; longbox(x,X0,y,S,8,a,False)
    if k_b>0:
        for u in(X0+1.4*S,X0+178.6*S): x.rect(u-.9*S,y-TH*S-(1-k_b)*170,1.8*S,TH*S,'steel',a*min(1,k_b*2))
def floating(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=1. if t<b[2]+.35 else 0.
    if a>0:
        flat(x); S=8.1; X0=170; Yf=600; kb=ss((t-fr(q,1,.02))/1.1); lvl=mix(0,12.4,ss((t-fr(q,1,.28))/2.6)); lift=max(0,lvl-10.9); bob=.10*math.sin(t*1.7)*(lift>0); dock(x,t,lvl,kb,lift+bob); human(x,120,Yf if lvl<=0 else Yf-16*S,1.78*S); human(x,1705,Yf-16*S,1.78*S); y=Yf-(lift+bob)*S-TH*S
        k=win(t,b[0]+.2,b[1]-.05,.35); big(x,'80,000 tons',X0+90*S,310,150,'txt',k,'c'); x.arrow(X0+90*S,345,X0+90*S,y-20,'txt',20,k); x.text('Steel walls',X0+90*S,270,60,'steel',win(t,fr(q,1,.08),fr(q,1,.50),.3),'c','b',sh=1); [x.arrow(X0+90*S+s*230,256,X0+(90+s*86)*S,y-24,'steel',6,win(t,fr(q,1,.08),fr(q,1,.50),.3)) for s in(-1,1)]
        k=win(t,fr(q,1,.30),fr(q,1,.66),.3); x.text('The dock floods',X0+90*S,Yf+92,52,'#9fd8ff',k,'c','b',sh=1)
        k=win(t,fr(q,1,.68),b[2]+.2,.35); x.text('A box full of air',X0+90*S,y-60,60,'txt',k,'c','b',sh=1); [x.arrow(X0+(30+i*40)*S,Yf+86,X0+(30+i*40)*S,Yf+14,'#7cc7ff',13,k) for i in range(4)]
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            S=27.; X=860; Yw=400; dusk2(x,Yw); x.rect(0,Yw-1,W,16,'#dba468'); sea2(x,0,Yw,W,H-Yw,t); yb=Yw+(TH-.55)*S+3*math.sin(t*1.6); boxsec(x,X,yb,S,1,t,0,lights=0); [x.text('air',X+s*10.2*S,yb-5*S,50,'mut',1,'c','sb') for s in(-1,1)]
            k=sg(t,b[2]+.15,.5); [x.arrow(X+u*S,yb-TH*S-150,X+u*S,yb-TH*S-14,'txt',17,k) for u in(-12,0,12)]; x.text('Its weight',X,yb-TH*S-172,54,'txt',k,'c','b',sh=1)
            k=sg(t,fr(q,2,.40),.5); [x.arrow(X+u*S,yb+122,X+u*S,yb+12,'#7cc7ff',17,k) for u in(-12,-4,4,12)]; x.text('The water it pushes aside: about 5% heavier',X,yb+176,46,'#bfe4ff',k,'c','b',sh=1)
            k=sg(t,fr(q,2,.80),.4); x.lab(X+TW/2*S-20,Yw-6,1290,250,'Barely sticks out',k,size=50,col='steel')
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            topsea(x,t); u=(t-b[3])*26; X=500+u*.9; Y=560; L,B=740,156; topbox(x,X,Y,L,B); T=[(X+L/2+210,Y-120,-.22),(X+L/2+260,Y-38,-.07),(X+L/2+260,Y+44,.07),(X+L/2+210,Y+126,.22)]
            for i,(u0,v0,g) in enumerate(T): k=sg(t,b[3]+.1+i*.09,.3); x.line(X+L/2,Y+(-40+i*27),u0-20,v0,'#e8eef0',3,k); tug(x,u0,v0+3*math.sin(t*2+i),3.1,g,k); [x.circ(u0-60-j*24,v0+4*math.sin(j+t*6),9-j*2,'txt',.35*k) for j in range(3)]
            for i in range(8): s=-1 if i<4 else 1; k=sg(t,b[3]+.5+i*.09,.3); u0=X-L/2+95+(i%4)*184; tug(x,u0,Y+s*(B/2+38)+2*math.sin(t*2+i),2.7,-s*0.0+(-.5*s if False else 0),k)
            for i in range(9): d=1 if i%2 else -1; xx=(i*260+90)%1800; yy=((i*331)+d*t*46)%1300-100; c.save(); c.translate(xx,yy); c.rotate(d*math.pi/2); x.poly([(-54,-11),(34,-11),(56,0),(34,11),(-54,11)],['#24404f','#8a4a38','#5f7680'][i%3],.85*(abs(yy-Y)>230 or abs(xx-X)>720)*(yy<760)); c.restore(); c.new_path()
            big(x,'12',130,330,170,'txt',sg(t,b[3]+.2)); x.text('tugboats',290,320,60,'steel',sg(t,b[3]+.4),'l','b',sh=1); note(x,'Seen from above')
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            S=7.4; Y=270; X0=250; dusk2(x,Y); x.rect(0,Y-1,W,14,'#dba468'); d=ss((t-fr(q,4,.50))/(q[4][1]-fr(q,4,.50)+.4)); fil=ss((t-fr(q,4,.06))/2.2); 
            pts=[(0,Y+10*S),(90,Y+10*S),(230,Y+46*S),(1610,Y+46*S),(1740,Y+10*S),(W,Y+10*S)]; sea2(x,0,Y,W,47*S,t); x.poly(pts+[(W,H),(0,H)],'mud2'); x.rect(230,Y+44.5*S,1380,1.6*S,'stone'); x.poly(pts,None,stroke='#f3d9a8',w=3,close=False)
            yb=mix(Y+11.0*S,Y+30*S,d)+math.sin(t*1.5)*1.5; longbox(x,X0,yb,S,8)
            for i,u in enumerate((14,52,90,128)): hh=6.4*S*fil; x.rect(X0+u*S,yb-1.5*S-6.6*S,30*S,6.6*S,None,1,stroke='#9fd8ff',lw=3); x.rect(X0+u*S+2,yb-1.5*S-hh,30*S-4,hh,'#3f9dff',.8)
            for u in(45,135): barge(x,X0+u*S,Y+3,S,1,(yb-TH*S-Y)/S)
            k=sg(t,fr(q,4,.10),.4); x.lab(X0+29*S,yb-5*S,130,Y+38*S,'Tanks fill with water',k*(1-sg(t,fr(q,4,.60),.4)),size=46,col='#9fd8ff'); x.arrow(X0+90*S,yb+16,X0+90*S,yb+100,'cut',16,win(t,fr(q,4,.42),q[4][1]+.6,.3)); x.text('Slightly too heavy',X0+94*S,yb+76,44,'cut',win(t,fr(q,4,.42),q[4][1]+.6,.3),'l','b',sh=1)
            x.text('Barge',X0+135*S+230,Y-34,40,'txt',sg(t,fr(q,4,.80)),'l','b',sh=1); x.text('Trench',1590,Y+26*S,40,'mut',sg(t,b[4]+.4),'r','b',sh=1) if False else None
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)
    if a>0:
        def f():
            cam=KX([(b[5]-.2,-1010,-14,14,9,640,900,520,1.5),(D,-960,-16,6,8,500,900,520,1.5)])(t); d=ss((t-b[5]-.1)/2.6); ocean(x,cam,front=0,t=t,fill=0); bridges(x,cam,1,0,0,t,0,0,.001,0); rampcut(x,cam,-1); island(x,cam,-1,1,True,0,True,t,False); us=np.linspace(-HT,-HT+EL,9); dz=mix(18,0,d); 
            band(x,cam,np.linspace(-HT,HT,60),lambda u:tb(u)-1.6,tb,'stone'); f_=lambda o:(lambda u:tb(u)+o+dz); band(x,cam,us,f_(0),f_(TH),'#22313b'); ht=12; band(x,cam,us,f_(0),f_(1.6),'cut',1,hatch=ht); band(x,cam,us,f_(TH-1.6),f_(TH),'cut',1,hatch=ht)
            for u in(-HT+1,-HT+EL-1): segs(x,cam,[[u,YC,tb(u)+dz]],[[u,YC,tb(u)+TH+dz]],'steel',7)
            for u in(-HT+45,-HT+135):
                bx(x,cam,u-24,u+24,-26,26,0,3.6,(hx('#5f7680'),hx('#40535c'),hx('#8fa3ab'))); segs(x,cam,[[u-9,YC,3],[u+9,YC,3]],[[u-9,YC,min(-1,tb(u)+TH+dz)],[u+9,YC,min(-1,tb(u)+TH+dz)]],'#e8eef0',3); bx(x,cam,u-12,u+12,-20,20,3.6,8,(P['steel'],hx('#b98f2f'),hx('#ffe39a')))
            k=sg(t,b[5]+.2,.4); x.text('May 2013',934,190,64,'steel',k,'l','b',sh=1); h=96*cl((t-fr(q,5,.45))/1.9); k=sg(t,fr(q,5,.42),.4); big(x,f'{h:.0f} hours',930,330,140,'txt',k); clockf(x,1570,270,84,h/4,k); x.text('First piece',cam.p1(-HT+90,YC,tb(-HT+90)+TH/2)[0],cam.p1(-HT+90,YC,tb(-HT+90)+TH/2+dz)[1]+14,40,'txt',sg(t,b[5]+.6),'c','b',sh=1)
        grp(x,a,f)
    gauge2(x,(0,12) if t<b[4] else (-45,0),txt='Water' if t<b[4] else 'Trench')

# 7 ---------------------------------------------------------------
RUB='#3fbf8a'
def gina(x,X0,X1,Y,h,a=1.):
    """rubber gasket in section between the faces X0 (old piece) and X1 (new piece); round nose toward the old piece"""
    w=X1-X0
    if w<=1: return
    b=h*(1+.45*cl((26-w)/26)); c=x.c; c.move_to(X1,Y-b); c.line_to(X1-w*.45,Y-b*.95); c.curve_to(X0-w*.02,Y-b*.55,X0-w*.02,Y+b*.55,X1-w*.45,Y+b*.95); c.line_to(X1,Y+b); c.close_path(); x.col(RUB,a); c.fill_preserve(); x.col('txt',.8*a); c.set_line_width(2.5); c.stroke()
def endpiece(x,X,Y,S,side,L=60.,a=1.,full=False):
    """end of a piece in section. side -1: it lies left of X, +1: right of X"""
    w=L*S; X0=X-w if side<0 else X; h=TH*S; x.rect(X0,Y-h,w,h,'#22313b',a); x.conc(X0,Y-h,w,1.5*S,a,12,False); x.conc(X0,Y-1.5*S,w,1.5*S,a,12,False); x.rect(X0,Y-h+2.1*S,w,.35*S,'#ffe2a8',.6*a)
    u=X-side*-1.8*S; x.rect(u-.45*S,Y-h+1.5*S,.9*S,h-3*S,'steel',a)
    if full: u=X+side*(L-1.8)*S; x.rect(u-.45*S,Y-h+1.5*S,.9*S,h-3*S,'steel',a)
    x.line(X0,Y-h,X0+w,Y-h,'txt',2,.6*a); x.line(X0,Y,X0+w,Y,'txt',2,.6*a); x.line(X,Y-h,X,Y-h+1.5*S,'txt',2,.7*a); x.line(X,Y-1.5*S,X,Y,'txt',2,.7*a)
def seabox(x,t,Y,top='#256f8c',bot='#0c3550'):
    c=x.c; g=C.LinearGradient(0,0,0,Y); g.add_color_stop_rgb(0,*hx(top)); g.add_color_stop_rgb(1,*hx(bot)); c.set_source(g); c.rectangle(0,0,W,Y); c.fill(); r=np.random.default_rng(12)
    for i in range(60): X=(r.random()*W+t*14*(.4+r.random()))%W; x.circ(X,r.random()*Y,1.2+2*r.random(),'txt',.16)
def gravel(x,X,Y,w,h,a=1.,seed=4,z=9,col=('#6d6a64','#aaa69c')):
    x.rect(X,Y,w,h,'#7a766e',a); r=np.random.default_rng(seed); c=x.c; c.save(); c.rectangle(X,Y,w,h); c.clip()
    for i in range(int(w*h/(z*z*1.6))): u,v=X+r.random()*w,Y+r.random()*h; s=z*(.5+.6*r.random()); x.poly([(u+s*math.cos(g+i),v+s*.75*math.sin(g+i)) for g in(0,1.3,2.5,3.7,5.)],mixc(hx(col[0]),hx(col[1]),r.random()),a,stroke='ink',w=1,sa=.35*a)
    c.restore(); c.new_path()
def joint(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; Yb=700
    side_=(t<b[1]+.35) or t>b[2]-.15
    if side_ and t<b[6]+.35:
        zo=ss((t-b[4]+.1)/1.3)*(1-ss((t-fr(q,5,.52))/1.1)); S=mix(26.,6.3,zo); XL=mix(760,330,zo); Y=Yb-zo*120; seabox(x,t,Y); gravel(x,0,Y,W,1.6*S+10,1,4,mix(11,6,zo)); x.rect(0,Y+1.6*S+10,W,H,'mud2')
        contact=2.2; closed=.75; g=mix(15,9.5,ss(t/3.)); g=mix(g,contact,ss((t-b[2])/((fr(q,2,.45)-b[2])))); g=mix(g,closed,ss((t-fr(q,5,.40))/2.2)); XR=XL+g*S; h=TH*S
        endpiece(x,XL,Y,S,-1,70 if zo<.5 else 60); endpiece(x,XR,Y,S,1,180,full=True)
        # chamber between the steel walls
        wat=1-ss((t-b[3]+.05)/1.7); x0,x1=XL-1.35*S,XR+1.35*S; top,bot=Y-h+1.5*S,Y-1.5*S
        if t>fr(q,2,.40): x.rect(x0,top,x1-x0,bot-top,'#0f1c26'); x.rect(XL,Y-h+.4*S,XR-XL,h-.8*S,'#0f1c26'); wh=(bot-top)*wat; x.rect(x0,bot-wh,x1-x0,wh,'#3f9dff',.85); x.rect(XL,Y-h+.4*S,XR-XL,1.1*S,'#3f9dff',.85*(wat>.97)); x.rect(XL,bot,XR-XL,1.1*S,'#3f9dff',.85*(wat>.02))
        gw=min(2.2,g)*S; 
        for yy in(Y-h+.75*S,Y-.75*S): gina(x,XR-gw,XR,yy,.62*S)
        # jack on the roof
        k=win(t,b[2]-.1,b[3]-.1,.4)
        if k>0: yy=Y-h-1.4*S; x.rect(XL-6*S,yy-.7*S,4.4*S,1.4*S,'#8fa3ab',k,r=5); x.rect(XL-1.6*S,yy-.28*S,XR-XL+4.*S,.56*S,'#e8eef0',k); x.rect(XR+2.4*S,yy-1.*S,1.4*S,2.4*S,'#8fa3ab',k); x.text('Jack',XL-3.8*S,yy-1.5*S,44,'txt',k,'c','b',sh=1); x.arrow(XR+13*S,Y-h/2,XR+7*S,Y-h/2,'txt',16,k*(t<fr(q,2,.5)))
        k=win(t,b[0]+.2,b[1]+.1,.4); x.text('In place',XL-13*S,Y-h/2+14,50,'mut',k,'c','b',sh=1); x.text('New piece',XR+13*S,Y-h/2+14,50,'txt',k,'c','b',sh=1); big(x,'?',(XL+XR)/2,Y-h/2+80,230,'cut',k*sg(t,fr(q,0,.45)),'c')
        k=win(t,fr(q,2,.52),b[3]+.1,.35); x.lab((XL+XR)/2,Y-h/2,XL+190,210,'Trapped seawater',k,size=52,col='#9fd0ff')
        if 0<wat<1: k=win(t,b[3]-.05,b[3]+1.7,.25); x.rect(x0-10*S,bot-1.0*S,10*S,.7*S,'#8fa3ab',k); [x.circ(x0-10*S+((t*3+i/7)%1)*-60,bot-.5*S+((t*3+i/7)%1)**2*60,7,'#7cc7ff',k) for i in range(7)]
        k=win(t,fr(q,4,.06),fr(q,4,.60),.35); x.text('Almost nothing',(x0+x1)/2,Y+150 if zo>.3 else Y-h-60,46,'good',k,'c','b',sh=1); x.arrow((x0+x1)/2,Y+106,(x0+x1)/2,Y+14,'good',7,k*zo)
        far=XR+180*S; k=sg(t,fr(q,4,.52),.5)*(zo>.4 or t<b[5])*min(1,zo*2)
        if k>0:
            for i in range(6): yy=Y-h+8+i*(h-16)/5; pu=8*math.sin(t*5+i); x.arrow(far+150+pu,yy,far+10,yy,'#9fd0ff',9,k)
            x.text('The whole sea',far-60,Y-h-46,50,'#9fd0ff',k*(1-sg(t,b[5]-.1,.3)),'c','b',sh=1); big(x,f'≈ {17000*eo((t-fr(q,5,.12))/1.):,.0f} metric tons',900,300,130,'txt',k*sg(t,fr(q,5,.10)),'c')
        k=sg(t,fr(q,5,.66),.4)*(1-sg(t,b[6]-.1,.3)); x.text('Squeezed flat',XR+.4*S+110,Y-h-70,56,RUB,k,'l','b',sh=1); x.line(XR-gw/2,Y-h+.3*S,XR+110,Y-h-64,RUB,3,k); x.arrow(XR+15*S,Y-h/2,XR+5*S,Y-h/2,'#9fd0ff',22,k)
    a=sg(t,b[1]-.1,.4)*(1-sg(t,b[2]-.2,.35))
    if a>0:
        def f():
            flat(x); S=30.; X,Y=880,690; xf=lambda p:np.stack([X+p[:,0]*S,Y-p[:,1]*S],1); hgeom(x,BOXO,xf,'cut',1.,14); inn=Polygon([(-17.1,1.6),(17.1,1.6),(17.1,8.6),(15.2,9.8),(-15.2,9.8),(-17.1,8.6)]); x.poly(xf(np.array(inn.exterior.coords)),'steel',1,stroke='ink',w=3); [x.line(X+u*S,Y-1.8*S,X+u*S,Y-9.6*S,'ink',3,.35) for u in range(-15,16,3)]; x.line(X-17*S,Y-5.6*S,X+17*S,Y-5.6*S,'ink',3,.35)
            k=ss((t-b[1]-.1)/1.9); R=np.array(BOXO.buffer(-.8).exterior.coords); R=np.vstack([R]); u=np.r_[0,np.cumsum(np.hypot(*np.diff(R,axis=0).T))]; v=np.linspace(0,u[-1]*k,90); P0=xf(np.stack([np.interp(v,u,R[:,0]),np.interp(v,u,R[:,1])],1)); x.poly(P0.tolist(),None,stroke='ink',w=32,close=False,sa=.6); x.poly(P0.tolist(),None,stroke=RUB,w=22,close=False)
            p=xf(np.array([[13,TH-.8]]))[0]; x.lab(p[0],p[1],p[0]+60,210,'Rubber gasket',sg(t,fr(q,1,.55)),size=54,col=RUB); x.text('Steel wall',X,Y-5*S,50,'ink',sg(t,b[1]+.3),'c','b'); x.text('End of one piece',X,Y+62,40,'mut',sg(t,b[1]+.2),'c','sb'); human(x,X-TW/2*S-56,Y,1.78*S)
        grp(x,a,f)
    a=sg(t,b[6]-.1,.4)
    if a>0:
        def f():
            seabox(x,t,H,'#2f87a3','#082436'); x.line(0,150,W,150,'#bfe4ee',3,.6)
            for i,(Y,ft) in enumerate(((330,'50 ft'),(560,'100 ft'),(790,'150 ft'))):
                k=sg(t,b[6]+i*.45,.4); S=11.; h=TH*S; n=i+1; gp=(1.9-.55*i)*S; XL=560; XR=XL+gp; x.rect(XL-300,Y-h,300,h,'cut',k); x.rect(XL-300,Y-h+1.5*S,300-1.3*S,h-3*S,'#22313b',k); x.rect(XR,Y-h,430,h,'cut',k); x.rect(XR+1.3*S,Y-h+1.5*S,430-2.6*S,h-3*S,'#22313b',k); x.rect(XL-1.3*S,Y-h+1.5*S,gp+2.6*S,h-3*S,'#0f1c26',k)
                for yy in(Y-h+.75*S,Y-.75*S): gina(x,XL,XR,yy,.62*S,k)
                for j in range(4): yy=Y-h+12+j*(h-24)/3; x.arrow(XR+430+(70+70*n)*k+5*math.sin(t*5+j),yy,XR+440,yy,'#9fd0ff',8+2*n,k)
                x.text(ft,190,Y-h/2+20,60,'txt',k,'c','an',sh=1); x.text(('Tight','Tighter','Tightest')[i],1345,Y-h/2+18,54,RUB,k,'l','b',sh=1)
        grp(x,a,f)
    gauge2(x,(-46,-33),txt='Joint')

# 8 ---------------------------------------------------------------
def bed(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[2]+.35)
    if a>0:
        S=4.6; Y=520; sink=ss((t-fr(q,1,.05))/2.2); seabox(x,t,Y+8); soft=lambda X:Y+(46*sink*math.exp(-((X-860)/330)**4))+ (3*math.sin(X*.013+t*1.4) if t<b[1] else 0); xs=np.linspace(0,W,97); x.poly([(u,soft(u)) for u in xs]+[(W,H),(0,H)],'mud'); x.poly([(u,soft(u)+150) for u in xs]+[(W,H),(0,H)],'mud2'); x.poly([(u,soft(u)) for u in xs],None,stroke='#f3d9a8',w=3,close=False); r=np.random.default_rng(3)
        for i in range(90): u=r.random()*W; v=r.uniform(20,330); x.line(u,soft(u)+v,u+30,soft(u+30)+v,'ink',1.6,.2)
        w=(180*S)*.78
        for i,X0 in enumerate((860-1.5*w-14,860-.5*w,860+.5*w+14)): d=46*sink if i==1 else 0; longbox(x,X0,Y+d,S*1.0,8,1,True,L=180*.78,lights=True)
        k=win(t,fr(q,0,.42),b[1]-.1,.4); big(x,'MUD',860,Y+190,150,'#f0d5a0',k,'c')
        for i in(0,1,3,4): x.arrow(300+i*280,Y+20,300+i*280,Y+84+8*math.sin(t*4+i),'cut',11,win(t,fr(q,0,.72),b[1]-.1,.3))
        k=sg(t,fr(q,1,.52),.4)
        if k>0:
            r=np.random.default_rng(5)
            for X1 in(860-.5*w-7,860+.5*w+7):
                x.circ(X1,Y-20,74+5*math.sin(t*7),None,k,stroke='cut',w=7)
                for i in range(26): f0=(r.random()+t*1.3)%1; e=1 if i%2 else -1; x.circ(X1+e*f0*130*(.4+.6*r.random()),Y-TH*S+16+54*f0**2,4,'#bfe4f6',k*(1-f0))
            x.text('Joints open',860,Y-TH*S-110,64,'cut',k,'c','b',sh=1)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            Y=430; seabox(x,t,Y); x.rect(0,Y,W,H,'mud'); x.rect(0,Y+190,W,H,'mud2'); x.line(0,Y,W,Y,'#f3d9a8',3); u=cl((t-fr(q,2,.30))/(q[2][1]-fr(q,2,.30))); d=95*(u**.8); X=480
            for i in range(3): x.conc(X-150+i*130,Y-30+d,44,300,1,11)
            x.rect(X-190,Y-66+d,380-20,40,'#c9d3d6'); k=eo((t-b[2]-.6)/.7); hh=150*k; x.rect(X-160,Y-66-hh+d-(1-k)*200,300,hh,'steel'); x.text('Test load',X-10,Y-66-hh/2+16+d-(1-k)*200,46,'ink',k,'c','b')
            x.line(X-260,Y-30,X+260,Y-30,'txt',3,.7,dash=[12,9]); x.arrow(X+230,Y-26,X+230,Y-28+d,'cut',10,sg(u,.1,.2))
            panel(x,960,170,680,500,.9,1); G0,G1,H0,H1=1030,1590,250,600; x.line(G0,H0,G0,H1,'txt',3); x.line(G0,H0,G1,H0,'txt',3); x.text('Sinking',G0+4,H0-18,34,'mut',1,'l','sb'); x.text('Time',G1,H0-18,34,'mut',1,'r','sb'); P0=[(mix(G0,G1,v),H0+320*(v**.8)*(.92+.08*math.cos(v*30))) for v in np.linspace(0,max(.01,u),50)]; x.poly(P0,None,stroke='cut',w=8,close=False); x.circ(*P0[-1],11,'cut'); PS=[(mix(G0,G1,v),H0+150*(1-math.exp(-v*5))) for v in np.linspace(0,1,40)]; c.set_dash([12,9]); x.poly(PS,None,stroke='good',w=4,close=False,sa=.7); c.set_dash([]); x.text('should level off',G1,H0+128,34,'good',sg(t,b[2]+.8),'r','sb',sh=1); x.text("It doesn't stop",G0+40,H1+6,46,'cut',sg(t,fr(q,2,.62)),'l','b',sh=1)
            k=sg(t,fr(q,2,.86),.25); x.line(X-210,Y-250,X+200,Y+300,'cut',18,k); x.line(X+200,Y-250,X-210,Y+300,'cut',18,k)
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            Y=420; seabox(x,t,Y,'#2f87a3','#17536e'); x.rect(0,Y,W,H,'mud'); x.rect(0,Y+300,W,H,'clay'); x.line(0,Y,W,Y,'#f3d9a8',3); x.line(0,Y+300,W,Y+300,'ink',3,.4); x.poly([(0,150),(150,150),(330,Y),(330,Y+300),(0,Y+300)],'sand'); [x.rect(320+e*-120,130+(1-e)*130,8,Y+210-(1-e)*130,'steel') for e in(0,1)]; x.text('Island',84,330,44,'ink',1,'c','b')
            n=16; p=cl((t-b[3]-.2)/(q[3][1]-b[3]+.1))*n; 
            for i in range(n):
                X=410+i*80; k=cl(p-i)
                if k<=0: continue
                dn=ss(k/.45); up=ss((k-.45)/.55); 
                hs=300*up; x.rect(X-22,Y+300-hs,44,hs,'sand'); [x.circ(X-22+((j*17+i*7)%44),Y+300-hs+((j*31)%max(1,int(hs)+1)),2.4,'ink',.35) for j in range(int(hs/14))]
                if k<1: x.rect(X-18,Y+300*dn-300*up-900,36,900,'#8fa3ab',1,stroke='txt',lw=2); [x.line(X+e*(34+8*math.sin(t*30)),Y+300*dn-300*up-60,X+e*(34+8*math.sin(t*30)),Y+300*dn-300*up-10,'txt',4,.6) for e in(-1,1)]
            x.text('Sand columns',1010,Y+372,56,'#ffe2a8',sg(t,fr(q,3,.34)),'c','b',sh=1); x.text('Soft mud turns stiff',1010,Y+430,44,'good',sg(t,fr(q,3,.80)),'c','b',sh=1); note(x,'Schematic')
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            Y=640; seabox(x,t,Y); x.rect(0,Y,W,H,'mud'); k1=ss((t-b[4]-.1)/2.2); k2=cl((t-fr(q,4,.34))/3.); X0,X1=120,1240; hr=np.random.default_rng(8)
            c.save(); c.rectangle(X0,0,(X1-X0)*k1,H); c.clip(); gravel(x,X0,Y-64,X1-X0,74,1,6,30,('#5b5148','#97877a')); c.restore(); c.new_path()
            if k2>0:
                xe=mix(X0,X1,k2); c.save(); c.rectangle(X0,0,xe-X0,H); c.clip(); gravel(x,X0,Y-104,X1-X0,42,1,7,10); c.restore(); c.new_path(); x.line(X0,Y-104,xe,Y-104,'#f3f0e6',4)
                if k2<1: x.rect(xe-26,-10,52,Y-150,'#8fa3ab',1,stroke='txt',lw=2); x.poly([(xe-26,Y-162),(xe+26,Y-162),(xe+44,Y-104),(xe-44,Y-104)],'#8fa3ab',1,stroke='txt',w=2); [x.circ(xe-14+28*((i*.37)%1),((t*2.2+i/12)%1)*(Y-150),5,'#c9c4b8',.9) for i in range(12)]
            x.text('Rocks',X0+20,Y+54,46,'#d9c8b4',sg(t,b[4]+.6),'l','b',sh=1); x.text('Gravel bed',X0+20,Y-130,50,'txt',sg(t,fr(q,4,.42)),'l','b',sh=1); human(x,1200,Y-104 if k2>=1 else Y-64,78,a=.95*sg(t,b[4]+1.4)) if False else None
            k=sg(t,fr(q,4,.60),.5)
            if k>0:
                panel(x,1300,240,350,330,.9,k); yy=440; x.line(1330,yy-48,1510,yy-48,'good',5,k,dash=[12,8]); x.line(1330,yy+48,1510,yy+48,'good',5,k,dash=[12,8]); P0=[(1330+i*9,yy+20*math.sin(i*.9)*math.cos(i*.37)) for i in range(21)]; x.poly(P0,None,stroke='#f3f0e6',w=7,close=False,sa=k); x.dim(1534,yy-48,1534,yy+48,'',k); x.text('1½ in',1552,yy+14,40,'txt',k,'l','an'); x.text('Flat to within',1475,306,36,'mut',k,'c','sb')
            k=sg(t,fr(q,4,.80),.6); big(x,'≈ 150 ft down',680,300,120,'txt',k,'c')
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)
    if a>0:
        def f():
            flat(x); Y0=250; IN=62; y=lambda i:Y0+i*IN; X=1290; x.rect(X-34,Y0-16,90,9*IN+30,'steel',1,r=6)
            for i in range(37): L=62 if i%4==0 else 34 if i%2==0 else 20; x.line(X-34,y(i/4),X-34+L,y(i/4),'ink',4 if i%4==0 else 2)
            for i in range(10): x.text(str(i),X+44 if i else X+44,y(i)+(12 if i else 12),32,'ink',1,'r','b')
            x.text('inches',X+80,Y0+16,34,'mut',1,'l','sb'); k=sg(t,b[5]+.2,.5); x.rect(300,y(6),940,2*IN,'cut',.30*k,stroke='cut',lw=3); x.text('Expected: 6 to 8 in',330,y(7)+16,52,'cut',k,'l','b',sh=1); d=2.2*ss((t-fr(q,5,.62))/1.4); x.line(260,Y0,1240,Y0,'txt',3,.7,dash=[12,9]); x.conc(480,y(d)-120,560,120); x.text('Tunnel',760,y(d)-44,52,'ink',1,'c','b'); k=sg(t,fr(q,5,.72),.4); x.arrow(400,Y0,400,y(d),'good',12,k); x.text('A little over 2 in',500,y(d)+62,56,'good',k,'l','b',sh=1)
        grp(x,a,f)
    gauge2(x,(-54,-44),txt='Bed')

# 9 ---------------------------------------------------------------
def diver(x,X,Y,h,a=1.,t=0.,d=1):
    """diver with a lamp, swimming down"""
    c=x.c; c.save(); c.translate(X,Y); c.rotate(.9*d); c.scale(d,1); u=h/6.; x.rect(-u*2.4,-u*.55,u*3.4,u*1.1,'#e9dcc6',a,r=u*.4); x.circ(u*1.6,0,u*.62,'steel',a); x.rect(-u*2.0,-u*1.05,u*2.,u*.5,'#8fa3ab',a,r=u*.2)
    for e in(-1,1): k=.25*math.sin(t*4+e); x.line(-u*2.3,e*u*.25,-u*4.2,e*u*.3+k*u,'#e9dcc6',u*.42,a); x.poly([(-u*4.1,e*u*.3+k*u-u*.2),(-u*5.5,e*u*.45+k*u*1.6),(-u*4.1,e*u*.3+k*u+u*.2)],'cut',a)
    x.line(u*.6,u*.3,u*2.6,u*1.0,'#e9dcc6',u*.36,a); c.restore(); c.new_path()
def calen(x,X,Y,m,y,a=1.):
    x.rect(X,Y,230,210,'#fff4e2',a,r=12); x.rect(X,Y,230,66,'cutd',a,r=12); x.rect(X,Y+40,230,26,'cutd',a); x.text(m,X+115,Y+48,38,'txt',a,'c','b'); x.text(y,X+115,Y+165,84,'ink',a,'c','an')
def trench_(x,t,Y=250,S=7.4,fill=True,bot='mud2'):
    dusk2(x,Y); x.rect(0,Y-1,W,14,'#dba468'); sea2(x,0,Y,W,47*S,t); pts=[(0,Y+10*S),(90,Y+10*S),(245,Y+46*S),(1672,Y+46*S),(1800,Y+10*S),(W,Y+10*S)]; x.poly(pts+[(W,H),(0,H)],bot); x.poly(pts,None,stroke='#f3d9a8',w=3,close=False)
def swell(x,t,Y,amp=26,c0='#2b6a80',c1='#0b2a3d',ph=0.):
    c=x.c; g=C.LinearGradient(0,Y,0,H); g.add_color_stop_rgb(0,*hx(c0)); g.add_color_stop_rgb(1,*hx(c1)); c.move_to(0,H); [c.line_to(i,Y+swy(i,t,amp,ph)) for i in range(0,W+20,20)]; c.line_to(W,H); c.close_path(); c.set_source(g); c.fill()
def swy(X,t,amp=26,ph=0.): return amp*math.sin(X*.0068+t*1.9+ph)+amp*.45*math.sin(X*.017-t*2.6+ph)
def fifteen(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; S=7.4; Y=250; a=float(t<b[1]+.35)
    if a>0:
        trench_(x,t); gravel(x,250,Y+44.4*S,1418,1.7*S,1,4,8); X0=290+20*math.sin(t*.4); yb=Y+11*S+2*math.sin(t*1.5); longbox(x,X0,yb,S,8,1,True,inner='#1c2a34'); x.text('15',X0+90*S,yb-2.6*S,58,'steel',1,'c','an',sh=1); [barge(x,X0+u*S,Y+3,S,1,.2) for u in(45,135)]
        calen(x,1400,640,'NOVEMBER','2014',sg(t,fr(q,0,.28),.4)); dn=ss((t-fr(q,0,.40))/2.8)
        for i in range(2):
            X=880+i*150; yd=mix(yb+40,Y+38*S,dn)+6*math.sin(t*2+i); x.line(X-20,Y+4,X,yd,'#e8eef0',2.5,.7); g=C.RadialGradient(X+40,yd+40,4,X+40,yd+40,150); g.add_color_stop_rgba(0,*hx('#ffe9b0'),.55); g.add_color_stop_rgba(1,*hx('#ffe9b0'),0); c.set_source(g); c.arc(X+40,yd+40,150,0,7); c.fill(); diver(x,X,yd,76,1,t)
        k=sg(t,fr(q,0,.72),.4); x.text('Divers',1130,Y+31*S,46,'txt',k,'l','b',sh=1); x.circ(960,Y+45*S,70+6*math.sin(t*6),None,k*sg(t,fr(q,0,.86),.3),stroke='cut',w=6)
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            seabox(x,t,H,'#17536e','#0b2a3d'); Y0=620; gravel(x,0,Y0,W,H-Y0,1,5,58,('#6d6a64','#b5b0a4')); k=ss((t-b[1]+.1)/1.0); hh=105*k; pts=[(i,Y0-hh+7*math.sin(i*.012)+4*math.sin(i*.031+1)) for i in range(0,W+20,20)]; x.poly(pts+[(W,Y0+16),(0,Y0+16)],'#8a7156',.96); x.poly(pts,None,stroke='#f0d5a0',w=4,close=False)
            r=np.random.default_rng(3); [x.circ(r.random()*W,Y0-r.random()*60*k,2.5+2*r.random(),'ink',.3) for i in range(160)]
            for i in range(50): u=(r.random()*W+t*20)%W; v=(r.random()*560+t*26*(.4+r.random()))%560; x.circ(u,v,2+3*r.random(),'#c9a57a',.5)
            x.rect(1180,300,96,340,'steel',1,r=5); IN=70; [x.line(1180,Y0-i*IN/4,1180+(52 if i%4==0 else 30),Y0-i*IN/4,'ink',4 if i%4==0 else 2.5) for i in range(0,18)]; [x.text(str(i),1262,Y0-i*IN+12,34,'ink',1,'r','b') for i in range(1,5)]; x.text('in',1228,330,30,'ink',1,'c','b')
            kk=sg(t,b[1]+.5,.4); x.dim(1130,Y0,1130,Y0-105,'',kk); x.text('1½ in of mud',1096,Y0-150,84,'txt',kk,'r','an',sh=1); x.text('Gravel, close up',120,800,44,'txt',sg(t,b[1]+.3),'l','b',sh=1); kk=sg(t,fr(q,1,.55),.35); big(x,'?',560,430,300,'cut',kk*(.75+.25*math.sin(t*5)),'c')
        grp(x,a,f)
    def home(tx,label=None,k=0.):
        """tow in a swell, seen from the side"""
        x.c.set_source_surface(sky('somb'),0,0); c.paint(); g=C.LinearGradient(0,0,0,620); g.add_color_stop_rgb(0,*hx('#18242c')); g.add_color_stop_rgb(1,*hx('#4a5a5c')); c.set_source(g); c.rectangle(0,0,W,640); c.fill(); swell(x,t,560,20,'#24505f','#173a4a',1.3); X=1180-(t-tx)*34; yy=622+swy(X,t)*.35
        c.save(); c.translate(X,yy); c.rotate(.012*math.sin(t*1.9)); x.rect(-520,-26,1040,96,'cut'); x.hatch([(-520,-26),(520,-26),(520,70),(-520,70)],a=.45); x.rect(-520,-26,1040,96,None,stroke='txt',lw=2,sa=.6); x.text('15',0,34,66,'txt',1,'c','an',sh=1); [human(x,-380+i*190,-26,46) for i in range(5)]; c.restore(); c.new_path()
        for i in range(2):
            X1=X-760-i*230; y1=626+swy(X1,t)*.8+i*18; c.save(); c.translate(X1,y1); c.rotate(.05*math.sin(t*1.9+i)); x.poly([(-86,-26),(78,-26),(66,34),(-60,34)],'#b8563f'); x.rect(-20,-74,62,50,'#fff4e2'); x.rect(-6,-108,20,36,'#24404f'); c.restore(); c.new_path(); x.line(X1+76,y1-10,X-520,yy+10,'#e8eef0',4)
        swell(x,t,690,26); r=np.random.default_rng(5); 
        for i in range(26): u=(r.random()*W+t*90)%W; x.line(u,700+swy(u,t)+r.random()*110,u+50*r.random()+20,700+swy(u+40,t)+r.random()*6+60*r.random(),'txt',2,.16)
        streaks(x,t,.5,y0=120,y1=520,n=16,sp=700)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            home(b[2]); k=sg(t,fr(q,2,.42),.5); x.arrow(520,270,240,270,'steel',22,k); x.text('Back home',560,292,76,'steel',k,'l','an',sh=1); x.text('First try: called off',120,390 if False else 200,46,'txt',sg(t,b[2]+.3)*(1-sg(t,fr(q,2,.38),.3)),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            Yb,SS=700,13.; dusk2(x,150); x.rect(0,149,W,14,'#dba468'); sea2(x,0,150,W,H,t); P0=[(0,330),(300,330),(760,Yb),(1190,Yb),(1650,330),(W,330)]; x.poly(P0+[(W,H),(0,H)],'mud2'); x.poly(P0,None,stroke='#f3d9a8',w=3,close=False); gravel(x,760,Yb-20,430,24,1,4,9)
            # mud on the left slope lets go
            k=ss((t-fr(q,3,.42))/2.0); top=[(330,322),(420,372),(520,455),(610,532),(700,606),(760,Yb-6),(700,Yb-48+10),(610,574),(520,498),(420,412)]; f0=1-.85*k; x.poly([(330,336),(430,372-26*f0),(540,462-34*f0),(650,550-34*f0),(740,650-16*f0),(760,Yb),(650,Yb-88),(540,Yb-176),(430,Yb-262)],'#8a7156',1)
            if k>0:
                w=430*k; pts=[(740,Yb-60*k)]+[(740+w*i/12,Yb-20-52*k*(1-.55*i/12)-5*math.sin(i*1.7)) for i in range(13)]+[(740+w,Yb-18),(740,Yb)]; x.poly(pts,'#8a7156',1,stroke='#f0d5a0',w=2); r=np.random.default_rng(9)
                for i in range(90): g=(r.random()+t*.9)%1; u=mix(360,1080,g); v=mix(330,Yb-60,min(1,(u-330)/430))-20-70*r.random(); x.circ(u,v,4+7*r.random(),'#a78a66',.6*win(t,fr(q,3,.42),fr(q,3,.42)+3.,.5))
                x.arrow(470,350,650,500,'cut',14,win(t,fr(q,3,.42),q[3][1],.4))
            calen(x,1400,60,'FEBRUARY','2015',sg(t,b[3]+.1,.4)); k=sg(t,fr(q,3,.82),.5); x.lab(960,Yb-46,1030,470,'Up to 2 ft of mud',k,size=58,col='cut'); x.text('Trench, seen from the end',975,Yb+70,40,'mut',sg(t,b[3]+.5),'c','b',sh=1); note(x,'Mud layer exaggerated')
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            c.set_source_surface(sky('somb'),0,0); c.paint(); n=11
            for i in range(n): X=330+i*118; hd=sg(t,b[4]+.5+i*.05,.6); human(x,X,700,250,mixc(P['txt'],P['mut'],.55),.95,True)
            x.rect(200,700,1380,8,'mut',.5); big(x,'Home again',890,340,140,'txt',sg(t,b[4]),'c')
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)*(t<b[6]+.35)
    if a>0:
        def f():
            topsea(x,t); st=ss((t-fr(q,5,.72))/1.0); c.save(); L=smooth([(-10,150),(260,190),(520,150),(700,60),(760,-10)],4,8,60); c.move_to(-10,-10); [c.line_to(*p) for p in L]; c.close_path(); x.col('#7d7550'); c.fill_preserve(); x.col('#e7cf9c'); c.set_line_width(5); c.stroke(); c.restore()
            r=np.random.default_rng(6); cl_=1-ss((t-fr(q,5,.80))/2.2)
            for i in range(230):
                f0=(r.random()+t*.075)%1; u=mix(560+r.uniform(-200,200),1240+r.uniform(-160,160),f0); v=mix(330+r.uniform(-90,110),640+r.uniform(-70,90),f0**1.2); x.circ(u,v,14+26*f0,'#b08c5e',.17*cl_*math.sin(math.pi*min(1,f0*1.15+.05)))
            n=0; BT=[(r.uniform(300,860),r.uniform(270,470)) for _ in range(34)]
            for i,(u,v) in enumerate(BT):
                sp=mixc(hx('#d9a13f'),hx('#7d8a90'),cl(st*3-i/17)); x.poly([(u-24,v-8),(u+15,v-8),(u+25,v),(u+15,v+8),(u-24,v+8)],sp,1,stroke='ink',w=1.5); x.rect(u-14,v-4,18,8,'#c9a36c' if st*3-i/17<1 else '#5f7680')
            x.rect(1130,560,30,210,'#a9a094',0); c.set_dash([16,11]); x.line(1290,520,1290,850,'cut',24,.45); c.set_dash([]); x.text('Tunnel trench',1340,640,48,'cut',1,'l','b',sh=1); x.arrow(930,420,1130,540,'#e2bd86',14,cl_*(.7+.3*math.sin(t*4))); x.text('Mud drifts down',1010,410,48,'#ffe2b8',cl_*sg(t,b[5]+.6),'l','b',sh=1); x.text('Ships digging sand',330,250,50,'steel',sg(t,b[5]+.3)*(1-.6*st),'l','b',sh=1); k=sg(t,fr(q,5,.72),.4); big(x,'100+ ships stopped',890,800 if False else 330,0.1,'good',0); x.text('100+ ships stopped',1010,300,96,'good',k,'l','an',sh=1); note(x,'Schematic map')
        grp(x,a,f)
    a=sg(t,b[6]-.1,.4)
    if a>0:
        def f():
            trench_(x,t); gravel(x,250,Y+44.4*S,1418,1.7*S,1,4,8); d=ss((t-b[6]-.1)/(fr(q,6,.44)-b[6])); yb=mix(Y+11*S,Y+44.4*S,d); 
            x.rect(0,yb*0+Y+44.4*S-TH*S,262,TH*S,'cut',0); longbox(x,290,yb,S,8,1,True,inner='#1c2a34'); x.text('15',290+90*S,yb-2.6*S,58,'steel',1,'c','an',sh=1); [barge(x,290+u*S,Y+3,S,1,max(.2,(yb-TH*S-Y)/S)) for u in(45,135)]; calen(x,1400,640,'MARCH','2015',sg(t,b[6]+.1,.4)); k=sg(t,fr(q,6,.22),.4); big(x,'Third try',130,740,96,'txt',k)
            k=sg(t,fr(q,6,.44),.4); x.line(260,yb+4,1650,yb+4,'good',7,k*(1-.5*sg(t,fr(q,6,.6)))); k=sg(t,fr(q,6,.74),.6); [human(x,290+(45 if i<6 else 135)*S-150+(i%6)*60,Y-3.4*S+2,54,a=k) for i in range(12)]; x.text('Silence',980,Y+60 if False else 700,72,'#dfe6e8',k*sg(t,fr(q,6,.80),.6),'c','b',sh=1)
        grp(x,a,f)
    gauge2(x,(-46,0),txt='No. 15')

# 10 --------------------------------------------------------------
VX=2.
def blocks(x,X,Y,S,cx=0.,bend=None,ten=1.,a=1.,cutten=0.,L=180.,gap=0.,n=8,slip=0.):
    """eight blocks from the side with the steel cables that clamp them"""
    w=L*S/n; h=TH*S*VX; bend=bend or (lambda u:0.)
    for i in range(n):
        X0=X+i*(w+gap); y0=Y+bend((i+.5)/n)+(slip*(1 if i%2 else -1)); ang=(bend((i+1)/n)-bend(i/n))/w; c=x.c; c.save(); c.translate(X0+w/2,y0-h/2); c.rotate(math.atan(ang)); x.rect(-w/2,-h/2,w,h,'#22313b',a); x.conc(-w/2,-h/2,w,1.7*S*VX,a,10,False); x.conc(-w/2,h/2-1.7*S*VX,w,1.7*S*VX,a,10,False); x.rect(-w/2,-h/2,w,h,None,stroke='txt',lw=2.5,sa=.7*a); c.restore(); c.new_path()
    if ten>0:
        for e in(-h+.85*S*VX,-.85*S*VX):
            P0=[(X+(w+gap)*n*j/40,Y+e+bend(j/40)) for j in range(41)]; m=20; x.poly(P0[:int(m-6*cutten)+1],None,stroke='good',w=6,close=False,sa=ten*a); x.poly(P0[int(m+6*cutten):],None,stroke='good',w=6,close=False,sa=ten*a); [x.rect(P0[j][0]-(12 if j==0 else 0),P0[j][1]-13,12,26,'good',ten*a) for j in(0,-1)]
def buried(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; S=8.2; Y=230; sea_=Y+10*S; a=float(t<b[3]+.35)
    if a>0:
        dusk2(x,Y); x.rect(0,Y-1,W,14,'#dba468'); sea2(x,0,Y,W,20*S,t); fl=ss((t-fr(q,1,.42))/2.6); deep=sg(t,fr(q,0,.42),.8); XL,XR=330,1130; yb=Y+44.6*S; c.save(); 
        gl=C.LinearGradient(0,sea_,0,sea_+300); ground2(x,0,W,[(sea_,sea_+18*S,'mud'),(sea_+18*S,sea_+38*S,'mud2'),(sea_+38*S,H,'clay')])
        # normal tunnel on the left
        k0=1-.62*sg(t,b[1]-.1,.5); x.poly([(XL-30*S*.8,sea_),(XL-21*S,sea_+14.4*S),(XL+21*S,sea_+14.4*S),(XL+30*S*.8,sea_)],'fill',k0,stroke='#f3d9a8',w=2,sa=.4*k0); boxsec(x,XL,sea_+13.6*S,S,k0,t,1,gap=9); x.text('Most tunnels like this',XL,sea_+14.4*S+58,42,'txt',k0*sg(t,.4),'c','b',sh=1)
        if deep>0:
            tr=[(XR-46*S,sea_),(XR-22*S,yb+1.6*S),(XR+22*S,yb+1.6*S),(XR+46*S,sea_)]; lv=mix(yb+1.6*S,sea_,fl); g=C.LinearGradient(0,sea_,0,yb); g.add_color_stop_rgba(0,*hx('#256f8c'),deep); g.add_color_stop_rgba(1,*hx('#0f4059'),deep); c.move_to(*tr[0]); [c.line_to(*p) for p in tr[1:]]; c.close_path(); c.set_source(g); c.fill()
            if fl>0:
                c.save(); c.move_to(*tr[0]); [c.line_to(*p) for p in tr[1:]]; c.close_path(); c.clip(); pts=[(u,lv+6*math.sin(u*.03+t)) for u in range(700,1580,20)]; x.poly(pts+[(1580,H),(700,H)],'fill'); r=np.random.default_rng(4)
                for i in range(150): x.circ(700+r.random()*880,sea_+((r.random()*400+t*60)%max(1,lv-sea_+6)),2+3*r.random(),'#c9a57a',.7*(fl<.99))
                for i in range(200): v=yb-r.random()*37*S; x.line(700+r.random()*860,v,700+r.random()*860*0+700+20,v,'ink',0,0)
                c.restore(); c.new_path()
            x.poly(tr,None,stroke='#f3d9a8',w=3,close=False,sa=deep); gravel(x,XR-21*S,yb,42*S,1.6*S,deep,4,6); boxsec(x,XR,yb,S,deep,t,1,gap=9)
            k=win(t,fr(q,0,.62),b[1]+.1,.5); ships(x,mix(1900,XR,ss((t-fr(q,0,.60))/2.2)),Y,3.0,a=k,kind='tank',d=-1) if False else None
            sh=ss((t-fr(q,0,.58))/2.); ks=1-sg(t,b[1]+.2,.5); x.poly([(XR+(u*S*30-0)+(1-sh)*700,Y+v*S) for u,v in((-1,-7),(1,-7),(1,6.5),(.8,9),(-.8,9),(-1,6.5))],'#24404f',ks*sg(t,fr(q,0,.56),.3)); x.rect(XR-20*S+(1-sh)*700,Y-19*S,40*S,12*S,'#e9dcc6',ks*sg(t,fr(q,0,.56),.3)); x.text('Giant ship',XR+(1-sh)*700,Y+2.5*S,42,'txt',ks*sg(t,fr(q,0,.66)),'c','b')
            k=sg(t,fr(q,1,.72),.6)*(1-.0); x.dim(XR+33*S-20,sea_,XR+33*S-20,yb-TH*S,'',k); x.text('≈ 70 ft',XR+33*S+4,sea_+13*S,66,'txt',k,'l','an',sh=1); x.text('Mud',XR,sea_+12*S,60,'#fff0d0',fl*(1-sg(t,b[2]-.1,.3)),'c','b',sh=1)
            k=sg(t,b[2]-.05,.4)
            if k>0:
                [x.arrow(XR+u*S,yb-TH*S-150-8*math.sin(t*4),XR+u*S,yb-TH*S-8,'cut',18,k) for u in(-14,-5,5,14)]; [x.arrow(XL+u*S,sea_-60,XL+u*S,sea_+2.2*S-10,'cut',9,k) for u in(-10,10)]
                x.text('1x',XL,sea_-84,110,'txt',k,'c','an',sh=1); x.text('More than 3x',XR,sea_-84 if False else 200,110,'cut',k*sg(t,fr(q,2,.15)),'c','an',sh=1)
        c.restore()
    a=sg(t,b[3]-.1,.4)
    if a>0:
        def f():
            flat(x); S2=8.0; X0=140; Y1=540; HB=TH*S2*VX; e4=t>b[4]-.1
            if not e4:
                gp=mix(16,0,ss((t-fr(q,3,.22))/.9)); ten=sg(t,fr(q,3,.34),.6); cu=ss((t-fr(q,3,.82))/.6); blocks(x,X0-gp*3.5,Y1,S2,gap=gp,ten=ten,cutten=cu); k=win(t,fr(q,3,.40),fr(q,3,.74),.3); x.text('Steel cables clamp them together',860,Y1-HB-60,52,'good',k,'c','b',sh=1); x.text('8 blocks',860,Y1+80,60,'txt',sg(t,b[3]+.1),'c','b',sh=1); k=sg(t,fr(q,3,.78),.35); x.text('Normally: cut them',860,Y1-HB-60,56,'cut',k,'c','b',sh=1)
                for yy in(Y1-HB+.85*S2*VX,Y1-.85*S2*VX): [x.line(860+e*22,yy-24,860-e*22,yy+24,'cut',7,k) for e in(-1,1)]
            else:
                am=math.sin((t-b[4])*1.7); k=sg(t,b[4]-.05,.3); x.text("Lin's team left them in",860,230,64,'good',k,'c','b',sh=1); bend=lambda u:52*math.sin(math.pi*u)*(.5+.5*am); blocks(x,X0,Y1,S2,bend=bend,ten=1); x.rect(80,Y1+62,1560,8,'mut',0); xs=np.linspace(X0-60,X0+1500,60); x.poly([(u,Y1+bend(cl((u-X0)/(180*S2)))+6) for u in xs]+[(xs[-1],Y1+120),(xs[0],Y1+120)],'mud',1,stroke='#f3d9a8',w=2)
                [x.arrow(X0-110 if e<0 else X0+180*S2+110,Y1-HB/2,X0-14 if e<0 else X0+180*S2+14,Y1-HB/2,'good',18,k) for e in(-1,1)]; 
                for i,(s_,d,col) in enumerate((('They can flex a little',.42,'txt'),("They can't slide apart",.70,'txt'))): kk=sg(t,fr(q,4,d),.4); x.circ(500 if i==0 else 1010,Y1+206-14,10,'good',kk); x.text(s_,(500 if i==0 else 1010)+28,Y1+206,46,col,kk,'l','b',sh=1)
            note(x,'Height exaggerated')
        grp(x,a,f)
    gauge2(x,(-46,-10),txt='Tunnel')
