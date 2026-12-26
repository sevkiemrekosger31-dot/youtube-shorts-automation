from eng2 import *
from parts import grid,panel,streaks
import eng2
def fr(q,i,k): return q[i][0]+(q[i][1]-q[i][0])*k
def grp(x,a,f):
    if a<=.003: return
    if a>=.999: f(); return
    x.c.push_group(); f(); x.c.pop_group_to_source(); x.c.paint_with_alpha(a)
def flat(x): x.rect(0,0,W,H,'#142634'); grid(x,.05)
def KX(k):
    """camera keys (t, x along the bridge, z, yaw, pitch, dist, cx, cy)"""
    a=np.array(k,float); a[:,5]=np.log(a[:,5]); i=PchipInterpolator(a[:,0],a[:,1:])
    def f(t):
        tx,z,y,p,d,cx,cy=i(cl(t,a[0,0],a[-1,0])); return Cam((tx,0,z),y,p,math.exp(d),1700,cx,cy)
    return f
def sea2(x,X,Y,w,h,t=0,a=1.,amp=4):
    c=x.c; g=C.LinearGradient(0,Y,0,Y+max(h,1)); g.add_color_stop_rgba(0,*hx('#2f87a3'),a); g.add_color_stop_rgba(1,*hx('#0f4059'),a); c.move_to(X,Y+h)
    for i in range(0,int(w)+24,24): u=min(i,w); c.line_to(X+u,Y+amp*math.sin((X+u)*.02+t*2.2)+amp*.5*math.sin((X+u)*.011-t*1.5))
    c.line_to(X+w,Y+h); c.close_path(); c.set_source(g); c.fill()
def rock2(x,X,w,y0,y1,y2,a=1.,seed=3,cracked=True):
    """cracked rock over solid rock"""
    c=x.c; x.rect(X,y0,w,y1-y0,ROCK1,a); x.rect(X,y1,w,max(0,y2-y1),ROCK2,a); r=np.random.default_rng(seed); c.save(); c.rectangle(X,y0,w,y2-y0); c.clip()
    if cracked:
        for i in range(int(w/26)):
            u=X+r.random()*w; v=y0+r.random()*(y1-y0); c.move_to(u,v)
            for j in range(3): u+=r.uniform(-26,26); v+=r.uniform(8,26); c.line_to(u,v)
        x.col('ink',.42*a); c.set_line_width(2); c.stroke()
    for i in range(int(w/20)): u=X+r.random()*w; v=y1+8+r.random()*(y2-y1); L=20+60*r.random(); x.line(u,v,u+L,v,'ink',1.5,.2*a)
    c.restore(); x.line(X,y0,X+w,y0,'#f3d9a8',3,a)
def dusk2(x,h=600):
    c=x.c; g=C.LinearGradient(0,0,0,h); [g.add_color_stop_rgb(o,*hx(v)) for o,v in((0,'#0d1f30'),(.6,'#2a4d58'),(1,'#dba468'))]; c.set_source(g); c.rectangle(0,0,W,h); c.fill()
def words(x,X,Y,L,a=1.,al='l'):
    for t,z,col,k,wt in L: x.text(t,X,Y,z,col,a*k,al,wt,sh=1); Y+=z*1.12
def rain(x,t,a,n=90,seed=3):
    r=np.random.default_rng(seed); c=x.c
    for i in range(n): X=(r.random()*2300-t*620)%2300-200; Y=(r.random()*1100+t*1500)%1100; c.move_to(X,Y); c.line_to(X-20,Y+46)
    x.col('txt',.28*a); c.set_line_width(2); c.stroke()

# 1 ---------------------------------------------------------------
def tubcut(x,cam,lvl,t):
    """fender and floor, cut open, no pier yet; lvl = water level inside"""
    piercut(x,cam,-1,0,1,1,1); q=lambda a0,b0,a1,b1:[[-TX+a0,YC,b0],[-TX+a1,YC,b0],[-TX+a1,YC,b1],[-TX+a0,YC,b1]]
    pol(x,cam,q(-17,-10.4,17,4.4),'#2a3b46'); 
    if lvl>-10.3: pol(x,cam,q(-17,-10.4,17,lvl),'#2f87a3'); segs(x,cam,[[-TX-17,YC,lvl]],[[-TX+17,YC,lvl]],'#bfe4ee',3)
def intro(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]
    K=KX([(0,-560,95,34,6,1500,960,560),(b[0]+2.2,-700,60,24,6,1050,960,540),(b[1]-.2,-690,50,16,7,900,960,540),(b[1]+1.8,-632,-4,-10,9,205,960,500),(b[2]-.4,-632,-4,-4,9,195,960,500),(b[2]+1.6,-40,100,6,4,1950,960,600),(b[3]-.2,40,100,2,4,1950,960,600),(b[3]+2.,0,100,-4,4,1900,960,590),(b[4]+.4,-430,120,30,4,1000,1330,560),(b[5]-.2,-400,120,36,4,1050,1330,560),(b[5]+1.4,0,60,2,3,2000,960,640),(D,0,60,-3,3,1900,960,690)])
    cam=K(t); f=1-sg(t,b[1]+.2,1.1)*(1-sg(t,b[2]-.5,.8)); swp=None; br=1-sg(t,b[1]+1.,.9)*(1-sg(t,b[2]-.3,.8)); br=min(br,1-.86*sg(t,b[3]+.2,1.1)*(1-sg(t,b[4]-.4,.8)))
    if t>b[5]+1.: swp=mix(-1500,1700,ss((t-b[5]-1.)/3.4))
    fg=win(t,fr(q,2,.38),b[4]-.1,.8)
    if swp is not None and swp<1690:
        ocean(x,cam,front=1,t=t); bridge(x,cam,t=t); c=x.c; p=cam.p1(swp,YC,0)[0]; c.save(); c.rectangle(0,0,p,H); c.clip(); ocean(x,cam,front=0,t=t); bridge(x,cam,t=t,cut=True); c.restore(); x.line(p,0,p,H,'cut',6)
    else:
        cut=swp is not None or f<.98; ocean(x,cam,front=0 if cut else 1,t=t)
        if br<.98:
            if cut: 
                pier(x,cam,-1,0,1,1,True); tubcut(x,cam,mix(0,-10.4,ss((t-fr(q,1,.55))/2.4)),t)
            grp(x,br,lambda:bridge(x,cam,t=t,cut=cut))
        else: bridge(x,cam,t=t,cut=cut)
        if swp is None: seafront(x,cam,f if f<.98 else 0)
    # 0: distance from shore
    k=eo((t-fr(q,0,.42))/1.2)*(1-sg(t,b[1]-.2,.4))
    if k>0:
        A,B=cam.p1(-976,-60,0),cam.p1(-668,-60,0); x.dim(A[0],A[1]+16,B[0],B[1]+16,'',k); x.text(f'{1100*k:,.0f} ft',(A[0]+B[0])/2,max(A[1],B[1])+150,120,'txt',k,'c','an',sh=1)
    a=win(t,b[1]+1.4,b[2]-.2,.4)
    if a>0:
        p=cam.p1(-TX+26,YC,-4); x.lab(p[0],p[1],p[0]+110,p[1]-250,'Concrete ring',sg(t,fr(q,1,.2)),size=48,col='cut',a=a); p=cam.p1(-TX+12,YC,-16); x.lab(p[0],p[1],p[0]+290,p[1]+90,'The size of a football field',sg(t,fr(q,1,.42)),size=44,a=a)
        p=cam.p1(-TX-10,YC,-7); x.lab(p[0],p[1],130,p[1]-190,'Pumped dry',sg(t,fr(q,1,.72)),size=48,a=a,col='#9fd8ea')
        if t<fr(q,1,.55)+2.8: P0=cam.p1(-TX-13,YC,-6); P1=cam.p1(-TX-13,YC,14); x.arrow(*P0,*P1,'#9fd8ea',14,a*sg(t,fr(q,1,.55)))
    # 2: tide, fog, fault
    fo=1-.62*win(t,fr(q,2,.60),b[3]+.1,.6); fogbank(x,t,560,.85*fg*fo,170); fogbank(x,t,720,.55*fg*fo,170,seed=5)
    a=win(t,b[2]+.2,b[3]-.1,.4)
    if a>0:
        for i in range(7):
            u=-520+i*170; ph=(t*.5+i*.17)%1; A=cam.p1(u,900-1000*ph,0); B=cam.p1(u,330-1000*ph,0); x.arrow(*A,*B,'#bfe9f2',10,a*sg(t,b[2]+.3+i*.06)*math.sin(math.pi*ph))
        x.text('7+ mph tide',120,300,72,'#bfe9f2',a*sg(t,b[2]+.6),'l','b',sh=1); x.text('Fog',120,400,72,'txt',a*sg(t,fr(q,2,.42)),'l','b',sh=1)
        for i in range(2): ship(x,cam,-250+i*420-t*6,900+500*i,170,a=a*.9)
        k=sg(t,fr(q,2,.66),.7)
        if k>0:
            Y=cam.p1(0,9650,0)[1]; x.line(960-900*k,Y,960+900*k,Y,'cut',7,a,dash=[26,14]); x.text('San Andreas Fault: about 6 miles',1670,Y-26,46,'txt',a*k,'r','b',sh=1)
    k=win(t,b[3]+.4,b[4]-.2,.35); x.text('IMPOSSIBLE?',960,560,230,'txt',k,'c','an',sh=.8)
    a=win(t,b[4],b[5]-.02,.3)
    if a>0:
        for i,(s,d) in enumerate((('Building on the ocean floor?',.02),('A road hanging from wire?',.34),('A bridge that has to move?',.72))): x.text(s,120,330+i*105,60,'txt',a*sg(t,fr(q,4,d),.35),'l','b',sh=1)
    k=eo((t-e-.25)/.7)
    if k>0: 
        x.rect(96,150,14,330*k,'cut'); c=x.c; c.save(); c.rectangle(110,90,1500*k,460); c.clip(); x.text('GOLDEN GATE BRIDGE',140,300,170,'txt',1,'l','an',sh=.7); x.text('HOW WAS IT BUILT?',140,462,124,'cut',1,'l','an',sh=.7); c.restore()

# 2 ---------------------------------------------------------------
MAR=[(230,-10),(300,90),(430,150),(520,235),(640,270),(720,330),(800,372),(872,384),(905,330),(960,300),(1010,215),(1090,170),(1150,90),(1180,-10)]
SFR=[(300,H+10),(330,900),(420,760),(560,690),(700,650),(806,604),(872,596),(960,640),(1090,655),(1230,690),(1330,760),(1380,880),(1400,H+10)]
def smooth(P0):
    p=np.array(P0,float); u=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]; v=np.linspace(0,u[-1],160); w=PchipInterpolator(u,p)(v); r=np.random.default_rng(12); n=np.convolve(r.normal(size=172),np.ones(13)/13,'valid')*9; w[:,1]+=n*np.minimum(1,np.minimum(np.arange(160),np.arange(160)[::-1])/12); return w.tolist()
MAR,SFR=smooth(MAR),smooth(SFR)
def chart(x,t,a=1.):
    """schematic map, north is up; the Pacific on the left, the bay on the right"""
    c=x.c; x.rect(0,0,W,H,'#1c5a73',a); r=np.random.default_rng(6)
    for i in range(90): X,Y=(r.random()*W+t*5)%W,r.random()*H; x.line(X,Y,X+18+30*r.random(),Y,'txt',1.6,.12*a)
    for P0,col in((MAR,'#7d7550'),(SFR,'#8c7f5c')):
        c.move_to(*P0[0]); [c.line_to(*p) for p in P0[1:]]; c.close_path(); x.col(col,a); c.fill_preserve(); x.col('#e7cf9c',a); c.set_line_width(6); c.stroke()
def boat(x,X,Y,s,col='#e9dcc6',a=1.,d=1): x.poly([(X-44*s*d,Y-12*s),(X+30*s*d,Y-12*s),(X+52*s*d,Y),(X+30*s*d,Y+12*s),(X-44*s*d,Y+12*s)],col,a); x.rect(X-20*s,Y-7*s,30*s,14*s,'#24404f',a)
def prof(x,t,X,Y,a=1.):
    """section of the strait, bridge line; X(u), Y(z) map meters to pixels"""
    us=np.linspace(-1500,1500,151); c=x.c; g=C.LinearGradient(0,Y(0),0,Y(-113)); g.add_color_stop_rgba(0,*hx('#2f87a3'),a); g.add_color_stop_rgba(1,*hx('#0c3550'),a); w=[u for u in us if bed(u)<=0]
    c.move_to(X(w[0]),Y(0)); [c.line_to(X(u),Y(bed(u))) for u in w]; c.line_to(X(w[-1]),Y(0)); c.close_path(); c.set_source(g); c.fill()
    for o0,o1,col in((0,-9,ROCK1),(-9,-60,ROCK2),(-60,-900,ROCK3)): x.poly([(X(u),Y(bed(u)+o0)) for u in us]+[(X(u),Y(bed(u)+o1)) for u in us[::-1]],col,a)
    x.poly([(X(u),Y(bed(u))) for u in us],None,stroke='#f3d9a8',w=4,close=False,sa=a); x.line(X(-985),Y(0),X(640),Y(0),'#bfe4ee',3,.9*a)
def strait(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.35)
    if a>0:
        chart(x,t); k=sg(t,b[0]+.2,.5); x.text('PACIFIC OCEAN',130,470,62,'#bfe0ec',k,'l','b',sh=.6); x.text('SAN FRANCISCO BAY',1180,500,62,'#bfe0ec',k,'l','b',sh=.6); x.text('Marin',770,250,46,'txt',k,'c','b',sh=1); x.text('San Francisco',860,800,46,'txt',k,'c','b',sh=1)
        k=1-.45*sg(t,fr(q,0,.3)); y0,y1=mix(490,596,1),mix(490,384,1); g=eo((t-b[0]+.2)/1.); x.line(872,mix(490,y0,g),872,mix(490,y1,g),'iop',13,k); [x.circ(872,v,11,'txt',k) for v in(432,548)]
        k=sg(t,fr(q,0,.30),.6)
        if k>0:
            pu=.5+.5*math.sin(t*4); c.save(); c.translate(872,490); c.scale(1,.72); c.new_sub_path(); c.arc(0,0,150+6*pu,0,2*math.pi); c.restore(); x.col('steel',k); c.set_line_width(6); c.stroke()
            x.lab(960,402,1180,330,'The Golden Gate: the strait',k,size=50,col='steel')
            for i in range(4): ph=(t*.45+i*.25)%1; X=mix(620,1130,ph); x.arrow(X-34,490,X+34,490,'#bfe9f2',10,k*math.sin(math.pi*ph)*sg(t,fr(q,0,.55)))
        note(x,'Schematic map')
    X=lambda u:960+u*.70; ys=1.42; Y=lambda z:575-z*ys
    a=sg(t,b[1]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            flat(x); prof(x,t,X,Y); k=eo((t-fr(q,1,.15))/1.5)*(1-sg(t,b[3]-.2,.4)); xx=X(40); x.line(xx,Y(0),xx,Y(-113*k),'txt',4,cl(k*3)); x.circ(xx,Y(-113*k),9,'cut',cl(k*3)); x.text(f'{372*min(1,k):.0f} ft',xx+26,Y(-60)+26,84,'txt',cl(k*3),'l','an',sh=1)
            # a tower that cannot stand in the middle, then two at the edges
            g=ss((t-b[2]-.1)/1.3); k=sg(t,fr(q,1,.62),.5); gh=lambda s,al:(x.rect(X(s)-9,Y(227),18,Y(0)-Y(227),'iop',al),x.rect(X(s)-15,Y(13),30,Y(bed(s))-Y(13),'cut',al))
            if k>0 and g<1:
                gh(40,k*(1-g)*.9); kk=sg(t,fr(q,1,.80),.25)*(1-sg(t,b[2],.3)); x.line(X(40)-70,Y(190),X(40)+70,Y(40),'cut',16,kk); x.line(X(40)+70,Y(190),X(40)-70,Y(40),'cut',16,kk)
            if g>0: gh(mix(40,-TX,g),g); gh(mix(40,TX,g),g)
            k=eo((t-fr(q,2,.55))/1.5)
            if k>0:
                pts=[(X(-TX+2*TX*k*i/40),Y(cz(-TX+2*TX*k*i/40))) for i in range(41)]; x.poly(pts,None,stroke='iol',w=6,close=False); x.line(X(-TX),Y(74),X(-TX+2*TX*k),Y(74),'iop',7)
                for s in(-1,1): x.poly([(X(s*mix(TX,AX,i/12)),Y(cz(s*mix(TX,AX,i/12)))) for i in range(13)],None,stroke='iol',w=5,close=False,sa=k); x.line(X(s*TX),Y(73),X(s*AX),Y(66),'iop',6,k)
                for u in np.arange(-600,601,40): 
                    if u<-TX+2*TX*k: x.line(X(u),Y(cz(u)),X(u),Y(74),'iol',1.6,.6)
            k=sg(t,b[3]-.1,.9); y=Y(262)+2
            if k>0: x.dim(X(-TX),y+26,X(TX),y+26,'',k); x.text(f'{4200*eo((t-b[3]+.1)/1.2):,.0f} ft',960,y,130,'txt',k,'c','an',sh=1); x.text('Longest span in the world until 1964',960,Y(262)+112,44,'steel',sg(t,fr(q,3,.42)),'c','b',sh=1)
            note(x,'Height and depth exaggerated')
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            chart(x,t); br=ss((t-fr(q,4,.18))/.9)*(1-sg(t,fr(q,4,.52),.4)); x.text('PACIFIC OCEAN',130,470,52,'#bfe0ec',.45,'l','b'); 
            c.save(); c.translate(872,490); 
            for s in(-1,1): c.save(); c.translate(0,s*106); c.rotate(-s*.75*br); x.rect(-7,min(0,-s*106),14,106,'iop'); c.restore()
            c.restore()
            k=sg(t,b[4],.4)*(1-sg(t,fr(q,4,.52),.4)); 
            for i,(X0,Y0) in enumerate(((1150,470),(1290,560),(1430,455),(1570,565))): u=min(1,(t-b[4])*.4); boat(x,X0-60*u,Y0,1.5,'#8fa3ab',k,-1)
            x.text('The Navy: what if it falls,',1130,250,50,'txt',k*sg(t,fr(q,4,.05)),'l','b',sh=1); x.text('and traps ships inside?',1130,312,50,'cut',k*sg(t,fr(q,4,.22)),'l','b',sh=1)
            k=sg(t,fr(q,4,.56),.4)
            if k>0:
                x.line(960,300,1090,655,'txt',4,.7*k,dash=[16,12]); x.line(1010,215,1230,690,'txt',4,.7*k,dash=[16,12]); u=.5-.5*math.cos((t-b[4])*1.1); boat(x,mix(960,1090,u),mix(300,655,u),1.2,a=k); u=.5-.5*math.cos((t-b[4])*1.1+2); boat(x,mix(1010,1230,u),mix(215,690,u),1.2,a=k)
                x.text('The ferries belonged to a railroad',1130,250,48,'txt',k,'l','b',sh=1); kk=sg(t,fr(q,4,.85),.3); x.text('It sued.',1130,350,84,'cut',kk,'l','an',sh=1)
            note(x,'Schematic map')
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)
    if a>0:
        def f():
            flat(x); x.text('The bond vote',130,250,44,'mut',1,'l','sb')
            for i,(n,v,col) in enumerate((('Yes',145057,'good'),('No',46954,'cut'))):
                k=eo((t-b[5]-.2-i*.25)/1.1); Y0=290+i*150; x.rect(130,Y0,v/145057*760*k,104,col); x.text(n,160,Y0+72,60,'ink',k,'l','b'); x.text(f'{v*k:,.0f}',130+v/145057*760*k+24,Y0+70,56,'txt',k,'l','b')
            x.text(f'${35*eo((t-fr(q,5,.25))/1.2):.0f} million',1190,430,130,'steel',sg(t,fr(q,5,.25)),'l','an') if False else x.text(f'${35*eo((t-fr(q,5,.25))/1.2):.0f} MILLION',130,790,170,'steel',sg(t,fr(q,5,.25)),'l','an',sh=1); x.text('in bonds',130+x.tw('$35 MILLION',170,'an')+30,790,52,'txt',sg(t,fr(q,5,.4)),'l','sb')
            k=sg(t,fr(q,5,.62)); x.rect(1180,420,440,400,'#e6dcc8',k,r=10); x.rect(1180,420,440,96,'cutd',k,r=10); x.text('JANUARY',1400,488,56,'txt',k,'c','an'); x.text('1933',1400,720,190,'ink',k*sg(t,fr(q,5,.7)),'c','an'); x.text('Work begins',1400,790,44,'cutd',k*sg(t,fr(q,5,.85)),'c','b')
        grp(x,a,f)
    if b[1]<t<b[4]: gauge2(x,(-34,0) if t<b[2] else (0,227.5),txt='Seafloor' if t<b[2] else 'Whole')

# 3 ---------------------------------------------------------------
def hybrid(x,X0,Y,w,a,col='glass',k=1.):
    """Strauss's early idea: stiff cantilever arms with a suspended middle"""
    c=x.c; c.save(); c.rectangle(X0-30,0,(w+60)*k,H); c.clip(); h=230; T=(.24,.76); f=lambda u,z:(X0+u*w,Y-z)
    def top(u):
        for s in T:
            d=abs(u-s)
            if d<=.17: return 46+(h-46)*(1-d/.17)**1.25
        return 46-20*(1-((u-.5)/.09)**2) if .41<u<.59 else 46
    us=np.sort(np.r_[np.linspace(0,1,47),T]); tp=[f(u,top(u)) for u in us]; bt=[f(u,0) for u in us]; x.poly(tp,None,stroke=col,w=5,close=False,sa=a); x.line(*bt[0],*bt[-1],col,6,a)
    for i in range(48): x.line(*tp[i],*bt[i],col,2.2,.8*a); x.line(*(tp[i] if i%2 else bt[i]),*(bt[i+1] if i%2 else tp[i+1]),col,2.2,.8*a)
    for s in T: x.poly([f(s-.022,0),f(s+.022,0),f(s+.03,-120),f(s-.03,-120)],col,.5*a,stroke=col,w=3)
    x.poly([f(.24,h)]+[f(.24+.52*i/20,58+(h-58)*(2*i/20-1)**2) for i in range(21)]+[f(.76,h)],None,stroke=col,w=4,close=False,sa=a)
    c.restore()
def slim(x,X0,Y,w,a,k=1.,col='iol',col2='iop',cw=5):
    f=lambda u,z:(X0+(u+AX)/(2*AX)*w,Y-z*w/(2*AX)); c=x.c; c.save(); c.rectangle(X0-30,0,(w+60)*k,H); c.clip()
    for s in(-1,1): p=f(s*TX,227); r=f(s*TX,-22); x.rect(p[0]-7,p[1],14,r[1]-p[1],col2,a)
    x.poly([f(u,cz(u)) for u in np.linspace(-AX,AX,80)],None,stroke=col,w=cw,close=False,sa=a); x.line(*f(-AX,68),*f(AX,68),col2,8,a)
    for u in np.arange(-940,941,30.5): 
        if abs(abs(u)-TX)>12: x.line(*f(u,cz(u)),*f(u,68),col,1.6,.55*a)
    c.restore()
def deckx(x,X,Y,s,a=1.,bottom=0.,ang=0.,road_=True,col='steel',car=True):
    """cross-section of the road: two 25 ft trusses 90 ft apart; X centre, Y road surface"""
    c=x.c; c.save(); c.translate(X,Y); c.rotate(ang); y=YL*s; h=7.6*s; x.rect(-y,0,2*y,.55*s,'cut',a); x.hatch([(-y,0),(y,0),(y,.55*s),(-y,.55*s)],gap=9,a=.5*a) 
    x.rect(-y,.55*s,2*y,1.5*s,'inner',a); x.rect(-y,.55*s,2*y,.22*s,col,a); x.rect(-y,1.85*s,2*y,.22*s,col,a)
    for i in range(17): x.line(-y+i*y/8,.6*s,-y+i*y/8,2*s,col,max(1.5,.08*s),.8*a)
    for d in(-1,1):
        x.rect(d*y-.55*s,-.1*s,1.1*s,1.1*s,col,a,r=3); x.rect(d*y-.55*s,h-1.*s,1.1*s,1.1*s,col,a,r=3); x.rect(d*y-.28*s,.6*s,.56*s,h-1.2*s,col,a)
        x.line(d*(y-.3*s),h-.6*s,d*(y-5.2*s),2*s,col,max(3,.22*s),a); x.rect(d*(y-.5*s)-(.06*s),-1.3*s,.14*s,1.3*s,'#c9d3d6',a)
    if bottom>0:
        for d in(-1,1): x.line(d*(y-.4*s),h-.45*s,d*mix(y-.4*s,0,bottom),h-.45*s,'good',max(6,.5*s),a)
        k=sg(bottom,.75,.25)
        for i in range(1,8): u=-y+i*y/4; x.rect(u-.3*s,h-.8*s,.6*s,.7*s,'good',a*k)
    if car:
        for i,u in enumerate((-8,-4.6,-1.4,2,5.2,8.4)): w=1.9*s; x.rect(u*s-w/2,-1.5*s,w,1.25*s,['#ff6a48','#7fd3de','#fff4e2','#ffcf5c'][i%4],a,r=.25*s); x.rect(u*s-w*.36,-1.4*s,w*.72,.45*s,'ink',.7*a,r=2)
    c.restore()
def book(x,X,Y,n,a=1.,w=430,h=44): x.rect(X,Y-h,w,h,['#2b5468','#8a4a38','#5a6a3a','#6b5a7a'][n%4],a,r=5); x.rect(X+w-14,Y-h+5,18,h-10,'#e6dcc8',a); x.rect(X+26,Y-h,8,h,'steel',.8*a); x.text(f'Volume {n+1}',X+54,Y-13,26,'txt',a,'l','sb')
def names(x,t,q,D):
    b=[c[0] for c in q]; flat(x); c=x.c; a=1-sg(t,b[3]-.35,.4)
    if a>0:
        def f():
            for i,(s1,s2,s3,d) in enumerate((('CHIEF ENGINEER','Joseph Strauss','First design: a hybrid',b[0]+.4),('BRIDGE EXPERT','Leon Moisseiff','Wanted a pure suspension bridge',b[1]+.1))):
                a0=sg(t,d,.45)*(1-.55*sg(t,b[i+1],.6)); Y=230+i*170; x.rect(120,Y-34,8,118*sg(t,d,.45),'cut',a0); x.text(s1,150,Y-8,27,'mut',a0,'l','sb'); x.text(s2,150,Y+46,54,'txt',a0,'l','b'); x.text(s3,150,Y+84,28,'mut',a0,'l','m')
            k2=sg(t,fr(q,1,.45),.7); k=eo((t-fr(q,0,.38))/2.2)
            if t<b[2]+.3:
                aa=1-sg(t,b[2]-.1,.4); X0,w=700,970
                x.line(X0-40,760,X0+w+40,760,'water',4,.8*aa); hybrid(x,X0,620,w,aa*(1-.93*k2),k=k) if k>0 else 0
                x.text('Cantilever',X0+.24*w,350,40,'glass',aa*sg(t,fr(q,0,.70))*(1-k2),'c','b',sh=1); x.text('Suspension',X0+.5*w,470,40,'glass',aa*sg(t,fr(q,0,.85))*(1-k2),'c','b',sh=1); x.text('Cantilever',X0+.76*w,350,40,'glass',aa*sg(t,fr(q,0,.70))*(1-k2),'c','b',sh=1)
                g=eo((t-fr(q,1,.55))/1.6); slim(x,X0,735,w,aa,k=g) if g>0 else 0; x.text('Lighter, longer, all suspension',X0+w/2,560 if False else 520,44,'iol',aa*sg(t,fr(q,1,.75)),'c','b',sh=1)
            k=sg(t,b[2]-.05,.4)
            if k>0:
                X,Y,s=1110,690,17; dx=120*ss((t-fr(q,2,.18))/1.6)*(1+.10*math.sin(t*2.2)); 
                for d in(-1,1):
                    X1=X+d*YL*s; x.line(X1+dx,Y,X1,210,'iol',7,k); x.circ(X1,206,20,'iop',k,stroke='iol',w=4); x.line(X1,226,X1,Y,'mut',2,.6*k,dash=[10,9])
                    kk=k*sg(t,fr(q,2,.62)); L=math.hypot(dx,Y-210); ux,uy=-dx/L,-(Y-210)/L; x.arrow(X1+dx+ux*120+34,Y+uy*120,X1+dx+ux*(300+10*math.sin(t*3))+34,Y+uy*(300+10*math.sin(t*3)),'good',13,kk)
                deckx(x,X+dx,Y,s,k,bottom=0); 
                for i in range(3): x.arrow(620+14*math.sin(t*4+i),Y+18+i*46,790+14*math.sin(t*4+i),Y+18+i*46,'txt',12,k*sg(t,fr(q,2,.2)))
                x.text('Wind',620,Y-20,42,'txt',k*sg(t,fr(q,2,.2)),'l','b',sh=1); x.text('Main cables',X,214,38,'iol',k,'c','b',sh=1); x.text('Part of the push',X+62,400,40,'good',k*sg(t,fr(q,2,.68)),'c','b',sh=1); x.text('goes up',X+62,448,40,'good',k*sg(t,fr(q,2,.68)),'c','b',sh=1); note(x,'Sideways movement exaggerated',k)
        grp(x,a,f)
    a=sg(t,b[3]-.05,.4)*(1-sg(t,b[5]-.3,.4))
    if a>0:
        def f():
            out=sg(t,fr(q,4,.18),.5); k=sg(t,fr(q,3,.34),.4); x.rect(120,226,8,118,'cut'); x.text('DESIGN ENGINEER',150,252,27,'mut',1,'l','sb'); x.text('?',150,310,60,'cut',1-k,'l','b'); x.text('Charles Ellis',150,306,54,'txt',k,'l','b'); x.text('Did the math',150,344,28,'mut',k,'l','m')
            for n in range(10):
                kk=eo((t-fr(q,3,.55)-n*.13)/.45); 
                if kk>0: book(x,980+(n%3)*12,824-n*47-(1-kk)*240,n,min(1,kk*1.5)*mix(1,.55,out*(1-sg(t,fr(q,4,.5),.5))))
            x.text('10 volumes, by hand',980,262 if False else 300,46,'steel',sg(t,fr(q,3,.62)),'l','b',sh=1)
            F=['Σ M = 0','T = H / cos θ','w L² / 8d','62,000,000 lb','E I / L','Δ = 27.7 ft','∫ y² dx','4,200 / 2']; low=sg(t,fr(q,4,.1),.6)
            for i in range(12):       # figures drift up in four lanes
                tt=(t*.10+(i//4)/3+(i%4)*.09)%1; X=150+(i%4)*200; y0=mix(420,650,low); Y=mix(850,y0,tt); x.text(F[(i*3+int(t*.10+(i//4)/3+(i%4)*.09))%8],X,Y,32,'glass',.75*math.sin(math.pi*tt)*sg(t,b[3]+.1),'l','m')
            k=sg(t,fr(q,4,.18),.4); x.rect(150,400,520,120,'cut',k*(1-.0),r=8); x.text('FIRED, LATE 1931',410,485,70,'txt',k,'c','an'); x.text('Kept calculating, without pay',150,590,46,'txt',sg(t,fr(q,4,.55)),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)
    if a>0:
        def f():
            X,Y,w,h=520,170,860,640; x.rect(X,Y,w,h,'#6e4a2a',1,r=16); x.rect(X+16,Y+16,w-32,h-32,None,stroke='#d9a86a',lw=5,r=10); [x.circ(X+u,Y+v,10,'#d9a86a') for u in(44,w-44) for v in(44,h-44)]
            x.text('GOLDEN GATE BRIDGE',X+w/2,Y+118,62,'#f3d9a8',1,'c','an'); 
            for i,s in enumerate(('Joseph Strauss','Leon Moisseiff','Irving Morrow')): x.text(s,X+w/2,Y+220+i*72,46,'#f0cfa0',sg(t,b[5]+.1+i*.3,.35),'c','sb')
            k=sg(t,fr(q,5,.62),.6); Yn=Y+220+3*72+22; x.rect(X+190,Yn-52,w-380,76,'#4a2f1a',1,r=8); x.rect(X+190,Yn-52,w-380,76,None,stroke='steel' if k>0 else 'cut',lw=3,sa=max(sg(t,b[5]+1.1),k),r=8); x.text('?',X+w/2,Yn+4,50,'cut',sg(t,b[5]+1.1)*(1-k)*(.65+.35*math.sin(t*5)),'c','b'); x.text('Charles Ellis',X+w/2,Yn+3,50,'steel',k,'c','b')
            x.text('2007',X+w/2,Y+h-52,76,'steel',sg(t,fr(q,5,.8)),'c','an')
        grp(x,a,f)

# 4 ---------------------------------------------------------------
def trest(x,cam,u0,u1,z,a=1.,broken=None,tb=0.,col='#a9825a'):
    """road on stilts, 3D. broken=(from,to) falls away with progress tb"""
    L=[(float(u),float(min(u+9,u1))) for u in np.arange(u0,u1-1,9)]; dk,sd=(hx('#c8a274'),hx('#6e5236')); P0=cam.pos
    for y in(5,-5):
        A=[];B=[]
        for u,v in L:
            br=broken and broken[0]<=u<broken[1]
            if br and tb>.05: continue
            A+=[[u,y,bed(u)],[u,y*.6,bed(u)]]; B+=[[u,y,z],[u,y,z]]
        segs(x,cam,A,B,'#7a5a3c' if y>0 else col,max(2,.8*cam.sc(((u0+u1)/2,y,0))),a)
        if y==5:
            for i,(u,v) in enumerate(L):
                br=broken and broken[0]<=u<broken[1]; dz_=0;tl=0
                if br: r=((i*37)%17)/17; p=cl(tb*1.5-r*.5); dz_=-26*p*p; tl=(r-.5)*14*p; al=a*(1-.75*p) 
                else: al=a
                pol(x,cam,[[u,-6,z+dz_-tl],[v,-6,z+dz_+tl],[v,6,z+dz_+tl],[u,6,z+dz_-tl]],dk,al); pol(x,cam,[[u,-6,z+dz_-tl-1.2],[v,-6,z+dz_+tl-1.2],[v,-6,z+dz_+tl],[u,-6,z+dz_-tl]],sd,al)
def hull(x,cam,X,Y,d=-1,a=1.,L=78,w=13):
    """freighter sailing along y"""
    n=np.array([(0,L*.5),(w*.36,L*.36),(w*.5,L*.2),(w*.5,-L*.46),(w*.3,-L*.5)]); p=np.concatenate([n,n[::-1]*[-1,1]]); p=p*[1,d]+[X,Y]; po=ccw(Polygon(p))
    f=lambda c0,c1:(lambda n:mixc(hx(c0),hx(c1),.5+.5*float(n[0]*SUN[0]+n[1]*SUN[1]))); pris(x,cam,po,0,3,f('#5a2016','#a8402c'),'#8a3a28',a); pris(x,cam,po,3,9.5,f('#16252f','#4a6474'),'#8a7a62',a)
    ho=lambda y0,y1,ww,z0,z1:pris(x,cam,ccw(Polygon([(X-ww,Y+d*y0),(X+ww,Y+d*y0),(X+ww,Y+d*y1),(X-ww,Y+d*y1)])),z0,z1,f('#8f8a80','#f3e9d6'),'#fff4e2',a)
    s=[(lambda:ho(-34,-24,4.6,9.5,15)),(lambda:(ho(-6,6,5,9.5,18),ho(-2,2,1.7,18,28))),(lambda:ho(20,27,4,9.5,12.5))]; 
    for g in (s if (cam.pos[1]-Y)*d>0 else s[::-1]): g()
    segs(x,cam,[[X,Y+d*16,9.5],[X,Y-d*15,9.5]],[[X,Y+d*16,30],[X,Y-d*15,30]],'#d8c7a8',2.4,a)
def trestle(x,t,q,D):
    b=[c[0] for c in q]; hit=fr(q,4,.62); stm=fr(q,5,.42); c=x.c
    K=KX([(0,0,60,-14,5,2300,960,560),(b[0]+2.2,0,20,-6,4,2250,960,500),(b[1]-.1,330,20,-14,4,1500,960,520),(b[1]+1.6,640,30,-26,9,420,860,560),(b[2]-.2,640,30,-20,9,420,860,560),(b[2]+2.2,-790,10,-8,7,640,960,520),(b[3]-.1,-800,5,-4,8,600,960,520),(b[3]+1.6,-822,6,14,13,350,930,600),(b[4]+.4,-822,8,16,12,340,930,620),(hit+.2,-815,6,12,10,300,900,640),(b[5]-.1,-812,6,8,10,320,900,640),(b[5]+1.2,-822,6,-4,9,350,920,620),(D,-822,8,-14,11,340,920,620)]); cam=K(t)
    shake=8*math.sin(t*46)*win(t,hit,hit+.8,.2); c.translate(shake,shake*.5); dark=win(t,b[5]-.2,b[6]+.3,.7); f=1-sg(t,b[0]+.3,1.6); swell=4 if dark else 0
    ocean(x,cam,front=0 if f<.98 else 1,t=t)
    if dark>0: c.push_group(); ocean(x,cam,'night',front=0,t=t); c.pop_group_to_source(); c.paint_with_alpha(dark)
    pn=ss((t-fr(q,1,.30))/1.8); pier(x,cam,1,pn,1,1,True) if pn>0 else 0; piercut(x,cam,1,pn) if pn>0 else 0
    # guides: where the two towers will stand
    k=win(t,b[0]+1.4,b[3]-.2,.5)*(1-.0)
    if k>0:
        for s in(-1,1):
            A=[[s*TX-8,YC,13],[s*TX+8,YC,13]]; B=[[s*TX-3.75,YC,227],[s*TX+3.75,YC,227]]; p,r=cam.pj(np.array(A,float)),cam.pj(np.array(B,float))
            for i in(0,1): x.line(*p[i],*r[i],'iol',3,.8*k,dash=[14,10])
    u1=mix(-985,-668,ss((t-fr(q,3,.10))/(b[4]-b[3]-1.))); z=4.6
    if t>b[3]:
        hb=ss((t-hit)/1.6); r1=ss((t-b[5]+.1)/1.1); sb=ss((t-stm)/1.8); r2=ss((t-fr(q,6,.10))/1.5); X0,X1=-862,-740
        if t<b[5]-.1: trest(x,cam,-985,u1,z,broken=(X0,X1),tb=hb)
        elif t<b[6]: trest(x,cam,-985,-668,z,broken=(-912,-668) if sb>0 else (X0,X1) if r1<1 else None,tb=sb if sb>0 else 1-r1)
        else: trest(x,cam,-985,-912,z+1.5*r2); trest(x,cam,-912,mix(-912,-668,r2),z+1.5) if r2>.02 else 0
        for i in range(3):
            if t<hit and u1>-960: u=-985+((t*22+i*120)%max(30,u1+985-12)); p=[[u-3,-2,z+.4],[u+3,-2,z+.4],[u+3,-2,z+3.4],[u-3,-2,z+3.4]]; pol(x,cam,p,['#ff6a48','#ffcf5c','#7fd3de'][i])
    # the freighter comes out of the fog
    a=win(t,b[4]+.3,b[5]+.3,.7)
    if a>0:
        fgc=lambda y,aa,h,sd:(c.save(),c.rectangle(-40,-40,W+80,cam.p1(-800,YC,0)[1]+44),c.clip(),fogbank(x,t,y,aa,h,seed=sd),c.restore()); fgc(430,.8*a,170,2); Yh=mix(420,46,ss((t-b[4]-.3)/(hit-b[4]-.3)) if t<hit else 1)-6*eo((t-hit)/1.2); 
        hull(x,cam,-800,Yh,-1,a*sg(t,b[4]+.2,1.4))
        if t>hit-.1: trest(x,cam,-985,X0,z); 
        fgc(610,.6*a,150,9); k=sg(t,hit,.15)*(1-sg(t,hit+.5,.5)); p=cam.p1(-800,8,5); [x.line(p[0],p[1],p[0]+150*math.cos(i*.7+.3),p[1]+110*math.sin(i*.7+.3),'#fff2b0',5,k) for i in range(9)]
    if dark>0:
        rain(x,t,dark); streaks(x,t,.7*dark,n=40,sp=1600)
        for i in range(5): u=-960+((i*77+t*34)%330); A=cam.pj(np.array([[u+d,YC,7*math.exp(-(d/11)**2)-1] for d in range(-26,27,4)],float)); x.poly(np.concatenate([A,A[-1:]+[0,30],A[:1]+[0,30]]),'#3f8fae',.75*dark)
    # labels
    a=win(t,b[1]+.8,b[2]+.1,.4)
    if a>0: 
        p=cam.p1(TX+11,YC,2); x.lab(p[0],p[1],1240,p[1]-190,'Rock ledge at the shore',sg(t,fr(q,1,.2)),size=46,a=a); p=cam.p1(TX+11,YC,10); x.text('About 6 months',1240,p[1]-96,46,'good',a*sg(t,fr(q,1,.72)),'l','b',sh=1); x.text('NORTH PIER',130,250,90,'txt',a*sg(t,b[1]+.9),'l','an',sh=1); x.text('January to June 1933',134,304,40,'mut',a*sg(t,b[1]+1.2),'l','sb',sh=1)
    a=win(t,b[2]+1.2,b[3]+.1,.4)
    if a>0:
        x.text('SOUTH PIER',130,250,90,'txt',a,'l','an',sh=1); A,B=cam.p1(-976,YC,16),cam.p1(-TX,YC,16); x.dim(*A,*B,'1,100 ft of open water',sg(t,fr(q,2,.45),.8),size=50,off=22,a=a); p=cam.p1(-TX,YC,-20); x.circ(p[0],p[1],16+4*math.sin(t*5),None,a,stroke='cut',w=6)
    a=win(t,fr(q,3,.2),b[4]-.05,.4); p=cam.p1(-880,-6,5); x.lab(p[0],p[1],130,280,'Access road on stilts',1,size=50,a=a,col='steel')
    a=win(t,b[4]+.1,b[5]-.1,.4); x.text('August 1933',130,250,60,'txt',a,'l','b',sh=1); x.text('≈ 400 ft wrecked',130,330,72,'cut',a*sg(t,fr(q,4,.8)),'l','an',sh=1)
    a=win(t,fr(q,5,.25),b[6]-.1,.35); x.text('December 1933',130,250,60,'txt',a,'l','b',sh=1); x.text('800 ft wrecked',130,330,72,'cut',a*sg(t,fr(q,5,.65)),'l','an',sh=1)
    a=sg(t,b[6]+.1,.4); x.text('Rebuilt, 5 ft higher',130,250,60,'good',a,'l','b',sh=1); k=sg(t,fr(q,6,.45),.5); p=cam.p1(-912,-6,z+1.5); x.arrow(p[0]-60,p[1]+34,p[0]-60,p[1]-70,'good',14,k)
    gauge2(x,(0,13.4) if t<b[3] else (-22,6),txt='Pier' if t<b[3] else 'Trestle')

# 5 ---------------------------------------------------------------
def barge(x,X,Y,s=1.,a=1.): x.poly([(X-210*s,Y-26*s),(X+210*s,Y-26*s),(X+190*s,Y+20*s),(X-190*s,Y+20*s)],'#5f7680',a); x.rect(X+90*s,Y-86*s,76*s,60*s,'#e9dcc6',a); x.rect(X+104*s,Y-74*s,20*s,20*s,'ink',.7*a); x.line(X-60*s,Y-26*s,X,Y-190*s,'steel',8*s,a); x.line(X+50*s,Y-26*s,X,Y-190*s,'steel',8*s,a); [x.circ(X-190*s+i*42*s,Y-2*s,5*s,'ink',.5*a) for i in range(10)]
def diver(x,X,Y,h,a=1.,t=0.):
    """hard-hat diver"""
    u=h/7.; sw=.12*math.sin(t*2); 
    x.rect(X-u*1.05,Y-u*4.9,u*2.1,u*2.7,'#b9a27a',a,r=u*.6); x.rect(X-u*.95,Y-u*2.6,u*.82,u*2.3,'#a8926c',a,r=u*.3); x.rect(X+u*.13,Y-u*2.6,u*.82,u*2.3,'#a8926c',a,r=u*.3); x.rect(X-u*1.1,Y-u*.45,u*1.05,u*.45,'#5a4a38',a,r=u*.1); x.rect(X+u*.08,Y-u*.45,u*1.05,u*.45,'#5a4a38',a,r=u*.1)
    c=x.c
    for d in(-1,1): c.save(); c.translate(X+d*u*1.05,Y-u*4.5); c.rotate(-d*(.5+sw*d)); x.rect(-u*.33,0,u*.66,u*2.3,'#b9a27a',a,r=u*.3); x.circ(0,u*2.35,u*.34,'#8a4a38',a); c.restore()
    x.rect(X-u*.95,Y-u*5.2,u*1.9,u*.55,'steel',a,r=u*.2); x.circ(X,Y-u*6.0,u*1.02,'#d9a13f',a); x.circ(X,Y-u*6.0,u*1.02,None,a,stroke='#8a5a1c',w=max(2,u*.1)); x.circ(X,Y-u*5.95,u*.5,'#1c3646',a,stroke='#8a5a1c',w=max(2,u*.14)); [x.circ(X+d*u*.82,Y-u*6.1,u*.2,'#1c3646',a) for d in(-1,1)]; x.circ(X-u*.15,Y-u*6.1,u*.14,'#cfe8ff',.8*a)
def blast(x,t,q,D):
    b=[c[0] for c in q]; s=13.2; Y0=268; y=lambda d:Y0+d*s; c=x.c; r1,r2=21.3,30.5; T1,T2=fr(q,1,.38),fr(q,1,.93); 
    dig=.10*sg(t,T1,.3)+.32*sg(t,T2+.1,.5)+.58*ss((t-b[2]-1.2)/(b[3]-b[2]-1.2)); L,Rr=520,1180; sh=10*math.sin(t*50)*win(t,T2,T2+.9,.15); x.rect(0,0,W,H,ROCK2); x.rect(0,0,W,Y0,'#1b3947'); x.rect(0,Y0,W,(r1)*s,'#1c5a73'); c.save(); c.translate(sh,sh*.6)
    dusk2(x,Y0+10); sea2(x,-30,Y0,W+60,y(r1)-Y0+4,t); rock2(x,-30,W+60,y(r1),y(r2),H+20)
    # hole
    hb=y(r1)+(r2-r1)*s*dig; r=np.random.default_rng(2); edge=[(L-40+i*(Rr-L+80)/14,hb+(r.uniform(-9,9) if dig<.98 else 0)+(3.05*s*ss((t-b[3]+.6)/.9) if 5<=i<=9 else 0)) for i in range(15)]
    if dig>0: x.poly([(L-90,y(r1)-3)]+edge+[(Rr+90,y(r1)-3)],'#1d5f7a'); x.poly([(L-90,y(r1))]+edge+[(Rr+90,y(r1))],None,stroke='#f3d9a8',w=4,close=False)
    x.line(0,y(r2),W,y(r2),'good',3,sg(t,fr(q,0,.72)),dash=[14,10])
    # depth ruler
    k=eo((t-b[0]-.2)/1.6); X=250; d=mix(0,30.5,k); x.line(X,Y0,X,y(d),'txt',5); 
    for ft in range(0,101,20):
        if ft*.3048<=d+.1: x.line(X-14,y(ft*.3048),X+14,y(ft*.3048),'txt',4); x.text(f'{ft} ft',X-28,y(ft*.3048)+11,34,'txt',1,'r','sb',sh=1)
    la=1-sg(t,b[1]-.2,.4); x.lab(960,y(r1)+4,1020,y(r1)-86,'Rock starts 60 to 80 ft down',sg(t,b[0]+1.),size=46,a=la); x.lab(960,y(26),1070,y(26)+16,'Cracked rock',sg(t,fr(q,0,.42)),size=46,a=la,col='steel'); x.text('Good rock: 100 ft',900,y(r2)+66,50,'good',sg(t,fr(q,0,.75))*(1-sg(t,b[3]-.2,.4)),'l','b',sh=1)
    bob=4*math.sin(t*1.6); bx0=850 if t<b[3] else mix(850,640,sg(t,b[3]-.2,1.)); ba=1; barge(x,bx0,Y0+bob-6,1.,ba)
    if t<b[1]:        # sounding line: water, cracked rock, good rock
        dp_=mix(mix(0,r1,ss((t-b[0]-.1)/1.6)),r2,ss((t-fr(q,0,.42))/(q[0][1]-fr(q,0,.42)-.6))); al=1-sg(t,b[1]-.5,.4); x.line(bx0,Y0-180,bx0,y(dp_),'steel',5,al); x.poly([(bx0-11,y(dp_)-20),(bx0+11,y(dp_)-20),(bx0,y(dp_)+6)],'steel',al)
    if b[1]-.4<t<b[2]:
        pk=eo((t-b[1]+.3)/1.); x.line(bx0,Y0-180,bx0,mix(Y0,y(r1)-10,pk),'#c9d3d6',22); 
        p=(t-b[1]-.4)/(T1-b[1]-.4)
        if 0<p<1: yy=mix(Y0-160,y(r1)-4,p*p); x.rect(bx0-6,yy-46,12,46,'cut')
        for T0,R0 in((T1,90),(T2,330)):
            u=(t-T0)/1.25
            if 0<u<1:
                for i in range(26): an=i*2.4; rr=R0*eo(u)*(.4+.6*((i*37)%10)/10); x.circ(bx0+rr*math.cos(an),y(r1+3)+rr*.7*math.sin(an)-60*u*(1-u),5+R0*.05*(1-u),['#fff2b0','steel','cut','#8d7459'][i%4],(1-u)**.6)
                x.circ(bx0,y(r1+3),R0*.62*eo(u*1.6),'#fff2b0',.95*(1-u)**1.4); x.circ(bx0,y(r1+3),R0*.36*eo(u*1.6),'#ffffff',(1-u)**2); x.circ(bx0,y(r1+3),R0*1.6*u,None,.9*(1-u),stroke='txt',w=7)
        if T1+.5<t<T2:
            g=ss((t-T1-.6)/(T2-T1-.9)); yy=mix(Y0+40,y(r1+7),g); x.rect(bx0-13,yy-170,26,170,'#8fa3ab'); x.rect(bx0-13,yy-52,26,52,'cut'); x.poly([(bx0-13,yy),(bx0+13,yy),(bx0,yy+22)],'#8fa3ab'); hm=abs(math.sin(t*7)); x.rect(bx0-26,yy-222-40*hm,52,44,'steel')
            x.lab(bx0+13,yy-26,1130,max(420,yy-90),'≈ 200 lb of explosives',sg(t,fr(q,1,.52)),size=48,col='cut')
        if 0<(t-T1)<1.6: x.text('Small charge',bx0+130,y(r1)-60,40,'txt',win(t,T1,T1+1.6,.3),'l','b',sh=1)
    if b[2]-.1<t<b[3]+.2:
        ph=((t-b[2]+.1)/2.3)%1; yy=mix(Y0+10,hb-8,ss(ph/.42)) if ph<.5 else mix(hb-8,Y0+10,ss((ph-.5)/.45)); op=1-ss((ph-.36)/.12) if ph<.5 else 0; px=bx0+[-150,60,-40,160][int((t-b[2]+.1)/2.3)%4]; al=win(t,b[2]-.1,b[3]+.2,.3); x.line(bx0,Y0-180,px,yy-96,'txt',5,al); x.rect(px-20,yy-100,40,26,'steel',al)
        for d in(-1,1): c.save(); c.translate(px+d*10,yy-78); c.rotate(-d*(.15+.5*op)); x.poly([(0,0),(d*66,18),(d*58,64),(d*4,78)],'steel',al,stroke='#8a5a1c',w=4); c.restore()
        if ph>.48: [x.circ(px-34+i*13,yy-14+7*math.sin(i*2),10,'#8d7459',al) for i in range(6)]
        x.text(f'{45000*eo((t-b[2]-.4)/3):,.0f}',1230,400,150,'txt',sg(t,fr(q,2,.45))*al,'l','an',sh=1); x.text('cubic yards of rock',1236,456,44,'txt',sg(t,fr(q,2,.5))*al,'l','sb',sh=1)
    k=sg(t,b[3]-.1,.5)
    if k>0:
        x.rect(0,Y0+6,W,H,'#0f3a48',.35*k); rr=np.random.default_rng(9)
        for i in range(110): X=(rr.random()*W+t*(60+90*rr.random()))%W; Y=Y0+20+rr.random()*(hb-Y0); x.circ(X,Y,1.5+3*rr.random(),'#cfe0c8',.35*k)
        dn=ss((t-b[3]-.2)/(q[3][1]-b[3]-2.2)); 
        for i,(X,hh) in enumerate(((820,190),(1090,150))): yy=mix(Y0+150,hb-2+(3.05*s if i==0 else 0),cl(dn*1.1-i*.1)); c.save(); c.rectangle(0,Y0+8,W,H); c.clip(); g=C.RadialGradient(X,yy-hh*.8,20,X,yy-hh*.8,260); g.add_color_stop_rgba(0,*hx('#fff2b0'),.38*k); g.add_color_stop_rgba(1,*hx('#fff2b0'),0); c.set_source(g); c.arc(X,yy-hh*.8,260,0,6.3); c.fill(); c.restore(); c.new_path(); c.move_to(bx0+(i*2-1)*40,Y0+10); c.curve_to(X-60,Y0+120,X+50*math.sin(t),yy-hh*1.3,X,yy-hh); x.col('#e9dcc6',k); c.set_line_width(5); c.stroke(); diver(x,X,yy,hh,k,t+i); [x.circ(X+20+8*math.sin(j*2+t*3),yy-hh-((t*90+j*40)%200),3+j%3*2,'#dff4fb',.7*k*(1-((t*90+j*40)%200)/200)) for j in range(6)]
        fm=sg(t,fr(q,3,.80),.8); x.rect(1250,hb-250*fm,20,250*fm,'steel'); [x.rect(1270,hb-250*fm+i*80*fm,34,8,'steel',fm) for i in range(4)]; x.text('Steel form',1320,hb-120,40,'steel',fm,'l','b',sh=1)
        x.text(f'{110*dn:.0f} ft',380,Y0+150,130,'txt',k,'l','an',sh=1); x.text('Cold, fast, murky',384,Y0+206,44,'#bfe9f2',sg(t,fr(q,3,.45)),'l','b',sh=1); [x.arrow(90+((t*200+i*230)%560),y(8+i*4),180+((t*200+i*230)%560),y(8+i*4),'#bfe9f2',8,.5*k) for i in range(3)]
    c.restore(); gauge2(x,-r1 if t<b[1] else -mix(r1,r2,dig),txt='−70 ft' if t<b[1] else None)

# 6 ---------------------------------------------------------------
def ringpt(a,rx,ry): f=lambda v:np.sign(v)*abs(v)**.62; return rx*f(math.cos(a)),ry*f(math.sin(a))
def ringplan(x,X,Y,S,k,a=1.,gap=False,n=22):
    """oval wall from above, long side left to right, built block by block"""
    for i in range(n):
        kk=cl(k*n-i)
        if kk<=0 or (gap and i in(0,n-1)): continue
        e=np.linspace(2*math.pi*i/n,2*math.pi*(i+1)/n,5); P1=[ringpt(v,47.4,25.9) for v in e]+[ringpt(v,37.6,17) for v in e[::-1]]; p=[(X+u*S,Y+v*S-(1-eo(kk))*60) for u,v in P1]; x.poly(p,'cut',a*kk); x.hatch(p,gap=13,a=.5*a*kk); x.poly(p,None,stroke='ink',w=4,sa=a*kk)
def tub(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    # A: section across the bridge, the long side of the ring
    kz=ss((t-b[7]+.4)/1.6); s=mix(11.,11.9,kz); X0=mix(640,628,kz); Y0=mix(330,392,kz); X=lambda u:X0+u*s; Y=lambda z:Y0-z*s; swell=mix(5,16,win(t,b[3]-.2,b[4],.6)); on=t<b[1]+.3 or (b[3]-.1<t<b[4]+.35) or t>b[5]-.15
    wall=ss((t-b[0]-.5)/(q[0][1]-b[0]-.6)) if t<b[1]+.4 else 1; fl=ss((t-fr(q,5,.12))/(q[5][1]-b[5]+.1)); pump=ss((t-fr(q,6,.30))/(q[6][1]-fr(q,6,.30)+.4)); rise=ss((t-fr(q,7,.42))/(q[7][1]-fr(q,7,.42)-.2)); lvl=mix(0,-10.4,pump)
    def section():
        c.save(); c.rectangle(0,0,1212,H); c.clip(); dusk2(x,Y0+44); sea2(x,-20,Y0,1230,Y(-21.3)-Y0+4,t,amp=swell); rock2(x,-20,1230,Y(-21.3),Y(-30.5),H+10); c.restore(); x.rect(1210,0,W,H,'#142634'); c.save(); c.rectangle(0,0,1211,H); c.clip()
        x.poly([(X(-52),Y(-21.3)-2),(X(-48),Y(-30.5)),(X(48),Y(-30.5)),(X(52),Y(-21.3)-2)],'#1d5f7a'); top=mix(-30.5,4.6,wall)
        if pump>0: x.rect(X(-37.6),Y(4.6),75.2*s,Y(-10.4)-Y(4.6),'#22343f'); 
        if pump>0 and lvl>-10.3: sea2(x,X(-37.6),Y(lvl),75.2*s,(lvl+10.4)*s,t,amp=2)
        for d in(-1,1): u=-47.4 if d<0 else 37.6; x.conc(X(u),Y(top),9.8*s,(top+30.5)*s); [x.line(X(u),Y(z),X(u+9.8),Y(z),'ink',2.5,.5) for z in(-24,-17.5,-11,-4.5) if z<top]
        if fl>0:
            zf=mix(-30.5,-10.4,fl); x.conc(X(-37.6),Y(zf),75.2*s,(zf+30.5)*s)
            if fl<1:
                for i in range(4): u=-28+i*18.7; x.rect(X(u)-9,Y(11),18,(11-zf+2)*s,'#c9d3d6'); x.rect(X(u)-6,Y(11),12,(11-zf+2)*s,'cut'); x.poly([(X(u)-30,Y(14)),(X(u)+30,Y(14)),(X(u)+9,Y(11)),(X(u)-9,Y(11))],'#c9d3d6')
        if rise>0:
            zt=mix(-10.4,13.4,rise); x.conc(X(-25),Y(zt),50*s,(zt+10.4)*s); [x.rect(X(-24+i*4.8),Y(zt+2.2),3,2.2*s,'steel') for i in range(11)] if rise<.99 else 0
        if pump>.02:
            for i in range(6): 
                u=(-34+i*2.4) if i<3 else (28.5+(i-3)*2.6); human(x,X(u+.5*math.sin(t+i)),Y(-10.4),1.78*s*1.15,a=sg(t,b[7]-.2+i*.1))
            for d in(-1,1):
                if pump<1: P0=[(X(d*33),Y(-9.5)),(X(d*33),Y(8)),(X(d*52),Y(8)),(X(d*52),Y(3))]; x.poly(P0,None,stroke='#dfe7ea',w=13,close=False); x.poly(P0,None,stroke='#2f87a3',w=7,close=False); [x.circ(X(d*52)+(j%3-1)*7,Y(3)+((t*160+j*21)%70),6,'#9fd8ea',.8) for j in range(6)]; [x.circ(X(d*33),Y(-9.5)-((t*140+j*60)%(17*s)),4,'#dff4fb',.9) for j in range(4)]
        c.restore()
    if on or t<b[1]+.4:
        section()
        a=1-sg(t,b[1]-.2,.3)
        if t<b[1]+.3:
            x.dim(X(-47.4),Y(-30.5)+34,X(-37.6),Y(-30.5)+34,'',sg(t,fr(q,0,.42)),a=a); x.text('≈ 30 ft',X(-42.5),Y(-30.5)+92,46,'txt',a*sg(t,fr(q,0,.42)),'c','b',sh=1); x.dim(X(52.5),Y(-30.5),X(52.5),Y(4.6),'',wall,a=a); x.text(f'{115*wall:.0f} ft',1250,Y(-12),130,'txt',a*sg(t,b[0]+1.),'l','an',sh=1); x.text('tall, from the bottom of the hole',1254,Y(-12)+54,36,'mut',a*sg(t,fr(q,0,.75)),'l','sb'); x.text('to above the waves',1254,Y(-12)+98,36,'mut',a*sg(t,fr(q,0,.75)),'l','sb')
        a=win(t,b[3]-.1,b[4]+.3,.4)
        if a>0:
            w=t-b[3]; am=ss((t-fr(q,3,.45))/1.2); u=mix(0,9.3*math.sin(w*2.4),am); zz=1.6*math.sin(w*2.9)*am; an=.05*math.sin(w*2.1)*am; c.save(); c.translate(X(u),Y(-12+zz)-(1-eo((t-b[3]+.1)/1.))*220); c.rotate(an); hw=28.2*s; x.rect(-hw,-15*s,2*hw,19*s,'inner'); x.rect(-hw,-15*s,2*hw,19*s,None,stroke='steel',lw=11)
            for i in range(1,8): x.rect(-hw+i*hw/4-3,-15*s,6,19*s,'steel')
            for z in(-9,-2.5): x.rect(-hw,z*s,2*hw,6,'steel')
            c.restore()
            if am>.5 and abs(u)>7.8: d=1 if u>0 else -1; [x.line(X(d*37),Y(-4),X(d*37)-d*(40+16*j),Y(-4)-60+j*30,'#fff2b0',5) for j in range(5)]
            x.text('Steel box',1250,330,76,'steel',a*sg(t,fr(q,3,.12)),'l','an',sh=1); x.text('to dig from inside',1254,380,40,'txt',a*sg(t,fr(q,3,.28)),'l','sb'); x.text('The swell throws it',1250,540,56,'cut',a*sg(t,fr(q,3,.55)),'l','b'); x.text('against the walls',1250,604,56,'cut',a*sg(t,fr(q,3,.62)),'l','b')
        a=win(t,b[5]+.2,b[6]-.05,.4); zf=mix(-30.5,-10.4,fl); x.dim(X(-52.5),Y(-30.5),X(-52.5),Y(zf),'',cl(fl*4),a=a) if fl>.03 else 0; x.text(f'≈ {65*fl:.0f} ft',1250,430,140,'cut',a*sg(t,fr(q,5,.2)),'l','an',sh=1); x.text('of solid concrete,',1254,486,42,'txt',a*sg(t,fr(q,5,.4)),'l','sb'); x.text('poured underwater',1254,534,42,'txt',a*sg(t,fr(q,5,.4)),'l','sb')
        a=win(t,b[6]+.1,b[7]-.05,.4); x.text('November 1934',1250,300,48,'txt',a,'l','b'); x.text(f'{9.4*pump:.1f}',1250,480,170,'#9fd8ea',a*sg(t,fr(q,6,.3)),'l','an',sh=1); x.text('million gallons',1254,534,46,'txt',a*sg(t,fr(q,6,.4)),'l','sb'); x.text('pumped out',1254,584,46,'txt',a*sg(t,fr(q,6,.4)),'l','sb')
        a=sg(t,b[7],.4)
        if a>0:
            x.lab(X(33),Y(-10.4)-10,1250,Y(-10.4)+40,'Dry floor',a,size=52,col='good',sub='30+ ft below the waves'); k=sg(t,fr(q,7,.62)); x.line(X(25),Y(13.4),1236,Y(13.4),'txt',2.5,k,dash=[12,9]); x.text(f'+{44*rise:.0f} ft',1250,Y(13.4)+48,110,'txt',k,'l','an',sh=1); x.text('above the water',1254,Y(13.4)+96,40,'mut',k,'l','sb')
    # B: how concrete is poured underwater
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            x.rect(0,0,1200,190,'#2a4d58'); sea2(x,0,150,1200,760,t); x.rect(1200,0,W,H,'#142634'); g=mix(.10,.74,ss((t-fr(q,1,.12))/(q[1][1]-fr(q,1,.12)))); BX0,BX1,BY=330,870,860; ht=600*g; x.rect(0,BY,1200,H,ROCK2); x.line(0,BY,1200,BY,'#f3d9a8',4)
            pe=BY-max(30,ht-110); pts=[(BX0,BY)]+[(BX0+(BX1-BX0)*i/20,BY-ht-26*math.exp(-((i-10)/5)**2)) for i in range(21)]+[(BX1,BY)]; x.poly(pts,'cut'); x.hatch(pts,gap=15,a=.5); x.poly(pts,None,stroke='txt',w=3,sa=.5)
            for d in(-1,1): u=BX0-34 if d<0 else BX1; x.rect(u,230,34,BY-230,'#b98f5e'); [x.rect(u-(20 if d<0 else -34),270+i*110,20,12,'#8fa3ab') for i in range(6)]
            x.poly([(530,86),(670,86),(626,166),(574,166)],'#c9d3d6'); x.rect(574,160,52,pe-160,'#c9d3d6'); x.rect(583,96,34,pe-96,'cut')
            for i in range(9): yy=110+((t*150+i*70)%max(60,pe-110)); x.circ(600+7*math.sin(i*3),yy,7,'#ffb09a',.9)
            kk=sg(t,fr(q,1,.4))
            for d in(-1,1): ph=(t*.6)%1; c.new_sub_path(); c.move_to(600+d*20,pe+14); c.curve_to(600+d*120,pe+50,600+d*170,pe,600+d*190,pe-40); x.col('txt',.9*kk); c.set_line_width(8); c.stroke(); x.poly([(600+d*194,pe-62),(600+d*174,pe-34),(600+d*208,pe-34)],'txt',.9*kk)
            r=np.random.default_rng(4); [x.circ(BX0+20+r.random()*500,BY-ht-50-r.random()*200+8*math.sin(t+i),3,'#cfe8ff',.5) for i in range(20)]
            x.lab(620,300,1240,290,'Pipe full of concrete',sg(t,fr(q,1,.18)),size=48); x.lab(612,pe-6,1240,560,'The end stays buried',sg(t,fr(q,1,.52)),size=48,col='steel'); x.lab(820,BY-ht-60 if ht<560 else 260,1240,420,'Seawater stays on top',sg(t,fr(q,1,.74)),size=48,col='#9fd8ea')
        grp(x,a,f)
    # C: ring from above
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35 and t<b[3]+.35)
    def plan(k,box=None,gap=False,field=0.):
        x.rect(0,0,W,H,'#1c5a73'); r=np.random.default_rng(6); [x.line((r.random()*W+t*30)%W,v,(r.random()*W+t*30)%W*0+((r.random()*0)),v,'txt',0,.0) for v in ()]
        for i in range(70): U,V=(r.random()*W+t*26)%W,130+r.random()*900; x.line(U,V,U+18+30*r.random(),V,'txt',1.6,.14)
        S=10.4; px,py=740,535
        if field>0: x.rect(px-45.7*S,py-24.4*S,91.4*S,48.8*S,'#2f6b47',.92*field,stroke='txt',lw=3); [x.line(px-45.7*S+i*9.14*S,py-24.4*S,px-45.7*S+i*9.14*S,py+24.4*S,'txt',2.5,.7*field) for i in range(1,10)]
        ringplan(x,px,py,S,k,gap=gap); return S,px,py
    if a>0:
        def f():
            k=ss((t-b[2]-.1)/(fr(q,2,.45)-b[2])); fd=sg(t,fr(q,2,.72),.6); S,px,py=plan(k,field=fd); k=sg(t,fr(q,2,.45)); x.dim(px-47.4*S,py-25.9*S-28,px+47.4*S,py-25.9*S-28,'',k); x.text('311 ft',px,py+25.9*S+104,72,'txt',k,'c','an',sh=1) if False else x.text('311 ft',px,py-25.9*S-50,72,'txt',k,'c','an',sh=1); k=sg(t,fr(q,2,.72)); x.dim(px+47.4*S+44,py-25.9*S,px+47.4*S+44,py+25.9*S,'',k); x.text('170 ft',px+47.4*S+68,py+24,72,'txt',k,'l','an',sh=1); x.text('Football field, same scale',px,py+16,46,'txt',fd,'c','b',sh=1); x.text('Seen from above',130,190,34,'#cfe4ea',1,'l','sb',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            u=ss((t-b[4]-.1)/2.3); cl_=sg(t,fr(q,4,.55),.8); S,px,py=plan(1,gap=cl_<=0); bx0=px+u*1250; 
            if bx0<W+400: x.rect(bx0-28*S*.92,py-13.7*S,56*S*.92,27.4*S,'#4a4436',1,stroke='steel',lw=9); [x.line(bx0-28*S*.92+i*56*S*.115,py-13.7*S,bx0-28*S*.92+i*56*S*.115,py+13.7*S,'steel',4) for i in range(1,8)]; boat(x,bx0+430,py,1.7,a=1); x.line(bx0+28*S*.92,py,bx0+360,py,'txt',4)
            if cl_>0:
                n=22
                for i in(0,n-1): e=np.linspace(2*math.pi*i/n,2*math.pi*(i+1)/n,5); P1=[ringpt(v,47.4,25.9) for v in e]+[ringpt(v,37.6,17) for v in e[::-1]]; p=[(px+u1*S,py+v1*S) for u1,v1 in P1]; x.poly(p,'good',.8*cl_*(1-.0),stroke='ink',w=4)
            x.text('New plan: the wall is the foundation',px,py+14,46,'txt',sg(t,fr(q,4,.6)),'c','b',sh=1); x.text('Seen from above',130,190,34,'#cfe4ea',1,'l','sb',sh=1)
        grp(x,a,f)
    if t<b[2]-.1 and t>b[1]: pass
    gauge2(x,(-30.5,mix(-30.5,4.6,wall)+.1) if t<b[5] else (-30.5,mix(-30.5,-10.4,fl)) if t<b[7]-.2 else (-10.4,mix(-10.4,13.4,rise)+.1),txt='Wall' if t<b[5] else 'Floor' if t<b[7]-.2 else 'Pier')
