"""Score and effects of the Three Gorges Dam film."""
from score import *
MOOD=dict(opening='a',floods='s',idea='b',divert='b',closing='a',weight='b',heat='a',pour='z',gates='a',power='z',locks='b',lift='z',valley='s',earth='a',timeline='a',ending='z')
PULSE=dict(opening=.5,floods=.15,idea=.5,divert=.7,closing=.9,weight=.6,heat=.5,pour=1.,gates=.8,power=.9,locks=.7,lift=.7,valley=0,earth=.4,timeline=1.,ending=.5)
music(MOOD,PULSE); cuts()
ln=lambda i,k:e(i,k)-q(i,k)
# 1 opening
put(F,boom(2.6),.15,.7); put(F,sea(q('opening',2)),0.,.30); put(F,whoosh(2.2,200,4000),q('opening',1)+ln('opening',1)*.6,.7); put(F,rumble(2.4),q('opening',2)+.3,.45); put(F,boom(1.8),q('opening',2)+ln('opening',2)*.62,.7); put(F,sea(ln('opening',3)+1),q('opening',3),.4)
put(F,whoosh(3.,200,5000),q('opening',5)+.6,.9); put(F,boom(3.),e('opening',5)+.3,1.)
# 2 floods
put(F,sea(7),q('floods',0)+ln('floods',0)*.6,.45); put(F,sea(q('floods',5)-q('floods',2)),q('floods',2)-.2,.5)
for k in(2,3,4): put(F,boom(2.2),q('floods',k),.5)
for k in range(3): put(F,pop(72+k*4),q('floods',5)+ln('floods',5)*(.2+.27*k),.5)
# 3 idea
for k,d in((0,2.6),(1,1.8),(4,.5)): put(F,clank(k%3),q('idea',k)+d,.5)
put(F,boom(1.6),q('idea',2)+ln('idea',2)*.62,.6)
for k in range(36): put(F,pop(70+k%5*2),q('idea',4)+ln('idea',4)*.34+k*.05,.18,(k%5-2)*.3)
for k in range(12): put(F,pop(60+k%3*2),q('idea',4)+ln('idea',4)*.62+k*.05,.2)
for k in range(20): put(F,pop(66+k%4*2),q('idea',4)+ln('idea',4)*.78+k*.05,.18,(k%5-2)*.3)
# 4 divert
put(F,sea(q('divert',2)),SC['divert']['off'],.35); put(F,rumble(3.4,60,400),q('divert',2)+1.2,.5); put(F,sea(5),q('divert',3)+.4,.45); put(F,clank(),q('divert',3)+ln('divert',3)*.34,.6); put(F,clank(2),q('divert',4)+.6,.6); put(F,sea(ln('divert',5)),q('divert',5)+ln('divert',5)*.4,.45)
# 5 closing
put(F,sea(q('closing',3)-SC['closing']['off']),SC['closing']['off'],.55); put(F,rumble(q('closing',3)-q('closing',2)+1,45,300),q('closing',2),.7)
for k in range(9): put(F,boom(.6),q('closing',2)+.5+k*.85,.22,(k%2-.5)*1.2)
put(F,boom(2.8),q('closing',3)+2.6,1.); put(F,rumble(1.8,70,420),q('closing',4)+ln('closing',4)*.34,.5); put(F,rumble(1.8,40,160),q('closing',4)+ln('closing',4)*.62,.5); put(F,sea(4),q('closing',5)+1.8,.35)
# 6 weight
put(F,whoosh(1.8,200,4000),q('weight',0)+.5,.8); put(F,rumble(2.,35,180),q('weight',1)+1.2,.6); put(F,boom(1.2),q('weight',3)+3.4,.5); put(F,boom(2.4),q('weight',4)+.8,.9); put(F,sea(5),q('weight',5),.35)
for k in range(8): put(F,bubble(),q('weight',5)+.8+k*.35,.5,(k%3-1)*.4)
put(F,rumble(1.8,60,380),q('weight',6)+.4,.45); put(F,clank(1),q('weight',6)+ln('weight',6)*.45,.5)
# 7 heat
put(F,fire()*.5,q('heat',0)+3.,.4); put(F,fire()*.5,q('heat',1)+.4,.35)
for k in range(9): put(F,clank(k%4)*.5,q('heat',2)+ln('heat',2)*.68+k*.13,.45,(k%3-1)*.5)
put(F,boom(1.6),q('heat',2)+ln('heat',2)*.76,.6); put(F,wind(3.4),q('heat',4),.4)
for k in range(8): put(F,clank(k%4)*.5,q('heat',4)+ln('heat',4)*.55+k*.18,.4,(k%3-1)*.4)
for k in range(12): put(F,bubble(),q('heat',6)+.5+k*.32,.45,(k%3-1)*.4)
# 8 pour
put(F,rumble(q('pour',3)-SC['pour']['off'],35,150),SC['pour']['off'],.4)
for k in range(5): put(F,clank(k%3),q('pour',1)+.4+k*.8,.35,(k%3-1)*.4)
put(F,boom(1.8),q('pour',2)+3.4,.6); put(F,boom(2.4),q('pour',3)+ln('pour',3)*.4,.8); put(F,boom(2.6),q('pour',4)+1.5,.9)
# 9 gates
put(F,sea(5),q('gates',0)+ln('gates',0)*.6,.6); put(F,boom(2.),q('gates',0)+ln('gates',0)*.8,.6); put(F,sea(ln('gates',1)),q('gates',1),.5); put(F,clank(1),q('gates',2)+ln('gates',2)*.34,.5); put(F,clank(2),q('gates',2)+ln('gates',2)*.52,.5); put(F,sea(e('gates',6)-q('gates',3)),q('gates',3)-.2,.55); put(F,rumble(3.,35,160),q('gates',4)+ln('gates',4)*.4,.5)
# 10 power
put(F,whoosh(1.8,200,4000),q('power',0)+ln('power',0)*.72,.8); put(F,sea(q('power',3)-q('power',1)),q('power',1),.5); put(F,rumble(q('power',6)-q('power',3),40,120),q('power',3),.45)
for k in range(6): put(F,pop(84),q('power',5)+ln('power',5)*.62+k*.22,.4)
put(F,boom(1.6),q('power',6)+1.6,.6); put(F,boom(1.6),q('power',6)+ln('power',6)*.6+1.2,.5)
# 11 locks
put(F,sea(q('locks',1)-SC['locks']['off']),SC['locks']['off'],.35); put(F,boom(1.8),q('locks',2)+.6,.5)
for k in range(5): put(F,pop(72+k*3),q('locks',1)+ln('locks',1)*.22+k*.28,.5)
put(F,clank(),q('locks',3)+ln('locks',3)*.56,.8); put(F,clank(2),q('locks',3)+ln('locks',3)*.86,.6); put(F,sea(q('locks',5)-q('locks',4)+1),q('locks',4),.55); put(F,clank(1),q('locks',5)+ln('locks',5)*.42,.7)
# 12 lift
put(F,clank(),q('lift',1)+ln('lift',1)*.88,.8); put(F,rumble(q('lift',4)-q('lift',2)-.5,45,170),q('lift',2),.5)
for k in range(10): put(F,bubble(),q('lift',4)+.8+k*.25,.5)
for k in range(8): put(F,clank(k%3)*.5,q('lift',5)+.4+k*.55,.4,(k%2-.5))
put(F,boom(1.6),q('lift',6)+.6,.5)
# 13 valley: water and air only
put(F,wind(8),SC['valley']['off'],.35); put(F,sea(ln('valley',1)+1),q('valley',1),.4); put(F,rumble(2.6,30,140),q('valley',4)+ln('valley',4)*.62,.5); put(F,wind(ln('valley',5)),q('valley',5),.35)
# 14 earth
put(F,whoosh(2.4,150,2500),q('earth',0)+.2,.5); put(F,whoosh(1.6,200,3000),q('earth',2)+1.,.5); put(F,pop(88),q('earth',3)+ln('earth',3)*.42,.7)
for k in range(12): put(F,tick()*2,q('earth',4)+.4+k*ln('earth',4)*.8/12,.5)
# 15 timeline
for k in range(1,7): put(F,boom(1.2),q('timeline',k),.45); put(F,clank(k%3),q('timeline',k)+.1,.35)
put(F,sea(3),q('timeline',5),.4)
put(F,boom(2.4),q('ending',3)+.1,.6)
finish()
