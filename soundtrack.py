"""Score, material Foley and side-chain ducking, synchronized to the narration take."""
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
from scipy.ndimage import uniform_filter1d
import json
from pathlib import Path

def mixdown(d,y,c):
    R=24000
    times=c['times'];total=times[-1];final=len(times)-3
    rng=np.random.default_rng(803)
    bed=np.zeros(round(total*R));fx=bed.copy()
    voice=bed.copy();voice[:len(y)]=y
    def put(track,t,v):
        i=int(t*R)
        if i<0:v=v[-i:];i=0
        n=min(len(track)-i,len(v))
        if n>0:track[i:i+n]+=v[:n]
    def tone(track,t,hz,dur,vol,decay=4,attack=.01,sweep=0):
        x=np.arange(max(4,int(dur*R)))/R
        a=np.minimum(1,x/max(.001,attack))*np.minimum(1,(dur-x)*24)*np.exp(-x*decay/dur)
        put(track,t,vol*a*np.sin(2*np.pi*(hz*x+.5*sweep*x*x/dur)))
    def air(t,dur,lo,hi,vol,attack=.3):
        n=max(32,int(dur*R));x=np.arange(n)/n
        v=sosfilt(butter(2,[lo,hi],btype='band',fs=R,output='sos'),rng.normal(size=n))
        a=np.minimum(1,x/attack)*np.minimum(1,(1-x)/(1-attack))
        put(fx,t,vol*v/(v.std()+1e-6)*np.sqrt(a))
    def crash(t,weight=1):
        air(t,.24,670,6400,.024*weight,.025)
        for f,v,length in [(85,.115,.51),(159,.055,.3),(567,.024,.32),(1210,.018,.16)]:
            tone(fx,t,f,length,v*weight,6,.002,-f*.22)
        tone(fx,t+.071,218,.25,.044*weight)
    def water(t,dur,v=1):
        air(t,dur,53,1290,.026*v,.35)
        air(t+.02,dur*.92,770,6400,.018*v,.28)
        for _ in range(int(14*dur)):
            f=rng.uniform(399,1280)
            tone(fx,t+rng.uniform(.08,dur),f,.079,.013*v,4,.003,f*.56)
    def servo(t,dur):
        air(t,dur,71,320,.027)
        tone(fx,t,94,dur,.06,1,.07,64)
        for i in np.arange(.02,dur,.16):tone(fx,t+i,660,.088,.008,6,.001,-86)
    def tick(t):
        air(t,.068,740,5300,.013,.05)
        tone(fx,t,370,.17,.022,5,.001,-81)
    def key(m):return 440*2**((m-69)/12)
    # Four-bar ostinato. Thin out the middle for the reveal, then resolve in major.
    beat=.458
    for i,t in enumerate(np.arange(0,total,beat)):
        chord=[(38,57,62,65,69),(34,53,58,62,69),(41,57,60,65,69),(36,55,60,62,67)][(i//8)%4]
        if times[5]<t<times[6]+.33:continue
        if t>times[final]:chord=(41,53,60,65,69)
        if i%4==0:
            tone(bed,t,key(chord[0]),1.95,.047,2.7,.047)
            for k in (2,3,4):
                tone(bed,t,key(chord[k]),2.25,.009,1.55,.38)
                tone(bed,t,key(chord[k])+.62,2.18,.006,1.45,.4)
        if i%8 in [0,1,3,4,6]:
            f=key(chord[[1,2,3,4,2,3,4,3][i%8]])
            tone(bed,t,f,.59,.022,4,.005)
            tone(bed,t,f*2.01,.44,.007,5,.005)
            tone(bed,t+.247,f,.48,.006)
        if i%2==0 and t>times[2]:tone(bed,t,90,.172,.031,4,.007,-54)
    if d['section']=='locks':
        air(0,total,110,2100,.0035)
        for f in (108,144,216):tone(fx,.08,f,1.5,.032,1.8,.18)
        water(.03,2.43,.46)
        def at(j,p):return times[j]+(times[j+1]-times[j])*p
        def when(j,word,fraction):
            return next((c['starts'][i] for i in range(*c['idx'][j:j+2]) if c['words'][i].lower().strip('.,?!')==word),at(j,fraction))
        for j,f in enumerate((.168,.28,.394,.51)):crash(at(3,f),.67+j*.08)
        water(at(2,.32),times[3]-at(2,.32),1.26)
        close=when(4,'shut',.4)+.08
        servo(times[4],close-times[4]);crash(close)
        air(times[6]-.14,.91,91,1650,.026)
        air(times[7]+.36,2.3,78,690,.026,.64)
        servo(at(8,.09),at(8,.52)-at(8,.09));crash(at(8,.1),.72)
        water(times[8]+.86,times[9]-times[8]-.6)
        water(times[9]+.47,1.65,1.37)
        for i in range(10):tick(times[10]+.042+i*.11)
        water(times[10]+.61,times[12]-times[10]-.48,.79)
        servo(when(12,'swing',.42),at(12,.92)-at(12,.42));crash(at(12,.92),.68)
        for f in (108,144,216):tone(fx,times[final]+1.23,f,1.89,.021,1.2,.26)
        water(times[final]+.2,3.31,.5)
    else:
        for j,(t,b) in enumerate(zip(times,times[1:])):
            dur=b-t
            if j in (1,3,8,12):air(t-.15,.4,112,1650,.014)
            if not 3<=j<final:continue
            act=d['cues'][j-3] if d.get('cues') else d['steps'][j-3][0] if d.get('steps') else 'lift'
            if act=='flow':water(t,dur,.58)
            elif act in ('spin','pump','swing'):
                servo(t+.11,dur*.65)
                for k in range(4):tick(t+dur*(.13+.23*k))
            elif act in ('stack','raise','lower','fit','lift','slide'):
                air(t+.06,dur*.6,89,1618,.011)
                crash(t+dur*.68,.56)
            else:air(t,.56,182,2110,.015)
    for i,m in enumerate((65,69,72,77)):
        tone(fx,times[final]+i*.119,key(m),1.38,.032,3,.009)
    # Duck the sound design, never the spoken words.
    power=np.sqrt(np.maximum(0,uniform_filter1d(voice**2,R//7)))
    control=uniform_filter1d(np.clip(power*10,0,1),R//10)
    effects=bed*(1-.48*control)+fx*(1-.42*control)
    effects[-R//2:]*=np.linspace(1,0,R//2)
    audio=voice+effects
    audio=np.clip(audio,-.97,.97)
    wavfile.write('mix.wav',R,np.int16(32000*audio))
