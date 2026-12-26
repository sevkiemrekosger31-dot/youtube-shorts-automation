from eng import *
from sc1 import grid,panel,streaks,simpaint,simframe,eiffel,strata
CORE,WING=zip(*[planwalls(t[3]) for t in TIERS])
def moon(x,X=1500,Y=170,r=46,a=1.): x.circ(X,Y,r,'#f4ecd8',.95*a); x.circ(X+18,Y-10,r*.86,'#0a1624',a)
def grp(x,a,f):
    if a<=.003: return
    if a>=.999: f(); return
    x.c.push_group(); f(); x.c.pop_group_to_source(); x.c.paint_with_alpha(a)
def crane(x,cam,z,ang,base=(0,0),h=34,jib=46,col='steel',a=1.):
    bx,by=base; T=cam.p1(bx,by,z+h); B=cam.p1(bx,by,z); s=cam.sc((bx,by,z)); J=cam.p1(bx+jib*math.cos(ang),by+jib*math.sin(ang),z+h+jib*.55); K=cam.p1(bx-12*math.cos(ang),by-12*math.sin(ang),z+h+3)
    w=max(1.6,1.3*s); x.line(*B,*T,col,w,a); x.line(*K,*T,col,w,a); x.line(*T,*J,col,w,a); Hh=cam.p1(bx+jib*math.cos(ang),by+jib*math.sin(ang),z-6); x.line(*J,*Hh,col,max(1,.3*s),a*.8)
def curl(x,X,Y,r,a0,a1,col,w,a=1.):
    c=x.c; c.new_sub_path(); (c.arc if a1>a0 else c.arc_negative)(X,Y,r,a0,a1); x.col(col,a); c.set_line_width(w); c.stroke(); s=1 if a1>a0 else -1; ex,ey=X+r*math.cos(a1),Y+r*math.sin(a1); tx,ty=-math.sin(a1)*s,math.cos(a1)*s
    x.poly([(ex+tx*w*2.6,ey+ty*w*2.6),(ex-ty*w*1.6,ey+tx*w*1.6),(ex+ty*w*1.6,ey-tx*w*1.6)],col,a)

# 6 ---------------------------------------------------------------
def plan(x,t,q,D):
    b=[c[0] for c in q]; zc=214.; I=7; Ls=TIERS[I][3]; c=x.c
    a3=1-sg(t,b[1]+1.0,.8)
    K=Keys([(0,200,-28,10,760,960,560),(b[0]+.6,214,-24,16,620,960,560),(b[1]-.3,214,-10,52,430,900,520),(b[1]+1.6,214,0,89.4,285,610,490),(D,214,0,89.4,285,610,490)]); cam=K(t)
    tw=0
    if a3>0:
        world(x,cam,'dusk'); up=sg(t,b[0]+.7,1.8); tower(x,cam,top=zc)
    if a3<1: x.rect(0,0,W,H,'#142634',1-a3); 
    if t<b[3]-.2 or t>b[4]-.3 or True:
        wob=0
        if b[2]+1.6<t<b[3]: wob=.05*math.sin((t-b[2])*3)*win(t,b[2]+1.6,b[3],.5)
        shift=np.zeros(2); push=win(t,b[4]+1.6,b[5]-.2,.5)
        def xf(p,z=zc): p=rot2(np.asarray(p,float)[:,:2],wob); return cam.pj(np.column_stack([p,np.full(len(p),z)]))
        k=sg(t,b[0]+.7,1.); tp=TIERS[I][2]; dimw=1-.65*win(t,b[2]+.1,b[4]+.2,.5)
        x.poly(xf(tp),'#22394a',k,stroke='glass',w=5,sa=k*dimw)
        for w in range(3):
            colw='cut'; 
            if push>0 and w in(1,2): colw=mixc(P['cut'],P['good'],push)
            geom(x,WING[I][w],xf,colw,k*dimw,stroke='ink',w=1)
        if t>b[2]: geom(x,hexa(13.5,math.pi/6),xf,'steel',.28*win(t,b[2],b[4],.4))
        geom(x,CORE[I],xf,mixc(P['cut'],P['steel'],win(t,b[2],b[4],.4)),k,stroke='ink',w=1)
        if t>b[1]+1.4:
            for i,(px,py) in enumerate([(-7.5,0),(7.5,0),(0,0),(-7.5,7),(7.5,7),(-7.5,-7),(7.5,-7),(0,7.5),(0,-7.5)]):
                p=xf([(px,py)])[0]; x.rect(p[0]-11,p[1]-11,22,22,'ink',.8*sg(t,b[2]+.5+i*.05,.3)*(1-sg(t,b[4],.3)),stroke='txt',lw=2) if t<b[4]+.3 else 0
    if a3>0:
        up=sg(t,b[0]+.7,1.8)
        if t<b[0]+.7: tower(x,cam,z0=zc)
        else: tower(x,cam,z0=zc,zoff=260*up,a=1-sg(t,b[0]+1.4,1.1)) if t<b[0]+2.5 else 0
        if t<b[0]+.9:
            p0,p1=cam.p1(-90,0,zc),cam.p1(90,0,zc); k=sg(t,b[0],.6); x.line(p0[0],p0[1],mix(p0[0],p1[0],k),mix(p0[1],p1[1],k),'cut',6)
    P0=lambda px,py: tuple(cam.pj(np.array([[px,py,zc]]))[0])
    k=sg(t,b[1]+1.8,.5); a=win(t,b[1]+1.6,b[2],.4)
    if a>0: 
        p=P0(0,0); x.lab(p[0]+20,p[1]-20,1060,250,'Six-sided core',sg(t,b[1]+1.7),size=44,a=a)
        for i,(w,tx,ty) in enumerate(((0,130,280),(1,1060,400),(2,1060,760))): p=P0(34*math.cos(DIRS[w]),34*math.sin(DIRS[w])); x.lab(*p,tx,ty,f'Wing {i+1}',sg(t,b[1]+2.6+i*.25),size=44,a=a)
    a=win(t,b[2],b[4]-.1,.4)
    if a>0:
        p=P0(0,0); r=P0(17.5,0)[0]-p[0]; f=.25*math.sin(t*2.2)
        curl(x,*p,r,-2.4+f,-.9+f,'txt',9,a*sg(t,b[2]+1.6)); curl(x,*p,r,.75+f,2.2+f,'txt',9,a*sg(t,b[2]+1.6)); x.text('Like a closed tube',1060,300,50,'steel',a*sg(t,b[2]+1.2),'l','b'); x.text('it resists twisting',1060,356,40,'txt',a*sg(t,b[2]+2.4),'l','sb')
    a=win(t,b[3]-.1,b[4]-.1,.35)
    if a>0:
        panel(x,1020,400,560,440,.9,a); k=ss((t-b[3]-.9)/1.6)*(1+.05*math.sin(t*4)); X,Y=1340,810; pts=[]; 
        for i in range(31): f=i/30; pts.append((X+150*k*f**2,Y-370*f))
        x.poly([(p[0]-9,p[1]) for p in pts]+[(p[0]+9,p[1]) for p in pts[::-1]],'steel',a); x.line(1220,Y,1460,Y,'mut',4,a)
        for i in range(4): x.arrow(1060,480+i*70,1160+30*math.sin(t*3+i),480+i*70,'txt',7,a)
        x.text('The core on its own',1040,440,30,'mut',a,'l','sb')
    if push>0:
        p=P0(-62,0); 
        for i in(-1,0,1): x.arrow(p[0]-150+18*math.sin(t*5),p[1]+i*52,p[0]-14,p[1]+i*52,'txt',12,push)
        x.text('Wind',p[0]-150,p[1]-90,44,'txt',push,'l','b',sh=1)
        for w in(1,2): A=P0(56*math.cos(DIRS[w]),56*math.sin(DIRS[w])); B=P0(28*math.cos(DIRS[w]),28*math.sin(DIRS[w])); x.arrow(*A,*B,'good',14,push*sg(t,b[4]+2.6,.4))
        x.text('Two wings brace it',1090,500,46,'good',push*sg(t,b[4]+2.8,.4),'l','b')
    a=win(t,b[5]-.1,b[6]-.1,.4)
    if a>0: x.text('BUTTRESSED',1060,440,112,'txt',a*sg(t,b[5]+.3),'l','an'); x.text('CORE',1060,560,112,'cut',a*sg(t,b[5]+.6),'l','an'); x.text('A smaller version: Seoul, 2004',1064,626,36,'mut',a*sg(t,b[5]+2.6),'l','sb')
    a=sg(t,b[6]-.1,.4)
    if a>0:
        p=P0(-11,5); x.lab(p[0],p[1],1060,250,'Core wall',1,size=44,a=a); S=170
        for X,wd,s1,s2,st in((1080,1.3,'4 ft 3 in','At the bottom',b[6]+.6),(1440,.5,'20 in','Near the top',b[6]+3.2)):
            k=eo((t-st)/.8); x.conc(X,800-420*k,wd*S,420*k,a); x.dim(X,350,X+wd*S,350,s1,sg(t,st+.4),size=48,a=a); x.text(s2,X+wd*S/2,846,34,'txt',a*k,'c','sb')
        human(x,1370,800,1.78*S,a=a)
    gauge(x,zc,txt=f'{zc/.3048:.0f} ft')

# 7 ---------------------------------------------------------------
def ruzgar(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.3:
        cam=Keys([(0,560,-30,-2,900,960,560),(b[1]+.3,600,-14,2,760,960,560)])(t); world(x,cam); k=math.sin(t*1.6)*7; tower(x,cam,bend=lambda z:(k*(z/828)**2,0)); streaks(x,t,1,n=60,sp=1300)
    a=sg(t,b[1]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#0f1f2b'); fr=(t-b[1])*36; X,Y,w,h=72,150,1100,495*1; simpaint(x,'sq',fr,X,Y,w,h); S=w/480; x.conc(X+(110-12)*S,Y+h/2-12*S,24*S,24*S)
            for i in range(5): x.arrow(X+18+14*math.sin(t*4+i),Y+90+i*(h-180)/4,X+105+14*math.sin(t*4+i),Y+90+i*(h-180)/4,'txt',6)
            x.text('Seen from above: a plain, flat building',X,Y+h+50,34,'mut',1,'l','sb'); k=sg(t,b[1]+2.4,.5); x.text('Swirls',X+690,Y+70,46,'txt',k,'l','b',sh=1)
            import sc1; l=sc1._sim['sq'][3]; L=(l[int(fr)%len(l)]-l.mean())/(abs(l-l.mean()).max()); g=.35+.65*sg(t,b[2]+3.4,2.5); dx=L*70*g*sg(t,b[1]+1.2,.6)
            BX,BY=1440,830; pts=[(BX+dx*(i/20)**1.7,BY-600*i/20) for i in range(21)]; x.poly([(p[0]-62,p[1]) for p in pts]+[(p[0]+62,p[1]) for p in pts[::-1]],'#2b5468',stroke='glass',w=4)
            for i in range(1,20): x.line(pts[i][0]-62,pts[i][1],pts[i][0]+62,pts[i][1],'glass',1.6,.4)
            x.line(1270,BY,1610,BY,'mut',5); k=sg(t,b[2],.4); s=1 if dx>0 else -1; x.arrow(BX+dx+s*80,250,BX+dx+s*(80+90*abs(L)*g+20),250,'cut',12,k); x.text('From the side',BX,BY-640,32,'mut',1,'c','sb')
            x.text('The pull keeps switching sides',X,Y+h+130,46,'txt',sg(t,b[2]+.6),'l','b'); x.text('If the rhythm matches, the sway grows',X,Y+h+196,46,'cut',sg(t,b[2]+3.6),'l','b')
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#1a1f22'); 
            for i in range(9): f0=1-i/9; x.poly([(960-900*f0,120+300*(1-f0)),(960+900*f0,120+300*(1-f0)),(960+900*f0,980-300*(1-f0)),(960-900*f0,980-300*(1-f0))],mixc(hx('#6f5a3f'),hx('#241f1a'),i/9),1,stroke='#1a1511',w=3)
            cam=Cam((0,0,414),(t-b[3])*26,6,2300,1700,960,500); x.c.save(); x.c.restore(); x.rect(700,806,520,H,'#2b241d'); x.rect(700,806,520,14,'#4a3f31'); tower(x,cam); streaks(x,t,1,y0=260,y1=820,n=40,sp=1500,seed=5)
            x.text('Wind tunnel',120,260,56,'txt',1,'l','b',sh=1); x.text('Model scale 1:500',120,312,36,'#d8c7a8',1,'l','sb',sh=1); x.text('The design must change',1290,300,48,'steel',sg(t,b[3]+1.9),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#142634'); k=ss((t-b[4]-.9)/2.0); cx,cy,S=900,480,6.4; ang=mix(math.pi/3,0,k); xf=lambda p:(lambda r:np.stack([cx+r[:,0]*S,cy-r[:,1]*S],1))(rot2(np.asarray(p,float)[:,:2],ang)); T=TIERS[4]
            for i in range(13):
                y0=170+i*52; pts=[]; 
                for j in range(60):
                    X=-60+j*34; dy=(y0-cy); dx=X-cx; rr=math.exp(-((dx+120*(1-k)*0)/300)**2); push=mix(1.0,.55,k); sg0=1 if dy>=0 else -1; pts.append((X,y0+sg0*push*150*rr*math.exp(-abs(dy)/170)))
                c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; x.col('glass',.45); c.set_line_width(3); c.set_dash([46,26],-t*240); c.stroke(); c.set_dash([])
            x.poly(xf(T[2]),'#22394a',1,stroke='glass',w=5); geom(x,CORE[4],xf,'cut'); [geom(x,w,xf,'cut') for w in WING[4]]
            for i in(-1,0,1): x.arrow(110+16*math.sin(t*5),cy+i*70,300+16*math.sin(t*5),cy+i*70,'txt',13)
            x.text('Strong wind',110,cy-130,42,'txt',1,'l','b',sh=1); x.text('Wing tip faces the wind',1130,790,42,'good',sg(k,.8,.2),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)*(t<b[8]+.35)
    if a>0:
        def f():
            u=t-b[5]; cam=Keys([(b[5]-.2,330,-30,18,1500,960,540),(b[6],330,40,16,1500,760,540),(b[8],360,150,14,1500,560,540)])(t); cam2=Cam((0,0,cam.t[2]),0,16,1500,1700,cam.cx,540); yaw=mix(-30,170,cl(u/(b[8]-b[5]))); world(x,cam2,'dusk')
            tower(x,cam2,rot=math.radians(yaw),hl=lambda i: win(t,b[5]+.3+i*.12,b[5]+1.5+i*.12,.35) if i<27 else 0); streaks(x,t,.8,n=30)
            k=sg(t,b[6]+.2,.5)*(1-sg(t,b[7]-.1,.4))
            if k>0:
                for i,(n,z,s) in enumerate((('p3',530,'High up'),('p2',300,'Middle'),('p1',90,'Low down'))):
                    X,Y,w,h=960,140+i*242,640,220; simpaint(x,n,(t-b[6])*34,X,Y,w,h,k); S=w/320; ti={'p1':2,'p2':12,'p3':22}[n]; p=TIERS[ti][2]*.42*S; x.poly([(X+80*S+px,Y+h/2-py) for px,py in p],'cut',k,stroke='txt',w=2); x.text(s,X+w-16,Y+40,32,'txt',k,'r','sb',sh=1)
                    r=cam2.p1(30,0,z); x.line(r[0],r[1],X,Y+h/2,'txt',2.5,.7*k)
            k=sg(t,b[7],.4)
            if k>0: x.text('CONFUSING',800,430,104,'txt',k,'l','an',sh=.8); x.text('THE WIND',800,560,136,'cut',sg(t,b[7]+.7,.4),'l','an',sh=.8)
        grp(x,a,f)
    a=sg(t,b[8]-.1,.4)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#142634'); grid(x,.06); sw=math.sin(t*2.0); BX,BY=560,822
            pts=[(BX+sw*16*(i/20)**1.7,BY-640*i/20) for i in range(21)]; x.poly([(p[0]-85,p[1]) for p in pts]+[(p[0]+85,p[1]) for p in pts[::-1]],'#1c3646',stroke='glass',w=4)
            for i in range(1,20): x.line(pts[i][0]-85,pts[i][1],pts[i][0]+85,pts[i][1],'glass',1.4,.3)
            p=pts[18]; X=p[0]-sw*34; x.rect(p[0]-70,p[1]+4,140,150,'ink'); x.line(p[0]-20,p[1]+4,X-20,p[1]+90,'txt',3); x.line(p[0]+20,p[1]+4,X+20,p[1]+90,'txt',3); x.circ(X,p[1]+112,30,'steel'); x.lab(p[0]+90,p[1]+100,BX+150,p[1]+90,'Giant pendulum',sg(t,b[8]+1.),size=40,col='steel')
            x.text('Some skyscrapers',BX,866,34,'mut',1,'c','sb'); cam=Cam((0,0,414),-24,2,3000,2330,1230,500); tower(x,cam,cut=0); x.text('Burj Khalifa',1230,866,34,'mut',1,'c','sb'); x.line(1090,822,1370,822,'mut',4); k=sg(t,b[8]+2.6); x.text('No pendulum',1330,300,56,'good',k,'l','b'); x.text('The shape is enough',1330,354,38,'txt',k,'l','sb'); x.line(360,822,760,822,'mut',4)
        grp(x,a,f)
    gauge(x,(0,585) if t>b[4] else 600 if t<b[1] else (0,828),txt='Body' if t>b[4] else None if t<b[1] else 'Whole')

# 8 ---------------------------------------------------------------
def kalip(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.4:
        top=mix(4,75,ss(t/(b[1]+.2))); cam=Keys([(0,30,-34,14,430,960,620),(b[1]+.4,60,-14,12,340,960,560)])(t); world(x,cam); tower(x,cam,top=top,style='conc'); 
        for i in range(3): crane(x,cam,top,1.2+i*2.1+t*.25,(9*math.cos(i*2.1),9*math.sin(i*2.1)))
        k=sg(t,b[0]+2.6,.4); x.text('1 floor every 3 days',120,300,100,'txt',k,'l','an',sh=1)
    a=sg(t,b[1]-.1,.4)*(t<b[7]+.35)
    if a>0:
        def f():
            night=win(t,b[4]-.4,b[5]+.3,.5); 
            paint(x,sky('dusk',1000)); paint(x,sky('night',1000),a=night) if night>0 else 0
            if night>0: moon(x,230,250,a=night)
            FH=300; Yb=640; WX=760; TW=104
            # dongu durumu
            reb=ss((t-b[2]-.6)/2.0); clo=ss((t-b[3]-.5)/1.0); pour=cl((t-b[4]-.3)/(q[4][1]-b[4]+.2)); opn=ss((t-b[5]-1.0)/.9); climb=ss((t-b[5]-3.0)/2.4); T='DAY 1' if t<b[3]-.2 else 'DAY 2' if t<b[4]-.2 else 'DAY 3' if t<b[5]-.2 else '+12 HOURS'
            if t>=b[6]-.1:
                u=(t-b[6]+.1)*1.15; n=int(u); v=u-n; T=f'FLOOR {n+2}'; reb=cl(v/.22); clo=cl((v-.2)/.14); pour=cl((v-.34)/.22); opn=cl((v-.58)/.1); climb=ss((v-.68)/.3)
            sc=climb*FH; op=max(1-clo,opn); 
            y=lambda k:Yb+sc-k*FH   # k: kat, 0 = son dokulmus duvar ustu
            x.conc(WX,y(0),TW,H-y(0)+400)
            for k in range(0,3):
                yy=y(-k); x.rect(WX-430,yy+30,430,26,'cut'); x.hatch([(WX-430,yy+30),(WX,yy+30),(WX,yy+56),(WX-430,yy+56)],a=.5)
            # yeni duvar
            for xx in(WX+20,WX+TW-20):
                yt=y(1)+10-(1-reb)*420; x.line(xx,yt,xx,yt+FH+30,'steel',8,1 if reb>0 else 0)
            if reb>0:
                for i in range(10): yy=y(1)+22-(1-reb)*420+i*30; x.line(WX+16,yy,WX+TW-16,yy,'steel',4)
            if 0<reb<1: x.line(WX+TW/2,-10,WX+TW/2,y(1)+10-(1-reb)*420,'txt',4)
            if pour>0: h=FH*pour; x.conc(WX,y(0)-h,TW,h); 
            if 0<pour<1: x.rect(WX+TW/2-16,0,32,y(0)-FH-30,'#c9d3d6'); x.rect(WX+TW/2-11,y(0)-FH-30,22,FH-h+30,'cut')
            # kalip platformu (tirmaninca yukari cikar, kamera onu izler)
            yp=Yb-FH+0  # platform ekranda sabit
            for sgn in(-1,1):
                off=op*58; x0=WX-off if sgn<0 else WX+TW+off; px=lambda d:x0+sgn*d; r=lambda d,yy,w,h,col,al=1.:x.rect(min(px(d),px(d+w)),yy,w,h,col,al)
                r(0,yp-12,20,FH+44,'#d8b98a'); 
                for i in range(4): r(20,yp+20+i*78,26,16,'#8fa3ab')
                r(46,yp-20,14,FH+60,'#8fa3ab')
                for yy in(yp-26,yp+FH+66): 
                    ln=230; r(34-(off if yy>yp+100 else 0),yy,ln,12,'#e9dcc6'); 
                    for d in(ln+20,ln-60): r(d,yy-84,6,84,'#e9dcc6')
                    r(60,yy-84,ln-34,5,'#e9dcc6')
                x.line(px(56),yp+FH+66,px(230),yp-14,'#8fa3ab',7); r(-off+0,yp+FH+30,54,26,'#8fa3ab')
                # kriko
                jx=px(24-off); jy=y(0)+178; x.rect(jx-15,yp+FH+78,30,60,'#5f7680'); x.rect(jx-8,yp+FH+120,16,max(20,jy-yp-FH-120),'#c9d3d6'); x.rect(jx-26,jy,52,30,'steel'); r(-off,jy+4,40,22,'steel')
                if climb>0 and climb<1: x.arrow(px(150),yp+FH+20,px(150),yp+FH-110,'good',14)
                human(x,px(150),yp-26,150); 
            human(x,WX+TW+190+op*58,yp+FH+66,150)
            X=1262; tg=sg(t,b[2]-.3,.4); x.rect(X-26,196,10,130*tg,'cut'); x.text(T,X,300,120,'txt',tg,'l','an',sh=1)
            S=[('Steel cage goes in',b[2]),('Forms close',b[3]),('Concrete, at night',b[4]),('Forms open and climb',b[5])]
            for i,(s,st) in enumerate(S):
                on=(t>=st-.1 and (i==3 or t<S[i+1][1]-.1) and t<b[6]) ; k=sg(t,st-.1,.4); 
                if t>=b[6]-.1: on=(i==(0 if v<.2 else 1 if v<.34 else 2 if v<.58 else 3))
                x.circ(X+10,400+i*74,9,'cut' if on else 'mut',tg*max(.35,k)); x.text(s,X+38,413+i*74,38,'txt' if on else 'mut',tg*max(.35,k),'l','b' if on else 'sb',sh=1)
            if t<b[2]:
                x.lab(WX+TW/2,y(0)+230,1210,800,'Concrete wall, cut open',sg(t,b[1]+1.6),size=40); x.lab(WX-op*58-8,yp+120,120,340,'Formwork',sg(t,b[1]+2.2),size=40); x.lab(WX-24,y(0)+190,120,800,'Hydraulic jack',sg(t,b[1]+2.8),size=40)
        grp(x,a,f)
    a=sg(t,b[7]-.1,.4)
    if a>0:
        def f():
            u=(t-b[7])/(b[8]-b[7]); base=mix(170,330,cl((t-b[7])/(D-b[7]))); cam=Cam((0,0,base-30),-28+(t-b[7])*4,20,mix(430,520,sg(t,b[8],1.)),1700,960,mix(600,740,sg(t,b[8]-.2,1.2))); world(x,cam); core=base+26; tower(x,cam,top=base,style='conc',mech=False)
            i=min(j for j,T in enumerate(TIERS) if T[1]>=base); Ls=TIERS[i][3]
            for w in range(3):
                g=wing(max(18,Ls[w]-9),DIRS[w],7.5)
                if g is not None: prism(x,cam,ccw(g.difference(hexa(13.5,math.pi/6))) if g.difference(hexa(13.5,math.pi/6)).geom_type=='Polygon' else ccw(g),base,base+10,cap='cut')
            prism(x,cam,ccw(hexa(13.5,math.pi/6)),base,core,cap='cut')
            for j in range(3): crane(x,cam,core,1.2+j*2.1+t*.2,(8*math.cos(j*2.1+.5),8*math.sin(j*2.1+.5)))
            k=1-sg(t,b[8]-.3,.4); p=cam.p1(4,-13,core-6); x.lab(p[0],p[1],1230,240,'1  Core goes first',sg(t,b[7]+1.4),size=46,a=k); p=cam.p1(33*math.cos(-1.05),33*math.sin(-1.05),base+6); x.lab(p[0],p[1],1230,400,'2  Wing walls',sg(t,b[7]+2.6),size=46,a=k); p=cam.p1(34*math.cos(-1.05)+6,34*math.sin(-1.05),base-14); x.lab(p[0],p[1],1230,560,'3  Floors follow',sg(t,b[7]+5.2),size=46,a=k)
            k=sg(t,b[8],.6)
            if k>0:
                P1=cam.p1(0,0,core+3); 
                for j,(sx,sy) in enumerate(((330,215),(880,150),(1460,235))):
                    sx+=18*math.sin(t*.5+j); f1=(t*.9+j*.33)%1; x.line(sx,sy,*P1,'steel',2.5,.55*k,dash=[10,9]); x.circ(mix(sx,P1[0],f1),mix(sy,P1[1],f1),7,'steel',k); x.rect(sx-16,sy-16,32,32,'#dfe7ea',k); x.rect(sx-78,sy-12,54,24,'#4f8fc0',k,stroke='txt',lw=1.5); x.rect(sx+24,sy-12,54,24,'#4f8fc0',k,stroke='txt',lw=1.5)
                x.circ(*P1,12,'steel',k); a0,b0=cam.p1(0,0,0),P1; x.line(P1[0],P1[1],P1[0],H,'txt',2,.5*k,dash=[14,10]); x.text('GPS keeps it straight',P1[0]+50,P1[1]+6 if False else 420,44,'txt',sg(t,b[8]+1.),'l','b',sh=1)
        grp(x,a,f)
    gauge(x,mix(4,75,ss(t/(b[1]+.2))) if t<b[1] else 75+30*0 if t<b[7] else mix(170,330,cl((t-b[7])/(D-b[7]))))

# 9 ---------------------------------------------------------------
def pump(x,X,Y,s,t,a=1.):
    x.rect(X,Y-26*s,96*s,16*s,'#c9d3d6',a); x.rect(X+6*s,Y-50*s,46*s,25*s,'steel',a,r=4*s); x.poly([(X+62*s,Y-56*s),(X+98*s,Y-56*s),(X+90*s,Y-26*s),(X+70*s,Y-26*s)],'cut',a); d=6*s*math.sin(t*7); x.rect(X+12*s+d,Y-42*s,22*s,8*s,'ink',.6*a)
    for w in(16,34,80): x.circ(X+w*s,Y-8*s,8*s,'ink',a,stroke='mut',w=2)
def beton(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[2]+.35)
    if a>0:
        cam=Keys([(0,300,-10,3,1500,1000,560),(b[1]-.1,300,-8,3,1400,1000,560),(b[1]+2.,16,0,6,262,1080,610),(b[2]+.4,24,0,5,275,1080,610)])(t); world(x,cam,'night',front=0,piles=1); top=470; tower(x,cam,top=top,cut=0,style='conc'); pipe(x,cam,t,top,1)
        k=sg(t,b[1]+1.6,.5); 
        for i in range(3): p=cam.p1(-150+i*27,0,0); x0=cam.sc((0,0,0))
        for i in range(3): p=cam.p1(-128+i*24,0,0); pump(x,p[0],p[1],cam.sc((0,0,0))*.215,t+i)
        if k>0: p=cam.p1(-93,0,14); x.text('3 pumps',p[0],p[1]-30,60,'txt',k*a,'c','b',sh=1); p=cam.p1(-7,0,42); x.lab(p[0],p[1],1390,300,'Steel pipeline',sg(t,b[1]+2.8),size=44)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            paint(x,sky('night',1000)); moon(x,1480,170); x.rect(0,800,W,H,'#1c2d3a'); X=560; Y=560; c.save(); c.translate(X,Y); c.rotate(.12); c.scale(1.9,1.); c.new_sub_path(); c.arc(0,0,190,0,2*math.pi); c.restore(); x.col('#c9d3d6'); c.fill()
            c.save(); c.translate(X,Y); c.rotate(.12); c.scale(1.9,1.); c.new_sub_path(); c.arc(0,0,165,0,2*math.pi); c.restore(); c.save(); c.clip(); x.rect(0,430,W,500,'cut'); x.hatch([(150,430),(1000,430),(1000,800),(150,800)],a=.5); r=np.random.default_rng(9); k=cl((t-b[2]-3.2)/3)
            for i in range(26):
                px=280+r.random()*560; py=mix(300,480+r.random()*200,ss(k*1.6-r.random()*.6)); s=24+r.random()*16; m=1-.35*k; c.save(); c.translate(px+8*math.sin(t+i),py); c.rotate(i+t*.2); x.rect(-s*m/2,-s*m/2,s*m,s*m,'#d6f0ff',.95 if k>0 else 0,stroke='#8fc7e8',lw=2); c.restore()
            for i in range(3): ph=t*1.6+i*2.1; c.move_to(250,520+i*70); c.curve_to(450,480+i*70+20*math.sin(ph),650,620+i*60+20*math.cos(ph),900,560+i*60); x.col('ink',.35); c.set_line_width(10); c.stroke()
            c.restore(); x.rect(300,760,560,40,'#5f7680'); x.lab(560,470,130,250,'Buz parçaları',sg(t,b[2]+4.6),size=44,col='#cfeeff') if False else x.text('Ice in the mix',560,300,50,'#cfeeff',sg(t,b[2]+4.4),'c','b',sh=1)
            for i,(v,col,s,d) in enumerate((('≈ 104 °F','steel','Air, even at night',.9),('82 °F','#9fd8ff','Concrete on arrival',4.9))): k=sg(t,b[2]+d,.5); x.text(v,1120,400+i*210,130,col,k,'l','an',sh=1); x.text(s,1124,450+i*210,38,'txt',k,'l','sb',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[6]+.35)
    if a>0:
        def f():
            L4=q[4][1]-b[4]; ev=[(b[3]+1.4,452,'May 2007'),(b[4]+.3,533,'August 2007'),(b[4]+L4*.55,601,'November 2007'),(b[5]+.9,606,'spring 2008')]
            h=300; 
            for s,v,_ in ev: h=mix(h,v,ss((t-s+1.1)/1.2))
            cam=Cam((0,0,330),-5+(t-b[3])*.5,2,1720,1700,700,505); world(x,cam,'night',front=0); tower(x,cam,top=min(585,h),cut=0,style='conc'); 
            if h>585: Z=cam.p1(0,0,585); Z2=cam.p1(0,0,h); x.line(*Z,*Z2,'cut',16)
            pipe(x,cam,t,h,1); pr=[cam.p1(-150+i*40,0,0) for i in range(3)]; [pump(x,p[0]-20,p[1],.42,t+i) for i,p in enumerate(pr)]
            for (s,v,n),Y in zip(ev,(470,385,300,205)):
                k=sg(t,s,.4); p=cam.p1(18,0,v); big=v==606; col='cut' if big else 'txt'; z=112 if big else 60; X=900
                if k>0: x.line(p[0]-60,p[1],p[0]+40,p[1],col,6 if big else 3,k); x.line(p[0]+40,p[1],X-20,Y-z*.36,col,3 if big else 2,k); vt={452:'1,483 ft',533:'1,749 ft',601:'1,972 ft',606:'1,988 ft'}[v]; w=x.text(vt,X,Y,z,col,k,'l','an',sh=1); x.text(n,X+x.tw(vt,z,'an')+22,Y-2,38,'mut' if not big else 'txt',k,'l','sb',sh=1)
            x.text('World record',1192,150,46,'steel',sg(t,b[5]+3),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[6]-.1,.4)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#142634'); grid(x,.06); k=eo((t-b[6]-.2)/1.4); half=ss((t-b[6]-4.2)/1.4); s=8.0; S=69*s*k; X,Y=560,820; d=S*.36; 
            x.poly([(X+S,Y),(X+S+d,Y-d*.7),(X+S+d,Y-S-d*.7),(X+S,Y-S)],'#a83c25'); x.poly([(X,Y-S),(X+d,Y-S-d*.7),(X+S+d,Y-S-d*.7),(X+S,Y-S)],'#ff9b82'); x.conc(X,Y-S,S,S,gap=16)
            if half>0: h=S*.5*half; x.rect(X,Y-h,S,h,'steel',.9); x.poly([(X+S,Y),(X+S+d,Y-d*.7),(X+S+d,Y-h-d*.7),(X+S,Y-h)],'#c99a35',.95)
            x.line(100,Y,1690,Y,'mut',3); human(x,480,Y,1.78*s*1.0); 
            for i in range(6): x.rect(330,Y-(i+1)*24,90,21,'#3a5766')
            x.text('6-story building',375,Y-162,28,'mut',k,'c','sb'); x.dim(X-26,Y,X-26,Y-69*s,'226 ft',sg(t,b[6]+1.3),size=44,al='r',off=20); x.text('430,000 cu yd',X+20,Y-S+90,84,'ink',k,'l','an'); x.text('About half: pumped over 32 months',X+20,Y-40,33,'ink',sg(half,.6,.4),'l','b'); x.text('If it were one cube',X+20,Y-S+134,34,'ink',k,'l','sb')
        grp(x,a,f)
    gauge(x,0 if t<b[3] else h_now(t,b,q) if t<b[6] else 606)
def h_now(t,b,q):
    h=300; L4=q[4][1]-b[4]
    for s,v in((b[3]+1.4,452),(b[4]+.3,533),(b[4]+L4*.6,601),(b[5]+.5,606)): h=mix(h,v,ss((t-s+1.1)/1.2))
    return h
def pipe(x,cam,t,top,a):
    path=[(-126,2),(-30,2),(-7.5,2),(-7.5,top)]; w=max(4,cam.sc((0,0,min(top,200)))*.9); p=[cam.p1(u,0,v) for u,v in path]
    x.poly(p,None,stroke='#dfe7ea',w=w,close=False,sa=a); x.poly(p,None,stroke='#7c2d1c',w=w*.55,close=False,sa=a); L=118+top; sp=26 if cam.sc((0,0,0))>3 else 46
    for i in range(int(L/sp)+1):
        d=(i*sp+t*70)%L; 
        u,v=(-126+d,2) if d<118.5 else (-7.5,2+d-118.5)
        if v<=top: x.circ(*cam.p1(u,0,v),w*.36,'#ffb09a',a)

# 10 --------------------------------------------------------------
def kisalma(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=1-sg(t,b[2]-.3,.4); paint(x,sky('flat')); grid(x,.05)
    if a>0:
        def f():
            Y=840; k=ss((t-b[0]-1.4)/3.2); n=9; h=72; 
            def frame(X,sc,tall,al,lab):
                for i in range(n):
                    y0=Y-i*h*tall*sc; y1=y0-h*tall*sc; bulge=1+.10*(1-sc)*6; x.rect(X-170,y1,340,11,'cut',al); 
                    for cx in(-150,-20,110): x.conc(X+cx-(bulge-1)*20,y1+11,40*bulge,y0-y1-11,al,gap=9,edge=False)
                x.text(lab,X,Y+36 if False else 0,30,'txt',0)
                return Y-n*h*tall*sc
            k2=sg(t,b[1]+.8,1.4); X=mix(620,420,sg(t,b[1]-.1,.8)); top0=Y-n*h; tp=frame(X,1-.10*k,1,1,''); x.line(X-250,top0,X+250,top0,'txt',2.5,.9,dash=[12,9]); x.line(120,Y,1690,Y,'mut',4)
            for i in range(3): x.arrow(X-120+i*120,tp-100+8*math.sin(t*3),X-120+i*120,tp-14,'txt',9,sg(t,b[0]+1.2))
            if k>.2: x.dim(X+215,top0,X+215,tp,'shorter',1,size=38,off=18,a=sg(k,.3,.4),col='cut')
            x.text('Çok abartılı gösterim',X-170,Y+38 if False else 190-60 if False else 176,28,'mut',.9,'l','m') if False else 0
            if k2>0:
                X2=1180; tall=1+.10*k2/.9; back=ss((t-b[1]-4.6)/1.8); tp2=frame(X2,1-.10*back,tall,k2,''); x.line(X2-250,top0,X2+250,top0,'good',3,k2,dash=[12,9]); x.text('Target height',X2+240,top0+44,34,'good',k2,'l','sb',sh=1); 
                for i in range(n): x.text('+',X2+190,Y-(i+.35)*h*tall*(1-.10*back),40,'steel',k2*(1-back),'l','b')
        grp(x,a,f); note(x,'Shrinking greatly exaggerated',a)
    a=sg(t,b[2]-.1,.4)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#142634'); grid(x,.05); cam=Cam((0,0,414),-16,2,3000,2330,420,505); tower(x,cam,cut=0); x.line(260,827,600,827,'mut',4); fl=['17–18','40–42','73–75','109–111','136–138']
            for i,(m0,m1) in enumerate(MECH[:5]):
                k=sg(t,b[2]+.8+i*.22,.4); l=cam.p1(-58,0,m0); r=cam.p1(22,0,m1); x.rect(l[0],r[1],r[0]-l[0],l[1]-r[1],'steel',.9*k); x.line(r[0],(l[1]+r[1])/2,560,(l[1]+r[1])/2,'steel',2,k); x.text('Floors '+fl[i],572,(l[1]+r[1])/2+10,28,'steel',k,'l','sb')
            k=sg(t,b[3]-.1,.6)
            if k>0:
                Y=830; hh=660; load=ss((t-b[3]-1.2)/1.2)*(.8+.2*math.sin(t*2.4)); con=sg(t,b[3]+3.2,1.0)
                for X,s,amp,has in((980,'Not tied',95,0),(1420,'Tied together',42,1)):
                    kk=k if not has else k*sg(t,b[3]+2.4,.5); dx=lambda z:amp*load*(z/hh)**1.7; F=lambda u,z:(X+u+dx(z),Y-z)
                    if kk<=0: continue
                    seg=22; L=[F(-34,hh*i/seg) for i in range(seg+1)]; R=[F(34,hh*i/seg) for i in range(seg+1)]; x.poly(L+R[::-1],'cut',kk)
                    for u in(-120,112): x.poly([F(u,hh*i/seg) for i in range(seg+1)]+[F(u+10,hh*i/seg) for i in range(seg,-1,-1)],'#c9d3d6',kk)
                    for i in range(1,24): z=hh*i/24; x.line(*F(-116,z),*F(-34,z),'mut',2,.7*kk); x.line(*F(34,z),*F(116,z),'mut',2,.7*kk)
                    if has:
                        for i in range(5): z=hh*(.14+i*.19); x.poly([F(-120,z),F(-34,z),F(-34,z+34),F(-120,z+34)],'steel',kk*con); x.poly([F(34,z),F(122,z),F(122,z+34),F(34,z+34)],'steel',kk*con)
                    x.line(X-160,Y,X+160,Y,'mut',4,kk); x.text(s,X,870,32,'good' if has else 'mut',kk,'c','sb'); x.line(X,Y-hh-20,X,Y-hh+20,'txt',2,.6*kk)
                for i in range(4): x.arrow(772,250+i*110,842+14*math.sin(t*4+i),250+i*110,'txt',8,k*load)
        grp(x,a,f)
    gauge(x,(0,585),txt='Body')

# 11 --------------------------------------------------------------
def insan(x,t,q,D):
    b=[c[0] for c in q]; paint(x,sky('somb')); c=x.c; a=1-sg(t,b[3]-.3,.5)
    n=120
    if t<b[5]-.2:
        a=1-sg(t,b[5]-.5,.4); cnt=int(n*eo((t-b[0]-.2)/2.8)); step=sg(t,b[4]+.2,1.0); dim=sg(t,b[2],1.); 
        for i in range(cnt):
            r=i//24; j=i%24; X=130+j*66; Y=478+r*87; f=sg(t,b[0]+.2+i*.018,.3); act=(r==4 and 0) or (r==4 and j<24) or (r==3 and j==23)
            up=26*step if act else 0; al=f*a*(mix(1,.42,dim) if not(act and step>0) else mix(.42,1,step)); human(x,X,Y+up*.0,72+6*step*act,'cut' if act and step>.5 else 'txt',al)
        x.text('Each figure is 100 people',130,872,28,'mut',a*sg(t,b[1]+.5)*(1-sg(t,b[4],.3)),'l','m')
        k=sg(t,b[1],.4)*(1-sg(t,b[2]-.2,.4)); x.text(f'{int(12000*eo((t-b[1])/2)):,} people',130,330,140,'txt',k,'l','an'); x.text('22 million hours',860,330,64,'steel',k*sg(t,b[1]+3.6,.4),'l','b')
        k=win(t,b[2]+.2,b[3]-.1,.4); x.text('Most came from South Asia',130,320,76,'txt',k*sg(t,b[2]+2.),'l','b')
        k=win(t,b[3]+.1,b[4]-.1,.4); x.text('£2.84 a day',130,310,130,'cut',k*sg(t,b[3]+2.2),'l','an'); x.text('Unskilled laborer, 2006, as reported in the press',134,370,36,'mut',k*sg(t,b[3]+2.6),'l','sb')
        k=win(t,b[4],b[5]-.1,.35); x.text('≈ 2,500 workers protested',130,320,84,'cut',k*sg(t,b[4]+.5),'l','b'); x.text('March 2006',134,376,38,'mut',k*sg(t,b[4]+.7),'l','sb')
    a=sg(t,b[5]-.1,.4)*(1-sg(t,b[6]-.2,.4))
    if a>0:
        x.text('Criticized',130,270,40,'mut',a,'l','sb'); L=q[5][1]-b[5]
        for i,(s,f) in enumerate((('Housing',.52),('Working hours',.66),('Pay',.86))): k=a*sg(t,b[5]+L*f,.4); x.rect(130,330+i*150,10,96,'cut',k); x.text(s,170,402+i*150,84,'txt',k,'l','b')
        x.text('BBC, Human Rights Watch',130,830,34,'mut',a,'l','sb')
    a=sg(t,b[6]-.1,.4)
    if a>0:
        X,Y,w,h=560,170,760,650; x.rect(X,Y,w,h,'#e6dcc8',a); x.rect(X,Y,w,76,'#c9bda4',a); x.text('Reported deaths',X+36,Y+52,38,'ink',a,'l','b')
        for i in range(8): x.line(X+36,Y+140+i*66,X+w-36,Y+140+i*66,'#9b907b',2.5,a)
        x.text('1',X+60,Y+132,54,'ink',a*sg(t,b[6]+.5),'l','b')
        k=sg(t,b[6]+2.6,.6)
        for i in range(1,8): x.text('?',X+60,Y+132+i*66,46,'cutd',a*k*sg(t,b[6]+2.6+i*.15,.3),'l','b')
        x.text('Records inadequate',X+130,Y+130+4*66,50,'cutd',a*sg(t,b[6]+3.4),'l','b')

# 12 --------------------------------------------------------------
UP=[(585,604,11.5),(604,632,9),(632,664,7),(664,700,5.2),(700,739,3.6)]
def uc(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; last=b[7]
    if t<last+.5:
        kz=ss((t-b[3]+.6)/1.8); s=mix(2.55,4.0,kz); zc=mix(672,650,kz); cx=700; X=lambda u:cx+u*s*1.55; Y=lambda z:500-(z-zc)*s
        kz2=ss((t-b[4]+.8)/1.6); s=mix(s,2.9,kz2); zc=mix(zc,690,kz2)
        g=C.LinearGradient(0,0,0,H); g.add_color_stop_rgb(0,*hx('#0f2233')); g.add_color_stop_rgb(1,*hx('#3b5c66')); c.set_source(g); c.paint()
        for z0,z1,i in [(TIERS[j][0],TIERS[j][1],j) for j in range(21,27)]:
            l,r=CH[i]; l=max(l,-26); r=max(r,12); x.rect(X(l),Y(z1),X(r)-X(l),Y(z0)-Y(z1)+1,'inner'); f=math.ceil(z0/FLOOR)*FLOOR
            while f<z1: x.line(X(l),Y(f),X(r),Y(f),'cut',max(2,.4*s)); f+=FLOOR
            for u in(l,-11,11,r): x.rect(X(u)-.8*s,Y(z1),1.6*s,Y(z0)-Y(z1)+1,'cut')
        hl=sg(t,b[0]+2.6)
        for z0,z1,r in UP:
            x.rect(X(-r),Y(z1),X(r)-X(-r),Y(z0)-Y(z1),'#3a3220'); n=max(2,int((z1-z0)/9)); 
            for i in range(n):
                a0,a1=mix(z0,z1,i/n),mix(z0,z1,(i+1)/n); x.line(X(-r),Y(a0),X(r),Y(a0),'steel',max(1.6,.5*s))
                for sg0 in(-1,1): x.line(X(sg0*r),Y(a0),X(sg0*1.9),Y(a1),'steel',max(1.2,.35*s),.65)
            for u in(-r,r): x.line(X(u),Y(z0),X(u),Y(z1),'steel',max(3,1.1*s))
            x.rect(X(-1.7),Y(z1),X(1.7)-X(-1.7),Y(z0)-Y(z1),'inner')
        x.line(120,Y(585),1690,Y(585),'txt',2.5,.8*sg(t,b[0]+.8),dash=[14,10]); a=1-sg(t,b[2]-.4,.4)
        x.text('1,919 ft, floor 156',1130,Y(585)-18,44,'txt',a*sg(t,b[0]+1.2),'l','b',sh=1); x.text('Concrete',1130,Y(585)+58,44,'cut',a*sg(t,b[0]+3.),'l','b',sh=1); x.text('Steel',1130,Y(585)-100,44,'steel',a*sg(t,b[0]+3.6),'l','b',sh=1)
        k=win(t,b[1],b[2]-.1,.35); x.text('Over 4,000 metric tons of steel',1000,250,60,'steel',k*sg(t,b[1]+1.),'l','b',sh=1)
        # boru: 143 m, tepesi baslangicta 739, sonunda 828
        L=143; st=[ss((t-b[4]-1.6-i*(b[6]-b[4]-2.0)/8)/((b[6]-b[4]-2.0)/8*.8)) for i in range(8)]; rise=89*sum(st)/8; done=ss((t-b[3]-.7)/(q[3][1]-b[3])); build=done if t<b[4] else 1; base=596+rise; topz=base+L*build
        if t>b[3]-.2:
            N=int(L/5); 
            for i in range(N):
                if i/N>build: break
                z0=base+i*5; z1=min(z0+5,topz); x.rect(X(-1.35),Y(z1),X(1.35)-X(-1.35),Y(z0)-Y(z1),'#eef3f4' if i%2 else '#cfdadd'); x.line(X(-1.35),Y(z0),X(1.35),Y(z0),'#6f8088',1.5)
            if build<1:
                pz=585+((t*26)%60); x.rect(X(-24),Y(585)-0,2,2,'steel',0); f=(t*.55)%1; hx0=mix(-24,0,ss(f*1.4)); x.rect(X(hx0)-7*1.3,Y(596-12),18,22,'#eef3f4'); wy=Y(topz); r=np.random.default_rng(int(t*20))
                for i in range(12): an=r.random()*6.28; d=r.random()*34; x.line(cx,wy,cx+d*math.cos(an),wy+d*math.sin(an),'#fff2b0',2,.9)
        k=win(t,b[2],b[3]-.2,.4)
        if k>0:
            cx0=1240; x.line(cx0,Y(650),cx0,Y(560) if False else 760,'mut',12,k); x.line(cx0,Y(650),cx0+170,Y(715),'mut',10,k); x.line(cx0+170,Y(715),cx0+170,Y(670),'mut',3,k); x.rect(cx0+160,Y(670),20,130,'#cfdadd',k); q0=sg(t,b[2]+1.6,.3); x.line(cx0-110,760,cx0+290,270,'cut',16,q0*k); x.line(cx0-110,270,cx0+290,760,'cut',16,q0*k); x.text('Built inside the tower',1000,850,48,'txt',k*sg(t,b[2]+2.8),'l','b',sh=1)
        k=win(t,b[3]+.3,b[4]-.1,.4); x.lab(X(1.4),Y(680),1130,300,'16-foot sections',sg(t,b[3]+.8),size=46,a=k); x.text('Welded together inside',1130,358,38,'steel',k*sg(t,b[3]+3.2),'l','sb',sh=1)
        if t>b[4]-.2:
            k=sg(t,b[4],.5); jz=672
            for u in(-3.4,3.4,0): 
                if u: x.line(X(u),Y(jz),X(u*.45),Y(base+4),'txt',4,k); x.rect(X(u)-12,Y(jz)-34,24,34,'cut',k); x.rect(X(u)-18,Y(jz),36,9,'txt',k)
            aa=1-sg(t,b[6]-.2,.4); x.lab(X(3.4)+12,Y(jz)-16,1130,300,'3 hydraulic jacks',sg(t,b[4]+.7),size=46,col='cut',a=aa); x.lab(X(1.6),Y(base+30),1130,420,'Steel cables',sg(t,b[4]+2.),size=46,a=aa)
            k=win(t,b[5]-.6,b[6]-.1,.4); x.text(f'+{rise/.3048:.0f} ft',1130,590,150,'steel',k,'l','an',sh=1); x.text(f'{min(8,sum(1 for v in st if v>.5))} / 8 steps   ·   33 ft an hour',1134,646,38,'txt',k,'l','sb',sh=1)
            if rise>2 and t<b[6]: x.arrow(X(0)+46,Y(topz)+60,X(0)+46,Y(topz)-20,'good',10)
            k=sg(t,b[6],.5)
            if k>0: x.rect(X(-1.35),Y(739),X(1.35)-X(-1.35),Y(base)-Y(739),'cut',k); x.dim(X(12),Y(739),X(12),Y(base),'≈ one third stays inside',k,size=46,off=26); x.dim(X(12),Y(828),X(12),Y(739),'outside',k,size=40,off=26,col='mut')
    a=sg(t,last-.1,.5)
    if a>0:
        def f():
            u=t-last; cam=Keys([(last-.2,640,-30,2,900,900,520),(last+2.4,420,-12,3,1700,760,520),(D,420,-4,3,1700,760,520)])(t); world(x,cam,'dusk'); tower(x,cam,glassto=540); A=cam.p1(100,0,0); B=cam.p1(100,0,828); x.dim(*A,*B,'',sg(t,last+1.6,.9)); x.text('2,717 ft',B[0]+50,470,190,'txt',sg(t,last+2.0),'l','an',sh=.8); x.text('January 2009',B[0]+56,540,50,'steel',sg(t,last+2.3),'l','b',sh=1)
        grp(x,a,f)
    gauge(x,585 if t<b[2] else (585,828) if t<last else 828,txt=None if t<b[2] or t>last else 'Spire')

# 13 --------------------------------------------------------------
def cephe(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[3]+.3:
        g=mix(0,34,ss((t-b[1]-3.4)/3.5)); cam=Keys([(0,300,-38,4,900,960,560),(b[1]-.1,430,-30,6,520,960,560),(b[1]+3.,60,-24,10,330,900,560),(b[2]-.3,60,-18,10,360,900,560),(b[2]+1.8,250,-14,5,1150,860,540),(b[3]+.3,250,-10,5,1150,860,540)])(t); world(x,cam); kb=sg(t,b[1]+.4,1.2); 
        if kb<1 and t<b[1]+1.6: tower(x,cam); 
        if kb>0: tower(x,cam,top=460,glassto=max(.5,g),style='glass',a=kb)
        for j in range(3): crane(x,cam,460,1+j*2.1+t*.2,(8*math.cos(j*2.1),8*math.sin(j*2.1)),a=kb)
        k=win(t,b[1]+.4,b[2]-.1,.4); x.text('2006: First facade company goes bankrupt',120,250,46,'txt',k*sg(t,b[1]+1.),'l','b',sh=1); x.text('May 2007: First panel',120,320,46,'glass',k*sg(t,b[1]+4.),'l','b',sh=1)
        k=sg(t,b[2]+1.4,.5); p=cam.p1(24,0,452); x.lab(p[0],p[1],1180,p[1]+40,'Concrete: 1,476 ft',k,size=54,col='cut'); p=cam.p1(52,0,18); x.lab(p[0],p[1],1180,p[1]-60,'Glass: just starting',sg(t,b[2]+2),size=54,col='glass')
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#142634'); grid(x,.05); S=176; X,Y=300,830; k=eo((t-b[3]-.2)/.9); wd,h=1.4*S,3.3*S; glassp(x,X,Y-h*k,wd,h*k); human(x,720,Y,1.78*S); x.line(180,Y,900,Y,'mut',4); x.dim(X,Y-h-34,X+wd,Y-h-34,'4 ft 7 in',sg(t,b[3]+1.),size=42); x.dim(X-34,Y,X-34,Y-h,'10 ft 10 in',sg(t,b[3]+1.2),size=42,al='r')
            x.text(f'≈ {int(26000*eo((t-b[3]-.5)/2)):,}',1000,430,190,'txt',sg(t,b[3]+.4),'l','an'); x.text('facade panels',1006,492,52,'txt',sg(t,b[3]+.6),'l','sb'); x.text('≈ 800 lb each',1006,640,64,'glass',sg(t,b[3]+3.2),'l','b')
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#1f3f50'); x.rect(0,0,880,H,'#1a2530'); L=q[4][1]-b[4]; FX=880; hh=330
            for i in range(3):
                Y=230+i*hh; x.conc(0,Y,FX-40,58); x.rect(0,Y+58,FX-90,6,'#33424c'); 
                if i<2: human(x,430+i*170,Y+hh,205)
            for i in range(3):
                k=eo((t-b[4]-.7-(2-i)*.55)/.8); Y=230+(i-1)*hh; ox=(1-k)*420; 
                if k<=0: continue
                x.rect(FX+18+ox,Y-20,16,hh-8,'glass',.85); x.rect(FX+44+ox,Y-20,16,hh-8,'glass',.6); x.rect(FX+12+ox,Y-32,58,16,'#c9d3d6'); x.rect(FX+12+ox,Y+hh-34,58,16,'#c9d3d6'); x.rect(FX+70+ox,Y-32,14,hh+12,'#eef3f4')
                x.rect(FX-34+ox,Y-8,54,16,'steel'); x.rect(FX-34+ox,Y-8,14,34,'steel')
            for i in range(3): Y=230+i*hh; x.rect(FX-64,Y-14,30,40,'#8fa3ab'); x.circ(FX-49,Y+6,6,'ink')
            p=sg(t,b[4]+2.4,.5); x.lab(FX-40,230+6,1130,250,'Hook',p,size=46,col='steel',sub='Fixed to the edge of the floor'); x.lab(FX+36,410,1130,440,'Glass panel',sg(t,b[4]+1.6),size=46,col='glass'); x.lab(FX-80,590,1130,660,'Concrete floor',sg(t,b[4]+2.9),size=46,col='cut')
            k=sg(t,b[4]+L*.55,.5)
            for i in(1,2): Y=230+i*hh; x.arrow(FX+100,Y-150,FX+100,Y-40,'txt',10,k); x.arrow(FX+90,Y+100 if False else Y+84,FX-140,Y+84,'txt',10,k) if False else x.arrow(FX-60,Y+30,FX-300,Y+30,'txt',10,k)
            x.text('The load goes into the floor',1130,800,40,'txt',k,'l','b')
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)*(t<b[7]+.35)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#d9a066'); g=C.LinearGradient(0,0,W,0); g.add_color_stop_rgb(0,*hx('#e0a968')); g.add_color_stop_rgb(.45,*hx('#7f7a68')); g.add_color_stop_rgb(1,*hx('#152b39')); c.set_source(g); c.paint(); X=760; x.rect(X,110,56,H,'glass',.72); x.rect(X+140,110,56,H,'glass',.5); x.rect(X+56,110,84,H,'txt',.10); x.rect(X-7,110,9,H,'#fff4e2'); x.rect(X+56,110,84,46,'#8fa3ab'); 
            for i in range(5):
                Y=250+i*130; k=sg(t,b[5]+1.5+i*.12,.7); ph=(t*1.4+i*.2)%1; x.line(150,Y-170,mix(150,X-8,k),mix(Y-170,Y,k),'#fff1c4',9,.95*(1-.0)); 
                if k>=1: k2=sg(t,b[5]+2.3+i*.12,.6); x.line(X-8,Y,mix(X-8,330,k2),mix(Y,Y+125,k2),'#fff1c4',6,.8); x.line(X,Y,mix(X,X+430,k2),mix(Y,Y+86,k2),'#fff1c4',2.5,.5)
            k=1-sg(t,b[6]-.2,.4); x.lab(X+98,330,1130,300,'Pocket of air',sg(t,b[5]+1.4),size=48,a=k); x.lab(X+170,520,1130,500,'Two layers of glass',sg(t,b[5]+.6),size=48,a=k,col='glass'); x.text('Reflected sunlight',150,870 if False else 820,46,'ink',k*sg(t,b[5]+2.9),'l','b')
            k=sg(t,b[6]-.1,.4)
            if k>0:
                c.push_group(); x.rect(0,0,W,H,'#142634'); cam=Keys([(b[6]-.2,330,-34,4,300,1000,540),(b[7],345,-8,6,250,1000,540)])(t); world(x,cam); tower(x,cam); 
                ph=(t-b[6])*.5; I=min(j for j,T in enumerate(TIERS) if T[1]>=330); x.text('Vertical steel fins',120,760,60,'txt',sg(t,b[6]+1.),'l','b',sh=1); c.pop_group_to_source(); c.paint_with_alpha(k)
        grp(x,a,f)
    a=sg(t,b[7]-.1,.4)
    if a>0:
        def f():
            x.rect(0,0,W,H,'#142634'); grid(x,.05); L=q[7][1]-b[7]
            for X,n,s,st,cols,w,h in((150,25,'Early days: 20–30 a day',b[7]+.3,5,56,104),(700,175,'Fastest days: 175 a day',b[7]+L*.5,25,32,76)):
                k=cl((t-st)/1.6); x.text(s,X,236,40,'txt',sg(t,st-.1,.3),'l','b')
                for i in range(int(n*k)): r,j=divmod(i,cols); glassp(x,X+j*(w+6),270+r*(h+6),w,h)
        grp(x,a,f)
    gauge(x,452 if b[2]<t<b[3] else (0,585) if t<b[1] or t>b[3] else 10,txt='Facade' if t<b[1] or t>b[3] else None)
def glassp(x,X,Y,w,h):
    if h<=2: return
    g=C.LinearGradient(X,Y,X+w,Y+h); g.add_color_stop_rgb(0,*hx('#a8dbe2')); g.add_color_stop_rgb(.55,*hx('#3f7f92')); g.add_color_stop_rgb(1,*hx('#e8b98a')); x.c.rectangle(X,Y,w,h); x.c.set_source(g); x.c.fill(); x.rect(X,Y,w,h,None,stroke='#dfe7ea',lw=max(1.5,w*.03)); x.rect(X,Y+h*.72,w,h*.045,'#dfe7ea') if h>60 else 0

# 14 --------------------------------------------------------------
ZX=3.1; HF=lambda n:n*FLOOR
ZONES=[(1,16,'Hotel and residences','#e39a5b'),(19,37,'Homes','#d7c08a'),(38,39,'Hotel','#e39a5b'),(44,72,'Homes','#d7c08a'),(77,108,'Homes','#d7c08a'),(112,121,'Offices','#8fb7d6'),(122,122,'Restaurant','#e39a5b'),(124,125,'Observation deck','#ff6a48'),(126,147,'Offices','#8fb7d6'),(148,148,'Observation deck','#ff6a48'),(149,154,'Offices and lounge','#8fb7d6')]
def prof(z):
    for a0,b0,p,L in TIERS:
        if z<b0: return p[:,0].min(),p[:,0].max()
    return -1,1
def icerisi(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; paint(x,sky('flat')); s=.862; Yg=830; Y=lambda z:Yg-z*s; cx=760; X=lambda u:cx+u*ZX; k=ss((t-.3)/2.6)
    paint(x,sky('dusk',860)); x.rect(0,Yg,W,H,'#8f6748'); x.rect(0,Yg,W,10,'#d9b377')
    c.save(); zt=mix(0,840,k); c.rectangle(0,Y(zt),W,H); c.clip()
    for a0,b0,p,L in TIERS[:27]:
        l,r=p[:,0].min(),p[:,0].max(); x.rect(X(l),Y(b0),(r-l)*ZX,(b0-a0)*s+1,'inner')
    zn=lambda f0,f1,col,al: [x.rect(X(prof((z+.5)*FLOOR)[0]),Y((z+1)*FLOOR)+.6,(prof((z+.5)*FLOOR)[1]-prof((z+.5)*FLOOR)[0])*ZX,FLOOR*s-1.1,col,al) for z in range(f0-1,f1)]
    seen=set(); dim=1-.72*sg(t,b[2]-.2,.5)
    for i,(f0,f1,n,col) in enumerate(ZONES): zn(f0,f1,col,.9*sg(t,b[1]+.2+(0 if 'Hotel'==n[:4] else 1.0 if n=='Homes' else 2.0 if 'Office' in n else 3.4),.5)*dim)
    for m0,m1 in MECH: 
        for z in np.arange(m0,m1,FLOOR): l,r=prof(z); x.rect(X(l),Y(z+FLOOR),(r-l)*ZX,FLOOR*s,'#6b7f88',.8)
    for a0,b0,p,L in TIERS[:27]:
        l,r=p[:,0].min(),p[:,0].max(); f=math.ceil(a0/7.5)*7.5
        while f<b0: x.line(X(l),Y(f),X(r),Y(f),'cut',1.1,.6); f+=7.5
        for u in(l,r): x.line(X(u),Y(a0),X(u),Y(b0),'cut',4)
        x.line(X(l),Y(b0),X(r),Y(b0),'cut',3)
    x.rect(X(-12),Y(585),24*ZX,585*s,'#101a24',.92); [x.line(X(u),Y(0),X(u),Y(585),'cut',3.5) for u in(-12,0,12)]
    for a0,b0,r in SP: x.rect(X(-r*.8),Y(b0),1.6*r*ZX,(b0-a0)*s+1,'#3a3220',1,stroke='steel',lw=2)
    c.restore()
    if k<1: x.line(cx-330,Y(zt),cx+330,Y(zt),'cut',6)
    a=win(t,b[1],b[2]-.1,.4)
    if a>0:
        for z,s1,d,col in((8,'Hotel',.4,'#ffd9b0'),(58,'Homes',1.2,'#efdcab'),(92,'Homes',1.3,'#efdcab'),(136,'Offices',2.2,'#a9cbe6')): r=prof(HF(z))[1]; x.lab(X(r)-14,Y(HF(z)),1180,Y(HF(z))+14,s1,sg(t,b[1]+d),size=46,col=col,a=a)
        for z,s1,d in((124.5,'124, 125: views',4.4),(148,'148: views',6.6)): l=prof(HF(z))[0]; x.lab(X(l)+8,Y(HF(z)),170,Y(HF(z))+14+(0 if z<130 else -20),s1,sg(t,b[1]+d),size=44,col='cut',a=a)
    # asansorler
    k=sg(t,b[2],.5)*(1-.6*sg(t,b[4],.5))
    if k>0:
        for i,(u,z0,z1,sp,ph) in enumerate(((-9.5,0,HF(43),46,0),(-6.2,0,HF(76),52,.4),(-2.9,0,HF(123),60,.7),(2.9,0,504,66,.2),(6.2,HF(43),HF(73),40,.5),(9.5,HF(76),HF(109),40,.1),(6.2,HF(123),HF(154),40,.8))):
            L=z1-z0; p=((t*sp/L)+ph)%2; p=p if p<1 else 2-p; z=z0+p*L; x.line(X(u),Y(z0),X(u),Y(z1),'txt',1.2,.35*k); x.rect(X(u)-7,Y(z)-18,14,20,'steel',k,r=2)
        a=win(t,b[2],b[3]-.1,.4); x.text('57 elevators',1130,330,110,'txt',a*sg(t,b[2]+.5),'l','an',sh=1); x.text('Up to 33 feet per second',1134,392,42,'steel',a*sg(t,b[2]+2.4),'l','b',sh=1)
    a=win(t,b[3],b[4]-.1,.4)
    if a>0:
        for i,f in enumerate((43,76,123)):
            z=HF(f); l,r=prof(z); kk=sg(t,b[3]+.2+i*.55,.4)*a; x.rect(X(l),Y(z+6),(r-l)*ZX,9*s,'steel',kk); x.lab(X(r),Y(z+2),1180,Y(z)+14,f'Floor {f}',1,size=52,col='steel',a=kk)
        x.text('Sky lobbies',1180,Y(HF(123))-70,40,'txt',a*sg(t,b[3]+2.),'l','sb',sh=1)
    a=win(t,b[4],b[5]-.1,.4)
    if a>0:
        st=[-6]+[m[0]+4 for m in MECH]; g=(t-b[4]-.4)/(q[4][1]-b[4])*6.4
        for i in range(len(st)-1):
            f=ss(g-i); x.line(X(0)+(-20 if i%2 else 20),Y(st[i]),X(0)+(-20 if i%2 else 20),Y(mix(st[i],st[i+1],f)),'water',9,a if f>0 else 0); l,r=prof(st[i+1]); w=(min(r,30)-max(l,-30))*ZX
            if f>=1: h=cl((g-i-1)*2); x.rect(X(max(l,-30)),Y(st[i+1]+9*h),w,9*h*s,'water',a)
        x.text('250,000 gallons',1130,330,110,'#9fd0ff',a*sg(t,b[4]+.9),'l','an',sh=1); x.text('every day, on average',1134,390,42,'txt',a*sg(t,b[4]+1.2),'l','sb',sh=1); x.text('Pumped up in stages',1134,560,42,'txt',a*sg(t,b[4]+4.),'l','sb',sh=1)
    a=win(t,b[5],b[6]-.1,.4)
    if a>0:
        k=eo((t-b[5]-.3)/1.); S=23.6*8*k*1.0; Xi,Yi=1240,760; d=S*.36; x.poly([(Xi+S,Yi),(Xi+S+d,Yi-d*.7),(Xi+S+d,Yi-S-d*.7),(Xi+S,Yi-S)],'#7fb7d8',a); x.poly([(Xi,Yi-S),(Xi+d,Yi-S-d*.7),(Xi+S+d,Yi-S-d*.7),(Xi+S,Yi-S)],'#f0fbff',a); x.rect(Xi,Yi-S,S,S,'#c6e8f8',a); 
        for i in range(5): p=(t*.5+i*.2)%1; x.circ(Xi+20+i*36,Yi+10+p*50,6*(1-p*.4),'#9fd0ff',a*(1-p))
        human(x,Xi-40,Yi,1.78*8,a=a); x.text('≈ 12,000 t of ice a day',1130,350,56,'#cfeeff',a*sg(t,b[5]+.9),'l','b',sh=1); x.text('melting: its peak cooling power',1132,402,34,'txt',a*sg(t,b[5]+1.3),'l','sb',sh=1); x.text('Ice cube, 77 ft a side',Xi-110,Yi-S-d*.7-24,30,'txt',a*k,'l','sb',sh=1)
    a=win(t,b[6],b[7]-.1,.4)
    if a>0:
        r=np.random.default_rng(12)
        for i in range(60):
            z=r.random()*560; l,rr=prof(z); p=(t*.35+r.random())%1; u=mix(rr,rr,1); x.circ(X(rr)+10+r.random()*24,Y(z*(1-p)),4.5,'#9fd0ff',a*.9)
        for i in range(9):
            xx=1130+i*62; g=eo((t-b[6]-2.6-i*.08)/.7); x.rect(xx-4,Yg-60*g,8,60*g,'#5c4630',a); x.circ(xx,Yg-76*g,30*g,'good',a)
        x.text('≈ 15 million gallons',1130,330,92,'#9fd0ff',a*sg(t,b[6]+2.),'l','an',sh=1); x.text('From the air, every year',1134,388,42,'txt',a*sg(t,b[6]+2.3),'l','sb',sh=1)
    a=sg(t,b[7],.4)
    if a>0:
        for i,z in enumerate((158,281,414,516)): l,r=prof(z); kk=sg(t,b[7]+.6+i*.15,.4); x.rect(X(-12),Y(z+8),24*ZX,16*s,'good',a*kk)
        x.lab(X(12),Y(281),1130,Y(281)+14,'Refuge areas',sg(t,b[7]+1.),size=48,col='good'); x.text('Pressurized and cooled (positions schematic)',1132,Y(281)+56,30,'txt',sg(t,b[7]+1.4),'l','sb',sh=1)
        kk=sg(t,b[7]+3.5,.5); z=330-(t-b[7])*12; l,_=prof(z); x.line(X(l)-30,Y(420),X(l)-30,Y(z),'txt',2,kk); x.rect(X(l)-62,Y(z),60,16,'steel',kk); human(x,X(l)-34,Y(z),34,a=kk); x.text('Window washing: 3–4 months',120,470,44,'txt',kk,'l','b',sh=1)
    note(x,'Schematic section: width exaggerated')
    gauge(x,(0,828),txt='Whole')

# 15 --------------------------------------------------------------
def firework(x,X,Y,u,col,seed):
    if u<0 or u>1.6: return
    r=np.random.default_rng(seed)
    for i in range(42): an=i*2*math.pi/42+r.random()*.1; d=215*eo(u/1.2)*(.7+.3*r.random()); px,py=X+d*math.cos(an),Y+d*math.sin(an)+55*u*u; L=26*(1-u*.45); x.line(px,py,px-L*math.cos(an),py-L*math.sin(an),col,5,cl(1.5-u)); x.circ(px,py,4,'txt',cl(1.2-u))
def takvim(x,t,q,D):
    b=[c[0] for c in q]; night=sg(t,b[5]-.2,.6); cam=Keys([(0,120,-34,9,900,1050,560),(b[2],60,-26,9,700,1050,600),(b[3],260,-16,4,1250,1080,560),(b[5],414,-6,2,1900,1100,520),(D,414,6,2,1900,1100,520)])(t)
    h=1; 
    for s,d,v in((b[2]+1.,b[3]-b[2]-1.2,120),(b[3]-.2,2.8,512),(b[4]-.6,1.8,745),(b[4]+1.0,1.0,828)): h=mix(h,v,ss((t-s)/d))
    world(x,cam,'dusk',front=0,piles=0); 
    if night>0: x.c.push_group(); world(x,cam,'night',front=0,piles=0); x.c.pop_group_to_source(); x.c.paint_with_alpha(night)
    pit=ss((t-b[1]-.3)/1.3); q0=lambda a,z0,bb,z1:cam.pj(np.array([[a,0,z0],[bb,0,z0],[bb,0,z1],[a,0,z1]])); 
    x.poly(q0(-60,0,21,-10*pit),'#4a5f68' if night<.5 else '#1a2f3e'); fk=ss((t-b[2]+.3)/1.3)
    if fk>0: found(x,cam,fk)
    if h>2: tower(x,cam,top=h,cut=0 if True else None,style='conc',glassto=None if h>800 else max(1,h-190) if h>300 else .5) if h<800 else tower(x,cam,cut=0,style='glass')
    if 20<h<800:
        for j in range(3): crane(x,cam,h,1+j*2.1+t*.3,(8*math.cos(j*2.1),8*math.sin(j*2.1)))
    if t>b[3]-.4 and t<b[4]:
        k=win(t,b[3],b[4]-.1,.4); p=cam.p1(-250,0,0); p2=cam.p1(-250,0,508); s=cam.sc((0,0,200)); 
        for i in range(8): z=120+i*42; w0=24; x.poly([cam.p1(-250-17,0,z),cam.p1(-250+17,0,z),cam.p1(-250+w0,0,z+41),cam.p1(-250-w0,0,z+41)],'#5f8f7f',.8*k)
        x.poly([cam.p1(-280,0,0),cam.p1(-220,0,0),cam.p1(-233,0,120),cam.p1(-267,0,120)],'#5f8f7f',.8*k); x.line(*cam.p1(-250,0,456),*p2,'#5f8f7f',6,k); x.text('Taipei 101',p2[0],p2[1]-46,34,'txt',k,'c','sb',sh=1); x.text('1,667 ft',p2[0],p2[1]-14,30,'mut',k,'c','sb',sh=1)
    ev=[('January 2004','Digging',b[1]),('February 2005','Foundation done',b[2]),('July 2007','Passes Taipei 101',b[3]),('January 2009','2,717 feet',b[4]),('January 4, 2010','Opening',b[5])]
    X=120; aa=1-sg(t,b[6]-.2,.4)
    if aa>0:
        g=cl(sum(sg(t,e[2],.5) for e in ev)-1,0,4); x.line(X,210,X,210+4*128,'mut',4,.5*aa); x.line(X,210,X,210+g*128,'cut',6,aa)
        for i,(d,s,st) in enumerate(ev): k=sg(t,st,.4); y=210+i*128; x.circ(X,y,13,'cut' if k>.5 else '#42545e',aa); x.text(d,X+40,y+6,42,'txt',aa*k,'l','b',sh=1); x.text(s,X+40,y+44,32,'#dfe6e8',aa*k,'l','sb',sh=1)
    if t>b[5]:
        for i in range(12): X0=1100+[-330,300,-120,180,-420,420,60,-250,340,-60,-360,230][i]; firework(x,X0,[260,210,170,330,380,340,150,300,240,220,190,300][i],t-b[5]-.35-i*.42,['steel','#ff8f73','glass','good'][i%4],i)
    k=sg(t,b[6],.4)
    if k>0:
        k2=sg(t,b[6]+2.2,.6); a=1-sg(t,b[7]-.1,.3); x.text('BURJ DUBAI',120,400,120,'txt',a*k*(1-.6*k2),'l','an',sh=.8); w=x.tw('BURJ DUBAI',120,'an'); x.line(110,360,110+(w+20)*k2,360,'cut',9,a*k); x.text('BURJ KHALIFA',120,560,136,'cut',a*k2,'l','an',sh=.8)
    k=sg(t,b[7],.4); x.text('≈ $1.5 billion',120,480,112,'steel',k,'l','an',sh=.8)
    gauge(x,-10*pit if h<3 else h)

# 16 --------------------------------------------------------------
def kapanis(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]; cam=Keys([(0,400,-24,3,1700,960,520),(b[1],20,-14,7,420,1220,520),(b[1]+2.4,30,-8,7,420,1260,540),(b[2]+.4,480,-2,3,950,1240,560),(b[3]-.1,414,4,2,1850,1180,520),(b[3]+1.4,414,8,2,1850,420,520),(D,414,22,2,1850,420,520)])(t)
    world(x,cam,'dusk',front=0); tower(x,cam,cut=0)
    a=win(t,b[1],b[3]-.1,.4); L=q[1][1]-b[1]
    if a>0:
        for i,(s,st) in enumerate((('Piles that grip the ground',b[1]+.1),('Three wings that lean on each other',b[1]+L*.5),('Steps that confuse the wind',b[2]),('Concrete poured at night',b[2]+(q[2][1]-b[2])*.55))):
            k=a*sg(t,st,.4); y=250+i*96; x.rect(110,y-44,9,58,'cut',k); x.text(s,142,y,50,'txt',k,'l','b',sh=1)
    streaks(x,t,.8*win(t,b[2],b[3],.5))
    k=sg(t,b[3]+.2,.6)
    if k>0:
        x.rect(0,0,W,H,'ink',.38*k); tower(x,cam,cut=0) if k>.98 else 0
        x.text('WHAT SHOULD WE CUT NEXT?',740,250,112,'txt',k,'l','an',sh=.8); x.text('Tell me in the comments',744,316,50,'cut',sg(t,b[3]+1.6),'l','b',sh=1)
        kk=sg(t,e+.4,.6)
        if kk>0: x.rect(740,400,620,349,'#0b1722',.7*kk,stroke='txt',lw=3,r=12,sa=.5*kk); x.circ(1550,574,120,'#0b1722',.7*kk,stroke='txt',w=3); x.text('Next video',1050,590,34,'mut',.8*kk,'c','sb'); x.text('Subscribe',1550,586,34,'mut',.8*kk,'c','sb')
