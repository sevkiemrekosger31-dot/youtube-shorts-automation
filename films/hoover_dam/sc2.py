from eng2 import *
from sc1 import gorge,secview,smooth,scaler,shovel
# 8 ---------------------------------------------------------------
HOT=['#ff7a3c','#ff9440','#ffb04a','#ffcb66','#ffe79a','#fff6cf']
def hotsec(x,X,Y,h,rim=1.):
    """hot core of one solid pour; h 1: hot to the edge, 0: cold"""
    P=np.array([(X(u),Y(z)) for u,z in secpts()]); m=np.array([X(52),Y(66)])
    for i,co in enumerate(HOT): k=cl(1.02*h**.6*(1-i*.155)*rim); x.poly([tuple(p) for p in m+(P-m)*k],co,.80 if i else .9*min(1,h*2)) if k>.02 else 0
def crack(x,pts,k,w=5,col='ink',a=1.): pline(x,part(pts,k),col,w,a,False)
def heat(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; s=2.6; X0,Yb=430,770; X=lambda u:X0+u*s; Y=lambda z:Yb-z*s
    if t<b[3]+.4:
        L1=q[1][1]-b[1]; h=ss((t-b[0]-1.2)/3.2) if t<b[1] else 1-.42*cl((t-b[1]-1)/(b[2]-b[1])) if t<b[2]-.1 else .58*(1-ss((t-b[2]+.1)/1.6)); secview(x,t,X,Y,house=False); hotsec(x,X,Y,h); x.poly([(X(u),Y(z)) for u,z in secpts()],None,stroke='txt',w=2.5,sa=.7)
        for i in range(7):
            z=30+i*27; ph=t*2.2+i; u=float(Do(z)); P=[(X(u)+14+j*11,Y(z)-14-j*9+7*math.sin(ph+j*.9)) for j in range(9)]; pline(x,P,'#ffd9a0',5,.55*h)
        k=win(t,b[0]+.6,b[1]-.05,.4); x.text('It heats itself',1010,300,76,'txt',k*sg(t,b[0]+2.8,.4),'l','b',sh=1); x.text('as the concrete hardens',1014,356,40,'steel',k*sg(t,b[0]+3.3,.4),'l','sb',sh=1)
        tx,ty=940,700; g=1-sg(t,b[2]+3.5,.4); x.rect(tx-15,ty-330,30,330,'#0b1722',.9*g,stroke='txt',lw=3,r=15,sa=g); x.circ(tx,ty+14,32,'#0b1722',g,stroke='txt',w=3); x.circ(tx,ty+14,23,mixc(hx('#6fb7d8'),PAL['cut'],h),g); hh=40+262*h; x.rect(tx-8,ty-hh,16,hh+6,mixc(hx('#6fb7d8'),PAL['cut'],h),g,r=6)
        k=win(t,b[1]-.05,b[2]+.05,.35)
        if k>0:
            n=125*eo((t-b[1]-L1*.34)/2.2); x.text('Poured in one piece',1010,262,42,'mut',k,'l','sb',sh=1); x.text(f'{n:.0f} YEARS',1006,420,150,'cut',k*sg(t,b[1]+L1*.34,.3),'l','an',sh=1); x.text('to cool down',1012,478,44,'txt',k*sg(t,b[1]+L1*.6,.4),'l','b',sh=1); XX=lambda y:1016+(y-1935)/125*620; f=cl((t-b[1]-L1*.34)/2.2); x.rect(1016,590,620,14,'#0b1722',.9*k,r=7); x.rect(1016,590,620*eo(f),14,'cut',k,r=7)
            for yr,n0 in ((1935,'1935'),(2026,'today'),(2060,'2060')): kk=k*sg(eo(f),(yr-1935)/125-.02,.05); x.line(XX(yr),576,XX(yr),618,'txt',4,kk); x.text(n0,XX(yr),660,32,'txt' if yr!=2026 else 'steel',kk,'c','b',sh=1)
        k=sg(t,b[2]-.1,.4)
        if k>0:
            L=q[2][1]-b[2]; ck=[ss((t-b[2]-L*.38-i*.25)/1.4) for i in range(3)]; C0=[[(-2,150),(9,146),(14,152),(26,141),(37,146),(49,138)],[(-7,98),(12,104),(24,95),(41,102),(60,92),(74,97),(88,90)],[(-11,58),(8,52),(26,60),(48,50),(70,56),(95,48),(118,52)]]
            for i,p in enumerate(C0): crack(x,[(X(u),Y(z)) for u,z in p],ck[i],9); 
            for i,p in enumerate(C0):
                w=ss((t-b[2]-L*.74-i*.2)/1.); P=[(X(u),Y(z)) for u,z in p]
                if w>0: pline(x,part(P,w),'#3f9fdc',5,1,False); dashes(x,part(P,w),t,a=.9,w=2.5,on=8,off=8)
                if w>.97: e=P[-1]; pl=[(e[0]+j*13,e[1]+j*j*1.5+3*math.sin(t*9+j)) for j in range(12)]; pline(x,pl,'#3f9fdc',7,.9); dashes(x,pl,t,a=.9,w=3,on=9,off=9,sp=200)
            for i,(s0,st,co) in enumerate((('It cools',.0,'#9fd8ff'),('It shrinks',.16,'steel'),('It cracks',.42,'txt'),('It leaks',.78,'cut'))): kk=k*sg(t,b[2]+L*st,.35); x.rect(1010,232+i*112,10,70,co,kk); x.text(s0,1046,286+i*112,62,'txt',kk,'l','b',sh=1)
        note(x,'Schematic: how one solid pour would behave',1-sg(t,b[3]-.3,.3))
    a=sg(t,b[3]-.05,.45)*(t<b[4]+.45)
    if a>0:
        L=q[3][1]-b[3]; cam=Keys3([(b[3]-.2,0,-70,60,20,34,560,960,520),(D if D<b[4] else b[4]+.4,0,-80,80,-4,44,430,960,520)])(t); lv=mix(34,84,ss((t-b[3])/(b[4]-b[3])))
        def f():
            scene3(x,cam,t,up=None,dry=(-340,130,0),bl=lv,tw=False,cof=1.); i,j=11,5; z=min(HD,lv+BOFF[i,j]); u,v=XE[i],XE[i+1]; y0,y1=20-15.6*(j+1)-2,20-15.6*j-2; k=sg(t,b[3]+L*.42,.5); P=[cam.p1(u,y0,z),cam.p1(v,y0,z),cam.p1(v,y1,z),cam.p1(u,y1,z)]; x.poly(P,'steel',.45*k,stroke='steel',w=6,sa=k); m=P[2]; x.lab(m[0]-8,m[1]+10,1180,250,'Separate columns',k,size=54,col='steel'); x.text('the biggest: 60 ft on a side',1180,302,38,'txt',sg(k,.5,.5),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.05,.45)*(t<b[5]+.45)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x,.05); S=19.; w=18.29*S; lh=1.524*S; Yb=812; x.rect(0,Yb,W,H,'#5b483f'); x.line(0,Yb,W,Yb,'#f3d9a8',4); u=t-b[4]; T=1.05; base=(10,12,9,11)
            for i in range(4):
                X=196+i*(w+14); o=(0,2,1,3).index(i) if 0 else (1,3,0,2)[i]; cyc=(u-.7-o*T)/(4*T); n=max(0,math.floor(cyc)+1); fr=cl((cyc-math.floor(cyc))*4/.8) if cyc>=0 else 1; H0=base[i]+(n-1 if n>0 else 0)
                for j in range(H0+(1 if n>0 else 0)):
                    top=(j==H0 and n>0); hh=lh*(ss(fr) if top else 1); y=Yb-j*lh-hh; x.rect(X,y,w,hh,'#ff9a5a' if top else 'cut'); x.hatch([(X,y),(X+w,y),(X+w,y+hh),(X,y+hh)],gap=12,a=.5) if hh>3 else 0; x.line(X,y,X+w,y,'ink',2,.45)
                yt=Yb-(H0+(ss(fr) if n>0 else 0))*lh; x.rect(X,yt,w,Yb-yt,None,stroke='txt',lw=2.5,sa=.7); [human(x,X+80+m*120,yt,1.78*S*1.15) for m in range(2)]
                if n>0:
                    if fr<1: x.rect(X+w/2-36,yt-140-20*(1-fr),72,64,'steel',r=6); x.line(X+w/2,yt-140-20*(1-fr),X+w/2,222,'txt',3); x.rect(X+w/2-13,yt-78,26,78,'#ff9a5a')
                    else: p=cl((cyc-math.floor(cyc)-.2)/.8); x.rect(X+w/2-105,yt-150,210,58,'#0b1722',.85,stroke='mut',lw=1.5,sa=.5,r=10); x.text(f'{72*(1-p):.0f} h',X+w/2,yt-108,44,'steel',1,'c','b')
            k=sg(t,b[4]+.4,.5); y=Yb-lh*1; x.dim(168,Yb,168,Yb-lh,'',k); x.text('5 ft',152,Yb-4,42,'txt',k,'r','b',sh=1); x.text('5 feet at a time, then wait 72 hours',196,196,50,'txt',sg(t,b[4]+1.6,.4),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[5]-.05,.45)*(t<b[6]+.45)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x,.05); L=q[5][1]-b[5]; A=np.array([650,250.]); eu,ev=np.array([530,155.])/18.3,np.array([-530,155.])/18.3; lift=50.; I=lambda u,v,z:tuple(A+eu*u+ev*v-np.array([0,z*lift/1.524])); g=ss((t-b[5]-.6)/(L*.26)); ice=sg(t,b[5]+L*.60,1.4); hot=1-.35*ss((t-b[5]-L*.36)/2)-.55*ice; colr=mixc(mixc(PAL['cut'],hx('#7f9bb0'),.55),hx('#ff8a45'),hot)
            for j in range(5):
                z1,z0=-j*1.524,-(j+1)*1.524; cc0=mixc(colr,PAL['ink'],.05*j); x.poly([I(0,18.3,z0),I(18.3,18.3,z0),I(18.3,18.3,z1),I(0,18.3,z1)],mixc(cc0,PAL['ink'],.18)); x.poly([I(18.3,0,z0),I(18.3,18.3,z0),I(18.3,18.3,z1),I(18.3,0,z1)],mixc(cc0,PAL['ink'],.36)); x.poly([I(0,18.3,z1),I(18.3,18.3,z1),I(18.3,0,z1)],None,stroke='txt',w=2,sa=.45,close=False)
                if j<4:
                    for m in range(11): x.circ(*I(1.2+m*1.6,18.3,z1),5,'#cfd8dc',.9); x.circ(*I(18.3,1.2+m*1.6,z1),5,'#cfd8dc',.9)
            top=[I(0,0,0),I(18.3,0,0),I(18.3,18.3,0),I(0,18.3,0)]; x.poly(top,mixc(colr,hx('#ffffff'),.10),stroke='txt',w=3,sa=.8); pt=[(-3.5,1.3)]; n=11
            for m in range(n): v=1.3+m*1.57; pt+=[(1.3,v),(17,v)] if m%2==0 else [(17,v),(1.3,v)]
            pt+=[(21.5,17.0)] if n%2 else [(-3,17.0)]; pp=[I(u,v,.05) for u,v in pt]; q0=part(pp,g); pline(x,q0,'ink',17,.5,False); pline(x,q0,'#cfd8dc',12,1,False)
            fl=ss((t-b[5]-L*.36)/1.8)
            if fl>0: wc=mixc(PAL['water'],hx('#d8f4ff'),ice); q1=part(pp,fl); pline(x,q1,wc,8,1,False); dashes(x,q1,t,'#ffffff',3.5,.9,on=14,off=22,sp=220)
            for m in range(12):
                f0=(t*.42+m*.137)%1; u0,v0=2+(m*5.3)%15,2+(m*7.7)%15; p=I(u0,v0,0); x.arrow(p[0],p[1]-10-f0*70,p[0],p[1]-54-f0*70,'#ffb45e',8,.9*(1-f0)*max(0,hot)*sg(t,b[5]+.3))
            human(x,*I(9,-1.2,0),1.78*lift/1.524*1.0); x.lab(*I(17,7.6,.05),1290,290,'1-inch steel pipe',sg(t,b[5]+L*.18,.5),size=50,sub='one coil in every 5-foot layer')
            k=sg(t,b[5]+L*.40,.4); x.text('First: river water',1290,560,48,'#8fc8ff',k*(1-.45*ice),'l','b',sh=1); x.text('Then: ice water',1290,628,48,'#e4f8ff',ice,'l','b',sh=1); x.text('The heat rides out',1290,696,48,'#ffb45e',sg(t,b[5]+L*.82,.4),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[6]-.05,.45)*(t<b[7]+.45)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x,.05); L=q[6][1]-b[6]; k=cl((t-b[6]-.2)/(L*.42)); P=[]; 
            for m in range(13): y=420+m*31; P+=[(130,y),(860,y)] if m%2==0 else [(860,y),(130,y)]
            pl=part(P,eo(k)); pline(x,pl,'ink',19,.6,False); pline(x,pl,'#cfd8dc',14,1,False); pline(x,pl,'#8fd0f5',7,1,False); dashes(x,pl,t,'#ffffff',3,.9,sp=260); x.text(f'{582*eo(k):.0f} miles',126,300,140,'txt',1,'l','an',sh=1); x.text('of pipe inside one dam',130,356,42,'mut',sg(t,b[6]+1.2,.4),'l','sb',sh=1)
            g=eo((t-b[6]-L*.50)/1.1); S=9.96*33*g; Xi,Yi=1090,800; d=S*.34; x.line(1010,Yi,1690,Yi,'mut',4,sg(g,.0,.2)); x.poly([(Xi+S,Yi),(Xi+S+d,Yi-d*.7),(Xi+S+d,Yi-S-d*.7),(Xi+S,Yi-S)],'#7fb7d8',g); x.poly([(Xi,Yi-S),(Xi+d,Yi-S-d*.7),(Xi+S+d,Yi-S-d*.7),(Xi+S,Yi-S)],'#f0fbff',g); x.rect(Xi,Yi-S,S,S,'#c6e8f8',g)
            for i in range(6): x.line(Xi+S*(.08+.13*i),Yi-S*.92,Xi+S*(.02+.13*i),Yi-S*(.78-.05*(i%3)),'#ffffff',5,.7*g)
            human(x,Xi-42,Yi,1.78*33,a=g); x.text('1,000 tons of ice',1080,300,64,'#d8f4ff',sg(t,b[6]+L*.60,.4),'l','b',sh=1); x.text('every day, at full power',1082,352,40,'txt',sg(t,b[6]+L*.80,.4),'l','sb',sh=1); x.text('33 ft',Xi+S/2,Yi-S/2+20,56,'ink',sg(g,.9,.1),'c','an')
        grp(x,a,f)
    a=sg(t,b[7]-.05,.45)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x,.05); L=q[7][1]-b[7]; sh=ss((t-b[7]-.5)/1.6); gr=ss((t-b[7]-L*.40)/(L*.30)); one=ss((t-b[7]-L*.76)/.9); X0,Y0=130,240; cw,ch=176,150; g0=mix(3,17,sh); nx,ny=6,4; WW,HH=nx*cw,ny*ch
            x.rect(X0,Y0,WW,HH,'#16222c'); 
            if gr>0:
                n=0
                for i in range(1,nx): p=cl(gr*1.5-i*.08); x.rect(X0+i*cw-g0/2,Y0+HH-HH*p,g0,HH*p,'good')
                for j in range(1,ny): p=cl(gr*1.5-.25-j*.06); x.rect(X0,Y0+j*ch-g0/2,WW*p,g0,'good')
            for i in range(nx):
                for j in range(ny):
                    X1,Y1=X0+i*cw+g0/2,Y0+j*ch+g0/2; x.rect(X1,Y1,cw-g0,ch-g0,'cut'); x.hatch([(X1,Y1),(X1+cw-g0,Y1),(X1+cw-g0,Y1+ch-g0),(X1,Y1+ch-g0)],gap=13,a=.5)
            if one>0: x.rect(X0,Y0,WW,HH,'cut',one); x.hatch([(X0,Y0),(X0+WW,Y0),(X0+WW,Y0+HH),(X0,Y0+HH)],gap=13,a=.5*one); x.rect(X0,Y0,WW,HH,None,stroke='good',lw=7,sa=one)
            x.text('Columns, seen from above',X0,Y0-26,32,'mut',1,'l','sb'); XX=1240; x.text('They shrink:',XX,310,52,'txt',sg(t,b[7]+.6,.4),'l','b',sh=1); x.text('gaps open up',XX,370,52,'steel',sg(t,b[7]+1.,.4),'l','b',sh=1); x.text('Grout fills them',XX,480,52,'good',sg(t,b[7]+L*.42,.4),'l','b',sh=1); x.text('≈ 215 columns,',XX,620,56,'txt',sg(t,b[7]+L*.74,.4),'l','b',sh=1); x.text('1 STONE',XX,752,124,'cut',one,'l','an',sh=1); note(x,'Gaps greatly exaggerated')
        grp(x,a,f)
    if t>b[3]+.2: gauge(x,(0,HD) if t>b[6] else (0,mix(34,84,cl((t-b[3])/(b[4]-b[3])))),sg(t,b[3]+.2,.4),txt='Columns')

# 9 ---------------------------------------------------------------
def bucket(x,X,Y,s,full=1.,open_=0.,a=1.):
    """bottom-dump bucket, X center, Y bottom, s px per meter"""
    w,h=1.25*s,2.5*s; x.poly([(X-w,Y-h),(X+w,Y-h),(X+w*.86,Y-.35*s),(X-w*.86,Y-.35*s)],'#c9d3d6',a,stroke='ink',w=max(1.5,.04*s)); 
    for f in (.18,.62): x.rect(X-w*1.03,Y-h*(1-f)-.06*s,w*2.06,.14*s,'#8fa3ab',a)
    if full>0: x.poly([(X-w*.92,Y-h),(X-w*.4,Y-h-.34*s*full),(X+w*.35,Y-h-.30*s*full),(X+w*.92,Y-h)],'cut',a)
    for sd in (-1,1): o=open_*.62*s; x.poly([(X+sd*w*.86,Y-.36*s),(X+sd*(w*.05+o*1.25),Y-.36*s+o*.35),(X+sd*(w*.05+o*1.25),Y-.18*s+o*.55),(X+sd*w*.86,Y-.16*s)],'steel',a)
    x.line(X-w*.8,Y-h,X,Y-h-1.3*s,'#e9dcc6',max(2,.09*s),a); x.line(X+w*.8,Y-h,X,Y-h-1.3*s,'#e9dcc6',max(2,.09*s),a); x.circ(X,Y-h-1.3*s,.16*s,'steel',a)
def cableway(x,cam,y,u,z,a=1.,s=1.,span=300,zt=318):
    """cable from rim to rim with a carriage at x=u and a bucket hanging at height z"""
    sagz=lambda v:zt-16*(1-(v/span)**2); P=[cam.p1(v,y,sagz(v)) for v in np.linspace(-span,span,30)]; pline(x,P,'#2a2f33',5,.55*a); pline(x,P,'#f1e6cf',3,a)
    for sd in (-1,1): A,B=cam.p1(sd*span,y,zt-14),cam.p1(sd*span,y,zt+22); x.line(*A,*B,'steel',7,a)
    A,B=cam.p1(u,y,sagz(u)),cam.p1(u,y,z); k=cam.sc((u,y,z)); x.rect(A[0]-3.2*k,A[1]-1.2*k,6.4*k,2.6*k,'steel',a); x.line(*A,B[0],B[1]-3.6*k*s,'#f1e6cf',2.5,a); bucket(x,B[0],B[1],k*1.5*s,a=a)
def buckets(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; pitk=dict(up=None,dry=(-340,130,0),tw=False,cof=1.)
    if t<b[1]+.35:
        cam=Keys3([(0,0,-80,110,-10,30,860,960,540),(b[0]+3.2,0,-66,50,-3,36,400,960,560),(b[1]+.35,0,-66,40,0,38,360,960,560)])(t); dn=ss((t-b[0]-.1)/3.0); scene3(x,cam,t,h=0,**pitk); 
        X0,Y0=0,-60; g=ss((t-b[0]-3.1)/.7)
        if g>0: P=[cam.p1(X0+i*9*g,Y0+j*9*g,1.5) for i,j in ((-1,-1),(1,-1),(1,1),(-1,1))]; x.poly(P,'cut',1,stroke='txt',w=2)
        cableway(x,cam,-60,mix(-170,0,ss(dn*1.8)),mix(282,6,ss(dn*1.35-.35)),1,4.6); x.text('JUNE 6, 1933',120,270,110,'txt',sg(t,b[0]+.6,.4),'l','an',sh=1); x.text('the first bucket',124,326,46,'cut',sg(t,b[0]+1.3,.4),'l','b',sh=1)
    a=sg(t,b[1]-.05,.4)*(t<b[2]+.4)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x,.05); L=q[1][1]-b[1]; up=ss((t-b[1]-L*.72)/1.6); s=150; X,Y=560,800-760*up; sw=0; x.line(X,-10,X,Y-3.8*s,'#e9dcc6',9); x.rect(0,806,W,H,'#3f3431'); bucket(x,X,Y,s); c.save(); w,h=1.25*s,2.5*s; c.move_to(X-w*.9,Y-h+6); c.line_to(X+w*.9,Y-h+6); c.line_to(X+w*.78,Y-.44*s); c.line_to(X-w*.78,Y-.44*s); c.close_path(); c.clip(); x.rect(X-w,Y-h,2*w,h,'cut'); r=np.random.default_rng(5)
            for i in range(90): px,py=X-w+r.random()*2*w,Y-h+r.random()*h; z=8+17*r.random(); x.poly([(px-z,py),(px-z*.2,py-z*.8),(px+z*.8,py-z*.4),(px+z*.6,py+z*.6),(px-z*.5,py+z*.7)],('#e08a6a','#a83c25','#ffb09a','#8d6a4c')[i%4],.9)
            c.restore(); human(x,960,806,1.78*s,a=1-sg(t,b[1]+L*.8,.4)*.0); x.lab(X+w*.7,Y-h*.55,1130,330,'A very dry mix',sg(t,b[1]+.5,.5),size=62) if up<.02 else x.text('A very dry mix',1130,330,62,'txt',1,'l','sb',sh=1)
            k=sg(t,b[1]+L*.42,.4); cx,cy,R=1210,560,82; x.circ(cx,cy,R,'#0b1722',.8*k,stroke='txt',w=5); f0=cl((t-b[1]-L*.42)/1.8); c.new_path(); c.move_to(cx,cy); c.arc(cx,cy,R-9,-math.pi/2,-math.pi/2+2*math.pi*.8*f0); c.close_path(); x.col('cut',k); c.fill(); x.line(cx,cy,cx+(R-14)*math.sin(2*math.pi*.8*f0),cy-(R-14)*math.cos(2*math.pi*.8*f0),'txt',6,k); x.text('Place it fast',1330,582,56,'txt',k,'l','b',sh=1); x.text('So it had to fly',1130,752,62,'steel',sg(t,b[1]+L*.78,.35),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[2]-.05,.4)*(t<b[3]+.4)
    if a>0:
        L=q[2][1]-b[2]; cam=Keys3([(b[2]-.2,0,-70,150,-16,20,860,960,560),(b[3]+.4,0,-70,150,6,19,780,960,560)])(t); lv=96
        def f():
            scene3(x,cam,t,bl=lv,**pitk); 
            for i,(y,ph) in enumerate(((20,.1),(-35,.55),(-90,.3))):
                p=((t-b[2])*.17+ph)%1; u=mix(-230,-10+i*30,ss(p*2.6)) if p<.7 else mix(-10+i*30,-230,ss((p-.72)/.26)); z=mix(292,lv+18,ss((p-.30)/.30)) if p<.62 else mix(lv+18,292,ss((p-.62)/.1)); cableway(x,cam,y,u,z,1,3.2)
            p=cam.p1(90,-35,304); x.lab(p[0],p[1],1180,350,'Steel cables, rim to rim',sg(t,b[2]+.6,.5),size=46); k=sg(t,b[2]+L*.55,.4); x.text('8 cubic yards',110,440,96,'steel',k,'l','an',sh=1); x.text('in every bucket',114,494,42,'txt',k,'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[3]-.05,.4)*(t<b[4]+.4)
    if a>0:
        def f():
            paint(x,sky('dusk',1000)); L=q[3][1]-b[3]; s=66; X0,X1=250,1500; Yb=800; op=ss((t-b[3]-.35)/.6); em=ss((t-b[3]-.7)/1.5); sp=ss((t-b[3]-1.3)/(L*.62)); hh=9
            for i in range(4): x.conc(X0,Yb+i*1.524*s*1.0,X1-X0,1.524*s,gap=14)
            for X in (X0-26,X1): x.rect(X,Yb-1.75*s,26,1.75*s+60,'#d8b98a'); [x.rect(X-6 if X<X0 else X+20,Yb-1.5*s+j*52,12,14,'#8fa3ab') for j in range(3)]
            hmax=1.25*s*(1-.0); P=[]; mid=875
            for i in range(41): X=mix(X0,X1,i/40); d=abs(X-mid)/(X1-X0)*2; pile=max(0,1-(d/ (.22+.9*sp))**2)*mix(150,0,sp); lay=34*sp; P.append((X,Yb-(lay+pile)*em-0))
            x.poly([(X0,Yb)]+P+[(X1,Yb)],'#ff8a66',stroke='txt',w=2,sa=.6); yb=Yb-280-90*op*0-330*ss((t-b[3]-L*.62)/1.4); x.line(mid,-10,mid,yb-3.8*s,'#e9dcc6',6); bucket(x,mid,yb,s,full=1-em,open_=op)
            if op>.3 and em<1: x.poly([(mid-34,yb),(mid+34,yb),(mid+54,Yb-120*em),(mid-54,Yb-120*em)],'cut'); [x.circ(mid-40+(i*37%80),mix(yb,Yb-60,(t*1.9+i*.17)%1),7,'#ffb09a') for i in range(9)]
            for i,X in enumerate((330,470,610,740,1030,1180,1330)):
                sd=1 if X<mid else -1; X+=8*math.sin(t*3+i*1.4)+sd*26*sp; yy=Yb-34*sp*em; hh=1.78*s; u=hh/7.6
                if i%3==1: x.rect(X+sd*u*1.4-7,yy-u*4.5,14,u*4.6+4*math.sin(t*40+i),'#c9d3d6'); x.rect(X+sd*u*1.4-11,yy-u*1.2+4*math.sin(t*40+i),22,u*1.7,'cut'); x.line(X+sd*u*1.4,yy-u*4.5,X+sd*u*3.5,yy-u*5.6,'mut',4)
                else: x.line(X+sd*u*.6,yy-u*4.8,X+sd*u*3.6,yy-u*(.7+.5*math.sin(t*4+i)),'#d8b98a',7); x.poly([(X+sd*u*3.3,yy-u*1.0),(X+sd*u*4.5,yy-u*.5),(X+sd*u*4.1,yy+u*.1),(X+sd*u*3.1,yy-u*.3)],'#c9d3d6')
                human(x,X,yy,hh)
            x.text('7 men, one bucket',120,250,80,'txt',sg(t,b[3]+L*.30,.4),'l','an',sh=1); x.text('Shovels and vibrators',124,304,44,'steel',sg(t,b[3]+L*.62,.4),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.05,.4)*(t<b[5]+.4)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x,.06); u=t-b[4]-.3; T=1.35; n=max(0,int(u//T)); p=cl((u-n*T)/T) if u>0 else 0; cx,cy,R=560,520,268; x.circ(cx,cy,R,'#0b1722',.85,stroke='mut',w=5)
            for i in range(78): an=i/78*2*math.pi; r0=R-(34 if i%13==0 else 20); x.line(cx+r0*math.sin(an),cy-r0*math.cos(an),cx+(R-9)*math.sin(an),cy-(R-9)*math.cos(an),'txt' if i%13==0 else 'mut',5 if i%13==0 else 2.5)
            c.new_path(); c.arc(cx,cy,R-56,-math.pi/2,-math.pi/2+2*math.pi*max(.001,p)); x.col('cut'); c.set_line_width(26); c.stroke(); an=p*2*math.pi; x.line(cx,cy,cx+(R-66)*math.sin(an),cy-(R-66)*math.cos(an),'txt',8); x.text(f'{78*p:.0f}',cx,cy+72,150,'txt',1,'c','an',sh=1); x.text('seconds',cx,cy+122,40,'mut',1,'c','sb',sh=1)
            x.line(930,232,1690,250,'#f1e6cf',5); x.rect(1000,770,640,46,'cut'); x.hatch([(1000,770),(1640,770),(1640,816),(1000,816)],a=.5)
            for m in range(n+1):
                v=u-m*T
                if v<0 or v>2*T: continue
                X=mix(900,1320,ss(v/T/.62)) if v<T else mix(1320,1760,ss((v-T)/T)); z=mix(462,640,ss((v/T-.62)/.36)) if v<T else mix(640,462,ss((v-T)/T/.4)); x.rect(X-30,mix(232,250,(X-930)/760)-12,60,24,'steel'); x.line(X,244,X,z-190,'#f1e6cf',4); bucket(x,X,z,52,full=1 if v<T else 0,open_=0 if v<T else 1-cl((v-T)/T/.3))
            y=770-min(4,n)*17
            for m in range(min(4,n)): x.rect(1000,770-(m+1)*17,640,16,'#ff8a66')
            x.text('A new bucket every 78 seconds',930,184,46,'txt',sg(t,b[4]+.5,.4),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[5]-.05,.4)*(t<b[6]+.4)
    if a>0:
        def f():
            paint(x,sky('flat')); grid(x,.05); L=q[5][1]-b[5]; s=205; Yb=760; k=ss((t-b[5]-L*.36)/1.4); lay=.152*s*k; x.conc(90,Yb,1130,300,gap=16); x.rect(90,Yb-lay,1130,lay,'#ff9a78'); x.line(90,Yb-lay,1220,Yb-lay,'txt',3); 
            for i,X in enumerate((200,510,820)): human(x,X,Yb-lay*.0-(lay if i!=1 else 0)*0,1.78*s if i==1 else 1.78*s)
            x.rect(90,Yb-lay,1130,lay,'#ff9a78',.93); x.line(90,Yb-lay,1220,Yb-lay,'txt',3)
            x.line(1250,Yb,1250,Yb-.152*s,'steel',7,sg(k,.5,.5)); x.line(1238,Yb,1262,Yb,'steel',5,sg(k,.5,.5)); x.line(1238,Yb-.152*s,1262,Yb-.152*s,'steel',5,sg(k,.5,.5)); x.text('2 to 6 inches',1284,Yb-24,60,'steel',sg(t,b[5]+L*.52,.4),'l','an',sh=1); x.text('per bucket',1286,Yb+22,38,'txt',sg(t,b[5]+L*.56,.4),'l','b',sh=1)
            z=sg(t,b[5]+.9,.4); x.text('Bodies in the concrete?',1010,250,54,'txt',sg(t,b[5]+.3,.3),'l','b',sh=1); x.text('MYTH',1010,390,150,'cut',z,'l','an',sh=1); 
            k2=sg(t,b[5]+L*.80,.4); 
            for i,X in enumerate((200,510,820)): x.line(X,Yb-1.62*s,X+(170 if i<1 else 210 if i>1 else 90),Yb-30,'steel',2.5,.5*k2,dash=[9,9])
            x.text('a whole crew watching',1010,456,42,'mut',k2,'l','sb',sh=1)
        grp(x,a,f)
    a=sg(t,b[6]-.05,.4)
    if a>0:
        L=q[6][1]-b[6]; cam=Keys3([(b[6]-.2,0,-80,100,10,30,760,1060,560),(D,0,-60,130,-9,20,840,1060,540)])(t); lv=mix(100,HD+4,ss((t-b[6])/(L*.62)))
        def f():
            if lv<HD: scene3(x,cam,t,bl=lv,**pitk)
            else: scene3(x,cam,t,h=HD,house=False,crest=True,**pitk)
            if lv<HD-3: 
                for i,y in enumerate((-10,-80)): p=((t-b[6])*.5+i*.5)%1; cableway(x,cam,y,mix(-240,20-i*50,ss(p*2)),mix(300,lv+18,ss(p*2-1)),1-sg(lv,HD-20,17),3.)
            x.text('MAY 29, 1935',110,250,96,'txt',sg(t,b[6]+.9,.4),'l','an',sh=1); x.text('the last bucket',114,302,44,'cut',sg(t,b[6]+1.3,.4),'l','b',sh=1); k=sg(t,b[6]+L*.46,.4); x.text(f'{3.25*eo((t-b[6]-L*.46)/1.8):.2f} million'.replace('3.25','3.25'),110,470,84,'steel',k,'l','an',sh=1); x.text('cubic yards of concrete',114,520,40,'txt',k,'l','b',sh=1); x.text('in under two years',114,612,46,'good',sg(t,b[6]+L*.84,.4),'l','b',sh=1)
        grp(x,a,f)
    lv=2 if t<b[1] else 96 if t<b[6] else min(HD,mix(100,HD+4,ss((t-b[6])/((q[6][1]-b[6])*.62)))); gauge(x,lv)

# 10 --------------------------------------------------------------
def people(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; paint(x,sky('somb'))
    a=1-sg(t,b[1]-.2,.4)
    if a>0:
        def f():
            L=q[0][1]-b[0]; n=int(210*eo((t-b[0]-.3)/2.4)); pk=ss((t-b[0]-L*.62)/1.4)
            for i in range(n): r,j=divmod(i,30); on=(i%4==1) and i//4<int(52*pk+.01); human(x,122+j*53,428+r*62,52,'steel' if on else 'txt',.95 if on else mix(.9,.42,pk))
            x.text(f'{int(21000*eo((t-b[0]-.3)/2.2)):,} people',118,250,130,'txt',1-.5*pk,'l','an'); x.text('5,218 at once',900,250,84,'steel',pk,'l','an'); x.text('June 1934, the peak',904,300,36,'mut',pk,'l','sb'); x.text('Each figure is 100 people',118,872-6,28,'mut',sg(t,b[0]+1.2,.4),'l','m')
        grp(x,a,f)
    a=win(t,b[1]-.2,b[2]+.2,.4)
    if a>0:
        def f():
            L=q[1][1]-b[1]; g=C.RadialGradient(1480,250,20,1480,250,560); g.add_color_stop_rgba(0,*hx('#ffb347'),.75); g.add_color_stop_rgba(1,*hx('#ff7a35'),0); c.set_source(g); c.rectangle(0,0,W,H); c.fill(); x.circ(1480,250,84+4*math.sin(t*3),'#ffd98a')
            for i in range(16): k=sg(t,b[1]+.1+i*.05,.3); fall=sg(t,b[1]+L*.60+i*.10,.4) if i<14 else 0; human(x,150+i*98,760,150,mixc(PAL['txt'],PAL['cut'],fall),k*(1 if i<14 else .35))
            k=sg(t,b[1]+L*.60,.4); x.text('14 deaths from the heat',120,330,96,'cut',k,'l','an',sh=1); x.text('by August 1931, almost two years before the first bucket of concrete',124,386,36,'mut',sg(t,b[1]+L*.72,.4),'l','sb',sh=1); x.line(100,764,1690,764,'mut',3,.6)
        grp(x,a,f)
    a=win(t,b[2]-.2,b[4]+.2,.4)
    if a>0:
        def f():
            L,L3=q[2][1]-b[2],q[3][1]-b[3]; no=sg(t,b[3]+.3,.35)
            for i in range(13): k=sg(t,b[2]+.1+i*.05,.3); y=4*math.sin(t*3+i); human(x,1010+(i%7)*92+(46 if i>6 else 0),(660 if i>6 else 800)+y,150 if i<7 else 130,'txt',k*(.95 if i<7 else .6)); 
            x.text('STRIKE',120,280,130,'cut',sg(t,b[2]+.3,.4),'l','an',sh=1); x.text('August 1931',480,276,40,'mut',sg(t,b[2]+.5,.4),'l','sb')
            for i,(s0,st) in enumerate((('Clean, cold water',.46),('Safer dynamite storage',.74))):
                k=sg(t,b[2]+L*st,.35); y=390+i*118; x.rect(120,y-46,54,54,None,stroke='txt',lw=4,sa=k,r=6); x.text(s0,200,y,56,'txt',k*(1-.45*no),'l','b')
                if no>0: x.line(130,y-36,130+34*no,y-36+34*no,'cut',9); x.line(164,y-36,164-34*no,y-36+34*no,'cut',9)
            x.text('Refused',120,650,90,'cut',no,'l','an',sh=1); g=(t-b[3]-L3*.42)/(L3*.34)*6
            for i in range(6): k=sg(t,b[3]+L3*.36,.4); on=i<g; x.rect(124+i*96,700,84,84,'cut' if on else '#26323a',k*(.9 if on else 1),r=8); x.text(str(i+1),166+i*96,757,42,'ink' if on else 'mut',k,'c','b')
            x.text('6 days, then it was over',124,836,40,'mut',sg(t,b[3]+L3*.72,.4),'l','sb')
        grp(x,a,f)
    a=win(t,b[4]-.2,b[5]+.2,.4)
    if a>0:
        def f():
            L=q[4][1]-b[4]; two=sg(t,b[4]+L*.36,.5); n=int(167*eo((t-b[4]-.1)/1.6))
            for i in range(n): r,j=divmod(i,28); on=i==64; k=two*on; human(x,124+j*57,430+r*72,58+14*k,mixc(PAL['txt'],PAL['steel'],k),mix(.42,1,k)); x.rect(124+j*57-30,430+r*72-74-10,60,92,None,stroke='steel',lw=4,sa=k,r=8) if on and k>0 else 0
            u=1-two; x.text('First year: 0 Black workers hired',120,262,78,'txt',u*sg(t,b[4]+.5,.4),'l','an'); x.text('Later: 24 in a workforce of 4,000',120,262,78,'steel',two,'l','an'); x.text('Each figure is 24 people',120,322,30,'mut',two,'l','m'); k=sg(t,b[4]+L*.68,.45)
            if k>0: panel(x,300,470,1110,250,.97,k); x.rect(300,470,12,250,'cut',k); x.text('BOULDER CITY, NEVADA',350,540,36,'mut',k,'l','sb'); x.text('Built for the workers.',350,610,58,'txt',k,'l','b'); x.text('Closed to Black residents.',350,680,58,'cut',sg(t,b[4]+L*.78,.4),'l','b')
        grp(x,a,f)
    a=sg(t,b[5]-.2,.4)
    if a>0:
        def f():
            L=q[5][1]-b[5]; L6=q[6][1]-b[6]; m=sg(t,b[6]-.1,.6); n=int(96*eo((t-b[5]-.3)/1.8))
            for i in range(n): r,j=divmod(i,16); human(x,150+j*50,392+r*82,68,'txt',.95)
            x.text(f'{n}',118,290,150,'txt',1,'l','an'); x.text('official deaths, all from',300,240,40,'txt',sg(t,b[5]+.9,.4),'l','sb'); x.text('accidents at the site',300,288,40,'txt',sg(t,b[5]+L*.6,.4),'l','sb')
            if m>0:
                x.line(985,190,985,850,'mut',3,.7*m); x.text('Not in that number',1030,240,46,'cut',m,'l','b')
                for i,(s0,st) in enumerate((('Heat',.10),('Pneumonia',.26),('Hurt here, died elsewhere',.52))):
                    k=sg(t,b[6]+L6*st,.4); y=370+i*170; x.text(s0,1030,y-44,40,'txt',k,'l','b')
                    for j in range(11): xx=1048+j*56; c.push_group(); human(x,xx,y+74,78,'mut',1,helmet=False); c.pop_group_to_source(); c.paint_with_alpha(.30*k*sg(t,b[6]+L6*st+j*.04,.3)); x.text('?',xx,y+42,34,'cut',k*.9*sg(t,b[6]+L6*st+j*.04,.3),'c','b')
        grp(x,a,f)

# 11 --------------------------------------------------------------
PEN=smooth([(-80,112),(-80,82),(-66,62),(-30,57),(60,55),(150,54)],70)
def tower2(x,X,Y,uc=-80.,open_=1.,a=1.,cutk=1.):
    """intake tower in section: wall, inner barrel, two gate levels"""
    s=abs(X(1)-X(0)); z0,z1=101.,221.; ro=lambda z:mix(12.5,9.6,(z-z0)/(z1-z0)); ri=4.5
    x.poly([(X(uc-ro(z0)),Y(z0)),(X(uc+ro(z0)),Y(z0)),(X(uc+ro(z1)),Y(z1)),(X(uc-ro(z1)),Y(z1))],'cut',a); x.hatch([(X(uc-ro(z0)),Y(z0)),(X(uc+ro(z0)),Y(z0)),(X(uc+ro(z1)),Y(z1)),(X(uc-ro(z1)),Y(z1))],gap=11,a=.5*a); x.rect(X(uc-ri),Y(z1),2*ri*s,Y(z0-3)-Y(z1),'#12324a',a)
    for zg in (106,158):
        for sd in (-1,1): r0=ro(zg); xa,xb=sorted((X(uc+sd*ri),X(uc+sd*(r0+1)))); x.rect(xa,Y(zg+7),xb-xa,7*s,'#12324a',a); g=X(uc+sd*(ri+.8)); x.rect(g-1.1*s,Y(zg+7+open_*8),2.2*s,8*s,'steel',a)
    x.rect(X(uc-11.5),Y(z1+2.5),23*s,2.5*s,'#f3e5cc',a); x.rect(X(uc-6.5),Y(z1+13),13*s,10.5*s,'#f3e5cc',a); x.poly([(X(uc-7.5),Y(z1+13)),(X(uc+7.5),Y(z1+13)),(X(uc),Y(z1+17))],'#dccbb0',a)
def unit(x,X,Y,s,t,run=1.,a=1.):
    """turbine and generator in section; Y is the generator floor, s px per meter"""
    w=t*7*run; x.rect(X-6.2*s,Y-3.2*s,12.4*s,3.2*s,'steel',a,r=.5*s); x.rect(X-5.2*s,Y-4.*s,10.4*s,.8*s,'#c99a35',a,r=.3*s)
    for i in range(7): u=math.sin(w+i*math.pi/3.5); x.rect(X+u*5.2*s-.32*s,Y-2.8*s,.64*s,2.4*s,'ink',a*(.55 if math.cos(w+i*math.pi/3.5)>0 else .16))
    x.rect(X-.55*s,Y,1.1*s,6.2*s,'#e9eef0',a); [x.line(X-.55*s,Y+(.6+((i*1.2+w*.5)%6))*s,X+.55*s,Y+(.2+((i*1.2+w*.5)%6))*s,'#7d8f97',max(1.5,.12*s),a) for i in range(5)]
    for sd in (-1,1): x.circ(X+sd*4.6*s,Y+7.6*s,1.55*s,'#3f9fdc',a,stroke='#c9d3d6',w=.42*s)
    x.poly([(X-2.9*s,Y+6.6*s),(X+2.9*s,Y+6.6*s),(X+2.1*s,Y+9.3*s),(X-2.1*s,Y+9.3*s)],'#8fa3ab',a)
    for i in range(6): u=math.sin(w+i*math.pi/3); x.line(X+u*2.6*s,Y+6.7*s,X+math.sin(w+i*math.pi/3+.5)*1.9*s,Y+9.2*s,'ink',max(2,.22*s),a*(.8 if math.cos(w+i*math.pi/3)>0 else .25))
def water(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[2]+.4:
        cam=Keys3([(0,0,-60,120,-4,23,980,960,560),(b[1]-.1,0,-60,110,-14,28,800,960,560),(b[2]+.4,0,-50,105,8,33,760,960,540)])(t); scene3(x,cam,t); L=q[1][1]-b[1]
        k0=win(t,b[1]+.15,b[1]+L*.42,.3); P=[cam.p1(0,40,150),cam.p1(0,-60,130),cam.p1(0,-150,90)]; pline(x,P,'cut',12,k0); m=P[1]; x.line(m[0]-55,m[1]-55,m[0]+55,m[1]+55,'cut',18,k0); x.line(m[0]+55,m[1]-55,m[0]-55,m[1]+55,'cut',18,k0)
        g=ss((t-b[1]-L*.40)/1.7)
        if g>0:
            for sd in (-1,1):
                for y0,l in ((48,128),(112,156)): p=smooth([(sd*72,y0,120),(sd*(l-4),y0-34,82),(sd*l,-40,62),(sd*(l-6),-130,56),(sd*64,-215-(30 if y0>50 else 0),56)],40); pp=[cam.p1(*v) for v in p]; pline(x,part(pp,g),'ink',24,.55); pline(x,part(pp,g),'#3f9fdc',15,.95); dashes(x,part(pp,g),t,'#e8f8ff',4,1,sp=200)
            x.text('Around the dam, inside the rock',960,250,56,'#cfeaf6',sg(t,b[1]+L*.55,.4),'c','b',sh=1)
    s0=2.75; X0,Yb=560,800; a=sg(t,b[2]-.05,.45)*(t<b[5]+.4)
    if a>0:
        z1=sg(t,b[4]-.3,1.8); z2=1-sg(t,b[3]-.4,1.6); s=mix(mix(2.75,4.1,z2),9.,z1); cx=mix(mix(640,960,z2),-520,z1); cy=mix(mix(806,1056,z2),1130,z1); 
        def f():
            X=lambda u:cx+u*s; Y=lambda z:cy-z*s; paint(x,sky('dusk',int(cl(Y(60),500,1080)))); L3=q[3][1]-b[3]; op=ss((t-b[3]-.2)/1.); fl=ss((t-b[3]-L3*.28)/2.4)
            x.rect(-5,Y(ZLK),X(-20)+5,Y(60)-Y(ZLK),'#2f7fb4'); x.line(-5,Y(ZLK),X(-28),Y(ZLK),'#cfeaf6',3); gp=[(-600,70),(-190,84),(-110,97),(-60,100),(-44,150),(-32,205),(-22,238),(0,250),(28,240),(60,200),(95,150),(112,112),(118,80),(118,44),(176,44),(176,37),(620,35)]; G=[(X(u),Y(z)) for u,z in gp]; x.poly(G+[(X(620),H+900),(X(-600),H+900)],'#62493b'); rocktex(x,X,Y,-250,115,-60,215,110,5,.3); x.poly(G,None,stroke='#f3d9a8',w=4,close=False); x.rect(X(176),Y(ZW),W,Y(35)-Y(ZW),'#3f87a5')
            gh=[(X(u),Y(z)) for u,z in secpts()]; c.set_dash([14,10]); x.poly(gh,'cut',.10,stroke='cut',w=3,sa=.55*(1-z1)*(1-z2)); c.set_dash([]); x.text('the dam, just behind',X(26),Y(20),30,'#ffa38c',.9*(1-z1)*(1-z2)*sg(t,b[3]+.4),'l','sb',sh=1)
            P=[(X(u),Y(z)) for u,z in PEN]; pline(x,P,'#1c262d',13*s,1,False); pline(x,P,'#c9d3d6',10.6*s,1,False); pline(x,P,'#12222e',9.1*s,1,False); 
            tower2(x,X,Y,open_=op)
            if fl>0:
                top=min(ZLK,221); x.rect(X(-84.5),Y(top),9*s,Y(98)-Y(top),'#3f9fdc',cl(fl*2)); pl=part(P,fl); pline(x,pl,'#3f9fdc',9.1*s,1,False); [dashes(x,[(px,py+o*s) for px,py in pl],t+o,'#e8f8ff',3.5,.8,sp=230) for o in (-2.2,.6,3)]
                for zg in (109,161): [dashes(x,[(X(-80+sd*38),Y(zg)),(X(-80+sd*6),Y(zg))],t,'#e8f8ff',4,.9*op,on=16,off=16) for sd in (-1,1)]
            # power house with one unit
            x.poly([(X(118),Y(44)),(X(176),Y(44)),(X(176),Y(78)),(X(118),Y(78))],'inner',1,stroke='txt',w=3); x.rect(X(114),Y(81),66*s,3*s,'#dccbb0'); br=ss((t-b[4]-.7)/1.2) if t>b[4] else ss((fl-.7)/.3)
            for i,uu in enumerate((132,146,160)): 
                y0=Y(54); pline(x,[(X(uu),y0+3*s),(X(uu),Y(44))],'#1c262d',5.6*s,1,False); pline(x,part([(X(uu),y0),(X(uu),Y(46))],br),'#3f9fdc',3.96*s,1,False); unit(x,X(uu),Y(62.5),s*.86,t+i,1 if br>.9 else 0)
            x.rect(X(118),Y(44),58*s,3*s,'#dccbb0')
            k=win(t,b[2]+.3,b[3]-.1,.4)
            if k>0: x.dim(X(-104),Y(101),X(-104),Y(221.4),'',sg(t,b[2]+1.2,.8),a=k); x.text('395 ft',X(-104)-22,Y(168),90,'txt',k*sg(t,b[2]+1.6,.4),'r','an',sh=1); x.lab(X(-68),Y(186),1130,330,'Intake tower, cut open',sg(t,b[2]+.5,.5),size=50,a=k,sub='there are four of them'); human(x,X(-62),Y(100),1.78*s,a=k)
            k=win(t,b[3]+.1,b[4]-.2,.4); x.lab(X(-90),Y(166),110,300,'Gates open',sg(t,b[3]+.4,.4),size=50,a=k,col='steel'); u=0; x.lab(X(20),Y(56),1010,300,'Steel pipe, 30 ft wide',sg(t,b[3]+L3*.62,.5),size=50,a=k,col='#bfe6f5')
            k=win(t,b[4]+.7,b[5]+.3,.4); x.lab(X(132),Y(50),300,330,'13 ft wide',sg(t,b[4]+1.2,.5),size=56,a=k,col='#bfe6f5'); x.lab(X(160),Y(66),1130,250,'Turbine and generator',sg(t,b[4]+3.2,.5),size=50,a=k,col='steel'); x.text('30 ft wide',X(86),Y(62.5),44,'txt',k,'c','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[5]-.05,.4)*(t<b[6]+.4)
    if a>0:
        def f():
            L=q[5][1]-b[5]; paint(x,sky('flat')); grid(x,.05); s=37.; X,Y=640,342; x.rect(150,Y+0,980,26,'#dccbb0'); x.rect(150,Y+26,980,560,'#4d3b34'); rocktex(x,lambda u:u*10,lambda z:H-z*10,16,112,20,70,40,5,.3); x.rect(X-2.4*s,Y+26,4.8*s,5.9*s,'#141e27'); x.poly([(X-6.4*s,Y+5.9*s),(X+6.4*s,Y+5.9*s),(X+6.4*s,Y+9.4*s),(X+2.6*s,Y+10.*s),(X+3.4*s,Y+14.4*s),(X-3.4*s,Y+14.4*s),(X-2.6*s,Y+10.*s),(X-6.4*s,Y+9.4*s)],'#141e27'); sp=ss((t-b[5]-.1)/1.2)
            for j in range(5): f0=(t*.8+j*.2)%1; [x.arrow(X+sd*mix(4.4,2.7,f0)*s,Y+7.6*s,X+sd*(mix(4.4,2.7,f0)-.9)*s,Y+7.6*s,'#8fd0f5',9,1-f0) for sd in (-1,1)]; x.arrow(X-60+j*30,Y+(10.2+f0*2.6)*s,X-60+j*30,Y+(11.6+f0*2.6)*s,'#8fd0f5',8,.9*(1-f0))
            unit(x,X,Y,s,t,sp); 
            for i,(s1,s2,st,yy,col,yt) in enumerate((('1  Turbine','water spins it',.02,Y+8.*s,'#bfe6f5',730),('2  Shaft','carries the spin up',.26,Y+3.2*s,'txt',500),('3  Generator','turns the spin into power',.52,Y-1.6*s,'steel',290))): x.lab(X+(2.4 if i==0 else .6 if i==1 else 6.2)*s,yy,1210,yt,s1,sg(t,b[5]+L*st,.45),size=56,col=col,sub=s2)
            k=sg(t,b[5]+L*.76,.4)
            if k>0:
                P=[(X-5*s,Y-4*s),(X-5*s,Y-5.2*s),(150,Y-5.2*s)]; pline(x,P,'steel',7,k); [x.circ(mix(X-5*s,150,(t*.8+i/6)%1),Y-5.2*s,9,'#fff2b0',k) for i in range(6)]
        grp(x,a,f)
    a=sg(t,b[6]-.05,.4)*(t<b[7]+.4)
    if a>0:
        def f():
            L=q[6][1]-b[6]; paint(x,sky('night',900)); x.rect(0,800,W,H,'#14222e')
            for i in range(17): k=sg(t,b[6]+.1+i*.06,.3); X=128+i*94; x.rect(X-40,250,80,150,'#22394a',k,r=6); unit(x,X,318,5.4,t+i*.3,1,k); 
            x.text('17 main units',88,216,64,'steel',sg(t,b[6]+.2,.4),'l','b',sh=1); x.line(88,430,1674,430,'steel',5,sg(t,b[6]+1.2,.5)); g=cl((t-b[6]-L*.38)/(L*.40))
            for r in range(4):
                for j in range(25):
                    i=(j*4+r*7)%100; on=i<g*100; X=112+j*64; Y=588+r*70; x.rect(X-20,Y-28,40,28,'#2c4556' if not on else '#6d5a3a'); x.poly([(X-26,Y-28),(X+26,Y-28),(X,Y-50)],'#3a5766'); x.rect(X-9,Y-21,18,15,'steel' if on else '#16242f')
            x.text(f'{int(500000*eo(g)):,} homes',88,500,64,'txt',sg(t,b[6]+L*.36,.4),'l','b',sh=1); x.text('per year, says the Bureau of Reclamation. Each house is 5,000 homes.',640,494,30,'mut',sg(t,b[6]+L*.55,.4),'l','m',sh=1)
        grp(x,a,f)
    a=sg(t,b[7]-.05,.4)
    if a>0:
        def f():
            L=q[7][1]-b[7]; k=sg(t,b[7]+.3,.5); X,Y=plan(x,t,tun=(1,1,1,1),div=0,damk=1,lake=1,hl=(1,2) if k>.5 else None,tcol='#22394a',wet=(0,ss((t-b[7]-L*.42)/1.8),ss((t-b[7]-L*.42)/1.8),0)); [x.circ(X(yy),Y(xx),14,'#f3e5cc',1,stroke='ink',w=3) for xx,yy in TWR]
            for i in (1,2): p=[(X(yy),Y(v)) for v,yy in TUN[i]]; pline(x,p,'steel',24,.28*k*(.7+.3*math.sin(t*4)))
            x.text('Two of the four tunnels still work',850,250,56,'steel',sg(t,b[7]+.6,.4),'c','b',sh=1); x.text('The 30-foot steel pipes run through them',850,800,46,'#cfeaf6',sg(t,b[7]+L*.55,.4),'c','b',sh=1)
        grp(x,a,f)
    if t>b[3]: gauge(x,(48,62) if t<b[4]-.2 or t>b[7] else (48,78),sg(t,b[3],.4),txt='Pipes' if t<b[4]-.2 or t>b[7] else 'Turbines')

# 12 --------------------------------------------------------------
def spillsec(x,t,X,Y,fl=1.,sp=1.,hole=0.,gate=1.,full=1.):
    """one spillway cut lengthwise: lake, gate, trench, steep shaft, old tunnel, river"""
    c=x.c; s=abs(X(1)-X(0)); paint(x,sky('dusk',int(cl(Y(80),400,1080)))); g=[(-900,120),(-120,150),(-82,196),(-70,ZTOP),(-58,ZTOP),(-52,ZTOP-51.8),(-6,ZTOP-51.8),(0,ZTOP+16),(14,250),(110,262),(230,240),(330,196),(400,130),(440,70),(452,38),(900,36)]; G=[(X(u),Y(z)) for u,z in g]
    lv=mix(ZTOP-6,ZTOP+4.6,full); x.rect(-5,Y(lv),X(-58)+5,Y(110)-Y(lv),'#2f7fb4'); x.line(-5,Y(lv),X(-64),Y(lv),'#cfeaf6',3); x.poly(G+[(X(900),H+900),(X(-900),H+900)],'#62493b'); rocktex(x,X,Y,-60,420,-60,190,130,5,.3)
    S0=smooth([(-22,ZTOP-46),(6,150),(66,86),(92,58),(112,48),(140,45.5),(300,44),(447,43)],90); P=[(X(u),Y(z)) for u,z in S0]; pline(x,P,'cut',17.2*s,1,False); pline(x,P,'#12222e',15.2*s,1,False); x.poly(G,None,stroke='#f3d9a8',w=4,close=False); 
    x.poly([(X(-52),Y(ZTOP-51.8)),(X(-6),Y(ZTOP-51.8)),(X(0),Y(ZTOP+14)),(X(-58),Y(ZTOP))],'#12222e',.92); x.line(X(-58),Y(ZTOP),X(-52),Y(ZTOP-51.8),'cut',2.2*s); x.line(X(-52),Y(ZTOP-51.8),X(-26),Y(ZTOP-51.8),'cut',2.2*s); x.rect(X(452),Y(ZW),W*3,Y(36)-Y(ZW),'#3f87a5')
    x.poly([(X(-82),Y(196)),(X(-72),Y(ZTOP)),(X(-58),Y(ZTOP)),(X(-54),Y(196))],'cut'); x.rect(X(-66),Y(ZTOP+mix(5,0,gate)),7*s,mix(5,.6,gate)*s,'steel')
    if hole>0: e=(X(104),Y(41)); x.poly([(e[0]-19*s*hole,e[1]-3*s),(e[0]-12*s,e[1]+8*s*hole),(e[0]+1*s,e[1]+12*s*hole),(e[0]+13*s,e[1]+7*s*hole),(e[0]+17*s*hole,e[1]-1*s)],'#12222e',1,stroke='cut',w=5)
    if fl>0:
        F0=[(X(-66),Y(lv)),(X(-56),Y(ZTOP-6)),(X(-48),Y(ZTOP-26)),(X(-34),Y(ZTOP-44))]; pline(x,F0,'#3f9fdc',6*s,cl(fl*3),False); dashes(x,F0,t,'#e8f8ff',4,cl(fl*3),sp=240); lw=11*s; pl=part([(a,b0+2*s) for a,b0 in P],fl); pline(x,pl,'#3f9fdc',lw,.95,False); [dashes(x,[(a,b0+o*s) for a,b0 in pl],t+o,'#e8f8ff',4,.9,on=40,off=34,sp=560*sp) for o in (-3,.5,4)]
        r=np.random.default_rng(3); [x.circ(X(-30)+r.normal()*8*s,Y(ZTOP-44)-abs(math.sin(t*5+i))*9*s,1.1*s,'#e8f8ff',.7*cl(fl*3)) for i in range(16)]
        if fl>.97: [x.circ(X(452+((t*46+i*13)%60)),Y(ZW)-abs(math.sin(t*4+i*1.7))*5*s,1.3*s,'#e8f8ff',.8) for i in range(14)]
def spillway(x,t,q,D):
    b=[c[0] for c in q]; c=x.c
    if t<b[1]+.4:
        L=q[0][1]-b[0]; s=2.6; X=lambda u:520+u*s; Y=lambda z:770-z*s; lv=mix(188,221,ss((t-b[0]-.2)/(L*.40))); secview(x,t,X,Y,zl=lv); p=sg(t,b[0]+L*.33,.5); x.rect(X(112),Y(76),54*s,30*s,'steel',.35*p*(.6+.4*math.sin(t*5))); x.lab(X(160),Y(66),1130,500,'Power plant',p,size=54,col='steel'); ov=ss((t-b[0]-L*.68)/1.)
        if ov>0:
            P=smooth([(X(-30),Y(HD+3)),(X(10),Y(HD+4)),(X(40),Y(196)),(X(80),Y(140)),(X(112),Y(86)),(X(132),Y(78))],40); pline(x,part(P,ov),'#3f9fdc',26,.95); dashes(x,part(P,ov),t,'#e8f8ff',5,1,sp=300)
            if ov>.95: k=sg(t,b[0]+L*.80,.3); m=(X(92),Y(150)); x.line(m[0]-70,m[1]-70,m[0]+70,m[1]+70,'cut',24,k); x.line(m[0]+70,m[1]-70,m[0]-70,m[1]+70,'cut',24,k); x.text('Never over the top',1010,300,66,'cut',k,'l','b',sh=1)
        x.text('The lake keeps rising',90,Y(lv)+64,44,'txt',win(t,b[0]+.4,b[0]+L*.40,.3),'l','b',sh=1)
    a=sg(t,b[1]-.05,.4)*(t<b[2]+.4)
    if a>0:
        def f():
            L=q[1][1]-b[1]; s=10.4; X=lambda u:760+u*s; Y=lambda z:822-z*s; x.rect(0,0,W,H,'#62493b'); paint(x,sky('dusk',500)); x.rect(0,Y(54),W,H,'#62493b'); rocktex(x,X,Y,-75,92,-25,50,120,5,.3); k=ss((t-b[1]-.1)/1.2); hh=51.8*k; w=45.7/2; x.poly([(X(-w-3),Y(54)),(X(w+3),Y(54)),(X(w),Y(54-hh-.0)),(X(-w),Y(54-hh))],'#1f4557'); paint_=0
            for sd in (-1,1): x.poly([(X(sd*(w+3)),Y(54)),(X(sd*w),Y(54-hh)),(X(sd*(w+1.4)),Y(54-hh)),(X(sd*(w+4.4)),Y(54))],'cut')
            x.rect(X(-w-1.4),Y(54-hh),(2*w+2.8)*s,1.4*s,'cut'); lvw=ss((t-b[1]-L*.75)/2.6); 
            if lvw>0:
                x.rect(X(-w),Y(2.2+9*lvw),2*w*s,9*lvw*s,'#3f9fdc',.95); 
                pline(x,smooth([(X(-w+3.6),Y(54)),(X(-w+3.6)+30,Y(38)),(X(-w+3.6)+46,Y(5))],20),'#3f9fdc',84*lvw,.8,False)
                for i in range(5): fx=X(-w+.4+i*1.6); dashes(x,[(fx+0,Y(54)),(fx+30,Y(38)),(fx+46,Y(4))],t+i*.2,'#cfeaf6',9,.85*lvw,on=44,off=20,sp=420)
            x.dim(X(-w),Y(27),X(w),Y(27),'150 ft',sg(t,b[1]+L*.42,.7),size=80,off=22); x.dim(X(w+9),Y(2.2),X(w+9),Y(54),'170 ft',sg(t,b[1]+L*.66,.7),size=80,off=26); human(x,X(-w+4),Y(2.2),1.78*s,a=1-lvw); human(x,X(-w-12),Y(54),1.78*s); x.text('One on each side of the canyon',100,190,46,'txt',sg(t,b[1]+.5,.4),'l','b',sh=1)
        grp(x,a,f)
    a=sg(t,b[2]-.05,.4)*(t<b[4]+.4)
    if a>0:
        L,L3=q[2][1]-b[2],q[3][1]-b[3]; z=sg(t,b[3]+L3*.30,2.); s=mix(2.6,5.4,z); cx=mix(560,360,z); cy=mix(810,850,z); X=lambda u:cx+u*s; Y=lambda v:cy-v*s; off=ss((t-b[3]-L3*.38)/.9); hole=ss((t-b[3]-L3*.52)/.9); fl=ss((t-b[2]-.2)/(L*.62))
        def f():
            spillsec(x,t,X,Y,fl=fl if off<=0 else 0,gate=1-off,hole=hole)
            if 0<off<1: c.push_group(); spillsec(x,t,X,Y,fl=1,hole=hole); c.pop_group_to_source(); c.paint_with_alpha(1-off)
            k=win(t,b[2]+.3,b[3]-.05,.4); x.lab(X(-30),Y(ZTOP-30),110,250,'Spillway trench',sg(t,b[2]+.4,.5),size=44,a=k) if 0 else x.text('Trench',X(-28),Y(ZTOP)-22,40,'txt',k*sg(t,b[2]+.2,.4),'c','b',sh=1); x.lab(X(42),Y(112),940,470,'Steep shaft',sg(t,b[2]+L*.22,.5),size=46,a=k); x.text('Old diversion tunnel',X(250),Y(64),42,'txt',k*sg(t,b[2]+L*.46,.4),'c','b',sh=1); x.text(f'{120*eo((t-b[2]-L*.62)/1.4):.0f} mph',1120,250,130,'#bfe6f5',k*sg(t,b[2]+L*.62,.3),'l','an',sh=1)
            k=sg(t,b[3],.4); x.text('1941',1180,290,130,'txt',k,'l','an',sh=1); x.text('first time in use',1184,344,42,'steel',k,'l','b',sh=1); 
            if hole>0: xx=X(104); hw=17.07*s; x.line(xx-hw,Y(41)+15*s,xx+hw,Y(41)+15*s,'cut',5,hole); [x.line(xx+sd*hw,Y(41)+15*s-12,xx+sd*hw,Y(41)+15*s+12,'cut',5,hole) for sd in (-1,1)]; x.text('112 ft hole',xx+hw+34,Y(41)+15*s+22,76,'cut',hole,'l','an',sh=1)
        grp(x,a,f)
    a=sg(t,b[4]-.05,.4)
    if a>0:
        def f():
            L=q[4][1]-b[4]; s=2.6; X=lambda u:560+u*s; Y=lambda v:816-v*s; go=ss((t-b[4]-L*.60)/1.6); spillsec(x,t,X,Y,fl=go,gate=go,full=ss((t-b[4]-.2)/(L*.55))); g=eo((t-b[4]-.3)/(L*.58)); x0,x1=800,1600; panel(x,720,130,960,190,.88,sg(t,b[4],.4)); x.rect(x0,230,x1-x0,14,'#22394a',r=6); x.rect(x0,230,(x1-x0)*g,14,'steel',r=6); x.line(x0,212,x0,262,'txt',5); x.text('1941',x0,194,46,'txt',1,'c','b'); k=sg(g,.92,.08); x.line(x1,212,x1,262,'cut',5,k); x.text('1983',x1,194,46,'cut',k,'c','b'); x.text(f'{int(42*g)} years without a flood here',(x0+x1)/2,296,36,'txt',sg(g,.05,.1),'c','sb')
        grp(x,a,f)
    if t>b[1]: gauge(x,(ZTOP-52,ZTOP) if t<b[2] or t>b[4] else (44,ZTOP),sg(t,b[1],.4),txt='Spillway')

# 13 --------------------------------------------------------------
def tubes(x,cam,k,t,wet=0.,col='cut'):
    for i in range(4):
        p=[cam.p1(a,b,52) for a,b in TUN[i] if (V(a,b,52)-cam.pos)@cam.R[2]>30]; q=part(p,k); pline(x,q,'ink',17,.5); pline(x,q,mixc(PAL[col],PAL['water'],wet),11,.95); dashes(x,q,t,'#e8f8ff',3.5,.9*wet,sp=200)
def timeline(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; cam=Keys3([(0,0,-60,110,-16,26,1150,1140,560),(b[3],0,-70,90,-9,29,900,1160,560),(b[5],0,-60,110,-3,24,860,1180,550),(D,0,-60,115,6,20,900,1180,550)])(t)
    dr=sg(t,b[2]-.1,.9); pit=mix(ZB,0,ss((t-b[2]-1.2)/(b[3]-b[2]-1.2))); h=mix(6,120,ss((t-b[3]-.6)/(b[4]-b[3]-.4))); h=mix(h,HD+5,ss((t-b[4]-.2)/1.5)); done=t>b[4]+1.7; lk=mix(64,ZLK,ss((t-b[4]-1.9)/(b[6]-b[4]-1.)))
    if t<b[2]-.1: scene3(x,cam,t,up=ZW,h=0,tw=False); tubes(x,cam,ss((t-b[1]-.3)/(b[2]-b[1]-.6)),t)
    elif not done:
        kw=dict(up=ZW,dry=(-340,130,pit),tw=t>b[4]-.5,cof=sg(t,b[2]+.6,1.2)); 
        if dr<1: scene3(x,cam,t,up=ZW,h=0,tw=False)
        grp(x,dr,lambda: scene3(x,cam,t,h=0,**kw) if t<b[3]+.2 else scene3(x,cam,t,bl=h,**kw))
        k=1-sg(t,b[3]-.2,.5)
        if k>0: grp(x,k,lambda: tubes(x,cam,1,t,sg(t,b[2],.6)))
        if t>b[3]+.2: [cableway(x,cam,y,mix(-240,10-i*50,ss(((t*.5+i*.5)%1)*2)),mix(300,h+16,ss(((t*.5+i*.5)%1)*2-1)),1-sg(t,b[4]+1.2,.4),3.) for i,y in enumerate((-10,-80))]
    else:
        scene3(x,cam,t,up=lk,tw=True)
        k=win(t,b[5]+.3,b[7]-.1,.5)
        if k>0: [human(x,*cam.p1(float(v)+2*math.sin(t+i),float(yup(v,HD))-(3 if i%2 else 10),HD+.5),4.6*cam.sc((0,0,HD)),['txt','steel','cut'][i%3],k,helmet=False) for i,v in enumerate(np.linspace(-122,122,58))]
    g=C.LinearGradient(0,0,760,0); g.add_color_stop_rgba(0,*PAL['ink'],.72); g.add_color_stop_rgba(1,*PAL['ink'],0); c.set_source(g); c.rectangle(0,0,760,H); c.fill()
    ev=[('Spring 1931','Work begins',b[1]),('November 1932','The river moves',b[2]),('June 1933','The first bucket',b[3]),('May 1935','The last bucket',b[4]),('September 30, 1935','Dedication day, 102 °F',b[5]),('March 1, 1936','2+ years ahead of schedule',b[6])]; X=120; aa=1-sg(t,b[7]-.2,.4)
    if aa>0:
        g=cl(sum(sg(t,e[2],.5) for e in ev)-1,0,5); x.line(X,210,X,210+5*112,'mut',4,.5*aa); x.line(X,210,X,210+g*112,'cut',6,aa)
        for i,(d,s0,st) in enumerate(ev): k=sg(t,st,.4); y=210+i*112; x.circ(X,y,13,('good' if i==5 else 'cut') if k>.5 else '#42545e',aa); x.text(d,X+40,y+6,42,'txt',aa*k,'l','b',sh=1); x.text(s0,X+40,y+44,32,'good' if i==5 else '#dfe6e8',aa*k,'l','sb',sh=1)
    k=sg(t,b[7],.4)
    if k>0: L=q[7][1]-b[7]; k2=sg(t,b[7]+L*.55,.5); x.text('BOULDER DAM',120,400,120,'txt',k*(1-.6*k2),'l','an',sh=.8); w=x.tw('BOULDER DAM',120,'an'); x.line(110,360,110+(w+20)*k2,360,'cut',9,k); x.text('HOOVER DAM',120,560,136,'cut',k2,'l','an',sh=.8); x.text('since 1947',126,616,42,'txt',sg(t,b[7]+L*.8,.4),'l','b',sh=1)
    gauge(x,None if t<b[2] else pit if t<b[3]+.6 else min(h,HD) if not done else HD)

# 14 --------------------------------------------------------------
def lake(x,t,q,D):
    b=[c[0] for c in q]; c=x.c; el=lambda z:z/.3048+505.6
    if t<b[1]+.4:
        cam=Keys3([(0,0,-40,140,-6,24,760,960,560),(b[0]+4,0,200,190,2,19,900,960,560),(b[1]+.4,20,420,200,5,17,1000,960,560)])(t); scene3(x,cam,t,up=ZFULL); k=sg(t,b[0]+(q[0][1]-b[0])*.30,.4); x.text('LAKE MEAD',960,250,120,'txt',k,'c','an',sh=1); k=sg(t,b[0]+(q[0][1]-b[0])*.66,.4); x.text('110+ miles long when full',960,312,48,'#cfeaf6',k,'c','b',sh=1)
    a=sg(t,b[1]-.05,.45)*(t<b[2]+.45)
    if a>0:
        L=q[1][1]-b[1]; cam=Keys3([(b[1]-.2,0,60,170,205,27,860,1080,560),(b[2]+.4,0,20,165,186,21,640,1080,560)])(t); lv=mix(ZFULL,ZNOW,ss((t-b[1]-.5)/(L*.62)))
        def f():
            scene3(x,cam,t,up=lv,ring=1.); x.text(f'{el(lv):,.0f} ft',110,300,150,'txt',1,'l','an',sh=1); x.text('above sea level',114,352,42,'txt',sg(t,b[1]+.4,.4),'l','b',sh=1); x.text('December 25, 2026',114,412,46,'steel',sg(t,b[1]+L*.18,.4),'l','b',sh=1); p=cam.p1(80,150,190); 
        grp(x,a,f)
    a=sg(t,b[2]-.05,.45)*(t<b[3]+.45)
    if a>0:
        def f():
            s=2.6; X=lambda u:760+u*s; Y=lambda z:770-z*s; secview(x,t,X,Y,zl=ZNOW); L=q[2][1]-b[2]; k=sg(t,b[2]+.2,.6); x.line(mix(X(-6),90,k),Y(ZTOP),X(-6),Y(ZTOP),'steel',5,k,dash=[18,12]); x.text('Spillway lip',96,Y(ZTOP)-20,44,'steel',k,'l','b',sh=1); x.dim(X(-74),Y(ZTOP),X(-74),Y(ZNOW),'',sg(t,b[2]+.6,.8)); x.text('160+ ft',X(-74)-24,Y((ZTOP+ZNOW)/2)+32,96,'cut',sg(t,b[2]+1.,.4),'r','an',sh=1); x.text('The lake today',96,Y(ZNOW)+58,44,'txt',sg(t,b[2]+1.4,.4),'l','b',sh=1); x.rect(0,Y(ZTOP),X(-Uo(200))-0,Y(ZNOW)-Y(ZTOP),'steel',.10*k)
            for i in range(3): x.arrow(X(-150)+i*70,Y(ZTOP)+18+((t*40+i*22)%66),X(-150)+i*70,Y(ZTOP)+58+((t*40+i*22)%66),'txt',7,0)
        grp(x,a,f); gauge(x,ZNOW,a,txt='Lake today')
    a=sg(t,b[3]-.05,.45)
    if a>0:
        cam=Keys3([(b[3]-.2,0,-40,110,58,18,820,1180,560),(D,0,-20,110,66,14,760,1180,560)])(t); L=q[3][1]-b[3]
        def f(): scene3(x,cam,t,up=ZNOW,cut=0.); x.text('Built for too much water',110,300,60,'txt',sg(t,b[3]+.6,.4),'l','b',sh=1); x.text('Now it has too little',110,384,60,'cut',sg(t,b[3]+L*.58,.4),'l','b',sh=1)
        grp(x,a,f)

# 15 --------------------------------------------------------------
def closing(x,t,q,D):
    b=[c[0] for c in q]; e=q[-1][1]; c=x.c; L1,L2=q[1][1]-b[1],q[2][1]-b[2]; m1=b[1]+L1*.55
    if t<b[1]+.4: cam=Keys3([(0,0,-60,115,42,20,900,960,540),(b[1]+.4,0,-60,110,54,16,820,1100,540)])(t); scene3(x,cam,t,cut=0.,joints=True)
    a=sg(t,b[1]-.05,.4)*(t<m1+.4)
    if a>0: cam=Keys3([(b[1]-.2,0,-60,80,-8,34,1050,1200,560),(m1+.4,0,-60,80,0,31,960,1200,560)])(t); grp(x,a,lambda: (scene3(x,cam,t,up=ZW,dry=(-340,130,ZB),h=0,tw=False,cof=1.),tubes(x,cam,1,t,1.)))
    a=sg(t,m1-.05,.4)*(t<b[2]+.4)
    if a>0:
        cam=Keys3([(m1-.2,0,-60,115,-8,20,900,1200,560),(b[2]+.4,0,-60,115,-2,19,820,1200,560)])(t)
        def f():
            scene3(x,cam,t)
            for sd in (-1,1):
                for i,z in enumerate((190,140,95)): w0=float(wz(z)); A=cam.p1(sd*(w0-34),float(ydn(w0-34,z))-4,z); B=cam.p1(sd*(w0+20+6*math.sin(t*5+i)),float(ydn(w0,z))-8,z); x.arrow(*A,*B,'good',14,sg(t,m1+.4+i*.1,.4))
        grp(x,a,f)
    a=sg(t,b[2]-.05,.4)*(t<b[3]+.4)
    if a>0: cam=Keys3([(b[2]-.2,0,-70,80,16,36,640,1200,540),(b[3]+.4,0,-70,100,4,34,600,1200,540)])(t); grp(x,a,lambda: scene3(x,cam,t,up=None,dry=(-340,130,0),bl=mix(60,125,cl((t-b[2])/(b[3]-b[2]))),tw=False,cof=1.))
    a=sg(t,b[3]-.1,.5)
    if a>0: cam=Keys3([(b[3]-.2,0,-60,120,46,16,820,1000,540),(b[3]+1.4,0,-60,118,52,15,860,430,560),(D,0,-60,118,66,13,860,430,560)])(t); grp(x,a,lambda: scene3(x,cam,t,cut=0.,joints=True))
    a=win(t,b[1],b[3]-.1,.4)
    if a>0:
        g=C.LinearGradient(0,0,900,0); g.add_color_stop_rgba(0,*PAL['ink'],.7*a); g.add_color_stop_rgba(1,*PAL['ink'],0); c.set_source(g); c.rectangle(0,0,900,H); c.fill()
        for i,(s0,st) in enumerate((('A river sent around the site',b[1]+.2),('A wall that leans on a canyon',m1+.1),('Blocks, five feet at a time',b[2]+.2),('Ice water that saved a century',b[2]+L2*.45))): k=a*sg(t,st,.4); y=260+i*96; x.rect(110,y-44,9,58,'cut',k); x.text(s0,142,y,48,'txt',k,'l','b',sh=1)
    k=sg(t,b[3]+.2,.6)
    if k>0:
        x.rect(0,0,W,H,'ink',.34*k); x.text('WHAT SHOULD WE CUT NEXT?',740,250,96,'txt',k,'l','an',sh=.8); x.text('Tell me in the comments',744,316,50,'cut',sg(t,b[3]+1.6),'l','b',sh=1); kk=sg(t,e+.4,.6)
        if kk>0: x.rect(740,400,620,349,'#0b1722',.7*kk,stroke='txt',lw=3,r=12,sa=.5*kk); x.circ(1550,574,120,'#0b1722',.7*kk,stroke='txt',w=3); x.text('Next video',1050,590,34,'mut',.8*kk,'c','sb'); x.text('Subscribe',1550,586,34,'mut',.8*kk,'c','sb')
