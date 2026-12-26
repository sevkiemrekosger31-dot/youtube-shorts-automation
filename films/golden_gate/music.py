"""Moods and effects of the Golden Gate Bridge film. Everything is computed, no samples."""
from score import *
MOOD=dict(intro='a',strait='a',names='s',trestle='s',blast='b',tub='b',anchor='b',towers='z',cables='b',deck='z',net='s',storm='s',motion='a',color='z',years='a',ending='z')
PULSE=dict(intro=.5,strait=.6,names=.3,trestle=.5,blast=.7,tub=.8,anchor=.6,towers=1.,cables=.9,deck=.8,net=.15,storm=.6,motion=.7,color=.5,years=1.,ending=.5)
music(MOOD,PULSE); cuts(); fr=lambda i,k,f_:q(i,k)+(e(i,k)-q(i,k))*f_
# opening
put(F,boom(2.6),.15,.7); put(F,sea(q('intro',3)-.2),.2,.45); put(F,rumble(2.6,60,300),fr('intro',1,.55),.45)
for k in range(8): put(F,bubble(),fr('intro',1,.55)+k*.22,.5,(k%3-1)*.4)
put(F,rumble(2.2,30,110),fr('intro',2,.66),.7); put(F,boom(2.2),q('intro',3)+.4,.8); put(F,whoosh(3.2,200,5000),q('intro',5)+1.,.9); put(F,boom(3.),e('intro',5)+.3,1.)
# strait and names
put(F,sea(7),SC['strait']['off']+.6,.35); put(F,boom(1.2),fr('strait',1,.80),.6); put(F,whoosh(1.4),q('strait',2)+.1,.6); put(F,boom(1.8),q('strait',3)+.6,.7); put(F,rumble(1.4,40,200),fr('strait',4,.18),.6)
for k in range(10): put(F,pop(70+k),fr('names',3,.55)+k*.13,.5,(k%3-1)*.3)
put(F,boom(1.4),fr('names',4,.18),.7); put(F,wind(4.5),q('names',2)+.3,.35); put(F,clank(1),fr('names',5,.62),.5)
# trestle
put(F,sea(q('trestle',5)-SC['trestle']['off']),SC['trestle']['off'],.4)
for k in range(14): put(F,clank(k%3),fr('trestle',3,.12)+k*.3,.22,(k%3-1)*.4)
hit=fr('trestle',4,.62); put(F,boom(2.2),hit,1.); put(F,rumble(1.8,60,700),hit,.8)
put(F,wind(q('trestle',6)-q('trestle',5)+1),q('trestle',5)-.3,.8); put(F,rumble(2.2,50,600),fr('trestle',5,.42),.8); put(F,boom(2.),fr('trestle',5,.42),.8)
# blast
put(F,sea(q('blast',3)-SC['blast']['off']),SC['blast']['off'],.3); put(F,rumble(q('blast',1)-q('blast',0)-1.5,40,160),q('blast',0)+.6,.3)
put(F,boom(1.6),fr('blast',1,.38),.8)
T0,T1=fr('blast',1,.38)+1.,fr('blast',1,.93)
for k in range(int((T1-T0)/.45)): put(F,clank(0),T0+k*.45,.5)
put(F,boom(3.),T1,1.3); put(F,rumble(2.4,30,400),T1,1.)
for k in range(3): put(F,rumble(.8,80,700),q('blast',2)+.7+k*2.3*.99,.5)
for k in range(26): put(F,bubble(),q('blast',3)+k*.29,.45,(k%5-2)*.3)
# bathtub
for k in range(5): put(F,boom(.8),q('tub',0)+.6+k*1.15,.5)
put(F,rumble(e('tub',1)-q('tub',1),40,180),q('tub',1),.45); [put(F,bubble(),q('tub',1)+.4+k*.5,.4,(k%3-1)*.4) for k in range(14)]
for k in range(11): put(F,boom(.5),q('tub',2)+.15+k*(fr('tub',2,.45)-q('tub',2))/11,.22,(k%3-1)*.5)
put(F,sea(e('tub',3)-q('tub',3)+.6),q('tub',3)-.1,.7); [put(F,boom(1.1),fr('tub',3,.50)+k*1.31,.6,(-1)**k*.5) for k in range(3)]
put(F,whoosh(1.8),q('tub',4)+.2,.5); put(F,rumble(3.8,40,170),q('tub',5)+.2,.5); put(F,rumble(4.2,90,500),fr('tub',6,.3),.45); [put(F,bubble(),fr('tub',6,.3)+k*.27,.4,(k%3-1)*.5) for k in range(15)]
put(F,rumble(3.2,40,160),fr('tub',7,.42),.5)
# anchorage, towers
put(F,boom(2.),q('anchor',1)+.5,.8); [put(F,pop(68+k%7*2),fr('anchor',2,.12)+k*.035,.22,(k%5-2)*.3) for k in range(40)]; put(F,rumble(3.4,30,120),fr('anchor',3,.10),.7); put(F,boom(2.),fr('anchor',3,.70),.8)
put(F,whoosh(1.4,400,6000),fr('towers',0,.5),.8); [put(F,pop(72+k%5*2),q('towers',1)+k*.055,.22,(k%5-2)*.3) for k in range(40)]
P_=(q('towers',4)-q('towers',3)+.2)/5
for k in range(5): put(F,clank(k%3),q('towers',3)+(k+.5)*P_,.7); put(F,rumble(P_*.4,90,300),q('towers',3)+(k+.58)*P_,.4)
for k in range(4):
    for j in range(7): put(F,clank(3)*.7,q('towers',4)-.1+k*1.55+.62+j*.085,.5,.2)
put(F,rumble(3,300,1600)*.4,q('towers',5)+.8,.4)
# cables, deck
[put(F,rumble(.9,400,2200)*.5,fr('cables',2,.45)+k*.95,.35,(-1)**k*.6) for k in range(6)]
[put(F,pop(74+k%6*2),q('cables',4)+k*.04,.2,(k%5-2)*.3) for k in range(42)]; put(F,rumble(2.4,40,200),fr('cables',5,.08),.7); put(F,clank(1),fr('cables',5,.40),.7); put(F,whoosh(4.6,300,3000),q('cables',6)+.3,.4)
[put(F,pop(66+k%8*2),q('deck',0)+.3+k*.09,.25,(k%5-2)*.3) for k in range(26)]; put(F,rumble(2.2,40,160),fr('deck',1,.44),.5); [put(F,clank(k%3),fr('deck',2,.15)+k*.42,.45,(-1)**k*.6) for k in range(10)]
put(F,rumble(3.6,50,240),fr('deck',3,.60),.5); put(F,clank(2),fr('deck',4,.78),1.); put(F,boom(2.4),fr('deck',4,.78),.9)
# net: quiet
put(F,wind(q('net',2)-SC['net']['off']),SC['net']['off'],.3); [put(F,whoosh(.5,500,2500),q('net',1)+k*1.05,.4) for k in range(4)]; put(F,boom(2.6),q('net',2),.4); put(F,clank(0),fr('net',3,.44),.8); put(F,rumble(2.4,40,300),fr('net',3,.68),.6); put(F,boom(3.),q('net',5),.4)
# storm, motion
put(F,wind(q('storm',2)-SC['storm']['off']+.3),SC['storm']['off'],.9); put(F,rumble(2.4,40,600),fr('storm',0,.8),.8); put(F,rumble(5.5,30,130),fr('storm',1,.35),.6); put(F,boom(1.4),fr('storm',1,.86),.8)
[put(F,clank(k%3),fr('storm',4,.36)+k*.25,.5,(k%3-1)*.4) for k in range(7)]; put(F,boom(1.8),fr('storm',4,.86),.6)
put(F,wind(6.4),fr('motion',0,.2),.6); [put(F,pop(70+k%7*2),q('motion',2)+k*.06,.18,(k%5-2)*.4) for k in range(60)]; put(F,rumble(4.4,28,110),q('motion',3)+.1,1.); [put(F,clank(k%3),fr('motion',4,.42)+k*.3,.4) for k in range(6)]
# color, years, ending
put(F,whoosh(1.8),fr('color',0,.42),.5); put(F,whoosh(1.2),q('color',1)-.1,.5); put(F,sea(5),fr('color',1,.5),.35)
for i,k in enumerate((2,3,4,5)): put(F,boom(1.5),q('years',k)+1.4,.6); put(F,clank(i%3),q('years',k)+1.5,.5)
put(F,boom(2.6),q('years',6)+.2,.9); put(F,sea(8),SC['ending']['off'],.4); put(F,wind(3.4),q('ending',2)-.2,.5); put(F,boom(2.4),q('ending',3)+.1,.6)
finish()
