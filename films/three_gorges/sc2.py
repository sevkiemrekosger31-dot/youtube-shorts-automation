from eng2 import *
from parts import grid,panel,streaks
from sc1 import big,truck,rocks
def lerpc(stops,k):
    for (a,c),(b,d) in zip(stops,stops[1:]):
        if k<=b: return mixc(hx(c),hx(d),cl((k-a)/(b-a)))
    return hx(stops[-1][1])
HEAT=[(0,'#4f8fd6'),(.3,'#c9785a'),(.55,'#ff6a48'),(.8,'#ffb14a'),(1.,'#fff0b0')]
def hot(x,pts,k,cx,cy,R,a=1.,edge=.45):
    """concrete colored by temperature, hottest in the middle"""
    c=x.c; g=C.RadialGradient(cx,cy,R*.05,cx,cy,R)
    for i in range(6): o=i/5; g.add_color_stop_rgba(o,*lerpc(HEAT,mix(k,k*edge,o**1.4)),a)
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path(); c.set_source(g); c.fill(); x.hatch(pts,gap=14,a=.38*a); x.poly(pts,None,stroke='txt',w=2.5,sa=.75*a)
def thermo(x,X,Y,h,k,col='cut',a=1.):
    x.rect(X-15,Y-h,30,h,'#0b1722',a,stroke='txt',lw=3,r=15); x.circ(X,Y+10,30,'#0b1722',a,stroke='txt',w=3); x.circ(X,Y+10,21,col,a); x.rect(X-7,Y-(h-24)*k,14,(h-24)*k+6,col,a)
    for i in range(1,8): x.line(X+18,Y-h*i/8,X+30,Y-h*i/8,'txt',2.5,.8*a)
def crackline(x,X,Y,dx,dy,k,seed,w=7,a=1.):
    r=np.random.default_rng(seed); n=9; pts=[(X,Y)]; 
    for i in range(1,n+1): pts.append((X+dx*i/n+(r.random()-.5)*26*(dy!=0),Y+dy*i/n+(r.random()-.5)*26*(dx!=0)))
    m=k*n; q=[p for i,p in enumerate(pts) if i<=m]
    for i,(p,u) in enumerate(zip(q,q[1:])): x.line(*p,*u,'ink',max(1.5,w*(1-i/n)),a)

def page(kind):
    """group with its own background, so one drawing dissolves into the next"""
    def g(x,a,f):
        def h(): paint(x,sky(kind)); kind=='flat' and grid(x); f()
        grp(x,a,h)
    return g
# 7 ---------------------------------------------------------------
def heat(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; paint(x,sky('flat')); grid(x)
    a=float(t<b[1]+.35)
    if a>0:
        def f():
            S=3.25; Xd,Yd=560,742; V=sec(Xd,Yd,S); rockbed(x,Yd,700,0,W); k=ss((t-b[0]-(q[0][1]-b[0])*.5)/2.6); P=V(PROF); hot(x,P,mix(.42,1,k),Xd+46*S,Yd-52*S,150*S,edge=.55); 
            for i in range(7): f0=(t*.5+i*.31)%1; X=Xd+60+i*38; Y=Yd-60-(6-i)*30; c.move_to(X,Y-f0*70); c.curve_to(X+16,Y-f0*70-18,X-16,Y-f0*70-36,X,Y-f0*70-54); x.col('#fff0b0',.8*k*win(f0,0,1,.3)); c.set_line_width(6); c.stroke()
            thermo(x,1030,680,380,mix(.22,.9,k),'cut'); x.text('Hardening concrete',1100,470,54,'txt',sg(t,b[0]+2.4),'l','b',sh=1); x.text('makes its own heat',1102,528,44,'steel',k,'l','sb',sh=1)
        page('flat')(x,a,f)
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            L=q[1][1]-b[1]; u=t-b[1]; k1=1-ss((u-.4)/(L*.5)); X,Y,w=120,640,640; P=[(X,Y),(X+w,Y),(X+w,Y-40),(X,Y-40)]; x.rect(X-0,Y,w,70,'#8f6748'); hot(x,P,mix(.05,.95,k1),X+w/2,Y,420,edge=.9); human(x,X+470,Y-40,300)
            for i in range(6): f0=(t*.8+i*.17)%1; x.arrow(X+50+i*62,Y-54-f0*110,X+50+i*62,Y-108-f0*110,'steel',9,win(f0,0,1,.3)*(.35+.65*k1))
            x.text('Sidewalk: the heat escapes',X,Y+130,42,'txt',1,'l','b',sh=1); g=sg(t,b[1]+L*.52,.5); X2,s2=1010,560; P=[(X2,Y+70),(X2+s2,Y+70),(X2+s2,Y+70-s2),(X2,Y+70-s2)]
            if g>0:
                hot(x,P,.98,X2+s2/2,Y+70-s2/2,430,g,edge=.45); human(x,X2+s2+56,Y+70,60,a=g)
                for i in range(4):
                    dx,dy=((1,0),(-1,0),(0,1),(0,-1))[i]; cx,cy=X2+s2/2,Y+70-s2/2; f0=.5+.5*math.sin(t*3+i); x.arrow(cx+dx*40,cy+dy*40,cx+dx*(140+22*f0),cy+dy*(140+22*f0),'ink',13,.75*g)
                x.text('In here: trapped',X2,Y+130,42,'cut',g,'l','b',sh=1)
        page('flat')(x,a,f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            L=q[2][1]-b[2]; u=t-b[2]; X,Y,s=230,160,660; sw=8*sg(u,.3,1.2); cr=ss((u-L*.68)/1.6); sh=0; P=[(X-sw,Y-sw),(X+s+sw,Y-sw),(X+s+sw,Y+s+sw),(X-sw,Y+s+sw)]; cool=sg(u,L*.36,1.); hot(x,P,1.,X+s/2,Y+s/2,mix(560,500,cool),edge=mix(.55,.05,cool)); cx,cy=X+s/2,Y+s/2
            for i in range(8): an=i*math.pi/4; f0=8*math.sin(t*4); x.arrow(cx+70*math.cos(an),cy+70*math.sin(an),cx+(170+f0)*math.cos(an),cy+(170+f0)*math.sin(an),'ink',12,.8*sg(u,.3,.4))
            for i in range(4):
                for j in(-1,1):
                    if i<2: xx=X+s*(.25 if j<0 else .75); yy=Y+(22 if i==0 else s-22); x.arrow(xx-j*70*0+j*70,yy,xx-j*10,yy,'#cfe8ff',10,cool)
                    else: yy=Y+s*(.25 if j<0 else .75); xx=X+(22 if i==2 else s-22); x.arrow(xx,yy+j*70,xx,yy-j*10,'#cfe8ff',10,cool)
            for i,(px,py,dx,dy) in enumerate(((.5,0,0,.27),(.18,0,0,.18),(.82,0,0,.2),(1,.42,-.24,0),(0,.55,.26,0),(.38,1,0,-.22),(.72,1,0,-.17),(1,.8,-.15,0),(0,.2,.14,0))): crackline(x,X+px*s,Y+py*s,dx*s,dy*s,cl(cr*1.5-i*.06),i+3)
            x.text('Inside: hot and swollen',990,330,52,'steel',sg(u,.4),'l','b',sh=1); x.text('Outside: cools and shrinks',990,440,52,'#9fd0ff',sg(u,L*.38),'l','b',sh=1); big(x,'CRACKS',985,610,150,'cut',sg(u,L*.76,.3))
        page('flat')(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            u=t-b[3]; cam=Keys3([(b[3]-.2,-40,-60,60,-28,24,760,960,540),(b[4]+.1,20,-60,70,-20,21,720,960,540)])(t); rv=np.random.default_rng(5).random(400); prog=ss((u+.3)/3.4)
            tp=lambda m:cl(4+190*prog*(.55+.75*rv[int(m/21)+100])-20*abs(m)/500,4,185); skyback(x,cam); land(x,cam,_UP,60,'dusk'); p3(x,cam,[(-6000,900,30),(6000,900,30),(6000,-2500,30),(-6000,-2500,30)],'#6b5238'); dam(x,cam,tops=lambda m:round(tp(m)/9)*9,t=t)
            x.text('Separate blocks',120,250,64,'txt',sg(u,.8),'l','b',sh=1); x.text('each one small enough to cool',122,308,42,'txt',sg(u,1.6),'l','sb',sh=1)
        page('flat')(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            u=t-b[4]; L=q[4][1]-b[4]; X,Y=170,230; H0=[(X,Y),(X+560,Y),(X+560,Y+360),(X+350,Y+500),(X+210,Y+500),(X,Y+360)]; rocks(x,H0,8,520,size=(14,34)); x.poly(H0,None,stroke='steel',w=9)
            for i in range(5):
                for j in range(3): f0=(t*.7+i*.23+j/3)%1; yy=Y+60+i*66; xx=X-60+f0*640; x.arrow(xx,yy+12*math.sin(xx*.02+i),xx+58,yy+12*math.sin((xx+58)*.02+i),'#bfe6ff',10,.95*win(f0,0,1,.15))
            x.text('Chilled air through the gravel',X,Y+572,42,'#bfe6ff',sg(u,.5),'l','b',sh=1); g=sg(u,L*.55,.4); XX,YY=1290,480
            if g>0:
                x.circ(XX,YY,250,'#c9d3d6',g); x.circ(XX,YY,222,'inner',g); c.save(); c.arc(XX,YY,222,0,6.3); c.clip(); c.translate(XX,YY); x.poly([(-230,-20+8*math.sin(t*2)),(230,-60-8*math.sin(t*2)),(230,240),(-230,240)],'cut',g); r=np.random.default_rng(9)
                for i in range(3): c.save(); c.rotate(i*2.09+t*1.1); x.rect(120,-12,110,24,'#8fa3ab',g); c.restore()
                for i in range(24): px,py=(r.random()-.5)*300+10*math.sin(t*1.5+i),r.random()*170-30+8*math.cos(t*1.3+i); s=20+r.random()*18; c.save(); c.translate(px,py); c.rotate(i+t*.3); x.rect(-s/2,-s/2,s,s,'#d6f0ff',.95*g,stroke='#8fc7e8',lw=2); c.restore()
                c.restore()
                for i in range(6): f0=(t*1.1+i/6)%1; s=26; x.rect(XX-60+i*22,YY-330+f0*180,s,s,'#d6f0ff',g*win(f0,0,1,.2),stroke='#8fc7e8',lw=2)
                x.text('Ice in the mix',XX,Y+572,42,'#d6f0ff',g,'c','b',sh=1)
        page('flat')(x,a,f)
    a=sg(t,b[5]-.1,.4)*(t<b[6]+.35)
    if a>0:
        def f():
            u=t-b[5]; L=q[5][1]-b[5]; k=1-ss((u-.6)/2.6); g=C.LinearGradient(0,0,W,0); g.add_color_stop_rgba(0,*hx('#e0a968'),.55); g.add_color_stop_rgba(1,*hx('#e0a968'),0); c.rectangle(0,0,W,H); c.set_source(g); c.fill(); sx,sy=330,330; x.circ(sx,sy,92,'steel')
            for i in range(12): an=i*math.pi/6+t*.25; x.line(sx+118*math.cos(an),sy+118*math.sin(an),sx+158*math.cos(an),sy+158*math.sin(an),'steel',9)
            x.text('Summer',sx,sy+232,46,'txt',1,'c','b',sh=1); thermo(x,770,680,430,mix(.2,.86,k),'#6fb4ff' if k<.4 else 'steel'); big(x,'45 °F',900,520,220,'#9fd8ff',sg(u,L*.62,.4)); x.text('Fresh concrete, leaving the plant',908,590,44,'txt',sg(u,L*.45),'l','b',sh=1)
            f0=(t*.12)%1; truck(x,1120+0*f0,800,17,load=False); 
            for i in range(9): x.circ(1066+i*15,722-6*math.sin(i*1.1),13,'cut')
            x.line(860,800,1690,800,'mut',4)
        page('flat')(x,a,f)
    a=sg(t,b[6]-.1,.4)
    if a>0:
        def f():
            u=t-b[6]; k=1-ss((u-1.6)/3.6); X,Y,w,h=130,170,980,640; P=[(X,Y),(X+w,Y),(X+w,Y+h),(X,Y+h)]; hot(x,P,mix(.40,1.,k),X+w/2,Y+h/2,640,edge=mix(.55,.6,k)); pts=[(X-60,Y+70)]; n=6; dy=(h-140)/(n-1)
            for i in range(n): yy=Y+70+i*dy; A,B=(X+70,X+w-70) if i%2==0 else (X+w-70,X+70); pts+=[(A,yy),(B,yy)]
            pts.append((X-60,Y+70+(n-1)*dy)) if n%2==0 else pts.append((X+w+60,Y+70+(n-1)*dy))
            d=[0]; [d.append(d[-1]+math.hypot(q1[0]-p1[0],q1[1]-p1[1])) for p1,q1 in zip(pts,pts[1:])]; T=d[-1]; g=ss(u/2.2)
            def at(s):
                for i in range(len(d)-1):
                    if s<=d[i+1]: f0=(s-d[i])/(d[i+1]-d[i]); return mix(pts[i][0],pts[i+1][0],f0),mix(pts[i][1],pts[i+1][1],f0)
                return pts[-1]
            N=150; Q=[at(T*i/N) for i in range(int(N*g)+1)]
            if len(Q)>1:
                x.poly(Q,None,stroke='#e9eef0',w=30,close=False)
                for i in range(len(Q)-1): x.line(*Q[i],*Q[i+1],mixc(hx('#58b0ff'),hx('#ffb14a'),i/N*k),18)
                for i in range(26): s=((i/26+t*.05)%1); 
                for i in range(26):
                    s=(i/26+t*.05)%1
                    if s<g: x.circ(*at(T*s),6,'txt')
            x.arrow(X-0+(-58),Y+70,X-6,Y+70,'txt',0.1,0); x.text('Cold water in',1160,Y+82,46,'#9fd0ff',sg(u,.6),'l','b',sh=1); x.text('Warm water out',1160,Y+h-54,46,'steel',sg(u,2.2),'l','b',sh=1); thermo(x,1230,600,260,mix(.2,.86,k),'cut' if k>.4 else '#6fb4ff')
        page('flat')(x,a,f)
    gauge(x,'whole',a=1-win(t,b[4]-.1,b[5],.3)*0)

# 8 ---------------------------------------------------------------
import eng2
_UP=eng2._up
def eiffel(x,X,Y,h,col,a):
    c=x.c; w=h*.38; L=[(X-w/2,Y),(X-w*.2,Y-h*.3),(X-w*.075,Y-h*.62),(X-w*.018,Y-h*.93)]; R=[(2*X-p[0],p[1]) for p in L]
    c.move_to(*L[0]); c.curve_to(X-w*.33,Y-h*.13,X-w*.23,Y-h*.24,*L[1]); c.curve_to(X-w*.14,Y-h*.42,X-w*.1,Y-h*.5,*L[2]); c.line_to(*L[3]); c.line_to(X,Y-h); c.line_to(*R[3]); c.line_to(*R[2]); c.curve_to(X+w*.1,Y-h*.5,X+w*.14,Y-h*.42,*R[1]); c.curve_to(X+w*.23,Y-h*.24,X+w*.33,Y-h*.13,*R[0]); c.line_to(X+w*.3,Y); c.curve_to(X+w*.24,Y-h*.13,X-w*.24,Y-h*.13,X-w*.3,Y); c.close_path(); x.col(col,.55*a); c.fill_preserve(); x.col(col,a); c.set_line_width(2.5); c.stroke()
    for f,g in ((.17,.62),(.33,.42),(.86,.10)): x.rect(X-w*g/2,Y-h*f-3,w*g,6,col,a)
RV=np.random.default_rng(5).random(400)
def rising(prog): return lambda m: round(cl(4+262*prog*(.72+.5*RV[int(m/21)+100])-46*abs(m)/1155*(1-prog),4,185)/6)*6 if prog<.995 else 185.
def site(x,cam,t,prog,kind='dusk',cranes=True):
    """the dam under construction in the drained riverbed"""
    skyback(x,cam,kind); land(x,cam,_UP,TAIL,kind); water(x,cam,TAIL,420,9000,-6000,6000,kind,t); p3(x,cam,[(-1100,420,60),(1100,420,60),(1100,400,40),(-1100,400,40)],'#8b7a68'); p3(x,cam,[(-1300,400,40),(1300,400,40),(1300,0,30),(-1300,0,30)],'#6b5238')
    f=rising(prog); dam(x,cam,tops=f,t=t); p3(x,cam,[(-1300,-118,24),(1300,-118,24),(1300,-520,34),(-1300,-520,34)],'#6b5238'); water(x,cam,TAIL,-560,-4200,-6000,6000,kind,t); p3(x,cam,[(-1100,-520,34),(1100,-520,34),(1100,-560,70),(-1100,-560,70)],'#8b7a68'); land(x,cam,eng2._dn,TAIL,kind)
    if cranes:
        for i,X in enumerate((-420,-250,-85,85,250,420)): towerbelt3(x,cam,X,-125,f(X),t+i)
def towerbelt3(x,cam,X,Y,h,t):
    top=max(h+70,120); w=max(1.2,2.2*cam.sc((X,Y,100))); l3(x,cam,(X,Y,30),(X,Y,top),'steel',w); an=.6*math.sin(t*.35)+1.57; dx,dy=math.cos(an),math.sin(an); l3(x,cam,(X,Y,top+16),(X+95*dx,Y+95*dy,top-2),'steel',w*.55); l3(x,cam,(X,Y,top+16),(X-34*dx,Y-34*dy,top),'steel',w*.55); l3(x,cam,(X-36*dx,Y-36*dy,top-2),(X+100*dx,Y+100*dy,top-2),'steel',w*.8); l3(x,cam,(X,Y,top-26),(X+92*dx,Y+92*dy,top-34),'cut',w*.9); l3(x,cam,(X,Y,top),(X,Y,top+18),'steel',w); l3(x,cam,(X+92*dx,Y+92*dy,top-34),(X+92*dx,Y+92*dy,h),'#e9dcc6',w*.4)
def pour(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.3 or b[2]-.2<t<b[3]+.3 or t>b[4]-.3:
        if t<b[1]+.3: cam=Keys3([(0,-60,-60,90,-34,17,1150,960,540),(b[1]+.4,60,-60,90,-22,14,900,960,540)])(t); pr=mix(.12,.30,t/b[1])
        elif t<b[3]+.3: cam=Keys3([(b[2]-.3,0,-60,90,24,18,1500,1120,540),(b[3]+.4,0,-60,90,14,15,1350,1120,540)])(t); pr=mix(.34,.72,ss((t-b[2])/(b[3]-b[2])))
        else: cam=Keys3([(b[4]-.4,0,-60,100,-8,14,2100,960,540),(D,0,-60,100,-22,12,1750,960,540)])(t); pr=mix(.80,1.,ss((t-b[4]+.2)/1.8))
        if pr<.995: site(x,cam,t,pr)
        else: scene3(x,cam,t,lake=135.,spill=0.)
        if b[2]-.2<t<b[3]+.3:
            a=win(t,b[2],b[3]+.1,.35); k=eo((t-b[2]-1.)/2.6); big(x,'2000',120,300,150,a=a); big(x,f'≈ {7170000*k:,.0f}',120,440,120,'steel',a*sg(t,b[2]+.9)); x.text('cubic yards in one year: a record',124,498,44,'txt',a*sg(t,b[2]+2.4),'l','b',sh=1)
        if t>b[4]-.1: k=sg(t,b[4]+1.2,.5); big(x,'May 2006',120,270,130,a=k); x.text('Full height',124,332,54,'steel',k,'l','b',sh=1); A,B=cam.p1(-1130*eo((t-b[4]-1.6)/1.4),0,190),cam.p1(1130*eo((t-b[4]-1.6)/1.4),0,190); x.line(*A,*B,'cut',7,k)
    a=win(t,b[1]-.1,b[2]+.0,.35)
    if a>0:
        def f():
            paint(x,sky('dusk',900)); x.rect(0,800,W,H,'#6b5238'); x.line(0,800,W,800,'#e2c79a',4); S=6.2; TX=1330; u=t-b[1]; top=150
            for i,(X0,h) in enumerate(((80,46),(230,58),(380,40),(530,52),(680,34),(830,44),(980,28))):
                x.conc(X0,800-h*S,146,h*S,gap=14); 
                for j in range(1,int(h/7)+1): x.line(X0,800-j*7*S,X0+146,800-j*7*S,'txt',1.5,.35)
            for i in range(12): Y=800-i*54; [x.line(TX-24,Y,TX+24,Y-54,'steel',3),x.line(TX+24,Y,TX-24,Y-54,'steel',3)] if Y-54>top else None
            x.line(TX-26,800,TX-26,top,'steel',9); x.line(TX+26,800,TX+26,top,'steel',9); jy=212; ex=mix(560,330,.5+.5*math.sin(u*.7)); x.line(TX,top-36,ex-20,jy,'steel',4); x.line(TX,top-36,TX+230,jy,'steel',4); x.line(ex-40,jy,TX+250,jy,'steel',11); x.rect(TX+190,jy,64,60,'#8fa3ab'); x.line(TX,top,TX,top-40,'steel',9)
            A,B=(TX-30,470),(ex,330)
            for f0 in(.25,.62,.97): x.line(mix(A[0],B[0],f0),mix(A[1],B[1],f0),mix(A[0],B[0],f0),jy,'#dfe7ea',2.5)
            x.line(1690,640,TX-20,470,'#8fa3ab',22); x.line(*A,*B,'#8fa3ab',22)
            for i in range(30):
                f0=(i/30+t*.16)%1; P=(1690,632),(TX-20,460),(ex,320); s=f0*2.; p=(mix(P[0][0],P[1][0],s*1.),mix(P[0][1],P[1][1],s)) if s<1 else (mix(P[1][0],P[2][0],s-1),mix(P[1][1],P[2][1],s-1)); x.circ(p[0],p[1],10,'cut')
            i=int(cl((ex-80)//150,0,6)); hh=(46,58,40,52,34,44,28)[i]; Yb=800-hh*S; x.rect(ex-13,325,26,120,'#e9dcc6'); 
            for k in range(6): f0=(t*1.6+k/6)%1; x.circ(ex+6*math.sin(k*3),mix(445,Yb,f0),9,'cut')
            for X in(150,620,905): j=int((X-80)//150); human(x,X,800-(46,58,40,52,34,44,28)[j]*S,1.78*S*2.6)
            x.text('Tower belt',1395,342,56,'steel',sg(u,.9),'l','b',sh=1); x.text('6 of them, on site',1397,396,38,'txt',sg(u,1.3),'l','sb',sh=1)
            note(x,'People drawn larger')
        grp(x,a,f)
    a=win(t,b[3]-.05,b[4]-.05,.35)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x,.06); u=t-b[3]; L=q[3][1]-b[3]; k=eo((u-L*.30)/1.6); Sm=1.66; s=303.6*Sm; X,Y=430,796; S=s*k; d=S*.30
            x.line(100,Y,1690,Y,'mut',3)
            if k>0: x.poly([(X+S,Y),(X+S+d,Y-d*.6),(X+S+d,Y-S-d*.6),(X+S,Y-S)],'#a83c25'); x.poly([(X,Y-S),(X+d,Y-S-d*.6),(X+S+d,Y-S-d*.6),(X+S,Y-S)],'#ff9b82'); x.conc(X,Y-S,S,S,gap=18)
            g=sg(u,L*.62,.6); eiffel(x,1390,Y,330*Sm,'steel',g); x.text('Eiffel Tower',1390,Y+38,32,'steel',g,'c','sb'); x.dim(X-30,Y,X-30,Y-s,'≈ 1,000 ft',sg(u,L*.72),size=50,al='r',off=22); 
            kk=eo((u-.3)/1.6); big(x,f'{36*kk:.0f} million',X+30 if k>.3 else 120,Y-s+100 if k>.3 else 420,92 if k>.3 else 190,'ink' if False else 'txt',sg(u,.2)); x.text('cubic yards of concrete',X+32 if k>.3 else 126,Y-s+150 if k>.3 else 490,42 if k>.3 else 60,'txt',sg(u,.5),'l','b',sh=1); human(x,1120,Y,1.78*Sm*2,a=0)
        grp(x,a,f)
    gauge(x,'whole')

# 9 ---------------------------------------------------------------
UPP=[(0,99),(0,150),(-5,158),(-14,157),(-27,146),(-58,98)]
LOW=[(0,4),(0,90),(-62,88),(-84,79),(-96,78),(-106,83),(-108,60),(-115,4)]
def spillsec(x,V,a=1.,gap=14):
    x.poly(V([(0,150),(0,185),(-18,185),(-18,165),(-27,146),(-14,157),(-5,158)]),'cut',.30*a); x.poly(V([(0,150),(0,185),(-18,185),(-18,165),(-27,146)]),None,stroke='cut',w=2.5,sa=.8*a); cpoly(x,V(UPP),a,gap); cpoly(x,V(LOW),a,gap)
def flowband(x,P,w,t,a=1.,col='#e4f1f4',n=26,sp=.5):
    """moving water along a path of points; w is a width per point"""
    P=np.array(P,float); d=np.gradient(P,axis=0); d/=np.maximum(1e-6,np.hypot(d[:,0],d[:,1]))[:,None]; N=np.stack([-d[:,1],d[:,0]],1); w=np.array(w,float)[:,None]; L=P+N*w/2; R=P-N*w/2; x.poly(list(map(tuple,L))+list(map(tuple,R[::-1])),col,.86*a); r=np.random.default_rng(5); m=len(P)-1
    for i in range(n):
        f=(r.random()+t*sp*(.8+.4*r.random()))%1; u=(r.random()-.5)*.8; k=f*m; j=min(int(k),m-1); g=k-j; q=P[j]*(1-g)+P[j+1]*g+N[j]*w[j]*u; e=q+d[j]*(22+16*r.random()); x.line(q[0],q[1],e[0],e[1],'#6fb4e6',3,.8*a*win(f,0,1,.12))
def jetpath(X0,Y0,S,v=33.,an=.5,zdrop=17.,n=24):
    vx,vz=v*math.cos(an),v*math.sin(an); T=(vz+math.sqrt(vz*vz+2*9.81*zdrop))/9.81; return [(X0+vx*s*S,Y0-(vz*s-4.905*s*s)*S) for s in np.linspace(0,T,n)]
def spray(x,X,Y,t,a=1.,s=1.,seed=1):
    r=np.random.default_rng(seed)
    for i in range(16): f=(r.random()+t*.9)%1; x.circ(X+(r.random()-.5)*150*s,Y-f*70*s,(6+20*f)*s,'#eef6f7',.34*a*(1-f))
def gates(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if b[1]-.1<t<b[2]+.35:
        cam=Keys3([(b[1]-.2,0,-60,110,-16,9,760,960,520),(b[2]+.4,0,-60,110,6,8,700,960,520)])(t); scene3(x,cam,t,spill=ss((t-b[1])/1.6)); k=eo((t-b[1]-.7)/1.3); A,B=cam.p1(mix(0,-241,k),-18,200),cam.p1(mix(0,241,k),-18,200); x.line(*A,*B,'txt',5); [x.line(p[0],p[1]-14,p[0],p[1]+14,'txt',5) for p in(A,B)]; big(x,'almost 1,600 ft',(A[0]+B[0])/2,min(A[1],B[1])-52,110,a=sg(t,b[1]+1.3),al='c')
    a=1-sg(t,b[1]-.2,.35)
    if a>0:
        def f():
            L=q[0][1]-b[0]; paint(x,sky('flat')); grid(x); S=3.25; Xd,Yd=720,742; V=sec(Xd,Yd,S); rockbed(x,Yd,700,0,W); rise=ss((t-b[0]-L*.35)/2.0); over=sg(t,b[0]+L*.66,.9); z=mix(163,189,rise); lv=V([(0,z)])[0][1]; x.rect(0,lv,Xd,Yd-lv,'#3d8fe0'); waves(x,0,Xd,lv,t); er=ss((t-b[0]-L*.80)/2.2); tl=V([(0,30)])[0][1]; X1=Xd+115*S
            if er>0: x.poly([(X1-46*er,Yd),(X1+20,Yd+66*er),(X1+100,Yd+78*er),(X1+210,Yd)],'#3d8fe0')
            x.rect(X1-110,tl,W,Yd-tl,'#3d8fe0'); cpoly(x,V(PROF))
            if er>0: x.poly([(X1-46*er,Yd),(X1+20,Yd+66*er),(X1+100,Yd+78*er),(X1+210,Yd)],None,stroke='cut',w=6,sa=er)
            if over>0: P=V([(26,188),(6,188),(-18,187),(-30,158),(-60,108),(-95,49),(-118,20)]); n=max(2,int(len(P)*over+.9)); flowband(x,smooth2(P[:n]),[24]*len(smooth2(P[:n])),t,n=40,sp=.9); spray(x,X1+20,tl+10,t,over,1.4)
            x.text('Lake',90,Yd-300,52,'txt',1,'l','b',sh=1); x.text('Over the top',1230,250,64,'cut',over,'l','b',sh=1); x.text('and it digs at the base',1232,308,44,'txt',er,'l','sb',sh=1); x.lab(X1+90,Yd+50,1330,600,'Washed out',er,size=46,col='cut')
        grp(x,a,f)
    a=sg(t,b[2]-.1,.4)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); S=3.25; z0=ss((t-b[3]+.4)/1.4); Xd,Yd=mix(620,470,z0),742; V=sec(Xd,Yd,S); rockbed(x,Yd,700,0,W); L4=q[4][1]-b[4]; L6=q[6][1]-b[6]
            lz=170.; 
            if t>b[4]-.6: lz=mix(170,147,ss((t-b[4]+.6)/1.)); lz=mix(lz,161,ss((t-b[4]-L4*.36)/(b[6]-b[4]-L4*.36)))
            if t>b[6]-.2: lz=mix(lz,175,ss((t-b[6]+.2)/.8)); lz=mix(lz,145,ss((t-b[6]-L6*.42)/1.7))
            lv=V([(0,lz)])[0][1]; tl=V([(0,66)])[0][1]; mud=sg(t,b[6]+.2,1.2); wc=mixc(hx('#3d8fe0'),hx('#a47a4a'),.75*mud); x.rect(0,lv,Xd,Yd-lv,wc); X1=Xd+108*S; x.rect(X1-14,tl,W,Yd-tl,wc); waves(x,0,Xd,lv,t); 
            on=sg(t,b[3]-.2,.6); P=V([(20,94.5),(0,94.5),(-40,93.5),(-62,92),(-84,83.5),(-96,82.5),(-106,87)])
            if on>0: 
                J=jetpath(*P[-1],S,34,.52,27); T=np.concatenate([smooth2(P),np.array(J)[1:]]); n=max(3,int(len(T)*ss((t-b[3]+.2)/1.5))); T=T[:n]; w=[26]*min(n,len(smooth2(P)))+[26+3.2*i for i in range(max(0,n-len(smooth2(P))))]; flowband(x,T,w,t,col=mixc(hx('#e4f1f4'),hx('#c9a677'),.7*mud),n=70,sp=.55); 
                if n>=len(smooth2(P))+20: spray(x,J[-1][0]-14,tl+6,t,1,1.8)
                x.rect(X1-14,tl,W,Yd-tl,wc)
            waves(x,X1,W,tl,t)
            spillsec(x,V)
            if on<=0: x.poly(V([(0,99),(0,90),(-60,88.4),(-56,98)]),'#3d8fe0',.0)
            # gates
            gz=ss((t-b[2]-1.)/1.); x.poly(V([(-6,158),(-3,158),(-3,177),(-6,177)]),'steel'); x.poly(V([(-58,87.6),(-61,87.6),(-61,mix(98,98+8*on,1)),(-58,mix(98,98+8*on,1))]) if on<.5 else V([(-57,98),(-60,96),(-60,106),(-57,108)]),'steel')
            L2=q[2][1]-b[2]; a2=win(t,b[2]+.2,b[3]-.3,.4)
            if a2>0:
                x.lab(V([(-4,168)])[0][0],V([(0,168)])[0][1],1090,196,'Gates at the crest',sg(t,b[2]+L2*.34),size=46,a=a2,col='steel'); x.lab(V([(-30,94)])[0][0],V([(0,94)])[0][1],1090,330,'23 deep tunnels',sg(t,b[2]+L2*.52),size=46,a=a2); g=sg(t,b[2]+L2*.72,.5)*a2; s=22.; X0,Y0=1200,700
                panel(x,1110,376,540,356,.9,g); x.rect(X0,Y0-9*s,7*s,9*s,'#14222a',g,stroke='cut',lw=8); x.rect(X0+4,Y0-4*s,7*s-8,4*s-4,'#3d8fe0',.0); human(x,X0+3.5*s,Y0-5,1.78*s,a=g); x.dim(X0,Y0-9*s-26,X0+7*s,Y0-9*s-26,'23 ft',g,size=40,a=g); x.dim(X0+7*s+34,Y0,X0+7*s+34,Y0-9*s,'30 ft',g,size=40,a=g)
            a3=win(t,b[3]+.1,b[4]-.3,.4); L3=q[3][1]-b[3]
            if a3>0:
                x.text('Highway speed',760,250,64,'txt',a3*sg(t,b[3]+.9),'l','b',sh=1); p=V([(-100,80)])[0]; x.lab(p[0],p[1],p[0]-40,Yd+88,'Curved lip',sg(t,b[3]+L3*.42),size=44,a=a3,col='steel'); g=sg(t,b[3]+L3*.74,.6)*a3; J=jetpath(*P[-1],S,34,.52,20); x.dim(X1+10,tl+52,J[-1][0],tl+52,'',g,a=g); x.text('far from the dam',(X1+J[-1][0])/2+10,tl+104,42,'good',g,'c','b',sh=1)
            a4=win(t,b[4]+.1,b[6]-.2,.4)
            if a4>0:
                i1=sg(t,b[4]+L4*.44,.5); i2=sg(t,b[4]+L4*.80,.5); y=lv+110; big(x,'July 2010',700,240,96,a=a4*sg(t,b[4]+L4*.24)); x.arrow(60,y,330,y,'txt',46,a4*i1); big(x,'≈ 18 million',72,y+172,84,a=a4*i1); x.text('gallons a second, in',74,y+218,36,'txt',a4*i1,'l','sb',sh=1); x.arrow(1210,tl-190,1400,tl-190,'txt',26,a4*i2); big(x,'≈ 10 million',1130,tl-300,84,a=a4*i2); x.text('gallons a second, out',1132,tl-258,36,'txt',a4*i2,'l','sb',sh=1); g=sg(t,b[5]-.1,.4); yb=V([(0,147)])[0][1]; x.rect(0,lv,Xd,yb-lv,'steel',.75*a4*g); x.text('Caught in the lake',72,lv-28,48,'steel',a4*g,'l','b',sh=1)
            a5=sg(t,b[6]+.2,.4)
            if a5>0:
                r=np.random.default_rng(7)
                for i in range(130): f0=(r.random()+t*.05)%1; X=f0*Xd; Y=lv+14+(1-(1-r.random())**2)*(Yd-lv-20); Y=mix(Y,V([(0,94)])[0][1]+(r.random()-.5)*24,ss((f0-.72)/.28)); x.circ(X,Y,3+3*r.random(),'#5c3f22',.8*a5)
                g=sg(t,b[6]+L6*.45,.6); yt=V([(0,175)])[0][1]; x.line(0,yt,Xd,yt,'txt',3,g,dash=[14,10]); x.dim(76,yt,76,V([(0,145)])[0][1],'up to 100 ft lower',sg(t,b[6]+L6*.52,.8),size=42,a=g); x.text('Muddy water runs through',1010,270,54,'#e6c394',sg(t,b[6]+L6*.72),'l','b',sh=1)
        grp(x,a,f)
    gauge(x,'spillway' if t>b[1]-.2 else 'whole')
def smooth2(P,n=6): 
    P=np.array(P,float)
    if len(P)<3: return P
    i=np.arange(len(P)); u=np.linspace(0,len(P)-1,(len(P)-1)*n+1); return np.stack([PchipInterpolator(i,P[:,k])(u) for k in(0,1)],1)

# 10 --------------------------------------------------------------
PEN=[(8,113),(-10,113),(-24,110),(-37,100),(-58,75),(-72,62),(-88,57),(-112,57)]
def powersec(x,V,S,t,a=1.,flow=1.,spin=1.):
    """dam and powerhouse cut along one pipe"""
    lv=V([(0,175)])[0][1]; tl=V([(0,66)])[0][1]; Xd=V([(0,0)])[0][0]; Yd=V([(0,4)])[0][1]; x.rect(0,lv,Xd,Yd-lv,'#3d8fe0',a); X9=V([(-176,0)])[0][0]; x.rect(X9,tl,W-X9,Yd-tl,'#3d8fe0',a); waves(x,0,Xd,lv,t,a=a); cpoly(x,V(PROF),a)
    # powerhouse
    cpoly(x,V([(-100,4),(-100,66),(-176,66),(-176,4)]),a); x.poly(V([(-108,66),(-108,118),(-114,124),(-170,124),(-176,118),(-176,66)]),'inner',a)
    for P,wd in (([(-108,66),(-108,118),(-114,124),(-170,124),(-176,118),(-176,66)],3.),([(-108,82),(-122,82)],2.),([(-154,82),(-176,82)],2.)): x.poly(V(P),None,stroke='cut',w=wd*S,sa=a,close=False)
    x.poly(V([(-111,108),(-173,108)]),None,stroke='steel',w=2.2*S,sa=a,close=False); X0=V([(-150+18*math.sin(t*.5),0)])[0][0]; x.rect(X0-5*S,V([(0,112)])[0][1],10*S,3*S,'steel',a)
    # pipe and draft tube
    P=smooth2(V(PEN)); x.poly(list(map(tuple,P)),None,stroke='#dfe7ea',w=15.5*S,close=False,sa=a); x.poly(list(map(tuple,P)),None,stroke='#2f86d8',w=12.4*S,close=False,sa=a); dr=smooth2(V([(-137,54),(-137,42),(-141,34),(-152,32),(-178,36),(-200,41)])); x.poly(list(map(tuple,dr)),None,stroke='#dfe7ea',w=14*S,close=False,sa=a); x.poly(list(map(tuple,dr)),None,stroke='#2f86d8',w=11.4*S,close=False,sa=a)
    if flow>0:
        r=np.random.default_rng(4)
        for Q,n,ww in((P,34,10.5),(dr,20,9.)):
            for i in range(n): f=(r.random()+t*.42)%1; k=f*(len(Q)-1); j=min(int(k),len(Q)-2); p=mix(Q[j],Q[j+1],k-j); e=Q[j+1]-Q[j]; e=e/max(1e-6,math.hypot(*e)); nn=np.array([-e[1],e[0]])*(r.random()-.5)*ww*S; p=p+nn; x.line(p[0],p[1],p[0]+e[0]*26,p[1]+e[1]*26,'#d6ecff',3,.85*a*flow*win(f,0,1,.12))
    unit(x,V,S,t*spin,a)
def unit(x,V,S,t,a=1.):
    """turbine, shaft and generator on the axis y = -137"""
    ax=-137; Xc=V([(ax,0)])[0][0]; Y=lambda z:V([(0,z)])[0][1]
    for y,rr in((ax+13,6.4),(ax-12,5.)): x.circ(V([(y,0)])[0][0],Y(57),(rr+1.2)*S,'#dfe7ea',a); x.circ(V([(y,0)])[0][0],Y(57),rr*S,'#2f86d8',a); [x.circ(V([(y,0)])[0][0]+rr*.55*S*math.cos(t*3+i*2.1),Y(57)+rr*.55*S*math.sin(t*3+i*2.1),max(2,.5*S),'#d6ecff',.9*a) for i in range(3)]
    x.rect(Xc-7*S,Y(61.5),14*S,9*S,'#2f86d8',a); x.poly([(Xc-5*S,Y(61)),(Xc+5*S,Y(61)),(Xc+4.2*S,Y(55.5)),(Xc+5.*S,Y(53)),(Xc-5.*S,Y(53)),(Xc-4.2*S,Y(55.5))],'steel',a,stroke='ink',w=1.5)
    for i in range(9): u=math.sin(t*7.85+i*2*math.pi/9); v=math.cos(t*7.85+i*2*math.pi/9); x.line(Xc+u*4.8*S,Y(60.6),Xc+(u*.8+.18*v)*5*S,Y(53.4),'ink',max(1.5,.35*S),a*(.75 if v>0 else .25))
    x.rect(Xc-1.1*S,Y(78),2.2*S,17*S,'#e9eef0',a); 
    for sg0 in(-1,1): x.rect(Xc+sg0*9.4*S-(1.3*S if sg0<0 else 0)-(.0),Y(77.5),1.6*S,4.6*S,'#d98a3a',a); [x.rect(Xc+sg0*9.4*S-(1.3*S if sg0<0 else 0),Y(77.5-.9*k),1.6*S,.35*S,'#8a4f1c',a) for k in range(5)]
    x.rect(Xc-9*S,Y(76.6),18*S,1.*S,'#8fa3ab',a)
    for i in range(20):
        an=t*7.85+i*2*math.pi/20; u,v=math.sin(an),math.cos(an)
        if v>0: x.rect(Xc+u*8.6*S-.5*S,Y(77.4),1.*S*max(.25,v),4.2*S,'cut' if i%2 else 'glass',a)
    x.rect(Xc-11.4*S,Y(79.6),22.8*S,1.1*S,'#c9d3d6',a)
def power(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; L=[e-s for s,e in q]
    if t<b[1]+.35:
        m=b[0]+L[0]*.72; cam=Keys3([(0,0,-90,100,-20,12,2100,960,540),(m-1.2,120,-90,100,-8,11,1900,960,540),(m+1.5,560,-90,85,58,7,430,930,500),(b[1]+.4,560,-90,85,66,6,400,930,500)])(t); cut=None if t<m-.6 else mix(-1150,560,ss((t-m+.6)/1.7)); scene3(x,cam,t,cut=cut)
        a=win(t,b[0]+.3,m-.5,.4); n=int(32*eo((t-b[0]-L[0]*.25)/1.4)); big(x,str(n),120,320,190,'steel',a*sg(t,b[0]+L[0]*.25)); x.text('main turbines',330,312,60,'txt',a*sg(t,b[0]+L[0]*.42),'l','b',sh=1)
        for (u,v),n0,st in ((PWL,'14',.02),(PWR,'12',.12)): A,B=cam.p1(u,-150,140),cam.p1(v,-150,140); g=a*sg(t,b[0]+L[0]*st+.2); x.line(*A,*B,'steel',7,g); x.text(n0,(A[0]+B[0])/2,(A[1]+B[1])/2-24,60,'steel',g,'c','an',sh=1)
        A=cam.p1(-1000,120,150); x.text('+ 6 underground',126,392,44,'txt',a*sg(t,b[0]+L[0]*.16),'l','sb',sh=1)
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); S=3.6; Xd,Yd=420,788; V=sec(Xd,Yd,S); rockbed(x,Yd,500,0,W); powersec(x,V,S,t,flow=1); u=t-b[1]; f0=ss((u-.2)/2.6); P=smooth2(V(PEN)); k=f0*(len(P)-1); j=min(int(k),len(P)-2); p=mix(P[j],P[j+1],k-j); x.circ(p[0],p[1],30,None,stroke='steel',w=8,a=win(f0,0,1.01,.08)); X0,Y0,s=1300,290,12.4; g=sg(u,.7,.5); panel(x,1120,130,430,330,.92,g); x.circ(X0,Y0,6.2*s+12,'#dfe7ea',g); x.circ(X0,Y0,6.2*s,'inner',g); human(x,X0,Y0+6*s,1.78*s,a=g); x.dim(X0-6.2*s,Y0+6.2*s+38,X0+6.2*s,Y0+6.2*s+38,'',g,a=g); x.text('40 ft',X0+6.2*s+30,Y0+6.2*s+50,46,'txt',g,'l','b',sh=1); x.text('One pipe',1144,186,36,'mut',g,'l','sb')
            x.lab(V([(-50,85)])[0][0],V([(-50,85)])[0][1],760,250,'Steel pipe',sg(u,.6),size=46)
        grp(x,a,f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); u=t-b[2]; X0,Y0=960,500; R0=150; sp=lambda th:R0+34+mix(150,18,th/(2*math.pi)); T=np.linspace(0,2*math.pi*.985,90); c0=lambda th,r0:(X0+r0*math.sin(th),Y0+r0*math.cos(th))
            out=[c0(th,sp(th)) for th in T]; inn=[c0(th,R0+30) for th in T]; X9=60; pipe=[(X9,out[0][1]),out[0],inn[0],(X9,inn[0][1])]; x.poly(pipe,'#2f86d8'); [x.line(p[0],p[1],u_[0],u_[1],'#dfe7ea',12) for p,u_ in((pipe[0],pipe[1]),(pipe[2],pipe[3]))]; x.poly(out+inn[::-1],'#2f86d8'); x.poly(out,None,stroke='#dfe7ea',w=12,close=False); x.circ(X0,Y0,R0+32,'#2f86d8'); None
            r=np.random.default_rng(3); g=ss(u/1.6)
            for i in range(120):
                f0=(r.random()+t*.22)%1; w=r.random()
                if f0<.34: k=f0/.34; X=mix(X9,X0,k); Y=mix(inn[0][1],out[0][1],w); q0=(X,Y); q1=(X+30,Y)
                else: th=(f0-.34)/.66*2*math.pi*.93; rr=mix(R0+30,sp(th)-8,w)-0; rr=mix(rr,R0+10,ss((f0-.8)/.2)); q0=c0(th,rr); q1=c0(th+.09,rr)
                if f0<g*1.05: x.line(*q0,*q1,'#d6ecff',3.5,.9*win(f0,0,1,.06))
            for i in range(20): th=i*math.pi/10; p,q0=c0(th,R0+24),c0(th+.20,R0+2); x.line(*p,*q0,'txt',7)
            for i in range(20):
                th=i*math.pi/10+.1; g2=sg(u,2.0+.03*i,.4)
                if g2>0 and i%2==0: A,B=c0(th-.22,R0+66),c0(th+.02,R0+16); x.arrow(*A,*B,'steel',9,g2)
            wheel(x,X0,Y0,R0-6,-t*2.4)
            x.text('Seen from above',96,Y0-250,34,'mut',1,'l','m',sh=1); x.text('Even push, all the way around',1230,250,40,'steel',sg(u,2.6),'l','b',sh=1) if False else x.text('Pushed evenly',1290,770,50,'steel',sg(u,2.6),'l','b',sh=1); x.text('from every side',1292,820,40,'txt',sg(u,3.),'l','sb',sh=1); x.text('Water in',96,out[0][1]+62,46,'txt',sg(u,.3),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); u=t-b[3]; S=54.; X0,Y0=640,800; x.line(100,Y0,1690,Y0,'mut',4); runner(x,X0,Y0,S,t*7.85*.55); human(x,X0+5.4*S+90,Y0,1.78*S); k=sg(u,.5,.9); x.dim(X0-5*S,Y0-6.2*S-30,X0+5*S,Y0-6.2*S-30,'more than 30 ft',k,size=54); n=int(75*eo((u-L[3]*.55)/1.4)); big(x,str(n),1200,470,230,'steel',sg(u,L[3]*.55,.4)); x.text('turns a minute',1206,540,52,'txt',sg(u,L[3]*.62),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); u=t-b[4]; g=sg(u,L[4]*.30,.5); k=eo((u-L[4]*.42)/1.8); big(x,f'≈ {250000*k:,.0f}',120,340,190,'#9fd0ff',sg(u,L[4]*.40)); x.text('gallons a second, through one turbine',126,410,50,'txt',sg(u,L[4]*.5),'l','b',sh=1)
            P=3.; f0=((u-.3)%P)/P; x.poly([(150,560),(870,560),(870,700),(150,740)],'#22394a',g,stroke='#dfe7ea',w=6); d=1-f0; yb=lambda X:mix(740,700,(X-150)/720); x.poly([(156,mix(736,572,d)),(864,mix(696,572,d)),(864,697),(156,736)],'#3d8fe0',g*.95); 
            for i in range(7): x.line(156,572+i*0,864,572,'txt',0.1,0)
            human(x,96,560+190,60,a=0); x.text('An Olympic pool, about every 3 seconds',150,810,40,'txt',sg(u,L[4]*.72),'l','b',sh=1); S=33.; X0,Y0=1330,800; runner(x,X0,Y0-60,S,t*4.3); x.line(1100,Y0-60,1590,Y0-60,'mut',4); 
            for i in range(12): f1=(t*1.1+i/12)%1; X=mix(880,X0-5.2*S,f1); Y=mix(690,Y0-200,f1**.6)-90*math.sin(f1*math.pi); x.circ(X,Y,13,'#3d8fe0',g*win(f1,0,1,.15))
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)*(t<b[6]+.35)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); u=t-b[5]; S=17.; V0=sec(0,0,S); Xc=640; Yb=780; V=lambda P:[(X-V0([(-137,0)])[0][0]+Xc,Y-V0([(0,49)])[0][1]+Yb) for X,Y in V0(P)]
            x.rect(120,V([(0,70.5)])[0][1],1040,26,'cut'); x.hatch([(120,V([(0,70.5)])[0][1]),(1160,V([(0,70.5)])[0][1]),(1160,V([(0,70.5)])[0][1]+26),(120,V([(0,70.5)])[0][1]+26)],a=.5); x.rect(Xc-7*S,V([(0,53)])[0][1],14*S,4*S,'#2f86d8'); unit(x,V,S,t*.6); 
            pp=lambda y,z:V([(y,z)])[0]; X1,Y1=pp(-127,75); g=sg(u,L[5]*.62,.5); w=ss((u-L[5]*.62)/1.2); path=[(Xc+11*S,Y1),(1010,Y1),(1010,170),(1660,170)]; x.poly(path,None,stroke='#8fa3ab',w=6,close=False,sa=g)
            for i in range(14):
                f0=(i/14+t*.5)%1; d=[0]; [d.append(d[-1]+math.hypot(q1[0]-p1[0],q1[1]-p1[1])) for p1,q1 in zip(path,path[1:])]; s=f0*d[-1]; j=max(k for k in range(3) if d[k]<=s); p=mix(np.array(path[j]),np.array(path[j+1]),(s-d[j])/(d[j+1]-d[j])); x.circ(p[0],p[1],8,'steel',g)
            x.lab(Xc+1.*S,pp(0,66)[1],1200,pp(0,66)[1]+62,'Shaft',sg(u,.3),size=46); x.lab(Xc+5*S,pp(0,75)[1]+4,1200,pp(0,75)[1]+76,'Spinning magnets',sg(u,L[5]*.22),size=46,col='cut'); x.lab(Xc+10*S,pp(0,76.6)[1],1200,pp(0,76.6)[1]+20,'Copper coils',sg(u,L[5]*.40),size=46,col='#e8a050'); x.lab(Xc+4*S,pp(0,56)[1],1200,pp(0,56)[1]+10,'Turbine wheel',sg(u,.6),size=46,col='steel'); x.text('Electricity',1240,232,54,'steel',g,'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[6]-.1,.4)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); u=t-b[6]; Y0=780; x.line(120,Y0,1150,Y0,'txt',3)
            for X,v,n1,n2,col,st in((300,103,'Itaipu, 2016','Old record','#8fa3ab',L[6]*.60),(760,112,'Three Gorges, 2020','New record','cut',.5)):
                k=eo((u-st)/1.3); g=sg(u,st-.1,.4); h=v*4.6*k; x.rect(X,Y0-h,230,h,col,g); x.hatch([(X,Y0-h),(X+230,Y0-h),(X+230,Y0),(X,Y0)],'ink',a=.22*g) if h>6 else 0; big(x,f'{v*k:.0f}',X+115,Y0-h-24,110,a=g,al='c'); x.text(n1,X+115,Y0+48,38,'txt',g,'c','b',sh=1)
            x.text('billion',1200,420,70,'txt',sg(u,.9),'l','b',sh=1); x.text('kilowatt-hours in one year',1202,474,38,'txt',sg(u,1.1),'l','sb',sh=1); x.text('Hydropower record, as of 2020',1202,580,34,'steel',sg(u,L[6]*.72),'l','sb',sh=1)
        grp(x,a,f)
    gauge(x,'power' if t<b[1]-.8 else 'left',a=1-sg(t,b[6]-.2,.4))
def wheel(x,X,Y,R,an):
    x.circ(X,Y,R,'steel',1,stroke='ink',w=4); c=x.c
    for i in range(13):
        a0=an+i*2*math.pi/13; c.move_to(X+R*.22*math.cos(a0),Y+R*.22*math.sin(a0)); c.curve_to(X+R*.5*math.cos(a0+.25),Y+R*.5*math.sin(a0+.25),X+R*.75*math.cos(a0+.32),Y+R*.75*math.sin(a0+.32),X+R*.97*math.cos(a0+.18),Y+R*.97*math.sin(a0+.18)); x.col('ink',.85); c.set_line_width(8); c.stroke()
    x.circ(X,Y,R*.24,'#e9eef0',1,stroke='ink',w=3)
def runner(x,X,Y,S,an):
    """Francis wheel from the side, 10 m across; Y is the bottom"""
    top=[(X-4.2*S,Y-5.6*S),(X+4.2*S,Y-5.6*S),(X+4.4*S,Y-5.0*S),(X-4.4*S,Y-5.0*S)]; c=x.c
    prof=lambda k:mix(4.4,5.,k**1.5)-0.9*math.sin(math.pi*k)*.55
    E=[(X+prof(i/14)*S,Y-(5.-4.3*i/14)*S) for i in range(15)]; F=[(2*X-p[0],p[1]) for p in E]; x.poly(E+F[::-1],'#8a6a22')
    c.save(); c.move_to(*E[0]); [c.line_to(*p) for p in (E+F[::-1])[1:]]; c.close_path(); c.clip()
    for i in range(14):
        a0=an+i*2*math.pi/14
        if math.cos(a0+.3)<-.15: continue
        L=[]; R=[]
        for j in range(15):
            k=j/14; th=a0+.95*k; rr=prof(k)*S; yy=Y-(5.-4.3*k)*S; L.append((X+rr*math.sin(th),yy)); R.append((X+rr*math.sin(th+.24),yy))
        lit=cl(.45+.55*math.cos(a0+.4)); x.poly(L+R[::-1],mixc(hx('#a47a22'),hx('#ffdf8a'),lit),1,stroke='ink',w=2)
    c.restore(); x.poly(top,'steel',1,stroke='ink',w=2.5); x.rect(X-5.05*S,Y-.85*S,10.1*S,.85*S,'steel',1,stroke='ink',lw=2.5,r=.2*S); x.rect(X-1.2*S,Y-6.3*S,2.4*S,.75*S,'#e9eef0',1,stroke='ink',lw=2)

# 11 --------------------------------------------------------------
LV=[175-21.8*i for i in range(6)]; LY=[700-280*i for i in range(6)]
def ship3(x,cam,x0,x1,y,z,L=128.,a=1.):
    """river ship along y, bow upstream"""
    q=lambda u,v:(y+u*L,z+v); ext(x,cam,[q(-.5,-3),q(.46,-3),q(.5,3.5),q(-.5,3.5)],x0,x1,col=lambda ny,nz:C_('#1c3644','#7fa0aa',cl(.45+.4*nz)),a=a)
    for i in range(7): ext(x,cam,[q(-.24+i*.095,3.5),q(-.155+i*.095,3.5),q(-.155+i*.095,9.5 if i%3 else 14),q(-.24+i*.095,9.5 if i%3 else 14)],x0+1.5,x1-1.5,col=lambda ny,nz,c=['cut','steel','glass','#8fa3ab'][(i*5)%4]:mixc(P.get(c) or hx(c),(0,0,0),.28-.28*cl(nz)),a=a)
    ext(x,cam,[q(-.47,3.5),q(-.33,3.5),q(-.33,18),q(-.47,18)],x0+1,x1-1,col=lambda ny,nz:C_('#8a7f6c','#fff4e2',cl(.5+.5*nz)),a=a)
def lockcut(x,cam,t,levels,ships=()):
    """five locks cut open along the near lane"""
    skyback(x,cam); Hh=lambda y:206+92*math.exp(-((y-60)/430)**2)+10*math.sin(y/90.); ys=np.arange(1500,-1501,-125.)
    q=lambda V,c,a=1.,**k:p3(x,cam,V,c,a,**k)
    for i in range(len(ys)-1):
        u,v=ys[i],ys[i+1]; q([(168,u,Hh(u)),(168,v,Hh(v)),(1500,v,Hh(v)+190+60*math.sin(v/310)),(1500,u,Hh(u)+190+60*math.sin(u/310))],mixc(hx('#5b6650'),hx('#9c9468'),.45+.35*math.sin(u/170.)),stroke=mixc(hx('#5b6650'),hx('#9c9468'),.45+.35*math.sin(u/170.)),w=1.2)
    fl=lambda y:next((LV[k+1]-6 for k in range(5) if LY[k]>=y>LY[k+1]),145. if y>LY[0] else 58.)
    for u,v in zip(ys,ys[1:]):
        b0=fl((u+v)/2)-2
        for j,(x0,x1,c) in enumerate(((168,150,'#8d7a63'),(150,140,'#a08a70'),(140,128,'#7d6b56'))):
            f=lambda y,k:b0+(Hh(y)-b0)*k; k1,k0=1-j*.3,1-(j+1)*.3 if j<2 else 0; q([(x0,u,f(u,k1)),(x0,v,f(v,k1)),(x1,v,f(v,k0)),(x1,u,f(u,k0))],c)
    segs=[(1500,LY[0],175.,145.,180.)]+[(LY[k],LY[k+1],None,LV[k+1]-6,LV[k]+5) for k in range(5)]+[(LY[5],-1500,66.,58.,72.)]
    wl=lambda k,lane:175. if k==0 else 66. if k==6 else levels(k-1,lane)
    for lane,(x0,x1) in enumerate(((94,128),(0,34))):
        for k,(u,v,w,f,T) in enumerate(segs):
            z=wl(k,1-lane); q([(x1,u,T),(x1,v,T),(x1,v,z),(x1,u,z)],'#a9b0ab' if lane==0 else '#c2c6bd'); q([(x0,u,z),(x1,u,z),(x1,v,z),(x0,v,z)],'#3f86b8')
            for i in range(5): X=x0+4+i*6.4; yy=v+((i*83+k*47)%200)+20*math.sin(t*.6+i); l3(x,cam,(X,yy,z),(X,yy+44,z),'#cfe8ff',1.8,.5)
            if 1<=k<=5 or k==6: g0=u; q([(x0,g0,T if k<6 else 92.8),(x1,g0,T if k<6 else 92.8),(x1,g0,z),(x0,g0,z)],'steel',.95); l3(x,cam,((x0+x1)/2,g0,z),((x0+x1)/2,g0,T if k<6 else 92.8),'ink',2.5,.7)
        for (ln,k,yy) in ships:
            if ln==1-lane: ship3(x,cam,x0+7,x1-7,yy,wl(k,ln))
        if lane==0:
            for (u,v,w,f,T) in segs: q([(34,u,T),(34,v,T),(94,v,T),(94,u,T)],'#ddd6c4'); l3(x,cam,(64,u,T+.2),(64,v,T+.2),'ink',1.5,.3)
    # cut face through the near lane
    q([(0,1500,900),(0,1500,-900),(0,-1500,-900),(0,-1500,900)],'#735746',0.)
    top=[(0,1500,145)]+[p for k,(u,v,w,f,T) in enumerate(segs) for p in ((0,u,f),(0,v,f))]
    q(top+[(0,-1500,-900),(0,1500,-900)],'#735746'); q([(0,y,z-34) for _,y,z in top]+[(0,-1500,-900),(0,1500,-900)],'#5b483f'); q([(0,y,z-86) for _,y,z in top]+[(0,-1500,-900),(0,1500,-900)],'#443a38')
    for k,(u,v,w,f,T) in enumerate(segs):
        z=wl(k,0+0) if False else wl(k,0); q([(0,u,f),(0,v,f),(0,v,z),(0,u,z)],'#3d8fe0'); l3(x,cam,(0,u,z),(0,v,z),'#cfe8ff',3)
        if 1<=k<=5: q([(0,u,f-9),(0,v,f-9),(0,v,f),(0,u,f)],'cut',stroke='txt',w=1.5,sa=.6)
        if k>=1: f0=segs[k-1][3]; q([(0,u+16,f0),(0,u-8,f0),(0,u-8,f-9),(0,u+16,f-9)],'cut',stroke='txt',w=1.5,sa=.6); l3(x,cam,(0,u,f0),(0,u,segs[k-1][4] if k==1 else (LV[k-1]+5)),'steel',max(3,3.*cam.sc((0,u,z))))
def locks(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; L=[e-s for s,e in q]
    if t<b[1]+.3:
        cam=Keys3([(0,-40,-420,80,-26,8,760,960,600),(b[1]+.3,-40,-260,95,-14,9,620,960,600)])(t); scene3(x,cam,t); y=mix(-620,-330,t/b[1]); ship3(x,cam,-52,-30,y,TAIL,120); ship3(x,cam,120,142,y-330,TAIL,110); p=cam.p1(-40,-60,150); big(x,'?',p[0]-60,p[1]-20,220,'steel',sg(t,b[0]+L[0]*.6)*(1-sg(t,b[1]-.3,.3)))
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            u=t-b[1]; cam=Keys3([(b[1]-.2,60,-250,95,52,17,900,960,560),(b[1]+2.4,60,-60,110,66,15,1250,960,560),(b[2]+.4,60,0,110,74,14,1330,960,560)])(t); osc=lambda k,ln:mix(LV[k+1],LV[k],.5+.5*math.sin(t*.8+k*math.pi+ln*1.5)); lockcut(x,cam,t,osc,[(0,4,-190+0*u),(0,2,300),(1,3,0),(1,1,560)])
            for i in range(5): p=cam.p1(0,LY[i]-140,LV[i]+20); g=sg(t,b[1]+L[1]*.22+i*.28,.35); x.text(str(i+1),p[0],p[1]-24,90,'txt',g,'c','an',sh=1)
            p=cam.p1(150,0,300); x.text('Two lanes, side by side',120,260,56,'txt',sg(t,b[1]+L[1]*.52),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            paint(x,sky('dusk',860)); S=3.28; Yb=810; X=lambda m:600+m*S; Y=lambda m:Yb-m*S; u=t-b[2]; k=ss((u-.1)/1.8); hill=[(0,Y(120)),(X(-140),Y(150)),(X(-92),Y(170)),(X(100),Y(170)),(X(150),Y(140)),(1130,Y(128)),(1130,H),(0,H)]
            x.poly(hill,'#735746'); r=np.random.default_rng(6)
            for i in range(170): xx=r.random()*1100; yy=Y(120)+20+r.random()*640; x.line(xx,yy,xx+20+30*r.random(),yy-12,'ink',1.8,.22)
            cutp=[(X(-88),Y(171)),(X(-76),Y(112)),(X(-70),Y(112)),(X(-64),Y(27)),(X(-64),Yb),(X(64),Yb),(X(64),Y(27)),(X(70),Y(112)),(X(76),Y(112)),(X(94),Y(171))]
            c.save(); c.rectangle(0,0,W,mix(Y(172),H,k)); c.clip(); x.poly(cutp,'#2b4a55'); x.poly(cutp[:9]+cutp[9:],None,stroke='#e2c79a',w=4,close=False)
            x.rect(X(-64)-8,Y(27),8,Y(0)-Y(27)+8,'cut'); x.rect(X(64),Y(27),8,Y(0)-Y(27)+8,'cut'); x.conc(X(-30),Y(27),60*S,27*S+0,gap=13); x.rect(X(-64),Yb,128*S,10,'cut')
            for s0 in(-64,30): z=16+5*math.sin(t*1.1+s0); x.rect(X(s0)+(0),Y(z),34*S,z*S,'#3d8fe0'); m=X(s0+17); x.poly([(m-30,Y(z)-14),(m+30,Y(z)-14),(m+26,Y(z)+18),(m-26,Y(z)+18)],'#7c3a2a'); x.rect(m-24,Y(z)-44,48,30,'steel' if s0<0 else 'glass'); human(x,m,Y(z)-44,1.78*S*2)
            c.restore(); g=sg(u,L[2]*.35,.8); x.dim(X(-101),Yb,X(-101),Y(170),'',g); big(x,'≈ 550 ft',X(-101)-20,Y(76),54,a=g,al='r')
            g2=sg(u,L[2]*.55,.6); X0=1400; h=169.2*S*g2; x.poly([(X0-8.4*S,Yb),(X0+8.4*S,Yb),(X0+5.2*S,Yb-h*.90),(X0,Yb-h),(X0-5.2*S,Yb-h*.90)],'#dfe3de',g2,stroke='ink',w=2); x.line(1160,Yb,1690,Yb,'mut',4); x.text('Washington Monument',X0,Yb+42,32,'txt',g2,'c','sb',sh=1); x.text('555 ft',X0+44,Yb-300,48,'txt',g2,'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[6]+.35)
    if a>0:
        def f():
            paint(x,sky('dusk',300)); u=t-b[3]; G0,G1,G2=70,760,1500; HI,MD,LO=300,500,700; fill=ss((t-b[4]-.3)/(b[5]-b[4]+L[5]*.25)); la=mix(HI,MD,fill); lb=mix(LO,MD,fill); ent=ss((u-.2)/(L[3]*.40)); cls=ss((u-L[3]*.42)/.9); val=sg(t,b[3]+L[3]*.86,.5); op=ss((t-b[5]-L[5]*.42)/.8); mv=ss((t-b[5]-L[5]*.55)/(L[5]*.55+.4))
            sx=mix(mix(1980,1130,ent),410,mv); x.rect(0,HI-30,W,H,'#735746'); r=np.random.default_rng(8)
            for i in range(120): xx=r.random()*W; yy=800+r.random()*260; x.line(xx,yy,xx+30,yy-9,'ink',1.7,.22)
            x.rect(0,HI-60,W,H,'#2b4a55'); x.rect(0,HI,G0,250,'#3d8fe0'); x.rect(G0,la,G1-G0,MD+60-la,'#3d8fe0'); x.rect(G1,lb,G2-G1,LO+60-lb,'#3d8fe0'); x.rect(G2,LO,W-G2,60,'#3d8fe0')
            # floors and walls, cut
            x.poly([(0,HI+100),(G0-30,HI+100),(G0-30,MD+60),(G1-34,MD+60),(G1-34,LO+60),(W,LO+60),(W,H),(0,H)],'#735746')
            for i in range(110): xx=r.random()*W; yy=800+r.random()*260; x.line(xx,yy,xx+30,yy-9,'ink',1.7,.22)
            for P in ([(0,HI+100),(G0+26,HI+100),(G0+26,MD+60),(G1+26,MD+60),(G1+26,LO+60),(W,LO+60),(W,LO+96),(G1-14,LO+96),(G1-14,MD+96),(G0-14,MD+96),(G0-14,HI+136),(0,HI+136)],): cpoly(x,P)
            # culvert under the gate
            cv=[(G1-170,MD+60),(G1-170,MD+150),(G1-60,MD+186),(G1+60,LO+128),(G1+230,LO+128),(G1+230,LO+60)]; x.poly(cv,None,stroke='#dfe7ea',w=48,close=False); x.poly(cv,None,stroke='#2f86d8',w=36,close=False)
            if 0<fill<1 or val>0:
                cp=smooth2(cv); fw=val*(1-sg(t,b[5]+L[5]*.1,.5))
                for i in range(16): f0=(i/16+t*.5)%1; k=f0*(len(cp)-1); j=min(int(k),len(cp)-2); p=mix(cp[j],cp[j+1],k-j); e=cp[j+1]-cp[j]; e=e/max(1e-6,math.hypot(*e)); x.arrow(p[0]-e[0]*16,p[1]-e[1]*16,p[0]+e[0]*20,p[1]+e[1]*20,'#d6ecff',7,fw*win(f0,0,1,.1))
            vy=mix(0,-34,val); x.rect(G1-8+0,(MD+186+LO+128)/2-26+vy,16,52,'steel'); x.line(G1,(MD+186+LO+128)/2-26+vy,G1,(MD+186+LO+128)/2-60,'steel',5)
            waves(x,0,G0,HI,t); waves(x,G0+12,G1-12,la,t); waves(x,G1+12,G2-12,lb,t); waves(x,G2+12,W,LO,t)
            ship(x,sx,lb if mv<=0 else MD,470,30,flip=True); 
            gt=lambda X,y0,y1,o:x.rect(X-9,y0,18,(y1-y0)*(1-o),'steel',1,stroke='ink',lw=2) if o<.99 else None
            gt(G0,HI-46,MD+60 if False else HI+100,0); gt(G1,HI-46,MD+60,op); gt(G2,MD-46,LO+60,1-cls)
            k3=1-sg(t,b[4]-.2,.4); x.lab(G2,LO-90,1290,330,'Gate closes',sg(t,b[3]+L[3]*.46),size=46,col='steel',a=k3); x.lab(G1,(MD+186+LO+128)/2-10,G1+290,LO+130 if False else 845,'Valve opens',sg(t,b[3]+L[3]*.84),size=44,col='steel',a=1-sg(t,b[4]+2.,.4))
            k4=win(t,b[4]+.3,b[5]-.1,.4); x.arrow(330,la-110,330,la-16,'#9fd0ff',16,k4); x.arrow(sx+300,lb-26,sx+300,lb-150,'good',16,k4); x.text('No pumps',1130,280,64,'txt',k4*sg(t,b[4]+L[4]*.62),'l','b',sh=1); x.text('just gravity',1132,336,44,'good',k4*sg(t,b[4]+L[4]*.8),'l','sb',sh=1)
            k5=sg(t,b[5]+.2,.4); big(x,'≈ 10 minutes',1050,300,110,'steel',k5); x.text('and the levels match',1056,356,44,'txt',k5*sg(t,b[5]+.9),'l','b',sh=1)
            note(x,'Schematic: height exaggerated')
        grp(x,a,f)
    a=sg(t,b[6]-.1,.4)
    if a>0:
        def f():
            paint(x,sky('dusk',240)); u=t-b[6]; X=lambda y:880-y*.92; Yv=lambda z:760-(z-66)*4.; x.rect(0,Yv(196),W,H,'#2b4a55'); k=cl((u-.3)/(D-b[6]-1.0))*5.6; n=min(4,int(k)); fr=k-n
            lev=[LV[i+1] if i%2==0 else LV[i] for i in range(5)]; 
            # the ship climbs from chamber 4 to chamber 0
            j=4-n; rise=ss(fr/.55) if k<5 else 1; go=ss((fr-.6)/.4) if k<5 else 1; lev[j]=mix(LV[j+1],LV[j],rise); y=mix((LY[j]+LY[j+1])/2,(LY[j]+LY[j+1])/2+280,go) if n<4 else mix(560,560+260*ss((k-4.6)/.8),1); z=lev[j]
            fl=[(0,Yv(145)),(X(LY[0]),Yv(145))]; x.rect(0,Yv(175),X(LY[0]),Yv(145)-Yv(175),'#3d8fe0'); 
            for i in range(5): x.rect(X(LY[i]),Yv(lev[i]),X(LY[i+1])-X(LY[i]),Yv(LV[i+1]-6)-Yv(lev[i]),'#3d8fe0'); fl+=[(X(LY[i]),Yv(LV[i+1]-6)),(X(LY[i+1]),Yv(LV[i+1]-6))]
            x.rect(X(LY[5]),Yv(66),W,24,'#3d8fe0'); fl+=[(X(LY[5]),Yv(60)),(W,Yv(60))]; x.poly(fl+[(W,H),(0,H)],'#735746'); up=[(p[0],p[1]) for p in fl]; cpoly(x,up+[(p[0]-14,p[1]+30) for p in up[::-1]],1,gap=12)
            for i in range(6): z1=LV[i]+6 if i<5 else LV[4]+6; x.line(X(LY[i]),Yv(z1 if i else 181),X(LY[i]),Yv((LV[i]-6) if i<5 else 60),'steel',12)
            ship(x,X(y),Yv(z if n<4 or k<4.55 else 175),150,13,flip=True); x.dim(X(LY[5])+70,Yv(66),X(LY[5])+70,Yv(175),'371 ft',sg(u,.5,.9),size=64,off=22) if False else x.dim(1610,Yv(66),1610,Yv(175),'371 ft',sg(u,.5,.9),size=60,al='r',off=22); big(x,'≈ 4 hours',860,400,130,'steel',sg(u,L[6]*.62)); note(x,'Schematic: height exaggerated')
        grp(x,a,f)
    gauge(x,'whole' if t<b[1]-.1 else 'locks')

# 12 --------------------------------------------------------------
def tub(x,X,Y,w,h,k=1.,a=1.,doors=(1,1)):
    """steel tub cut lengthwise; Y is the water line"""
    x.rect(X-w/2,Y,w,h*.62,'#3d8fe0',a); x.poly([(X-w/2-12,Y+h*.62),(X+w/2+12,Y+h*.62),(X+w/2+12,Y+h),(X-w/2-12,Y+h)],'steel',a,stroke='ink',w=2)
    for i in range(12): xx=X-w/2+i*w/11; x.line(xx,Y+h*.64,xx,Y+h*.98,'ink',2,.4*a)
    for s,d in((-1,doors[0]),(1,doors[1])): x.rect(X+s*(w/2+3)-9,Y-h*.35+(1-d)*h*.95,18,h*.97*d+2,'steel',a,stroke='ink',lw=2)
def lift(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; L=[e-s for s,e in q]
    if t<b[1]-.0:
        cam=Keys3([(0,300,-60,100,-20,12,1500,960,540),(b[0]+L[0]*.6,900,-90,115,-6,12,760,900,540),(b[1]+.1,960,-90,120,4,10,560,900,540)])(t); scene3(x,cam,t); g=sg(t,b[0]+L[0]*.62,.5); P_=[cam.p1(LIFT[0],-141,z) for z in(66,196)]+[cam.p1(LIFT[1],-141,z) for z in(196,66)]; x.poly(P_,None,stroke='cut',w=9,sa=g); p=cam.p1(LIFT[0],-141,170); big(x,'2016',140,330,150,'steel',sg(t,b[0]+L[0]*.40)); x.text('A shortcut opens',146,392,50,'txt',sg(t,b[0]+L[0]*.55),'l','b',sh=1)
    # side view
    a=max(sg(t,b[1]-.1,.4)*(1-sg(t,b[4]-.2,.35)),sg(t,b[6]-.1,.4))
    if a>0:
        def f():
            paint(x,sky('dusk',820)); S=4.2; XC,w=830,504; YL=lambda z:742-(z-66)*S; up=ss((t-b[2]-.1)/(b[4]-b[2]-1.2)); ent=ss((t-b[1]-L[1]*.42)/(L[1]*.42)); dr=ss((t-b[1]-L[1]*.86)/.7); out=0
            if t>b[6]-.2: k=ss((t-b[6]+.1)/2.2); up=mix(.55,1,k); ent=1; dr=1; out=ss((t-b[6]-2.3)/(D-b[6]-2.4))
            zt=mix(66,175,up); Y=YL(zt); x.rect(0,YL(175),XC-w/2-26,H,'#735746'); x.rect(XC-w/2-26-300,YL(175),300,H,'#735746',0)
            cpoly(x,[(XC-w/2-96,YL(184)),(XC-w/2-26,YL(184)),(XC-w/2-26,YL(54)),(XC-w/2-96,YL(54))]); x.rect(0,YL(175),XC-w/2-26,34,'#3d8fe0'); x.rect(0,YL(175)+34,XC-w/2-26,12,'cut'); waves(x,0,XC-w/2-30,YL(175),t)
            # tower behind the tub
            x.rect(XC-w/2-14,YL(196),w+28,YL(54)-YL(196),'#1c2c35'); 
            for i in range(5): xx=XC-w/2+4+i*(w-34)/4; x.conc(xx,YL(196),26,YL(54)-YL(196),gap=9); 
            for i in range(7): x.rect(XC-w/2-14,YL(196-i*22),w+28,9,'cut',.85)
            x.rect(XC-w/2-14,YL(196)-40,w+28,42,'#e8d9bd'); [x.rect(XC-w/2+20+i*62,YL(196)-30,34,18,'#ffcf7a') for i in range(8)]
            x.rect(0,YL(54),W,H,'#735746'); x.rect(0,YL(54),W,9,'#e2c79a',.7); x.rect(XC+w/2+14,YL(66),W,YL(54)-YL(66),'#3d8fe0'); waves(x,XC+w/2+16,W,YL(66),t)
            for i in range(8): xx=XC-w/2+18+i*(w-36)/7; x.line(xx,YL(196),xx,Y+20,'#dfe7ea',3)
            tub(x,XC,Y,w,52,doors=(1-(out>0)*ss(out*6),1 if t>b[6]-.2 else dr)); xs=mix(mix(1760,XC,ent),200,out); ship(x,xs,Y if out<=0 else YL(175),350,19,flip=True)
            k1=win(t,b[1]+.1,b[2]-.1,.35); x.dim(XC-w/2,YL(66)+96,XC+w/2,YL(66)+96,'',sg(t,b[1]+.4,.8),a=k1); x.text('almost 400 ft',XC,YL(66)+88 if False else YL(66)+82,42,'txt',k1*sg(t,b[1]+.9),'c','b',sh=1); x.text('Up to 3,000 tons',1240,YL(66)-110,46,'txt',k1*sg(t,b[1]+L[1]*.5),'l','b',sh=1)
            if b[2]<t<b[4]: x.arrow(XC+w/2+70,Y+30,XC+w/2+70,Y-80,'good',18,win(t,b[2]+.2,b[3]+.6,.3)); big(x,f'{371*up:.0f} ft',1220,430,150,'good',win(t,b[2]+.3,b[3]-.1,.35))
            k3=win(t,b[3],b[4]-.1,.35); big(x,'≈ 15,500',1200,480,120,'steel',k3*sg(t,b[3]+L[3]*.28)); x.text('metric tons, tub and water',1204,538,42,'txt',k3*sg(t,b[3]+L[3]*.4),'l','b',sh=1)
            k6=sg(t,b[6]+.3,.4); big(x,'≈ 40 min',1200,480,130,'good',k6); x.text('instead of about 4 hours',1204,538,42,'txt',k6*sg(t,b[6]+1.2),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.1,.35)*(t<b[5]+.35)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x); u=t-b[4]; k=ss((u-.5)/(L[4]*.42)); w=560
            for X,has in((420,0),(1180,1)):
                Y=440; x.rect(X-w/2,Y-70,w,190,'#22394a'); x.rect(X-w/2,Y,w,120,'#3d8fe0'); waves(x,X-w/2,X+w/2,Y,t); 
                if has:
                    c.save(); c.rectangle(X-w/2+4,0,w+260,H); c.clip(); ship(x,X+mix(560,0,k),Y+0,430,38,flip=True); c.restore()
                x.poly([(X-w/2-14,Y-70),(X-w/2,Y-70),(X-w/2,Y+120),(X+w/2,Y+120),(X+w/2,Y-70),(X+w/2+14,Y-70),(X+w/2+14,Y+136),(X-w/2-14,Y+136)],'steel',1,stroke='ink',w=2)
                if has:
                    for i in range(14):
                        f0=(t*1.2+i/14)%1; g=win(k,.06,.98,.1); x.circ(X-w/2-20-34*f0,Y-60+f0*f0*250,8*(1-.4*f0),'#9fd0ff',g)
                x.poly([(X-60,Y+190),(X+60,Y+190),(X+96,Y+136),(X-96,Y+136)],'#8fa3ab'); x.rect(X-190,Y+190,380,120,'#0b1722',1,stroke='txt',lw=3,r=12); x.text('≈ 15,500 t',X,Y+272,64,'steel',1,'c','an'); x.text('Without a ship' if not has else 'With a ship',X,Y-110 if not has else Y-190,46,'txt',1 if not has else sg(u,.4),'c','b',sh=1)
            g=sg(u,L[4]*.80,.4); x.text('=',800,Y+282,120,'good',g,'c','an',sh=1); g2=sg(u,L[4]*.30,.5); x.text('Pushed out: exactly the',72,810,38,'#9fd0ff',0); x.text('water pushed out = weight of the ship',800,836,44,'#9fd0ff',g2,'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[5]-.1,.35)*(t<b[6]+.35)
    if a>0:
        def f():
            paint(x,sky('dusk',860)); u=t-b[5]; S=5.0; k=.5-.5*math.cos(u*.9); XC=720; Yb=790; YT=165; z=mix(0,80,k); Y=Yb-70-z*S; w=18*S*2.2; x.rect(0,Yb,W,H,'#735746')
            for s in(-1,1):
                X0=XC+s*(w/2+60); xa=min(X0,X0+s*170); x.rect(xa,YT,170,Yb-YT,'#1c2c35'); x.conc(xa,YT,24,Yb-YT,gap=9); x.conc(xa+146,YT,24,Yb-YT,gap=9)
                cw=Yb-70-(80-z)*S; Xc=X0+s*85; x.circ(X0+s*20,YT-24,46,None,stroke='#dfe7ea',w=9); x.circ(X0+s*20,YT-24,8,'#dfe7ea'); th=z*S/46; [x.line(X0+s*20,YT-24,X0+s*20+42*math.cos(th*s+j*2.09),YT-24+42*math.sin(th*s+j*2.09),'#dfe7ea',4) for j in range(3)]
                x.line(X0+s*20-s*46,YT-24,X0+s*20-s*46,Y+20,'#dfe7ea',5); x.line(X0+s*66,YT-24,X0+s*66,cw-60,'#dfe7ea',5); x.rect(X0+s*66-40,cw-60,80,130,'#8fa3ab',1,stroke='ink',lw=2.5); [x.line(X0+s*66-40,cw-60+j*26,X0+s*66+40,cw-60+j*26,'ink',2,.5) for j in range(1,5)]
                # rack and gear
                Xr=XC+s*(w/2+52); x.rect(Xr-6,YT,12,Yb-YT,'steel'); [x.line(Xr-s*6,YT+8+j*18,Xr-s*14,YT+8+j*18,'steel',7) for j in range(int((Yb-YT)/18))]; gx,gy=XC+s*(w/2+22),Y+44; x.circ(gx,gy,20,'cut',1,stroke='ink',w=2); [x.line(gx,gy,gx+24*math.cos(th*2*s+j*.785),gy+24*math.sin(th*2*s+j*.785),'cut',7) for j in range(8)]; x.circ(gx,gy,6,'ink')
            x.rect(XC-w/2,Y,w,46,'#3d8fe0'); waves(x,XC-w/2,XC+w/2,Y,t); x.poly([(XC-46,Y-22),(XC+46,Y-22),(XC+36,Y+26),(XC-36,Y+26)],'#2c4a5a'); x.rect(XC-34,Y-56,68,34,'#e9dcc6'); x.poly([(XC-w/2-12,Y-24),(XC-w/2,Y-24),(XC-w/2,Y+46),(XC+w/2,Y+46),(XC+w/2,Y-24),(XC+w/2+12,Y-24),(XC+w/2+12,Y+66),(XC-w/2-12,Y+66)],'steel',1,stroke='ink',w=2)
            Xw=XC+w/2+60+66; x.lab(Xw+40,Yb-70-(80-z)*S,1190,330,'Counterweights',sg(u,.3),size=52); x.text('go down as the tub goes up',1192,382,38,'mut',sg(u,.7),'l','sb',sh=1); x.lab(XC+w/2+42,Y+44,1190,560,'Motor-driven gears',sg(u,L[5]*.55),size=52,col='cut'); x.text('only have to nudge it',1192,612,38,'mut',sg(u,L[5]*.7),'l','sb',sh=1); note(x,'Schematic: seen from the front')
        grp(x,a,f)
    gauge(x,'lift')

# 13 --------------------------------------------------------------
VG=[(0,240),(170,320),(400,455),(620,620),(800,760),(980,792),(1160,756),(1350,618),(1540,455),(1720,320),(1920,235)]
def pot(x,X,Y,h,a=1.,col='#c98a5a'):
    c=x.c; w=h*.36; c.move_to(X-w*.45,Y-h); c.line_to(X+w*.45,Y-h); c.line_to(X+w*.35,Y-h*.80); c.curve_to(X+w*1.15,Y-h*.62,X+w*1.05,Y-h*.2,X+w*.42,Y); c.line_to(X-w*.42,Y); c.curve_to(X-w*1.05,Y-h*.2,X-w*1.15,Y-h*.62,X-w*.35,Y-h*.80); c.close_path(); x.col(col,a); c.fill(); x.line(X-w*.80,Y-h*.52,X+w*.80,Y-h*.52,'#5c3a26',max(1.5,h*.05),a)
def slope(x,t,lv,slip=0.,a=1.):
    """a town on the bank above the lake; slip moves the loose wedge"""
    G=[(0,190),(520,250),(900,430),(1180,640),(1420,790),(1700,830),(W,840)]; x.rect(0,lv,W,H,'#3f7396'); x.poly(G+[(W,H),(0,H)],'#5a4a3e'); x.poly(G,None,stroke='#cdb894',w=4,close=False); r=np.random.default_rng(3)
    for i in range(110): xx=r.random()*1100; yy=430+r.random()*600; x.line(xx,yy,xx+34,yy+14,'ink',1.7,.25)
    waves(x,max(0,next((u[0]+(lv-u[1])/(v[1]-u[1])*(v[0]-u[0]) for u,v in zip(G,G[1:]) if u[1]<=lv<v[1]),0)),W,lv,t)
    d=slip*46; c=x.c; c.save(); c.translate(d,d*.62); W0=[(560,269),(900,430),(1180,640),(1300,715),(1120,712),(900,640),(700,480)]; x.poly(W0,'#7a6350',1,stroke='cut',w=4,sa=slip); 
    for X,w,h in((610,54,70),(686,48,92),(760,58,64),(842,46,78)): Y=G[1][1]+(X-520)/(380)*180+16; house(x,X,Y+14,w,h,1,'#a99a84','#6d4436')
    c.restore(); [house(x,X,214+X*.11,w,h,1,'#a99a84','#6d4436') for X,w,h in((180,60,62),(270,54,78),(370,62,58))]
    if slip>0: x.poly([(560,269),(700,480),(900,640),(1120,712),(1300,715)],None,stroke='cut',w=6,sa=slip,close=False)
from sc1 import house
def valley(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; L=[e-s for s,e in q]; paint(x,sky('somb'))
    a=float(t<b[2]+.35)
    if a>0:
        def f():
            u=t-b[1]; k=ss((u-.2)/(L[1]*.86)); lv=mix(752,392,k); lights=1
            hs=[(110,292,54,60),(230,352,60,54),(318,404,48,76),(440,480,62,56),(540,556,52,84),(640,632,60,58),(1240,694,58,60),(1318,636,50,86),(1420,556,60,58),(1500,488,52,78),(1600,410,60,56)]
            gy=lambda X:next(mix(u[1],v[1],(X-u[0])/(v[0]-u[0])) for u,v in zip(VG,VG[1:]) if u[0]<=X<=v[0])
            for X,Y,w,h in hs: g0,g1=gy(X-6),gy(X+w+6); base=min(g0,g1)+4; x.rect(X-6,base,w+12,abs(g0-g1)+30,'#6b5a48'); house(x,X,base,w,h,1,'#a99a84','#6d4436')
            x.poly([(0,lv),(W,lv),(W,H),(0,H)],'#2f6286',.80); waves(x,0,W,lv,t,a=.8); x.poly(VG+[(W,H),(0,H)],'#4b4038'); x.poly(VG,None,stroke='#cdb894',w=4,close=False); r=np.random.default_rng(5)
            for i in range(120): X=r.random()*W; Y=820+r.random()*240; x.line(X,Y,X+30,Y-6,'ink',1.6,.25)
            for X in(290,395,523,615,715,1215,1322,1408,1492,1585): human(x,X,gy(X)+3,36,helmet=False,a=cl((lv-gy(X)-4)/14))
            for X,n,s,f0 in((470,'13','cities',.28),(790,'140','towns',.44),(1130,'1,350','villages',.62)): g=sg(u,L[1]*f0,.4); big(x,n,X,250,120,'txt',g); x.text(s,X+4,304,46,'#cdd6d8',g,'l','sb',sh=1)
            x.text('fully or partly flooded',472,360,34,'mut',sg(u,L[1]*.80),'l','m',sh=1)
        page('somb')(x,a,f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+(.55 if 3==6 else .35))
    if a>0:
        def f():
            n=int(130*eo((t-b[2]-.1)/1.6)); mv=ss((t-b[2]-1.6)/2.5)
            for i in range(n): rr,j=divmod(i,26); human(x,130+j*60+26*mv+3*math.sin(t*4+i)*mv,470+rr*88,72,'txt',a=.92,helmet=False)
            big(x,'1.3 million people',120,300,140,a=sg(t,b[2]+.2)); x.text('had to move. Each figure is 10,000.',126,356,40,'mut',sg(t,b[2]+1.),'l','sb')
        page('somb')(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+(.55 if 4==6 else .35))
    if a>0:
        def f():
            u=t-b[3]; n=int(200*eo((u-L[3]*.50)/2.2)); wl=mix(1000,846,ss(u/(L[3]))); 
            for i in range(n): rr,j=divmod(i,25); pot(x,126+j*60,470+rr*52,40,1,['#c98a5a','#b5714a','#d6b07a','#8f9a8a'][(i*7)%4])
            big(x,'700+ sites',120,290,130,a=sg(u,L[3]*.38)); big(x,'≈ 200,000 objects saved',700,290,96,'steel',sg(u,L[3]*.60)); x.text('Each piece is 1,000 objects',126,348,34,'mut',sg(u,L[3]*.62),'l','m')
            x.rect(0,wl,W,H,'#2f6286',.75); waves(x,0,W,wl,t,a=.8)
            if u<L[3]*.55:
                k=1-sg(u,L[3]*.45,.4); 
                for i in range(6): X=200+i*250; x.poly([(X-96,540),(X+96,540),(X+70,680),(X-70,680)],'#6b5238',k); human(x,X-26,678,128,a=k); pot(x,X+36,678,56,k*sg(u,.8+i*.25,.3))
                x.line(80,540,1690,540,'#cdb894',4,k)
        page('somb')(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[6]+(.55 if 6==6 else .35))
    if a>0:
        def f():
            u=t-b[4]; w5=sg(t,b[5]-.1,.5); sl=ss((t-b[4]-L[4]*.62)/2.0); hi,lo=430,600; lv=mix(470,mix(hi,lo,.5+.5*math.sin((t-b[5])*1.5-1.57)),w5); slope(x,t,lv,sl)
            k=1-w5; big(x,'20,000 people',1010,240,120,'txt',k*sg(u,L[4]*.42)); x.text('told to move again',1014,300,48,'cut',k*sg(u,L[4]*.62),'l','b',sh=1); x.text('Huangtupo, reported by Reuters, 2012',1014,352,34,'#cdd6d8',k*sg(u,L[4]*.48),'l','sb',sh=1)
            if w5>0:
                for Y,s0 in((hi,'High water, winter'),(lo,'Low water, summer')): x.line(1290,Y,1690,Y,'#cfe8ff',3,.8*w5,dash=[14,10]); x.text(s0,1690,Y-12,30,'#cfe8ff',w5*sg(t,b[5]+.6),'r','sb',sh=1)
                g=sg(t,b[5]+.5,.4); x.rect(1010,176,8,84,'cut',g); x.text('One geologist',1034,208,32,'cut',g,'l','b',sh=1); x.text('The changing lake weakens the slopes',1034,250,36,'txt',g,'l','sb',sh=1); g=sg(t,b[5]+L[5]*.52,.4); x.rect(1010,290,8,84,'good',g); x.text("The dam's operators",1034,322,32,'good',g,'l','b',sh=1); x.text('The banks are no less stable than before',1034,364,36,'txt',g,'l','sb',sh=1)
        page('somb')(x,a,f)
    a=sg(t,b[6]-.1,.5)
    if a>0:
        def f():
            u=t-b[6]; cam=Keys3([(b[6]-.2,0,-60,100,-14,12,2000,1060,560),(D,0,-60,100,-4,11,1800,1060,560)])(t); scene3(x,cam,t,spill=1.); x.rect(0,0,W,H,'ink',.30); x.text("The government's case",120,250,40,'#cdd6d8',sg(u,.2),'l','sb',sh=1)
            for i,(s0,f0) in enumerate((('Floods held back',.34),('Power made',.74))): g=sg(u,L[6]*f0,.4); x.rect(120,290+i*96,9,64,'good',g); x.text(s0,150,342+i*96,62,'txt',g,'l','b',sh=1)
        page('somb')(x,a,f)

# 14 --------------------------------------------------------------
CONT=[[(-10,36),(-9,43),(-1,44),(-4,48),(4,52),(8,57),(6,62),(14,68),(26,71),(42,67),(60,69),(80,73),(105,77),(130,72),(160,70),(180,67),(178,63),(163,60),(157,52),(155,58),(142,59),(136,54),(140,48),(131,43),(127,38),(126,34),(121,39),(118,38),(122,31),(120,26),(114,22),(108,21),(109,13),(105,9),(100,13),(104,1),(98,9),(97,17),(91,22),(86,20),(80,14),(77,8),(73,17),(67,25),(57,26),(50,30),(56,25),(58,21),(52,16),(44,12),(38,21),(34,28),(36,36),(27,37),(24,40),(19,41),(13,45),(17,40),(12,43),(4,43),(0,38)],
[(-6,35),(10,37),(20,32),(32,31),(37,21),(43,11),(51,11),(41,-2),(40,-12),(35,-22),(28,-33),(18,-34),(13,-20),(9,0),(8,4),(-7,5),(-16,13),(-17,21)],
[(-168,66),(-155,71),(-125,70),(-95,72),(-82,66),(-94,59),(-82,53),(-78,60),(-65,60),(-56,52),(-66,45),(-74,40),(-81,31),(-81,25),(-90,30),(-97,26),(-95,18),(-87,21),(-83,10),(-92,14),(-105,20),(-114,30),(-124,40),(-125,49),(-135,58),(-152,59)],
[(-78,8),(-62,10),(-50,1),(-35,-6),(-39,-18),(-48,-27),(-58,-38),(-66,-46),(-69,-54),(-75,-48),(-71,-30),(-71,-18),(-81,-5)],
[(114,-22),(122,-17),(131,-12),(137,-13),(141,-12),(146,-19),(153,-28),(150,-37),(140,-38),(131,-32),(116,-35)],
[(-50,60),(-43,60),(-22,70),(-20,80),(-50,82),(-68,77),(-54,70)],[(130,31),(136,34),(141,37),(142,43),(139,38),(134,35)],[(109,1),(118,6),(117,-3),(110,-3)],[(95,5),(104,-3),(106,-6),(100,-1)],[(132,-1),(141,-3),(147,-9),(139,-8)],[(44,-16),(50,-15),(47,-25),(44,-22)],[(-5,50),(1,52),(-3,58),(-6,56)]]
def globe(x,X,Y,R,rot,a=1.,tilt=18.):
    """orthographic Earth; rot is the longitude at the center"""
    c=x.c; g=C.RadialGradient(X-R*.4,Y-R*.4,R*.1,X,Y,R*1.05); g.add_color_stop_rgba(0,*hx('#4f97c4'),a); g.add_color_stop_rgba(.7,*hx('#235f8a'),a); g.add_color_stop_rgba(1,*hx('#123450'),a); c.new_path(); c.arc(X,Y,R,0,6.2832); c.set_source(g); c.fill(); ph0=math.radians(tilt)
    def pr(lo,la): l=math.radians(lo-rot); p=math.radians(la); return math.cos(p)*math.sin(l),math.cos(ph0)*math.sin(p)-math.sin(ph0)*math.cos(p)*math.cos(l),math.sin(ph0)*math.sin(p)+math.cos(ph0)*math.cos(p)*math.cos(l)
    c.save(); c.arc(X,Y,R,0,6.2832); c.clip()
    for P in CONT:
        Q=[]; vis=False
        for (l0,p0),(l1,p1) in zip(P,P[1:]+P[:1]):
            for k in range(4):
                u,v,w=pr(mix(l0,l1,k/4),mix(p0,p1,k/4)); vis|=w>0
                if w<0: d=max(1e-6,math.hypot(u,v)); u,v=u/d*1.02,v/d*1.02
                Q.append((X+u*R,Y-v*R))
        if vis: x.poly(Q,'#8fae7a',.92*a)
    for lo in range(0,360,30):
        pts=[pr(lo,la) for la in range(-90,91,6)]
        for p,q0 in zip(pts,pts[1:]):
            if p[2]>0 and q0[2]>0: x.line(X+p[0]*R,Y-p[1]*R,X+q0[0]*R,Y-q0[1]*R,'txt',1.6,.22*a)
    for la in range(-60,61,30):
        pts=[pr(lo,la) for lo in range(0,361,8)]
        for p,q0 in zip(pts,pts[1:]):
            if p[2]>0 and q0[2]>0: x.line(X+p[0]*R,Y-p[1]*R,X+q0[0]*R,Y-q0[1]*R,'txt',1.6,.22*a)
    c.restore(); x.circ(X,Y,R,None,stroke='#cfe8ff',w=4,a=.7*a); ax=math.cos(ph0); x.line(X,Y-R*ax-0,X,Y-R*1.22,'txt',5,a); x.line(X,Y+R*1.0,X,Y+R*1.16,'txt',5,a); return pr
def skater(x,X,Y,h,k,sp,a=1.):
    """k: arms out 1, in 0; sp: spin angle"""
    u=h/7.6; w=abs(math.cos(sp)); s=math.cos(sp); x.circ(X,Y-u*7.,u*.62,'txt',a); x.rect(X-u*.62,Y-u*6.2,u*1.24,u*3.,'cut',a,r=u*.5); x.poly([(X-u*.6,Y-u*3.5),(X+u*.6,Y-u*3.5),(X+u*1.35,Y-u*2.6),(X-u*1.35,Y-u*2.6)],'cut',a); x.rect(X-u*.32,Y-u*2.8,u*.5,u*2.6,'txt',a,r=u*.2); x.line(X+u*.2,Y-u*2.7,X+u*(.35+.5*k),Y-u*1.1,'txt',u*.42,a); x.line(X-u*.7,Y-u*.05,X+u*.6,Y-u*.05,'#dfe7ea',5,a)
    ext_=mix(.7,3.2,k)*max(.25,w)
    for d in(-1,1): x.line(X+d*u*.5,Y-u*5.7,X+d*u*(.5+ext_),Y-u*(5.7+.3*k-1.6*(1-k)),'txt',u*.40,a)
def earth(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; L=[e-s for s,e in q]; paint(x,sky('night',1000)); 
    if t<b[2]+.35:
        def f():
            R=mix(290,310,t/b[2]); globe(x,1210,500,R,100+t*-14); f0=.4*math.sin(t*1.2); 
            for i in range(3): an=(t*.9+i*2.09)%6.28; x.line(0,0,0,0,'txt',.1,0)
            c.save(); c.translate(1210,500); c.scale(1,.26); c.new_sub_path(); c.arc(0,0,R*1.24,.35+f0,2.4+f0); c.restore(); x.col('steel',.95); c.set_line_width(12); c.stroke(); an=.35+f0; x.poly([(1210+R*1.24*math.cos(an)+26,500+R*1.24*.26*math.sin(an)-16),(1210+R*1.24*math.cos(an)-14,500+R*1.24*.26*math.sin(an)-18),(1210+R*1.24*math.cos(an)+10,500+R*1.24*.26*math.sin(an)+16)],'steel')
            g=1-sg(t,b[1]-.2,.3); x.text('Did the dam',120,380,84,'txt',g*sg(t,b[0]+.8),'l','b',sh=1); x.text('slow this down?',120,476,84,'steel',g*sg(t,b[0]+1.3),'l','b',sh=1); big(x,'YES',120,430,230,'good',sg(t,b[1]+.4)); big(x,'almost nothing',122,560,110,'txt',sg(t,b[1]+1.3))
        grp(x,1-sg(t,b[2]-.1,.4),f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            u=t-b[2]; k=ss((u-L[2]*.18)/1.0); X0=430; Y0=800; x.poly([(120,Y0),(740,Y0),(820,Y0+50),(40,Y0+50)],'#b9d4e0',.9); sp=6.5*u-1.9*max(0,u-L[2]*.18)*min(1,k*1.)-0; skater(x,X0,Y0+10,430,k,sp); 
            for i in range(3): rr=(150+i*36)*(1.1 if k>.5 else .8); c.save(); c.translate(X0,Y0-20-i*120); c.scale(1,.2); c.new_sub_path(); c.arc(0,0,rr,sp*(1-.0)+i,sp+i+1.6*(1-.45*k)); c.restore(); x.col('txt',.5); c.set_line_width(6); c.stroke()
            x.text('Arms out: slower',X0,230,56,'steel',k,'c','b',sh=1); g=sg(u,L[2]*.38,.5); R=250; Xg,Yg=1250,520; pr=globe(x,Xg,Yg,R,80+u*3,g)
            m=pr(111,30.8); gx,gy=Xg+m[0]*R,Yg-m[1]*R; up=ss((u-L[2]*.62)/1.4); d=math.hypot(gx-Xg,gy-Yg); x.circ(gx,gy,12,'cut',g); x.arrow(gx,gy,gx+190*up,gy,'#9fd0ff',14,g*up); x.line(Xg,gy,gx,gy,'txt',3,g*up*.8,dash=[9,8]); x.text('10 trillion gallons',Xg+10,190,60,'#9fd0ff',g*sg(u,L[2]*.52),'c','b',sh=1); x.text('raised, a bit farther from the axis',Xg+10,850,38,'txt',g*up,'c','sb',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            u=t-b[3]; X0,X1,Y=140,1500,360; g=eo((u-.2)/1.2); x.rect(X0,Y,(X1-X0)*g,70,'#3f7396',1,r=8); [x.line(X0+(X1-X0)*i/24,Y+46,X0+(X1-X0)*i/24,Y+70,'txt',2.5,g) for i in range(1,24)]; x.text('One day: 86,400 seconds',X0,Y-28,46,'txt',g,'l','b',sh=1)
            k=sg(u,L[3]*.42,.6); x.rect(X1,Y-14,5,98,'cut',k); 
            if k>0:
                cx,cy,R=1380,650,190*eo((u-L[3]*.42)/.7); x.line(X1+2,Y+84,cx+40,cy-R,'mut',2.5,k); x.circ(cx,cy,R,'#0b1722',k,stroke='txt',w=5); c.save(); c.arc(cx,cy,max(1,R-4),0,6.2832); c.clip(); x.rect(cx-R,cy-55,R-20,110,'#3f7396'); x.rect(cx-20,cy-55,60*ss((u-L[3]*.55)/1.),110,'cut'); c.restore(); x.text('magnified',cx,cy+R-34,30,'mut',k,'c','sb')
            big(x,'+0.06 microseconds',140,640,124,'cut',sg(u,L[3]*.62)); x.text('60 billionths of a second a day, with a full lake',146,704,42,'txt',sg(u,L[3]*.70),'l','sb',sh=1); x.text('Calculated by NASA scientist Benjamin Fong Chao, 2005',146,770,34,'mut',sg(u,L[3]*.2),'l','m',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)
    if a>0:
        def f():
            u=t-b[4]; k=ss((u-.4)/(L[4]*.80)); big(x,f'≈ {round(45000*k/100)*100:,}',120,420,210,'steel',sg(u,.2)); x.text('years to add up to',126,510,60,'txt',sg(u,.5),'l','b',sh=1); big(x,'1 second',126,650,130,'cut',sg(u,L[4]*.72)); cx,cy,R=1310,500,250; x.circ(cx,cy,R,'#0b1722',1,stroke='txt',w=9)
            for i in range(60): an=i*math.pi/30; r0=R-(34 if i%5==0 else 18); x.line(cx+r0*math.sin(an),cy-r0*math.cos(an),cx+(R-10)*math.sin(an),cy-(R-10)*math.cos(an),'txt',5 if i%5==0 else 2)
            an=k*math.pi/30; x.line(cx,cy,cx+(R-44)*math.sin(an),cy-(R-44)*math.cos(an),'cut',9); x.circ(cx,cy,15,'cut'); c.new_sub_path(); c.arc(cx,cy,R+26,-math.pi/2,-math.pi/2+max(.001,an)); x.col('cut'); c.set_line_width(12); c.stroke()
        grp(x,a,f)

# 15 --------------------------------------------------------------
def drybed(x,cam,t,top,X=560.):
    """1998 to 2002: the old riverbed, blocked and pumped dry, cut at x = X"""
    skyback(x,cam); water(x,cam,TAIL,470,9000,X,6000,'dusk',t); land(x,cam,_UP,TAIL,xmin=X); fl='#7a5d40'; rk=lambda ny,nz:C_('#5c5047','#b3a18b',cl(.4+.45*nz-.2*ny)); D1=[(560,24),(480,80),(450,80),(370,24)]; D2=[(-430,24),(-510,80),(-540,80),(-620,24)]
    p3(x,cam,[(X,420,29),(1250,420,29),(1250,-560,29),(X,-560,29)],fl); ext(x,cam,D1,X,1180,col=rk)
    if top>8: dam(x,cam,top=top,cut=X,t=t)
    p3(x,cam,[(X,-116,29),(1250,-116,29),(1250,-560,29),(X,-560,29)],fl); water(x,cam,TAIL,-540,-6500,X,6000,'dusk',t); ext(x,cam,D2,X,1180,col=rk); land(x,cam,eng2._dn,TAIL,xmin=X)
    for u,v in((520,9000),(-580,-6500)): p3(x,cam,[(X,u,66),(X,v,66),(X,v,20),(X,u,20)],'#3d8fe0')
    cutwall(x,cam,X,0. if top<=8 else top,20.,20.,t=t)
    for P in(D1,D2): v=poly3(cam,[(X,y,z) for y,z in P]); v is not None and x.poly(v,'#8b7a68',1,stroke='#e2c79a',w=3)
def timeline(x,t,q,D):
    b=[c[0] for c in q]; cam=Keys3([(0,560,-60,70,30,12,900,1180,560),(b[2],560,-60,70,44,9,700,1200,540),(b[4],560,-70,88,52,8,620,1230,540),(b[7],560,-80,90,46,8,600,1230,540),(D,560,-80,90,40,8,590,1230,540)])(t)
    top=4.; lake=TAIL
    for s,d,v in((b[2]+1.5,b[3]-b[2]-1.6,96),(b[3]-.1,2.2,150),(b[4]-.3,1.8,185)): top=mix(top,v,ss((t-s)/d))
    for s,d,v in((b[3]+.8,2.2,135),(b[4]+.4,1.6,150),(b[5]+.2,2.4,175)): lake=mix(lake,v,ss((t-s)/d))
    dry=sg(t,b[2]+.3,.9)*(1-sg(t,b[3]+.1,.7))
    if dry<1: scene3(x,cam,t,cut=560,top=0. if t<b[2]+1.4 else 185. if top>184.5 else top,lake=min(lake,max(TAIL,top-8) if top>TAIL else TAIL))
    grp(x,dry,lambda:drybed(x,cam,t,top))
    if b[0]<t<b[2]+.4:
        for i in range(4): f0=((t*.10+i*.27)%1); yy=60+760*f0; xx=float(center(np.array(yy)))+840; zz=float(ground_h(np.array(xx),np.array(yy))); p=cam.p1(xx,yy,zz); truck(x,p[0],p[1],cam.sc((xx,yy,zz))*3.4,flip=True,load=i%2==0,a=win(f0,0,1,.12)*sg(t,b[1]-.2,.4)*(1-sg(t,b[2],.4)))
    if top>184:
        g=sg(t,b[6]+.2,.6); P=smooth2([cam.p1(560,y,z) for y,z in PEN])
        for i in range(16): f0=(i/16+t*.5)%1; k=f0*(len(P)-1); j=min(int(k),len(P)-2); p=mix(P[j],P[j+1],k-j); x.circ(p[0],p[1],6,'#d6ecff',g)
        p=cam.p1(560,-142,124); x.text('32 running',p[0],p[1]-34,44,'steel',g*(1-sg(t,b[7]-.2,.3)),'c','b',sh=1)
    ev=[('December 1994','Work begins',b[1]),('November 1997','River blocked',b[2]),('2003','First power',b[3]),('May 2006','Full height',b[4]),('October 2010','Highest water level',b[5]),('July 2012','All 32 main turbines',b[6])]; X=120; aa=1-sg(t,b[7]-.2,.4)
    if aa>0:
        x.rect(60,150,470,690,'#0b1722',.55*aa*sg(t,b[0]+.3),r=12); g=cl(sum(sg(t,e[2],.5) for e in ev)-1,0,5); x.line(X,210,X,210+5*112,'mut',4,.5*aa); x.line(X,210,X,210+g*112,'cut',6,aa)
        for i,(d,s,st) in enumerate(ev): k=sg(t,st,.4); y=210+i*112; x.circ(X,y,13,'cut' if k>.5 else '#42545e',aa); x.text(d,X+40,y+6,42,'txt',aa*k,'l','b',sh=1); x.text(s,X+40,y+44,32,'#dfe6e8',aa*k,'l','sb',sh=1)
    k=sg(t,b[7]+.5,.4); big(x,'$30 to $60 billion',90,330,120,'steel',k); x.text('depending on who is counting',96,392,44,'txt',sg(t,b[7]+1.4),'l','b',sh=1)
    gauge(x,'left' if t>b[4] else 'whole')

# 16 --------------------------------------------------------------
def ending(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]; L=[s1-s0 for s0,s1 in q]
    m=b[2]+L[2]*.62
    if t<b[2]+.4:
        cam=Keys3([(0,40,-60,95,40,10,1500,1100,540),(b[1],40,-55,92,56,7,620,1240,520),(b[1]+L[1]*.5,40,-60,92,48,8,700,1240,520),(b[2]+.4,40,-60,96,40,8,760,1240,520)])(t); scene3(x,cam,t,cut=40,spill=sg(t,b[1]+L[1]*.45,.8))
    if t>=m-.1:
        if t<b[3]: cam=Keys3([(m-.2,0,900,150,8,16,2500,1100,520),(b[3],0,1200,150,16,18,2600,1100,520)])(t); f=lambda:scene3(x,cam,t,spill=1.)
        else: cam=Keys3([(b[3]-.1,-60,-60,92,48,9,900,420,540),(D,-60,-60,92,60,8,820,400,540)])(t); f=lambda:scene3(x,cam,t,cut=-60,spill=1.)
        f()
    if b[2]-.1<t<m+.4:
        def f2(): cam=Keys3([(b[2]-.2,60,-60,110,62,15,1250,960,560),(m+.5,60,60,110,72,14,1250,960,560)])(t); lockcut(x,cam,t,lambda k,ln:mix(LV[k+1],LV[k],.5+.5*math.sin(t*.8+k*math.pi+ln*1.5)),[(0,4,-190),(0,2,300),(1,3,0),(1,1,560)])
        grp(x,sg(t,b[2]-.1,.4)*(1-sg(t,m,.4)),f2)
    a=win(t,b[1],b[3]-.1,.4)
    if a>0:
        for i,(s,st) in enumerate((('Heavy enough to stay put',b[1]+L[1]*.22),('Gates that let go in time',b[1]+L[1]*.58),('A staircase for ships',b[2]+.2),("A valley that's gone",b[2]+L[2]*.72))):
            k=a*sg(t,st,.4); y=250+i*96; x.rect(110,y-44,9,58,'cut',k); x.text(s,142,y,50,'txt',k,'l','b',sh=1)
    k=sg(t,b[3]+.2,.6)
    if k>0:
        x.rect(0,0,W,H,'ink',.38*k); x.text('WHAT SHOULD WE CUT NEXT?',740,250,96,'txt',k,'l','an',sh=.8); x.text('Tell me in the comments',744,316,50,'cut',sg(t,b[3]+1.6),'l','b',sh=1); kk=sg(t,e+.4,.6)
        if kk>0: x.rect(740,400,620,349,'#0b1722',.7*kk,stroke='txt',lw=3,r=12,sa=.5*kk); x.circ(1550,574,120,'#0b1722',.7*kk,stroke='txt',w=3); x.text('Next video',1050,590,34,'mut',.8*kk,'c','sb'); x.text('Subscribe',1550,586,34,'mut',.8*kk,'c','sb')
