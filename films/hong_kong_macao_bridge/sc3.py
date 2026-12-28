from sc2 import *

# 11 --------------------------------------------------------------
def wedgep(X,Y,S,out=0.,dy=0.,dx=0.):
    """plug in section: 12 m at the top, 9.6 m at the bottom; out = how far its edges are pushed out (m)"""
    a=5.75+out; b=4.55+out; h=TH*S; return [(X-a*S+dx,Y-h+dy),(X+a*S+dx,Y-h+dy),(X+b*S+dx,Y+dy),(X-b*S+dx,Y+dy)]
def bubble_(x,X,Y,w,h,L,a=1.,tail=-1,size=44):
    if a<=0: return
    x.rect(X,Y,w,h,'#fff4e2',a,r=24); x.poly([(X+w/2+tail*30-18,Y+h-6),(X+w/2+tail*30+18,Y+h-6),(X+w/2+tail*70,Y+h+46)],'#fff4e2',a)
    for i,l in enumerate(L): x.text(l,X+w/2,Y+h/2+size*.35+(i-(len(L)-1)/2)*size*1.15,size,'ink',a,'c','b')
def gapsec(x,t,S=22.,Yb=660,XC=870,out=0.,dy=0.,wat=1.,closed=0.,lift=False,full=True):
    """both tunnel ends with the plug between them"""
    c=x.c; h=TH*S; seabox(x,t,Yb); gravel(x,0,Yb,W,1.7*S,1,4,11); x.rect(0,Yb+1.7*S,W,H,'mud2')
    for sd in(-1,1):       # slanted ends
        e0=XC+sd*6.6*S; e1=XC+sd*5.4*S; far=XC+sd*70*S; x.poly([(e0,Yb-h),(far,Yb-h),(far,Yb),(e1,Yb)],'#22313b'); 
        for y0,y1,in ((Yb-h,Yb-h+1.5*S),(Yb-1.5*S,Yb)): f=lambda y:mix(e0,e1,(y-Yb+h)/h); q_=[(f(y0),y0),(far,y0),(far,y1),(f(y1),y1)]; x.poly(q_,'cut'); x.hatch(q_,a=.5); x.poly(q_,None,stroke='txt',w=2,sa=.5)
        u=XC+sd*9.2*S; x.rect(u-.5*S,Yb-h+1.5*S,1.*S,h-3*S,'steel'); [x.rect(min(u+sd*(2+i*13)*S,u+sd*(11+i*13)*S),Yb-h+2.2*S,9*S,.35*S,'#ffe2a8',.6) for i in range(4)]
    if full:
        p=wedgep(XC,Yb,S,out,dy); x.poly(p,'#2a3b46'); ins=wedgep(XC,Yb,S,out-1.3,dy); top=[(p[0][0],p[0][1]),(p[1][0],p[1][1]),(p[1][0]-.17*S,p[1][1]+1.6*S),(p[0][0]+.17*S,p[0][1]+1.6*S)]; bot=[(p[3][0]-.17*S,p[3][1]-1.6*S),(p[2][0]+.17*S,p[2][1]-1.6*S),p[2],p[3]]
        for q_ in(top,bot): x.poly(q_,'cut'); x.hatch(q_,a=.5)
        x.poly(p,None,stroke='txt',w=3); b=.92
        for sd in(-1,1): u0,u1=XC+sd*(5.75+out)*S,XC+sd*(4.55+out)*S; x.line(u0,Yb-h+dy,u1,Yb+dy,'steel',9)
    return h
def topline(x,t,off,k=1.,lim=1.,Y=520):
    """the plug from above, moved off the centre line (off in inches, exaggerated)"""
    flat(x); B=250; ex=13.; x.line(80,Y,1660,Y,'txt',3,.8,dash=[26,14])
    for X0,X1 in((60,690),(1050,1680)): x.rect(X0,Y-B/2,X1-X0,B,'#b9ae9c',.95,stroke='txt',lw=3); [x.line(u,Y-B/2,u,Y+B/2,'ink',2,.35) for u in range(X0+90 if X0<500 else X0+100,X1,130)]; x.line(X0,Y,X1,Y,'ink',4,.8,dash=[26,14])
    d=off*ex; x.rect(698,Y-B/2+d,344,B,'cut',1,stroke='txt',lw=3); x.hatch([(698,Y-B/2+d),(1042,Y-B/2+d),(1042,Y+B/2+d),(698,Y+B/2+d)],a=.45); x.line(698,Y+d,1042,Y+d,'steel',6)
def wedge(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.35); G0,G1=430.,468.
    if a>0:
        cam=KX([(0,-100,-30,6,7,1500,900,520,3.2),(fr(q,0,.55),0,-30,3,7,1450,900,520,3.2),(b[1]-.2,449,-34,-4,6,420,900,540,1.6),(D,449,-34,-6,6,410,900,540,1.6)])(t); ocean(x,cam,front=0,t=t,fill=.0); bridges(x,cam,1,1,1,t,0); 
        for s in(-1,1): rampcut(x,cam,s); island(x,cam,s,1,True,1,True,t)
        us=np.linspace(-HT,HT,120); band(x,cam,us,lambda u:tb(u)-1.6,tb,'stone'); n=33*cl((t-.4)/2.4); k1=-HT+(G0+HT)*cl(n/29); tunnelcut(x,cam,-HT,k1,1,t,cars_=False,joints=True,gravel=False)
        if n>29: tunnelcut(x,cam,G1,mix(G1,HT,cl((n-29)/4)),1,t,cars_=False,gravel=False)
        k=win(t,.4,b[1]-.1,.4)*(1-sg(t,fr(q,0,.55),.4)); big(x,f'{int(n+.01)}',800,330,190,'txt',k,'r'); x.text('pieces down',830,322,64,'steel',k,'l','b',sh=1)
        k=sg(t,fr(q,0,.62),.5); A,B=cam.p1(G0,YC,tb(450)+TH),cam.p1(G1,YC,tb(450)+TH); 
        if k>0: pu=.5+.5*math.sin(t*5); m=cam.p1((G0+G1)/2,YC,tb(450)+TH/2); x.circ(m[0],m[1],100+8*pu,None,k,stroke='cut',w=7); x.text('One gap: about 40 ft',m[0],m[1]-170,66,'cut',k,'c','b',sh=1)
        note(x,'Tunnel shortened to 11 pieces, depth exaggerated')
    a=sg(t,b[1]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            S=22.; dn=ss((t-fr(q,1,.45))/(q[1][1]-fr(q,1,.45)+.5)); out=.75*ss((t-fr(q,2,.05))/1.4); dy=-520*(1-dn)-0; gapsec(x,t,S,out=out,dy=dy); X=870; yt=660-TH*S+dy
            x.line(X,-10,X,yt-90,'#e8eef0',7); [x.line(X+e*4.6*S,yt,X,yt-90,'#e8eef0',4) for e in(-1,1)] if t<b[2]+.6 else 0
            k=win(t,fr(q,1,.14),b[2]+.1,.35); big(x,'6,000 metric tons',1230,250,86,'txt',k,'l') if False else x.text('6,000 metric tons',1160,260,78,'txt',k,'l','an',sh=1); x.text('May 2, 2017',1160,330,50,'steel',win(t,fr(q,1,.55),b[2]+.1,.35),'l','b',sh=1); k=win(t,fr(q,1,.36),fr(q,1,.75),.3); x.text('Wider at the top',X,max(120,yt-20) if False else yt+110,38,'txt',0,'c','b',sh=1)
            if dn>=1 or t>b[2]-.1:
                k=win(t,b[2],fr(q,2,.62),.3); big(x,'54',X-40,330,150,'txt',k,'r'); x.text('jacks push outward',X-10,322,54,'steel',k,'l','b',sh=1)
                for i in range(5):
                    for sd in(-1,1): yy=660-TH*S+40+i*42; x.rect(X+sd*1.2*S-(0 if sd>0 else 70),yy-9,70,18,'#8fa3ab',k); x.arrow(X+sd*(1.2*S+70),yy,X+sd*(1.2*S+100+30*math.sin(t*4)**2),yy,'good',8,k)
                k=sg(t,fr(q,2,.60),.35)*(1-sg(t,b[3]-.05,.3)); x.text('No leaks',X,330,130,'good',k,'c','an',sh=1); [x.line(X+sd*6.35*S,660-TH*S,X+sd*5.2*S,660,'good',10,k) for sd in(-1,1)]
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            k=ss((t-fr(q,3,.22))/1.2); topline(x,t,6.7*k); Y=520; kk=sg(t,fr(q,3,.42),.5); x.dim(870,Y,870,Y+6.7*13*k,'',kk) if k>.1 else 0; big(x,'≈ 7 in off',870,Y+312,92,'cut',kk,'c'); kk=sg(t,fr(q,3,.78),.4); x.rect(698,Y-2.8*13,344,2*2.8*13,'good',.34*kk,stroke='good',lw=4,sa=kk); x.lab(1042,Y-2.8*13,1130,310,'Limit: under 3 in',kk,size=54,col='good'); x.text('Seen from above',120,250,44,'mut',1,'l','sb'); x.text('The plug',870,340,44,'txt',sg(t,b[3]+.3),'c','b',sh=1); note(x,'Offset exaggerated')
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            flat(x); Y=800
            for i in range(7): X=250+i*215; k=sg(t,b[4]-.05+i*.06,.4); human(x,X,Y,270,'txt',k)
            x.line(120,Y,1670,Y,'mut',5,.7)
            for i,(X,L,d) in enumerate(((210,['Leave it.'],.18),(640,["It isn't leaking."],.42),(1130,['You could','ruin the seal.'],.70))): bubble_(x,X,250 if i!=1 else 220,430 if i else 360,150,L,sg(t,fr(q,4,d),.3),-1 if i<2 else 1,48)
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)*(t<b[6]+.35)
    if a>0:
        def f():
            flat(x); Y=800; human(x,560,Y,380); x.line(300,Y,820,Y,'mut',5,.7); x.text('Lin Ming',560,Y+56,40,'mut',1,'c','b'); h=7*cl((t-b[5]-.1)/(fr(q,5,.52)-b[5])); clockf(x,1290,430,190,h,1); x.text('7 hours',1290,720,96,'steel',sg(t,fr(q,5,.28),.3),'c','an',sh=1); bubble_(x,640,190,440,150,['Do it again.'],sg(t,fr(q,5,.80),.25),-1,62)
        grp(x,a,f)
    a=sg(t,b[6]-.1,.4)
    if a>0:
        def f():
            S=22.; X=870; Yb=660; bu=fr(q,6,.50); fixd=b[7]+.9; lf=ss((t-fr(q,7,.18))/1.3)*(1-ss((t-fr(q,7,.42))/2.)); out=.75*(1-ss((t-fr(q,7,.10))/.6)*(1-ss((t-fr(q,7,.72))/.8))); h=gapsec(x,t,S,out=out,dy=-150*lf)
            wl=mix(0,.62,cl((t-b[6]-.1)/(bu-b[6]-.1))) if t<bu else mix(.62,.18,ss((t-bu)/2.6)) if t<b[7]+.5 else mix(.18,1,ss((t-b[7]-.5)/1.2)); 
            if lf<.02 and t<fr(q,7,.74): 
                for sd in(-1,1): u0,u1=X+sd*6.1*S,X+sd*8.7*S; hh=(h-3*S)*wl; x.rect(min(u0,u1),Yb-1.5*S-hh,abs(u1-u0),hh,'#3f9dff',.85)
            if t<b[7]+.6:
                k=win(t,b[6],bu,.3); x.text('Water back in',X-11*S,300,56,'#9fd0ff',k,'r','b',sh=1); [x.arrow(X-6*S-10,340,X-7.2*S,Yb-h+30,'#9fd0ff',9,k)]
                kk=win(t,bu,b[7]+.5,.12)
                if kk>0:
                    u0=X+9.7*S; y0=Yb-4.6*S; x.rect(u0-1.1*S,y0-2.*S,1.3*S,4*S,'#12202a',kk); r=np.random.default_rng(5); g0=min(1,(t-bu)*2.2)
                    c.save(); an=.5*min(1,(t-bu)*3); c.translate(u0+3.4*S*min(1,(t-bu)*3),y0+2.6*S*min(1,(t-bu)*2)); c.rotate(1.2*min(1,(t-bu)*3)); x.rect(-.4*S,-2*S,.8*S,4*S,'steel',kk); c.restore(); c.new_path()
                    for i in range(120): f0=(r.random()+t*2.4)%1; L=5.8*S*(1.15+.4*r.random())*1.6; u=u0+f0*L; v=y0+(r.random()-.5)*3*S*(1+f0)+f0**2*3.2*S; x.circ(u,min(v,Yb-1.7*S),3+5*r.random(),'#bfe4f6',kk*g0*(1-f0*.7))
                    x.dim(u0,Yb+70,u0+6*S*1.55,Yb+70,'',kk*g0); x.text('almost 20 ft',u0+6*S*.78,Yb+138,58,'#bfe4f6',kk*g0,'c','b',sh=1); big(x,'A door bursts',X+11*S,300,96,'cut',kk,'l')
            else:
                k=win(t,b[7]+.6,fr(q,7,.18),.25); k=win(t,fr(q,7,.17),fr(q,7,.70),.3); x.arrow(X,Yb-h-180,X,Yb-h-180-70,'txt',12,win(t,fr(q,7,.17),fr(q,7,.36),.2)); x.text('Lift it,',1180,250,56,'txt',k,'l','b',sh=1); x.text('and set it down again',1180,318,56,'txt',k,'l','b',sh=1); x.line(X,-10,X,Yb-h-150*lf,'#e8eef0',7,win(t,fr(q,7,.08),fr(q,7,.74),.3)); k=sg(t,fr(q,7,.76),.4)
                if k>0:
                    x.rect(0,0,W,H,'#142634',.0); big(x,'0.1 in off',X,300,170,'good',k,'c'); [x.line(X+sd*6.35*S,Yb-h,X+sd*5.2*S,Yb,'good',10,k) for sd in(-1,1)]
        grp(x,a,f)
    if t>b[1]: gauge2(x,(-28,-16),txt='Last gap')

# 12 --------------------------------------------------------------
def pierf(x,X,Y,S,zd=24.,a=1.,cap=1.,piles=1.,cutc=True,pl=30.,mudz=8.):
    """pier in section from the side: buried foot, piles. Y water line"""
    y=lambda z:Y-z*S; f=x.conc
    if piles>0:
        for i in range(3): x.rect(X+(-5.4+i*5.4-1)*S,y(-mudz-5.5),2*S,pl*S*piles,'steel',a); [x.line(X+(-5.4+i*5.4)*S,y(-mudz-5.5)+j*22,X+(-5.4+i*5.4)*S,y(-mudz-5.5)+j*22+10,'ink',2,.3*a) for j in range(int(pl*S*piles/22))]
    if cap>0: f(X-8*S,y(-mudz-1.),16*S,4.7*S,a); f(X-2.2*S,y(zd-4),4.4*S,(zd-4+mudz+1.)*S,a); x.poly([(X-2.2*S,y(zd-6)),(X-5*S,y(zd-3.2)),(X+5*S,y(zd-3.2)),(X+2.2*S,y(zd-6))],'cut',a)
def deckf(x,X0,X1,Y,S,zd=24.,a=1.): x.rect(X0,Y-zd*S,X1-X0,3.2*S,'#e3d8c6',a); x.rect(X0,Y-zd*S,X1-X0,.9*S,'#59646a',a); [x.line(u,Y-(zd-.9)*S,u,Y-(zd-3.2)*S,'ink',1.6,.25*a) for u in np.arange(X0+10*S,X1,10*S)]
def dolfp(X,Y,S,ang=0.,h=108.):
    pts=[(-7,0),(7,0),(8,30),(6,58),(4,78),(10,88),(3,92),(0,106),(-5,97),(-10,80),(-11,55),(-9,28)]; c0,s0=math.cos(ang),math.sin(ang); return [(X+(u*c0+v*s0)*S,Y-(v*c0-u*s0)*S) for u,v in pts]
def bridge(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.35)
    if a>0:
        cam=KX([(0,-2500,20,-62,9,900,960,560),(b[1]+.4,-2850,40,-38,9,980,960,600)])(t); ocean(x,cam,t=t); link(x,cam,t); k=sg(t,b[0]+.5,.5); big(x,'14 miles',120,290,150,'txt',k)
        x.text('of bridge over the sea',126,356,48,'steel',sg(t,b[0]+1.),'l','b',sh=1)
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            S=5.4; Y=640; dusk2(x,Y); x.rect(0,Y-1,W,16,'#dba468'); sea2(x,0,Y,W,60,t); ground2(x,0,W,[(Y+54,Y+190,'mud'),(Y+190,H,'mud2')]); PX=[-150,444,1038,1632]
            for X in PX: pierf(x,X,Y,S,30,mudz=9.5,pl=28); 
            d=ss((t-fr(q,1,.36))/(q[1][1]-fr(q,1,.36)+.1)); deckf(x,PX[0]-20,PX[1],Y,S,30); deckf(x,PX[2],1700,Y,S,30) if False else None; yy=mix(0,0,d); z=mix(62,30,d); x0,x1=PX[1]+3,PX[2]-0; deckf(x,x0,x1,Y,S,z)
            bx0=mix(1230,1230,1); hy=Y-z*S
            for u in(x0+90,(x0+x1)/2,x1-90): x.line(u,hy,(x0+x1)/2,hy-95,'#e8eef0',3)
            x.rect(1130,Y-22,470,46,'#5f7680'); x.rect(1490,Y-92,80,72,'#e9dcc6'); tip=((x0+x1)/2,hy-95 if False else 130); x.poly([(1290,Y-22),(1330,Y-22),(tip[0]+12,tip[1]-6),(tip[0]-10,tip[1]+6)],'steel'); [x.line(mix(1290,tip[0]-10,i/9),mix(Y-22,tip[1]+6,i/9),mix(1330,tip[0]+12,(i+.5)/9),mix(Y-22,tip[1]-6,(i+.5)/9),'ink',2,.6) for i in range(9)]; x.line(*tip,(x0+x1)/2,hy-95,'#e8eef0',5); x.line(1560,Y-92,*tip,'#e8eef0',3,.8)
            k=sg(t,fr(q,1,.62),.4); x.text('≈ 2,000 metric tons',(x0+x1)/2,hy+78,56,'txt',k,'c','an',sh=1); x.dim(PX[1],Y+100,PX[2],Y+100,'',sg(t,b[1]+.8,.8)); x.text('360 ft',(PX[1]+PX[2])/2,Y+164,56,'txt',sg(t,b[1]+1.1),'c','an',sh=1); note(x,'Schematic')
        grp(x,a,f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35 or t>b[4]-.15)*(t<b[5]+.35)
    if a>0:
        def f():
            dn=ss((t-b[4]-.1)/2.6) if t>b[4]-.15 else 0; S=mix(13.,5.6,dn); Y=mix(500,300,dn); X=760; dusk2(x,max(Y,10)); x.rect(0,Y-1,W,16,'#dba468'); sea2(x,0,Y,W,8.2*S,t); L=[(8,40,'mud'),(40,62,'mud2'),(62,100,'clay')]; ground2(x,0,W,[(Y+p*S,min(H+40,Y+q_*S)+1,col) for p,q_,col in L if Y+p*S<H+40]); x.rect(0,Y+100*S,W,max(0,H-Y-100*S),'#392f33') if Y+100*S<H else None
            pierf(x,X,Y,S,24,mudz=8,pl=30 if dn<=0 else mix(30,88,dn)); deckf(x,X-60*S,X+60*S,Y,S,24); [x.rect(X+(-50+((i*23+t*18)%100))*S,Y-(24+1.5)*S,4.4*S,1.5*S,CARC[i%4],1,r=3) for i in range(5)]; human(x,X+30*S,Y-24*S,1.78*S)
            if t<b[4]-.1:
                k=sg(t,fr(q,2,.50),.5); x.lab(X+7*S,Y+11*S,X+11.5*S,Y+15*S,'The foot, buried in mud',k,size=54,col='cut'); x.text('Seafloor',110,Y+8*S-14,40,'#f0d5a0',sg(t,b[2]+.4),'l','b',sh=1); x.circ(X,Y+11.3*S,10.4*S,None,k*(.6+.4*math.sin(t*5)),stroke='steel',w=5)
            else:
                ft=330*dn; k=sg(t,b[4]+.4,.4); x.dim(X+13*S+30,Y+13.5*S,X+13*S+30,Y+(13.5+88*dn)*S,'',1,a=k) if dn>.05 else None; x.text('Some more than 300 ft',X+13*S+64,Y+58*S,64,'txt',sg(t,fr(q,4,.55)),'l','an',sh=1); x.text('Steel piles',X-13*S-30,Y+40*S,54,'steel',k,'r','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(1-sg(t,b[4]-.2,.35))
    if a>0:
        def f():
            topsea(x,t,1,40); PY=[230,420,610,800]; r=np.random.default_rng(4)
            for i in range(24):
                y0=130+i*31; P0=[]
                for j in range(66): X=-60+j*31; dd=0; 
                P0=[(X,y0+sum((1 if y0>=p else -1)*17*math.exp(-abs(y0-p)/26)*math.exp(-((X-870)/90)**2) for p in PY)) for X in range(-60,2000,30)]; c.move_to(*P0[0]); [c.line_to(*p) for p in P0[1:]]; x.col('#bfe4ee',.5); c.set_line_width(3); c.set_dash([50,30],-t*190); c.stroke(); c.set_dash([])
            for p in PY: x.rect(852,p-11,36,22,'cut',1,stroke='txt',lw=2.5,r=9)
            x.rect(828,110,84,H,'#e3d8c6',.25); x.text('River flow',130,250 if False else 215,54,'#dff2f7',sg(t,b[3]+.2),'l','b',sh=1); k=sg(t,fr(q,3,.55),.5); panel(x,1130,300,520,330,.9,k); big(x,'under 10%',1390,430,112,'good',k,'c'); x.rect(1170,480,440,44,'#2f87a3',k,r=6); x.rect(1170,480,44,44,'cut',k,r=6); x.text('blocked',1170,572,36,'cut',k,'l','b'); x.text('flows free',1610,572,36,'#9fd8ea',k,'r','b'); note(x,'Seen from above, schematic')
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)
    if a>0:
        def f():
            S=5.0; Y=770; dusk2(x,Y); x.rect(0,Y-1,W,16,'#dba468'); sea2(x,0,Y,W,H-Y,t); X=700; zd=26; pierf(x,X,Y,S,zd+2,mudz=6,pl=0,piles=0); deckf(x,0,1700,Y,S,zd); up=ss((t-b[5]-.3)/3.2); an=mix(1.45,0,up); y0=Y-zd*S-(1-up)*60
            for sd,u in((1,X+330),): 
                x.rect(u-60,Y-24,330,48,'#5f7680'); x.rect(u+190,Y-88,60,66,'#e9dcc6'); T=(X+mix(260,10,up),150); x.poly([(u,Y-24),(u+34,Y-24),(T[0]+10,T[1]),(T[0]-8,T[1]+6)],'steel'); P0=dolfp(X,y0,S,an); tipp=((P0[3][0]+P0[10][0])/2,(P0[3][1]+P0[10][1])/2) if False else P0[7]; x.line(*T,*tipp,'#e8eef0',5)
            P0=dolfp(X,y0,S,an); x.poly(P0,'#c9d3d6',1,stroke='#5f7680',w=4); [x.line(*mixpt(P0[0],P0[9],i/6),*mixpt(P0[1],P0[4],i/6),'#5f7680',2,.6) for i in range(1,6)]
            k=sg(t,fr(q,5,.38),.5)*sg(up,.75,.2); x.dim(X-110,Y-zd*S,X-110,Y-(zd+106)*S,'',k); x.text('300+ ft',X-140,Y-(zd+50)*S,84,'txt',k,'r','an',sh=1); x.text('One piece',1210,300,64,'steel',sg(t,fr(q,5,.80)),'l','b',sh=1); human(x,X-300,Y-zd*S,1.78*S*1.0); 
            for u in(1190,): None
        grp(x,a,f)
    if t>b[1]: gauge2(x,(-14,30) if t<b[4] else (-58,-14) if t<b[5] else (44,150),txt='Bridge' if t<b[4] else 'Piles' if t<b[5] else 'Tower')

# 13 --------------------------------------------------------------
def dolphin(x,X,Y,s,col='#f3c9c0',a=1.,ang=0.,d=1):
    c=x.c; c.save(); c.translate(X,Y); c.rotate(ang); c.scale(s*d,s); c.move_to(-46,2); c.curve_to(-30,-14,-4,-20,18,-14); c.curve_to(28,-12,34,-6,38,-1); c.line_to(52,2); c.curve_to(48,6,40,6,34,6); c.curve_to(14,15,-16,13,-46,2); c.close_path(); x.col(col,a); c.fill()
    for P0 in([(-6,-16),(-16,-29),(-20,-14)],[(-44,2),(-62,-12),(-54,2),(-64,13)],[(8,9),(0,24),(-6,10)]): x.poly(P0,col,a)
    x.circ(30,-4,1.8,'#26313a',a); c.restore(); c.new_path()
def somb(x): x.c.set_source_surface(sky('somb'),0,0); x.c.paint()
def helmet(x,X,Y,r,a=1.,col='steel'): c=x.c; c.new_path(); c.arc(X,Y,r,math.pi,0); c.close_path(); x.col(col,a); c.fill(); x.rect(X-r*1.28,Y-r*.05,r*2.56,r*.24,col,a,r=r*.1); x.rect(X-r*.14,Y-r*1.06,r*.28,r,'#fff0b8',.5*a)
def price(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.5)
    if a>0:
        somb(x); k0=1-sg(t,b[1]-.1,.5)
        for i in range(18): helmet(x,330+(i%6)*220,360+(i//6)*150,42,sg(t,fr(q,0,.30)+i*.13,.5)*k0)
        x.text('At least 18 workers died',880,800,58,'txt',sg(t,fr(q,0,.55),.6)*k0,'c','b',sh=1)
    a=sg(t,b[1]-.05,.5)*(t<b[2]+.5)
    if a>0:
        def f():
            somb(x); k=sg(t,fr(q,1,.55),.5); big(x,'20',200,430,210,'txt',k); x.text('deaths, by its count',210,496,44,'mut',k,'l','sb'); k=sg(t,fr(q,1,.74),.5); big(x,'500+',200,710,150,'cut',k); x.text('injured',210,772,44,'mut',k,'l','sb')
            for i in range(20): helmet(x,760+(i%10)*92,300+(i//10)*92,24,sg(t,fr(q,1,.50)+i*.04,.4))
            n=int(500*sg(t,fr(q,1,.72),1.0)); 
            for i in range(n): x.rect(740+(i%50)*18,470+(i//50)*30,9,22,'cut',.75,r=3)
        grp(x,a,f)
    a=sg(t,b[2]-.05,.5)*(t<b[3]+.5)
    if a>0:
        def f():
            somb(x); g=ss((t-fr(q,2,.30))/1.6); h=mix(9.2,2.4,g)
            x.rect(900,230,620,400,'#0b1722',1,stroke='#8fa3ab',lw=10,r=16); x.rect(1160,634,100,60,'#8fa3ab'); x.rect(1080,690,260,18,'#8fa3ab',r=6); clockf(x,1060,400,110,h/1.0,1,'txt'); x.text('Computer clock',1206,306,38,'mut',1,'l','sb'); hh=int(h); x.text(f'{hh}:{int((h-hh)*60):02d}',1206,424,104,'cut',1,'l','an'); k=sg(t,fr(q,2,.36),.4)*(1-sg(g,.97,.03)); curlk=k
            for i in range(3): x.arrow(1500-i*60 if False else 1430-i*70,540,1400-i*70,540,'cut',10,curlk)
            x.text('Turned back' if g>.02 else 'Test time',1210,490,38,'cut' if g>.02 else 'mut',1,'l','b')
            # concrete cube in a press
            pr=6*math.sin(t*2); x.rect(260,290,440,36,'#5f7680',r=5); x.rect(260,650,440,36,'#5f7680',r=5); [x.rect(u,300,22,370,'#40535c') for u in(270,668)]; x.rect(400,326,160,70+pr,'#8fa3ab'); x.rect(380,396+pr,200,18,'#c9d3d6'); x.conc(400,490,160,160); x.text('Concrete test',480,740,42,'txt',1,'c','b'); k=sg(t,fr(q,2,.20),.35); c.save(); c.translate(480,560); c.rotate(-.18); x.rect(-120,-44,240,88,'cut',k,stroke='txt',lw=4,r=8); x.text('FAKED',0,24,68,'txt',k,'c','an'); c.restore(); c.new_path()
            k=sg(t,fr(q,2,.82),.5); [x.rect(900+i*56,230,16,400,'#c9d3d6',.0) for i in range(3)]; x.text('Some went to jail',1210,790,54,'steel',k,'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.05,.5)*(t<b[4]+.5)
    if a>0:
        def f():
            somb(x); dr=ss((t-b[3]-.3)/2.2); bk=ss((t-fr(q,3,.55))/1.2); x.conc(620,170,420,660,gap=16); d=330*dr*(1-bk) if bk<1 else 0; x.rect(620,452,330*dr,96,'#12181d'); 
            if bk<1: x.rect(620-330+330*dr-330*bk,452,330,14,'#c9d3d6'); x.rect(620-330+330*dr-330*bk,534,330,14,'#c9d3d6'); x.rect(200+330*dr-330*bk,420,110,160,'steel',r=10); [x.line(320+330*dr-330*bk+j*34+(t*80)%34,470,320+330*dr-330*bk+j*34+(t*80)%34-14,530,'mut',4,.6) for j in range(8) if 320+330*dr-330*bk+j*34<620]
            if bk>0: x.conc(620-330*bk,466,300,68); 
            human(x,150,830,200); x.text('A core from the real wall',830,140 if False else 880,0.1,'txt',0); k=sg(t,fr(q,3,.62),.4); x.line(1170,470,1220,530,'good',18,k); x.line(1216,530,1330,380,'good',18,k); x.text('Every result met',1370,440,48,'txt',k,'l','b',sh=1); x.text('the standard',1370,498,48,'txt',k,'l','b',sh=1); x.text('says the government',1370,552,36,'mut',k,'l','sb')
        grp(x,a,f)
    a=sg(t,b[4]-.05,.5)*(t<b[5]+.5)
    if a>0:
        def f():
            c.set_source(gr:=C.LinearGradient(0,0,0,H)); gr.add_color_stop_rgb(0,*hx('#1b4a5e')); gr.add_color_stop_rgb(1,*hx('#0b2231')); c.set_source(gr); c.paint(); go=cl((t-fr(q,4,.74))/2.4); r=np.random.default_rng(12); order=r.permutation(87)
            for i in range(87):
                X=190+(i%15)*100; Y=360+(i//15)*78+7*math.sin(t*1.6+i*.7); k=sg(t,b[4]+.2+i*.018,.4); gone=order[i]<40 and go*40>order[i]; al=k*(1-.86*sg(go*40,order[i],3) if order[i]<40 else 1); dolphin(x,X+(i//15%2)*36,Y,.78,'#f6cfc5',al,.10*math.sin(t*1.6+i*.7+1))
            n=87-int(40*go); k=sg(t,fr(q,4,.55),.4); big(x,str(n),1640,280,190,'txt' if go<=0 else 'cut',k,'r'); x.text('white dolphins counted',1230,214 if False else 270,0.1,'txt',0); x.text('White dolphins in Hong Kong waters',120,220,46,'txt',sg(t,b[4]+.3),'l','b',sh=1); x.text('2014-15' if go<.5 else '2016-17',120,284,46,'steel',k,'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[5]-.05,.5)
    if a>0:
        def f():
            topsea(x,t); rw=ss((t-fr(q,5,.62))/1.4); x.poly([(1130,470),(1560,430),(1590,560),(1160,600)],'#a9a094',1,stroke='#e7cf9c',w=4); x.poly([(1150,500),(1560,462),(1562,478),(1152,516)],'road'); x.poly([(1160,556),(1574,518),(1576,534),(1162,572)],'road')
            if rw>0: q_=[(1100,330),(1100+440*rw,290),(1106+440*rw,380),(1108,420)]; x.poly(q_,'cut',.85,stroke='#e7cf9c',w=4); x.poly([(1118,372),(1100+430*rw,334),(1100+430*rw,350),(1118,388)],'road',1)
            path_(x,lambda u:np.array([mix(-20,1240,u),mix(760,640,u)+26*math.sin(u*3)]),0,1,'#e3d8c6',22); path_(x,lambda u:np.array([mix(-20,1240,u),mix(760,640,u)+26*math.sin(u*3)]),0,1,'road',13); x.text('The bridge',300,690,46,'txt',sg(t,b[5]+.2),'l','b',sh=1); x.text('New runway',1330,250,50,'cut',sg(t,fr(q,5,.70)),'c','b',sh=1); x.text('Airport',1370,650,42,'txt',sg(t,fr(q,5,.5)),'c','b',sh=1)
            for i in range(5): u=(t*.03+i*.19)%1; dolphin(x,260+i*170+30*math.sin(t*.5+i),430+60*math.sin(i*2.1)+8*math.sin(t*1.5+i),1.35,'#f6cfc5',.95,.12*math.sin(t*1.5+i)); 
            note(x,'Schematic map')
        grp(x,a,f)

# 14 --------------------------------------------------------------
def rain(x,t,a,n=110,seed=3):
    r=np.random.default_rng(seed); c=x.c
    for i in range(n): X=(r.random()*2500-t*1100)%2500-250; Y=(r.random()*1100+t*1300)%1100; c.move_to(X,Y); c.line_to(X-46,Y+50)
    x.col('txt',.26*a); c.set_line_width(2); c.stroke()
def lane(x,P,col,w,a=1.,dash=None,flow=0.): x.c.set_dash(dash or [],-flow); x.poly(P,None,stroke=col,w=w,close=False,sa=a); x.c.set_dash([])
def topcar(x,X,Y,ang,col,s=1.,a=1.): c=x.c; c.save(); c.translate(X,Y); c.rotate(ang); x.rect(-27*s,-13*s,54*s,26*s,col,a,r=8*s); x.rect(2*s,-10*s,12*s,20*s,'#22313b',a,r=3*s); x.rect(-20*s,-10*s,7*s,20*s,'#22313b',a,r=3*s); c.restore(); c.new_path()
def storm(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[2]+.35)
    if a>0:
        cam=KX([(0,-1500,10,-26,11,900,960,600),(b[2]+.4,-1350,10,-10,10,760,960,600)])(t); cam.pos[2]+=2*math.sin(t*9)*.25; ocean(x,cam,'storm',t=t*5); link(x,cam,t*.0,traffic=0)
        r=np.random.default_rng(8)       # waves run against the island
        for i in range(60):
            u=r.uniform(-2300,-300); v=-110-r.random()**1.5*420; ph=(t*(.5+.4*r.random())+r.random())%1; X=u+ph*110; k=math.sin(math.pi*ph); L=60+70*r.random(); P0=[[X+L*j/8,v,3.6*k*math.sin(math.pi*j/8)] for j in range(9)]; 
            if dep(cam,P0).min()>30: x.poly(cam.pj(np.array(P0)).tolist(),None,stroke='#cfe6ee',w=3.2,close=False,sa=.55*k)
        O=ISL[-1][0]
        for i in range(26):
            j=int(r.integers(24,43)); ph=(t*1.1+r.random())%1; p=cam.p1(O[j][0],O[j][1],1+13*math.sin(math.pi*ph)); s=cam.sc((O[j][0],O[j][1],0)); x.circ(p[0],p[1],(2+4*r.random())*s*(.6+ph),'#dff0f5',.30*(1-ph))
        rain(x,t,1); streaks(x,t,.8,y0=80,y1=640,n=40,sp=2100)
        k=win(t,b[0]+.3,b[1]+.1,.4); x.text('September 2018',120,230,50,'txt',k,'l','b',sh=1); k=win(t,fr(q,0,.62),b[1]+.1,.4); big(x,f'{123*eo((t-fr(q,0,.62))/1.4):.0f} mph',120,390,160,'txt',k); x.text('gusts at the bridge',128,452,46,'mut',k,'l','b',sh=1)
        k=sg(t,b[1]-.05,.4)
        if k>0:
            panel(x,300,190,1250,400,.88,k); X0,X1=360,1490; f=lambda v:mix(X0,X1,v/140); x.rect(X0,300,(f(123)-X0)*eo((t-b[1]-.1)/.9),70,'cut',k,r=8); x.text('Typhoon Mangkhut: 123 mph',X0+24,348,42,'txt',k,'l','b'); g=eo((t-fr(q,1,.08))/.9); x.rect(X0,410,(f(125)-X0)*g,70,'good',k,r=8); x.text('Built for about 125 mph',X0+24,458,42,'ink',k*sg(g,.5,.4),'l','b'); x.line(f(125),280,f(125),500,'txt',4,k*g,dash=[12,8]); x.text('No damage, says the bridge authority',X0,556,42,'txt',k*sg(t,fr(q,1,.55)),'l','b')
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            am=win(t,b[2]+.1,fr(q,2,.62),.5); S=5.2; Y=560; w=180*.52*S; sh=lambda i:am*13*math.sin(t*17+i*.9); seabox(x,t,Y-40); x.rect(0,Y-40,W,H,'mud'); 
            for j in range(7): yy=Y+70+j*70; P0=[(u,yy+am*12*math.sin(u*.012+t*13+j)) for u in range(0,W+20,20)]; x.poly(P0,None,stroke='ink',w=5,close=False,sa=.25)
            x.poly([(u,Y-40+am*7*math.sin(u*.012+t*13)) for u in range(0,W+20,20)],None,stroke='#f3d9a8',w=3,close=False); gravel(x,0,Y+88,W,16,1,4,8)
            for i in range(4): X0=-40+i*(w+10); longbox(x,X0,Y+88+sh(i),S*1.45 if False else S,8,1,True,L=180*.52); x.rect(X0+w,Y+88-TH*S+sh(i)*.5,10,TH*S,RUB)
            k=sg(t,b[2]+.2,.4); big(x,'Magnitude 8',880,300,150,'cut',k*(1-.0),'c'); k=sg(t,fr(q,2,.62),.4); x.text('120 years',880,430,110,'good',k,'c','an',sh=1); x.text('design life',880,482,40,'txt',k,'c','b',sh=1); note(x,'Shaking exaggerated')
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            flat(x)
            for X,s1,s2,d,left in((470,'Hong Kong, Macao','Drive on the left',.36,True),(1240,'Mainland China','Drive on the right',.70,False)):
                k=sg(t,b[3]+(.1 if left else .5),.4); x.rect(X-190,250,380,560,'road',k); [x.line(X+e*184,250,X+e*184,810,'txt',4,.8*k) for e in(-1,1)]; c.set_dash([34,26],t*0); x.line(X,250,X,810,'steel',6,k); c.set_dash([])
                c.save(); c.rectangle(X-190,250,380,560); c.clip()
                for i in range(3):
                    up=(i*230-t*190)%700+200; dn=(i*230+t*190)%700+200; e=-1 if left else 1; topcar(x,X+e*95,up,-math.pi/2,'cut',1.5,k); topcar(x,X-e*95,dn,math.pi/2,'glass',1.5,k)
                c.restore(); c.new_path(); x.arrow(X+(-1 if left else 1)*235,640,X+(-1 if left else 1)*235,480,'cut',12,k*sg(t,fr(q,3,d))); x.text(s1,X,170 if False else 222,46,'txt',k,'c','b',sh=1); x.text(s2,X,862,48,'steel',sg(t,fr(q,3,d)),'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)
    if a>0:
        def f():
            topsea(x,t); u=np.linspace(-60,1980,90); sw=lambda X:ss((X-560)/640); A=[(float(X),mix(440,640,sw(X))) for X in u]; B=[(float(X),mix(640,440,sw(X))) for X in u]; gB=ss((t-b[4])/.8)
            lane(x,B,'#e3d8c6',86); lane(x,B,'road',70); lane(x,B,'txt',2.5,.6,[24,20]); Bn=[p for p in A if 760<p[0]<1000]; 
            # upper road with a shadow
            lane(x,[(p[0],p[1]+16) for p in A if 640<p[0]<1120],'ink',90,.35); 
            def carz(P,d,col,flag):
                for i in range(6):
                    f0=(i/6+t*.085)%1; f0=f0 if d>0 else 1-f0; j=f0*(len(P)-1.01); p=mixpt(P[int(j)],P[int(j)+1],j%1); p2=P[min(len(P)-1,int(j)+1)]; p1=P[int(j)]; an=math.atan2(p2[1]-p1[1],p2[0]-p1[0])+(0 if d>0 else math.pi); topcar(x,p[0],p[1],an,col,1.05)
            carz(B,-1,'glass',0); lane(x,A,'#e3d8c6',86); lane(x,A,'road',70); lane(x,A,'txt',2.5,.6,[24,20]); carz(A,1,'cut',1)
            k=sg(t,fr(q,4,.40),.4); x.text('One road goes over the other',900,300,54,'txt',k,'c','b',sh=1); x.text('Left side',150,350 if False else 370,46,'cut',sg(t,b[4]+.2),'l','b',sh=1); k=sg(t,fr(q,4,.70),.4); x.text('Right side',1650,740,46,'cut',k,'r','b',sh=1); note(x,'Seen from above, simplified')
        grp(x,a,f)

# 15 --------------------------------------------------------------
def years(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; cam=KX([(0,-500,-30,-12,12,3000,960,590,3.6),(b[3]+1.6,-650,-30,-10,11,3000,960,590,3.6),(b[4]+.3,-2050,10,-36,11,2300,960,610,2.6),(b[4]+2.2,-2050,10,-33,11,2250,960,610,2.6),(b[5]+.9,-100,-30,-2,10,2800,960,590,3.6),(b[6],-150,-30,2,10,2850,960,590,3.6),(D,-900,-20,-14,12,2500,960,600,3.6)])(t); ig=ss((t-b[2]-.1)/2.2); tr=ss((t-b[1]-.6)/2.)*1.; tk=mix(-HT,430,ss((t-b[3]-.1)/(b[5]-b[3]-.2))); br=ss((t-b[1]-1.0)/(b[4]-b[1]+.9)); gp=ss((t-b[5]-.4)/1.2); op=sg(t,b[6]+.2,.6); fl=ss((t-b[5]-.6)/2.4)
    ocean(x,cam,front=0,t=t,fill=fl,trench=tr); bw=sg(t,b[6]-.0,.5) if False else 0
    link(x,cam,t,cut=True,west=br if t>b[1]+1 else 0,east=br if t>b[1]+1 else 0,iw=ig,ie=ig,build=ss((t-b[5])/1.5),tk=(-HT,tk) if t>b[3] else None,traffic=op,piers=ss((t-b[1]-.6)/2.5),tow=max(.001,ss((t-b[3]-.2)/(b[4]-b[3]+1.0))),cab=ss((t-b[4]-1.0)/1.0),green=t>b[5],road_=ig>.9)
    if t>b[3]+.5: tunnelcut(x,cam,468,mix(468,HT,ss((t-b[4])/(b[5]-b[4]))),1,t,cars_=op>0,gravel=False)
    if gp>0: tunnelcut(x,cam,426,470,gp,t,cars_=False,joints=False,gravel=False); m=cam.p1(449,YC,tb(449)+TH/2); k=win(t,b[5]+.1,b[6]-.1,.4); x.circ(m[0],m[1],54+8*math.sin(t*6),None,k,stroke='good',w=6)
    if b[1]-.1<t<b[3]:
        for s in(-1,1): 
            O=cam.pj(np.column_stack([ISL[s][0],np.zeros(len(ISL[s][0]))])); k=sg(t,b[1]+.1,.4)*(1-ig); c.set_dash([18,12],-t*24); x.poly(O,'steel',.16*k,stroke='steel',w=5,sa=k); c.set_dash([])
    ev=[('Dec 2009','Work begins',b[1]),('2011','Two islands',b[2]),('May 2013','First piece',b[3]),('June 2016','Last tower',b[4]),('May 2017','Last gap',b[5]),('Oct 24, 2018','Opening',b[6])]
    a=1-sg(t,b[7]-.1,.4); X0,X1,Y=170,1700,200
    if a>0:
        x.rect(0,150,W,150,'#08131d',.42*a); x.line(X0,Y,X1,Y,'mut',4,.5*a); g=cl(sum(sg(t,e_[2],.5) for e_ in ev)-1,0,5); x.line(X0,Y,mix(X0,X1,g/5),Y,'cut',6,a) if g>0 else 0
        for i,(d,s_,st) in enumerate(ev): k=sg(t,st,.4); xx=mix(X0,X1,i/5); al='l' if i==0 else 'r' if i==5 else 'c'; xt=xx-30 if i==0 else xx+30 if i==5 else xx; x.circ(xx,Y,13,'cut' if k>.5 else '#42545e',a); x.text(d,xt,Y+48,38,'txt',k*a,al,'b',sh=1); x.text(s_,xt,Y+82,28,'#dfe6e8',k*a,al,'sb',sh=1)
    k=sg(t,b[7],.4); x.text('$20 BILLION',120,310,170,'steel',k,'l','an',sh=.8); k=sg(t,fr(q,7,.42),.4); x.text('4 hours',1090,250,72,'mut',k,'l','an',sh=1); w=x.tw('4 hours',72,'an'); x.line(1080,226,1080+(w+20)*sg(t,fr(q,7,.70),.4),226,'cut',8,k); x.text('under 1 hour',1090,350,92,'good',sg(t,fr(q,7,.72),.4),'l','an',sh=1)
    note(x,'Schematic, tunnel shortened, depth exaggerated')

# 16 --------------------------------------------------------------
def ending(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]; c=x.c; m1,m2=fr(q,1,.30),fr(q,1,.64)
    cam=KX([(0,-700,-20,-14,9,1700,960,540,3.),(b[1]-.1,-300,-25,-6,8,700,1010,540,1.8),(m1+.2,-200,-25,-3,8,640,1010,540,1.8),(m2,-90,-30,0,7,330,1010,560,1.4),(m2+1.6,0,-20,0,8,420,1010,560,1.4),(b[2]+.8,500,0,10,9,1500,960,560,1.),(b[3]-.1,700,0,14,9,1500,960,560,1.),(b[3]+1.6,-1500,0,-28,13,1900,560,640,1.),(D,-1500,0,-18,13,1900,560,640,1.)])(t)
    f=sg(t,b[2]-.3,1.1); cut=f<.99; ocean(x,cam,front=0 if cut else 1,t=t); link(x,cam,t,cut=cut)
    if cut: seafront(x,cam,f)
    if t>b[2]-.4 and t<b[3]+1.5:
        for i,(u0,y,L,v) in enumerate(((-300,300,150,34),(500,-260,120,-30),(900,700,170,26),(150,900,120,-22),(-800,460,110,26))): ship(x,cam,u0+v*(t-b[2])*1.0,y,L*1.6,a=f*(1-sg(t,b[3]+.4,.8)),d=1 if v>0 else -1)
    a=win(t,b[1],b[2]-.1,.4)
    for i,(s_,st) in enumerate((('It carried the pieces',b[1]+.1),('It squeezed the joints shut',m1+.1),('Its mud covers the roof',m2+.1))): k=a*sg(t,st,.4); y=190+i*88; x.rect(110,y-44,9,58,'cut',k); x.text(s_,142,y,50,'txt',k,'l','b',sh=1)
    k=win(t,b[1]+.1,m1+.3,.3)*a; 
    if k>0:
        u=-200; p=cam.p1(u,YC,tb(u)+TH/2)
    k=win(t,m1+.1,m2+.2,.3); p=cam.p1(-90,YC,tb(-90)+TH/2); x.circ(p[0],p[1],86+7*math.sin(t*6),None,k,stroke='good',w=7)
    k=sg(t,b[3]+.2,.6)
    if k>0:
        x.rect(0,0,W,H,'ink',.40*k); x.text('WHAT SHOULD WE CUT NEXT?',740,250,96,'txt',k,'l','an',sh=.8); x.text('Tell me in the comments',744,316,50,'cut',sg(t,b[3]+1.6),'l','b',sh=1); kk=sg(t,e+.4,.6)
        if kk>0: x.rect(740,400,620,349,'#0b1722',.7*kk,stroke='txt',lw=3,r=12,sa=.5*kk); x.circ(1550,574,120,'#0b1722',.7*kk,stroke='txt',w=3); x.text('Next video',1050,590,34,'mut',.8*kk,'c','sb'); x.text('Subscribe',1550,586,34,'mut',.8*kk,'c','sb')
