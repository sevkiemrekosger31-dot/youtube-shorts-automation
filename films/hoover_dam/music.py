"""Score and effects of the Hoover Dam film."""
from score import *
MOOD=dict(opening='a',river='s',tunnels='b',jumbo='z',switch='a',scalers='b',shape='a',heat='b',buckets='z',people='s',water='b',spillway='a',timeline='z',lake='s',closing='z')
PULSE=dict(opening=.5,river=.3,tunnels=.7,jumbo=.9,switch=.6,scalers=.8,shape=.5,heat=.6,buckets=1.,people=0,water=.8,spillway=.7,timeline=1.,lake=.15,closing=.5)
music(MOOD,PULSE); cuts()
ln=lambda i,k:e(i,k)-q(i,k)
# opening: heat, wild river, pressure, the cut
put(F,boom(2.6),.15,.7); put(F,fire()*.4,q('opening',0)+.4,.35); put(F,sea(ln('opening',1)+1),q('opening',1)-.2,.5); put(F,rumble(3.),q('opening',2)+.9,.5); put(F,whoosh(3.2,200,5000),q('opening',4)+.8,.9); put(F,boom(3.),e('opening',4)+.3,1.)
# river: two breaks, two closings
put(F,sea(q('river',4)-q('river',0)-1),q('river',0)+1.4,.42); put(F,clank(),q('river',1)+ln('river',1)*.55,.6); put(F,boom(2.),q('river',2)+.8,.6); put(F,clank(1),q('river',3)+1.,.6); put(F,boom(1.6),q('river',5)+1.,.5); put(F,sea(3),q('river',6)+ln('river',6)*.6,.35)
# tunnels
put(F,sea(q('tunnels',1)-SC['tunnels']['off']),SC['tunnels']['off'],.4); put(F,rumble(3.6,45,260),q('tunnels',1)+ln('tunnels',1)*.42,.5); put(F,boom(1.4),q('tunnels',2)+.3,.5)
for k in range(4): put(F,clank(k%3),q('tunnels',3)+.5+k*.35,.35,(k-1.5)*.4)
for k in range(12): put(F,pop(66+k%4*3),q('tunnels',6)+1.1+k*.31,.45,(k%5-2)*.25)
# jumbo: hammering, dynamite
for k in range(12): put(F,clank(k%4)*.6,q('jumbo',0)+.2+k*.13,.3,(k%3-1)*.4)
put(F,boom(2.4),q('jumbo',0)+ln('jumbo',0)*.5,.9); put(F,rumble(2.4,40,200),q('jumbo',1)+.1,.45)
for k in range(40): put(F,tick(),q('jumbo',2)+1.2+k*.055,.9,(k%3-1)*.4)
put(F,rumble(2.4,60,520),q('jumbo',2)+1.2,.45); put(F,rumble(2.2,40,200),q('jumbo',3)+ln('jumbo',3)*.52,.4); put(F,boom(3.2),e('jumbo',3)-.15,1.3); put(F,fire(),e('jumbo',3)-.1,.7); put(F,rumble(2.6,35,170),e('jumbo',3)+.1,.7)
put(F,rumble(ln('jumbo',4)+ln('jumbo',5)+ln('jumbo',6),38,130),q('jumbo',4),.32); put(F,boom(1.2),q('jumbo',6)+3.4,.4); put(F,rumble(2.2,60,260),q('jumbo',7)+.5,.4); put(F,sea(3),q('jumbo',7)+ln('jumbo',7)*.72,.45)
# switch
put(F,sea(q('switch',2)-SC['switch']['off']),SC['switch']['off'],.45); put(F,rumble(ln('switch',0)*.55,45,300),q('switch',0)+ln('switch',0)*.35,.6); put(F,boom(2.6),q('switch',1)+.4,.9); put(F,rumble(2.,45,260),q('switch',3)+ln('switch',3)*.36,.5); put(F,rumble(1.6,45,260),q('switch',3)+ln('switch',3)*.78,.45)
for k in range(9): put(F,bubble(),q('switch',4)+.4+k*.3,.5,(k%3-1)*.4)
put(F,rumble(ln('switch',5)+.6,40,240),q('switch',5),.5); put(F,boom(2.),e('switch',5)-.4,.8); put(F,sea(3),q('switch',6)+ln('switch',6)*.3,.35); put(F,clank(2),q('switch',6)+ln('switch',6)*.84,.6)
# scalers
for k in range(3): put(F,rumble(.9,60,500),q('scalers',0)+.5+k*1.15,.5,(k-1)*.3); put(F,boom(.8),q('scalers',0)+1.5+k*1.15,.45)
put(F,wind(ln('scalers',1)+ln('scalers',2)+1),q('scalers',1),.4); put(F,whoosh(2.2,200,2600),q('scalers',1)+.2,.6)
for k in range(46): put(F,tick(),q('scalers',1)+2.6+k*.085,.7,(k%5-2)*.3)
put(F,boom(1.8),q('scalers',3)+1.,.7); put(F,boom(1.8),q('scalers',4)+ln('scalers',4)*.62,.7)
# shape
put(F,whoosh(2.4,200,5000),q('shape',0)+.4,.9); put(F,boom(1.4),q('shape',2)+.4,.5); put(F,sea(4),q('shape',3),.45); put(F,boom(2.6),q('shape',4)+ln('shape',4)*.12,1.); put(F,whoosh(2.2,300,4000),q('shape',5)+.6,.6); put(F,sea(4),q('shape',6),.4); put(F,rumble(2.4,40,170),q('shape',6)+ln('shape',6)*.4,.5)
# heat
put(F,fire()*.5,q('heat',0)+2.6,.4); put(F,fire()*.4,q('heat',1)+.6,.3); put(F,boom(2.),q('heat',1)+ln('heat',1)*.34+2.1,.7)
for k in range(3): put(F,clank(k)*.8,q('heat',2)+ln('heat',2)*.38+k*.25,.6,(k-1)*.4)
put(F,sea(2.4),q('heat',2)+ln('heat',2)*.76,.4); put(F,rumble(4,40,170),q('heat',3)+.2,.4)
for k in range(5): put(F,boom(.8),q('heat',4)+.8+k*1.05,.4,(k%4-1.5)*.35)
for k in range(9): put(F,clank(k%4)*.5,q('heat',5)+.7+k*.24,.35,(k%3-1)*.4)
for k in range(16): put(F,bubble(),q('heat',5)+ln('heat',5)*.4+k*.3,.45,(k%3-1)*.4)
put(F,boom(1.8),q('heat',6)+ln('heat',6)*.55,.6); put(F,rumble(2.6,40,170),q('heat',7)+ln('heat',7)*.4,.5); put(F,boom(2.6),q('heat',7)+ln('heat',7)*.85,.9)
# buckets
put(F,whoosh(2.8,200,1600),q('buckets',0)+.1,.5); put(F,boom(2.2),q('buckets',0)+3.1,.9); put(F,clank(),q('buckets',1)+ln('buckets',1)*.72,.7); put(F,wind(ln('buckets',2)),q('buckets',2),.3); put(F,clank(1),q('buckets',3)+.35,.8); put(F,rumble(1.8,50,320),q('buckets',3)+.7,.6)
for k in range(4): put(F,clank(k%3),q('buckets',4)+.3+k*1.35+.84,.5); put(F,rumble(.6,60,320),q('buckets',4)+.3+(k+1)*1.35,.4)
for k in range(52): put(F,tick(),q('buckets',4)+.3+k*.104,.45)
put(F,boom(2.2),q('buckets',5)+.9,.8); put(F,rumble(ln('buckets',6)*.6,38,170),q('buckets',6),.5); put(F,boom(3.),q('buckets',6)+ln('buckets',6)*.62,1.)
# people: almost silent
for k,g in((1,.45),(3,.5),(5,.5)): put(F,boom(2.4),q('people',k)+(ln('people',1)*.6 if k==1 else .2),g)
for k in range(24): put(F,tick()*.7,q('people',5)+.3+k*.075,.5,(k%3-1)*.3)
# water
put(F,whoosh(2.,200,3000),q('water',1)+ln('water',1)*.4,.5); put(F,rumble(1.2,50,240),q('water',3)+.2,.5); put(F,sea(ln('water',3)+ln('water',4)),q('water',3)+1.2,.5); put(F,rumble(ln('water',5)+.5,46,150),q('water',5),.55)
for k in range(17): put(F,pop(60+k),q('water',6)+.1+k*.06,.3,(k-8)*.09)
for k in range(30): put(F,pop(74+k%5*2),q('water',6)+ln('water',6)*.38+k*.08,.18,(k%7-3)*.25)
put(F,sea(4),q('water',7)+ln('water',7)*.42,.35)
# spillway
put(F,sea(ln('spillway',0)*.6),q('spillway',0)+.2,.4); put(F,sea(3),q('spillway',0)+ln('spillway',0)*.68,.7); put(F,boom(1.6),q('spillway',0)+ln('spillway',0)*.8,.7); put(F,rumble(1.4),q('spillway',1)+.1,.5); put(F,sea(ln('spillway',2)+2),q('spillway',2)+.2,.65); put(F,rumble(ln('spillway',2)+2,35,150),q('spillway',2)+.4,.5)
put(F,boom(2.8),q('spillway',3)+ln('spillway',3)*.55,1.); put(F,sea(4.5),q('spillway',4)+ln('spillway',4)*.6,.65)
# timeline
for k in range(1,7): put(F,boom(1.4),q('timeline',k)+.1,.45)
put(F,rumble(2.,45,300),q('timeline',1)+.3,.4); put(F,sea(3),q('timeline',2),.4); put(F,rumble(q('timeline',4)-q('timeline',3)+1.5,38,170),q('timeline',3)+.4,.5); put(F,sea(8),q('timeline',5),.3); put(F,boom(2.6),q('timeline',7)+ln('timeline',7)*.55,.9)
# lake, closing
put(F,wind(ln('lake',1)+ln('lake',2)),q('lake',1),.4); put(F,boom(2.4),q('lake',2)+.8,.6); put(F,sea(4),q('closing',1),.35); put(F,boom(1.4),q('closing',2)+.1,.45); put(F,boom(2.4),q('closing',3)+.1,.6)
finish()
