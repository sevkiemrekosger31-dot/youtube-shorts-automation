from eng2 import *
from eng2 import _line,_lm
# 1 ---------------------------------------------------------------
def acilis(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]; m0=b[0]+(q[0][1]-b[0])*.66
    K=Keys([(0,300,-36,12,1900,960,590),(b[0]+2.2,330,-27,8,1420,860,560),(m0-.3,320,-24,8,1380,860,560),(m0+1.9,-12,-14,8,390,960,500),(b[2]-.6,-20,-7,8,380,960,500),(b[2]+1.2,560,8,3,700,1040,560),(b[3]-.2,570,14,3,690,1040,560),(b[3]+1.6,316,-14,6,1420,1260,530),(b[4]-.1,316,30,6,1420,1260,530),(b[4]+1.6,316,22,4,1450,1290,530),(b[5]-.2,316,16,4,1450,1290,530),(b[5]+3.2,316,-10,5,1450,1310,530),(D,316,-18,5,1420,1310,530)])
    cam=K(t); f=1-sg(t,m0-.2,1.); f=max(f,sg(t,b[2]-.4,.6)*(1-sg(t,b[5]+1.2,1.2))) if t<b[5]+3 else 0
    world(x,cam,'dusk',front=f,water=win(t,b[1]+1.6,b[2]+.1,.6))
    low=130*sg(t,m0,1.5)*(1-sg(t,b[2]-.5,.5)); swp=mix(640,0,ss((t-b[5]-.5)/3.0)) if t>b[5]+.5 else None
    k3=b[4]+(q[4][1]-b[4])*.62; hi=sg(t,k3-.1,.6)*(1-sg(t,b[5]+.4,.3)); cut=(0,low) if low>1 else swp if swp is not None else (mix(632,470,hi),9999) if hi>0 else None
    bend=None
    if b[2]-.2<t<b[3]+.3: bd=math.sin((t-b[2])*2.6)*7*win(t,b[2]+.4,b[3]+.3,.5); bend=lambda z:(bd*(z/632)**1.8,0)
    tower(x,cam,cut=cut,bend=bend,hl=win(t,b[3]+.6,b[4]+.2,.6))
    if hi>0: damper(x,cam,.16*math.sin(t*2),hi)
    if swp is not None and swp>3: X,Y=cam.p1(0,0,swp); x.line(X-230,Y,X+230,Y,'cut',5); x.line(X-320,Y,X+320,Y,'cut',2,.5)
    k=eo((t-b[0]-.8)/1.8)*(1-sg(t,m0-.3,.4))
    if k>0: x.text(f'≈ {850000*k:,.0f}',1060,400,150,'txt',k,'l','an',sh=1); x.text('metric tons',1066,470,56,'steel',k,'l','b',sh=1)
    a=win(t,m0+1.4,b[2]-.3,.4)
    if a>0:
        p=cam.p1(-86,0,-13); x.lab(p[0],p[1],120,430,'River mud',sg(t,m0+1.5),a=a,size=50); p=cam.p1(84,0,-60); x.lab(p[0],p[1],1290,p[1]+60,'Still no solid rock',sg(t,b[1]+.7),a=a,size=46,col='cut'); p=cam.p1(-104,0,-34); x.lab(p[0],p[1],120,p[1]+64,'Wet, soft clay',sg(t,b[1]+2.3),a=a,size=46,col='#9fd0ff')
    streaks(x,t,win(t,b[2]-.1,b[3]+.6,.7),n=48,sp=1400)
    a=win(t,b[3]+1.,b[4]-.1,.4)
    if a>0:
        cx,cy,S=430,470,5.2; g=ss((t-b[3]-1.6)/(b[4]-b[3]-2.4)); xf=lambda p:np.stack([cx+p[:,0]*S,cy-p[:,1]*S],1); x.circ(cx,cy,300,'#0b1722',.72*a)
        x.poly(xf(outline(0)),None,stroke='mut',w=4,sa=.7*a); n=int(20*g)
        for i in range(n): x.poly(xf(outline(HT*g*i/max(1,n))),None,stroke='glass',w=2,sa=.22*a)
        x.poly(xf(outline(HT*g)),'glass',.22*a,stroke='glass',w=6,sa=a); a0=float(tw(0)); a1=float(tw(HT*g)); c=x.c; c.new_sub_path(); c.arc_negative(cx,cy,262,-a0,-a1); x.col('steel',a); c.set_line_width(8); c.stroke(); x.circ(cx+262*math.cos(a1),cy-262*math.sin(a1),13,'steel',a); x.text(f'{120*g:.0f}°',cx+10,cy+40,110,'txt',a,'c','an',sh=1); x.text('Seen from above',cx,cy+350,32,'txt',a,'c','sb',sh=1)
    a=win(t,b[4],b[5],.3); r=q[4][1]-b[4]
    if a>0:
        for i,(s,d) in enumerate((("What is it standing on?",.1),("Why is it twisted?",r*.33),("What's the weight for?",r*.62))): x.text(s,120,330+i*105,64,'txt',a*sg(t,b[4]+d,.35),'l','b',sh=1)
    k=eo((t-e-.25)/.7)
    if k>0: x.rect(96,300,14,330*k,'cut'); x.c.save(); x.c.rectangle(110,230,1080*k,480); x.c.clip(); x.text('SHANGHAI TOWER',140,452,158,'txt',1,'l','an',sh=.7); x.text('HOW WAS IT BUILT?',140,612,120,'cut',1,'l','an',sh=.7); x.c.restore()

# 2 ---------------------------------------------------------------
def sil_jm(x,X,Y,s,col,a=1.):
    w=27.; z=0.
    for i,h in enumerate([90,72,58,48,38,30,20,14,8]): x.poly([(X-w*s,Y-z*s),(X+w*s,Y-z*s),(X+(w+1.4)*s,Y-(z+h)*s),(X-(w+1.4)*s,Y-(z+h)*s)],col,.5*a,stroke=col,w=2,sa=a); z+=h; w-=1.2+i*.55
    x.line(X,Y-z*s,X,Y-421*s,col,3,a)
def sil_wf(x,X,Y,s,col,a=1.):
    c=x.c
    for g in([(-29,0),(29,0),(29,250),(26,492),(-26,492),(-29,250)],[(-14,424),(-19,472),(19,472),(14,424)]): c.move_to(X+g[0][0]*s,Y-g[0][1]*s); [c.line_to(X+u*s,Y-v*s) for u,v in g[1:]]; c.close_path()
    c.set_fill_rule(C.FILL_RULE_EVEN_ODD); x.col(col,.5*a); c.fill_preserve(); c.set_fill_rule(C.FILL_RULE_WINDING); x.col(col,a); c.set_line_width(2.5); c.stroke()
def frame3(x,cam,T,a=1.,n=17,col='cut',grow=1.,round_=False):
    """bare floors and columns; the columns follow the twist T"""
    zs=np.linspace(0,ROOF,n); N=9
    for j in range(n):
        if j/(n-1)>grow: break
        z=zs[j]; p=outline(z,48,T,'tri',.72,False) if not round_ else np.array([(ri(z)*math.cos(u),ri(z)*math.sin(u)) for u in np.linspace(0,2*np.pi,40,endpoint=False)]); Q=cam.pj(np.column_stack([p,np.full(len(p),z)])); x.poly(Q,'#22394a',.55*a,stroke=col,w=2.5,sa=a)
        if j<n-1 and (j+1)/(n-1)<=grow:
            for i in range(N):
                u=2*math.pi*i/N; z2=zs[j+1]; g=lambda zz:(lambda th,r:cam.p1(r*math.cos(th),r*math.sin(th),zz))(u+float(tw(zz,T)) if not round_ else u,float(R(u+float(tw(zz,T)),zz,T))*.93 if not round_ else ri(zz)*.93); x.line(*g(z),*g(z2),'steel',3.4,a)
def fikir(x,t,q,D):
    b=[c[0] for c in q]
    def f0():
        paint(x,sky('flat')); grid(x); s=.98; Y=812; x.line(700,Y,1690,Y,'mut',2,.8); k1,k2=eo((t-.4)/1.2),eo((t-.8)/1.2); X3=1430
        x.c.save(); x.c.rectangle(0,Y-430*s*k1,1000,430*s*k1+2); x.c.clip(); sil_jm(x,850,Y,s,'#7d97a3'); x.c.restore(); x.c.save(); x.c.rectangle(900,Y-500*s*k2,400,500*s*k2+2); x.c.clip(); sil_wf(x,1110,Y,s,'#7d97a3'); x.c.restore()
        x.text('Jin Mao Tower',850,Y+42,28,'mut',k1,'c','sb'); x.text('World Financial Center',1110,Y+42,28,'mut',k2,'c','sb'); L=q[0][1]-b[0]; g=ss((t-b[0]-L*.62)/2.2); cam=Cam((0,0,316),-20+t*2,0,3000,3000*s,X3,Y-316*s)
        if g<1: x.poly([(X3-44,Y),(X3-20,Y-600*s),(X3+20,Y-632*s),(X3+44,Y)],None,stroke='glass',w=3,sa=.8*sg(t,b[0]+L*.5)*(1-g)); x.text('?',X3,Y-230,120,'glass',sg(t,b[0]+L*.5)*(1-g),'c','an')
        if g>0: tower(x,cam,top=HT*g,style='blue'); x.text('Shanghai Tower',X3,Y+42,28,'txt',sg(g,.5,.5),'c','sb')
        for i,(h,s1,s2,d) in enumerate((('ARCHITECT','Jun Xia','Gensler, USA',b[1]+.7),('STRUCTURE','Thornton Tomasetti','New York',b[2]+.6))):
            a0=sg(t,d,.45); yy=330+i*190; x.rect(120,yy-34,8,124*a0,'cut',a0); x.text(h,150,yy-8,27,'mut',a0,'l','sb'); x.text(s1,150,yy+46,52,'txt',a0,'l','b'); x.text(s2,150,yy+86,30,'mut',a0,'l','m')
    part(x,t,0,b[3],f0)
    def f1():
        flat(x); cam=Cam((0,0,300),(t-b[3])*16,12,2500,2700,1360,500); T=120*ss((t-b[3]-.4)/2.); tower(x,cam,T=T,style='blue',k=.72); k=sg(t,b[3]+1.2,.5); x.rect(110,300,10,260*k,'cut',k); x.text('“What, another',150,380,86,'txt',k,'l','b'); x.text('twisting tower?”',150,480,86,'txt',sg(t,b[3]+1.6,.5),'l','b'); x.text('Dennis Poon, structural engineer',152,548,36,'steel',sg(t,b[3]+2.4,.5),'l','sb')
    part(x,t,b[3],b[4],f1)
    def f2():
        flat(x); L=q[4][1]-b[4]; T=120*ss((t-b[4]-1.)/2.2); cam=Cam((0,0,290),-20+(t-b[4])*3,14,2500,2820,540,520); frame3(x,cam,T,grow=ss((t-b[4])/1.)); p=cam.p1(30,-26,330); x.lab(p[0],p[1],900,330,'Every column leans',sg(t,b[4]+L*.42),size=50,col='steel')
        k=sg(t,b[4]+L*.68,.5); x.text('No two floors match',900,440,50,'cut',k,'l','b')
        for i in range(4):
            kk=sg(t,b[4]+L*.68+i*.18,.4); z=40+i*170; S=3.0; X=985+i*195; Y=620; o=outline(z,60,T,'tri',.72,False); x.poly(np.stack([X+o[:,0]*S*.62,Y-o[:,1]*S*.62],1),'#22394a',kk,stroke='cut',w=4,sa=kk)
        x.text('If the whole frame twists',900,214,38,'mut',sg(t,b[4]+.8),'l','sb')
    part(x,t,b[4],b[5],f2)
    def f3():
        flat(x); L=q[5][1]-b[5]; T=120*ss((t-b[5]-L*.24)/2.4); cam=Cam((0,0,300),-14,8,2500,2760,540,512); th=np.linspace(0,2*np.pi,61); inner(x,cam,style='conc'); g=sg(t,b[5]+.5,.8)
        zs=np.linspace(0,ROOF,60); tower(x,cam,T=T,top=ROOF,style='blue',skin=.2*g,crown=False,lines=False)
        for i in range(24):
            Q,vis=_line(cam,2*math.pi*i/24,zs,T,.72,'tri',lambda z:(0,0))
            for j in range(59):
                if vis[j] and vis[j+1]: x.line(*Q[j],*Q[j+1],'glass',2 if i%8 else 6,g*(.45 if i%8 else .95))
        for z in ZB[1:9]:
            r=R(th,z,T); Q=cam.pj(np.column_stack([r*np.cos(th),r*np.sin(th),np.full(61,z)])); x.poly(Q,None,stroke='glass',w=3,sa=g*.6)
        x.text('The glass twists',960,360,62,'glass',sg(t,b[5]+L*.26),'l','b'); x.text('The building inside doesn’t',960,450,50,'cut',sg(t,b[5]+L*.6),'l','b')
        k=sg(t,b[6]-.1,.4); x.text('WHY TWIST IT?',960,690,128,'txt',k,'l','an',sh=1)
    part(x,t,b[5],D,f3)
    if t>b[3]: gauge(x,(0,HT),txt='Whole')

# 3 ---------------------------------------------------------------
FR=30
def tugs(x,cam,vals,a=1.,X0=34,L=120,col='cut',w=11):
    for z,v in vals:
        r=float(scale(z))*1.05; s=1 if v>0 else -1; p=cam.p1(s*r,0,z); l=L*abs(v)
        if l>8: x.arrow(p[0]+s*12,p[1],p[0]+s*(12+l),p[1],col,w,a)
def boxtower(x,cam,a=1.,bend=None): tower(x,cam,kind='sq',T=0,k=.72,crown=False,style='blue',a=a,bend=bend,notch=False,nth=72)
def person(x,X,Y,h,ph,col='txt',a=1.):
    """pushing figure leaning to the right"""
    u=h/7.6; l=.35+.12*ph; hx0,hy=X+u*3.1*l*2,Y-u*6.2; x.circ(hx0+u*.4,hy-u*.6,u*.66,col,a); x.line(X+u*1.3*l*2,Y-u*3.2,hx0,hy+u*.6,col,u*1.45,a); x.line(X+u*1.3*l*2,Y-u*3.2,X-u*.9,Y,col,u*.75,a); x.line(X+u*1.3*l*2,Y-u*3.2,X+u*1.6,Y-u*1.4,col,u*.75,a); x.line(X+u*1.6,Y-u*1.4,X+u*.8,Y,col,u*.7,a); x.line(hx0-u*.1,hy+u*1.1,hx0+u*(1.9+.9*ph),hy+u*1.5,col,u*.55,a)
def car(x,X,Y,s,col='steel',a=1.):
    x.poly([(X,Y-16*s),(X+4*s,Y-38*s),(X+34*s,Y-42*s),(X+54*s,Y-64*s),(X+104*s,Y-64*s),(X+128*s,Y-42*s),(X+158*s,Y-36*s),(X+162*s,Y-16*s)],col,a); x.poly([(X+42*s,Y-43*s),(X+58*s,Y-59*s),(X+78*s,Y-59*s),(X+78*s,Y-43*s)],'ink',.75*a); x.poly([(X+84*s,Y-43*s),(X+84*s,Y-59*s),(X+102*s,Y-59*s),(X+120*s,Y-43*s)],'ink',.75*a)
    for w in(34,128): x.circ(X+w*s,Y-15*s,15*s,'ink',a,stroke='mut',w=4)
def ruzgar(x,t,q,D):
    b=[c[0] for c in q]
    def f0():
        cam=Keys([(0,470,-34,3,900,960,560),(b[1]+.3,540,-12,4,720,960,560)])(t); world(x,cam); k=math.sin(t*1.7)*5; tower(x,cam,bend=lambda z:(k*(z/632)**2,0)); streaks(x,t,1,n=60,sp=1400)
    part(x,t,0,b[1],f0)
    X,Y,w,h=72,132,1618,728; S=w/480; u=t-b[1]
    def f1():
        x.rect(0,0,W,H,'#0f1f2b'); fr=max(0,u)*FR; simpaint(x,'sq',fr,X,Y,w,h); cx,cy=X+110*S,Y+h/2; L=lift('sq',fr); g=sg(t,b[2]-.1,.5); dy=-L*9*g; x.conc(cx-12*S,cy-12*S+dy,24*S,24*S)
        for i in range(5): x.arrow(X+22+14*math.sin(t*4+i),Y+110+i*(h-220)/4,X+130+14*math.sin(t*4+i),Y+110+i*(h-220)/4,'txt',7)
        x.text('A square tower, seen from above',X+24,Y+h-28,36,'txt',1-g,'l','sb',sh=1)
        k=win(t,b[1]+.9,b[2]+.1,.4); LL=q[1][1]-b[1]
        x.text('Left',cx+230,Y+90,64,'#8fe3ee',k*sg(t,b[1]+LL*.46,.3),'l','b',sh=1); x.text('Right',cx+430,Y+h-60,64,'steel',k*sg(t,b[1]+LL*.66,.3),'l','b',sh=1); x.text('Left',cx+760,Y+90,64,'#8fe3ee',k*sg(t,b[1]+LL*.82,.3),'l','b',sh=1)
        if g>0:
            s=1 if L<0 else -1; l=60+150*abs(L); x.arrow(cx,cy+s*13*S,cx,cy+s*(13*S+l),'cut',20,g*cl(abs(L)*3)); x.text('Sideways tug',cx-54,cy+s*(13*S+130)+(16 if s>0 else 0),50,'cut',g*cl(abs(L)*2),'r','b',sh=1)
    part(x,t,b[1],b[3],f1)
    def f2():
        flat(x); v=math.sin((t-b[3])*2.7); g=ss((t-b[3]-.5)/3.); bd=v*30*g; cam=Cam((0,0,316),-26,6,3000,2960,640,508); bend=lambda z:(bd*(z/632)**1.8,0); boxtower(x,cam,bend=bend); k=sg(t,b[3]+.9)
        for z in range(60,630,63): r=float(scale(z))*1.12; s=1 if v>0 else -1; p=cam.p1(s*r+bend(z)[0],0,z); x.arrow(p[0]+s*12,p[1],p[0]+s*(20+130*abs(v)),p[1],'cut',11,k*cl(abs(v)*4))
        x.text('Every floor,',1060,400,62,'txt',sg(t,b[3]+2.4),'l','b'); x.text('at the same moment',1060,478,62,'cut',sg(t,b[3]+2.8),'l','b'); x.text('The sway builds up',1062,550,42,'mut',sg(t,b[3]+3.9),'l','sb')
        x.line(470,836,810,836,'mut',4)
    part(x,t,b[3],b[4],f2)
    def f3():
        u=t-b[4]; cam=Cam((0,0,316),-10,4,1560,1700,470,505); world(x,cam,'dusk',land=0); T=120*ss((u-.2)/1.8); tower(x,cam,T=T if T<119.9 else TW); 
        k=sg(t,b[4]+.8,.5)
        for i,(n,z,s) in enumerate((('p3',500,'High up'),('p2',300,'Middle'),('p1',110,'Low down'))):
            X,Y,w,h=960,134+i*244,640,222; fr=max(0,u)*FR; simpaint(x,n,fr,X,Y,w,h,k); S=w/320; o=outline(z,60)*np.load(f'{BUILD}/sim/{n}.npy')[3]*S; x.poly([(X+80*S+px,Y+h/2-py) for px,py in o],'cut',k,stroke='txt',w=2); x.text(s,X+w-16,Y+40,32,'txt',k,'r','sb',sh=1); r=cam.p1(float(scale(z)),0,z); x.line(r[0]+8,r[1],X,Y+h/2,'txt',2.5,.6*k)
            v=lift(n,fr); s0=1 if v>0 else -1; p=cam.p1(s0*float(scale(z))*1.1,0,z); x.arrow(p[0]+s0*10,p[1],p[0]+s0*(20+110*abs(v)),p[1],'cut',12,k*cl(abs(v)*4))
        for i,z in enumerate((560,400,205,40)):
            v=math.sin(u*2.4+i*1.9+.6); s0=1 if v>0 else -1; p=cam.p1(s0*float(scale(z))*1.1,0,z); x.arrow(p[0]+s0*10,p[1],p[0]+s0*(20+100*abs(v)),p[1],'cut',12,k*cl(abs(v)*4))
        x.text('Out of step',96,176,54,'good',sg(t,b[4]+(q[4][1]-b[4])*.62),'l','b',sh=1)
    part(x,t,b[4],b[5],f3)
    def f4():
        flat(x); L=q[5][1]-b[5]; t2=b[5]+L*.55
        for i,(Y,s,col,st) in enumerate(((440,'Together','cut',b[5]+L*.2),(790,'At random','good',t2))):
            k=1. if i==0 else sg(t,t2-.2,.4); u=t-b[5]; x.line(120,Y,1600,Y,'mut',4,k)
            mv=0 if t<st else (min(500,95*(t-st)+16*math.sin((t-st)*3.4)) if i==0 else 9*math.sin((t-st)*7)); hid=1. if i or t<t2 else 1.; mv=min(mv,430)
            for j in range(5): ph=(.5+.5*math.sin(u*3.4)) if i==0 else (.5+.5*math.sin(u*(2.1+j*.7)+j*2.3)); person(x,230+j*118+mv,Y,150,ph,'txt',k)
            car(x,890+mv,Y,1.9,'steel',k); x.text(s,140,Y-220,58,col,sg(t,st,.4),'l','b')
            if i==0 and t>st: x.arrow(1240+mv,Y-150,1320+mv,Y-150,'cut',14,sg(t,st+.4))
    part(x,t,b[5],D,f4)
    gauge(x,540 if t<b[1] else (0,HT),txt=None if t<b[1] else 'Whole')

# 4 ---------------------------------------------------------------
ANG=(90,120,150,180,210)
def burulma(x,t,q,D):
    b=[c[0] for c in q]
    def f0():
        x.rect(0,0,W,H,'#1a1f22'); X0,X1,Y0,Y1=150,1650,210,760; x.rect(X0,Y0,X1-X0,Y1-Y0,'#26333a'); g=C.LinearGradient(X0,0,X1,0); g.add_color_stop_rgba(0,*hx('#4a6470'),.6); g.add_color_stop_rgba(1,*hx('#26333a'),0); x.c.set_source(g); x.c.rectangle(X0,Y0,X1-X0,Y1-Y0); x.c.fill()
        for yy in(Y0-30,Y1): x.rect(X0,yy,X1-X0,30,'#8fa3ab'); x.hatch([(X0,yy),(X1,yy),(X1,yy+30),(X0,yy+30)],'#4d6069',a=.8)
        cx,cy=250,(Y0+Y1)/2; 
        for i in range(6):
            an=t*7+i*math.pi/3; r=250; x.poly([(cx-14,cy),(cx-26+10*math.cos(an),cy+r*math.sin(an)),(cx+26+10*math.cos(an),cy+r*math.sin(an)),(cx+14,cy)],mixc(hx('#6f8690'),hx('#c9d3d6'),.5+.5*math.cos(an)))
        x.circ(cx,cy,34,'#c9d3d6'); streaks(x,t,1,y0=Y0+30,y1=Y1-40,n=42,sp=1500,seed=5); x.rect(0,0,X0,H,'#1a1f22'); x.rect(X1,0,W-X1,H,'#1a1f22')
        sc=300; M=(980,Y1); x.rect(M[0]-120,Y1-16,240,16,'steel'); x.rect(M[0]-36,Y1+30,72,44,'#5f7680'); cam=Cam((0,0,0),(t-b[0])*32,4,3000,3000*sc/500*1.0,M[0],Y1-18); tower(x,cam); human(x,1370,Y1,1.78*sc*.94,helmet=False,col='mut')
        x.lab(M[0]-70,Y1-8,560,Y1+82,'Turntable',sg(t,b[0]+2.4),size=38,col='steel'); x.lab(M[0]-34,Y1-240,520,320,'Scale model, 1:500',sg(t,b[0]+1.6),size=44)
    part(x,t,0,b[1],f0)
    def f1():
        flat(x); L=q[1][1]-b[1]; hs=sg(t,b[2]-.1,.5); g3=ss((t-b[3]+.1)/1.); s=.80; Y=790
        for i,A in enumerate(ANG):
            st=b[1]+L*(-.02,.38,.52,.66,.82)[i]; k=eo((t-st)/.9)
            if k<=0: continue
            X=250+i*320; dimv=1.; 
            if hs>0: dimv=1-.72*hs*(A not in(180,) )
            if g3>0: dimv=mix(dimv,1. if A==120 else .16,g3)
            cam=Cam((0,0,0),-18+(t-b[1])*3,5,3000,3000*s,X,Y); grp(x,dimv,lambda: tower(x,cam,T=A*k,top=HT*min(1,k*1.2),style='glass' if (A==120 and g3>.5) else 'blue')); x.text(f'{A}°',X,Y+62,60,'steel' if (A==120 and g3>.5) else 'txt',dimv*k,'c','an')
        x.line(110,Y+8,1660,Y+8,'mut',3,.7); L2=q[2][1]-b[2]; a=win(t,b[2]+.2,b[3]-.1,.4)
        if a>0: X=250+3*320; x.text('9% less wind load',X-70,190,44,'good',a*sg(t,b[2]+L2*.3),'r','b'); cross(x,X,Y-260,120,sg(t,b[2]+L2*.72,.7),a); x.text('Ruled out for its looks',X-70,250,44,'cut',a*sg(t,b[2]+L2*.74),'r','b')
        a=sg(t,b[3]+.7,.5); tick(x,250+320+130,250,50,sg(t,b[3]+.9,.6),a)
        n=(t-b[3]-1.8)/2.*120; 
        if t>b[3]+1.6: x.text('≈ 1° per floor',1010,250,76,'steel',sg(t,b[3]+1.8),'l','an',sh=1)
    part(x,t,b[1],b[4],f1)
    def f2():
        flat(x); s=1.02; Y=806; cam=Cam((0,0,0),-14,3,3000,3000*s,420,Y); tower(x,cam); k=sg(t,b[4]+.5,.8); e0,e1=300,300; r=float(scale(4))*1.12*s; x.dim(420-r,Y+30,420+r,Y+30,'',k); k2=sg(t,b[4]+1.6,.8); z=ROOF; r2=float(scale(z))*1.1*s; yy=Y-HT*s-14; x.dim(420-r2,yy,420+r2,yy,'',k2,col='steel')
        cx,cy,S=1130,480,6.6; g=ss((t-b[4]-.8)/2.6); xf=lambda p:np.stack([cx+p[:,0]*S,cy-p[:,1]*S],1); x.poly(xf(outline(0)),'#1d4350',.7,stroke='mut',w=4)
        for i in range(int(24*g)): x.poly(xf(outline(ROOF*g*i/24)),None,stroke='glass',w=2,sa=.3)
        x.poly(xf(outline(ROOF*g)),'glass',.3,stroke='steel',w=7,sa=1); x.text('Base',cx,cy+S*46+52,40,'txt',k,'c','b'); x.text('Top',cx,cy+14,44,'steel',sg(t,b[4]+3.),'c','b',sh=1); x.text('Seen from above',cx+230,820 if False else 200,32,'mut',1,'l','sb'); x.text('½',1530,520,190,'steel',sg(t,b[4]+(q[4][1]-b[4])*.66),'c','an',sh=1); x.text('the width',1530,580,38,'txt',sg(t,b[4]+(q[4][1]-b[4])*.7),'c','sb')
    part(x,t,b[4],b[5],f2)
    def f3():
        flat(x); L=q[5][1]-b[5]; Y=800; s=.86; k0=eo((t-b[5]-.2)/1.); kb=sg(t,b[5]+L*.62,.6)
        for X,kd in((300,'sq'),(620,'tri')):
            cam=Cam((0,0,0),-24,4,3000,3000*s,X,Y); al=1. if kd=='tri' else kb
            if al>0: grp(x,al,lambda: boxtower(x,cam) if kd=='sq' else tower(x,cam))
            for i in range(4): p=cam.p1(-float(scale(120+i*130))*1.1,0,120+i*130); ln=(100 if kd=='sq' else 76); x.arrow(p[0]-ln-14+8*math.sin(t*4+i),p[1],p[0]-12+8*math.sin(t*4+i),p[1],'cut' if kd=='sq' else 'good',11,al)
        x.line(150,Y+6,770,Y+6,'mut',3); x.text('Boxy',300,Y+54,34,'mut',kb,'c','sb'); x.text('Twisted',620,Y+54,34,'txt',1,'c','sb')
        X0=930; x.text('Wind load',X0,300,40,'mut',1,'l','sb'); wd=690
        for Y1,n,v,col,st in((350,'Boxy tower',1.,'cut',b[5]+.4),(520,'Shanghai Tower',mix(1.,.76,ss((t-b[5]-L*.3)/1.2)),'good',b[5]+.7)):
            k=eo((t-st)/.8); x.rect(X0,Y1,wd,92,'#22394a',r=8); x.rect(X0,Y1,wd*v*k,92,col,r=8); x.text(n,X0+22,Y1+60,38,'ink',k,'l','b')
        x.text('−24%',X0,816,170,'good',sg(t,b[5]+L*.42),'l','an',sh=1); XX=X0+x.tw('−24%',170,'an')+34; x.text('at most,',XX,762,32,'mut',sg(t,b[5]+L*.5),'l','sb'); x.text('in wind tunnel tests',XX,804,32,'mut',sg(t,b[5]+L*.5),'l','sb')
    part(x,t,b[5],b[6],f3)
    def f4():
        flat(x); L=q[6][1]-b[6]; k=eo((t-b[6]-L*.4)/1.6); n=10; rem=ss((t-b[6]-.8)/2.)
        for r in range(5):
            for j in range(8-r):
                X=170+j*88+r*44; Y=780-r*76; out=(r*8+j)%4==3; dy=-260*rem if out else 0; a=1-rem if out else 1; ibeam(x,X,Y+dy,78,62,a)
        x.line(120,850,920,850,'mut',4); x.text('Steel they didn’t need',150,300,44,'mut',sg(t,b[6]+.9),'l','sb'); x.text(f'≈ ${58*k:.0f} million',1010,520,140,'steel',sg(t,b[6]+L*.36),'l','an',sh=1) if False else None
        x.text(f'${58*k:.0f} million',1010,520,130,'steel',sg(t,b[6]+L*.36),'l','an',sh=1); x.text('saved, about',1014,390,44,'txt',sg(t,b[6]+L*.36),'l','sb')
    part(x,t,b[6],D,f4)
    if t>b[4]: gauge(x,(0,HT),txt='Whole')
def ibeam(x,X,Y,w,h,a=1.):
    f=h*.18; x.rect(X,Y,w,f,'steel',a); x.rect(X,Y+h-f,w,f,'steel',a); x.rect(X+w*.42,Y+f,w*.16,h-2*f,'steel',a); x.rect(X,Y,w,h,None,stroke='ink',lw=1,sa=.2*a)

# 5 ---------------------------------------------------------------
def cift(x,t,q,D):
    b=[c[0] for c in q]; L2=q[2][1]-b[2]; L3=q[3][1]-b[3]
    zc=mix(640,140,ss((t-b[0]-.2)/2.2)); sway=lambda u:140+190*(1-math.cos(u*.95)); 
    if t>b[2]: zc=sway(t-b[2]-.0)
    if t>b[4]: zf=sway(b[4]-b[2]); zc=mix(zf,120,ss((t-b[4])/1.4))
    def f0():
        kk=ss((t-b[0]-.6)/1.6); cam=Keys([(0,300,-30,14,1500,960,540),(b[0]+.4,300,-24,14,1440,900,540),(b[0]+2.4,316,-18,20,1480,420,520),(D,316,-10,20,1480,420,520)])(t); world(x,cam,land=1-kk); x.rect(0,0,W,H,'#142634',.9*kk)
        tower(x,cam,top=min(zc,HT),crown=zc>ROOF); pl=[(-105,-105,zc),(105,-105,zc),(105,105,zc),(-105,105,zc)]
        if zc<ROOF:
            x.poly(cam.pj(np.array(pl)),'cut',.20,stroke='cut',w=4,sa=.9); o=outline(zc,60); x.poly(cam.pj(np.column_stack([o,np.full(len(o),zc)])),'cut',.35,stroke='cut',w=4,sa=1); tower(x,cam,z0=zc,a=.22,lines=False,notch=False,crown=False)
        if kk>0:
            cx,cy,S=1240,520,6.3; co=sg(t,b[1]+.7,.6); fl=sg(t,b[2]+.4,.6); ou=sg(t,b[0]+1.,.5)*(.35 if t<b[3] else mix(.35,1,sg(t,b[3]+.3,.5))); ga=sg(t,b[4]+1.6,1.4)
            planform(x,cx,cy,S,zc,outer=ou,floor=fl,core=co,cols=fl*.9,gard=ga,lifts=sg(t,b[1]+(q[1][1]-b[1])*.7,.5),a=kk)
            for s,c0,t0,t1 in (('Concrete core','cut',b[1]+.8,b[2]),('Round floors: they never twist','txt',b[2]+.6,b[3]),('Outer glass: it turns','glass',b[3]+.6,b[4]),('Three pockets, filled with gardens','good',b[4]+1.6,b[5]+.5)): x.text(s,cx,196,46,c0,win(t,t0,t1,.35),'c','b',sh=1)
            if b[3]<t<b[4]:
                a0=float(tw(zc)); a=win(t,b[3]+.8,b[4],.4); r=float(R(a0,zc)); x.circ(cx+(r+3.5)*S*math.cos(a0),cy-(r+3.5)*S*math.sin(a0),11,'steel',a)
    part(x,t,0,b[5],f0)
    def f1():
        flat(x); L=q[5][1]-b[5]; Y0=836; s=9.4; nf=12; h=nf*4.5*s; X0,X1=110,520; gx=X1+118; top=Y0-h-26; x.rect(X0,top,X1-X0,h+26,'inner'); x.rect(X1,top,gx-X1,h+26,'#1d4350'); 
        for i in range(nf+1): x.rect(X0,Y0-i*4.5*s-5,X1-X0,6,'cut'); 
        for X in(X0+150,X1-46): x.conc(X,top,16 if X<300 else 26,h+26,gap=9)
        x.line(X1,top,X1,Y0,'#9fc4cc',4); x.line(gx,top,gx,Y0,'glass',9); x.rect(X0,Y0,gx-X0,26,'#6a4a2c'); x.rect(X0,top-24,gx-X0,26,'#6a4a2c')
        for i in range(1,nf): x.line(X1,Y0-i*4.5*s,gx,Y0-i*4.5*s,'glass',2,.35)
        kk=eo((t-b[5]-.3)/1.); [tree(x,X1+22+i*24,Y0,(70,96,58,84)[i],kk) for i in range(4)]; human(x,X1+44,Y0,1.78*s*1.15,helmet=False); [human(x,X0+60+j*140,Y0-(j*2+1)*4.5*s-5,1.7*s,helmet=False,col='mut') for j in range(3)]
        k=sg(t,b[5]+L*.55,.8); x.dim(gx+40,Y0,gx+40,top,'10 to 14 stories',k,size=46,off=24)
        cam=Cam((0,0,316),-12+(t-b[5])*2.4,5,3000,3000*1.06,1470,505); tower(x,cam,cut=0,crown=True)
        for i in range(7):
            z=ZB[i+1] if i<7 else 0; k2=sg(t,b[5]+.5+i*.16,.4)
            for sd in(-1,1):
                r=ri(z+2); e=edge(z+2)[1 if sd>0 else 0]; u=(r*sd+e)/2; p=cam.p1(u,0,z+5); w=max(5,abs(abs(e)-r)*1.06*.5); x.circ(*p,min(9,w),'good',k2)
        n=int(round(21*eo((t-b[5]-.2)/1.6))); x.text(str(n),1040,440,200,'good',sg(t,b[5]+.2),'l','an',sh=1); x.text('sky gardens',1044,500,44,'txt',sg(t,b[5]+.6),'l','b',sh=1)
    part(x,t,b[5],b[6],f1)
    def f2():
        g=C.LinearGradient(500,0,1500,0); g.add_color_stop_rgb(0,*hx('#1d4350')); g.add_color_stop_rgb(1,*hx('#a8794e')); x.c.set_source(g); x.c.paint(); S=88; Y=770; Xi=430; Xo=Xi+int(12*S); L=q[6][1]-b[6]
        x.rect(0,0,Xi,H,'inner'); 
        for yy in(Y-4.5*S,Y): x.conc(0,yy,Xi-30,34)
        x.rect(Xi-12,120,14,H,'#9fc4cc',.9); x.rect(Xo,120,18,H,'glass',.95); x.rect(Xo-26,120,8,H,'#c9d3d6'); 
        for yy in(Y-4.5*S+10,Y+10): x.line(Xi,yy,Xo-20,yy,'#c9d3d6',9,.9); x.circ(Xo-24,yy,15,'#c9d3d6')
        human(x,250,Y,1.78*S,helmet=False); x.dim(Xi+6,Y-60,Xo-30,Y-60,'≈ 40 ft of air',sg(t,b[6]+.6,.9),size=64,off=24)
        for i in range(6):
            yy=184+i*78; k=sg(t,b[6]+L*.52+i*.08,.8); x.line(1690,yy-60,mix(1690,Xo+20,k),mix(yy-60,yy,k),'#fff1c4',8,.9)
            if k>=1:
                for j in range(6): u=((t*.35+j/6+i*.13)%1); X=Xo-30-u*(Xo-Xi-60); al=(1-u)**1.4; x.arrow(X,yy,X-46,yy,mixc(P['cut'],hx('#7fd3de'),u),7,al)
        x.text('Outer glass',Xo-40,860 if False else 172,38,'glass',sg(t,b[6]+1.4),'r','b',sh=1); x.text('Inner glass',Xi+26,172,38,'#cfe3e7',sg(t,b[6]+1.4),'l','b',sh=1); x.text('Heat fades out in the gap',Xi+150,840,40,'txt',sg(t,b[6]+L*.8),'l','b',sh=1)
    part(x,t,b[6],D,f2)
    gauge(x,min(zc,HT) if t<b[5] else (43,536) if t<b[6] else 75,txt='Gardens' if b[5]<t<b[6] else None)

# 6 ---------------------------------------------------------------
def soil(x,X,w,y,dmax,a=1.,seed=3,dots=150):
    for z0,z1,n,col in LAY:
        if z0>=dmax: break
        x.rect(X,y(z0),w,(y(z1) if z1<dmax else max(H,y(dmax)))-y(z0)+1,col,a)
    r=np.random.default_rng(seed)
    for i in range(dots):
        u,v=X+r.random()*w,y(r.random()*dmax*.98); x.line(u,v,u+16+50*r.random(),v,'ink',1.6,.18*a) if i%2 else x.circ(u,v,1.2+1.8*r.random(),'#9fc4d6',.35*a)
def digger(x,X,Y,s,t=0.,a=1.,flip=1):
    f=lambda u,v:(X+flip*u*s,Y-v*s); x.poly([f(-14,0),f(14,0),f(17,5),f(14,9),f(-14,9),f(-17,5)],'ink',a,stroke='mut',w=1.5); x.poly([f(-12,10),f(9,10),f(9,20),f(4,30),f(-5,30),f(-12,22)],'steel',a); x.poly([f(0,19),f(7,19),f(3,28),f(0,28)],'ink',.6*a); u=.5+.5*math.sin(t*1.8); A=f(8,16); B=f(26,34-u*6); D_=f(38,12-u*10); x.line(*A,*B,'steel',4*s,a); x.line(*B,*D_,'steel',3*s,a); x.poly([D_,f(32,4-u*10),f(38,2-u*10),f(43,8-u*10)],'steel',a)
def cukur(x,t,q,D):
    b=[c[0] for c in q]
    def f0():
        cam=Keys([(0,260,-30,12,1300,960,540),(b[0]+2.2,-10,-10,10,430,960,470),(b[1]+.5,-16,-6,9,400,960,470)])(t); f=1-sg(t,b[0]+.4,1.2); world(x,cam,front=f,piles=0,pit=False); a=sg(t,b[0]+1.1,.5); 
        k=.5+.5*math.sin(t*4); p=cam.p1(0,0,-8); x.arrow(p[0],p[1],p[0],p[1]+230+20*k,'cut',26,a); L,Rr=cam.p1(-60,0,0),cam.p1(60,0,0); x.line(*L,*Rr,'cut',8,a); x.text('Down first',p[0]+60,p[1]+150,64,'txt',a,'l','b',sh=1)
    part(x,t,0,b[1],f0)
    def f1():
        s=16.; Y0=250; y=lambda d:Y0+d*s; paint(x,sky('dusk',Y0+10)); soil(x,0,W,y,42,dots=240); L=q[1][1]-b[1]; T0=b[1]+L*.42; dig=ss((t-T0)/1.6); oz=ss((t-T0-1.7)/2.2); d=17*dig*s; cx=900; hw=250; n=20
        def side(sg0):
            pts=[]
            for i in range(n+1):
                f=i/n; w=hw*(1-.12*f)-(330*oz*f**1.3*math.exp(-((f-.75)/.5)**2)) ; w+=7*math.sin(f*17+t*1.3)*oz; pts.append((cx+sg0*max(w,3+20*(1-f)),Y0+d*(f*(1-.42*oz))))
            return pts
        A,B=side(-1),side(1); x.poly(A+B[::-1],'#31505e'); x.poly(A,None,stroke='#f3d9a8',w=4,close=False); x.poly(B,None,stroke='#f3d9a8',w=4,close=False); x.line(0,Y0,cx-hw,Y0,'#f3d9a8',4); x.line(cx+hw,Y0,W,Y0,'#f3d9a8',4)
        r=np.random.default_rng(6)
        for i in range(46):
            u=(r.random()+t*.16)%1; s0=1 if i%2 else -1; yy=Y0+30+r.random()*max(30,d*.8); x.circ(cx+s0*(hw+190-u*180),yy,5,'#9fd0ff',.9*(1-abs(u-.5)*2)*sg(t,b[1]+1.2))
        for i in range(3):
            for s0 in(-1,1): X=cx+s0*(hw+230-40*math.sin(t*3)*0); x.arrow(X,Y0+80+i*74,X-s0*(90+16*math.sin(t*4+i)),Y0+80+i*74,'cut',13,oz)
        digger(x,cx-hw-120,Y0,3.2,t,sg(t,T0-.6,.4)); x.text('Clay, soaked with water',120,Y0+430,56,'txt',sg(t,b[1]+1.),'l','b',sh=1); x.text('The sides ooze back in',cx+330,Y0+390,50,'cut',sg(t,T0+2.2),'l','b',sh=1)
    part(x,t,b[1],b[2],f1)
    def f2():
        flat(x); L=q[2][1]-b[2]; cam=Cam((0,0,-14),16+(t-b[2])*3.,34,330,1500,860,500); n=36; Rr=R0; k0=(t-b[2]-.8)/(L*.62)*n
        th=np.linspace(0,2*np.pi,61); disc=lambda r,z:cam.pj(np.column_stack([r*np.cos(th),r*np.sin(th),np.full(61,z)])); x.poly(disc(118,-46),'#4a4440',.9); x.poly(disc(118,0),'#8f7c62',.38,stroke='#f3d9a8',w=3)
        order=sorted(range(n),key=lambda i:-float((np.array([Rr*math.cos((i+.5)*2*math.pi/n),Rr*math.sin((i+.5)*2*math.pi/n)])-cam.pos[:2])@cam.R[2][:2]))
        for i in order:
            j=(i*7)%n; u=cl((k0-j)/3.2)
            if u<=0: continue
            z1=mix(60,0,eo(u)); a0,a1=i*2*math.pi/n,(i+1)*2*math.pi/n-.012; P0,P1=np.array([math.cos(a0),math.sin(a0)]),np.array([math.cos(a1),math.sin(a1)]); poly=np.array([P0*Rr,P0*(Rr+2.4),P1*(Rr+2.4),P1*Rr]); prism(x,cam,poly[::-1] if Polygon(poly).exterior.is_ccw is False else poly,z1-46,z1,cap='cut',a=min(1,u*3))
        x.poly(disc(118,0),None,stroke='#f3d9a8',w=3,sa=.6); k=sg(t,b[2]+L*.72,.8); p0,p1=cam.p1(-Rr,0,2),cam.p1(Rr,0,2); f=cam.R[0]; A,B=cam.p1(-Rr*f[0],-Rr*f[1],1),cam.p1(Rr*f[0],Rr*f[1],1); x.dim(*A,*B,'≈ 400 ft',k,size=80,off=26); x.text('Ground level',1330,330,36,'#f3d9a8',sg(t,b[2]+1.),'l','sb',sh=1)
        x.text('A concrete ring, panel by panel',120,836,42,'txt',sg(t,b[2]+1.6),'l','b',sh=1)
    part(x,t,b[2],b[3],f2)
    def f3():
        x.rect(0,0,W,H,LAY[1][3]); r=np.random.default_rng(2); L=q[3][1]-b[3]
        for i in range(160): u,v=r.random()*W,r.random()*H; x.circ(u,v,2+2*r.random(),'#9fc4d6',.3)
        cy=470; pr=ss((t-b[3]-L*.22)/1.4); bk=ss((t-b[3]-L*.36)/1.2); R_=215; X1,X2=480,1240; n=40; out=[]
        for sd in range(4):
            for i in range(n): f=i/n*2-1; d=R_-105*bk*(1-f*f)*(1+.1*math.sin(t*5+sd)); u,v=f*R_*(1-.0),d; an=sd*math.pi/2; out.append((X1+u*math.cos(an)-v*math.sin(an),cy+u*math.sin(an)+v*math.cos(an)))
        x.poly(out,'#26333a',stroke='#c9d3d6',w=26); x.poly(out,None,stroke='cut',w=18)
        q2=1-.02*pr*(1+.3*math.sin(t*4)); x.circ(X2,cy,R_*q2,'#26333a',stroke='#c9d3d6',w=26); x.circ(X2,cy,R_*q2,None,stroke='cut',w=18)
        for X,nn in((X1,16),(X2,20)):
            for i in range(nn):
                an=i*2*math.pi/nn+(math.pi/16 if nn==16 else 0); rr=R_*(1/max(abs(math.cos(an)),abs(math.sin(an))) if nn==16 else 1); a0=rr+104+10*math.sin(t*4+i); c0,s0=math.cos(an),math.sin(an); x.arrow(X+a0*c0,cy+a0*s0,X+(rr+30)*c0,cy+(rr+30)*s0,'txt',9,pr)
        k=sg(t,b[3]+L*.78,.5)
        for i in range(8): an=i*math.pi/4+.2; d=.16; p=lambda q_:(X2+R_*q2*math.cos(q_),cy+R_*q2*math.sin(q_)); x.arrow(*p(an-d-.12),*p(an-.05),'ink',8,k); x.arrow(*p(an+d+.12),*p(an+.05),'ink',8,k)
        cross(x,X1,cy,58,sg(t,b[3]+L*.5,.6)); tick(x,X2,cy,62,sg(t,b[3]+L*.86,.6)); x.text('Straight walls fold',X1,864,42,'txt',sg(t,b[3]+L*.5),'c','b',sh=1); x.text('A ring squeezes tighter',X2,864,42,'txt',sg(t,b[3]+L*.8),'c','b',sh=1); x.text('Seen from above',1660,150,30,'txt',.8,'r','sb',sh=1)
    part(x,t,b[3],b[4],f3)
    def f4():
        s=9.6; cx=880; Y0=260; y=lambda d:Y0+d*s; X=lambda u:cx+u*s; paint(x,sky('dusk',Y0+8)); soil(x,0,W,y,72,dots=260); L=D; k=ss((t-b[4]-.2)/2.6); d=DEEP*k; x.rect(X(-R0),Y0,2*R0*s,d*s,'#26333a')
        for i in range(1,6):
            if d>i*5.6: 
                for s0 in(-1,1): x.rect(X(s0*R0)-(0 if s0<0 else 34),y(i*5.6),34,14,'#c9d3d6')
        for s0 in(-1,1): x.conc(X(s0*R0)-(16 if s0<0 else 0),Y0-10,16,46*s+10,gap=9)
        x.line(0,Y0,X(-R0)-16,Y0,'#f3d9a8',4); x.line(X(R0)+16,Y0,W,Y0,'#f3d9a8',4)
        for i,u in enumerate((-38,-6,30)): digger(x,X(u),y(d),1.35,t+i,flip=1 if i<2 else -1)
        for i in range(4): human(x,X(-24+i*19),y(d),1.78*s)
        x.dim(X(48),Y0,X(48),y(d) if d>2 else y(2),'',1.); x.text(f'{d/.3048:.0f} ft',X(48)-26,y(max(d*.5,5))+20,110,'txt',sg(t,b[4]+.4),'r','an',sh=1)
    part(x,t,b[4],b[5],f4)
    def f5():
        Y0=430; paint(x,sky('dusk',Y0+30)); s=17.; y=lambda d:Y0+d*s; w5=b[6]; pump=ss((t-w5-.6)/2.8); sink=26*pump+10*ss((t-b[5]-.8)/2); wt=mix(2.4,15,pump); hb=lambda u:Y0+sink*math.exp(-((u-820)/330)**2)
        for j,(z0,z1,n,col) in enumerate(LAY):
            if z0>40: break
            top=[(u,y(z0)+(hb(u)-Y0)*(1-z0/60)) for u in range(0,W+41,40)]; x.poly(top+[(W,H+40),(0,H+40)],col)
        c=x.c; pts=[(u,y(wt)+3*math.sin(u*.02+t*2)+ (70*pump*math.exp(-((u-1210)/200)**2))) for u in range(0,W+21,20)]; x.poly(pts+[(W,H),(0,H)],'water',.34); wiggle(x,pts,'water',4)
        road=[(u,hb(u)) for u in range(60,1660,20)]; x.poly(road+[(u,v+34) for u,v in road[::-1]],'#3a4046'); x.poly(road+[(u,v+7) for u,v in road[::-1]],'#59626a')
        for u in range(100,1640,110): x.rect(u,hb(u)+1,54,5,'steel')
        ck=ss((t-b[5]-.7)/2.); r=np.random.default_rng(5)
        for i,u in enumerate((610,735,860,1000)):
            kk=cl(ck*1.6-i*.18); pts=[(u,hb(u)-2)]; 
            for j in range(9): pts.append((u+(r.random()-.5)*46,hb(u)+j*22*kk))
            if kk>0: x.poly([(p[0]-(9-j)*1.5*kk,p[1]) for j,p in enumerate(pts)]+[(p[0]+(9-j)*1.5*kk,p[1]) for j,p in list(enumerate(pts))[::-1]],'#0b1016')
        car(x,170,hb(230)+2,1.25,'cut'); 
        for u in(700,1120): x.line(u,hb(u),u,hb(u)-190,'mut',7); x.line(u,hb(u)-190,u+50,hb(u)-190,'mut',7); x.circ(u+54,hb(u)-186,9,'steel')
        for i in range(5): x.rect(1420+i*60,Y0-210-(i%3)*60,54,210+(i%3)*60,'#3a5766')
        x.text('Early 2012',120,250,84,'txt',sg(t,b[5]+.3)*(1-sg(t,w5-.2,.4)),'l','an',sh=1)
        k=sg(t,w5,.5)
        if k>0:
            u=1210; x.rect(u-9,hb(u)-60,18,y(20)-hb(u)+60,'#c9d3d6',k); x.rect(u-60,hb(u)-88,120,42,'steel',k,r=6); [x.circ(u,y(19)-((t*1.1+i/7)%1)*(y(19)-hb(u)),6,'#cfe8ff',k) for i in range(7)]; x.line(u-60,hb(u)-68,u-150,hb(u)-68,'#c9d3d6',14,k); x.arrow(u-160,hb(u)-68,u-240,hb(u)-68,'#9fd0ff',10,k)
            x.text('Water pumped out',140,250,56,'#9fd0ff',sg(t,w5+.6),'l','b',sh=1); x.text('so the ground sinks',140,318,44,'txt',sg(t,w5+1.5),'l','sb',sh=1); [x.arrow(700+i*120,hb(700+i*120)+60,700+i*120,hb(700+i*120)+120+8*math.sin(t*4),'txt',9,sg(t,w5+1.5)) for i in range(3)]
    part(x,t,b[5],D,f5)
    gauge(x,(-DEEP,0) if t>b[2] else 0,txt='Pit' if t>b[2] else 'Ground')

# 7 ---------------------------------------------------------------
def _dots(n,r):
    p=[]; k=0
    for s in np.arange(5.,2.,-.01):
        p=[(i*s+(j%2)*s/2,j*s*.866) for j in range(-60,61) for i in range(-60,61)]; p=[u for u in p if math.hypot(*u)<=r]
        if len(p)>=n: break
    return sorted(p,key=lambda u:math.hypot(*u))[:n]
DOTS=_dots(947,57.5)
def temel(x,t,q,D):
    b=[c[0] for c in q]
    def f0():
        paint(x,sky('flat')); s=7.0; Y0=170; cx=505; X=lambda u:cx+u*s; y=lambda d:Y0+d*s; c=x.c; c.save(); c.rectangle(0,Y0-60,1010,H); c.clip(); soil(x,0,1010,y,108); x.rect(0,Y0-60,1010,60,'#1f4557'); x.rect(X(-R0),Y0,2*R0*s,DEEP*s,'#26333a')
        for s0 in(-1,1): x.conc(X(s0*R0)-(12 if s0<0 else 0),Y0-6,12,46*s,gap=8)
        for i in range(27): u=-57+i*114/26; x.conc(X(u)-3.6,y(DEEP),7.2,PILE*s*eo((t-b[0]-1.1-(i*7%27)*.05)/1.3),gap=7)
        x.line(0,Y0,X(-R0)-12,Y0,'#f3d9a8',4); x.line(X(R0)+12,Y0,1010,Y0,'#f3d9a8',4); c.restore()
        a=1-sg(t,b[1]-.1,.4); k=sg(t,b[0]+1.4,.5)*a; px,py,S=1370,520,4.6; x.circ(px,py,60.5*S,'cutd',.35*k,stroke='cut',w=4) if k>0 else None; n=int(len(DOTS)*eo((t-b[0]-1.6)/2.2))
        if k>0:
            for u,v in DOTS[:n]: x.rect(px+u*S-2.6,py-v*S-2.6,5.2,5.2,'cut',a)
        x.text('More than 900 piles',1370,196,62,'txt',a*sg(t,b[0]+1.8),'c','an'); x.text('Seen from above (schematic)',1370,846,28,'mut',k,'c','m')
        k=sg(t,b[1]-.1,.5)
        if k>0:
            x.dim(X(-R0)-44,y(DEEP),X(-R0)-44,y(DEEP+PILE),'',1.*k) ; Sx=190; X2,Y2=1330,790; x.rect(X2-95,Y2-560,190,560,'cut',k); x.hatch([(X2-95,Y2-560),(X2+95,Y2-560),(X2+95,Y2),(X2-95,Y2)],a=.5*k)
            for i in range(5): x.line(X2-72+i*36,Y2-560,X2-72+i*36,Y2,'steel',5,.75*k)
            human(x,X2+190,Y2,1.78*Sx,a=k); x.line(1130,Y2,1660,Y2,'mut',4,k); x.dim(X2-95,Y2-590,X2+95,Y2-590,'≈ 3 ft',sg(t,b[1]+.5,.7),size=64,off=22); x.text('up to 184 ft long',1060,200,62,'steel',sg(t,b[1]+1.7),'l','an') if False else None
            kk=sg(t,b[1]+1.5,.5); x.rect(330,556,356,176,'#0b1722',.9*kk,r=10); x.text('184 ft',508,652,96,'txt',kk,'c','an'); x.text('longest piles',508,706,32,'txt',kk,'c','sb',sh=1)
    part(x,t,0,b[2],f0)
    def f1():
        x.rect(0,0,W,H,LAY[3][3]); r=np.random.default_rng(8); L=q[2][1]-b[2]; g=ss((t-b[2]-L*.34)/2.4); X,Y=760,480; w=280
        for i in range(330):
            u,v=r.random()*W,r.random()*H; rr=5+11*r.random(); d=math.hypot(u-X,(v-Y-120)); push=1+.35*g*math.exp(-(d/260)**2) if v>Y else 1; u2,v2=X+(u-X)*push,Y+120+(v-Y-120)*push
            if abs(u2-X)<w/2+rr and v2<Y+rr: continue
            loose=v>Y and d<330; x.circ(u2,v2,rr*(.8 if loose else 1.),'#8a7a66' if not loose else '#a08c70',.8)
        if g>0:
            pts=[]; 
            for i in range(48): an=i*2*math.pi/48; rr=(60+190*g)*(1+.10*math.sin(an*3+1)+.05*math.sin(an*7)); pts.append((X+rr*1.05*math.cos(an),Y+70*g+rr*.72*math.sin(an)))
            x.poly(pts,'#c9d3d6',.95,stroke='txt',w=3); x.hatch(pts,'#8fa3ab',gap=16,a=.7)
        x.conc(X-w/2,0,w,Y,gap=16); 
        for i in(-1,1): x.rect(X+i*84-9,0,18,Y+8,'steel'); [x.circ(X+i*84,((t*.9+j/6)%1)*Y,7,'#eef3f4',1 if 0<g<1 else .0) for j in range(6)]
        x.lab(X+84,250,1120,240,'Grout pipe',sg(t,b[2]+1.),size=48,col='steel'); x.lab(X-60,150,250,250,'Pile',sg(t,b[2]+.4),size=48,al='l') if False else x.text('Pile',X,140,50,'ink',1,'c','b'); a=1-sg(t,b[2]+L*.6,.4); x.lab(X+220,Y+130,1120,620,'Loose mud',sg(t,b[2]+1.6),size=48,a=a); x.lab(X+200,Y+90,1120,620,'Hard grout',sg(t,b[2]+L*.66),sub='Packs the mud around it',size=48)
    part(x,t,b[2],b[3],f1)
    def f2():
        flat(x); L=q[3][1]-b[3]; Y0=420; k=eo((t-b[3]-.1)/.8); x.rect(140,Y0,440,440,LAY[2][3]); x.rect(140,Y0,440,120,LAY[1][3]); x.conc(330,Y0,60,360); x.rect(250,Y0-150*k-(1-k)*120,220,150,'#c9d3d6',k); x.text('1,000 t',360,Y0-150*k-(1-k)*120+94,56,'ink',k,'c','b'); [x.arrow(360+s0*62,Y0+110+i*70,360+s0*62,Y0+110+i*70-46,'txt',9,k) for i in range(4) for s0 in(-1,1)]; x.line(140,Y0,330,Y0,'#f3d9a8',4); x.line(390,Y0,580,Y0,'#f3d9a8',4); x.text('One pile',360,Y0-190-40,40,'mut',k,'c','sb') if False else None
        X0=760; w=820; M=1.0e6; k2=ss((t-b[3]-L*.42)/1.6)
        for Y,n,v,col,s1,kk in((300,'All the piles together',900000,'cut','more than 900,000 t',k2),(540,'The whole tower',850000,'glass','about 850,000 t',ss((t-b[3]-L*.62)/1.2))):
            x.text(n,X0,Y-24,42,'txt',cl(kk*4),'l','b'); x.rect(X0,Y,w,96,'#22394a',cl(kk*4),r=8); x.rect(X0,Y,w*v/M*kk,96,col,1,r=8) if kk>0 else None; x.text(s1,X0+24,Y+64,46,'ink',sg(kk,.6,.4),'l','b')
        x.text('Design load, metric tons',X0,712,30,'mut',k2,'l','sb')
    part(x,t,b[3],b[4],f2)
    def f3():
        x.rect(0,0,W,H,'#26333a'); s=84; Y=850; X0,X1=150,1350; k=ss((t-b[4]-.3)/2.4); h=6*s*k; x.rect(0,Y,W,H,LAY[2][3]); 
        for i in range(8): x.conc(230+i*150,Y,60,H-Y+20)
        x.conc(X0,Y-h,X1-X0,h,gap=16); c=x.c
        for j in range(6):
            yy=Y-30-j*90
            if Y-h<yy: x.line(X0,yy,X1,yy,'steel',6,.8); [x.circ(X0+40+i*80,yy-12,8,'steel',.8) for i in range(15)]
        for s0 in(X0-26,X1): x.rect(s0,Y-6*s-40,26,6*s+40,'#8fa3ab')
        human(x,1480,Y,1.78*s); x.dim(1400,Y,1400,Y-6*s,'20 ft',sg(t,b[4]+.6,.9),size=100,off=30)
        if k<1: px=mix(X0+120,X1-120,.5+.5*math.sin(t*1.7)); x.rect(px-16,120,32,Y-h-120-60 if Y-h-180>0 else 10,'#c9d3d6'); x.rect(px-10,Y-h-62,20,62,'cut')
        x.text('One pour. No breaks.',190,230,64,'txt',sg(t,b[4]+(q[4][1]-b[4])*.66),'l','b',sh=1)
    part(x,t,b[4],b[5],f3)
    def f4():
        flat(x); L=q[5][1]-b[5]; Y=800; k1=ss((t-b[5])/1.2); st=b[5]+L*.36; k2=ss((t-st)/1.4); ck=ss((t-b[5]-L*.76)/1.4); X0,X1,XM=200,1500,850; h=400
        x.conc(X0,Y-h*k1,XM-X0,h*k1,gap=16); setk=ss((t-b[5]-.9)/1.4); x.rect(X0,Y-h*k1,XM-X0,h*k1,'#5a3a34',.45*setk); x.text('Already set',(X0+XM)/2,Y-190,54,'txt',setk,'c','b',sh=1)
        if k2>0: x.conc(XM,Y-h*k2,X1-XM,h*k2,gap=16); x.text('Poured later',(X1+XM)/2,Y-190,54,'txt',sg(k2,.6,.4),'c','b',sh=1)
        sm=sg(t,b[5]+L*.60,.5); x.line(XM,Y-h-30,XM,Y,'ink',10,sm); x.text('Seam',XM,Y-h-52,64,'steel',sm,'c','b',sh=1); r=np.random.default_rng(4); pts=[(XM,Y-h)]; 
        for j in range(1,13): pts.append((XM+(r.random()-.5)*60,Y-h+j*h/12))
        n=max(1,int(12*ck)); 
        if ck>0: x.poly([(p[0]-10-6*ck,p[1]) for p in pts[:n+1]]+[(p[0]+10+6*ck,p[1]) for p in pts[:n+1][::-1]],'ink'); [x.circ(XM+18*math.sin(i*2.1),Y-((t*.35+i/9)%1)*h,7,'#9fd0ff',ck) for i in range(9)]
        x.line(140,Y,1560,Y,'mut',4); x.text('Water gets in here',1000,860 if False else Y+52,40,'#9fd0ff',sg(ck,.6,.4),'l','b')
    part(x,t,b[5],b[6],f4)
    def f5():
        L=q[6][1]-b[6]; g=cl((t-b[6]-.6)/(L-.6)); hr=63*g; nt=.5-.5*math.cos(hr/24*2*math.pi); paint(x,sky('dusk',700)); paint(x,sky('night',700),a=nt) if nt>.01 else None; Y=600; x.rect(0,Y,W,H,LAY[1][3]); s=8.6; cx=820; x.rect(cx-R0*s,Y,2*R0*s,250,'#26333a'); x.rect(cx-R0*s-14,Y-8,14,H,'#c9d3d6'); x.rect(cx+R0*s,Y-8,14,H,'#c9d3d6'); h=150*g; x.conc(cx-R0*s,Y+250-h,2*R0*s,h+4,gap=12); x.rect(cx-R0*s,Y+250,2*R0*s,H,LAY[2][3]); [x.rect(cx-R0*s+24+i*40,Y+250,12,H,'cut') for i in range(26)]
        x.line(0,Y,cx-R0*s-14,Y,'#f3d9a8',4); x.line(cx+R0*s+14,Y,W,Y,'#f3d9a8',4)
        for i in range(8):
            X=cx-R0*s+60+i*132; f=(t*1.2+i*.13)%1; bx=X+20; x.line(X-30,Y-4,X-30,Y-96,'steel',8); x.line(X-30,Y-96,bx+30,Y-70,'steel',8); x.line(bx+30,Y-70,bx+30,Y+250-h-20,'steel',5); x.circ(bx+30,Y-60+f*(300-h),6,'cut')
        for i in range(9): X=((i*230+t*150)%2070)-180; mixer(x,X,Y-98 if False else Y-120,1.5,t+i) if False else None
        x.rect(0,Y-150,W,12,'#5f7680'); [mixer(x,((i*215+t*170)%2150)-190,Y-150,1.55,t+i) for i in range(10)]
        x.text(f'{hr:.0f} hours',120,300,190,'txt',sg(t,b[6]+.3),'l','an',sh=1); x.text('450 mixer trucks',1000,220,60,'steel',sg(t,b[6]+L*.26),'l','b',sh=1); x.text('8 pumping stations',1000,300,60,'steel',sg(t,b[6]+L*.52),'l','b',sh=1)
    part(x,t,b[6],b[7],f5)
    def f6():
        flat(x); L=q[7][1]-b[7]; k=eo((t-b[7]-.2)/1.8); x.text(f'≈ {78000*k:,.0f} cubic yards',120,270,120,'txt',sg(t,b[7]+.1),'l','an',sh=1); g=(t-b[7]-L*.5)/2.; 
        for i in range(24):
            r,j=divmod(i,8); X=130+j*195; Y=360+r*158; kk=sg(t,b[7]+.1+i*L*.018,.35); x.rect(X,Y,180,138,'#c9d3d6',kk,r=8); f=cl(g*24-i); x.rect(X+9,Y+9,162,120,'#3f9dff',.8*kk); x.conc(X+9,Y+9+120*(1-f),162,120*f,kk,gap=11,edge=False)
            for m in range(1,6): x.line(X+9,Y+9+m*20,X+171,Y+9+m*20,'txt',1.6,.45*kk)
        x.text('24 Olympic pools',1660,270,60,'cut',sg(t,b[7]+L*.55),'r','b')
    part(x,t,b[7],D,f6)
    gauge(x,(-DEEP-PILE,-DEEP) if t<b[4] else (-DEEP,-DEEP+RAFT),txt='Piles' if t<b[4] else 'Slab')

# 8 ---------------------------------------------------------------
def rod(x,X,Y,h,k,w0,w1,col,a=1.,n=30):
    pts=[(X+k*(i/n)**2.1,Y-h*(i/n)*(1-.0009*abs(k)*(i/n))) for i in range(n+1)]; x.poly([(p[0]-mix(w0,w1,i/n),p[1]) for i,p in enumerate(pts)]+[(p[0]+mix(w0,w1,i/n),p[1]) for i,p in list(enumerate(pts))[::-1]],col,a); return pts
def zonesec(x,X,Y0,s,n,rh,gx,a=1.,hum=True,truss=1.):
    """section of one zone: n floors of 4.5 m, core, columns, garden, machine floor on top"""
    r=rh; core=15; h=n*4.5; x.rect(X-gx*s,Y0-(h+9)*s,2*gx*s,(h+9)*s,'#1d4350',a); x.rect(X-r*s,Y0-(h+9)*s,2*r*s,(h+9)*s,'inner',a)
    x.rect(X-gx*s,Y0-(h+9)*s,2*gx*s,9*s,'#6a4a2c',a*max(.25,truss))
    for i in range(n+1): x.rect(X-r*s,Y0-i*4.5*s-3,2*r*s,5,'cut',a)
    x.rect(X-r*s,Y0-(h+9)*s-3,2*r*s,6,'cut',a)
    for u,w in((-core,1.3),(core,1.3),(-5,.8),(5,.8),(-r+1.8,3.2),(r-1.8,3.2)): x.conc(X+u*s-w*s/2,Y0-(h+9)*s,w*s,(h+9)*s,a,gap=9,edge=False)
    if truss>0:
        for s0 in(-1,1):
            for i in range(3): p,q_=mix(core,r-3,i/3),mix(core,r-3,(i+1)/3); y0,y1=Y0-h*s,Y0-(h+9)*s; x.line(X+s0*p*s,y1 if i%2 else y0,X+s0*q_*s,y0 if i%2 else y1,'steel',9,a*truss)
            x.line(X+s0*core*s,Y0-h*s,X+s0*(r-3)*s,Y0-h*s,'steel',8,a*truss); x.line(X+s0*core*s,Y0-(h+9)*s,X+s0*(r-3)*s,Y0-(h+9)*s,'steel',8,a*truss)
    for s0 in(-1,1): x.line(X+s0*gx*s,Y0-(h+9)*s,X+s0*gx*s,Y0,'glass',8,a)
def iskelet(x,t,q,D):
    b=[c[0] for c in q]
    def f0():
        L=q[0][1]-b[0]; g=ss((t-b[0]-L*.55)/1.6); cam=Keys([(0,280,-30,10,1500,960,540),(b[0]+L*.5,290,-22,8,1560,900,530),(b[1]+.4,400,-10,6,2050,860,505)])(t); world(x,cam); up=ss((t-.3)/2.6); inner(x,cam,top=ROOF*up,core=min(600,ROOF*up+26) if up<1 else None,gap=20*g,cap=True)
        if up<1:
            for j in range(4): an=j*1.57+.4; crane(x,cam,ROOF*up+14,an+t*.15,(17*math.cos(an),17*math.sin(an)))
        if g>0:
            for i in range(9): z=(ZB[i]+ZB[i+1])/2+20*g*i; p=cam.p1(0,0,z); x.text(str(i+1),p[0]+72,p[1]+16,50,'txt',sg(t,b[0]+L*.62+i*.09,.3),'l','an',sh=1)
            x.text('9 zones',1120,430,120,'txt',sg(t,b[0]+L*.72),'l','an',sh=1)
    part(x,t,0,b[1],f0)
    def f1():
        flat(x); L=q[1][1]-b[1]; s=9.2; X,Y0=560,846; n=14; k=ss((t-b[1]-.1)/1.6); c=x.c; c.save(); c.rectangle(0,Y0-(n*4.5+9)*s*k-8,W,H); c.clip(); m=sg(t,b[1]+L*.42,.6); zonesec(x,X,Y0,s,n,30.9,43,truss=m); [human(x,X-22*s+i*44,Y0-((i*5)%12+1)*4.5*s-3,16,helmet=False,col='mut') for i in range(10) if abs(-22+i*4.8)>17] ; c.restore()
        a=1-.0*m; x.dim(X+43*s+44,Y0,X+43*s+44,Y0-n*4.5*s,'12 to 15 floors',sg(t,b[1]+.9,.8),size=50,off=24); y=Y0-(n*4.5+4.5)*s; x.lab(X+43*s-20,y,1100,y+4,'Machine floor, two stories',m,sub='Doubles as a fire refuge',size=46,col='steel')
        kk=sg(t,b[1]+L*.74,.4); [human(x,X-38*s+i*17,Y0-n*4.5*s-6,38,a=kk,col='good') for i in range(5)]; [human(x,X+34*s+i*17,Y0-n*4.5*s-6,38,a=kk,col='good') for i in range(4)]
    part(x,t,b[1],b[2],f1)
    def f2():
        flat(x); L=q[2][1]-b[2]; Y=830; k=ss((t-b[2]-L*.42)/1.6)*(1+.07*math.sin(t*4.5)); X=520; pts=rod(x,X,Y,640,250*k,24,17,'cut'); x.line(X-150,Y,X+150,Y,'mut',5); x.text('Core on its own',X,Y+46,34,'mut',1,'c','sb')
        for i in range(12): p=pts[int((i+1)*30/13)]; x.line(p[0]-22,p[1],p[0]+22,p[1],'ink',2,.4)
        [x.arrow(150+12*math.sin(t*4+i),240+i*120,320+12*math.sin(t*4+i),240+i*120,'txt',11,sg(t,b[2]+L*.4)) for i in range(4)]
        a=sg(t,b[2]+L*.66,.5); X2=1080; p2=rod(x,X2,Y,600,330*k,11,3,'steel',a); x.rect(X2-15,Y-96,30,96,'#c9d3d6',a); x.circ(X2+24,Y-116,20,'#8fa3ab',a); tip=p2[-1]; x.line(*tip,tip[0]+6,tip[1]+330,'txt',2,a); fx,fy=tip[0]+6+6*math.sin(t*3),tip[1]+350; x.poly([(fx-14,fy-22),(fx+16,fy),(fx,fy+48),(fx-20,fy+6)],'#7fd3de',a); x.poly([(fx,fy+44),(fx-16,fy+70),(fx+16,fy+70)],'#7fd3de',a); x.text('Like a fishing rod',1110,Y+46,34,'mut',a,'c','sb')
    part(x,t,b[2],b[3],f2)
    def f3():
        flat(x); L=q[3][1]-b[3]; S=6.6; cx,cy=430,500; k=sg(t,b[3]+.1,.5); planform(x,cx,cy,S,75,outer=.4*k,floor=.8*k,core=k,cols=0,lifts=0,corecol='#7a3a2c'); n=0; r=ri(75)
        for i in range(4):
            an=i*math.pi/2
            for s0 in(-1,1): kk=eo((t-b[3]-.5-n*.13)/.5); u,v=r-3.2,s0*8.5; px,py=u*math.cos(an)-v*math.sin(an),u*math.sin(an)+v*math.cos(an); w,h=(3.2,5) if i%2==0 else (5,3.2); w*=kk; h*=kk; x.rect(cx+(px-w/2)*S,cy-(py+h/2)*S,w*S,h*S,'cut',1,stroke='txt',lw=2.5); n+=1
        x.text('8 giant columns',cx,846,42,'cut',sg(t,b[3]+1.),'c','b'); kk=sg(t,b[3]+L*.45,.6); S2=128; X0,Y0=900,330; x.rect(X0,Y0,5*S2*kk,3*S2,'cut',kk); x.hatch([(X0,Y0),(X0+5*S2*kk,Y0),(X0+5*S2*kk,Y0+3*S2),(X0,Y0+3*S2)],a=.5*kk,gap=16); x.rect(X0,Y0,5*S2*kk,3*S2,None,stroke='txt',lw=4,sa=kk)
        x.dim(X0,Y0-26,X0+5*S2,Y0-26,'16 ft',sg(t,b[3]+L*.55,.6),size=60); x.dim(X0-30,Y0+3*S2,X0-30,Y0,'10 ft',sg(t,b[3]+L*.6,.6),size=60,off=20,al='r')
        bd=sg(t,b[3]+L*.8,.5)
        if bd>0: X,Y=X0+40,Y0+40; x.rect(X,Y,270,196,'#e9dcc6',bd,r=10); x.rect(X+76,Y,194,196,'#57a6bd',bd,r=10); x.rect(X+14,Y+18,48,70,'#ffffff',bd,r=8); x.rect(X+14,Y+108,48,70,'#ffffff',bd,r=8); x.rect(X0+5*S2-150,Y0+3*S2-110,120,80,'#8d6a4c',bd,r=6); x.circ(X0+5*S2-90,Y0+3*S2-150,26,'#8d6a4c',bd); x.text('A small bedroom, from above',X0,Y0+3*S2+60,40,'txt',bd,'l','b')
        else: x.text('One column, cut across',X0,Y0+3*S2+60,40,'mut',sg(t,b[3]+L*.5)*(1-bd),'l','sb')
    part(x,t,b[3],b[4],f3)
    def f4():
        flat(x); S=250; X0,Y0=330,170; w,h=5*S*.52,3*S*.86; w,h=1000,600; k1=sg(t,b[4]+.1,.5); L=q[4][1]-b[4]; c=x.c; cc=ss((t-b[4]-L*.55)/1.); 
        if cc>0: c.save(); c.rectangle(X0,Y0+h*(1-cc),w,h*cc); c.clip(); x.conc(X0,Y0,w,h,gap=18); c.restore()
        x.rect(X0,Y0,w,h,None,stroke='mut',lw=3,sa=.6); th=20; k=eo((t-b[4]-.2)/1.1); m=110
        for X,Y,ww,hh in((X0+m,Y0+m,(w-2*m)*k,th),(X0+m,Y0+h-m-th,(w-2*m)*k,th),(X0+m,Y0+m,th,(h-2*m)*k),(X0+w-m-th,Y0+m,th,(h-2*m)*k),(X0+m,Y0+h/2-10,(w-2*m)*k,th),(X0+w*.36,Y0+m,th,(h-2*m)*k),(X0+w*.62,Y0+m,th,(h-2*m)*k)): x.rect(X,Y,ww,hh,'steel',stroke='ink',lw=1.5)
        for i in range(17):
            for yy in(Y0+36,Y0+h-36): x.circ(X0+40+i*(w-80)/16,yy,10,'steel',cc,stroke='ink',w=2)
        x.lab(X0+w-m-6,Y0+190,1400,250,'Steel plates',sg(t,b[4]+.6),size=48,col='steel'); x.lab(X0+w-40,Y0+430,1400,560,'Concrete',sg(t,b[4]+L*.7),size=48,col='cut')
    part(x,t,b[4],b[5],f4)
    def f5():
        flat(x); L=q[5][1]-b[5]; s=1.10; X,Y=520,846; y=lambda z:Y-z*s; f=5.4; g=(t-b[5]-L*.3)/(L*.7)*8+.5
        for i in range(9):
            r=RI[i]*f; z0,z1=ZB[i],ZB[i+1]; x.rect(X-r,y(z1),2*r,(z1-z0)*s,'inner'); zz=z0
            while zz<z1: x.line(X-r,y(zz),X+r,y(zz),'mut',1.4,.35); zz+=9
            cw=rc(z0+1)*f; x.rect(X-cw,y(z1),2*cw,(z1-z0)*s,'#5a2a20'); [x.rect(X+s0*cw-6,y(z1),12,(z1-z0)*s,'cut') for s0 in(-1,1)]; [x.rect(X+s0*(r-8)-9,y(z1),18,(z1-z0)*s,'cut') for s0 in(-1,1)]
        for i in range(8):
            z1=ZB[i+1]; z0=z1-20; r=RI[i]*f-14; cw=rc(z0)*f+5; k=ss(g-i)
            if k>0:
                for s0 in(-1,1): e=mix(cw,r,k); x.rect(min(X+s0*cw,X+s0*e),y(z1)-3,abs(e-cw),(z1-z0)*s+6,'steel',.95); x.line(X+s0*cw,y(z0),X+s0*e,y(z1),'ink',2.5,.7); x.line(X+s0*cw,y(z1),X+s0*e,y(z0),'ink',2.5,.7)
        x.line(260,Y,780,Y,'mut',4); p=(X+RI[5]*f-34,y(ZB[6]-10)); x.lab(p[0],p[1],1000,300,'Steel trusses',sg(t,b[5]+L*.4),sub='Two stories tall',size=52,col='steel'); x.lab(X+RI[3]*f-8,y(280),1000,480,'Giant column',sg(t,b[5]+.5),size=48,col='cut'); x.lab(X+10,y(200),1000,620,'Core',sg(t,b[5]+.3),size=48,col='cut'); note(x,'Schematic section: width exaggerated')
    part(x,t,b[5],b[6],f5)
    def f6():
        flat(x); L=q[6][1]-b[6]; an=.20*math.sin((t-b[6])*1.5)*ss((t-b[6])/1.); X,Y=460,800; x.line(140,Y+8,800,Y+8,'#dfe7ea',10); skier(x,X,Y,560,an,t); x.text('Skier',X,Y+62,36,'mut',1,'c','sb')
        a=sg(t,b[6]+L*.36,.5); X2=1220; h=600; dx=lambda z:an*430*(z/h)**1.6; F=lambda u,z:(X2+u*(1-.35*z/h)+dx(z),Y-z); n=20
        if a>0:
            x.poly([F(-30,h*i/n) for i in range(n+1)]+[F(30,h*i/n) for i in range(n,-1,-1)],'cut',a); ps=cl(abs(an)*9)
            for s0 in(-1,1):
                on=(s0>0)==(an>0); col=mixc(P['cut'],P['good'],ps if on else 0); x.poly([F(s0*150,h*i/n) for i in range(n+1)]+[F(s0*150+s0*24,h*i/n) for i in range(n,-1,-1)],col,a)
                for m in range(4): z=h*(.2+.23*m); x.poly([F(s0*30,z),F(s0*150,z),F(s0*150,z+26),F(s0*30,z+26)],'steel',a)
                if on: p=F(s0*225,0); x.arrow(p[0],Y+0,p[0],Y-150*ps-20,'good',18,a*ps) if ps>.2 else None
            x.line(X2-300,Y+8,X2+300,Y+8,'mut',5,a); x.text('Tower',X2,Y+62,36,'mut',a,'c','sb'); x.text('This side pushes back',1690,170,44,'good',a*sg(t,b[6]+L*.66),'r','b')
    part(x,t,b[6],D,f6)
    gauge(x,(0,ROOF),txt='Frame')
def skier(x,X,Y,h,an,t):
    u=h/7.6; c=math.cos(an); s=math.sin(an); f=lambda a_,b_:(X+a_*u*c+b_*u*s,Y-b_*u*c+a_*u*s*.25); 
    for s0 in(-1,1): x.line(X+s0*u*.7-u*1.2,Y,X+s0*u*.7+u*1.2,Y-0,'steel',9)
    hip=f(0,3.4); sh=f(0,5.7); 
    for s0 in(-1,1): x.line(X+s0*u*.7,Y-8,*hip,'txt',u*.62); hd=f(s0*2.1,4.2); x.line(*sh,*f(s0*1.5,4.9),'cut',u*.5); x.line(*f(s0*1.5,4.9),*hd,'cut',u*.44); on=(s0>0)==(an>0); ps=cl(abs(an)*9); x.line(*hd,X+s0*u*2.9,Y,mixc(P['mut'],P['good'],ps if on else 0),9); 
    x.line(*hip,*sh,'cut',u*1.35); hd=f(0,7.); x.circ(*hd,u*.66,'txt'); x.c.new_path(); x.c.arc(hd[0],hd[1]-u*.08,u*.76,math.pi,0); x.c.close_path(); x.col('steel'); x.c.fill()
    for s0 in(-1,1):
        on=(s0>0)==(an>0); ps=cl(abs(an)*9)
        if on and ps>.2: x.arrow(X+s0*u*3.5,Y,X+s0*u*3.5,Y-130*ps-20,'good',16,ps)
