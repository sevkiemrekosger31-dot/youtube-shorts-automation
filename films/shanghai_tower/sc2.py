from eng2 import *
from eng2 import _line,_lm
from sc1 import zonesec,car,person,ibeam,skier

# 9 ---------------------------------------------------------------
def tband(x,x0,y0,x1,y1,h,bad=0.,n=6,a=1.,k=1.):
    """steel truss between two uprights; when its ends sit at different heights it takes an S shape"""
    col=mixc(P['steel'],P['cut'],bad); N=24; pt=lambda f,o:(mix(x0,x1,f),mix(y0,y1,ss(f))+o); m=max(1,int(N*k))
    for o in(0,h): wiggle(x,[pt(i/N,o) for i in range(m+1)],col,13,a)
    for i in range(n):
        if (i+1)/n<=k+.01: p,q_=pt(i/n,0 if i%2 else h),pt((i+1)/n,h if i%2 else 0); x.line(*p,*q_,col,8,a)
    for f in(0,1):
        if f<=k: x.line(*pt(f,0),*pt(f,h),col,13,a)
def joint(x,X,Y,s,off,lock=0.,t=0.,a=1.,lab=1.):
    """truss end and core plate, bolts in long slots. off: how far the arm has slid, in px at s=1"""
    c=x.c; c.save(); c.translate(X,Y); c.scale(s,s)
    x.conc(-420,-360,250,720,a,gap=16); x.rect(-186,-250,34,500,'#8fa3ab',a)
    x.rect(-170,-190,500,380,'#c9d3d6',a,r=10); 
    for i in range(3):
        for j in range(2): x.rect(-20+i*120-17,-95+j*190-72,34,144,'ink',a,r=17)
    x.poly([(-70,-150+off),(560,-150+off),(560,-110+off),(330,-96+off),(330,96+off),(560,110+off),(560,150+off),(-70,150+off)],mixc(P['steel'],P['good'],lock*.55),.78*a,stroke='ink',w=3)
    x.rect(330,-150+off,470,40,mixc(P['steel'],P['good'],lock*.55),a); x.rect(330,110+off,470,40,mixc(P['steel'],P['good'],lock*.55),a); x.line(330,-96+off,560,130+off,mixc(P['steel'],P['good'],lock*.55),30,a); x.line(560,130+off,790,-130+off,mixc(P['steel'],P['good'],lock*.55),30,a)
    for i in range(3):
        for j in range(2):
            u,v=-20+i*120,-95+j*190; x.rect(u-17,v-72,34,144,'ink',.55*a*(1-.6*lock),r=17,stroke='ink',lw=2); hx_=[(u+25*math.cos(k*math.pi/3),v+off+25*math.sin(k*math.pi/3)) for k in range(6)]; x.poly(hx_,mixc(hx('#5f7680'),P['good'],lock),a,stroke='ink',w=3); x.circ(u,v+off,10,'#dfe7ea',a)
    if lock>0:
        r=np.random.default_rng(int(t*18))
        for u,v in((-70,-150+off),(-70,150+off),(330,-150+off)):
            if lock<.98:
                for i in range(9): an=r.random()*6.28; d=20+r.random()*70; x.line(u,v,u+d*math.cos(an),v+d*math.sin(an),'#fff2b0',4,.9*a)
        x.line(-70,-150+off,mix(-70,330,lock),-150+off,'good',14,a); x.line(-70,150+off,mix(-70,330,lock),150+off,'good',14,a)
    c.restore()
def gevsek(x,t,q,D):
    b=[c[0] for c in q]
    def f0():
        L0=q[0][1]-b[0]; L1=q[1][1]-b[1]; paint(x,sky('flat')); grid(x,.05); G=690; sk=92*ss((t-b[0]-L0*.45)/(b[2]-b[0]-L0*.45)); sc=22*ss((t-b[0]-L0*.45)/(b[2]-b[0]-L0*.45)); cx=560
        dip=lambda u:sc+(sk-sc)*math.exp(-((u-cx)/190)**2); xs=list(range(72,1050,14))+[1050]; x.poly([(u,G+58+dip(u)) for u in xs]+[(1050,H),(72,H)],LAY[1][3]); x.poly([(u,G+150+.6*dip(u)) for u in xs]+[(1050,H),(72,H)],LAY[2][3])
        x.poly([(u,G+dip(u)) for u in range(130,995,14)]+[(u,G+58+dip(u)) for u in range(990,129,-14)],'cutd',1,stroke='txt',w=2,sa=.5)
        x.line(72,G+58,130,G+58,'#f3d9a8',4); x.line(995,G+58,1050,G+58,'#f3d9a8',4)
        x.conc(cx-110,150+sk,220,G-150,gap=14); 
        for X in(210,910): x.conc(X-38,190+sc,76,G-190,gap=12)
        kt=sg(t,b[1]-.2,.7); bad=ss((sk-sc-26)/40)*kt
        for yy in(250,470):
            if kt>0: tband(x,cx+110,yy+sk,872,yy+sc,78,bad,k=kt); tband(x,cx-110,yy+sk,248,yy+sc,78,bad,k=kt)
        x.line(72,150,1050,150,'mut',2,.7,dash=[10,10]); x.text('Core',cx,250 if kt<.5 else 220+sk,40,'ink',1,'c','b'); p=sg(t,b[0]+L0*.5,.5)
        for X,v in((cx,sk),(210,sc),(910,sc)): x.arrow(X,600+v*.4,X,640+v*1.1,'ink',12,p)
        X0=1110; x.text('How far they have settled',X0,240,34,'mut',p,'l','sb'); wd=520
        for Y,n,v,col in((330,'Core',sk/96,'cut'),(480,'Columns',sc/96,'steel')): x.rect(X0,Y,wd,76,'#22394a',p,r=8); x.rect(X0,Y,max(8,wd*v),76,col,p,r=8); x.text(n,X0,Y-16,40,'txt',p,'l','b')
        k=sg(t,b[1]+L1*.66,.5); x.text('Truss gets bent',X0,690,64,'cut',k,'l','b'); x.text('Steel this stiff can’t follow',X0+2,744,34,'txt',k,'l','sb'); note(x,'Settling exaggerated')
    part(x,t,0,b[2],f0)
    def f1():
        flat(x); L=q[2][1]-b[2]; k=eo((t-b[2]-.1)/1.); c=x.c; joint(x,660,500,1.0,20*math.sin(t*2.6)*sg(t,b[2]+L*.62,.6)); 
        x.text('Core',365,206,44,'ink',1,'c','b'); x.lab(1050,372,1180,190,'Truss arm',sg(t,b[2]+.6),size=48,col='steel'); x.lab(760,560,1180,760,'Long slots, loose bolts',sg(t,b[2]+L*.6),size=48); a=sg(t,b[2]+L*.7); 
        x.arrow(1400,470,1400,390+8*math.sin(t*4),'good',14,a); x.arrow(1400,530,1400,610+8*math.sin(t*4),'good',14,a); note(x,'Schematic joint')
    part(x,t,b[2],b[3],f1)
    def f2():
        flat(x); L=q[3][1]-b[3]; g=(t-b[3])/(b[4]-b[3]); top=mix(150,ROOF,ss(g*.95)); cam=Cam((0,0,316),-22+t*1.2,6,3000,3000*1.02,330,505); x.line(150,Y0:=505+316*1.02+8,510,Y0,'mut',4); inner(x,cam,top=top,core=min(ROOF+14,top+30)); 
        for j in range(4): an=j*1.57+.4; crane(x,cam,min(ROOF,top+16),an+t*.3,(17*math.cos(an),17*math.sin(an)))
        s1=ss((t-b[3]-L*.30)/1.); s2=ss((t-b[3]-L*.56)/1.); off=-44+62*s1-28*s2+4*math.sin(t*3)*sg(t,b[3]+L*.8); joint(x,1010,500,.80,off,lab=0)
        for Yy,s0,st,col in((250,'Core sinks a little',b[3]+L*.30,'cut'),(320,'Columns sink a little',b[3]+L*.56,'steel')): x.text(s0,1130,Yy-60,46,col,sg(t,st),'l','b',sh=1)
        x.text('The joint just slides',1130,810,50,'good',sg(t,b[3]+L*.82),'l','b',sh=1); note(x,'Schematic joint')
    part(x,t,b[3],b[4],f2)
    def f3():
        flat(x); L=q[4][1]-b[4]; cam=Cam((0,0,316),-14+t*1.2,6,3000,3000*1.02,330,505); x.line(150,835,510,835,'mut',4); inner(x,cam,top=ROOF); 
        for i in range(8): z=ZB[i+1]-4.5; th=np.linspace(0,2*np.pi,41); r=RI[i]+.6; Q=cam.pj(np.column_stack([r*np.cos(th),r*np.sin(th),np.full(41,z)])); x.poly(Q,None,stroke=mixc(P['steel'],P['good'],sg(t,b[4]+L*.5+i*.1,.3)),w=9,sa=sg(t,b[4]+.2+i*.05,.4))
        lk=ss((t-b[4]-L*.5)/1.8); joint(x,1010,500,.80,-10,lk,t,lab=0); x.text('Topped out',330,150,44,'steel',sg(t,b[4]+.4),'c','b'); big(x,'LOCKED',1130,240,110,'good',sg(t,b[4]+L*.62)); note(x,'Schematic joint')
    part(x,t,b[4],D,f3)
    gauge(x,(0,ROOF),txt='Frame')

# 10 --------------------------------------------------------------
def rodpos(n=25): return [2*math.pi*(i+.5)/n for i in range(n)]
def hung(x,cam,z0,z1,rods=1.,rings=1.,glass=0.,arms=0.,slab=1.,t=0.,sway=0.,ringcol='#c9d3d6',armcol='good'):
    """one zone of the outer skin: rods from the machine floor above, pipe rings, struts, glass"""
    c=x.c; N=25; lv=np.arange(z1-4.5,z0+1,-4.5); px=cam.sc((0,0,(z0+z1)/2)); r_=ri((z0+z1)/2)
    th=np.linspace(0,2*np.pi,97); front=lambda a,z:(cam.pos[0]*math.cos(a)+cam.pos[1]*math.sin(a))>float(R(a,z))*.86
    def ringpts(z,f=1.): rr=R(th,z)*f; return np.stack([rr*np.cos(th)+sway*(z1-z)/(z1-z0),rr*np.sin(th),np.full(97,z)],1)
    def draw(fr):
        for k,z in enumerate(lv):
            q=cl(rings*len(lv)-k)
            if q<=0: continue
            Q=cam.pj(ringpts(z)); vis=[front(a,z)==fr for a in th]; c.new_path(); on=False
            for p,v in zip(Q,vis):
                if v: (c.line_to if on else c.move_to)(*p); on=True
                else: on=False
            x.col(ringcol,q*(1 if fr else .45)); c.set_line_width(max(2,.5*px)); c.stroke()
            if arms>0:
                for a in rodpos():
                    if front(a,z)!=fr: continue
                    rr=float(R(a,z)); A=cam.p1(rr*math.cos(a)+sway*(z1-z)/(z1-z0),rr*math.sin(a),z); m=mix(rr,r_,cl(arms*1.6-k/len(lv)*.6)); B=cam.p1(m*math.cos(a),m*math.sin(a),z); x.line(*A,*B,armcol,max(1.6,.32*px),.9 if fr else .35)
        for a in rodpos():
            if front(a,(z0+z1)/2)!=fr or rods<=0: continue
            zz=z1-(z1-z0-2)*rods; ps=[]
            for z in np.linspace(z1,zz,8): rr=float(R(a,z))*.985; ps.append(cam.p1(rr*math.cos(a)+sway*(z1-z)/(z1-z0),rr*math.sin(a),z))
            wiggle(x,ps,'steel',max(1.6,.26*px),1. if fr else .4)
    draw(False); inner(x,cam,z0=z0,top=z1,cap=False,style='conc')
    if glass<1: draw(True)
    if glass>0:
        n=72; cells=[(k,j) for k in range(len(lv)) for j in range(n)]
        for k,z in enumerate(lv):
            zb=z-4.5 if k<len(lv)-1 else z0+1.2
            for j in range(n):
                q=cl(glass*(len(lv)+5)-k-((j*7)%n)/n*5)
                if q<=0: continue
                a0,a1=th[0]+j*2*math.pi/n,(j+1)*2*math.pi/n; am=(a0+a1)/2
                if not front(am,z): continue
                pt=lambda a,zv:(lambda rr:cam.p1(rr*math.cos(a)*(1+.5*(1-q))+sway*(z1-zv)/(z1-z0),rr*math.sin(a)*(1+.5*(1-q)),zv))(float(R(a,zv))*1.012); nr=np.array([math.cos(am),math.sin(am)]); x.poly([pt(a0,zb),pt(a1,zb),pt(a1,z),pt(a0,z)],wallcol(nr,z,'glass'),.80*q,stroke='#eaf6f4',w=max(1,.07*px),sa=.55*q)
    if slab>0: tower(x,cam,z0=z1,top=z1+9,a=slab,notch=False); 
def person2(x,X,Y,h,col='txt',a=1.): human(x,X,Y,h,col,a,helmet=False)
def curtain(x,X,Y,w,h,t,a=1.,rail=True):
    """shower curtain on rings"""
    if rail:
        x.line(X-40,Y,X+w+40,Y,'#c9d3d6',14,a)
        for i in range(9): x.circ(X+12+i*(w-24)/8,Y+16,15,None,a,stroke='steel',w=5)
    pts=[(X+w*i/40,Y+30+5*math.sin(i*math.pi/2.5)) for i in range(41)]; bot=[(X+w*i/40+16*math.sin(t*1.6+i*.12),Y+h+10*math.sin(i*math.pi/2.5+t)) for i in range(41)]; x.poly(pts+bot[::-1],'glass',.55*a,stroke='glass',w=4,sa=a)
    for i in range(1,8): k=i*5; x.line(*pts[k],*bot[k],'txt',3,.35*a)
def cephe(x,t,q,D):
    b=[c[0] for c in q]; Ls=[v[1]-v[0] for v in q]
    def f0():
        cam=Keys([(0,300,-34,8,1300,960,540),(b[0]+1.6,310,-26,8,900,900,540),(b[1]+.4,206,-14,10,420,860,520)])(t); world(x,cam); g=sg(t,b[0]+.1,1.); fall=ss((t-b[0]-Ls[0]*.62)/1.3)
        inner(x,cam); 
        if g<1: tower(x,cam,a=1-g)
        a=(1-sg(t,b[0]+Ls[0]*.74,.8))*g
        if a>0: tower(x,cam,style='blue',skin=.42*a,zoff=-260*fall**2,lines=True,crown=True)
        x.text('Nothing to stand on',1080,300,66,'cut',sg(t,b[0]+Ls[0]*.66),'l','b',sh=1)
    part(x,t,0,b[1],f0)
    def sect(fx,Yf,n,S,gx,a=1.):
        """floors on the left, open air on the right"""
        g=C.LinearGradient(fx,0,W,0); g.add_color_stop_rgb(0,*hx('#1d4350')); g.add_color_stop_rgb(1,*hx('#5b7f88')); x.c.set_source(g); x.c.paint(); x.rect(0,0,fx,H,'inner')
        for i in range(n): y=Yf-i*4.5*S; x.conc(0,y,fx,30); x.rect(0,y+30,fx-40,5,'#33424c')
    def f1():
        S=66; fx=620; Yf=790; sect(fx,Yf,4,S,0); k=sg(t,b[1]+Ls[1]*.5,.6); human(x,520,Yf,1.78*S); human(x,300,Yf-4.5*S,1.78*S,helmet=False,col='mut')
        gx=1290; c=x.c; x.line(gx,120,gx,H,'glass',6,.9*k,dash=[22,18]); x.dim(fx+10,Yf-60,gx-10,Yf-60,'only air',sg(t,b[1]+Ls[1]*.55,.8),size=76,off=26); x.text('The glass goes here',gx+30,250,46,'glass',k,'l','b',sh=1); x.text('Floors stop here',fx-40,Yf-9*S+90,42,'cut',sg(t,b[1]+.4),'r','b',sh=1)
        r=np.random.default_rng(3)
        for i in range(14): u=(r.random()+t*.05)%1; X=fx+40+u*(gx-fx-60); y0=160+r.random()*600; x.line(X,y0,X+50,y0-4,'txt',2,.18*win(u,0,1,.2))
        for i in range(3): yy=Yf-4.5*S*i+15; cross(x,(fx+gx)/2,yy+(0 if i else 0),1,0)
    part(x,t,b[1],b[2],f1)
    def f2():
        flat(x); L=Ls[2]; kk=sg(t,b[2]+L*.42,.5); x.line(860,150,860,860,'mut',2,.4)
        # left: standing glass buckles
        bk=ss((t-b[2]-.4)/1.5); pts=[(330+90*bk*math.sin(math.pi*i/24)*(1+.1*math.sin(t*5)),760-560*i/24*(1-.05*bk)) for i in range(25)]; wiggle(x,pts,'glass',20); 
        for i in range(0,25,3): x.line(pts[i][0]-11,pts[i][1],pts[i][0]+11,pts[i][1],'#dfe7ea',3)
        x.line(150,770,560,770,'mut',6); x.arrow(pts[-1][0],120,pts[-1][0],pts[-1][1]-12,'cut',14); cross(x,560,480,90,sg(t,b[2]+.9,.6)); x.text('Standing, it buckles',355,832,38,'cut',sg(t,b[2]+1.),'c','b')
        curtain(x,1040,180,500,500,t,kk); x.rect(1000,640,580,116,'#e9eef0',kk,r=40); x.rect(1000,640,580,26,'#c9d3d6',kk,r=12); x.rect(1050,754,40,22,'#c9d3d6',kk); x.rect(1490,754,40,22,'#c9d3d6',kk); tick(x,1620,250,46,sg(t,b[2]+L*.72,.6)) ; x.text('Hanging, it stays straight',1290,832,38,'good',sg(t,b[2]+L*.62),'c','b')
    part(x,t,b[2],b[3],f2)
    def f3():
        S=20; fx=560; L=Ls[3]; g=C.LinearGradient(fx,0,W,0); g.add_color_stop_rgb(0,*hx('#1d4350')); g.add_color_stop_rgb(1,*hx('#4f7480')); x.c.set_source(g); x.c.paint(); x.rect(0,0,fx,H,'inner'); gx=fx+int(12*S)
        Y0=330
        for i in range(1,9): x.conc(0,Y0+i*4.5*S,fx,14,gap=9)
        x.rect(0,Y0-9*S+20,gx+34,9*S-20,'#6a4a2c'); x.conc(0,Y0-14,gx+34,20,gap=10); x.conc(0,Y0-9*S+6,gx+34,16,gap=10)
        for i in range(5): u0,u1=fx-60+i*60,fx+i*60; x.line(u0,Y0-14 if i%2 else Y0-9*S+22,u1,Y0-9*S+22 if i%2 else Y0-14,'steel',9)
        k=ss((t-b[3]-.2)/2.4); ye=mix(Y0,H+20,k)
        for u in(gx-16,gx+10): x.line(u,Y0+4,u,ye,'steel',7); x.rect(u-13,Y0-4,26,18,'#c9d3d6')
        human(x,430,Y0+4*4.5*S,1.78*S); human(x,250,Y0+2*4.5*S,1.78*S,helmet=False,col='mut'); human(x,330,Y0+6*4.5*S,1.78*S,helmet=False,col='mut')
        x.text('Machine floor above',76,Y0-70,38,'txt',sg(t,b[3]+.8),'l','b',sh=1); x.lab(gx+14,480,1010,300,'Steel rods',sg(t,b[3]+.6),size=52,col='steel')
        a=sg(t,b[3]+L*.55,.4)
        if a>0:
            q0=eo((t-b[3]-L*.55)/.6); X,Y,Rr=1290,590,240*q0; x.line(gx+16,600,X-Rr*.98,Y-30,'txt',3,a); x.circ(X,Y,Rr,'#0b1722',.94*a,stroke='txt',w=5)
            if q0>.9: x.circ(X-100,Y+10,78,'steel',a,stroke='txt',w=3); x.hatch([(X-155,Y-45),(X-45,Y-45),(X-45,Y+65),(X-155,Y+65)],'#b98d28',a=.5*a); x.circ(X+100,Y+10,65,'#c9d3d6',a,stroke='txt',w=3); x.circ(X+100,Y+10,54,'#8fa3ab',a); x.circ(X+100,Y+24,14,'#5f7680',a); x.rect(X+94,Y-18,12,38,'#dfe7ea',a,r=6); x.dim(X-178,Y-96,X-22,Y-96,'≈ 3 in',1,size=54,off=18,a=a); x.text('Rod',X-100,Y+134,38,'steel',a,'c','b'); x.text('Soda can',X+100,Y+134,38,'txt',a,'c','b')
        x.text('Same scale',1290,866,30,'mut',a,'c','sb')
    part(x,t,b[3],b[4],f3)
    cam3=lambda u:Cam((0,0,204),-34+u*2.2,16,190,1500,680,500)
    def f4():
        flat(x); L=Ls[4]; u=t-b[4]; cam=cam3(u); hung(x,cam,172,231,rods=1.,rings=cl((u-.1)/(L*.42)),glass=cl((u-L*.58)/(L*.40))); k=sg(t,b[4]+.8); p=cam.p1(float(R(-.55,211))*math.cos(-.55),float(R(-.55,211))*math.sin(-.55),211); x.lab(p[0],p[1],1200,330,'Pipe rings',k,size=54,sub='One at every level'); p=cam.p1(float(R(-.55,186))*math.cos(-.55),float(R(-.55,186))*math.sin(-.55),190); x.lab(p[0],p[1],1200,600,'Glass on the rings',sg(t,b[4]+L*.64),size=48,col='glass'); x.text('Machine floor',1200,200,40,'mut',sg(t,b[4]+.3),'l','sb')
    part(x,t,b[4],b[5],f4)
    def f5():
        flat(x); L=Ls[5]; u=t-b[5]; ar=cl((u-.1)/1.4); sw=2.2*math.sin(u*3)*(1-ss((u-.2)/1.4)); hung(x,cam3(Ls[4]+.4+u),172,231,arms=ar,sway=sw); 
        for i in range(5): x.arrow(90+16*math.sin(t*4+i),260+i*110,230+16*math.sin(t*4+i),260+i*110,'txt',11,sg(t,b[5]+L*.5)); 
        cx,cy,S=1400,560,4.6; z=205; k=sg(t,b[5]+.3,.4); xf=lambda p:np.stack([cx+p[:,0]*S,cy-p[:,1]*S],1); x.poly(xf(outline(z)),'#1d4350',k,stroke='#c9d3d6',w=7,sa=k); x.circ(cx,cy,ri(z)*S,'#3a2a26',k,stroke='cut',w=5)
        for i,a in enumerate(rodpos()): rr=float(R(a,z)); m=mix(ri(z),rr,cl(ar*2-i/25)); x.line(cx+ri(z)*S*math.cos(a),cy-ri(z)*S*math.sin(a),cx+m*S*math.cos(a),cy-m*S*math.sin(a),'good',6,k)
        x.text('Steel arms',1400,270,60,'good',k,'c','b'); x.text('Seen from above',1400,830,30,'mut',k,'c','sb'); x.text('Floors',cx,cy+14,38,'txt',k,'c','b')
    part(x,t,b[5],b[6],f5)
    def f6():
        L=Ls[6]; S=1; g=C.LinearGradient(560,0,W,0); g.add_color_stop_rgb(0,*hx('#1d4350')); g.add_color_stop_rgb(1,*hx('#4f7480')); x.c.set_source(g); x.c.paint(); k=sg(t,b[6]+L*.42,.8); off=104*k*math.sin((t-b[6]-L*.42)*1.7); gx=760
        x.rect(0,0,420,H,'inner'); x.conc(0,300,420,60); x.rect(0,300+60,380,8,'#33424c')
        x.rect(0,700,980,H,'#6a4a2c'); x.conc(0,690,980,60); x.text('Machine floor below',90,810,38,'txt',1,'l','b',sh=1)
        x.rect(gx-10,120,22,430+off-0,'glass',.9); x.rect(gx+20,120,16,430+off,'glass',.6); x.rect(gx-26,540+off,76,26,'#c9d3d6',stroke='ink',lw=2); x.line(gx-60,120,gx-60,470+off,'steel',12); x.circ(gx-60,480+off,30,'#c9d3d6',stroke='ink',w=3); x.line(gx-60,480+off,gx-10,480+off,'#c9d3d6',12)
        x.rect(gx-18,560+off,60,110,'#8fa3ab',.95); x.rect(gx-52,450,20,246,'#5f7680'); x.rect(gx+54,450,20,246,'#5f7680')
        x.line(420,480+off,gx-88,480+off,'good',10) ; x.circ(420,480+off,11,'good'); x.arrow(gx+190,430+off*.0+0,gx+190,330,'good',14,k); x.arrow(gx+190,520,gx+190,620,'good',14,k)
        x.line(gx+90,480-104,gx+330,480-104,'mut',3,k,dash=[10,8]); x.line(gx+90,480+104,gx+330,480+104,'mut',3,k,dash=[10,8]); x.line(gx+60,480+off,gx+330,480+off,'txt',4,k)
        big(x,'4½ in',1160,520,170,'txt',sg(t,b[6]+L*.62)); x.text('up and down, in one zone',1166,580,38,'steel',sg(t,b[6]+L*.7),'l','sb',sh=1); x.lab(gx+30,620,1160,740,'Sliding edge',sg(t,b[6]+.8),size=46)
    part(x,t,b[6],b[7],f6)
    def f7():
        flat(x); L=Ls[7]; u=t-b[7]; k=eo((u-.2)/2.2); big(x,'20,000+' if k>.98 else f'{int(20000*k):,}',96,290,150,'txt',sg(t,b[7]+.2)); x.text('panels of glass',100,346,42,'txt',sg(t,b[7]+.4),'l','sb'); k2=sg(t,b[7]+L*.55); big(x,'7,000+' if u>L*.55+.95 else f'{int(7000*eo((u-L*.55)/1.2)):,}',980,290,150,'steel',k2); x.text('different shapes',984,346,42,'txt',k2,'l','sb')
        r=np.random.default_rng(11); n=0
        for row in range(3):
            X=100
            for j in range(16):
                w=112*(1-.036*j)*(1-.05*row); h=138; sk=(-24+3.6*j)*(1 if row%2==0 else .7)+row*5; h1=h*(1-.012*j); st=b[7]+.3+n*.045; kk=eo((t-st)/.5); n+=1
                if X+w>1660: break
                if kk>0:
                    y0=400+row*160; x.c.save(); x.c.translate(X+w/2,y0+h/2); x.c.rotate(.0); x.c.scale(.4+.6*kk,.4+.6*kk); p=[(-w/2+sk/2,-h/2),(w/2+sk/2,-h/2+4*math.sin(j)),(w/2-sk/2,h1-h/2),(-w/2-sk/2,h1-h/2-3*math.cos(j))]; G=C.LinearGradient(-w/2,-h/2,w/2,h/2); G.add_color_stop_rgba(0,*hx('#a8dbe2'),kk); G.add_color_stop_rgba(.55,*hx('#3f7f92'),kk); G.add_color_stop_rgba(1,*hx('#e8b98a'),kk); x.c.move_to(*p[0]); [x.c.line_to(*v) for v in p[1:]]; x.c.close_path(); x.c.set_source(G); x.c.fill_preserve(); on=(j*5+row*3)%7==int(u*2.2)%7 and k2>.3; x.col('steel' if on else '#dfe7ea',kk); x.c.set_line_width(7 if on else 2.5); x.c.stroke(); x.c.restore()
                X+=w+14
    part(x,t,b[7],b[8],f7)
    def f8():
        cam=Keys([(b[8]-.2,330,-24,16,1500,960,560),(D,250,-8,20,1300,960,560)])(t); world(x,cam,'night'); g=mix(180,470,ss((t-b[8])/(D-b[8]))); build(x,cam,g,520,560,t=t); r=np.random.default_rng(17); L=Ls[8]; pts=[]
        for i in range(30):
            a=2*math.pi*i/30+.1*r.random(); d=330+150*r.random(); X,Y=d*math.cos(a),d*math.sin(a)*.9
            if Y<0: Y*=.55
            pts.append((X,Y))
        for i,(X,Y) in enumerate(pts):
            k=sg(t,b[8]+L*.42+i*.05,.3)
            if k<=0: continue
            z=mix(60,g-10,((i*7)%30)/30); a=math.atan2(Y,X); tz=float(scale(z)); A=cam.p1(X,Y,4); B=cam.p1(tz*math.cos(a),tz*math.sin(a),z); x.line(*A,mix(A[0],B[0],k),mix(A[1],B[1],k),'#7dff9a',3.4,(.95 if Y<200 else .45)*(.7+.3*math.sin(t*9+i))); x.circ(*A,6,'#7dff9a',k); x.circ(*B,6,'#ffffff',k*(1 if Y<60 else .3))
        big(x,'30',1180,330,220,'#7dff9a',sg(t,b[8]+L*.62)); x.text('laser points',1186,392,50,'txt',sg(t,b[8]+L*.66),'l','b',sh=1)
    part(x,t,b[8],D,f8)
    gauge(x,(0,ROOF) if t<b[3] or t>b[7] else (172,240),txt='Facade' if t<b[3] or t>b[7] else 'One zone')

# 11 --------------------------------------------------------------
def climber(x,X,Y,h,ph,col='txt',a=1.,flip=1):
    """hooded figure on a ladder; Y = feet. ph alternates arms and legs"""
    u=h/7.6; s=math.sin(ph); f=lambda p,q_:(X+flip*p*u,Y-q_*u)
    for sg0 in(-1,1): k=.5+.5*s*sg0; x.line(*f(0,3.2),*f(1.0,2.2+.9*k),col,u*.78,a); x.line(*f(1.0,2.2+.9*k),*f(1.35,.35+1.5*k),col,u*.66,a)
    x.line(*f(0,3.2),*f(.25,5.7),col,u*1.6,a)
    for sg0 in(-1,1): k=.5-.5*s*sg0; x.line(*f(.25,5.6),*f(1.0,5.9+.8*k),col,u*.55,a); x.line(*f(1.0,5.9+.8*k),*f(1.6,6.7+1.5*k),col,u*.48,a)
    x.circ(*f(.45,6.9),u*.72,col,a)
def mast(x,X,Y0,Y1,w,a=1.,col='steel',lw=7,n=None):
    n=n or max(1,int((Y0-Y1)/(w*1.0)))
    for s0 in(-1,1): x.line(X+s0*w/2,Y0,X+s0*w/2,Y1,col,lw,a)
    for i in range(n):
        ya,yb=mix(Y0,Y1,i/n),mix(Y0,Y1,(i+1)/n); x.line(X-w/2,ya,X+w/2,yb,col,lw*.55,a); x.line(X+w/2,ya,X-w/2,yb,col,lw*.55,a); x.line(X-w/2,yb,X+w/2,yb,col,lw*.6,a)
def nightcity(x,seed=5,y0=300,n=260,dx=0.,a=1.):
    r=np.random.default_rng(seed)
    for i in range(n): X,Y=r.random()*2200-140+dx*(.4+.6*r.random()),y0+(H-y0)*r.random()**.8; s=(Y-y0)/(H-y0); x.rect(X,Y,3+5*s,2+3*s,'steel' if i%3 else 'glass',a*(.18+.5*r.random()))
def insan(x,t,q,D):
    b=[c[0] for c in q]; Ls=[v[1]-v[0] for v in q]
    def f0():
        cam=Keys([(0,440,-34,6,900,960,560),(b[1]+.4,540,-16,3,560,820,540)])(t); world(x,cam,'night'); tower(x,cam,top=612); 
        for j in range(3): an=j*2.1+.4; crane(x,cam,596,an+t*.06,(11*math.cos(an),11*math.sin(an)),h=26,jib=34)
        k=sg(t,b[0]+.2,.5); m=60
        for sx in(0,1):
            for sy in(0,1): X,Y=(120,150)[0]+sx*1540,150+sy*690; x.line(X,Y,X+(m if not sx else -m),Y,'txt',6,.85*k); x.line(X,Y,X,Y+(m if not sy else -m),'txt',6,.85*k)
        x.circ(1430,206,13,'cut',k*(1 if math.sin(t*5)>-.2 else .25)); x.text('REC',1456,220,40,'txt',k,'l','b',sh=1); big(x,'February 2014',1010,470,110,'txt',sg(t,b[0]+.6)); x.text('The tower was still unfinished',1016,532,38,'steel',sg(t,b[0]+Ls[0]*.62),'l','sb',sh=1)
    part(x,t,0,b[1],f0)
    def f1():
        paint(x,sky('night',760)); moon(x,1450,190); L=Ls[1]; Y=790; x.rect(0,Y,W,H,'#16242f'); 
        for i in range(9): x.rect(980+i*70,Y-300-((i*37)%5)*46,62,H,'#13222e')
        x.rect(620,0,330,Y,'#1c3646'); [x.line(620,40+i*42,950,40+i*42,'#0d1a26',3) for i in range(18)]; [x.line(620+i*47,0,620+i*47,Y,'#294c5d',2) for i in range(8)]
        x.rect(1290,Y-230,220,230,'#3a4a52'); x.poly([(1270,Y-230),(1530,Y-230),(1505,Y-268),(1295,Y-268)],'#52646d'); x.rect(1318,Y-196,110,92,'#ffcf7a',.9); human(x,1374,Y-68,130,col='#26333a',helmet=False) if False else x.circ(1374,Y-140,18,'#26333a'); x.rect(1350,Y-122,48,18,'#26333a',r=8)
        an=2.95+.42*math.sin(t*1.1); c=x.c; gx,gy=1560,Y-118; human(x,1590,Y,165,col='#8fa3ab'); g=C.RadialGradient(gx,gy,10,gx,gy,760); g.add_color_stop_rgba(0,*hx('#fff1c4'),.75); g.add_color_stop_rgba(1,*hx('#fff1c4'),0); c.move_to(gx,gy); c.line_to(gx+820*math.cos(an-.13),gy+820*math.sin(an-.13)*.5); c.line_to(gx+820*math.cos(an+.13),gy+820*math.sin(an+.13)*.5+40); c.close_path(); c.set_source(g); c.fill()
        p=ss((t-b[1]-.1)/(L*.95)); X1=mix(-60,560,p); bob=lambda k:4*abs(math.sin(t*6+k)); 
        for i in range(3): x.rect(120+i*0,Y-0,0,0,'ink')
        for dx_,nm in((0,'Vadim Makhorov'),(120,'Vitaly Raskalov')): runner(x,X1+dx_,Y-bob(dx_),190,t*7+dx_,'#dfe6e8')
        for X in range(-20,1240,150): x.line(X,Y+66,X,Y-150,'#5f7680',7)
        for i in range(7): x.line(0,Y-138+i*34,1230,Y-138+i*34,'#5f7680',1.6,.7)
        for i in range(42): x.line(i*30,Y-150,i*30-60,Y+60,'#5f7680',1.4,.5); x.line(i*30-60,Y-150,i*30,Y+60,'#5f7680',1.4,.5)
        x.text('Vadim Makhorov',110,290,52,'txt',sg(t,b[1]+L*.18),'l','b',sh=1); x.text('Vitaly Raskalov',110,362,52,'txt',sg(t,b[1]+L*.42),'l','b',sh=1)
    part(x,t,b[1],b[2],f1)
    S=30
    def f2(z=0.,close=False):
        L=Ls[2]; paint(x,sky('night',900)); nightcity(x,5,420,dx=-20*(t-b[2])); x.c.save(); 
        if close: zz=1+1.8*ss((t-b[3])/2.); fx,fy=930,500; x.c.translate(960,560); x.c.scale(zz,zz); x.c.translate(-mix(960,fx,ss((t-b[3])/2.)),-mix(560,fy,ss((t-b[3])/2.)))
        Y0=800; X=900; w=66
        x.poly([(560,1300),(620,Y0+30),(1240,Y0-30),(1300,1300)],'#1c4a63'); [x.line(mix(560,620,1)-60*((i+1)/8),Y0+30+i*60,1240+60*(i/8),Y0-30+i*60,'glass',2,.35) for i in range(8)]; x.line(620,Y0+30,1240,Y0-30,'#cfeaec',9); [x.line(640+i*60,Y0+28-i*5.8,630+i*63,1300,'glass',2,.3) for i in range(11)]
        x.rect(X-90,Y0-24,180,34,'#8fa3ab'); mast(x,X,Y0-24,Y0-24-14*S,w); T=Y0-24-14*S; x.rect(X-60,T-14,150,46,'steel'); x.rect(X+44,T-40,50,52,'#c9d3d6'); jx,jy=X+560,T-210; x.line(X,T,jx,jy,'steel',9); x.line(X-10,T-104,jx-180,jy+48,'steel',4); 
        for i in range(14): u,v=mix(X,jx,i/14),mix(T,jy,i/14); u2,v2=mix(X,jx,(i+1)/14),mix(T,jy,(i+1)/14); x.line(u,v-(26 if i%2 else 0),u2,v2-(0 if i%2 else 26),'steel',4)
        x.line(X,T-26,jx,jy-0,'steel',6); x.line(X,T,X-10,T-104,'steel',8); x.line(X-10,T-104,X-130,T-6,'steel',6); x.rect(X-160,T-20,70,56,'#5f7680')
        g=.64*ss((t-b[2]-L*.34)/(L*.66))+.10*cl((t-b[3])/(Ls[3]+.6)); 
        for i in range(2):
            yy=mix(Y0-24,T+70,cl(g*1.25-i*.3)); st=1 if 0<cl(g*1.25-i*.3)<1 else 0; climber(x,X-52,yy,1.78*S*1.45,t*6*st+i*1.4,'txt' if i==0 else '#ffb39e')
        x.c.restore()
        if not close: x.text('The top of the tower',1290 if False else 1270,820,40,'txt',sg(t,b[2]+.4),'l','b',sh=1); x.dim(740,Y0-24,740,T,'≈ 60 ft',sg(t,b[2]+L*.62,.8),size=92,off=30,al='r')
        else: x.text('No ropes',1130,560,120,'cut',sg(t,b[3]+.1),'l','an',sh=1); x.text('Just their grip',1136,634,54,'txt',sg(t,b[3]+Ls[3]*.36),'l','b',sh=1)
    part(x,t,b[2],b[3],f2)
    part(x,t,b[3],b[4],lambda:f2(close=True))
    def f4():
        L=Ls[4]; paint(x,sky('dusk',900)); r=np.random.default_rng(9)
        for i in range(60): X=r.random()*W; h=30+90*r.random(); x.rect(X,900-h,26+40*r.random(),h+200,mixc(hx('#6d7468'),hx('#c98f5e'),r.random()*.8))
        x.rect(0,900,W,H,'#a8794e'); Y=700; k=sg(t,b[4]-.1,.3)
        x.conc(60,Y,1240,46,gap=12); [x.rect(130+i*230,Y+46,34,H,'#8b4a38') for i in range(6)]; x.rect(60,Y-150,8,150,'#e9dcc6'); [x.line(60,Y-150+i*62,1300,Y-150+i*62,'#e9dcc6',4,.55) for i in range(2)]; [x.line(60+i*155,Y-150,60+i*155,Y,'#e9dcc6',5,.55) for i in range(9)]
        # a beam comes in on the crane hook
        yb=mix(80,Y-250,ss((t-b[4]-L*.30)/2.6)); xb=760+16*math.sin(t*1.3); x.line(xb,0,xb,yb-60,'txt',4); x.line(xb,yb-60,xb-170,yb,'txt',3); x.line(xb,yb-60,xb+170,yb,'txt',3); ibeamh(x,xb-230,yb,460,44)
        for i,X in enumerate((190,430,980,1190)): human(x,X,Y,196+(-8,6,2,-4)[i]*1.); x.line(X,Y-150,X+40,Y-88 if False else Y-90,'cut',4); x.line(X+14,Y-120,X+70,Y-150,'cut',4)
        for i,X in enumerate((600,860)): human(x,X,Y,196); x.line(X+(16 if i==0 else -16),Y-150,xb+(-120 if i==0 else 120),yb+44,'#e9dcc6',2.5,.8)
        rr=np.random.default_rng(int(t*18)); wx,wy=1262,Y-40
        for i in range(12): an=rr.random()*6.28; d=16+rr.random()*60; x.line(wx,wy,wx+d*math.cos(an),wy-abs(d*math.sin(an)),'#fff2b0',4,.9)
        x.text('Every day',1390,420,84,'txt',sg(t,b[4]+L*.62),'l','an',sh=1)
    part(x,t,b[4],b[5],f4)
    def f5():
        L=Ls[5]; g=ss((t-b[5]-L*.4)/1.2); w=t*2.4; cam=Keys([(b[5]-.2,470,-24,2,820,900,560),(D,540,-8,3,620,800,560)])(t); world(x,cam); 
        for ph,a in((1,.16),(-1,.16)): tower(x,cam,bend=lambda z:(ph*15*g*(z/632)**1.8,0),a=a*g,lines=False,notch=False)
        tower(x,cam,bend=lambda z:(15*g*math.sin(w)*(z/632)**1.8,0)); p=cam.p1(0,0,632); s0=math.sin(w); x.arrow(p[0]-60,150,p[0]-60-130*max(.05,-s0),150,'cut',14,g*cl(-s0*3)); x.arrow(p[0]+60,150,p[0]+60+130*max(.05,s0),150,'cut',14,g*cl(s0*3)); streaks(x,t,.8*g,n=34,sp=1200)
        x.text('EVERYTHING',1080,430,120,'txt',sg(t,b[5]+L*.58),'l','an',sh=.8); x.text('MOVES',1080,570,140,'cut',sg(t,b[5]+L*.76),'l','an',sh=.8); note(x,'Sway exaggerated',g)
    part(x,t,b[5],D,f5)
    gauge(x,0 if b[1]<t<b[2] else 632 if t<b[5] else (0,HT),txt='Ground' if b[1]<t<b[2] else None if t<b[5] else 'Whole')
def ibeamh(x,X,Y,w,h): x.rect(X,Y,w,h,'steel'); x.rect(X,Y+9,w,h-18,'#b98d28'); x.rect(X,Y,w,h,None,stroke='ink',lw=2)
def runner(x,X,Y,h,ph,col,a=1.):
    u=h/7.6; s=math.sin(ph); hip=(X,Y-3.2*u); sh=(X+.7*u,Y-5.7*u)
    for k in(-1,1): kn=(X+u*(.5+.9*s*k),Y-1.9*u-.3*u*s*k); x.line(*hip,*kn,col,u*.8,a); x.line(*kn,kn[0]-u*(.5-.5*s*k),Y-.1*u-max(0,-s*k)*.7*u,col,u*.62,a)
    x.line(*hip,*sh,col,u*1.5,a)
    for k in(-1,1): el=(sh[0]+u*(.1-.9*s*k),sh[1]+1.3*u); x.line(*sh,*el,col,u*.55,a); x.line(*el,el[0]+u*.9,el[1]-.5*u,col,u*.48,a)
    x.circ(sh[0]+.35*u,sh[1]-1.15*u,u*.74,col,a)

# 12 --------------------------------------------------------------
def swirl(x,X,Y,rx,ry,ph,col,w,a=1.):
    """eddy current: flattened spinning loops with arrow heads"""
    c=x.c
    for f in(1.,.62,.3):
        c.save(); c.translate(X,Y); c.scale(rx*f,ry*f); c.new_sub_path(); c.arc(0,0,1,0,2*math.pi); c.restore(); x.col(col,a*(.5+.5*(1-f))); c.set_line_width(w); c.stroke()
    for f,o in((1.,0),(1.,math.pi),(.62,1.6)):
        an=ph+o; px,py=X+rx*f*math.cos(an),Y+ry*f*math.sin(an); tx,ty=-rx*math.sin(an),ry*math.cos(an); d=math.hypot(tx,ty)+1e-6; tx,ty=tx/d,ty/d; s=w*2.6; x.poly([(px+tx*s,py+ty*s),(px-tx*s*.4-ty*s*.7,py-ty*s*.4+tx*s*.7),(px-tx*s*.4+ty*s*.7,py-ty*s*.4-tx*s*.7)],col,a)
def weight(x,X,Y,w,h,a=1.,txt=None,size=54):
    d=h*.22; x.poly([(X-w/2,Y),(X-w/2+d,Y-d),(X+w/2+d,Y-d),(X+w/2,Y)],'#ffe29a',a); x.poly([(X+w/2,Y),(X+w/2+d,Y-d),(X+w/2+d,Y+h-d),(X+w/2,Y+h)],'#c1962f',a); x.rect(X-w/2,Y,w,h,'steel',a); x.rect(X-w/2,Y,w,h,None,stroke='ink',lw=2,sa=.4*a)
    if txt: x.text(txt,X,Y+h/2+size*.36,size,'ink',a,'c','b')
def sarkac(x,t,q,D):
    b=[c[0] for c in q]; Ls=[v[1]-v[0] for v in q]
    def f0():
        L=Ls[0]; cam=Keys([(0,330,-34,4,1420,960,540),(b[1]+.4,380,-20,4,1240,860,540)])(t); world(x,cam); g=.35+.65*sg(t,b[0]+L*.62,1.); w=t*2.2
        for ph in(1,-1): tower(x,cam,bend=lambda z:(ph*17*g*(z/632)**1.8,0),a=.17,lines=False,notch=False)
        tower(x,cam,bend=lambda z:(17*g*math.sin(w)*(z/632)**1.8,0)); streaks(x,t,.8,n=40,sp=1200); k=sg(t,b[0]+L*.66); A,B=cam.p1(-52,0,646),cam.p1(52,0,646); x.dim(*A,*B,'',k); x.text('Calmer, but not still',1090,330,62,'txt',sg(t,b[0]+L*.36),'l','b',sh=1); x.text('The top keeps swaying',1092,396,44,'steel',sg(t,b[0]+L*.7),'l','b',sh=1); note(x,'Sway exaggerated')
    part(x,t,0,b[1],f0)
    def f1():
        L=Ls[1]; an=.075*math.sin(t*1.9)*sg(t,b[1]+.2,.8); c=x.c; x.rect(0,0,W,H,'#0f1f2b'); c.save(); c.translate(900,505); c.rotate(an); c.scale(.9,.9); c.translate(-900,-470)
        x.rect(210,140,1380,660,'#24333d'); x.rect(800,200,700,360,'#c98a5a'); x.c.save(); x.c.rectangle(800,200,700,360); x.c.clip(); x.c.translate(900,470); x.c.rotate(-an); x.c.translate(-900,-470); g=C.LinearGradient(0,180,0,600); [g.add_color_stop_rgb(o,*hx(q_)) for o,q_ in((0,'#1f4557'),(.6,'#6d7468'),(1,'#dba468'))]; x.c.set_source(g); x.c.paint(); r=np.random.default_rng(3); [x.rect(720+i*36,470-90*r.random(),30,300,mixc(hx('#4e5f62'),hx('#a9805a'),r.random())) for i in range(26)]; x.c.restore()
        for i in range(5): x.rect(800+i*175-5,200,10,360,'#8fa3ab')
        x.rect(794,194,712,8,'#8fa3ab'); x.rect(794,558,712,10,'#8fa3ab'); x.conc(190,800,1420,60,gap=12); x.conc(190,96,1420,44,gap=12)
        x.rect(1050,620,430,16,'#a97c50'); x.rect(1080,636,14,164,'#8a6440'); x.rect(1440,636,14,164,'#8a6440'); x.rect(1300,520,130,86,'#3a4a52',r=6); x.rect(1356,606,18,14,'#3a4a52')
        gx,gy=1150,620; x.rect(gx-26,gy-84,52,84,'#dfe7ea',.35); x.c.save(); x.c.rectangle(gx-26,gy-84,52,84); x.c.clip(); x.poly([(gx-26,gy-46+an*330),(gx+26,gy-46-an*330),(gx+26,gy),(gx-26,gy)],'#3f9dff'); x.c.restore(); x.rect(gx-26,gy-84,52,84,None,stroke='#dfe7ea',lw=4)
        sick=sg(t,b[1]+L*.66,1.); human(x,500,800,320,mixc(P['txt'],hx('#8fd08a'),sick),helmet=False); x.c.save(); x.c.translate(640,140); x.c.rotate(-an*2.3); x.line(0,0,0,150,'#dfe7ea',4); x.poly([(-54,196),(54,196),(26,150),(-26,150)],'steel'); x.circ(0,200,16,'#fff1c4'); x.c.restore(); human(x,960,800,310,'mut',helmet=False)
        c.restore(); 
        if sick>0: [x.circ(540+an*20+44*math.cos(t*4+i*2.1),505-an*330+14*math.sin(t*4+i*2.1),8,'steel',sick) for i in range(3)]
        note(x,'Tilt exaggerated')
    part(x,t,b[1],b[2],f1)
    def f2():
        L=Ls[2]; cam=Keys([(b[2]-.2,520,-20,4,760,900,540),(b[2]+1.9,568,-7,4,150,620,560),(b[4]+.4,568,-3,4,140,620,560)])(t); world(x,cam,land=0); g=sg(t,b[2]+.4,1.); tower(x,cam,cut=(mix(632,440,g),9999)); f=lambda u,v:cam.p1(u,0,v); px=cam.sc((0,0,570))
        x.poly([f(-9,551),f(9,551),f(9,582),f(-9,582)],'#0f1c27',g); damper(x,cam,.30*math.sin(t*1.7),g); 
        if px>5: p=f(-7,551); human(x,p[0]+4,p[1],1.78*px,a=g); x.line(*f(-9,551),*f(9,551),'cut',4,g)
        k=sg(t,b[2]+1.7); p=f(3.6*.6,574); x.lab(p[0],p[1],1120,250,'Pendulum',k,size=46); 
        big(x,'1,000 metric tons',1040,470,90,'steel',sg(t,b[2]+L*.45)); big(x,'2.2 million lb',1040,590,90,'cut',sg(t,b[3]-.05))
    part(x,t,b[2],b[4],f2)
    def f4():
        flat(x); w=1.75*(t-b[4]); k=ss((t-b[4])/1.2); fx=105*math.sin(w)*k; rel=(-150*math.cos(w)-40*math.sin(w))*k; cx=610; X=cx+fx; T=210; Bt=800; c=x.c
        x.line(cx,T-40,cx,Bt+46,'mut',2,.6,dash=[12,10]); x.poly([(X-330,T),(X+330,T),(X+330-fx*.18,Bt),(X-330-fx*.18,Bt)],'#1d4350',1,stroke='glass',w=9); x.rect(X-330,T,660,40,'#6a4a2c'); x.conc(X-330,T+36,660,18)
        my=590; mx=X+rel
        for s0 in(-150,-60,60,150): x.line(X+s0,T+54,mx+s0,my,'txt',5)
        weight(x,mx,my,400,150,1,'1,000 t',64); v=math.cos(w); s1=1 if v>0 else -1; av=cl(abs(v)*1.6); x.arrow(X+s1*346,T+110,X+s1*(346+36+56*av),T+110,'cut',20,av*k); s2=1 if rel>0 else -1; ar=cl(abs(rel)/90); x.arrow(X+(rel*.5),T+120,X+rel*.5+s2*(60+120*ar),T+120,'good',20,ar*k*sg(t,b[4]+Ls[4]*.5))
        x.text('Tower moves',1200,330,56,'cut',sg(t,b[4]+.2),'l','b'); x.text('Weight lags behind',1200,430,56,'steel',sg(t,b[4]+Ls[4]*.3),'l','b'); x.text('and pulls it back',1200,530,56,'good',sg(t,b[4]+Ls[4]*.62),'l','b'); note(x,'Movement exaggerated')
    part(x,t,b[4],b[5],f4)
    def f5():
        flat(x); L=Ls[5]; w=t*2.; dx=62*math.sin(w); k=sg(t,b[5]+L*.30,.5); k2=sg(t,b[5]+L*.72,.5); x.line(860,170,860,850,'mut',2,.4)
        X=560+dx; Y=360
        for s0 in(-110,110): x.line(560+s0,130,X+s0,Y,'txt',4)
        weight(x,X,Y,330,140); x.rect(90,Y+140-120,26,150,'#5f7680'); px=X-165; x.rect(116,Y+38,226,70,'#5f7680',k,stroke='txt',lw=2); x.rect(126,Y+46,206,54,'ink',.6*k); x.rect(126,Y+46,px-172-126,54,'cut',.85*k); x.rect(px-172,Y+62,172,22,'#dfe7ea',k); x.rect(px-176,Y+46,18,54,'#dfe7ea',k); x.text('Shock absorber',110,Y+250,48,'cut',k,'l','b'); x.text('Common in other towers',112,Y+300,34,'mut',k,'l','sb')
        X=1270+dx; a=sg(t,b[5]+L*.66,.5)
        for s0 in(-110,110): x.line(1270+s0,130,X+s0,Y,'txt',4,a)
        weight(x,X,Y,330,140,a); [x.rect(X-150+i*51,Y+142,45,44,'cut' if i%2 else 'water',k2) for i in range(6)]; x.rect(960,Y+206,640,30,'#c98a5a',a,stroke='txt',lw=2); x.rect(960,Y+236,640,16,'#8a5a38',a); x.text('Magnets',960,Y+330,60,'good',k2,'l','b'); x.text('over a metal plate',962,Y+378,34,'mut',k2,'l','sb')
    part(x,t,b[5],b[6],f5)
    def f6():
        flat(x); L=Ls[6]; w=(t-b[6])*1.6; off=300*math.sin(w); v=math.cos(w); sp=abs(v); s1=1 if v>0 else -1; cx=880; Yp=640; d=150
        x.poly([(190,Yp+d),(190+d*1.3,Yp-60),(1500+d*.6,Yp-60),(1570,Yp+d)],'#c98a5a',1,stroke='#f0c79a',w=3); x.poly([(190,Yp+d),(1570,Yp+d),(1570,Yp+d+46),(190,Yp+d+46)],'#8a5a38'); X=cx+off; e=sg(t,b[6]+L*.3,.5)
        for i in range(3): swirl(x,X-200+i*200-s1*26,Yp+48,92,40,t*7*(1 if i%2 else -1),'#fff2b0' if i%2 else '#9fe8ff',6,e*(.25+.75*sp))
        for i in range(3): m=X-200+i*200; x.poly([(m-82,Yp-120),(m+82,Yp-120),(m+82,Yp-20),(m-82,Yp-20)],'cut' if i%2 else 'water',1,stroke='ink',w=3); x.text('S' if i%2 else 'N',m,Yp-46,70,'txt',1,'c','b')
        weight(x,X,Yp-260,640,140,1,'1,000 t',60); x.arrow(X+s1*370,Yp-190,X+s1*(390+130*sp),Yp-190,'steel',20,cl(sp*2)); pk=sg(t,b[6]+L*.60,.4); x.arrow(X-s1*300,Yp-70,X-s1*(320+130*sp),Yp-70,'good',20,cl(sp*2)*pk)
        x.text('Electric current',130,250,56,'#fff2b0',sg(t,b[6]+L*.34),'l','b'); x.text('pushes back',130,316,56,'good',sg(t,b[6]+L*.62),'l','b'); x.text('and nothing touches',1650,330,50,'txt',sg(t,b[6]+L*.84),'r','b'); note(x,'Schematic: swirls seen in the plate')
    part(x,t,b[6],b[7],f6)
    def f7():
        flat(x); u=(t-b[7]); g=ss(u/2.6); ph=1.6*u+1.1*u*u*.5; A=mix(80,250,g); dx=A*math.sin(ph); sp=mix(.22,1.,g); X=560+dx; Y=520; [x.line(560+s0,140,X+s0,Y,'txt',5) for s0 in(-120,120)]; weight(x,X,Y,340,150,1,'1,000 t',56); x.rect(120,Y+188,880,30,'#c98a5a',1,stroke='txt',lw=2); [x.rect(X-150+i*51,Y+152,45,26,'cut' if i%2 else 'water') for i in range(6)]
        X0=1130
        for Y1,n,col,st in((320,'Speed','steel',.0),(500,'Braking','good',.5)): kk=sg(t,b[7]+st,.4); x.text(n,X0,Y1-22,46,'txt',kk,'l','b'); x.rect(X0,Y1,540,80,'#22394a',kk,r=8); x.rect(X0,Y1,540*mix(.14,.95,ss((u-st*.6)/2.6)),80,col,kk,r=8)
    part(x,t,b[7],b[8],f7)
    def f8():
        cam=Keys([(b[8]-.2,470,-18,3,900,700,540),(D,530,-8,4,420,700,520)])(t); world(x,cam,'night'); tower(x,cam,cut=(470,9999),bend=lambda z:(5*math.sin(t*1.7)*(z/632)**2,0)); f=lambda u,v:cam.p1(u+5*math.sin(t*1.7)*(v/632)**2,0,v); x.poly([f(-9,551),f(9,551),f(9,582),f(-9,582)],'#0f1c27'); damper(x,cam,.42*math.sin(t*1.7-1.4)); r=np.random.default_rng(3)
        for i in range(170): sx=((r.random()*2400+t*1500*(.8+.4*r.random()))%2400)-240; sy=((r.random()*1300+t*900*(.8+.4*r.random()))%1300)-110; x.line(sx,sy,sx+46,sy+28,'#cfe3ee',1.8,.12+.32*r.random())
        streaks(x,t,1,n=46,sp=2100); fl=max(0,1-abs((t-b[8]-1.3)*6)); x.rect(0,0,W,H,'#dff0ff',.28*fl) if fl>0 else None; big(x,'August 2026',1060,400,120,'txt',sg(t,b[8]+.2)); x.text('Typhoon',1066,466,54,'steel',sg(t,b[8]+Ls[8]*.72),'l','b',sh=1)
    part(x,t,b[8],D,f8)
    gauge(x,(0,HT) if t<b[1] else 580,txt='Whole' if t<b[1] else 'Damper' if t>b[2] else None)

# 13 --------------------------------------------------------------
ZC=['#e39a5b']+['#8fb7d6']*5+['#d7c08a']*2+['#ff6a48']
def schem(x,cx,Yg,s,zx,k=1.,zones=0.,dim=0.,zl=None):
    """whole tower cut open, width exaggerated. returns X(u), Y(z)"""
    c=x.c; X=lambda u:cx+u*zx; Y=lambda z:Yg-z*s; zt=mix(0,HT+4,k); c.save(); c.rectangle(0,Y(zt),W,H); c.clip(); zs=np.linspace(0,ROOF,60); L=[(X(edge(z)[0]),Y(z)) for z in zs]; Rr=[(X(edge(z)[1]),Y(z)) for z in zs]; e=edge(ROOF); top=[(X(e[1]*.96),Y(HT)),(X(e[0]*.96),Y(HT-34))]
    x.poly(L+Rr[::-1],'#1d4350'); x.poly([L[-1],Rr[-1]]+top,'#1c4a63',.9,stroke='glass',w=4); [x.line(X(mix(e[0],e[1],i/9)),Y(ROOF),X(mix(e[0]*.96,e[1]*.96,i/9)),Y(mix(HT-34,HT,i/9)),'glass',1.6,.4) for i in range(1,9)]
    for i in range(9):
        r_=RI[i]; z0,z1=ZB[i],ZB[i+1]; m=9 if i<8 else 0; x.rect(X(-r_),Y(z1),2*r_*zx,(z1-z0)*s,'inner'); a=(zones(i) if callable(zones) else zones)*(1-dim*(zl is None or i not in zl))
        z=z0
        while z<z1-m-.5:
            if a>0: x.rect(X(-r_),Y(z+4.5)+1,2*r_*zx,4.5*s-2,ZC[i],.88*a)
            z+=4.5
        z=z0
        while z<=z1: x.line(X(-r_),Y(z),X(r_),Y(z),'cut',1.3,.65); z+=4.5
        if m: x.rect(X(edge(z1-9)[0]),Y(z1),(edge(z1-9)[1]-edge(z1-9)[0])*zx,9*s,'#6a4a2c'); [x.line(X(sd*mix(15,r_,j/3)),Y(z1-9 if j%2 else z1),X(sd*mix(15,r_,(j+1)/3)),Y(z1 if j%2 else z1-9),'steel',3) for sd in(-1,1) for j in range(3)]
        for sd in(-1,1): x.line(X(sd*r_),Y(z0),X(sd*r_),Y(z1),'cut',6)
    for i in range(9): w=rc(ZB[i]+1); x.rect(X(-w),Y(ZB[i+1]),2*w*zx,(ZB[i+1]-ZB[i])*s+1,'#101a24',.95); [x.line(X(sd*w),Y(ZB[i]),X(sd*w),Y(ZB[i+1]),'cut',4) for sd in(-1,1)]
    wiggle(x,L,'glass',6); wiggle(x,Rr,'glass',6); c.restore()
    if k<1: x.line(cx-330,Y(zt),cx+330,Y(zt),'cut',6)
    return X,Y
def dial(x,X,Y,R_,f,a=1.,vmax=50):
    c=x.c; x.circ(X,Y,R_+22,'#0b1722',.9*a,stroke='mut',w=3); A=lambda q_:math.radians(150+240*q_)
    c.new_sub_path(); c.arc(X,Y,R_-14,A(0),A(1)); x.col('#22394a',a); c.set_line_width(26); c.stroke(); c.new_sub_path(); c.arc(X,Y,R_-14,A(0),A(max(.002,f))); x.col('steel',a); c.set_line_width(26); c.stroke()
    for i in range(0,51,10): q_=A(i/vmax); x.line(X+(R_-36)*math.cos(q_),Y+(R_-36)*math.sin(q_),X+(R_-54)*math.cos(q_),Y+(R_-54)*math.sin(q_),'txt',4,a); x.text(str(i),X+(R_-84)*math.cos(q_),Y+(R_-84)*math.sin(q_)+11,32,'mut',a,'c','sb')
    q_=A(f); x.line(X-24*math.cos(q_),Y-24*math.sin(q_),X+(R_-50)*math.cos(q_),Y+(R_-50)*math.sin(q_),'cut',10,a); x.circ(X,Y,17,'cut',a)
def field(x,X,Y,w,h,a=1.):
    """football field standing on its end, 300 ft goal line to goal line"""
    ez=h*.1; x.rect(X,Y-h-ez,w,h+2*ez,'#2f6b45',a); [x.rect(X,Y-h+i*h/10,w,h/10,'#38794f',a) for i in range(0,10,2)]; x.rect(X,Y,w,ez,'#8a3b2a',a); x.rect(X,Y-h-ez,w,ez,'#8a3b2a',a)
    for i in range(11): x.line(X,Y-h*i/10,X+w,Y-h*i/10,'txt',3 if i%5 else 5,.9*a)
    x.rect(X,Y-h-ez,w,h+2*ez,None,stroke='txt',lw=4,sa=a)
def turbine(x,X,Y,w,h,ph,a=1.):
    x.rect(X-3,Y-h,6,h,'#c9d3d6',a)
    for i in range(3):
        pts=[]
        for j in range(17): f=j/16; q_=ph+i*2*math.pi/3+f*1.5; pts.append((X+w/2*math.sin(q_)*(math.sin(math.pi*(.12+.76*f)))**.35,Y-h*.06-h*.88*f))
        wiggle(x,pts,'#eef3f4' if math.cos(ph+i*2*math.pi/3+.75)>0 else '#8fa3ab',9,a)
def icerisi(x,t,q,D):
    b=[c[0] for c in q]; Ls=[v[1]-v[0] for v in q]
    def f0():
        paint(x,sky('dusk',850)); s=1.10; Yg=826; x.rect(0,Yg,W,H,LAY[1][3]); x.rect(0,Yg,W,10,LAY[0][3]); k=ss((t-.3)/3.); zz=lambda i:sg(t,b[1]+Ls[1]*(.0 if i==0 else .30+.035*i if i<6 else .72+.04*(i-6) if i<8 else 1.18),.4); lit=sg(t,b[3]-.2,.5); X,Y=schem(x,560,Yg,s,4.3,k,zz,.72*lit)
        a=1-lit
        for i,(z,s1,col,d) in enumerate(((20,'Shops','#ffd0a0',.04),(245,'Offices, five zones','#b5d3ea',.42),(455,'Hotel','#efdcab',.80))): zi=zone(z); p=(X(RI[zi])-14,Y(z)); x.lab(p[0],p[1],960,p[1]+14,s1,sg(t,b[1]+Ls[1]*d),size=52,col=col,a=a*(1-sg(t,b[2]+Ls[2]*.44,.4)*(s1=='Hotel')))
        k2=sg(t,b[2]+.2); p=(X(RI[8])-8,Y(562)); x.lab(p[0],p[1],960,p[1]+14,'Observation decks',k2,size=52,col='cut',a=a); big(x,'1,844 ft',960,p[1]+146,120,'txt',sg(t,b[2]+Ls[2]*.66)*a); x.text('121st floor, the highest deck',964,p[1]+194,38,'steel',sg(t,b[2]+Ls[2]*.5)*a,'l','sb',sh=1)
        if t>b[2]: 
            for i in range(5): human(x,X(-14+i*7),Y(562),15,a=k2,helmet=False)
        if t>b[3]-.3:
            u=t-b[3]
            for j,(ux,ph) in enumerate(((-7,0.),(0,190.),(7,370.))): zc=((u*20.5+ph)%1120); zc=zc if zc<560 else 1120-zc; x.line(X(ux),Y(0),X(ux),Y(560),'txt',1.4,.35*lit); x.rect(X(ux)-11,Y(zc)-26,22,28,'steel',lit,r=3); [x.rect(X(ux)-2,Y(zc)+4+m*9,4,6,'steel',.5*lit*(1-m/5)) for m in range(5)]
            v=ss((u-.3)/1.8); dial(x,1250,400,230,46/50*v,lit); big(x,f'{46*v:.0f}',1250,560,120,'txt',lit,'c'); x.text('miles an hour',1250,612,36,'mut',lit,'c','sb'); x.text('67 feet per second',1250,740,62,'steel',sg(t,b[3]+Ls[3]*.40)*lit,'c','b',sh=1); note(x,'Section: width exaggerated. Elevator cars move at real speed.')
        else: note(x,'Schematic section: width exaggerated')
    part(x,t,0,b[4],f0)
    def f4():
        flat(x); L=Ls[4]; h=560; Y0=790; k=eo((t-b[4]+.0)/.8); X0=330; w=h*.53*k; field(x,X0-w/2+130,Y0,max(1,w),h); 
        u=cl((t-b[4]-.45)/4.46); zc=Y0-h*u; sx=820; x.rect(sx-50,130,100,730,'#101a24',stroke='cut',lw=6); [x.line(sx+m,130,sx+m,860,'mut',2,.5) for m in(-30,30)]; x.line(sx,130,sx,zc-70,'txt',3,.8); x.rect(sx-38,zc-72,76,76,'steel',r=5); x.rect(sx-30,zc-62,60,56,'#fff1c4',.85); human(x,sx,zc-6,46,col='ink',helmet=False); [x.line(sx+m,zc+20,sx+m,min(Y0+30,zc+20+130*(0<u<1)),'steel',4,.5) for m in(-24,0,24)]
        x.line(X0+130+h*.265,zc,sx-54,zc,'steel',3,.8,dash=[12,9]); x.dim(X0+130-h*.265-30,Y0,X0+130-h*.265-30,Y0-h,'',sg(t,b[4]+.3)); x.text('300 ft',X0+130,Y0-h*.5+18,72,'txt',sg(t,b[4]+.8),'c','an',sh=1)
        big(x,f'{4.46*u:.1f} s',1010,480,230,'txt',1.); x.text('for one football field',1018,548,46,'steel',sg(t,b[4]+L*.5),'l','b')
    part(x,t,b[4],b[5],f4)
    def f5():
        flat(x); L=Ls[5]; X0=130; wd=1480
        for Y,n,sub,v,col,st in((260,'Shanghai Tower','record until 2017',67.3,'steel',.1),(540,'Guangzhou CTF Finance Centre','record from 2017, by a hair',68.9,'cut',L*.52)):
            k=sg(t,b[5]+st,.4); g=eo((t-b[5]-st)/1.6); x.text(n,X0,Y-26,52,'txt',k,'l','b'); x.rect(X0,Y,wd,120,'#22394a',k,r=10); x.rect(X0,Y,max(8,wd*g*v/72),120,col,k,r=10); x.text(f'{v*g:.0f} ft per second',X0+36,Y+82,64,'ink',k,'l','b'); x.text(sub,X0,Y+164,36,'mut',k,'l','sb')
        x.line(X0+wd*67.3/72,220,X0+wd*67.3/72,700,'txt',4,sg(t,b[5]+L*.6),dash=[12,9])
    part(x,t,b[5],b[6],f5)
    def f6():
        L=Ls[6]; cam=Keys([(b[6]-.2,590,-30,5,330,470,470),(D,604,-16,5,250,470,470)])(t); world(x,cam); tower(x,cam); streaks(x,t,1,n=44,sp=1500); 
        k=sg(t,b[6]+.2); X0,Y0=850,170; panel(x,X0,Y0,800,500,.92,k); 
        if k>0:
            for i in range(5): turbine(x,X0+100+i*150,Y0+300,96,220,t*6+i*1.1,k)
            x.rect(X0+30,Y0+300,740,14,'#8fa3ab',k); e=sg(t,b[6]+L*.6,.6); x.line(X0+400,Y0+314,X0+400,Y0+372,'steel',6,e); x.line(X0+100,Y0+372,X0+700,Y0+372,'steel',6,e)
            for i in range(7): u=X0+100+i*100; x.line(u,Y0+372,u,Y0+398,'steel',5,e); x.circ(u,Y0+420,22,'#fff1c4',e); x.circ(u,Y0+420,44,'#fff1c4',.18*e*(1+.2*math.sin(t*3+i)))
        big(x,'270',X0+4,800,130,'txt',sg(t,b[6]+.1)); x.text('small wind turbines',X0+230,762,46,'txt',sg(t,b[6]+.4),'l','b',sh=1); x.text('for the lights outside',X0+230,816,42,'steel',sg(t,b[6]+L*.62),'l','b',sh=1)
    part(x,t,b[6],D,f6)
    gauge(x,(0,HT) if t<b[2] else 562 if t<b[3] else (0,562) if t<b[6] else (586,HT),txt='Whole' if t<b[2] else None if t<b[3] else 'Shaft' if t<b[6] else 'Crown')

# 14 --------------------------------------------------------------
_wr=np.random.default_rng(14)
FLR=[z for i in range(1,6) for z in np.arange(ZB[i]+.6,ZB[i+1]-11,5.6)]
_o=_wr.permutation(len(FLR)); RANK=np.empty(len(FLR)); RANK[_o]=(np.arange(len(FLR))+.5)/len(FLR)
def windows(x,cx,Yg,s,zx,lease=0.,lit=0.,a=1.,t=0.,scan=1.):
    """front of the tower, five office zones as rows of windows. lease and lit are shares of the floors"""
    X=lambda u:cx+u*zx; Y=lambda z:Yg-z*s; zs=np.linspace(0,ROOF,60); L=[(X(edge(z)[0]),Y(z)) for z in zs]; Rr=[(X(edge(z)[1]),Y(z)) for z in zs]; e=edge(ROOF); x.poly(L+Rr[::-1],'#13293a',a,stroke='glass',w=5,sa=a); x.poly([L[-1],Rr[-1],(X(e[1]*.96),Y(HT)),(X(e[0]*.96),Y(HT-34))],'#17384a',a,stroke='glass',w=4,sa=a)
    for i in range(8): z=ZB[i+1]; e0=edge(z-9); x.rect(X(e0[0]),Y(z),(e0[1]-e0[0])*zx,9*s,'#0c1a25',a)
    for i in (0,6,7,8):
        z=ZB[i]+.6
        while z<ZB[i+1]-(11 if i<8 else 4): e0=edge(z); x.rect(X(e0[0])+12,Y(z+4),(e0[1]-e0[0])*zx-24,3.4*s,'mut',.13*a); z+=5.6
    for q_,z in zip(RANK,FLR):
        e0=edge(z+2); w=(e0[1]-e0[0])*zx-26; n=12; on=q_<lit*1. ; ls=q_<lease; col='steel' if on else 'glass' if ls else '#2a4252'
        for j in range(n): x.rect(X(e0[0])+13+j*w/n+1.5,Y(z+4.4),w/n-3,4.4*s-1.5,col,a*(.95 if on else .62 if ls else .9))
    return X,Y
def bos(x,t,q,D):
    b=[c[0] for c in q]; Ls=[v[1]-v[0] for v in q]
    def f0():
        paint(x,sky('night',850)); L=0; l6=ss((t-b[6]-.2)/2.2); le=.60*ss((t-b[2]-Ls[2]*.35)/2.2) if t<b[6]-.2 else mix(.60,.80,l6); li=.20*ss((t-b[3]-.1)/1.6) if t<b[6]-.2 else .80*l6 if l6>.25 else .20; li=max(li,.20*(t>b[6]-.2)); x.rect(0,832,W,H,'#0d1c28'); windows(x,430,832,1.09,4.6,le,li)
        k0=win(t,b[0]-.1,b[1],.35)*(t<b[1]); x.text('?',1130,640,520,'steel',sg(t,b[0]+1.3)*k0*1.,'l','an')
        if b[1]-.1<t<b[2]+.3:
            a=win(t,b[1]-.1,b[2]+.1,.35); k=eo((t-b[1]-.3)/1.2); X0,Y0=960,170; h=600; x.c.save(); x.c.rectangle(X0-20,Y0-20,660,(h+60)*k+10); x.c.clip(); x.poly([(X0,Y0),(X0+600,Y0),(X0+600,Y0+h)]+[(X0+600-i*30,Y0+h+(16 if i%2 else 0)) for i in range(21)],'#e9e0cc',a); [x.text(n,X0+40,Y0+84+i*64,40,'#5a5246',a,'l','sb') or x.line(X0+300,Y0+76+i*64,X0+560,Y0+76+i*64,'#b9ae97',3,a,dash=[4,9]) for i,n in enumerate(('Foundation','Frame','Glass','Elevators','Everything else'))]; x.line(X0+40,Y0+400,X0+560,Y0+400,'#5a5246',4,a); x.text('Total, about',X0+40,Y0+452,38,'#5a5246',a,'l','sb'); x.text(f'${2.4*eo((t-b[1]-.6)/.9):.1f} billion',X0+40,Y0+560,110,'cutd',a,'l','an'); x.c.restore()
        if t>b[2]-.1 and t<b[4]+.3:
            a=win(t,b[2]-.05,b[4]+.1,.4); x.text('June 2017',960,230,52,'mut',a,'l','b'); big(x,f'{100*le:.0f}%',960,430,190,'glass',a*sg(t,b[2]+Ls[2]*.3)); x.text('of the offices leased',966,492,44,'txt',a*sg(t,b[2]+Ls[2]*.5),'l','b'); big(x,'1 in 3',960,700,150,'steel',a*sg(t,b[3]+.1)); x.text('of those tenants moved in',966,760,44,'txt',a*sg(t,b[3]+.4),'l','b')
            for X0,col,n,st in((966,'steel','In use',b[3]+.6),(1150,'glass','Leased, empty',b[3]+.8),(1440,'#2a4252','Not leased',b[3]+1.)): kk=a*sg(t,st); x.rect(X0,812,26,26,col,kk,r=4,stroke='mut',lw=1.5); x.text(n,X0+38,835,30,'txt',kk,'l','sb')
        if t>b[4]-.1 and t<b[5]+.3:
            a=win(t,b[4]-.05,b[5]+.2,.35); X0,Y0=980,170; x.rect(X0,Y0,560,640,'#e9e0cc',a,r=6); x.rect(X0,Y0,560,96,'#c9bda4',a,r=6); x.text('Fire permit',X0+36,Y0+66,52,'ink',a,'l','b'); [x.line(X0+40,Y0+170+i*56,X0+520-(i%3)*70,Y0+170+i*56,'#b9ae97',10,a) for i in range(5)]; x.rect(X0+40,Y0+470,480,120,None,stroke='#9b907b',lw=4,sa=a); x.text('Signature',X0+56,Y0+510,28,'#9b907b',a,'l','sb')
            k=eo((t-b[4]-Ls[4]*.55)/.35)
            if k>0: x.c.save(); x.c.translate(X0+290,Y0+370); x.c.rotate(-.22); z=mix(1.9,1,k); x.c.scale(z,z); x.rect(-230,-74,460,148,None,stroke='cutd',lw=12,r=12,sa=a*k); x.text('MISSING',0,48,130,'cutd',a*k,'c','an'); x.c.restore()
            x.text('As reported by the Wall Street Journal',X0,856,30,'mut',a*sg(t,b[4]+Ls[4]*.2),'l','sb')
        if t>b[6]-.1: a=sg(t,b[6]-.05,.4); x.text('End of 2022',960,230,52,'mut',a,'l','b'); big(x,f'{100*le:.0f}%',960,470,240,'steel',a); x.text('of the offices occupied',966,546,48,'txt',a*sg(t,b[6]+1.),'l','b')
    part(x,t,0,b[5],f0) if t<b[5]+.4 else None
    def f5():
        flat(x); L=Ls[5]; cx,cy,S=600,500,7.6; z=60; k=ss((t-b[5]-.1)/1.); planform(x,cx,cy,S,z,outer=1,floor=1,core=1,cols=1,lifts=0); r_=ri(z)*S; hl=sg(t,b[5]+L*.52,.6); o=outline(z,96); xf=np.stack([cx+o[:,0]*S,cy-o[:,1]*S],1); c=x.c
        c.new_path(); c.move_to(*xf[0]); [c.line_to(*p) for p in xf[1:]]; c.close_path(); c.new_sub_path(); c.arc(cx,cy,r_+3,0,2*math.pi); c.set_fill_rule(C.FILL_RULE_EVEN_ODD); x.col('cut',(.25+.15*math.sin(t*3))*hl+.0); c.fill(); c.set_fill_rule(C.FILL_RULE_WINDING)
        r=np.random.default_rng(4)
        for i in range(26):
            an=r.random()*6.28+t*.12; rm=float(R(an,z))*S; rr=mix(r_+12,rm-12,r.random())
            if rm-r_>40: x.circ(cx+rr*math.cos(an),cy-rr*math.sin(an),4,'#dff3f5',.7)
        x.lab(cx+r_*.62,cy-r_*.60,1130,300,'Floors: pay rent',sg(t,b[5]+.5),size=54,col='good'); a0=float(tw(z))+2*math.pi/3; 
        best=max(np.linspace(0,2*np.pi,200),key=lambda q_:float(R(q_,z))*(math.cos(q_)>.8)); rr=(float(R(best,z))*S+r_)/2; x.lab(cx+rr*math.cos(best),cy-rr*math.sin(best),1130,560,'Air: pays nothing',sg(t,b[5]+L*.6),size=54,col='cut'); x.text('Seen from above',cx,866,30,'mut',1,'c','sb')
    if b[5]-.1<t<b[6]+.35: part(x,t,b[5],b[6],f5)
    if t>b[6]-.1: part(x,t,b[6],D,f0)
    gauge(x,(43,383),txt='Offices')

# 15 --------------------------------------------------------------
def sil_burj(x,X,Y,s,col,a=1.):
    pts=[(-34,0),(-30,90),(-26,90),(-23,200),(-19,200),(-16,310),(-13,310),(-11,430),(-8,430),(-7,585),(-3,600),(-2,700),(0,828),(2,700),(3,600),(7,585),(8,480),(12,480),(14,360),(18,360),(20,250),(25,250),(28,130),(32,130),(35,0)]; x.poly([(X+u*s,Y-v*s) for u,v in pts],col,.55*a,stroke=col,w=2.5,sa=a)
def sil_mer(x,X,Y,s,col,a=1.):
    x.poly([(X+u*s,Y-v*s) for u,v in((-36,0),(-30,220),(-33,400),(-20,518),(-3,540),(0,679),(3,540),(21,518),(30,400),(33,220),(36,0))],col,.55*a,stroke=col,w=2.5,sa=a); x.line(X-10*s,Y,X-4*s,Y-518*s,col,2,.6*a); x.line(X+12*s,Y,X+2*s,Y-518*s,col,2,.6*a)
def takvim(x,t,q,D):
    b=[c[0] for c in q]; Ls=[v[1]-v[0] for v in q]
    def f0():
        cam=Keys([(0,40,-34,10,900,1060,560),(b[1],10,-28,10,620,1080,540),(b[2],20,-24,10,660,1080,520),(b[2]+Ls[2]*.8,70,-20,8,820,1080,510),(b[3]+.6,270,-16,6,1360,1080,540),(b[4],316,-8,4,1560,1090,530),(b[6]+.4,316,4,3,1560,1090,530)])(t); m=lambda *k:functools.reduce(lambda h,v:mix(h,v[1],ss((t-v[0])/v[2])),k,0.)
        core=m((b[2]+Ls[2]*.42,165,2.6),(b[3]-.6,ROOF,2.8)); steel=m((b[2]+Ls[2]*.5,140,2.6),(b[3]-.4,ROOF,2.9)); glass=m((b[3]-.2,390,2.9),(b[4]-.2,HT,2.6))
        world(x,cam,'dusk',front=0,pit=False); pit=ss((t-b[1]-.1)/1.6); fk=ss((t-b[1]-1.3)/1.8); rf=ss((t-b[2]+.3)/1.6)
        f=lambda u,v:cam.p1(u,0,v)
        if pit>0: x.poly([f(-R0,0),f(R0,0),f(R0,-DEEP*pit),f(-R0,-DEEP*pit)],'#26333a'); found(x,cam,fk,raft=rf,base=1. if t>b[2]+1.4 else 0,wall=1)
        if core>2: build(x,cam,glass,steel,core,cranes=glass<HT-1,t=t)
        if t>b[5]-.2:
            k=sg(t,b[5]+Ls[5]*.5); z=560*ss((t-b[5]-Ls[5]*.45)/2.); p,p2=cam.p1(0,-40,0),cam.p1(0,-28,z); x.line(*p,*p2,'steel',6,k); x.circ(*p2,11,'steel',k); x.lab(p2[0]+4,p2[1],1330,270,'First visitors, 2016',k,size=44,col='steel') if z>550 else None
        ev=[('Late 2008','Digging begins',b[1]),('December 2011','Foundation done',b[2]),('August 2013','Last main beam',b[3]),('August 2014','2,073 feet',b[4]),('2015','Complete',b[5])]; X=120
        x.rect(60,150,500,636,'#0b1722',.55*sg(t,b[0]+.2),r=12); g=cl(sum(sg(t,e[2],.5) for e in ev)-1,0,4); x.line(X,215,X,215+4*122,'mut',4,.5*sg(t,b[0]+.4)); x.line(X,215,X,215+g*122,'cut',6)
        for i,(d,s,st) in enumerate(ev): k=sg(t,st,.4); y=215+i*122; x.circ(X,y,13,'cut' if k>.5 else '#42545e',sg(t,b[0]+.4)); x.text(d,X+40,y+6,42,'txt',k,'l','b',sh=1); x.text(s,X+40,y+44,32,'#dfe6e8',k,'l','sb',sh=1)
    part(x,t,0,b[6],f0)
    def f1():
        flat(x); L=Ls[6]; Y=806; s=.80; mv=ss((t-b[6]-L*.60)/1.2); x.line(120,Y,1660,Y,'mut',4); XB=330; XM=790; XS=mix(790,1250,mv); sil_burj(x,XB,Y,s,'#8fb0bd',sg(t,b[6]+.1)); 
        if mv>0: x.c.save(); x.c.rectangle(500,Y-700*s*mv,560,700*s*mv+4); x.c.clip(); sil_mer(x,XM,Y,s,'#8fb0bd',mv); x.c.restore()
        cam=Cam((0,0,316),-20+t*2,0,3000,3000*s,XS,Y-316*s); tower(x,cam); x.text('Burj Khalifa',XB,Y+46,34,'mut',1,'c','sb'); x.text('Merdeka 118',XM,Y+46,34,'mut',mv,'c','sb'); x.text('Shanghai Tower',XS,Y+46,34,'txt',1,'c','sb')
        big(x,'1',XB+58,Y-560,110,'mut'); big(x,'2',XM+66,Y-440,110,'mut',mv); big(x,'2' if mv<.5 else '3',XS+66,Y-400,150,'steel'); x.text('2015 to 2021',1010,250,54,'steel',sg(t,b[6]+.4)*(1-sg(t,b[6]+L*.6,.4)),'l','b')
        k=sg(t,b[7]-.1); x.text('As of December 2026',1316,248,36,'mut',k,'l','sb'); x.text('Tallest',1330,500,60,'cut',sg(t,b[7]+Ls[7]*.68),'l','b'); x.text('in China',1330,566,60,'cut',sg(t,b[7]+Ls[7]*.68),'l','b')
    part(x,t,b[6],D,f1)
    gauge(x,-DEEP if t<b[2] else (0,HT),txt='Pit' if t<b[2] else 'Whole')

# 16 --------------------------------------------------------------
def kapanis(x,t,q,D):
    b=[c[0] for c in q]; Ls=[v[1]-v[0] for v in q]; e=q[-1][1]
    cam=Keys([(0,316,-26,4,1500,960,520),(b[1]-.2,270,-22,5,1300,960,520),(b[1]+1.2,-24,-14,7,330,1180,500),(b[2]-.3,-24,-9,7,320,1180,500),(b[2]+1.2,330,-2,4,1250,1190,540),(b[3]-.3,360,8,4,1200,1190,540),(b[3]+1.2,562,10,5,250,1190,500),(b[4]-.3,562,13,5,240,1190,500),(b[4]+1.4,316,6,3,1500,420,520),(D,316,22,3,1500,420,520)])(t)
    sk=sg(t,b[2]-.1,1.)*(1-sg(t,b[3]-.2,.7)); world(x,cam,'dusk',front=0,water=.6*win(t,b[1]+.4,b[2],.6)); yaw=0
    lo=mix(0,640,sk) if sk<1 else None; f=lambda u,v:cam.p1(u,0,v); tower(x,cam,cut=(lo,9999) if lo is not None and lo<630 else None,hl=.9*sk)
    dm=win(t,b[3]-.2,D,.5) if t<D-1 else 1.
    if t>b[3]-.2 and sk<.3: x.poly([f(-9,551),f(9,551),f(9,582),f(-9,582)],'#0f1c27'); damper(x,cam,.30*math.sin(t*1.7))
    a=win(t,b[1],b[4]-.1,.4)
    if a>0:
        for i,(s,st) in enumerate((('Piles, deep in the mud',b[1]+.1),('A slab poured in 63 hours',b[1]+Ls[1]*.46),('A skin that twists',b[2]+.1),('A thousand tons, pulling back',b[3]+.1))):
            k=a*sg(t,st,.4); y=250+i*96; x.rect(110,y-44,9,58,'cut',k); x.text(s,142,y,50,'txt',k,'l','b',sh=1)
    streaks(x,t,.8*win(t,b[2],b[3],.5))
    k=sg(t,b[4]+.9,.6)
    if k>0:
        x.rect(0,0,W,H,'ink',.38*k); x.text('WHAT SHOULD WE CUT NEXT?',740,250,96,'txt',k,'l','an',sh=.8); x.text('Tell me in the comments',744,316,50,'cut',sg(t,b[4]+1.6),'l','b',sh=1); kk=sg(t,e+.4,.6)
        if kk>0: x.rect(740,400,620,349,'#0b1722',.7*kk,stroke='txt',lw=3,r=12,sa=.5*kk); x.circ(1550,574,120,'#0b1722',.7*kk,stroke='txt',w=3); x.text('Next video',1050,590,34,'mut',.8*kk,'c','sb'); x.text('Subscribe',1550,586,34,'mut',.8*kk,'c','sb')
