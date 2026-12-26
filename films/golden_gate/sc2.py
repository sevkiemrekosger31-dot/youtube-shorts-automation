from sc1 import *
def clock(x,X,Y,h,a=1.,s=1.): x.circ(X,Y,54*s,None,a,stroke='txt',w=6); an=h*2*math.pi; x.line(X,Y,X+40*s*math.sin(an),Y-40*s*math.cos(an),'cut',6,a); x.line(X,Y,X+26*s*math.sin(an/12),Y-26*s*math.cos(an/12),'txt',7,a)
HEX61=sorted([(q_+r_/2,r_*.866) for r_ in range(-4,5) for q_ in range(-4,5) if abs(q_+r_)<=4],key=lambda p:round(math.hypot(*p),3)*100+math.atan2(p[1],p[0]))
def marks(x,y0=620,y1=1020,n=90,seed=3):
    r=np.random.default_rng(seed)
    for _ in range(n): u,v=r.random()*W,y0+r.random()*(y1-y0); x.line(u,v,u+20+60*r.random(),v,'ink',1.5,.2)
# 7 ---------------------------------------------------------------
def anchor(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.35)
    if a>0:
        cam=KX([(0,0,120,-10,3,2050,960,600),(fr(q,0,.45),0,120,-6,3,1950,960,600),(fr(q,0,.86),-1085,50,20,7,440,1000,560),(b[1]+.4,-1085,50,22,7,410,1000,560)])(t); ocean(x,cam,t=t); bridge(x,cam,t=t)
        k=win(t,b[0]+.2,fr(q,0,.52),.35)
        if k>0:
            for s in(-1,1): p=cam.p1(s*TX,0,235); x.arrow(p[0],p[1]+4,p[0],p[1]-70+6*math.sin(t*4),'good',14,k); x.text('holds it up',p[0],p[1]-92,46,'good',k,'c','b',sh=1)
        k=sg(t,fr(q,0,.70)); p=cam.p1(-1142,-20,bed(-1142)+10); x.lab(p[0],p[1],110,300,'Anchorage: holds it back',k,size=52,col='cut')
    a=sg(t,b[1]-.1,.4)
    if a>0:
        def f():
            dusk2(x,720); X0,X1,Yt,Yb=210,810,392,800; sx,sy=742,490; ux,uy=math.cos(math.radians(16.5)),-math.sin(math.radians(16.5)); g=lambda u:470-.05*(u-960) if u>830 else 440
            pts=[(0,450),(200,442),(830,470),(1100,520),(1500,600),(1930,690)]; rk=pts+[(1930,H),(0,H)]; x.poly(rk,ROCK1); x.poly([(u,v+90) for u,v in pts]+[(1930,H),(0,H)],ROCK2); marks(x); x.poly(pts,None,stroke='#f3d9a8',w=4,close=False)
            dn=eo((t-b[1])/1.1); blk=[(X0,Yt+30),(X0+120,Yt),(X1-60,Yt),(X1,Yt+60),(X1,Yb-60),(X1-70,Yb),(X0,Yb)]; blk=[(u,v-(1-dn)*120) for u,v in blk]; x.poly(blk,'cut',dn); x.hatch(blk,gap=14,a=.5*dn); x.poly(blk,None,stroke='txt',w=3,sa=.6*dn)
            # chamber, strands, bars
            fan=ss((t-fr(q,2,.12))/1.4); bars=ss((t-fr(q,2,.50))/1.4); L1,L2=250,250; nx,ny=-uy,ux; P=lambda d,o:(sx-ux*d+nx*o,sy-uy*d+ny*o); pull=(8*math.sin(t*9)*win(t,b[3],D,.4))
            ch=[P(-46,-26),P(-46,26),P(L1,112),P(L1,-112)]; x.poly(ch,'inner',dn); x.poly(ch,None,stroke='txt',w=2,sa=.5*dn)
            if bars>0:
                for i in range(9): o=-96+i*24; x.line(*P(L1-14,o),*P(L1-14+L2*bars,o*1.02),'steel',9); x.circ(*P(L1-14,o),9,'steel',1,stroke='ink',w=2)
                if bars>.95: A,B=P(L1+L2-14,-116),P(L1+L2-14,116); x.line(*A,*B,'steel',20)
            for i in range(17): o=-96+i*12; e=P(L1-20,o); x.line(sx,sy,mix(sx,e[0],fan),mix(sy,e[1],fan),'iol',3.4,1 if fan>0 else 0)
            x.line(*P(-1320,0),sx,sy,'iod',30); x.line(*P(-1320,0),sx,sy,'iol',22); x.circ(sx,sy,25,'#5f7680',1,stroke='txt',w=4)
            k=win(t,b[1]+.6,b[2]-.1,.4); x.text(f'{60000*eo((t-fr(q,1,.55))/1.4):,.0f} TONS',970,760,150,'txt',k*sg(t,fr(q,1,.52)),'l','an',sh=1); x.text('Concrete anchorage, set into rock',976,822,42,'txt',k*sg(t,fr(q,1,.2)),'l','sb',sh=1)
            k=win(t,b[2]+.1,b[3]-.1,.4)
            if k>0:
                n=int(61*fan+.01); x.rect(1130,250,530,560,'#0b1722',.86*k,r=12); x.text(f'{n}',1170,385,120,'iol',k,'l','an'); x.text('strands',1300,383,48,'txt',k,'l','b'); x.text('61',1170,770,90,'steel',k*sg(t,fr(q,2,.52)),'l','an'); x.text('pairs of steel bars',1270,768,42,'txt',k*sg(t,fr(q,2,.52)),'l','b')
                for i,(u,v) in enumerate(HEX61):
                    if i<n: X,Y=1395+u*33,560+v*33; x.circ(X,Y,13,'iol',k); (x.rect(X-14,Y-16,5,32,'steel',k),x.rect(X+9,Y-16,5,32,'steel',k)) if bars>i/61 else 0
                x.lab(*P(110,-20),430,236,'Cable strands',sg(t,fr(q,2,.15)),size=44,col='iol',a=k); x.lab(*P(L1+130,40),250,846,'Steel bars in concrete',sg(t,fr(q,2,.55)),size=42,col='steel',a=k)
            k=sg(t,b[3],.4)
            if k>0:
                two=ss((t-fr(q,3,.62))/1.2); L=mix(330,720,two)+pull; o=-52; A=P(-150,o); B=P(-150-L,o); x.arrow(*A,*B,'steel',mix(22,30,two),k); x.text(f'{62*(1+two):.0f} million lb',1010,770,130,'steel',k,'l','an',sh=1); x.text('per cable' if two<.5 else 'twice the pull, and it stays put',1016,828,42,'txt',k,'l','sb',sh=1)
                for i in range(5): X=270+i*115; x.arrow(X+64,Yb+34,X-10,Yb+34,'good',11,k*sg(t,fr(q,3,.72)))
                x.text('Weight and rock hold it',X0+10,Yt-34,42,'good',sg(t,fr(q,3,.78)),'l','b',sh=1)
            note(x,'Schematic section')
        grp(x,a,f)

# 8 ---------------------------------------------------------------
CELL=[(15,9),(14,8),(12,7),(10,6),(9,5),(7,3)]
def honey(x,X,Y,S,n,m,a=1.,k=1.,inner=True):
    """leg from above: n x m cells of 3.5 ft, corners stepped back"""
    s=1.067*S; cn=2 if n>9 else 1 if n>7 else 0; x0,y0=X-n*s/2,Y-m*s/2; T=n*m; i=0
    for r_ in range(m):
        for q_ in range(n):
            i+=1
            if min(q_,n-1-q_)<cn and min(r_,m-1-r_)<cn: continue
            kk=cl(k*T*1.05-i+1)*a
            if kk>0: x.rect(x0+q_*s,y0+r_*s,s+.5,s+.5,'inner',kk); x.rect(x0+q_*s,y0+r_*s,s,s,None,stroke='steel',lw=max(2,.08*S),sa=kk)
def derrick(x,cam,X,Y,z,ang,el,load=None,a=1.):
    s=cam.sc((X,Y,z)); B=cam.p1(X,Y,z); M=cam.p1(X,Y,z+13); L=27; T=(X+L*math.cos(ang)*math.cos(el),Y+L*math.sin(ang)*math.cos(el),z+L*math.sin(el)); J=cam.p1(*T); w=max(2,.55*s); x.line(*B,*M,'steel',w*1.3,a); x.line(*B,*J,'steel',w*1.2,a); x.line(*M,*J,'txt',max(1.2,.16*s),a)
    for d in(-1,1): x.line(*M,*cam.p1(X-7*math.cos(ang)+d*5*math.sin(ang),Y-7*math.sin(ang)-d*5*math.cos(ang),z),'steel',w,a)
    if load is not None:
        x.line(*J,*cam.p1(T[0],T[1],load+9),'txt',max(1.2,.16*s),a); bx(x,cam,T[0]-3,T[0]+3,T[1]-1.8,T[1]+1.8,load,load+9,REDC,a)
def towers(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.35)
    if a>0:
        op=ss((t-fr(q,0,.52))/1.1); cam=KX([(0,-640,120,52,5,560,860,560),(fr(q,0,.45),-640,118,44,4,540,860,560),(b[1]-.2,-640,112,-10,4,500,860,525),(b[1]+.4,-640,110,-12,4,490,860,525)])(t)
        ocean(x,cam,front=1 if op<=0 else 0,t=t); bridge(x,cam,t=t,cut=op>.5); seafront(x,cam,1-op) if 0<op<1 else 0
        k=eo((t-b[0]-.1)/1.5)*(1-sg(t,fr(q,0,.86),.3)); u0=-640+34; A,B=cam.p1(u0,-20,0),cam.p1(u0,-20,227.5*k); x.line(*A,*B,'txt',3,cl(k*3)); [x.line(p[0]-12,p[1],p[0]+12,p[1],'txt',3,cl(k*3)) for p in(A,B)]; x.text(f'{746*k:,.0f} ft',B[0]+34,mix(A[1],B[1],.62),110,'txt',cl(k*3),'l','an',sh=1); x.text('Hollow',1000,600,76,'steel',sg(t,fr(q,0,.80)),'l','b',sh=1)
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            flat(x); S=54; X,Y=600,490; k=ss((t-b[1]-.1)/2.2); honey(x,X,Y,S,15,9,1,k); w,h=15*1.067*S,9*1.067*S; k=sg(t,fr(q,1,.70)); s=1.067*S; cx=X-w/2+10*s; cy=Y-h/2+3*s; x.rect(cx,cy,s,s,'cut',k); x.lab(cx+s/2,cy+s/2,1130,300,'One cell',k,size=52,col='cut',sub='about 3.5 ft square'); human(x,1400,790,1.78*S*2.2,a=k); x.rect(1150-1.067*S*2.2/2*0,790-1.067*S*2.2,1.067*S*2.2,1.067*S*2.2,'inner',k); x.rect(1150,790-1.067*S*2.2,1.067*S*2.2,1.067*S*2.2,None,stroke='steel',lw=7,sa=k); x.text('Zoomed in, same scale',1150,838,30,'mut',k,'l','m'); x.text('One tower leg, seen from above',X-w/2,Y+h/2+56,34,'mut',1,'l','sb'); note(x,'Cell layout simplified')
        grp(x,a,f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            flat(x); s=2.95; X,Y0=330,846; up=ss((t-fr(q,2,.34))/(fr(q,2,.62)-fr(q,2,.34))); y=lambda z:Y0-(z-13.4)*s; zc=mix(20,222,up); I=next(i for i,g in enumerate(STG) if zc<=g[1])
            for i,(z0,z1,ax,by) in enumerate(STG):
                n=CELL[i][0]; x.rect(X-ax*s*1.35,y(z1),2*ax*s*1.35,(z1-z0)*s,'inner')
                for j in range(n+1): u=X-ax*s*1.35+2*ax*s*1.35*j/n; x.line(u,y(z0),u,y(z1),'steel',4 if j in(0,n) else 1.5,1 if j in(0,n) else .75)
                x.line(X-ax*s*1.35,y(z1),X+ax*s*1.35,y(z1),'steel',4)
            x.rect(X-60,y(13.4),120,14,'cut'); w=STG[I][2]*s*1.35; x.line(X-w-46,y(zc),X+w+46,y(zc),'cut',6); x.line(X+w+46,y(zc),640,y(zc),'cut',2.5,.6,dash=[10,8]); x.line(640,y(zc),640,470,'cut',2.5,.6,dash=[10,8]); x.arrow(640,470,1050-CELL[I][0]*1.067*47/2-22,470,'cut',4,.8); x.text('Cut leg, side view',X,150,34,'mut',1,'c','sb')
            S=47; n,m=CELL[I]; honey(x,1050,470,S,n,m); k=1-sg(t,fr(q,2,.34),.3); x.text('At the bottom',1050,186,46,'mut',k,'c','sb'); x.text('15 × 9 cells',1050,822,100,'steel',k*sg(t,fr(q,2,.05)),'c','an',sh=1)
            k=sg(t,fr(q,2,.58)); x.text('At the top',1050,300,46,'mut',k,'c','sb'); x.text('21 cells',1050,690,130,'steel',k,'c','an',sh=1); x.text('Less load up high, less steel',1050,770,46,'txt',sg(t,fr(q,2,.80)),'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            T0=b[3]; P_=(b[4]-T0+.2)/5; u=max(0,(t-T0)/P_); n=min(4,int(u)); v=u-n; put=ss(v/.5); lift=ss((v-.58)/.36); base=64+n*10.67*2; top=base+(10.67*2 if put>=1 else 0); zp=base-4+10.67*2*lift
            zc=mix(70,152,cl((t-T0)/(b[4]-T0))); cam=Cam((-640,0,zc),50-(t-T0)*1.1,5,285,1700,1040,500); ocean(x,cam,t=t); h=(base-13.4)/(227.5-13.4); pier(x,cam,-1); tower3(x,cam,-1,base+10.67*2*(1 if put>=1 else 0),0); 
            bx(x,cam,-645,-635,-9.2,9.2,zp-3,zp,(hx('#d9a13f'),hx('#8a5a1c'),hx('#ffe08a')),1)
            an=mix(.2,-1.45,ss(v/.4)) if v<.55 else mix(-1.45,.2,ss((v-.55)/.45)); z1=mix(base-46,base+1,put)
            derrick(x,cam,-640,4.5,zp,mix(.5,1.45,ss(v/.4)),.75,None); 
            for sy in(1,): 
                if 0<put<1: bx(x,cam,-644,-636,sy*YL-2.6,sy*YL+2.6,z1,z1+20,REDC); p=cam.p1(-640,sy*YL,z1+20); r=cam.p1(-640,sy*YL,zp+24); x.line(*p,*r,'txt',2.5)
            tower3(x,cam,-1,base+10.67*2*(1 if put>=1 else 0),1)
            if 0<put<1: bx(x,cam,-644,-636,-YL-2.6,-YL+2.6,z1,z1+20,REDC); p=cam.p1(-640,-YL,z1+20); r=cam.p1(-640,-YL,zp+24); x.line(*p,*r,'txt',2.5)
            derrick(x,cam,-640,-4.5,zp,mix(-.5,-1.45,ss(v/.4)),.75,None)
            k=sg(t,b[3]+.2); x.text('1  Build a section',120,280,54,'txt',k*(1 if v<.55 else .45),'l','b',sh=1); k=sg(t,fr(q,3,.42)); x.text('2  Crane climbs ≈ 35 ft',120,360,54,'good',k*(1 if v>=.55 else .45),'l','b',sh=1); x.text('3  Repeat',120,440,54,'txt',sg(t,fr(q,3,.85)),'l','b',sh=1)
            if 0<lift<1: p=cam.p1(-640,-9,zp); x.arrow(p[0]+130,p[1]+50,p[0]+130,p[1]-60,'good',14)
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            flat(x); P_=1.55; u=(t-b[4]+.1)/P_; n=int(u); v=u-n; X=560; hot=lambda k:mixc(hx('#8f5a3a'),hx('#ffd27a'),k)
            x.rect(X-70,150,70,700,'#c9973c'); x.rect(X,150,70,700,'steel'); x.hatch([(X-70,150),(X,150),(X,850),(X-70,850)],'ink',gap=13,a=.22); x.hatch([(X,150),(X+70,150),(X+70,850),(X,850)],'ink',gap=13,a=.22); x.line(X,150,X,850,'ink',4)
            for i in range(3):
                Y=265+i*225; act=i==n%3 and True; old=i<n%3 or n>=3; x.rect(X-71,Y-27,142,54,'inner')
                k_in=1 if not act and old else ss(v/.35) if act else 0; hd=1 if not act and old else ss((v-.42)/.4) if act else 0; g=(1-.75*ss((v-.8)/.2)) if act else .12
                if k_in>0:
                    ox=(1-k_in)*-420; col=hot(g); x.rect(X-104+ox,Y-25,178+26*(1-hd),50,col); c.save(); c.translate(X-72+ox,Y); c.new_sub_path(); c.arc(0,0,48,math.pi/2,1.5*math.pi); c.close_path(); x.col(col); c.fill(); c.restore()
                    if hd>0: c.save(); c.translate(X+72,Y); c.scale(hd,1); c.new_sub_path(); c.arc(0,0,48,-math.pi/2,math.pi/2); c.close_path(); x.col(col); c.fill(); c.restore()
                if act and v>.38: 
                    j=6*math.sin(t*60)*(v<.82); r2=ss((v-.86)/.14); x.rect(X+72+44*hd+j+260*r2,Y-34,150,68,'#8fa3ab',1,r=8); x.rect(X+222+44*hd+j+260*r2,Y-20,120,40,'#5f7680',1,r=6); x.rect(X-250-200*r2,Y-44,132,88,'#5f7680',1,r=8)
                    if v<.82: r_=np.random.default_rng(int(t*24)); [x.line(X+116,Y,X+116+(30+60*r_.random())*math.cos(an:=r_.random()*6.28),Y+(30+60*r_.random())*math.sin(an),'#fff2b0',3,.9) for _ in range(8)]
            k=sg(t,fr(q,4,.18)); x.text(f'{600000*eo((t-fr(q,4,.18))/1.8):,.0f}',1080,400,170,'txt',k,'l','an',sh=1); x.text('rivets in each tower',1086,460,48,'txt',k,'l','sb'); x.text('Red-hot, then hammered flat',1086,600,46,'steel',sg(t,fr(q,4,.55)),'l','b'); note(x,'Section through two steel plates')
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)
    if a>0:
        def f():
            flat(x); S=250; w=1.067*S; X0,Y0,Yb=330,120,870; 
            for i in(-1,0):
                u=X0+i*(w+14); x.rect(u,Y0,w,Yb-Y0,'inner'); 
            for i in range(3): u=X0-w-14+i*(w+14)-14; x.rect(u,Y0,14,Yb-Y0,'steel'); [x.circ(u+7,Y0+30+j*46,6,'#8a5a1c') for j in range(16)]
            hh=1.78*S*.98; X=X0+w/2; human(x,X,Yb,hh); u=hh/7.6; k=sg(t,fr(q,5,.52),.5); x.rect(X-u*.52,Yb-u*6.75,u*1.04,u*.62,'#3a4a52',k,r=u*.2); [x.circ(X+d*u*.55,Yb-u*6.42,u*.24,'#8fa3ab',k) for d in(-1,1)]
            Y=Yb-330; g=.6+.4*math.sin(t*20); x.circ(X0+w-2,Y,15,'#ffb347'); x.circ(X0+w-2,Y,30+8*g,'#ffb347',.25); r=np.random.default_rng(4); fm=sg(t,fr(q,5,.16),1.)
            c.save(); c.rectangle(X0,Y0,w,Yb-Y0); c.clip()
            for i in range(46): ph=(t*.32+r.random())%1; rr=16+50*ph; x.circ(X0+w-20-ph*170*r.random()+16*math.sin(t+i),Y-ph*430*(.5+.5*r.random()),rr,'#c8d0a0',.17*fm*math.sin(math.pi*ph))
            c.restore(); x.lab(X0+w-2,Y,820,290,'Hot rivet + lead paint',sg(t,fr(q,5,.06)),size=50,col='#ffb347',sub='= toxic fumes in a steel box'); x.lab(X+u*.4,Yb-u*6.4,820,440,'Respirator',sg(t,fr(q,5,.56)),size=50,col='good')
            k=sg(t,fr(q,5,.72)); x.text('Blood test every 2 weeks',820,600,50,'txt',k,'l','b',sh=1)
            for i in range(14):
                XX=835+i*58; kk=k*sg(t,fr(q,5,.74)+i*.05,.25); on=i in(0,13); x.rect(XX-24,640,48,60,'cutd' if on else '#22394a',kk,r=6); x.text(str(i+1),XX,684,28,'txt',kk*(1 if on else .55),'c','sb')
                if on: x.poly([(XX,716),(XX-15,748),(XX+15,748)],'cut',kk); x.circ(XX,752,16,'cut',kk)
            note(x,'Inside one cell of the tower, same scale as the worker')
        grp(x,a,f)
    gauge2(x,227.5 if t<b[1] else (13.4,48) if t<b[2] else mix(20,222,ss((t-fr(q,2,.34))/(fr(q,2,.62)-fr(q,2,.34)))) if t<b[3] else mix(64,170,cl((t-b[3])/(b[4]-b[3]))) if t<b[4] else (13.4,227.5),txt=None if t<b[1] or b[2]<t<b[4] else 'Leg')

# 9 ---------------------------------------------------------------
def wheel(x,X,Y,R,rot,a=1.):
    x.circ(X,Y,R,None,a,stroke='steel',w=R*.16); x.circ(X,Y,R*.16,'steel',a)
    for i in range(6): an=rot+i*math.pi/3; x.line(X,Y,X+R*.92*math.cos(an),Y+R*.92*math.sin(an),'steel',R*.07,a)
_SW=sorted([(q_+r_/2,r_*.866) for r_ in range(-13,14) for q_ in range(-13,14)],key=lambda p:math.hypot(*p))[:452]
_CW=sorted([(q_+r_/2,r_*.866) for r_ in range(-19,20) for q_ in range(-19,20)],key=lambda p:math.hypot(*p))[:900]
def cables(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[2]+.35); cat=lambda u:cz(u)-2.2
    def walk(cam,k,al=1.):
        e=mix(-AX-60,AX+60,k)
        for y in(YL,-YL):
            for u0,u1 in((-AX-60,-TX),(-TX,TX),(TX,AX+60)):
                if e>u0:
                    v=np.linspace(u0,min(u1,e),40); pline(x,cam,[[u,y-1.6,cat(u)] for u in v],'#c9d3d6',max(2,1.5*cam.sc((0,y,150))),al); pline(x,cam,[[u,y+1.6,cat(u)] for u in v],'#e9dcc6',2,al)
    if a>0 or t<b[4]+.35:
        cam=KX([(0,0,130,-20,4,2050,960,570),(b[1]-.2,0,130,-8,4,1900,960,570),(b[2]+.3,0,130,0,4,1850,960,570),(fr(q,2,.45),0,130,3,4,1850,960,570)])(min(t,fr(q,2,.45)))
        if t<fr(q,2,.45)+.4:
            ocean(x,cam,t=t); bridge(x,cam,t=t,cab=0,deck=0,traffic=0); k=ss((t-b[1]-.1)/(q[1][1]-b[1])); 
            if k>0: walk(cam,k)
            aa=1-sg(t,b[1]-.2,.4); kk=sg(t,fr(q,0,.12)); x.text(f'{12000*eo((t-fr(q,0,.12))/1.4):,.0f} tons each',960,310,130,'txt',aa*kk,'c','an',sh=1); x.text('Too heavy to lift',960,376,50,'cut',aa*sg(t,fr(q,0,.46)),'c','b',sh=1)
            g=ss((t-fr(q,0,.72))/2.2)
            if g>0 and t<b[2]:
                for y in(YL,-YL):
                    e=mix(-AX-60,AX+60,g)
                    for u0,u1 in((-AX-60,-TX),(-TX,TX),(TX,AX+60)):
                        if e>u0: pline(x,cam,[[u,y,cz(u)] for u in np.linspace(u0,min(u1,e),40)],'steel',2.5)
            x.text('Walkways first',960,300,66,'steel',win(t,b[1]+.1,b[2]+.2,.35),'c','b',sh=1)
            if t>b[2]-.2:
                for i in range(4):
                    ph=(t*.13+i*.25)%1; u=mix(-AX,AX,ph if i%2 else 1-ph); p=cam.p1(u,-YL,cz(u)+3); wheel(x,p[0],p[1]-6,13,t*6,sg(t,b[2]-.1))
                pline(x,cam,[[u,-YL,cz(u)] for u in np.linspace(-AX,-TX,20)]+[[u,-YL,cz(u)] for u in np.linspace(-TX,TX,60)]+[[u,-YL,cz(u)] for u in np.linspace(TX,AX,20)],'steel',3)
                x.text('Spinning wheels',960,300,66,'steel',sg(t,b[2]+.1),'c','b',sh=1)
    a=sg(t,fr(q,2,.45)-.05,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            dusk2(x,H); sl=-.16; Yl=lambda X_,o=0:560+o+(X_-960)*sl; x.poly([(-20,Yl(-20,150)),(W+20,Yl(W+20,150)),(W+20,Yl(W+20,178)),(-20,Yl(-20,178))],'#a9825a')
            for i in range(28): X=(i*76+0)%2130-60; x.line(X,Yl(X,150),X,Yl(X,178),'ink',2,.4)
            for X in range(20,W,240): x.line(X,Yl(X,150),X,Yl(X,-30),'#e9dcc6',4,.8)
            x.line(-20,Yl(-20,-30),W+20,Yl(W+20,-30),'#e9dcc6',5); x.line(-20,Yl(-20,-250),W+20,Yl(W+20,-250),'#c9d3d6',6)
            passes=(t-fr(q,2,.45))/1.9; n=int(passes); v=passes-n; d=1 if n%2==0 else -1; X=mix(-260,W+260,v if d>0 else 1-v); th=5+min(26,(t-fr(q,2,.45))*3.4); 
            x.line(-20,Yl(-20,74),W+20,Yl(W+20,74),'iod',th+4); 
            for i in range(int(th/3)): o=74-th/2+i*3+1.5; x.line(-20,Yl(-20,o),W+20,Yl(W+20,o),'#e8eef0' if i%2 else '#a9bcc4',2)
            R_=92; Yw=Yl(X,-140); x.line(X,Yl(X,-250),X,Yw,'#8fa3ab',14); x.rect(X-34,Yl(X,-250)-16,68,24,'#5f7680',r=6); e0=-20 if d>0 else W+20
            for o in(-R_*.93,R_*.93): x.line(e0,Yl(e0,-140)+o,X,Yw+o,'#e8eef0',4); x.line(e0,Yl(e0,-140)+o+7,X,Yw+o+(7 if o<0 else -7),'#e8eef0',4)
            c.new_sub_path(); c.arc(X,Yw,R_*.93,-math.pi/2 if d>0 else math.pi/2,math.pi/2 if d>0 else 1.5*math.pi); x.col('#e8eef0'); c.set_line_width(4); c.stroke(); wheel(x,X,Yw,R_*.86,d*t*7)
            for i,hx0 in enumerate((420,1040,1560)): human(x,hx0,Yl(hx0,150),215)
            k=sg(t,fr(q,2,.62))*(1-sg(t,b[3]-.2,.3)); x.text('Loops of wire, shore to shore',960,236,54,'txt',k,'c','b',sh=1); g=eo((t-b[3]-.1)/2.2); k=sg(t,b[3]-.05,.4)
            x.text(f'{6*g:.0f} months, {9*g:.0f} days',960,250,130,'steel',k,'c','an',sh=1); x.text('Wire thickness exaggerated',72,1050,22,'ink',.8,'l','sb')
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[6]+.35)
    if a>0:
        def f():
            flat(x); m=ss((t-fr(q,4,.46))/1.2); cx,cy=560,522; sq=ss((t-fr(q,5,.08))/2.2); n=int(452*eo((t-b[4]+.1)/1.7)); S0=14.2
            if m<.98:
                S=mix(S0,4.2*.62,m)
                for u,v in _SW[:n if t<fr(q,4,.46) else 452]: x.circ(cx+u*S,cy+v*S,S*.47,'#dfe7ea',1-ss((m-.6)/.38))
            if m>.25:
                for i,(u,v) in enumerate(HEX61):
                    kk=sg(t,fr(q,4,.56)+i*.016,.3); 
                    if kk<=0: continue
                    rad=math.hypot(u,v); an=math.atan2(v,u); R1=rad*68; R2=math.sqrt((i+.35)/61)*283; rr=mix(R1,min(R1*.93,R2+8) if rad>3.4 else R1*.9,sq); X,Y=cx+rr*math.cos(an),cy+rr*math.sin(an); al=kk*(1-ss((sq-.72)/.28))
                    x.circ(X,Y,33,'#a9bcc4',al,stroke='ink',w=2)
                    for j in range(19): w_=_SW[j]; x.circ(X+w_[0]*12.4,Y+w_[1]*12.4,5.2,'#e8eef0',al)
            if sq>.7:
                k=ss((sq-.7)/.3); x.circ(cx,cy,266,'#8fa3ab',k); [x.circ(cx+u*15.8,cy+v*15.8,7.2,'#e8eef0',k) for u,v in _CW if math.hypot(u,v)*15.8<252]; x.circ(cx,cy,266,None,k,stroke='iop',w=14)
            if t>b[5]-.1 and sq<1.01:
                k=sg(t,b[5]-.1,.4)*(1-.0*sq)
                for i in range(6): an=i*math.pi/3; ux,uy=math.cos(an),math.sin(an); r0=mix(376,300,sq); c.save(); c.translate(cx+ux*r0,cy+uy*r0*.985); c.rotate(an); x.rect(0,-46,34,92,'#5f7680',k,r=6); x.rect(34,-22,64,44,'cut',k); c.restore()
            k=1-sg(t,b[5]-.2,.3); x.text(f'{n if t<fr(q,4,.46) else 452} wires',1060,390,130,'txt',k,'l','an'); x.text('make a strand',1066,444,44,'mut',k,'l','sb'); k*=sg(t,fr(q,4,.52)); x.text('61 strands',1060,620,130,'iol',k,'l','an'); x.text('make a cable',1066,674,44,'mut',k,'l','sb')
            k=sg(t,b[5]); x.text('Squeezed round',1060,260,56,'cut',k,'l','b'); k=sg(t,fr(q,5,.42)); x.text(f'{27572*eo((t-fr(q,5,.42))/1.6):,.0f}',1060,440,150,'txt',k,'l','an'); x.text('wires in one cable',1066,494,44,'mut',k,'l','sb')
            k=sg(t,fr(q,5,.78)); x.text('3 ft across',1370,650,60,'steel',k,'l','an'); x.circ(1190,750-.46*105,.46*105,'#8fa3ab',k,stroke='iop',w=6); human(x,1290,750,1.78*105,a=k); x.text('Cable and a person, same scale',1066,810,32,'mut',k,'l','m'); note(x,'Wire layout simplified')
        grp(x,a,f)
    a=sg(t,b[6]-.1,.4)
    if a>0:
        def f():
            paint(x,sky('night',1400)); cx,cy,R=1230,500,255; g=C.RadialGradient(cx-90,cy-100,40,cx,cy,R); g.add_color_stop_rgb(0,*hx('#3f9fc0')); g.add_color_stop_rgb(1,*hx('#123a55')); c.new_sub_path(); c.arc(cx,cy,R,0,2*math.pi); c.set_source(g); c.fill(); c.save(); c.arc(cx,cy,R,0,2*math.pi); c.clip(); r=np.random.default_rng(21)
            for i in range(9):
                X=cx-R+((r.random()*2.6*R+t*26)%(2.6*R))-60; Y=cy-R*.7+r.random()*1.4*R; x.poly([(X+(40+50*r.random())*math.cos(j*.7),Y+(26+34*r.random())*math.sin(j*.7)) for j in range(9)],'#6fa06a',.85)
            c.restore(); w=3.2*cl((t-b[6]-.3)/(q[6][1]-b[6]-.4)); 
            for i in range(4):
                f0=cl(w-i); 
                if f0<=0: continue
                rx=R+28+i*24; ry=72+i*10; tl=-.32; pts=[]
                for j in range(int(64*f0)+1): an=j/64*2*math.pi; px,py=rx*math.cos(an),ry*math.sin(an); pts.append((cx+px*math.cos(tl)-py*math.sin(tl),cy+px*math.sin(tl)+py*math.cos(tl),math.sin(an)))
                for p0,p1 in zip(pts,pts[1:]):
                    if not(p0[2]<0 and math.hypot(p0[0]-cx,p0[1]-cy)<R): x.line(p0[0],p0[1],p1[0],p1[1],'steel',7)
            x.text(f'{80000*eo((t-fr(q,6,.35))/1.6):,.0f}',120,430,190,'steel',sg(t,fr(q,6,.3)),'l','an',sh=1); x.text('miles of wire in the two cables',126,490,46,'txt',sg(t,fr(q,6,.4)),'l','sb'); x.text('3 times around the Earth',126,610,58,'txt',sg(t,fr(q,6,.72)),'l','b')
        grp(x,a,f)
    if t<b[6]: gauge2(x,(80,227.5),txt='Cables')

# 10 --------------------------------------------------------------
def floppy(x,X0,X1,Yt,Yd,load,a=1.,road_=1.):
    """cable with uneven load: load(f) in 0..1 over the span; shape from the bending of a hanging line"""
    n=80; f=np.linspace(0,1,n+1); w=np.array([.35+load(v) for v in f]); w[0]=w[-1]=0; Vv=np.cumsum(w); M=np.cumsum(Vv.mean()-Vv); M=np.r_[0,M[:-1]]; M=M-f*M[-1]; ref=np.array([.35+.25]*(n+1)); s=(M/ max(1e-6,M.max())) if M.max()>0 else M
    y=Yt+s*(Yd-Yt); return f*(X1-X0)+X0,y
def deck(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.35)
    if a>0:
        k=ss((t-b[0]-.2)/2.6); cam=KX([(0,-470,135,30,2,420,960,500),(b[0]+2.6,-455,130,20,3,400,960,500),(b[1]-.2,-330,110,12,4,760,960,520),(b[1]+.4,-320,110,10,4,760,960,520)])(t); ocean(x,cam,t=t); bridge(x,cam,t=t,deck=0,traffic=0)
        us=[u for u in np.arange(-AX+15.24,AX-10,15.24) if abs(abs(u)-TX)>9]
        for y in(YL,-YL):
            A=[];B=[]
            for u in us:
                f0=cl(k*2.4-abs(u+520)/700)
                if f0>0: A.append([u,y,cz(u)]); B.append([u,y,mix(cz(u),dz(u),eo(f0))])
            segs(x,cam,A,B,'steel' if y<0 else '#c9973c',2.6 if y<0 else 1.8)
        kk=sg(t,fr(q,0,.10)); i=int(round((-425+AX)/15.24)); u=-AX+15.24*i; z=106; p,r=cam.p1(u,-YL,z),cam.p1(u+15.24,-YL,z); x.dim(p[0],p[1],r[0],r[1],'',kk); x.text('50 ft',(p[0]+r[0])/2,p[1]-26,64,'txt',kk,'c','an',sh=1)
        kk=sg(t,fr(q,0,.55),1.2)
        if kk>0: bridge_road(x,cam,kk)
        x.text('Steel ropes',330,800,54,'steel',sg(t,fr(q,0,.25)),'l','b',sh=1); x.text('The road hangs from them',330,866,54,'iol',sg(t,fr(q,0,.68)),'l','b',sh=1)
    a=sg(t,b[1]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            flat(x); X0,X1,Yt,Yw=330,1590,300,800; sea2(x,0,Yw,W,H-Yw,t); g1=ss((t-fr(q,1,.44))/2.2)*(1-sg(t,b[2]-.2,.6)); g2=ss((t-fr(q,2,.12))/(q[2][1]-fr(q,2,.12)+.2)); bob=.02*math.sin(t*2)
            LD=lambda v:(1.5*g1*math.exp(-((v-.24)/.13)**2)); pts=lambda ld:floppy(x,X0,X1,Yt,650,ld); xs,ys=pts(LD); _,y0=pts(lambda v:0)
            if g1>.02: x.poly(list(zip(xs,y0)),None,stroke='mut',w=3,close=False,sa=.6); c.set_dash([])
            for X in(X0,X1): x.rect(X-13,Yt-10,26,Yw-Yt+40,'iop'); x.rect(X-34,Yw-10,68,60,'cut')
            x.line(X0,Yt,20,560,'iol',9); x.line(X1,Yt,1900,560,'iol',9); x.poly(list(zip(xs,ys)),None,stroke='iol',w=10,close=False)
            n=80; Yr=lambda i:ys[i]+max(24,(720-y0[i])) if g1>0 else 720
            for i in range(3,n-1,3):
                v=i/n; on=(abs(v-.24)<.17 and g1>.1) if t<b[2]-.2 else (v<.5*g2 or v>1-.5*g2); yb=(720+(ys[i]-y0[i])) ; x.line(xs[i],ys[i],xs[i],yb,'#f0b49a',2.5,.85)
                if on: 
                    L=(X1-X0)/n*3; drop=0 if t<b[2]-.2 else (1-cl((abs(.5*g2)-(v if v<.5 else 1-v))*14))*40; x.rect(xs[i]-L/2,yb+drop,L-3,26,'steel'); x.line(xs[i]-L/2,yb+drop+26,xs[i]+L/2-3,yb+drop,'ink',2,.5)
            if g1>.3: 
                k=sg(g1,.3,.4); x.arrow(xs[19],470,xs[19],590+6*math.sin(t*4),'cut',18,k); x.text('sags here',xs[19],440,48,'cut',k,'c','b',sh=1); j=52; x.arrow(xs[j],ys[j]-14,xs[j],ys[j]-120+6*math.sin(t*4),'txt',16,k*sg(t,fr(q,1,.8))); x.text('lifts here',xs[j],ys[j]-146,48,'txt',k*sg(t,fr(q,1,.8)),'c','b',sh=1)
            x.text('A cable is floppy',960,200,60,'txt',win(t,fr(q,1,.24),b[2]-.1,.35),'c','b',sh=1); k=sg(t,b[2]+.1); x.text('Both sides, step by step',960,200,60,'good',k,'c','b',sh=1)
            if t>b[2]:
                for d in(1,-1): X=X0+90 if d>0 else X1-90; x.arrow(X,860-8,X+d*(120+330*g2),860-8,'good',12,k)
            note(x,'Shape exaggerated')
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            dusk2(x,1500); cx,Yt=760,610; mv=ss((t-fr(q,3,.60))/(q[3][1]-fr(q,3,.60)+.3)); s=62.; off=-(1-mv)*1.676*s; w=3.75*s
            x.rect(cx-w,Yt,2*w,H,'inner'); n=7
            for i in range(n+1): u=cx-w+2*w*i/n; x.line(u,Yt,u,H,'steel',9)
            for v in range(0,5): x.line(cx-w,Yt+40+v*110,cx+w,Yt+40+v*110,'steel',4,.8)
            x.rect(cx-w-16,Yt-22,2*w+32,26,'steel')
            nr=11; R_=15
            for i in range(nr): X=cx-150+i*30+off*.5; x.circ(X,Yt-22-R_,R_,'#c9d3d6',1,stroke='ink',w=2); an=off*.5/R_; x.line(X-R_*.8*math.cos(an),Yt-37-R_*.8*math.sin(an),X+R_*.8*math.cos(an),Yt-37+R_*.8*math.sin(an),'ink',2.5)
            yb=Yt-22-2*R_; S=[(-195,0),(195,0),(195,-34),(150,-62)]+[(150*math.cos(v),-62-96*math.sin(v)) for v in np.linspace(.08,math.pi-.08,15)]+[(-150,-62),(-195,-34)]; p=[(cx+off+u,yb+v) for u,v in S]; x.poly(p,'#8a4a38'); x.poly(p,None,stroke='txt',w=3,sa=.6)
            wr=1+.9*mv; pt=[(cx+off+171*math.cos(v),yb-62-117*math.sin(v)) for v in np.linspace(.5,math.pi-.62,17)]; L=[(20,pt[-1][1]+(pt[-1][0]-20)*.53),*pt[::-1],(1900,pt[0][1]+(1900-pt[0][0])*.36)]; x.poly(L,None,stroke='iod',w=66,close=False); x.poly(L,None,stroke='iol',w=54,close=False); [x.poly([(u,v+o) for u,v in L],None,stroke='iod',w=2,close=False,sa=.5) for o in(-14,0,14)]
            x.line(cx,Yt-250,cx,Yt+230,'txt',3,.8,dash=[14,10]); k=sg(t,fr(q,3,.36)); 
            if abs(off)>6: x.dim(cx+off,Yt+70,cx,Yt+70,'',k); 
            x.lab(cx+off-150,yb-40,120,300,'Cable saddle',sg(t,fr(q,3,.10)),size=48); x.lab(cx-150+off*.5,Yt-36,120,690,'Rollers',sg(t,fr(q,3,.24)),size=48,col='#dfe7ea'); x.text(f'{5.5*(1-mv):.1f} ft off center' if mv<.97 else 'Centered',1130,330,72,'cut' if mv<.97 else 'good',k,'l','an',sh=1); x.text('The road gets heavier,',1130,410,44,'txt',sg(t,fr(q,3,.60)),'l','b',sh=1); x.text('the saddle is eased back',1130,464,44,'good',sg(t,fr(q,3,.80)),'l','b',sh=1)
            if mv>0: x.arrow(cx+off-60,yb-190-40,cx+off+90,yb-190-40,'good',16,1-sg(mv,.9,.1))
            note(x,'Top of the south tower, cut open. Simplified')
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)
    if a>0:
        def f():
            g=ss((t-b[4]-.1)/(fr(q,4,.78)-b[4])); cam=KX([(b[4]-.2,0,86,40,10,420,960,560),(fr(q,4,.7),0,84,28,8,360,960,560),(D,0,90,16,6,520,960,560)])(t); ocean(x,cam,t=t); bridge(x,cam,t=t,deck=mix(.80,1,g) if g<.999 else 1,traffic=0)
            fl=win(t,fr(q,4,.76),fr(q,4,.76)+1.1,.3); p=cam.p1(0,-YL,75); [x.line(p[0],p[1],p[0]+(60+90*fl)*math.cos(i*.7),p[1]+(60+90*fl)*math.sin(i*.7),'#fff2b0',4,fl) for i in range(9)]
            x.text('NOVEMBER 1936',960,280,120,'txt',sg(t,b[4]+.1),'c','an',sh=1); x.text('The two halves meet',960,350,54,'steel',sg(t,fr(q,4,.6)),'c','b',sh=1)
        grp(x,a,f)
    gauge2(x,(66,80) if not b[3]<t<b[4] else 227.5,txt='Road' if not b[3]<t<b[4] else 'Saddle')
def bridge_road(x,cam,k,a=1.):
    for y,far in((YL,True),(-YL,False)):
        for s in(-1,1):
            u0,u1=(-TX,-TX+TX*k) if s<0 else (TX-TX*k,TX); truss(x,cam,y,u0,u1,a*.9,far)
            if far: road(x,cam,u0,u1,a*.9)
        u0,u1=-TX-(AX-TX)*k,-TX; truss(x,cam,y,u0,u1,a*.9,far); road(x,cam,u0,u1,a*.9) if far else 0
    tower3(x,cam,-1,227.5,1); cable(x,cam,-YL,-AX,TX)

# 11 --------------------------------------------------------------
def netline(x,X0,X1,Y,sag,a=1.,pull=None,col='#cfe0e4'):
    """net seen from the side: rope edge and mesh"""
    n=60; f=lambda i:Y+sag*(1-(2*i/n-1)**2)+(pull[1]*math.exp(-(((X0+(X1-X0)*i/n)-pull[0])/70)**2) if pull else 0); P1=[(X0+(X1-X0)*i/n,f(i)) for i in range(n+1)]; x.poly(P1,None,stroke=col,w=5,close=False,sa=a)
    for i in range(0,n,2): x.line(P1[i][0],P1[i][1],P1[min(n,i+3)][0],P1[min(n,i+3)][1]+11,col,1.6,.7*a); x.line(P1[i][0],P1[i][1]+11,P1[min(n,i+3)][0],P1[min(n,i+3)][1],col,1.6,.7*a)
    x.poly([(u,v+11) for u,v in P1],None,stroke=col,w=2,close=False,sa=.7*a); return P1
def faller(x,X,Y,h,rot,a=1.): c=x.c; c.save(); c.translate(X,Y); c.rotate(rot); human(x,0,h/2,h,a=a); c.restore()
def net(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=1-sg(t,b[2]-.4,.5)
    if a>0:
        def f():
            dusk2(x,1250); s=33; X,Y=760,360; y=YL*s; Yn=Y+7.6*s+150; k=ss((t-b[0]-.2)/2.0); dp_=dict(car=False)
            for d in(-1,1): x.line(X+d*y,Y,X+d*y,100,'iol',7)
            deckx(x,X,Y,s,1,car=False); hw=(y+3.*s)
            for d in(-1,1): x.line(X+d*y,Y+7*s,X+d*mix(y,hw,k),Yn,'#8fa3ab',5,k)
            u=(t-b[1])/1.05; n=int(u); v=u-n; act=t>b[1]-.1 and n<4; px=X+[-170,210,-60,120][n%4]; imp=0
            if act and v>.42: w=(v-.42)/.58; imp=58*math.exp(-w*3.2)*abs(math.cos(w*7))
            if k>0: netline(x,X-hw*k,X+hw*k,Yn,34,k,(px,imp) if imp>1 else None)
            for i,uu in enumerate((-330,-120,90,300)): human(x,X+uu+10*math.sin(t*1.3+i*2),Y,1.78*s*1.25)
            if act:
                fy=mix(Y+7.6*s+20,Yn+20,(v/.42)**2) if v<.42 else Yn+24+imp*.8; faller(x,px,fy-14,1.78*s*1.25,mix(.3,1.45,min(1,v/.42)),1)
            x.lab(X+hw*.6,Yn+28,1330,Yn-60,'Safety net',sg(t,fr(q,0,.35)),size=50,sub='under the whole road')
            kk=sg(t,fr(q,0,.68))*(1-sg(t,b[1]-.1,.3)); x.text('$130,000',1300,300,110,'steel',kk,'l','an',sh=1)
            kk=sg(t,b[1]); m=int(19*cl((t-b[1])/(fr(q,1,.42)-b[1]+.5))); x.text(f'{m}',1300,300,190,'good',kk,'l','an',sh=1); x.text('men caught',1306,360,46,'txt',kk,'l','sb',sh=1); x.text('Halfway to Hell Club',1690,840,54,'steel',sg(t,fr(q,1,.62)),'r','b',sh=1)
        grp(x,a,f)
    if t>b[2]-.4:
        paint(x,sky('somb')) if a<=0 else (x.c.push_group(),paint(x,sky('somb')),x.c.pop_group_to_source(),x.c.paint_with_alpha(1-a))
    a=win(t,b[2]-.1,b[3]-.05,.5)
    if a>0:
        human(x,480,800,430,a=.95*a); x.text('October 21, 1936',820,360,54,'mut',a*sg(t,b[2]+.3),'l','sb'); x.text('KERMIT MOORE',820,520,150,'txt',a*sg(t,fr(q,2,.70)),'l','an'); x.text('The first death',824,590,48,'cut',a*sg(t,fr(q,2,.10)),'l','b'); g=cl((t-b[2]-.2)/3.); x.line(820,700,1640,700,'mut',4,.5*a); x.line(820,700,mix(820,1640,g*.86),700,'txt',6,a); x.text('January 1933',820,752,30,'mut',a,'l','sb'); x.text('More than 3½ years of work',mix(820,1640,.43),672,32,'txt',a*sg(t,fr(q,2,.38)),'c','sb')
    a=win(t,b[3]-.1,b[4]-.05,.4)
    if a>0:
        def f():
            br=fr(q,3,.44); u=t-br; Yd=300; fall=max(0,t-fr(q,3,.66))**2*330; X0,X1=420,1180; x.rect(0,Yd-30,W,30,'#59646a'); 
            for i in range(26): X=i*78; x.line(X,Yd,X+39,Yd+110,'#a4442c',6); x.line(X+39,Yd+110,X+78,Yd,'#a4442c',6)
            x.line(0,Yd,W,Yd,'#a4442c',10); x.line(0,Yd+110,W,Yd+110,'#a4442c',10); Yn=640; tr=cl((fall-120)/200)
            # net: whole, then torn open under the platform
            if tr<=0: netline(x,-40,W+40,Yn,10,.9)
            else:
                for A,B_,d in((-40,mix(X0+80,X0-10,tr),1),(mix(X1-80,X1+10,tr),W+40,-1)):
                    netline(x,A,B_,Yn,8,.9); E=B_ if d>0 else A; [x.line(E,Yn,E+d*(20+i*14)*(1-.5*tr),Yn+(60+i*36)*tr,'#cfe0e4',3,.8) for i in range(5)]
            an=.16*ss(u/.45) if u>0 else 0; c.save(); c.translate((X0+X1)/2,Yd+190+fall); c.rotate(an+fall*.0004); al=1-cl((fall-330)/220); L=(X1-X0)/2
            x.rect(-L,0,2*L,20,'#b98f5e',al); [x.line(-L+i*2*L/8,0,-L+i*2*L/8,-74,'#8fa3ab',5,al) for i in range(9)]
            for i in range(12): human(x,-L+45+i*(2*L-90)/11,0,78,a=al*(1-cl((fall-40)/160)))
            c.restore()
            if u<=0: x.line(X0+10,Yd+110,X0+10,Yd+190,'#8fa3ab',7); x.line(X1-10,Yd+110,X1-10,Yd+190,'#8fa3ab',7)
            elif u<.55: x.line(X0+10,Yd+110,X0+10,Yd+140,'#8fa3ab',7); x.line(X1-10,Yd+110,X1-10,Yd+190,'#8fa3ab',7)
            x.text('February 17, 1937',120,230,54,'txt',sg(t,b[3]+.1),'l','b',sh=1); x.text('12 men on a scaffold',120,820,54,'txt',sg(t,fr(q,3,.55)),'l','b',sh=1)
        grp(x,a,f)
    a=win(t,b[4]-.05,b[5]-.05,.4)
    if a>0:
        for i in range(12): al=1 if i in(4,8) else mix(1,.16,ss((t-fr(q,4,.55))/.8)); human(x,190+i*128,680,300,a=a*al,col='good' if i in(4,8) and t>fr(q,4,.1) else 'txt',helmet=True)
        x.text('2 survived',140,270,80,'good',a*sg(t,b[4]+.1),'l','an'); x.text('10 did not',560,270,80,'txt',a*sg(t,fr(q,4,.55)),'l','an')
    a=sg(t,b[5]-.05,.5)
    if a>0:
        for i in range(11):
            k=a*sg(t,b[5]+.1+i*.13,.4); X=230+i*140; Y=600; x.c.new_path(); x.c.arc(X,Y,44,math.pi,0); x.c.close_path(); x.col('steel',k); x.c.fill(); x.rect(X-58,Y-2,116,11,'steel',k,r=5); x.line(X,Y-44,X,Y-8,'#c9973c',6,k)
        x.text('11 MEN',930,400,190,'txt',a*sg(t,fr(q,5,.2)),'c','an'); x.text('died building the Golden Gate Bridge',930,740,46,'mut',a*sg(t,fr(q,5,.5)),'c','sb')

# 12 --------------------------------------------------------------
def tube(x,cx,cy,S,ang,closed=0.,style='truss',a=1.,yaw=-32,pitch=17,L=34.,w=11.,h=7.5,t=0.):
    """box girder that twists. style box: shoebox (open on top); truss: road on top, open or braced below"""
    cam=Cam((0,0,0),yaw,pitch,150,S*150,cx,cy); n=16; us=np.linspace(-L,L,n+1)
    def P(u,y,z): k=ang*u/L; return [u,y*math.cos(k)-z*math.sin(k),y*math.sin(k)+z*math.cos(k)]
    fy=-1 if cam.pos[1]<0 else 1; K=lambda y,z:[P(u,y,z) for u in us]; pj=lambda q:cam.pj(np.array(q,float)); T1,T2,B1,B2=pj(K(w,h)),pj(K(-w,h)),pj(K(w,-h)),pj(K(-w,-h))
    st=lambda A,B,col,al:[x.poly([A[i],A[i+1],B[i+1],B[i]],mixc(hx(col),(0,0,0),.10*(i%2)),al*a) for i in range(n)]
    if style=='box':
        st(B1,B2,'#8a6a45',1); st(B1,T1,'#a9825a',1)
        for u in(-L,L): x.poly(pj([P(u,-w,-h),P(u,w,-h),P(u,w,h),P(u,-w,h)]),'#b98f5e',a,stroke='#6e5236',w=3)
        st(B2,T2,'#d2a873',1)
        if closed>0: st(T1,T2,'#e8c08c',closed)
        for A in(T1,T2,B2): x.poly(A.tolist(),None,stroke='#fff4e2',w=3,close=False,sa=.8*a)
    else:
        def side(A,B,col,ww):
            for i in range(n): x.line(*A[i],*B[i],col,ww,a); x.line(*(A[i] if i%2 else B[i]),*(B[i+1] if i%2 else A[i+1]),col,ww,a)
            for E in(A,B): x.poly(E.tolist(),None,stroke=col,w=ww*2.2,close=False,sa=a)
        side(T1,B1,'iod',4)
        if closed>0:
            for i in range(n+1): m=closed; x.line(*B1[i],*(B1[i]+(B2[i]-B1[i])*m),'good',5,a); 
            for i in range(n): x.line(*(B1[i] if i%2 else B2[i]),*((B1[i]+(B2[i+1]-B1[i])*closed) if i%2 else (B2[i]+(B1[i+1]-B2[i])*closed)),'good',5,a)
        side(T2,B2,'iop',5); st(T1,T2,'#66727a',.94)
        for A in(T1,T2): x.poly(A.tolist(),None,stroke='iol',w=5,close=False,sa=a)
    for u,d in((-L,1),(L,-1)):
        p=pj([P(u*1.16,0,0)])[0]; r=S*9.5; sg_=d*(1 if ang>=0 else -1); f0=.9; c=x.c; c.save(); c.translate(p[0],p[1]); c.scale(.5,1); a0=-math.pi/2-f0*sg_; a1=-math.pi/2+f0*sg_+.5*sg_; c.new_sub_path(); (c.arc if sg_>0 else c.arc_negative)(0,0,r,a0,a1); c.restore(); x.col('txt',a); c.set_line_width(9); c.stroke(); ex,ey=p[0]+.5*r*math.cos(a1),p[1]+r*math.sin(a1); tx,ty=-.5*math.sin(a1)*sg_,math.cos(a1)*sg_; m=math.hypot(tx,ty); tx/=m; ty/=m; x.poly([(ex+tx*26,ey+ty*26),(ex-ty*17,ey+tx*17),(ex+ty*17,ey-tx*17)],'txt',a)
def storm(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.35)
    if a>0:
        paint(x,sky('somb',1000)); u0=t-b[0]+.6; Y=560; amp=mix(16,95,cl(u0/(q[0][1]-b[0]))); brk=ss((t-fr(q,0,.80))/.9); n=60; L=[];Rr=[]
        for sd in(330,1590): x.rect(sd-14,250,28,590,'#8fa3ab')
        for i in range(n+1):
            f0=i/n; X=330+1260*f0; w=math.sin(2*math.pi*f0)*math.sin(u0*4.2); tw=w*amp*.55; fall=brk**2*420*(1-abs(f0-.62)/.13*.3) if brk>0 and abs(f0-.62)<.13 else 0; L.append((X,Y+w*amp*.35-tw-16+fall)); Rr.append((X,Y+w*amp*.35+tw+24+fall))
        x.poly([(330+1260*i/40,270+250*(1-(2*i/40-1)**2)) for i in range(41)],None,stroke='#c9d3d6',w=6,close=False)
        for sd in(-1,1): X0=330 if sd<0 else 1590; x.line(X0,262,X0+sd*340,560,'#c9d3d6',6); x.poly([(X0,Y-16),(X0+sd*400,Y-16),(X0+sd*400,Y+24),(X0,Y+24)],'#6c7b82')
        for i in range(3,n-2,3):
            if brk>.25 and abs(i/n-.62)<.13: continue
            X=L[i][0]; x.line(X,270+250*(1-(2*i/n-1)**2),X,L[i][1],'#c9d3d6',1.8,.7)
        for i in range(n):
            if abs(L[i][1]-L[i+1][1])>90: continue
            x.poly([L[i],L[i+1],Rr[i+1],Rr[i]],mixc(hx('#6c7b82'),hx('#a9bcc4'),i%2*.5))
        streaks(x,t,.9,y0=380,y1=760,n=30,sp=1200); sea2(x,0,840,W,H-840,t); x.text('Tacoma Narrows Bridge',960,190,64,'txt',sg(t,fr(q,0,.42)),'c','b',sh=1); x.text('1940',960,250,48,'cut',sg(t,b[0]+.1),'c','b',sh=1)
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            am=7.5*ss((t-b[1]-.6)/3)*(1-.0); eng2.MOVE['z']=lambda u,y:am*(y/YL)*math.sin(u*2*math.pi/520)*math.sin(t*3.1)+am*.35*math.sin(u*2*math.pi/520)*math.cos(t*3.1)
            cam=KX([(b[1]-.2,-130,82,34,9,430,900,560),(b[2]+.4,-60,80,24,8,380,900,560)])(t); ocean(x,cam,'night',t=t); 
            try: bridge(x,cam,t=t,traffic=1-sg(t,fr(q,1,.80),.6),kind='night')
            finally: eng2.MOVE['z']=None
            rain(x,t,1,n=130); streaks(x,t,1,n=50,sp=2100); x.text('December 1, 1951',120,240,60,'txt',sg(t,fr(q,1,.38)),'l','b',sh=1); k=sg(t,fr(q,1,.86),.25); w=x.tw('BRIDGE CLOSED',110,'an'); x.rect(108,700,w+44,140,'cut',k,r=10); x.text('BRIDGE CLOSED',130,810,110,'txt',k,'l','an'); note(x,'Movement exaggerated')
        grp(x,a,f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            flat(x); k=eo((t-b[2])/1.); s=36*mix(.85,1,k); X,Y=760,380; y=YL*s; h=7.6*s
            for d in(-1,1): x.line(X+d*y,Y,X+d*y,120,'iol',8)
            deckx(x,X,Y,s,1); hl=lambda f0:.5+.5*math.sin(t*6)
            k=sg(t,fr(q,2,.32)); 
            for d in(-1,1): x.rect(X+d*y-.9*s,Y-.3*s,1.8*s,h+.7*s,None,stroke='steel',lw=4,sa=k*(1-sg(t,fr(q,2,.75))),r=8)
            x.lab(X+y+8,Y+h*.55,1330,Y+h*.55+4,'Steel truss',k,size=46,col='steel',sub='on each side'); x.lab(X+y*.55,Y-1.*s,1330,300,'Road on top',sg(t,fr(q,2,.55)),size=46,col='txt')
            k=sg(t,fr(q,2,.76)); x.line(X-y,Y+h,X+y,Y+h,'cut',7,k*hl(0)+.35*k,dash=[24,16]); x.text('Nothing across the bottom',X,Y+h+76,54,'cut',k,'c','b',sh=1); note(x,'Section through the road')
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)*(t<b[4]+.35)
    if a>0:
        def f():
            flat(x); am=.62*ss((t-fr(q,3,.40))/1.); tube(x,860,500,15.5,am*math.sin((t-b[3])*2.6),0,'box'); x.text('No lid',860,220,60,'txt',sg(t,fr(q,3,.18)),'c','b',sh=1); x.text('It twists easily',860,830,60,'cut',sg(t,fr(q,3,.66)),'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.1,.4)*(t<b[5]+.35)
    if a>0:
        def f():
            flat(x); s=36; X,Y=760,380; y=YL*s; h=7.6*s; g=ss((t-fr(q,4,.34))/1.7); 
            for d in(-1,1): x.line(X+d*y,Y,X+d*y,120,'iol',8)
            deckx(x,X,Y,s,1,bottom=g); x.text('Steel bracing',X,Y+h+78,56,'good',sg(t,fr(q,4,.48)),'c','b',sh=1); x.text('1953–54',1300,Y+h*.5,104,'txt',sg(t,b[4]+.2),'l','an',sh=1); x.text('added underneath',1304,Y+h*.5+50,38,'mut',sg(t,b[4]+.5),'l','sb'); x.text('The lid is on',1300,Y+h+78,54,'good',sg(t,fr(q,4,.86)),'l','b',sh=1); note(x,'Section through the road')
        grp(x,a,f)
    a=sg(t,b[5]-.1,.4)
    if a>0:
        def f():
            flat(x); w=math.sin((t-b[5])*2.8); tube(x,500,480,9.6,.5*w,0,'truss'); x.text('Open',500,250,60,'cut',1,'c','b',sh=1); x.text('twists',500,790,52,'cut',sg(t,b[5]+.5),'c','b',sh=1); k=sg(t,b[5]+.2,.5); tube(x,1270,480,9.6,.085*w,1,'truss',k); x.text('Closed',1270,250,60,'good',k,'c','b',sh=1); x.text('holds its shape',1270,790,52,'good',sg(t,fr(q,5,.55)),'c','b',sh=1); note(x,'Same twist on both. Movement exaggerated')
        grp(x,a,f)
    if t>b[1]: gauge2(x,(64,78),txt='Road')

# 13 --------------------------------------------------------------
def motion(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+.35)
    if a>0:
        am=ss((t-fr(q,0,.36))/2.2)*(.93+.07*math.sin(t*2.4)); eng2.MOVE['y']=lambda u:(95*am*(1-(u/TX)**2) if abs(u)<TX else -5*am*math.sin(math.pi*(abs(u)-TX)/(AX-TX)))
        cam=KX([(0,0,60,-16,12,1500,870,560),(fr(q,0,.40),0,50,0,36,1420,870,560),(b[1]+.4,0,50,3,38,1400,870,560)])(t); ocean(x,cam,t=t)
        try: bridge(x,cam,t=t)
        finally: eng2.MOVE['y']=None
        k=sg(t,fr(q,0,.40)); ref=[cam.p1(u,0,dz(u)) for u in np.linspace(-TX,TX,30)]; [x.line(*ref[i],*ref[i+1],'txt',4,.85*k) for i in range(0,29,2)]
        A,B=cam.p1(0,0,dz(0)),cam.p1(0,95*am,dz(0)); x.arrow(A[0],A[1],B[0],B[1],'cut',12,k*sg(am,.4,.4)); x.text(f'≈ {27*cl(am):.0f} ft',A[0]+30,A[1]+120,120,'txt',sg(t,fr(q,0,.62)),'l','an',sh=1); x.text('sideways, in extreme wind',A[0]+36,A[1]+172,42,'txt',sg(t,fr(q,0,.70)),'l','sb',sh=1)
        for i,X in enumerate((330,500,670,840,1530,1660)): ph=(t*.7+i*.21)%1; x.arrow(X,840-150*ph,X,760-150*ph,'#bfe9f2',11,k*math.sin(math.pi*ph)*.9)
        x.text('Wind',150,800,46,'#bfe9f2',k,'l','b',sh=1); note(x,'Movement exaggerated',k)
    a=sg(t,b[1]-.1,.4)*(t<b[2]+.35)
    if a>0:
        def f():
            flat(x); X0,X1,Yt,Yw=330,1590,270,800; sea2(x,0,Yw,W,H-Yw,t); h=.55*ss((t-fr(q,1,.12))/2.)+.45*ss((t-fr(q,1,.62))/1.6); sag=70*h; pc=lambda g:[(X0+(X1-X0)*i/60,Yt+(560-Yt+g)*(1-(2*i/60-1)**2)) for i in range(61)]; yd=lambda v,g:622-34*(1-v*v)+g*(1-v*v); c.set_dash([12,10]); x.poly(pc(0),None,stroke='mut',w=3,close=False,sa=.8*sg(h,.05,.2)); x.poly([(X0+(X1-X0)*i/60,yd(2*i/60-1,0)) for i in range(61)],None,stroke='mut',w=3,close=False,sa=.8*sg(h,.05,.2)); c.set_dash([])
            for X in(X0,X1): x.rect(X-13,Yt-10,26,Yw-Yt+40,'iop'); x.rect(X-34,Yw-10,68,60,'cut')
            hot=mixc(P['iol'],hx('#ff5a30'),h); x.line(X0,Yt,20,560,hot,9); x.line(X1,Yt,1900,560,hot,9); pp=pc(sag); x.poly(pp,None,stroke=hot,w=11,close=False); 
            for i in range(2,60,2): v=2*i/60-1; x.line(pp[i][0],pp[i][1],pp[i][0],yd(v,sag),'#f0b49a',2,.8)
            U=[X0+(X1-X0)*i/60 for i in range(61)]; x.poly([(u,yd(2*i/60-1,sag)) for i,u in enumerate(U)]+[(u,yd(2*i/60-1,sag)+20) for i,u in reversed(list(enumerate(U)))],'iop')
            tr=sg(t,fr(q,1,.58),.6)
            for i in range(16): v=((i/16+t*.02)%1)*2-1; X=X0+(v+1)/2*(X1-X0); x.rect(X-26,yd(v,sag)-24,52,22,['#ff6a48','#ffcf5c','#7fd3de','#fff4e2'][i%4],tr,r=5) if abs(v)<.96 else 0
            sx,sy=1330,215; [x.line(sx+92*math.cos(j*math.pi/6+t*.3),sy+92*math.sin(j*math.pi/6+t*.3),sx+(122+8*math.sin(t*4+j))*math.cos(j*math.pi/6+t*.3),sy+(122+8*math.sin(t*4+j))*math.sin(j*math.pi/6+t*.3),'steel',9,.9) for j in range(12)]; x.circ(sx,sy,72,'steel')
            k=sg(t,fr(q,1,.80)); xm=960; x.dim(xm+60,yd(0,0),xm+60,yd(0,sag),'',k,col='cut'); x.text('almost 11 ft',xm,778,84,'cut',k,'c','an',sh=1); x.text('Heat stretches the cables',600,190,50,'steel',win(t,fr(q,1,.10),D,.4),'c','b',sh=1); note(x,'Movement exaggerated')
        grp(x,a,f)
    a=sg(t,b[2]-.1,.4)*(t<b[3]+.35)
    if a>0:
        def f():
            dusk2(x,1100); g=ss((t-fr(q,2,.26))/(fr(q,2,.70)-fr(q,2,.26))); X0,X1=60,1690; ya=lambda v:600-150*(1-v*v)*(1-g); sea2(x,0,810,W,H,t); n=60; U=[(X0+(X1-X0)*i/n,2*i/n-1) for i in range(n+1)]
            x.line(X0,600,X1,600,'mut',2.5,.7*sg(g,.02,.2),dash=[12,10])
            for i in range(0,n,2): u,v=U[i]; x.line(u,ya(v),u,0,'#f0b49a',2.5,.6)
            x.poly([(u,ya(v)) for u,v in U]+[(u,ya(v)+74) for u,v in U[::-1]],'inner'); [x.line(U[i][0],ya(U[i][1])+(6 if i%2 else 70),U[i+1][0],ya(U[i+1][1])+(70 if i%2 else 6),'iop',5) for i in range(n)]; [x.line(u,ya(v),u,ya(v)+74,'iop',4) for u,v in U]
            for o in(3,71): x.poly([(u,ya(v)+o) for u,v in U],None,stroke='iop',w=10,close=False)
            r=np.random.default_rng(6); N=330; cnt=int(N*cl((t-b[2]-.2)/(fr(q,2,.62)-b[2])));  P0=[(float(r.random()),float(r.random()),float(r.uniform(.9,1.1)),int(r.integers(0,5))) for _ in range(N)]
            for u0,o,hh,k in sorted(P0[:cnt],key=lambda p:p[1]): v=u0*2-1; X=X0+u0*(X1-X0); human(x,X+3*math.sin(t*3+u0*40),ya(v)-2-(1-o)*16,62*hh,['#fff4e2','#ffcf5c','#7fd3de','#ff8f73','#c9d3d6'][k],helmet=False)
            x.text(f'≈ {300000*cl((t-b[2]-.2)/(fr(q,2,.42)-b[2])):,.0f} people',120,260,130,'txt',sg(t,fr(q,2,.10)),'l','an',sh=1); x.text('50th birthday, May 1987',126,318,46,'steel',sg(t,b[2]+.2),'l','b',sh=1); x.text('The arch goes flat',700,740,54,'cut',sg(t,fr(q,2,.62))*(1-sg(t,fr(q,2,.86),.3)),'c','b',sh=1); x.text('The bridge was fine',700,740,54,'good',sg(t,fr(q,2,.88)),'c','b',sh=1); note(x,'Arch exaggerated')
        grp(x,a,f)
    a=sg(t,b[3]-.1,.4)
    if a>0:
        def f():
            sk=win(t,b[3]+.2,fr(q,3,.45),.4); c.save(); c.translate(7*math.sin(t*43)*sk,5*math.sin(t*51)*sk); cam=KX([(b[3]-.2,-1040,34,26,6,330,820,560),(b[4],-1040,34,12,5,250,820,560),(fr(q,4,.42),-1035,36,6,5,260,820,560),(D,-180,90,14,5,1500,900,560)])(t); ocean(x,cam,t=t); bridge(x,cam,t=t)
            k=sg(t,fr(q,3,.40)); pu=.55+.45*math.sin(t*5); rf=ss((t-fr(q,4,.40))/1.6); al=k*(1-rf)*pu
            for y in(-11,11):
                u=np.linspace(-1089,-991,21); f0=(u+1040)/49; hi=np.stack([u,np.full(21,y),13+42*(1-f0**2)*1.02],1); lo=np.stack([u,np.full(21,y),8+42*(1-f0**2)],1); s=cam.sc((-1040,y,40))
                for col,aa in(('cut',al),('good',rf)):
                    if aa>.02: pline(x,cam,hi,col,max(3,2.*s),aa); pline(x,cam,lo,col,max(3,2.*s),aa); segs(x,cam,hi[::2],[[v,y,58.5] for v in u[::2]],col,max(2,1.3*s),aa)
            for col,aa in(('cut',al),('good',rf)):
                if aa>.02:
                    for u in(-1100,-AX): pol(x,cam,[[u-5,-22.5,bed(u)+1],[u+5,-22.5,bed(u)+1],[u+5,-22.5,79],[u-5,-22.5,79]],None,aa,stroke=col,w=max(3,1.4*cam.sc((-1040,-20,40))))
            sw=mix(-985,1000,ss((t-fr(q,4,.62))/(q[4][1]-fr(q,4,.62)+.3)))
            if t>fr(q,4,.62):
                U=np.arange(-985,sw,20.); 
                for o in(0,-7.6): pline(x,cam,[[u,-YL,dz(u)+o] for u in U],'good',max(3,1.6*cam.sc((0,-YL,70)))) if len(U)>1 else 0
                for sgn in(-1,1):
                    if sw>sgn*TX: segs(x,cam,[[sgn*TX-8,-19,13],[sgn*TX+8,-19,13]],[[sgn*TX-3.7,-16,227],[sgn*TX+3.7,-16,227]],'good',4)
            c.restore()
            if sk>0: 
                p=cam.p1(-1040,-20,-40); [ (c.new_sub_path(),c.arc(p[0],1080,((t*260+i*150)%750)+60,-math.pi*.85,-math.pi*.15),x.col('cut',sk*(1-((t*260+i*150)%750)/750)),c.set_line_width(8),c.stroke()) for i in range(5)]
            aa=1-sg(t,fr(q,4,.46),.4); p=cam.p1(-1040,-6,10); x.lab(p[0],p[1],p[0]+330,785,'Fort Point',sg(t,fr(q,3,.70)),size=48,a=aa,sub='old brick fort'); p=cam.p1(-1062,-11,50); x.lab(p[0],p[1],120,185,'Weak point',sg(t,fr(q,3,.42)),size=56,a=aa,col='cut'); x.text('Strengthened, piece by piece',120,250,56,'good',sg(t,fr(q,4,.60)),'l','b',sh=1); x.text('Cost: hundreds of millions of dollars',120,314,42,'txt',sg(t,fr(q,4,.66)),'l','sb',sh=1)
        grp(x,a,f)
    if t<b[3] or t>fr(q,4,.6): gauge2(x,(64,78),txt='Road') if t<b[3] else 0

# 14 --------------------------------------------------------------
def color(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; a=float(t<b[1]+1.6); s=2.9; X,Yw=1180,850
    if a>0:
        cam=Cam((-200,0,70),8,3,1500,1700,900,560); ocean(x,cam,t=t); navy=lambda z:hx('#14181d') if int(z/16)%2==0 else hx('#ffcf2e'); prime=lambda z:hx('#8a3f34'); wp=ss((t-fr(q,0,.42))/1.8); wo=ss((t-b[1]+.1)/1.1); y=lambda z:Yw-z*s
        for col,z0,z1 in((prime,mix(-20,240,wp),240),(navy,mix(-20,240,wo),mix(-20,240,wp)),(None,-20,mix(-20,240,wo))):
            if z1-z0<.5: continue
            c.save(); c.rectangle(0,y(z1),W,(z1-z0)*s); c.clip(); tower2(x,X,Yw,s,col=col); c.restore()
        x.rect(X-76*s*.45,y(13.4),152*s*.45,13.4*s,'#cbbfac'); sea2(x,0,Yw,W,H-Yw,t)
        for w_ in(wp,wo):
            if 0<w_<1: Y=y(mix(-20,240,w_)); x.line(X-190,Y,X+190,Y,'txt',5)
        k=sg(t,fr(q,0,.40))*(1-sg(t,b[1]-.1,.3)); x.text("The Navy's idea",120,330,64,'txt',k,'l','b',sh=1); x.text('Black, yellow stripes',120,400,48,'steel',k*sg(t,fr(q,0,.6)),'l','b',sh=1)
    k=sg(t,b[1]+1.2,.5)
    if k>0 and t<b[2]+.35:
        def f():
            cam=KX([(b[1]+1.,-420,120,42,4,900,1430,560),(b[2]+.4,-330,120,30,4,980,1420,560)])(t); fg=ss((t-fr(q,1,.66))/1.6); ocean(x,cam,t=t); bridge(x,cam,t=t); fogbank(x,t,700,.95*fg,190,seed=3); fogbank(x,t,560,.55*fg,170,seed=7)
        grp(x,k,f)
    k=sg(t,b[1]+.1)*(1-sg(t,b[2]-.2,.3)); x.rect(120,250,130,130,'#c0362c',k,r=12); x.rect(120,250,130,130,None,stroke='txt',lw=4,sa=k,r=12); x.text('International Orange',280,316,64,'txt',k,'l','b',sh=1); x.text('fits the hills, shows up in fog',280,370,42,'txt',k*sg(t,fr(q,1,.55)),'l','sb',sh=1)
    k=sg(t,b[2]-.1,.4)
    if k>0:
        def f():
            an=math.radians(205+75*math.sin((t-b[2])*.62)); old=eng2.SUN; eng2.SUN=np.array([math.cos(an),math.sin(an)]); cam=KX([(b[2]-.2,-640,120,60,-9,300,960,540),(D,-640,170,40,-6,210,960,540)])(t); ocean(x,cam,t=t)
            try: bridge(x,cam,t=t)
            finally: eng2.SUN=old
            x.text('Art Deco steps',120,300,60,'txt',sg(t,fr(q,2,.30)),'l','b',sh=1); x.text('Grooves that catch the light',120,370,48,'steel',sg(t,fr(q,2,.70)),'l','b',sh=1)
        grp(x,k,f)

# 15 --------------------------------------------------------------
def years(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; cam=KX([(0,-20,90,-16,5,1700,960,660),(b[3],-20,100,-6,5,1660,960,670),(b[6],-20,100,2,5,1620,960,670),(b[7],-20,95,8,5,1540,960,640),(D,-20,95,12,5,1480,960,640)])(t); ocean(x,cam,t=t)
    tn=ss((t-b[2]-.0)/2.2); fd=ss((t-b[1]-.5)/1.6); ps=ss((t-b[3]+.4)/.7); ts=ss((t-b[3]-.1)/1.8); cb=ss((t-b[4]-.1)/2.0); dk=ss((t-b[5]-.1)/1.9); op=sg(t,b[6]+.2,.6)
    if t<b[3]-.4 and fd>0: pier(x,cam,-1,0,fd,1,False,'water' if t<fr(q,2,.62) else '#14202a')
    bridge(x,cam,t=t,tn=tn,ts=ts,pn=ss((t-b[1]-.3)/1.2),ps=ps,fend=fd if t>=b[3]-.4 else 0,cab=cb,deck=dk,traffic=0,arc=dk,anc=t>b[1]+.8,appr=t>b[5]-.2) if t>b[1]-.1 else None
    if b[4]-.1<t<=b[5]-.2: [pylon(x,cam,u) for u in(-1100,1040,-AX,AX)]
    k=win(t,fr(q,2,.62),b[3]-.1,.35); p=cam.p1(-TX,-40,4); x.lab(p[0],p[1],p[0]+70,p[1]+130,'Pumped dry',k and sg(t,fr(q,2,.62)),size=48,col='#9fd8ea',a=k)
    if t<b[2]: 
        for u in(-TX,TX): p=cam.p1(u,0,8); k=sg(t,b[1]+.1,.4); x.circ(p[0],p[1],22+6*math.sin(t*6),None,k,stroke='cut',w=6)
    if tn>.05 and tn<1: crane2(x,cam,TX,mix(13.4,227.5,tn))
    if ts>.05 and ts<1: crane2(x,cam,-TX,mix(13.4,227.5,ts))
    if op>0:          # people on foot
        r=np.random.default_rng(3)
        for i in range(420):
            u0=float(r.uniform(-AX,AX)); d=1 if i%2 else -1; u=((u0+AX+d*t*9)%(2*AX))-AX; yy=float(r.uniform(-11,11)); p=cam.p1(u,yy,dz(u)+1); s=max(1.7,1.*cam.sc((u,yy,75))); x.rect(p[0]-s*.7,p[1]-s*2.4,s*1.4,s*2.6,['#fff4e2','#ffcf5c','#7fd3de','#ff8f73'][i%4],op*sg(t,b[6]+.3+i*.006,.3))
    ev=[('Jan 1933','Work begins',b[1]),('Nov 1934','North tower up',b[2]),('June 1935','South tower done',b[3]),('May 1936','Cables finished',b[4]),('Nov 1936','Road connects',b[5]),('May 27, 1937','Opening day',b[6])]
    a=1-sg(t,b[7]-.1,.4); X0,X1,Y=170,1700,200
    if a>0:
        x.rect(0,150,W,150,'#08131d',.42*a); x.line(X0,Y,X1,Y,'mut',4,.5*a); g=cl(sum(sg(t,e_[2],.5) for e_ in ev)-1,0,5); x.line(X0,Y,mix(X0,X1,g/5),Y,'cut',6,a) if g>0 else 0
        for i,(d,s_,st) in enumerate(ev): k=sg(t,st,.4); xx=mix(X0,X1,i/5); al='l' if i==0 else 'r' if i==5 else 'c'; xt=xx-30 if i==0 else xx+30 if i==5 else xx; x.circ(xx,Y,13,'cut' if k>.5 else '#42545e',a); x.text(d,xt,Y+48,38,'txt',k*a,al,'b',sh=1); x.text(s_,xt,Y+82,28,'#dfe6e8',k*a,al,'sb',sh=1)
    k=win(t,fr(q,6,.34),b[7]-.1,.4); x.text('≈ 200,000 people on foot',960,430,90,'txt',k,'c','an',sh=1)
    k=sg(t,b[7],.4); x.text('$35 MILLION',120,330,170,'steel',k,'l','an',sh=.8); x.text('Bonds paid off with tolls by 1971',126,396,50,'txt',sg(t,fr(q,7,.50)),'l','b',sh=1)
def crane2(x,cam,u,z): derrick(x,cam,u,4,z,.4,.8); derrick(x,cam,u,-4,z,2.7,.8)

# 16 --------------------------------------------------------------
def ending(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]; c=x.c; mid=fr(q,1,.50)
    cam=KX([(0,-120,110,-22,4,1700,960,560),(b[1]-.3,-628,-4,-12,8,300,1130,520),(mid-.1,-624,0,-8,8,300,1130,520),(mid+1.5,-550,120,26,4,520,1150,560),(b[2]+.3,-420,110,18,5,960,1180,560),(b[3]-.1,-120,100,8,4,1500,1180,600),(b[3]+1.4,-300,110,28,4,1500,560,620),(D,-300,110,40,4,1500,560,620)])(t)
    op=win(t,b[1]-1.4,mid+.5,.7); am=win(t,b[2]-.3,b[3]+.6,1.)*math.sin((t-b[2])*1.5)
    if abs(am)>.01: eng2.MOVE['y']=lambda u:(26*am*(1-(u/TX)**2) if abs(u)<TX else 0.)
    try:
        ocean(x,cam,front=0 if op>.02 else 1,t=t); bridge(x,cam,t=t,cut=op>.02); seafront(x,cam,1-op) if .02<op<.99 else None
    finally: eng2.MOVE['y']=None
    streaks(x,t,.9*win(t,b[2]-.2,b[3]+.3,.5)); a=win(t,b[1],b[3]-.1,.4)
    for i,(s_,st) in enumerate((('A floor poured underwater',b[1]+.2),('Wires thinner than a pencil',mid+.1),('A road that gives a little',b[2]+.1))): k=a*sg(t,st,.4); y=250+i*96; x.rect(110,y-44,9,58,'cut',k); x.text(s_,142,y,50,'txt',k,'l','b',sh=1)
    k=sg(t,b[3]+.2,.6)
    if k>0:
        x.rect(0,0,W,H,'ink',.40*k); x.text('WHAT SHOULD WE CUT NEXT?',740,250,96,'txt',k,'l','an',sh=.8); x.text('Tell me in the comments',744,316,50,'cut',sg(t,b[3]+1.6),'l','b',sh=1); kk=sg(t,e+.4,.6)
        if kk>0: x.rect(740,400,620,349,'#0b1722',.7*kk,stroke='txt',lw=3,r=12,sa=.5*kk); x.circ(1550,574,120,'#0b1722',.7*kk,stroke='txt',w=3); x.text('Next video',1050,590,34,'mut',.8*kk,'c','sb'); x.text('Subscribe',1550,586,34,'mut',.8*kk,'c','sb')
