"""Original vertical animation. All motion uses the aligned scene clock from art."""
from math import cos, sin, pi, sqrt

NAVY, CREAM, GOLD, AQUA, RED = '10233a','fff6da','ffc735','32e1fa','f56c3e'
PALETTE = dict(steel='9eb9c3', brass='ffc353', copper='dc7d43', timber='af7143', stone='dbbd8e',
               marble='fffae9',brick='bd563a',glass='71c5e6',water=AQUA,rubber='344456',slate='56677e')


def shot(art,i,p):
    global A,c,t,B,L,P,O,G,E
    A=art
    c,t=art.c,art.t
    B,L,P,O,G,E=A.box,A.line,A.poly,A.dot,A.G,A.ease
    c.set_line_join(A.ca.LINE_JOIN_ROUND)
    c.set_line_cap(A.ca.LINE_CAP_ROUND)
    c.save()
    {'taj':taj,'steam':steam,'empire':empire,'obelisk':obelisk,'sequence':sequence}[A.D['section']](i,p)
    c.restore()
    if i==13:
        for j in range(32):
            a=2*pi*j/32
            r=(124+170*E(1.25*p))*(.88+.12*(j%2))
            x,y=360+r*cos(a),550+r*sin(a)+100*p*p
            L([(x,y),(x+14*cos(a+t*4),y+14*sin(a+t*4))],6,[GOLD,CREAM,AQUA][j%3],1-E(p))


def camera(x,y,z):
    c.translate(360,545)
    c.scale(z,z)
    c.translate(-x,-y)


def tag(x,y,s,color=GOLD):
    c.select_font_face('DejaVu Sans',0,1)
    c.set_font_size(24)
    w=c.text_extents(s)[4]+36
    B(x-w/2,y-24,w,44,NAVY,12,.96)
    A.txt(x,y+7,s,24,color)


def frame(x,y,w,h,fill,r=4):
    B(x-2,y-2,w+4,h+4,NAVY,r+2)
    B(x,y,w,h,fill,r)


def pipe(pts,w,color):
    L(pts,w+5,NAVY)
    L(pts,w,color)


def flow(pts,w,color,reverse=False):
    pipe(pts,w,'314a60')
    L(pts,w*.72,color)
    c.save()
    c.set_dash([7,18],(1 if reverse else -1)*t*95)
    L(pts,w*.18,CREAM)
    c.restore()


def ring(x,y,r,color,w=4):
    c.new_path()
    c.arc(x,y,r,0,2*pi)
    A.col(color)
    c.set_line_width(w)
    c.stroke()


def marker(x,y,r):
    ring(x,y,r+sin(t*6)*3,NAVY,8)
    ring(x,y,r+sin(t*6)*3,GOLD,4)


def grid():
    A.sky(-500,2180,'1f6788','0d3755','061327')
    for j in range(-9,37):
        L([(-420,48*j),(1240,48*j)],1,'83cfe7',.12)
        L([(48*j,-550),(48*j,1690)],1,'83cfe7',.12)


def sky():
    A.sky(-440,1370,'116193','29aed6','ffe2ac')
    O(548,301,84,'fffcde',.2)
    O(548,301,65,'fff5bf')
    for j in range(7):
        x=(j*211+t*5)%1300-280
        y=276+(j*107)%213
        for m in range(6):
            c.save()
            c.translate(x+m*17,y-7*sin(m*.6))
            c.scale(1,.44)
            O(0,0,19+17*sin(m*.56),'fffcdf',.6)
            c.restore()
    for j in range(4):
        x=(t*18+33*j)%1020-120
        y=320+13*sin(j*2+t*.5)
        for k in (-1,1):
            L([(x,y),(x+6*k,y-4),(x+13*k,y-4+4*sin(t*6+j))],2,NAVY)


def terrain(water=False):
    sky()
    for j in range(41):
        x=j*33-300
        O(x,765,38+15*sin(j*45),'477b66')
        O(x,788,34+8*sin(j*31),'295544')
    A.sky(790,920,*(['329fc2','114571','082b46'] if water else ['c78e52','844535','3c2c3a']))
    for j in range(120):
        x=(j*197+(t*23 if water else 0))%1440-350
        y=798+(j*43)%610
        L([(x,y),(x+29,y if water else y+7)],3,CREAM,.27 if water else .14)


def reveal(x,y,w,h):
    c.save()
    c.rectangle(x,y,w,h)
    c.clip()


def bricks(x,y,w,h,step,colors,u=1):
    reveal(x,y,w,h)
    for j in range(int(h/step)+1):
        for k in range(-1,int(w/(step*2.6))+2):
            q=E(u*(h/step+1.85)-j-.6*(k+1)*step*2.6/w)
            if q<=0: continue
            X=x+(k+.5*(j%2))*step*2.6
            Y=y+h-step*(j+1)-step*(1-q)
            B(X,Y,step*2.6-1,step-1,colors[(j+7*k)%len(colors)],.5,q)
    c.restore()


def wheel(x,y,r,a,gear=False):
    c.save()
    c.translate(x,y)
    c.rotate(a)
    for j in range(8):
        ang=j*pi/4
        pipe([(0,0),(.91*r*cos(ang),.91*r*sin(ang))],max(2,.07*r),'d88d44')
    for color,width in [(NAVY,.23),('b26432',.19),('ffce73',.095)]:
        ring(0,0,.87*r,color,max(1,width*r))
    if gear:
        for _ in range(18):
            B(-.075*r,.89*r,.15*r,.12*r,'f6ab53')
            c.rotate(pi/9)
    O(0,0,.21*r,NAVY)
    O(0,0,.17*r,GOLD)
    O(0,0,.076*r,'566675')
    O(0,-.86*r,.052*r,CREAM)
    c.restore()


def arch(x,y,w,h,s):
    c.new_path()
    c.move_to(x,y+h)
    c.line_to(x,y+.43*h)
    c.curve_to(x,y+.22*h,x+.31*w,y+.18*h,x+.5*w,y)
    c.curve_to(x+.69*w,y+.18*h,x+w,y+.22*h,x+w,y+.43*h)
    c.line_to(x+w,y+h)
    c.close_path()
    A.col(s)
    c.fill()


def onion(x,y,r):
    c.save()
    c.translate(x,y)
    c.scale(r,r)
    c.new_path()
    c.move_to(-.84,0)
    c.curve_to(-1.47,-1.1,-.23,-1.26,0,-1.67)
    c.curve_to(.23,-1.26,1.47,-1.1,.84,0)
    c.close_path()
    A.col(G(-1,2,'b3b8bf','fffaf0','fffdf4','dacfc6','8898a0'))
    c.fill_preserve()
    c.set_line_width(.021)
    A.col('71685d')
    c.stroke()
    B(-.89,-.035,1.78,.1,'d2b481')
    for k in range(-3,4):
        L([(0,-1.62),(.09*k,-1.36)],.055,'ba904f')
    L([(0,-1.58),(0,-2.07)],.037,NAVY)
    O(0,-1.84,.074,'efaf39')
    c.restore()


def taj_view(stage,peel=0):
    terrain()
    A.sky(782,700,'67ad60','256347','193939')
    P([(304,792),(416,792),(725,1410),(-5,1410)],'f8daa7')
    P([(311,792),(409,792),(675,1410),(45,1410)],'329eb0')
    for j in range(34):
        y=803+j*13
        x=360+(24+(y-803)*.32)*sin(j*58+t)
        L([(x-14,y),(x+14,y)],3,'b3f5fa',.47)
    for s in (-1,1):
        for j in range(12):
            x=360+s*(100+j*26)
            y=813+j*33
            c.save()
            c.translate(x,y)
            c.scale(.2,1)
            O(0,-48-j*3,56+j*4,'195b40')
            O(-18,-59-j*4,32+j*3,'2d7450')
            c.restore()
    u=E(stage-3)
    if not u:return
    B(29,786-46*u,662,47*u,G(32,650,'bca694','fffbef','e6d4c8'))
    for j in range(23):
        L([(37+29*j,788-46*u),(37+29*j,785)],1,'9b826f')
    B(20,781-47*u,680,8,'fff9e3')
    brick=['b95033','e68050','d3603a','a83c29']
    for k in [-1,1]:
        x=360+118*k-68
        bricks(x,574,136,160,11,brick,E(stage-4))
    q=E(stage-5)
    if q:
        reveal(256,734-206*q,208,206*q)
        bricks(271,528,178,206,11,brick)
        arch(291,548,138,186,'372f39')
        c.restore()
    marble=E(stage-6)*(1-peel)
    if marble:
        reveal(165,491,390*marble,243)
        for x in (174,414):
            B(x,574,132,160,G(x,132,'cbc0ae','fff8ea','ede3d6'))
            for X in (x+8,x+62):
                for Y in (584,661):
                    arch(X,Y,45,68,'b9a68c')
                    arch(X+4,Y+5,37,61,'fbf1e6')
                    arch(X+13,Y+33,20,32,'41505c')
            B(x-2,570,138,6,CREAM)
        frame(270,526,180,208,G(270,180,'f4f2ea','fffaf0','ddd7c9'),0)
        for x in (270,440,174,536):
            B(x,555 if x in (174,536) else 505,10,229 if x in (270,440) else 179,'eee5cd')
            O(x+5,550 if x in (174,536) else 500,5,'b28b4a')
        for j,s in enumerate(('705848','fff7ed','af9e94','524954','353445')):
            arch(285+5*j,538+6*j,150-10*j,196-6*j,s)
        arch(331,662,58,72,'101e2c')
        arch(343,590,34,44,'162631')
        for x in (293,427):
            for y in range(552,728,12):
                O(x,y,2,'97644d')
        c.restore()
    u=E(stage-7)
    if u:
        B(272,526-u*50,176,u*50,G(272,176,'a9a6a2','fffbed','d8cab5'))
        for x in (219,501):
            for k in (-1,0,1):
                B(x-4+21*k,574-u*44,8,u*44,'f8f1e4')
            B(x-31,574-u*44,62,6,'cba579')
    u=E(stage-8)
    if u:
        reveal(146,574-u*344,420,344*u)
        onion(360,478,101)
        for x in (219,501):onion(x,530,30)
        c.restore()
    for j,x in enumerate((128,592,66,654)):
        h=(248 if j<2 else 318)*E((stage-9)*1.75-.22*j)
        if h<1:continue
        w=15 if j<2 else 19
        P([(x-w,737),(x-w*.61,737-h),(x+w*.61,737-h),(x+w,737)],G(x-w,2*w,'948c87','fcf6e7','c8beaf'))
        for f in (.33,.66,1):
            B(x-w-3,737-h*f,w*2+6,6,'b39976')
            B(x-w-4,735-h*f,w*2+8,4,CREAM)
        if h>239:
            for k in (-1,0,1):B(x-2+k*9,715-h,5,22,'efe6d6')
            onion(x,715-h,16)


def taj(i,p):
    if i in (1,10,11,12):
        grid()
        camera(360,565,1+.1*p)
        frame(93,325,534,480,'69473e')
        bricks(94,326,532,478,37,['c35c35','da8051','ac4828','dc7951'])
        offset=610*E(p*1.55) if i==1 else 0
        if i==1 and p>.62:tag(360,565,'EARTHEN BRICK')
        c.save()
        c.translate(offset,0)
        frame(93,325,534,480,G(93,534,'dbc7ad','fffdf1','e9dfcb','fff8e8'))
        for x in (112,598):
            B(x,340,9,450,'344658')
            for y in range(362,780,39):O(x+5,y,7,'a45539')
        L([(360,756),(392,682),(360,570)],7,'1b6955')
        for s in (-1,1):
            P([(380,697),(380+102*s,632),(380+63*s,699)],'23816d')
        for k in range(8):
            c.save()
            c.translate(360,540)
            c.rotate(pi*k/4)
            def petal(y,color):
                c.new_path()
                c.move_to(0,y-14)
                c.curve_to(-70,y-88,-18,y-112,0,y-147)
                c.curve_to(18,y-112,70,y-88,0,y-14)
                A.col(color)
                c.fill_preserve()
                A.col('966545')
                c.set_line_width(2)
                c.stroke()
            petal(0,'a29382' if i!=11 or k<8*p else 'fff7de')
            u=1 if i in (1,10) else E(p*12-k) if i==12 else 0
            if u>0:petal(-105*(1-u),G(-38,76,'953130','ee804f','bd3d30'))
            if i==11 and int(8*p)==k:
                y=-30-(8*p%1)*107
                P([(0,y),(-13,y-72),(15,y-72)],'39556a')
                O(0,y,6,GOLD)
            c.restore()
        O(360,540,23,NAVY)
        O(360,540,16,GOLD)
        if i==12 and p>.68:
            reveal(94,326,532,478)
            x=-155+940*E((p-.68)/.32)
            L([(x,806),(x+199,319)],72,'ffffff',.56)
            c.restore()
        c.restore()
        return
    if i==2:
        camera(360,649,1.7-.54*E(p))
        taj_view(6+E(p))
        return
    z={0:1,3:1.05,4:1.68,5:1.75,6:1.75,7:1.52,8:1.24,9:1,13:1,14:1}.get(i,1)
    if i==14:z+=1.6*E(p)
    camera(360, {3:669,4:650,5:634,6:634,7:543,8:490}.get(i,535)+(108*E(p) if i==14 else 0),z+.058*E(p))
    taj_view(i+min(1,p*1.26) if 3<=i<=9 else 14, .55*E((p-.42)*2.1) if i==14 else 0)


def steam(i,p):
    grid()
    if i in (3,4,5,6,7):
        camera(360,389 if i==3 else 415,1.45+.08*p)
    elif i in (1,10):
        camera(360,623,1.23+.11*p)
    elif i in (9,11,12):
        camera(360,688,1.28+.12*p)
    else:
        camera(360,553,1+.04*p)
    # Vertical crosshead and constant-length connecting rod on a 62 px crank.
    a={0:4*pi*p,1:pi*(1.76+.24*E(2*p)),2:pi*(2+2*E(p)),
       3:pi,4:pi,5:pi*(1+E(p)),6:2*pi,7:pi*(2+E(p)),
       8:pi*(3+E(p)),9:2*pi*p,10:pi*(2-.2*(1-E(p*2))),
       11:2*pi*E(p),12:pi*(1.7+.62*p),13:4*pi*p,14:pi*(1.4+2*p)}[i]
    x=360+62*sin(a)
    y=722+62*cos(a)
    cross=y-sqrt(206**2-(x-360)**2)
    py=cross-156
    down=sin(a)<0
    if i in (4,5):down=True
    if i in (6,7):down=i==6 and p<.46
    frame(262,257,196,206,G(262,196,*A.metal),9)
    hot,cold='f7793e','32daff'
    top,bottom=(hot,cold) if down else (cold,hot)
    B(280,268,160,184,NAVY)
    if i!=3:
        B(280,268,160,py-268,top,0,.61)
        B(280,py,160,452-py,bottom,0,.61)
        for j in range(58):
            X=285+(j*83)%147
            Y=273+(j*53+t*(51 if down else -51))%173
            O(X,Y,1+j%4,CREAM,.56)
        # Separate passages for supply and exhaust, switching at each end.
        for k,colour in enumerate((top,bottom)):
            X=203 if k==0 else 517
            Y=278 if k==0 else 442
            flow([(X,350),(X,Y),(278 if k==0 else 442,Y)],23,colour,colour==cold)
            frame(X-19,332,38,38,'47697e',9)
            O(X,351,12,colour)
            L([(X-8,351),(X+8,351)],4,NAVY)
            if i in (4,5,6,7):
                c.save()
                c.translate(X,392 if k==0 else 303)
                c.scale(.78,.78)
                tag(0,0,'IN' if colour==hot else 'OUT',colour)
                c.restore()
    for k in (-1,1):
        B(352+47*k,470,16,121,G(352+47*k,16,*A.metal),4)
    offset=(1-E(2*p))*101 if i==3 else 0
    frame(350,py-offset,20,158+offset,G(350,20,*A.metal))
    frame(319,cross-11,82,22,'728692')
    frame(281,py-14-offset,158,28,G(281,158,*A.copper))
    for k in (-1,1):
        L([(284,py+k*7-offset),(435,py+k*7-offset)],3,'583e35')
    if i in (4,5,6,7):
        v=1 if down else -1
        for X in (314,406):
            Y=py-33*v
            if abs(Y-360)<63:
                L([(X,Y-22*v),(X,Y)],5,CREAM)
                P([(X-8,Y-7*v),(X+8,Y-7*v),(X,Y+6*v)],CREAM)
    if 3<=i<=7:return
    if i<=2 or i>=11:
        u=E(p*1.9) if i==11 else 1
        if u:wheel(360,722,140*u,a*-1)
    else:
        ring(360,722,62,'a4efec',2)
    pipe([(360,722),(x,y)],30,'cf7340')
    O(360,722,19,NAVY)
    O(360,722,11,GOLD)
    pipe([(360,cross),(x,y)],20,'d5dbe0')
    for X,Y in ((360,cross),(x,y)):
        O(X,Y,17,NAVY)
        O(X,Y,11,GOLD)
        O(X,Y,5,'956331')
    if i in (1,10):
        c.save()
        c.set_dash([11,10],-t*30)
        L([(360,300),(360,840)],4,CREAM,.95)
        c.restore()
        marker(x,y,32)
        tag(493,604,'NO TORQUE')
    if i in (9,12,14):marker(x,y,25)
    if i==0:
        tag(552,501,'2 STOPS')
        tag(552,556,'1 TURN',AQUA)


def city():
    sky()
    for j in range(36):
        x=j*43-330
        h=34+134*abs(sin(j*1.66))
        B(x,780-h,42,h,'648fa3' if j%2 else '4e7492')
        for k in range(4):
            for Y in range(int(794-h),767,24):B(x+5+k*9,Y,4,10,'ffce8d',0,.61)
    A.sky(778,940,'44576a','203243','0c1b2f')
    L([(-320,781),(1280,781)],8,'e0c399')


def beams(x,y,n=3):
    for j in range(n):
        frame(x,y-j*21,191,18,'778b98',1)
        B(x,y+3-j*21,191,10,'374d64')
        for k in (8,178):O(x+k,y+8-j*21,3,CREAM)


def truck(x,y,u):
    c.save()
    c.translate(x,y)
    frame(-150,-32,297,24,'b54f2f')
    frame(60,-102,66,75,G(60,66,'d97d32','ffc755'))
    frame(72,-93,45,33,'315473')
    frame(115,-50,58,31,'e7a534')
    for k in (-106,-55,119):
        O(k,0,26,NAVY)
        O(k,0,14,'b4c0bb')
        O(k,0,7,'45596a')
    if u is not None:beams(-143,-51-u)
    c.restore()


def hoist(x,y):
    for s in (-1,1):L([(x+71*s,y),(x,y-64),(x,120)],5,NAVY)
    frame(x-16,y-82,32,33,GOLD)
    O(x,y-66,8,NAVY)


def tower(levels,mast):
    for j in range(23):
        u=E(levels-j)
        if not u:continue
        w=128 if j<4 else 91 if j<8 else 66 if j<20 else 44
        y=778-j*20
        for x in range(360-w,360+w,16):
            B(x,y-20*u,5,20*u,'5c6c7f')
        B(360-w,y-20*u,2*w,5,'363c47')
        if levels-j>2 or levels>=23:
            B(360-w,y-20,2*w,20,G(360-w,2*w,'998a76','f9ecd4','d8c3a1'))
            for x in range(364-w,357+w,12):B(x,y-16,6,15,'314e60')
    if mast:
        reveal(300,320-94*mast,120,94*mast)
        for j in range(3):
            w=31-11*j
            B(360-w,286-25*j,2*w,33,G(360-w,2*w,*A.metal))
        c.restore()


def empire(i,p):
    if i in (0,11,12,13):
        camera(360,526,1+.072*E(p))
        city()
        tower(8+15*E(p) if i==11 else 23,0 if i==11 else E(p) if i==12 else 1)
        return
    if i in (1,2,8,9,10):
        camera(360,649,1+.16*E(p))
        city()
        tower(6+(2*E(p) if i==10 else 0),0)
        q=E(p) if i==9 else 1 if i==10 else 0
        X=182-352*(1-E(1.3*p)) if i==8 else 182
        truck(X,751,0 if i<9 else None)
        if i>=9:
            x,y=134+201*q+E(p)*(25 if i==10 else 0),700-198*q+95*(E(p) if i==10 else 0)
            L([(369,655),(104,356),(386,553),(369,655)],14,'865635')
            beams(x-95,y)
            hoist(x,y-42)
        elif i==2:
            hoist(356,435-116*E(p))
            beams(261,477-116*E(p))
        elif i==1:
            tag(360,470,'NO STORAGE')
            for s in (-1,1):
                X=360+s*(280-112*E(p))
                L([(X,515),(X,586)],6,GOLD)
                L([(X,550),(X+66*s,550)],6,GOLD)
                P([(X,550),(X+17*s,540),(X+17*s,560)],GOLD)
        return
    if i in (3,4):
        grid()
        for j in range(2):
            y=552+144*j-99*(1-E(p*2-j*.56)) if i==3 else 552+144*j
            for k in (-1,0,1):beams(53+(k+1)*211,y,4)
        tag(360,329,'2 FLOORS' if i==3 else '2 DAYS AHEAD')
        if i==4:
            for j in range(2):
                frame(277+j*90,373,76,61,GOLD if p*2>j else CREAM)
                A.txt(315+j*90,415,str(j+1),36,NAVY)
    elif i in (5,6):
        city()
        A.sky(697,800,'36a7c0','172f54')
        for j in range(42):
            x=(j*47-t*22)%840-60
            L([(x,711+j*9),(x+58,711+j*9)],3,CREAM,.44)
        x=86+316*E(p) if i==5 else 402
        P([(x-257,642),(x+218,642),(x+154,715),(x-212,715)],NAVY)
        B(x-233,633,412,16,'cb532e')
        frame(x-209,556,93,75,CREAM)
        B(x-195,569,64,24,'375173')
        y=613-(250*E(p) if i==6 else 0)
        beams(x-77,y)
        if i==6:hoist(x+19,y-43)
    else:
        camera(360,653,1.35)
        city()
        truck(134+451*p,750,0)


def obelisk(i,p):
    z=1+.09*E(p)
    if i in (1,2,4,5,7,8,9,10,14):z=2.6+E(p)*.59
    Y=692 if z>2 else 530
    if i in (3,6):z,Y=1.68+.6*E(p),675
    if i==12:z,Y=2.62,314
    camera(360,Y,z)
    terrain()
    height={3:32*E(p),4:32+48*E(p),5:80,6:80+55*E(p),7:135,8:135,
            9:135+23*E(p),10:158+32*E(p),11:190+299*E(p*1.43)}.get(i,489)
    for j in range(55):
        h=min(9,height-j*9)
        if h<=0:break
        y=790-j*9
        w=66-j*.44
        colors=['d2af82','ddc39a','e2cca7'] if j<15 else ['f8f5e7','fffaec','f4f1df']
        B(360-w,y-h,2*w,h,G(360-w,2*w,colors[j%3],colors[(j+1)%3],'988b7d'))
        L([(360-w,y),(360+w,y)],.6,NAVY,.45)
        for k in range(1,4):
            x=360-w+(k+.5*(j%2))*w*.44
            L([(x,y),(x,y-h)],.5,NAVY,.37)
    if i==5:
        bricks(310,716,96*E(p),74,10,['425570','344c66','657997'])
    if height>=489:
        u=E((p-.69)*3.5) if i==11 else 1
        for x in (336,372):B(x,315,12,16,NAVY)
        reveal(300,301-60*u,120,60*u)
        P([(318,301),(360,246),(403,301)],'fff8e6')
        P([(360,246),(403,301),(371,301)],'c4b7a3')
        c.restore()
        y=246-31*(1-E(p)) if i==12 else 246
        if i!=11:P([(354,y+5),(360,y-6),(366,y+5)],'869cab')
    if i in (1,2,10,14):
        L([(256,655),(464,655)],1.9,GOLD)
        marker(360,655,32)
    if i==8:
        c.identity_matrix()
        tag(360,360,str(round(1854+25*E(p))))


def draw_part(part,action,u,active,installing=False):
    shape,material,x,y,w,h,n,dx=part
    color=PALETTE[material]
    for j in range(n):
        v=E(u*1.38-.34*j/n) if installing else 1
        if v<=0:continue
        c.save()
        c.translate(x+j*dx,y)
        if action=='lift':c.translate(0,118*(1-v))
        if action=='lower':c.translate(0,-155*(1-v))
        if action=='slide':c.translate((-1 if x<360 else 1)*176*(1-v),0)
        if action=='fit':
            c.translate(w*.5,h*.5)
            c.scale(.32+.68*v,.32+.68*v)
            c.translate(-w*.5,-h*.5)
        if v<1 and action in ('raise','stack','reveal','flow','trace','spin','pump','swing'):
            if action in ('trace','flow'):c.rectangle(min(0,w)-5,-6,(abs(w)+10)*v,h+12)
            else:c.rectangle(min(0,w)-5,h-(h+6)*v,abs(w)+10,(h+12)*v)
            c.clip()
        if action=='swing' and active:c.rotate(-.76*sin(u*pi))
        if shape in ('wire','cable','tube'):
            if shape=='tube':
                size=min(w,h)
                pts=[(0,h/2),(w,h/2)] if w>=h else [(w/2,0),(w/2,h)]
            else:
                size=9 if shape=='cable' else 5
                pts=[(0,0),(w,h)]
            if action=='flow' and active:flow(pts,max(7,size),AQUA)
            else:pipe(pts,size,color)
        elif shape in ('wheel','gear','disc','blade'):
            r=min(w,h)/2
            a=2*pi*u*(1 if shape=='gear' else 2) if action=='spin' and active else 0
            if shape in ('wheel','gear'):wheel(w/2,h/2,r,a,shape=='gear')
            elif shape=='disc':
                O(w/2,h/2,r,color)
                ring(w/2,h/2,r,NAVY,2)
                O(w/2+.74*r*cos(a),h/2+.74*r*sin(a),.13*r,GOLD)
            else:
                c.translate(w/2,h/2)
                c.rotate(a)
                for k in range(3):
                    P([(0,0),(-.12*r,-.4*r),(.01*r,-r),(.09*r,-.4*r)],color)
                    c.rotate(2*pi/3)
                O(0,0,.13*r,NAVY)
        elif shape=='roof':
            P([(0,h),(w/2,0),(w,h)],color)
            L([(0,h),(w/2,0),(w,h)],2,NAVY)
        elif shape=='dome':
            c.save()
            c.translate(w/2,h)
            c.scale(w/2,h)
            c.arc(0,0,1,pi,2*pi)
            A.col(G(-1,2,color,CREAM,color,'655348'))
            c.fill()
            c.restore()
            L([(0,h),(w,h)],3,NAVY)
        elif shape=='arch':
            c.new_path()
            c.rectangle(0,0,w,h)
            c.move_to(.13*w,h)
            c.line_to(w*.13,h*.58)
            c.curve_to(.13*w,.04*h,.87*w,.04*h,.87*w,.58*h)
            c.line_to(.87*w,h)
            c.close_path()
            c.set_fill_rule(A.ca.FILL_RULE_EVEN_ODD)
            A.col(color)
            c.fill_preserve()
            A.col(NAVY)
            c.set_line_width(2)
            c.stroke()
            L([(0,0),(w,0)],3,CREAM)
        elif shape=='piston':
            if w>h:
                c.translate(w,0)
                c.rotate(pi/2)
                W,H=h,w
            else:W,H=w,h
            frame(0,0,W,H,'38546a')
            Y=H*(.36+.25*(sin(4*pi*u) if active and action=='pump' else 0))
            B(W*.06,1,W*.88,Y,'f89145')
            B(W*.43,Y,W*.14,H-Y,'e1e9e8')
            frame(0,Y,W,.13*H,color)
        elif shape=='truss':
            k=max(1,min(12,round(1.3*w/h)))
            pipe([(w*j/k,h*(j%2)) for j in range(k+1)],4,color)
            for Y in (0,h):pipe([(0,Y),(w,Y)],5,color)
        else:
            frame(0,0,w,h,G(0,w,color,CREAM if material=='steel' else color,'465262'),min(2,w/3,h/3))
            if shape=='window':
                B(w*.1,h*.1,w*.8,h*.8,'284860')
                L([(w*.5,0),(w*.5,h)],1,CREAM)
            elif material in ('stone','marble','brick'):
                reveal(0,0,w,h)
                for a in range(0,h,14):
                    L([(0,a),(w,a)],1,NAVY,.35)
                    for b in range(34-(a//14%2)*17,w,34):L([(b,a),(b,a+14)],1,NAVY,.32)
                c.restore()
            elif shape=='beam':
                for a in (.15,.85):L([(0,a*h),(w,a*h)],1.5,NAVY,.55)
            elif min(w,h)>13:
                for X in (6,w-6):
                    for Y in (6,h-6):O(X,Y,2,NAVY)
        if active and action=='trace':
            L([(0,0),(w,0),(w,h),(0,h),(0,0)],3,GOLD,.8)
        c.restore()


def sequence(i,p):
    steps=A.D['steps']
    focus=A.D['focus']
    index=focus if i in (0,1,13,14) else max(0,i-3)
    ref=steps[index][1]
    origin=ref if type(ref) is int else index
    target=steps[origin][1]
    _,_,x,y,w,h,n,dx=target
    x+=w/2+(n-1)//2*dx
    y+=h/2
    close=min(2.68,max(1.19,430/max(abs(w),h)))
    # Move from establishing view to the named operation, then back to the whole.
    if i in (0,13):q=0
    elif i in (1,14):q=E(p*1.5) if i==1 else E(p*2)*(1-E((p-.78)*4.6))
    elif i==2:q=1-E(p*1.6)
    elif steps[index][0] in ('flow','spin','pump','swing','trace') or type(ref) is int:q=.8+.15*E(p)
    else:q=E((p-.32)*1.8)*(.68 if i%2 else .9)
    if i==2:
        _,_,x,y,w,h,n,dx=steps[0][1]
        x+=w/2
        y+=h/2
        close=1.65
    z=1+(close-1)*q+.045*E(p)
    X=max(360/z,min(720-360/z,360+(x-360)*q))
    Y=max(545/z,min(1280-735/z,545+(y-545)*q))
    camera(X,Y,z)
    if A.D['view']=='bench':grid()
    else:terrain(A.D['view']=='water')
    if i==2:
        # Guide to the first part during the rewind.
        c.save()
        c.set_dash([10,8],-t*28)
        for part in steps[0][1:]:
            _,_,a,b,w,h,n,dx=part
            for j in range(n):
                a0=a+dx*j
                L([(a0,b),(a0+w,b),(a0+w,b+h),(a0,b+h),(a0,b)],3,CREAM,.9)
        c.restore()
        return
    full=i in (0,1,13,14)
    for j,step in enumerate(steps):
        if (not full and j>index) or type(step[1]) is int:continue
        featured=(origin==j)
        active=featured or (full and step[0] in ('spin','flow','pump'))
        act=steps[index][0] if featured else step[0]
        progress=p if active else 1
        installing=not full and j==index
        for k,part in enumerate(step[1:]):
            # Only the first part is reanimated when a shot revisits an earlier assembly.
            anim=act if k==0 else step[0] if installing and step[0] not in ('spin','swing','flow','pump') else 'raise'
            draw_part(part,anim,progress,active and k==0,installing)
    if i in (1,14) or (not full and type(ref) is int):
        # Reveal a hidden feature through the completed surface, then restore it.
        c.save()
        radius=min(121,max(28,.55*max(abs(w),h)))
        c.arc(x,y,radius,0,2*pi)
        c.clip()
        c.push_group()
        draw_part(target,act,p,True)
        c.pop_group_to_source()
        c.paint_with_alpha(.93*E(p*3.2)*(1-E((p-.82)*5.55)))
        c.restore()
        marker(x,y,radius)
