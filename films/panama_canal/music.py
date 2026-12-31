"""Moods and effects of the Panama Canal film. Everything is computed, no samples."""
from score import *
MOOD=dict(intro='a',french='s',fever='s',river='b',lake='a',dam='b',walls='b',gates='a',cut='z',slides='s',again='b',people='s',water='z',trip='a',years='a',ending='z')
PULSE=dict(intro=.5,french=.45,fever=.55,river=.65,lake=.7,dam=.7,walls=.8,gates=.75,cut=1.,slides=.5,again=.85,people=.1,water=.8,trip=.8,years=1.,ending=.5)
music(MOOD,PULSE); cuts(); fr=lambda i,k,f_:q(i,k)+(e(i,k)-q(i,k))*f_
def horn(m=45,d=2.6):
    """ship's horn"""
    t=t_(d); return sum(np.sin(2*np.pi*f(m+o)*k*t)/k**1.3 for o in(0,7.02) for k in(1,2,3,4))*np.minimum(1,t/.18)*np.clip((d-t)/.6,0,1)*.10
def chug(d,v=5.):
    """steam engine"""
    t=t_(d); n=bp(rng.normal(size=len(t)),180,1400); return n*np.maximum(0,np.sin(2*np.pi*v*t))**3*np.minimum(1,t/.5)*np.clip((d-t)/.6,0,1)*.7
def whistle(d=1.1): t=t_(d); return sum(np.sin(2*np.pi*q_*t+.8*np.sin(2*np.pi*5*t)) for q_ in(740,932,1108))*np.minimum(1,t/.08)*np.clip((d-t)/.3,0,1)*.045
def buzz(d): t=t_(d); return (np.sin(2*np.pi*(520*t+3*np.sin(2*np.pi*1.7*t)))+.5*np.sin(2*np.pi*(1040*t+6*np.sin(2*np.pi*1.7*t))))*np.minimum(1,t/.3)*np.clip((d-t)/.4,0,1)*(.6+.4*np.sin(2*np.pi*.9*t))*.05
# opening
put(F,boom(2.6),.15,.7); put(F,sea(q('intro',1)),.2,.35); put(F,horn(),fr('intro',0,.10),.8,.2); put(F,rumble(3.,60,500),fr('intro',1,.05),.5); put(F,rumble(3.,30,160),fr('intro',1,.68),.9)
put(F,rumble(3.6,35,260),fr('intro',2,.30),.9)
for k in range(9): put(F,clank(k%4)*.8,fr('intro',2,.36)+k*.22,.4,(k%3-1)*.5)
put(F,boom(3.),fr('intro',3,.46),.6); put(F,whoosh(3.2,200,5000),q('intro',5)+.4,.9); put(F,boom(3.),e('intro',5)+.3,1.)
# the French
put(F,sea(5),SC['french']['off']+.4,.3); put(F,rumble(3.4,60,420),fr('french',1,.24),.5); put(F,whoosh(1.6,200,1800),fr('french',2,.28),.6); put(F,rumble(2.6,60,420),q('french',3),.5); put(F,rumble(2.8,30,170),fr('french',3,.62),.9)
put(F,pop(78),fr('french',4,.44),.6); put(F,whoosh(.9,400,3000),fr('french',4,.50),.4); put(F,buzz(e('french',5)-q('french',5)+.4),q('french',5)+.3,.9,.3); put(F,boom(3.),q('french',6)+.1,1.)
# fever
put(F,boom(1.6),q('fever',0)+.2,.5); put(F,pop(82),fr('fever',0,.45),.6); put(F,whoosh(1.2),fr('fever',1,.45),.4); put(F,sea(q('fever',3)-q('fever',2)),q('fever',2),.45); put(F,horn(43,2.8),fr('fever',2,.62),.8,.3); put(F,buzz(q('fever',4)-q('fever',3)),q('fever',3),1.,.3)
for k in range(10): put(F,bubble(),q('fever',4)+.2+k*.28,.4,(k%3-1)*.4)
put(F,whoosh(1.8,200,1200),fr('fever',4,.50),.5)
for k in range(4): put(F,boom(.4),fr('fever',5,.42)+k*.18,.5)
put(F,rumble(2.4,300,1800)*.6,fr('fever',5,.62),.45); put(F,bubble(),fr('fever',5,.88),.6); put(F,buzz(1.5),q('fever',6)-.1,.8); put(F,boom(2.),q('fever',6)+2.4,.6)
# river
put(F,chug(3.,4.),SC['river']['off']+.5,.5); put(F,boom(2.4),fr('river',0,.76),1.); put(F,clank(0),fr('river',0,.76),.7)
for k in range(9): put(F,boom(.35),q('river',1)+.2+k*.22,.4,(k%3-1)*.4)
put(F,whistle(),fr('river',1,.42),.8,-.4); put(F,chug(e('river',1)-fr('river',1,.42)+.6,6.),fr('river',1,.42),.7); put(F,sea(q('river',4)-q('river',2)),q('river',2),.45); put(F,rumble(e('river',3)-q('river',3)+.4,40,500),q('river',3),.6); put(F,rumble(3.4,90,2400)*.7,fr('river',4,.50),.8)
for k in range(13): put(F,pop(66+k),q('river',5)+k*.15,.25,(k%5-2)*.2)
for k in range(22): put(F,pop(68+k%8*2),fr('river',6,.35)+k*.09,.22,(k%5-2)*.3)
put(F,boom(2.),fr('river',6,.66),.7)
# lake
put(F,whoosh(1.4,200,1500),fr('lake',0,.68),.6); put(F,rumble(1.8,60,400),q('lake',1),.5); put(F,sea(q('lake',3)-fr('lake',1,.45)),fr('lake',1,.45),.6)
for k in range(3): put(F,bubble(),fr('lake',3,.18)+k*.4,.6); put(F,boom(.7),fr('lake',3,.22)+k*.4,.4)
put(F,sea(4),q('lake',4),.5); put(F,rumble(2.2,60,420),q('lake',5),.5); put(F,pop(84),fr('lake',5,.68),.6); put(F,rumble(4.6,30,110),fr('lake',6,.35),.6); put(F,boom(2.4),fr('lake',6,.55),.7)
# dam
put(F,whoosh(2.2,300,5000),q('dam',0)+.2,.7); put(F,pop(76),fr('dam',1,.62),.5); put(F,rumble(2.4,30,140),fr('dam',2,.45),.5)
for k in range(12): put(F,bubble(),q('dam',3)+.3+k*.36,.4,(k%3-1)*.4)
put(F,rumble(e('dam',4)-q('dam',4)+.3,60,700),q('dam',4)-.1,.6); put(F,rumble(e('dam',5)-q('dam',5),80,500),q('dam',5),.5); put(F,rumble(2.,35,200),fr('dam',6,.10),.9)
for k in range(14): put(F,tick(),fr('dam',6,.44)+k*.11+(k%3)*.03,.9)
put(F,whoosh(.7),fr('dam',6,.52),.5); put(F,pop(80),q('dam',7)+.1,.6); put(F,whoosh(1.2),fr('dam',7,.62),.4)
# walls
put(F,whoosh(1.2,400,6000),q('walls',1)-.1,.7); put(F,sea(2.6),fr('walls',2,.34),.5); put(F,rumble(2.6,30,130),fr('walls',2,.55),.7); put(F,boom(2.4),q('walls',3)+.2,1.)
for k in range(8): put(F,clank(k%3),q('walls',4)+.1+k*.55,.45,(k%3-1)*.4); put(F,boom(.5),q('walls',4)+.3+k*.55,.35)
for k in range(5): put(F,rumble(.9,200,1400)*.6,q('walls',5)+k*.95,.4,(-1)**k*.5); put(F,clank(1),q('walls',5)+.8+k*.95,.35,(-1)**k*.5)
put(F,whoosh(1.4,200,1800),fr('walls',6,.40),.6); put(F,rumble(e('walls',7)-q('walls',7)+.4,80,900),q('walls',7),.5); [put(F,bubble(),q('walls',7)+.2+k*.25,.4,(k%3-1)*.4) for k in range(14)]
# gates
put(F,rumble(2.4,35,160),q('gates',0)-.2,.7); put(F,boom(2.2),q('gates',0)+1.7,.8); put(F,clank(0),q('gates',0)+1.7,.6); put(F,boom(2.),fr('gates',1,.70),.8); put(F,rumble(q('gates',3)-q('gates',2),40,220),q('gates',2),.6); put(F,whoosh(1.6,400,6000),q('gates',3)+.2,.6); [put(F,bubble(),fr('gates',3,.80)+k*.16,.5) for k in range(6)]
for k in range(26): put(F,clank(k%4)*.7,fr('gates',4,.28)+k*.105,.32,(k%5-2)*.3)
put(F,boom(2.),fr('gates',5,.20),.8); put(F,rumble(2.8,28,110),fr('gates',5,.46),.7); T=q('gates',6)+(e('gates',6)-q('gates',6))*.42; put(F,horn(41,2.2),q('gates',6)-.1,.7); put(F,boom(2.2),T,1.); [put(F,clank(k%3),T+k*.13,.6*(1-k/14)) for k in range(12)]
# the cut
put(F,rumble(3.,30,110),fr('cut',0,.3),.4); T=fr('cut',2,.62); [put(F,clank(k%3)*.5,q('cut',2)+k*.14,.3,(k%5-2)*.3) for k in range(int((T-q('cut',2))/.14))]
for k in range(8): put(F,fire(),T+k*.12,.55,(k-3.5)/5); put(F,boom(2.),T+k*.12,.8)
put(F,chug(q('cut',4)-q('cut',3),3.),q('cut',3),.8); put(F,rumble(q('cut',4)-q('cut',3),60,600),q('cut',3),.45); put(F,whistle(),q('cut',4)+.3,.8,-.5); put(F,whistle(.8),q('cut',4)+1.9,.5,.5); put(F,chug(q('cut',5)-q('cut',4),7.),q('cut',4),.6); put(F,chug(q('cut',6)-q('cut',5),6.),q('cut',5),.55); put(F,rumble(q('cut',7)-q('cut',6)-.3,120,1600)*.6,q('cut',6)+.4,.6); put(F,clank(2),fr('cut',6,.10),.6)
for k in range(20): put(F,pop(70+k%6*2),q('cut',7)+k*.1,.25,(k%5-2)*.3)
# slides: quiet and low
put(F,rumble(4.,25,120),fr('slides',0,.42),1.2); put(F,rumble(q('slides',2)-q('slides',1),25,110),q('slides',1),.9); put(F,sea(3.),fr('slides',2,.68),.4); put(F,rumble(2.4,28,140),fr('slides',3,.72),1.); put(F,chug(q('slides',5)-q('slides',4),3.),q('slides',4),.5); put(F,rumble(q('slides',5)-q('slides',4),50,320),q('slides',4),.6); put(F,rumble(4.,22,80),fr('slides',5,.45),1.3); put(F,boom(2.4),fr('slides',5,.74),.8); put(F,rumble(3.8,24,90),fr('slides',6,.42),1.)
for k in range(12): put(F,tick(),fr('slides',6,.42)+k*.26,.8)
# again
put(F,chug(q('again',2)-q('again',1),4.),q('again',1),.8); put(F,rumble(q('again',2)-q('again',1),60,500),q('again',1),.5); put(F,whoosh(1.6,200,1800),fr('again',2,.50),.6); put(F,boom(2.),fr('again',2,.62),.7)
for k in range(20): put(F,pop(66+k%7*2),q('again',3)+k*.09,.22,(k%5-2)*.3)
put(F,boom(2.),fr('again',3,.64),.7); put(F,chug(e('again',4)-q('again',4),4.),q('again',4)-.1,.8); put(F,whistle(1.3),fr('again',4,.80),.9,-.3); put(F,whistle(1.3),fr('again',4,.86),.7,.3); put(F,clank(0),fr('again',4,.78),.8); put(F,boom(3.),q('again',5)+.5,.4)
# people: almost silent
put(F,sea(q('people',1)-q('people',0)),SC['people']['off']+.3,.3)
for k in range(6): put(F,pop(88),fr('people',1,.2)+k*.42,.25,(-1)**k*.4)
put(F,boom(3.),fr('people',3,.30),.9); put(F,fire(),fr('people',3,.30),.4); put(F,wind(e('people',5)-q('people',4)+1.),q('people',4),.25); put(F,boom(3.),q('people',5)+.1,.35)
# water
put(F,rumble(2.8,80,1200)*.7,fr('water',0,.72),.7); put(F,sea(q('water',3)-q('water',1)),q('water',1),.5); put(F,chug(q('water',3)-q('water',2),3.),q('water',2),.5); put(F,clank(3),fr('water',3,.30),.7); put(F,boom(3.),fr('water',3,.62),1.2); put(F,fire(),fr('water',3,.62),.9); put(F,rumble(3.6,90,2400)*.7,fr('water',3,.62)+.6,.9); put(F,horn(50,1.8),q('water',4)+.3,.7,-.3); put(F,sea(q('water',5)-q('water',4)),q('water',4),.4); put(F,horn(43,2.8),q('water',5)+.3,.9,.2); put(F,boom(2.),fr('water',5,.45),.5); put(F,rumble(3.6,25,130),fr('water',6,.30),1.2); put(F,boom(2.4),fr('water',6,.62),.8)
# trip
put(F,horn(45,2.4),SC['trip']['off']+.8,.7); put(F,sea(q('trip',4)-SC['trip']['off']),SC['trip']['off']+.4,.4)
for k in range(3): put(F,rumble(1.4,80,800),q('trip',1)+1.4+k*(q('trip',2)-1.2-q('trip',1))/3,.5); put(F,clank(k),q('trip',1)+1.3+k*(q('trip',2)-1.2-q('trip',1))/3,.4)
for k in range(8): put(F,bubble(),fr('trip',2,.5)+k*.2,.4,(k%3-1)*.4)
for k,u in enumerate((.40,.60,.76)): put(F,rumble(1.1,80,800),fr('trip',3,u),.5); put(F,clank(k),fr('trip',3,u),.35)
put(F,rumble(3.4,90,1600)*.7,q('trip',4),.5); put(F,sea(3),fr('trip',4,.72),.6); put(F,wind(4),q('trip',5),.4); [put(F,pop(80-k),fr('trip',5,.62)+k*.09,.3) for k in range(14)]
# years, ending
for i,k in enumerate((1,2,3,4,5)): put(F,boom(1.5),q('years',k)+.2,.6); put(F,clank(i%3),q('years',k)+1.2,.4)
put(F,chug(2.4,6.),q('years',1),.5); put(F,sea(4),fr('years',3,.4),.5); put(F,horn(43,2.6),q('years',4)+.5,.8); put(F,horn(38,2.6),q('years',5)+.5,.7)
put(F,sea(9),SC['ending']['off'],.4); put(F,horn(45,3.),q('ending',2)+.2,.7,.2); put(F,sea(6),q('ending',2)-.3,.5); put(F,boom(2.4),q('ending',3)+.1,.6)
finish()
