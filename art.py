import cairocffi as ca,random,sys
from math import *
from functools import lru_cache
@lru_cache(None)
def rgb(s):return tuple(x/255 for x in bytes.fromhex(s))
def col(s,a=1):
 if type(s)==str:c.set_source_rgba(*rgb(s),a)
 else:c.set_source(s)
def G(x,w,*ss):
 g=ca.LinearGradient(x,0,x+w,0)
 for i,s in enumerate(ss):g.add_color_stop_rgb(i/(len(ss)-1),*rgb(s))
 return g
def box(x,y,w,h,s,r=0,a=1):
 c.new_path()
 if r:
  for j,(u,v) in enumerate([(x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r)]):c.arc(u,v,r,(j-1)*pi/2,j*pi/2)
  c.close_path()
 else:c.rectangle(x,y,w,h)
 col(s,a);c.fill()
def dot(x,y,r,s,a=1):
 c.new_path();c.arc(x,y,r,0,2*pi);col(s,a);c.fill()
def line(p,w,s,a=1):
 c.new_path()
 for x,y in p:c.line_to(x,y)
 col(s,a);c.set_line_width(w);c.stroke()
def txt(x,y,s,z,color='faf4e7',bold=True):
 c.select_font_face('DejaVu Sans' if bold else 'DejaVu Sans Mono',0,int(bold));c.set_font_size(z)
 q=c.text_extents(s);c.move_to(x-q[2]/2-q[0],y);col(color);c.show_text(s)
def ease(t):
 u=min(1,max(0,t));return u*u*(3-2*u)
metal=('435663','c7d4d3','fafaf0','8c9ca3','495967','c7d5d4','495665')
copper=('9c481f','ffc085','ffdda6','b44d22','e4884b')
ink='0a1520';blue='41daff';gold='ffac58'
import json,bisect
from pathlib import Path
D=json.loads(Path('episode.json').read_text());K=json.loads(Path('clock.json').read_text())
times=K['times'];words=K['words'];starts=K['starts']
sand='edd3a2';dark='112739';steel='286881';brass='ffbd58'
def poly(p,s):
 c.new_path()
 for x,y in p:c.line_to(x,y)
 c.close_path();col(s);c.fill()
def sky(y,h,*ss):
 g=ca.LinearGradient(0,y,0,y+h)
 for i,s in enumerate(ss):g.add_color_stop_rgb(i/(len(ss)-1),*rgb(s))
 box(-1100,y,3000,h,g)
def tower(x,u,stone):
 c.save();c.translate(x,0);c.rectangle(-125,890-u*650,250,650*u);c.clip()
 box(-88,787,176,104,'6a645c',14);box(-95,790,190,22,sand,5)
 for j in range(2):
  offset=-64+j*88
  box(offset,380,40,416,'284357')
 for y in range(380,780,50):
  for a in (-1,1):line([(-60*a,y),(60*a,y+49)],6,'54839a')
  line([(-67,y),(67,y)],6,'1d3542')
 if stone:
  box(-68,370,136,425,G(-68,136,'8c7864','f2d9aa','9b8269'))
  for j in range(35):box(-67,377+j*12,134,1,'5d483b',a=.5)
  for y in [443,560,660]:
   for a in [-28,0,28]:
    box(a-8,y,16,52,dark,8);line([(a,y),(a,y+55)],2,sand)
  box(-30,721,60,73,dark,27)
  for a in [-58,58]:
   box(a-13,339,26,441,G(a-13,26,'705e55','ffe5b7','927359'))
   for y in [380,425,523,620,715]:box(a-16,y,32,8,sand)
   poly([(a-16,344),(a,269),(a+16,344)],dark)
   dot(a,271,4,brass)
  for y in [392,515,620,709]:box(-76,y,152,9,'cfb387')
  poly([(-49,370),(0,286),(49,370)],'263949')
  poly([(-49,370),(0,286),(0,370)],'456174')
  line([(0,294),(0,246)],3,dark);poly([(1,247),(38,253+sin(4*t)*3),(1,262)],'cc5235')
 c.restore()
def bridge(i,p):
 sky(-600,1480,'10263c','43617b','e69461','ffda94')
 dot(455,485,107,'ffe6a7')
 rng=random.Random(19)
 for j in range(75):
  x=j*24-510;h=rng.randrange(37,192);box(x,872-h,29,h,'475361')
  if j%4==0:box(x+3,831-h,8,55,'475361')
 sky(855,700,'355869','102738','061423')
 for j in range(185):
  y=rng.randrange(856,1200);x=rng.randrange(-340,980)+9*sin(t*1.5+j)
  box(x,y,rng.randrange(7,87),rng.randrange(1,5),'ffce84' if abs(x-455)<100 else '8ac5ca',a=.46)
 build=i in [3,4]
 u=.23*ease(p*2) if i==3 else .23+.77*ease(p*2.5) if i==4 else 1
 if not build or i==4 and p>.48:
  for y in (466,511):
   line([(108,y),(612,y)],10,steel)
  for x in range(130,590,30):
   line([(x,468),(x+15,510),(x+30,468)],4,'4e91ae')
  for side in (-1,1):
   line([(360+side*(210+j),518+239*sin(j*pi/780)) for j in range(0,420,5)],11,steel)
   for j in range(0,400,25):line([(360+side*(210+j),518+239*sin(j*pi/780)),(360+side*(210+j),779)],4,steel)
   line([(360+side*210,778),(360+side*670,778)],21,dark)
 for x in (148,572):tower(x,u,i!=4 or p>.67)
 if i==3:
  for x in (148,572):
   for a in (-48,0,48):line([(x+a,705),(x+a,893)],7,dark)
   line([(x-70,710),(x+70,710)],10,brass)
   line([(x,710),(x,480),(x+124,553),(x-30,553)],7,dark)
   line([(x+103,556),(x+103,584+180*p)],3,dark)
   box(x+81,584+180*p,44,31,'ad7658')
 if not build:
  angle=[ease(p*1.45),0,ease(p*1.55),0,0,0,ease(p*1.3),1][i]*1.14
  for a in [1,-1]:
   c.save();c.translate(360-146*a,779);c.scale(a,1);c.rotate(-angle)
   poly([(-17,-8),(146,-8),(146,6),(0,31)],steel)
   line([(0,-7),(145,-7)],5,sand)
   for k in range(0,145,13):line([(k,-20),(k,-7)],2,steel)
   line([(0,-20),(145,-20)],3,steel);dot(0,0,10,brass);c.restore()
 if i in [0,7]:
  c.save();c.translate(360,866+3*sin(t*3));z=.33+.58*p;c.scale(z,z)
  poly([(-74,-12),(74,-12),(51,21),(-43,21)],dark);line([(-68,-7),(68,-7)],4,brass)
  line([(0,0),(0,-251)],6,dark)
  for y in (-235,-170,-99):poly([(-45,y),(46,y),(57,y+52),(-51,y+52)],'fff1ca')
  c.restore()
 if i==6:
  for x in [146,574]:
   dot(x,737,52,dark)
   for j in range(8):
    q=j*pi/4+t;line([(x,737),(x+43*cos(q),737+43*sin(q))],6,brass)
   c.arc(x,737,38,0,2*pi);col(brass);c.set_line_width(6);c.stroke();dot(x,737,9,'faf4cc')
@lru_cache(12)
def photo(i):return ca.ImageSurface.create_from_png('detail%d.png'%(i-100) if i>=100 else 'scene%d.png'%i)
def section(i,p):
 sky(0,760,'3e83b6','93c9e1','ffebc7')
 for j in range(6):
  x=(j*189+t*4)%990-130;y=241+j%3*96
  for a,b,r in [(0,0,21),(25,-9,26),(58,0,18)]:dot(x+a,y+b,r,'fff7de',.62)
 for j in range(19):
  x=j*42;h=32+29*sin(4*j)
  box(x,735-h,41,h,'bea68a');poly([(x,735-h),(x+20,719-h),(x+41,735-h)],'a2745d')
 sky(735,545,'986d48','594536','262735')
 if D.get('ground')=='water':
  sky(735,66,'4686aa','1f4c6b')
  for j in range(26):
   x=(j*53+11*t)%750-30;line([(x,741+j%8*7),(x+22,741+j%8*7)],2,'98d5df')
 for j in range(160):dot(j*127%723,804+j*31%155,1+j%4,'edd1a1',.24)
 if D.get('section')=='plan':
  # A continuous section keeps each successive material in context.
  sky(0,735,'53a3de','a3dcf2','ffedc5')
  dot(589,261,44,'fffae6')
  for m in range(3):
   u=(280*m+8*t)%890-120
   for v,r in [(0,14),(21,26),(52,19)]:dot(u+v,247+m*69,r,'fffdf0',.84)


  for x in range(0,721,18):line([(x,735),(x,735+(12 if x%90 else 23))],2,sand,.7)
  line([(0,735),(720,735)],2,sand)
  colors=dict(marble='f2f0df',stone='e2c499',brick='be6447',iron='4f6573',timber='885434',glass='aedce5',gold='f5c659',slate='394659')
  for j,x,y,w,h,q,m,n,dx in sorted(D['parts'],key=lambda a:a[0]):
   if j>i:continue
   for l in range(n):
    u=ease((i-j+p)*1.35-l*.35/n)
    if not u:continue
    X=x+l*dx;Y=y+h;S=colors[m]
    if q=='cable':
     line([(X,y),(X+w*u,y+h*u)],5,S);continue
    c.save();c.rectangle(X-1,Y-u*h-1,w+2,h*u+2);c.clip()
    if q=='roof':poly([(X,Y),(X+w/2,y),(X+w,Y)],S)
    elif q in ('circle','dome'):
     c.translate(X+w/2,Y if q=='dome' else y+h/2);c.scale(w/2,h if q=='dome' else h/2);dot(0,0,1,S)
    elif q=='arch':
     c.new_path();c.rectangle(X,y,w,h);c.move_to(X+.14*w,Y);c.line_to(X+.14*w,y+.58*h);c.curve_to(X+.14*w,y+.04*h,X+.86*w,y+.04*h,X+.86*w,y+.58*h);c.line_to(X+.86*w,Y);c.close_path();c.set_fill_rule(ca.FILL_RULE_EVEN_ODD);col(S);c.fill()
    else:
     box(X,y,w,h,G(X,w,*(metal if m=='iron' else (S,S,'695446'))),min(2,w/4))
     if m=='timber':
      for v in range(X+4,X+w,8):line([(v,y),(v,Y)],1,ink,.32)
     if q=='rect' and m=='glass':
      for v in range(X,X+w,21):line([(v,y),(v-21,y+42)],4,'ffffff',.45)
     if q=='window':
      box(X+w*.14,y+h*.13,w*.72,h*.76,ink);line([(X+w/2,y),(X+w/2,Y)],2,S)
     elif m in ('brick','stone','marble'):
      for row,v in enumerate(range(y,Y,13)):
       line([(X,v),(X+w,v)],1,ink,.35)
       pitch=21 if m=='marble' else 28
       for xx in range(X+pitch//2*(row%2),X+w,pitch):line([(xx,v),(xx,v+13)],1,ink,.31)
     line([(X,y),(X+w,y),(X+w,Y)],1.6,'fff4cb',.7)
    if i==j and q in ('rect','window') and u<1:
     line([(X,Y-u*h+1),(X+w,Y-u*h+1)],3,'ffde79')
    c.restore()
  return
 # Florence: drum, shell cross-section, then finished elevation
 z=i+p
 for j in range(2):
  x=91+j*448
  box(x,610,90,125,G(x,90,'9f927c','eee5cf','b8ad94'))
  for k in range(5):box(x,618+24*k,90,6,'395459')
  box(x-10,596,110,20,'efe1be')
  dot(x+45,666,28,'f2e3cd');dot(x+45,666,22,'273d4a')
  for a in range(8):line([(x+45,666),(x+45+20*cos(a*pi/4),666+20*sin(a*pi/4))],2,sand)
 if i<2:
  line([(182,578),(538,578)],4,'273d4a')
  for x in (182,538):line([(x,563),(x,593)],5,ink)
  box(217,473,286,66,ink,14);txt(360,518,'45.5 m',40,'ffdf73')
 def pt(s,k,u):
  return (360+s*((188+59*k)*(1-u*u*.76)),597-u*(284+32*k))
 for s in [-1,1]:
  for k,stage in [(0,2),(1,5)]:
   U=ease((z-stage)/(1.85 if not k else .95))
   for j in range(40):
    a=j/40;b=min(U,(j+1)/40)
    if b<=a:break
    line([pt(s,k,a),pt(s,k,b)],(18 if k else 38),'aa4931' if j%2 else 'd2774e')
  for j in range(1,9):
   a=pt(s,0,j/9);b=pt(s,1,j/9);u=ease((z-6)*10-j+1)
   if u:line([a,(a[0]+(b[0]-a[0])*u,a[1]+(b[1]-a[1])*u)],9,'ffdc83')
 if i==4:
  box(146,370,428,204,'4f3028',12)
  c.save();c.rectangle(154,378,412,188);c.clip()
  for k in range(5):
   for row in range(-1,7):
    x=154+k*96;y=536-row*32
    if row+k*.2>p*10:continue
    if (row+k)%2==0:
     box(x,y-32,30,62,G(x,30,'ffd295','e49954'),2)
    box(x+32,y,62,30,G(x+32,62,'c86944','ed9663'),2)
  c.restore()
 if i==7:
  u=ease(p)*.94
  line([pt(1,.49,u*j/45) for j in range(46)],3,'fff6ac')
  x,y=pt(1,.49,u);dot(x,y,15,'fff369',.28);dot(x,y,9,'fff369');dot(x,y,5,ink)
 if i>=8:
  c.save();u=ease((z-8)*1.24);c.rectangle(76,740-u*480,568,480);c.clip()
  box(170,603,380,132,'e2d4bd')
  for x in (228,360,492):
   dot(x,666,31,'48635e');dot(x,666,23,ink)
  for j in range(40):
   a=j/40;b=(j+1)/40
   poly([pt(-1,1,a),pt(-1,1,b),pt(1,1,b),pt(1,1,a)],G(117,486,'95362c','e78851','ca5c39','733332'))
   line([pt(-1,1,a),pt(1,1,a)],1,'64312a',.46)
  for j in [-1,-.67,0,.67,1]:
   line([(360+j*247*(1-(m/40)**2*.76),597-m/40*316) for m in range(41)],10,'fff0d1')
  box(291,270,138,17,'f3e4c6');box(88,592,544,19,'f9e8ca');c.restore()

def edit_point(i):
 # Cut on a phrase boundary, leaving enough time to read both shots.
 a,b=times[i:i+2]
 if b-a<2.65:return None
 lo,hi=K['idx'][i:i+2]
 candidates=[j for j in range(lo+1,hi) if a+1.05<=starts[j]<=b-1.2]
 if not candidates:return None
 return starts[min(candidates,key=lambda j:abs(starts[j]-(a+b)/2)-.52*(words[j-1][-1] in '.,?!'))]

def detail(i,p):
 if D['section']=='dome':
  if i==7:
   u=ease(p)*.94
   return 360+(188+59*.49)*(1-u*u*.76),597-u*(284+32*.49),1.95
  return {2:(174,574,1.75),3:(252,371,1.86),4:(360,473,1.46),5:(568,432,1.75),6:(543,452,2.1),8:(360,420,1.47)}.get(i)
 parts=[r for r in D['parts'] if r[0]==i]
 if not parts or i==len(times)-2:return None
 _,x,y,w,h,q,m,n,dx=max(parts,key=lambda r:abs(r[3])*r[4])
 return x+(n-1)//2*dx+w/2,y+h/2,min(2.35,max(1.28,480/max(1,abs(w),h)))

def cutaway(i,p):
 plan=D.get('section')=='plan'
 # A cold open shows the goal, then viewers rebuild it one layer at a time.
 if plan and i==0:
  c.save()
  zoom=1.0+.13*ease(p)
  c.translate(360,530);c.scale(zoom,zoom);c.translate(-360,-530)
  section(9,1.)
  c.restore()
  return
 end=plan and i==len(times)-2
 target=detail(D.get('focus_scene',0) if end else i,p)
 cut=edit_point(i)
 close=target and (end or i==7 and D['section']=='dome' or (cut and t>=cut))
 c.save()
 if close:
  x,y,z=target
  z=1+(z-1)*ease(p*1.8) if end else z+.06*p
  # Keep the camera within the drawing even for details at its edges.
  x=min(720-360/z,max(360/z,x))
  y=min(1280-753/z,max(527/z,y))
  c.translate(360,527);c.scale(z,z);c.translate(-x,-y)
 section(i,p)
 c.restore()
 if plan and i==8:
  for j in range(12):
   a=j*pi/6;length=12+18*sin(p*pi)**2
   line([(360+248*cos(a),480+254*sin(a)),(360+(248+length)*cos(a),480+(254+length)*sin(a))],5,'ffda46',.95)
  line([(333,213),(351,231),(390,192)],16,ink)
  line([(333,213),(351,231),(390,192)],8,'ffdc45')
 if close and D.get('section')!='plan':
  for x,dx in ((55,1),(665,-1)):
   for y,dy in ((257,1),(814,-1)):
    line([(x+28*dx,y),(x,y),(x,y+28*dy)],3,'fff0bf',.82)
  box(55,213,141,33,ink,6,.87);txt(125,236,'DETAIL',19,'ffdb89')

def documentary(i,p):
 cut=edit_point(i)
 extra=Path('detail%d.png'%i).exists()
 insert=extra and (cut is None or t>=cut)
 a=photo(i+100 if insert else i)
 w,h=a.get_width(),a.get_height()
 beat=(t-cut)/(times[i+1]-cut) if insert and cut else p
 tight=cut and t>=cut and not insert and times[i+1]-times[i]>4.25
 z=max(720/w,1280/h)*((1.29+.07*beat) if tight else 1.015+.09*(beat if i%2 else 1-beat))
 c.translate((720-w*z)*(.46+.08*beat),(1280-h*z)*(.43 if tight else .5))
 c.scale(z,z);c.set_source_surface(a,0,0);c.paint()

def arrow(x,y,x1,y1):
 a=atan2(y1-y,x1-x)
 for z,cc in [(12,'192c38'),(7,'ffdb35')]:
  line([(x,y),(x1,y1)],z,cc)
  line([(x1-19*cos(a+j),y1-19*sin(a+j)) if j else (x1,y1) for j in [-.57,0,.57]],z,cc)

def city():
 sky(-300,800,'2384ca','82d5f5','fff1cd')
 for j in range(5):
  x=(j*243+t*6)%1100-190;y=75+57*(j*3%5)
  for dx,dy,r in [(0,0,15),(24,-5,22),(58,-15,29),(87,0,18)]:
   dot(x+dx,y+dy,r,'fffef4',.76)
  box(x,y-2,90,17,'fffef4',8,.8)
 dot(561,232,51,'fff4b1')
 for j in range(32):
  x=j*26-30;h=32+abs(sin(j*19))*68
  box(x,508-h,25,h,'6996a0')
  if j%5==0:box(x+8,455-h,5,60,'678a90')
  for k in range(6):
   box(x+5+k%2*10,515-h+k//2*13,5,7,'ffdfb0',0,.72)
 sky(500,252,'40bfd1','1789ad','12617c')
 for j in range(65):
  x=(j*81+t*23)%820-80;y=507+(j*31)%179
  line([(x,y),(x+12+j%41,y)],2.4,'c7f6f5',.32)
 for j in range(12):
  x=(j*317+t*7)%790-50
  dot(x,667-(j*21+t*17)%148,2.5,'98e2ee',.45)
 sky(699,912,'c79860','9d6136','372b2d')
 for j in range(14):
  line([(x,702+j*21+3*sin(x*.043+j*4)) for x in range(-5,740,7)],1.5,'80422a',.55)
 for j in range(290):
  dot((j*641)%720,703+j*113%301,1+j%3,'ffdda1' if j%2 else '74462a',.6)
 poly([(0,1017)]+[(j*45,995+sin(j*17)*13) for j in range(17)]+[(720,1700),(0,1700)],'47475a')
 for j in range(11):
  x=j*78;line([(x,1010),(x-37,1052),(x+5,1150)],3,'6e7182')

def ashlar(x,y,w,h):
 box(x,y,w,h,'86654e')
 c.save();c.rectangle(x,y,w,h);c.clip()
 for r in range(ceil(h/18)):
  for j in range(-1,ceil(w/40)):
   X=x+(j+.5*(r%2))*40;Y=y+r*18
   box(X+1,Y+1,38,16,['ddbb8a','ebcca0','e2c18f','d7b084'][(j*3+r)%4])
   box(X+1,Y+1,38,2,'fff0c9',0,.74)
 box(x+w*.82,y,w*.18,h,'674538',0,.3)
 c.restore()

def arches(u):
 c.save();c.rectangle(176,519-305*u,368,306*u);c.clip()
 for x,w in [(228,57),(334,52),(435,57)]:
  ashlar(x,262,w,253)
  for y in (273,398,472):box(x-5,y,w+10,10,'ac8261');box(x-5,y,w+10,4,'fff0cf')
  ashlar(x-5,234,w+10,26)
 for x in (310,410):
  for a,v in [(68,'795e4d'),(60,'e4bd87'),(45,'fff0c1'),(37,'b68765')]:
   c.move_to(x-43,393);c.curve_to(x-43,345,x-38,323,x,295)
   c.curve_to(x+38,323,x+43,345,x+43,393);col(v);c.set_line_width(a);c.stroke()
 ashlar(224,255,272,36)
 box(218,250,284,8,'fff2c9')
 for x in (225,331,432):box(x,232,64,6,'815e47')
 c.restore()

def span(u):
 if u<=0:return
 c.save();c.rectangle(360-470*ease(u*2.7),50,940*ease(u*2.7),550);c.clip()
 for sign in (-1,1):
  cable=lambda dx:239+.71*dx-.00079*dx**2
  for j in range(1,23):
   dx=j*18;x=360+sign*dx
   y=cable(dx)
   line([(x,y),(x,y+(451-y)*ease(3*u-.72-j*.035))],2,'374958')
   if j>5 and j%3==0:line([(360+sign*90,244),(x,244+206*ease(3*u-.72-j*.035))],2.6,'405464')
  line([(360+sign*dx,cable(dx)) for dx in range(0,401,5)],7,'293b44')
  line([(360+sign*dx,cable(dx)-3) for dx in range(0,401,5)],2,'f6ca69')
 c.restore()
 v=ease((u-.43)*2.2)
 c.save();c.rectangle(360-400*v,395,800*v,123);c.clip()
 box(-5,441,731,25,'2e444d')
 for x in range(-15,740,29):
  line([(x,463),(x+14,443),(x+29,463)],3,'d6934e')
 box(0,437,720,5,'e0a765')
 for j in range(12):
  x=(j*71+22*t)%744-12
  dot(x,420,4,'2f3645');line([(x,424),(x,434)],6,'354351')
  line([(x-3,437),(x,431),(x+4,437)],2,'25363d')
 c.restore()

def worker(x,y,t):
 c.save();c.translate(x,y)
 a=sin(t*5);b=cos(t*5)
 for j in (-1,1):
  line([(0,-30),(j*10,-16),(j*13,0),(j*18,0)],7,'263944')
 c.rotate(.2+.11*a)
 line([(0,-29),(0,-51)],16,'bb4930')
 dot(2,-62,11,'f8bd82')
 dot(6,-62,2,ink)
 box(-10,-75,22,10,'784634',3);box(-11,-68,29,4,ink)
 line([(8,-43),(33+6*b,-8+7*a)],4,'90502c')
 line([(28+6*b,-14+7*a),(36+6*b,-5+7*a)],10,'596977')
 line([(-4,-49),(10,-35),(19,-32+5*a)],6,'ffcf92')
 c.restore()

def river(i,p):
 z=i+p
 camera=[(510,1.04),(615,1.12),(540,1.24),(604,1.35),(610,1.29),(645,1.57),(602,1.09),(678,1.11),(762,1.52),(793,1.12),(796,1.2),(666,1.01),(540,1),(534,1),(789,1.17)]
 y,k=camera[i];k+=.04*ease(p)
 if i==0:y=495+192*ease(p)
 if i==11:y-=165*ease((p-.5)*2)
 c.save();c.translate(360,549);c.scale(k,k);c.translate(-360,-y)
 city()
 done=i==0 or i>=12
 btm=890 if done else 699+50*ease((z-5)/1.75)+141*ease((z-6.75)/1.5)
 if i==2:btm=535+164*ease(p*1.4-.4)
 a=btm-139
 if i>=2 or done:
  c.save()
  c.translate(360,a+69)
  if i==2:c.rotate(pi*(1-ease(2*p-.6)))
  c.translate(-360,-a-69)
  if i>=5 or done:
   box(183,698,354,max(1,btm-698),'c59256')
  box(180,a,360,139,'3a9cc1')
  air=1 if done else ease((z-4)*1.5)
  if air>0:box(196,a+29,328,108*air,'ffe1a2')
  if i in (4,5):
   for x in (229,488):
    box(x,a-144,19,192,'355a60')
    box(x+5,a-143,7,196,'92d2dc')
    for j in range(4):dot(x+9,a-126+(t*79+j*42)%171,4,'d6fcff')
  if i>=5 and i<=10:
   for j,x in enumerate((253,340,426)):
    worker(x,btm-3, t+j*2 if i<8 else j)
  if i>=11 or i==0:
   fill=1 if done else ease(p*2.3)
   box(193,btm-111*fill,334,111*fill,'b2ad9e')
   for j in range(130):
    yy=(j*41)%107
    if yy<111*fill:dot(202+j*173%309,btm-yy,1+j%3,'776f66',.6)
  for x,w in [(177,366),(177,22),(521,22)]:
   h=32 if w>22 else 139
   box(x,a,w,h,'643620')
   for j in range(0,h-5,9):box(x+2,a+j+1,w-4,7,'b56c30' if j%2 else 'df8940')
   for j in range(5,w,22):dot(x+j,a+13,2.2,ink)
  c.restore()
  if i>=6 or done:
   rise=1 if done else ease((z-6)/1.56)
   h=(a-486)*rise
   if h>0:ashlar(221,a-h,278,h)
   if i in (6,7):
    for x in [275,360,445]:arrow(x,a-h-66+10*sin(t*6),x,a-h-8)
  if i in (6,7,8,9,10):
   for x in (235,480):
    box(x,468,14,a-428,'394d56');box(x+3,468,6,a-428,'9aded8')
    for j in range(4):dot(x+6,471+(t*84+j*56)%(a-439),3.5,'daf9ff')
  if i in (3,4):
   if i==3:
    for x in (248,360,475):arrow(x,btm+69,x,btm+10+5*cos(8*t))
   else:
    for x in (275,360,445):arrow(x,a+47,x,a+59+67*air)
  if i==5:
   for j in range(12):
    u=(t*1.4+j*.31)%1
    dot(287+j%3*83+u*24,btm-u*(1-u)*115,2.8,'986236')
  if i>=11 or i==0:
   arches(1 if done else ease((p-.41)*1.9))
   span(1 if done and i!=12 else ease(p) if i==12 else 0)
 if i==1:
  for j in range(2):
   x=60+(t*41+320*j)%600
   poly([(x-83,488),(x+85,488),(x+58,510),(x-60,510)],'924b2d')
   line([(x,385),(x,488)],5,ink)
   poly([(x+4,389),(x+61,474),(x+4,474)],'fff1cc')
   poly([(x-4,413),(x-43,475),(x-4,475)],'f1d39d')
 if i in (7,9,10,14):
  line([(103,500),(103,btm)],4,'ffdb52')
  for yy in (500,btm):line([(87,yy),(119,yy)],5,'ffdb52')
  if i in (9,10,14):
   box(144,916,438,47,'44342e',19)
   txt(363,949,'DENSE SAND' if i!=9 else 'STILL NO ROCK',29,'ffdc62')
   for x in (230,360,490):arrow(x,853+7*sin(5*t),x,903)
 if i==13:
  for j in range(13):
   a0=j*2*pi/13
   x=360+182*cos(a0);Y=355+143*sin(a0)
   line([(x,Y),(x+28*cos(a0),Y+28*sin(a0))],4,'ffe05b',.9)
 c.restore()
 if i==0 and p>.37:
  dot(360,715,55,ink,.86);txt(360,746,'?',88,'fff85b')
 if i==13:
  line([(334,212),(353,232),(393,188)],18,ink);line([(334,212),(353,232),(393,188)],9,'ffdc45')

def gateway(i,p):
 # Side elevation. Exaggerate the crown gap and heat deflection in the close-ups.
 done=i>=10
 spray=i in (0,8)
 heat=ease(p*1.8-.3) if i==7 else 1-ease(p*1.6) if i==8 else 0
 jack=ease(p*2-.6) if i==6 else 1-ease(4*p-2.8) if i==9 else float(i in (0,7,8))
 height={2:.12*ease(p),3:.12+.30*ease(p),4:.42+.23*ease(p),5:.65+.35*ease(2*p-1)}.get(i,1.)
 x,y,z=[(558,665,1.85),(360,301,2.65),(360,537,1.03),(142,644,1.85),
        (530,498,1.48),(360,415,1.68),(360,350,1.95),(360,320,1.82),
        (548,671,2.07),(360,304,3.18),(360,530,1.05),(360,533,1.01)][i]
 if i==0:
  u=ease(1.55*p-.4);x-=198*u;y-=135*u;z-=.83*u
 if i==3:y-=170*ease(p)
 if i==4:x-=36*p;y-=118*p
 if i==8 and p>.65:x,y,z=360,323,2.1
 if i==11:
  u=ease((p-.32)*1.6);y-=233*u;z+=2.27*u
 if i==10:z+=.09*ease(p)
 c.save();c.translate(360,532);c.scale(z,z);c.translate(-x,-y)
 sky(-150,928,'0c528e','43b6ed','fff0cb')
 # Sun, thin clouds and downtown silhouettes behind the Mississippi levee.
 for r,a in [(76,.13),(58,.29),(40,1)]:dot(518,229 if i==7 else 289,r,'fff3ab',a)
 for m in range(6):
  u=(m*211+5*t)%1040-160;v=184+(m*97)%328
  for dx,dy,r in [(0,0,14),(20,-9,21),(43,0,16)]:dot(u+dx,v+dy,r,'fffbec',.72)
  box(u-16,v,86,14,'fffbec',7,.73)
 for j in range(36):
  X=j*26-95;h=58+(j*193)%97
  box(X,750-h,23,h,'82b3bb')
  if j%3==0:box(X+6,737-h,11,16,'82b3bb')
  for n in range(8):box(X+4+n%2*9,757-h+n//2*11,5,7,'d5e3d2')
 for j in range(23):
  X=j*43-120;h=28+j*149%76
  box(X,760-h,40,h,['486a82','5c818e','997061'][j%3])
  for n in range(8):box(X+4+n%4*9,766-h+n//4*15,5,9,'ffe0a4')
 # Old Courthouse dome.
 box(303,700,114,58,'f1d29b');box(340,660,40,42,'ffdfbb')
 dot(360,662,21,'287a78');box(337,663,46,6,'efe6cd')
 box(356,629,8,14,'f9efe6');line([(360,630),(360,614)],2,'24505a')
 for j in range(5):box(341+8*j,671,5,24,'875d4f')
 poly([(300,713),(360,689),(420,713)],'fff3d5')
 for j in range(11):box(310+10*j,716,5,34,'fff3d5')
 box(-200,750,1200,56,'539267')
 for j in range(42):
  X=j*26-105;dot(X,748,10+j%9,'28765e');dot(X-6,742,6+j%6,'72ab54')
 box(-200,777,1200,12,'d9b78c')
 sky(789,800,'237c9c','11456a','091d31')
 for j in range(110):
  X=(73*j+t*17)%1030-151;Y=796+151*j%419
  line([(X,Y),(X+9+j%41,Y)],2.5,'a1deeb',.39)
 # Two tapered steel legs. Each panel is drawn along the catenary normal.
 gap=10+8*jack if i!=1 else 5
 def pt(side,u,edge=0):
  v=1-u
  slope=473*2.8*sinh(2.8*v)/(cosh(2.8)-1)
  norm=hypot(233,slope)
  a=360+side*(233*v+gap*u**4)
  b=302+473*(cosh(2.8*v)-1)/(cosh(2.8)-1)+(14*heat*u**3 if side==1 else 0)
  r=edge*(10+13*v**1.7)
  return a+side*r*slope/norm,b-r*233/norm
 if i==2:
  for s in (-1,1):
   for j in range(0,64,2):line([pt(s,j/64),pt(s,(j+1)/64)],3,'fffeeb',.72)
 if (i==5 or (height==1 and not done)):
  Y=pt(1,.65)[1]+375*(1-ease(p*2.5)) if i==5 else pt(1,.65)[1]
  a=pt(-1,.65)[0];b=720-a
  for dy in (-6,6):line([(a,Y+dy),(b,Y+dy)],3,'743d27')
  for j in range(12):
   X=a+j*(b-a)/12
   line([(X,Y+6),(X+(b-a)/24,Y-6),(X+(b-a)/12,Y+6)],2,'e78330')
 for s in (-1,1):
  for j in range(54):
   a=j/54;b=min((j+1)/54,height)
   if a>=b:break
   c1=['b9d3de','eff9fd','d1e5eb','94b2c3'][j%4]
   if heat and s==1:c1='ffac57' if heat>.3 else 'ffe1af'
   for e,f,color in [(-1,-.51,'34546d'),(-.51,-.38,'7c99a8'),(-.38,.87,c1),(.87,1,'fffbea')]:
    poly([pt(s,a,e),pt(s,b,e),pt(s,b,f),pt(s,a,f)],color)
   line([pt(s,a,-1),pt(s,a,1)],.75,'385e73',.66)
   if j>=48:line([pt(s,a,.09),pt(s,a+.009,.09)],2,'254453')
  if i in (3,4,5,6,7,8,9,0,1):
   X,Y=pt(s,max(0,height-.06))
   X+=s*21
   # Braced, level derrick platform and hoist.
   line([(X+24*s,Y),(X-8*s,Y+37),(X-10*s,Y)],3,'273f56')
   box(X-25,Y-4,50,7,'753d2b');box(X-20,Y-14,30,11,'ffb53d')
   V=360 if height==1 else X-s*43
   W=Y-91
   line([(X+s*17,Y-9),(X,Y-44),(V,W)],1.3,ink)
   line([(X,Y-6),(V,W)],6,'86431e')
   line([(X,Y-6),(V,W)],3,'ffc32d')
   if height<1:
    line([(V,W),(V,Y-41+sin(6*t)*7)],1.2,ink)
    box(V-8,Y-42+sin(6*t)*7,16,9,'e0e9f1')
  if i==3:
   X,Y=pt(s,height)
   for n in range(13):
    a=n*11+t*7;u=(t*4+n*.24)%1
    line([(X,Y),(X+u*23*cos(a),Y+u*22*sin(a)+u*u*12)],1.8,'ffdd65',1-u)
 if spray:
  # Fire engine, nozzle and moving water.
  box(413,738,100,30,'b52623',4);box(478,724,31,29,'d3382f',4);box(484,728,20,12,'b4ecf4',2)
  for X in (431,491):dot(X,767,10,ink);dot(X,767,4,'b0e1e4')
  for m in range(3):box(420,744+m*5,45,3,'fff0b1')
  dot(494,721,4,'ffb149')
  line([(441,739),(460,717),(479,710)],9,ink)
  for j in range(7):
   pts=[(478+97*u,710-219*u+113*u*u+u*(j-3)*3+3*u*sin(t*8+j)) for u in (k/20 for k in range(21))]
   line(pts,3,'e2fbff' if j%2 else '54d9ff',.82)
  for j in range(60):
   v=(j*.73+t*1.7)%1
   dot(575+v*34*sin(23*j),604+67*v*v-23*v+sin(15*j)*13,1+j%3,'e4fcff',1-v)
 if i in (1,6,7,8,9) or done:
  drop=0 if done else (1-ease(p*1.9-.21))*54 if i==9 else 54+sin(t*2)*2
  Y=302-drop
  if not done:
   line([(360,160),(360,Y-24),(352,Y-10),(368,Y-10),(360,Y-24)],1.5,ink)
   dot(360,Y-23,3,'e65c23')
   box(360-gap,321,2*gap,4,'273943');box(351,319,14,8,'ff7637',1)
  box(349.7,Y-10,20.6,20,G(350,20,'a0bcc9','f2ffff','a6c4d3') if done else 'ffbd28')
  box(350,Y+4,20,6,'3e586e')
  for X in (353,363):box(X,Y-2,5,2,'243e50')
 if i in (1,6) and p>.35:
  for s in (-1,1):arrow(360+s*8,358,360+s*(32+5*sin(6*t)),358)
 if i==7:
  for j in range(4):
   X=438+j*22
   line([(X+4*sin(t*6+k*.4),237+k*3) for k in range(15)],3,'ffdf72')
 if i==10:
  for j in range(19):
   a=pi*2*j/19;d=75+120*ease(p)
   line([(360+d*cos(a),303+d*sin(a)),(360+(d+20)*cos(a),303+(d+20)*sin(a))],5,'ffdf62',1-p)
 c.restore()

def draw(t0):
 global c,t
 t=t0;i=bisect.bisect_right(times,t)-1;p=(t-times[i])/(times[i+1]-times[i])
 surf=ca.ImageSurface(ca.FORMAT_RGB24,720,1280);c=ca.Context(surf)
 box(0,0,720,1280,'081823')
 c.save();c.rectangle(0,0,720,1280);c.clip()
 if D.get('section') in ('sequence','taj','steam','empire','obelisk'):
  from motion import shot
  shot(sys.modules[__name__],i,p)
 elif D.get('section')=='gateway':gateway(i,p)
 elif D.get('section')=='east_river':river(i,p)
 elif D.get('section'):cutaway(i,p)
 elif D['theme']=='Tower Bridge':
  x,y,z=[(360,602,.98),(164,479,1.62),(360,706,1.46),(315,696,1.22),(477,597,1.18),(354,472,1.35),(267,728,1.45),(360,600,.95)][i]
  c.translate(360,551);c.scale(z+p*.1,z+p*.1);c.translate(-x,-y);bridge(i,p)
 else:
  documentary(i,p)
 c.restore()
 g=ca.LinearGradient(0,690,0,1280);g.add_color_stop_rgba(0,0,0,0,0);g.add_color_stop_rgba(1,.01,.04,.08,.26);box(0,690,720,590,g)
 if D.get("section") or i==0 or any(x.isdigit() for x in D['scenes'][i][0]) or D['scenes'][i][0]=='GUSTAVE EIFFEL':
  title=D['scenes'][i][0].upper()
  size=min(32,825/len(title))
  c.select_font_face('DejaVu Sans',0,1);c.set_font_size(size)
  width=c.text_extents(title)[4]+55
  win=title.startswith('CONGRATULATIONS')
  box(357-width/2,130,width+6,63,ink,30)
  box(360-width/2,133,width,55,'ffcf31' if win or i==0 else 'fffdf2',27)
  txt(360,171,title,size,ink)
 if D['theme']=='Statue of Liberty' and i in (9,10):
  c.save();c.translate(360,550)
  box(-155,-255,310,510,ink,20,.89)
  for n in range(6):
   y=207-n*70;w=99-n*7
   c.save();c.rectangle(-130,y-70*ease(p*8-n if i==9 else 1),260,71);c.clip()
   for side in [-1,1]:
    line([(side*w,y),(side*(w-7),y-70)],8,'d3e6ed')
    line([(side*w,y),(-side*(w-7),y-70)],3,'81a5bd')
   line([(-w,y),(w,y)],5,'d3e6ed');c.restore()
   if i==10:
    x=-w-12-300*(1-ease(p*9-n))
    if x>-158:box(x,y-69,w+30,68,G(x,w+30,*copper),3)
  c.restore()
 start=K['idx'][i];stop=K['idx'][i+1];j=max(start,min(stop-1,bisect.bisect_right(starts,t)-1))
 while start<stop:
  k=start+1
  while k<stop and k-start<3 and len(' '.join(words[start:k+1]))<=17 and words[k-1][-1] not in '?!.,':k+=1
  if j<k:break
  start=k
 lines=[[]]
 for m in range(start,k):
  if len(' '.join(words[q] for q in lines[-1]+[m]))>14 and lines[-1]:lines.append([])
  lines[-1].append(m)
 for l,row in enumerate(lines):
  c.select_font_face('DejaVu Sans',0,1);c.set_font_size(49)
  widths=[c.text_extents(words[q])[4] for q in row];width=sum(widths)+16*(len(row)-1)
  c.save();c.translate(344,947+(l-(len(lines)-1)/2)*58);c.scale(min(1,594/width),1);x=-width/2
  for q,w in zip(row,widths):
   c.move_to(x,0);c.text_path(words[q]);col(ink);c.set_line_width(8);c.set_line_join(1);c.stroke_preserve();col('ffe157' if q==j else 'ffffff');c.fill();x+=w+16
  c.restore()

 return surf
if __name__=='__main__':
 for n in range(int(sys.argv[1]),int(sys.argv[2])):sys.stdout.buffer.write(draw(n/24).get_data())
