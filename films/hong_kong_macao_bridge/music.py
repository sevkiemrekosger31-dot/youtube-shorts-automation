"""Moods and effects of the Hong Kong-Zhuhai-Macao Bridge film. Everything is computed, no samples."""
from score import *
MOOD=dict(intro='a',idea='a',why='b',islands='b',factory='b',floating='z',joint='b',bed='b',fifteen='s',buried='b',wedge='s',bridge='z',price='s',storm='s',years='a',ending='z')
PULSE=dict(intro=.5,idea=.55,why=.7,islands=.9,factory=.8,floating=.75,joint=.7,bed=.7,fifteen=.35,buried=.7,wedge=.6,bridge=.9,price=.1,storm=.6,years=1.,ending=.5)
music(MOOD,PULSE); cuts(); fr=lambda i,k,f_:q(i,k)+(e(i,k)-q(i,k))*f_
# opening
put(F,boom(2.6),.15,.7); put(F,sea(q('intro',2)-.2),.2,.4); put(F,whoosh(1.8,200,2500),fr('intro',0,.6),.6); put(F,whoosh(1.6),q('intro',1),.5); put(F,boom(2.),fr('intro',2,.45),.7)
put(F,rumble(2.6,40,200),fr('intro',3,.1),.5)
for k in range(9): put(F,bubble(),fr('intro',3,.55)+k*.2,.5,(k%3-1)*.4)
put(F,boom(1.6),fr('intro',3,.52),.7); put(F,whoosh(3.2,200,5000),q('intro',5)+1.2,.9); put(F,boom(3.),e('intro',5)+.3,1.)
# idea and why
put(F,sea(6),SC['idea']['off']+.5,.3); put(F,whoosh(2.4,300,1800),q('idea',1),.4); put(F,pop(74),fr('idea',2,.15),.6); put(F,sea(e('idea',3)-q('idea',3)+.4),q('idea',3)-.1,.35)
for k in range(26): put(F,pop(66+k%7*2),q('idea',4)-.1+k*.11,.25,(k%5-2)*.3)
put(F,boom(2.),fr('idea',5,.74),.8)
for k in range(5): put(F,pop(70+k*2),q('why',0)+.1+k*.3,.35)
put(F,rumble(3.2,35,120),q('why',1),.6); put(F,whoosh(1.6),fr('why',2,.12),.5); put(F,whoosh(1.8),fr('why',2,.55),.5); put(F,wind(q('why',4)-q('why',3)),q('why',3),.5); put(F,boom(1.4),fr('why',3,.45),.6)
put(F,boom(1.6),q('why',4)+.1,.8); put(F,boom(1.6),fr('why',4,.36),.8); put(F,whoosh(1.8,200,3000),fr('why',4,.74),.7); put(F,sea(7),q('why',5),.4)
# islands
put(F,rumble(4.4,60,500),fr('islands',1,.42),.55); put(F,clank(1),q('islands',2)+.2,.6); put(F,clank(2),fr('islands',2,.5),.5); put(F,pop(80),fr('islands',3,.42),.6); put(F,clank(3),fr('islands',3,.62),.4)
T0,T1=fr('islands',4,.38),e('islands',4)+.3; put(F,rumble(T1-T0,45,260),T0,1.1)
for k in range(int((T1-T0)/.16)): put(F,clank(0)*.5,T0+k*.16,.22,(-1)**k*.3)
for k in range(30): put(F,clank(k%3)*.6,q('islands',5)+.1+k*(fr('islands',5,.62)-q('islands',5))/30,.28,(k%5-2)*.35)
put(F,rumble(1.8,90,700),fr('islands',5,.72),.5); put(F,boom(2.4),q('islands',6),.7); put(F,sea(4),q('islands',6),.4)
# factory
put(F,sea(5),SC['factory']['off']+.4,.3); put(F,boom(1.4),q('factory',1)+.6,.6)
for k,m in enumerate((74,77,81,79,77,74)): put(F,pluck(m,1.4),fr('factory',1,.76)+k*.24,.9,(k%3-1)*.4)
put(F,whoosh(1.4,400,6000),q('factory',3)+.1,.7); put(F,clank(1),q('factory',4)+.1,.4); put(F,whoosh(1.),fr('factory',4,.42),.5)
for k in range(8): put(F,boom(.6),fr('factory',5,.05)+k*(e('factory',5)-fr('factory',5,.05))/8,.4,(k%3-1)*.4)
put(F,rumble(2.6,200,900)*.5,q('factory',6)+.2,.4); put(F,clank(3),fr('factory',6,.24),.8); put(F,pop(84),fr('factory',6,.76),.6)
# floating
put(F,clank(0),fr('floating',1,.10),.7); put(F,clank(1),fr('floating',1,.12)+.2,.7); put(F,rumble(3.,80,500),fr('floating',1,.28),.5); put(F,sea(e('floating',2)-q('floating',2)+.5),q('floating',2)-.1,.45); put(F,sea(5.4),q('floating',3)-.1,.4); put(F,rumble(4.8,45,130),q('floating',3),.5)
for k in range(18): put(F,bubble(),fr('floating',4,.06)+k*.3,.4,(k%3-1)*.5)
put(F,rumble(4.,30,120),fr('floating',4,.5),.6); put(F,boom(2.6),q('floating',5)+2.5,.8)
for k in range(12): put(F,tick(),fr('floating',5,.45)+k*.15,.9)
# joint
for k in range(5): put(F,clank(k%2),q('joint',2)+k*.35,.35)
put(F,boom(1.2),fr('joint',2,.45),.6); put(F,rumble(1.7,200,1500)*.6,q('joint',3)-.05,.6)
for k in range(8): put(F,bubble(),q('joint',3)+k*.2,.5,(k%3-1)*.4)
put(F,rumble(4.6,28,110),fr('joint',4,.52),1.); put(F,boom(3.),fr('joint',5,.12),1.1); put(F,rumble(2.6,30,160),fr('joint',5,.42),1.); put(F,clank(0),fr('joint',5,.62),.7)
for k in range(3): put(F,boom(1.),q('joint',6)+k*.45,.4+.2*k)
# bed
put(F,rumble(2.6,30,120),fr('bed',0,.7),.5); put(F,rumble(2.6,35,180),fr('bed',1,.05),.6)
for k in range(8): put(F,bubble(),fr('bed',1,.52)+k*.18,.45,(k%3-1)*.4)
put(F,boom(1.6),q('bed',2)+.9,.7); put(F,boom(1.4),fr('bed',2,.86),.8)
T0,T1=q('bed',3)+.2,e('bed',3)+.1
for k in range(16): put(F,boom(.4),T0+k*(T1-T0)/16,.30,(k%5-2)*.2)
put(F,rumble(2.4,80,500),q('bed',4)-.1,.6); put(F,rumble(3.2,400,2600)*.5,fr('bed',4,.34),.45); put(F,pop(82),fr('bed',4,.62),.5); put(F,whoosh(1.4,200,900),fr('bed',5,.62),.5)
# number fifteen: quieter
put(F,sea(q('fifteen',1)-SC['fifteen']['off']),SC['fifteen']['off'],.3); [put(F,bubble(),fr('fifteen',0,.42)+k*.3,.4,(k%3-1)*.4) for k in range(12)]; put(F,boom(2.2),q('fifteen',1)+.1,.6)
put(F,wind(e('fifteen',2)-q('fifteen',2)+.6),q('fifteen',2)-.1,.8); put(F,sea(e('fifteen',2)-q('fifteen',2)+.6),q('fifteen',2)-.1,.7); put(F,rumble(2.6,50,400),fr('fifteen',3,.42),.8); put(F,boom(2.4),q('fifteen',4),.5); put(F,rumble(3.,60,260),q('fifteen',5),.4); put(F,clank(0),fr('fifteen',5,.72),.5); put(F,boom(2.2),fr('fifteen',6,.44),.7)
# buried
put(F,rumble(3.,30,90),fr('buried',0,.56),.6); put(F,rumble(3.,90,500),fr('buried',1,.42),.45); put(F,boom(2.4),q('buried',2)+.2,.9); put(F,clank(0),fr('buried',3,.36),.7); put(F,clank(3),fr('buried',3,.82),.9); put(F,clank(1),q('buried',4)+.1,.6)
# last gap
for k in range(12): put(F,clank(k%3)*.6,q('wedge',0)-1.1+k*.2,.25,(k%5-2)*.3)
put(F,boom(1.6),fr('wedge',0,.62),.6); put(F,rumble(4.6,35,150),fr('wedge',1,.45),.7); put(F,boom(2.2),e('wedge',1)+.2,.8); put(F,rumble(1.4,150,700),fr('wedge',2,.05),.6); put(F,clank(1),fr('wedge',2,.6),.6); put(F,boom(2.4),fr('wedge',3,.42),.8)
for k in range(3): put(F,pop(72-k*2),fr('wedge',4,(.18,.42,.70)[k]),.6,(-1)**k*.4)
for k in range(14): put(F,tick(),q('wedge',5)+k*.17,.8)
put(F,boom(2.6),fr('wedge',5,.80),1.); put(F,rumble(2.6,60,400),q('wedge',6),.4); put(F,boom(2.6),fr('wedge',6,.50),1.2); put(F,rumble(3.,300,5000)*.6,fr('wedge',6,.50),.9); put(F,rumble(3.6,35,150),fr('wedge',7,.18),.6); put(F,boom(2.2),fr('wedge',7,.76),.8)
# bridge
put(F,whoosh(2.4),SC['bridge']['off']+.6,.5); put(F,rumble(4.6,40,160),fr('bridge',1,.36),.5); put(F,clank(0),e('bridge',1)+.1,.9); put(F,boom(1.8),e('bridge',1)+.1,.6); put(F,whoosh(1.2,200,1500),fr('bridge',2,.5),.4); put(F,sea(e('bridge',3)-q('bridge',3)+.4),q('bridge',3)-.1,.6)
for k in range(9): put(F,boom(.7),q('bridge',4)+.1+k*.3,.55)
put(F,rumble(3.2,40,180),q('bridge',5)+.3,.6); put(F,clank(2),q('bridge',5)+3.5,.8); put(F,boom(2.),q('bridge',5)+3.5,.7)
# price: quiet
put(F,wind(q('price',2)-SC['price']['off']),SC['price']['off'],.25); put(F,boom(3.),fr('price',0,.35),.4); put(F,boom(3.),fr('price',1,.55),.35)
for k in range(10): put(F,tick(),fr('price',2,.30)+k*.16,.7)
put(F,rumble(2.2,120,700),q('price',3)+.3,.4); put(F,sea(e('price',5)-q('price',4)+.8),q('price',4)-.1,.35)
# storm
put(F,wind(q('storm',2)-SC['storm']['off']+.2),SC['storm']['off'],1.2); put(F,sea(q('storm',2)-SC['storm']['off']+.2),SC['storm']['off'],.6); put(F,rumble(2.4,30,140),fr('storm',0,.62),.8); put(F,rumble(3.6,28,110),q('storm',2)+.1,1.1); [put(F,clank(k%3),q('storm',2)+.4+k*.3,.35,(k%3-1)*.4) for k in range(8)]
[put(F,whoosh(.8,300,1600),q('storm',3)+.4+k*1.1,.3,(-1)**k*.6) for k in range(9)]
# years, ending
for i,k in enumerate((1,2,3,4,5)): put(F,boom(1.5),q('years',k)+.2,.6); put(F,clank(i%3),q('years',k)+1.3,.5)
put(F,boom(2.6),q('years',6)+.2,.9); put(F,sea(8),SC['ending']['off'],.4); put(F,rumble(4.,30,90),q('ending',2)-.2,.6); put(F,sea(5),q('ending',2)-.3,.4); put(F,boom(2.4),q('ending',3)+.1,.6)
finish()
