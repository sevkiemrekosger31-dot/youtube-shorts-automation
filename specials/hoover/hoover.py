"""KarmaVibe • Hoover Dam. Original animated engineering plates, 720x1280 at 24 fps.
Run from repository root with episode.json and aligned clock.json.
"""
import sys,random
from math import *
import art as A
from art import G,box,line,poly,dot,ease,txt,sky,ca,col,ink,times,K
navy='10233a'; cream='fff6da'; yel='ffc735'; aqua='32e1fa'; rust='a94929'; white='ffffff'
def mix(a,b,q):
 q=min(1,max(0,q));return ''.join('%02x'%round((1-q)*int(a[j:j+2],16)+q*int(b[j:j+2],16)) for j in range(0,6,2))
def clamp(q):return min(1,max(0,q))
def vg(y,h,*cs):
 g=ca.LinearGradient(0,y,0,y+h)
 for j,s in enumerate(cs):g.add_color_stop_rgb(j/(len(cs)-1),*A.rgb(s))
 return g
def clip(points):
 c.save();c.new_path()
 for x,y in points:c.line_to(x,y)
 c.close_path();c.clip()
def zoom(z,x=360,y=597,to=575):
 c.translate(360,to);c.scale(z,z);c.translate(-x,-y)
def path(p,w,s,outline=0):
 if outline:line(p,w+2*outline,navy)
 line(p,w,s)
def ellipse(x,y,w,h,s,a=1):
 c.save();c.translate(x,y);c.scale(w,h);dot(0,0,1,s,a);c.restore()
def tag(x,y,s,sz=25,bg=navy,fg=cream):
 c.select_font_face('DejaVu Sans',0,1);c.set_font_size(sz);w=c.text_extents(s)[4]+36
 box(x-w/2,y-0.88*sz,w,sz*1.7,bg,sz*.38);txt(x,y+.31*sz,s,sz,fg)
def flash(x,y,q,R):
 if not 0<q<1:return
 for k in range(16):
  a=k*pi/8;r=R*q*(.63+.37*(k%2))
  line([(x+cos(a)*r,y+sin(a)*r),(x+cos(a)*(r+R*.28),y+sin(a)*(r+R*.28))],4,cream,1-q)
 if R<150:dot(x,y,R*(1-q)*.55,yel,1-q)
def view():
 sky(-500,2100,'153d74','28a7d5','ffd193','f1b368')
 dot(463,239,93,'fff2b6',.21);dot(463,239,70,'fff1bb')
 for k in range(6):
  xx=(k*231+t*(k%3+2))%1100-180;yy=127+(k*89)%186
  for j in range(5):ellipse(xx+24*j,yy-6*sin(j*.78),31,5+9*sin(j*.78),'fffaeb',.48)
 for k in range(2):
  rng=random.Random(k+29)
  pts=[(j*36,283+63*k+rng.randrange(-42,64)+38*sin(j*.57)) for j in range(-14,32)]
  poly(pts+[(1300,900),(-600,900)],['c58b80','975b56'][k])
  for j in range(len(pts)-1):poly([pts[j],pts[j+1],(pts[j][0]-67,510+k*61)],['dea278','bd755c'][k])
 for j in range(3):
  x=142+(t*14+25*j)%435;y=242+17*sin(j*13+t*.4)+j*18
  for s in (-1,1):line([(x,y),(x+6*s,y-3),(x+16*s,y-3+4*sin(6*t+j))],2,navy)
def cliff(side,near):
 c.save();c.translate(360,0);c.scale(side,1)
 rng=random.Random(44+side+9*near)
 if not near:pts=[(29,363),(112,316),(139,262),(167,258),(204,235),(327,193),(607,150),(661,640),(148,601)]
 else:pts=[(328,293),(311,386),(274,456),(288,478),(261,530),(244,602),(223,615),(206,754),(153,817),(127,922),(72,1101),(5,1450),(85,1580),(724,1600),(735,236)]
 poly(pts,'74423c')
 clip(pts)
 for j in range(16):
  x=rng.randint(28,622);y=rng.randint(10,398)
  poly([(x,y),(x+rng.randrange(35,173),y-28),(x-49,1149),(x-247,1267)],rng.choice(['e59156','b05b3a','9c4b38','743d38','5d3536','f0aa69','cf7042']))
 for j in range(54):
  x=rng.randint(-30,500);y=rng.randint(206,1290);dy=rng.randrange(-48,24)
  line([(x,y),(x+73,y+dy),(x+134,y+dy-34)],rng.randrange(1,9),'ffbf7a' if j%2 else '562a2c',.48)
 c.restore()
 line(pts[:12] if near else pts[:7],4,'6b3935');line(pts[:12] if near else pts[:7],2,'ffc073')
 c.restore()
def water(y,h,river=0):
 sky(y,h,'53d5ed','187eae','094270')
 rng=random.Random(202)
 for j in range(142):
  yy=y+(rng.random()*h+(t*(62+j%43) if river else 0))%h
  x=rng.randrange(-40,745)+13*sin(t*1.7+j)
  line([(x,yy),(x+rng.randrange(8,69),yy+int(river)*7)],rng.choice((1,2,4)),'defcff',rng.random()*.63)
def tower(x,y,scale):
 c.save();c.translate(x,y);c.scale(scale,scale)
 ellipse(0,2,37,7,'236c85')
 box(-22,-92,44,93,G(-22,44,'5e6a74','bbc5be','fff6d6','d1c3a4','9d866f'))
 for n in [-16,-8,0,8,16]:box(n-2,-71,4,48,'4b545c')
 for j in [-89,-79,-16]:box(-26,j,52,5,'847665');box(-26,j,51,2,'ffedc1')
 ellipse(0,-92,26,5,'fff5d6');box(-20,-101,40,10,'695f55')
 poly([(-26,-101),(0,-113),(26,-101)],'e6bf86')
 c.restore()
def canyon(reservoir,flow=0):
 view()
 water(365,1140,flow)
 if not reservoir:
  for s in (-1,1):
   poly([(360+s*x,y) for x,y in [(25,353),(107,581),(75,840),(204,1450),(836,1460),(972,365)]],'8f5141')
 for side in [-1,1]:cliff(side,False)
 if reservoir:
  for x,y,z in [(242,463,.69),(476,463,.69),(189,507,.91),(529,507,.91)]:
   tower(x,y,z)
   path([(x,y-19),(x+(-27 if x<360 else 27),544)],7,'dbc89f',2)
 for side in [-1,1]:cliff(side,True)
def face(q,v):return (360+q*(295-159*v),443+82*q*q+(486-65*q*q)*v)
def strip(q1,q2,v1,v2):
 return [face(q1+(q2-q1)*j/20,v1) for j in range(21)]+[face(q2+(q1-q2)*j/20,v2) for j in range(21)]
def plant():
 for side in [-1,1]:
  c.save();c.translate(360,0);c.scale(side,1)
  poly([(61,910),(152,910),(215,1124),(62,1124)],'6d6961')
  poly([(32,949),(61,910),(68,1110),(30,1198)],'f1dcaf')
  poly([(61,910),(61,1108),(152,1108),(152,910)],'c5ae8d')
  for j in range(13):box(64,917+j*14,78,6,'414b51')
  for x in [71,96,123]:box(x,910,7,196,'f0d6a9')
  box(56,903,105,11,'ffe5b3')
  c.restore()
def full(hot=0,build=1):
 if build<1:
  ground()
  for x in range(10):
   j=9-x
   y=936+j*21
   poly([(164-j*6,y+5),(221-j*6,y-36),(308,y-25),(395,y-41),(540,y-18),(572+j*6,y+20),(514,y+87),(150-j*4,y+90)],('834534','703b33','9a5138')[x%3])
  line([(222,849),(199,885),(251,941),(460,941),(519,894),(487,846)],26,'81412e')
  for x in [218,275,443,484]:gravel(x,932,23)
 else:canyon(True)
 colors=['696e77','acaea9','e4dfc9','fff0cd','d3c5a9','857965']
 for j in range(24):
  a=j/12-1;b=(j+1)/12-1
  v=1-clamp(build*1.42-(j%4)*.05-abs(j-12)*.021)
  if v>.99:continue
  panel=strip(a,b,v,1)
  poly(panel,G(60,600,*colors))
  line([face(a,v),face(a,1)],1.5,'3a4147',.30)
  if build<1:
   x0,y0=face(a,v);x1,y1=face(b,v)
   poly([(x0,y0),(x1,y1),(x1+4,y1-13),(x0+4,y0-13)],'ffe9b5')
   line([(x0,y0),(x1,y1)],3,navy)
   for k in range(18):
    if k/18>v:line([face(a,k/18),face(b,k/18)],1,'544638',.38)
  if hot:
   poly(panel,vg(436,524,*[mix(x,y,hot) for x,y in zip(['d4d2bb','f6eacc','b7aea3','797777'],['de3f1e','ffab27','fb5021','7d1b24'])]))
 if hot:
  for k in range(7):
   x=360+(k-3)*60;y=541+12*abs(k-3)
   line([(x+8*sin(j*.35-6*t+k),y-j*4) for j in range(29)],5,'fff69c',hot*.84)
 if build<1:
  cable(352,202)
  for j in [4,10,17,21]:
   q=j/12-1
   v=1-clamp(build*1.42-(j%4)*.05-abs(j-12)*.021)
   x,y=face(q,v)
   c.save();c.rectangle(0,268-66*((x-360)/428)**2,720,1000);c.clip()
   cablebucket(x,y-65,.24,.9,y-7);c.restore()
  tag(360,339,'TIME LAPSE',21)
  return
 path([face(j/48,0) for j in range(-48,49)],33,'e8dfc6',2)
 path([(face(j/48,0)[0],face(j/48,0)[1]-4) for j in range(-48,49)],17,'465361',1)
 for j in range(-23,24,2):
  x,y=face(j/24,0);box(x-6,y-5,12,2,'f7d780')
  if j%4==1:line([(x,y-14),(x,y-35),(x+6,y-35)],2,'493e3a')
 for j in range(4):
  q=((j/4+t*.071)%1)*2-1;x,y=face(q,0)
  c.save();c.translate(x,y-7);c.rotate(atan(.56*q));box(-12,-7,24,10,navy,3);box(-11,-8,22,8,[yel,'fff5d8','ed4829','b3dff4'][j],2);box(-6,-8,11,4,'273d4c');c.restore()
 for s in (-1,1):
  x=360+s*249
  box(x-22,450,44,91,G(x-22,44,'897962','f3e1bd','bc9971'))
  box(x-24,448,48,6,'ffeec4')
  for r in (-12,0,12):box(x+r-2,466,4,46,'534d43')
 plant()
def titleheat(p,i):
 q=ease((t-times[0])/(times[1]-times[0])*2.6-.25)
 zoom(1.01+.14*ease(p) if i==0 else 1.15+.085*p,360,578)
 full(q)
 if i==1:
  z=.8+.2*ease(6*p);c.save();c.translate(360,681);c.scale(z,z)
  val=round(125*ease(p*2.6))
  box(-176,-106,352,203,navy,28,.93);txt(0,16,str(val),132,yel);txt(0,71,'YEARS TO COOL',31,cream);c.restore()
def flowpath(p,w,s,prog,anim=False):
 c.new_path();c.move_to(*p[0])
 for point in p[1:]:c.line_to(*point)
 length=sum(hypot(x-X,y-Y) for (x,y),(X,Y) in zip(p,p[1:]));length=max(length,1)
 if prog<=0:return
 c.save()
 if anim:
  c.set_dash([w*.75,w*2.25],-t*175)
 else:
  c.set_dash([max(.01,prog*length),2*length],0)
 col(s);c.set_line_width(w);c.stroke();c.restore()
def diverge(i,p):
 # View straight down the channel. The numbered bypasses run in the rock.
 rng=random.Random(57)
 sky(-300,2090,'efac63','bd633e','84412e')
 for side in [-1,1]:
  for j in range(36):
   x=360+side*rng.randint(128,470);y=rng.randrange(-120,1420)
   pts=[(x+side*dx,y+dy) for dx,dy in [(-30,-70),(56,-174),(151,-160),(107,-37),(6,48)]]
   poly(pts,rng.choice(['ce7341','eb9953','c97344','8f4233','a95137']))
   poly([pts[0],pts[3],pts[4]],'934732')
   line(pts[:3],4,'ffb96a',.59)
  pts=[(360+side*(89+sin(j*1.27)*10+rng.randrange(-10,29)),j*55-217) for j in range(38)]
  line(pts,68,'6d372e')
  line([(x+side*26,y) for x,y in pts],17,'fca353')
  line(pts,29,'81392c')
 channel=[(360+s*(105+sin(j*1.27)*11+cos(j*2)*7),j*55-217) for s in (1,-1) for j in (range(38) if s>0 else reversed(range(38)))]
 clip(channel);water(-250,1900,1)
 for j in range(33):
  x=294+((j*67)%140);y=(j*85+t*180)%1632-260
  line([(x,y-30),(x,y)],4,'c7faff',.65)
  line([(x-8,y-6),(x,y+3),(x+8,y-6)],3,'c7faff',.8)
 dry=ease((t-times[4]-1.05)/1.12)
 h=413*dry
 if dry>0:
  box(206,400,313,h,'cb9d69')
  for j in range(165):
   x=rng.randint(230,489);y=rng.randint(403,802)
   if y<400+h:ellipse(x,y,2+j%9,1+j%6,'8d684f' if j%3 else 'f0bf81')
 c.restore()
 for j in range(4):
  side=-1 if j<2 else 1
  outer=j%2;cx=360+side*(184+outer*95);top=343-outer*80;btm=861+outer*80
  pts=[(360+side*83,top),(cx-side*33,top+47),(cx,top+104),(cx,btm-100),(cx-side*33,btm-42),(360+side*87,btm)]
  dig=ease((t-times[3]-.14*j)/1.68)
  if dig<=0:continue
  flowpath(pts,56,'552f2b',dig);flowpath(pts,47,'d5be99',dig);flowpath(pts,34,'20384a',dig)
  if dig<1:
   L=[hypot(x-X,y-Y) for (x,y),(X,Y) in zip(pts,pts[1:])];d=sum(L)*dig
   for l,((x,y),(X,Y)) in zip(L,zip(pts,pts[1:])):
    if d<=l:
     x+=(X-x)*d/l;y+=(Y-y)*d/l;dot(x,y,19,'ffad20');dot(x,y,12,'fffbe3')
     flash(x,y,(t*7+j)%1,45);break
    d-=l
  run=ease((t-times[4]-.28-.14*outer)/1.58)
  if run:
   flowpath(pts,32,'0aa6db',run)
   if run>.98:flowpath(pts,7,'abfcff',1,True)
  if dig>.56:
   dot(cx,585,24,navy);dot(cx,585,20,yel);txt(cx,593,str([1,2,3,4][j]),24,ink)
 if i==4:
  for j,y in enumerate([409,808]):
   u=ease(p*4.7-j*.8)
   c.save();c.rectangle(191,y-50,338*u,102);c.clip()
   path([(216,y),(508,y)],45,'a17a52',4);line([(210,y-7),(503,y-7)],12,'fad393')
   for k in range(64):dot(219+rng.random()*286,y+rng.randrange(-20,21),2+k%5,rng.choice(['b18352','735643','f4cb87']))
   c.restore()
  if dry>.93:tag(360,607,'DRY SITE',23,yel,ink)
def divert(i,p):
 if i==2 and t<12.56:
  zoom(1.4-.36*ease(p*1.75),360,661)
  canyon(False,1)
  return
 zoom(1.43-.43*ease((t-12.56)/2.31) if i==2 else 1+.026*sin((t-times[3])*.7),360,581,558)
 diverge(i,p)
def gravel(x,y,r):
 poly([(x-r,y),(x-r*.59,y-r*.65),(x+r*.22,y-r*.74),(x+r,y+.25*r),(x-r*.41,y+.49*r)],'765441')
 poly([(x-r,y),(x-r*.59,y-r*.65),(x+r*.22,y-r*.74),(x,y-.1*r)],'f8be75')
def dig(p):
 zoom(1.03+.12*p,360,637,603)
 ground()
 sky(681,890,'775346','301f2c')
 rng=random.Random(13)
 for j in range(40):
  x=rng.randrange(-100,769);y=rng.randrange(748,1350)
  line([(x,y),(x+95,y-48),(x+161,y-31)],6,'b67e62',.51)
 floor=[(-32,789),(72,810),(178,788),(266,809),(403,780),(490,806),(540,784),(749,802)]
 poly(floor+[(760,1453),(-32,1453)],'4a4651')
 for j in range(58):
  x=rng.randrange(-120,840);y=rng.randrange(813,1342)
  line([(x,y),(x+80,y-25),(x+140,y-21)],3,'777582',.48)
 line(floor,8,'c9ab86')
 # Cable grab: two scoops carry off progressively deeper beds of gravel.
 step=p*2.5;k=min(1,int(step));q=min(1,step-k)
 close=ease((q-.29)*6.2);raiseup=ease((q-.47)*2.05)
 u=(k+ease((q-.3)*4))/2
 top=594+194*u
 c.save();c.rectangle(0,top,720,max(0,814-top));c.clip()
 box(-30,top,810,max(0,807-top),'b8764c')
 for j in range(470):
  x=rng.randrange(-30,782);y=rng.randrange(599,811)
  gravel(x,y,rng.randrange(4,21))
 c.restore();line(floor,5,'cdac86')
 x=318+k*86+(1-2*k)*486*raiseup
 y=268+(277+k*105)*ease(q*3.2)-493*raiseup
 c.save();c.translate(x,y);c.scale(1.3,1.3)
 for s in (-1,1):
  path([(s*21,-82),(s*21,-821)],5,'849198',2)
  path([(s*14,-78),(s*(74-33*close),-18)],13,'e68a1d',3)
 if close>.61:
  for j in range(40):gravel(rng.randrange(-48,50),rng.randrange(-18,27),rng.randrange(6,21))
 for s in (-1,1):
  c.save();c.scale(s,1);c.translate(0,-39);c.rotate((close-1)*.83)
  poly([(0,0),(75,13),(84,51),(66,83),(0,95),(55,52),(50,25)],navy)
  poly([(0,2),(70,16),(79,47),(59,76),(10,88),(57,55),(56,20)],'ffb923')
  line([(19,82),(57,69),(74,45)],4,'9a5522')
  dot(64,18,8,ink);dot(64,18,4,cream);c.restore()
 box(-36,-96,72,23,navy,6);box(-31,-92,62,15,yel,6)
 dot(0,-30,14,ink);dot(0,-30,8,'ffc133');c.restore()
 if p>.68:
  line(floor,6,yel,ease((p-.68)*7))
  tag(360,716,'SOLID ROCK',26)
def cablebucket(x,y,z,doors,until=None):
 c.save();c.translate(x,y);c.scale(z,z)
 for s in (-1,1):
  path([(s*12,-252),(s*12,-1300)],3,'d6d2bf',2)
  path([(s*9,-237),(s*91,-130)],6,'9da7a9',2)
 box(-21,-261,42,40,navy,7);dot(0,-243,12,yel);dot(0,-243,6,ink)
 pts=[(-100,-145),(100,-145),(96,-53),(64,-6),(-64,-6),(-96,-53)]
 poly(pts,G(-100,200,'c56814','fca41b','ffdc66','feaa24','9f491b'));line(pts+[pts[0]],5,ink)
 for j in [-140,-56]:box(-105,j-6,210,13,navy,5);box(-101,j-3,202,4,'899293')
 for j in [-81,-62,62,81]:
  box(j-4,-140,8,85,'a95e24');box(j-5,-137,4,77,'ffe584')
 box(-46,-119,92,45,navy,6);txt(0,-86,'8 yd³',26,cream)
 for j in (-1,1):
  c.save();c.translate(j*65,-8);c.rotate(-j*doors*1.12)
  path([(0,0),(-j*65,0)],11,'b75513',3);line([(0,-2),(-j*65,-2)],4,'ffcc39')
  dot(0,0,11,ink);dot(0,0,6,'c8cecd');c.restore()
 c.restore()
 if doors>.035 and until is not None and until>y:
  f=clamp(doors*2)
  H=(until-y)*clamp(doors*2.6)
  half=30*z*f
  pts=[(x+s*(half*(1-.51*j/18)+z*5*sin(j*1.23+t*23+s*6)),y+H*j/18) for s in [-1,1] for j in (range(19) if s<0 else reversed(range(19)))]
  poly(pts,G(x-half,2*half,'8d8579','e7d9bd','aba99a','7d807c'))
  for j in range(77):
   q=(t*2.7+j*.117)%1
   dot(x+half*(.3+.94*q)*sin(j*3.41),y+q*q*H,max(.34,z*(1+j%4)),['655e52','f6e7ca','a2917b'][j%3])
def ground():
 canyon(False)
 poly([(258,428),(465,428),(726,1590),(-6,1590)],vg(421,630,'dd9864','a04f38','613e3b'))
 path([(226,427),(495,427)],24,'c48b52',2);line([(226,421),(495,421)],8,'ffcf7c')
 rng=random.Random(100)
 for j in range(120):
  y=rng.randrange(435,1092);x=360+rng.uniform(-1,1)*(100+(y-430)*.214)
  ellipse(x,y,2+rng.random()*9,2,'794333',.74)
def wood(x,y,w,h):
 box(x,y,w,h,navy)
 box(x+4,y+4,w-8,h-8,G(x,w,'703f2d','eba65a','9a552b'))
 for j in range(4):
  yy=y+9+j*(h-17)/3;line([(x+3,yy),(x+w-4,yy)],2,'693315')
 for j in (x+7,x+w-8):
  box(j-4,y-3,8,h+6,'35404b')
  for yy in (y+9,y+h-8):dot(j,yy,2,'e8c68e')
def base(x,y,w,h):
 box(x,y,w,h,navy);box(x+2,y+2,w-4,h-4,G(x,w,'9d998f','e0d9c2','d6c8b0','ada597'))
 rng=random.Random(int(x+37))
 for j in range(int(h*w/883)):
  X=x+5+rng.random()*(w-10);Y=y+6+rng.random()*(h-11)
  ellipse(X,Y,.5+rng.random()*3,1.6,'76675e',.28)
def fill(x,y,w,h,q):
 if q<=0:return
 level=y+h-h*q
 pts=[(x+j/26*w,level-31*sin(j/26*pi)**4*sqrt(w/390)*sin(q*pi)+2*sin(j+t*11)*sin(q*pi)) for j in range(27)]
 poly(pts+[(x+w,y+h),(x,y+h)],vg(level,h,'efe4c7','b1a99a','908d82'))
 line(pts,3,'fff0c8')
 rng=random.Random(78)
 for j in range(int(w*h/731)):
  X=x+3+rng.random()*(w-6);Y=y+6+rng.random()*(h-11)
  if Y>level:dot(X,Y,.6+rng.random()*2.6,'615e50',.52)
def cable(x,y,a=1):
 def h(X):return y+66-66*((X-360)/428)**2
 for side in [-1,1]:
  xx=360+side*334
  line([(xx-19,y+168),(xx,y),(xx+19,y+168)],9,ink)
  line([(xx-19,y+168),(xx,y),(xx+19,y+168)],4,yel)
  for j in range(5):line([(xx-4-j*3,y+35+j*22),(xx+5+j*3,y+35+j*22)],4,navy)
  dot(xx,y+25,11,ink);dot(xx,y+25,6,yel)
 line([(X,h(X)) for X in range(-60,1+int(-60+850*a),8)],6,navy)
 if a<.985:return
 box(x-38,h(x)-5,76,33,navy,6);box(x-34,h(x),68,21,yel,5)
 for j in [-21,21]:dot(x+j,h(x)-4,12,ink);dot(x+j,h(x)-4,7,'97a6a5')
def pour(i,p):
 if i==6:
  zoom(1.02+.11*p,360,569)
  ground()
  base(38,810,644,538)
  for j in range(3):
   x=75+192*j;y=792+16*(j%2)
   base(x,y,190,256);wood(x,y-83,187,84)
   poly([(x,y-83),(x+21,y-106),(x+166,y-106),(x+187,y-83)],'514333')
   if j==1:
    for r in range(4):line([(x+21,y-87-r*5),(x+153,y-87-r*5)],2,'88bbc4')
  x=53+307*ease((p-.26)/.42);y=510+151*ease((p-.58)/.4)
  if p>=.25:
   c.save();c.rectangle(0,295+64-66*((x-360)/428)**2,720,1030);c.clip();cablebucket(x,y,.54,0);c.restore()
  cable(x,277,ease(p*4.06))
 elif i==7:
  zoom(1.04+.073*ease(p),360,576)
  ground()
  base(17,809,682,555)
  box(124,583,470,227,'46332c');wood(134,563,450,55)
  for j in range(5):
   box(143+90*j,617,70,174,'795141')
  for j in range(5):
   path([(179,775-j*7),(540,775-j*7)],5,'91c5cf',1)
  q=ease((p-.52)/.45)
  fill(117,593,482,216,.48+.19*q)
  for x in (91,582):wood(x,569,47,244)
  cablebucket(360,462+26*ease(p*2.33),1.26,ease((p-.46)*6.1),704-40*q)
  for j in range(2):
   box(100,766+23*j,526,7,'303741')
   for x in (104,603):dot(x,770+23*j,6,'a5b1b0')
 else:
  if t>35.06:
   q=ease((t-35.06)/1.3)
   zoom(1.17-.15*q,360,606)
   full(build=.28+.715*q)
   return
  zoom(1.08-.1*p,360,584)
  ground()
  base(0,815,720,567)
  n=min(3,int(p*5.58));u=clamp(p*5.58-n)
  for j in range(5):
   x=42+125*j;b=805+12*abs(2-j)
   for k in range(n+1):
    y=b-(k+1)*72+abs(j-2)*36
    if k<n:base(x,y,124,72)
    else:
     q=ease(u*1.5-.45*(j%2))
     wood(x,y,124,72)
     box(x+8,y+3,108,69,'624330')
     fill(x+8,y+3,108,69,q)
     for s in [0,1]:box(x+s*116,y,8,72,navy)
   base(x,b+abs(j-2)*36,124,403)
  Y=805-(n+1)*72
  for j in range(5):
   x=104+125*j;dy=abs(j-2)*36;f=ease(u*1.5-.45*(j%2))
   c.save();c.rectangle(0,292-66*((x-360)/428)**2,720,962);c.clip()
   cablebucket(x,Y+dy-137+72*ease(1-u),.40,max(0,sin(pi*f))**.48,Y+dy+72*(1-f))
   c.restore()
  cable(354,233)
  for x in (104,229,479,604):
   y0=293-66*((x-360)/428)**2
   box(x-24,y0-6,48,23,navy,4);box(x-18,y0-2,36,12,yel,3)
  tag(360,235,'TIME LAPSE',21)
  if p>.38:
   y=Y+72
   for yy in (y-72,y):line([(413,yy),(568,yy)],4,yel)
   path([(450,y-68),(450,y-4)],4,yel,1)
   tag(530,y-36,'5 FT',24,yel,ink)
def curl(x,y,r,h,hot,opacity):
 line([(x+9*sin(t*6+j*.32),y-h*j/24) for j in range(25)],r,hot,opacity)
def pipes(x,y,w,step,rows):
 pts=[(x-133,y)]
 for j in range(rows):
  s=1 if j%2==0 else -1
  xx=x+w if s==1 else x
  yy=y+j*step
  pts.append((xx,yy))
  if j<rows-1:
   pts.extend([(xx+s*step/2*sin(pi*k/21),yy+step/2*(1-cos(pi*k/21))) for k in range(1,22)])
 pts.append((x+w+135 if rows%2 else x-135,y+(rows-1)*step))
 return pts
def tube(pts,r,f,s,fast=True):
 path(pts,r+7,'4d555e',4)
 line([(x,y-3) for x,y in pts],r+1,'d4e7e2')
 line(pts,r-5,'516979')
 flowpath(pts,r-6,s,clamp(f))
 if f>.98 and fast:flowpath(pts,4,'ddffff',1,True)
def thermal(i,p):
 # Close-up on a horizontal loop, in section through the lift.
 q=ease((t-37.55)/2.18)
 f=clamp((t-times[10])/1.67)
 ice=clamp((t-43.06)/1.51)
 heat=q*(1-.47*ease(f)-.53*ease(ice))
 zoom(1.08-.08*ease(p) if i==9 else 1+.045*p,360,571)
 sky(-270,1910,'236e93','103454','09233d')
 for j in range(-14,20):
  line([(-180,56*j),(970,56*j)],1,'538faa',.3)
  line([(56*j,-300),(56*j,1480)],1,'538faa',.3)
 x0=102;h=435;w=516;y=372
 poly([(x0,y+h),(x0+w,y+h),(x0+w+54,y+h-46),(x0+54,y+h-46)],'47556b')
 poly([(x0,y),(x0+54,y-46),(x0+w+54,y-46),(x0+w,y)],mix('ffe9c1','ffb247',heat))
 poly([(x0+w,y),(x0+w+54,y-46),(x0+w+54,y+h-46),(x0+w,y+h)],mix('947e69','bb3924',heat))
 box(x0-4,y-4,w+8,h+8,ink,7)
 box(x0,y,w,h,vg(y,h,*[mix(a,b,heat) for a,b in zip(['eadabd','d7cab3','b7a68e'],['f94222','ffbd37','de3c1d'])]),5)
 rng=random.Random(7)
 for j in range(409):
  x=rng.uniform(108,615);yy=rng.uniform(381,802)
  ellipse(x,yy,rng.uniform(1,6),rng.uniform(1,4),['70523c','fff1d4'][j%2],.24)
 pts=pipes(173,425,365,105,4)
 for j in range(4):
  if heat>.02:curl(193+j*119,343,6,78+15*sin(t+j),'ffbb39',heat)
 if f>0:
  for r,a in [(96,.12),(74,.2),(57,.36)]:
   c.save();c.rectangle(x0,y,w,h);c.clip();c.push_group();flowpath(pts,r,'8eefff',f);c.pop_group_to_source();c.paint_with_alpha(a*(.55+.45*ice));c.restore()
 tube(pts,30,f,'0089ce',False)
 if ice:flowpath(pts,24,'45eff8',ice)
 if f>=.97:flowpath(pts,5,white,1,True)
 for x,y0 in [(92,425),(92,740)]:
  box(x-14,y0-26,24,52,navy,4);box(x-10,y0-22,16,44,'9cbdc2',2)
  for j in [-1,1]:dot(x-3,y0+j*14,4,ink)
 if i==9:
  if p<.4:
   for X in [256,460]:
    Y=477+7*sin(8*t);path([(X,Y-10),(X,Y+16)],7,yel,2);path([(X-11,Y+9),(X,Y+19),(X+11,Y+9)],6,yel,1)
  else:tag(358,242,'CURING RELEASES HEAT',24,'932d20',cream)
 else:
  tag(358,242,'RIVER WATER' if t<43.64 else 'CHILLED WATER',28,'9eebfa' if t>=43.64 else '218bcb',ink if t>=43.64 else white)
  for j in range(3):
   x=14+((t*45+15*j)%44)
   for y0,s in [(425,1),(740,-1)]:
    X=x if s>0 else 57-x
    line([(X-6*s,y0-5),(X,y0),(X-6*s,y0+5)],3,'ffffff')
  if ice>.28:
   for j in range(4):
    X=186+j*111;Y=865+5*sin(j+5*t)
    for a in range(6):
     v=a*pi/3
     line([(X,Y),(X+16*cos(v),Y+16*sin(v))],3,'a1faff')
def grout(i,p):
 zoom(1+.07*ease((t-times[11])/6),360,568)
 sky(-300,1880,'164f6c','092438','0b1626')
 gap=8+50*ease((t-46.51)/.85);sq=gap/2
 heat=1-ease((t-45.40)/1.3)
 rng=random.Random(24)
 edge=[(360,351),(360,432),(404,454),(404,521),(360,542),(360,629),(404,650),(404,720),(360,742),(360,831)]
 for side in (-1,1):
  rim=[(x+side*sq,y) for x,y in edge]
  x=359+side*(280+sq)
  pts=[(x,351)]+rim+[(x,831)]
  poly(pts,vg(351,474,mix('f8e8cd','ff8544',heat),mix('bfb3a2','cf6834',heat),'8f8b84'))
  clip(pts)
  for j in range(189):
   X=rng.uniform(min(360,x)-28,max(360,x)+28);Y=rng.randrange(359,826)
   ellipse(X,Y,2+j%5,1+j%3,'4c463d',.24)
  for j in range(4):line([(-100,394+j*118),(820,394+j*118)],2,'755f50',.38)
  c.restore()
  line(pts+[pts[0]],4,ink);line(rim,4,'f7d8a2')
  poly([(x,350),rim[0],(rim[0][0]+38,304),(x+38,304)],'f0d5ac')
  if i==11:
   X=360+side*(115+sq*1.58)
   path([(X-55*side,576),(X+23*side,576)],10,yel,3)
   path([(X,553),(X+24*side,576),(X,599)],9,yel,3)
 if i==12:
  y=355-228*(1-ease(p*6))+(-263)*ease((p-.71)*5)
  path([(360,y-46),(360,y-110),(173,y-130),(17,y-172),(-45,y-276)],27,'de6932',6)
  box(338,y-71,44,76,ink,5);box(342,y-69,36,67,G(342,36,'76655b','fbf6cd','c67b42'))
  for j in [-60,-44,-28]:box(331,y+j,58,11,navy,3)
  a=ease((p-.115)/.57)
  if 0<a<1:
   path([(360,336)]+edge,3,'846f5f')
   flowpath([(360,336)]+edge,21,'f7f0d9',min(1,a*2.8))
  if a>0:
   clip([(x-sq+1,Y) for x,Y in edge]+[(x+sq-1,Y) for x,Y in edge[::-1]])
   box(250,832-481*a,300,481*a,vg(351,480,'ffde64','f5a51f','de6b1b'))
   for j in range(46):
    X=326+rng.random()*104;Y=831-rng.random()*479
    if Y>832-481*a:dot(X,Y,3,'edffc0',.7)
   c.restore()
  if p>.68:
   tag(360,256,'BONDED JOINT',24,yel,navy)
   flash(378,586,(p-.68)*3.14,228)
def finish(i,p):
 z=.98+.09*ease(p) if i==13 else 1.07-.078*p
 zoom(z,360,574)
 full()
 if i==13:
  flash(360,599,min(1,.42+p*.81),307)
  for k in range(2):
   for j in range(25):
    a=j*1.657;u=clamp(p*1.27-k*.09)
    X=182+356*k+cos(a)*u*(90+j*4);Y=364+sin(a)*u*168-104*u+u*u*222
    line([(X,Y),(X+9*cos(a+t*2),Y+11*sin(a+t*2))],4,[yel,'b3feff','fff7bd'][j%3],1-u)
 else:
  q=ease((p-.19)/.34)
  if q>0:
   pts=pipes(213,563,294,72,4)
   c.save();clip(strip(-.93,.93,.15,.885))
   c.push_group();tube(pts,14,ease((p-.25)*2.05),aqua);c.pop_group_to_source();c.paint_with_alpha(q*(1-ease((p-.84)*6.2)))
   c.restore();c.restore()
def shot(i,p):
 global c,t
 c,t=A.c,A.t
 c.set_line_join(ca.LINE_JOIN_ROUND);c.set_line_cap(ca.LINE_CAP_ROUND)
 if i<=1:titleheat(p,i)
 elif i<=4:divert(i,p)
 elif i==5:dig(p)
 elif i<=8:pour(i,p)
 elif i<=10:thermal(i,p)
 elif i<=12:grout(i,p)
 else:finish(i,p)
A.cutaway=shot
if __name__=='__main__':
 for n in range(int(sys.argv[1]),int(sys.argv[2])):sys.stdout.buffer.write(A.draw(n/24).get_data())
